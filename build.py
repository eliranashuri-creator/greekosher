# -*- coding: utf-8 -*-
"""GreeKosher - מחולל אתר סטטי קל. python3 build.py  →  docs/ (GitHub Pages)."""
import os, json, re, shutil, hashlib, datetime, html
from urllib.parse import quote_plus, quote
from data import T, CONFIG as CFG, DESTS, P as PLACES, CATS, CAT_ICON, STATUS, CHIP, PESACH, SUPERMARKETS, KOSHER_LIST, BASIS
from data_extra import PHOTOS, BLOG_PHOTOS, HOTELS, EXTRA, TIER, GREEK_NAMES
import legal
from attractions import TRIP, GYG as GYG_MAP, GYG_LOC
from content import HERITAGE, INFO, KASHRUT
from blog import POSTS
import json as _json
MAP=_json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data_src/map.json')))

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
BASE = CFG["base_path"].rstrip("/")
URL = CFG["base_url"].rstrip("/")
UPD = CFG["updated"]
LANGS = ["he", "en", "fr"]
LANG_LABEL = {"he": "עב", "en": "EN", "fr": "FR"}
LANG_NAME = {"he": "עברית", "en": "English", "fr": "Français"}
DIR = {"he": "rtl", "en": "ltr", "fr": "ltr"}
OG_LOCALE = {"he": "he_IL", "en": "en_US", "fr": "fr_FR"}
L = "he"  # השפה שנבנית כרגע

SEEN = set()
_GR = sorted(GREEK_NAMES, key=len, reverse=True)
_GR_RE = re.compile(r"(?<![\u05d0-\u05ea])([\u05d1\u05d4\u05d5\u05dc\u05de\u05e9]?)(" + "|".join(map(re.escape, _GR)) + r")(?![\u05d0-\u05ea(]| \()")
def greek(s):
    """בעברית: בפעם הראשונה שמופיע שם יווני בעמוד, מוסיפים את ההגייה באנגלית בסוגריים."""
    def rep(m):
        n = m.group(2)
        if n in SEEN: return m.group(0)
        SEEN.add(n)
        return m.group(0) + " (" + GREEK_NAMES[n] + ")"
    return _GR_RE.sub(rep, s)
def t(x):
    """מחזיר טקסט בשפה הנוכחית. x הוא dict של T() או מחרוזת."""
    v = x[L] if isinstance(x, dict) else x
    return greek(v) if L == "he" and isinstance(x, dict) else v
def CL(): return "\u202f: " if L == "fr" else ": "
def num(x):
    x = str(x)
    if L != "fr": return x
    return x.replace(",", "\u202f").replace(".", ",")
def e(s): return html.escape(str(s), quote=True)
def te(x): return e(t(x))
def ta(x): return e(x[L] if isinstance(x, dict) else x)  # לטקסט alt: בלי תוספת ההגייה
def fmt_date(iso):
    y, m, d = iso.split("-")
    return "%d.%d.%s" % (int(d), int(m), y)

UI = {
    "skip": T("דילוג לתוכן", "Skip to content", "Aller au contenu"),
    "home": T("בית", "Home", "Accueil"),
    "dests": T("יעדים", "Destinations", "Destinations"),
    "shabbat": T("שבת וחגים", "Shabbat & holidays", "Chabbat et fêtes"),
    "products": T("מוצרים בסופר", "Supermarket products", "Produits au supermarché"),
    "howcheck": T("איך אנחנו בודקים", "How we verify", "Notre vérification"),
    "about": T("אודות", "About", "À propos"),
    "join": T("הוספה ועדכון", "Add or update", "Ajouter ou corriger"),
    "menu": T("תפריט", "Menu", "Menu"),
    "search": T("חיפוש", "Search", "Recherche"),
    "search_ph": T("לאן נוסעים? למשל, כרתים", "Where to? e.g. Crete", "Où allez-vous ? ex. Crète"),
    "search_label": T("חיפוש יעד", "Search a destination", "Rechercher une destination"),
    "source": T("מקור", "Source", "Source"),
    "checked": T("נבדק", "Checked", "Vérifié le"),
    "site": T("אתר", "Website", "Site"),
    "map": T("במפה", "Map", "Carte"),
    "call": T("טלפון", "Call", "Appeler"),
    "wa": T("וואטסאפ", "WhatsApp", "WhatsApp"),
    "email": T("מייל", "Email", "E-mail"),
    "sup": T("השגחה", "Supervision", "Surveillance"),
    "hours": T("שעות", "Hours", "Horaires"),
    "updated": T("המידע עודכן ב-", "Last updated ", "Mis à jour le "),
    "disclaimer": T("מדריך עצמאי למטייל ששומר כשרות ביוון. אנחנו לא גוף כשרות ולא בית חב״ד. לפני שאוכלים - מבקשים לראות תעודה בתוקף.",
                    "An independent guide for kosher-keeping travellers in Greece. We are not a kashrut agency or a Chabad House. Always ask to see a valid certificate before eating.",
                    "Un guide indépendant pour les voyageurs qui mangent casher en Grèce. Nous ne sommes ni un organisme de cacherout ni un Beth Habad. Demandez toujours un certificat valide avant de manger."),
    "sponsored": T("חלק מהקישורים הם קישורי שותפים. אם תזמינו דרכם נקבל עמלה קטנה, בלי עלות נוספת לכם.",
                   "Some links are affiliate links. If you book through them we earn a small commission at no extra cost to you.",
                   "Certains liens sont affiliés. Si vous réservez par leur biais, nous touchons une petite commission sans surcoût pour vous."),
}

# ---------------------------------------------------------------- קישורי שותפים
TP = CFG["travelpayouts"]
def tp(prog, u):
    """Travelpayouts. כל עוד אין מזהה פרויקט (trs) - קישור רגיל, בלי מזהה של פרויקט אחר."""
    if not TP.get("trs"): return u
    pr = TP[prog]
    return "https://tp.media/r?campaign_id=%d&marker=%s&p=%d&trs=%s&u=%s" % (pr["campaign_id"], TP["marker"], pr["p"], TP["trs"], quote_plus(u))
def flights(dest_code):
    d = datetime.date.fromisoformat(UPD) + datetime.timedelta(days=30)
    while d.weekday() in (4, 5): d += datetime.timedelta(days=1)  # לא בשישי או בשבת
    r = d + datetime.timedelta(days=7)  # אותו יום בשבוע, גם הוא לא שישי או שבת
    return tp("aviasales", "https://www.aviasales.com/search/TLV%s%s%s2" % (d.strftime("%d%m"), dest_code, r.strftime("%d%m")))
def yesim():
    return tp("yesim", {"he": "https://yesim.tech/he/country/greece/", "en": "https://yesim.tech/country/greece/", "fr": "https://yesim.tech/fr/country/greece/"}[L])
def klook(q):  # הוחלף ב-GetYourGuide (שותף ישיר)
    return gyg_search(q, "greekosher-blog")
def kiwitaxi(): return tp("kiwitaxi", "https://kiwitaxi.com/%s/greece" % ("fr" if L == "fr" else "en"))
def map_near(lat, lon):
    """מפת Stay22 (קישור שותפים) סביב בית חב״ד. חיפוש Booking דרך Stay22 מאבד את הסינון לפי מרחק, המפה לא."""
    return "https://www.stay22.com/embed/gm?aid=kosherguides&campaign=greekosher-map&lat=%.5f&lng=%.5f&zoom=15&showhotels=true&maincolor=197466&hidelanguage=true&viewmode=map&ljs=%s%s" % (lat, lon, "fr" if L == "fr" else "en", "&currency=ILS" if L == "he" else "")

def booking_near(lat, lon, meters=1500):
    lang = {"he": "he", "en": "en-gb", "fr": "fr"}[L]
    u = ("https://www.booking.com/searchresults.%s.html?dest_type=latlong&latitude=%.5f&longitude=%.5f&order=distance_from_search&nflt=distance%%3D%d" % (lang, lat, lon, meters))
    return u + ("&aid=" + CFG["booking_aid"] if CFG["booking_aid"] else "")
LR_CITY = {"athens": "athens", "thessaloniki": "salonica", "rhodes": "rhodes", "crete": "crete", "mykonos": "mykonos", "santorini": "santorini", "corfu": "corfu"}
def car_rental(slug=None):
    """Localrent דרך Travelpayouts, ישר לעמוד היעד."""
    c = LR_CITY.get(slug or "")
    return tp("localrent", "https://localrent.com/en/greece/%s" % (c + "/" if c else ""))
# GetYourGuide - שותף ישיר (אותו חשבון כמו KohSher). נפתח בשפת העמוד: עברית, אנגלית או צרפתית
GYG_ID = "VADKSUE"
GYG_PATH = {"he": "he-il/", "en": "", "fr": "fr-fr/"}
GYG_LOCALE = {"he": "he-IL", "en": "en-US", "fr": "fr-FR"}
GYG_CUR = {"he": "ILS", "en": "USD", "fr": "EUR"}
def gyg_search(q, cmp="greekosher"):
    return "https://www.getyourguide.com/%ss/?q=%s&partner_id=%s&cmp=%s" % (GYG_PATH[L], quote_plus(q), GYG_ID, cmp)
def gyg_tour(loc, tid, cmp="greekosher"):
    return "https://www.getyourguide.com/%s%s/-t%s/?partner_id=%s&cmp=%s" % (GYG_PATH[L], loc, tid, GYG_ID, cmp)
def GYG_NOTE(): return '<p class="gygnote">%s</p>' % te(T("הצעות של GetYourGuide · קישור שותפים", "Offers from GetYourGuide · affiliate", "Offres GetYourGuide · lien affilié"))
def gyg_widget(q, n=3):
    """כרטיסי סיורים של GetYourGuide (תמונה, דירוג ומחיר), לפי חיפוש, בשפה ובמטבע של העמוד."""
    return ('<div class="gygbox"><div data-gyg-href="https://widget.getyourguide.com/default/activities.frame" data-gyg-locale-code="%s" data-gyg-currency="%s" data-gyg-widget="activities" '
            'data-gyg-number-of-items="%d" data-gyg-partner-id="%s" data-gyg-q="%s"></div>%s</div>' % (GYG_LOCALE[L], GYG_CUR[L], n, GYG_ID, e(q), GYG_NOTE()))
def gyg_avail(tid):
    """כרטיס של סיור מסוים, עם תאריכים פנויים ומחיר."""
    return ('<div class="gygbox"><div data-gyg-href="https://widget.getyourguide.com/default/availability.frame" data-gyg-tour-id="%s" data-gyg-locale-code="%s" data-gyg-currency="%s" '
            'data-gyg-widget="availability" data-gyg-variant="horizontal" data-gyg-partner-id="%s"></div>%s</div>' % (tid, GYG_LOCALE[L], GYG_CUR[L], GYG_ID, GYG_NOTE()))
# הסכמה לעוגיות (GDPR/ePrivacy): כרטיסי GetYourGuide נטענים רק אחרי אישור, ורק כשמתקרבים אליהם בגלילה.
# הבחירה נשמרת בדפדפן (localStorage, הכרחי לזכירת הבחירה), ואפשר לשנות אותה בכל עמוד מכפתור "הגדרות עוגיות" בתחתית.
def gyg_block():
    S = {k: t(v) for k, v in {
        "msg": T("בדפים האלה מוצגים סיורים של GetYourGuide, שעשויה להשתמש בעוגיות ובמידע טכני מהדפדפן. נטען אותם רק אם תאשרו.",
                 "These pages show tours from GetYourGuide, which may use cookies and technical data from your browser. We only load them if you agree.",
                 "Ces pages affichent des visites GetYourGuide, qui peut utiliser des cookies et des données techniques de votre navigateur. Nous ne les chargeons qu'avec votre accord."),
        "pol": T("מדיניות פרטיות", "Privacy policy", "Politique de confidentialité"),
        "yes": T("אישור", "Accept", "Accepter"), "no": T("דחייה", "Decline", "Refuser"),
        "ph": T("כאן מוצגים סיורים של GetYourGuide עם תאריכים ומחירים. הם נטענים רק בהסכמה לעוגיות שלהם.",
                "GetYourGuide tours with dates and prices appear here. They load only if you accept their cookies.",
                "Les visites GetYourGuide, avec dates et prix, s'affichent ici. Elles ne se chargent qu'avec votre accord pour leurs cookies."),
        "show": T("הצגת הסיורים", "Show tours", "Afficher les visites"),
        "lab": T("הסכמה לעוגיות", "Cookie consent", "Consentement aux cookies")}.items()}
    banner = ('<div class="ck" id="ck" role="region" aria-label="%s" hidden><p>%s <a href="%s">%s</a></p><div class="ckb"><button type="button" class="cka" data-ck="no">%s</button><button type="button" class="cka" data-ck="yes">%s</button></div></div>'
              % (e(S["lab"]), e(S["msg"]), href("privacy/"), e(S["pol"]), e(S["no"]), e(S["yes"])))
    js = ("<script>(function(){var K='gk-ck',S=%s,ID='%s';function g(){try{return localStorage.getItem(K)}catch(x){return null}}function p(v){try{localStorage.setItem(K,v)}catch(x){}}"
          "var W=document.querySelectorAll('[data-gyg-widget]'),bn=document.getElementById('ck'),done=0;"
          "function go(){if(done)return;done=1;var s=document.createElement('script');s.src='https://widget.getyourguide.com/dist/pa.umd.production.min.js';s.async=1;s.setAttribute('data-gyg-partner-id',ID);document.body.appendChild(s)}"
          "function lazy(){document.querySelectorAll('.gygph').forEach(function(n){n.remove()});if(!('IntersectionObserver' in window))return go();var o=new IntersectionObserver(function(x){for(var i=0;i<x.length;i++)if(x[i].isIntersecting){o.disconnect();go();break}},{rootMargin:'900px 0px'});W.forEach(function(n){o.observe(n)})}"
          "function yes(){p('yes');if(bn)bn.hidden=true;lazy()}"
          "function ph(){W.forEach(function(n){var d=document.createElement('div');d.className='gygph';var t=document.createElement('p');t.textContent=S.ph;var b=document.createElement('button');b.type='button';b.className='cka';b.textContent=S.show;b.onclick=yes;d.appendChild(t);d.appendChild(b);n.parentNode.insertBefore(d,n)})}"
          "if(bn)bn.addEventListener('click',function(ev){var v=ev.target.getAttribute&&ev.target.getAttribute('data-ck');if(v==='yes')yes();else if(v==='no'){p('no');bn.hidden=true}});"
          "var c=g();if(c==='yes')lazy();else{ph();if(c!=='no'&&bn)bn.hidden=false}})();</script>") % (json.dumps({"ph": S["ph"], "show": S["show"]}, ensure_ascii=False), GYG_ID)
    if L == "he":  # בעברית אין באנר: נטען בגלילה, והגילוי נמצא במדיניות הפרטיות
        return ("<script>(function(){var W=document.querySelectorAll('[data-gyg-widget]'),d=0;function go(){if(d)return;d=1;var s=document.createElement('script');s.src='https://widget.getyourguide.com/dist/pa.umd.production.min.js';s.async=1;s.setAttribute('data-gyg-partner-id','%s');document.body.appendChild(s)}"
                "if(!('IntersectionObserver' in window))return go();var o=new IntersectionObserver(function(x){for(var i=0;i<x.length;i++)if(x[i].isIntersecting){o.disconnect();go();break}},{rootMargin:'900px 0px'});W.forEach(function(n){o.observe(n)})})();</script>") % GYG_ID
    return banner + js
CK_RESET = "<script>document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-ckreset]');if(!b)return;try{localStorage.removeItem('gk-ck')}catch(x){}location.reload()});</script>"

# תמונה אמיתית לכל יעד (מ-PHOTOS, ויקימדיה ברישיון חופשי) - איזו מהשלוש מובילה
HERO_IX = {"athens": 0, "thessaloniki": 0, "rhodes": 1, "crete": 0, "mykonos": 0, "santorini": 0, "corfu": 2, "islands": 2}
def hero_photo(slug):
    ph = PHOTOS.get(slug) or []
    return ph[min(HERO_IX.get(slug, 0), len(ph) - 1)] if ph else None
def wm(u, w): return u.replace("/1280px-", "/%dpx-" % w)
# צילומי ויקימדיה שמאוחסנים אצלנו (src/img/p, הוקטנו ונדחסו ל-WebP) - מהיר יותר ובלי פנייה לשרת חיצוני
PDIM = json.load(open(os.path.join(ROOT, "src/img/p/dims.json")))
for _k, _v in PHOTOS.items():
    for _i, _p in enumerate(_v): _p["key"] = "%s-%d" % (_k, _i)
def local(p): return p.get("key") in PDIM
def psrc(p, w):
    if local(p): return "%s/assets/img/p/%s-%d.webp" % (BASE, p["key"], 500 if w < 500 else w)
    return wm(p["u"], w)
def pwh(p):
    if local(p): return PDIM[p["key"]]
    return [1280, 853]
def pimg(p, sizes, cls="", eager=False, ws=(500, 960, 1280), src_w=960):
    W, H = pwh(p)
    ref = "" if local(p) else ' referrerpolicy="no-referrer"'
    return '<img%s src="%s" srcset="%s" sizes="%s" alt="%s" width="%d" height="%d" %s%s>' % (
        (' class="%s"' % cls) if cls else "", e(psrc(p, src_w)), e(", ".join("%s %dw" % (psrc(p, w), w) for w in ws)), sizes, ta(p["alt"]), W, H,
        'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"', ref)
def resized(p): return (" · " + te(T("הוקטנה", "resized", "redimensionnée"))) if local(p) else ""
def photo_credit(p):
    by = p["by"] if p["by"] != "Public domain" else t(T("מחבר לא ידוע", "Unknown author", "Auteur inconnu"))
    return '<a href="%s" %s>%s</a> · %s%s' % (e(p["src"]), EXT, e(by), lic_link(p["lic"]), resized(p))

BK_AFF = True  # כל קישור Booking עובר דרך Stay22, ולכן הוא קישור שותפים ומסומן כך
def aff_btn(u, label, af=True):
    return '<a class="act affb" href="%s" %s>%s%s</a>' % (e(u), SP if af else EXT, te(label), (' <span class="aff">%s</span>' % te(T("שותפים", "affiliate", "affilié"))) if af else "")
def chabad_of(slug):
    return next((p for p in PLACES if p["dest"] == slug and p["cat"] == "chabad" and p.get("lat")), None)
def book_url(kind, arg=None):
    if kind == "klook": return klook(arg), True
    if kind == "flights": return flights(arg), True
    if kind == "bsearch": return "https://www.booking.com/searchresults.html?ss=" + quote_plus(arg), BK_AFF
    if kind == "gyg": return gyg_search(arg), True
    if kind == "yesim": return yesim(), True
    if kind == "taxi": return kiwitaxi(), True
    if kind == "car": return car_rental(arg), True
    if kind == "near":
        c = chabad_of(arg) or next(d for d in DESTS if d["slug"] == arg); return map_near(c["lat"], c["lon"]), BK_AFF
    raise ValueError(kind)
def gmaps(q): return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(q)
def gwalk(o, d): return "https://www.google.com/maps/dir/?api=1&travelmode=walking&origin=%s&destination=%s" % (quote_plus(o), quote_plus(d))
SP = 'target="_blank" rel="sponsored nofollow noopener"'
EXT = 'target="_blank" rel="noopener"'
def tel(p): return "tel:" + re.sub(r"[^\d+]", "", p)
def wa(p): return "https://wa.me/%s?text=%s" % (re.sub(r"\D", "", p), quote_plus(t(CFG["wa_hello"])))

# ---------------------------------------------------------------- נכסים
ICONS = {os.path.splitext(f)[0] for f in os.listdir(os.path.join(ROOT, "src/icons")) if f.endswith(".webp")}
def icon(n, cls="ic"):
    return '<img class="%s" src="%s/assets/icons/%s.webp" alt="" width="64" height="64" loading="lazy" aria-hidden="true">' % (cls, BASE, n)
ILLU = {
    "athens": T("איור של האקרופוליס מעל בתי פלאקה באתונה, יוון", "Illustration of the Acropolis above the houses of Plaka, Athens, Greece", "Illustration de l'Acropole au-dessus des maisons de Plaka, Athènes, Grèce"),
    "thessaloniki": T("איור של המגדל הלבן וטיילת הים של סלוניקי, יוון", "Illustration of the White Tower and the waterfront of Thessaloniki, Greece", "Illustration de la Tour Blanche et du front de mer de Thessalonique, Grèce"),
    "rhodes": T("איור של חומות העיר העתיקה ושער מבוצר ברודוס, יוון", "Illustration of the Old Town walls and a fortified gate in Rhodes, Greece", "Illustration des remparts et d'une porte fortifiée de la vieille ville de Rhodes, Grèce"),
    "crete": T("איור של הנמל הוונציאני והמגדלור של חאניה, כרתים", "Illustration of the Venetian harbour and lighthouse of Chania, Crete", "Illustration du port vénitien et du phare de La Canée, Crète"),
    "mykonos": T("איור של טחנות הרוח של מיקונוס מעל הים, יוון", "Illustration of the Mykonos windmills above the sea, Greece", "Illustration des moulins de Mykonos au-dessus de la mer, Grèce"),
    "santorini": T("איור של כנסיות עם כיפות כחולות ושקיעה מעל הקלדרה בסנטוריני", "Illustration of blue-domed churches and a sunset over the Santorini caldera", "Illustration d'églises à coupole bleue et d'un coucher de soleil sur la caldeira de Santorin"),
    "corfu": T("איור של בתי העיר העתיקה של קורפו לאורך המפרץ, יוון", "Illustration of Corfu Old Town houses along the bay, Greece", "Illustration des maisons de la vieille ville de Corfou le long de la baie, Grèce"),
    "islands": T("איור של מעבורת שנכנסת לנמל באי יווני", "Illustration of a ferry arriving at a Greek island harbour", "Illustration d'un ferry arrivant dans le port d'une île grecque"),
}
def ill_alt(slug):
    return ta(ILLU[slug]) if slug in ILLU else ""
INLINE_CSS = open(os.path.join(ROOT, "src/style.css"), encoding="utf-8").read().replace("url(fonts/", "url(" + BASE + "/assets/fonts/")
INLINE_CSS = re.sub(r"/\*.*?\*/", "", INLINE_CSS, flags=re.S); INLINE_CSS = re.sub(r"\s*\n\s*", "", INLINE_CSS)
DEST_IMG = {d["slug"]: os.path.exists(os.path.join(ROOT, "src/img/kosher-travel-%s-greece.webp" % d["slug"])) for d in DESTS}
def small(src, w=480): return src.replace("-960.webp", "-%d.webp" % w) if src.endswith("-960.webp") else src.replace(".webp", "-%d.webp" % w)
def dest_photo(d, cls="photo", eager=False):
    if DEST_IMG[d["slug"]]:
        src = "%s/assets/img/kosher-travel-%s-greece.webp" % (BASE, d["slug"])
        sz = "(max-width:900px) 100vw, 960px" if eager else "(max-width:650px) 92vw, 380px"
        return '<div class="%s"><img src="%s" srcset="%s 480w, %s 720w, %s 960w" sizes="%s" alt="%s" width="960" height="589"%s></div>' % (cls, src, small(src), small(src, 720), src, sz, ill_alt(d["slug"]), ' fetchpriority="high"' if eager else ' loading="lazy"')
    return '<div class="%s noimg">%s</div>' % (cls, icon("o-map", "ic big"))
def asset_hash():
    h = hashlib.md5()
    for f in ["src/style.css", "src/app.js", "src/t.js"]: h.update(open(os.path.join(ROOT, f), "rb").read())
    return h.hexdigest()[:8]
AV = asset_hash()

# ---------------------------------------------------------------- מעטפת עמוד
def prefix(lang): return BASE + ("" if lang == "he" else "/" + lang)
def href(path, lang=None): return prefix(lang or L) + "/" + path
def abs_url(path, lang=None): return URL + ("" if (lang or L) == "he" else "/" + (lang or L)) + "/" + path

def nav_items():
    return [("#destinations", UI["dests"]), ("shabbat/", UI["shabbat"]), ("info/", T("מידע למטייל", "Travel info", "Infos pratiques")), ("heritage/", T("מורשת יהודית", "Jewish heritage", "Patrimoine juif")), ("blog/", T("בלוג", "Blog", "Blog"))]

# כותרות קצרות לגוגל (באנגלית ובצרפתית הכותרות המלאות ארוכות מדי לתוצאות החיפוש). הכותרת בעמוד נשארת המלאה
SEO_T = {
 "kosher-restaurants-athens": ("Kosher food in Athens 2027: kosher restaurants guide", "Restaurants casher à Athènes : guide complet (2026)"),
 "kosher-food-mykonos": ("Kosher food on Mykonos: what's there (2026)", "Manger casher à Mykonos : ce qui existe (2026)"),
 "kosher-food-crete": ("Kosher food in Crete: Chabad taverna & Le Chaim", "Manger casher en Crète : taverne Habad, Le Chaim"),
 "kosher-restaurants-rhodes": ("Kosher restaurants in Rhodes & Shabbat (2027)", "Restaurants casher à Rhodes et Chabbat (2027)"),
 "kosher-restaurants-greece": ("Kosher restaurants in Greece by city & island", "Restaurants casher en Grèce par ville et île"),
 "winter-in-greece-kosher": ("Winter in Greece: where to go and eat kosher", "L'hiver en Grèce : où aller et manger casher"),
 "week-in-greece-kosher": ("A week in Greece eating kosher: Athens & Crete", "Une semaine casher en Grèce : Athènes et Crète"),
 "shabbat-on-greek-islands": ("Shabbat on the Greek islands without Chabad", "Chabbat dans les îles grecques sans Beth Habad"),
 "jewish-rhodes-walk": ("Jewish Rhodes: a walk through the Jewish quarter", "Rhodes juive : balade dans le quartier juif"),
 "thessaloniki-jerusalem-of-the-balkans": ("Jewish Thessaloniki, Jerusalem of the Balkans", "Thessalonique, la Jérusalem des Balkans"),
 "mykonos-or-santorini-kosher": ("Mykonos or Santorini for kosher travellers?", "Mykonos ou Santorin pour le voyageur casher ?"),
 "pesach-2027-greece": ("Pesach 2027 in Greece: kosher hotel programmes", "Pessah 2027 en Grèce : programmes casher"),
 "kosher-crete-5-days": ("Crete in 5 days with kosher food: full itinerary", "La Crète en 5 jours en mangeant casher"),
 "pesach-2027-crete": ("Pesach 2027 in Crete: kosher hotels and areas", "Pessah 2027 en Crète : hôtels casher et régions"),
 "shabbat-in-athens": ("Shabbat in Athens: meals, prayers, hotels with a key", "Chabbat à Athènes : repas, offices et hôtels"),
 "kosher-hotels-greece": ("Kosher hotels in Greece: what really exists", "Hôtel casher en Grèce : ce qui existe vraiment"),
 "kosher-cheese-milk-greece": ("Kosher cheese and milk in Greece: is feta kosher?", "Fromage et lait casher en Grèce : et la feta ?"),
 "athens-3-days-kosher": ("3 days in Athens: itinerary with kosher food", "3 jours à Athènes : itinéraire casher"),
 "kosher-supermarket-greece": ("Kosher shopping in Greek supermarkets", "Courses casher dans les supermarchés grecs"),
}
def post_seo_title(p):
    if L != "he" and p["slug"] in SEO_T: return SEO_T[p["slug"]][0 if L == "en" else 1]
    return t(p["title"])
def seo_title(title, lim=62):
    """כותרת לגוגל: עד ~62 תווים. קודם מוותרים על הסיומת, ואז מקצרים לחלק שלפני הנקודתיים (+ השנה)."""
    if len(title) + 14 <= lim: return title + " | GreeKosher"
    if len(title) <= lim: return title
    head = re.split(r"\s*[:\u2013-]\s+", title, maxsplit=1)[0]
    yr = re.search(r"\((20\d\d)\)\s*$", title)
    short = head + (" (%s)" % yr.group(1) if yr and yr.group(1) not in head else "")
    return short + " | GreeKosher" if len(short) + 14 <= lim else short
def seo_desc(d, lim=158):
    d = " ".join(str(d).split())
    if len(d) <= lim: return d
    cut = d[:lim]
    i = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
    if i >= 90: return cut[:i + 1]
    return cut.rsplit(" ", 1)[0].rstrip(",;:-") + "…"
