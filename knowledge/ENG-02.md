# ENG-02｜Python / OpenCV / Pillow

用 Pillow 批次裁切與合成素材，需要辨識輪廓再加 OpenCV

- 整理角色部件、透明 PNG 或 Sprite Sheet 時，可用 Python 搭配 Pillow 依座標裁切、套用遮罩、合成及轉檔。若部件位置不固定，可先用 OpenCV 分析輪廓與內外層關係，再決定切割範圍。
- Pillow 的 RGBA 與 OpenCV 常用的 BGR、BGRA 通道順序不同。交換資料時明確指定轉換方式，用紅藍色塊和半透明邊緣檢查色偏、黑邊及透明度。
- Chrome 擴充功能若只需要處理好的素材，可在建置時先執行 Python。若需在使用者電腦上即時處理，先評估瀏覽器原生功能，再衡量另裝並註冊 Native Messaging 主機的成本。

## 查核範圍與授權

2026-12-13　已核對 Pillow 裁切與遮罩、OpenCV 輪廓及色彩轉換和 Chrome 原生訊息機制。尚未測試特定圖檔或部署流程。

若將處理工具一起交付，請列出實際打包的 Python 套件、編解碼器與原生元件並核對授權。

## 參考資料

- [Pillow 圖像操作教學](https://pillow.readthedocs.io/en/stable/handbook/tutorial.html)
- [OpenCV 輪廓階層](https://docs.opencv.org/4.x/d9/d8b/tutorial_py_contours_hierarchy.html)
- [OpenCV 色彩轉換](https://docs.opencv.org/4.x/d8/d01/group__imgproc__color__conversions.html)
- [Chrome 擴充功能與原生程式通訊](https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging)
