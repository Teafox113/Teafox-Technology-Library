# ANIM-03｜Live2D Cubism / Spine / 2D Bones

依臉部表情、肢體動作和引擎整合成本選擇角色綁定工具

- 想分別調整眼形、嘴角和頭部朝向，可評估 Live2D Cubism。把美術網格（ArtMesh）或變形器的關鍵形狀綁定到參數，再檢查多個參數一起變化時的表情。
- 需要讓關節帶動衣物、肢體或配件時，可評估 Spine 的骨骼和網格權重。若專案已使用 Godot 或 Unity，先比較引擎內的 2D 骨架工具能否完成同一段動作。
- 選一段同時包含眨眼、轉頭和抬手的短動作，在目標平台播放。比較修正關節折痕的時間、檔案大小、載入時間與執行時負擔。

## 查核範圍與授權

2026-12-13　已核對 Cubism 參數、Spine 權重及兩種引擎的骨架工具。未實測跨工具匯入及執行效能。

請分別查閱編輯器、SDK、播放端與引擎套件的條款，並依目標平台及發布方式確認適用條件。

## 參考資料

- [Cubism 參數設定](https://docs.live2d.com/en/cubism-editor-manual/edit-parameters/)
- [Spine 網格權重](https://esotericsoftware.com/spine-weights)
- [Godot 2D 骨架教學](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html)
- [Unity 2D Animation 10.0](https://docs.unity3d.com/Packages/com.unity.2d.animation@10.0/manual/index.html)
- [Live2D SDK 發布條款](https://www.live2d.com/en/sdk/license/)
- [Spine Runtimes 說明](https://esotericsoftware.com/spine-runtimes)
