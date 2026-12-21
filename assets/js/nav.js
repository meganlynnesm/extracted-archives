/* NAV: opens the horizontal bar and shows one tab at a time.
   Code: written for this project with Claude, plain JavaScript, no library.
   Idea for the icon: navicon transformicons, Bennett Feely and Sara Soueidan,
   https://www.sarasoueidan.com/blog/navicon-transformicons/ */
{
const btn=document.getElementById('menu'),tabs=document.getElementById('tabs'),views=[...document.querySelectorAll('.view')];
const open=o=>{btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Close menu':'Open menu');tabs.classList.toggle('open',o)};
btn.onclick=()=>open(btn.getAttribute('aria-expanded')!=='true');
addEventListener('keydown',e=>{if(e.key==='Escape'){open(false);btn.focus()}});
function show(){
  const t=document.getElementById(location.hash.slice(1))||views[0],v=t.closest('.view')||views[0];
  views.forEach(x=>x.classList.toggle('on',x===v));
  tabs.querySelectorAll('a').forEach(a=>a.getAttribute('href')==='#'+v.id?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
  t===v?scrollTo({top:0,behavior:'instant'}):t.scrollIntoView();
  open(v.id!=='home');   // the bar stays open on every page past the landing page
}
document.documentElement.classList.add('js');addEventListener('hashchange',show);show();
const vid=document.querySelector('#home video'),p=document.getElementById('pause');
const lab=()=>p.textContent=vid.paused?'Play video':'Pause video';
p.onclick=()=>{vid.paused?vid.play():vid.pause()};vid.onplay=vid.onpause=lab;
if(matchMedia('(prefers-reduced-motion:reduce)').matches)vid.pause();lab();
}
