# -*- coding: utf-8 -*-
"""GreeKosher - כל הנתונים במקום אחד.
כל טקסט גלוי למשתמש הוא T(he, en, fr). כל מקום חייב מקור (src) ותאריך בדיקה (checked).
status: ok = פורסם במקור רשמי | warn = עונתי | chk = לאימות (מקור משני בלבד)
"""

def T(he, en, fr):
    return {"he": he, "en": en, "fr": fr}

CHECKED = "2026-12-07"

CONFIG = {
    "site_name": "GreeKosher",
    "base_url": "https://greekosher.com",
    "base_path": "",
    "updated": CHECKED,
    "contact_email": "contact@greekosher.com",
    "operator": T("צוות GreeKosher", "the GreeKosher team", "l'équipe GreeKosher"),
    "tagline": T("כל מה שכשר ביוון", "Everything kosher in Greece", "Tout le casher en Grèce"),
    "wa_hello": T("היי, הגעתי אליכם דרך אתר GreeKosher.com", "Hi, I found you through GreeKosher.com", "Bonjour, je vous ai trouvés grâce à GreeKosher.com"),
    "travelpayouts": {
        "marker": "815182",
        "trs": "613134",  # פרויקט Greekosher ב-Travelpayouts (נפרד מ-KohSher 612810)
        "aviasales": {"campaign_id": 100, "p": 4114},
        "yesim": {"campaign_id": 224, "p": 5998},
        "klook": {"campaign_id": 137, "p": 4110},
        "kiwitaxi": {"campaign_id": 1, "p": 647},
        "localrent": {"campaign_id": 87, "p": 2043},
    },
    "booking_aid": "",
}

CATS = {
    "chabad": T("חב״ד ובתי כנסת", "Chabad & synagogues", "Beth Habad et synagogues"),
    "food": T("מסעדות ואוכל", "Restaurants & food", "Restaurants et repas"),
    "shop": T("מכולות ומוצרים", "Groceries & products", "Épiceries et produits"),
    "hotel": T("מלונות", "Hotels", "Hôtels"),
}
CAT_ICON = {"chabad": "chabad", "food": "o-restaurant", "shop": "o-market", "hotel": "kosher-hotel"}

STATUS = {
    "ok": T("מקור רשמי", "Official source", "Source officielle"),
    "warn": T("עונתי", "Seasonal", "Saisonnier"),
    "chk": T("לאימות", "To verify", "À vérifier"),
}

