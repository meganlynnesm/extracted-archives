/* MAP SERIES: six maps on one outline. Click a layer in the list to switch it on or off.
   Code: written for this project with Claude, plain JavaScript. Maps drawn in QGIS and Python. */
{
const bs=[...document.querySelectorAll('[data-map]')];
const set=(b,on)=>{b.setAttribute('aria-pressed',on);document.getElementById('map-'+b.dataset.map).classList.toggle('on',on)};
bs.forEach(b=>b.onclick=()=>set(b,b.getAttribute('aria-pressed')!=='true'));
document.getElementById('mapAll').onclick=()=>bs.forEach(b=>set(b,true));
document.getElementById('mapNone').onclick=()=>bs.forEach(b=>set(b,false));
}
