# ANIM-05｜MediaPipe / Lip Sync / TTS

依輸入選用攝影機追蹤、音量驅動或語音合成的口型時間點

- 即時模仿表情時，可用 MediaPipe Face Landmarker 取得臉部關鍵點與表情係數（blendshapes），再對應角色的眨眼和嘴形。手勢與姿勢追蹤可另選手部或身體模型。
- 已有錄音時，可先用音量控制嘴巴開合。文字轉語音（TTS）服務若能輸出口型（viseme）與時間點，便可依據語音切換嘴形。先確認目標語言支援哪些輸出。
- 用短句測試閉嘴、停頓與延遲。開啟攝影機或麥克風前說明用途並取得同意，標明影音是否離開裝置，並為拒絕授權的使用者提供預錄或手動操作。

## 查核範圍與授權

2026-12-13　已核對 MediaPipe 臉部追蹤輸出與 Azure 語音合成的口型事件。其他服務、語言和裝置仍需個別測試。

分開確認追蹤模型、語音服務、聲音授權與輸出用途，並查閱影音資料保存條款。

## 參考資料

- [MediaPipe 功能總覽](https://developers.google.com/edge/mediapipe/solutions)
- [MediaPipe Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker)
- [Azure 語音合成與口型事件](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme)
