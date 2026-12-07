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
(function(){
  // Shabbat times: candle lighting 18 min before sunset on Friday, Shabbat ends when the sun is 8.5° below the horizon on Saturday
  var boxes=document.querySelectorAll('[data-lat]'); if(!boxes.length) return;
  var rad=Math.PI/180;
  boxes.forEach(function(box){
  var lat=+box.dataset.lat, lon=+box.dataset.lon, lang=box.dataset.lang||'he';
  function sunTime(date, angle){ // returns UTC Date for sun at given altitude (deg, negative below horizon) in the evening
    var y=date.getUTCFullYear(), m=date.getUTCMonth()+1, d=date.getUTCDate();
    var N=Math.floor(275*m/9)-Math.floor((m+9)/12)*(1+Math.floor((y-4*Math.floor(y/4)+2)/3))+d-30;
    var lngHour=lon/15, t=N+((18-lngHour)/24);
    var M=(0.9856*t)-3.289;
    var L=M+(1.916*Math.sin(M*rad))+(0.020*Math.sin(2*M*rad))+282.634; L=(L+360)%360;
    var RA=Math.atan(0.91764*Math.tan(L*rad))/rad; RA=(RA+360)%360;
    RA=RA+(Math.floor(L/90)*90-Math.floor(RA/90)*90); RA/=15;
    var sinDec=0.39782*Math.sin(L*rad), cosDec=Math.cos(Math.asin(sinDec));
    var cosH=(Math.sin(angle*rad)-sinDec*Math.sin(lat*rad))/(cosDec*Math.cos(lat*rad));
    if(cosH>1||cosH<-1) return null;
    var H=Math.acos(cosH)/rad/15;
    var T=H+RA-(0.06571*t)-6.622, UT=((T-lngHour)%24+24)%24;
    var r=new Date(Date.UTC(y,m-1,d,0,0,0)); r.setUTCMinutes(Math.round(UT*60)); return r;
  }
  var now=new Date(), fri=new Date(Date.UTC(now.getUTCFullYear(),now.getUTCMonth(),now.getUTCDate()));
  var add=(5-fri.getUTCDay()+7)%7; fri.setUTCDate(fri.getUTCDate()+add);
  var sat=new Date(fri); sat.setUTCDate(sat.getUTCDate()+1);
  var ss=sunTime(fri,-0.833), tz=sunTime(sat,-8.5);
  if(now.getUTCDay()===6 && tz && now>tz){fri.setUTCDate(fri.getUTCDate()+7);sat.setUTCDate(sat.getUTCDate()+7);ss=sunTime(fri,-0.833);tz=sunTime(sat,-8.5);}
  if(!ss||!tz) return;
  var cand=new Date(ss.getTime()-18*60000);
  var loc={he:'he-IL',en:'en-GB',fr:'fr-FR'}[lang]||'he-IL';
  var tf=new Intl.DateTimeFormat(loc,{hour:'2-digit',minute:'2-digit',timeZone:'Europe/Athens'});
  var df=new Intl.DateTimeFormat(loc,{weekday:'long',day:'numeric',month:'long',timeZone:'Europe/Athens'});
  box.querySelector('.zin').textContent=tf.format(cand);
  box.querySelector('.zout').textContent=tf.format(tz);
  var zd=box.querySelector('.zdate'); if(zd) zd.textContent=df.format(cand);
  });
})();