# ---------------------------------------------------------------- יעדים
DESTS = [
    {
        "slug": "athens", "name": T("אתונה", "Athens", "Athènes"), "type": "mainland",
        "area": T("יוון היבשתית", "Mainland Greece", "Grèce continentale"),
        "img": "athens", "airport": "ATH", "lat": 37.97791, "lon": 23.72397,
        "card": T("פסירי, מונסטירקי והאקרופוליס", "Psiri, Monastiraki and the Acropolis", "Psiri, Monastiraki et l'Acropole"),
        "tagline": T("הבסיס הכשר הגדול ביוון", "The biggest kosher base in Greece", "La plus grande base casher de Grèce"),
        "intro": T(
            "אתונה היא המקום הנוח ביותר ביוון למי ששומר כשרות. בית חב״ד יושב בשכונת פסירי, כמה דקות הליכה מכיכר מונסטירקי, ובאותו בניין יש מסעדה בשרית ומכולת כשרה. ממש מעבר לפינה יש בית קפה חלבי, וממנה יוצאים משלוחים כשרים לרוב היעדים והאיים ביוון. רוב מי שממשיך לאיים עובר כאן קודם.",
            "Athens is the easiest place in Greece to keep kosher. The Chabad House is in the Psiri neighbourhood, a few minutes' walk from Monastiraki Square, with a meat restaurant and a kosher grocery in the same building. A dairy café is just around the corner, and kosher deliveries leave from here to most destinations and islands in Greece. Most travellers heading to the islands pass through here first.",
            "Athènes est l'endroit le plus simple de Grèce pour manger casher. Le Beth Habad se trouve dans le quartier de Psiri, à quelques minutes à pied de la place Monastiraki, avec un restaurant viande et une épicerie casher dans le même immeuble. Un café lacté est juste à côté, et des livraisons casher partent d'ici vers la plupart des destinations et des îles grecques. La plupart des voyageurs qui partent vers les îles passent d'abord par ici."),
        "todo": [
            T("האקרופוליס והפרתנון - כדאי להגיע מוקדם בבוקר, לפני החום וההמונים", "The Acropolis and the Parthenon - go early, before the heat and the crowds", "L'Acropole et le Parthénon - venez tôt, avant la chaleur et la foule"),
            T("פלאקה ומונסטירקי - סמטאות, שוק פשפשים ותצפיות", "Plaka and Monastiraki - lanes, flea market and views", "Plaka et Monastiraki - ruelles, marché aux puces et points de vue"),
            T("גבעת ליקבטוס בשקיעה", "Lycabettus Hill at sunset", "La colline du Lycabette au coucher du soleil"),
            T("המוזיאון היהודי של יוון", "The Jewish Museum of Greece", "Le Musée juif de Grèce"),
            T("כף סוניו ומקדש פוסידון - יום חוף לאורך החוף האתונאי", "Cape Sounion and the Temple of Poseidon - a coastal day trip", "Le cap Sounion et le temple de Poséidon - une journée sur la côte"),
        ],
        "getting": T(
            "טיסות ישירות מתל אביב לנמל התעופה אלפתריוס וניזלוס. מהשדה למרכז יש מטרו (קו 3), אוטובוס X95 ומוניות. המעבורות לאיים יוצאות מנמלי פיראוס ורפינה.",
            "Direct flights from Tel Aviv to Athens International Airport (Eleftherios Venizelos). Metro line 3, the X95 bus and taxis run to the centre. Ferries to the islands leave from Piraeus and Rafina.",
            "Vols directs depuis Tel-Aviv vers l'aéroport international d'Athènes (Elefthérios-Venizélos). Le métro (ligne 3), le bus X95 et les taxis rejoignent le centre. Les ferries pour les îles partent du Pirée et de Rafina."),
        "shabbat": T(
            "סעודות שבת בבית חב״ד בהרשמה מראש דרך הטופס באתר חב״ד יוון. כדאי לחפש לינה בפסירי, מונסטירקי או טיסיו, במרחק הליכה מהבית.",
            "Shabbat meals at the Chabad House by advance registration through the Chabad of Greece form. Look for a place to stay in Psiri, Monastiraki or Thissio, within walking distance.",
            "Repas de Chabbat au Beth Habad sur inscription préalable via le formulaire de Chabad Grèce. Cherchez un logement à Psiri, Monastiraki ou Thissio, à distance de marche."),
        "links": [
            (T("הרשמה לסעודות שבת", "Shabbat meal sign-up", "Inscription aux repas de Chabbat"), "https://www.chabad.gr/shabbatform"),
            (T("זמני תפילות", "Prayer times", "Horaires des offices"), "https://www.chabad.gr/templates/articlecco_cdo/aid/5867390/jewish/Prayer-Times.htm"),
            (T("מקווה באתונה", "Mikveh in Athens", "Mikvé à Athènes"), "https://www.chabad.gr/templates/section_cdo/aid/4909741/jewish/Mikvah-in-Athens.htm"),
        ],
        "chips": [("chabad", 0), ("food3", 0), ("shop", 0)],
    },
    {
        "slug": "thessaloniki", "name": T("סלוניקי", "Thessaloniki", "Thessalonique"), "type": "mainland",
        "area": T("צפון יוון", "Northern Greece", "Grèce du Nord"),
        "img": "thessaloniki", "airport": "SKG", "lat": 40.63636, "lon": 22.93603,
        "card": T("הטיילת, העיר העליונה והמורשת היהודית", "The promenade, the Upper Town and Jewish heritage", "La promenade, la ville haute et le patrimoine juif"),
        "tagline": T("ירושלים של הבלקן", "The Jerusalem of the Balkans", "La Jérusalem des Balkans"),
        "intro": T(
            "סלוניקי הייתה במשך מאות שנים אחת הקהילות היהודיות הגדולות בעולם, ועד היום יש בה בתי כנסת, מוזיאון ואנדרטאות. בית חב״ד פועל בתוך מלון אסטוריה ליד הנמל, ובאותו מבנה נמצאת מסעדה בשרית כשרה. אפשר לקבל גם משלוחי פיצה וקייטרינג, ויש מכולת כשרה.",
            "For centuries Thessaloniki was one of the largest Jewish communities in the world, and its synagogues, museum and memorials are still here. The Chabad House operates inside the Astoria Hotel near the port, with a kosher meat restaurant in the same building. Pizza and catering deliveries are available, and there is a kosher grocery.",
            "Pendant des siècles, Thessalonique a été l'une des plus grandes communautés juives du monde, et ses synagogues, son musée et ses mémoriaux sont toujours là. Le Beth Habad est installé dans l'hôtel Astoria près du port, avec un restaurant viande casher dans le même bâtiment. On peut se faire livrer pizzas et traiteur, et il y a une épicerie casher."),
        "todo": [
            T("המגדל הלבן והטיילת החדשה", "The White Tower and the new waterfront", "La Tour Blanche et le nouveau front de mer"),
            T("המוזיאון היהודי של סלוניקי", "The Jewish Museum of Thessaloniki", "Le Musée juif de Thessalonique"),
            T("בית הכנסת מונסטיריוטס, היחיד ששרד את המלחמה", "Monastiriotes Synagogue, the only one to survive the war", "La synagogue Monastiriotes, la seule à avoir survécu à la guerre"),
            T("אנו פולי - העיר העליונה והחומות", "Ano Poli - the Upper Town and the walls", "Ano Poli - la ville haute et les remparts"),
            T("שוקי מודיאנו וקפאני", "The Modiano and Kapani markets", "Les marchés Modiano et Kapani"),
        ],
        "getting": T(
            "יש טיסות ישירות מתל אביב לנמל התעופה מקדוניה. מהשדה יש אוטובוס 01X למרכז ולתחנת הרכבת. ברכבת מאתונה הנסיעה לוקחת כ-4 שעות.",
            "There are direct flights from Tel Aviv to Macedonia Airport. Bus 01X runs to the centre and the train station. The train from Athens takes about 4 hours.",
            "Il existe des vols directs depuis Tel-Aviv vers l'aéroport Macédoine. Le bus 01X dessert le centre et la gare. Le train depuis Athènes met environ 4 heures."),
        "shabbat": T(
            "תפילות יומיות ותפילות שבת בבית חב״ד. סעודות שבת וחג במלון אסטוריה בהרשמה מראש. ארוחת בוקר כשרה אפשר להזמין מראש דרך חב״ד.",
            "Daily and Shabbat prayers at the Chabad House. Shabbat and holiday meals at the Astoria Hotel by advance registration. Kosher breakfast can be booked in advance through Chabad.",
            "Offices quotidiens et de Chabbat au Beth Habad. Repas de Chabbat et de fête à l'hôtel Astoria sur réservation. Le petit-déjeuner casher se réserve à l'avance auprès du Beth Habad."),
        "links": [
            (T("הרשמה לסעודות שבת", "Shabbat meal sign-up", "Inscription aux repas de Chabbat"), "https://jewishthessaloniki.com/en/shabbat/"),
            (T("מידע למבקרים", "Visitor information", "Informations visiteurs"), "https://jewishthessaloniki.com/en/tourist-info/"),
            (T("טבילה לגברים במעיין חם", "Men's immersion in a hot spring", "Immersion pour hommes dans une source chaude"), "https://jewishthessaloniki.com/en/judaism/424/"),
        ],
        "chips": [("chabad", 0), ("meat", 0), ("shop", 0)],
    },
    {
        "slug": "rhodes", "name": T("רודוס", "Rhodes", "Rhodes"), "type": "island",
        "area": T("האיים הדודקאנסיים", "Dodecanese", "Dodécanèse"),
        "img": "rhodes", "airport": "RHO", "lat": 36.41943, "lon": 28.18302,
        "card": T("העיר העתיקה, לינדוס וחופי המזרח", "The Old Town, Lindos and the east coast beaches", "La vieille ville, Lindos et les plages de l'est"),
        "tagline": T("האי עם הרובע היהודי העתיק", "The island with the old Jewish quarter", "L'île au vieux quartier juif"),
        "intro": T(
            "רודוס משלבת חופים, עיר עתיקה מוקפת חומות והיסטוריה יהודית עשירה. בית חב״ד נמצא באזור איקסיה שבאיאליסוס, על החוף המערבי כחמישה קילומטרים מהעיר העתיקה. באותו מבנה פועלת מסעדת \"ירושלים\" הבשרית, ויש גם אוכל לשבת לקחת.",
            "Rhodes combines beaches, a walled Old Town and a rich Jewish history. The Chabad House is in the Ixia area of Ialysos, on the west coast about 5 km from the Old Town. The \"Jerusalem\" meat restaurant runs in the same building, and Shabbat food to go is available.",
            "Rhodes associe plages, vieille ville fortifiée et riche histoire juive. Le Beth Habad se trouve dans le secteur d'Ixia à Ialyssos, sur la côte ouest à environ 5 km de la vieille ville. Le restaurant viande « Jérusalem » est dans le même bâtiment, et on peut emporter des plats pour Chabbat."),
        "todo": [
            T("העיר העתיקה וארמון המאסטר הגדול", "The Old Town and the Palace of the Grand Master", "La vieille ville et le palais des Grands Maîtres"),
            T("בית הכנסת קהל שלום ומוזיאון יהודי רודוס ברובע היהודי", "Kahal Shalom Synagogue and the Jewish Museum of Rhodes", "La synagogue Kahal Shalom et le Musée juif de Rhodes"),
            T("לינדוס והאקרופוליס מעל המפרץ", "Lindos and its acropolis above the bay", "Lindos et son acropole au-dessus de la baie"),
            T("מפרץ אנתוני קווין וחופי המזרח", "Anthony Quinn Bay and the east coast beaches", "La baie d'Anthony Quinn et les plages de l'est"),
        ],
        "getting": T(
            "טיסות ישירות מתל אביב בעונה, ומעבורות מפיראוס. מהשדה לבית חב״ד באיקסיה כרבע שעה נסיעה, ומשם לעיר העתיקה מגיעים באוטובוס או במונית.",
            "Direct flights from Tel Aviv in season, and ferries from Piraeus. The Chabad House in Ixia is about 15 minutes from the airport; buses and taxis run on to the Old Town.",
            "Vols directs depuis Tel-Aviv en saison, et ferries depuis Le Pirée. Le Beth Habad d'Ixia est à environ un quart d'heure de l'aéroport ; bus et taxis rejoignent la vieille ville."),
        "shabbat": T(
            "הרשמה לסעודות שבת ולאוכל לקחת דרך אתר חב״ד רודוס. מי שרוצה ללכת ברגל לסעודה צריך לישון באיקסיה, לא בעיר העתיקה.",
            "Register for Shabbat meals and food to go on the Chabad of Rhodes site. To walk to the meal, stay in Ixia rather than the Old Town.",
            "Inscription aux repas de Chabbat et plats à emporter sur le site de Chabad Rhodes. Pour y aller à pied, logez à Ixia plutôt que dans la vieille ville."),
        "links": [
            (T("בית חב״ד רודוס", "Chabad of Rhodes", "Beth Habad de Rhodes"), "https://chabadrhodes.com/en/chabad-house/"),
        ],
        "chips": [("chabad", 0), ("meat", 0)],
    },
    {
        "slug": "crete", "name": T("כרתים", "Crete", "Crète"), "type": "island",
        "area": T("האי הגדול", "The big island", "La grande île"),
        "img": "crete", "airport": "HER", "lat": 35.31679, "lon": 25.39167,
        "card": T("חרסוניסוס, הרקליון ופסח במלונות", "Hersonissos, Heraklion and Pesach hotels", "Hersonissos, Héraklion et Pessah à l'hôtel"),
        "tagline": T("השירות הכשר מרוכז בחרסוניסוס", "Kosher service centred on Hersonissos", "Le casher concentré à Hersonissos"),
        "intro": T(
            "כרתים היא האי הגדול ביוון, והשירות הכשר בה מרוכז בצפון, באזור חרסוניסוס. שם נמצאים בית חב״ד עם טברנה ומכולת, ובאנליפסי הסמוכה מסעדה ישראלית כשרה למהדרין. מי שלן במערב האי, בחאניה או ברתימנו, צריך להתארגן מראש עם משלוח. בפסח מתקיימות בכרתים כמה תוכניות כשרות במלונות.",
            "Crete is Greece's biggest island, and its kosher services are concentrated in the north, around Hersonissos. That's where you'll find the Chabad House with its taverna and grocery, and a mehadrin Israeli restaurant in nearby Analipsi. If you stay in the west, in Chania or Rethymno, arrange deliveries in advance. Several kosher hotel programmes run on Crete over Pesach.",
            "La Crète est la plus grande île grecque, et le casher y est concentré au nord, autour d'Hersonissos. On y trouve le Beth Habad avec sa taverne et son épicerie, et un restaurant israélien mehadrin à Analipsi, tout proche. Si vous logez à l'ouest, à La Canée ou Réthymnon, organisez des livraisons à l'avance. Plusieurs programmes de Pessah casher ont lieu en Crète."),
        "todo": [
            T("קנוסוס והמוזיאון הארכאולוגי בהרקליון", "Knossos and the Heraklion Archaeological Museum", "Cnossos et le musée archéologique d'Héraklion"),
            T("הנמל הוונציאני של חאניה ובית הכנסת עץ חיים", "Chania's Venetian harbour and Etz Hayyim Synagogue", "Le port vénitien de La Canée et la synagogue Etz Hayyim"),
            T("ערוץ סמריה - מסלול יום ארוך", "The Samaria Gorge - a long day hike", "Les gorges de Samaria - une longue randonnée"),
            T("חופי באלוס ואלפונסי", "Balos and Elafonisi beaches", "Les plages de Balos et d'Elafonissi"),
            T("ספינלונגה ואלונדה", "Spinalonga and Elounda", "Spinalonga et Elounda"),
        ],
        "getting": T(
            "יש טיסות לשדות התעופה של הרקליון וחאניה. מהרקליון לחרסוניסוס כחצי שעה נסיעה. המעבורות מפיראוס מגיעות להרקליון ולחאניה.",
            "Flights land in Heraklion and Chania. Hersonissos is about half an hour's drive from Heraklion. Ferries from Piraeus arrive in Heraklion and Chania.",
            "Les vols arrivent à Héraklion et à La Canée. Hersonissos est à environ une demi-heure de route d'Héraklion. Les ferries du Pirée arrivent à Héraklion et La Canée."),
        "shabbat": T(
            "סעודות שבת וחג בבית חב״ד בהרשמה מראש דרך האתר, ובחורף בתיאום בוואטסאפ. ביום שישי יש שוק אוכל לשבת. אפשר להזמין ערכות שבת עם משלוח לפי אזור, ואת המונית משלמים בנפרד.",
            "Shabbat and holiday meals at the Chabad House by advance registration on the site, and in winter by WhatsApp. There is a Friday food market for Shabbat. Shabbat kits can be ordered for delivery by area, with the taxi paid separately.",
            "Repas de Chabbat et de fête au Beth Habad sur inscription sur le site, et en hiver par WhatsApp. Un marché alimentaire a lieu le vendredi pour Chabbat. Des kits de Chabbat peuvent être livrés selon la zone, le taxi étant payé à part."),
        "links": [
            (T("בית חב״ד כרתים", "Chabad of Crete", "Beth Habad de Crète"), "https://chabadcrete.com/en/"),
        ],
        "chips": [("chabad", 0), ("food2", 0), ("shop", 0)],
    },
    {
        "slug": "mykonos", "name": T("מיקונוס", "Mykonos", "Mykonos"), "type": "island",
        "area": T("האיים הקיקלאדיים", "Cyclades", "Cyclades"),
        "img": "mykonos", "airport": "JMK", "lat": 37.4467, "lon": 25.3289,
        "card": T("העיר הלבנה, טחנות הרוח וחופי הדרום", "The white town, the windmills and the south beaches", "La ville blanche, les moulins et les plages du sud"),
        "tagline": T("בית חב״ד עונתי", "A seasonal Chabad House", "Un Beth Habad saisonnier"),
        "intro": T(
            "במיקונוס פועל בית חב״ד עונתי, שנפתח לקראת פסח ופעיל בקיץ. יש בו תפילות, סעודות שבת ואוכל כשר. מחוץ לעונה אין שירות קבוע, ולכן כדאי לבדוק מול הבית לפני שמתכננים. יש גם ספק פרטי שמציע ארוחות כשרות בהזמנה, אבל לא אותרה עבורו תעודת כשרות עדכנית.",
            "Mykonos has a seasonal Chabad House that opens ahead of Pesach and runs through the summer, with prayers, Shabbat meals and kosher food. Outside the season there is no regular service, so check with them before you plan. A private supplier also offers kosher meals to order, but no current kashrut certificate was found for it.",
            "Mykonos a un Beth Habad saisonnier qui ouvre avant Pessah et fonctionne l'été, avec offices, repas de Chabbat et nourriture casher. Hors saison, il n'y a pas de service régulier : vérifiez avec eux avant de planifier. Un fournisseur privé propose aussi des repas casher sur commande, mais aucun certificat de cacherout à jour n'a été trouvé."),
        "todo": [
            T("טחנות הרוח של קאטו מילי", "The Kato Mili windmills", "Les moulins de Kato Mili"),
            T("ונציה הקטנה בשקיעה", "Little Venice at sunset", "La Petite Venise au coucher du soleil"),
            T("שייט ליום לדלוס", "A day boat trip to Delos", "Une excursion en bateau à Délos"),
            T("חופי הדרום - פלטיס יאלוס ופסרו", "The south beaches - Platis Gialos and Psarou", "Les plages du sud - Platis Gialos et Psarou"),
        ],
        "getting": T(
            "טיסות לשדה של מיקונוס (בעונה גם מתל אביב), או מעבורת מפיראוס או מרפינה. מעבורות מקשרות גם לסנטוריני ולשאר האיים הקיקלאדיים.",
            "Flights to Mykonos airport (in season, also from Tel Aviv), or a ferry from Piraeus or Rafina. Ferries also connect to Santorini and the other Cyclades.",
            "Vols vers l'aéroport de Mykonos (en saison aussi depuis Tel-Aviv), ou ferry depuis Le Pirée ou Rafina. Des ferries relient aussi Santorin et les autres Cyclades."),
        "shabbat": T(
            "סעודות שבת בבית חב״ד בעונה, בתיאום מראש בוואטסאפ או במייל. נקודת המפגש נקבעת מול הבית.",
            "Shabbat meals at the Chabad House in season, arranged in advance by WhatsApp or email. The meeting point is set with them.",
            "Repas de Chabbat au Beth Habad en saison, à organiser à l'avance par WhatsApp ou e-mail. Le point de rendez-vous est fixé avec eux."),
        "links": [
            (T("בית חב״ד מיקונוס", "Chabad of Mykonos", "Beth Habad de Mykonos"), "https://chabad-mykonos.com/en/"),
        ],
        "chips": [("seasonal", 1), ("order", 1)],
    },
    {
        "slug": "santorini", "name": T("סנטוריני", "Santorini", "Santorin"), "type": "island",
        "area": T("האיים הקיקלאדיים", "Cyclades", "Cyclades"),
        "img": "santorini", "airport": "JTR", "lat": 36.4166, "lon": 25.4325,
        "card": T("אויה, פירה והקלדרה", "Oia, Fira and the caldera", "Oia, Fira et la caldeira"),
        "tagline": T("מתארגנים מראש", "Plan ahead", "À organiser à l'avance"),
        "intro": T(
            "בסנטוריני לא אותרו בית חב״ד או מסעדה כשרה קבועה. אפשר להזמין ארוחות מראש מספק שהבסיס שלו במיקונוס, אבל לא אותרה עבורו תעודה עדכנית. משלוח מאתונה אפשרי בתיאום. מי שנוסע לכמה ימים בוחר בדרך כלל דירה עם מטבחון ומביא איתו מוצרים כשרים.",
            "No Chabad House or regular kosher restaurant was found on Santorini. Meals can be ordered in advance from a supplier based in Mykonos, but no current certificate was found for it. Delivery from Athens can be arranged. For a few days, most travellers pick an apartment with a kitchenette and bring kosher products with them.",
            "Aucun Beth Habad ni restaurant casher permanent n'a été trouvé à Santorin. Des repas peuvent être commandés à un fournisseur basé à Mykonos, mais aucun certificat à jour n'a été trouvé. Une livraison depuis Athènes peut s'organiser. Pour quelques jours, la plupart des voyageurs choisissent un appartement avec kitchenette et apportent des produits casher."),
        "todo": [
            T("השקיעה באויה", "Sunset in Oia", "Le coucher du soleil à Oia"),
            T("מסלול ההליכה על שפת הקלדרה מפירה לאויה", "The caldera-edge walk from Fira to Oia", "La randonnée sur la caldeira de Fira à Oia"),
            T("אקרוטירי - העיר שנקברה באפר", "Akrotiri - the town buried in ash", "Akrotiri - la ville ensevelie sous les cendres"),
            T("החופים האדום והשחור", "The Red and Black beaches", "Les plages Rouge et Noire"),
        ],
        "getting": T(
            "טיסות לשדה של סנטוריני (בעונה גם מתל אביב), או מעבורת מפיראוס, מרפינה או ממיקונוס.",
            "Flights to Santorini airport (in season, also from Tel Aviv), or a ferry from Piraeus, Rafina or Mykonos.",
            "Vols vers l'aéroport de Santorin (en saison aussi depuis Tel-Aviv), ou ferry depuis Le Pirée, Rafina ou Mykonos."),
        "shabbat": T(
            "אין סעודות שבת מאורגנות באי. מזמינים אוכל מראש, ובוחרים לינה עם מטבחון ומקרר. כדאי לשאול את המלון אם יש מפתח רגיל לחדר.",
            "There are no organised Shabbat meals on the island. Order food in advance and choose a place with a kitchenette and a fridge. Ask the hotel about a mechanical room key.",
            "Il n'y a pas de repas de Chabbat organisés sur l'île. Commandez à l'avance et choisissez un logement avec kitchenette et réfrigérateur. Demandez à l'hôtel une clé mécanique."),
        "links": [],
        "none": T("לא אותרו באי מקומות כשרים קבועים.", "No permanent kosher places were found on the island.", "Aucun lieu casher permanent n'a été trouvé sur l'île."),
        "chips": [("order", 1), ("delivery", 0)],
    },
    {
        "slug": "corfu", "name": T("קורפו", "Corfu", "Corfou"), "type": "island",
        "area": T("האיים היוניים", "Ionian Islands", "Îles Ioniennes"),
        "img": "corfu", "airport": "CFU", "lat": 39.6243, "lon": 19.9217,
        "card": T("העיר העתיקה, הרובע היהודי והחופים הירוקים", "The Old Town, the Jewish quarter and green beaches", "La vieille ville, le quartier juif et les plages vertes"),
        "tagline": T("קהילה היסטורית, בלי שירות כשר קבוע", "A historic community, no regular kosher service", "Une communauté historique, sans service casher régulier"),
        "intro": T(
            "בקורפו יש קהילה יהודית קטנה ובית כנסת היסטורי ברובע היהודי של העיר העתיקה. לא אותרו באי בית חב״ד או עסק עם תעודת כשרות. מתארגנים עם משלוח מאתונה, עם מוצרים כשרים מהסופר ועם דירה עם מטבחון.",
            "Corfu has a small Jewish community and a historic synagogue in the Old Town's Jewish quarter. No Chabad House or certified kosher business was found on the island. Plan around a delivery from Athens, kosher products from the supermarket and an apartment with a kitchenette.",
            "Corfou a une petite communauté juive et une synagogue historique dans le quartier juif de la vieille ville. Aucun Beth Habad ni commerce certifié casher n'a été trouvé sur l'île. Organisez-vous avec une livraison depuis Athènes, des produits casher du supermarché et un appartement avec kitchenette."),
        "todo": [
            T("העיר העתיקה - אתר מורשת עולמית", "The Old Town - a UNESCO World Heritage Site", "La vieille ville - patrimoine mondial de l'UNESCO"),
            T("הרובע היהודי ובית הכנסת ההיסטורי", "The Jewish quarter and the historic synagogue", "Le quartier juif et la synagogue historique"),
            T("פלאוקסטריצה וחופי המערב", "Paleokastritsa and the west coast beaches", "Paléokastritsa et les plages de l'ouest"),
            T("ארמון אכיליון", "The Achilleion Palace", "Le palais de l'Achilléion"),
        ],
        "getting": T(
            "טיסות לשדה של קורפו, הקרוב מאוד לעיר העתיקה, או מעבורת מאיגומניצה ביבשת.",
            "Flights to Corfu airport, very close to the Old Town, or a ferry from Igoumenitsa on the mainland.",
            "Vols vers l'aéroport de Corfou, tout près de la vieille ville, ou ferry depuis Igoumenitsa sur le continent."),
        "shabbat": T(
            "אין סעודות שבת מאורגנות. מזמינים משלוח מאתונה כמה ימים מראש ובודקים את מועד ההגעה מול לוח המעבורות והטיסות.",
            "There are no organised Shabbat meals. Order a delivery from Athens a few days ahead and check the arrival time against ferry and flight schedules.",
            "Il n'y a pas de repas de Chabbat organisés. Commandez une livraison depuis Athènes quelques jours avant et vérifiez l'heure d'arrivée selon les ferries et les vols."),
        "links": [],
        "none": T("לא אותרו באי בית חב״ד או עסק עם תעודת כשרות.", "No Chabad House or certified kosher business was found on the island.", "Aucun Beth Habad ni commerce certifié n'a été trouvé sur l'île."),
        "chips": [("community", 0), ("delivery", 0)],
    },
    {
        "slug": "islands", "name": T("איים נוספים", "More islands", "Autres îles"), "type": "island",
        "area": T("מתארגנים מראש", "Plan ahead", "À organiser à l'avance"),
        "img": "islands", "airport": "ATH", "lat": 37.0853, "lon": 25.1492,
        "alt": ["paros", "naxos", "kos", "zakynthos", "kefalonia", "chalkidiki", "פארוס", "נקסוס", "קוס", "זקינתוס", "קפלוניה", "חלקידיקי", "לפקדה", "סקיאתוס"],
        "card": T("פארוס, נקסוס, קוס, זקינתוס, קפלוניה ועוד", "Paros, Naxos, Kos, Zakynthos, Kefalonia and more", "Paros, Naxos, Kos, Zante, Céphalonie et plus"),
        "tagline": T("איך מטיילים כשר באי בלי שירות מקומי", "Keeping kosher on an island with no local service", "Manger casher sur une île sans service local"),
        "intro": T(
            "ברוב האיים ביוון, ביניהם פארוס, נקסוס, קוס, זקינתוס, קפלוניה וסקיאתוס, לא אותרו בית חב״ד או עסק עם תעודת כשרות. זה לא מונע טיול כשר, אבל צריך להתארגן מראש: משלוח מאתונה, מוצרים מהרשימה הכשרה בסופרים הגדולים ודירה עם מטבחון.",
            "On most Greek islands, including Paros, Naxos, Kos, Zakynthos, Kefalonia and Skiathos, no Chabad House or certified kosher business was found. That doesn't rule out a kosher trip, but it takes planning: a delivery from Athens, products from the kosher list in the big supermarkets, and an apartment with a kitchenette.",
            "Sur la plupart des îles grecques, dont Paros, Naxos, Kos, Zante, Céphalonie et Skiathos, aucun Beth Habad ni commerce certifié n'a été trouvé. Un voyage casher reste possible, mais il faut s'organiser : livraison depuis Athènes, produits de la liste casher dans les grands supermarchés et appartement avec kitchenette."),
        "todo": [
            T("מזמינים משלוח מאתונה לפני ההגעה ובודקים ימי שילוח לאי", "Order a delivery from Athens before you arrive and check shipping days to the island", "Commandez une livraison depuis Athènes avant d'arriver et vérifiez les jours d'expédition"),
            T("קונים בסופר לפי רשימת המוצרים הכשרים של חב״ד יוון", "Shop by the Chabad of Greece kosher products list", "Faites vos courses selon la liste de produits casher de Chabad Grèce"),
            T("בוחרים לינה עם מטבחון, מקרר ומפתח רגיל", "Choose a place with a kitchenette, a fridge and a regular key", "Choisissez un logement avec kitchenette, réfrigérateur et clé classique"),
        ],
        "getting": T(
            "רוב האיים מחוברים במעבורות מפיראוס או מרפינה, ולחלקם יש שדה תעופה. בזמני ההגעה צריך להתחשב גם בזמן שהמשלוח הכשר יגיע.",
            "Most islands are connected by ferry from Piraeus or Rafina, and some have an airport. Factor the kosher delivery's arrival into your timing.",
            "La plupart des îles sont reliées par ferry depuis Le Pirée ou Rafina, et certaines ont un aéroport. Tenez compte du délai de livraison casher."),
        "shabbat": T(
            "מתכננים את השבת סביב המשלוח: מזמינים מראש, מוודאים שיש מקרר בחדר ושואלים את המלון על מפתח רגיל.",
            "Plan Shabbat around the delivery: order ahead, make sure there's a fridge in the room and ask the hotel about a regular key.",
            "Organisez Chabbat autour de la livraison : commandez à l'avance, assurez-vous d'avoir un réfrigérateur et demandez une clé classique."),
        "links": [],
        "none": T("לא אותרו באיים האלה בית חב״ד או עסק עם תעודת כשרות.", "No Chabad House or certified business was found on these islands.", "Aucun Beth Habad ni commerce certifié n'a été trouvé sur ces îles."),
        "chips": [("nolocal", 1), ("delivery", 0)],
    },
]

