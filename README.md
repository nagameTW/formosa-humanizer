<div align="center">
  <h1>Formosa Humanizer</h1>
  <p>
    <a href="https://github.com/nagameTW/formosa-humanizer/actions/workflows/validate.yml"><img src="https://github.com/nagameTW/formosa-humanizer/actions/workflows/validate.yml/badge.svg" alt="CI"></a>
    <a href="./LICENSE"><img src="https://img.shields.io/github/license/nagameTW/formosa-humanizer?style=flat-square&logo=opensourceinitiative&logoColor=white&color=3DA639" alt="授權：MIT"></a>
  </p>
  <p>繁體中文 | <a href="README.en.md">English</a></p>
</div>

把 AI 寫的中文改得像台灣人寫的。這是給 AI agent 使用的技能（skill），以台灣用語和中文標點重寫 [blader/humanizer](https://github.com/blader/humanizer)，並會找出混進文字裡的中國用語。支援 Claude.ai、Claude Desktop、Claude Code 與 Codex CLI 等能載入技能的環境。

![改寫前後對照。第一組把「軟件、服務器、視頻、用戶」改成「軟體、伺服器、影片、使用者」。第二組把「或許在某種程度上可以認為，該政策可能會對結果產生某些影響」縮成「該政策可能影響結果」。](docs/images/before-after.svg)

**可以放心試用。** 技能是 Markdown 指令，沒有 hook 與 MCP server，也不要求 agent 執行程式。他只改寫交給他的文字，不補原文沒有的事實。文字由你使用的 AI 服務處理，不會傳給本專案。[移除方式](#更新與移除)也寫在本頁。

[安裝](#安裝) · [使用](#使用) · [49 種模式](#49-種模式總覽) · [限制](#這個工具不做什麼) · [更新與移除](#更新與移除)

## 改寫範例

| 改寫前 | 改寫後 |
|------|------|
| 該軟件通過雲端服務器處理視頻數據，用戶反饋質量顯著提升。 | 這套軟體透過雲端伺服器處理影片資料，使用者回饋品質明顯提升。 |
| 或許在某種程度上可以認為，該政策可能會對結果產生某些影響。 | 該政策可能影響結果。 |
| 問題從來不是「不完整」。這套工具能真正「賦能」你的團隊，帶來「質」的飛躍。 | 問題不在完整不完整。這套工具能實際幫上團隊，讓成果明顯不一樣。 |
| 這個功能還不穩定,建議先在測試環境驗證.確認沒問題後再上線? | 這個功能還不穩定，建議先在測試環境驗證。確認沒問題後再上線嗎？ |

一篇完整文章的改寫見 [docs/example.md](docs/example.md)，每種模式的前後對照見 [PATTERNS.md](PATTERNS.md)。

## 選擇理由

- **差異**：英文原版有一條規則，要把彎引號改成直引號。照翻成中文，「」會變成英文引號。本版保護中文標點，並改用中文 AI 文字常見的詞彙。其他差異見 [docs/design.md](docs/design.md)。
- **適合改用其他工具的情況**：英文稿用 [blader/humanizer](https://github.com/blader/humanizer)，簡體中文稿用 [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)。

## 安裝

依使用的軟體選一種。不想用終端機時，選第一種。

### Claude.ai 或 Claude Desktop

免費與付費方案都能使用。先到 Settings > Capabilities，開啟「Code execution and file creation」。Team 與 Enterprise 方案由管理員設定。

1. 下載 [humanizer-zh-tw.zip](https://github.com/nagameTW/formosa-humanizer/releases/latest/download/humanizer-zh-tw.zip)，不用解壓縮。
2. 在側邊欄開啟 [Plugins](https://claude.ai/plugins)，選 Add > Upload plugin，上傳這個 ZIP。側邊欄仍顯示 Customize 時，改到 Customize > Skills，選「+」> Create skill > Upload a skill。
3. 確認清單中有 `humanizer-zh-tw`，並已開啟。
4. 開新對話，說「幫我把這段文字去掉 AI 味」再貼上文字。

請用上方連結下載，不要用 GitHub 的「Download ZIP」。後者解開的資料夾名稱與技能名稱不同，Claude 不接受。畫面有變動時，以[官方說明](https://support.claude.com/en/articles/12512180-use-skills-in-claude)為準。

### Claude Code 外掛

需要 Claude Code 與 Git。在終端機執行：

```bash
claude plugin marketplace add nagameTW/formosa-humanizer
claude plugin install humanizer-zh-tw@humanizer-zh-tw
```

確認安裝成功：

```bash
claude plugin list
```

輸出應包含下列內容，版本可能較新：

```text
  ❯ humanizer-zh-tw@humanizer-zh-tw
    Version: 1.7.1
    Scope: user
    Status: ✔ enabled
```

重新啟動 Claude Code 後即可使用。

### Skills CLI

適合 Codex CLI、GitHub Copilot 等其他 agent，需要 Git 與 Node.js 22.20 以上。

```bash
npx skills add nagameTW/formosa-humanizer --global
```

安裝時會詢問要裝到哪些 agent，並顯示第三方的安全掃描結果，讀過再決定是否繼續。安裝後用下列指令確認，清單中應有 `humanizer-zh-tw`：

```bash
npx skills list --global
```

手動安裝見 [docs/install.md](docs/install.md)。要請 AI agent 代為安裝時，把 [docs/agent-install.md](docs/agent-install.md) 交給他。終端機的安裝步驟在 Linux 執行過，macOS 與 Windows 尚未測試。

### 三個名稱

| 名稱 | 用在哪裡 |
|---|---|
| Formosa Humanizer | 專案的顯示名稱 |
| `formosa-humanizer` | GitHub repo 的名稱，安裝時用來指定來源 |
| `humanizer-zh-tw` | 外掛與技能的名稱，安裝後用來呼叫、更新與移除 |

GitHub 上有其他專案也叫 humanizer-zh-tw，安裝時請確認來源是 `nagameTW/formosa-humanizer`。

## 使用

每個環境都可以用自然語言，例如「幫我把這段文字去掉 AI 味：［文字］」。

在 Claude Code 外掛中，也可以輸入呼叫指令，後面接要處理的文字：

```text
/humanizer-zh-tw:humanizer-zh-tw 該軟件通過雲端服務器處理視頻數據，用戶反饋質量顯著提升。
```

結果會接近[改寫範例](#改寫範例)的第一列，用字每次可能略有不同。

以 Skills CLI 或手動安裝到 Claude Code 時，呼叫指令是 `/humanizer-zh-tw`。

在 Claude Code 這類能修改檔案的環境，指向檔案時，他會直接修改該檔案，只動散文，程式碼區塊和 frontmatter 不碰。例如「幫我把 docs/announcement.md 去 AI 味」。修改前請先備份或 commit。

其他聊天介面不能載入技能時，可以把 [SKILL.md](SKILL.md) 整份貼進對話當提示詞，但無法直接修改檔案。

若要貼近自己的文風，先提供寫作範本，見 [docs/usage.md](docs/usage.md)。

## 49 種模式總覽

| 分類 | 模式 |
|------|------|
| 內容（1 到 6） | 誇大意義、堆疊知名度、尾綴式膚淺分析、宣傳語言、模糊歸因、公式化「挑戰與展望」段落 |
| 語言與語法（7 到 13） | AI 詞彙、迴避「是」、否定式排比與尾綴否定、三段式法則、刻意換詞、虛假範圍、被動語態與無主詞句 |
| 風格（14 到 19） | 西式破折號、粗體濫用、內嵌標題列表、英文標題大小寫、表情符號與裝飾性標題、引號錯誤 |
| 溝通（20 到 22） | 聊天協作痕跡、知識截止免責與投機補白、諂媚語氣 |
| 填充與迴避（23 到 33） | 填充片語、過度限定、通用正面結論、四字格堆疊、假權威套語、路標式宣告、標題後贅句、差異敘事與文件自述、人造金句、格言公式、假坦率開場 |
| 中文專屬（34 到 38） | 中國用語混入、標點西化、括號補充濫用、連續重複行、萬用受眾套語 |
| 節奏與立場（39 到 41） | 節奏與版面均勻化、情感貼標籤與罐頭意象、假平衡騎牆 |
| 標點（42 到 44） | 冒號與分號當萬用連接詞、引號當強調工具、驚嘆號連發 |
| 工具痕跡（45 到 46） | AI 工具殘留物（utm 參數、引用殘碼、佔位符）、幻覺引用與假精確 |
| 防禦與含糊（47 到 48） | 跟不存在的人爭論、模糊關聯 |
| 寫給錯的讀者（49） | 回覆時重講對方已知的事 |

偵測要點在 [SKILL.md](SKILL.md)，中國用語對照表在 [references/zh-cn-glossary.md](references/zh-cn-glossary.md)。

## 這個工具不做什麼

- 不生成內容。他只改寫你交給他的文字，不擴寫，不補建議，也不多生一段。
- 不保證能通過 AI 偵測器。目標是讓人讀起來自然，不針對 GPTZero、朱雀這類統計式偵測器。上游專案的立場相同。
- 不改變聊天助理的口氣。他只處理交給他的文字，安裝後 AI 的聊天語氣不變。
- 不捏造內容。原文沒有的事實不會加入。若句子需要具體細節，他會詢問，或寫成不含細節的平實版本。

這些規則由 AI 模型執行，結果仍可能出錯。對外使用前，請核對事實與數字。

## 更新與移除

**Claude.ai 或 Claude Desktop。** 更新時重新下載 ZIP 並上傳。移除時在同一份清單刪除 `humanizer-zh-tw`。

**Claude Code 外掛。** 更新後重新啟動 Claude Code：

```bash
claude plugin marketplace update humanizer-zh-tw
claude plugin update humanizer-zh-tw@humanizer-zh-tw
```

移除：

```bash
claude plugin uninstall humanizer-zh-tw@humanizer-zh-tw
claude plugin marketplace remove humanizer-zh-tw
```

**Skills CLI。** 第一行更新，第二行移除：

```bash
npx skills update humanizer-zh-tw --global
npx skills remove humanizer-zh-tw --global
```

## 版本歷史

- **1.7.1**（2026-12-23）：目前版本。各版的變更見 [CHANGELOG.md](CHANGELOG.md)。

## 參與貢獻

遇到沒抓到的 AI 痕跡、改壞的句子或安裝問題，請[開 issue](https://github.com/nagameTW/formosa-humanizer/issues/new/choose)。要修改內容時，先讀 [CONTRIBUTING.md](CONTRIBUTING.md)。漏洞請照 [SECURITY.md](SECURITY.md) 私下回報。

覺得有用的話，給個星星能讓更多人找到這個專案。

## 授權與致謝

[MIT 授權](LICENSE)。

- 模式目錄與方法論來自 [blader/humanizer](https://github.com/blader/humanizer)（MIT）。
- 簡體中文移植的先行者 [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)。該專案 issue 區的社群回報，是本版許多在地化修正的依據。
- 原始資料來源：[Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)，由 [WikiProject AI Cleanup](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup) 維護。
- 中國用語對照參考教育部《重訂國語辭典》「大陸地區語詞對照表」附錄，以及 [g0v/moedict-data-csld](https://github.com/g0v/moedict-data-csld) 的兩岸差異詞語開放資料。
