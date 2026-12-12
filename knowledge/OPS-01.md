# OPS-01｜Git / GitHub / CI

用 Git 保存變更，透過遠端提交與自動測試確認交付版本

- Git 的 commit 會保存本機版本。推送前先核對遠端位置、分支、變更內容和將公開的歷史，排除密碼、API 金鑰、Cookie、個資與不宜公開的素材。
- 推送 main 後，比對 git rev-parse HEAD 和 git ls-remote origin refs/heads/main 的提交代碼。公開專案還要以未登入狀態讀取主要文件，確認其他人能取得預期內容。
- GitHub Actions 可在 push 或 pull request 時執行持續整合（CI）。本庫的驗證流程檢查生成檔、執行回歸測試並試跑搜尋。發布套件或部署網站需要另外設定流程。
- 若交付 Chrome Manifest V3 擴充功能，檢查打包結果及相依套件，將執行所需的 JavaScript 與 WebAssembly 隨擴充功能封裝，避免在執行時下載遠端程式碼。

## 查核範圍與授權

2026-12-13　已核對 Git 指令、GitHub Actions 文件、本庫驗證流程與 Chrome 遠端程式碼規範。實際發布狀態另見 publication.json。

依交付版本核對程式、相依套件和資產的授權及必要聲明，另查託管與發行平台規範。

## 參考資料

- [Git 推送指令](https://git-scm.com/docs/git-push)
- [Git 提交識別](https://git-scm.com/docs/git-rev-parse)
- [Git 遠端參照查詢](https://git-scm.com/docs/git-ls-remote)
- [GitHub Actions 概觀](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [GitHub 機密掃描說明](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning)
- [Chrome 遠端代管程式碼規範](https://developer.chrome.com/docs/extensions/develop/migrate/remote-hosted-code)
