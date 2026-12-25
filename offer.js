/* Year-end offer: Pro for $9 with code NEWYEAR9 through December 31, 2026 (visitor's local date).
   After that date this script does nothing and every page shows the regular price. */
(function(){
if(new Date()>=new Date(2027,0,1))return;
var pro=false;try{pro=localStorage.getItem('spk_pro')==='1'}catch(e){}
if(pro)return;
var T={
en:['once. Regular price $19.','Buy Pro','Year-end price through December 31, 2026. The button applies the code <strong>NEWYEAR9</strong> for you; if checkout shows $19, type it in there.'],
'zh-CN':['一次买断，原价 $19','购买 Pro','年末价，到 2026 年 12 月 31 日为止。点按钮会自动带上优惠码 <strong>NEWYEAR9</strong>；如果付款页仍显示 $19，手动填上即可。'],
de:['einmalig, regulär $19','Pro kaufen','Jahresendpreis bis 31. Dezember 2026. Der Button übernimmt den Code <strong>NEWYEAR9</strong>. Falls an der Kasse $19 steht, gib ihn dort ein.'],
fr:['une seule fois, prix normal $19','Acheter Pro','Prix de fin d’année jusqu’au 31 décembre 2026. Le bouton applique le code <strong>NEWYEAR9</strong>. Si la page de paiement affiche $19, saisissez-le.'],
es:['un solo pago, precio normal $19','Comprar Pro','Precio de fin de año hasta el 31 de diciembre de 2026. El botón aplica el código <strong>NEWYEAR9</strong>. Si al pagar aparece $19, escríbelo allí.']};
var t=T[document.documentElement.lang]||T.en,buy=document.getElementById('buy'),price=document.getElementById('price');
if(buy&&price){
 price.innerHTML='$9 <span class="note" style="font-weight:400">'+t[0]+'</span>';
 buy.textContent=t[1]+' – $9';buy.href+='?discount_code=NEWYEAR9';
 var p=document.createElement('p');p.className='note';p.innerHTML=t[2];
 buy.insertAdjacentElement('afterend',p);
}else if(!/^\/(terms|privacy|refund|activate|affiliates)/.test(location.pathname)){
 var d=document.createElement('div');d.className='offer';d.innerHTML='Year-end price: Pro is $9 instead of $19 through December 31. <a href="/pricing">See what you get</a>';
 var h=document.querySelector('header.site');if(h)h.insertAdjacentElement('afterend',d);
}
[].forEach.call(document.querySelectorAll('[data-offer]'),function(e){e.hidden=false});
})();
