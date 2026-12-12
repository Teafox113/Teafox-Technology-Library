# ENG-03｜Tauri / Electron

封裝桌面工具時，比較系統 WebView 與內建 Chromium 的取捨

- 將 Web 介面做成 PDF／EPUB 閱讀器、桌寵或本機 AI 助手時，Tauri 使用作業系統提供的 WebView，可省去隨程式附帶完整瀏覽器的需求。Windows、macOS 和 Linux 採用不同的 WebView，需分平台測試。
- Electron 隨程式提供 Chromium 與 Node.js，便於固定瀏覽器版本。選型時用同一個畫面比較安裝包大小、首次啟動時間與閒置記憶體，並測試簽章及更新流程。
- 桌寵尤其要逐一驗證透明視窗、永遠置頂、滑鼠點擊穿透和系統匣。檔案與系統操作只開放必要功能，Tauri 可按視窗設定 capabilities，Electron 應限制跨程序通訊（IPC）介面並檢查訊息來源。

## 查核範圍與授權

2026-12-13　已核對兩種桌面架構的瀏覽器來源及權限控制方式。安裝體積、資源用量與視窗行為仍需分平台實測。

依各平台實際打包的執行環境、外掛與原生函式庫，核對授權及隨附聲明。

## 參考資料

- [Tauri 程序架構](https://v2.tauri.app/concept/process-model/)
- [Tauri 權限設定](https://v2.tauri.app/security/capabilities/)
- [Electron 架構與使用指南](https://www.electronjs.org/docs/latest/)
- [Electron 安全性建議](https://www.electronjs.org/docs/latest/tutorial/security)
