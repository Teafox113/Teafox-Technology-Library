# 維護與貢獻

## 修改哪個檔案

| 要更新的內容 | 編輯來源 |
| --- | --- |
| 技術卡的名稱、用途、限制、出處與查核紀錄 | [technology-index.json](technology-index.json) |
| AI 選型方式 | [AGENTS.md](AGENTS.md) |
| 專案組合與驗證步驟 | [architectures/README.md](architectures/README.md) |
| 生成格式、搜尋或資料驗證 | [techlib.py](techlib.py) 和 [回歸測試](tests/test_techlib.py) |

保留既有 ID。新條目可比照同類卡片，使用唯一的 `分類-編號`，並讓 `category` 與 ID 前綴一致，`path` 為 `knowledge/<ID>.md`。條目有變動時更新索引的 `updated` 日期。

- `summary` 用一句話說明適用情境。將具體取捨、限制和一個可操作的驗證方法放在 `notes`。
- `sources` 放來源網址，優先採作者或官方文件。`source_titles` 依相同順序提供連結名稱，數量要與網址一致。舊資料省略此欄時仍會列出網址。
- `verification` 記錄查核日期、證據範圍與待測項目。`license_status` 分開記錄程式、素材、模型或服務的使用條件。

## 同步與驗證

```sh
python techlib.py sync
python techlib.py validate
python -O techlib.py validate
python -m unittest discover -s tests -v
git diff --check
git status --short
```

`sync` 會重新產生 `knowledge/*.md`、`CATALOG.md` 和 `AI_CONTEXT.md`。它先驗證資料與路徑，再逐檔替換。若中途中斷，請重新執行並驗證。遇到符合 ID 格式卻不在索引內的卡片，先檢查其來源，工具會保留檔案並報錯。

`validate` 檢查資料結構和生成內容的一致性。連結是否可用、說法是否有依據，以及授權是否涵蓋預定用途，都需要另外審閱。

## 提交前

每完成重要步驟更新 [HANDOFF.md](HANDOFF.md)，在 [CHANGELOG.md](CHANGELOG.md) 摘述讀者會看到的改變。檢查差異、來源與授權，排除私人資料、登入資訊和未取得權利的素材。依 [PUBLISH.md](PUBLISH.md) 同步。
