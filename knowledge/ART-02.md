# ART-02｜Tripo / Blender / MagicaVoxel

從生成模型或體素草模起步，依遊戲視角選擇 3D 模型或 2D 圖集

- 角色、家具或場景需要快速試造型時，可用 Tripo 從文字或圖片生成候選模型。想逐格控制方塊輪廓，可直接用 MagicaVoxel 編輯體素。
- 需要自由轉動視角時，在 Blender 檢查拓樸、材質和骨架，再匯出 glTF 或 GLB。先匯入目標引擎，確認比例、朝向及關節彎曲時的外觀。
- 視角固定時，可在 Blender 依方向渲染低解析度 Sprite，再打包成圖集。這能省下執行時繪製模型的工作，但每新增一個方向或動作，都會增加影格和貼圖用量。

## 查核範圍與授權

2026-12-13　已核對 Tripo 輸入方式、Blender 的 glTF 匯出與 MagicaVoxel 的體素編輯功能。未測試跨工具轉檔。

Tripo 的方案與輸出條款、原始圖片及第三方模型須分開查核。Blender 和 MagicaVoxel 的工具條款也應獨立確認。

## 參考資料

- [Tripo 模型生成](https://www.tripo3d.ai/)
- [Khronos 的 Blender glTF 匯入與匯出工具](https://github.com/KhronosGroup/glTF-Blender-IO)
- [MagicaVoxel 體素編輯器](https://ephtracy.github.io/mv_main.html)
- [Blender](https://www.blender.org/)
