// usage: node x.js state.json steps.json outdir   (state optional "-")
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [st,stepsF,out]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const steps=JSON.parse(fs.readFileSync(stepsF,'utf8'));
const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
const ctx=await b.newContext({viewport:{width:360,height:640},deviceScaleFactor:3,storageState:st!=='-'&&fs.existsSync(st)?st:undefined,hasTouch:true});
await ctx.addInitScript({path:__dirname+'/../rec/clock.js'});
const p=await ctx.newPage();p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.goto('http://localhost:8765/game/index.html');await p.waitForLoadState('networkidle');
let n=0,rec=false,shotN=0,recDir=out;const frame=async()=>{try{await p.evaluate(()=>__advance(1000/30));}catch(e){await p.waitForLoadState('networkidle');return;}if(rec)await p.screenshot({path:`${recDir}/f${String(n++).padStart(5,'0')}.png`});};
const wait=async ms=>{for(let i=0;i<Math.round(ms*30/1000);i++)await frame();};
const cursor=async(x,y)=>{if(rec)await p.evaluate(([x,y])=>window.__tap&&__tap(x,y),[x,y]);};
for(const s of steps){
 if(s.rec!==undefined){rec=!!s.rec;if(s.rec){recDir=`${out}/${s.rec}`;fs.mkdirSync(recDir,{recursive:true});n=0;}}
 if(s.wait)await wait(s.wait);
 if(s.sel){if(s.opt&&!(await p.locator(s.sel).filter({visible:true}).count())){console.log('skip',s.sel);continue;}const l=p.locator(s.sel).filter({visible:true}).first();await l.scrollIntoViewIfNeeded({timeout:5000}).catch(()=>{});const bb=await l.boundingBox();if(!bb){console.log('NOTFOUND',s.sel);break;}const x=bb.x+bb.width/2+(s.dx||0),y=bb.y+bb.height/2+(s.dy||0);await cursor(x,y);if(s.js){await l.evaluate(e=>e.click());}else await p.touchscreen.tap(x,y);console.log('click',s.sel,x|0,y|0);}
 if(s.xy){await cursor(...s.xy);await p.touchscreen.tap(...s.xy);}
 if(s.adv){for(let i=0;i<s.adv;i++){const has=s.until?await p.locator(s.until).filter({visible:true}).count():!(await p.locator('#dlg').count());if(has){console.log('until hit',i);break;}await p.touchscreen.tap(180,540);await wait(s.gap||1500);}}
 if(s.ans){for(let q=0;q<s.ans;q++){const t=await p.evaluate(()=>{try{const c=R.cs[R.ci],st=c.steps[R.si];return {o:st.o[st.a],t:st.t,si:R.si}}catch(e){return null}});console.log('ans',JSON.stringify(t));if(!t)break;const l=p.locator('[data-act=pick]').filter({hasText:t.o}).first();await l.evaluate(e=>e.click());await wait(2500);}}
 if(s.fill)await p.fill(s.fill[0],s.fill[1]);
 if(s.eval)console.log('eval',JSON.stringify(await p.evaluate(s.eval)).slice(0,1500));
 if(s.shot){await p.screenshot({path:`${out}/${s.shot}.png`});}
}
const list=await p.evaluate(()=>[...document.querySelectorAll('[data-act],button')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&r.bottom>0&&r.top<640}).map(e=>{const r=e.getBoundingClientRect();return `${e.dataset.act||'-'}|${Object.entries(e.dataset).filter(([k])=>k!=='act').map(([k,v])=>k+'='+v).join(',')}|${(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').slice(0,30)}|${r.x|0},${r.y|0},${r.width|0}x${r.height|0}`}));
console.log(list.join('\n'));
await p.screenshot({path:`${out}/end.png`,scale:'css'});
if(st!=='-')await ctx.storageState({path:st});console.log('frames',n);await b.close();})();
