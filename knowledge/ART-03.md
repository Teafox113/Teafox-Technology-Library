# ART-03｜Real-ESRGAN

放大插畫時可試超解析，保留像素格線時先試最近鄰縮放

- 插畫或角色部件解析度不足時，先裁一塊包含眼睛、髮絲與透明邊緣的區域，比較 Real-ESRGAN 通用模型和針對動漫圖像調整的 RealESRGAN_x4plus_anime_6B。
- 超解析可能生成額外紋理。把放大結果放回實際背景，檢查輪廓、色偏和接縫。處理動畫時，還要逐格播放，看細節是否閃動。
- 若美術要求像素邊緣清晰、顏色不混合，先採整數倍最近鄰插值（nearest-neighbor），再按需手修。

## 查核範圍與授權

2026-12-13　已核對動漫模型用途與最近鄰縮放原理。未以專案素材比較畫質或速度。

分別檢查程式、所選模型權重，以及原始圖片的修改和散布權利。

## 參考資料

- [Real-ESRGAN 專案](https://github.com/xinntao/Real-ESRGAN)
- [Real-ESRGAN 動漫模型說明](https://github.com/xinntao/Real-ESRGAN/blob/master/docs/anime_model.md)
- [MDN 像素圖清晰縮放指南](https://developer.mozilla.org/en-US/docs/Games/Techniques/Crisp_pixel_art_look)
