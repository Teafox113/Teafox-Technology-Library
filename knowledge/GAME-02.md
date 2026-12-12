# GAME-02｜Phaser

2D 網頁遊戲需要場景切換與碰撞時，可優先評估 Phaser

- 像素 RPG、平台跳躍、塔防或電子雞都能用 Scene 分開管理載入畫面、選單和關卡。只有角色展示或點擊互動時，也可選 PixiJS（GAME-01）。
- 角色和地板只需矩形或圓形碰撞框時，先試 Arcade Physics。它的矩形碰撞框會維持軸向，即使圖像旋轉也一樣。需要可旋轉的剛體、多邊形或關節時，再評估 Matter Physics。
- 兩套物理系統的物件無法直接互撞。先用一小段關卡測試跳躍落點、牆角和移動平台，再決定碰撞形狀與物理系統。若要推出桌面安裝版，另評估封裝與輸入相容性。

## 查核範圍與授權

2026-12-13　已核對 Phaser 的場景用途、兩套物理系統的形狀限制與互動範圍。關卡手感及桌面封裝尚待驗證。

Phaser 主儲存庫標示 MIT。第三方外掛、關卡與素材須另查。

## 參考資料

- [Phaser 場景管理](https://phaser.io/oss/docs/phaser/concepts/scenes)
- [Phaser 物理系統比較](https://phaser.io/oss/docs/phaser/concepts/physics)
- [Phaser 原始碼與授權](https://github.com/phaserjs/phaser)