CHIP = {
    "chabad": T("בית חב״ד", "Chabad House", "Beth Habad"),
    "food3": T("3 מסעדות", "3 restaurants", "3 restaurants"),
    "food2": T("2 מסעדות", "2 restaurants", "2 restaurants"),
    "meat": T("מסעדה בשרית", "Meat restaurant", "Restaurant viande"),
    "shop": T("מכולת", "Grocery", "Épicerie"),
    "seasonal": T("חב״ד עונתי", "Seasonal Chabad", "Habad saisonnier"),
    "order": T("אוכל בהזמנה", "Food to order", "Repas sur commande"),
    "delivery": T("משלוח מאתונה", "Delivery from Athens", "Livraison depuis Athènes"),
    "community": T("בית כנסת וקהילה", "Synagogue & community", "Synagogue et communauté"),
    "nolocal": T("בלי שירות מקומי", "No local service", "Pas de service local"),
}

# ---------------------------------------------------------------- מקומות
P = []
def place(**k):
    k.setdefault("checked", CHECKED)
    P.append(k)

# אתונה
place(id="chabad-athens", dest="athens", cat="chabad", status="ok",
      name=T("בית חב״ד אתונה", "Chabad of Athens", "Beth Habad d'Athènes"),
      who=T("הרב מנדל הנדל", "Rabbi Mendel Hendel", "Rav Mendel Hendel"),
      info=T("תפילות, סעודות שבת בהרשמה, מסעדה בשרית ומכולת באותו בניין.", "Prayers, Shabbat meals by registration, a meat restaurant and a grocery in the same building.", "Offices, repas de Chabbat sur inscription, restaurant viande et épicerie dans le même immeuble."),
      addr="Aisopou 10, Psiri, Athens 105 54", phone="+30 210 323 3825", web="https://www.chabad.gr/",
      lat=37.97791, lon=23.72397,
      src="https://www.chabad.gr/templates/articlecco_cdo/aid/66635/jewish/Chabad-Map-Directions.htm")
