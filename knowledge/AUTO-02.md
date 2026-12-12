# AUTO-02｜CLI / MCP / RAG

先以命令列查詢技術卡，再按跨工具共用與文件檢索需求擴充

- 在本機查技術庫，先用 techlib.py 的 list、search、show、compare，四個查詢命令都能加 --json。search 依關鍵字排序，compare 並列指定條目。維護時用 sync 重新產生 Markdown，用 validate 檢查資料與生成檔。
- 多個 AI 應用程式需要呼叫同一套查詢時，可評估模型上下文協定（MCP），將查詢公開為工具，或將技術卡提供為可讀取的資源。只供單一腳本使用時，直接讀 JSON 較容易維護。
- 問題需要跨文件整理證據時，可用檢索增強生成（RAG），先找出相關段落，再交給模型作答。用已知答案的問題檢查能否找到正確的條目、版本與原文。
- 本庫尚未實作自動推薦、授權查詢、MCP 伺服器或語意索引。接入外部資料前，另查更新頻率、API 用量限制與資料使用條件。

## 查核範圍與授權

2026-12-13　已對照本庫 techlib.py 的六個命令、查詢排序及輸出格式，並核對 MCP 與 RAG 的用途。未建置外部檢索服務。

若建立外部索引，先核對來源文件的擷取、儲存與再散布條件，以及所用服務的條款。

## 參考資料

- [MCP 架構說明](https://modelcontextprotocol.io/docs/learn/architecture)
- [RAG 原始論文](https://arxiv.org/abs/2005.11401)
- [Microsoft 的檢索增強生成概述](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)
