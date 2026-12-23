<div align="center">
  <h1>Formosa Humanizer</h1>
  <p>
    <a href="https://github.com/nagameTW/formosa-humanizer/actions/workflows/validate.yml"><img src="https://github.com/nagameTW/formosa-humanizer/actions/workflows/validate.yml/badge.svg" alt="CI"></a>
    <a href="./LICENSE"><img src="https://img.shields.io/github/license/nagameTW/formosa-humanizer?style=flat-square&logo=opensourceinitiative&logoColor=white&color=3DA639" alt="License: MIT"></a>
  </p>
  <p><a href="README.md">繁體中文</a> | English</p>
</div>

Rewrites AI-written Chinese so that it reads like a person in Taiwan wrote it. This is a skill for AI agents. It reworks [blader/humanizer](https://github.com/blader/humanizer) for Taiwan usage and Chinese punctuation, and it finds Mainland China terms in the text. It works in tools that load skills, such as Claude.ai, Claude Desktop, Claude Code and Codex CLI.

![Before and after. The first pair changes Mainland China terms for software, server, video and user to Taiwan terms. The second pair cuts a sentence with stacked hedging down to "the policy may affect the results".](docs/images/before-after.en.svg)

**Safe to try.** The skill is a set of Markdown instructions. It has no hooks or MCP server, and it does not ask the agent to run code. It rewrites the text that you give it and adds no new facts. Your AI service processes the text. Nothing is sent to this project. This page also shows [how to remove it](#update-and-uninstall).

[Install](#install) · [Usage](#usage) · [Patterns](#pattern-overview) · [Limitations](#limitations) · [Update and uninstall](#update-and-uninstall)

## Examples

| Before | After | What changed |
|------|------|------|
| 該軟件通過雲端服務器處理視頻數據，用戶反饋質量顯著提升。 | 這套軟體透過雲端伺服器處理影片資料，使用者回饋品質明顯提升。 | Mainland China terms |
| 或許在某種程度上可以認為，該政策可能會對結果產生某些影響。 | 該政策可能影響結果。 | Stacked hedging |
| 問題從來不是「不完整」。這套工具能真正「賦能」你的團隊，帶來「質」的飛躍。 | 問題不在完整不完整。這套工具能實際幫上團隊，讓成果明顯不一樣。 | Quotation marks for emphasis |
| 這個功能還不穩定,建議先在測試環境驗證.確認沒問題後再上線? | 這個功能還不穩定，建議先在測試環境驗證。確認沒問題後再上線嗎？ | English punctuation |

See [docs/example.md](docs/example.md) for a full article and [PATTERNS.md](PATTERNS.md) for an example of each pattern. Both are in Chinese.

## Why Formosa Humanizer

- **What is different:** The English original has a rule that changes curly quotation marks to straight ones. Translated word for word, that rule breaks the Chinese marks 「」. This version protects Chinese punctuation and lists the words that AI often uses in Chinese. See [docs/design.md](docs/design.md) (in Chinese).
- **Use something else when:** Your text is in English. Use [blader/humanizer](https://github.com/blader/humanizer). For Simplified Chinese, use [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh).

## Install

Pick the one that matches your software. The first one needs no terminal.

### Claude.ai or Claude Desktop

Free and paid plans both work. First, go to Settings > Capabilities and turn on "Code execution and file creation". On Team and Enterprise plans, an admin controls this setting.

1. Download [humanizer-zh-tw.zip](https://github.com/nagameTW/formosa-humanizer/releases/latest/download/humanizer-zh-tw.zip). Do not unzip it.
2. Open [Plugins](https://claude.ai/plugins) in the sidebar, select Add > Upload plugin, and upload the ZIP. If your sidebar still shows Customize, go to Customize > Skills and select "+" > Create skill > Upload a skill.
3. Check that `humanizer-zh-tw` is in the list and turned on.
4. Start a new chat, say 「幫我把這段文字去掉 AI 味」 (remove the AI tone from this text), and paste your text.

Use the link above, not "Download ZIP" on GitHub. The folder in that file does not have the same name as the skill, and Claude rejects it. If the screens look different, follow the [official guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Claude Code plugin

You need Claude Code and Git. Run this in a terminal:

```bash
claude plugin marketplace add nagameTW/formosa-humanizer
claude plugin install humanizer-zh-tw@humanizer-zh-tw
```

Check the install:

```bash
claude plugin list
```

The output includes these lines. Your version can be newer:

```text
  ❯ humanizer-zh-tw@humanizer-zh-tw
    Version: 1.7.0
    Scope: user
    Status: ✔ enabled
```

Restart Claude Code before you use it.

### Skills CLI

Use this for other agents, such as Codex CLI and GitHub Copilot. You need Git and Node.js 22.20 or later.

```bash
npx skills add nagameTW/formosa-humanizer --global
```

The installer asks which agents to use and shows third-party security scan results. Read them before you continue. Then check that `humanizer-zh-tw` is in this list:

```bash
npx skills list --global
```

For a manual install, see [docs/install.md](docs/install.md) (in Chinese). To let an AI agent install it, give the agent [docs/agent-install.md](docs/agent-install.md). The terminal steps were run on Linux. They are not tested on macOS or Windows.

### The three names

| Name | Where it is used |
|---|---|
| Formosa Humanizer | The display name of the project |
| `formosa-humanizer` | The GitHub repo. You use it as the install source |
| `humanizer-zh-tw` | The plugin and the skill. You use it to call, update and remove the skill |

Other projects on GitHub are also called humanizer-zh-tw. Check that the source is `nagameTW/formosa-humanizer`.

## Usage

Plain requests work in every tool, for example 「幫我把這段文字去掉 AI 味：［文字］」 (remove the AI tone from this text).

With the Claude Code plugin, you can also type the command and then your text:

```text
/humanizer-zh-tw:humanizer-zh-tw 該軟件通過雲端服務器處理視頻數據，用戶反饋質量顯著提升。
```

The result is close to the first row of the [examples](#examples). The wording can differ each time.

If you installed the skill in Claude Code with the Skills CLI or by hand, the command is `/humanizer-zh-tw`.

In tools that can edit files, such as Claude Code, you can name a file and the skill edits it. It changes only the prose and leaves code blocks and front matter alone. Back up or commit the file first.

If your chat tool cannot load skills, paste all of [SKILL.md](SKILL.md) into the chat as a prompt. It cannot edit files that way.

To match your own writing style, give it a sample first. See [docs/usage.md](docs/usage.md) (in Chinese).

## Pattern overview

| Group | Patterns |
|------|------|
| Content (1 to 6) | Inflated importance, name-dropping, shallow analysis at the end of a sentence, promotional language, vague sources, formula "challenges and outlook" sections |
| Language and grammar (7 to 13) | AI vocabulary, avoiding 「是」, "not X but Y", groups of three, forced synonyms, false ranges, passive voice and missing subjects |
| Style (14 to 19) | Western dashes, too much bold, lists with inline headings, title case, emoji and decorative headings, wrong quotation marks |
| Communication (20 to 22) | Chat leftovers, knowledge cutoff notes and guesses, flattery |
| Filler and hedging (23 to 33) | Filler phrases, too many qualifiers, generic positive endings, stacked four-character phrases, false authority, signposting, repeated headings, text that describes itself, made-up punchlines, motto formulas, fake candour |
| Chinese only (34 to 38) | Mainland China terms, English punctuation, too many brackets, repeated lines, "for everyone" phrases |
| Rhythm and stance (39 to 41) | Uniform rhythm and layout, labelled emotions and stock images, false balance |
| Punctuation (42 to 44) | Colons and semicolons as connectors, quotation marks for emphasis, too many exclamation marks |
| Tool traces (45 to 46) | Leftovers from AI tools, invented citations and false precision |
| Defensive or vague (47 to 48) | Arguing with nobody, vague relations |
| Wrong reader (49) | Repeating what the reader already knows |

The rules are in [SKILL.md](SKILL.md). The list of Mainland China and Taiwan terms is in [references/zh-cn-glossary.md](references/zh-cn-glossary.md).

## Limitations

- It does not generate content. It rewrites the text that you give it and adds no advice or extra paragraphs.
- It does not promise to pass AI detectors. The goal is text that reads well to people.
- It does not change how your assistant talks in chat. It works only on the text that you give it.
- It does not invent facts. If a sentence needs a detail, it asks you or writes a plain version without the detail.

An AI model follows these rules, so mistakes can still happen. Check facts and numbers before you publish.

## Update and uninstall

**Claude.ai or Claude Desktop.** To update, download the ZIP again and upload it. To uninstall, delete `humanizer-zh-tw` from the same list.

**Claude Code plugin.** Update, then restart Claude Code:

```bash
claude plugin marketplace update humanizer-zh-tw
claude plugin update humanizer-zh-tw@humanizer-zh-tw
```

Uninstall:

```bash
claude plugin uninstall humanizer-zh-tw@humanizer-zh-tw
claude plugin marketplace remove humanizer-zh-tw
```

**Skills CLI.** The first line updates and the second line uninstalls:

```bash
npx skills update humanizer-zh-tw --global
npx skills remove humanizer-zh-tw --global
```

## Version history

See the [latest release](https://github.com/nagameTW/formosa-humanizer/releases/latest) and [CHANGELOG.md](CHANGELOG.md) (in Chinese).

## Contributing

If the skill misses an AI pattern, damages a sentence or does not install, [open an issue](https://github.com/nagameTW/formosa-humanizer/issues/new/choose). English is fine. Read [CONTRIBUTING.md](CONTRIBUTING.md) before you change anything. Report vulnerabilities in private, as described in [SECURITY.md](SECURITY.md).

A star helps other people find this project.

## License and credits

[MIT](LICENSE).

- The pattern list and the method come from [blader/humanizer](https://github.com/blader/humanizer) (MIT).
- [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) is the earlier Simplified Chinese port. Reports in its issues led to many of the fixes here.
- The original source is [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), maintained by [WikiProject AI Cleanup](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup).
- The term list uses the cross-strait appendix of the Ministry of Education's Revised Mandarin Chinese Dictionary and the open data in [g0v/moedict-data-csld](https://github.com/g0v/moedict-data-csld).