place(id="chabad-marousi", dest="athens", cat="chabad", status="ok",
      name=T("Chabad Youth & Suburbs - מרוסי", "Chabad Youth & Suburbs - Marousi", "Chabad Youth & Suburbs - Maroussi"),
      info=T("מרכז חב״ד לנוער ולפרברים בצפון אתונה. לתיאום - דרך חב״ד אתונה.", "Chabad centre for youth and the northern suburbs. Contact through Chabad of Athens.", "Centre Habad pour les jeunes et la banlieue nord. Contact via le Beth Habad d'Athènes."),
      addr="Agiou Konstantinou 40, Marousi 151 24", web="https://www.jewishathens.gr/",
      src="https://www.lubavitch.com/centers/europe/greece/athens/")
place(id="gostijo", dest="athens", cat="food", status="ok",
      name=T("Gostijo", "Gostijo", "Gostijo"), kind=T("בשרי", "Meat", "Viande"),
      level=T("כשר למהדרין, גלאט, חלק בית יוסף, בישול ישראל לפי הרמ״א", "Kosher mehadrin, glatt, chalak Beit Yosef, bishul Yisrael (Rema)", "Casher mehadrin, glatt, 'halak Beth Yossef, bichoul Israël (Rema)"),
      sup=T("הרב מנדל הנדל, חב״ד אתונה", "Rabbi Mendel Hendel, Chabad of Athens", "Rav Mendel Hendel, Beth Habad d'Athènes"),
      hours=T("א-ה 13:30-21:30 (הזמנה אחרונה 21:00)", "Sun-Thu 13:30-21:30 (last order 21:00)", "Dim-jeu 13h30-21h30 (dernière commande 21h)"),
      info=T("מטבח יהודי-יווני, בבניין של בית חב״ד.", "Greek-Jewish cuisine, in the Chabad House building.", "Cuisine judéo-grecque, dans l'immeuble du Beth Habad."),
      addr="Aisopou 10, Psiri, Athens 105 54", phone="+30 210 323 3825", web="https://gostijo.gr/",
      lat=37.97791, lon=23.72397,
      src="https://www.chabad.gr/templates/articlecco_cdo/aid/1521444/jewish/Kosher-Restaurant-in-Athens.htm")
