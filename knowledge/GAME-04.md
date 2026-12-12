# GAME-04｜Godot

需要整合 2D／3D 場景、物理與關卡編輯時，可選 Godot

- 規劃 Steam 獨立遊戲或多關卡作品時，可在 Godot 編輯器用節點（Node）組成可重用的場景（Scene），讓角色、道具與關卡分開維護。若只需在既有網頁嵌入模型，Three.js（GAME-03）也值得比較。
- 若瀏覽器是主要平台，先確認腳本語言與渲染方式。依 Godot 4 穩定版文件，網頁匯出使用 Compatibility 渲染器，瀏覽器需支援 WebAssembly 和 WebGL 2.0，C# 專案目前無法匯出至網頁。
- 先匯出一個包含代表性貼圖、物理與音效的關卡，在目標手機和桌機量測下載大小、啟動時間及幀率。網頁版與原生版應分開測試。

## 查核範圍與授權

2026-12-13　已核對 Godot 4 的節點架構、網頁渲染需求與 C# 匯出限制。升級引擎時需重查文件，並實際測試目標裝置。

Godot 主儲存庫標示 MIT。發布遊戲前另查匯出模板所含相依元件、外掛及美術資產。

## 參考資料

- [Godot 功能概覽](https://godotengine.org/features/)
- [Godot 網頁匯出與限制](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html)
- [Godot 原始碼與授權](https://github.com/godotengine/godot)
