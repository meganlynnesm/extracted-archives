/* NEWS FILTER: shows headlines by keyword. Headlines come from the project's In the Headlines archive.
   Code: written for this project with Claude, plain JavaScript. */
{
const fs=[...document.querySelectorAll('[data-f]')],ns=[...document.querySelectorAll('.news li')];
fs.forEach(b=>b.onclick=()=>{fs.forEach(x=>x.setAttribute('aria-pressed',x===b));ns.forEach(n=>n.hidden=!!b.dataset.f&&!n.dataset.k.split(',').includes(b.dataset.f))});
}