place(id="parakalo", dest="athens", cat="food", status="ok",
      name=T("Parakalo", "Parakalo", "Parakalo"), kind=T("חלבי", "Dairy", "Lacté"),
      level=T("כשר למהדרין, חלב ישראל, פת ישראל, בישול ישראל לפי הרמ״א", "Kosher mehadrin, chalav Yisrael, pat Yisrael, bishul Yisrael (Rema)", "Casher mehadrin, 'halav Israël, pat Israël, bichoul Israël (Rema)"),
      sup=T("הרב מנדל הנדל, חב״ד אתונה", "Rabbi Mendel Hendel, Chabad of Athens", "Rav Mendel Hendel, Beth Habad d'Athènes"),
      hours=T("א 9:00-21:30 · ב-ה 8:00-21:30 · ו 8:00-15:00 · מוצ״ש משעה אחרי צאת השבת עד חצות", "Sun 9:00-21:30 · Mon-Thu 8:00-21:30 · Fri 8:00-15:00 · Sat from an hour after Shabbat until midnight", "Dim 9h-21h30 · lun-jeu 8h-21h30 · ven 8h-15h · sam d'une heure après Chabbat à minuit"),
      info=T("בית קפה: ארוחות בוקר, מאפים, פסטות ופיצות.", "Café: breakfast, pastries, pasta and pizza.", "Café : petits-déjeuners, pâtisseries, pâtes et pizzas."),
      addr="Mikonos 18, Psiri, Athens", phone="+30 210 324 8601",
      src="https://www.chabad.gr/templates/articlecco_cdo/aid/1521444/jewish/Kosher-Restaurant-in-Athens.htm")
place(id="aspengr", dest="athens", cat="food", status="ok",
      name=T("ASPENGR - ביסטרו איטלקי", "ASPENGR Italian bistro", "ASPENGR - bistrot italien"), kind=T("חלבי", "Dairy", "Lacté"),
      level=T("חלבי כשר, חלב ישראל, פת ישראל, בישול ישראל לפי הרמ״א", "Kosher dairy, chalav Yisrael, pat Yisrael, bishul Yisrael (Rema)", "Lacté casher, 'halav Israël, pat Israël, bichoul Israël (Rema)"),
      sup=T("Rabbinical Centre of Europe", "Rabbinical Centre of Europe", "Rabbinical Centre of Europe"),
      hours=T("השעות משתנות - כדאי לבדוק לפני", "Hours vary - check before you go", "Horaires variables - vérifiez avant"),
      info=T("בתוך מלון Monastiraki. הכשרות היא של הביסטרו, לא של חדרי המלון.", "Inside the Monastiraki hotel. The certification covers the bistro, not the hotel rooms.", "Dans l'hôtel Monastiraki. La certification couvre le bistrot, pas les chambres."),
      addr="Agathonos 8, Athens 105 51", phone="+30 695 528 9417", web="https://monastirakihotel.gr/",
      src="https://www.chabad.gr/templates/articlecco_cdo/aid/1521444/jewish/Kosher-Restaurant-in-Athens.htm")
place(id="ekosher", dest="athens", cat="shop", status="ok",
      name=T("E-Kosher - מכולת ומשלוחים", "E-Kosher grocery & delivery", "E-Kosher - épicerie et livraison"),
      kind=T("מכולת כשרה", "Kosher grocery", "Épicerie casher"),
      hours=T("א-ה 10:00-21:00 · ו 10:00-15:00", "Sun-Thu 10:00-21:00 · Fri 10:00-15:00", "Dim-jeu 10h-21h · ven 10h-15h"),
      info=T("חלב, בשר ועוף, מאפים, יין, ארוחות שבת וקייטרינג. משלוחים לרוב היעדים והאיים ביוון, עד 3 ימי עבודה לפי הספק, בלי משלוחים בשבת, בראשון ובחגים. ההכשר נבדק לפי כל מוצר.", "Dairy, meat and poultry, bakery, wine, Shabbat meals and catering. Delivers to most destinations and islands in Greece, within up to 3 working days per the supplier; no deliveries on Saturday, Sunday or Jewish holidays. Check the hechsher on each product.", "Produits laitiers, viande et volaille, boulangerie, vin, repas de Chabbat et traiteur. Livraison vers la plupart des destinations et des îles grecques, en 3 jours ouvrés maximum selon le fournisseur ; pas de livraison le samedi, le dimanche ni les fêtes juives. Vérifiez le hechsher de chaque produit."),
      addr="Aisopou 10, Psiri, Athens 105 54", phone="+30 210 323 3825", web="https://e-kosher.gr/",
      lat=37.97791, lon=23.72397, src="https://e-kosher.gr/en/contact-me",
      src2=(T("מדיניות משלוחים", "Delivery policy", "Politique de livraison"), "https://e-kosher.gr/en/content/1-delivery"))
