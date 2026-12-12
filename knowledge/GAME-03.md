# GAME-03｜Three.js

網頁需要旋轉、檢視或點選 3D 模型時，可用 Three.js

- 展示星球、建築或微縮場景時，可在 Scene 放入模型與燈光，搭配 GLTFLoader 載入 glTF 2.0 模型，用 OrbitControls 讓使用者繞著目標觀察。
- 要點選零件，可用 Raycaster 找出游標射線與模型相交的位置。薄片模型從背面點選可能落空，測試時要涵蓋不同視角，並確認材質是否需要雙面判定。
- 若要模擬堆疊、重力或碰撞，可另外整合 Rapier 等物理引擎。還需要關卡編輯與遊戲邏輯工具時，可比較 Godot（GAME-04）。

## 查核範圍與授權

2026-12-13　已核對 glTF 載入、攝影機控制、射線選取與 Rapier 整合方式。特定模型的擴充格式和載入成本仍需測試。

Three.js 主儲存庫標示 MIT。另查解碼器、物理引擎、模型與環境貼圖的授權。

## 參考資料

- [Three.js 專案](https://threejs.org/)
- [GLTFLoader 模型載入](https://threejs.org/docs/pages/GLTFLoader.html)
- [OrbitControls 攝影機控制](https://threejs.org/docs/pages/OrbitControls.html)
- [Raycaster 射線選取](https://threejs.org/docs/pages/Raycaster.html)
- [RapierPhysics 整合範例](https://threejs.org/docs/pages/RapierPhysics.html)
- [Three.js 原始碼與授權](https://github.com/mrdoob/three.js)