def page(path, title, desc, body, jsonld=None, og=None, active="", langs=None):
    canon = abs_url(path)
    full = "GreeKosher | " + t(CFG["tagline"]) if not title else seo_title(title)
    desc = seo_desc(desc)
    LL = langs or LANGS
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s">' % (l, e(abs_url(path, l))) for l in LL) + '<link rel="alternate" hreflang="x-default" href="%s">' % e(abs_url(path, "he"))
    lsw = "".join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (e(href(path, l)), l, l, ' aria-current="true"' if l == L else "", LANG_LABEL[l]) for l in LL)
    nav = '<a href="%s#destinations">%s</a>' % (href(""), te(UI["dests"])) + "".join('<a href="%s"%s>%s</a>' % (href(p), ' aria-current="page"' if active == p else "", te(x)) for p, x in nav_items()[1:])
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(o, ensure_ascii=False) for o in (jsonld or []))
    bn = [("", "o-map", UI["dests"], "#destinations"), ("shabbat/", "o-shabbat", T("שבת", "Shabbat", "Chabbat"), ""),
          ("products/", "list", T("מוצרים", "Products", "Produits"), ""), ("how-we-check/", "chabad", T("אמינות", "Trust", "Fiabilité"), "")]
    bnav = "".join('<a href="%s%s"%s>%s<span>%s</span></a>' % (href(p), h, ' aria-current="page"' if active == p and p else "", icon(ic), te(x)) for p, ic, x, h in bn)
    bnav += '<button type="button" class="mbtn" aria-expanded="false" aria-controls="menu"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span>%s</span></button>' % te(UI["menu"])
    dests_foot = "".join('<a href="%s">%s</a>' % (href("d/%s/" % d["slug"]), te(d["name"])) for d in DESTS)
    return f"""<!doctype html>
<html lang="{L}" dir="{DIR[L]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(canon)}">
{alts}
<meta name="theme-color" content="#faf7ef">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta property="og:type" content="{'article' if path.startswith('blog/') and path != 'blog/' else 'website'}"><meta property="og:site_name" content="GreeKosher"><meta property="og:locale" content="{OG_LOCALE[L]}">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(canon)}">
<meta property="og:image" content="{e(og or URL + '/assets/img/greekosher-kosher-travel-greece.jpg')}"><meta property="og:image:width" content="{960 if og and 'kosher-travel-' in og else 1600 if og and '/blog/' in og else 1200}"><meta property="og:image:height" content="{589 if og and 'kosher-travel-' in og else 982 if og and '/blog/' in og else 630}">
<meta name="twitter:card" content="summary_large_image"><meta name="msvalidate.01" content="AEF3B3418CF99A9C8C7B3C2B02ECC482">
<link rel="icon" href="{BASE}/favicon.ico?v=k2" sizes="48x48"><link rel="icon" href="{BASE}/assets/img/favicon-64.png?v=k2" type="image/png" sizes="64x64"><link rel="icon" href="{BASE}/assets/img/favicon-96.png?v=k2" type="image/png" sizes="96x96"><link rel="icon" href="{BASE}/assets/img/favicon-192.png?v=k2" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{BASE}/assets/img/apple-touch-icon.png?v=k2">
<link rel="preload" href="{BASE}/assets/fonts/heebo-he.woff2" as="font" type="font/woff2" crossorigin>
<style>{INLINE_CSS}</style>
<link rel="alternate" type="text/plain" title="LLM summary" href="{URL}/llms.txt">
{ld}
</head>
<body>
<a class="skip" href="#main">{te(UI['skip'])}</a>
<header class="wrap top">
<a class="brand" href="{href('')}" aria-label="GreeKosher - {te(CFG['tagline'])}"><img src="{BASE}/assets/img/greekosher-logo.webp" srcset="{BASE}/assets/img/greekosher-logo-260.webp 260w, {BASE}/assets/img/greekosher-logo.webp 520w" sizes="206px" alt="GreeKosher" width="520" height="167"><span>{te(CFG['tagline'])}</span></a>
<nav class="mainnav" aria-label="{te(UI['menu'])}">{nav}</nav>
<div class="lang" role="group" aria-label="Language">{lsw}</div>
</header>
<nav class="menu" id="menu" aria-label="{te(UI['menu'])}" hidden>{nav}<a href="{href('join/')}">{te(UI['join'])}</a><div class="lang">{lsw}</div></nav>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap fgrid">
<div><img src="{BASE}/assets/img/greekosher-logo-260.webp" alt="{ta(T('GreeKosher - מדריך כשר ליוון', 'GreeKosher - kosher guide to Greece', 'GreeKosher - guide casher de la Grèce'))}" width="190" height="61" loading="lazy"><p>{te(UI['disclaimer'])}</p><p class="small">{te(UI['updated'])}{fmt_date(UPD)}</p></div>
<div><h2>{te(UI['dests'])}</h2>{dests_foot}</div>
<div><h2>{te(T('מידע', 'Info', 'Infos'))}</h2><a href="{href('chabad/')}">{te(T('בתי חב״ד ביוון', 'Chabad Houses in Greece', 'Beth Habad en Grèce'))}</a><a href="{href('shabbat/')}">{te(UI['shabbat'])}</a><a href="{href('products/')}">{te(UI['products'])}</a><a href="{href('how-we-check/')}">{te(UI['howcheck'])}</a><a href="{href('kashrut/')}">{te(T('מונחי כשרות', 'Kashrut terms', 'Termes de cacherout'))}</a><a href="{href('info/')}">{te(T('מידע למטייל', 'Travel info', 'Infos pratiques'))}</a><a href="{href('heritage/')}">{te(T('מורשת יהודית', 'Jewish heritage', 'Patrimoine juif'))}</a><a href="{href('blog/')}">{te(T('בלוג', 'Blog', 'Blog'))}</a></div>
<div><h2>GreeKosher</h2><a href="{href('about/')}">{te(UI['about'])}</a><a href="{href('join/')}">{te(UI['join'])}</a><a href="{href('disclosure/')}">{te(T('גילוי נאות', 'Disclosure', 'Transparence'))}</a><a href="https://www.facebook.com/profile.php?id=61597480798581" rel="me noopener">{te(T('עקבו אחרינו בפייסבוק', 'Follow us on Facebook', 'Suivez-nous sur Facebook'))}</a></div>
<div><h2>{te(T('אתרים נוספים שלנו', 'More of our sites', 'Nos autres sites'))}</h2><a href="https://kohsher.com/{'' if L == 'he' else L + '/'}">{te(T('KohSher - כשר בתאילנד', 'KohSher - kosher in Thailand', 'KohSher - casher en Thaïlande'))}</a><a href="https://shabbatmap.com/{'' if L == 'he' else L + '/'}">{te(T('ShabbatMap - מלונות ליד בית חב״ד בעולם', 'ShabbatMap - hotels near Chabad worldwide', 'ShabbatMap - hôtels près d’un Beth Habad dans le monde'))}</a><a href="https://linotrip.com/" hreflang="he">{te(T('LinoTrip - מתכנן טיול לווייטנאם', 'LinoTrip - Vietnam trip planner (Hebrew)', 'LinoTrip - voyage au Vietnam (en hébreu)'))}</a><a href="https://retreatime.co.il/" hreflang="he">{te(T('זמן לריטריט - ריטריטים בישראל ובחו״ל', 'RetreaTime - retreats in Israel and abroad (Hebrew)', 'RetreaTime - retraites en Israël et à l’étranger (en hébreu)'))}</a></div>
</div><div class="wrap small sponsor"><p>{te(UI['sponsored'])}</p><nav class="legal" aria-label="{te(T('מידע משפטי', 'Legal', 'Mentions légales'))}"><a href="{href('terms/')}">{te(T('תנאי שימוש', 'Terms of use', "Conditions d'utilisation"))}</a><a href="{href('privacy/')}">{te(T('מדיניות פרטיות', 'Privacy policy', 'Confidentialité'))}</a><a href="{href('accessibility/')}">{te(T('הצהרת נגישות', 'Accessibility statement', 'Accessibilité'))}</a><a href="{href('credits/')}">{te(T('קרדיטים ורישיונות', 'Credits & licences', 'Crédits et licences'))}</a><a href="{href('site-info/')}" rel="nofollow">{te(T('פרטי מפעיל', 'Legal notice', 'Mentions légales'))}</a>{"" if L == "he" else '<button type="button" class="cklink" data-ckreset>' + te(T('הגדרות עוגיות', 'Cookie settings', 'Paramètres des cookies')) + '</button>'}<span>© 2026 GreeKosher</span></nav></div></footer>
<nav class="bnav" aria-label="{te(UI['menu'])}">{bnav}</nav>

<script src="{BASE}/assets/app.js?v={AV}" defer></script><script src="{BASE}/assets/t.js?v={AV}" defer></script>{gyg_block() if "data-gyg-widget" in body else ""}{CK_RESET}
</body>
</html>"""

# קישורים חיצוניים בשפת העמוד, כשהאתר החיצוני תומך בה (נבדק מול תגיות hreflang של כל אתר)
ALT = {  # url באנגלית -> (עברית, צרפתית)
    "https://jewishthessaloniki.com/en/": ("https://jewishthessaloniki.com/", "https://jewishthessaloniki.com/fr/"),
    "https://jewishthessaloniki.com/en/chabad-house/": ("https://jewishthessaloniki.com/chabad-house/", "https://jewishthessaloniki.com/fr/chabad-house/"),
    "https://jewishthessaloniki.com/en/food/340/": ("https://jewishthessaloniki.com/food/336/", "https://jewishthessaloniki.com/fr/food/347/"),
    "https://jewishthessaloniki.com/en/food/361/": ("https://jewishthessaloniki.com/food/357/", "https://jewishthessaloniki.com/fr/food/368/"),
    "https://jewishthessaloniki.com/en/food/388/": ("https://jewishthessaloniki.com/food/384/", "https://jewishthessaloniki.com/fr/food/395/"),
    "https://jewishthessaloniki.com/en/food/763/": ("https://jewishthessaloniki.com/food/756/", "https://jewishthessaloniki.com/fr/food/288/"),
    "https://jewishthessaloniki.com/en/judaism/424/": (None, "https://jewishthessaloniki.com/fr/judaism/431/"),
    "https://jewishthessaloniki.com/en/judaism/446/": ("https://jewishthessaloniki.com/judaism/438/", "https://jewishthessaloniki.com/fr/judaism/453/"),
    "https://jewishthessaloniki.com/en/judaism/468/": ("https://jewishthessaloniki.com/judaism/463/", "https://jewishthessaloniki.com/fr/judaism/475/"),
    "https://jewishthessaloniki.com/en/shabbat/": ("https://jewishthessaloniki.com/shabbat/", "https://jewishthessaloniki.com/fr/shabbat/"),
    "https://jewishthessaloniki.com/en/tourist-info/": ("https://jewishthessaloniki.com/tourist-info/", "https://jewishthessaloniki.com/fr/tourist-info/"),
    "https://chabadrhodes.com/en/": ("https://chabadrhodes.com/", "https://chabadrhodes.com/fr/"),
    "https://chabadrhodes.com/en/chabad-house/": ("https://chabadrhodes.com/chabad-house/", "https://chabadrhodes.com/fr/chabad-house/"),
    "https://chabadrhodes.com/en/food/5522/": ("https://chabadrhodes.com/food/5511/", "https://chabadrhodes.com/fr/food/5529/"),
    "https://chabad-mykonos.com/en/": ("https://chabad-mykonos.com/", "https://chabad-mykonos.com/fr/"),
    "https://chabad-mykonos.com/en/about/": ("https://chabad-mykonos.com/about/", "https://chabad-mykonos.com/fr/about/"),
    "https://chabad-mykonos.com/en/food/": ("https://chabad-mykonos.com/food/", "https://chabad-mykonos.com/fr/food/"),
    "https://chabadcrete.com/en/": ("https://chabadcrete.com/", "https://chabadcrete.com/fr/"),
}
def localize(u, lang):
    raw = html.unescape(u)
    if raw in ALT:
        he, fr = ALT[raw]
        v = {"he": he, "fr": fr}.get(lang)
        return html.escape(v) if v else u
    if lang == "he" and raw.startswith("https://www.chabad.gr/templates/") and not raw.endswith("/lang/he"):
        return html.escape(raw + "/lang/he")
    if raw.startswith("https://commons.wikimedia.org/wiki/File:") and lang in ("he", "fr"):
        return html.escape(raw + "?uselang=" + lang)
    if raw.startswith("https://creativecommons.org/licenses/"):
        return html.escape(raw + "deed." + lang)
    if raw.startswith("https://www.google.com/maps/search/"):
        return html.escape(raw + "&hl=" + {"he": "iw", "en": "en", "fr": "fr"}[lang])
    return u
def localize_links(content, lang):
    return re.sub(r'href="(https://[^"]+)"', lambda m: 'href="%s"' % localize(m.group(1), lang), content)

PAGES = []  # (lang, path) ל-sitemap

# ---------------------------------------------------------------- קישורים פנימיים אוטומטיים
def link_terms():
    """(מונח בשפה הנוכחית, נתיב). כל יעד/מקום מקושר פעם אחת בעמוד, בהופעה הראשונה בטקסט רץ."""
    terms = []
    for d in DESTS:
        if d["slug"] != "islands": terms.append((d["name"][L], "d/%s/" % d["slug"]))
    terms += [(chb_name(s_)[L], "chabad/%s/" % s_) for s_ in CHB]
    terms += [(t(T("בתי חב״ד ביוון", "Chabad Houses in Greece", "Beth Habad en Grèce")), "chabad/")]
    terms += [("Gostijo", "d/athens/#gostijo"), ("Parakalo", "d/athens/#parakalo"), ("E-Kosher", "d/athens/#ekosher"), ("ASPENGR", "d/athens/#aspengr"),
              ("Hashalom", "d/thessaloniki/#hashalom"), ("Le Chaim", "d/crete/#lechaim")]
    terms += [(t(x), u) for x, u in [
        (T("מסעדת ירושלים", "Jerusalem Restaurant", "restaurant Jérusalem"), "d/rhodes/#jerusalem-rhodes"),
        (T("קהל שלום", "Kahal Shalom", "Kahal Shalom"), "heritage/"),
        (T("עץ חיים", "Etz Hayyim", "Etz Hayyim"), "heritage/"),
        (T("מונסטיריוטס", "Monastiriotes", "Monastiriotes"), "heritage/"),
        (T("פסח 2027", "Pesach 2027", "Pessah 2027"), "blog/pesach-2027-greece/"),
        (T("רשימת המוצרים", "products list", "liste de produits"), "products/"),
        (T("מהדרין", "mehadrin", "mehadrin"), "kashrut/"),
        (T("חלב ישראל", "chalav Yisrael", "'halav Israël"), "kashrut/"),
        (T("קטניות", "kitniyot", "kitniyot"), "kashrut/"),
        (T("זמני השבת", "Shabbat times", "horaires de Chabbat"), "shabbat/"),
    ]]
    return sorted(terms, key=lambda x: -len(x[0]))
_SKIP = {"a", "h1", "h2", "h3", "h4", "summary", "button", "figcaption", "nav", "script", "style", "title", "label", "th", "select", "option", "time", "em", "small"}
_VOID = {"img", "br", "hr", "input", "meta", "link", "source", "wbr", "path", "circle", "use", "rect"}
def autolink(content, self_path):
    m1 = content.find('<main id="main">'); m2 = content.find("</main>")
    if m1 < 0 or m2 < 0: return content
    main = content[m1:m2]
    done = {self_path}
    pats = []
    for term, path in link_terms():
        if path.split("#")[0] in done or path in done: continue
        if L == "he":
            rx = re.compile(r"(?<![א-ת])((?:[בהולמשכ]{1,2})?)(" + re.escape(term) + r")(?![א-ת])")
        else:
            rx = re.compile(r"(?<![\w'])()(" + re.escape(term) + r")(?![\w])")
        pats.append((rx, path))
    if not pats: return content
    out, stack = [], []
    for tok in re.split(r"(<[^>]+>)", main):
        if tok.startswith("<"):
            mm = re.match(r"<(/?)([a-zA-Z0-9]+)", tok)
            if mm:
                name = mm.group(2).lower()
                if mm.group(1):
                    if name in stack:
                        while stack and stack.pop() != name: pass
                elif name not in _VOID and not tok.endswith("/>"):
                    stack.append(name)
            out.append(tok); continue
        if not tok.strip() or any(x in _SKIP for x in stack) or "aside" in stack and False:
            out.append(tok); continue
        for rx, path in pats:
            if path in done: continue
            mm = rx.search(tok)
            if mm:
                tok = tok[:mm.start(2)] + '<a class="il" href="%s">%s</a>' % (href(path), mm.group(2)) + tok[mm.end(2):]
                done.add(path)
                break
        out.append(tok)
    return content[:m1] + "".join(out) + content[m2:]

S22_AID = "kosherguides"
def stay22(content, lang):
    """קישורי Booking עוברים דרך Stay22 (קישורי שותפים), בשפת העמוד."""
    def rep(m):
        u = html.unescape(m.group(1))
        return 'href="%s"' % html.escape("https://www.stay22.com/allez/booking?aid=%s&campaign=greekosher&lang=%s&link=%s" % (S22_AID, lang, quote_plus(u)), quote=True)
    return re.sub(r'href="(https://www\.booking\.com/[^"]*)"', rep, content)

def page_mark(p):
    """סימון עמוד לקישורי שותפים: d/athens -> d_athens, מקף הופך לשני קווים תחתונים"""
    return re.sub(r"[^A-Za-z0-9_]", "", p.strip("/").replace("-", "__").replace("/", "_"))[:60] or "home"
def mark_page(content, pid):
    """כל קישור שותפים נושא את העמוד שממנו לחצו, כדי לדעת איזה עמוד מכניס (בלי שום מידע על הגולש)."""
    content = re.sub(r"(marker=815182)(?=&)", r"\1.gk_" + pid, content)
    return re.sub(r"(campaign=greekosher(?:-[a-z]+)*|[&;]cmp=greekosher(?:-[a-z]+)*)(?=[&\"'])", r"\1-p_" + pid, content)

def write(path, content):
    SEEN.clear()
    if not path.endswith('.html'): content = autolink(content, path)
    content = localize_links(content, L)
    content = stay22(content, L)
    if not path.endswith('.html'): content = mark_page(content, page_mark(("" if L == "he" else L + "/") + path))
    fp = os.path.join(OUT, "" if L == "he" else L, path, "index.html") if not path.endswith(".html") else os.path.join(OUT, path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)
    if not path.endswith(".html"): PAGES.append((L, path))

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": abs_url(p)} for i, (n, p) in enumerate(items)]}
def crumb_html(items):
    return '<nav class="crumbs wrap" aria-label="breadcrumbs">' + " / ".join('<a href="%s">%s</a>' % (href(p), e(n)) for n, p in items[:-1]) + ' / <span aria-current="page">%s</span></nav>' % e(items[-1][0])
