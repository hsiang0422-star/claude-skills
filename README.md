# claude-skills

國立臺南特殊教育學校總務處主任（hsiang0422-star）存放 Claude 專用技能的儲存庫。每個技能是獨立資料夾，技能說明在各自的 `SKILL.md`。

## 技能清單

| 技能 | 用途 | 來源 |
| --- | --- | --- |
| [markitdown-safe](./markitdown-safe) | DOCX/XLSX/PDF 離線轉 Markdown；Linux 網路封鎖、PDF 獨立限額模式、外掛停用，保留來源 | [Microsoft MarkItDown](https://github.com/microsoft/markitdown)，MIT；獨立安全包裝 |
| [codegraph](./codegraph) | 本機程式碼關聯、呼叫鏈與變更影響分析；安全操作技能，需另有經核准的 CodeGraph CLI／MCP | [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)，MIT，見 `codegraph/LICENSE` |
| [hallmark](./hallmark) | 網站與新頁面設計技能，讓成品看起來經過設計，而不是 AI 生成的樣子 | [nutlope/hallmark](https://github.com/nutlope/hallmark)，授權見 `hallmark/LICENSE` |
| [handraw-style](./handraw-style) | 手繪風格技能套件，包含 365 種畫風、排版圖型與配色，以及 23 個子技能 | [yang0/handraw-style](https://github.com/yang0/handraw-style)，MIT 授權（附署名要求），見 `handraw-style/LICENSE` |
| [speak-human-tw](./speak-human-tw) | 繁體中文去 AI 味改寫技能：抓出 AI 寫作痕跡、校正中國用語與半形標點，改寫成像真人寫的文字 | [Raymondhou0917/speak-human-tw](https://github.com/Raymondhou0917/speak-human-tw)，MIT 授權，見 `speak-human-tw/LICENSE` |
| [security-audit](./security-audit) | 程式碼與網站安全稽核技能，以多階段流程找出可驗證的漏洞並提供修正建議 | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill)，MIT 授權，見 `security-audit/LICENSE` |
| [dashi-ppt](./dashi-ppt) | 製作 PPT、演示文稿與匯報材料，產生可離線開啟的 HTML 簡報，並可匯出 PPTX / PDF | [chuspeeism/dashi-ppt-skill](https://github.com/chuspeeism/dashi-ppt-skill)，GNU AGPL-3.0，見 `dashi-ppt/LICENSE` |
| [faster-whisper](./faster-whisper) | 把會議錄音、課程或訪談音檔轉成逐字稿（txt）或字幕（srt） | 原創，使用 [faster-whisper](https://github.com/SYSTRAN/faster-whisper) 套件 |
| [ppt-master](./ppt-master) | 把文件或主題製作成可編輯的原生 PowerPoint，支援動畫、圖表、音訊旁白與自訂 .pptx 範本 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)，MIT 授權，見 `ppt-master/LICENSE` |
| [taste-skill](./taste-skill) | 網站與 App 畫面設計技能（安裝名稱 design-taste-frontend），提供美術方向與參考圖，並以瀏覽器檢查成品，避免制式的 AI 生成頁面 | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)，MIT 授權，見 `taste-skill/LICENSE` |
| [video-shotcraft](./video-shotcraft) | 用 Remotion 製作電影感產品宣傳影片，內含 124 張鏡頭配方卡、完整模板與音效工具；另含可選的社群發布腳本（需使用者明確要求） | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)，Apache-2.0 授權，見 `video-shotcraft/LICENSE` |
| [hyperframes](./hyperframes) | 用 HTML 與動畫製作 MP4 影片的主要技能，製作、編輯與渲染影片都從這裡開始 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，Apache-2.0 授權，各資料夾內保留 `LICENSE` |
| [hyperframes-cli](./hyperframes-cli) | HyperFrames 命令列工具的各項操作：建立專案、檢查、預覽與渲染 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，Apache-2.0 授權，各資料夾內保留 `LICENSE` |
| [hyperframes-registry](./hyperframes-registry) | 約 450 個可直接取用的 HyperFrames 區塊與元件（轉場、版型等） | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，Apache-2.0 授權，各資料夾內保留 `LICENSE` |
| [media-use](./media-use) | 為 HyperFrames 影片取得音樂、音效、圖片、圖示、標誌與旁白 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，Apache-2.0 授權，各資料夾內保留 `LICENSE` |
| [reverse-any-video](./reverse-any-video) | 把任一影片還原成可編輯的 HyperFrames 專案 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，Apache-2.0 授權，各資料夾內保留 `LICENSE` |
| [remotion-to-hyperframes](./remotion-to-hyperframes) | 把既有的 Remotion 影片程式或素材移入 HyperFrames，並逐格比對原始影片 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，Apache-2.0 授權，各資料夾內保留 `LICENSE` |
| [slideshow](./slideshow) | 製作可現場簡報的 HyperFrames 投影片，含分段揭露與互動熱點 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，Apache-2.0 授權，各資料夾內保留 `LICENSE` |
| [figma](./figma) | 把 Figma 內容（素材、品牌色票、元件、分鏡）帶入 HyperFrames 影片 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，Apache-2.0 授權，各資料夾內保留 `LICENSE` |
| [style-sampling](./style-sampling) | 依既有影片風格（如 Collage 或 Finance Explainer）製作新一集 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，Apache-2.0 授權，各資料夾內保留 `LICENSE` |
| [univer-cli](./univer-cli) | 用 Univer CLI 直接讀寫試算表、文件、簡報與 .univer 檔，支援匯入匯出、驗證與截圖。需先安裝 `npm install -g univer-cli` | [dream-num/skills](https://github.com/dream-num/skills)，Apache-2.0 授權，見 `univer-cli/LICENSE` |
| [agent-reach](./agent-reach) | 讓 AI 讀取與搜尋 X、Reddit、YouTube、B站、小紅書、GitHub、V2EX 等平台（只讀，不發文、不替使用者登入）。需先依下方步驟安裝 Agent Reach 程式 | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)，MIT 授權，見 `agent-reach/LICENSE` |
| [paperclip-board](./paperclip-board) | 以董事身分用中文管理 Paperclip 的 AI 員工團隊：設目標、看任務、審核、看成本。需先安裝 Paperclip 應用程式（見下方） | [paperclipai/paperclip](https://github.com/paperclipai/paperclip)，MIT 授權，見 `paperclip-board/LICENSE` |
| [hindsight-local](./hindsight-local) | 本機 AI 長期記憶：記住偏好、任務經驗與做法結果，任務前自動回想（需先設定 `uvx hindsight-embed configure`，並填入自己的 LLM 金鑰） | [vectorize-io/hindsight](https://github.com/vectorize-io/hindsight)，MIT 授權，見 `hindsight-local/LICENSE` |
| [moneyprinterturbo](./moneyprinterturbo) | 安裝、啟動與更新 MoneyPrinterTurbo（一鍵生成短影音：給主題就自動寫腳本、配素材、配音、上字幕），含 Mac 與 Windows 安裝腳本 | 原創，用於安裝 [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)（MIT 授權，本儲存庫不含其程式碼） |
| [meeting-signin](./meeting-signin) | 會議電子簽到網頁：與會者用手機手寫簽名，簽名圖檔與簽到名冊自動存進自己的 Google 雲端硬碟與試算表（Google Apps Script，與會者免登入），並產生簽到 QR Code；試算表可一鍵匯出含簽名的 Excel 與 PDF 簽到表。[手機試用頁](https://raw.githack.com/hsiang0422-star/claude-skills/main/meeting-signin/demo/index.html) | 原創 |
| [cli-a2a](./cli-a2a) | 從命令列與 OmniRoute A2A 伺服器互動，送出任務、查看技能執行紀錄，測試 JSON-RPC 2.0 協定 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-a2a/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-backup-sync](./cli-backup-sync) | 從命令列備份與還原 OmniRoute 資料，並同步到雲端儲存 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-backup-sync/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-batches](./cli-batches) | 從命令列提交與監控批次推論工作，管理批次檔案與結果 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-batches/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-chat](./cli-chat) | 從命令列送出聊天請求、串流回應或進入互動式對話 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-chat/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-compression](./cli-compression) | 從命令列設定並測試提示詞壓縮（RTK 過濾器、Caveman 規則） | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-compression/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-contexts](./cli-contexts) | 從命令列管理上下文工程設定、RTK 過濾器組與對話工作階段 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-contexts/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-cost-usage](./cli-cost-usage) | 從命令列查看費用、token 用量與呼叫紀錄，並匯出報表 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-cost-usage/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-eval](./cli-eval) | 從命令列建立與執行評估套件、比較模型表現並查看計分卡 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-eval/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-health](./cli-health) | 從命令列檢查伺服器健康狀態與即時指標 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-health/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-keys](./cli-keys) | 從命令列建立、列出、輪替與撤銷 OmniRoute API 金鑰 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-keys/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-mcp](./cli-mcp) | 從命令列查看 MCP 伺服器狀態、註冊工具與稽核紀錄 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-mcp/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-models](./cli-models) | 從命令列查詢可用模型、模型別名與完整模型目錄 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-models/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-plugins-skills](./cli-plugins-skills) | 從命令列管理 Omni 技能、外掛與持久記憶 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-plugins-skills/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-policy-audit](./cli-policy-audit) | 從命令列查看稽核紀錄、存取政策與請求歷史，支援合規查核 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-policy-audit/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-providers](./cli-providers) | 從命令列管理服務商連線、測試、驗證與金鑰輪替 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-providers/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-resilience](./cli-resilience) | 從命令列查看與重設斷路器狀態、連線冷卻與配額限制 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-resilience/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-routing](./cli-routing) | 從命令列建立、更新與刪除路由組合，測試策略與備援鏈 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-routing/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-serve](./cli-serve) | 從命令列啟動、停止與重新啟動 OmniRoute 伺服器，管理常駐模式與連接埠 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-serve/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-setup](./cli-setup) | 從命令列執行初始設定、管理全域設定與環境變數、檢查更新 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-setup/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-skill-collector](./cli-skill-collector) | 偵測已安裝的命令列開發工具，搜尋 GitHub 上的代理技能並安裝到這些工具 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-skill-collector/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [cli-tunnel](./cli-tunnel) | 從命令列啟動與停止 ngrok、Cloudflare 等通道並測試外部連線 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `cli-tunnel/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [config-codex-cli](./config-codex-cli) | 引導在任何電腦上設定 OpenAI Codex CLI，以 OmniRoute 作為相容後端 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `config-codex-cli/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-agents-a2a](./omni-agents-a2a) | 透過 JSON-RPC 2.0 代理對代理協定與 OmniRoute 互動，內含 6 項內建技能 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-agents-a2a/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-api-keys](./omni-api-keys) | 建立、列出、輪替與撤銷 API 金鑰，設定權限範圍、花費上限與有效期限 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-api-keys/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-auth](./omni-auth) | 管理 API 金鑰驗證與工作階段權杖，為 REST 存取的起點 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-auth/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-budget](./omni-budget) | 設定每把金鑰或全域的花費上限、token 配額與速率限制 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-budget/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-cache](./omni-cache) | 管理 LLM 回應快取，包括統計、清除、TTL 與語意相似度門檻 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-cache/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-cli-tools](./omni-cli-tools) | 管理透過 API 提供的命令列工具整合與外掛 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-cli-tools/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-combos-routing](./omni-combos-routing) | 建立與管理 19 種路由策略的組合，設定備援鏈並查看組合指標 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-combos-routing/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-compression](./omni-compression) | 設定 RTK、Caveman 與堆疊式提示詞壓縮，管理語言套件與自訂規則 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-compression/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-context-rtk](./omni-context-rtk) | 設定 RTK 過濾器、上下文工程規則與上下文接力，測試壓縮效果 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-context-rtk/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-db-backups](./omni-db-backups) | 觸發系統備份、從備份檔還原，並管理 SQLite 資料庫 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-db-backups/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-github-skills](./omni-github-skills) | 搜尋、評分、掃描並匯入 GitHub 上含 SKILL.md 等檔案的代理技能 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-github-skills/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-inference](./omni-inference) | OpenAI 相容的推論端點，包括對話、嵌入、圖片、語音、審查、重排序與 Responses API | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-inference/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-mcp](./omni-mcp) | 連接 OmniRoute MCP 伺服器（110 項工具，支援 SSE、stdio 與 HTTP） | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-mcp/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-models](./omni-models) | 查詢所有已設定服務商的可用模型、解析模型別名 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-models/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-providers](./omni-providers) | 透過 REST API 管理服務商連線、API 金鑰、OAuth 流程與連線測試 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-providers/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-proxies](./omni-proxies) | 為上游服務商請求設定 HTTP、HTTPS 或 SOCKS 代理與輪替規則 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-proxies/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-resilience](./omni-resilience) | 監控服務商健康、斷路器狀態、延遲指標與預算警示 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-resilience/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-settings](./omni-settings) | 讀取與更新全域設定，如系統提示詞、思考預算、IP 過濾與登入要求 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-settings/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-sync-cloud](./omni-sync-cloud) | 把設定與服務商連線同步到雲端儲存，或從雲端還原 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-sync-cloud/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-tunnels](./omni-tunnels) | 建立安全通道（ngrok、Cloudflare 等），讓 OmniRoute 可被外部或遠端代理存取 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-tunnels/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-usage-logs](./omni-usage-logs) | 查看詳細呼叫紀錄與用量分析，依服務商、模型、時間與費用篩選並匯出 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-usage-logs/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-version-manager](./omni-version-manager) | 安裝、啟動、停止與更新內嵌服務（9Router、CLIProxyAPI）並查看狀態與日誌 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-version-manager/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [omni-webhooks](./omni-webhooks) | 註冊、測試與移除 Webhook，訂閱請求完成、失敗與配額超限等事件 | [diegosouzapw/OmniRoute](https://github.com/diegosouzapw/OmniRoute)，MIT 授權，見 `omni-webhooks/LICENSE`；需先安裝並啟動 OmniRoute 伺服器 |
| [ponytail](./ponytail) | 外部代理技能，強調先判斷任務是否真的需要，再選擇能用的最簡方案 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)，MIT 授權，由 OmniRoute 收錄，見 `ponytail/LICENSE` |
| [new-skill-intake](./new-skill-intake) | 收錄新技能的流程：辨識截圖或連結、授權與 AI 安全檢查、判斷可用於 Claude 雲端或 OpenAI Codex，收錄到本儲存庫並分類到行政工具箱技能站 | 原創 |
| [find-skills](./find-skills) | 協助搜尋與安裝代理技能：依需求以 `npx skills find` 搜尋，並提醒先檢視來源與安裝數。注意：範例含 `-g -y`，會全域安裝且略過確認，使用前請先確認 | [vercel-labs/skills](https://github.com/vercel-labs/skills)，MIT 授權（Vercel, Inc.），見 `find-skills/LICENSE`；需先安裝 Node.js 與 skills CLI |
| [grill-me](./grill-me) | 以「不斷追問」的方式訪談，把計畫或設計琢磨清楚（叫用後會呼叫 grilling 技能）。需與 grilling 一起安裝 | [mattpocock/skills](https://github.com/mattpocock/skills)，MIT 授權（Matt Pocock），見 `grill-me/LICENSE`；無前置程式 |
| [grilling](./grilling) | 針對計畫、決策或想法進行連續追問，直到雙方理解一致，並以設計樹的方式逐輪提問 | [mattpocock/skills](https://github.com/mattpocock/skills)，MIT 授權（Matt Pocock），見 `grilling/LICENSE`；無前置程式 |
| [grill-with-docs](./grill-with-docs) | 追問式訪談，同時對照既有領域模型並更新 CONTEXT／GLOSSARY 與 ADR 文件（需與 grilling、domain-modeling 一起安裝）。會在專案中寫入文件，使用前請確認位置 | [mattpocock/skills](https://github.com/mattpocock/skills)，MIT 授權（Matt Pocock），見 `grill-with-docs/LICENSE`；無前置程式 |
| [domain-modeling](./domain-modeling) | 建立與修正專案的領域模型：統一用語、撰寫 GLOSSARY.md 與 ADR 架構決策紀錄（grill-with-docs 的依賴技能） | [mattpocock/skills](https://github.com/mattpocock/skills)，MIT 授權（Matt Pocock），見 `domain-modeling/LICENSE`；無前置程式 |
| [improve-codebase-architecture](./improve-codebase-architecture) | 掃描程式碼找出可深化的模組（把淺層模組改為深層），產生視覺化 HTML 報告，再透過追問決定要改哪一項（依賴 codebase-design、grilling、domain-modeling） | [mattpocock/skills](https://github.com/mattpocock/skills)，MIT 授權（Matt Pocock），見 `improve-codebase-architecture/LICENSE`；報告會載入 Tailwind 與 Mermaid 的 CDN，並寫入系統暫存資料夾 |
| [codebase-design](./codebase-design) | 深層模組的共用詞彙與原則（module、interface、seam、adapter 等），供架構與介面設計技能使用 | [mattpocock/skills](https://github.com/mattpocock/skills)，MIT 授權（Matt Pocock），見 `codebase-design/LICENSE`；無前置程式 |
| [handoff](./handoff) | 把目前的對話整理成交接文件，讓新的代理接續工作；文件寫入系統暫存資料夾。注意：摘要可能含公文或個資，使用前請檢查 | [mattpocock/skills](https://github.com/mattpocock/skills)，MIT 授權（Matt Pocock），見 `handoff/LICENSE`；無前置程式 |
| [higgsfield-brandkit](./higgsfield-brandkit) | 建立品牌套件（色彩、字體、標誌等視覺規範）並產出可用素材 | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)，MIT 授權（Higgsfield AI），見 `higgsfield-brandkit/LICENSE`；需先安裝 Higgsfield CLI 並登入，生成內容會消耗點數 |
| [higgsfield-faceless-video](./higgsfield-faceless-video) | 製作不露臉的旁白式短影片，包含腳本、畫面與配音規劃 | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)，MIT 授權（Higgsfield AI），見 `higgsfield-faceless-video/LICENSE`；需先安裝 Higgsfield CLI 並登入，生成內容會消耗點數 |
| [higgsfield-generate](./higgsfield-generate) | 透過 Higgsfield CLI 生成圖片與影片，為其他 Higgsfield 技能的基礎 | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)，MIT 授權（Higgsfield AI），見 `higgsfield-generate/LICENSE`；需先安裝 Higgsfield CLI 並登入，生成內容會消耗點數 |
| [higgsfield-marketplace-cards](./higgsfield-marketplace-cards) | 製作電商平台的商品卡片圖與文案素材 | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)，MIT 授權（Higgsfield AI），見 `higgsfield-marketplace-cards/LICENSE`；需先安裝 Higgsfield CLI 並登入，生成內容會消耗點數 |
| [higgsfield-product-photoshoot](./higgsfield-product-photoshoot) | 把商品照片轉成棚拍風格的商品攝影圖 | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)，MIT 授權（Higgsfield AI），見 `higgsfield-product-photoshoot/LICENSE`；需先安裝 Higgsfield CLI 並登入，生成內容會消耗點數 |
| [higgsfield-soul-id](./higgsfield-soul-id) | 訓練專屬角色（Soul ID），之後可在生成圖片時保持同一人物外觀 | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)，MIT 授權（Higgsfield AI），見 `higgsfield-soul-id/LICENSE`；需先安裝 Higgsfield CLI 並登入，生成內容會消耗點數 |
| [higgsfield-video-explainer](./higgsfield-video-explainer) | 舊版解說影片技能的相容入口，供既有流程延續使用；新的一般解說影片請用其他技能 | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)，MIT 授權（Higgsfield AI），見 `higgsfield-video-explainer/LICENSE`；需先安裝 Higgsfield CLI 並登入，生成內容會消耗點數 |
| [higgsfield-websites](./higgsfield-websites) | 透過 Higgsfield CLI 建置、編輯並部署網站、網頁應用與小遊戲（含遊戲美術素材） | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)，MIT 授權（Higgsfield AI），見 `higgsfield-websites/LICENSE`；需先安裝 Higgsfield CLI 並登入，生成內容會消耗點數 |
| [higgsfield-youtube-thumbnail](./higgsfield-youtube-thumbnail) | 製作 YouTube 影片縮圖，依標題與主題生成圖片 | [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)，MIT 授權（Higgsfield AI），見 `higgsfield-youtube-thumbnail/LICENSE`；需先安裝 Higgsfield CLI 並登入，生成內容會消耗點數 |
| [unslop](./unslop) | 移除文字中的 AI 寫作痕跡（如套話、過度修飾），可只檢查不改寫，也可改寫成較自然的語氣 | [theclaymethod/unslop](https://github.com/theclaymethod/unslop)，MIT 授權（原作者 claytonkim）。收錄 SKILL.md、references、presets、scripts，省略 evals 測試資料與開發文件，內容未修改。其中 `scripts/wiki_sync.py` 會連到維基百科 API |
| [windows-mcp](./windows-mcp) | 透過 MCP 讓 AI 操作 Windows 桌面（開啟程式、瀏覽檔案、輸入文字、執行 PowerShell）。只能在 Windows 使用，需 Python 3.14 以上與 uv；執行前請確認電腦沒有學生個資或公文 | [CursorTouch/Windows-MCP](https://github.com/CursorTouch/Windows-MCP)，MIT 授權，見 `windows-mcp/LICENSE.md`。本資料夾只含說明，不含上游程式碼 |
| [OmniGet](https://github.com/tonhowtf/omniget) | 桌面影音下載工具，以 yt-dlp 為基礎，可下載 YouTube、Instagram、TikTok 等平台影音。這是桌面應用程式，不是技能；本儲存庫只保留連結，不含程式碼。請只下載有權使用的內容 | 原作者 tonhowtf，GPL-3.0 授權（依搜尋結果記載，尚待核對原始儲存庫） |

## 安裝與使用

### 用外掛市集安裝（可自動更新）

本儲存庫也是 Claude Code 外掛市集 `hsiang-skills`（設定檔 `.claude-plugin/marketplace.json`）。在其他電腦的終端機執行：

```bash
claude plugin marketplace add hsiang0422-star/claude-skills
claude plugin install moneyprinterturbo@hsiang-skills --scope user
```

安裝會議電子簽到技能：

```bash
claude plugin install meeting-signin@hsiang-skills --scope user
```

要自動更新：在 Claude Code 輸入 `/plugin` → Marketplaces → `hsiang-skills` → Enable auto-update。電腦沒有設定 GitHub SSH 金鑰時，先設定環境變數 `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`。

目前列入市集的技能：`moneyprinterturbo`、`univer-cli`、`paperclip-board`、`hindsight-local`、`meeting-signin`。要把其他技能也列入，在 `marketplace.json` 的 `plugins` 加一筆 `{"name": "<技能名>", "source": "./<技能名>"}`。

### 安裝 Agent Reach（需要兩步）

技能本身只是說明文件，真正的指令 `agent-reach` 要另外安裝。在終端機依序執行：

```bash
uv tool install https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip
```
```bash
agent-reach setup
```

沒有 uv 的電腦，先依官方說明安裝 uv（不需要管理員密碼）。注意：PyPI 上同名的 `agent-reach` 不是這個專案，請勿從 PyPI 安裝。

### 安裝 Paperclip 應用程式（paperclip-board 需要）

需要 Node.js 24.11 以上。在終端機執行：

```bash
npx paperclipai@latest onboard --yes
```

官方文件：https://docs.paperclip.ing 。

### 在 OpenAI Codex 使用

技能資料夾採用通用的 `SKILL.md` 格式，Codex 也能讀。在終端機下載本儲存庫，再把需要的技能資料夾複製到 Codex 的技能目錄（以 `meeting-signin` 為例）：

```bash
git clone https://github.com/hsiang0422-star/claude-skills.git ~/claude-skills
```
```bash
mkdir -p ~/.codex/skills && cp -R ~/claude-skills/meeting-signin ~/.codex/skills/
```

之後要更新：

```bash
cd ~/claude-skills && git pull && cp -R meeting-signin ~/.codex/skills/
```

重新開啟 Codex 後，說「幫我做會議電子簽到」就會使用這個技能。Windows 的技能目錄是 `%USERPROFILE%\.codex\skills`。

### 不用 AI 工具，直接部署會議簽到

`meeting-signin/references/deploy-guide.md` 是給人看的逐步說明，照著把 `meeting-signin/assets/` 的兩個檔案貼到 Google Apps Script 就能用。

### 直接複製資料夾

每個技能資料夾都可以直接複製到 Claude 的技能目錄使用。`handraw-style` 的安裝入口是 `handraw-style/SKILL.md`，部分腳本需要先安裝 `handraw-style/requirements.txt` 中的 Python 套件。

## 署名

`handraw-style` 依照原作者的 MIT 授權（附署名要求）保留 LICENSE，並在此標示原作者 yang0 與原始儲存庫網址：https://github.com/yang0/handraw-style 。

## 參考清單

以下是他人整理的技能清單，本儲存庫不複製其內容，只提供連結供查找：

- [ammosu/awesome-claude-skills-zh-tw](https://github.com/ammosu/awesome-claude-skills-zh-tw)：繁體中文版的 Claude 技能清單，授權為 Apache-2.0。清單中各技能可能有不同授權，安裝前請檢查各技能資料夾的授權資訊。


## 技能安全巡檢（2026-12-25）

- 初次盤點 92 個本庫技能目錄，至少 24 個明確上游來源；此為清單盤點，不代表全數版本或相依套件已稽核。
- OmniRoute：官方 v3.8.56 是當前更新候選；CVE-2026-149132、CVE-2026-116634、CVE-2026-118984 涉舊版。所有 `cli-*`、`omni-*` 技能必須先核對實際版本與最新公告，保持登入及 API 驗證，禁止關閉驗證或未經核准的遠端通道、憑證處理。參考 [官方安全公告](https://github.com/cheaper-inference/OmniRoute/security/advisories)。
- Windows-MCP：CVE-2026-48989，修補門檻 0.7.5，官方最新版候選 0.9.1；只允許已稽核的 stdio 隔離測試，不使用 HTTP/SSE。 [公告](https://github.com/advisories/GHSA-vrxg-gm77-7q5g)。
- Paperclip：官方 v2026.1221.0 是更新候選；已揭露 CVE-2026-41208、CVE-2026-119713、CVE-2026-77087 等，拒絕未經核實的 local_trusted、校務憑證或公開部署。 [安全公告](https://github.com/paperclipai/paperclip/security/advisories)。
- Agent Reach：庫內技能說明仍標示 1.6.1；官方 1.6.3 是更新候選，僅官方 GitHub release，禁止 PyPI 同名套件，待完整差異/依賴及隔離測試。 [官方安裝文件](https://github.com/Panniantong/Agent-Reach/blob/main/docs/install.md)。
- MoneyPrinterTurbo：已公布漏洞及修補版本尚需核對，暫停未經驗證的安裝/更新/啟動腳本。 [上游修補追蹤](https://github.com/harry0703/MoneyPrinterTurbo/issues/1907)。
- Video-shotcraft：本庫與 Codex 同名 template 目前 Remotion 4.0.484，高於 CVE-2026-30120 / CVE-2026-30121 的修補門檻 4.0.410；其他依賴仍需稽核。
- HyperFrames：官方 v0.10.69 是更新候選，未確認本機版本與全部依賴前不自動升級。

以上安全使用規則已更新部分技能說明；**尚未確認或升級使用者實體電腦上執行的程式**。新增正式版本須重新檢查安全公告、版本與雜湊、授權、相容性、隔離測試及備份再升級；未確認的技能繼續巡檢，不得將原本安全限制視為可放寬。