place(id="aspengr-hotel", dest="athens", cat="hotel", status="ok",
      name=T("Monastiraki Hotel & Apartments", "Monastiraki Hotel & Apartments", "Monastiraki Hotel & Apartments"),
      kind=T("מלון עם ביסטרו כשר", "Hotel with a kosher bistro", "Hôtel avec bistrot casher"),
      info=T("ארוחת בוקר כשרה לאורחים בביסטרו ASPENGR. הכשרות לא כוללת את החדרים.", "Kosher breakfast for guests at the ASPENGR bistro. The certification doesn't cover the rooms.", "Petit-déjeuner casher pour les clients au bistrot ASPENGR. La certification ne couvre pas les chambres."),
      addr="Agathonos 8, Athens 105 51", phone="+30 695 597 8087", web="https://monastirakihotel.gr/",
      src="https://www.chabad.gr/templates/articlecco_cdo/aid/1521444/jewish/Kosher-Restaurant-in-Athens.htm")

# סלוניקי
place(id="chabad-thessaloniki", dest="thessaloniki", cat="chabad", status="ok",
      name=T("בית חב״ד סלוניקי", "Chabad of Thessaloniki", "Beth Habad de Thessalonique"),
      who=T("הרב יואל קפלן", "Rabbi Yoel Kaplan", "Rav Yoël Kaplan"),
      info=T("בתוך מלון אסטוריה. תפילות יומיות ושבת, סעודות שבת בהרשמה, מרכז מבקרים.", "Inside the Astoria Hotel. Daily and Shabbat prayers, Shabbat meals by registration, visitor centre.", "Dans l'hôtel Astoria. Offices quotidiens et de Chabbat, repas sur inscription, centre d'accueil."),
      addr="Salaminos 9, Thessaloniki 546 26", wa="+30 693 986 5991", email="ymk885@gmail.com",
      web="https://jewishthessaloniki.com/en/", lat=40.63636, lon=22.93603,
      src="https://jewishthessaloniki.com/en/chabad-house/")
place(id="syn-yad-lezikaron", dest="thessaloniki", cat="chabad", status="ok",
      name=T("בית הכנסת יד לזיכרון", "Yad Lezikaron Synagogue", "Synagogue Yad Lezikaron"),
      addr="Vasileos Irakleiou 26, Thessaloniki", src="https://jewishthessaloniki.com/en/judaism/446/")
place(id="syn-monastiriotes", dest="thessaloniki", cat="chabad", status="ok",
      name=T("בית הכנסת מונסטיריוטס", "Monastiriotes Synagogue", "Synagogue Monastiriotes"),
      addr="Siggrou 35, Thessaloniki", src="https://jewishthessaloniki.com/en/judaism/468/")
place(id="hashalom", dest="thessaloniki", cat="food", status="ok",
      name=T("Hashalom - מלון אסטוריה", "Hashalom - Astoria Hotel", "Hashalom - hôtel Astoria"), kind=T("בשרי", "Meat", "Viande"),
      level=T("בשרי כשר בהשגחת חב״ד סלוניקי. הדרגה (למשל מהדרין) לא פורטה", "Kosher meat under Chabad of Thessaloniki supervision. Grade (e.g. mehadrin) not specified", "Viande casher sous la supervision du Beth Habad de Thessalonique. Niveau (ex. mehadrin) non précisé"),
      sup=T("חב״ד סלוניקי - הרב יואל קפלן", "Chabad of Thessaloniki - Rabbi Yoel Kaplan", "Beth Habad de Thessalonique - Rav Yoël Kaplan"),
      hours=T("א-ה 14:00-22:00", "Sun-Thu 14:00-22:00", "Dim-jeu 14h-22h"),
      info=T("ישיבה במקום, איסוף ומשלוחים, אוכל מוכן לשבת וחג. המסעדה שייכת למלון ולא לחב״ד, וסעודות חב״ד מתקיימות בה.", "Dine-in, pickup and delivery, ready food for Shabbat and holidays. Owned by the hotel, not by Chabad; Chabad meals are held there.", "Sur place, à emporter et livraison, plats pour Chabbat et fêtes. Appartient à l'hôtel, pas au Beth Habad ; les repas Habad s'y tiennent."),
      addr="Salaminos 9, Thessaloniki 546 26", phone="+30 2310 505500", wa="+30 698 837 0928", web="https://www.kosherastoria.com/",
      lat=40.63636, lon=22.93603, src="https://jewishthessaloniki.com/en/food/763/")
place(id="thess-pizza", dest="thessaloniki", cat="food", status="ok",
      name=T("פיצה, פסטה וסלטים - משלוחים", "Pizza, pasta & salads - delivery", "Pizza, pâtes et salades - livraison"), kind=T("חלבי", "Dairy", "Lacté"),
      info=T("משלוחים בתיאום, לפי פרסום חב״ד סלוניקי.", "Delivery by arrangement, as listed by Chabad of Thessaloniki.", "Livraison sur rendez-vous, selon Beth Habad de Thessalonique."),
      wa="+30 698 827 2699", src="https://jewishthessaloniki.com/en/food/340/")
place(id="ladino", dest="thessaloniki", cat="food", status="ok",
      name=T("Ladino - קייטרינג", "Ladino catering", "Ladino - traiteur"), kind=T("בשרי", "Meat", "Viande"),
      info=T("קייטרינג בהזמנה מראש. לא מסעדה.", "Catering by advance order. Not a restaurant.", "Traiteur sur commande. Pas un restaurant."),
      src="https://jewishthessaloniki.com/en/food/361/")
place(id="thess-grocery", dest="thessaloniki", cat="shop", status="ok",
      name=T("המכולת של חב״ד סלוניקי", "Chabad of Thessaloniki grocery", "Épicerie du Beth Habad de Thessalonique"),
      kind=T("מכולת כשרה", "Kosher grocery", "Épicerie casher"),
      info=T("יין, חלות, פת ישראל ומוצרים קפואים. המלאי משתנה.", "Wine, challah, pat Yisrael and frozen products. Stock varies.", "Vin, 'hallot, pat Israël et surgelés. Le stock varie."),
      addr="Salaminos 9, Thessaloniki 546 26", wa="+30 698 837 0928", lat=40.63636, lon=22.93603,
      src="https://jewishthessaloniki.com/en/food/388/")
place(id="astoria", dest="thessaloniki", cat="hotel", status="ok",
      name=T("Astoria Hotel", "Astoria Hotel", "Hôtel Astoria"),
      kind=T("מלון עם מסעדה כשרה ובית חב״ד", "Hotel with a kosher restaurant and Chabad House", "Hôtel avec restaurant casher et Beth Habad"),
      info=T("בית חב״ד והמסעדה הכשרה באותו מבנה. ארוחת בוקר כשרה בהזמנה מראש דרך חב״ד - כדאי לברר מה כוללת ההזמנה.", "Chabad and the kosher restaurant are in the building. Kosher breakfast by advance booking through Chabad - check what your rate includes.", "Le Beth Habad et le restaurant casher sont dans l'immeuble. Petit-déjeuner casher sur réservation via le Beth Habad - vérifiez ce qu'inclut votre tarif."),
      addr="Salaminos 9, Thessaloniki 546 26", phone="+30 2310 505500", email="astoria@papcorp.gr", web="https://www.kosherastoria.com/",
      lat=40.63636, lon=22.93603, src="https://jewishthessaloniki.com/en/food/763/")

# רודוס
place(id="chabad-rhodes", dest="rhodes", cat="chabad", status="ok",
      name=T("בית חב״ד רודוס", "Chabad of Rhodes", "Beth Habad de Rhodes"),
      who=T("הרב אורי מדינה", "Rabbi Uri Medina", "Rav Ouri Medina"),
      info=T("תפילות יומיות ושבת, סעודות שבת בהרשמה ואוכל לשבת לקחת, קייטרינג לקבוצות.", "Daily and Shabbat prayers, Shabbat meals by registration and Shabbat food to go, group catering.", "Offices quotidiens et de Chabbat, repas sur inscription et plats à emporter, traiteur pour groupes."),
      addr="Leoforos Iraklidon 84, Ialysos 851 00", wa="+30 694 848 8761", email="uri2511@gmail.com",
      web="https://chabadrhodes.com/en/", lat=36.41943, lon=28.18302,
      src="https://chabadrhodes.com/en/chabad-house/")
