# 試用 Reels（15 秒，無聲，不分季節）2026-12-26

遊戲 v51.9（origin/main 的 game/index.html，在本機 8767 埠開）。遊戲檔沒有改。

- `rec/clock.js` 把虛擬時鐘固定在 2027-01-10 19:00（台灣時間），所以遊戲顯示一般版，不是聖誕版。
- 錄影順序：`p1.json` 開新存檔（名字 민지，教學旗標全開）→ `s1.json` 書房 S1 → `s2.json` 櫃台 S2、第 2 題 S3 → `s4.json` BLUE HOUR 舞台 S4 → `s4b.json` 多看幾場收集紙膠帶 → `sj.json` 快節奏手帳 J1a–N2、Z。每一步從上一步存下的存檔開始。
- 手帳位置：票根 31,28 s1.3 −4°、粉紅紙膠帶 21,17 s0.55 −9°、舞台照片 72,42 s1.3 5°、藍色應援棒貼紙 88,66 6°、便條 33,75 s1.15 −3°「오늘 공연／진짜 좋았다!」。
- 第 3 題在 S3 第 66 格才出現，剪輯只用到第 65 格。職業模糊範圍 (872,864,1002,934)。
- 合成：`python3 compose_trial.py REC CARDS DECO OUT.mp4 [--alt]`；`--alt` 把第 4 張字卡換成「演唱會」。字卡先跑 `node cards/caprender.js`（alt 版：`node caprender.js "" caps_alt.json _alt`）。裝飾貼紙用 `d.js` 從遊戲裡的 stkArt / washiArt 輸出。
