/* Year-end offer: Pro for $9 with code NEWYEAR9 through December 31, 2026 (visitor's local date).
   After that date this script does nothing and every page shows the regular price. */
(function(){
if(new Date()>=new Date(2027,0,1))return;
var pro=false;try{pro=localStorage.getItem('spk_pro')==='1'}catch(e){}
if(pro)return;
var buy=document.getElementById('buy'),price=document.getElementById('price');
if(buy&&price){
 price.innerHTML='$9 <span class="note" style="font-weight:400">once. Regular price $19.</span>';
 buy.textContent='Buy Pro – $9';buy.href+='?discount_code=NEWYEAR9';
 var p=document.createElement('p');p.className='note';p.innerHTML='Year-end price through December 31, 2026. The button applies the code <strong>NEWYEAR9</strong> for you; if checkout shows $19, type it in there.';
 buy.insertAdjacentElement('afterend',p);
}else if(!/^\/(terms|privacy|refund|activate|affiliates)/.test(location.pathname)){
 var d=document.createElement('div');d.className='offer';d.innerHTML='Year-end price: Pro is $9 instead of $19 through December 31. <a href="/pricing">See what you get</a>';
 var h=document.querySelector('header.site');if(h)h.insertAdjacentElement('afterend',d);
}
[].forEach.call(document.querySelectorAll('[data-offer]'),function(e){e.hidden=false});
})();
