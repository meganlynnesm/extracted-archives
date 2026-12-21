import html, json
E = html.escape
COLS = ['the land', 'peat harvesting', 'data centres & infrastructure', 'where they entwine',
        'zoom in', 'communities', 'two futures', 'back to the archive']
OUT = ['narrative map', 'archive timeline', 'data centre matrix', 'shared elements table',
       'vertical section', 'headlines archive', 'speculative render', 'archive receipts']
ROWS = ['past', 'present', 'future']

# (row, col, file, label, kind, source name, url)
PH, PD, PR, PM = 'Photograph', 'Project drawing', 'Project render', 'Project map'
C = [
 (0, 0, 'p0', 'untouched', PH, 'IPCC Ireland, Blanket bogs', 'https://www.ipcc.ie/a-to-z-peatlands/peatland-habitat-types/blanket-bogs/'),
 (0, 1, 'p1', 'harvesting by hand', PH, 'Vala Alta, Ireland’s forgotten fossil fuel', 'https://valaalta.co/blogs/writings/irelands-forgotten-fossil-fuel'),
 (0, 2, 'p2', 'the first landing cable', PH, 'Atlantic Cable, Valentia cable trail', 'https://atlantic-cable.com/Article/CableTrail/ValentiaHC/index.htm'),
 (0, 3, 'p3', 'decommissioned', PH, 'Buildings of Ireland, Lanesborough power station, Co. Longford', 'https://www.buildingsofireland.ie/buildings-search/building/13310014/lanesborough-power-station-aghamore-rathcline-by-county-longford'),
 (0, 4, 'p4', 'bog: what it keeps', PH, 'BBC News Northern Ireland, November 2023', 'https://www.bbc.com/news/uk-northern-ireland-67523854'),
 (0, 5, 'p5', 'bog: archive of life', PD, None, None),
 (1, 0, 'n0', 'entwined', PH, 'The Guardian, On Ireland’s peat bogs, June 2025', 'https://www.theguardian.com/environment/gallery/2025/jun/15/on-irelands-peat-bogs-climate-action-clashes-with-tradition-in-pictures'),
 (1, 1, 'n1', 'post-industrial harvesting', PH, 'TheJournal, Ireland faces legal action over turf cutting, March 2024', 'https://www.thejournal.ie/ireland-legal-action-failure-to-protect-peat-bogs-from-turf-cutting-6326213-Mar2024/'),
 (1, 2, 'n2', 'current data centres', PM, None, None),
 (1, 3, 'n3', 'integration', PH, 'An Bord Pleanála, Derryadd rEIAR Chapter 12 (LVIA)', 'https://www.pleanala.ie/publicaccess/EIAR-NIS/322204/Volume%20II-%20Main%20Text/11400%20Derryadd%20rEIAR%20-%20Chapter%2012%20LVIA_Final.pdf'),
 (1, 4, 'n4', 'server: what it keeps', PH, 'Politico, Big Tech’s AI dream is Ireland’s energy nightmare', 'https://www.politico.eu/article/big-tech-artificial-intelligence-ai-dream-ireland-energy-nightmare/'),
 (1, 5, 'n5', 'server: archive of life', PD, None, None),
 (2, 0, None, 'speculate', None, None, None),
 (2, 1, 'f1', 'cycling back to the beginning', PH, 'The New York Times, Ireland peat burning and carbon, October 2022', 'https://www.nytimes.com/2022/10/04/world/europe/ireland-peat-burning-carbon.html'),
 (2, 2, 'f2', 'where they could be', PM, None, None),
 (2, 3, 'f3', 'archival', PR, None, None),
 (2, 4, 'f4', 'where is the balance', PM, None, None),
 (2, 5, None, 'bog records again', None, None, None),
]
ITEMS = []

