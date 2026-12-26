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

// קונספט מלונות: סינון, ומלונות נוספים מ-Stay22 רק אחרי בחירת תאריכים
(function(){
  document.querySelectorAll('.hconcept').forEach(function(w){
    var B=w.querySelectorAll('[data-hf]'),L=w.querySelectorAll('.hcl .hc'),E=w.querySelector('.hc-empty');
    B.forEach(function(b){b.addEventListener('click',function(){var f=b.getAttribute('data-hf'),n=0;
      B.forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});
      L.forEach(function(li){var ok=f==='all'||li.classList.contains('t-'+f);li.hidden=!ok;if(ok)n++});if(E)E.hidden=n>0})})
  });
  document.querySelectorAll('[data-hmore]').forEach(function(box){
    var go=box.querySelector('[data-s22go]'),res=box.querySelector('.hm-res'),fr=box.querySelector('.s22box'),msg=box.querySelector('.dmsg'),v='listview',L=document.documentElement.lang||'he';
    function val(n){var e=box.querySelector('[name='+n+']');return e?e.value:''}
    function url(){var la=+box.getAttribute('data-plat'),ln=+box.getAttribute('data-plng'),nr=val('near');if(nr){var p=nr.split(',');la=+p[0];ln=+p[1]}
      var q={aid:'kosherguides',campaign:'greekosher-list-p_'+(location.pathname.replace(/^\/+|\/+$/g,'').replace(/-/g,'__').replace(/\//g,'_').replace(/[^A-Za-z0-9_]/g,'').slice(0,60)||'home'),lat:la,lng:ln,nelat:(la+.009).toFixed(5),nelng:(ln+.009).toFixed(5),swlat:(la-.009).toFixed(5),swlng:(ln-.009).toFixed(5),checkin:val('ci'),checkout:val('co'),adults:val('ad'),showhotels:'true',maincolor:'197466',hidesearchbar:'true',hidelanguage:'true',hidepriceper:'true',hidemodeswitcher:'true',viewmode:v,ljs:L==='fr'?'fr':'en'};
      if(L==='he')q.currency='ILS';if(v==='map')q.zoom=15;return 'https://www.stay22.com/embed/gm?'+new URLSearchParams(q)}
    function fit(){}
    function show(){var ci=val('ci'),co=val('co');if(!ci||!co||co<=ci){msg.textContent=msg.getAttribute('data-msg');box.querySelector('[name=ci]').focus();return}
      res.hidden=false;var f=document.createElement('iframe');f.title=go.getAttribute('data-title');f.referrerPolicy='strict-origin-when-cross-origin';f.src=url();fr.innerHTML='';fr.appendChild(f);fit();go.textContent=go.getAttribute('data-again');res.scrollIntoView({behavior:'smooth',block:'start'})}
    go.addEventListener('click',show);addEventListener('resize',function(){if(!res.hidden)fit()});
    box.querySelectorAll('[data-v]').forEach(function(b){b.addEventListener('click',function(){v=b.getAttribute('data-v');box.querySelectorAll('[data-v]').forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});var f=fr.querySelector('iframe');if(f)f.src=url()})});
    var nr=box.querySelector('[name=near]');if(nr)nr.addEventListener('change',function(){var f=fr.querySelector('iframe');if(f)f.src=url()});
  });
})();
// לחיצה על מספר בסרגל ההליכה קופצת למלון (קיצור דרך לעכבר ולמגע; הרשימה עצמה נגישה רגיל)
document.addEventListener('click',function(e){var d=e.target.closest&&e.target.closest('.wr-dot[data-to]');if(!d)return;var t=document.getElementById(d.getAttribute('data-to'));if(t){t.scrollIntoView({behavior:'smooth',block:'center'});t.classList.add('hc-flash');setTimeout(function(){t.classList.remove('hc-flash')},1600)}});
// תאריכי טיסה מתעדכנים: 30 יום מהיום, לא בשישי או בשבת, חזרה אחרי שבוע
(function(){var d=new Date();d.setDate(d.getDate()+30);while(d.getDay()==5||d.getDay()==6)d.setDate(d.getDate()+1);var r=new Date(d);r.setDate(r.getDate()+7);
var f=function(x){return('0'+x.getDate()).slice(-2)+('0'+(x.getMonth()+1)).slice(-2)};var re=/(aviasales\.com\/search\/[A-Z]{3})\d{4}([A-Z]{3})\d{4}/;
document.querySelectorAll('a[href*="aviasales"]').forEach(function(a){try{var h=a.getAttribute('href');var u=new URL(h,location.href);var inner=u.searchParams.get('u');
if(inner&&re.test(inner)){u.searchParams.set('u',inner.replace(re,'$1'+f(d)+'$2'+f(r)));a.setAttribute('href',u.toString())}else if(re.test(h)){a.setAttribute('href',h.replace(re,'$1'+f(d)+'$2'+f(r)))}}catch(e){}})})();
