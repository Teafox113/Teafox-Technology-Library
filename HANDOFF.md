# Teafox 技術庫交接

更新：2026-12-13（Asia/Taipei）｜版本：1.1.1｜分支：main

## 先確認這三件事

1. **內容已建立**：37 組技術條目、JSON 索引、Markdown 卡片、完整 AI_CONTEXT、查詢 CLI 與驗證測試。
2. **已從原始 Git bundle 還原**，起始提交為 `84d871470461efcbb94579fa857507bfd5c5475c`。所有 37 個條目 ID 均保留。
3. **發布準備中**。目標是獨立公開儲存庫 `Teafox113/Teafox-Technology-Library`，尚待推送及匿名讀取驗證。

## 2026-12-13 接手紀錄

1. 已比對 MANIFEST、62 個來源檔及 bundle 的 SHA-256。另附的 AI_CONTEXT 與封裝完全相同，交接單檔另含打包識別資料。已在 Windows 還原 main，`git bundle verify` 和 `git fsck --full` 均通過，還原內容與原始清單相符。
2. 已透過 Git Credential Manager 與 GitHub API 核對擁有者 Teafox113。首次查詢目標回傳 404，建立前會再核對。已移除只指向本機 bundle 的 origin。
3. 已審閱 11 類、37 組條目、查詢程式、測試、工作流程及說明文件。原始資料通過一般與最佳化模式驗證。Windows 沙箱內 6 項測試通過，1 項因無法建立符號連結而跳過。
4. 已修正 AUTO-02 的舊版 CLI 說明，從 JSON 同步卡片與 AI_CONTEXT。同步後再次驗證 37 組資料，並從儲存庫外實測 list、search、show、compare 的 JSON 輸出。

## 使用者的目的與持續偏好

- 建立自己的公開、可維護技術收藏與選型庫。
- 任何 AI 廠牌都能透過文件、JSON、CLI 或宿主檢索查閱。
- 專案有適合的技術時，AI 主動指出用途及取捨；不強制導入。
- 回覆及主要文件使用繁體中文，保留可搜尋的英文名稱。
- 保存來源、授權待查事項、驗證狀態與進度，不只依賴舊對話或模型記憶。
- 依當次任務的授權範圍維護儲存庫。交接紀錄不授予讀者帳號操作權。

## 新 AI 的第一輪工作

1. 找到本儲存庫或解壓交付檔，讀 AGENTS.md、本檔與 publication.json。
2. 只有 bundle 時，用 `git clone --branch main <bundle 路徑> <新資料夾>` 還原，保留已有專案。
3. 檢查 `git status --short`、`git branch --show-current`、`git log -1`、`git remote -v`，核對實際路徑和既有異動。
4. 執行 `python techlib.py validate` 及 `python -m unittest discover -s tests -v`。
5. 需要發布時，先依 PUBLISH.md 查核目標與既有分支，保留遠端歷史。
6. 以遠端分支 SHA 與本地 HEAD 一致為發布驗證，更新 publication.json、README 和本檔，保存紀錄。
7. 回報實際 GitHub 連結、commit，以及任何 AI 可讀取的 AI_CONTEXT.md 原始檔連結。

## 檔案角色

| 檔案 | 用途 |
| --- | --- |
| technology-index.json | 技術條目的唯一編輯來源 |
| AGENTS.md | 選型及維護規則 |
| architectures/README.md | 組合架構構想，尚非一鍵整合產品 |
| knowledge/*.md、CATALOG.md、AI_CONTEXT.md | sync 生成的閱讀版本 |
| techlib.py | list/search/show/compare/sync/validate |
| tests/test_techlib.py | 資料與錯誤路徑回歸測試 |
| USE_WITH_ANY_AI.md | 跨廠牌接入及通用指示 |
| PUBLISH.md、publication.json | 發布流程與真實狀態 |
| THIRD_PARTY_NOTICES.md | 第三方權利及歷史授權待查事項 |

## 本次已處理

- 從上一版 v1.1 實際檔案恢復內容，37 組 ID 不變。
- 修正 assert 造成 `python -O` 可能略過驗證的問題。
- 同步前完整檢查必要欄位、ID、分類、日期、路徑和重複資料。
- 完整比對生成檔，偵測缺漏、陳舊內容與未編入索引的技術卡。
- 加入 7 項回歸測試、換行設定、交接和跨 AI 使用說明。
- AI_CONTEXT 現在包含版本、日期、規則、架構與全部卡片。

## 尚未完成，不得宣稱已完成

- GitHub 發布與公開可讀驗證。
- 31 組附有來源網址。RENDER-02、RENDER-04、RENDER-05、ART-01、ANIM-01、FX-02 共 6 組仍待補原始參考資料。所有上游工具的版本、授權和功能仍須逐項查核。
- 第三方模型、渲染器、動畫工具的本機執行與效能測試。
- MCP server、網站、RAG 語意索引和自動監測服務。
- 已附的 skills/technology-selection/SKILL.md 是既有原始檔，未在各 AI 環境安裝啟用。

## 下一階段順序

先完成發布與可讀連結，再分批驗證來源和授權。具體專案需要時才增加網站、MCP 或模型整合。不要重新生成整庫，也不要把待查的歷史說法改成已驗證事實。
