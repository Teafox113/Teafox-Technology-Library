# Teafox Technology Library

**跨 AI 廠牌的技術選型與開發知識庫。** Vendor-neutral technical knowledge for people and AI agents.

版本 **1.1.1** · 更新 **2026-12-13** · **37 組技術條目** · 繁體中文為主、保留英文名稱。

本庫保存技術原理、工具來源、適用情境、限制及整合構想。收錄代表可評估，不代表必須使用、已安裝或已取得第三方商用授權。

## 新對話從這裡開始

1. 讀取 [HANDOFF.md](HANDOFF.md)，確認實際完成狀態及下一步。
2. 讀取 [AGENTS.md](AGENTS.md) 的選型規則。
3. 用 [CATALOG.md](CATALOG.md) 或 [technology-index.json](technology-index.json) 找到相關條目。
4. 只想提供一個檔案給 AI：使用 [AI_CONTEXT.md](AI_CONTEXT.md)。它包含版本、規則、架構與全部條目。

**發布狀態：此版本已準備成獨立 Git 儲存庫；交付時尚未推送 GitHub。** 預定名稱為 `Teafox113/Teafox-Technology-Library`。名稱只是目的地，不能當成已存在的公開網址；請依 [publication.json](publication.json) 及實際遠端查核。完成發布後更新本段與交接狀態。

## 技術範圍

| 方向 | 代表內容 |
| --- | --- |
| 遊戲與圖形 | PixiJS、Phaser、Three.js、Godot、Canvas、WebGL、WebGPU |
| 2.5D 與場景 | Sprite Stacking、多平面視差、Nano Banana Parallax、NB3 Light Switch |
| 3D 與素材 | Gaussian Splatting、Spark、SuperSplat、Blender、Voxel、Tripo |
| 角色與特效 | Cutout、Keshin2D、Live2D、Spine、Kimodo、Ming Design Layer、PixelFX |
| 本地 AI | LM Studio、llama.cpp、Ollama、Strata、MoE 推論概念 |
| 開發方法 | DemoLab、Agent Skills、Playwright、Ego Lite、Visual QA、CLI、MCP、RAG |
| 工程與介面 | Rust、WASM、Python、React、TypeScript、Tauri、Electron、Git |

全部卡片與來源見 [技術目錄](CATALOG.md)；組合方式見 [架構筆記](architectures/README.md)。

## 讓任意 AI 使用

技術庫以 UTF-8 Markdown、JSON 與 Python CLI 提供內容，不需要特定 AI API 或訂閱。能否自動讀取取決於各 AI 的宿主工具、檔案權限與網路能力。

| 環境 | 使用方式 |
| --- | --- |
| 支援上傳文件的對話 AI | 上傳 `AI_CONTEXT.md`，並貼入下方指令 |
| 支援讀取網址的 AI | 發布後提供 README、原始 Markdown 或 JSON 的確切網址 |
| 本機開發代理 | 在該專案指令中指定本庫的可讀路徑 |
| 本地模型 | 由 RAG 前端匯入，或由代理執行 CLI 後提供查詢結果 |
| 沒有檔案／網路工具的模型 | 貼上與任務相關的卡片文字 |

可直接使用的指令：

> 請讀取 Teafox Technology Library 的 HANDOFF.md、AGENTS.md 與 technology-index.json，或我提供的 AI_CONTEXT.md。在規劃功能與技術選型時，主動提出相關技術 ID、用途、替代方案、限制與來源；保留現有架構並按需求取捨。無法存取時請明確說明。區分歷史筆記、官方文件與實測結果。每完成一個實質步驟，更新交接紀錄並保存。

`CLAUDE.md`、`GEMINI.md` 與 `AGENTS.md` 是入口，不會讓其他專案或新對話自動取得此資料夾。詳見 [USE_WITH_ANY_AI.md](USE_WITH_ANY_AI.md)。

## 查詢工具

Python 3.9 以上，只有標準函式庫。查詢不執行上游程式、不下載模型、不呼叫 AI API。

```sh
python techlib.py list
python techlib.py search "2.5D" --json
python techlib.py search "光照"
python techlib.py show SCENE-02
python techlib.py compare GAME-01 GAME-02
python techlib.py validate
```

搜尋使用關鍵字排序；`compare` 並列資料，交由使用者或 AI 分析。這不是語意搜尋，也不自動判定最佳技術。

## 更新方式

`technology-index.json` 是技術條目的唯一編輯來源；規則與架構另保存在 `AGENTS.md`、`architectures/README.md`。不要手動修改生成卡片、CATALOG 或 AI_CONTEXT。

```sh
python techlib.py sync
python -O techlib.py validate
python -m unittest discover -s tests -v
```

`sync` 先檢查所有資料和路徑，再逐檔原子替換。整套檔案不是單一交易；若程序中斷，`validate` 可檢查不一致。資料更新後也更新 CHANGELOG 和 HANDOFF，再用 Git 保存。詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。

## Git 保存與發布

交付包含原始檔與完整 Git bundle，可在其他環境還原提交紀錄。已存在的 Git 專案不需要重新初始化，也不應被本庫覆蓋。

若在解壓後最外層找到 bundle，可執行：

```sh
git clone --branch main Teafox-Technology-Library-v1.1.1.bundle Teafox-Technology-Library-Git
cd Teafox-Technology-Library-Git
git remote -v
python techlib.py validate
```

clone 自 bundle 的 `origin` 指向本地檔案，與 GitHub 無關。確認後再依 [PUBLISH.md](PUBLISH.md) 改用既有 GitHub 連線完成發布；不要改動其他產品的 remote。

## 驗證與授權

本次驗證技術庫資料一致性、查詢及錯誤處理。沒有逐項重查上游 LICENSE、安裝第三方工具或實測其效能。歷史敘述保留待查核標記。MCP server、公開網站及語意索引尚未實作。

本庫未附第三方截圖、影片、字型、模型權重或完整原始碼。原創文件依 [LICENSE](LICENSE) 採 CC BY 4.0；原創程式及既有 Skill 原始檔採 [MIT](LICENSE-MIT)，以有權授權的部分為限。第三方權利見 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
