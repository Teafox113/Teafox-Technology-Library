# RENDER-02｜Sprite Sheet / Texture Atlas

等尺寸動畫可用規則圖格，不同尺寸的角色與道具適合打包成圖集

- 以 Phaser 為例，Sprite Sheet 按等大的格子切出影格，適合角色走路或轉向。Texture Atlas 靠資料檔標示各張圖的位置與大小，可混放不同尺寸的道具和特效。其他引擎對這兩個名稱的用法可能重疊。
- 打包時保留影格範圍（frame bounds）、原始尺寸、裁切偏移（trim offset）與定位點（pivot 或 anchor），並記錄各幀時長（duration）。播放時檢查角色的腳底有沒有跳動，像素圖放大可試最近鄰取樣與整數座標對齊。
- 把即時特效預先算成逐幀圖片可減少播放時的運算，但會增加素材與貼圖記憶體用量。實際比較載入時間和每幀耗時，並檢查混合模式切換是否中斷批次繪製。

## 查核範圍與授權

2026-12-13　已核對 Phaser 的圖格、圖集和播放時長，以及 PixiJS 的裁切和定位資料。跨引擎匯入時需確認座標與時間單位。

確認每張原圖是否允許修改及隨產品散布，另查圖集打包工具的輸出條件。

## 參考資料

- [Phaser 貼圖格式](https://phaser.io/oss/docs/phaser/concepts/textures)
- [Phaser 動畫與時長](https://phaser.io/oss/docs/phaser/concepts/animations)
- [PixiJS 圖集資料](https://pixijs.download/release/docs/assets.Spritesheet.html)
- [MDN 圖片平滑設定](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/imageSmoothingEnabled)
- [PixiJS 繪圖效能](https://pixijs.com/8.x/guides/concepts/performance-tips)
