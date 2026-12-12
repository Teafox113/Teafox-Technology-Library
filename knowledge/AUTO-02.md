# AUTO-02｜CLI / MCP / RAG

工具與知識庫整合

- CLI：將資料擷取或工作流程包成命令，輸出 JSON 等結構化結果；MCP：標準化 AI 工具介面；RAG：以文件索引與檢索提供知識，不等於模型重新訓練。
- 適用：公開資料查詢、跨 AI 共用技術庫、研究文件及本地模型知識庫。資料來源需確認 API 授權、頻率限制、延遲與再散布條款，避免把網站可瀏覽等同免費即時商用資料。
- 本庫的 techlib.py 已提供 list、search、show、compare、sync、validate。查詢可加 --json，search 依關鍵字排序。自動推薦、授權查詢、MCP server 與語意索引尚未實作。
- 來源：https://modelcontextprotocol.io/

## 驗證與授權
歷史研究紀錄；本次未重新查核上游，未本機實測。

目前版本授權待查；程式、模型權重、素材與服務條款分別確認。
