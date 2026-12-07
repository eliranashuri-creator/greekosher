(function(){
  // accessibility menu - settings kept per viewer
  var root=document.documentElement, KEY='gk-a11y', st={scale:100,contrast:false,links:false,font:false,still:false};
  try{var saved=JSON.parse(localStorage.getItem(KEY)||'null');if(saved)for(var k in saved)st[k]=saved[k];}catch(e){}
  function apply(){
    root.style.zoom=st.scale===100?'':(st.scale/100);
    ['contrast','links','font','still'].forEach(function(k){root.classList.toggle('a11y-'+k,!!st[k]);var b=document.querySelector('[data-a11y="'+k+'"]');if(b)b.setAttribute('aria-pressed',String(!!st[k]));});
    var s=document.getElementById('a11yScale');if(s)s.textContent=st.scale+'%';
    try{localStorage.setItem(KEY,JSON.stringify(st));}catch(e){}
  }
  apply();
  var ab=document.getElementById('a11yBtn'),ap=document.getElementById('a11yPanel');
  if(ab&&ap){
    var close=function(f){ap.hidden=true;ab.setAttribute('aria-expanded','false');if(f)ab.focus();};
    ab.addEventListener('click',function(){var o=ap.hidden;ap.hidden=!o;ab.setAttribute('aria-expanded',String(o));if(o){var f=ap.querySelector('button');if(f)f.focus();}});
    ap.addEventListener('click',function(e){var b=e.target.closest('[data-a11y]');if(!b)return;var a=b.dataset.a11y;
      if(a==='bigger')st.scale=Math.min(150,st.scale+10);else if(a==='smaller')st.scale=Math.max(90,st.scale-10);
      else if(a==='reset')st={scale:100,contrast:false,links:false,font:false,still:false};else st[a]=!st[a];apply();});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!ap.hidden)close(true);});
    document.addEventListener('click',function(e){if(!ap.hidden&&!ap.contains(e.target)&&!ab.contains(e.target))close(false);});
  }
})();
(function(){
  var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
  // mobile menu
  var menu=$('#menu'), btn=$('.mbtn');
  if(menu&&btn){
    btn.addEventListener('click',function(){var o=menu.hasAttribute('hidden');if(o)menu.removeAttribute('hidden');else menu.setAttribute('hidden','');btn.setAttribute('aria-expanded',String(o));});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!menu.hasAttribute('hidden')){menu.setAttribute('hidden','');btn.setAttribute('aria-expanded','false');btn.focus();}});
    $$('a',menu).forEach(function(a){a.addEventListener('click',function(){menu.setAttribute('hidden','');btn.setAttribute('aria-expanded','false');});});
  }
  // destination search + filter (home)
  var cards=$('#cards'); if(!cards) return;
  var q=$('#q'), none=$('#noResults'), filter='all';
  var norm=function(s){return (s||'').toLowerCase().replace(/[״"׳'\s\-]/g,'').normalize('NFD').replace(/[̀-ͯ]/g,'');};
  function apply(){
    var term=norm(q.value), shown=0;
    $$('.card',cards).forEach(function(c){
      var ok=(filter==='all'||c.dataset.type===filter)&&(!term||norm(c.dataset.names).indexOf(term)>-1);
      c.hidden=!ok; if(ok)shown++;
    });
    none.hidden=shown>0;
    $$('[data-filter]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.filter===filter));});
  }
  $$('[data-filter]').forEach(function(b){b.addEventListener('click',function(){filter=b.dataset.filter;q.value='';apply();});});
  q.addEventListener('input',function(){filter='all';apply();});
  $('#searchForm').addEventListener('submit',function(e){e.preventDefault();apply();var v=$$('.card',cards).filter(function(c){return !c.hidden});if(v.length===1){location.href=v[0].href;return}$('#destinations').scrollIntoView();});
})();
