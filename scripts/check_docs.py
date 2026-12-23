#!/usr/bin/env python3
"""Check the Markdown files of a repo. Needs only Python 3.9 or later and git.

Usage: check_docs.py [--skip PATH]... [ROOT]

It fails when it finds:
  - a relative link or image that points to a missing file or heading
  - a template placeholder (a word in two pairs of braces, or a mark for an optional
    section) or an example file name
  - an invisible character that can hide text from a human reader
  - README translations whose code blocks or heading counts differ. The text inside a
    mermaid block may differ, because diagrams are translated

Exit codes: 0 no problem, 1 problems found, 2 wrong usage.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LINK = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?[^)]*\)")
HTML_LINK = re.compile(r"\b(?:href|src|srcset)=\"([^\"]+)\"")
HTML_ANCHOR = re.compile(r"\b(?:id|name)=\"([^\"]+)\"")
PLACEHOLDER = re.compile(r"\{\{[A-Za-z][^}]*\}\}|<!-- /?(?:full|short) -->")
# File names that the templates use. Rename them to the name of the project.
EXAMPLE_NAME = re.compile(r"example-tool|example-skill|example_pkg")
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.IGNORECASE)
# Zero-width characters, text direction controls and Unicode tag characters.
# U+200D is allowed because emoji use it.
INVISIBLE = re.compile(
    "[\u200b\u200c\u200e\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff"
    "\U000e0000-\U000e007f]"
)


def tracked_files(root: Path) -> list[Path]:
    """Return the files git knows about, plus new files that are not ignored."""
    command = ["git", "-C", str(root), "ls-files", "-z", "-co", "--exclude-standard"]
    output = subprocess.run(command, check=True, capture_output=True).stdout
    names = sorted(name for name in output.decode().split("\0") if name)
    return [root / name for name in names if (root / name).is_file()]


def split_fences(text: str) -> tuple[list[tuple[int, str]], list[str]]:
    """Separate prose lines (with line numbers) from fenced code blocks."""
    prose: list[tuple[int, str]] = []
    blocks: list[str] = []
    marker = ""
    current: list[str] = []
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if not marker and match:
            marker, current = match[1], [match[2].strip()]
        elif marker and match and match[1].startswith(marker) and not match[2].strip():
            blocks.append("\n".join(current))
            marker = ""
        elif marker:
            current.append(line)
        else:
            prose.append((number, line))
    return prose, blocks


def anchors(text: str) -> set[str]:
    """Return the heading anchors that GitHub creates."""
    found: set[str] = set()
    counts: dict[str, int] = {}
    for _, line in split_fences(text)[0]:
        found.update(HTML_ANCHOR.findall(line))
        match = HEADING.match(line)
        if not match:
            continue
        title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", match[2])
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        seen = counts.get(slug, 0)
        counts[slug] = seen + 1
        found.add(f"{slug}-{seen}" if seen else slug)
    return found


def check_links(path: Path, root: Path, text: str) -> list[str]:
    problems = []
    for number, line in split_fences(text)[0]:
        plain = re.sub(r"`[^`]*`", "", line)
        for target in LINK.findall(plain) + HTML_LINK.findall(plain):
            if EXTERNAL.match(target) or PLACEHOLDER.search(target):
                continue
            name, _, fragment = unquote(target).partition("#")
            base = root if name.startswith("/") else path.parent
            file = (base / name.lstrip("/")).resolve() if name else path
            if not file.exists():
                problems.append(f"{number}: missing file: {target}")
            elif (
                fragment
                and file.suffix == ".md"
                and fragment not in anchors(file.read_text(encoding="utf-8"))
            ):
                problems.append(f"{number}: missing heading: {target}")
    return problems


def comparable(blocks: list[str]) -> list[str]:
    """Drop the text of mermaid blocks. Their number must still match."""
    return ["mermaid" if x.startswith("mermaid") else x for x in blocks]


def check_translations(root: Path) -> list[str]:
    main = root / "README.md"
    if not main.is_file():
        return []
    prose, blocks = split_fences(main.read_text(encoding="utf-8"))
    headings = [HEADING.match(line)[1] for _, line in prose if HEADING.match(line)]
    problems = []
    for other in sorted(root.glob("README.*.md")):
        other_prose, other_blocks = split_fences(other.read_text(encoding="utf-8"))
        other_headings = [
            HEADING.match(line)[1] for _, line in other_prose if HEADING.match(line)
        ]
        if other_headings != headings:
            problems.append(f"{other.name}: headings do not match README.md")
        if comparable(other_blocks) != comparable(blocks):
            problems.append(f"{other.name}: code blocks do not match README.md")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", nargs="?", default=".", type=Path)
    parser.add_argument("--skip", action="append", default=[], metavar="PATH")
    options = parser.parse_args()
    root = options.root.resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {options.root}")

    problems = check_translations(root)
    for path in tracked_files(root):
        name = path.relative_to(root).as_posix()
        if any(name == skip or name.startswith(f"{skip}/") for skip in options.skip):
            continue
        if EXAMPLE_NAME.search(name):
            problems.append(f"{name}: example file name. Rename the file")
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # A binary file.
        for number, line in enumerate(text.splitlines(), 1):
            if PLACEHOLDER.search(line):
                problems.append(f"{name}:{number}: placeholder left in the file")
            if INVISIBLE.search(line):
                problems.append(f"{name}:{number}: invisible character")
        if path.suffix == ".md":
            problems += [f"{name}:{item}" for item in check_links(path, root, text)]

    for problem in problems:
        print(problem, file=sys.stderr)
    print(f"check_docs: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
