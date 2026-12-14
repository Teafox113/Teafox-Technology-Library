# 技術目錄

共 11 類、38 組。點選技術名稱，查看適用情境、限制與來源。

## 介面與互動設計（UI）

- [UI-01 · UI8 Forge / Figma](knowledge/UI-01.md)　用 Figma 確認操作流程，用 Forge 試做可互動的 React 介面
- [UI-02 · React / TypeScript / CSS / Motion](knowledge/UI-02.md)　介面狀態需要共用時採 React，簡單轉場可先用 CSS

## 工程與桌面應用（ENG）

- [ENG-01 · Rust / WebAssembly](knowledge/ENG-01.md)　運算成為瓶頸時，再比較 JavaScript 與 Rust 編譯的 Wasm
- [ENG-02 · Python / OpenCV / Pillow](knowledge/ENG-02.md)　用 Pillow 批次裁切與合成素材，需要辨識輪廓再加 OpenCV
- [ENG-03 · Tauri / Electron](knowledge/ENG-03.md)　封裝桌面工具時，比較系統 WebView 與內建 Chromium 的取捨

## 遊戲框架與引擎（GAME）

- [GAME-01 · PixiJS](knowledge/GAME-01.md)　已有互動邏輯、需要繪製大量 2D 圖像時，可選 PixiJS
- [GAME-02 · Phaser](knowledge/GAME-02.md)　2D 網頁遊戲需要場景切換與碰撞時，可優先評估 Phaser
- [GAME-03 · Three.js](knowledge/GAME-03.md)　網頁需要旋轉、檢視或點選 3D 模型時，可用 Three.js
- [GAME-04 · Godot](knowledge/GAME-04.md)　需要整合 2D／3D 場景、物理與關卡編輯時，可選 Godot

## 圖形渲染（RENDER）

- [RENDER-01 · Canvas / WebGL / WebGPU](knowledge/RENDER-01.md)　依繪圖量與運算需求，選擇 Canvas 2D、WebGL 或 WebGPU
- [RENDER-02 · Sprite Sheet / Texture Atlas](knowledge/RENDER-02.md)　等尺寸動畫可用規則圖格，不同尺寸的角色與道具適合打包成圖集
- [RENDER-03 · Sprite Stacking](knowledge/RENDER-03.md)　固定俯角下想旋轉像素物件，可用水平切片堆疊出立體感
- [RENDER-04 · Billboard / Parallax / Mode 7](knowledge/RENDER-04.md)　依畫面需求分別處理角色朝向、背景視差和地面透視
- [RENDER-05 · Voxel / Low-poly / Instancing](knowledge/RENDER-05.md)　用體素或低面數網格表現造型，大量重複物件再評估實例化
- [RENDER-06 · 3D Gaussian Splatting / Spark / SuperSplat / gsplat](knowledge/RENDER-06.md)　以多視角照片重建可漫遊場景，另用網格處理碰撞
- [RENDER-07 · Depth Map / Normal Map / GLSL Shader](knowledge/RENDER-07.md)　用深度圖控制視差和霧，用法線圖表現隨光源改變的表面細節

## 美術與素材製作（ART）

- [ART-01 · 像素美術製作分級 / Pixel Game Art](knowledge/ART-01.md)　依畫面用途與出現頻率分配像素美術工時，先試玩再精修
- [ART-02 · Tripo / Blender / MagicaVoxel](knowledge/ART-02.md)　從生成模型或體素草模起步，依遊戲視角選擇 3D 模型或 2D 圖集
- [ART-03 · Real-ESRGAN](knowledge/ART-03.md)　放大插畫時可試超解析，保留像素格線時先試最近鄰縮放
- [ART-04 · Ming-Image-0.2-Design-Layer / AI Layer Decomposition](knowledge/ART-04.md)　把海報或角色插畫拆成可編輯的透明圖層，再檢查遮擋與接縫

## 角色與動畫（ANIM）

- [ANIM-01 · 分層角色動畫 / Cutout Rigging](knowledge/ANIM-01.md)　用拆圖、旋轉中心與父子節點製作角色眨眼、點頭和擺動
- [ANIM-02 · Keshin2D / Mesh Deformation](knowledge/ANIM-02.md)　在支援 WebGL2 的瀏覽器中，以表情追蹤和語音驅動分層角色
- [ANIM-03 · Live2D Cubism / Spine / 2D Bones](knowledge/ANIM-03.md)　依臉部表情、肢體動作和引擎整合成本選擇角色綁定工具
- [ANIM-04 · NVIDIA Kimodo](knowledge/ANIM-04.md)　以文字、關鍵姿勢和路徑引導模型生成 3D 人形骨架動作
- [ANIM-05 · MediaPipe / Lip Sync / TTS](knowledge/ANIM-05.md)　依輸入選用攝影機追蹤、音量驅動或語音合成的口型時間點

## 特效與操作回饋（FX）

- [FX-01 · PixelFX / Procedural VFX](knowledge/FX-01.md)　像素特效需要即時變化時用程式生成，固定演出可預先輸出圖集
- [FX-02 · Game Feel / Animation Timing](knowledge/FX-02.md)　用預備動作、短暫停頓和收尾讓玩家看清操作產生的結果

## 模型與開發代理（AI）

- [AI-01 · LM Studio / llama.cpp / Ollama](knowledge/AI-01.md)　依操作介面、硬體調校需求與服務方式選擇本機推論工具
- [AI-02 · Strata / Hybrid MoE Inference](knowledge/AI-02.md)　顯示記憶體放不下大型 MoE 模型時，評估混合推論的代價
- [AI-03 · Codex / Claude Code / Agent Skills](knowledge/AI-03.md)　用專案指令保存選型原則，用技能重複執行有明確步驟的工作

## 自動化與測試（AUTO）

- [AUTO-01 · Ego Lite / Playwright](knowledge/AUTO-01.md)　用瀏覽器代理探索操作流程，再用 Playwright 撰寫回歸測試
- [AUTO-02 · CLI / MCP / RAG](knowledge/AUTO-02.md)　先以命令列查詢技術卡，再按跨工具共用與文件檢索需求擴充
- [AUTO-03 · Gemini DemoLab / Agent Skills](knowledge/AUTO-03.md)　依研究、前端設計或多層視差需求選用 DemoLab 的工作流程
- [AUTO-04 · Automated Visual QA / Playwright / sharp](knowledge/AUTO-04.md)　用基準截圖找出版面變動，另測互動與無障礙需求

## 版本管理與發布（OPS）

- [OPS-01 · Git / GitHub / CI](knowledge/OPS-01.md)　用 Git 保存變更，透過遠端提交與自動測試確認交付版本
- [OPS-02 · Teafox version-backup / SQLite 增量備份](knowledge/OPS-02.md)　在大幅修改前保存工作目錄，保留未提交的變更，並將舊版還原到新資料夾

## 視差與場景光照（SCENE）

- [SCENE-01 · Nano Banana Parallax / Multi-plane Parallax](knowledge/SCENE-01.md)　捲動頁面需要呈現遠近層次時，讓前、中、遠景以不同速度移動
- [SCENE-02 · NB3 Light Switch / Image-based Relighting](knowledge/SCENE-02.md)　在固定視角插畫中分離各盞燈的亮度變化，讓使用者逐盞調光
