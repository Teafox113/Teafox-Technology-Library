# GAME-01｜PixiJS

已有互動邏輯、需要繪製大量 2D 圖像時，可選 PixiJS

- 桌寵、互動網頁或縮放圖面可用 PixiJS 管理精靈圖（Sprite）、貼圖與圖層。若只有少量圖形和簡單重繪，先試 Canvas 2D 即可。
- 遊戲規則、關卡與物理碰撞要自行設計或另接套件。若專案一開始就需要場景和碰撞系統，可以和 Phaser（GAME-02）一起比較。
- 用畫面最繁忙的場景量測每幀耗時及繪圖呼叫次數（draw calls）。維持前後遮擋順序的前提下，讓相同混合模式的物件連續繪製，再比較合併圖集、減少遮罩前後的差異。

## 查核範圍與授權

2026-12-13　已核對 PixiJS 8 的 2D 渲染、批次繪製與遮罩成本。可流暢顯示的物件數量取決於場景與裝置。

PixiJS 主儲存庫標示 MIT。另查外掛、貼圖和字型的使用條件。

## 參考資料

- [PixiJS 8 入門](https://pixijs.com/8.x/guides/getting-started/intro)
- [PixiJS 效能與批次繪圖](https://pixijs.com/8.x/guides/concepts/performance-tips)
- [PixiJS 精靈圖](https://pixijs.com/8.x/guides/components/scene-objects/sprite)
- [PixiJS 原始碼與授權](https://github.com/pixijs/pixijs)
