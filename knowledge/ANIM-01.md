# ANIM-01｜分層角色動畫 / Cutout Rigging

用拆圖、旋轉中心與父子節點製作角色眨眼、點頭和擺動

- 對話立繪、桌寵或動態頭像只需小幅動作時，可把頭、前後髮、眼、嘴與配件拆成透明 PNG，先用平移、旋轉、縮放和換圖做出表情。
- 把眼鏡掛在頭部節點下，把髮束的旋轉中心（pivot）放在髮根。用圖層順序（z-order）與遮罩處理遮擋，再錯開關鍵影格，讓頭部先動、髮尾稍後跟上。
- 以 PixiJS、Phaser、Godot 或 Canvas 實作時，先在動作的兩端檢查接縫。大角度轉頭若會露出空洞，可補畫側臉、換圖或加入網格變形。若要表現物體體積，可另評估 RENDER-03 的 Sprite Stacking。

## 查核範圍與授權

2026-12-13　已核對 Godot 的分層動畫與骨架教學。角色拆法為示例，未驗證 Live2D 格式相容性。

拆分或重繪角色前，先確認原圖的改作權與成品的使用範圍。

## 參考資料

- [Godot 分層角色動畫教學](https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html)
- [Godot 2D 骨架教學](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html)
