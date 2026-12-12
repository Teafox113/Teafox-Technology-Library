# AUTO-04｜Automated Visual QA / Playwright / sharp

用基準截圖找出版面變動，另測互動與無障礙需求

- 在 Playwright 固定瀏覽器版本、作業系統、字型、視窗大小與測試資料。用 toHaveScreenshot() 比對手機與桌面版的關鍵畫面，逐一檢視文字溢出、遮擋與換行差異。
- 有動畫的頁面先選好擷取時機，再分別測試一般與減少動態效果（prefers-reduced-motion）模式。鍵盤操作、焦點順序和文字對比另做檢查，截圖一致仍可能漏掉這些問題。
- 需要局部比對時，可用 sharp 裁切指定區域。保留無損基準圖，報告縮圖再轉為 WebP，以免有損壓縮干擾像素比對。

## 查核範圍與授權

2026-12-13　已核對 Playwright 的截圖比較、動態偏好模擬，以及 sharp 的裁切與 WebP 輸出。尚未建立特定產品的基準圖。

確認測試資料、字型、截圖與圖片處理套件的使用範圍。公開測試報告前移除個資。

## 參考資料

- [Playwright 基準截圖比較](https://playwright.dev/docs/test-snapshots)
- [Playwright 媒體偏好模擬](https://playwright.dev/docs/api/class-page#page-emulate-media)
- [Playwright 無障礙測試](https://playwright.dev/docs/accessibility-testing)
- [sharp 尺寸與裁切操作](https://sharp.pixelplumbing.com/api-resize/)
- [sharp 圖片輸出格式](https://sharp.pixelplumbing.com/api-output/)
