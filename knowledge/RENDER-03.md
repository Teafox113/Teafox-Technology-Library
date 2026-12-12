# RENDER-03｜Sprite Stacking

固定俯角下想旋轉像素物件，可用水平切片堆疊出立體感

- 將物件沿高度切成一張張帶透明度的水平切片（RGBA），共用旋轉中心（pivot）。繪製時各層同步旋轉，依高度往上偏移，從底層畫到頂層。
- 適合固定俯角的像素 RPG、賽車、小島與桌寵家具。讓層距隨捲動進度改變，也能展示建築剖面或隔音牆的分層結構。可用 SpriteStack 匯出切片，先在 Canvas 2D 試做，再評估 PixiJS、Phaser 或 Godot。
- 旋轉時留意切片斷層與前後遮擋，並在手機上測試透明區域反覆繪製（overdraw）的成本。只有幾個朝向時，可用預先繪製的 Sprite Sheet（RENDER-02）。需要自由改變俯仰角時，建議比較真正的 3D 模型。
- 第三方 `danielwh2/sprite-stacking` 是從多視圖製作切片的候選 Skill。若要採用，先檢查腳本、相依套件與輸出品質。

## 查核範圍與授權

2026-12-13　已核對 SpriteStack 的切片輸出與第三方 Skill 描述的分層、旋轉步驟。未執行該 Skill，也未量測裝置效能。

分別確認原模型、切片工具、第三方技能及輸出圖的使用條件。

## 參考資料

- [SpriteStack 切片工具](https://spritestack.io/)
- [danielwh2 的 sprite-stacking 技能](https://github.com/danielwh2/sprite-stacking)
