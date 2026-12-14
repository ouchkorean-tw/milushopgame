const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:400}});
await p.goto('file://'+__dirname+'/cap.html');
const specs={A:{lines:[[{t:'朋友學不起來，'}],[{t:'我就開了一間店'}]],small:'🎁 免費韓文遊戲・手機直接玩'},B:{lines:[[{t:'送你一間'}],[{t:'韓文小店 '},{t:'🎄',emoji:true}]],small:'🎁 免費分享・手機直接玩'}};
for(const [k,sp] of Object.entries(specs)){await p.evaluate(sp=>setup(Object.assign({mode:'line',t0:0,lineGap:0,px:84,emojiAt:0,badgeAt:0},sp)),sp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.evaluate(()=>render(5));
const bb=await p.locator('#card').boundingBox();console.log(k,bb.width|0,bb.height|0,bb.y|0);
await p.screenshot({path:`${__dirname}/cover2_${k}.png`,omitBackground:true});}
await b.close();})();