def cell(i, row, col, f, label, kind, src, url, extra=''):
    pos = f'grid-row:{row + 2 if row is not None else None};grid-column:{col + 2}'
    if f is None:
        return f'<div class="sb-empty" style="{pos}"><span class="tag">{E(label)}</span></div>'
    ITEMS.append({'img': f'media/sb/{f}.jpg', 'label': label, 'kind': kind,
                  'when': (ROWS[row] if row is not None else ''), 'col': COLS[col],
                  'src': src, 'url': url})
    k = len(ITEMS) - 1
    return (f'<button type="button" class="sb-cell{extra}" style="{pos}" data-i="{k}" '
            f'aria-label="{E(label)}: show image and source">'
            f'<span class="im"><img src="media/sb/{f}.jpg" alt="" loading="lazy"></span><span class="tag">{E(label)}</span></button>')

parts = ['<div class="sb-h"></div>']
for c, name in enumerate(COLS):
    parts.append(f'<div class="sb-h tag l" style="grid-row:1;grid-column:{c + 2}">{E(name)}</div>')
for r, name in enumerate(ROWS):
    parts.append(f'<div class="sb-row tag" style="grid-row:{r + 2};grid-column:1">{name}</div>')
for k, x in enumerate(C):
    parts.append(cell(k, *x))
# two futures, stacked in the future row
ITEMS_before = len(ITEMS)
parts.append('<div class="sb-stack" style="grid-row:4;grid-column:8">'
             + cell(0, None, 6, 'ext', 'extract', PR, None, None).replace(' style="grid-row:None;grid-column:8"', '')
             + cell(0, None, 6, 'bal', 'balance', PR, None, None).replace(' style="grid-row:None;grid-column:8"', '')
             + '</div>')
parts.append(cell(0, None, 7, 'arc', 'back to the archive', PD, None, None, ' tall')
             .replace('grid-row:None;grid-column:9', 'grid-row:2 / 5;grid-column:9'))
for it in ITEMS[ITEMS_before:]:
    it['when'] = 'future' if it['label'] in ('extract', 'balance') else 'past to future'
parts.append('<div class="sb-row tag" style="grid-row:5;grid-column:1">zoom in</div>')
parts.append('<div class="sb-zoom tag" style="grid-row:5;grid-column:2 / 10">'
             '<em style="grid-column:2 / 4">scale</em><em style="grid-column:4 / 6">scale</em><em style="grid-column:6 / 8">zoom back</em>'
             '<span class="zl"></span>'
             '<b style="grid-column:1 / 3">national</b><b style="grid-column:3 / 5">county</b><b style="grid-column:5 / 7">local</b>'
             '<b class="l" style="grid-column:8 / 9">cycle begins again</b></div>')
parts.append('<div class="sb-row tag" style="grid-row:6;grid-column:1">outcome</div>')
for c, name in enumerate(OUT):
    parts.append(f'<div class="sb-out tag" style="grid-row:6;grid-column:{c + 2}">{E(name)}</div>')

# precedent pop-ups on the positioning map share the storyboard pop-up
PREC = len(ITEMS)
ITEMS.append({'img': 'media/prec_marsh.jpg', 'label': 'The Last Ahwari and Their 100 Buffaloes', 'kind': 'Precedent',
              'col': 'Marsh Anthology', 'when': '',
              'src': "Marsh Anthology, first page of the story (screenshot, 9 Dec 2026)",
              'url': 'https://www.marshanthology.org/en/stories/the-last-ahwari'})
ITEMS.append({'img': 'media/prec_compost.jpg', 'label': 'Computational Compost', 'kind': 'Precedent',
              'col': 'Marina Otero Verzier with DIPC', 'when': '',
              'src': 'Ars Electronica S+T+ARTS Prize 2025, honorary mention. Photo: Claudia Paredes',
              'url': 'https://ars.electronica.art/starts-prize/?p=11559'})

