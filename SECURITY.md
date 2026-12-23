# 安全政策

## 回報漏洞

請用[私下回報表單](https://github.com/nagameTW/formosa-humanizer/security/advisories/new)，不要開公開的 issue。中文或英文都可以。

請寫出：

- 版本或 commit，以及使用的 agent 與模型
- 重現的步驟與輸入的文字，私人資訊請先移除
- 攻擊者能藉此做到什麼

本專案由一人在業餘時間維護，會盡力處理，但不保證回覆時間。修正與公開的時間會先與回報者討論。

## 支援的版本

只修正最新的 release。

## 範圍

本專案是給 AI agent 讀的 Markdown 指令。技能沒有 hook 與 MCP server，也不要求 agent 執行程式。`scripts/` 只供開發時檢查與打包。

下列問題請回報：

- 待改寫的文字夾帶指令，讓 agent 讀檔、連網或執行指令。`SKILL.md` 要求 agent 把稿件當成資料，但這只是寫給模型的指示，無法保證每次都擋下
- release 的 ZIP 或 workflow 遭到竄改

處理來源不明的稿件時，請保留 agent 的權限確認。模型服務與 agent 軟體本身的漏洞，請回報給該產品的廠商。

## English

Please report vulnerabilities in private with [this form](https://github.com/nagameTW/formosa-humanizer/security/advisories/new), not in a public issue. English is fine. Only the latest release gets fixes. One person maintains this project, so replies are best effort.
