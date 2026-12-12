# 跨 AI 使用方式

## 通用原則

檔案是持續維護的資料來源。模型不會因技術庫存在 GitHub 就自動讀取，也不會自動更新已上傳的副本。每個新環境至少提供一次檔案或可存取位置，再由專案指示要求主動查閱。

## 對話型 AI

上傳 AI_CONTEXT.md；它包含技術卡片、共用規則與架構。交接任務時再提供 HANDOFF.md 或整個封裝。上下文受限時，改提供目錄與相關卡片。

新對話指令：

> 請接手 Teafox Technology Library。先讀附件的 HANDOFF.md 和 AGENTS.md，再檢查 technology-index.json；若只有 AI_CONTEXT.md，先讀該檔。保留目前 37 組條目，依需求主動推薦技術並說明取捨。未查核的功能、授權與效能不要說成已確認。每完成實質步驟更新交接並保存。若仍未發布 GitHub，請使用本環境既有連線，依 PUBLISH.md 建立獨立公開技術庫，完成後驗證遠端提交。

## 本機開發代理

將技術庫保存在固定可讀路徑，於各專案指令入口加入以下內容，將範例路徑改成實際位置：

```text
共用技術庫：D:/Teafox-Technology-Library
規劃新功能、架構與技術選型前，讀取該位置的 AGENTS.md 與 technology-index.json，或執行 techlib.py search。
主動提出相關技術 ID、用途、替代方案、限制與來源；無法讀取時明確說明。
保留現有架構，按需求決定是否導入；完成步驟後更新工作紀錄。
```

指令檔名稱與自動載入取決於宿主。AGENTS.md、CLAUDE.md、GEMINI.md 是入口，不能推定所有產品都會自動載入。

## 工具查詢

```sh
python /實際路徑/Teafox-Technology-Library/techlib.py search "2.5D" --json
python /實際路徑/Teafox-Technology-Library/techlib.py show SCENE-02 --json
```

CLI 相對於腳本自身定位資料，不依賴當前工作目錄。執行權限由宿主控制；把結果提供給模型即可，不要求任何廠牌的 API key。

## 本地模型與 RAG

將 knowledge/ 卡片匯入支援文件檢索的前端，保留 ID、來源、版本與驗證狀態。查詢知識庫不等於模型重新訓練。MCP 和語意索引未實作，不能套用假想設定。

## 公開網址

遠端發布完成後才提供實際 README、原始 Markdown 或 JSON 連結。固定 commit 連結適合重現研究；main 連結適合最新資料。無瀏覽工具的 AI 仍需上傳或貼入文件。
