# Teafox 技術庫維護交接

**v1.2.0 · 2026-12-14（台北時間）**　[公開儲存庫](https://github.com/Teafox113/Teafox-Technology-Library) · [查閱目錄](CATALOG.md) · [AI 單檔](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/AI_CONTEXT.md) · [發布狀態](publication.json)

## 2026-12-14 維護紀錄

1. **範圍與設計。** 從乾淨的 a5cbe26 工作副本開始，比對 AI-03 與 OPS-01，規劃 OPS-02 補充未提交檔案的本機還原點。技能程式獨立維護，技術庫收錄作法、限制和驗證依據。
2. **通用技能與技術卡。** [Teafox Skills 4dfe120](https://github.com/Teafox113/Teafox-Skills/commit/4dfe1207cd52dd364a3993f8a0d90a75f529c80b) 收錄 7 個通用技能，16 項本機測試通過，已核對遠端提交及公開備份程式的 SHA-256。更新 AI-03、新增 OPS-02 與目錄入口。
3. **同步驗證。** 38 張卡片通過一般與最佳化模式檢查，保留原有 37 個 ID 與路徑。Windows 本機測試通過 7 項，符號連結測試因環境限制跳過。搜尋 version-backup 可找到 OPS-02 與 AI-03。
4. **公開驗證。** [版本 06605a6](https://github.com/Teafox113/Teafox-Technology-Library/commit/06605a66e36982972b3e0f4cded0ba17076bd198) 已推送，遠端 main 與 GitHub API 提交碼一致。匿名下載 README、AI_CONTEXT、JSON 索引、目錄與 OPS-02，比對本機內容及 SHA-256。已通過 [Linux CI](https://github.com/Teafox113/Teafox-Technology-Library/actions/runs/49195877120)，查核細節見 publication.json。

## v1.1.1 公開狀態

- **已發布。** GitHub 預設分支為 `main`。37 個原始條目 ID 和路徑全部保留，涵蓋 11 類。可從 [JSON 索引](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/technology-index.json) 讀取個別條目。
- **查核範圍。** 已逐條審校用途、限制和來源，並測試本庫的查詢與同步工具。第三方功能依各卡片記載的文件範圍查核。未逐項執行第三方程式、跑效能測試或完成商用授權審查。
- **選型原則。** 使用繁體中文，保留可搜尋的英文術語。依實際需求比較現有方案和候選工具，附上 ID、來源與取捨。現有做法已足夠時，不必另加依賴。

## 2026-12-13 維護紀錄

1. **還原。** 核對 62 個來源檔與 Git bundle 的 SHA-256。另附的 AI_CONTEXT 與封裝相同，單獨的交接文件另有打包識別資料。從 bundle 還原[原始提交 84d8714](https://github.com/Teafox113/Teafox-Technology-Library/commit/84d871470461efcbb94579fa857507bfd5c5475c)，通過 Git 完整性檢查。
2. **發布前檢查。** 審閱 37 張卡片、工具、測試及工作流程。修正 AUTO-02 的 CLI 說明。核對儲存庫擁有者及名稱後，建立獨立公開儲存庫，設定 GitHub 為 origin。
3. **首次發布。** 確認[首批公開內容 6f5f491](https://github.com/Teafox113/Teafox-Technology-Library/commit/6f5f491cbbcb08da1210a4d3bd565acb10b57f13) 的本機提交與遠端一致。以未登入狀態下載 README、AI_CONTEXT 和 JSON，逐一比對 SHA-256。[首次 Linux CI](https://github.com/Teafox113/Teafox-Technology-Library/actions/runs/49008637435) 的 7 項測試全部通過。
4. **本機接續。** 從公開庫複製獨立的 Windows 工作副本，檢查歷史和查詢結果。已將專案規劃時查閱本庫的偏好保存至維護者的本機指引。其他環境可參考[跨 AI 使用指南](USE_WITH_ANY_AI.md)。
5. **文案審校。** 首頁改從使用情境導向卡片，補寫六個架構範例。逐條調整 37 組摘要、適用條件與驗證方式。補齊 RENDER-02、RENDER-04、RENDER-05、ART-01、ANIM-01、FX-02 的參考資料。
6. **來源同步。** 由索引中的 `sources` 和 `source_titles` 產生具名連結，統一輸出到卡片與 AI 單檔。新增來源變更回歸測試。原始的 7 項測試保留，現共 8 項。
7. **校訂版驗證。** 比對原始 37 組 ID、分類與路徑，核對 98 處庫內連結，以及 140 筆引用在卡片和 AI 單檔的對應關係。重複同步後檔案內容相同。Windows 上 7 項測試通過，符號連結測試因環境限制跳過。
8. **校訂版發布。** [58e35d3](https://github.com/Teafox113/Teafox-Technology-Library/commit/58e35d3ecaac8bc644946a0fb93ded48a6cd613a) 已推送。02:27:02 核對本機、遠端與 API 提交碼，匿名下載的 README、AI_CONTEXT、JSON 索引與目錄均與本機逐位元組相符。[Linux CI 的 8 項測試](https://github.com/Teafox113/Teafox-Technology-Library/actions/runs/49009966900)全數通過，含來源同步和符號連結防護。已更新 GitHub 繁體中文簡介與發布紀錄。

## 接手操作

1. 先讀 [AGENTS.md](AGENTS.md) 和 [publication.json](publication.json)。在現有工作副本執行 `git status -sb`、`git remote -v` 與 `git log -3 --oneline`，確認分支與未提交異動。
2. 依[維護指南](CONTRIBUTING.md) 更新來源，執行同步與測試，將重要結果寫進本檔。只查詢技術時無須改動儲存庫。
3. 如需發布，依[發布流程](PUBLISH.md) 非破壞性同步並比對遠端。發布紀錄指向當時核對的內容提交，之後可另有紀錄提交。

## 後續優先事項

- 針對實際要採用的技術，固定上游版本、模型與硬體，記錄授權依據、重現步驟及效能。優先確認第三方素材、字型和模型的使用條件。
- MCP 伺服器、語意索引、獨立網站與自動監測仍是候選功能。隨庫提供的技能檔供選用，安裝狀態取決於各個環境。
