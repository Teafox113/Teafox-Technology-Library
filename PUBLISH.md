# 發布到 GitHub

給下一個已具備使用者 GitHub 連線的環境執行。預定獨立公開儲存庫：Teafox113/Teafox-Technology-Library。先核對登入帳號和目標，不把技術庫放進其他產品儲存庫。

## 1. 取得 Git 工作副本

已有 Git 工作副本時保留 .git。從 bundle 恢復時，在解壓後最外層執行：

```sh
git clone --branch main Teafox-Technology-Library-v1.1.1.bundle Teafox-Technology-Library-Git
cd Teafox-Technology-Library-Git
git remote -v
```

這個 origin 指向本地 bundle。只在確認它仍為該檔案路徑時執行 `git remote remove origin`；不要移除既有 GitHub remote。

只有原始檔且沒有 Git 紀錄時，可在該目錄初始化，再逐項檢查和提交。本次 bundle 已保存紀錄，優先使用它。

## 2. 驗證內容與連線

```sh
git status --short
git log -1 --oneline
python techlib.py validate
python -m unittest discover -s tests -v
gh auth status --hostname github.com
gh api user --jq .login
gh repo view Teafox113/Teafox-Technology-Library --json nameWithOwner,isPrivate,url
```

Git 安裝、remote 設定、GitHub 網頁登入與 GitHub CLI 認證是不同狀態。只有 remote URL 不代表有寫入權限。使用既有官方登入機制，不把密碼或 token 放進文件、remote URL 或對話。

## 3A. 確認目的地不存在時建立

帳號正確、目的地確實不存在、工作樹沒有待處理變更且尚無 origin 時：

```sh
gh repo create Teafox113/Teafox-Technology-Library --public --source=. --remote=origin --push --description "Vendor-neutral technology knowledge base for people and AI agents."
```

不要加 --add-readme、--license 或 --gitignore；本地已有檔案。若帳號或權限不符，停止遠端操作，保留成果並說明問題。

## 3B. 目的地已存在時接續

先比較內容與分支。若為使用者既有技術庫，取得最新提交後非破壞性合併或開分支。不要 force-push、重建、清空或覆蓋遠端。只有本地未設 remote 時，確認網址後再新增；已有 remote 時不要直接改掉。

## 4. 核對發布結果

```sh
git rev-parse HEAD
git ls-remote origin refs/heads/main
gh repo view Teafox113/Teafox-Technology-Library --json nameWithOwner,isPrivate,url
```

本地與遠端 SHA 必須一致，確認 isPrivate 為 false，再公開讀取 README 和 AI_CONTEXT。

完成後把 publication.json 改成 published_verified，填實際 repository 與驗證時間，記錄所驗證的來源 commit；README 和 HANDOFF 一併更新。狀態紀錄新增 commit 再正常推送，最後回報該次遠端 SHA。設定 remote 或按下發布不能當成成功。

## 後續同步

新電腦 clone 已驗證公開網址；既有電腦先檢查異動再 fetch/pull。新對話讀最新 HANDOFF 與 AI_CONTEXT；使用固定副本時，更新後需重新提供給 AI。
