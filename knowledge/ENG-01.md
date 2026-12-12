# ENG-01｜Rust / WebAssembly

運算成為瓶頸時，再比較 JavaScript 與 Rust 編譯的 Wasm

- 幾何運算、影像處理或檔案解析若已占用大部分時間，可把這段邏輯整理成 Rust 函式庫。桌面程式可直接呼叫，網頁端再評估編譯成 WebAssembly（Wasm），讓介面與運算分開維護。
- 用同一批大小不同的檔案測量 JavaScript 與 Wasm 從讀入到顯示的耗時、首次載入時間與記憶體峰值。頻繁跨語言呼叫、複製或序列化大型資料都可能抵銷運算收益，可試著整批傳入、只取回必要結果。
- 做 DWG 或 PDF 編輯器，需另選支援目標格式與版本的解析器或 SDK。先用代表性檔案測試開啟、修改、存檔再重開，並確認相依套件能在所選平台執行。

## 查核範圍與授權

2026-12-13　已核對 Wasm 編譯用途、Rust 與 JavaScript 間的資料傳遞成本，以及 RealDWG 的讀寫用途。未測效能或驗證特定 SDK 可編譯至 Wasm。

分別核對 Rust 套件、格式解析器及 SDK 的授權，尤其是隨產品散布和跨平台使用的條件。

## 參考資料

- [Rust 與 WebAssembly](https://rust-lang.org/what/wasm/)
- [WebAssembly 專案](https://webassembly.org/)
- [Rust 與 JavaScript 的資料交換範例](https://rustwasm.github.io/docs/book/game-of-life/implementing.html)
- [Autodesk RealDWG SDK](https://aps.autodesk.com/developer/overview/realdwg-api)
