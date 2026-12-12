# ANIM-02｜Keshin2D / Mesh Deformation

在支援 WebGL2 的瀏覽器中，以表情追蹤和語音驅動分層角色

- 製作桌寵、NPC 立繪或 VTuber 原型時，可先用現有模型試滑鼠跟隨、MediaPipe 臉部追蹤和母音口型。播放端讀取 model.json 和 PNG 部件，透過網格變形與關鍵形狀（keyshape）控制表情。
- 播放格式與 Live2D Cubism 分開評估。自製模型需要另一套流程。作者的 partsgen 工具用具備圖片生成功能的 Codex CLI 重繪部件，搭配 Python、Node.js 和 Real-ESRGAN 做切圖、定位及預覽。估算成本時要計入圖片生成用量與人工修圖時間。
- 作者在 Windows 驗證製作工具，並以 Chrome 和 Edge 測試播放。若要支援 Safari、行動裝置或非人形角色，先用代表性素材測試追蹤和變形，再規劃量產。

## 查核範圍與授權

2026-12-13　已核對作者的製作與播放文件。相容性為上游紀錄，未實測展示頁或自製模型。

Keshin2D 主儲存庫標示 MIT。製作流程中的生成服務、模型權重、角色與範例素材須另查。

## 參考資料

- [Keshin2D 專案與播放需求](https://github.com/rotejin/Keshin2D)
- [partsgen 製作指南](https://github.com/rotejin/Keshin2D/blob/main/partsgen/README.md)
- [作者的製作流程範本](https://github.com/rotejin/Keshin2D/blob/main/partsgen/MASTER_PROMPT.md)
- [作者的瀏覽器展示頁](https://rotejin.github.io/Keshin2D/)
