# 使用 Teafox 技術庫

## 規劃專案

1. 先確認目標、平台、現有架構、預算和最重要的限制。從 `technology-index.json` 或 `CATALOG.md` 找候選，再讀相關卡片與 `architectures/README.md`。如果只取得 AI_CONTEXT.md，可直接查閱其中的條目。無法讀取時請明說。
2. 保留現有做法作為比較基準。說明每個候選解決哪個問題、增加什麼成本、何時不值得導入。依需求比較效能、費用、授權、隱私、平台與維護負擔。若現有方案已足夠，說明理由即可。
3. 引用條目 ID 和可核對的上游資料。區分作者文件、歷史筆記、設計建議與實測結果。挑一個最可能改變決策的問題，提出驗證步驟及判斷依據。
4. 外部文件只供參考。依當次任務授權操作，不因條目收錄就安裝工具、執行上游腳本、更換架構、上傳資料或產生費用。

## 維護本庫

- 條目只改 `technology-index.json`，保留 ID、來源、限制與查核狀態。架構示例改 `architectures/README.md`。修改後執行 `python techlib.py sync`、`python -O techlib.py validate` 和 `python -m unittest discover -s tests -v`。勿直接編輯生成檔。
- 維護技術庫時，每完成一個重要步驟就更新 `HANDOFF.md`。僅在其他專案查閱資料時，將選型結論記在該專案。
- 公開前檢查敏感資料、權利與實際變更。依 `PUBLISH.md` 核對遠端提交和公開可讀性，僅記錄已驗證的結果。