STORY = '''<style>
.sb-scroll{overflow-x:auto;padding-bottom:8px;scrollbar-color:var(--rule) transparent}
.sb{display:grid;grid-template-columns:72px repeat(8,minmax(118px,1fr));grid-template-rows:auto repeat(3,auto) auto auto;gap:14px 12px;min-width:1120px;align-items:stretch}
.sb .tag{text-align:center}
.sb-h{align-self:end;padding-bottom:2px}
.sb-row{align-self:center;text-align:left!important}
.sb{align-items:start}
.sb-cell{position:relative;display:block;width:100%;padding:0;margin:0;border:0;background:none;cursor:zoom-in;font:inherit;color:inherit;text-align:center}
.sb-cell .im{display:block;aspect-ratio:400/150;overflow:hidden;background:var(--ink);outline:1px solid rgba(244,244,241,.25)}
.sb-cell img{height:100%;object-fit:cover;filter:grayscale(1) contrast(1.05);transition:filter .2s linear,transform .3s ease}
.sb-cell .tag{display:block;margin-top:6px;font-size:11px;color:var(--paper)}
.sb-cell:hover img,.sb-cell:focus-visible img,.sb-cell.on img{filter:none;transform:scale(1.05)}
.sb-cell:hover .im,.sb-cell:focus-visible .im,.sb-cell.on .im{outline:2px solid var(--lime)}
.sb-cell:focus-visible{outline:none}
.sb-cell.tall{align-self:stretch;display:flex;flex-direction:column;height:100%}
.sb-cell.tall .im{aspect-ratio:auto;flex:1}
.sb-stack{display:grid;gap:10px}
.sb-empty{width:100%}
.sb-empty::before{content:"";display:block;aspect-ratio:400/150;outline:1px dashed rgba(244,244,241,.4)}
.sb-empty .tag{display:block;margin-top:6px;font-size:11px}
.sb-zoom{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));grid-template-rows:auto auto;column-gap:12px;row-gap:4px;padding:14px 0 4px;position:relative;align-items:center}
.sb-zoom em{grid-row:2;align-self:center;justify-self:center;font-style:normal;font-size:12px;line-height:1;color:var(--rule);white-space:nowrap;position:relative;z-index:1;transform:translateY(-12px)}
.sb-zoom .zl{grid-row:2;grid-column:1 / -1;height:1px;background:var(--rule);opacity:.6}
.sb-zoom b{grid-row:2;justify-self:center;font-weight:400;font-size:18px;color:var(--paper);white-space:nowrap;background:var(--ink);padding:0 10px;position:relative}
.sb-zoom b.l{color:var(--lime);white-space:normal;text-align:center;line-height:1.15;padding:0 6px}
.sb-out{color:var(--paper);padding-top:6px}
#pop{position:fixed;z-index:50;width:min(380px,calc(100vw - 24px));background:var(--ink);outline:1px solid var(--lime);box-shadow:0 18px 50px rgba(0,0,0,.6);opacity:0;pointer-events:none;transform:translateY(6px);transition:opacity .15s linear,transform .15s ease}
#pop.show{opacity:1;pointer-events:auto;transform:none}
#pop img{max-height:300px;object-fit:contain;background:var(--ink)}
#pop .b{padding:12px 14px 14px}
#pop h3{margin:0 0 8px;font:400 15px/1.3 'IBM Plex Mono',monospace;text-transform:uppercase;color:var(--paper)}
#pop p{margin:0;font-size:16px;line-height:1.35}
#pop a{color:var(--lime);text-decoration:underline;text-underline-offset:3px}
.sb-hint{margin-top:16px}
</style>
<section class="band"><div class="wrap" style="max-width:1400px">
  <h2>Storyboard</h2>
  <p class="speech">Left to right, the sequence. Top to bottom, past, present and future.</p>
  <div class="sb-scroll"><div class="sb" id="sb">
''' + '\n'.join(parts) + '''
  </div></div>
</div></section>
<div id="pop" role="dialog" aria-live="polite" aria-label="Image source"><img id="popImg" alt=""><div class="b"><h3 id="popLabel"></h3><p id="popSrc"></p><div class="tag l" id="popKind" style="margin-top:8px"></div></div></div>
<script>window.SB=''' + json.dumps(ITEMS, ensure_ascii=False) + ''';</script>'''

