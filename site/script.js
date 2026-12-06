document.body.classList.add('js');
const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('#navigation');
function closeMenu(){menu.setAttribute('aria-expanded','false');nav.classList.remove('is-open');}
menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('is-open',open);});
nav.querySelectorAll('a').forEach(link=>link.addEventListener('click',closeMenu));
document.addEventListener('keydown',event=>{if(event.key==='Escape'&&menu.getAttribute('aria-expanded')==='true'){closeMenu();menu.focus();}});
const disclosure=document.querySelector('.detail-toggle');
disclosure?.addEventListener('click',()=>{const open=disclosure.getAttribute('aria-expanded')!=='true';disclosure.setAttribute('aria-expanded',String(open));document.getElementById(disclosure.getAttribute('aria-controls')).hidden=!open;});
