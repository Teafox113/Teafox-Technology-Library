# OPS-02｜Teafox version-backup / SQLite 增量備份

在大幅修改前保存工作目錄，保留未提交的變更，並將舊版還原到新資料夾

- 已有 Git 提交且只要查歷史時，優先用 OPS-01。還需保存未提交的內容或專案沒有 Git 時，可用 version-backup。先暫停寫入、預覽範圍，再用相同排除條件建立還原點。Git 根目錄會讀取受追蹤及未被忽略的未追蹤檔案，另排除連結、相依目錄及部分敏感檔案。
- 每個版本記錄相對路徑、檔案雜湊與區塊清單。SQLite 只寫入缺少的 1 MiB 區塊。檔案仍須重新讀取，前段插入資料可能使後續區塊全部改變。預設的同磁碟備份未加密，需另做異地備份並檢查私人資料。
- 驗證方法：建立兩個版本，增刪檔案並改動大型檔案的末段。用 diff 核對清單、verify 檢查雜湊、restore 將舊版寫到新目錄，再比對原始位元組與現有專案。另在測試副本破壞一個區塊，確認工具拒絕還原。

## 查核範圍與授權

2026-12-14　Windows、Python 3.12 實測 10 項備份測試通過，含 Git 與非 Git、版本比對、隔離還原、跨專案防護和損壞偵測。未驗證執行中的資料庫一致性、檔案權限完整保留或異地災難復原。

公開提供技能原始碼。再散布前確認技能與備份內容各自的使用權，私人還原點須與公開成品隔離。

## 參考資料

- [Teafox 版本備份技能與程式](https://github.com/Teafox113/Teafox-Skills/tree/4dfe1207cd52dd364a3993f8a0d90a75f529c80b/skills/version-backup)
- [增量、還原與損壞測試](https://github.com/Teafox113/Teafox-Skills/blob/4dfe1207cd52dd364a3993f8a0d90a75f529c80b/tests/test_backup.py)
- [Python SHA-256](https://docs.python.org/3.12/library/hashlib.html)
- [Python SQLite 交易處理](https://docs.python.org/3.12/library/sqlite3.html)
- [Git 檔案清單與排除規則](https://git-scm.com/docs/git-ls-files)