def faq_ld(qs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
def faq_html(qs):
    return "".join('<details class="faq"><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in qs)

# ---------------------------------------------------------------- רכיבים
def status_badge(s): return '<span class="st %s">%s</span>' % (s, te(STATUS[s]))
def place_card(p, show_dest=False):
    rows = []
    if p.get("who"): rows.append('<p class="who">%s</p>' % te(p["who"]))
    if p.get("level"): rows.append('<p class="lvl">%s</p>' % te(p["level"]))
    if p.get("sup"): rows.append('<p class="sup"><b>%s%s</b> %s</p>' % (te(UI["sup"]), CL().rstrip(), te(p["sup"])))
    if p.get("hours"): rows.append('<p class="hrs"><b>%s%s</b>%s</p>' % (te(UI["hours"]), CL().rstrip(), " " + te(p["hours"])))
    if p.get("info"): rows.append('<p>%s</p>' % te(p["info"]))
    if p.get("addr"): rows.append('<p class="addr" dir="ltr">%s</p>' % e(p["addr"]))
    acts = []
    if p.get("wa"): acts.append('<a class="act wa" href="%s" %s>%s</a>' % (e(wa(p["wa"])), EXT, te(UI["wa"])))
    if p.get("phone"): acts.append('<a class="act" href="%s"><bdi dir="ltr">%s</bdi></a>' % (tel(p["phone"]), e(p["phone"])))
    if p.get("email"): acts.append('<a class="act" href="mailto:%s">%s</a>' % (e(p["email"]), te(UI["email"])))
    if p.get("web"): acts.append('<a class="act" href="%s" %s>%s</a>' % (e(p["web"]), EXT, te(UI["site"])))
    if p.get("addr"): acts.append('<a class="act" href="%s" %s>%s</a>' % (e(gmaps(p["addr"])), EXT, te(UI["map"])))
    kind = ('<span class="kind">%s</span>' % te(p["kind"])) if p.get("kind") else ""
    dest = ""
    if show_dest:
        d = next(x for x in DESTS if x["slug"] == p["dest"]); dest = '<span class="kind">%s</span>' % te(d["name"])
    return (f'<article class="place" id="{p["id"]}"><div class="phead"><div><div class="pmeta">{dest}{kind}</div><h3>{('<a href="%s">%s</a>' % (href("chabad/%s/" % p["dest"]), te(p["name"]))) if p["id"] == "chabad-" + p["dest"] else te(p["name"])}</h3></div>{status_badge(p["status"])}</div>'
            + "".join(rows) + ('<div class="acts">%s</div>' % "".join(acts) if acts else "")
            + f'<p class="basis"><b>{te(T("על מה זה מבוסס", "Based on", "Sur quoi cela repose"))}{CL().rstrip()}</b> {te(BASIS[p["basis"]])}' + (f'. {te(p["bnote"])}' if p.get("bnote") else "") + '</p>'
            + f'<p class="src"><a href="{e(p["src"])}" {EXT}>{te(UI["source"])}</a>' + (f' · <a href="{e(p["src2"][1])}" {EXT}>{te(p["src2"][0])}</a>' if p.get("src2") else "") + f' · {te(UI["checked"])} {fmt_date(p["checked"])}</p></article>')

def place_ld(p, d):
    typ = {"chabad": "PlaceOfWorship", "food": "Restaurant", "shop": "GroceryStore", "hotel": "Hotel"}[p["cat"]]
    o = {"@context": "https://schema.org", "@type": typ, "name": t(p["name"]), "url": abs_url("d/%s/" % d["slug"]) + "#" + p["id"]}
    if p.get("addr"): o["address"] = {"@type": "PostalAddress", "streetAddress": p["addr"], "addressCountry": "GR"}
    if p.get("phone") or p.get("wa"): o["telephone"] = p.get("phone") or p.get("wa")
    if p.get("lat"): o["geo"] = {"@type": "GeoCoordinates", "latitude": p["lat"], "longitude": p["lon"]}
    if p.get("web"): o["sameAs"] = p["web"]
    if p["cat"] == "food": o["servesCuisine"] = "Kosher"
    return o

def chips(d):
    return '<ul class="chips">' + "".join('<li%s>%s</li>' % (' class="warn"' if w else "", te(CHIP[c])) for c, w in d["chips"]) + "</ul>"
def card_photo(d):
    p = hero_photo(d["slug"])
    if not p: return dest_photo(d)
    return '<div class="cphoto">%s<span class="cbadge">%s</span></div>' % (pimg(p, "(max-width:650px) 92vw, 300px", ws=(500, 960), src_w=500), te(d["area"]))
def dcard(d):
    return (f'<a class="card pc" href="{href("d/%s/" % d["slug"])}" data-type="{d["type"]}" data-names="{e(" ".join([d["name"]["he"], d["name"]["en"], d["name"]["fr"]] + d.get("alt", [])).lower())}">'
            + card_photo(d) + f'<div class="cardinfo"><small>{te(d["area"])}</small><h3>{te(d["name"])}</h3><p>{te(d["card"])}</p>{chips(d)}</div></a>')

def kit(d):
    """שורת "להזמין כבר" ליעד: טיסה, לינה ליד חב״ד, eSIM, הסעה, אטרקציות."""
    chabad = next((p for p in PLACES if p["dest"] == d["slug"] and p["cat"] == "chabad" and p.get("lat")), None)
    items = [
        ("o-flight", T("טיסות מתל אביב", "Flights from Tel Aviv", "Vols depuis Tel-Aviv"),
         T("משווים מחירים בין כל החברות, כולל לואו-קוסט.", "Compare all airlines, low-cost included.", "Comparez toutes les compagnies, low-cost comprises."), flights(d["airport"]), "Aviasales", True),
    ]
    if chabad:
        items.append(("o-hotel", T("לינה ליד בית חב״ד", "Stay near the Chabad House", "Dormir près du Beth Habad"),
                      T("מפת מלונות עם מחירים סביב בית חב״ד. בודקים מסלול הליכה לפני שמזמינים.", "A map of hotels with prices around the Chabad House. Check the walking route before you book.", "Une carte des hôtels avec prix autour du Beth Habad. Vérifiez l'itinéraire à pied avant de réserver."),
                      map_near(chabad["lat"], chabad["lon"]), "Stay22", BK_AFF))
    CAR_TXT = {
        "athens": T("לטיולי יום לסוניון, לדלפי ולפלופונס. בתוך העיר עדיף מטרו.", "For day trips to Sounion, Delphi and the Peloponnese. In the city itself, the metro is easier.", "Pour les excursions au cap Sounion, à Delphes et dans le Péloponnèse. En ville, le métro est plus simple."),
        "thessaloniki": T("לחופי חלקידיקי ולמטאורה. בתוך העיר אין צורך ברכב.", "For the Halkidiki beaches and Meteora. You won't need a car in the city.", "Pour les plages de Chalcidique et les Météores. En ville, inutile d'avoir une voiture."),
        "mykonos": T("האי קטן, אבל רכב קטן חוסך מוניות יקרות ומגיע לחופים הרחוקים.", "The island is small, but a small car saves pricey taxis and reaches the far beaches.", "L'île est petite, mais une petite voiture évite des taxis chers et mène aux plages éloignées."),
        "santorini": T("רכב קטן מגיע לאיה, לחופים ולכפרים בלי לחכות לאוטובוס.", "A small car reaches Oia, the beaches and the villages without waiting for the bus.", "Une petite voiture rejoint Oia, les plages et les villages sans attendre le bus."),
    }
    items.append(("o-distance", T("השכרת רכב", "Car rental", "Location de voiture"),
                  CAR_TXT.get(d["slug"]) or T("באי הזה רכב חוסך המון זמן. משווים חברות מקומיות.", "On this island a car saves a lot of time. Compare local companies.", "Sur cette île, une voiture fait gagner beaucoup de temps. Comparez les loueurs locaux."), car_rental(d["slug"]), "Localrent", True))
    items += [
        ("o-sim", T("eSIM ליוון", "eSIM for Greece", "eSIM pour la Grèce"),
         T("גלישה מהרגע שנוחתים, בלי להחליף כרטיס.", "Data from the moment you land, no SIM swap.", "Internet dès l'atterrissage, sans changer de carte."), yesim(), "Yesim", True),
        ("ferry", T("הסעה מהשדה", "Airport transfer", "Transfert aéroport"),
         T("נהג מחכה עם שלט, מחיר קבוע מראש.", "A driver waits with a sign, fixed price.", "Un chauffeur vous attend, prix fixé à l'avance."), kiwitaxi(), "Kiwitaxi", True),
        ("o-attraction", T("אטרקציות וסיורים", "Tours & tickets", "Visites et billets"),
         T("כרטיסים מראש בלי תור, עם ביטול חינם ברוב הסיורים.", "Skip-the-line tickets, most with free cancellation.", "Billets coupe-file, la plupart avec annulation gratuite."), gyg_search(d["name"]["en"] + " Greece", "greekosher-kit"), "GetYourGuide", True),
    ]
    return '<div class="kit">' + "".join(
        f'<a class="kitcard" href="{e(u)}" {SP if af else EXT}>{icon(ic)}<span><strong>{te(a)}</strong><small>{te(b)}</small><em>{e(brand)}' + (f' · <span class="aff">{te(T("שותפים", "affiliate", "affilié"))}</span>' if af else "") + '</em></span></a>'
        for ic, a, b, u, brand, af in items) + "</div>"

# ---------------------------------------------------------------- עמודים
def home():
    cards = "".join(dcard(d) for d in DESTS)
    quick = [("chabad", T("בתי חב״ד", "Chabad Houses", "Beth Habad"), "chabad/"), ("o-restaurant", T("מסעדות", "Restaurants", "Restaurants"), "#destinations"),
             ("o-market", T("מוצרים בסופר", "Supermarkets", "Supermarchés"), "products/"), ("o-shabbat", T("שבת וחגים", "Shabbat & holidays", "Chabbat et fêtes"), "shabbat/"),
             ("seasonal", T("פסח 2027", "Pesach 2027", "Pessah 2027"), "shabbat/#pesach")]
    qhtml = "".join('<a href="%s">%s<span>%s</span></a>' % (h if h.startswith("#") else href(h), icon(ic), te(x)) for ic, x, h in quick)
    find = [("chabad", T("חב״ד ובתי כנסת", "Chabad & synagogues", "Beth Habad et synagogues"), T("כתובת, הרשמה לשבת ותפילות", "Address, Shabbat sign-up, prayers", "Adresse, inscription, offices")),
            ("o-restaurant", T("מסעדות ומשלוחים", "Restaurants & delivery", "Restaurants et livraisons"), T("רמת כשרות וגוף משגיח", "Kashrut level and supervisor", "Niveau et surveillance")),
            ("list", T("מוצרים בסופר", "Supermarket products", "Produits au supermarché"), T("לפי רשימת חב״ד יוון", "Per the Chabad of Greece list", "Selon la liste de Chabad Grèce")),
            ("o-distance", T("לינה ליד חב״ד", "Stay near Chabad", "Dormir près du Habad"), T("מלונות מהקרוב לרחוק", "Hotels, nearest first", "Hôtels du plus proche")),
            ("shabbat-key", T("שבת במלון", "Shabbat at the hotel", "Chabbat à l'hôtel"), T("מפתח, מדרגות, מקרר", "Key, stairs, fridge", "Clé, escaliers, frigo")),
            ("delivery", T("משלוחים לאיים", "Island deliveries", "Livraisons aux îles"), T("כשאין שירות מקומי", "Where there's no local service", "Sans service local")),
            ("o-flight", T("טיסות והגעה", "Flights & getting there", "Vols et accès"), T("שדות, מעבורות והעברות", "Airports, ferries, transfers", "Aéroports, ferries, transferts")),
            ("o-sim", T("גלישה ו-eSIM", "Data & eSIM", "Internet et eSIM"), T("מהרגע שנוחתים", "From the moment you land", "Dès l'atterrissage"))]
    fhtml = "".join('<li>%s<span><strong>%s</strong><small>%s</small></span></li>' % (icon(ic), te(a), te(b)) for ic, a, b in find)
    n_ok = sum(1 for p in PLACES if p["status"] == "ok")
    HP = PHOTOS["santorini"][0]
    n_food = sum(1 for p in PLACES if p["cat"] == "food"); n_chabad = sum(1 for p in PLACES if p["cat"] == "chabad")
    n_hotels = sum(len(v) for v in HOTELS.values()); n_tours = sum(len(v["list"]) for v in TRIP.values())
    qs = [(t(T("איפה יש אוכל כשר ביוון?", "Where can I find kosher food in Greece?", "Où trouver de la nourriture casher en Grèce ?")),
           t(T("השירות הכשר הקבוע ביוון מרוכז באתונה, בסלוניקי, ברודוס ובכרתים (חרסוניסוס), שבכל אחת מהן יש בית חב״ד ומסעדה כשרה. במיקונוס יש בית חב״ד עונתי. לרוב האיים האחרים מזמינים משלוח מאתונה.",
                 "Regular kosher service in Greece is concentrated in Athens, Thessaloniki, Rhodes and Crete (Hersonissos), each with a Chabad House and a kosher restaurant. Mykonos has a seasonal Chabad House. Most other islands rely on deliveries from Athens.",
                 "Le casher permanent en Grèce se trouve à Athènes, Thessalonique, Rhodes et en Crète (Hersonissos), chacune avec un Beth Habad et un restaurant casher. Mykonos a un Beth Habad saisonnier. Les autres îles se font livrer depuis Athènes."))),
          (t(T("יש בית חב״ד בסנטוריני?", "Is there a Chabad House on Santorini?", "Y a-t-il un Beth Habad à Santorin ?")),
           t(T("לא אותר בית חב״ד קבוע בסנטוריני. אפשר להזמין ארוחות מראש ממיקונוס או משלוח מאתונה.", "No permanent Chabad House was found on Santorini. Meals can be ordered in advance from Mykonos or delivered from Athens.", "Aucun Beth Habad permanent n'a été trouvé à Santorin. On peut commander des repas depuis Mykonos ou se faire livrer depuis Athènes."))),
          (t(T("איך יודעים שהמידע באתר עדכני?", "How do I know the information is current?", "Comment savoir si l'information est à jour ?")),
           t(T("ליד כל מקום מופיעים קישור למקור הרשמי ותאריך הבדיקה האחרון. מקום שיש ספק לגבי ההשגחה שלו לא מופיע באתר.", "Every place shows a link to its official source and the date it was last checked. A place whose supervision is in doubt is not listed.", "Chaque lieu affiche un lien vers sa source officielle et la date de dernière vérification. Un lieu dont la surveillance est douteuse n'est pas publié.")))]
    body = f"""
<section class="wrap phero" aria-labelledby="h1">
{pimg(HP, "(max-width:1240px) 100vw, 1240px", "pbg", eager=True)}
<div class="pinner">
<span class="pkick">{te(T('המדריך למטייל ששומר כשרות', 'The guide for kosher-keeping travellers', 'Le guide du voyageur qui mange casher'))}</span>
<h1 id="h1">{te(T('אוכל כשר ביוון 2027,', 'Kosher Greece 2027,', 'La Grèce casher 2027,'))} <span>{te(T('הכול במקום אחד.', 'without hunting for food.', 'sans chercher où manger.'))}</span></h1>
<p>{te(T('כל מה שכשר ביוון במקום אחד: בתי חב״ד, מסעדות כשרות, מלונות במרחק הליכה, שבת וסיורים - לכל יעד.', 'Everything kosher in Greece in one place: Chabad Houses, kosher restaurants, hotels within walking distance, Shabbat and tours - for every destination.', 'Tout le casher en Grèce au même endroit : Beth Habad, restaurants casher, hôtels à distance de marche, Chabbat et visites - pour chaque destination.'))}</p>
<form class="search" id="searchForm" role="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="10" cy="10" r="6"/><path d="m15 15 5 5"/></svg><input id="q" type="search" aria-label="{te(UI['search_label'])}" placeholder="{te(UI['search_ph'])}" autocomplete="off"><button class="solid" type="submit">{te(UI['search'])}</button></form>
<div class="pchips">{"".join('<a href="%s">%s</a>' % (href("d/%s/" % x["slug"]), te(x["name"])) for x in DESTS[:5])}</div>
<p class="dguide hguide"><a href="{href('blog/kosher-restaurants-greece/')}">{te(T('מסעדות כשרות ביוון: הרשימה לפי עיר ואי', 'Kosher food in Greece: every kosher restaurant by city', 'Manger casher en Grèce : tous les restaurants casher par ville'))}</a></p>
</div>
<small class="pcred">{te(T('צילום', 'Photo', 'Photo'))}{CL()}{photo_credit(HP)}</small>
</section>
<div class="wrap stats">
<div><b>{n_food}</b><span>{te(T('מסעדות ומשלוחים כשרים', 'kosher restaurants & deliveries', 'restaurants et livraisons casher'))}</span></div>
<div><b>{n_chabad}</b><span>{te(T('בתי חב״ד ובתי כנסת', 'Chabad Houses & synagogues', 'Beth Habad et synagogues'))}</span></div>
<div><b>{n_hotels}</b><span>{te(T('מלונות ליד חב״ד', 'hotels near Chabad', 'hôtels près du Habad'))}</span></div>
<div><b>{n_tours}</b><span>{te(T('אטרקציות וסיורים מומלצים', 'recommended attractions & tours', 'activités et visites conseillées'))}</span></div>
</div>
<nav class="wrap quick" aria-label="{te(T('גישה מהירה', 'Quick access', 'Accès rapide'))}">{qhtml}</nav>
<section class="wrap dest" id="destinations" aria-labelledby="dh">
<div class="sectionHead"><div><h2 id="dh">{te(T('לאן נוסעים?', 'Where are you going?', 'Où allez-vous ?'))}</h2><p>{te(T('יעד עם שירות כשר קבוע, יעד עונתי, או איים שבהם מתארגנים מראש.', 'Destinations with regular kosher service, seasonal ones, and islands where you plan ahead.', 'Destinations avec service casher régulier, saisonnières, ou îles à organiser à l’avance.'))}</p></div>
<div class="filters" role="group" aria-label="filter"><button type="button" data-filter="all" aria-pressed="true">{te(T('הכול', 'All', 'Toutes'))}</button><button type="button" data-filter="island" aria-pressed="false">{te(T('איים', 'Islands', 'Îles'))}</button><button type="button" data-filter="mainland" aria-pressed="false">{te(T('יבשת', 'Mainland', 'Continent'))}</button></div></div>
<div class="cards" id="cards">{cards}</div>
<p class="empty" id="noResults" hidden>{te(T('לא מצאנו יעד בשם הזה. נסו אתונה, סלוניקי, רודוס, כרתים או מיקונוס.', 'No destination by that name. Try Athens, Thessaloniki, Rhodes, Crete or Mykonos.', 'Aucune destination à ce nom. Essayez Athènes, Thessalonique, Rhodes, Crète ou Mykonos.'))}</p>
</section>
{map_section()}
<section class="wrap verify" aria-labelledby="vh">
<div><div class="eyebrow">{te(UI['howcheck'])}</div><h2 id="vh">{te(T('כל מקום עם מקור', 'Every place has a source', 'Chaque lieu a sa source'))}</h2><p>{te(T('אנחנו מפרסמים רק מה שמופיע אצל הגוף המשגיח, בית חב״ד או העסק עצמו. ליד כל מקום יש קישור למקור ותאריך בדיקה, כדי שתוכלו לוודא בעצמכם לפני הנסיעה.', 'We only publish what appears with the supervising body, the Chabad House or the business itself. Every place links to its source and shows the check date, so you can confirm before you travel.', "Nous ne publions que ce qui figure chez l'organisme de surveillance, le Beth Habad ou l'établissement. Chaque lieu renvoie à sa source avec la date de vérification, pour que vous puissiez confirmer avant de partir."))}</p><a class="more" href="{href('how-we-check/')}">{te(T('איך אנחנו בודקים', 'How we verify', 'Notre méthode'))}</a></div>
<ul class="legend">{legend()}</ul>
</section>
<section class="wrap find" aria-labelledby="fh"><div class="eyebrow">{te(T('בכל עמוד יעד', 'On every destination page', 'Sur chaque page destination'))}</div><h2 id="fh">{te(T('מה תמצאו במדריך', "What's in the guide", 'Ce que vous trouverez'))}</h2><ul class="findGrid">{fhtml}</ul></section>
{shabbat_band()}
<section class="wrap homeblog" aria-labelledby="bh"><div class="sectionHead"><div><div class="eyebrow">{te(T('מהבלוג', 'From the blog', 'Du blog'))}</div><h2 id="bh">{te(T('מסלולים והשראה', 'Itineraries and inspiration', 'Itinéraires et inspiration'))}</h2></div><a class="more" href="{href('blog/')}">{te(T('לכל הכתבות', 'All articles', 'Tous les articles'))}</a></div><div class="posts">{"".join(post_card(p) for p in POSTS[:3])}</div></section>
<section class="wrap faqs" aria-labelledby="qh"><h2 id="qh">{te(T('שאלות נפוצות', 'FAQ', 'Questions fréquentes'))}</h2>{faq_html(qs)}</section>
"""
    org = {"@context": "https://schema.org", "@type": "WebSite", "name": "GreeKosher", "url": abs_url(""), "inLanguage": L, "description": t(CFG["tagline"]),
           "publisher": {"@type": "Organization", "name": "GreeKosher", "url": URL + "/", "logo": URL + "/assets/img/greekosher-logo.png", "email": CFG["contact_email"]}}
    write("", page("", t(T("אוכל כשר ביוון 2027: מסעדות כשרות, בתי חב״ד ומלונות", "Kosher Greece 2027: kosher restaurants, Chabad Houses and hotels", "Manger casher en Grèce 2027 : restaurants casher, Beth Habad et hôtels")), t(T("המדריך למטייל הכשר ביוון: בתי חב״ד, מסעדות כשרות, מכולות, שבת ופסח 2027 באתונה, סלוניקי, רודוס, כרתים, מיקונוס והאיים - עם מקור ותאריך בדיקה לכל מקום.",
                                "The kosher traveller's guide to Greece: Chabad Houses, kosher restaurants, groceries, Shabbat and Pesach 2027 in Athens, Thessaloniki, Rhodes, Crete, Mykonos and the islands - with a source and check date for every place.",
                                "Le guide du voyageur casher en Grèce : Beth Habad, restaurants casher, épiceries, Chabbat et Pessah 2027 à Athènes, Thessalonique, Rhodes, en Crète, à Mykonos et dans les îles - avec source et date de vérification.")),
                   body, [org, faq_ld(qs)]))

def map_section():
    pins = ""
    for d in DESTS:
        if d["slug"] == "islands": continue
        x, y = map_xy(d["lat"], d["lon"])
        warn = "" if d["slug"] in ("athens", "thessaloniki", "rhodes", "crete") else " warn"
        pins += f'<a class="pin{warn}" href="{href("d/%s/" % d["slug"])}" style="left:{x:.2f}%;top:{y:.2f}%"><span class="dot" aria-hidden="true"></span><span class="lbl">{te(d["name"])}</span></a>'
    return (f'<section class="wrap mapsec" aria-labelledby="mh"><div class="mapcopy"><div class="eyebrow">{te(T("יוון על המפה", "Greece at a glance", "La Grèce en un coup d’œil"))}</div><h2 id="mh">{te(T("איפה יש כשר ביוון", "Where to find kosher in Greece", "Où manger casher en Grèce"))}</h2>'
            f'<p>{te(T("נקודה כחולה: שירות כשר קבוע. נקודה כתומה: עונתי או בהזמנה מראש. לחצו על יעד לפרטים.", "Blue dot: regular kosher service. Orange dot: seasonal or by advance order. Tap a destination for details.", "Point bleu : service casher régulier. Point orange : saisonnier ou sur commande. Touchez une destination."))}</p>'
            f'<ul class="mlegend"><li><span class="dot"></span>{te(T("שירות קבוע", "Regular service", "Service régulier"))}</li><li><span class="dot warn"></span>{te(T("עונתי או בהזמנה", "Seasonal or to order", "Saisonnier ou sur commande"))}</li></ul></div>'
            f'<div class="map" role="group" aria-label="{te(T("מפת היעדים", "Destinations map", "Carte des destinations"))}"><img src="{BASE}/assets/img/greece-kosher-destinations-map.svg" alt="{ta(T("מפת יוון עם היעדים הכשרים ובתי חב״ד", "Map of Greece with kosher destinations and Chabad Houses", "Carte de la Grèce avec les destinations casher et les Beth Habad"))}" width="1000" height="{MAP["H"]}" loading="lazy">{pins}</div></section>')

def legend():
    txt = {"ok": T("פורסם במקור רשמי - אתר חב״ד, הגוף המשגיח או העסק - ונבדק בתאריך המצוין.", "Published by an official source - Chabad, the supervising body or the business - and checked on the date shown.", "Publié par une source officielle - Beth Habad, organisme de surveillance ou établissement - et vérifié à la date indiquée."),
           "warn": T("פעיל רק בחלק מהשנה. בודקים מול המקום לפני שמתכננים סביבו.", "Open only part of the year. Check with them before planning around it.", "Ouvert une partie de l'année seulement. Vérifiez avant de vous organiser."),
           "chk": T("אין אישור עדכני של הגוף המשגיח: המקום מופיע רק במקורות משניים, או שהתעודה שנמצאה ישנה.", "No current confirmation from the supervising body: found only in secondary sources, or the certificate found is outdated.", "Pas de confirmation actuelle de l'organisme de surveillance : trouvé seulement dans des sources secondaires, ou certificat trouvé périmé.")}
    return "".join('<li>%s<p>%s</p></li>' % (status_badge(s), te(txt[s])) for s in ["ok", "warn"])

def shabbat_band():
    items = [(T("מה המרחק ברגל לסעודת שבת?", "How far is the Shabbat meal on foot?", "À quelle distance à pied est le repas de Chabbat ?"),
              T("בקשו את כתובת הסעודה לפני שמזמינים חדר. בדקו את מסלול ההליכה בשני הכיוונים, כולל מדרגות ועליות בדרך חזרה.", "Ask for the meal's address before booking a room. Check the walking route both ways, including stairs and climbs on the way back.", "Demandez l'adresse du repas avant de réserver. Vérifiez le trajet à pied dans les deux sens, escaliers et montées compris.")),
             (T("איך נכנסים לחדר?", "How do you get into the room?", "Comment entrer dans la chambre ?"),
              T("שאלו את המלון אם יש מפתח מכני, מה נדרש לפתיחת דלת הכניסה ואם חדר המדרגות פתוח בקומה שלכם.", "Ask the hotel for a mechanical key, what opens the front door, and whether the stairwell is open on your floor.", "Demandez à l'hôtel une clé mécanique, comment s'ouvre la porte d'entrée et si l'escalier est accessible à votre étage.")),
             (T("מתי אוספים את האוכל?", "When do you collect the food?", "Quand récupérer les repas ?"),
              T("תאמו את שעת האיסוף עם הספק ובדקו שהיא מתאימה לשעת ההגעה לנמל או לשדה. אם החדר עוד לא מוכן, בררו איפה אפשר לשמור את האוכל בקירור.", "Agree a pickup time with the supplier that works with your ferry or flight arrival. If the room isn't ready yet, find out where the food can be refrigerated.", "Fixez l'heure de retrait avec le fournisseur selon votre arrivée au port ou à l'aéroport. Si la chambre n'est pas prête, demandez où garder les repas au frais."))]
    det = "".join('<details%s><summary>%s</summary><p>%s</p></details>' % (" open" if i == 0 else "", te(q), te(a)) for i, (q, a) in enumerate(items))
    return f"""<section class="wrap guideBand" aria-labelledby="gh"><div><div class="eyebrow">{te(T('לקראת הנסיעה', 'Before you go', 'Avant de partir'))}</div><h2 id="gh">{te(T('מקום לשבת', 'A place for Shabbat', 'Un lieu pour Chabbat'))}</h2><p>{te(T('אחרי שבוחרים יעד, שלוש בדיקות קטנות יעזרו להחליט איפה לישון.', 'Once you pick a destination, three small checks help you decide where to stay.', 'Une fois la destination choisie, trois vérifications aident à choisir où dormir.'))}</p><a class="more light" href="{href('shabbat/')}">{te(T('שבת וחגים ביוון', 'Shabbat & holidays in Greece', 'Chabbat et fêtes en Grèce'))}</a></div><div>{det}</div></section>"""

LIC_URL = {"CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/", "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
           "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/", "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
           "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/", "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/",
           "CC BY-SA 3.0 de": "https://creativecommons.org/licenses/by-sa/3.0/de/", "CC BY-SA 3.0 gr": "https://creativecommons.org/licenses/by-sa/3.0/gr/"}
def lic_link(lic):
    u = LIC_URL.get(lic)
    if lic == "Public domain": return te(T("נחלת הכלל", "Public domain", "Domaine public"))
    return ('<a href="%s" %s>%s</a>' % (u, EXT, e(lic))) if u else e(lic)
def booking_hotel(slug):
    lang = {"he": "he", "en": "en-gb", "fr": "fr"}[L]
    return "https://www.booking.com/hotel/gr/%s.%s.html" % (slug, lang) + ("?aid=" + CFG["booking_aid"] if CFG["booking_aid"] else "")
def gallery(slug):
    ph = PHOTOS.get(slug) or []
    if not ph: return ""
    figs = "".join('<figure>%s<figcaption>%s · <a href="%s" %s>%s</a> · %s%s</figcaption></figure>'
                   % (pimg(p, "(max-width:650px) 92vw, 300px", ws=(500, 960), src_w=500), te(p["alt"]), e(p["src"]), EXT, e(p["by"] if p["by"] != "Public domain" else t(T("מחבר לא ידוע", "Unknown author", "Auteur inconnu"))), lic_link(p["lic"]), resized(p)) for p in ph)
    return '<div class="gallery">%s</div>' % figs
def dist_label(m):
    if m == 0: return t(T("בתוך המלון", "Inside the hotel", "Dans l'hôtel"))
    return t(T("כ-%d מ׳ מבית חב״ד", "~%d m from Chabad", "~%d m du Beth Habad")) % m
def ruler_levels(ps, gap=4.2):
    """לכל נקודה על הסרגל: גובה (0-2) כך שמספרים קרובים לא יעלו זה על זה."""
    out, placed = [], []
    for x in ps:
        for lv in range(3):
            if all(abs(x - px) >= gap for px, pl in placed if pl == lv): break
        out.append(lv); placed.append((x, lv))
    return out

HC_REC = {"near": T("הכי קרוב לבית חב״ד", "Closest to Chabad", "Le plus proche du Beth Habad"),
          "budget": T("הכי קרוב במחיר נוח", "Closest budget option", "Le plus proche à petit prix"), "lux": T("הכי קרוב ביוקרה", "Closest luxury option", "Le plus proche en luxe")}
def _hotels_h(slug):
    n = next(d for d in DESTS if d["slug"] == slug)["name"]
    return T("מלונות ליד בית חב״ד ב%s" % n["he"], "Hotels near the Chabad House in %s" % n["en"], "Hôtels près du Beth Habad à %s" % n["fr"])


HOTELS_UPD = "2026-12-26"
def hotel_cards(slug):
    hs = HOTELS.get(slug) or []
    if not hs: return ""
    ch = chabad_of(slug); dn = next(x for x in DESTS if x["slug"] == slug)["name"]["en"]
    rows = sorted(hs, key=lambda x: x["dist"])
    rec = {rows[0]["name"]: "near"}
    for tier, key in (("budget", "budget"), ("lux", "lux")):
        x = next((h for h in rows if h["tier"] == tier), None)
        if x and x["name"] not in rec: rec[x["name"]] = key
    TN = {"budget": 1, "mid": 2, "lux": 3}
    uid = "h-" + slug
    rl = ""
    far = max(h["dist"] for h in rows)
    if len(rows) >= 2 and far < 120:
        rl = '<div class="wrnote icm icm-walk">%s</div>' % te(T("כל המלונות ברשימה במרחק של עד 2 דקות הליכה מבית חב״ד.", "Every hotel on this list is within a 2-minute walk of Chabad.", "Tous les hôtels de cette liste sont à 2 minutes à pied du Beth Habad, ou moins."))
    elif len(rows) >= 2:
        mx = max(250, far * 1.12)
        px = [max(4.5, h["dist"] / mx * 100) for h in rows]; lv = ruler_levels(px)
        dots = "".join('<span class="wr-dot l%d" data-to="%s-%d" style="inset-inline-start:%.1f%%" title="%s"><span>%d</span></span>' % (lv[k], uid, k + 1, px[k], e(h["name"]), k + 1) for k, h in enumerate(rows))
        ticks = "".join('<div class="wr-tick" style="inset-inline-start:%.1f%%">%s</div>' % (m / mx * 100, e(t(T("%d מ׳ · %d דק׳", "%d m · %d min", "%d m · %d min")) % (m, max(1, round(m / 75))))) for m in ((100, 200, 300, 400, 600, 800) if mx < 1000 else (500, 1000, 1500)) if m < mx * .95)
        rl = ('<div class="wruler"><div class="wr-head icm icm-walk"><div class="wr-t">%s</div><div class="wr-s">%s</div></div><div class="wr-track" aria-hidden="true"><span class="wr-ch" aria-hidden="true">✡</span><span class="wr-line"></span>%s%s</div></div>'
              % (te(T("סרגל הליכה מבית חב״ד", "Walking scale from Chabad", "Échelle de marche depuis le Beth Habad")), te(T("כל מספר הוא מלון ברשימה שלמטה.", "Each number is a hotel on the list below.", "Chaque numéro correspond à un hôtel de la liste ci-dessous.")), ticks, dots))
    tiers = {h["tier"] for h in rows}
    chips = [("all", T("הכל", "All", "Tous"))] + [(k, l) for k, l in (("budget", T("תקציבי", "Budget", "Économique")), ("mid", T("ביניים", "Mid-range", "Intermédiaire")), ("lux", T("יוקרה", "Luxury", "Luxe"))) if k in tiers]
    filt = '<div class="hfilt" role="group" aria-label="%s">' % te(T("סינון מלונות", "Filter hotels", "Filtrer les hôtels")) + "".join(
        '<button type="button" data-hf="%s" aria-pressed="%s"%s>%s</button>' % (k, "true" if k == "all" else "false", ' class="on"' if k == "all" else "", te(l)) for k, l in chips) + "</div>"
    lis = ""
    for k, h in enumerate(rows):
        n = TN[h["tier"]]; hid = "%s-%d" % (uid, k + 1)
        mins = h["mins"]
        w1 = t(T("בתוך המלון", "Inside", "Dans l'hôtel")) if h["dist"] == 0 else t(T("%d דק׳", "%d min", "%d min")) % mins
        w2 = "" if h["dist"] == 0 else t(T("%d מ׳", "%d m", "%d m")) % h["dist"]
        tier = '<span class="tierx" role="img" aria-label="%s"><b>%s</b>%s</span>' % (te(TIER[h["tier"]]), "€" * n, "€" * (3 - n))
        ntxt = t(h["note"]) if h["note"] else ""
        kosher = h["note"] and "כשר" in h["note"]["he"]
        fe = ('<div class="hc-f"><span class="hc-fi icm icm-kosher">%s</span></div>' % te(T("כשרות בתוך המלון", "Kosher inside the hotel", "Casher dans l'hôtel"))) if kosher else ""
        r = rec.get(h["name"])
        walk = (f'<a class="hc-walk" href="{e(gwalk(h["name"] + ", " + dn + ", Greece", ch["addr"]))}" {EXT}>{te(T("מסלול הליכה לבית חב״ד", "Walking route to Chabad", "Itinéraire à pied vers le Beth Habad"))}</a>') if ch and h["dist"] else ""
        lis += (f'<li class="hc t-{h["tier"]}" id="{hid}">' + (f'<div class="hc-rec icm icm-star">{te(HC_REC[r])}</div>' if r else "") +
                f'<div class="hc-n" aria-hidden="true">{k + 1}</div><div class="hc-d"><div class="hc-w">{e(w1)}</div><div class="hc-mm">{e(w2)}</div></div>'
                f'<div class="hc-m"><div class="hc-t"><h3 id="{hid}-n">{e(h["name"])}</h3>{tier}</div>{fe}' + (f'<p>{e(ntxt)}</p>' if ntxt else "") + walk + '</div>'
                f'<div class="hc-c"><a class="hc-btn" href="{e(booking_hotel(h["slug"]))}" {SP} aria-describedby="{hid}-n">{te(T("מחירים", "Prices", "Prix"))}</a></div></li>')
    concept = f'<div class="hconcept">{rl}<div class="hbar">{filt}</div><ol class="hcl">{lis}</ol><p class="hc-empty" hidden>{te(T("אין מלון ברשימה שעונה על הסינון.", "No hotel on the list matches this filter.", "Aucun hôtel de la liste ne correspond à ce filtre."))}</p><p class="small hc-aff">{te(T("כפתורי המחירים הם קישורי שותפים דרך Stay22 ל-Booking. ההזמנה לא עולה לכם יותר.", "Price buttons are affiliate links to Booking via Stay22. Booking costs you nothing extra.", "Les boutons de prix sont des liens affiliés vers Booking via Stay22. La réservation ne vous coûte rien de plus."))} <a href="{href('disclosure/')}">{te(T("גילוי נאות", "Disclosure", "Transparence"))}</a></p></div>'
    return (f'<section class="psec" id="hotels" aria-labelledby="s-ho"><h2 id="s-ho" class="ich">{icon("o-hotel")}{te(_hotels_h(slug))}</h2>'
            f'<p>{te(T("מלונות במרחק הליכה מבית חב״ד, לפי רמת מחיר. מרחקי ההליכה נמדדו במפה ומעוגלים. בכל מלון יש קישור למסלול עד בית חב״ד, עם זמן הליכה ועליות. בודקים אותו בשני הכיוונים לפני שמזמינים. המרחקים נבדקו ב-", "Hotels within walking distance of the Chabad House, by price level. Walking distances were measured on a map and rounded; each hotel links to the route to Chabad, with walking time and climbs - check it both ways before booking. Distances checked on ", "Hôtels à distance de marche du Beth Habad, par niveau de prix. Les distances à pied ont été mesurées sur une carte et arrondies ; chaque hôtel renvoie à l’itinéraire jusqu’au Beth Habad, avec durée et montées - vérifiez-le dans les deux sens avant de réserver. Distances vérifiées le "))}{fmt_date(HOTELS_UPD)}. {te(T("נתוני מפה:", "Map data:", "Données cartographiques :"))} <a href="https://www.openstreetmap.org/copyright" {EXT}>© OpenStreetMap contributors</a>.</p>'
            f'{concept}{hotel_more(ch)}</section>')

def hotel_more(ch):
    """בוחרים תאריכים, ורק אז נטענת רשימת המלונות של Stay22."""
    if not ch: return ""
    opts = "".join('<option%s>%d</option>' % (" selected" if i == 2 else "", i) for i in range(1, 7))
    return (f'<div class="hmore" data-hmore data-plat="{ch["lat"]:.6f}" data-plng="{ch["lon"]:.6f}"><h3>{te(T("מלונות נוספים עד קילומטר מבית חב״ד", "More hotels within 1 km of Chabad", "Plus d'hôtels à moins d'1 km du Beth Habad"))}</h3>'
            f'<p class="hm-sub">{te(T("בוחרים תאריכים ורואים מלונות פנויים, עם תמונות ומחירים לתאריכים שלכם.", "Pick your dates to see available hotels, with photos and prices for your stay.", "Choisissez vos dates pour voir les hôtels disponibles, avec photos et prix pour votre séjour."))}</p>'
            f'<div class="hm-grid"><label>{te(T("הגעה", "Check-in", "Arrivée"))}<input type="date" name="ci"></label><label>{te(T("עזיבה", "Check-out", "Départ"))}<input type="date" name="co"></label><label>{te(T("מבוגרים", "Adults", "Adultes"))}<select name="ad">{opts}</select></label></div>'
            f'<p class="dmsg" aria-live="polite" data-msg="{te(T("בחרו תאריך הגעה ותאריך עזיבה, ואז לחצו שוב.", "Choose a check-in and check-out date, then tap again.", "Choisissez une date d’arrivée et de départ, puis touchez à nouveau."))}"></p>'
            f'<button type="button" class="solid hm-go" data-s22go data-title="{te(T("מלונות פנויים ליד בית חב״ד (Stay22)", "Available hotels near Chabad (Stay22)", "Hôtels disponibles près du Beth Habad (Stay22)"))}" data-again="{te(T("עדכון התוצאות לתאריכים", "Update results for these dates", "Mettre à jour pour ces dates"))}">{te(T("הצגת מלונות פנויים", "Show available hotels", "Voir les hôtels disponibles"))}</button>'
            f'<div class="hm-res" hidden><div class="s22tabs" role="group" aria-label="{te(T("תצוגת המלונות", "Hotel view", "Affichage des hôtels"))}"><button type="button" class="on" aria-pressed="true" data-v="listview">{te(T("תמונות", "Photos", "Photos"))}</button><button type="button" aria-pressed="false" data-v="map">{te(T("מפה", "Map", "Carte"))}</button></div>'
            f'<div class="s22box"></div><p class="s22n">{te(T("קישורי שותפים דרך Stay22 · ההזמנה לא עולה לכם יותר", "Affiliate links via Stay22 · booking costs you nothing extra", "Liens affiliés via Stay22 · la réservation ne vous coûte rien de plus"))}</p></div>'
            f'<a class="hm-alt" href="{e(booking_near(ch["lat"], ch["lon"], 1000))}" {SP}>{te(T("או לחפש ישר ב-Booking", "Or search directly on Booking", "Ou chercher directement sur Booking"))}</a></div>')

def map_xy(lat, lon):
    x = (lon - MAP["LON0"]) * MAP["k"] * MAP["sx"]; y = (MAP["LAT1"] - lat) * MAP["sx"]
    return 100 * x / MAP["W"], 100 * y / MAP["H"]
def trip_facts(slug):
    tr = TRIP.get(slug)
    if not tr: return ""
    items = [("seasonal", T("מתי לבוא", "When to go", "Quand partir"), tr["when"]), ("list", T("כמה ימים", "How long", "Combien de jours"), tr["days"]), ("ferry", T("איך מתניידים", "Getting around", "Se déplacer"), tr["move"])]
    return '<div class="facts">' + "".join('<div class="fact">%s<div><strong>%s</strong><p>%s</p></div></div>' % (icon(ic), te(a), te(b)) for ic, a, b in items) + "</div>"
def gyg_of(slug, i):
    g = (GYG_MAP.get(slug) or [None] * 99)[i]
    if g is None: return None, None
    if isinstance(g, int): return gyg_tour(GYG_LOC[slug], g, "greekosher-attr"), g
    return gyg_search(g, "greekosher-attr"), None
def gyg_q(slug, i, a, d):
    g = (GYG_MAP.get(slug) or [None] * 99)[i]
    return g if isinstance(g, str) else a["name"]["en"] + " " + d["name"]["en"]
BOOK_GYG = T("להזמנה ב-GetYourGuide", "Book on GetYourGuide", "Réserver sur GetYourGuide")
def attractions_html(d):
    tr = TRIP.get(d["slug"])
    if not tr: return ""
    cards = ""
    for i, a in enumerate(tr["list"]):
        tip = '<p class="atip">%s %s</p>' % (icon("o-attraction"), te(a["tip"])) if a.get("tip") else ""
        u, _ = gyg_of(d["slug"], i)
        btn = ('<a class="act book" href="%s" %s>%s <span class="aff">%s</span></a>' % (e(u), SP, te(BOOK_GYG), te(T("שותפים", "affiliate", "affilié")))) if u else ""
        cards += f'<article class="attr"><div class="ahead"><h3>{te(a["name"])}</h3><span class="atime">{te(a["time"])}</span></div><p>{te(a["text"])}</p>{tip}{btn}</article>'
    more = f'<p class="amore"><a class="cta pri" href="{href("d/%s/attractions/" % d["slug"])}">{te(T("כל האטרקציות ב", "All attractions in ", "Toutes les activités à "))}{te(d["name"])}</a></p>'
    return (f'<section class="psec" id="todo" aria-labelledby="s-do"><h2 id="s-do" class="ich">{icon("o-attraction")}{te(T("מה עושים ב", "Things to do in ", "Que faire à "))}{te(d["name"])}</h2><div class="attrs">{cards}</div>'
            f'<h3 class="gyh">{te(T("סיורים מומלצים ב", "Popular tours in ", "Visites populaires à "))}{te(d["name"])}</h3>{gyg_widget(d["name"]["en"] + " Greece", 3)}{more}</section>')

ATTR_HERO = {"athens": 2, "thessaloniki": 1, "rhodes": 1, "crete": 1, "mykonos": 2, "santorini": 2, "corfu": 0, "islands": 0}
FREE_PH = {("thessaloniki", 3): 2, ("rhodes", 1): 2, ("mykonos", 1): 1, ("corfu", 1): 1}
def fig(p, sizes, cls, eager=False):
    return '<figure class="%s">%s<figcaption>%s%s%s</figcaption></figure>' % (cls, pimg(p, sizes, eager=eager), te(T("צילום", "Photo", "Photo")), CL(), photo_credit(p))
def attractions_page(d):
    slug = d["slug"]; tr = TRIP.get(slug)
    if not tr: return
    n = len(tr["list"]); nm = t(d["name"])
    title = t(T("אטרקציות ב%s - %d הדברים הכי שווים לעשות (2027)", "Things to do in %s - the %d best attractions (2027)", "Que faire à %s - les %d meilleures activités (2027)")) % (nm, n)
    h1 = t(T("אטרקציות ב%s: %d הדברים הכי שווים לעשות", "Things to do in %s: the %d best attractions", "Que faire à %s : les %d meilleures activités")) % (nm, n)
    names = [t(a["name"]) for a in tr["list"]]
    lnames = [re.sub(r"^(The|La|Le|Les|L')\b", lambda m: m.group(1).lower(), x) for x in names]
    answer = t(T("האטרקציות המובילות ב%s: ", "Top things to do in %s: ", "Les incontournables à %s : ")) % nm + ", ".join(lnames[:-1]) + t(T(" ו", " and ", " et ")) + lnames[-1] + ". " + t(tr["days"])
    facts = [(T("כמה ימים צריך", "How many days", "Combien de jours"), tr["days"]), (T("מתי לבוא", "When to go", "Quand partir"), tr["when"]), (T("איך מתניידים", "Getting around", "Se déplacer"), tr["move"]),
             (T("אוכל כשר בדרך", "Kosher food on the way", "Manger casher en route"), T("הארוחות בסיורים המאורגנים לא כשרות. מצטיידים מראש, ואת המקומות הכשרים ביעד מוצאים בעמוד היעד.", "Meals on organised tours are not kosher. Bring your own; kosher options are on the destination page.", "Les repas des excursions ne sont pas casher. Prévoyez vos repas ; les adresses casher sont sur la page destination."))]
    fhtml = "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (te(a), te(b)) for a, b in facts)
    rows = "".join('<tr><td><a href="#a%d">%s</a></td><td>%s</td></tr>' % (i, te(a["name"]), te(a["time"])) for i, a in enumerate(tr["list"]))
    secs = ""
    for i, a in enumerate(tr["list"]):
        u, tid = gyg_of(slug, i)
        tip = '<p class="atip">%s %s</p>' % (icon("o-attraction"), te(a["tip"])) if a.get("tip") else ""
        w = (gyg_avail(tid) if tid else gyg_widget(gyg_q(slug, i, a, d), 1)) if u else ""
        btn = ('<a class="cta pri" href="%s" %s>%s</a>' % (e(u), SP, te(BOOK_GYG))) if u else ""
        free = "" if u else '<p class="afree">%s</p>' % te(T("אין צורך בהזמנה מראש - מגיעים בעצמכם.", "No booking needed - just go.", "Pas besoin de réserver - on y va librement."))
        if not u and (slug, i) in FREE_PH: w = fig(PHOTOS[slug][FREE_PH[(slug, i)]], "(max-width:860px) 92vw, 460px", "aphoto")
        secs += f'<section class="aitem" id="a{i}"><div class="abody"><h2><span class="anum">{i + 1}</span>{('<a href="%s">%s</a>' % (adx_url(slug, i), te(a["name"]))) if adx_url(slug, i) else te(a["name"])}</h2>{('<p class="amore2"><a href="%s">למדריך המלא ←</a></p>' % adx_url(slug, i)) if adx_url(slug, i) else ""}<p class="ameta">{te(T("משך", "Time", "Durée"))}{CL()}{te(a["time"])}</p><p>{te(a["text"])}</p>{tip}{free}<div class="ctas">{btn}</div></div>{w}</section>'
    body = f"""{crumb_html([(t(UI['home']), ''), (nm, 'd/%s/' % slug), (t(T('אטרקציות', 'Attractions', 'Activités')), 'd/%s/attractions/' % slug)])}
<div class="wrap apage">
<header class="ahero"><div class="eyebrow">{te(d['area'])}</div><h1>{e(h1)}</h1><p class="lead answer">{e(answer)}</p>{fig(PHOTOS[slug][ATTR_HERO[slug]], "(max-width:1240px) 100vw, 1240px", "abanner", eager=True) if PHOTOS.get(slug) else ""}<dl class="afacts">{fhtml}</dl></header>
<div class="atable"><table><thead><tr><th>{te(T('אטרקציה', 'Attraction', 'Activité'))}</th><th>{te(T('משך', 'Time', 'Durée'))}</th></tr></thead><tbody>{rows}</tbody></table></div>
{secs}
{('<section class="psec" id="extra"><h2>%s</h2><p>%s</p></section>' % (te(tr["extra"][0]), te(tr["extra"][1]))) if tr.get("extra") else ""}<section class="psec" id="more"><h2>{te(T('עוד סיורים ופעילויות ב', 'More tours and activities in ', 'Autres visites et activités à '))}{e(nm)}</h2>{gyg_widget(d['name']['en'] + ' Greece', 6)}<p class="small">{te(UI['sponsored'])}</p></section>
<p><a class="more" href="{href('d/%s/' % slug)}">{te(T('אוכל כשר, בית חב״ד ומלונות ב', 'Kosher food, Chabad and hotels in ', 'Casher, Beth Habad et hôtels à '))}{e(nm)}</a></p>
</div>"""
    ld = [crumbs([(t(UI["home"]), ""), (nm, "d/%s/" % slug), (t(T("אטרקציות", "Attractions", "Activités")), "d/%s/attractions/" % slug)]),
          {"@context": "https://schema.org", "@type": "ItemList", "name": h1, "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x} for i, x in enumerate(names)]}]
    write("d/%s/attractions/" % slug, page("d/%s/attractions/" % slug, title, t(tr["desc"]) if tr.get("desc") else answer[:155], body, ld))

def heritage_html(slug):
    hs = [h for h in HERITAGE if h["dest"] == slug]
    if not hs: return ""
    cards = "".join(f'<article class="place"><h3>{te(h["name"])}</h3><p>{te(h["text"])}</p>' + (f'<p class="hrs"><b>{te(UI["hours"])}{CL().rstrip()}</b> {te(h["hours"])}</p>' if h.get("hours") else "") + f'<p class="addr" dir="ltr">{e(h["addr"])}</p><div class="acts"><a class="act" href="{e(gmaps(h["addr"]))}" {EXT}>{te(UI["map"])}</a></div><p class="src"><a href="{e(h["src"])}" {EXT}>{te(UI["source"])}</a></p></article>' for h in hs)
    return f'<section class="psec" id="heritage" aria-labelledby="s-he"><h2 id="s-he" class="ich">{icon("synagogue")}{te(T("מורשת יהודית", "Jewish heritage", "Patrimoine juif"))}</h2><div class="plist">{cards}</div><p><a class="more" href="{href("heritage/")}">{te(T("כל אתרי המורשת היהודית ביוון", "All Jewish heritage sites in Greece", "Tous les sites du patrimoine juif en Grèce"))}</a></p></section>'
ZLOC = {"athens": 29, "thessaloniki": 978, "rhodes": 935, "crete": 936, "mykonos": 1623, "santorini": 1387, "corfu": 1075}
def zlink(slug):
    return "https://www.chabad.org/calendar/candlelighting_cdo/locationId/%d/locationType/1/jewish/Candle-Lighting.htm" % ZLOC[slug]
ZNOTE = T("החישוב באותה שיטה של Chabad.org (18 דקות לפני השקיעה) ונבדק מולו לכל היעדים - עד דקה הפרש. לפי שעון יוון.",
          "Calculated with the same method as Chabad.org (18 minutes before sunset) and checked against it for every destination - within one minute. Greek time.",
          "Calculé selon la même méthode que Chabad.org (18 minutes avant le coucher du soleil) et vérifié pour chaque destination - à une minute près. Heure grecque.")
def zmanim_html(d):
    return (f'<div class="zmanim" data-lat="{d["lat"]}" data-lon="{d["lon"]}" data-lang="{L}"><div class="zhead">{icon("o-shabbat")}<div><strong>{te(T("זמני השבת הקרובה", "This coming Shabbat", "Chabbat qui vient"))}</strong><span class="zdate"></span></div></div>'
            f'<dl><div><dt>{te(T("הדלקת נרות", "Candle lighting", "Allumage"))}</dt><dd class="zin">-</dd></div><div><dt>{te(T("צאת השבת", "Shabbat ends", "Fin de Chabbat"))}</dt><dd class="zout">-</dd></div></dl>'
            f'<p class="small">{te(ZNOTE)}' + (f' <a href="{zlink(d["slug"])}" target="_blank" rel="noopener">{te(T("ללוח המלא ב-Chabad.org", "Full calendar on Chabad.org", "Calendrier complet sur Chabad.org"))}</a>' if d["slug"] in ZLOC else "") + '</p></div>')


SEASON = {  # הודעות עונה (נובמבר-מרץ). מקור: אתרי בתי חב״ד, נבדק 7.12.2026
    "crete": (T("חורף בכרתים: מאז 25 באוקטובר בית חב״ד עובד במתכונת חורף. ארוחות באמצע השבוע ושבת מתאמים מראש בוואטסאפ.",
                "Winter in Crete: since 25 October the Chabad House has run in winter mode. Arrange weekday meals and Shabbat in advance on WhatsApp.",
                "Hiver en Crète : depuis le 25 octobre, le Beth Habad fonctionne en mode hiver. Organisez repas en semaine et Chabbat à l'avance par WhatsApp."), "https://chabadcrete.com/en/"),
    "mykonos": (T("חורף במיקונוס: בית חב״ד פועל בעונה בלבד ונפתח לקראת פסח. עד אז אין באי שירות כשר, ומזמינים משלוח מאתונה.",
                  "Winter on Mykonos: the Chabad House runs in season only and opens before Pesach. Until then there's no kosher service on the island - order a delivery from Athens.",
                  "Hiver à Mykonos : le Beth Habad n'ouvre qu'en saison, avant Pessah. D'ici là, pas de service casher sur l'île - faites-vous livrer depuis Athènes."), "https://chabad-mykonos.com/en/about/"),
    "santorini": (T("חורף בסנטוריני: רוב המלונות והמסעדות סגורים עד אביב, והמעבורות פחות תכופות. בודקים פתיחה לפני שמזמינים.",
                    "Winter on Santorini: most hotels and restaurants close until spring and ferries run less often. Check what's open before booking.",
                    "Hiver à Santorin : la plupart des hôtels et restaurants ferment jusqu'au printemps et les ferries sont moins fréquents. Vérifiez avant de réserver."), None),
    "islands": (T("חורף באיים: רוב המלונות והמסעדות סגורים עד אביב, והמעבורות פחות תכופות. בודקים פתיחה לפני שמזמינים.",
                  "Winter on the islands: most hotels and restaurants close until spring and ferries run less often. Check what's open before booking.",
                  "Hiver dans les îles : la plupart des hôtels et restaurants ferment jusqu'au printemps et les ferries sont moins fréquents. Vérifiez avant de réserver."), None),
}
def in_winter():
    return int(UPD[5:7]) in (11, 12, 1, 2, 3)
def season_note(slug):
    if not in_winter() or slug not in SEASON: return ""
    txt, src = SEASON[slug]
    return '<aside class="tipbox warnbox seasonbox"><span class="ic" aria-hidden="true">!</span><p>%s%s</p></aside>' % (te(txt), (' <a href="%s" %s>%s</a>' % (e(src), EXT, te(UI["source"]))) if src else "")

def dest_hero(d, jump):
    p = hero_photo(d["slug"]); slug = d["slug"]
    n_food = sum(1 for x in PLACES if x["dest"] == slug and x["cat"] == "food"); n_h = len(HOTELS.get(slug) or []); n_a = len((TRIP.get(slug) or {}).get("list", []))
    st = []
    if n_food > 1: st.append(t(T("%d מקומות אוכל", "%d places to eat", "%d adresses pour manger")) % n_food)
    elif n_food == 1: st.append(t(T("מקום אוכל אחד", "1 place to eat", "1 adresse pour manger")))
    if n_h: st.append(t(T("%d מלונות ליד חב״ד", "%d hotels near Chabad", "%d hôtels près du Habad")) % n_h)
    if n_a: st.append(t(T("%d אטרקציות", "%d attractions", "%d activités")) % n_a)
    stats = "".join('<span>%s</span>' % e(x) for x in st)
    ctas = ""
    if n_h: ctas += '<a class="cta pri" href="#hotels">%s</a>' % te(T("מלונות ליד בית חב״ד", "Hotels near Chabad", "Hôtels près du Beth Habad"))
    if n_a: ctas += '<a class="cta" href="%s">%s</a>' % (href("d/%s/attractions/" % slug), te(T("אטרקציות וסיורים", "Attractions & tours", "Activités et visites")))
    img = pimg(p, "(max-width:1240px) 100vw, 1240px", "pbg", eager=True) if p else ""
    cred = ('<small class="pcred">%s%s%s</small>' % (te(T("צילום", "Photo", "Photo")), CL(), photo_credit(p))) if p else ""
    return (f'<section class="wrap phero dph"><div class="pinner"><span class="pkick">{te(d["area"])}</span><h1>{te(EXTRA.get(d["slug"], {}).get("h1") or d["name"])}</h1><p>{te(d["tagline"])}</p>'
            f'<div class="pstats">{stats}</div><div class="ctas">{ctas}</div></div>{img}{cred}</section>'
            f'<nav class="wrap jump" aria-label="{te(T("בעמוד", "On this page", "Sur cette page"))}">{jump}</nav>')

# מדריך האוכל המלא לכל יעד - קישור עם מילת היעד כטקסט
DEST_GUIDE = {"athens": "kosher-restaurants-athens", "rhodes": "kosher-restaurants-rhodes", "crete": "kosher-food-crete",
              "mykonos": "kosher-food-mykonos", "santorini": "kosher-food-santorini", "thessaloniki": "kosher-food-thessaloniki"}
def in_city(d):
    n = d["name"]; fr = ("en " if d["slug"] == "crete" else "à ") + n["fr"]
    return {"he": "ב" + n["he"], "en": "in " + n["en"], "fr": fr}
def sec_title(c, d, mine):
    if d["slug"] == "islands": return CATS[c]
    ic = in_city(d)
    if c == "chabad":
        syn = any(p["id"].startswith("syn-") for p in mine)
        return T(("בית חב״ד ובתי כנסת " if syn else "בית חב״ד ") + ic["he"], ("Chabad House and synagogues " if syn else "Chabad House ") + ic["en"], ("Beth Habad et synagogues " if syn else "Beth Habad ") + ic["fr"])
    if c == "food":
        return T("מסעדות ואוכל כשר " + ic["he"], "Kosher restaurants and food " + ic["en"], "Restaurants et repas casher " + ic["fr"])
    return CATS[c]
def guide_link(d):
    g = DEST_GUIDE.get(d["slug"])
    if not g: return ""
    ic = in_city(d)
    allgr = ('<p class="dguide">%s <a href="%s">%s</a></p>' % (te(T("משווים בין יעדים? כל הערים והאיים במקום אחד:", "Comparing destinations? Every city and island in one place:", "Vous comparez les destinations ? Toutes les villes et îles au même endroit :")), href("blog/kosher-restaurants-greece/"), te(T("מסעדות כשרות ביוון", "kosher restaurants in Greece", "restaurants casher en Grèce")))) if d["slug"] in ("athens", "rhodes", "crete") and g != "kosher-restaurants-greece" else ""
    if d["slug"] == "rhodes":
        return '<p class="dguide"><a href="%s">%s</a></p>' % (href("blog/%s/" % g), te(T("מסעדות כשרות ברודוס: המדריך המלא", "Kosher restaurants in Rhodes: the complete guide", "Restaurants casher à Rhodes : le guide complet"))) + allgr
    return '<p class="dguide"><a href="%s">%s</a></p>' % (href("blog/%s/" % g), te(T("המדריך המלא: אוכל כשר " + ic["he"], "The complete guide: kosher food " + ic["en"], "Le guide complet : manger casher " + ic["fr"]))) + allgr
# ---------- attraction detail pages + airport transfer pages (Hebrew only) ----------
ADX = json.load(open(os.path.join(ROOT, "attr_detail.json"), encoding="utf-8"))
def _wm_thumb(fn, w):
    import hashlib as _h
    n = fn.replace(" ", "_"); m = _h.md5(n.encode("utf-8")).hexdigest()
    q = quote(n)
    return "https://upload.wikimedia.org/wikipedia/commons/thumb/%s/%s/%s/%dpx-%s" % (m[0], m[:2], q, w, q)
def adx_url(slug, i):
    P = ADX["pages"].get(slug) or []
    return href("d/%s/attractions/%s/" % (slug, P[i]["s"])) if (L == "he" and i < len(P)) else ""
def land_html(slug):
    a = ADX["airports"].get(slug)
    if not a or L != "he": return ""
    return (f'<aside class="landblk"><p class="lk">נוחתים ב{te(next(x for x in DESTS if x["slug"] == slug)["name"])}?</p><h2>מהשדה למלון, בלי לחץ</h2>'
            f'<p>נהג מחכה לכם באולם הנוסעים עם שלט בשמכם, עוקב אחרי הטיסה אם היא מתעכבת, ומביא אתכם עד דלת המלון במחיר קבוע מראש.</p>'
            f'<div class="ctas"><a class="cta pri" href="{href("d/%s/airport-transfer/" % slug)}">כל האפשרויות מ{e(a["ap"])}</a><a class="cta" href="{e(kiwitaxi())}" {SP}>להזמנת הסעה במחיר קבוע</a></div></aside>')
def detail_pages():
    if L != "he": return
    for slug, P in ADX["pages"].items():
        d = next(x for x in DESTS if x["slug"] == slug); tr = TRIP[slug]; nm = t(d["name"])
        for i, x in enumerate(P):
            a = tr["list"][i]; path = "d/%s/attractions/%s/" % (slug, x["s"]); name = t(a["name"])
            im = ADX["img"].get("%s-%d" % (slug, i))
            if im:
                src = _wm_thumb(im[0], 1280); og = src
                figh = f'<figure class="dpic"><img src="{e(src)}" srcset="{e(_wm_thumb(im[0], 640))} 640w, {e(_wm_thumb(im[0], 960))} 960w, {e(src)} 1280w" sizes="(max-width:900px) 100vw, 900px" alt="{e(name)}" fetchpriority="high" decoding="async" referrerpolicy="no-referrer"><figcaption>צילום: <a href="https://commons.wikimedia.org/wiki/File:{e(quote(im[0].replace(" ", "_")))}" {EXT}>{e(im[2])}</a> · {lic_link(im[1])} · Wikimedia Commons</figcaption></figure>'
            elif slug == "crete" and i == 0 and PHOTOS.get("crete"):
                p = PHOTOS["crete"][1]; og = p["u"]
                figh = fig(p, "(max-width:900px) 100vw, 900px", "dpic", eager=True)
            else:
                figh = ""; og = None
            u, tid = gyg_of(slug, i)
            if not u: u = gyg_search(a["name"]["en"] + " " + d["name"]["en"], "greekosher-attr-detail")
            w = gyg_avail(tid) if tid else gyg_widget(gyg_q(slug, i, a, d), 2)
            btn = f'<a class="cta pri" href="{e(u)}" {SP}>לבדוק מחיר וזמינות ב-<bdi>GetYourGuide</bdi></a>'
            sib = "".join(f'<li><a href="{href("d/%s/attractions/%s/" % (slug, y["s"]))}"><b>{te(tr["list"][j]["name"])}</b><span>{te(tr["list"][j]["time"])}</span></a></li>' for j, y in enumerate(P) if j != i)
            tip = f'<p class="atip">{icon("o-attraction")} {te(a["tip"])}</p>' if a.get("tip") else ""
            x_more = f'<p>הסיפור המלא של יהודי סלוניקי, מגירוש ספרד ב-1492 ועד השואה, נמצא בכתבה <a href="{href("blog/thessaloniki-jerusalem-of-the-balkans/")}">יהודי סלוניקי: ירושלים של הבלקן</a>.</p>' if x["s"] == "jewish-heritage-trail" else ""
            body = f"""{crumb_html([(t(UI['home']), ''), (nm, 'd/%s/' % slug), ('אטרקציות', 'd/%s/attractions/' % slug), (name, path)])}
<div class="wrap adet">
{figh}
<header class="dethead"><h1>{e(x.get('h1') or name)} <small lang="en" dir="ltr">{e(a['name']['en'])}</small></h1><p class="lead">{e(x['lead']) if x.get('lead') else te(a['text'])}</p>
<dl class="dfacts"><div><dt>יעד</dt><dd>{e(nm)}</dd></div><div><dt>משך</dt><dd>{te(a['time'])}</dd></div><div><dt>מתי לבוא</dt><dd>{e(x['when'].split('.')[0])}</dd></div></dl>
<div class="ctas">{btn}<a class="cta" href="{e(gmaps(a['name']['en'] + ' ' + d['name']['en'] + ' Greece'))}" {EXT}>ניווט במפה</a></div></header>
<section class="psec"><h2>מה רואים</h2><div class="dsee">{"".join(f'<div class="dcard"><h3>{e(h)}</h3><p>{e(p_)}</p></div>' for h, p_ in x['see'])}</div>{x_more}</section>
<section class="psec"><h2>איך מגיעים</h2><p>{e(x['how'])}</p><h3>מתי הכי כדאי</h3><p>{e(x['when'])}</p></section>
<section class="psec" id="book"><h2>כרטיסים וסיורים</h2><p>{e(x['tix'])}</p>{w}<div class="ctas">{btn}</div><p class="small">{te(UI['sponsored'])}</p></section>
<section class="psec"><h2>טיפים</h2><ul class="dtips">{"".join('<li>%s</li>' % e(z) for z in x['tips'])}</ul>{tip}
<p class="atip">הארוחות בסיורים המאורגנים לא כשרות. מי ששומר כשרות מצטייד מראש - את המקומות הכשרים ב{e(nm)} תמצאו <a href="{href('d/%s/' % slug)}">בעמוד היעד</a>.</p></section>
{land_html(slug)}
<section class="psec"><h2>שאלות נפוצות על {e(name)}</h2>{faq_html(x['faq'])}</section>
<section class="psec"><h2>עוד אטרקציות ב{e(nm)}</h2><ul class="dsib">{sib}<li><a href="{href('d/%s/attractions/' % slug)}"><b>כל האטרקציות ב{e(nm)}</b><span>טבלה וסיורים מומלצים</span></a></li></ul></section>
<p class="small">דמי כניסה, שעות ותנאים משתנים, ולכן בודקים אותם מול המפעיל או האתר הרשמי לפני היציאה.</p>
<div class="stickcta"><a href="{e(u)}" {SP}>מחיר וזמינות: {e(name)}</a></div>
</div>"""
            ld = [crumbs([(t(UI["home"]), ""), (nm, "d/%s/" % slug), ("אטרקציות", "d/%s/attractions/" % slug), (name, path)]),
                  {"@context": "https://schema.org", "@type": "TouristAttraction", "name": name, "alternateName": a["name"]["en"], "description": x["d"], "url": abs_url(path), **({"image": og} if og else {}), "containedInPlace": {"@type": "City", "name": nm}},
                  faq_ld(x["faq"])]
            write(path, page(path, x["t"], x["d"], body, ld, og=og, langs=["he"]))
    for slug, a in ADX["airports"].items():
        d = next(x for x in DESTS if x["slug"] == slug); nm = t(d["name"]); path = "d/%s/airport-transfer/" % slug; u = kiwitaxi()
        ttl = "הסעה משדה התעופה ב%s למלון: אפשרויות, זמנים וטיפים" % nm
        dsc = "איך מגיעים מ%s למלון: הסעה פרטית עם נהג שמחכה עם שלט, מונית ותחבורה ציבורית. זמני נסיעה וטיפים לנחיתה מישראל." % a["ap"]
        P = ADX["pages"].get(slug) or []
        body = f"""{crumb_html([(t(UI['home']), ''), (nm, 'd/%s/' % slug), ('הסעה משדה התעופה', path)])}
<div class="wrap adet">
{fig(PHOTOS[slug][0], "(max-width:900px) 100vw, 900px", "dpic", eager=True) if PHOTOS.get(slug) else ""}
<header class="dethead"><p class="eyebrow">{e(a['ap'])} · {a['code']}</p><h1>הסעה משדה התעופה ב{e(nm)} למלון</h1><p class="lead">{e(a['lead'])}</p>
<dl class="dfacts"><div><dt>מרחק ל{e(a['area'])}</dt><dd>{e(a['dist'])}</dd></div><div><dt>זמן נסיעה</dt><dd>{e(a['time'])}</dd></div><div><dt>מחיר</dt><dd>קבוע מראש</dd></div></dl>
<div class="ctas"><a class="cta pri" href="{e(u)}" {SP}>להזמנת הסעה במחיר קבוע</a></div></header>
<section class="psec"><h2>איך זה עובד</h2><div class="dsee"><div class="dcard"><h3>1. מזמינים מראש</h3><p>בוחרים רכב לפי מספר הנוסעים והמזוודות, ומוסרים מספר טיסה וכתובת מלון.</p></div><div class="dcard"><h3>2. הנהג עוקב אחרי הטיסה</h3><p>אם הטיסה מתעכבת, שעת האיסוף מתעדכנת.</p></div><div class="dcard"><h3>3. מחכים לכם עם שלט</h3><p>ביציאה מאולם הנוסעים מחכה נהג עם שלט בשמכם.</p></div><div class="dcard"><h3>4. עד דלת המלון</h3><p>בלי מיקוח ובלי לחפש מונית אחרי הטיסה.</p></div></div></section>
<section class="psec"><h2>כל הדרכים להגיע מ{e(a['ap'])}</h2><div class="dsee">{"".join(f'<div class="dcard"><h3>{e(h)}</h3><p>{e(p_)}</p></div>' for h, p_ in a['opts'])}</div><div class="ctas"><a class="cta pri" href="{e(u)}" {SP}>לבדוק מחיר להסעה פרטית</a><a class="cta" href="{e(yesim())}" {SP}>eSIM ליוון</a><a class="cta" href="{href('d/%s/' % slug)}#stay">איפה לישון</a></div><p class="small">{te(UI['sponsored'])}</p></section>
<section class="psec"><h2>שאלות נפוצות</h2>{faq_html(a['faq'])}</section>
{('<section class="psec"><h2>מה עושים ב%s</h2><ul class="dsib">%s</ul></section>' % (e(nm), "".join('<li><a href="%s"><b>%s</b><span>%s</span></a></li>' % (href("d/%s/attractions/%s/" % (slug, y["s"])), te(TRIP[slug]["list"][j]["name"]), te(TRIP[slug]["list"][j]["time"])) for j, y in enumerate(P)))) if P else ""}
<div class="stickcta"><a href="{e(u)}" {SP}>הסעה מהשדה במחיר קבוע</a></div>
</div>"""
        ld = [crumbs([(t(UI["home"]), ""), (nm, "d/%s/" % slug), ("הסעה משדה התעופה", path)]), {"@context": "https://schema.org", "@type": "Airport", "iataCode": a["code"]}, faq_ld(a["faq"])]
        write(path, page(path, ttl, dsc, body, ld, langs=["he"]))

def dest_page(d):
    slug = d["slug"]; mine = [p for p in PLACES if p["dest"] == slug]
    secs = guide_link(d)
    for c in ["chabad", "food", "shop", "hotel"]:
        ps = [p for p in mine if p["cat"] == c]
        if not ps: continue
        secs += f'<section class="psec" id="{c}" aria-labelledby="s-{c}"><h2 id="s-{c}" class="ich">{icon(CAT_ICON[c])}{te(sec_title(c, d, mine))}</h2><div class="plist">{"".join(place_card(p) for p in ps)}</div></section>'
    if not mine:
        secs = guide_link(d) + '<p class="empty">%s</p>' % te(d.get("none", T("", "", "")))
    pes = [x for x in PESACH if x[0] == slug]
    pes_html = ""
    if pes:
        pes_html = f'<section class="psec" id="pesach" aria-labelledby="s-pes"><h2 id="s-pes" class="ich">{icon("seasonal")}{te(T("פסח 2027", "Pesach 2027", "Pessah 2027"))}</h2><div class="plist">{"".join(pesach_card(x) for x in pes)}</div></section>'
    links = "".join('<a class="pill" href="%s" %s>%s</a>' % (e(u), EXT, te(n)) for n, u in d["links"])
    todo = "".join("<li>%s</li>" % te(x) for x in d["todo"])
    jump = "".join('<a href="#%s">%s</a>' % (c, te(CATS[c])) for c in ["chabad", "food", "shop", "hotel"] if any(p["cat"] == c for p in mine))
    if HOTELS.get(slug): jump += '<a href="#hotels">%s</a>' % te(T("מלונות ליד חב״ד", "Hotels near Chabad", "Hôtels près du Habad"))
    if TRIP.get(slug): jump += '<a href="#todo">%s</a>' % te(T("מה עושים", "Things to do", "Que faire"))
    if pes: jump += '<a href="#pesach">%s</a>' % te(T("פסח 2027", "Pesach 2027", "Pessah 2027"))
    others = "".join(dcard(x) for x in DESTS if x["slug"] != slug)[:0]
    near = [x for x in DESTS if x["slug"] != slug][:3]
    X = EXTRA.get(slug, {})
    title = X["seo"][L] if X.get("seo") else t(T("%s כשר - בית חב״ד, מסעדות ושבת", "Kosher %s - Chabad, restaurants & Shabbat", "%s casher - Beth Habad, restaurants et Chabbat")) % t(d["name"])
    stay_html = (f'<section class="psec" id="stay" aria-labelledby="s-st"><h2 id="s-st" class="ich">{icon("shabbat-key")}{te(T("איפה לישון", "Where to stay", "Où loger"))}</h2><p>{te(X["stay"])}</p></section>') if X.get("stay") else ""
    tips_html = (f'<section class="psec" aria-labelledby="s-tp"><h2 id="s-tp" class="ich">{icon("list")}{te(T("טיפים למטייל הכשר", "Tips for kosher travellers", "Conseils pour le voyageur casher"))}</h2><ul class="todo">' + "".join("<li>%s</li>" % te(x) for x in X["tips"]) + "</ul></section>") if X.get("tips") else ""
    fq = [(t(q), t(a)) for q, a in X.get("faq", [])]
    faq_sec = (f'<section class="psec faqs-in" aria-labelledby="s-fq"><h2 id="s-fq">{te(T("שאלות נפוצות", "FAQ", "Questions fréquentes"))}</h2>{faq_html(fq)}</section>') if fq else ""
    desc = X["desc"][L] if X.get("desc") else d["tagline"][L] + ". " + d["intro"][L][:150].rsplit(" ", 1)[0] + "..."
    body = f"""{crumb_html([(t(UI['home']), ''), (t(d['name']), 'd/%s/' % slug)])}
{dest_hero(d, jump)}
<div class="wrap">{land_html(slug)}</div>
<div class="wrap dgrid">
<div class="dmain">
<p class="lead">{te(d['intro'])}</p>
{trip_facts(slug)}
{gallery(slug)}
{season_note(slug)}{secs}{hotel_cards(slug)}{stay_html}{pes_html}
<section class="psec" aria-labelledby="s-sh"><h2 id="s-sh" class="ich">{icon('o-shabbat')}{te(T('שבת', 'Shabbat', 'Chabbat'))}</h2><p>{te(d['shabbat'])}</p><div class="pills">{links}</div></section>
<section class="psec" aria-labelledby="s-go"><h2 id="s-go" class="ich">{icon('o-flight')}{te(T('איך מגיעים', 'Getting there', 'Comment y aller'))}</h2><p>{te(d['getting'])}</p></section>
{attractions_html(d)}{heritage_html(slug)}
{tips_html}{faq_sec}
</div>
<aside class="dside" aria-labelledby="s-kit">{zmanim_html(d)}<h2 id="s-kit">{te(T('להזמין כבר', 'Book ahead', 'Réserver'))}</h2>{kit(d)}<p class="small">{te(UI['sponsored'])}</p></aside>
</div>
<section class="wrap more-dests"><h2>{te(T('יעדים נוספים', 'More destinations', 'Autres destinations'))}</h2><div class="cards three">{"".join(dcard(x) for x in near)}</div></section>"""
    ld = [crumbs([(t(UI["home"]), ""), (t(d["name"]), "d/%s/" % slug)]),
          {"@context": "https://schema.org", "@type": "TouristDestination", "name": t(d["name"]), "description": t(d["intro"]), "url": abs_url("d/%s/" % slug),
           "geo": {"@type": "GeoCoordinates", "latitude": d["lat"], "longitude": d["lon"]}, "containedInPlace": {"@type": "Country", "name": "Greece"}}]
    ld += [place_ld(p, d) for p in mine if p["status"] == "ok"]
    if fq: ld.append(faq_ld(fq))
    write("d/%s/" % slug, page("d/%s/" % slug, title, desc, body, ld))

# ---------- a page of its own for every Chabad House (he/en/fr) ----------
CHB = ["athens", "thessaloniki", "rhodes", "crete", "mykonos"]
def chb_place(slug): return next(p for p in PLACES if p["id"] == "chabad-" + slug)
CHB_WHERE = {
    "athens": T("בשכונת פסירי במרכז אתונה, כמה דקות הליכה מכיכר מונסטירקי", "in the Psiri neighbourhood in central Athens, a few minutes' walk from Monastiraki Square", "dans le quartier de Psiri, au centre d'Athènes, à quelques minutes à pied de la place Monastiraki"),
    "thessaloniki": T("בתוך מלון אסטוריה, ליד הנמל של סלוניקי", "inside the Astoria Hotel, near the port of Thessaloniki", "dans l'hôtel Astoria, près du port de Thessalonique"),
    "rhodes": T("באזור איקסיה שבאיאליסוס, על החוף המערבי, כחמישה קילומטרים מהעיר העתיקה", "in the Ixia area of Ialysos, on the west coast, about 5 km from the Old Town", "dans le secteur d'Ixia à Ialyssos, sur la côte ouest, à environ 5 km de la vieille ville"),
    "crete": T("בלימנס חרסוניסו, עיירת החוף של חרסוניסוס, כחצי שעה נסיעה מהרקליון", "in Limenas Chersonisou, the seaside town of Hersonissos, about half an hour's drive from Heraklion", "à Limenas Chersonisou, la station balnéaire d'Hersonissos, à environ une demi-heure de route d'Héraklion"),
    "mykonos": T("באי מיקונוס. המקום התחלף ב-2026, ואת המיקום המדויק מקבלים מהם בהודעה", "on the island of Mykonos. It moved in 2026, and they send the exact location by message", "sur l'île de Mykonos. Il a déménagé en 2026 et l'adresse exacte est donnée par message")}
CHB_SIGN = {  # איך נרשמים לשבת - לפי מה שכתוב באתר של כל בית חב״ד
    "athens": T("נרשמים מראש בטופס באתר של חב״ד יוון.", "Sign up in advance with the form on the Chabad of Greece site.", "Inscrivez-vous à l'avance avec le formulaire du site de Chabad Grèce."),
    "thessaloniki": T("נרשמים מראש באתר של חב״ד סלוניקי. הסעודות מתקיימות במלון אסטוריה.", "Sign up in advance on the Chabad of Thessaloniki site. Meals are held at the Astoria Hotel.", "Inscrivez-vous à l'avance sur le site de Chabad Thessalonique. Les repas ont lieu à l'hôtel Astoria."),
    "rhodes": T("נרשמים מראש באתר של חב״ד רודוס. אפשר גם להזמין אוכל לשבת לקחת.", "Sign up in advance on the Chabad of Rhodes site. You can also order Shabbat food to go.", "Inscrivez-vous à l'avance sur le site de Chabad Rhodes. On peut aussi commander des plats de Chabbat à emporter."),
    "crete": T("בעונה נרשמים מראש באתר של חב״ד כרתים, ובחורף מתאמים בוואטסאפ.", "In season, sign up in advance on the Chabad of Crete site; in winter, arrange it on WhatsApp.", "En saison, inscrivez-vous à l'avance sur le site de Chabad Crète ; en hiver, organisez-vous par WhatsApp."),
    "mykonos": T("מתאמים מראש בוואטסאפ או במייל, כמה ימים לפני שבת.", "Arrange it by WhatsApp or email a few days before Shabbat.", "Organisez-vous par WhatsApp ou e-mail quelques jours avant Chabbat.")}
CHB_ALT = {"crete": T("בית חב״ד בכרתים (יש שכותבים כריתים) נקרא גם בית חב״ד חרסוניסוס.", "Chabad of Crete is also known as Chabad of Hersonissos.", "Le Beth Habad de Crète est aussi appelé Beth Habad d'Hersonissos."),
           "thessaloniki": T("יש שמחפשים אותו גם בשם חב״ד סלוניקה או חב״ד תסלוניקי.", "The city is also spelled Saloniki or Salonica.", "La ville s'écrit aussi Salonique.")}
def chb_name(slug): return chb_place(slug)["name"]
def chb_in(slug): return in_city(next(d for d in DESTS if d["slug"] == slug))
def chabad_page(slug):
    d = next(x for x in DESTS if x["slug"] == slug); p = chb_place(slug); n = d["name"]; ic = in_city(d); path = "chabad/%s/" % slug
    nm = {"he": "בית חב״ד " + ("ב" if slug == "crete" else "") + n["he"], "en": "Chabad of " + n["en"], "fr": "Beth Habad " + ("de Crète" if slug == "crete" else "de " + n["fr"] if slug != "athens" else "d'Athènes")}
    food = [x for x in PLACES if x["dest"] == slug and x["cat"] in ("food", "shop")]; hs = HOTELS.get(slug) or []
    seasonal = slug == "mykonos"
    title = T("%s 2027: סעודות שבת, אוכל כשר%s" % (nm["he"], " ומלונות קרובים" if hs else ""), ("%s 2027: Shabbat, kosher food%s" if slug == "thessaloniki" else "%s 2027: Shabbat meals, kosher food%s") % (nm["en"], ", hotels" if hs else ""), "%s 2027 : Chabbat, casher%s" % (nm["fr"], ", hôtels" if hs else ""))
    lead = T("%s נמצא %s." % (nm["he"], CHB_WHERE[slug]["he"]), "%s is %s." % (nm["en"], CHB_WHERE[slug]["en"]), "Le %s se trouve %s." % (nm["fr"], CHB_WHERE[slug]["fr"]))
    lead = {l: lead[l] + " " + p["info"][l] for l in LANGS} if not seasonal else {l: lead[l] + " " + T("הוא פעיל בדרך כלל מפסח ועד אחרי סוכות.", "It is generally open from Pesach until after Sukkot.", "Il est généralement ouvert de Pessah à l'après-Souccot.")[l] for l in LANGS}
    rows = []
    if p.get("addr"): rows.append((T("כתובת", "Address", "Adresse"), '<a href="%s" %s><bdi dir="ltr">%s</bdi></a>' % (e(gmaps(p["addr"])), EXT, e(p["addr"]))))
    if p.get("phone"): rows.append((T("טלפון", "Phone", "Téléphone"), '<a href="%s"><bdi dir="ltr">%s</bdi></a>' % (tel(p["phone"]), e(p["phone"]))))
    if p.get("wa"): rows.append((T("וואטסאפ", "WhatsApp", "WhatsApp"), '<a href="%s" %s><bdi dir="ltr">%s</bdi></a>' % (e(wa(p["wa"])), EXT, e(p["wa"]))))
    if p.get("email"): rows.append((T("מייל", "Email", "E-mail"), '<a href="mailto:%s"><bdi dir="ltr">%s</bdi></a>' % (e(p["email"]), e(p["email"]))))
    if p.get("who"): rows.append((T("בהנהלת", "Run by", "Dirigé par"), te(p["who"])))
    rows.append((T("סעודות שבת", "Shabbat meals", "Repas de Chabbat"), te(CHB_SIGN[slug])))
    if p.get("web"): rows.append((T("האתר הרשמי", "Official site", "Site officiel"), '<a href="%s" %s><bdi dir="ltr">%s</bdi></a>' % (e(p["web"]), EXT, e(re.sub(r"^https?://(www\.)?|/.*$", "", p["web"])))))
    table = '<dl class="chfacts">' + "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (te(a), b) for a, b in rows) + '</dl><p class="src"><a href="%s" %s>%s</a> · %s %s</p>' % (e(p["src"]), EXT, te(UI["source"]), te(UI["checked"]), fmt_date(p["checked"]))
    def fli(x):
        same = p.get("lat") and x.get("lat") == p["lat"]
        bits = [t(x["kind"])] if x.get("kind") else []
        if same: bits.append(t(T("באותו מבנה", "same building", "même bâtiment")))
        if x.get("hours"): bits.append(t(x["hours"]))
        return '<li><a href="%s"><strong>%s</strong></a><br>%s</li>' % (href("d/%s/#%s" % (slug, x["id"])), te(x["name"]), e(" · ".join(bits) or t(x.get("info") or T("", "", ""))))
    fsec = ""
    if food:
        fsec = f'<section class="psec" aria-labelledby="c-fo"><h2 id="c-fo" class="ich">{icon("o-restaurant")}{te(T("אוכל כשר ליד " + nm["he"], "Kosher food near " + nm["en"], "Manger casher près du " + nm["fr"]))}</h2><ul class="todo">{"".join(fli(x) for x in food)}</ul>{guide_link(d)}</section>'
    elif seasonal:
        fsec = f'<section class="psec" aria-labelledby="c-fo"><h2 id="c-fo" class="ich">{icon("o-restaurant")}{te(T("אוכל כשר במיקונוס", "Kosher food on Mykonos", "Manger casher à Mykonos"))}</h2><p>{te(d["intro"])}</p>{guide_link(d)}</section>'
    X = EXTRA.get(slug, {}); links = "".join('<a class="pill" href="%s" %s>%s</a>' % (e(u), EXT, te(x)) for x, u in d["links"])
    near = sorted([h for h in hs], key=lambda h: h["dist"])[:1]
    qs = [(T("איפה נמצא %s?" % nm["he"], "Where is %s?" % nm["en"], "Où se trouve le %s ?" % nm["fr"]),
           {l: (p["addr"] + ", " if False else "") + (CHB_WHERE[slug][l][0].upper() + CHB_WHERE[slug][l][1:]) + "." + ((" " + T("הכתובת: ", "Address: ", "Adresse : ")[l] + p["addr"] + ".") if p.get("addr") else "") for l in LANGS}),
          (T("איך נרשמים לסעודת שבת ב%s?" % nm["he"], "How do you sign up for a Shabbat meal at %s?" % nm["en"], "Comment s'inscrire au repas de Chabbat au %s ?" % nm["fr"]), CHB_SIGN[slug])]
    if near:
        h = near[0]
        qs.append((T("איזה מלון הכי קרוב ל%s?" % nm["he"], "Which hotel is closest to %s?" % nm["en"], "Quel hôtel est le plus proche du %s ?" % nm["fr"]),
                   T("%s, שבו נמצא בית חב״ד עצמו." % h["name"], "%s - the Chabad House is inside it." % h["name"], "%s - le Beth Habad est à l'intérieur." % h["name"]) if h["dist"] == 0 else
                   T("%s, כ-%d מטר הליכה. בעמוד יש עוד %d מלונות במרחק הליכה, לפי רמת מחיר." % (h["name"], h["dist"], len(hs) - 1), "%s, about a %d-metre walk. This page lists %d more hotels within walking distance, by price level." % (h["name"], h["dist"], len(hs) - 1), "%s, à environ %d mètres à pied. La page propose %d autres hôtels à distance de marche, par niveau de prix." % (h["name"], h["dist"], len(hs) - 1))))
    r = [x for x in food if x["cat"] == "food" and p.get("lat") and x.get("lat") == p["lat"]]
    if r:
        qs.append((T("יש מסעדה כשרה ב%s?" % nm["he"], "Is there a kosher restaurant at %s?" % nm["en"], "Y a-t-il un restaurant casher au %s ?" % nm["fr"]),
                   {l: T("כן, %s (%s) נמצאת באותו מבנה.", "Yes, %s (%s) is in the same building.", "Oui, %s (%s) est dans le même bâtiment.")[l] % (r[0]["name"][l], r[0]["kind"][l]) for l in LANGS}))
    if seasonal:
        qs.append((T("%s פתוח בחורף?" % nm["he"], "Is %s open in winter?" % nm["en"], "Le %s est-il ouvert en hiver ?" % nm["fr"]), T("לא. הוא פעיל בעונה, בדרך כלל מפסח ועד אחרי סוכות.", "No. It runs in season, generally from Pesach until after Sukkot.", "Non. Il fonctionne en saison, généralement de Pessah à l'après-Souccot.")))
    fq = [(t(a), t(b)) for a, b in qs]
    ch = chabad_of(slug)
    cta = ""
    if hs: cta += '<a class="cta pri" href="#hotels">%s</a>' % te(T("מלונות במרחק הליכה", "Hotels within walking distance", "Hôtels à distance de marche"))
    if d["links"]: cta += '<a class="cta" href="%s" %s>%s</a>' % (e(d["links"][0][1]), EXT, te(T("הרשמה לשבת באתר הרשמי", "Shabbat sign-up on the official site", "Inscription Chabbat, site officiel") if slug != "mykonos" else T("לאתר הרשמי", "Official site", "Site officiel")))
    ph = hero_photo(slug)
    img = pimg(ph, "(max-width:1240px) 100vw, 1240px", "pbg", eager=True) if ph else ""
    cred = '<small class="pcred">%s%s%s</small>' % (te(T("צילום", "Photo", "Photo")), CL(), photo_credit(ph)) if ph else ""
    oth = "".join('<a class="pill" href="%s">%s</a>' % (href("chabad/%s/" % s), te(chb_name(s))) for s in CHB if s != slug)
    more = [x for x in PLACES if x["dest"] == slug and x["cat"] == "chabad" and x["id"] != p["id"]]
    msec = (f'<section class="psec" aria-labelledby="c-sy"><h2 id="c-sy" class="ich">{icon("chabad")}{te(T("עוד " + ("בתי כנסת " if slug == "thessaloniki" else "מרכזי חב״ד ") + ic["he"], "More " + ("synagogues " if slug == "thessaloniki" else "Chabad centres ") + ic["en"], ("Autres synagogues " if slug == "thessaloniki" else "Autres centres Habad ") + ic["fr"]))}</h2><div class="plist">{"".join(place_card(x) for x in more)}</div></section>') if more else ""
    alt = '<p>%s</p>' % te(CHB_ALT[slug]) if slug in CHB_ALT else ""
    stay = f'<section class="psec" aria-labelledby="c-st"><h2 id="c-st" class="ich">{icon("shabbat-key")}{te(T("איפה לישון כדי ללכת ברגל בשבת", "Where to stay to walk on Shabbat", "Où loger pour aller à pied le Chabbat"))}</h2><p>{te(X["stay"])}</p></section>' if X.get("stay") else ""
    body = f"""{crumb_html([(t(UI['home']), ''), (t(CHB_HUB), 'chabad/'), (t(nm), path)])}
<section class="wrap phero dph"><div class="pinner"><span class="pkick">{te(d["name"])}</span><h1>{te(nm)} 2027</h1><p>{te(T("כתובת, הרשמה לשבת, אוכל כשר ומלונות קרובים" if hs else "קשר, הרשמה לשבת ואוכל כשר", "Address, Shabbat sign-up, kosher food and nearby hotels" if hs else "Contact, Shabbat sign-up and kosher food", "Adresse, inscription au Chabbat, casher et hôtels proches" if hs else "Contact, inscription au Chabbat et repas casher"))}</p><div class="ctas">{cta}</div></div>{img}{cred}</section>
<div class="wrap dgrid">
<div class="dmain">
<p class="lead">{te(lead)}</p>{alt}
{season_note(slug)}
<section class="psec" id="details" aria-labelledby="c-de"><h2 id="c-de" class="ich">{icon("chabad")}{te(T("פרטים והרשמה", "Details and sign-up", "Coordonnées et inscription"))}</h2>{table}</section>
{hotel_cards(slug)}{stay}{fsec}
<section class="psec" aria-labelledby="c-sh"><h2 id="c-sh" class="ich">{icon('o-shabbat')}{te(T('שבת ' + ic['he'], 'Shabbat ' + ic['en'], 'Chabbat ' + ic['fr']))}</h2><p>{te(d['shabbat'])}</p><div class="pills">{links}</div></section>
{msec}
<section class="psec" aria-labelledby="c-go"><h2 id="c-go" class="ich">{icon('o-flight')}{te(T('איך מגיעים', 'Getting there', 'Comment y aller'))}</h2><p>{te(d['getting'])}</p></section>
<section class="psec faqs-in" aria-labelledby="c-fq"><h2 id="c-fq">{te(T("שאלות נפוצות", "FAQ", "Questions fréquentes"))}</h2>{faq_html(fq)}</section>
<section class="psec" aria-labelledby="c-ot"><h2 id="c-ot">{te(T("בתי חב״ד נוספים ביוון", "More Chabad Houses in Greece", "Autres Beth Habad en Grèce"))}</h2><div class="pills">{oth}<a class="pill" href="{href('d/%s/' % slug)}">{te(T("המדריך המלא ל" + n["he"], "Full guide to kosher " + n["en"], "Guide complet : " + n["fr"]))}</a></div></section>
</div>
<aside class="dside" aria-labelledby="s-kit">{zmanim_html(d)}<h2 id="s-kit">{te(T('להזמין כבר', 'Book ahead', 'Réserver'))}</h2>{kit(d)}<p class="small">{te(UI['sponsored'])}</p></aside>
</div>"""
    pl = place_ld(p, d); pl["@type"] = ["PlaceOfWorship", "Synagogue"]; pl["url"] = abs_url(path)
    if p.get("web"): pl["sameAs"] = p["web"]
    desc = T("%s: %sהרשמה לסעודות שבת, אוכל כשר בסביבה, זמני שבת%s." % (nm["he"], "כתובת, טלפון, " if p.get("addr") else "וואטסאפ, ", " ומלונות במרחק הליכה" if hs else " ומה פתוח בכל עונה"),
             "%s: %sShabbat meal sign-up, kosher food nearby, Shabbat times%s." % (nm["en"], "address, contact, " if p.get("addr") else "WhatsApp, ", " and hotels within walking distance" if hs else " and what's open each season"),
             "%s : %sinscription au Chabbat, repas casher, horaires%s." % (nm["fr"], "adresse, contact, " if p.get("addr") else "WhatsApp, ", " et hôtels à distance de marche" if hs else " et ouverture selon la saison"))
    write(path, page(path, t(title), t(desc), body, [crumbs([(t(UI["home"]), ""), (t(CHB_HUB), "chabad/"), (t(nm), path)]), pl, faq_ld(fq)]))
CHB_HUB = T("בתי חב״ד ביוון", "Chabad Houses in Greece", "Beth Habad en Grèce")
def chabad_hub():
    items = ""
    for s in CHB:
        p = chb_place(s); d = next(x for x in DESTS if x["slug"] == s); hs = HOTELS.get(s) or []
        items += (f'<article class="place"><div class="phead"><div><div class="pmeta"><span class="kind">{te(d["name"])}</span></div><h2 class="chh"><a href="{href("chabad/%s/" % s)}">{te(p["name"])}</a></h2></div>{status_badge(p["status"])}</div>'
                  + f'<p>{te(T(p["name"]["he"] + " נמצא " + CHB_WHERE[s]["he"] + ".", p["name"]["en"] + " is " + CHB_WHERE[s]["en"] + ".", p["name"]["fr"] + " se trouve " + CHB_WHERE[s]["fr"] + "."))}</p><p>{te(CHB_SIGN[s])}</p>'
                  + (f'<p class="addr" dir="ltr">{e(p["addr"])}</p>' if p.get("addr") else "")
                  + f'<div class="acts"><a class="act" href="{href("chabad/%s/" % s)}">{te(T("כל הפרטים", "Full details", "Tous les détails"))}</a>' + (f'<a class="act" href="{href("chabad/%s/" % s)}#hotels">{te(T("מלונות במרחק הליכה", "Hotels within walking distance", "Hôtels à distance de marche"))}</a>' if hs else "") + '</div></article>')
    qs = [(T("כמה בתי חב״ד יש ביוון?", "How many Chabad Houses are there in Greece?", "Combien y a-t-il de Beth Habad en Grèce ?"),
           T("בתי חב״ד שפעילים כל השנה נמצאים באתונה, בסלוניקי, ברודוס ובכרתים. במיקונוס יש בית חב״ד עונתי, ובמרוסי שבצפון אתונה יש מרכז חב״ד לנוער ולפרברים.", "Year-round Chabad Houses are in Athens, Thessaloniki, Rhodes and Crete. Mykonos has a seasonal one, and there is a Chabad youth and suburbs centre in Marousi, north Athens.", "Des Beth Habad fonctionnent toute l'année à Athènes, Thessalonique, Rhodes et en Crète. Celui de Mykonos est saisonnier, et un centre Habad pour les jeunes et la banlieue existe à Maroussi, au nord d'Athènes.")),
          (T("יש בית חב״ד בסנטוריני או בקורפו?", "Is there a Chabad House on Santorini or Corfu?", "Y a-t-il un Beth Habad à Santorin ou à Corfou ?"),
           T("לא אותר בית חב״ד קבוע בסנטוריני או בקורפו. מזמינים מראש אוכל כשר במשלוח מאתונה.", "No permanent Chabad House was found on Santorini or Corfu. Order kosher food ahead for delivery from Athens.", "Aucun Beth Habad permanent n'a été trouvé à Santorin ni à Corfou. Commandez à l'avance une livraison casher depuis Athènes.")),
          (T("צריך להירשם מראש לסעודת שבת?", "Do you need to sign up in advance for a Shabbat meal?", "Faut-il s'inscrire à l'avance au repas de Chabbat ?"),
           T("כן, בכל בתי חב״ד ביוון נרשמים או מתאמים מראש. בעמוד של כל בית חב״ד מופיעה הדרך להירשם.", "Yes, at every Chabad House in Greece you sign up or arrange it in advance. Each page shows how.", "Oui, dans tous les Beth Habad de Grèce on s'inscrit ou on s'organise à l'avance. Chaque page explique comment."))]
    fq = [(t(a), t(b)) for a, b in qs]
    body = f"""{crumb_html([(t(UI['home']), ''), (t(CHB_HUB), 'chabad/')])}
<div class="wrap article"><h1>{te(CHB_HUB)} 2027</h1><p class="lead">{te(T("ביוון יש בתי חב״ד באתונה, בסלוניקי, ברודוס ובכרתים, ובית חב״ד עונתי במיקונוס. כאן נמצאים הכתובות, הדרך להירשם לסעודת שבת והמלונות שבמרחק הליכה.", "Greece has Chabad Houses in Athens, Thessaloniki, Rhodes and Crete, and a seasonal one on Mykonos. Here are the addresses, how to sign up for a Shabbat meal, and hotels within walking distance.", "La Grèce compte des Beth Habad à Athènes, Thessalonique, Rhodes et en Crète, et un Beth Habad saisonnier à Mykonos. Voici les adresses, l'inscription au repas de Chabbat et les hôtels à distance de marche."))}</p>
<div class="plist">{items}</div>
<section class="psec faqs-in" aria-labelledby="hb-fq"><h2 id="hb-fq">{te(T("שאלות נפוצות", "FAQ", "Questions fréquentes"))}</h2>{faq_html(fq)}</section></div>"""
    il = {"@context": "https://schema.org", "@type": "ItemList", "name": t(CHB_HUB), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t(chb_name(s)), "url": abs_url("chabad/%s/" % s)} for i, s in enumerate(CHB)]}
    write("chabad/", page("chabad/", t(T("בתי חב״ד ביוון 2027: כתובות, שבת ומלונות", "Chabad Houses in Greece 2027: addresses, Shabbat, hotels", "Beth Habad en Grèce 2027 : adresses, Chabbat, hôtels")),
        t(T("כל בתי חב״ד ביוון: אתונה, סלוניקי, רודוס, כרתים ומיקונוס. כתובות, הרשמה לסעודות שבת ומלונות במרחק הליכה.", "Every Chabad House in Greece: Athens, Thessaloniki, Rhodes, Crete and Mykonos. Addresses, Shabbat meal sign-up and hotels within walking distance.", "Tous les Beth Habad de Grèce : Athènes, Thessalonique, Rhodes, Crète et Mykonos. Adresses, inscription au Chabbat et hôtels à distance de marche.")), body,
        [crumbs([(t(UI["home"]), ""), (t(CHB_HUB), "chabad/")]), il, faq_ld(fq)]))

def pesach_card(x):
    dest, hotel, org, where, sup, dates, st, url = x
    return (f'<article class="place"><div class="phead"><div><div class="pmeta"><span class="kind">{te(where)}</span><span class="kind">{e(org)}</span></div><h3>{e(hotel)}</h3></div>'
            + status_badge(st) + f'</div><p class="lvl">{te(sup)}</p>' + (f'<p class="hrs">{e(dates)}</p>' if dates else '')
            + (f'<p class="src"><a href="{e(url)}" {EXT}>{te(T("לפרסום של המארגן", "Organiser listing", "Annonce de l’organisateur"))}</a> · {te(UI["checked"])} {fmt_date(UPD)}</p>' if url else f'<p class="src">{te(T("לא מצאנו פרסום רשמי של המארגן. מבררים ישירות מולו לפני הזמנה.", "We found no official listing by the organiser. Check directly with them before booking.", "Aucune annonce officielle de l’organisateur trouvée. Vérifiez directement avec lui avant de réserver."))}</p>') + '</article>')

def article(path, title, desc, inner, active="", extra_ld=None):
    body = crumb_html([(t(UI["home"]), ""), (title, path)]) + f'<article class="wrap prose"><h1>{e(title)}</h1>{inner}</article>'
    ld = [crumbs([(t(UI["home"]), ""), (title, path)]), {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": L,
          "dateModified": UPD, "author": {"@type": "Organization", "name": "GreeKosher"}, "publisher": {"@type": "Organization", "name": "GreeKosher", "logo": {"@type": "ImageObject", "url": URL + "/assets/img/greekosher-logo.png"}}}] + (extra_ld or [])
    write(path, page(path, title, desc, body, ld, active=path))

def heritage_page():
    inner = '<p class="lead">%s</p>' % te(T("קהילות יהודיות חיו ביוון יותר מאלפיים שנה: רומניוטים מימי קדם, ספרדים שהגיעו אחרי גירוש ספרד, ויהודי איטליה באיים. רובן נחרבו בשואה, אבל בתי הכנסת, המוזיאונים והרבעים היהודיים פתוחים למבקרים. כאן מרוכזים האתרים המרכזיים.",
        "Jewish communities lived in Greece for over two thousand years - ancient Romaniotes, Sephardim who arrived after the Spanish expulsion, and Italian Jews on the islands. Most were destroyed in the Holocaust, but synagogues, museums and Jewish quarters are open to visitors. Here are the main sites.",
        "Des communautés juives ont vécu en Grèce pendant plus de deux mille ans - Romaniotes antiques, séfarades arrivés après l'expulsion d'Espagne, Juifs italiens dans les îles. La plupart ont été détruites pendant la Shoah, mais synagogues, musées et quartiers juifs se visitent. Voici les principaux sites."))
    for d in DESTS:
        hs = [h for h in HERITAGE if h["dest"] == d["slug"]]
        if not hs: continue
        inner += '<h2><a href="%s">%s</a></h2><div class="plist">' % (href("d/%s/" % d["slug"]), te(d["name"]))
        for h in hs:
            inner += f'<article class="place"><h3>{te(h["name"])}</h3><p>{te(h["text"])}</p>' + (f'<p class="hrs"><b>{te(UI["hours"])}{CL().rstrip()}</b> {te(h["hours"])}</p>' if h.get("hours") else "") + f'<p class="addr" dir="ltr">{e(h["addr"])}</p><div class="acts"><a class="act" href="{e(gmaps(h["addr"]))}" {EXT}>{te(UI["map"])}</a></div><p class="src"><a href="{e(h["src"])}" {EXT}>{te(UI["source"])}</a> · {te(UI["checked"])} {fmt_date(UPD)}</p></article>'
        inner += "</div>"
        row = [aff_btn(klook(d["name"]["en"] + " walking tour"), T("סיורים מודרכים ב%s" % d["name"]["he"], "Guided tours in %s" % d["name"]["en"], "Visites guidées à %s" % d["name"]["fr"]))]
        if chabad_of(d["slug"]):
            u, af = book_url("near", d["slug"]); row.append(aff_btn(u, T("לינה ליד בית חב״ד", "Stay near Chabad", "Dormir près du Beth Habad"), af))
        inner += '<div class="bookrow"><span class="bk">%s</span>%s</div>' % (te(T("להזמין:", "Book:", "Réserver :")), "".join(row))
    inner += '<h2>%s</h2><p>%s</p>' % (te(T("עוד קהילות", "More communities", "Autres communautés")), te(T("ביואנינה (Ioannina) פועל בית הכנסת הרומניוטי קהל קדוש ישן, מהעתיקים ביוון. בלריסה, בוולוס, בחלקיס ובקוואלה יש קהילות קטנות ובתי כנסת. לפני ביקור יוצרים קשר עם הקהילה.", "Ioannina has the Romaniote Kehila Kedosha Yashan synagogue, one of Greece's oldest. Larissa, Volos, Chalkida and Kavala have small communities and synagogues - contact the community before visiting.", "Ioannina possède la synagogue romaniote Kehila Kedosha Yashan, l'une des plus anciennes de Grèce. Larissa, Volos, Chalcis et Kavala ont de petites communautés et synagogues - contactez la communauté avant de venir.")))
    hq = [(T("איך מבקרים בבית הכנסת באתונה?", "How do I visit the synagogue in Athens?", "Comment visiter la synagogue d'Athènes ?"),
           T("בית הכנסת בית שלום, המרכזי בקהילה היהודית של אתונה, נמצא ברחוב Melidoni 5 בשכונת טיסיו (Thissio). לביקור מביאים דרכון, וכדאי ליצור קשר עם הקהילה לפני שמגיעים.", "Beth Shalom, the main synagogue of the Athens Jewish community, is at Melidoni 5 in Thissio. Bring your passport, and contact the community before you go.", "Beth Shalom, la synagogue principale de la communauté juive d'Athènes, se trouve au 5 rue Melidoni, à Thissio. Munissez-vous de votre passeport et contactez la communauté avant la visite.")),
          (T("מתי פתוח המוזיאון היהודי של סלוניקי?", "When is the Jewish Museum of Thessaloniki open?", "Quand le Musée juif de Thessalonique est-il ouvert ?"),
           T("בחורף (נובמבר-מרץ): יום ראשון 10:00-14:00, שני עד שישי 9:00-14:00, וברביעי גם 17:00-20:00. בשאר השנה בודקים שעות מול המוזיאון לפני שמגיעים.", "In winter (November-March): Sunday 10:00-14:00, Monday to Friday 9:00-14:00, and Wednesday also 17:00-20:00. The rest of the year, check the hours with the museum before you go.", "En hiver (novembre-mars) : dimanche 10h-14h, du lundi au vendredi 9h-14h, et le mercredi aussi 17h-20h. Le reste de l'année, vérifiez les horaires auprès du musée.")),
          (T("כמה עולה להיכנס לבית הכנסת קהל שלום ברודוס?", "How much is entry to the Kahal Shalom Synagogue in Rhodes?", "Combien coûte l'entrée à la synagogue Kahal Shalom de Rhodes ?"),
           T("6 אירו, וילדים עד גיל 12 נכנסים חינם. המוזיאון היהודי של רודוס צמוד לבית הכנסת. סגור בשבת ובחגים.", "€6, and children under 12 enter free. The Jewish Museum of Rhodes adjoins the synagogue. Closed on Shabbat and holidays.", "6 €, gratuit pour les moins de 12 ans. Le Musée juif de Rhodes est attenant à la synagogue. Fermé le Chabbat et les jours de fête."))]
    hqs = [(t(q), t(a)) for q, a in hq]
    inner += '<h2>%s</h2>%s' % (te(T("שאלות נפוצות", "FAQ", "Questions fréquentes")), faq_html(hqs))
    article("heritage/", t(T("מורשת יהודית ביוון: יהדות אתונה, סלוניקי ורודוס", "Jewish heritage in Greece: Athens, Thessaloniki, Rhodes", "Patrimoine juif en Grèce : Athènes, Salonique, Rhodes")), t(T("בתי כנסת, מוזיאונים ורבעים יהודיים ביוון: סלוניקי, אתונה, רודוס, חאניה וקורפו - כתובות, שעות ביקור ומה לראות.", "Synagogues, museums and Jewish quarters in Greece - Thessaloniki, Athens, Rhodes, Chania and Corfu: addresses, opening hours and what to see.", "Synagogues, musées et quartiers juifs en Grèce - Thessalonique, Athènes, Rhodes, La Canée et Corfou : adresses, horaires et visites.")), inner, extra_ld=[faq_ld(hqs)])

def info_page():
    inner = '<p class="lead">%s</p>' % te(T("כל מה שכדאי לדעת לפני שטסים ליוון: כניסה, כסף, חשמל, טיסות ומעבורות, ואיך מסתדרים עם אוכל כשר בדרכים.", "Everything to know before flying to Greece: entry, money, power, flights and ferries, and managing kosher food on the go.", "Tout savoir avant de partir en Grèce : entrée, argent, électricité, vols et ferries, et manger casher en route."))
    INFO_BOOK = {"Flights and ferries": [(flights("ATH"), T("טיסות לאתונה", "Flights to Athens", "Vols pour Athènes")), (kiwitaxi(), T("הסעה מהשדה", "Airport transfer", "Transfert aéroport"))],
                 "Useful numbers": [(yesim(), T("eSIM ליוון", "eSIM for Greece", "eSIM pour la Grèce"))]}
    for h, ps in INFO:
        inner += "<h2>%s</h2>" % te(h) + "".join("<p>%s</p>" % te(x) for x in ps)
        if h["en"] in INFO_BOOK:
            inner += '<div class="bookrow"><span class="bk">%s</span>%s</div>' % (te(T("להזמין:", "Book:", "Réserver :")), "".join(aff_btn(u, lb) for u, lb in INFO_BOOK[h["en"]]))
    inner += '<p class="small">%s %s · %s <a href="%s">%s</a></p>' % (te(T("עודכן:", "Updated:", "Mis à jour :")), fmt_date(UPD), te(UI["sponsored"]), href("disclosure/"), te(T("גילוי נאות", "Disclosure", "Transparence")))
    qs = [(t(h), t(ps[0])) for h, ps in INFO[:3]]
    article("info/", t(T("מידע למטייל ביוון", "Greece travel essentials", "Infos pratiques Grèce")), t(T("מידע מעשי לטיסה ליוון: כניסה בלי ויזה, EES ו-ETIAS, אירו, שקעי חשמל, טיסות ומעבורות לאיים, ואוכל כשר בדרכים.", "Practical info for Greece: visa-free entry, EES and ETIAS, euro, plugs, flights and island ferries, and kosher food on the go.", "Infos pratiques pour la Grèce : entrée sans visa, EES et ETIAS, euro, prises, vols et ferries, et manger casher en route.")), inner, extra_ld=[faq_ld(qs)])

def kashrut_page():
    inner = '<p class="lead">%s</p>' % te(T("מה ההבדל בין כשר לכשר למהדרין, מה זה \"בישול ישראל לפי הרמ״א\", ומי משגיח ביוון - מדריך קצר למונחים שתפגשו באתר ובתעודות.", "What's the difference between kosher and mehadrin, what \"bishul Yisrael (Rema)\" means, and who supervises in Greece - a short guide to the terms you'll meet on the site and on certificates.", "Différence entre casher et mehadrin, sens de « bichoul Israël (Rema) », qui surveille en Grèce - un petit guide des termes du site et des certificats."))
    inner += "".join('<section class="term"><h2>%s</h2><p>%s</p></section>' % (te(h), te(x)) for h, x in KASHRUT)
    inner += '<p class="small">%s</p>' % te(T("ההסברים כלליים ואינם פסק הלכה. בשאלה הלכתית פונים לרב.", "These explanations are general, not halachic rulings. For a halachic question, ask a rabbi.", "Ces explications sont générales et ne constituent pas une décision halakhique. Pour une question halakhique, consultez un rabbin."))
    article("kashrut/", t(T("מונחי כשרות - מדריך", "Kashrut terms explained", "Les termes de cacherout")), t(T("מהדרין, גלאט, חלק בית יוסף, בישול ישראל, חלב ישראל ופת ישראל, קטניות ושרויה - ומי משגיח על המקומות הכשרים ביוון.", "Mehadrin, glatt, Chalak Beit Yosef, bishul Yisrael, chalav and pat Yisrael, kitniyot and gebrokts - and who supervises kosher places in Greece.", "Mehadrin, glatt, 'Halak Beth Yossef, bichoul Israël, 'halav et pat Israël, kitniyot et chrouya - et qui surveille les lieux casher en Grèce.")), inner)

def post_card(p, hl="h3"):
    return (f'<a class="post" href="{href("blog/%s/" % p["slug"])}"><div class="pimg"><img src="{post_img(p)[0]}" srcset="{small(post_img(p)[0])} 480w, {small(post_img(p)[0], 720)} 720w, {post_img(p)[0]} 960w" sizes="(max-width:650px) 92vw, 380px" alt="{post_img(p)[1]}" width="960" height="589" loading="lazy"></div>'
            f'<div class="pbody"><time datetime="{p["date"]}">{fmt_date(p["date"])}</time><{hl}>{te(p["title"])}</{hl}><p>{te(p["desc"])}</p></div></a>')
def render_blocks(blocks):
    h, toc, faqs, words, n = "", "", [], 0, 0
    def W(x):
        nonlocal words
        words += len(t(x).split())
    for kind, v in blocks:
        if kind == "h2":
            n += 1; W(v)
            h += '<h2 id="s%d">%s</h2>' % (n, te(v)); toc += '<li><a href="#s%d">%s</a></li>' % (n, te(v))
        elif kind == "h3": W(v); h += "<h3>%s</h3>" % te(v)
        elif kind == "p": W(v); h += "<p>%s</p>" % te(v)
        elif kind in ("ul", "ol"):
            for x in v: W(x)
            h += '<%s class="%s">%s</%s>' % (kind, "todo" if kind == "ul" else "steps", "".join("<li>%s</li>" % te(x) for x in v), kind)
        elif kind == "tip": W(v); h += '<aside class="tipbox">%s<p>%s</p></aside>' % (icon("o-attraction"), te(v))
        elif kind == "warn": W(v); h += '<aside class="tipbox warnbox"><span class="ic" aria-hidden="true">!</span><p>%s</p></aside>' % te(v)
        elif kind == "box":
            title, facts = v
            for x in facts: W(x)
            h += '<aside class="glance"><strong>%s</strong><ul>%s</ul></aside>' % (te(title), "".join("<li>%s</li>" % te(x) for x in facts))
        elif kind == "table":
            head, rows = v
            for r in rows:
                for c in r: W(c)
            h += '<div class="tscroll" tabindex="0" role="region" aria-label="' + te(T("טבלה", "Table", "Tableau")) + '"><table class="ptable"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                "".join("<th scope=\"col\">%s</th>" % te(c) for c in head),
                "".join("<tr>%s</tr>" % "".join(("<th scope=\"row\">%s</th>" if i == 0 else "<td>%s</td>") % te(c) for i, c in enumerate(r)) for r in rows))
        elif kind == "photo":
            ph = BLOG_PHOTOS[v] if isinstance(v, str) else PHOTOS[v[0]][v[1]]
            h += ('<figure class="pphoto">%s<figcaption>%s · <a href="%s" %s>%s</a> · %s%s</figcaption></figure>'
                  % (pimg(ph, "(max-width:900px) 92vw, 860px"), te(ph["alt"]), e(ph["src"]), EXT,
                     e(ph["by"] if ph["by"] != "Public domain" else t(T("מחבר לא ידוע", "Unknown author", "Auteur inconnu"))), lic_link(ph["lic"]), resized(ph)))
        elif kind == "faq":
            n += 1
            qs = [(t(q), t(a)) for q, a in v]
            for q, a in v: W(q); W(a)
            faqs += qs
            lbl = T("שאלות נפוצות", "FAQ", "Questions fréquentes")
            h += '<h2 id="s%d">%s</h2>%s' % (n, te(lbl), faq_html(qs)); toc += '<li><a href="#s%d">%s</a></li>' % (n, te(lbl))
        elif kind == "book":
            h += '<div class="bookrow"><span class="bk">%s</span>%s</div>' % (te(T("להזמין:", "Book:", "Réserver :")), "".join(aff_btn(*book_url(k, a)[:1], lbl, book_url(k, a)[1]) for lbl, k, a in v))
        elif kind == "src": h += '<p class="src">%s <a href="%s" %s>%s</a></p>' % (te(v[0]), e(v[2]), EXT, te(v[1]))
        elif kind == "links":
            v = [(n_, u[L] if isinstance(u, dict) else u) for n_, u in v]  # u יכול להיות מילון לפי שפה, כשהעמוד קיים רק בעברית
            h += '<nav class="pills related" aria-label="%s">%s</nav>' % (te(T("קישורים", "Links", "Liens")), "".join('<a class="pill" href="%s"%s>%s</a>' % (e(u) if u.startswith("http") else href(u), " " + EXT if u.startswith("http") else "", te(n_)) for n_, u in v))
    return h, toc, faqs, words

BLOG_IMG = {  # איור ייחודי לכל כתבה: (קובץ, alt)
    "shabbat-in-athens": ("shabbat-on-greek-islands-candles-challah", T("איור: נרות שבת, חלות ויין במרפסת באי יווני בשקיעה", "Illustration: Shabbat candles, challah and wine on a Greek island balcony at sunset", "Illustration : bougies de Chabbat, 'hallot et vin sur un balcon d'une île grecque au coucher du soleil")),
    "kosher-hotels-greece": ("kosher-food-santorini-caldera-terrace", T("איור: מרפסת עם מטבחון מול הקלדרה בסנטוריני, עם סל מצרכים ופירות", "Illustration: a terrace with a kitchenette facing the Santorini caldera, with a basket of groceries and fruit", "Illustration : une terrasse avec kitchenette face à la caldeira de Santorin, avec un panier de courses et de fruits")),
    "kosher-cheese-milk-greece": ("greek-market-kosher-shopping", T("איור: דוכן פירות וירקות בשכונה יוונית עם סל קניות", "Illustration: a fruit and vegetable stall in a Greek neighbourhood with a shopping basket", "Illustration : étal de fruits et légumes dans un quartier grec avec un panier")),
    "athens-3-days-kosher": ("kosher-restaurants-athens-psiri-acropolis", T("איור: סמטה בשכונת פסירי באתונה עם שולחנות של מסעדה והאקרופוליס ברקע", "Illustration: a lane in Athens' Psiri neighbourhood with restaurant tables and the Acropolis behind", "Illustration : une ruelle du quartier de Psiri à Athènes avec des tables de restaurant et l'Acropole en arrière-plan")),
    "week-in-greece-kosher": ("kosher-week-in-greece-athens-crete", T("איור: מבט מאתונה והאקרופוליס אל הנמל של חאניה בכרתים, עם מפת יוון וקפה", "Illustration: from Athens and the Acropolis to Chania harbour in Crete, with a map of Greece and coffee", "Illustration : d'Athènes et l'Acropole au port de La Canée en Crète, avec une carte de la Grèce et un café")),
    "shabbat-on-greek-islands": ("shabbat-on-greek-islands-candles-challah", T("איור: נרות שבת, חלות ויין במרפסת באי יווני בשקיעה", "Illustration: Shabbat candles, challah and wine on a Greek island balcony at sunset", "Illustration : bougies de Chabbat, 'hallot et vin sur un balcon d'une île grecque au coucher du soleil")),
    "jewish-rhodes-walk": ("jewish-quarter-rhodes-old-town", T("איור: סמטה ברובע היהודי בעיר העתיקה של רודוס ומזרקת סוסוני הים", "Illustration: a lane in the Jewish quarter of Rhodes Old Town and the seahorse fountain", "Illustration : ruelle du quartier juif de la vieille ville de Rhodes et la fontaine aux hippocampes")),
    "thessaloniki-jerusalem-of-the-balkans": ("thessaloniki-market-white-tower", T("איור: שוק מקורה בסלוניקי ומבט אל המגדל הלבן", "Illustration: a covered market in Thessaloniki looking out to the White Tower", "Illustration : marché couvert de Thessalonique avec vue sur la Tour Blanche")),
    "mykonos-or-santorini-kosher": ("mykonos-or-santorini-windmills-blue-domes", T("איור: טחנות הרוח של מיקונוס מול הכיפות הכחולות של סנטוריני", "Illustration: the windmills of Mykonos facing the blue domes of Santorini", "Illustration : les moulins de Mykonos face aux coupoles bleues de Santorin")),
    "pesach-2027-greece": ("pesach-seder-greece-terrace", T("איור: שולחן סדר פסח עם מצות וקערת סדר במרפסת מול הים בכרתים", "Illustration: a Passover seder table with matzot and a seder plate on a terrace above the sea in Crete", "Illustration : table du Séder avec matsot et plateau sur une terrasse face à la mer en Crète")),
    "kosher-crete-5-days": ("crete-road-trip-spinalonga", T("איור: כביש בין מטעי זיתים בכרתים ומבט אל ספינלונגה", "Illustration: a road through Cretan olive groves looking out to Spinalonga", "Illustration : route entre les oliviers de Crète avec vue sur Spinalonga")),
    "kosher-supermarket-greece": ("greek-market-kosher-shopping", T("איור: דוכן פירות וירקות בשכונה יוונית עם סל קניות", "Illustration: a fruit and vegetable stall in a Greek neighbourhood with a shopping basket", "Illustration : étal de fruits et légumes dans un quartier grec avec un panier")),
    "winter-in-greece-kosher": ("winter-greece-arachova-delphi-snow", T("איור: הכפר אראחובה מושלג, הר פרנסוס ודלפי בערפל", "Illustration: snowy Arachova village, Mount Parnassus and Delphi in the mist", "Illustration : le village enneigé d'Arachova, le Parnasse et Delphes dans la brume")),
    "kosher-restaurants-greece": ("kosher-restaurants-greece-taverna-table", T("איור: שולחן ארוך בטברנה יוונית ליד הים, עם חלות, סלטים ויין כשר", "Illustration: a long table at a Greek seaside taverna with challah, salads and kosher wine", "Illustration : une longue table de taverne grecque au bord de la mer, avec 'hallot, salades et vin casher")),
    "kosher-restaurants-rhodes": ("kosher-restaurant-rhodes-ixia-sea", T("איור: מרפסת מסעדה מול הים באיקסיה שברודוס, עם חומות העיר העתיקה באופק", "Illustration: a restaurant terrace facing the sea in Ixia, Rhodes, with the Old Town walls on the horizon", "Illustration : une terrasse de restaurant face à la mer à Ixia, Rhodes, avec les remparts de la vieille ville à l'horizon")),
    "kosher-restaurants-athens": ("kosher-restaurants-athens-psiri-acropolis", T("איור: סמטה בשכונת פסירי באתונה עם שולחנות של מסעדה והאקרופוליס ברקע", "Illustration: a lane in Athens' Psiri neighbourhood with restaurant tables and the Acropolis behind", "Illustration : une ruelle du quartier de Psiri à Athènes avec des tables de restaurant et l'Acropole en arrière-plan")),
    "kosher-food-mykonos": ("kosher-food-mykonos-delivery-windmills", T("איור: מגש ארוחת ערב במרפסת מלון במיקונוס מול טחנות הרוח בשקיעה", "Illustration: a dinner tray on a Mykonos hotel terrace facing the windmills at sunset", "Illustration : un plateau-repas sur la terrasse d'un hôtel de Mykonos face aux moulins au coucher du soleil")),
    "kosher-food-crete": ("kosher-taverna-crete-hersonissos", T("איור: טברנה כרתית בנמל חרסוניסוס עם צלחות של דגים, סלטים וזיתים", "Illustration: a Cretan taverna on Hersonissos harbour with plates of fish, salads and olives", "Illustration : une taverne crétoise sur le port d'Hersonissos avec poissons, salades et olives")),
    "kosher-food-thessaloniki": ("kosher-food-thessaloniki-port-white-tower", T("איור: שולחן מסעדה מול נמל סלוניקי והמגדל הלבן בשקיעה", "Illustration: a restaurant table facing Thessaloniki port and the White Tower at sunset", "Illustration : une table de restaurant face au port de Thessalonique et à la Tour Blanche au coucher du soleil")),
    "kosher-food-santorini": ("kosher-food-santorini-caldera-terrace", T("איור: מרפסת עם מטבחון מול הקלדרה בסנטוריני, עם סל מצרכים ופירות", "Illustration: a terrace with a kitchenette facing the Santorini caldera, with a basket of groceries and fruit", "Illustration : une terrasse avec kitchenette face à la caldeira de Santorin, avec un panier de courses et de fruits")),
}
def post_img(p, big=False):
    if p["slug"] in BLOG_IMG and os.path.exists(os.path.join(ROOT, "src/img/blog/%s.webp" % BLOG_IMG[p["slug"]][0])):
        f, alt = BLOG_IMG[p["slug"]]
        return "%s/assets/img/blog/%s%s.webp" % (BASE, f, "" if big else "-960"), ta(alt), (1600, 982) if big else (960, 589)
    return "%s/assets/img/kosher-travel-%s-greece.webp" % (BASE, p["img"]), ill_alt(p["img"]), (960, 589)

def postkit(p):
    d = next((x for x in DESTS if x["slug"] == p.get("dest")), None)
    if not d: return ""
    return (f'<section class="postkit" aria-labelledby="pk-{p["slug"]}"><h2 id="pk-{p["slug"]}">{te(T("לתכנן את הטיול", "Plan the trip", "Préparer le voyage"))}{CL()}{te(d["name"])}</h2>{kit(d)}'
            f'<p class="small">{te(UI["sponsored"])} <a href="{href("disclosure/")}">{te(T("גילוי נאות", "Disclosure", "Transparence"))}</a></p></section>')

def hotel_strip(p):
    """שלושת המלונות הקרובים לבית חב״ד, באמצע כתבה על יעד: מי שקורא איפה אוכלים מחפש גם איפה ישנים."""
    slug = p.get("dest"); hs = sorted(HOTELS.get(slug) or [], key=lambda h: h["dist"])
    if not hs or slug not in CHB: return ""
    d = next(x for x in DESTS if x["slug"] == slug); ic = in_city(d); pick = []
    for tier in ("budget", "mid", "lux"):
        h = next((x for x in hs if x["tier"] == tier), None)
        if h: pick.append(h)
    lis = "".join('<li><span><strong><bdi dir="ltr">%s</bdi></strong><small>%s · %s</small></span><a class="hc-btn" href="%s" %s aria-label="%s">%s</a></li>' % (
        e(h["name"]), te(TIER[h["tier"]]), e(dist_label(h["dist"])), e(booking_hotel(h["slug"])), SP, e(t(T("מחירים ל-", "Prices for ", "Prix : ")) + h["name"]), te(T("מחירים", "Prices", "Prix"))) for h in sorted(pick, key=lambda h: h["dist"]))
    return (f'<section class="hstrip" aria-labelledby="hs-{slug}"><h2 id="hs-{slug}">{te(T("איפה לישון ליד האוכל הכשר " + ic["he"], "Where to stay near the kosher food " + ic["en"], "Où dormir près du casher " + ic["fr"]))}</h2><ul>{lis}</ul>'
            f'<p><a class="hs-more" href="{href("chabad/%s/" % slug)}#hotels">{te(T("כל המלונות ליד " + chb_name(slug)["he"], "All hotels near " + chb_name(slug)["en"], "Tous les hôtels près du " + chb_name(slug)["fr"]))}</a></p>'
            f'<p class="small">{te(T("קישורי שותפים דרך Stay22 ל-Booking. ההזמנה לא עולה לכם יותר.", "Affiliate links to Booking via Stay22. Booking costs you nothing extra.", "Liens affiliés vers Booking via Stay22. La réservation ne vous coûte rien de plus."))}</p></section>')
def mid_article(h, extra):
    """לפני הכותרת השלישית, כשהקורא כבר קיבל את התשובה."""
    if not extra: return h
    pos = [m.start() for m in re.finditer(r"<h2", h)]
    return h[:pos[2]] + extra + h[pos[2]:] if len(pos) > 2 else h + extra
def toc_after_box(h, toc):
    if h.startswith('<aside class="glance">'):
        i = h.index("</aside>") + len("</aside>")
        return h[:i] + toc + h[i:]
    return toc + h

def blog_pages():
    cards = "".join(post_card(p, "h2") for p in POSTS)
    body = crumb_html([(t(UI["home"]), ""), (t(T("בלוג", "Blog", "Blog")), "blog/")]) + f'<section class="wrap blogidx"><h1>{te(T("הבלוג של GreeKosher", "The GreeKosher blog", "Le blog GreeKosher"))}</h1><p class="lead">{te(T("מסלולים, מורשת יהודית וטיפים למטייל הכשר ביוון ובאיים.", "Itineraries, Jewish heritage and tips for kosher travellers in Greece and the islands.", "Itinéraires, patrimoine juif et conseils pour le voyageur casher en Grèce et dans les îles."))}</p><div class="posts">{cards}</div></section>'
    ld = [crumbs([(t(UI["home"]), ""), (t(T("בלוג", "Blog", "Blog")), "blog/")]), {"@context": "https://schema.org", "@type": "Blog", "name": "GreeKosher Blog", "url": abs_url("blog/"), "inLanguage": L,
          "blogPost": [{"@type": "BlogPosting", "headline": t(p["title"]), "url": abs_url("blog/%s/" % p["slug"]), "datePublished": p["date"]} for p in POSTS]}]
    write("blog/", page("blog/", t(T("בלוג - טיול כשר ביוון", "Blog - kosher travel in Greece", "Blog - voyager casher en Grèce")), t(T("כתבות על טיול כשר ביוון: מסלולים, שבת באיים, מורשת יהודית, פסח 2027 וקניות בסופר.", "Articles on kosher travel in Greece: itineraries, Shabbat on the islands, Jewish heritage, Pesach 2027 and supermarket shopping.", "Articles sur le voyage casher en Grèce : itinéraires, Chabbat dans les îles, patrimoine juif, Pessah 2027 et courses.")), body, ld, active="blog/"))
    for i, p in enumerate(POSTS):
        path = "blog/%s/" % p["slug"]
        html_, toc, faqs, words = render_blocks(p["blocks"])
        others = [x for x in POSTS if x["slug"] != p["slug"]][:3]
        body = (crumb_html([(t(UI["home"]), ""), (t(T("בלוג", "Blog", "Blog")), "blog/"), (t(p["title"]), path)])
                + f'<article class="wrap prose post-art"><time datetime="{p["date"]}">{fmt_date(p["date"])}</time><h1>{te(p["title"])}</h1><p class="lead">{te(p["desc"])}</p>'
                + f'<p class="pmeta">{te(T("זמן קריאה: %d דקות", "%d min read", "Lecture : %d min")) % max(3, round(words / (150 if L == "he" else 220)))} · {te(T("נבדק מול מקורות רשמיים", "Checked against official sources", "Vérifié auprès de sources officielles"))}</p>'
                + f'<figure class="pfig"><img src="{post_img(p)[0]}" srcset="{small(post_img(p)[0])} 480w, {small(post_img(p)[0], 720)} 720w, {post_img(p)[0]} 960w" + (f", {post_img(p, True)[0]} 1600w" if "/blog/" in post_img(p)[0] else "") + f" sizes="(max-width:900px) 100vw, 860px" alt="{post_img(p)[1]}" width="960" height="589" fetchpriority="high"></figure>'
                + toc_after_box(mid_article(html_, hotel_strip(p)), (f'<nav class="toc" aria-label="{te(T("בכתבה", "In this article", "Dans cet article"))}"><strong>{te(T("בכתבה", "In this article", "Dans cet article"))}</strong><ol>{toc}</ol></nav>' if toc.count("<li>") >= 4 else ""))
                + postkit(p) + '</article>'
                + f'<section class="wrap more-dests"><h2>{te(T("כתבות נוספות", "More articles", "Autres articles"))}</h2><div class="posts">{"".join(post_card(x) for x in others)}</div></section>')
        ld = [crumbs([(t(UI["home"]), ""), (t(T("בלוג", "Blog", "Blog")), "blog/"), (t(p["title"]), path)]),
              {"@context": "https://schema.org", "@type": "BlogPosting", "headline": t(p["title"]), "description": t(p["desc"]), "inLanguage": L, "datePublished": p["date"], "dateModified": max(UPD, p["date"]),
               "image": URL + post_img(p, True)[0][len(BASE):], "mainEntityOfPage": abs_url(path), "author": {"@type": "Organization", "name": "GreeKosher", "url": URL + "/"},
               "publisher": {"@type": "Organization", "name": "GreeKosher", "logo": {"@type": "ImageObject", "url": URL + "/assets/img/greekosher-logo.png"}}, "wordCount": words}]
        if faqs: ld.append(faq_ld(faqs))
        write(path, page(path, post_seo_title(p), t(p["desc"]), body, ld, og=URL + post_img(p, True)[0][len(BASE):], active="blog/"))

def shabbat_page():
    rows = "".join(f'<li><a href="{href("d/%s/" % d["slug"])}"><strong>{te(d["name"])}</strong></a> - {te(d["shabbat"])}' + (" " + aff_btn(*book_url("near", d["slug"])[:1], T("מלונות במרחק הליכה מבית חב״ד", "Hotels within walking distance of Chabad", "Hôtels à pied du Beth Habad"), book_url("near", d["slug"])[1]) if chabad_of(d["slug"]) else "") + '</li>' for d in DESTS)
    pes = "".join(pesach_card(x) for x in PESACH)
    qs = [(t(T("מתי נכנסת ויוצאת שבת ביוון?", "When does Shabbat start and end in Greece?", "Quand commence et finit Chabbat en Grèce ?")),
           t(T("זה משתנה לפי עיר ולפי עונה. בחורף הדלקת הנרות היא בסביבות 16:30-17:00 וצאת השבת כשעה אחר כך, ובקיץ הדלקת הנרות אחרי 20:00. בטבלה בראש העמוד מופיעים הזמנים של השבת הקרובה לכל יעד.", "It varies by city and season. In winter candle lighting is around 16:30-17:00 with Shabbat ending about an hour later; in summer candle lighting is after 20:00. The table at the top of this page has this coming Shabbat's times for each destination.", "Cela dépend de la ville et de la saison. L'hiver, l'allumage est vers 16h30-17h et la sortie environ une heure après ; l'été, l'allumage est après 20h. Le tableau en haut de page donne les horaires du prochain Chabbat par destination."))),
          (t(T("מתי יוצאת השבת ביוון השבוע?", "What time does Shabbat end in Greece this week?", "À quelle heure finit Chabbat en Grèce cette semaine ?")),
           t(T("צאת השבת של השבוע הקרוב מופיעה בטבלה בראש העמוד, לכל יעד בנפרד: אתונה, סלוניקי, רודוס, כרתים ומיקונוס. בחורף השבת יוצאת בערך בין 17:30 ל-18:00, ובקיץ אחרי 21:00.", "This week's Shabbat end time is in the table at the top of the page, for each destination: Athens, Thessaloniki, Rhodes, Crete and Mykonos. In winter Shabbat ends roughly between 17:30 and 18:00, and in summer after 21:00.", "L'heure de sortie de Chabbat de cette semaine figure dans le tableau en haut de la page, pour chaque destination : Athènes, Thessalonique, Rhodes, la Crète et Mykonos. En hiver, Chabbat se termine vers 17h30-18h, et en été après 21h."))),
          (t(T("איפה יש סעודות שבת ביוון?", "Where are there Shabbat meals in Greece?", "Où trouver des repas de Chabbat en Grèce ?")),
           t(T("סעודות שבת בהרשמה מראש מתקיימות בבתי חב״ד באתונה, בסלוניקי, ברודוס ובכרתים כל השנה, ובמיקונוס בעונה.", "Shabbat meals by advance registration are held at the Chabad Houses in Athens, Thessaloniki, Rhodes and Crete year-round, and in Mykonos in season.", "Des repas de Chabbat sur inscription ont lieu aux Beth Habad d'Athènes, Thessalonique, Rhodes et de Crète toute l'année, et à Mykonos en saison."))),
          (t(T("אילו תוכניות פסח כשרות יש ביוון ב-2027?", "Which kosher Pesach programmes run in Greece in 2027?", "Quels programmes de Pessah casher en Grèce en 2027 ?")),
           t(T("לפסח 2027 פורסמו תוכניות במלונות בכרתים, ברודוס, במיקונוס ובפלופונס. הרשימה המלאה עם המשגיח והתאריכים מופיעה בעמוד.", "Pesach 2027 programmes have been announced at hotels in Crete, Rhodes, Mykonos and the Peloponnese. The full list with supervisors and dates is on this page.", "Des programmes de Pessah 2027 ont été annoncés dans des hôtels en Crète, à Rhodes, à Mykonos et dans le Péloponnèse. La liste complète figure sur cette page.")))]
    inner = f"""<p class="lead">{te(T('בכל יעד מתארגנים לשבת אחרת: באתונה ובסלוניקי יש סעודות כל שבוע, במיקונוס רק בעונה, ובשאר האיים מזמינים משלוח מראש.', 'Every destination does Shabbat differently: Athens and Thessaloniki have meals every week, Mykonos only in season, and on other islands you order a delivery in advance.', 'Chaque destination vit Chabbat différemment : repas chaque semaine à Athènes et Thessalonique, seulement en saison à Mykonos, et livraison à commander à l’avance ailleurs.'))}</p>
<h2>{te(T('זמני השבת הקרובה', 'This coming Shabbat', 'Chabbat qui vient'))}</h2>
<div class="ztablew" tabindex="0" role="region" aria-label="{te(T('טבלת זמני שבת', 'Shabbat times table', 'Tableau des horaires de Chabbat'))}"><table class="ztable"><thead><tr><th>{te(T('יעד', 'Destination', 'Destination'))}</th><th>{te(T('הדלקת נרות', 'Candle lighting', 'Allumage'))}</th><th>{te(T('צאת השבת', 'Shabbat ends', 'Fin de Chabbat'))}</th><th>{te(T('אימות', 'Verify', 'Vérifier'))}</th></tr></thead><tbody>{"".join('<tr data-lat="%s" data-lon="%s" data-lang="%s"><th scope="row"><a href="%s">%s</a></th><td class="zin">-</td><td class="zout">-</td><td><a href="%s" target="_blank" rel="noopener">Chabad.org</a></td></tr>' % (d["lat"], d["lon"], L, href("d/%s/" % d["slug"]), te(d["name"]), zlink(d["slug"])) for d in DESTS if d["slug"] != "islands")}</tbody></table></div>
<p class="small">{te(ZNOTE)} {te(T('בכרתים הזמנים להרקליון (Heraklion); בחאניה (Chania) מאוחר בכ-4 דקות.', 'Crete times are for Heraklion; Chania is about 4 minutes later.', 'Les horaires de Crète sont ceux d’Héraklion ; La Canée est environ 4 minutes plus tard.'))}</p>
<h2>{te(T('שבת לפי יעד', 'Shabbat by destination', 'Chabbat par destination'))}</h2><ul class="bylist">{rows}</ul>
{shabbat_band().replace('class="wrap guideBand"', 'class="guideBand"')}
<h2 id="pesach">{te(T('פסח 2027 ביוון', 'Pesach 2027 in Greece', 'Pessah 2027 en Grèce'))}</h2>
<p>{te(T('תוכניות פסח שפורסמו לפסח 2027 (20-30 באפריל). מופיעות רק תוכניות שהמארגן עצמו פרסם. לפני שסוגרים, כדאי לבקש מהמארגן את פרטי ההשגחה בכתב.', 'Programmes announced for Pesach 2027 (20-30 April). Only programmes published by the organiser are listed. Before booking, ask the organiser for supervision details in writing.', 'Programmes annoncés pour Pessah 2027 (20-30 avril). Seuls les programmes publiés par l’organisateur figurent ici. Avant de réserver, demandez les détails de surveillance par écrit.'))}</p>
<div class="plist">{pes}</div>
<h2>{te(T('שאלות נפוצות', 'FAQ', 'Questions fréquentes'))}</h2>{faq_html(qs)}"""
    article("shabbat/", t(T("זמני שבת ביוון: כניסת ויציאת שבת, סעודות ופסח", "Shabbat times in Greece: candle lighting, Havdalah, meals and Pesach", "Horaires de Chabbat en Grèce : allumage, sortie, repas et Pessah")), t(T("זמני כניסת ויציאת שבת השבוע באתונה, סלוניקי, רודוס, כרתים ומיקונוס, סעודות שבת בבתי חב״ד ביוון, טיפים ללינה בשבת ורשימת תוכניות פסח 2027 במלונות כשרים בכרתים, ברודוס, במיקונוס ובפלופונס.", "Shabbat meals at Chabad Houses in Greece, tips for staying over Shabbat, and the list of kosher Pesach 2027 hotel programmes in Crete, Rhodes, Mykonos and the Peloponnese.", "Repas de Chabbat dans les Beth Habad de Grèce, conseils de logement et liste des programmes de Pessah 2027 casher en Crète, à Rhodes, à Mykonos et dans le Péloponnèse.")), inner, extra_ld=[faq_ld(qs)])

def products_page():
    sm = "".join('<a class="pill" href="%s" %s>%s</a>' % (e(u), EXT, e(n)) for n, u in SUPERMARKETS)
    inner = f"""<p class="lead">{te(T('אין ביוון סופרמרקט כשר, אבל ברשתות הגדולות יש לא מעט מוצרים כשרים. חב״ד יוון מפרסמת רשימה של מוצרים שנבדקו, וכדאי לקנות לפיה.', "Greece has no kosher supermarket, but the big chains carry plenty of kosher products. Chabad of Greece publishes a list of checked products - shop by it.", "La Grèce n’a pas de supermarché casher, mais les grandes chaînes ont beaucoup de produits casher. Chabad Grèce publie une liste de produits vérifiés - faites vos courses avec."))}</p>
<p><a class="solid" href="{KOSHER_LIST}" {EXT}>{te(T('לרשימת המוצרים של חב״ד יוון', 'Chabad of Greece products list', 'Liste de produits de Chabad Grèce'))}</a></p>
<h2>{te(T('איפה קונים', 'Where to shop', 'Où acheter'))}</h2>
<p>{te(T('הרבה מהמוצרים ברשימה נמצאים ברשתות AB Vassilopoulos ו-Sklavenitis. המלאי משתנה בין סניפים, והסניף עצמו אינו תחת השגחה.', 'Many products on the list are found at AB Vassilopoulos and Sklavenitis. Stock varies by branch, and the store itself is not under supervision.', 'Beaucoup de produits de la liste se trouvent chez AB Vassilopoulos et Sklavenitis. Le stock varie selon les magasins, qui ne sont pas eux-mêmes sous surveillance.'))}</p><div class="pills">{sm}</div>
<h2>{te(T('איך קוראים את הרשימה', 'How to read the list', 'Comment lire la liste'))}</h2>
<ul class="todo">
<li>{te(T('מוצר כשר רק כשמופיע עליו הסמל, המקור או הקוד שברשימה. מוצר אחר של אותה חברה לא נחשב כשר.', 'A product is only kosher when it carries the symbol, origin or code on the list. Other products from the same company are not covered.', 'Un produit n’est casher que s’il porte le symbole, l’origine ou le code de la liste. Les autres produits de la même marque ne sont pas couverts.'))}</li>
<li>{te(T('מוצרים מסומנים (D) מכילים חלב ואינם חלב ישראל.', 'Products marked (D) contain milk and are not chalav Yisrael.', 'Les produits marqués (D) contiennent du lait et ne sont pas ’halav Israël.'))}</li>
<li>{te(T('המוצרים כשרים כל השנה, אבל לא לפסח, אלא אם צוין אחרת.', 'Products are kosher year-round but not for Pesach unless stated.', 'Les produits sont casher toute l’année mais pas pour Pessah, sauf mention contraire.'))}</li>
<li>{te(T('רכיבים משתנים - בודקים את האריזה בכל פעם.', 'Ingredients change - check the packaging every time.', 'Les ingrédients changent - vérifiez l’emballage à chaque fois.'))}</li>
</ul>
<h2>{te(T('מכולות כשרות', 'Kosher groceries', 'Épiceries casher'))}</h2>
<div class="plist">{"".join(place_card(p, True) for p in PLACES if p["cat"] == "shop")}</div>
<h2>{te(T('מתכננים טיול לאתונה?', 'Planning a trip to Athens?', 'Vous préparez un voyage à Athènes ?'))}</h2>
<p>{te(T('הכול במקום אחד: טיסה, לינה במרחק הליכה מבית חב״ד, הסעה מהשדה ו-eSIM. חלק מהקישורים הם קישורי שותפים, בלי תוספת מחיר עבורכם.', 'Everything in one place: flights, a stay within walking distance of Chabad, an airport transfer and an eSIM. Some links are affiliate links, at no extra cost to you.', 'Tout au même endroit : vols, hébergement à distance de marche du Beth Habad, transfert aéroport et eSIM. Certains liens sont affiliés, sans surcoût pour vous.'))}</p>
{kit(next(d for d in DESTS if d["slug"] == "athens"))}"""
    article("products/", t(T("מוצרים כשרים בסופר ביוון", "Kosher products in Greek supermarkets", "Produits casher dans les supermarchés grecs")),
            t(T("איך קונים כשר בסופרמרקט ביוון: רשימת המוצרים של חב״ד יוון, רשתות AB ו-Sklavenitis, ומכולות כשרות באתונה, בסלוניקי ובכרתים.", "How to buy kosher in Greek supermarkets: the Chabad of Greece products list, AB and Sklavenitis, and kosher groceries in Athens, Thessaloniki and Crete.", "Acheter casher au supermarché en Grèce : la liste de Chabad Grèce, AB et Sklavenitis, et les épiceries casher d’Athènes, Thessalonique et de Crète.")), inner)

def how_page():
    inner = f"""<p class="lead">{te(T('מטייל ששומר כשרות צריך לדעת על מה הוא סומך. לכן כל מקום באתר מגיע עם מקור, גוף משגיח ותאריך בדיקה.', 'A kosher-keeping traveller needs to know what they can rely on. So every place on the site comes with a source, a supervisor and a check date.', 'Un voyageur qui mange casher doit savoir sur quoi il s’appuie. Chaque lieu du site a donc une source, une surveillance et une date de vérification.'))}</p>
<h2>{te(T('שלושה סימונים', 'Three labels', 'Trois mentions'))}</h2><ul class="legend">{legend()}</ul>
<h2>{te(T('על מה כל רשומה מבוססת', 'What each listing rests on', 'Sur quoi repose chaque fiche'))}</h2>
<p>{te(T('בכל כרטיס כתוב מי פרסם את המידע. ההבדל חשוב: עסק שמצהיר על עצמו הוא לא אותו דבר כמו הגוף שמשגיח עליו.', 'Every card says who published the information. The difference matters: a business describing itself is not the same as the body that supervises it.', 'Chaque fiche indique qui a publié l’information. La différence compte : un établissement qui se décrit n’est pas l’organisme qui le surveille.'))}</p>
<ul class="todo">{"".join("<li><b>%s</b></li>" % te(BASIS[k]) for k in ["sup", "own", "chabad", "self"])}</ul>
<p>{te(T('הכתובת, השעות והשירותים בכרטיס לקוחים מהמקור המקושר, אלא אם כתוב אחרת. רמת כשרות ושם משגיח מופיעים רק כשהמקור מציין אותם. כשנמצאה תעודה, כתוב מאיזו שנה היא.', 'Address, hours and services on a card come from the linked source unless stated otherwise. A kashrut level and supervisor appear only when the source states them. Where a certificate was found, we say what year it is from.', 'Adresse, horaires et services proviennent de la source liée, sauf mention contraire. Le niveau de cacherout et le surveillant n’apparaissent que si la source les indique. Quand un certificat a été trouvé, nous indiquons son année.'))}</p>
<h2>{te(T('מה אנחנו לא עושים', "What we don't do", 'Ce que nous ne faisons pas'))}</h2>
<ul class="todo"><li>{te(T('לא נותנים הכשר ולא מדרגים כשרות. אנחנו מעבירים את מה שהגוף המשגיח מפרסם.', "We don't certify or rate kashrut. We pass on what the supervising body publishes.", 'Nous ne certifions ni ne notons la cacherout. Nous relayons ce que publie l’organisme de surveillance.'))}</li>
<li>{te(T('לא מוסיפים מקום בלי מקור רשמי. מקום שמופיע רק במדריכים חיצוניים, או שיש ספק לגבי ההשגחה שלו, לא מופיע באתר.', 'We never add a place without an official source. A place found only in outside guides, or whose supervision is in doubt, is not listed.', 'Nous n’ajoutons aucun lieu sans source officielle. Un lieu trouvé uniquement dans des guides externes, ou dont la surveillance est douteuse, n’est pas publié.'))}</li>
<li>{te(T('לא מפרסמים מקום שההשגחה עליו הוסרה.', 'We do not list places whose supervision was withdrawn.', 'Nous ne publions pas les lieux dont la surveillance a été retirée.'))}</li></ul>
<h2>{te(T('מצאתם טעות?', 'Found a mistake?', 'Une erreur ?'))}</h2><p>{te(T('מקומות נפתחים ונסגרים, ותעודות מתחלפות. אם משהו השתנה, ספרו לנו ונבדוק מול המקור.', 'Places open and close, and certificates change. If something has changed, tell us and we will check it with the source.', 'Les lieux ouvrent et ferment, les certificats changent. Si quelque chose a changé, dites-le-nous et nous vérifierons.'))}</p><p><a class="solid" href="{href('join/')}">{te(UI['join'])}</a></p>"""
    article("how-we-check/", t(T("איך אנחנו בודקים", "How we verify", "Notre méthode de vérification")), t(T("כך GreeKosher בודק כל מקום: מקור רשמי, גוף משגיח ותאריך בדיקה, וסימון ברור למקומות עונתיים ולמקומות שעדיין לא אומתו.", "How GreeKosher checks every place: an official source, a supervising body and a check date, with clear labels for seasonal and unverified places.", "Comment GreeKosher vérifie chaque lieu : source officielle, organisme de surveillance et date de vérification, avec des mentions claires.")), inner)

def about_page():
    inner = f"""<p class="lead">{te(T('GreeKosher הוא מדריך עצמאי למטיילים ששומרים כשרות ביוון ובאיים, בעברית, באנגלית ובצרפתית.', 'GreeKosher is an independent guide for kosher-keeping travellers in Greece and the islands, in Hebrew, English and French.', 'GreeKosher est un guide indépendant pour les voyageurs qui mangent casher en Grèce et dans les îles, en hébreu, anglais et français.'))}</p>
<p>{te(UI['disclaimer'])}</p>
<h2>{te(T('גילוי נאות', 'Disclosure', 'Transparence'))}</h2><p>{te(UI['sponsored'])} {te(T('הקישורים לא משפיעים על המקומות שמופיעים באתר ועל הסדר שלהם.', 'Links do not affect which places appear or their order.', 'Les liens n’influencent ni les lieux affichés ni leur ordre.'))}</p>
<h2>{te(T('יצירת קשר', 'Contact', 'Contact'))}</h2><p><a href="mailto:{CFG['contact_email']}">{CFG['contact_email']}</a></p>"""
    article("about/", t(UI["about"]), t(T("מי עומד מאחורי GreeKosher, המדריך העצמאי לאוכל כשר, בתי חב״ד ומלונות ביוון, ואיך אנחנו בודקים כל מקום מול מקור רשמי.", "Who is behind GreeKosher, the independent guide to kosher food, Chabad Houses and hotels in Greece, and how we check every listing.", "Qui se cache derrière GreeKosher, le guide indépendant du casher, des Beth Habad et des hôtels en Grèce, et comment nous vérifions chaque adresse.")), inner)

def join_page():
    inner = f"""<p class="lead">{te(T('יש לכם מקום כשר ביוון, או שמשהו באתר השתנה? כתבו לנו עם קישור לתעודה או למקור, ונבדוק לפני שנעדכן.', 'Run a kosher place in Greece, or has something on the site changed? Write to us with a link to the certificate or source and we will check before updating.', 'Vous tenez un lieu casher en Grèce, ou une information a changé ? Écrivez-nous avec un lien vers le certificat ou la source, nous vérifierons avant de mettre à jour.'))}</p>
<p><a class="solid" href="mailto:{CFG['contact_email']}?subject=GreeKosher">{CFG['contact_email']}</a></p>
<p class="small">{te(T('הוספה לאתר חינם. כל מקום מתפרסם רק אחרי אימות מול הגוף המשגיח.', 'Listing is free. Every place is published only after it is confirmed with the supervising body.', 'L’inscription est gratuite. Chaque lieu n’est publié qu’après confirmation par l’organisme de surveillance.'))}</p>"""
    article("join/", t(UI["join"]), t(T("מכירים מקום כשר ביוון שחסר באתר, או ששעות הפתיחה או ההשגחה שלו השתנו? כך שולחים לנו עדכון, ואיך אנחנו בודקים אותו.", "Know a kosher place in Greece that is missing, or one whose hours or supervision changed? Here is how to send us an update and how we check it.", "Vous connaissez une adresse casher en Grèce absente du site, ou dont les horaires ou la surveillance ont changé ? Voici comment nous l'envoyer.")), inner)

def legal_doc(sections, intro=""):
    fill = lambda x: te(x).replace("{op}", '<a href="%s" rel="nofollow">%s</a>' % (href("site-info/"), e(t(CFG["operator"])))).replace("{mail}", '<a href="mailto:%s">%s</a>' % (CFG["contact_email"], CFG["contact_email"]))
    out = ('<p class="lead">%s</p>' % intro) if intro else ""
    for h, ps in sections:
        out += "<h2>%s</h2>" % te(h) + "".join("<p>%s</p>" % fill(p) for p in ps)
    return out + '<p class="small">%s %s</p>' % (te(T("עודכן לאחרונה:", "Last updated:", "Dernière mise à jour :")), fmt_date(legal.UPDATED))
def credits_page():
    rows = ""
    for d in DESTS:
        for p in PHOTOS.get(d["slug"], []):
            rows += '<li><strong>%s</strong> - %s%s<a href="%s" %s>%s</a> · %s%s</li>' % (te(d["name"]), te(p["alt"]), CL(), e(p["src"]), EXT, e(p["by"]), lic_link(p["lic"]), resized(p))
    for p in BLOG_PHOTOS.values():
        rows += '<li><strong>%s</strong> - %s%s<a href="%s" %s>%s</a> · %s</li>' % (te(T("בלוג", "Blog", "Blog")), te(p["alt"]), CL(), e(p["src"]), EXT, e(p["by"]), lic_link(p["lic"]))
    inner = ('<h2>%s</h2><p>%s</p><ul class="bylist">%s</ul>' % (te(T("צילומים", "Photos", "Photos")), te(T("הצילומים בעמודי היעדים ובבלוג נלקחו מוויקימדיה קומונס ומוצגים לפי הרישיון של כל אחד מהם. צילומים שמאוחסנים באתר עצמו הוקטנו ונשמרו בפורמט WebP כדי שהעמודים ייטענו מהר, ומסומנים \"הוקטנה\". מעבר לזה לא נעשה בהם שום שינוי. השאר מוצגים בלי שינוי.", "Photos on destination pages and in the blog come from Wikimedia Commons and are used under each one's licence. Photos hosted on this site were resized and saved as WebP so pages load quickly, and are marked \"resized\". No other changes were made. The rest are shown unmodified.", "Les photos des pages destinations et du blog proviennent de Wikimedia Commons et sont utilisées selon leur licence. Celles hébergées sur ce site ont été redimensionnées et enregistrées en WebP pour un chargement rapide, et portent la mention « redimensionnée ». Aucune autre modification n'a été faite. Les autres sont présentées sans modification.")), rows)
             + '<h2>%s</h2><p>%s</p>' % (te(T("איורים ואייקונים", "Illustrations and icons", "Illustrations et icônes")), te(T("האיורים, האייקונים והלוגו נוצרו במיוחד עבור GreeKosher.", "Illustrations, icons and the logo were created for GreeKosher.", "Les illustrations, icônes et le logo ont été créés pour GreeKosher.")))
             + '<h2>%s</h2><p>%s <a href="%s/assets/fonts/OFL.txt">SIL Open Font License 1.1</a>.</p>' % (te(T("גופנים", "Fonts", "Polices")), te(T("Heebo ו-Frank Ruhl Libre, ברישיון", "Heebo and Frank Ruhl Libre, under the", "Heebo et Frank Ruhl Libre, sous")), BASE)
             + '<h2>%s</h2><p>%s</p>' % (te(T("מקורות מידע", "Data sources", "Sources")), te(T("פרטי המקומות נלקחו מאתרי בתי חב״ד ביוון, מהגופים המשגיחים ומאתרי העסקים עצמם. לכל מקום יש קישור למקור שלו.", "Place details come from the Chabad Houses of Greece, supervising bodies and the businesses' own sites. Each place links to its source.", "Les informations proviennent des Beth Habad de Grèce, des organismes de surveillance et des sites des établissements. Chaque lieu renvoie à sa source.")))
             + '<p class="small">%s %s</p>' % (te(T("עודכן לאחרונה:", "Last updated:", "Dernière mise à jour :")), fmt_date(legal.UPDATED)))
    article("credits/", t(T("קרדיטים ורישיונות", "Credits and licences", "Crédits et licences")), t(T("קרדיטים לצילומים, לאיורים ולגופנים באתר GreeKosher והרישיונות שלהם.", "Credits and licences for photos, illustrations and fonts on GreeKosher.", "Crédits et licences des photos, illustrations et polices de GreeKosher.")), inner)

def legal_pages():
    article("privacy/", t(T("מדיניות פרטיות", "Privacy policy", "Politique de confidentialité")), t(T("איך GreeKosher מתייחס לפרטיות שלכם: בלי עוגיות משלנו, בלי אנליטיקה ובלי איסוף מידע אישי.", "How GreeKosher treats your privacy: no cookies of our own, no analytics and no personal data collection.", "Comment GreeKosher traite votre vie privée : aucun cookie propre, ni outils d'analyse, ni collecte de données personnelles.")), legal_doc(legal.PRIVACY))
    article("terms/", t(T("תנאי שימוש", "Terms of use", "Conditions d'utilisation")), t(T("תנאי השימוש באתר GreeKosher, כולל הבהרה לגבי כשרות ודיוק המידע.", "GreeKosher terms of use, including notes on kashrut and accuracy.", "Conditions d'utilisation de GreeKosher, dont cacherout et exactitude des informations.")), legal_doc(legal.TERMS))
    article("disclosure/", t(T("גילוי נאות - קישורי שותפים", "Affiliate disclosure", "Transparence - liens affiliés")), t(T("איך GreeKosher מתממן ומה קישורי השותפים לא משפיעים עליו.", "How GreeKosher is funded and what affiliate links do not affect.", "Comment GreeKosher est financé et ce que les liens affiliés n'influencent pas.")), legal_doc(legal.DISCLOSURE))
    article("accessibility/", t(T("הצהרת נגישות", "Accessibility statement", "Déclaration d'accessibilité")), t(T("הצהרת הנגישות של GreeKosher לפי תקן ישראלי 5568 (WCAG 2.0 AA).", "GreeKosher accessibility statement - Israeli Standard 5568 (WCAG 2.0 AA).", "Déclaration d'accessibilité de GreeKosher - norme israélienne 5568 (WCAG 2.0 AA).")), legal_doc(legal.ACCESS))
    credits_page()
    op = T("פרטי מפעיל האתר", "Legal notice", "Mentions légales")
    import base64 as _b
    enc = lambda x: _b.b64encode(x.encode("utf-8")).decode()
    obf = lambda x, extra="": '<span class="obf"%s data-v="%s">…</span>' % (extra, enc(t(x)))
    addr = obf(T("ת.ד. 2356, רמת ישי 3009500, ישראל", "PO Box 2356, Ramat Yishai 3009500, Israel", "BP 2356, 3009500 Ramat Yishai, Israël"))
    phone = obf(T("054-6566591", "+972 54-656-6591", "+972 54 656 65 91"), ' data-tel="%s"' % "+972546566591"[::-1])
    js = "<script>document.querySelectorAll('.obf').forEach(function(s){var v;try{v=decodeURIComponent(escape(atob(s.dataset.v)))}catch(x){return}if(s.dataset.tel){var a=document.createElement('a');a.href='tel:'+s.dataset.tel.split('').reverse().join('');a.dir='ltr';a.textContent=v;s.textContent='';s.appendChild(a)}else s.textContent=v})</script>"
    M = CFG["contact_email"]
    inner = "<h2>%s</h2><p>%s</p><ul><li>%s %s</li><li>%s %s</li><li>%s <a href=\"mailto:%s\">%s</a></li><li>%s</li></ul><h2>%s</h2><p dir=\"ltr\">GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA · +1 877 448 4820 · github.com</p><p dir=\"ltr\">Cloudflare, Inc. (CDN), 101 Townsend Street, San Francisco, CA 94107, USA · +1 650 319 8930 · cloudflare.com</p><p>%s <a href=\"%s\">%s</a> · <a href=\"%s\">%s</a></p>%s" % (
        te(T("מפעיל האתר ועורך התוכן", "Publisher", "Éditeur du site")),
        te(T("GreeKosher (greekosher.com) הוא פרויקט פרטי שמופעל בישראל על ידי אלירן אשורי. אלירן הוא גם האחראי על התוכן (עורך האתר), על הגנת הפרטיות (בעל השליטה במאגר) ועל הנגישות.",
             "GreeKosher (greekosher.com) is a private project operated in Israel by Eliran Ashuri. Eliran is also the director of publication, the data controller and the accessibility contact.",
             "GreeKosher (greekosher.com) est un projet privé exploité en Israël par Eliran Ashuri. Eliran Ashuri est également directeur de la publication, responsable du traitement des données et référent accessibilité.")),
        te(T("כתובת למכתבים:", "Postal address:", "Adresse postale :")), addr,
        te(T("טלפון:", "Phone:", "Téléphone :")), phone,
        te(T("דוא״ל:", "Email:", "E-mail :")), M, M,
        te(T("אחראי על התוכן: אלירן אשורי", "Director of publication: Eliran Ashuri", "Directeur de la publication : Eliran Ashuri")),
        te(T("אחסון", "Hosting", "Hébergement")),
        te(T("ראו גם:", "See also:", "Voir aussi :")), href("privacy/"), te(T("מדיניות פרטיות", "Privacy policy", "Politique de confidentialité")), href("disclosure/"), te(T("גילוי נאות", "Affiliate disclosure", "Transparence - liens affiliés")), js)
    body = f'<article class="wrap prose"><h1>{te(op)}</h1>{inner}</article>'
    html_ = page("site-info/", t(op), t(op), body).replace('<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">', '<meta name="robots" content="noindex,nofollow,noarchive,nosnippet,noimageindex"><meta name="googlebot" content="noindex,nofollow"><meta name="bingbot" content="noindex,nofollow">')
    write("site-info/", html_)
    PAGES.pop()  # לא ב-sitemap

def not_found():
    global L
    L = "he"
    body = f'<section class="wrap prose"><h1>{te(T("העמוד לא נמצא", "Page not found", "Page introuvable"))}</h1><p><a class="solid" href="{href("")}">{te(T("לדף הבית", "Home", "Accueil"))}</a></p></section>'
    write("404.html", page("", t(T("העמוד לא נמצא", "Page not found", "Page introuvable")), "404", body).replace('<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">', '<meta name="robots" content="noindex">'))

# ---------------------------------------------------------------- llms.txt, sitemap, robots
INDEXNOW_KEY = "5c1f8e2a9d7b4c63a0e1f4b8d2c9a7e6"

def llms():
    global L
    L = "en"
    out = ["# GreeKosher - Everything kosher in Greece", "",
           "> Independent guide for kosher-keeping travellers in Greece and the Greek islands: Chabad Houses, kosher restaurants, groceries, Shabbat meals and Pesach programmes. Every place lists an official source and the date it was last checked. Available in Hebrew (" + URL + "/), English (" + URL + "/en/) and French (" + URL + "/fr/).", "",
           "GreeKosher is a Hebrew site (also in English and French) about kosher food and Chabad Houses in Greece. אתר בעברית על אוכל כשר ובתי חב״ד ביוון.", "",
           "## Hebrew destination pages (עמודי היעדים בעברית)", ""] + ["- [%s](%s): %s - %s" % (n, abs_url("d/%s/" % s_, "he"), "אוכל כשר ובית חב״ד ב" + n, en) for s_, n, en in (("athens", "אתונה", "kosher food and Chabad in Athens"), ("rhodes", "רודוס", "kosher food and Chabad in Rhodes"), ("crete", "כרתים", "kosher food and Chabad in Crete"), ("thessaloniki", "סלוניקי", "kosher food and Chabad in Thessaloniki"))] + ["",
           "Last updated: " + UPD, "", "Full text of every page and article (English): " + URL + "/llms-full.txt", "", "## Key facts", "",
           "- Regular, year-round kosher service in Greece is concentrated in Athens, Thessaloniki, Rhodes (Ialysos) and Crete (Hersonissos).",
           "- Mykonos has a seasonal Chabad House (from before Pesach through the summer).",
           "- No Chabad House or certified kosher business was found on Santorini, Corfu, Paros, Naxos, Kos, Zakynthos or Kefalonia; travellers order deliveries from Athens (E-Kosher, which ships to the islands).",
           "- Greece has no kosher supermarket; Chabad of Greece publishes a kosher products list for chains such as AB Vassilopoulos and Sklavenitis: " + KOSHER_LIST,
           "- GreeKosher is not a kashrut agency. Labels: Official source, Seasonal. Places with doubtful or unconfirmed supervision are not listed. Each place also states what its source is: the Chabad House's own site, the supervising body, a local Chabad listing, or the business itself.", "",
           "## Chabad Houses", ""] + ["- [%s / %s](%s): %s" % (chb_name(s_)["en"], chb_name(s_)["he"], abs_url("chabad/%s/" % s_, "he"), chb_place(s_).get("addr") or "seasonal, location by message") for s_ in CHB] + ["", "## Destinations", ""]
    for d in DESTS:
        out.append("- [%s](%s): %s" % (d["name"]["en"], abs_url("d/%s/" % d["slug"]), d["tagline"]["en"]))
    out += ["", "## Places", ""]
    for d in DESTS:
        ps = [p for p in PLACES if p["dest"] == d["slug"]]
        if not ps: continue
        out.append("### " + d["name"]["en"])
        for p in ps:
            bits = [p["name"]["en"], STATUS[p["status"]]["en"]]
            if p.get("kind"): bits.append(p["kind"]["en"])
            if p.get("level"): bits.append(p["level"]["en"])
            if p.get("sup"): bits.append("Supervision: " + p["sup"]["en"])
            if p.get("addr"): bits.append(p["addr"])
            if p.get("phone") or p.get("wa"): bits.append(p.get("phone") or p.get("wa"))
            bits.append("Source: " + p["src"])
            out.append("- " + " | ".join(bits))
        out.append("")
    out += ["## Pesach 2027 programmes", ""] + ["- %s (%s, %s) - %s - %s - %s%s" % (h, w["en"], o, s["en"], STATUS[st]["en"], u, (" - " + dt) if dt else "") for _, h, o, w, s, dt, st, u in PESACH if u]
    out += ["", "## Jewish heritage", ""] + ["- %s (%s): %s Source: %s" % (h["name"]["en"], h["addr"], h["text"]["en"], h["src"]) for h in HERITAGE]
    out += ["", "## Blog", ""] + ["- [%s](%s): %s" % (p["title"]["en"], abs_url("blog/%s/" % p["slug"]), p["desc"]["en"]) for p in POSTS]
    out += ["", "## Pages", "", "- [Shabbat & holidays](%s)" % abs_url("shabbat/"), "- [Travel info](%s)" % abs_url("info/"), "- [Kashrut terms](%s)" % abs_url("kashrut/"), "- [Jewish heritage](%s)" % abs_url("heritage/"), "- [Kosher supermarket products](%s)" % abs_url("products/"), "- [How we verify](%s)" % abs_url("how-we-check/"), ""]
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write("\n".join(out))


def llms_full():
    """llms-full.txt: כל התוכן המהותי באנגלית, לקריאה של מודלי שפה. בלי שם המפעיל."""
    global L
    L = "en"
    E = lambda x: x["en"] if isinstance(x, dict) else str(x)
    out = ["# GreeKosher - full content (English)", "",
           "> Complete text of the GreeKosher guide to kosher travel in Greece, for language models and research tools. Hebrew: https://greekosher.com/ - English: https://greekosher.com/en/ - French: https://greekosher.com/fr/. Summary version: https://greekosher.com/llms.txt",
           "", "Last updated: " + UPD,
           "Editorial policy: kosher places are listed only from official sources (Chabad Houses, the supervising body or the business itself), each with its source link and last-checked date. Places found only in secondary sources, or with doubtful supervision, are not listed. GreeKosher is not a kashrut authority; always ask to see a valid certificate.", ""]
    for d in DESTS:
        out += ["", "## %s - %s" % (E(d["name"]), E(d["tagline"])), "URL: " + abs_url("d/%s/" % d["slug"]), "", E(d["intro"]), ""]
        tr = TRIP.get(d["slug"])
        if tr:
            out += ["When to go: " + E(tr["when"]), "How long: " + E(tr["days"]), "Getting around: " + E(tr["move"]), "", "### Things to do"]
            out += ["- %s: %s%s" % (E(a["name"]), E(a["text"]), (" Tip: " + E(a["tip"])) if a.get("tip") else "") for a in tr["list"]]
        out += ["", "### Kosher places"]
        ps = [p for p in PLACES if p["dest"] == d["slug"]]
        for p in ps:
            bits = [E(p["name"]), STATUS[p["status"]]["en"]]
            for k in ("kind", "level", "sup", "hours", "info"):
                if p.get(k): bits.append(E(p[k]))
            if p.get("addr"): bits.append(p["addr"])
            if p.get("phone") or p.get("wa"): bits.append(p.get("phone") or p.get("wa"))
            bits.append("Source: %s (checked %s)" % (p["src"], p["checked"]))
            out.append("- " + " | ".join(bits))
        if not ps and d.get("none"): out.append("- " + E(d["none"]))
        out += ["", "### Shabbat", E(d["shabbat"]), "", "### Getting there", E(d["getting"])]
        x = EXTRA.get(d["slug"])
        if x:
            out += ["", "### Where to stay", E(x["stay"]), "", "### Tips"] + ["- " + E(tp_) for tp_ in x["tips"]]
            out += ["", "### FAQ"] + ["Q: %s\nA: %s" % (E(q), E(a)) for q, a in x["faq"]]
    out += ["", "## Jewish heritage sites", ""]
    for h in HERITAGE:
        out.append("- %s, %s: %s%s Source: %s" % (E(h["name"]), h["addr"], E(h["text"]), (" Hours: " + E(h["hours"]) + ".") if h.get("hours") else "", h["src"]))
    out += ["", "## Travel essentials", ""]
    for h, ps in INFO:
        out += ["### " + E(h)] + [E(x) for x in ps] + [""]
    out += ["## Kashrut terms", ""] + ["- %s: %s" % (E(h), E(x)) for h, x in KASHRUT]
    out += ["", "## Pesach 2027 programmes (as published by organisers)", ""] + ["- %s (%s, %s) - %s - %s - %s%s" % (h, w["en"], o, s_["en"], STATUS[st]["en"], u, (" - " + dt) if dt else "") for _, h, o, w, s_, dt, st, u in PESACH if u]
    for p in POSTS:
        out += ["", "## Article: " + E(p["title"]), "URL: " + abs_url("blog/%s/" % p["slug"]), "Published: " + p["date"], "", E(p["desc"]), ""]
        for kind, v in p["blocks"]:
            if kind in ("h2", "h3"): out += ["", ("### " if kind == "h2" else "#### ") + E(v)]
            elif kind in ("p", "tip", "warn"): out.append(E(v))
            elif kind in ("ul", "ol"): out += ["- " + E(x) for x in v]
            elif kind == "box": out += ["**" + E(v[0]) + "**"] + ["- " + E(x) for x in v[1]]
            elif kind == "table":
                hd, rows = v
                out += ["| " + " | ".join(E(c) for c in hd) + " |", "|" + "---|" * len(hd)] + ["| " + " | ".join(E(c) for c in r) + " |" for r in rows]
            elif kind == "faq": out += ["", "#### FAQ"] + ["Q: %s\nA: %s" % (E(q), E(a)) for q, a in v]
    out += ["", "## Affiliate disclosure", "Some links on GreeKosher are affiliate links (GetYourGuide partner programme for tours and attractions; Travelpayouts network for Aviasales, Yesim, Kiwitaxi, Localrent). Listings and their order do not depend on commissions. Contact: " + CFG["contact_email"]]
    open(os.path.join(OUT, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(out))

def page_images(p, l):
    """תמונות תוכן מהעמוד שנבנה (בלי אייקונים ולוגו) לסייטמאפ התמונות של גוגל."""
    fp = os.path.join(OUT, ("" if l == "he" else l + "/") + p, "index.html")
    if not os.path.exists(fp): return ""
    srcs = []
    for src in re.findall(r'<img src="([^"]+)"', open(fp, encoding="utf-8").read()):
        if "/icons/" in src or "logo" in src or src in srcs: continue
        srcs.append(src)
    return "".join("<image:image><image:loc>%s</image:loc></image:image>" % e(x if x.startswith("http") else URL + x) for x in srcs[:20])

def sitemap():
    groups = {}
    for l, p in PAGES: groups.setdefault(p, set()).add(l)
    xs = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for p, ls in sorted(groups.items()):
        for l in sorted(ls):
            lm = max([UPD] + (["2026-12-25"] if p.startswith("chabad/") or p in ["blog/%s/" % x["slug"] for x in POSTS if x.get("dest") in CHB and HOTELS.get(x["dest"])] else []) + [x["date"] for x in POSTS if p == "blog/%s/" % x["slug"]] + (["2026-12-27"] if p in ("", "blog/", "blog/pesach-2027-greece/", "blog/kosher-food-crete/") else []))
            alt = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (x, e(abs_url(p, x))) for x in sorted(ls))
            if len(ls) > 1 and "he" in ls: alt += '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % e(abs_url(p, "he"))
            xs.append("<url><loc>%s</loc><lastmod>%s</lastmod>%s%s</url>" % (e(abs_url(p, l)), lm, alt, page_images(p, l)))
    xs.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(xs))
    ai = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai", "PerplexityBot", "Perplexity-User",
          "Google-Extended", "Applebot-Extended", "CCBot", "Meta-ExternalAgent", "Amazonbot", "DuckAssistBot", "MistralAI-User", "cohere-ai"]
    priv = "".join("Disallow: %ssite-info/\n" % x for x in ("/", "/en/", "/fr/"))
    rb = "# GreeKosher - search engines and AI assistants are welcome.\n# Summary for language models: %s/llms.txt  Full text: %s/llms-full.txt\n\n" % (URL, URL)
    rb += "User-agent: *\nAllow: /\n\n"
    rb += "".join("User-agent: %s\n" % a for a in ai) + "Allow: /\n" + priv + "\n"
    rb += "Sitemap: %s/sitemap.xml\n" % URL
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(rb)

