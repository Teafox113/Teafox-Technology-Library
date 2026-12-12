# SCENE-01｜Nano Banana Parallax / Multi-plane Parallax

捲動頁面需要呈現遠近層次時，讓前、中、遠景以不同速度移動

- 2.5D 多平面視差適合插畫導覽、遊戲背景與敘事網頁。把透明前景、主體和遠景分開，近景移動幅度較大，遠景較小。先用現有圖層測運鏡，缺圖時再評估生成工具與費用。
- 依最大位移在畫面外預留延伸區（overscan）。文字可以插在圖層之間，但要檢查物件經過時是否遮住關鍵字。前景遮擋轉場與焦點轉移（rack focus）可留給需要引導視線的段落。
- 用 Playwright 擷取桌面與手機在不同捲動位置的畫面，檢查露底、裁切與文字對比。若真機記憶體占用過高，先降低透明貼圖解析度或減少同時載入的圖層。

## 查核範圍與授權

2026-12-13　已核對 DemoLab 的分層運鏡與跨尺寸截圖流程，以及 Godot 的捲動倍率原理。未實測手機記憶體用量。

DemoLab 儲存庫標示 Apache-2.0。另查生成服務、原畫、字型和輸出圖層的使用條件。

## 參考資料

- [DemoLab 多平面視差流程](https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md)
- [Godot 2D 視差教學](https://docs.godotengine.org/en/stable/tutorials/2d/2d_parallax.html)
- [DemoLab 專案與授權](https://github.com/google-gemini/demolab)
