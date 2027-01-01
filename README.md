# 回到民國做老蔣 · 烽火群英（同人復刻）

手機優先的歷史題材策略遊戲，使用原生 HTML、CSS、JavaScript 與內聯 SVG；無框架、無建置依賴、無 AI 生成圖片。

*A mobile-first strategy game built with vanilla HTML, CSS, JavaScript and inline SVG.*

## 快速開始

### 離線單文件版

1. 下載或 clone 本倉庫。
2. 在倉庫根目錄執行：

   ```bash
   python3 build.py
   ```

3. 用 Safari、Chrome 或 Edge 打開產生的 `minguo-strategy.html`。

構建腳本不需要第三方 Python 套件。它會依 `game/repairs.json` 校驗分段文本及 SVG 重複坐標，並核對 SHA-256；校驗不一致時會停止，不會靜默產生損壞版本。

### HTTP／GitHub Pages 版

`index.html` 是分段載入入口，需要透過 HTTP 開啟，不能直接雙擊使用。倉庫內的 `.github/workflows/pages.yml` 會把根目錄發布到 GitHub Pages。

## 目前版本：v2.3

- 1937／1940 雙劇本、35 城、27 位人物原型。
- 每月五令、建設、外交、國家方針、史事分支與大事年表。
- 攻守會戰、聯合進攻、主將技、相鄰城市真實增援與敵軍集結預告。
- 六章戰役、11 個成就、戰後復興、無盡經營及新周目＋。
- `localStorage` 自動存檔及 `MG1-` 複製式存檔碼。
- v2.3 優化資源名稱、觸控區域、卡片與彈窗層級、人物及戰鬥小字；不改地圖數據和戰鬥規則。

## 還原原理

本倉庫的 `game/part*.js` 是同一份完整 HTML 的分段文本，不是另一套程式，也沒有刪減內容。`build.py` 會按順序還原並驗證完整性。

v2.3 單文件 SHA-256：

```text
2a4d001a8a128ba9298deffb5327eee14ffee98602f7fc04827d1dab601191c1
```

## 文件結構

```text
.
├── index.html              # HTTP／GitHub Pages 載入入口
├── build.py                # 單文件還原與 SHA-256 校驗
├── game/
│   ├── part01.js … part08.js
│   └── repairs.json        # 分段來源與 SVG 修復規則
└── .github/workflows/
    └── pages.yml           # GitHub Pages 部署
```

## 操作

1. 點城市查看守軍、補給、城防、建設和主將。
2. 從相鄰城市調兵；進攻前查看推薦兵力與聯合進攻。
3. 每回合可推進、圍困、撤兵，也可自動結算。
4. 每月有五道命令，用於延攬、建設、外交等行動。
5. 處理前線軍議與史事待議後，再推進下月。

## 自檢

- 375×812 與 430×932：無橫向溢出、無控制台錯誤、無破圖。
- 29 項功能回歸全數通過。
- 1937、1940 各連續結算 12 個月：無負兵力、NaN 或控制台錯誤。
- 分段來源經 `build.py` 還原後，與本地單文件逐字節一致。

## 聲明

同人非營利復刻原型，與原作開發商或發行商無關。歷史人物、數值、事件與分支均為遊戲設定，不代表真實立場或嚴謹史料。美術為原創內聯 SVG，不包含官方宣傳圖。
