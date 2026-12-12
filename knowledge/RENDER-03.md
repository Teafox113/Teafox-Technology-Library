# RENDER-03｜Sprite Stacking

水平切片偽 3D

- 原理：物體拆成水平 RGBA 切片，共用 pivot、同步旋轉、按高度垂直偏移，自下向上渲染；可做爆炸分解、剖面與捲動互動。
- 適用：固定俯角像素 RPG、賽車、小島、房屋、桌寵家具、建築剖面、隔音牆層次展示。
- 實作：Canvas 2D 原型、PixiJS/Phaser/Godot 2D；素材可由 Blender、MagicaVoxel、Python/Pillow 生成。
- 注意：不等於真正 3D，也不保證比 3D 快；留意透明像素 overdraw、切片斷層、深度排序、遮擋與手機效能。必要時快取、LOD、預渲染方向 Sprite Sheet 或改 Three.js/Godot 3D。
- 來源：https://spritestack.io/ ｜ https://github.com/danielwh2/sprite-stacking （第三方 Skill，歷史列為候選；安裝前檢查來源、MIT 聲明與程式碼，尚未實測。）

## 驗證與授權
歷史研究紀錄；本次未重新查核上游，未本機實測。

目前版本授權待查；程式、模型權重、素材與服務條款分別確認。
