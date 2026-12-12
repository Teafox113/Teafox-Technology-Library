# ANIM-04｜NVIDIA Kimodo

以文字、關鍵姿勢和路徑引導模型生成 3D 人形骨架動作

- 製作走路、奔跑或舞蹈草稿時，可用文字描述動作，再指定關鍵姿勢、局部關節位置或地面路徑。若只需改動一個關鍵姿勢，直接在現有動畫上調整可能更快。
- 先確認模型使用的骨架和輸出格式。要套用到遊戲角色，可規劃在 Blender 等工具中重定向（retarget）並烘焙（bake）成關鍵影格，再按需要渲染多方向 Sprite Sheet。
- 先試一段起步、轉彎再停下的動作，檢查腳底滑動、身體穿模、移動距離與顯示記憶體用量。四足或特殊骨架需另驗證。

## 查核範圍與授權

2026-12-13　已核對研究頁的動作控制條件，以及官方程式庫的骨架與輸出格式。未實測轉檔或角色重定向。

Kimodo 程式庫標示 Apache-2.0。官方模型表逐一列出權重授權，包含 NVIDIA Open Model 與 NVIDIA R&D Model。請依實際選用的模型查核。

## 參考資料

- [NVIDIA Kimodo 研究頁](https://research.nvidia.com/labs/sil/projects/kimodo/)
- [Kimodo 程式、骨架與模型授權表](https://github.com/nv-tlabs/kimodo)
