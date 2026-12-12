# 把技術庫交給 AI 使用

依工具能讀取的資料，選一個入口即可。上傳檔案後，對話使用的是上傳當時的版本。

| 工具能讀取什麼 | 建議提供的資料 |
| --- | --- |
| 一份附件 | [AI_CONTEXT.md](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/AI_CONTEXT.md) 含選型原則、六個範例和 37 張卡片 |
| 公開網址 | [JSON 索引](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/technology-index.json) 或 [Markdown 單檔](https://raw.githubusercontent.com/Teafox113/Teafox-Technology-Library/main/AI_CONTEXT.md) |
| 本機儲存庫 | [目錄](CATALOG.md) 與相關的 `knowledge/*.md` |
| 少量文字 | 只貼兩三張候選卡片，保留 ID、來源與查核狀態 |
| 文件檢索系統 | 按卡片匯入，保存版本、Git 提交、ID、來源與授權欄位 |

## 可直接使用的提問

> 我的專案是＿＿，目前用＿＿，需要支援＿＿。最重要的限制是＿＿。請先查閱 Teafox Technology Library，找出與問題最相關的卡片。比較維持現有做法與一個可行替代方案，說明適用條件、限制、成本和驗證方法。請附上卡片 ID 與原始來源，明確指出哪些說法還沒查證。若無法開啟技術庫，請直接告知。

做桌寵時可先問「只需要眨眼和張嘴，採用 ANIM-02 會比 ANIM-01 多解決什麼問題？」如果答案提到實測效能，可要求提供使用的版本、裝置和測試條件。

## 本機專案

在支援專案指引的環境中，可把下列文字加入該專案的指引，將路徑換成本機實際位置。

```text
規劃功能或選擇技術時，先查閱 <技術庫路徑>/technology-index.json 和相關卡片。
依本專案的需求比較現有做法和可行替代方案，說明限制及取捨，不必強制導入。
```

若有命令列工具，可從其他目錄使用腳本的完整路徑。

```sh
python "/path/to/Teafox-Technology-Library/techlib.py" search "視差" --json
python "/path/to/Teafox-Technology-Library/techlib.py" compare ANIM-01 ANIM-02 --json
```

## 更新與重現

- 想要最新資料時，使用上方的 `main` 連結。若要重現某次選型，將網址中的 `main` 換成當時完整的 Git 提交碼。
- 附件、已複製的卡片和外部檢索索引都需要另行更新。此庫沒有內建 MCP 伺服器或語意索引。
- [AGENTS.md](AGENTS.md)、[CLAUDE.md](CLAUDE.md) 與 [GEMINI.md](GEMINI.md) 供支援相應格式的工具讀取。實際載入範圍由使用環境決定。
- 只查詢技術時不需要 GitHub 寫入權限。需要接手維護時，再讀 [HANDOFF.md](HANDOFF.md)。
