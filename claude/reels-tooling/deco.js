const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:360,height:640},deviceScaleFactor:4});
await p.goto('http://localhost:8765/game/index.html');await p.waitForTimeout(1500);
const names=['xTree','xFlake','xSanta','xWreath','xLights','xStub','xTicket','xCard','xWashi','xPhoto'];
for(const n of names){const r=await p.evaluate(n=>{try{const f=eval(n);let v=typeof f==='function'?f(0,200,10,8,6,2):f;return typeof v==='string'?v:null}catch(e){return 'ERR '+e.message}},n);
 console.log(n,(r||'null').slice(0,80));
 if(r&&!r.startsWith('ERR')){await p.evaluate(([n,svg])=>{document.body.innerHTML=`<div id="d" style="display:inline-block;background:transparent;width:120px">${svg.startsWith('<svg')?svg:'<svg viewBox="0 0 220 40" width="220">'+svg+'</svg>'}</div>`;document.body.style.background='transparent';},[n,r]);
  try{await p.locator('#d').screenshot({path:n+'.png',omitBackground:true});}catch(e){console.log('shotfail',n)}}}
await b.close();})();
