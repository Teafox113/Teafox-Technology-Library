# 同步與發布

正式儲存庫為 [Teafox113/Teafox-Technology-Library](https://github.com/Teafox113/Teafox-Technology-Library)，預設分支為 `main`。已有本機副本時直接沿用。此處記錄維護流程，操作前請確認當次變更已獲授權。

## 取得工作副本

新電腦可直接從公開庫複製。

```sh
git clone https://github.com/Teafox113/Teafox-Technology-Library.git
cd Teafox-Technology-Library
```

若只有 v1.1.1 原始備份，可在解壓後的最外層還原至**新資料夾**。

```sh
git clone --branch main Teafox-Technology-Library-v1.1.1.bundle Teafox-Technology-Library-Restored
cd Teafox-Technology-Library-Restored
git remote -v
```

只有在確認 `origin` 仍指向剛使用的本地 bundle 時，才將它改名為 `backup` 並加入正式遠端。初始備份只包含原始提交，請先同步最新內容。

```sh
git remote rename origin backup
git remote add origin https://github.com/Teafox113/Teafox-Technology-Library.git
git fetch origin
git branch --set-upstream-to=origin/main main
```

## 核對本機與遠端

```sh
git status -sb
git remote -v
git log -3 --oneline
git fetch origin
git log --left-right --oneline HEAD...origin/main
```

確認工作副本屬於本庫，分支是 `main`，推送網址和擁有者正確。若本機只有落後且工作樹乾淨，可執行 `git merge --ff-only origin/main`。若雙方都有異動，先保留工作並審閱差異，再合併或開分支。避免重建儲存庫、強制推送或覆蓋他人工作。

## 推送已審閱的提交

依[維護指南](CONTRIBUTING.md) 完成同步、測試與內容審查。執行 `git diff --cached` 核對要提交的內容，完成提交後使用具寫入權限的 GitHub 帳號推送。憑證交由 Git Credential Manager 或已授權的工具管理。

```sh
git push -u origin main
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

比對最後兩行的提交碼。再從未登入的環境確認儲存庫公開，讀取 [README](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/README.md)、[AI_CONTEXT](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/AI_CONTEXT.md) 和 [JSON 索引](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/technology-index.json)，並比較本機和下載檔的 SHA-256。亦可將網址中的 `main` 換成完整提交碼，核對指定版本。查看 [GitHub Actions](https://github.com/Teafox113/Teafox-Technology-Library/actions) 的結果。

## 記錄驗證

核對成功後，更新 [publication.json](publication.json) 的 `verified_source_commit`、時間、可見性、檔案雜湊和測試連結，將狀態設為 `published_verified`。一併更新 [HANDOFF.md](HANDOFF.md) 和相關說明。提交並推送紀錄，再次核對遠端分支。

`verified_source_commit` 指向已比對的內容版本。後續只更新發布紀錄的提交會有另一個 SHA，最新版本以 `git ls-remote` 的結果為準。
