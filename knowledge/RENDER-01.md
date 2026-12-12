# RENDER-01｜Canvas / WebGL / WebGPU

依繪圖量與運算需求，選擇 Canvas 2D、WebGL 或 WebGPU

- 簡單圖表、像素畫與互動原型可先用 Canvas 2D。需要硬體加速的 2D／3D 場景或自訂著色器（shader）時，可改用 WebGL。兩者都能在網頁的 `<canvas>` 元素上繪圖。
- 若大量粒子模擬或影像處理適合平行運算，可評估 WebGPU 的 compute shader。瀏覽器即使提供 `navigator.gpu`，`requestAdapter()` 仍可能回傳 `null`，應預先決定改用 WebGL、Canvas 2D 或簡化效果。
- 用相同解析度、物件數和互動流程，在目標手機與桌機比較每幀耗時、記憶體及耗電。若慢在 CPU 更新資料或載入素材，先處理這些瓶頸。

## 查核範圍與授權

2026-12-13　已核對三種繪圖介面的用途、WebGPU 運算管線與取得介面卡失敗的情況。裝置支援度與耗電量需另測。

檢查實際採用的著色器程式、範例碼與圖形函式庫的授權。

## 參考資料

- [MDN Canvas API](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API)
- [MDN WebGL API](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API)
- [MDN WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API)
- [MDN GPU.requestAdapter()](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter)
