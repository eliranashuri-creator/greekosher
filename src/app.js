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