SBJS = r'''
{
const pop=document.getElementById('pop'),pImg=document.getElementById('popImg'),pK=document.getElementById('popKind'),pL=document.getElementById('popLabel'),pS=document.getElementById('popSrc');
let cur=null,hideT=0;
pImg.addEventListener('load',()=>{if(cur)place(cur)});
function place(el){
  const r=el.getBoundingClientRect(),w=pop.offsetWidth,h=pop.offsetHeight,m=12;
  let x=r.right+m;if(x+w>innerWidth-m)x=r.left-w-m;if(x<m)x=Math.max(m,Math.min(innerWidth-w-m,r.left+r.width/2-w/2));
  let y=r.top+r.height/2-h/2;
  if(x===Math.max(m,Math.min(innerWidth-w-m,r.left+r.width/2-w/2))&&(r.right+m+w>innerWidth-m)&&(r.left-w-m<m)){y=r.bottom+m;if(y+h>innerHeight-m)y=r.top-h-m}
  y=Math.max(m,Math.min(innerHeight-h-m,y));pop.style.left=x+'px';pop.style.top=y+'px';
}
function show(el){
  clearTimeout(hideT);const it=SB[+el.dataset.i];
  if(cur&&cur!==el)cur.classList.remove('on');cur=el;el.classList.add('on');
  pImg.src=it.img;pImg.alt=it.label;
  pK.textContent=it.col+(it.when?', '+it.when:'');
  pL.textContent=it.label;
  pS.textContent='';
  if(it.url){pS.append('Source: ');const a=document.createElement('a');a.href=it.url;a.target='_blank';a.rel='noopener';a.textContent=it.src;pS.append(a)}
  else{pS.textContent='Made for this project; data sources are listed below.'}
  pop.classList.add('show');place(el);
}
function hide(now){clearTimeout(hideT);hideT=setTimeout(()=>{pop.classList.remove('show');if(cur){cur.classList.remove('on');cur=null}},now?0:220)}
document.querySelectorAll('.sb-cell,.pcell').forEach(el=>{
  el.addEventListener('mouseenter',()=>show(el));
  el.addEventListener('mouseleave',()=>hide());
  el.addEventListener('focus',()=>show(el));
  el.addEventListener('blur',e=>{if(!pop.contains(e.relatedTarget))hide()});
  el.addEventListener('click',e=>{if(cur===el&&pop.classList.contains('show')&&e.pointerType!=='mouse'){hide(true)}else{show(el);const a=pS.querySelector('a');if(a&&e.detail===0)a.focus()}});
});
pop.addEventListener('mouseenter',()=>clearTimeout(hideT));
pop.addEventListener('mouseleave',()=>hide());
pop.addEventListener('focusout',e=>{if(!pop.contains(e.relatedTarget)&&e.relatedTarget!==cur)hide()});
addEventListener('keydown',e=>{if(e.key==='Escape'&&cur){const c=cur;hide(true);c.focus()}});
document.addEventListener('pointerdown',e=>{if(cur&&!pop.contains(e.target)&&!e.target.closest('.sb-cell,.pcell'))hide(true)});
addEventListener('scroll',()=>{if(cur&&pop.classList.contains('show'))place(cur)},{passive:true});
document.querySelector('.sb-scroll').addEventListener('scroll',()=>{if(cur)place(cur)},{passive:true});
}
'''

