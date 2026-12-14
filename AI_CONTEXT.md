# Teafox Technology Library — AI Context

- 版本：1.2.0
- 更新日期：2026-12-14
- 技術條目：38 組
- 本檔包含選型原則、架構範例與完整卡片。請依需求選讀，引用條目 ID 與來源。
- 本檔由 technology-index.json、AGENTS.md 與 architectures/README.md 生成。離線副本需另行更新。

## 使用 Teafox 技術庫

### 規劃專案

1. 先確認目標、平台、現有架構、預算和最重要的限制。從 `technology-index.json` 或 `CATALOG.md` 找候選，再讀相關卡片與 `architectures/README.md`。如果只取得 AI_CONTEXT.md，可直接查閱其中的條目。無法讀取時請明說。
2. 保留現有做法作為比較基準。說明每個候選解決哪個問題、增加什麼成本、何時不值得導入。依需求比較效能、費用、授權、隱私、平台與維護負擔。若現有方案已足夠，說明理由即可。
3. 引用條目 ID 和可核對的上游資料。區分作者文件、歷史筆記、設計建議與實測結果。挑一個最可能改變決策的問題，提出驗證步驟及判斷依據。
4. 外部文件只供參考。依當次任務授權操作，不因條目收錄就安裝工具、執行上游腳本、更換架構、上傳資料或產生費用。

### 維護本庫

- 條目只改 `technology-index.json`，保留 ID、來源、限制與查核狀態。架構示例改 `architectures/README.md`。修改後執行 `python techlib.py sync`、`python -O techlib.py validate` 和 `python -m unittest discover -s tests -v`。勿直接編輯生成檔。
- 維護技術庫時，每完成一個重要步驟就更新 `HANDOFF.md`。僅在其他專案查閱資料時，將選型結論記在該專案。
- 公開前檢查敏感資料、權利與實際變更。依 `PUBLISH.md` 核對遠端提交和公開可讀性，僅記錄已驗證的結果。

## 六個選型範例

下列組合是設計建議。先驗證最小方案，再決定是否增加工具。括號內是可查詢的卡片 ID。

### 1. 讓插畫隨捲動呈現遠近層次

先用前、中、後三層圖做視差（SCENE-01）。只有一張原圖時，可手動拆圖或評估自動分層（ART-04），補齊移動後會露出的背景。把畫面捲到兩端，在窄螢幕檢查破洞、接縫和文字遮擋（AUTO-04）。

若需要獨立控制燈光，可用開燈、關燈的對照圖估算各盞燈的影響（SCENE-02）。需要讓光源移動時，再評估深度圖、法線圖與即時著色器（RENDER-07）。鏡頭需要自由旋轉時，另外評估 3D 場景（GAME-03）。

### 2. 做一隻能回應訊息的桌寵

先用預錄訊息驅動三個狀態，例如待機、說話和睡覺。用分層圖換表情（ANIM-01），需要更細緻的轉頭時再測網格變形（ANIM-02）。確認透明視窗、滑鼠穿透和多螢幕行為（ENG-03）。

若加入本機模型（AI-01、AI-02），只接受允許清單內的狀態和動作。遇到逾時或無效資料就回到待機。口型與語音（ANIM-05）、粒子特效（FX-01）可各自開關，分開量測耗電與延遲。

### 3. 製作像素遊戲的第一個可玩場景

先用占位圖做一個角色、一段移動和一次互動（ART-01）。網頁原型可先看 Phaser（GAME-02），需要完整場景編輯流程時再比較 Godot（GAME-04）。調整預備動作、停頓和音效，確認玩家看得懂回饋（FX-02）。

鏡頭方向固定時可先試圖集（RENDER-02）。需要多方向轉動時，拿同一個物件比較切片堆疊（RENDER-03）和預先渲染的成本。若使用 3D 模型或動作生成（ART-02、ANIM-04），先驗證一段動作的重定向、輪廓與腳底滑動。再決定特效要預先烘焙或即時計算（FX-01）。

### 4. 建立可走動的三維展間

若參觀者只需從固定位置觀看，先試全景圖。若要自由移動，再用一小段動線評估 3D Gaussian Splatting（RENDER-06）。同一條路徑在目標裝置測載入時間、畫面穩定度及記憶體。

需要點選物件或阻止穿牆時，在 Three.js 場景加入對應的簡化網格（GAME-03），測試門框、地板與遮擋。深度和法線效果（RENDER-07）需與實際幾何對齊。工程量測應另用有尺度依據的資料。

### 5. 開發能查看大型圖面的桌面工具

用一份具代表性的檔案分段量測解析、傳輸、繪製和縮放時間。先確認格式解析器能正確讀取圖層、文字與單位，另查 CAD 或 PDF 函式庫的授權。用一般介面元件處理選單與面板（UI-02），圖面可先試 Canvas（RENDER-01）。

若瓶頸在繪製大量物件，試批次渲染（GAME-01）。若瓶頸在解析或幾何運算，再比較現有的 JavaScript 實作與由 Rust 編譯成的 WebAssembly（ENG-01），把資料複製成本也算進去。以固定操作重播做回歸測試（AUTO-01）。

### 6. 讓 AI 協助修改介面

先寫明預期行為、不可改動的範圍與驗收條件（AI-03）。若要借用現成工作流程（AUTO-03），先閱讀它會執行的腳本、使用的服務與傳送的資料。

挑一條使用路徑，用瀏覽器測試檢查互動結果（AUTO-01），再比對手機與桌面截圖（AUTO-04）。人工確認焦點順序、文字可讀性與動態效果，最後檢查 Git 差異和測試結果（OPS-01）。

## 技術卡片

### UI-01｜UI8 Forge / Figma

用 Figma 確認操作流程，用 Forge 試做可互動的 React 介面

- 設計 Chrome 擴充功能、桌寵選單或工具列時，可先在 Figma 用元件變體（variants）串起按鈕、開關的狀態。重複使用元件時，互動設定也能沿用。
- 若要試手感，可用 UI8 Forge 調整 React 元件的參數。元件提供 timeline 控制項時，可拖曳時間軸調整動畫節奏。Forge Cloud 支援分享和 Remix，適合並排比較不同版本。
- 以遊戲選單為例，先讓人試用「開啟設定、修改、取消」的流程。接進產品前，另查原始碼能否在現有專案建置、分享對象與費用，並用模擬資料測試，避免把私人資料放進雲端原型。

#### 查核範圍與授權

2026-12-13　已核對 Forge 的 React 專案、時間軸與雲端分享，以及 Figma 互動元件。未驗證個別方案費用或程式碼移植結果。

採用前確認分享範圍、匯出功能與元件、字型及範本的使用條件。

#### 參考資料

