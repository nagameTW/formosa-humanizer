# Install Formosa Humanizer with a coding agent

You are installing Formosa Humanizer for your user. It is a skill that rewrites AI-written Chinese in natural Taiwan usage. The plugin and the skill are both named `humanizer-zh-tw`.

- Source: <https://github.com/nagameTW/formosa-humanizer>, MIT license.
- Version: `v1.7.1`. Do not install from the default branch.
- It needs no settings, account or key.

Use route A if your user wants the skill in Claude Code. Use route B for another agent. Do not use both for the same agent.

| Route | What it changes |
|---|---|
| A. Claude Code plugin | Plugin files under `~/.claude/plugins/` and the plugin entries in `~/.claude/settings.json` |
| B. Skills CLI | `~/.agents/skills/humanizer-zh-tw`, `~/.agents/.skill-lock.json`, a link in the skill folder of the agent if it needs one, and the npm cache |

## Rules

- Show the user each command that changes the system before you run it. Both routes install for the whole user account, so ask first.
- Stop and ask before you delete or overwrite data, use `sudo`, or install a missing requirement.
- Keep permission prompts and sandboxing on.
- If a step still fails after one retry, stop. Report the step and the full error text.

## 1. Check the requirements

Route A:

```bash
git --version && claude --version
```

Route B:

```bash
git --version && node --version
```

Expected: exit code 0. Route A was tested with Claude Code 2.1.354. Route B needs Node.js 22.20 or later. If a tool is missing or too old, stop and tell the user.

## 2. Look for an existing install

Route A:

```bash
claude plugin list
```

Route B:

```bash
npx --yes skills@1.12.2 list --global
```

If `humanizer-zh-tw` is not in the list, continue. If it is there, tell the user the source and the version, and ask before you replace it. Other projects use the same skill name. To change the version, follow "Update" below.

## 3. Install

Route A:

```bash
claude plugin install humanizer-zh-tw --marketplace 'nagameTW/formosa-humanizer#v1.7.1'
```

Expected: `Successfully installed plugin: humanizer-zh-tw@humanizer-zh-tw (scope: user)`. A second run prints `already installed`.

Route B. Replace `codex` with the name of the agent. Always keep `--agent`. Without it, `--yes` can create folders for many agents that the user does not have.

```bash
npx --yes skills@1.12.2 add 'nagameTW/formosa-humanizer#v1.7.1' --global --agent codex --yes
```

Expected: `Installed 1 skill`. The command prints third-party security scan results and does not wait for an answer. Show the results to the user. If the user does not accept them, follow "Uninstall".

## 4. Verify

Route A:

```bash
claude plugin list
```

Expected output includes:

```text
  ❯ humanizer-zh-tw@humanizer-zh-tw
    Version: 1.7.1
    Scope: user
    Status: ✔ enabled
```

Route B:

```bash
grep 'version:' ~/.agents/skills/humanizer-zh-tw/SKILL.md
```

Expected output:

```text
  version: "1.7.1"
```

## 5. Report

Tell the user the version, the route, the files you changed and the output of step 4. Then tell them to restart the agent and how to call the skill:

- Claude Code plugin: `/humanizer-zh-tw:humanizer-zh-tw` and then the text.
- Other agents: ask in plain words, for example 「幫我把這段文字去掉 AI 味」, and paste the text.

## Update

Read the newest version of this file first. It names the new version tag.

- Route A: a pinned version does not update by itself. Run the uninstall commands for route A, then step 3.
- Route B: run step 3 again. It replaces the installed files.

## Uninstall

Route A:

```bash
claude plugin uninstall humanizer-zh-tw@humanizer-zh-tw
claude plugin marketplace remove humanizer-zh-tw
```

Route B:

```bash
npx --yes skills@1.12.2 remove humanizer-zh-tw --global --yes
```

This removes the skill. It keeps the text files that the user edited with the skill.
