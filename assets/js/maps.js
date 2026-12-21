/* MAP SERIES: six maps on one outline. Click a layer in the list to switch it on or off.
   The key under the map shows the symbols for the layers that are on, worded as on the printed map series.
   Code: written for this project with Claude, plain JavaScript. Maps drawn in QGIS and Python. */
{
const bs=[...document.querySelectorAll('[data-map]')];
const keys=[...document.querySelectorAll('.mkey li')];
const showKey=()=>{const on=bs.filter(b=>b.getAttribute('aria-pressed')==='true').map(b=>b.dataset.map);
  if(on.includes('m05')&&!on.includes('m04'))on.push('m04');   // wind is drawn with the grid
  keys.forEach(k=>k.hidden=!(k.dataset.for==='all'||on.includes(k.dataset.for)))};
const set=(b,on)=>{b.setAttribute('aria-pressed',on);document.getElementById('map-'+b.dataset.map).classList.toggle('on',on)};
bs.forEach(b=>b.onclick=()=>{set(b,b.getAttribute('aria-pressed')!=='true');showKey()});
document.getElementById('mapAll').onclick=()=>{bs.forEach(b=>set(b,true));showKey()};
document.getElementById('mapNone').onclick=()=>{bs.forEach(b=>set(b,false));showKey()};
showKey();
}