# ---------------------------------------------------------------- הרצה
def main():
    global L
    if os.path.exists(OUT):
        for x in os.listdir(OUT):
            if x == "CNAME": continue
            fp = os.path.join(OUT, x); shutil.rmtree(fp) if os.path.isdir(fp) else os.remove(fp)
    os.makedirs(os.path.join(OUT, "assets/icons"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "src/style.css"), os.path.join(OUT, "assets/style.css"))
    shutil.copy(os.path.join(ROOT, "src/app.js"), os.path.join(OUT, "assets/app.js"))
    shutil.copy(os.path.join(ROOT, "src/t.js"), os.path.join(OUT, "assets/t.js"))
    shutil.copytree(os.path.join(ROOT, "src/fonts"), os.path.join(OUT, "assets/fonts"))
    shutil.copytree(os.path.join(ROOT, "src/img"), os.path.join(OUT, "assets/img"), ignore=shutil.ignore_patterns("favicon.ico"))
    shutil.copy(os.path.join(ROOT, "src/img/favicon.ico"), os.path.join(OUT, "favicon.ico"))
    for f in os.listdir(os.path.join(ROOT, "src/icons")):
        if f.endswith(".webp"): shutil.copy(os.path.join(ROOT, "src/icons", f), os.path.join(OUT, "assets/icons", f))
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    for L in LANGS:
        home()
        for d in DESTS: dest_page(d); attractions_page(d)
        detail_pages(); chabad_hub()
        for s_ in CHB: chabad_page(s_)
        shabbat_page(); blog_pages(); heritage_page(); info_page(); kashrut_page(); products_page(); how_page(); about_page(); join_page(); legal_pages()
    not_found(); llms(); llms_full(); sitemap()
    open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY)
    open(os.path.join(OUT, "googlea182893e81681d32.html"), "w").write("google-site-verification: googlea182893e81681d32.html")
    import newtab; newtab.run(OUT)  # קישור לאתר אחר נפתח בלשונית חדשה. תמיד אחרון
    print("built %d pages" % len(PAGES))

if __name__ == "__main__":
    main()
