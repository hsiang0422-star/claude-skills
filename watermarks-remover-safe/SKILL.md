---
name: watermarks-remover-safe
description: 本機安全檢查與清理使用者有權處理的浮水印、PDF 明確標示的 Watermark 註解及 UTF-8 文字開頭 BOM、異常零寬空格；適用於「檢查浮水印」「安全移除浮水印」等明確請求。先唯讀檢查、再確認指定清理項目，永不覆寫原檔，不將文件傳往外部服務，不移除簽章或來源憑證。
---

# 浮水印安全檢查與清理

以 [watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) 的先檢查後清理理念重新設計，未引入其外部服務、模型、hook 或程式碼。本技能是限縮功能的本機版本，不宣稱與上游功能等同。

## 執行流程
1. 確認檔案由使用者持有或已取得處理授權。只操作指定檔案，不遍歷其他檔案、不使用網路服務、不執行第三方安裝腳本。
2. 使用 `python3 scripts/safe_watermark.py inspect INPUT`（相對於技能目錄）唯讀檢查。僅回報雜湊值、檔案類型、數量、頁碼及風險，不輸出私密中繼資料內容。
3. 告知使用者發現的項目、可清理範圍及可能影響。只有使用者確認明確項目後才執行：
   - PDF：`python3 scripts/safe_watermark.py clean-pdf INPUT OUTPUT --authorized`。僅移除 PDF 中類型明確為 /Watermark 的註解。拒絕有表單、簽章跡象、文件權限限制、附件或加密的文件。PDF 須有本機 pypdf；若無則停止，不自行安裝。
   - UTF-8 .txt/.md：`python3 scripts/safe_watermark.py clean-text INPUT OUTPUT --authorized --remove-bom`。若另經使用者確認要移除 U+200B，才傳入 `--remove-zero-width-space`；可能影響斷詞，絕不預設開啟。保留其他 Unicode、Emoji、換行、文字內容和繁體中文。
4. 一律使用新的同格式輸出檔。不得覆寫、刪除原檔或修改其他文件。檢查原檔雜湊、輸出報告；PDF 檢查頁數、頁面尺寸與擷取文字，再以頁面預覽核對版面與殘留圖案；未完成目視核對時如實說明。
5. 圖片（PNG/JPEG/WebP/TIFF）僅提供本機中繼資料存在性檢查（需要 Pillow）。可見且與像素融合的文字/logo、掃描式 PDF、頁面內容流或背景中的水印，不在腳本自動處理範圍。告知限制；如需另行編輯圖片，須明確確認授權及採用何種處理方式，不傳送校內敏感文件給外部圖片服務。
6. 不移除 C2PA、內容來源憑證、數位簽章、著作權標記或安全標示；不嘗試規避 AI 偵測器或宣稱「人類撰寫」。對未知類型或帶簽章/敏感公文保持唯讀，建議向原作者取得正式無浮水印版本。

若檢查失敗或格式不支援即停止，不將猜測當成成功。僅報告實際移除數量和驗證結果。不要因無檢出項目就宣稱檔案毫無浮水印。
