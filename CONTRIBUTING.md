# 參與貢獻

歡迎回報沒抓到的 AI 痕跡、改壞的句子、安裝問題，以及小型修正。改動較大時，請先開 issue 討論，避免做完才發現不在範圍內。

本專案由一人在業餘時間維護，會盡力回覆。Issues and pull requests in English are welcome.

## 執行檢查

需要 Python 3.9 以上、Git、Node.js、`zip` 與 `shellcheck`。已安裝 Claude Code 時，也會檢查外掛格式。

```bash
git clone https://github.com/nagameTW/formosa-humanizer.git
cd formosa-humanizer
./scripts/check.sh
```

CI 執行同一支腳本。本機缺少的工具會略過，並列出名稱。

## 修改內容

- 一個 PR 只做一件事。
- 新增或修改模式時，`SKILL.md`、`PATTERNS.md` 與 README 要一起更新。完整規則見 [AGENTS.md](AGENTS.md#維護契約改東西前先讀)。
- 修改 `README.md` 時，同步修改 `README.en.md`。兩份的程式碼區塊必須相同。
- 使用者會注意到的變更，在 `CHANGELOG.md` 的 `[Unreleased]` 加一行。

## Commit 與分支

commit 訊息照 [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/)，例如 `fix: 修正模式 35 的範例`。分支命名為 `<type>/<topic>`，例如 `fix/pattern-35`。

## 使用 AI 工具

可以使用 AI 工具，但送出的人要對內容負責。

- 在 PR 或 issue 寫明使用的工具與範圍。只修錯字不需要寫。
- 用自己的話說明改了什麼，不把 AI 的回覆貼進討論。
- 自己執行檢查，並寫出結果。
- 不讓 agent 或 bot 自行開 issue、PR 或留言。

不符合上述要求的 issue 或 PR，可能不經完整審查就關閉。

## 回報漏洞

見 [SECURITY.md](SECURITY.md)，不要開公開的 issue。
