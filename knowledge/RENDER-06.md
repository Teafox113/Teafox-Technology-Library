# RENDER-06｜3D Gaussian Splatting / Spark / SuperSplat / gsplat

以多視角照片重建可漫遊場景，另用網格處理碰撞

- 3D Gaussian Splatting（3DGS，高斯潑濺）用具有位置、形狀、方向、顏色與不透明度的高斯分布重現不同視角的畫面。適合實景導覽。需要精確尺寸或碰撞邊界時，另備經校準的幾何資料或簡化網格（mesh）。
- 已有場景檔時，可先用 SuperSplat 在瀏覽器檢視、編修和最佳化，再用 Spark 整合進 Three.js。若要自行訓練或研究光柵化流程，再評估使用 CUDA 的 gsplat。
- 在目標裝置沿固定路線比較壓縮與不同細節層級（LOD）的首次載入時間、記憶體、幀率及近景破綻。若需要動態場景，另查渲染器與檔案格式對 4D GS 的支援。

## 查核範圍與授權

2026-12-13　已核對原始研究、三套工具的分工與 Spark 的 LOD 文件。未測場景效能或 4D GS 相容性。

原始研究、訓練程式、檢視器與相片各有不同來源。確認場景資料的拍攝、處理與發布權限。

## 參考資料

- [3D Gaussian Splatting 原始研究](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/)
- [Spark 渲染器](https://github.com/sparkjsdev/spark)
- [Spark 細節層級設定](https://sparkjs.dev/docs/lod-getting-started/)
- [SuperSplat 編輯器](https://github.com/playcanvas/supersplat)
- [gsplat 光柵化函式庫](https://github.com/nerfstudio-project/gsplat)
