# Reels 宣傳影片工具（12/23 聖誕上架版）

這裡是 `../launch-1223-reels-edit-v4.md` 用到的錄影和合成程式。下一支宣傳片（例如第二單元）可以從這裡改起。

## 需要準備
- 遊戲 HTML：用本機伺服器開，`python3 -m http.server 8765`，網址是 `game/index.html`。
- 字體：放在 `cards/`，檔名要一致：貓啃什錦黑 `maoken.ttf`、Gamja Flower `gamja.ttf`、Noto Color Emoji `emoji.ttf`。字體由本人提供，沒有放進 repo。
- Node 要有 Playwright，Python 要有 Pillow 和 numpy，另外要 ffmpeg。

## 流程
1. **錄影**：執行 `node rec/x.js <存檔狀態.json 絕對路徑> <步驟.json> <輸出資料夾>`。
   - 用虛擬時鐘一格一格截圖，輸出 1080×1920、30fps 的畫面序列。
   - 步驟寫法可以參考 `rec/full.json`（完整流程）和 `rec/r6.json`（上架段）。
2. **畫遊戲裝飾**：執行 `node deco.js`，把遊戲裡的聖誕插圖輸出成 PNG。
3. **做字幕動畫**：字幕文字和動態寫在 `cards/caps.json`，執行 `node cards/caprender.js` 輸出透明 PNG 序列。字幕的樣式和動畫在 `cards/cap.html`。
4. **合成影片**：執行 `python3 compose3.py <錄影資料夾> cards deco out.mp4`。
   - 版面、各段的時間軸、轉場都在這支程式裡。
   - 加 `--check <資料夾> <幀號,...>` 可以只輸出幾張檢查用的畫面。
5. **音效**：執行 `python3 sfx.py sfx.wav` 產生音效，再用 ffmpeg 合進影片（`-c:v copy -c:a aac`）。
6. **封面**：執行 `python3 covfinal.py`，產生跟帳號其他貼文同風格的封面。

## 宣傳素材（限動、精選動態）
- 預告限動：`python3 story/teaser.py`
- 暗號教學 4 張：先用 `rec/c1.json` 或 `rec/c3.json` 錄兌換畫面的截圖，再執行 `python3 story/guide.py`
- 引導頁：`python3 story/pointer.py`
- 精選動態封面：`python3 hl/covers.py`
- 封面草稿比較：`python3 covopt.py`

這些程式寫的是暫存區的相對路徑（out/、rec/oC/、cards/、deco/），在新的環境要先建好這些資料夾，或改成新路徑。
完整上架流程看 `../launch-playbook.md`。
