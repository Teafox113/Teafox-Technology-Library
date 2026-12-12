# AUTO-03｜Gemini DemoLab / Agent Skills

依研究、前端設計或多層視差需求選用 DemoLab 的工作流程

- 研究題目需要交叉查證時，可參考 deep-research 分工搜尋、回查一手資料並整合引用。要設計網站首屏與互動節奏，可用 gemini-frontend-design 檢查版面、字體、文案和動態效果。
- 捲動式 2.5D 故事頁可參考 nano-banana-parallax，將透明圖層交給 Node.js 與 sharp 處理，再以 Playwright 檢查捲動時的文字對比。只有少量裝飾動效時，先試現有素材與 CSS。
- 可以單獨採用設計檢查步驟。要執行原版視差素材生成腳本，先核對 Gemini API 金鑰、模型可用性、費用與上傳內容，再用一個場景檢查圖層接縫及文字遮擋。

## 查核範圍與授權

2026-12-13　已核對三個技能的用途與視差素材生成腳本的 API 需求。未執行腳本或重現上游評測。

DemoLab 儲存庫標示 Apache-2.0。服務存取、生成輸出及外部素材需另查。

## 參考資料

- [Google Gemini DemoLab](https://github.com/google-gemini/demolab)
- [研究與來源查核流程](https://github.com/google-gemini/demolab/blob/main/skills/deep-research/SKILL.md)
- [前端設計流程](https://github.com/google-gemini/demolab/blob/main/skills/gemini-frontend-design/SKILL.md)
- [多平面視差製作流程](https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md)
