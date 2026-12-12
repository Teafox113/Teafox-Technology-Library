# RENDER-04｜Billboard / Parallax / Mode 7

依畫面需求分別處理角色朝向、背景視差和地面透視

- 在 3D 場景用平面圖呈現人物、植被或粒子時，可用 Billboard 讓圖像朝向攝影機。以 Three.js 的 Sprite 為例，圖像會跟著視角轉動，靠近觀察時要檢查角色是否顯得扁平。
- 卷軸遊戲和互動網頁可用視差（Parallax）表現遠近。讓遠景移動得比近景慢，並把鏡頭移到兩端，檢查圖層接縫與露白。
- 復古賽車或飛行場景可參考 Mode 7 地面效果。經典做法逐條掃描線調整背景的仿射變換，讓遠處的路面看起來較窄。若希望物件本身旋轉時呈現厚度，另看 Sprite Stacking（RENDER-03）。

## 查核範圍與授權

2026-12-13　已核對 Three.js 的 Sprite 朝向、Godot 的視差速度與 OpenSNES 逐掃描線透視範例。未測試特定鏡頭或模擬器。

若沿用教學範例的程式或貼圖，先查其授權與標示要求。

## 參考資料

- [Three.js 的 Sprite](https://threejs.org/docs/pages/Sprite.html)
- [Godot 2D 視差教學](https://docs.godotengine.org/en/stable/tutorials/2d/2d_parallax.html)
- [OpenSNES 的 Mode 7 透視範例](https://k0b3n4irb.github.io/opensnes/examples_mode7_perspective_rotate.html)
