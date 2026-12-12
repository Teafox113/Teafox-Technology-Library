# AUTO-01｜Ego Lite / Playwright

用瀏覽器代理探索操作流程，再用 Playwright 撰寫回歸測試

- 面對陌生網站，可讓代理在 Ego Lite 的獨立工作區（Space）讀取結構化頁面快照（Snapshot），遇到需要本人處理的步驟再手動接管。
- 操作流程穩定後，用 Playwright 寫成端對端測試。例如在手機尺寸的視窗開啟 PDF、拖曳卡片，再檢查頁碼與排列順序。測試之間要隔離資料與登入狀態。
- 不同工作區仍可能共用登入資料。Ego Lite 匯入 Chrome 資料時可能帶入既有登入與 Cookie。建議使用專用測試帳號，並把 Playwright 的登入狀態檔排除在版本控制之外。

## 查核範圍與授權

2026-12-13　已核對 Ego Lite 的工作區、快照、資料匯入和人工接管說明，以及 Playwright 的測試隔離機制。未匯入帳號或執行瀏覽器測試。

Ego Lite 的公開儲存庫標示 MIT，瀏覽器本體另行提供。使用前另查瀏覽器、測試服務與目標網站的條件。

## 參考資料

- [Ego Lite 儲存庫與工作區說明](https://github.com/citrolabs/ego-lite)
- [Playwright 測試設計](https://playwright.dev/docs/best-practices)
- [Playwright 登入狀態管理](https://playwright.dev/docs/auth)
- [Playwright 裝置模擬](https://playwright.dev/docs/emulation)
