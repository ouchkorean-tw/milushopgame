const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:400,height:400},deviceScaleFactor:3});
await p.goto('http://localhost:8768/game/index.html');await p.waitForTimeout(1500);
for(const k of process.argv.slice(2)){const src=await p.evaluate(k=>IMG[k],k);
 await p.evaluate(src=>{document.body.innerHTML=`<img id="i" src="${src}" style="height:300px">`;document.body.style.background='transparent'},src);await p.waitForTimeout(200);
 await p.locator('#i').screenshot({path:k+'.png',omitBackground:true});console.log('ok',k)}
await b.close()})();
