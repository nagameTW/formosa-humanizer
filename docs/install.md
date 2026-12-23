# 安裝細節

[README](../README.md#安裝) 列出三種常用的安裝方式。本頁補充 Skills CLI 的行為、固定版本與手動安裝。更新與移除見 [README](../README.md#更新與移除)。

## Skills CLI

```bash
npx skills add nagameTW/formosa-humanizer --global
```

`skills` 會找出已安裝的 agent（Claude Code、GitHub Copilot 等），並裝進每一個。安裝前先執行一次第三方安全掃描。檔案放在 `~/.agents/skills/`，各 agent 共用同一份。

若不加 `--global`，技能裝在目前的專案。可以隨專案 commit，讓協作者使用。

## 固定版本

README 的指令安裝目前的 `main`，之後可以用更新指令取得新版。若要固定在某個 [release](https://github.com/nagameTW/formosa-humanizer/releases)，在來源後方加上 tag。固定後不會自動更新：

```bash
claude plugin install humanizer-zh-tw --marketplace 'nagameTW/formosa-humanizer#v1.7.1'
npx skills add 'nagameTW/formosa-humanizer#v1.7.1' --global
```

第一行用於 Claude Code 外掛，第二行用於 Skills CLI，擇一執行。外掛要換版本時，先執行 `claude plugin marketplace remove humanizer-zh-tw`，再用新的 tag 安裝。

## 手動安裝

若不使用 `skills` CLI，把整個 repo clone 到 agent 放技能的目錄。以 Claude Code 為例：

```bash
git clone https://github.com/nagameTW/formosa-humanizer.git ~/.claude/skills/humanizer-zh-tw
```

其他 agent 改用各自的技能目錄。

請 clone 整個 repo。若只複製 `SKILL.md`，`PATTERNS.md` 與 `references/` 不會一起過去，`SKILL.md` 內的連結會失效。裝好後，重新啟動 agent 或重新載入技能。在 Claude Code 以 `/humanizer-zh-tw` 呼叫。

更新：

```bash
git -C ~/.claude/skills/humanizer-zh-tw pull --ff-only
```

移除時，刪除 `~/.claude/skills/humanizer-zh-tw` 資料夾。
