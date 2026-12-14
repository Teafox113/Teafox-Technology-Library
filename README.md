# Teafox Technology Library

**技術選型筆記** · v1.2.0 · 2026-12-14 · 11 類、38 組技術 · 繁體中文

做一個會隨滑鼠移動的插畫場景，需要完整的 3D 引擎嗎？如果鏡頭只移動一小段，先把前景、主體和背景分開，測試三層視差。如果觀眾還要繞到物件背後，再評估建模和 3D 渲染的成本。

這個技術庫從這類問題出發。每張卡片說明適用情境、取捨、驗證方式與資料來源。你可以直接閱讀，也可以把卡片交給 AI，比較新方案與手上的做法。

[瀏覽技術目錄](CATALOG.md) · [看六個專案例子](architectures/README.md) · [下載 AI 單檔](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/AI_CONTEXT.md) · [讀取 JSON](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/technology-index.json)

## 從手上的問題開始

| 想做的事 | 建議先讀 | 先確認什麼 |
| --- | --- | --- |
| 做有遠近層次的互動插畫 | [拆圖](knowledge/ART-04.md) → [多層視差](knowledge/SCENE-01.md) → [重新打光](knowledge/SCENE-02.md) | 畫面移到邊緣時，背景會不會露出缺口？ |
| 選 2D 遊戲框架 | [PixiJS](knowledge/GAME-01.md) 與 [Phaser](knowledge/GAME-02.md) | 已經有遊戲邏輯，還是也需要場景、輸入與碰撞管理？ |
| 讓角色眨眼、說話 | [分層動畫](knowledge/ANIM-01.md) 與 [網格變形](knowledge/ANIM-02.md) | 換幾張眼睛和嘴形圖就夠了嗎？轉頭時要顯示哪些原本看不見的部位？ |
| 呈現可走動的 3D 場景 | [Three.js](knowledge/GAME-03.md) 與 [3D Gaussian Splatting](knowledge/RENDER-06.md) | 只要觀看，還是需要量測距離、碰撞和物件互動？ |
| 在本機執行語言模型 | [本機推論](knowledge/AI-01.md) 與 [混合推論](knowledge/AI-02.md) | 同一模型與提示下，記憶體峰值和第一個 token 的等待時間各是多少？ |
| 發布桌面工具 | [桌面封裝](knowledge/ENG-03.md) → [畫面測試](knowledge/AUTO-04.md) → [版本管理](knowledge/OPS-01.md) | 哪些功能必須使用作業系統權限？要支援哪些螢幕尺寸？ |
| 保存尚未提交的修改 | [Git 版本管理](knowledge/OPS-01.md) → [本機還原點](knowledge/OPS-02.md) | 要納入哪些檔案？能否在新目錄還原並通過驗證？ |

## 讓 AI 參與選型

[Teafox Skills](https://github.com/Teafox113/Teafox-Skills) 收錄可獨立使用的通用技能，包含專案初始化、交接、備份、驗收、試玩部署與技術庫維護。

把 [AI_CONTEXT.md](AI_CONTEXT.md) 上傳到對話，或提供[原始檔網址](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/AI_CONTEXT.md)。支援讀取儲存庫的工具可先查 [JSON 索引](technology-index.json)，只載入相關卡片。

> 我正在做一個手機網頁，想讓插畫隨捲動呈現遠近層次。目前只有一張圖，希望維持現有的 HTML 和 CSS。請查閱 Teafox 技術庫，比較保留現有做法與導入其他技術的成本，列出相關卡片 ID、限制、來源和一個能在真機上驗證的小實驗。

把範例的目標、平台與限制換成你的專案條件。若模型無法讀取網址，請提供檔案或卡片原文。詳見[跨 AI 使用指南](USE_WITH_ANY_AI.md)。

## 在本機查詢

已安裝 Git 與 Python 3.9 以上版本即可使用，查詢工具只用 Python 標準函式庫。

```sh
git clone https://github.com/Teafox113/Teafox-Technology-Library.git
cd Teafox-Technology-Library
python techlib.py list
python techlib.py search "視差" --json
python techlib.py show SCENE-01
python techlib.py compare GAME-01 GAME-02
```

`search` 依關鍵字匹配排序，`compare` 按指定順序列出卡片。這些命令在本機讀檔，不會把查詢送到外部服務，也不會下載模型。關鍵字搜尋不會自動推薦工具或判定商用資格。

## 資料可信度與維護

- **閱讀卡片**時，請區分上游文件、本庫建議與實測。收錄工具只表示它值得評估。採用前仍須核對所用版本、硬體、相依套件及授權。
- **更新條目**時，從 [technology-index.json](technology-index.json) 修改，再執行 `python techlib.py sync` 與 `python -O techlib.py validate`。同步會更新目錄、卡片和 AI 單檔。詳見[維護指南](CONTRIBUTING.md)。
- **查核版本**可從 [GitHub 公開儲存庫](https://github.com/Teafox113/Teafox-Technology-Library) 的 `main` 分支取得最新內容。[發布紀錄](publication.json) 保存已核對的來源提交與檔案雜湊。[驗證紀錄](verification/2026-12-13.md) 說明測試涵蓋範圍。

[版本紀錄](CHANGELOG.md) · [維護交接](HANDOFF.md) · [Git 同步與發布](PUBLISH.md)

原創文件及目錄依 [CC BY 4.0](LICENSE) 提供，原創程式和技能檔採 [MIT](LICENSE-MIT)，均限於貢獻者有權授權的部分。第三方程式、模型、字型與素材另見[第三方權利說明](THIRD_PARTY_NOTICES.md)。