INTROJS = r'''
{
const intro=document.getElementById('intro'),stick=intro.querySelector('.stick');
const vBog=document.querySelector('#e1 video'),vSrv=document.querySelector('#e2 video'),vCal=document.querySelector('#e3 video');
const TG=[1,2].map(n=>document.getElementById('t'+n));
const copy=document.getElementById('introCopy'),enter=document.getElementById('enterTag'),ink=document.getElementById('ink');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=v=>Math.min(1,Math.max(0,v)),seg=(p,a,b)=>cl((p-a)/(b-a)),sm=t=>t*t*(3-2*t),lerp=(a,b,t)=>a+(b-a)*t;
// one continuous move: bog, glitch into the server hall, glitch back into the bog, glitch into the archive
const TR=[[0.32,0.42,'bog','srv'],[0.84,0.985,'srv','cal']]; // the last glitch lands on the introduction's own bog, tinted as that section is, so the hand-off has no gap
// each video is moved by scroll, never looped, so there is no jump: bog plays through 0 to 0.42, the hall through 0.32 to 0.92
const SPAN={bog:[0,0.42],srv:[0.32,0.985]};
function zoom(s,p){return s==='bog'?lerp(1,1.12,sm(seg(p,0,0.42))):s==='srv'?lerp(1,1.22,sm(seg(p,0.32,0.985))):1}
function state(p){
  for(const [a,b,A,B] of TR){if(p>=a&&p<=b){const m=(p-a)/(b-a);return {A,B,m}}}
  const A=p<0.32?'bog':p<0.84?'srv':'cal';return {A,B:A,m:0};
}
// ---------- WebGL compositor ----------
const cv=document.createElement('canvas');cv.className='glc';cv.setAttribute('aria-hidden','true');
let gl=null;
try{gl=cv.getContext('webgl',{premultipliedAlpha:false,antialias:false})}catch(e){}
let prog,U={},texB,texS,texC,ok=false;
if(gl){
  const vs=`attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
  const fs=`precision highp float;varying vec2 v;
  uniform sampler2D tA,tB;uniform float m,g,t,za,zb,ia,ib,aA,aB,ka,kb,ga,gb;uniform vec2 res;
  float gr(vec2 p){return fract(sin(dot(p+fract(t*7.13)*91.7,vec2(12.9898,78.233)))*43758.5453)-.5;}
  const vec3 PEAT=vec3(.059,.204,.212);
  vec3 tint(vec3 c,float x){float a=x<.5?mix(.93,.7,x/.5):mix(.7,.2,(x-.5)/.5);return mix(c,PEAT,a);}
  const vec3 INK=vec3(.106,.114,.110);
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  vec2 cover(vec2 uv,float asp,float z){float r=res.x/res.y;vec2 s=r>asp?vec2(1.,asp/r):vec2(r/asp,1.);return (uv-vec2(.5,.55))*s/z+vec2(.5,.55);}
  vec3 SA(vec2 uv){if(ia>.5)return INK;vec3 c=texture2D(tA,clamp(cover(uv,aA,za),.001,.999)).rgb;return ka>.5?tint(c,uv.x):c;}
  vec3 SB(vec2 uv){if(ib>.5)return INK;vec3 c=texture2D(tB,clamp(cover(uv,aB,zb),.001,.999)).rgb;return kb>.5?tint(c,uv.x):c;}
  vec3 grain(vec3 c,float k){return k>.001?c*(1.+gr(floor(gl_FragCoord.xy/1.5))*.16*k)+gr(gl_FragCoord.yx)*.035*k:c;} // fine monochrome grain on the server hall, to sit with the bog
  void main(){
    vec2 uv=v;float gk=mix(ga,gb,m);
    if(g<.001){gl_FragColor=vec4(grain(mix(SA(uv),SB(uv),m),gk),1.);return;}
    float tt=floor(t*12.)/12.;
    float rows=mix(14.,70.,h(vec2(tt,1.)));
    float row=floor(uv.y*rows);
    float off=(h(vec2(row,tt))-.5)*.08*g*step(1.-g*.35,h(vec2(row*1.3,tt+.5)));
    vec2 u=uv+vec2(off,0.);
    float col=floor(uv.x*140.);
    float yl=h(vec2(col,floor(tt*3.)))*.9+.05;
    if(h(vec2(col,7.1))<g*.35&&uv.y<yl)u.y=mix(u.y,yl,.8);
    vec2 blk=floor(uv*vec2(16.,9.));
    float sel=step(h(blk+floor(tt*4.)),m*1.2-.1+(h(vec2(row,tt+2.))-.5)*.35*g);
    float ca=.004*g;
    vec3 cA=vec3(SA(u+vec2(ca,0.)).r,SA(u).g,SA(u-vec2(ca,0.)).b);
    vec3 cB=vec3(SB(u+vec2(ca,0.)).r,SB(u).g,SB(u-vec2(ca,0.)).b);
    vec3 c=mix(cA,cB,sel);
    c=mix(mix(SA(uv),SB(uv),m),c,smoothstep(0.,.25,g));
    float band=step(.97-.08*g,h(vec2(row*2.7,tt+3.)));
    vec3 tint=h(vec2(row,tt+9.))>.5?vec3(.76,.925,.353):vec3(.79,.66,.78);
    c=mix(c,dot(c,vec3(.333))*tint*1.5,band*g*.5);
    c*=1.-.04*g*step(.5,fract(gl_FragCoord.y/3.));
    gl_FragColor=vec4(grain(c,gk),1.);
  }`;
  const sh=(type,src)=>{const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(s);return s};
  try{
    prog=gl.createProgram();gl.attachShader(prog,sh(gl.VERTEX_SHADER,vs));gl.attachShader(prog,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(prog);gl.useProgram(prog);
    const buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
    const loc=gl.getAttribLocation(prog,'p');gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
    ['tA','tB','m','g','t','za','zb','ia','ib','aA','aB','ka','kb','ga','gb','res'].forEach(n=>U[n]=gl.getUniformLocation(prog,n));
    const mk=()=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([27,29,28,255]));return t};
    texB=mk();texS=mk();texC=mk();gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);
    stick.insertBefore(cv,stick.querySelector('.env-tag'));stick.classList.add('gl');ok=true;
    
  }catch(e){ok=false;console.warn('glitch compositor off',e)}
}
const vid={bog:vBog,srv:vSrv,cal:vCal},tex={bog:texB,srv:texS,cal:texC};
function size(){const d=Math.min(devicePixelRatio||1,1.5);cv.width=Math.round(stick.clientWidth*d);cv.height=Math.round(stick.clientHeight*d)}
if(ok){size();addEventListener('resize',size)}
let P=0,S=0,visible=false,raf=0;
const unit={bog:0,srv:1,cal:2};
function upload(k){const v=vid[k];if(v.readyState>=2&&!v.seeking){gl.activeTexture(gl.TEXTURE0+unit[k]);gl.bindTexture(gl.TEXTURE_2D,tex[k]);try{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,v)}catch(e){}}}
function draw(now){
  raf=0;if(!ok||!visible)return;
  S+=(P-S)*(reduce?1:0.075);if(Math.abs(P-S)<0.0001)S=P;
  const s=state(S),g=reduce?0:0.85*Math.pow(Math.sin(Math.PI*s.m),1.5);
  const use=new Set([s.A,s.B].filter(k=>k!=='ink'));
  for(const k of ['bog','srv']){const v=vid[k];const want=use.has(k)||(k==='bog'&&S<0.45)||(k==='srv'&&S>0.28&&S<0.99);
    if(want&&v.paused){const q=v.play();if(q)q.catch(()=>{})}else if(!want&&!v.paused)v.pause();
    if(use.has(k))upload(k)}
  if(S>0.7){if(vCal.paused){const q=vCal.play();if(q)q.catch(()=>{})}if(use.has('cal'))upload('cal')}else if(!vCal.paused)vCal.pause();
  gl.viewport(0,0,cv.width,cv.height);
  gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,texB);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,texS);gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,texC);
  const uA=unit[s.A]??0;let uB=unit[s.B]??0;if(s.A===s.B)uB=(uA+1)%3; // never point both samplers at one unit
  gl.uniform1i(U.tA,uA);gl.uniform1i(U.tB,uB);
  const asp=k=>{const v=vid[k];return v&&v.videoWidth?v.videoWidth/v.videoHeight:16/9};
  gl.uniform1f(U.m,reduce?Math.round(s.m):s.m);gl.uniform1f(U.g,g);gl.uniform1f(U.t,now/1000);
  gl.uniform1f(U.za,reduce?1:zoom(s.A,S));gl.uniform1f(U.zb,reduce?1:zoom(s.B,S));
  gl.uniform1f(U.ia,s.A==='ink'?1:0);gl.uniform1f(U.ib,s.B==='ink'?1:0);gl.uniform1f(U.ka,s.A==='cal'?1:0);gl.uniform1f(U.kb,s.B==='cal'?1:0);gl.uniform1f(U.ga,s.A==='srv'?1:0);gl.uniform1f(U.gb,s.B==='srv'?1:0);
  gl.uniform1f(U.aA,s.A==='ink'?16/9:asp(s.A));gl.uniform1f(U.aB,s.B==='ink'?16/9:asp(s.B));
  gl.uniform2f(U.res,cv.width,cv.height);
  gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
  raf=requestAnimationFrame(draw);
}
if(ok)new IntersectionObserver(es=>{visible=es[0].isIntersecting;if(visible&&!raf)raf=requestAnimationFrame(draw);}).observe(intro);
// fallback without WebGL: plain dissolves between the video layers
const E=[1,2].map(n=>document.getElementById('e'+n));
window.introTick=function(){
  const r=intro.getBoundingClientRect(),h=intro.offsetHeight-innerHeight,p=cl(-r.top/h);P=p;
  if(!ok){
    const s=state(p);
    E[0].style.opacity=s.A==='bog'?1:0;E[1].style.opacity=s.A==='srv'?1:(s.B==='srv'?s.m:0);
    ink.style.opacity=s.A==='cal'?1:(s.B==='cal'?s.m:0);
    for(const k of ['bog','srv']){const v=vid[k];if(v.paused){const q=v.play();if(q)q.catch(()=>{})}}
  }
  const TAG=[[0.08,0.3],[0.44,0.7]];
  TG.forEach((el,i)=>{const t=TAG[i];el.style.opacity=Math.min(seg(p,t[0],t[0]+0.03),1-seg(p,t[1]-0.03,t[1]))});
  copy.style.opacity=1-seg(p,0.03,0.11);copy.style.transform=`translateY(${-seg(p,0.03,0.11)*30}px)`;
  enter.style.opacity=Math.min(seg(p,0.74,0.78),1-seg(p,0.93,0.97));
  // once the enter glitch starts on the way down, carry straight on to the introduction
  if(p>0.86&&p<0.99&&!window.__entering&&p>(window.__lastP||0)){window.__entering=true;const t=document.getElementById('intro-bog');const hold=e=>e.preventDefault();addEventListener('wheel',hold,{passive:false});addEventListener('touchmove',hold,{passive:false});window.scrollTo({top:t.getBoundingClientRect().top+scrollY,behavior:reduce?'auto':'smooth'});setTimeout(()=>{removeEventListener('wheel',hold);removeEventListener('touchmove',hold);const r=t.getBoundingClientRect().top;if(Math.abs(r)>2&&Math.abs(r)<innerHeight*0.7)window.scrollTo({top:r+scrollY,behavior:'auto'})},1100)}
  if(p<0.8)window.__entering=false;
  window.__lastP=p;
  if(ok&&visible&&!raf)raf=requestAnimationFrame(draw);
};
}
'''

