const {chromium}=require('playwright');const fs=require('fs');
const b64=f=>fs.readFileSync('../fonts/'+f).toString('base64');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+(process.argv[4]||900),height:+(process.argv[3]||558)},deviceScaleFactor:2});
const n=process.argv[2];const svg=fs.readFileSync(`out/${n}.svg`,'utf8');
await p.setContent(`<style>@font-face{font-family:Doto;font-weight:900;src:url(data:font/ttf;base64,${b64('Doto.ttf')})}@font-face{font-family:'Space Mono';font-weight:700;src:url(data:font/ttf;base64,${b64('SpaceMono-Bold.ttf')})}body{margin:0}</style>${svg}`);
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`out/${n}.png`});await b.close();})();
