# ANIM-01｜Cutout Rigging / Pseudo-Live2D

分層角色動畫

- 原理：將角色拆成透明 PNG（頭、前後髮、眼、嘴、耳、帽、眼鏡、配件），設定 anchor/pivot、父子節點、z-order、遮罩與狀態；驅動平移、旋轉、縮放、視差與次級晃動。
- 適用：對話立繪、看板娘、桌寵、角色分解、Chrome 吉祥物、動態頭像。
- 進階：可加入 bones、mesh warp、表情差分與遮擋補畫。單純分層不等於完整 Live2D；大角度轉頭與自然透視有極限。
- 實作：PixiJS、Phaser、Godot、Canvas/WebGL。與 Sprite Stacking（體積切片）分開選型。
- 來源狀態：通用技術筆記，尚待補充具體原始參考資料。

## 驗證與授權
歷史研究紀錄；本次未重新查核上游，未本機實測。

目前版本授權待查；程式、模型權重、素材與服務條款分別確認。