place(id="jerusalem-rhodes", dest="rhodes", cat="food", status="ok",
      name=T("מסעדת ירושלים", "Jerusalem Restaurant", "Restaurant Jérusalem"), kind=T("בשרי", "Meat", "Viande"),
      level=T("בשר ועוף גלאט, שחיטת ליובאוויטש", "Glatt meat and poultry, Lubavitch shechita", "Viande et volaille glatt, che'hita Loubavitch"),
      sup=T("רבני חב״ד רודוס; הבשר בהכשר הרב ירוסלבסקי", "Chabad rabbis of Rhodes; meat certified by Rabbi Yeroslavsky", "Rabbins du Beth Habad de Rhodes ; viande certifiée par le Rav Yeroslavsky"),
      hours=T("14:00-23:00. בבוקר קפה וכריכים", "14:00-23:00. Coffee and sandwiches in the morning", "14h-23h. Café et sandwichs le matin"),
      info=T("מטבח ישראלי-יווני. בערב עמוס - עדיף להגיע לפני 20:00.", "Israeli-Greek menu. Busy in the evening - come before 20:00.", "Cuisine israélo-grecque. Très fréquenté le soir - venez avant 20h."),
      addr="Leoforos Iraklidon 84, Ialysos 851 00", wa="+30 694 848 8761", lat=36.41943, lon=28.18302,
      src="https://chabadrhodes.com/en/food/5522/")

# כרתים
place(id="chabad-crete", dest="crete", cat="chabad", status="ok",
      name=T("בית חב״ד כרתים", "Chabad of Crete", "Beth Habad de Crète"),
      who=T("הרב שניאור טורנהיים", "Rabbi Shneor Turnheim", "Rav Chnéour Turnheim"),
      info=T("סעודות שבת וחג בהרשמה, טברנה כשרה, מכולת, שוק אוכל ביום שישי וערכות שבת עם משלוח. בחורף - בתיאום בוואטסאפ.", "Shabbat and holiday meals by registration, kosher taverna, grocery, a Friday food market and Shabbat kits for delivery. In winter, by WhatsApp.", "Repas de Chabbat et fêtes sur inscription, taverne casher, épicerie, marché du vendredi et kits de Chabbat livrés. En hiver, par WhatsApp."),
      addr="Eleftheriou Venizelou 44, Limenas Chersonisou 700 14", wa="+30 695 588 0500", email="info@chabadcrete.com",
      web="https://chabadcrete.com/en/", lat=35.31679, lon=25.39167, src="https://chabadcrete.com/en/")
place(id="crete-taverna", dest="crete", cat="food", status="ok",
      name=T("הטברנה של בית חב״ד", "Chabad House taverna", "Taverne du Beth Habad"), kind=T("בשרי", "Meat", "Viande"),
      level=T("רמת הכשרות לא פורטה באתר - כדאי לבקש תעודה", "Kashrut level not stated online - ask for the certificate", "Niveau de cacherout non indiqué - demandez le certificat"),
      sup=T("חב״ד כרתים", "Chabad of Crete", "Beth Habad de Crète"),
      info=T("הזמנת שולחן בוואטסאפ.", "Book a table on WhatsApp.", "Réservation par WhatsApp."),
      addr="Eleftheriou Venizelou 44, Limenas Chersonisou 700 14", wa="+30 695 588 0500", lat=35.31679, lon=25.39167,
      src="https://chabadcrete.com/en/")
place(id="lechaim", dest="crete", cat="food", status="ok",
      name=T("לחיים - Le Chaim", "Le Chaim", "Le Chaim"), kind=T("בשרי", "Meat", "Viande"),
      level=T("כשר למהדרין", "Kosher mehadrin", "Casher mehadrin"),
      sup=T("EK, בפיקוח הרב שניאור טורנהיים", "EK, supervised by Rabbi Shneor Turnheim", "EK, sous la supervision du Rav Chnéour Turnheim"),
      info=T("מסעדה ישראלית: ישיבה, איסוף, משלוחים ותפריט שבת בהזמנה. ליד המסעדה יש גם מכירת בשר קפוא.", "Israeli restaurant: dine-in, pickup, delivery and a Shabbat menu to order. Frozen meat is sold on site too.", "Restaurant israélien : sur place, à emporter, livraison et menu de Chabbat. Vente de viande surgelée sur place."),
      addr="Lasithiou, Analipsi 700 14", wa="+30 694 650 2236", web="https://lechaimgr.com/",
      src="https://lechaimgr.com/")
place(id="yamanis", dest="crete", cat="food", status="chk",
      name=T("Yamanis", "Yamanis", "Yamanis"), kind=T("בשרי", "Meat", "Viande"),
      level=T("לפי העסק בשרי כשר. לא נמצאה תעודה", "Meat, kosher per the business. No certificate found", "Viande casher selon l'établissement. Aucun certificat trouvé"),
      info=T("עונתי. לפי מקורות משניים סגור בחורף. מומלץ לבקש תעודה עדכנית.", "Seasonal; secondary sources say it closes in winter. Ask for a current certificate.", "Saisonnier ; fermé l'hiver selon des sources secondaires. Demandez un certificat à jour."),
      addr="Anissaras 700 14", phone="+30 694 666 9558", web="https://www.yamanis-crete.com/",
      src="https://www.yamanis-crete.com/")
place(id="crete-grocery", dest="crete", cat="shop", status="ok",
      name=T("מכולת בית חב״ד כרתים", "Chabad of Crete grocery", "Épicerie du Beth Habad de Crète"),
      kind=T("מכולת כשרה", "Kosher grocery", "Épicerie casher"),
      info=T("מוצרים כשרים. ההכשר לפי כל מוצר.", "Kosher products. Check the hechsher on each item.", "Produits casher. Vérifiez le hechsher de chaque article."),
      addr="Eleftheriou Venizelou 44, Limenas Chersonisou 700 14", wa="+30 695 588 0500", lat=35.31679, lon=25.39167,
      src="https://chabadcrete.com/en/")

# מיקונוס
place(id="chabad-mykonos", dest="mykonos", cat="chabad", status="warn",
      name=T("בית חב״ד מיקונוס", "Chabad of Mykonos", "Beth Habad de Mykonos"),
      who=T("הרב עוזיאל פרידלנד", "Rabbi Uziel Friedland", "Rav Ouziel Friedland"),
      info=T("פעיל בעונה, נפתח לקראת פסח. תפילות, סעודות שבת ואוכל כשר. נקודת המפגש בתיאום.", "Open in season, from just before Pesach. Prayers, Shabbat meals and kosher food. Meeting point by arrangement.", "Ouvert en saison, à partir de Pessah. Offices, repas de Chabbat et nourriture casher. Point de rendez-vous à convenir."),
      wa="+33 7 83 47 53 56", email="chabadmykonos@gmail.com", web="https://chabad-mykonos.com/en/",
      src="https://chabad-mykonos.com/en/about/")
place(id="mykonos-food", dest="mykonos", cat="food", status="warn",
      name=T("אוכל כשר בחב״ד מיקונוס", "Kosher food at Chabad Mykonos", "Repas casher au Beth Habad de Mykonos"),
      info=T("ארוחות ואוכל מהיר בעונה. פרטי ההשגחה משתנים לפי העונה - כדאי לשאול.", "Meals and fast food in season. Supervision details vary by season - ask.", "Repas et restauration rapide en saison. Les détails de supervision varient - renseignez-vous."),
      wa="+33 7 83 47 53 56", src="https://chabad-mykonos.com/en/food/")
place(id="koshermykonos", dest="mykonos", cat="food", status="chk",
      name=T("KosherMykonos - ארוחות בהזמנה", "KosherMykonos - meals to order", "KosherMykonos - repas sur commande"),
      level=T("תעודת הכשרות שנמצאה היא מ-2025", "The certificate found dates from 2025", "Le certificat trouvé date de 2025"),
      info=T("ספק פרטי: קייטרינג, ארוחות וחנות מוצרים. לא מסעדה קבועה. כדאי לבקש תעודה בתוקף.", "Private supplier: catering, meals and a product shop. Not a permanent restaurant. Ask for a valid certificate.", "Fournisseur privé : traiteur, repas et produits. Pas un restaurant permanent. Demandez un certificat valide."),
      wa="+30 690 930 9531", email="hello@koshermykonos.com", web="https://koshermykonos.com/",
      src="https://koshermykonos.com/pages/kosher-mykonos-certification-2025")

