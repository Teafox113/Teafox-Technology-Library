# RENDER-07｜Depth Map / Normal Map / GLSL Shader

用深度圖控制視差和霧，用法線圖表現隨光源改變的表面細節

- 深度圖可用來控制不同位置的視差或霧量。單張照片估出的相對深度只能判斷遠近，無法直接換算公尺。移動鏡頭會露出原圖遮住的部分，先試小幅位移，再決定要補背景或拆成多層。
- 法線圖記錄表面朝向，可搭配底色（albedo）和粗糙度（roughness）改變受光與高光。它不會改變模型輪廓。若凹凸看起來顛倒，先核對法線的座標空間和 Y 軸方向。
- 在 Three.js 中可先試 MeshStandardMaterial。需要自訂 UV 扭曲或深度混合時，再用 WebGLRenderer 搭配 ShaderMaterial 編寫 GLSL。霧、粒子、畫面空間陰影和泛光（bloom）可按需求加入。逐項開關效果，檢查物件邊緣、遮擋關係與每幀耗時。

## 查核範圍與授權

2026-12-13　已核對相對深度與公制深度的區別、分層補圖研究及 Three.js 材質介面。未測單圖估計精度或裝置效能。

分別檢查深度模型權重、著色器範例、原圖與材質的授權。

## 參考資料

- [Depth Anything V2 模型與深度類型](https://github.com/DepthAnything/Depth-Anything-V2)
- [3D Photography 分層補圖研究](https://github.com/vt-vl-lab/3d-photo-inpainting)
- [Three.js 標準材質](https://threejs.org/docs/pages/MeshStandardMaterial.html)
- [Three.js 自訂著色器材質](https://threejs.org/docs/pages/ShaderMaterial.html)
- [MDN WebGL 著色器入門](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Tutorial/Adding_2D_content_to_a_WebGL_context)
