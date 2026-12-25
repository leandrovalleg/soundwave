const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:600}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/out/pulse_proto.html');await p.waitForTimeout(700);
await p.screenshot({path:'out/proto_seq.png',clip:{x:0,y:0,width:900,height:230}});
const k=await p.$('.knob[data-k="0,1"]');const bb=await k.boundingBox();
await p.mouse.move(bb.x+bb.width/2,bb.y+bb.height/2);await p.mouse.down();await p.mouse.move(bb.x+bb.width/2,bb.y-40,{steps:5});
await p.waitForTimeout(200);await p.screenshot({path:'out/proto_knob.png',clip:{x:0,y:0,width:900,height:230}});
console.log(errs);await b.close();})();
