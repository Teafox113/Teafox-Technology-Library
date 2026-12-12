# RENDER-05｜Voxel / Low-poly / Instancing

用體素或低面數網格表現造型，大量重複物件再評估實例化

- 若要逐格編輯地形、堆砌建築或輸出水平切片，可用體素（Voxel）在三維格子中記錄物件。若重視微縮模型的外形，可用低面數網格（Low-poly）保留輪廓，再替遠景準備更簡化的細節層級（LOD）。
- 森林裡的樹或城市裡的路燈若能共用幾何與材質，可用實例化（Instancing）分別設定位置、旋轉和縮放。Three.js 的 InstancedMesh 能減少繪圖呼叫次數（draw calls）。
- 先在密集場景量測幀率與繪圖呼叫次數。以 Godot MultiMesh 為例，引擎會整組判定可見性，無法逐一剔除畫面外的實例。大型地圖可分區繪製，並分別比較光照、材質及透明物件的成本。

## 查核範圍與授權

2026-12-13　已核對體素網格、網格簡化、Three.js 的實例化條件及 Godot 的整組可見性限制。分區大小與效能收益需依場景量測。

應逐一核對來源模型、材質、網格簡化工具與執行時套件。

## 參考資料

- [Open3D 體素化教學](https://www.open3d.org/docs/latest/tutorial/geometry/voxelization.html)
- [Godot 網格細節層級](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html)
- [Three.js InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html)
- [Godot MultiMesh 效能與限制](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html)