- [UI8 Forge 操作指南](https://ui8.ai/forge/docs)
- [Figma 互動元件與變體](https://help.figma.com/hc/en-us/articles/360061175334-Create-interactive-components-with-variants)

### UI-02｜React / TypeScript / CSS / Motion

介面狀態需要共用時採 React，簡單轉場可先用 CSS

- 閱讀器的目錄、搜尋結果和正文若需同步顯示選取項目，可用 React 拆成元件，讓共同的上層元件管理選取狀態。只有幾個開關的頁面，原生 DOM 也能處理。
- 用 TypeScript 描述元件參數與資料結構，在執行前查出型別錯誤。網路回應與匯入檔案仍要在執行時檢查格式。
- 按鈕變色與面板淡入可用 CSS transition。需要程式控制動畫時間時可用 Web Animations API，拖曳卡片或彈簧回彈則可評估 Motion。試用時也要確認觸控、鍵盤替代操作與減少動態效果的體驗。

#### 查核範圍與授權

2026-12-13　已核對 React 元件與狀態、TypeScript 靜態檢查、CSS 轉場及 Motion 手勢。觸控與鍵盤操作需在目標介面驗證。

發布前依所用版本核對各套件及第三方元件的授權，另外檢查圖示與字型。

#### 參考資料

- [React 元件與狀態設計](https://react.dev/learn/thinking-in-react)
- [TypeScript 手冊](https://www.typescriptlang.org/docs/handbook/intro.html)
- [MDN 的 CSS 轉場指南](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN 的 Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API)
- [Motion for React](https://motion.dev/docs/react)

### ENG-01｜Rust / WebAssembly

運算成為瓶頸時，再比較 JavaScript 與 Rust 編譯的 Wasm

- 幾何運算、影像處理或檔案解析若已占用大部分時間，可把這段邏輯整理成 Rust 函式庫。桌面程式可直接呼叫，網頁端再評估編譯成 WebAssembly（Wasm），讓介面與運算分開維護。
- 用同一批大小不同的檔案測量 JavaScript 與 Wasm 從讀入到顯示的耗時、首次載入時間與記憶體峰值。頻繁跨語言呼叫、複製或序列化大型資料都可能抵銷運算收益，可試著整批傳入、只取回必要結果。
- 做 DWG 或 PDF 編輯器，需另選支援目標格式與版本的解析器或 SDK。先用代表性檔案測試開啟、修改、存檔再重開，並確認相依套件能在所選平台執行。

#### 查核範圍與授權

2026-12-13　已核對 Wasm 編譯用途、Rust 與 JavaScript 間的資料傳遞成本，以及 RealDWG 的讀寫用途。未測效能或驗證特定 SDK 可編譯至 Wasm。

分別核對 Rust 套件、格式解析器及 SDK 的授權，尤其是隨產品散布和跨平台使用的條件。

#### 參考資料

- [Rust 與 WebAssembly](https://rust-lang.org/what/wasm/)
- [WebAssembly 專案](https://webassembly.org/)
- [Rust 與 JavaScript 的資料交換範例](https://rustwasm.github.io/docs/book/game-of-life/implementing.html)
- [Autodesk RealDWG SDK](https://aps.autodesk.com/developer/overview/realdwg-api)

### ENG-02｜Python / OpenCV / Pillow

用 Pillow 批次裁切與合成素材，需要辨識輪廓再加 OpenCV

- 整理角色部件、透明 PNG 或 Sprite Sheet 時，可用 Python 搭配 Pillow 依座標裁切、套用遮罩、合成及轉檔。若部件位置不固定，可先用 OpenCV 分析輪廓與內外層關係，再決定切割範圍。
- Pillow 的 RGBA 與 OpenCV 常用的 BGR、BGRA 通道順序不同。交換資料時明確指定轉換方式，用紅藍色塊和半透明邊緣檢查色偏、黑邊及透明度。
- Chrome 擴充功能若只需要處理好的素材，可在建置時先執行 Python。若需在使用者電腦上即時處理，先評估瀏覽器原生功能，再衡量另裝並註冊 Native Messaging 主機的成本。

#### 查核範圍與授權

2026-12-13　已核對 Pillow 裁切與遮罩、OpenCV 輪廓及色彩轉換和 Chrome 原生訊息機制。尚未測試特定圖檔或部署流程。

若將處理工具一起交付，請列出實際打包的 Python 套件、編解碼器與原生元件並核對授權。

#### 參考資料

- [Pillow 圖像操作教學](https://pillow.readthedocs.io/en/stable/handbook/tutorial.html)
- [OpenCV 輪廓階層](https://docs.opencv.org/4.x/d9/d8b/tutorial_py_contours_hierarchy.html)
- [OpenCV 色彩轉換](https://docs.opencv.org/4.x/d8/d01/group__imgproc__color__conversions.html)
- [Chrome 擴充功能與原生程式通訊](https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging)

### ENG-03｜Tauri / Electron

封裝桌面工具時，比較系統 WebView 與內建 Chromium 的取捨

- 將 Web 介面做成 PDF／EPUB 閱讀器、桌寵或本機 AI 助手時，Tauri 使用作業系統提供的 WebView，可省去隨程式附帶完整瀏覽器的需求。Windows、macOS 和 Linux 採用不同的 WebView，需分平台測試。
- Electron 隨程式提供 Chromium 與 Node.js，便於固定瀏覽器版本。選型時用同一個畫面比較安裝包大小、首次啟動時間與閒置記憶體，並測試簽章及更新流程。
- 桌寵尤其要逐一驗證透明視窗、永遠置頂、滑鼠點擊穿透和系統匣。檔案與系統操作只開放必要功能，Tauri 可按視窗設定 capabilities，Electron 應限制跨程序通訊（IPC）介面並檢查訊息來源。

#### 查核範圍與授權

2026-12-13　已核對兩種桌面架構的瀏覽器來源及權限控制方式。安裝體積、資源用量與視窗行為仍需分平台實測。

依各平台實際打包的執行環境、外掛與原生函式庫，核對授權及隨附聲明。

#### 參考資料

- [Tauri 程序架構](https://v2.tauri.app/concept/process-model/)
- [Tauri 權限設定](https://v2.tauri.app/security/capabilities/)
- [Electron 架構與使用指南](https://www.electronjs.org/docs/latest/)
- [Electron 安全性建議](https://www.electronjs.org/docs/latest/tutorial/security)

### GAME-01｜PixiJS

已有互動邏輯、需要繪製大量 2D 圖像時，可選 PixiJS

- 桌寵、互動網頁或縮放圖面可用 PixiJS 管理精靈圖（Sprite）、貼圖與圖層。若只有少量圖形和簡單重繪，先試 Canvas 2D 即可。
- 遊戲規則、關卡與物理碰撞要自行設計或另接套件。若專案一開始就需要場景和碰撞系統，可以和 Phaser（GAME-02）一起比較。
- 用畫面最繁忙的場景量測每幀耗時及繪圖呼叫次數（draw calls）。維持前後遮擋順序的前提下，讓相同混合模式的物件連續繪製，再比較合併圖集、減少遮罩前後的差異。

#### 查核範圍與授權

2026-12-13　已核對 PixiJS 8 的 2D 渲染、批次繪製與遮罩成本。可流暢顯示的物件數量取決於場景與裝置。

PixiJS 主儲存庫標示 MIT。另查外掛、貼圖和字型的使用條件。

#### 參考資料

- [PixiJS 8 入門](https://pixijs.com/8.x/guides/getting-started/intro)
- [PixiJS 效能與批次繪圖](https://pixijs.com/8.x/guides/concepts/performance-tips)
- [PixiJS 精靈圖](https://pixijs.com/8.x/guides/components/scene-objects/sprite)
- [PixiJS 原始碼與授權](https://github.com/pixijs/pixijs)

### GAME-02｜Phaser

2D 網頁遊戲需要場景切換與碰撞時，可優先評估 Phaser

- 像素 RPG、平台跳躍、塔防或電子雞都能用 Scene 分開管理載入畫面、選單和關卡。只有角色展示或點擊互動時，也可選 PixiJS（GAME-01）。
- 角色和地板只需矩形或圓形碰撞框時，先試 Arcade Physics。它的矩形碰撞框會維持軸向，即使圖像旋轉也一樣。需要可旋轉的剛體、多邊形或關節時，再評估 Matter Physics。
- 兩套物理系統的物件無法直接互撞。先用一小段關卡測試跳躍落點、牆角和移動平台，再決定碰撞形狀與物理系統。若要推出桌面安裝版，另評估封裝與輸入相容性。

#### 查核範圍與授權

2026-12-13　已核對 Phaser 的場景用途、兩套物理系統的形狀限制與互動範圍。關卡手感及桌面封裝尚待驗證。

Phaser 主儲存庫標示 MIT。第三方外掛、關卡與素材須另查。

#### 參考資料

- [Phaser 場景管理](https://phaser.io/oss/docs/phaser/concepts/scenes)
- [Phaser 物理系統比較](https://phaser.io/oss/docs/phaser/concepts/physics)
- [Phaser 原始碼與授權](https://github.com/phaserjs/phaser)

### GAME-03｜Three.js

網頁需要旋轉、檢視或點選 3D 模型時，可用 Three.js

- 展示星球、建築或微縮場景時，可在 Scene 放入模型與燈光，搭配 GLTFLoader 載入 glTF 2.0 模型，用 OrbitControls 讓使用者繞著目標觀察。
- 要點選零件，可用 Raycaster 找出游標射線與模型相交的位置。薄片模型從背面點選可能落空，測試時要涵蓋不同視角，並確認材質是否需要雙面判定。
- 若要模擬堆疊、重力或碰撞，可另外整合 Rapier 等物理引擎。還需要關卡編輯與遊戲邏輯工具時，可比較 Godot（GAME-04）。

#### 查核範圍與授權

2026-12-13　已核對 glTF 載入、攝影機控制、射線選取與 Rapier 整合方式。特定模型的擴充格式和載入成本仍需測試。

Three.js 主儲存庫標示 MIT。另查解碼器、物理引擎、模型與環境貼圖的授權。

#### 參考資料

- [Three.js 專案](https://threejs.org/)
- [GLTFLoader 模型載入](https://threejs.org/docs/pages/GLTFLoader.html)
- [OrbitControls 攝影機控制](https://threejs.org/docs/pages/OrbitControls.html)
- [Raycaster 射線選取](https://threejs.org/docs/pages/Raycaster.html)
- [RapierPhysics 整合範例](https://threejs.org/docs/pages/RapierPhysics.html)
- [Three.js 原始碼與授權](https://github.com/mrdoob/three.js)

### GAME-04｜Godot

需要整合 2D／3D 場景、物理與關卡編輯時，可選 Godot

- 規劃 Steam 獨立遊戲或多關卡作品時，可在 Godot 編輯器用節點（Node）組成可重用的場景（Scene），讓角色、道具與關卡分開維護。若只需在既有網頁嵌入模型，Three.js（GAME-03）也值得比較。
- 若瀏覽器是主要平台，先確認腳本語言與渲染方式。依 Godot 4 穩定版文件，網頁匯出使用 Compatibility 渲染器，瀏覽器需支援 WebAssembly 和 WebGL 2.0，C# 專案目前無法匯出至網頁。
- 先匯出一個包含代表性貼圖、物理與音效的關卡，在目標手機和桌機量測下載大小、啟動時間及幀率。網頁版與原生版應分開測試。

#### 查核範圍與授權

2026-12-13　已核對 Godot 4 的節點架構、網頁渲染需求與 C# 匯出限制。升級引擎時需重查文件，並實際測試目標裝置。

Godot 主儲存庫標示 MIT。發布遊戲前另查匯出模板所含相依元件、外掛及美術資產。

#### 參考資料

- [Godot 功能概覽](https://godotengine.org/features/)
- [Godot 網頁匯出與限制](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html)
- [Godot 原始碼與授權](https://github.com/godotengine/godot)

### RENDER-01｜Canvas / WebGL / WebGPU

依繪圖量與運算需求，選擇 Canvas 2D、WebGL 或 WebGPU

- 簡單圖表、像素畫與互動原型可先用 Canvas 2D。需要硬體加速的 2D／3D 場景或自訂著色器（shader）時，可改用 WebGL。兩者都能在網頁的 `<canvas>` 元素上繪圖。
- 若大量粒子模擬或影像處理適合平行運算，可評估 WebGPU 的 compute shader。瀏覽器即使提供 `navigator.gpu`，`requestAdapter()` 仍可能回傳 `null`，應預先決定改用 WebGL、Canvas 2D 或簡化效果。
- 用相同解析度、物件數和互動流程，在目標手機與桌機比較每幀耗時、記憶體及耗電。若慢在 CPU 更新資料或載入素材，先處理這些瓶頸。

#### 查核範圍與授權

2026-12-13　已核對三種繪圖介面的用途、WebGPU 運算管線與取得介面卡失敗的情況。裝置支援度與耗電量需另測。

檢查實際採用的著色器程式、範例碼與圖形函式庫的授權。

#### 參考資料

- [MDN Canvas API](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API)
- [MDN WebGL API](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API)
- [MDN WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API)
- [MDN GPU.requestAdapter()](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter)

### RENDER-02｜Sprite Sheet / Texture Atlas

等尺寸動畫可用規則圖格，不同尺寸的角色與道具適合打包成圖集

- 以 Phaser 為例，Sprite Sheet 按等大的格子切出影格，適合角色走路或轉向。Texture Atlas 靠資料檔標示各張圖的位置與大小，可混放不同尺寸的道具和特效。其他引擎對這兩個名稱的用法可能重疊。
- 打包時保留影格範圍（frame bounds）、原始尺寸、裁切偏移（trim offset）與定位點（pivot 或 anchor），並記錄各幀時長（duration）。播放時檢查角色的腳底有沒有跳動，像素圖放大可試最近鄰取樣與整數座標對齊。
- 把即時特效預先算成逐幀圖片可減少播放時的運算，但會增加素材與貼圖記憶體用量。實際比較載入時間和每幀耗時，並檢查混合模式切換是否中斷批次繪製。

#### 查核範圍與授權

2026-12-13　已核對 Phaser 的圖格、圖集和播放時長，以及 PixiJS 的裁切和定位資料。跨引擎匯入時需確認座標與時間單位。

確認每張原圖是否允許修改及隨產品散布，另查圖集打包工具的輸出條件。

#### 參考資料

- [Phaser 貼圖格式](https://phaser.io/oss/docs/phaser/concepts/textures)
- [Phaser 動畫與時長](https://phaser.io/oss/docs/phaser/concepts/animations)
- [PixiJS 圖集資料](https://pixijs.download/release/docs/assets.Spritesheet.html)
- [MDN 圖片平滑設定](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/imageSmoothingEnabled)
- [PixiJS 繪圖效能](https://pixijs.com/8.x/guides/concepts/performance-tips)

### RENDER-03｜Sprite Stacking

固定俯角下想旋轉像素物件，可用水平切片堆疊出立體感

- 將物件沿高度切成一張張帶透明度的水平切片（RGBA），共用旋轉中心（pivot）。繪製時各層同步旋轉，依高度往上偏移，從底層畫到頂層。
- 適合固定俯角的像素 RPG、賽車、小島與桌寵家具。讓層距隨捲動進度改變，也能展示建築剖面或隔音牆的分層結構。可用 SpriteStack 匯出切片，先在 Canvas 2D 試做，再評估 PixiJS、Phaser 或 Godot。
- 旋轉時留意切片斷層與前後遮擋，並在手機上測試透明區域反覆繪製（overdraw）的成本。只有幾個朝向時，可用預先繪製的 Sprite Sheet（RENDER-02）。需要自由改變俯仰角時，建議比較真正的 3D 模型。
- 第三方 `danielwh2/sprite-stacking` 是從多視圖製作切片的候選 Skill。若要採用，先檢查腳本、相依套件與輸出品質。

#### 查核範圍與授權

2026-12-13　已核對 SpriteStack 的切片輸出與第三方 Skill 描述的分層、旋轉步驟。未執行該 Skill，也未量測裝置效能。

分別確認原模型、切片工具、第三方技能及輸出圖的使用條件。

#### 參考資料

- [SpriteStack 切片工具](https://spritestack.io/)
- [danielwh2 的 sprite-stacking 技能](https://github.com/danielwh2/sprite-stacking)

### RENDER-04｜Billboard / Parallax / Mode 7

依畫面需求分別處理角色朝向、背景視差和地面透視

- 在 3D 場景用平面圖呈現人物、植被或粒子時，可用 Billboard 讓圖像朝向攝影機。以 Three.js 的 Sprite 為例，圖像會跟著視角轉動，靠近觀察時要檢查角色是否顯得扁平。
- 卷軸遊戲和互動網頁可用視差（Parallax）表現遠近。讓遠景移動得比近景慢，並把鏡頭移到兩端，檢查圖層接縫與露白。
- 復古賽車或飛行場景可參考 Mode 7 地面效果。經典做法逐條掃描線調整背景的仿射變換，讓遠處的路面看起來較窄。若希望物件本身旋轉時呈現厚度，另看 Sprite Stacking（RENDER-03）。

#### 查核範圍與授權

2026-12-13　已核對 Three.js 的 Sprite 朝向、Godot 的視差速度與 OpenSNES 逐掃描線透視範例。未測試特定鏡頭或模擬器。

若沿用教學範例的程式或貼圖，先查其授權與標示要求。

#### 參考資料

- [Three.js 的 Sprite](https://threejs.org/docs/pages/Sprite.html)
- [Godot 2D 視差教學](https://docs.godotengine.org/en/stable/tutorials/2d/2d_parallax.html)
- [OpenSNES 的 Mode 7 透視範例](https://k0b3n4irb.github.io/opensnes/examples_mode7_perspective_rotate.html)

### RENDER-05｜Voxel / Low-poly / Instancing

用體素或低面數網格表現造型，大量重複物件再評估實例化

- 若要逐格編輯地形、堆砌建築或輸出水平切片，可用體素（Voxel）在三維格子中記錄物件。若重視微縮模型的外形，可用低面數網格（Low-poly）保留輪廓，再替遠景準備更簡化的細節層級（LOD）。
- 森林裡的樹或城市裡的路燈若能共用幾何與材質，可用實例化（Instancing）分別設定位置、旋轉和縮放。Three.js 的 InstancedMesh 能減少繪圖呼叫次數（draw calls）。
- 先在密集場景量測幀率與繪圖呼叫次數。以 Godot MultiMesh 為例，引擎會整組判定可見性，無法逐一剔除畫面外的實例。大型地圖可分區繪製，並分別比較光照、材質及透明物件的成本。

#### 查核範圍與授權

2026-12-13　已核對體素網格、網格簡化、Three.js 的實例化條件及 Godot 的整組可見性限制。分區大小與效能收益需依場景量測。

應逐一核對來源模型、材質、網格簡化工具與執行時套件。

#### 參考資料

- [Open3D 體素化教學](https://www.open3d.org/docs/latest/tutorial/geometry/voxelization.html)
- [Godot 網格細節層級](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html)
- [Three.js InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html)
- [Godot MultiMesh 效能與限制](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html)

### ART-01｜像素美術製作分級 / Pixel Game Art

依畫面用途與出現頻率分配像素美術工時，先試玩再精修

- Thomas Feichtmeir（Cyangmou）以《Vampire Tactics》說明美術如何從原型、風格探索走到正式製作。可以先拿草圖試玩，等角色比例和風格穩定後，再投入複雜動畫。
- 本庫另訂 L0–L4 供估工。L0 用暫代圖測碰撞與玩法，L1 畫遠景輪廓，L2 用於一般 NPC 和道具，L3 精修主角、頭目或桌寵，L4 留給商店和宣傳圖。
- 先挑一個角色，在實際顯示尺寸下做完一段動作，記錄繪製和修改時間。統一像素比例、色盤、光源與影格節奏後，再按角色數、動作數和方向數估工。

#### 查核範圍與授權

2026-12-13　已核對作者文章中的三個製作階段。L0–L4 為本庫自訂，工時須依個案估算。

範例圖片用於理解製作流程。若要將他人作品放進成品，先取得相應使用權。

#### 參考資料

- [Thomas Feichtmeir 談《Vampire Tactics》的三個美術製作階段](https://www.linkedin.com/posts/thomas-feichtmeir-3797b020b_while-iteration-is-a-widely-accepted-practice-activity-7397363333689057280-DQGA)

### ART-02｜Tripo / Blender / MagicaVoxel

從生成模型或體素草模起步，依遊戲視角選擇 3D 模型或 2D 圖集

- 角色、家具或場景需要快速試造型時，可用 Tripo 從文字或圖片生成候選模型。想逐格控制方塊輪廓，可直接用 MagicaVoxel 編輯體素。
- 需要自由轉動視角時，在 Blender 檢查拓樸、材質和骨架，再匯出 glTF 或 GLB。先匯入目標引擎，確認比例、朝向及關節彎曲時的外觀。
- 視角固定時，可在 Blender 依方向渲染低解析度 Sprite，再打包成圖集。這能省下執行時繪製模型的工作，但每新增一個方向或動作，都會增加影格和貼圖用量。

#### 查核範圍與授權

2026-12-13　已核對 Tripo 輸入方式、Blender 的 glTF 匯出與 MagicaVoxel 的體素編輯功能。未測試跨工具轉檔。

Tripo 的方案與輸出條款、原始圖片及第三方模型須分開查核。Blender 和 MagicaVoxel 的工具條款也應獨立確認。

#### 參考資料

- [Tripo 模型生成](https://www.tripo3d.ai/)
- [Khronos 的 Blender glTF 匯入與匯出工具](https://github.com/KhronosGroup/glTF-Blender-IO)
- [MagicaVoxel 體素編輯器](https://ephtracy.github.io/mv_main.html)
- [Blender](https://www.blender.org/)

### ART-03｜Real-ESRGAN

放大插畫時可試超解析，保留像素格線時先試最近鄰縮放

- 插畫或角色部件解析度不足時，先裁一塊包含眼睛、髮絲與透明邊緣的區域，比較 Real-ESRGAN 通用模型和針對動漫圖像調整的 RealESRGAN_x4plus_anime_6B。
- 超解析可能生成額外紋理。把放大結果放回實際背景，檢查輪廓、色偏和接縫。處理動畫時，還要逐格播放，看細節是否閃動。
- 若美術要求像素邊緣清晰、顏色不混合，先採整數倍最近鄰插值（nearest-neighbor），再按需手修。

#### 查核範圍與授權

2026-12-13　已核對動漫模型用途與最近鄰縮放原理。未以專案素材比較畫質或速度。

分別檢查程式、所選模型權重，以及原始圖片的修改和散布權利。

#### 參考資料

- [Real-ESRGAN 專案](https://github.com/xinntao/Real-ESRGAN)
- [Real-ESRGAN 動漫模型說明](https://github.com/xinntao/Real-ESRGAN/blob/master/docs/anime_model.md)
- [MDN 像素圖清晰縮放指南](https://developer.mozilla.org/en-US/docs/Games/Techniques/Crisp_pixel_art_look)

### ANIM-01｜分層角色動畫 / Cutout Rigging

用拆圖、旋轉中心與父子節點製作角色眨眼、點頭和擺動

- 對話立繪、桌寵或動態頭像只需小幅動作時，可把頭、前後髮、眼、嘴與配件拆成透明 PNG，先用平移、旋轉、縮放和換圖做出表情。
- 把眼鏡掛在頭部節點下，把髮束的旋轉中心（pivot）放在髮根。用圖層順序（z-order）與遮罩處理遮擋，再錯開關鍵影格，讓頭部先動、髮尾稍後跟上。
- 以 PixiJS、Phaser、Godot 或 Canvas 實作時，先在動作的兩端檢查接縫。大角度轉頭若會露出空洞，可補畫側臉、換圖或加入網格變形。若要表現物體體積，可另評估 RENDER-03 的 Sprite Stacking。

#### 查核範圍與授權

2026-12-13　已核對 Godot 的分層動畫與骨架教學。角色拆法為示例，未驗證 Live2D 格式相容性。

拆分或重繪角色前，先確認原圖的改作權與成品的使用範圍。

#### 參考資料

- [Godot 分層角色動畫教學](https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html)
- [Godot 2D 骨架教學](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html)

### ANIM-02｜Keshin2D / Mesh Deformation

在支援 WebGL2 的瀏覽器中，以表情追蹤和語音驅動分層角色

- 製作桌寵、NPC 立繪或 VTuber 原型時，可先用現有模型試滑鼠跟隨、MediaPipe 臉部追蹤和母音口型。播放端讀取 model.json 和 PNG 部件，透過網格變形與關鍵形狀（keyshape）控制表情。
- 播放格式與 Live2D Cubism 分開評估。自製模型需要另一套流程。作者的 partsgen 工具用具備圖片生成功能的 Codex CLI 重繪部件，搭配 Python、Node.js 和 Real-ESRGAN 做切圖、定位及預覽。估算成本時要計入圖片生成用量與人工修圖時間。
- 作者在 Windows 驗證製作工具，並以 Chrome 和 Edge 測試播放。若要支援 Safari、行動裝置或非人形角色，先用代表性素材測試追蹤和變形，再規劃量產。

#### 查核範圍與授權

2026-12-13　已核對作者的製作與播放文件。相容性為上游紀錄，未實測展示頁或自製模型。

Keshin2D 主儲存庫標示 MIT。製作流程中的生成服務、模型權重、角色與範例素材須另查。

#### 參考資料

- [Keshin2D 專案與播放需求](https://github.com/rotejin/Keshin2D)
- [partsgen 製作指南](https://github.com/rotejin/Keshin2D/blob/main/partsgen/README.md)
- [作者的製作流程範本](https://github.com/rotejin/Keshin2D/blob/main/partsgen/MASTER_PROMPT.md)
- [作者的瀏覽器展示頁](https://rotejin.github.io/Keshin2D/)

### ANIM-03｜Live2D Cubism / Spine / 2D Bones

依臉部表情、肢體動作和引擎整合成本選擇角色綁定工具

- 想分別調整眼形、嘴角和頭部朝向，可評估 Live2D Cubism。把美術網格（ArtMesh）或變形器的關鍵形狀綁定到參數，再檢查多個參數一起變化時的表情。
- 需要讓關節帶動衣物、肢體或配件時，可評估 Spine 的骨骼和網格權重。若專案已使用 Godot 或 Unity，先比較引擎內的 2D 骨架工具能否完成同一段動作。
- 選一段同時包含眨眼、轉頭和抬手的短動作，在目標平台播放。比較修正關節折痕的時間、檔案大小、載入時間與執行時負擔。

#### 查核範圍與授權

2026-12-13　已核對 Cubism 參數、Spine 權重及兩種引擎的骨架工具。未實測跨工具匯入及執行效能。

請分別查閱編輯器、SDK、播放端與引擎套件的條款，並依目標平台及發布方式確認適用條件。

#### 參考資料

- [Cubism 參數設定](https://docs.live2d.com/en/cubism-editor-manual/edit-parameters/)
- [Spine 網格權重](https://esotericsoftware.com/spine-weights)
- [Godot 2D 骨架教學](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html)
- [Unity 2D Animation 10.0](https://docs.unity3d.com/Packages/com.unity.2d.animation@10.0/manual/index.html)
- [Live2D SDK 發布條款](https://www.live2d.com/en/sdk/license/)
- [Spine Runtimes 說明](https://esotericsoftware.com/spine-runtimes)

### ANIM-04｜NVIDIA Kimodo

以文字、關鍵姿勢和路徑引導模型生成 3D 人形骨架動作

- 製作走路、奔跑或舞蹈草稿時，可用文字描述動作，再指定關鍵姿勢、局部關節位置或地面路徑。若只需改動一個關鍵姿勢，直接在現有動畫上調整可能更快。
- 先確認模型使用的骨架和輸出格式。要套用到遊戲角色，可規劃在 Blender 等工具中重定向（retarget）並烘焙（bake）成關鍵影格，再按需要渲染多方向 Sprite Sheet。
- 先試一段起步、轉彎再停下的動作，檢查腳底滑動、身體穿模、移動距離與顯示記憶體用量。四足或特殊骨架需另驗證。

#### 查核範圍與授權

2026-12-13　已核對研究頁的動作控制條件，以及官方程式庫的骨架與輸出格式。未實測轉檔或角色重定向。

Kimodo 程式庫標示 Apache-2.0。官方模型表逐一列出權重授權，包含 NVIDIA Open Model 與 NVIDIA R&D Model。請依實際選用的模型查核。

#### 參考資料

- [NVIDIA Kimodo 研究頁](https://research.nvidia.com/labs/sil/projects/kimodo/)
- [Kimodo 程式、骨架與模型授權表](https://github.com/nv-tlabs/kimodo)

### ANIM-05｜MediaPipe / Lip Sync / TTS

依輸入選用攝影機追蹤、音量驅動或語音合成的口型時間點

- 即時模仿表情時，可用 MediaPipe Face Landmarker 取得臉部關鍵點與表情係數（blendshapes），再對應角色的眨眼和嘴形。手勢與姿勢追蹤可另選手部或身體模型。
- 已有錄音時，可先用音量控制嘴巴開合。文字轉語音（TTS）服務若能輸出口型（viseme）與時間點，便可依據語音切換嘴形。先確認目標語言支援哪些輸出。
- 用短句測試閉嘴、停頓與延遲。開啟攝影機或麥克風前說明用途並取得同意，標明影音是否離開裝置，並為拒絕授權的使用者提供預錄或手動操作。

#### 查核範圍與授權

2026-12-13　已核對 MediaPipe 臉部追蹤輸出與 Azure 語音合成的口型事件。其他服務、語言和裝置仍需個別測試。

分開確認追蹤模型、語音服務、聲音授權與輸出用途，並查閱影音資料保存條款。

#### 參考資料

- [MediaPipe 功能總覽](https://developers.google.com/edge/mediapipe/solutions)
- [MediaPipe Face Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker)
- [Azure 語音合成與口型事件](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme)

### FX-01｜PixelFX / Procedural VFX

像素特效需要即時變化時用程式生成，固定演出可預先輸出圖集

- 火焰、煙霧、魔法陣或桌寵情緒特效需要隨狀態改色時，可在瀏覽器使用 JavaScript 即時繪製。測試時固定亂數種子（seed），逐次調整色階（color ramp）、抖色（dithering）與疊加發光（additive glow）。
- 想把同一段演出帶到不同引擎，可預先輸出透明 PNG 圖集和 Aseprite 風格的 JSON。匯入時檢查影格位置、持續時間、旋轉中心及循環設定。
- 用相同場景測試多個特效同時出現的情況，比較即時繪製的每幀耗時與圖集的記憶體占用。角色專屬的覆蓋效果還要檢查是否沿用範例角色的輪廓。

#### 查核範圍與授權

2026-12-13　已核對 JavaScript 範例、圖集匯出及 NOTICE 的字型例外。未測試各引擎的實際匯入結果。

PixelFX 標示程式與特效採 MIT，明確排除 Patch Pixel 字型。另見上游 NOTICE.md 所列的第三方來源及聲明。

#### 參考資料

- [PixelFX 程式與輸出方式](https://github.com/patch-gg/pixelfx)
- [PixelFX 效果展示](https://patch-gg.github.io/pixelfx/)
- [PixelFX 第三方來源與字型例外](https://github.com/patch-gg/pixelfx/blob/main/NOTICE.md)

### FX-02｜Game Feel / Animation Timing

用預備動作、短暫停頓和收尾讓玩家看清操作產生的結果

- 以卡片吸附到格子為例，放手前先蓄勢（anticipation），落位時短暫停頓（hit stop），接著用擠壓拉伸（squash and stretch）與慣性延續（follow-through）讓卡片回彈。若動作太快看不清，可試一格誇張的動態殘影（smear frame）。
- 把素材每格停留的時間與畫面更新率分開設定。比較有無停頓的兩版，確認玩家能辨識落位成功或失敗，也要測試連續操作時輸入有沒有遺失。
- 鏡頭震動（camera shake）與閃光（hit flash）容易干擾閱讀。避免快速反覆閃爍，提供減少動態效果的選項，並以固定圖示、文字或音效保留結果提示。

#### 查核範圍與授權

2026-12-13　已核對櫻井政博的停頓示例、Godot 影格時長設定與 W3C 動態效果指引。卡片吸附是本庫示例，未做玩家測試。

若採用示範影片的畫面、音效或其他素材，需另行確認使用權。

#### 參考資料

- [櫻井政博的 Hit Stop 示範影片](https://www.youtube.com/watch?v=OdVkEOzdCPw)
- [Godot SpriteFrames 影格時長](https://docs.godotengine.org/en/stable/classes/class_spriteframes.html)
- [W3C 互動觸發的動畫指引](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
- [W3C 閃爍限制說明](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)

### AI-01｜LM Studio / llama.cpp / Ollama

依操作介面、硬體調校需求與服務方式選擇本機推論工具

- 想在桌面試跑翻譯或寫作助手，可從 LM Studio 的圖形介面啟動本機 API。要用命令列管理模型並接到應用程式，可評估 Ollama。需要指定 GGUF 模型中有多少層交由 GPU 運算時，可直接使用 llama.cpp。
- 用同一批對話和長文件測量第一個 token 的等待時間、記憶體用量與回答品質。量化方式、上下文長度與 KV cache 都會影響結果。用 llama.cpp 處理圖片時，另查模型是否需要配套的視覺投影檔（mmproj）。
- 處理私人資料前，確認使用本機模型及本機端點。服務先限 localhost，跨裝置使用時再配置身分驗證、加密與存取限制。讓模型操作工具前，先檢查它提出的參數與動作。

#### 查核範圍與授權

2026-12-13　已核對三套工具的服務介面、模型載入與部分記憶體設定。各模型的相容性和推論品質仍需實測。

分開查核推論工具、模型權重、量化版本、視覺模組與模型服務的使用條件。

#### 參考資料

- [LM Studio 本機伺服器](https://lmstudio.ai/docs/developer/core/server)
- [LM Studio 身分驗證](https://lmstudio.ai/docs/developer/core/authentication)
- [llama.cpp 伺服器參數](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- [llama.cpp 多模態模型說明](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md)
- [Ollama 命令列操作](https://docs.ollama.com/cli)
- [Ollama API](https://docs.ollama.com/api/introduction)
- [Ollama 常見問題](https://docs.ollama.com/faq)

### AI-02｜Strata / Hybrid MoE Inference

顯示記憶體放不下大型 MoE 模型時，評估混合推論的代價

- 在 Strata 文件示範的混合專家模型（MoE）配置中，GPU 快取常用的專家權重，CPU 可同時處理留在主記憶體的專家。部分配置還能從 SSD 讀取權重，但可能大幅拖慢推論。
- 先查支援清單，逐一核對模型架構、量化格式、硬體後端與記憶體需求。能否使用多詞元預測（MTP）加速，也要看模型與引擎版本。
- 若要取代現有的 llama.cpp 服務，用相同文件和程式代理任務對照。分開記錄首個 token 的等待時間、輸入處理（prefill）與逐步生成（decode）的速度、RAM／VRAM 峰值及工具呼叫成功率。社群跑分可用來挑選測試配置。

#### 查核範圍與授權

2026-12-13　已核對上游的混合推論範例、支援清單與社群測試條件。未重現社群跑分。

Strata 主儲存庫標示 MIT。模型、量化檔和其他後端套件須依實際版本另查。

#### 參考資料

- [Strata 專案](https://github.com/Niko1221/Strata)
- [模型支援清單](https://github.com/Niko1221/Strata/blob/main/docs/MODELS.md)
- [混合推論原理](https://github.com/Niko1221/Strata/blob/main/docs/HOW_IT_WORKS.md)
- [社群測試配置與結果](https://github.com/Niko1221/Strata/blob/main/docs/COMMUNITY_BENCHMARKS.md)

### AI-03｜Codex / Claude Code / Agent Skills

用專案指令保存選型原則，用技能重複執行有明確步驟的工作

- 將共用技術庫位置、測試命令和交付要求寫進專案指令。Codex 可讀取 AGENTS.md，Claude Code 可由 CLAUDE.md 引用共用規則。新專案先請代理列出實際讀到的指令檔與相關技術 ID。
- 需要反覆做相同的程式審查或發布檢查時，再把步驟寫成 SKILL.md，附上必要範例與腳本。若只是一兩條固定偏好，保留在專案指令即可。
- 採用第三方技能前，先看它會讀寫哪些檔案、執行哪些命令、連到哪些服務。依工作範圍設定權限，在測試分支檢查變更與測試結果。
- Teafox Skills 將技能實作與選型筆記分開維護。規劃用 technology-selection 與 app-project-init，開發時可用 version-backup（OPS-02）及 project-handoff。交付前用 app-release-check，獲准分享後再用 friend-playtest-deploy。要把實測整理成卡片可用 technology-library-update。

#### 查核範圍與授權

2026-12-13　已核對兩款代理的指令檔說明與 Agent Skills 格式。個別專案的載入順序和可用權限仍需現場確認。 2026-12-14　Teafox Skills 的 7 份技能通過格式檢查。測試涵蓋備份與靜態發布目錄檢查，未驗證所有代理或主機服務。

分別檢查開發工具的服務條款、每份技能的授權，以及附帶腳本和範例素材的權利。

#### 參考資料

- [Codex 的 AGENTS.md 規則](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [OpenAI 技能製作指南](https://learn.chatgpt.com/docs/build-skills)
- [Claude Code 的專案記憶](https://code.claude.com/docs/en/memory)
- [Claude Code 技能](https://code.claude.com/docs/en/skills)
- [Claude Code 安全性說明](https://code.claude.com/docs/en/security)
- [Agent Skills 格式規格](https://agentskills.io/specification)
- [Teafox Skills 通用技能與測試](https://github.com/Teafox113/Teafox-Skills)

### AUTO-01｜Ego Lite / Playwright

用瀏覽器代理探索操作流程，再用 Playwright 撰寫回歸測試

- 面對陌生網站，可讓代理在 Ego Lite 的獨立工作區（Space）讀取結構化頁面快照（Snapshot），遇到需要本人處理的步驟再手動接管。
- 操作流程穩定後，用 Playwright 寫成端對端測試。例如在手機尺寸的視窗開啟 PDF、拖曳卡片，再檢查頁碼與排列順序。測試之間要隔離資料與登入狀態。
- 不同工作區仍可能共用登入資料。Ego Lite 匯入 Chrome 資料時可能帶入既有登入與 Cookie。建議使用專用測試帳號，並把 Playwright 的登入狀態檔排除在版本控制之外。

#### 查核範圍與授權

2026-12-13　已核對 Ego Lite 的工作區、快照、資料匯入和人工接管說明，以及 Playwright 的測試隔離機制。未匯入帳號或執行瀏覽器測試。

Ego Lite 的公開儲存庫標示 MIT，瀏覽器本體另行提供。使用前另查瀏覽器、測試服務與目標網站的條件。

#### 參考資料

- [Ego Lite 儲存庫與工作區說明](https://github.com/citrolabs/ego-lite)
- [Playwright 測試設計](https://playwright.dev/docs/best-practices)
- [Playwright 登入狀態管理](https://playwright.dev/docs/auth)
- [Playwright 裝置模擬](https://playwright.dev/docs/emulation)

### AUTO-02｜CLI / MCP / RAG

先以命令列查詢技術卡，再按跨工具共用與文件檢索需求擴充

- 在本機查技術庫，先用 techlib.py 的 list、search、show、compare，四個查詢命令都能加 --json。search 依關鍵字排序，compare 並列指定條目。維護時用 sync 重新產生 Markdown，用 validate 檢查資料與生成檔。
- 多個 AI 應用程式需要呼叫同一套查詢時，可評估模型上下文協定（MCP），將查詢公開為工具，或將技術卡提供為可讀取的資源。只供單一腳本使用時，直接讀 JSON 較容易維護。
- 問題需要跨文件整理證據時，可用檢索增強生成（RAG），先找出相關段落，再交給模型作答。用已知答案的問題檢查能否找到正確的條目、版本與原文。
- 本庫尚未實作自動推薦、授權查詢、MCP 伺服器或語意索引。接入外部資料前，另查更新頻率、API 用量限制與資料使用條件。

#### 查核範圍與授權

2026-12-13　已對照本庫 techlib.py 的六個命令、查詢排序及輸出格式，並核對 MCP 與 RAG 的用途。未建置外部檢索服務。

若建立外部索引，先核對來源文件的擷取、儲存與再散布條件，以及所用服務的條款。

#### 參考資料

- [MCP 架構說明](https://modelcontextprotocol.io/docs/learn/architecture)
- [RAG 原始論文](https://arxiv.org/abs/2005.11401)
- [Microsoft 的檢索增強生成概述](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)

### OPS-01｜Git / GitHub / CI

用 Git 保存變更，透過遠端提交與自動測試確認交付版本

- Git 的 commit 會保存本機版本。推送前先核對遠端位置、分支、變更內容和將公開的歷史，排除密碼、API 金鑰、Cookie、個資與不宜公開的素材。
- 推送 main 後，比對 git rev-parse HEAD 和 git ls-remote origin refs/heads/main 的提交代碼。公開專案還要以未登入狀態讀取主要文件，確認其他人能取得預期內容。
- GitHub Actions 可在 push 或 pull request 時執行持續整合（CI）。本庫的驗證流程檢查生成檔、執行回歸測試並試跑搜尋。發布套件或部署網站需要另外設定流程。
- 若交付 Chrome Manifest V3 擴充功能，檢查打包結果及相依套件，將執行所需的 JavaScript 與 WebAssembly 隨擴充功能封裝，避免在執行時下載遠端程式碼。

#### 查核範圍與授權

2026-12-13　已核對 Git 指令、GitHub Actions 文件、本庫驗證流程與 Chrome 遠端程式碼規範。實際發布狀態另見 publication.json。

依交付版本核對程式、相依套件和資產的授權及必要聲明，另查託管與發行平台規範。

#### 參考資料

- [Git 推送指令](https://git-scm.com/docs/git-push)
- [Git 提交識別](https://git-scm.com/docs/git-rev-parse)
- [Git 遠端參照查詢](https://git-scm.com/docs/git-ls-remote)
- [GitHub Actions 概觀](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [GitHub 機密掃描說明](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning)
- [Chrome 遠端代管程式碼規範](https://developer.chrome.com/docs/extensions/develop/migrate/remote-hosted-code)

### ART-04｜Ming-Image-0.2-Design-Layer / AI Layer Decomposition

把海報或角色插畫拆成可編輯的透明圖層，再檢查遮擋與接縫

- 海報只需移動某個物件時，可用邊界框指定要取出的前景。要製作動畫角色時，可按前後遮擋關係分出頭髮、五官、衣物與肢體，輸出 RGBA 圖層。
- 先按原順序疊回所有圖層，與原圖比對。再移開前景，檢查遮住的區域是否缺圖，並在深淺兩種底色上找透明邊緣的白邊或漏色。
- 後續可將局部再拆細，或手動補繪缺口。補繪內容屬於推測，角色關節、變形網格及視差幅度仍需另外設計。

#### 查核範圍與授權

2026-12-13　已核對 0.2 模型卡的角色拆層、邊界框引導與 RGBA 輸出。未量測重組誤差或顯示記憶體需求。

Ming-Image 程式庫和此版 Design Layer 模型卡均標示 MIT。原始圖、參考素材及額外模型另查。

#### 參考資料

- [Ming-Image 專案](https://github.com/inclusionAI/Ming-Image)
- [Design Layer 0.2 模型卡](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer)

### RENDER-06｜3D Gaussian Splatting / Spark / SuperSplat / gsplat

以多視角照片重建可漫遊場景，另用網格處理碰撞

- 3D Gaussian Splatting（3DGS，高斯潑濺）用具有位置、形狀、方向、顏色與不透明度的高斯分布重現不同視角的畫面。適合實景導覽。需要精確尺寸或碰撞邊界時，另備經校準的幾何資料或簡化網格（mesh）。
- 已有場景檔時，可先用 SuperSplat 在瀏覽器檢視、編修和最佳化，再用 Spark 整合進 Three.js。若要自行訓練或研究光柵化流程，再評估使用 CUDA 的 gsplat。
- 在目標裝置沿固定路線比較壓縮與不同細節層級（LOD）的首次載入時間、記憶體、幀率及近景破綻。若需要動態場景，另查渲染器與檔案格式對 4D GS 的支援。

#### 查核範圍與授權

2026-12-13　已核對原始研究、三套工具的分工與 Spark 的 LOD 文件。未測場景效能或 4D GS 相容性。

原始研究、訓練程式、檢視器與相片各有不同來源。確認場景資料的拍攝、處理與發布權限。

#### 參考資料

- [3D Gaussian Splatting 原始研究](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/)
- [Spark 渲染器](https://github.com/sparkjsdev/spark)
- [Spark 細節層級設定](https://sparkjs.dev/docs/lod-getting-started/)
- [SuperSplat 編輯器](https://github.com/playcanvas/supersplat)
- [gsplat 光柵化函式庫](https://github.com/nerfstudio-project/gsplat)

### SCENE-01｜Nano Banana Parallax / Multi-plane Parallax

捲動頁面需要呈現遠近層次時，讓前、中、遠景以不同速度移動

- 2.5D 多平面視差適合插畫導覽、遊戲背景與敘事網頁。把透明前景、主體和遠景分開，近景移動幅度較大，遠景較小。先用現有圖層測運鏡，缺圖時再評估生成工具與費用。
- 依最大位移在畫面外預留延伸區（overscan）。文字可以插在圖層之間，但要檢查物件經過時是否遮住關鍵字。前景遮擋轉場與焦點轉移（rack focus）可留給需要引導視線的段落。
- 用 Playwright 擷取桌面與手機在不同捲動位置的畫面，檢查露底、裁切與文字對比。若真機記憶體占用過高，先降低透明貼圖解析度或減少同時載入的圖層。

#### 查核範圍與授權

2026-12-13　已核對 DemoLab 的分層運鏡與跨尺寸截圖流程，以及 Godot 的捲動倍率原理。未實測手機記憶體用量。

DemoLab 儲存庫標示 Apache-2.0。另查生成服務、原畫、字型和輸出圖層的使用條件。

#### 參考資料

- [DemoLab 多平面視差流程](https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md)
- [Godot 2D 視差教學](https://docs.godotengine.org/en/stable/tutorials/2d/2d_parallax.html)
- [DemoLab 專案與授權](https://github.com/google-gemini/demolab)

### SCENE-02｜NB3 Light Switch / Image-based Relighting

在固定視角插畫中分離各盞燈的亮度變化，讓使用者逐盞調光

- 從同一張底圖製作一張維持原樣的對照圖，再逐盞產生關燈圖。用模糊後的關燈圖與對照圖估算低頻亮度衰減比例，套回底圖以保留原本的細節。
- 以線性光空間合成各盞燈的影響。先核對全部燈光回到原亮度時能否重現底圖，再逐盞關燈，看牆面、窗戶和地面倒影有沒有殘光或誤暗。
- 需要移動光源、霧或反光時，可加入深度圖與法線圖估算表面位置與方向。若要自由繞行或量測實際照度，應另建幾何與照明模型。

#### 查核範圍與授權

2026-12-13　已核對原專案的對照圖、低頻衰減比及線性調光流程。單一場景的效果仍須以目標素材驗證。

NB3 Light Switch 儲存庫標示 MIT。另查原圖、對照圖所用生成服務及模型的條款。

#### 參考資料

- [NB3 Light Switch 拆光流程與即時合成](https://github.com/ammosu/nb3-light-switch)

### RENDER-07｜Depth Map / Normal Map / GLSL Shader

用深度圖控制視差和霧，用法線圖表現隨光源改變的表面細節

- 深度圖可用來控制不同位置的視差或霧量。單張照片估出的相對深度只能判斷遠近，無法直接換算公尺。移動鏡頭會露出原圖遮住的部分，先試小幅位移，再決定要補背景或拆成多層。
- 法線圖記錄表面朝向，可搭配底色（albedo）和粗糙度（roughness）改變受光與高光。它不會改變模型輪廓。若凹凸看起來顛倒，先核對法線的座標空間和 Y 軸方向。
- 在 Three.js 中可先試 MeshStandardMaterial。需要自訂 UV 扭曲或深度混合時，再用 WebGLRenderer 搭配 ShaderMaterial 編寫 GLSL。霧、粒子、畫面空間陰影和泛光（bloom）可按需求加入。逐項開關效果，檢查物件邊緣、遮擋關係與每幀耗時。

#### 查核範圍與授權

2026-12-13　已核對相對深度與公制深度的區別、分層補圖研究及 Three.js 材質介面。未測單圖估計精度或裝置效能。

分別檢查深度模型權重、著色器範例、原圖與材質的授權。

#### 參考資料

- [Depth Anything V2 模型與深度類型](https://github.com/DepthAnything/Depth-Anything-V2)
- [3D Photography 分層補圖研究](https://github.com/vt-vl-lab/3d-photo-inpainting)
- [Three.js 標準材質](https://threejs.org/docs/pages/MeshStandardMaterial.html)
- [Three.js 自訂著色器材質](https://threejs.org/docs/pages/ShaderMaterial.html)
- [MDN WebGL 著色器入門](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Tutorial/Adding_2D_content_to_a_WebGL_context)

### AUTO-03｜Gemini DemoLab / Agent Skills

依研究、前端設計或多層視差需求選用 DemoLab 的工作流程

- 研究題目需要交叉查證時，可參考 deep-research 分工搜尋、回查一手資料並整合引用。要設計網站首屏與互動節奏，可用 gemini-frontend-design 檢查版面、字體、文案和動態效果。
- 捲動式 2.5D 故事頁可參考 nano-banana-parallax，將透明圖層交給 Node.js 與 sharp 處理，再以 Playwright 檢查捲動時的文字對比。只有少量裝飾動效時，先試現有素材與 CSS。
- 可以單獨採用設計檢查步驟。要執行原版視差素材生成腳本，先核對 Gemini API 金鑰、模型可用性、費用與上傳內容，再用一個場景檢查圖層接縫及文字遮擋。

#### 查核範圍與授權

2026-12-13　已核對三個技能的用途與視差素材生成腳本的 API 需求。未執行腳本或重現上游評測。

DemoLab 儲存庫標示 Apache-2.0。服務存取、生成輸出及外部素材需另查。

#### 參考資料

- [Google Gemini DemoLab](https://github.com/google-gemini/demolab)
- [研究與來源查核流程](https://github.com/google-gemini/demolab/blob/main/skills/deep-research/SKILL.md)
- [前端設計流程](https://github.com/google-gemini/demolab/blob/main/skills/gemini-frontend-design/SKILL.md)
- [多平面視差製作流程](https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md)

### AUTO-04｜Automated Visual QA / Playwright / sharp

用基準截圖找出版面變動，另測互動與無障礙需求

- 在 Playwright 固定瀏覽器版本、作業系統、字型、視窗大小與測試資料。用 toHaveScreenshot() 比對手機與桌面版的關鍵畫面，逐一檢視文字溢出、遮擋與換行差異。
- 有動畫的頁面先選好擷取時機，再分別測試一般與減少動態效果（prefers-reduced-motion）模式。鍵盤操作、焦點順序和文字對比另做檢查，截圖一致仍可能漏掉這些問題。
- 需要局部比對時，可用 sharp 裁切指定區域。保留無損基準圖，報告縮圖再轉為 WebP，以免有損壓縮干擾像素比對。

#### 查核範圍與授權

2026-12-13　已核對 Playwright 的截圖比較、動態偏好模擬，以及 sharp 的裁切與 WebP 輸出。尚未建立特定產品的基準圖。

確認測試資料、字型、截圖與圖片處理套件的使用範圍。公開測試報告前移除個資。

#### 參考資料

- [Playwright 基準截圖比較](https://playwright.dev/docs/test-snapshots)
- [Playwright 媒體偏好模擬](https://playwright.dev/docs/api/class-page#page-emulate-media)
- [Playwright 無障礙測試](https://playwright.dev/docs/accessibility-testing)
- [sharp 尺寸與裁切操作](https://sharp.pixelplumbing.com/api-resize/)
- [sharp 圖片輸出格式](https://sharp.pixelplumbing.com/api-output/)

### OPS-02｜Teafox version-backup / SQLite 增量備份

在大幅修改前保存工作目錄，保留未提交的變更，並將舊版還原到新資料夾

- 已有 Git 提交且只要查歷史時，優先用 OPS-01。還需保存未提交的內容或專案沒有 Git 時，可用 version-backup。先暫停寫入、預覽範圍，再用相同排除條件建立還原點。Git 根目錄會讀取受追蹤及未被忽略的未追蹤檔案，另排除連結、相依目錄及部分敏感檔案。
- 每個版本記錄相對路徑、檔案雜湊與區塊清單。SQLite 只寫入缺少的 1 MiB 區塊。檔案仍須重新讀取，前段插入資料可能使後續區塊全部改變。預設的同磁碟備份未加密，需另做異地備份並檢查私人資料。
- 驗證方法：建立兩個版本，增刪檔案並改動大型檔案的末段。用 diff 核對清單、verify 檢查雜湊、restore 將舊版寫到新目錄，再比對原始位元組與現有專案。另在測試副本破壞一個區塊，確認工具拒絕還原。

#### 查核範圍與授權

2026-12-14　Windows、Python 3.12 實測 10 項備份測試通過，含 Git 與非 Git、版本比對、隔離還原、跨專案防護和損壞偵測。未驗證執行中的資料庫一致性、檔案權限完整保留或異地災難復原。

公開提供技能原始碼。再散布前確認技能與備份內容各自的使用權，私人還原點須與公開成品隔離。

#### 參考資料

- [Teafox 版本備份技能與程式](https://github.com/Teafox113/Teafox-Skills/tree/4dfe1207cd52dd364a3993f8a0d90a75f529c80b/skills/version-backup)
- [增量、還原與損壞測試](https://github.com/Teafox113/Teafox-Skills/blob/4dfe1207cd52dd364a3993f8a0d90a75f529c80b/tests/test_backup.py)
- [Python SHA-256](https://docs.python.org/3.12/library/hashlib.html)
- [Python SQLite 交易處理](https://docs.python.org/3.12/library/sqlite3.html)
- [Git 檔案清單與排除規則](https://git-scm.com/docs/git-ls-files)
