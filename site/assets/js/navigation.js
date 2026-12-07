document.body.classList.add('js');
const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('#navigation');
function closeMenu(){if(!menu||!nav)return;menu.setAttribute('aria-expanded','false');nav.classList.remove('is-open');}
if(menu&&nav){menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('is-open',open);});nav.querySelectorAll('a').forEach(link=>link.addEventListener('click',closeMenu));document.addEventListener('keydown',event=>{if(event.key==='Escape'&&menu.getAttribute('aria-expanded')==='true'){closeMenu();menu.focus();}});}
const disclosure=document.querySelector('.detail-toggle');
if(disclosure){disclosure.addEventListener('click',()=>{const open=disclosure.getAttribute('aria-expanded')!=='true';disclosure.setAttribute('aria-expanded',String(open));const panel=document.getElementById(disclosure.getAttribute('aria-controls'));if(panel)panel.hidden=!open;});}
const couponToggle=document.querySelector('.stk-coupon-toggle');
const couponPanel=document.querySelector('.woocommerce-cart-form .coupon');
if(couponToggle&&couponPanel){
  document.body.classList.add('stk-coupon-enhanced');
  couponPanel.id='stk-cart-coupon';
  couponPanel.hidden=true;
  couponToggle.addEventListener('click',()=>{
    const open=couponToggle.getAttribute('aria-expanded')!=='true';
    couponToggle.setAttribute('aria-expanded',String(open));
    couponPanel.hidden=!open;
    if(open){const field=couponPanel.querySelector('input');if(field)field.focus();}
  });
}
