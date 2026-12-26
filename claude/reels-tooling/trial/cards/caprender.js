const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const caps=JSON.parse(fs.readFileSync(__dirname+'/'+(process.argv[3]||'caps.json')));const only=process.argv[2];
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:340}});
await p.goto('file://'+__dirname+'/cap.html');
for(const [k,c] of Object.entries(caps)){if(only&&k!==only)continue;
 const dir=`${__dirname}/cap_${k}${process.argv[4]||''}`;fs.mkdirSync(dir,{recursive:true});
 await p.evaluate(s=>setup(s),c.spec);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 for(let i=0;i<c.n;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.png`,omitBackground:true});}
 console.log(k,c.n);}
await b.close();})();
