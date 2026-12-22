const {chromium}=require('playwright');const fs=require('fs');
const b64=f=>fs.readFileSync('../fonts/'+f).toString('base64');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:558},deviceScaleFactor:2});
for(const t of ['alu','graphite']){const svg=fs.readFileSync(`out/plan_${t}.svg`,'utf8');
await p.setContent(`<style>@font-face{font-family:Doto;font-weight:900;src:url(data:font/ttf;base64,${b64('Doto.ttf')})}@font-face{font-family:'Space Mono';font-weight:700;src:url(data:font/ttf;base64,${b64('SpaceMono-Bold.ttf')})}body{margin:0}</style>${svg}`);
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`out/plan_${t}.png`});}
await b.close();})();