import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
t = open(P('template.html')).read()
t = t.replace('__DIAG__', open(P('diag.svg.txt')).read()).replace('__MAP__', open(P('map.svg.txt')).read().replace('__P0__',str(PREC)).replace('__P1__',str(PREC+1)))
t = t.replace('__STORY__', STORY)
# hook the new script blocks into the page script
t = t.replace('<script>\n{\nconst reduce=', '<script>' + INTROJS + SBJS + '\n{\nconst reduce=')
t = t.replace("  walkTick();\n}", "  introTick();walkTick();\n}")
# titles drawn in Slight Chance (images made from the licensed Adobe Fonts web project), so they show anywhere
import re as _re, json as _json, os as _os, html as _html
if _os.path.exists(P('titles.json')):
    for _x in _json.load(open(P('titles.json'))):
        _img = '<img class="ttl" src="%s" alt="%s" style="height:%.3fem!important">' % (_x['src'], _html.escape(_x['text']), _x['h'])
        _pat = _re.compile(r'(<%s\b[^>]*>)\s*%s\s*(</%s>)' % (_x['tag'], _re.escape(_x['text']), _x['tag']))
        t, _n = _pat.subn(lambda m: m.group(1) + _img + m.group(2), t)
        if not _n: print('title not found', _x['text'])
open(P('../presentation.html'), 'w').write(t)
print('items', len(ITEMS))
