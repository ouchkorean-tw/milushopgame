(()=>{let now=0;const base=new Date("2027-01-10T19:00:00+08:00").getTime();const timers=new Map();let id=1;let rafs=[];
const oD=Date;class D extends oD{constructor(...a){a.length?super(...a):super(base+now)}static now(){return base+now}}window.Date=D;
performance.now=()=>now;
window.setTimeout=(f,ms=0,...a)=>{const i=id++;timers.set(i,{t:now+Math.max(0,ms),f,a});return i};
window.setInterval=(f,ms=0,...a)=>{const i=id++;timers.set(i,{t:now+Math.max(1,ms),f,a,iv:Math.max(1,ms)});return i};
window.clearTimeout=window.clearInterval=i=>timers.delete(i);
window.requestAnimationFrame=f=>{const i=id++;rafs.push([i,f]);return i};
window.cancelAnimationFrame=i=>{rafs=rafs.filter(r=>r[0]!==i)};
window.__advance=(ms)=>{const end=now+ms;
 for(;;){let nx=null;for(const[k,v]of timers)if(v.t<=end&&(!nx||v.t<nx[1].t))nx=[k,v];if(!nx)break;now=nx[1].t;
  if(nx[1].iv)nx[1].t+=nx[1].iv;else timers.delete(nx[0]);try{typeof nx[1].f==='function'?nx[1].f(...nx[1].a):eval(nx[1].f)}catch(e){console.error(e)}}
 now=end;const r=rafs;rafs=[];for(const[,f]of r)try{f(now)}catch(e){console.error(e)}
 for(const an of document.getAnimations()){an.pause();if(an.__st===undefined)an.__st=now-(an.currentTime||0);an.currentTime=now-an.__st;}
};})();
window.__tap=(x,y)=>{const d=document.createElement('div');d.style.cssText=`position:fixed;left:${x-22}px;top:${y-22}px;width:44px;height:44px;border-radius:50%;background:rgba(150,190,235,.45);border:2px solid rgba(120,170,225,.75);pointer-events:none;z-index:2147483647;box-sizing:border-box`;document.documentElement.appendChild(d);d.animate([{opacity:1,transform:'scale(.8)'},{opacity:1,transform:'scale(1)',offset:.3},{opacity:0,transform:'scale(1.15)'}],{duration:450,fill:'forwards'}).onfinish=()=>d.remove();};
