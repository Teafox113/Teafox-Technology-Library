# ART-04｜Ming-Image-0.2-Design-Layer / AI Layer Decomposition

把海報或角色插畫拆成可編輯的透明圖層，再檢查遮擋與接縫

- 海報只需移動某個物件時，可用邊界框指定要取出的前景。要製作動畫角色時，可按前後遮擋關係分出頭髮、五官、衣物與肢體，輸出 RGBA 圖層。
- 先按原順序疊回所有圖層，與原圖比對。再移開前景，檢查遮住的區域是否缺圖，並在深淺兩種底色上找透明邊緣的白邊或漏色。
- 後續可將局部再拆細，或手動補繪缺口。補繪內容屬於推測，角色關節、變形網格及視差幅度仍需另外設計。

## 查核範圍與授權

2026-12-13　已核對 0.2 模型卡的角色拆層、邊界框引導與 RGBA 輸出。未量測重組誤差或顯示記憶體需求。

Ming-Image 程式庫和此版 Design Layer 模型卡均標示 MIT。原始圖、參考素材及額外模型另查。

## 參考資料

- [Ming-Image 專案](https://github.com/inclusionAI/Ming-Image)
- [Design Layer 0.2 模型卡](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer)
