# 維護與貢獻

1. 條目只修改 technology-index.json；規則和架構分別修改 AGENTS.md、architectures/README.md。
2. 保留 ID；過時條目標示狀態，避免引用失效。新增內容附原始來源、限制、查核日期與驗證層級。
3. 程式、權重、圖片、字型及服務條款分開記錄；未查核的歷史說法維持待查。
4. 執行 `python techlib.py sync`、`python -O techlib.py validate`、`python -m unittest discover -s tests -v`。
5. 每完成實質步驟更新 HANDOFF；有版本變更時更新 CHANGELOG，檢查 diff 後保存 Git 紀錄。

不得提交私人資料、憑證、cookie、未授權素材或整段來源文件。貢獻者須有權依本庫 LICENSE 提供內容。

生成卡片、CATALOG 和 AI_CONTEXT 不直接編輯。同步工具發現未編入索引的卡片會報錯，交由維護者處理，避免默默刪除。
