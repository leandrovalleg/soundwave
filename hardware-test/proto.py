# Builds out/pulse_proto.html: plan SVG + live dot-matrix screen. python3 proto.py
import base64
f = lambda n: base64.b64encode(open(f"../fonts/{n}", "rb").read()).decode()
svg = open("out/plan_alu.svg").read()
html = """<!doctype html><meta charset=utf-8><title>Pulse prototype</title>
<meta name=viewport content="width=device-width,initial-scale=1">
<style>@font-face{font-family:Doto;font-weight:900;src:url(data:font/ttf;base64,@@DOTO@@)}
@font-face{font-family:'Space Mono';font-weight:700;src:url(data:font/ttf;base64,@@MONO@@)}
body{margin:0;background:#bdbdba;display:grid;place-items:center;min-height:100vh}svg{max-width:100%;height:auto;user-select:none}
.pad{transition:filter .08s}.pad.hit{filter:brightness(.8)}</style>@@SVG@@
<script>
const RED='#d71921',W='#fff',OFF='#1d1a1a',C=44,R=10;
const dots={};document.querySelectorAll('.dot').forEach(d=>dots[d.dataset.c+','+d.dataset.r]=d);
const set=(c,r,col)=>{const d=dots[c+','+r];if(!d)return;d.setAttribute('fill',col||OFF);d.style.filter=col?'url(#glow)':''};
const clear=()=>{for(let c=0;c<C;c++)for(let r=0;r<R;r++)set(c,r)};
const info=(i,s)=>document.querySelector('#info'+i+' text').textContent=s;
const NAMES=['KICK','SNARE','CLAP','C.HAT','O.HAT','TOM','RIM','PERC'],PAR=['TUNE','DECAY','TONE','LEVEL'];
// knob value 0..1 from angle (-135..135)
const val=g=>(+g.dataset.a+135)/270;
const v=(i,j)=>val(document.querySelector(`.knob[data-k="${i},${j}"]`));
let pat=["x...x...x...x...","....x.......x...","..x...x...x...x.","x.x.x.x.x.x.x.x.","..............x.","......x.....x...","...x.......x....",".x.....x..x....."];
let step=0,focus=null,focusT=0,hits=Array(8).fill(0);

// voice shape: envelope (decay) x oscillation (tune) + grit (tone), height (level)
function shape(i,t){const tune=v(i,0),dec=v(i,1),tone=v(i,2),lvl=v(i,3);
  for(let c=0;c<C;c++){const x=c/C,env=Math.exp(-x/(0.04+dec*0.5)),
    s=Math.sin((x*(6+tune*40)-t*4)*Math.PI*2)+(Math.random()-.5)*tone*1.6,
    y=4.5+s*env*(0.45+lvl*0.55)*4.6,lo=Math.min(4.5,y),hi=Math.max(4.5,y);
    for(let r=0;r<R;r++)set(c,r,(r>=Math.floor(lo)&&r<=Math.ceil(hi)&&Math.abs(y-4.5)>.4)?(Math.abs(r-y)<.8?(c<6?RED:W):'#8a8a8a'):(c%4==0&&(r==4||r==5)?'#3a2a2a':null));}
  info(0,NAMES[i]);}

function seq(){clear();
  for(let r=0;r<8;r++)for(let s=0;s<16;s++)if(pat[7-r][s]=='x')set(4+s*2,r+1,s===step?RED:W);
  for(let s=0;s<16;s++)if(s===step)for(let r=1;r<9;r++)if(pat[7-r+1]?.[s]!=='x')set(4+s*2,r,'#5a1a1a');
  // per-voice level meters on the left, decaying
  for(let i=0;i<8;i++){const h=Math.round(hits[i]*3);for(let c=0;c<3;c++)set(c,8-i,c<h?RED:null);hits[i]*=.82;}
  info(0,'120.0 BPM');}

function tick(){const now=performance.now();
  if(focus&&now-focusT<1400)shape(focus.i,now/1000);
  else{focus=null;seq();info(1,'SEQ  A-01');info(2,'SWING 54%');}
  requestAnimationFrame(tick);}
setInterval(()=>{step=(step+1)%16;for(let i=0;i<8;i++)if(pat[i][step]=='x')hits[i]=1+v(i,3)*0},125);
tick();

// knob drag
let drag=null;
document.querySelectorAll('.knob').forEach(g=>g.addEventListener('pointerdown',e=>{drag={g,y:e.clientY,a:+g.dataset.a};g.setPointerCapture(e.pointerId)}));
addEventListener('pointermove',e=>{if(!drag)return;const g=drag.g;
  const a=Math.max(-135,Math.min(135,drag.a+(drag.y-e.clientY)*1.5));g.dataset.a=a;
  g.setAttribute('transform',`rotate(${a} ${g.dataset.cx} ${g.dataset.cy})`);
  const k=g.dataset.k;if(k==='vol'){info(1,'VOLUME');info(2,(-36+val(g)*42).toFixed(1)+' dB');return}
  const[i,j]=k.split(',').map(Number),x=val(g);focus={i};focusT=performance.now();
  const txt=[ (0.5*Math.pow(4,x)).toFixed(2)+'x', (0.01+x*1.99).toFixed(2)+' s', Math.round(x*100)+'%', (-36+x*42).toFixed(1)+' dB'][j];
  info(1,PAR[j]);info(2,txt);});
addEventListener('pointerup',()=>drag=null);
// pads: tap to toggle current step for that voice + audition the shape
document.querySelectorAll('.pad').forEach(p=>p.addEventListener('pointerdown',()=>{const i=+p.dataset.p;
  p.classList.add('hit');setTimeout(()=>p.classList.remove('hit'),120);hits[i]=1;focus={i};focusT=performance.now();
  info(1,'PAD '+(i+1));info(2,'AUDITION');}));
</script>""".replace("@@DOTO@@", f("Doto.ttf")).replace("@@MONO@@", f("SpaceMono-Bold.ttf")).replace("@@SVG@@", svg)
open("out/pulse_proto.html", "w").write(html)
