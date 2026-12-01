var isZh=function(){return document.documentElement.lang==='zh-CN';};
function fmtStat(el,frac){
  var z=isZh(),t=el.getAttribute(z?'data-zt':'data-t');
  if(t){el.textContent=t;return;}
  var n=parseFloat(el.getAttribute(z?'data-zn':'data-n')),d=+el.getAttribute(z?'data-zd':'data-d')||0,yr=el.hasAttribute('data-yr');
  var v=n*(frac===undefined?1:frac);
  var s=yr?String(Math.round(v)):v.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
  var p=el.getAttribute(z?'data-zp':'data-p')||'',u=el.getAttribute(z?'data-zs':'data-s')||'';
  var big=/^(%|k|\+|m\+|bn|m)$/.test(u.trim());
  el.innerHTML=(p?(p.length>2&&z?'<small class="pre">'+p+'</small>':p):'')+s+(u?(big?u:'<small>'+u.trim()+'</small>'):'');
}
var stats=[].slice.call(document.querySelectorAll('.stat .v'));
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function countUp(el){
  if(el.__done||reduce||el.hasAttribute('data-yr')){el.__done=1;fmtStat(el);return;}
  el.__done=1;var t0=performance.now(),D=1400;
  (function step(t){var k=Math.min(1,(t-t0)/D);fmtStat(el,1-Math.pow(1-k,3));if(k<1)requestAnimationFrame(step);})(t0);
}
window.__onLang=function(){stats.forEach(function(el){fmtStat(el,el.__done?1:0);});};
var io=('IntersectionObserver' in window)?new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var el=e.target;io.unobserve(el);
  if(el.classList.contains('v'))countUp(el);else el.classList.add('in');});},{threshold:.2}):null;
stats.forEach(function(el){fmtStat(el,0);io?io.observe(el):countUp(el);});
[].forEach.call(document.querySelectorAll('.reveal,.tl li'),function(el,i){if(io){el.style.transitionDelay=(el.parentNode.classList.contains('tl')?([].indexOf.call(el.parentNode.children,el)*90):0)+'ms';io.observe(el);}else el.classList.add('in');});
var figs=[].slice.call(document.querySelectorAll('.gallery figure:not(.vid)'));
if(figs.length){
  var lb=document.createElement('div');lb.className='lb';lb.innerHTML='<button class="x" aria-label="Close">×</button><button class="pv" aria-label="Previous">‹</button><img alt=""><p></p><button class="nx" aria-label="Next">›</button>';
  document.body.appendChild(lb);var cur=0,img=lb.querySelector('img'),cap=lb.querySelector('p');
  function show(i){cur=(i+figs.length)%figs.length;var f=figs[cur];img.src=f.querySelector('img').src;cap.textContent=f.querySelector('figcaption')?f.querySelector('figcaption').textContent:'';lb.classList.add('open');}
  figs.forEach(function(f,i){f.addEventListener('click',function(){show(i);});});
  lb.querySelector('.x').onclick=function(){lb.classList.remove('open');};
  lb.querySelector('.pv').onclick=function(e){e.stopPropagation();show(cur-1);};
  lb.querySelector('.nx').onclick=function(e){e.stopPropagation();show(cur+1);};
  lb.addEventListener('click',function(e){if(e.target===lb)lb.classList.remove('open');});
}
document.addEventListener('keydown',function(e){
  if(e.target.closest&&e.target.closest('input,textarea'))return;
  var open=document.querySelector('.lb.open');
  if(open){if(e.key==='Escape')open.classList.remove('open');if(e.key==='ArrowRight')open.querySelector('.nx').click();if(e.key==='ArrowLeft')open.querySelector('.pv').click();return;}
  var a=e.key==='ArrowRight'?document.querySelector('[data-next]'):e.key==='ArrowLeft'?document.querySelector('[data-prev]'):null;
  if(a)location.href=a.getAttribute('href');
});
