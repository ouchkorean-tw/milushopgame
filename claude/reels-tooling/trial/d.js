const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:360,height:640},deviceScaleFactor:4});
await p.goto('http://localhost:8767/game/index.html');await p.waitForTimeout(1500);
const L=[['stkArt','s_star'],['stkArt','s_heart'],['stkArt','s_note'],['stkArt','s_cloud'],['stkArt','s_stb'],['stkArt','s_moon'],['washiArt','w_pink'],['washiArt','w_blue'],['stubArt','st_c0']];
for(const [f,id] of L){const r=await p.evaluate(([f,id])=>{try{return eval(f)(id)}catch(e){return 'ERR '+e.message}},[f,id]);
 if(!r||r.startsWith('ERR')){console.log(id,r);continue}
 await p.evaluate(svg=>{document.body.innerHTML=`<div id="d" style="display:inline-block;width:120px">${svg}</div>`;document.body.style.background='transparent'},r);
 await p.locator('#d').screenshot({path:id+'.png',omitBackground:true});console.log('ok',id)}
await b.close()})();