# סנטוריני
place(id="koshermykonos-santorini", dest="santorini", cat="food", status="chk",
      name=T("KosherMykonos - שירות לסנטוריני", "KosherMykonos - Santorini service", "KosherMykonos - service à Santorin"),
      level=T("תעודת הכשרות שנמצאה היא מ-2025", "The certificate found dates from 2025", "Le certificat trouvé date de 2025"),
      info=T("ארוחות במשלוח או באיסוף בתיאום מראש.", "Meals by delivery or pickup, arranged in advance.", "Repas livrés ou à retirer, sur commande."),
      wa="+30 690 930 9531", email="hello@koshermykonos.com", web="https://koshermykonos.com/pages/santorini-kosher",
      src="https://koshermykonos.com/pages/santorini-kosher")

# ---------------------------------------------------------------- על מה הרשומה נשענת
# own = האתר של בית חב״ד עצמו (על המקום שלו) | sup = פרסום של הגוף המשגיח
# chabad = רשימה של בית חב״ד המקומי, שאינו הגוף המשגיח | self = פרסום של העסק עצמו
BASIS = {
    "own": T("האתר הרשמי של בית חב״ד", "The Chabad House's own website", "Site officiel du Beth Habad"),
    "sup": T("פרסום של הגוף המשגיח", "Published by the supervising body", "Publié par l'organisme de surveillance"),
    "chabad": T("רשימה של בית חב״ד המקומי (לא הגוף המשגיח)", "Listed by the local Chabad House (not the supervisor)", "Liste du Beth Habad local (pas l'organisme de surveillance)"),
    "self": T("פרסום של העסק עצמו", "Published by the business itself", "Publié par l'établissement lui-même"),
}
_B = {"chabad-athens": "own", "chabad-marousi": "own", "gostijo": "sup", "parakalo": "sup", "aspengr": "chabad", "ekosher": "self",
      "aspengr-hotel": "chabad", "chabad-thessaloniki": "own", "syn-yad-lezikaron": "own", "syn-monastiriotes": "own", "hashalom": "sup",
      "thess-pizza": "chabad", "ladino": "chabad", "thess-grocery": "own", "astoria": "chabad", "chabad-rhodes": "own", "jerusalem-rhodes": "sup",
      "chabad-crete": "own", "crete-taverna": "own", "lechaim": "self", "yamanis": "self", "crete-grocery": "own",
      "chabad-mykonos": "own", "mykonos-food": "own", "koshermykonos": "self", "koshermykonos-santorini": "self"}
_BN = {"lechaim": T("באתר מוצגת תמונת תעודה בלי תאריך תוקף. ההשגחה מיוחסת לרב שניאור טורנהיים מחב״ד כרתים.", "The site shows a certificate image with no expiry date. Supervision is attributed to Rabbi Shneor Turnheim of Chabad of Crete.", "Le site montre une image de certificat sans date d'expiration. La supervision est attribuée au Rav Chnéour Turnheim du Beth Habad de Crète."),
       "koshermykonos": T("התעודה שנמצאה באתר העסק היא מ-2025.", "The certificate found on the business's site dates from 2025.", "Le certificat trouvé sur le site de l'établissement date de 2025."),
       "koshermykonos-santorini": T("התעודה שנמצאה באתר העסק היא מ-2025.", "The certificate found on the business's site dates from 2025.", "Le certificat trouvé sur le site de l'établissement date de 2025.")}
for _p in P:
    _p["basis"] = _B[_p["id"]]
    if _p["id"] in _BN: _p["bnote"] = _BN[_p["id"]]

# ---------------------------------------------------------------- פסח 2027
PESACH = [
    # (dest, hotel, organizer, place, sup, dates, status, url)
    ("crete", "Aquila Rithymna Beach", "Olam Holidays", T("רתימנו", "Rethymno", "Réthymnon"), T("גלאט למהדרין, ללא קטניות ושרויה. הרב אליעזר וולף, דיין אמסטרדם", "Glatt mehadrin, no kitniyot or gebrokts. Rabbi Eliezer Wolff, dayan of Amsterdam", "Glatt mehadrin, sans kitniyot ni chrouya. Rav Eliezer Wolff, dayan d'Amsterdam"), "20.4-30.4.2027", "ok", "https://olamholidays.com/passover-2027-crete/rates/"),
    ("crete", "Avra Imperial", "Tour Plus", T("קולימברי, חאניה", "Kolymbari, Chania", "Kolymbari, La Canée"), T("גלאט למהדרין, ללא קטניות ושרויה, מצה שמורה. הרב פנחס לייבוש פדווא", "Glatt mehadrin, no kitniyot or gebrokts, shmura matza. Rabbi Pinchas Leibush Padwa", "Glatt mehadrin, sans kitniyot ni chrouya, matsa chemoura. Rav Pin'has Leibouch Padwa"), "20.4-29.4.2027", "ok", "https://www.tourplus.co.il/package/pesech-crete"),
    ("crete", "Zeus Eleva Mirabello Bay", "Yafeh Club", T("אגיוס ניקולאוס", "Agios Nikolaos", "Agios Nikolaos"), T("גלאט למהדרין, חלק בית יוסף. הרב חיים הורוביץ", "Glatt mehadrin, chalak Beit Yosef. Rabbi Chaim Horowitz", "Glatt mehadrin, 'halak Beth Yossef. Rav 'Haïm Horowitz"), "", "ok", "https://yafehclub.com/hotel-passover-2027/?lang=en"),
    ("crete", "Nana Royal / Nana Princess", "KLT Travel", T("חרסוניסוס", "Hersonissos", "Hersonissos"), T("גלאט למהדרין לפי המארגן. שם המשגיח לא פורסם", "Glatt mehadrin per the organiser. Supervisor not named", "Glatt mehadrin selon l'organisateur. Surveillant non précisé"), "", "ok", "https://klt-travel.com/he/pessah-2027/"),
    ("crete", "Creta Maris", "Shainfeld", T("חרסוניסוס", "Hersonissos", "Hersonissos"), T("גלאט, ללא קטניות ושרויה", "Glatt, no kitniyot or gebrokts", "Glatt, sans kitniyot ni chrouya"), "", "ok", "https://shainfeld.com/our-vacations/passover-show/"),
    ("rhodes", "Elysium Resort & Spa", "Kosher Travelers", T("קליתאה", "Kallithea", "Kallithea"), T("גלאט למהדרין, ללא קטניות ושרויה, חלב ישראל. הרב שמואל בורנשטיין", "Glatt mehadrin, no kitniyot or gebrokts, chalav Yisrael. Rabbi Shmuel Bornstein", "Glatt mehadrin, sans kitniyot ni chrouya, 'halav Israël. Rav Chmouel Bornstein"), "20.4-30.4.2027", "ok", "https://koshertravelers.com/pesach/elysium-rhodes/"),
    ("mykonos", "Royal Myconian", "Leisure Time Tours", T("אליה", "Elia Beach", "Elia Beach"), T("גלאט למהדרין. הרב אלי אלקייס, פריז", "Glatt mehadrin. Rabbi Eli Elkaim, Paris", "Glatt mehadrin. Rav Éli Elkaïm, Paris"), "21.4-30.4.2027", "ok", "https://www.leisuretimetours.com/passover/royal-myconian-resort-spa/"),
    ("islands", "Club Hotel Casino Loutraki", "TO Club", T("לוטראקי", "Loutraki", "Loutraki"), T("בית הדין של פריז לפי המארגן", "Paris Beth Din per the organiser", "Beth Din de Paris selon l'organisateur"), "20.4-30.4.2027", "ok", "https://www.toclub.fr/pessah-loutraki-2027/"),
    ("islands", "SEAFOS Luxury Resort", "Cantina Giuliano", T("קנדיה, ליד נאפפליו", "Kantia, near Nafplio", "Kantia, près de Nauplie"), T("גלאט למהדרין, ללא קטניות ושרויה. הרב אליעזר וולף", "Glatt mehadrin, no kitniyot or gebrokts. Rabbi Eliezer Wolff", "Glatt mehadrin, sans kitniyot ni chrouya. Rav Eliezer Wolff"), "20.4-30.4.2027", "ok", "https://cantinagiuliano.com/pesach-2027-in-greece/"),
]

SUPERMARKETS = [
    ("AB Vassilopoulos", "https://www.ab.gr/storelocator"),
    ("Sklavenitis", "https://www.sklavenitis.gr/stores/"),
]
KOSHER_LIST = "https://www.chabad.gr/templates/articlecco_cdo/aid/6789327/jewish/Kosher-Products-list.htm"
