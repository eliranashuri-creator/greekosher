# -*- coding: utf-8 -*-
"""תוכן מורחב ליעדים: תמונות (ויקימדיה, רישיון חופשי), מלונות ליד המקומות הכשרים, אזורי לינה, טיפים ושאלות נפוצות."""
from data import T

WM = "https://upload.wikimedia.org/wikipedia/commons/thumb/"
def wm(path, alt, by, lic):
    fn = path.split("/")[-1]
    return {"u": WM + path + "/1280px-" + fn, "src": "https://commons.wikimedia.org/wiki/File:" + fn, "alt": alt, "by": by or "Public domain", "lic": lic}

PHOTOS = {
    "athens": [
        wm("c/c6/Attica_06-13_Athens_50_View_from_Philopappos_-_Acropolis_Hill.jpg", T("האקרופוליס והפרתנון במבט מגבעת פילופאפוס, אתונה, יוון", "The Acropolis and Parthenon seen from Philopappos Hill, Athens, Greece", "L'Acropole et le Parthénon vus de la colline de Philopappos, Athènes, Grèce"), "A.Savin", "CC BY-SA 3.0"),
        wm("a/ae/Restaurants_on_Mnisikleous_Street_in_Athens%2C_20240601_0917_0009.jpg", T("מדרגות ומסעדות ברחוב מניסיקלאוס בשכונת פלאקה, אתונה", "Steps and restaurants on Mnisikleous Street in Plaka, Athens", "Escaliers et restaurants de la rue Mnisikleous à Plaka, Athènes"), "Jakub Hałun", "CC BY 4.0"),
        wm("9/9c/Attica_06-13_Athens_57_View_from_Philopappos_-_Parthenon.jpg", T("חזית הפרתנון על גבעת האקרופוליס באתונה", "The Parthenon on the Acropolis in Athens", "Le Parthénon sur l'Acropole d'Athènes"), "A.Savin", "CC BY-SA 3.0"),
    ],
    "thessaloniki": [
        wm("0/01/The_White_Tower_of_Thessaloniki_-_4.jpg", T("המגדל הלבן על טיילת הים של סלוניקי, יוון", "The White Tower on the Thessaloniki waterfront, Greece", "La Tour Blanche sur le front de mer de Thessalonique, Grèce"), "Annatsach", "CC BY-SA 4.0"),
        wm("a/aa/Thessaloniki_Aristotelous_Square_with_Electra_Palace_hotel.jpg", T("כיכר אריסטוטלוס במרכז סלוניקי, מול המפרץ", "Aristotelous Square in central Thessaloniki, facing the bay", "La place Aristote au centre de Thessalonique, face à la baie"), "Ymblanter", "CC BY-SA 4.0"),
        wm("d/d9/Arch_of_Galerius_in_September_%283%29.jpg", T("שער גלריוס הרומי (קמארה) בסלוניקי", "The Roman Arch of Galerius (Kamara) in Thessaloniki", "L'arc romain de Galère (Kamara) à Thessalonique"), "Armineaghayan", "CC BY-SA 4.0"),
    ],
    "rhodes": [
        wm("7/75/Rhodes_Old_Town_Street_of_Knights_6.JPG", T("רחוב האבירים בעיר העתיקה של רודוס, יוון", "The Street of the Knights in Rhodes Old Town, Greece", "La rue des Chevaliers dans la vieille ville de Rhodes, Grèce"), "", "Public domain"),
        wm("d/d7/Lindos_View_of_the_Acropolis_and_town_from_the_north-east._Rhodes%2C_Greece.jpg", T("הכפר הלבן לינדוס והאקרופוליס שמעליו, רודוס", "The white village of Lindos and its acropolis, Rhodes", "Le village blanc de Lindos et son acropole, Rhodes"), "Ввласенко", "CC BY-SA 3.0"),
        wm("6/6a/PANO_Kahal_Shalom_Synagogue.jpg", T("בית הכנסת קהל שלום ברובע היהודי של רודוס, בית הכנסת הפעיל העתיק ביוון", "Kahal Shalom synagogue in the Jewish quarter of Rhodes, the oldest synagogue still in use in Greece", "La synagogue Kahal Shalom dans le quartier juif de Rhodes, la plus ancienne synagogue en activité de Grèce"), "Yywilk", "CC BY-SA 4.0"),
    ],
    "crete": [
        wm("4/41/Chania_-_Venetian_harbor_2.jpg", T("הנמל הוונציאני והמגדלור של חאניה, כרתים", "The Venetian harbour and lighthouse of Chania, Crete", "Le port vénitien et le phare de La Canée, Crète"), "Lapplaender", "CC BY-SA 3.0 de"),
        wm("1/1c/Knossos_R03.jpg", T("הארמון המינואי בקנוסוס ליד הרקליון, כרתים", "The Minoan palace of Knossos near Heraklion, Crete", "Le palais minoen de Cnossos près d'Héraklion, Crète"), "Marc Ryckaert (MJJR)", "CC BY 3.0"),
        wm("8/8a/Aerial_view_of_Balos_Beach_and_Lagoon_on_Crete%2C_Greece.jpg", T("לגונת באלוס הטורקיזית במערב כרתים, מבט מהאוויר", "Aerial view of the turquoise Balos lagoon in western Crete", "Vue aérienne du lagon turquoise de Balos, ouest de la Crète"), "dronepicr", "CC BY 2.0"),
    ],
    "mykonos": [
        wm("d/db/Mykonos_06_2017_3621.jpg", T("טחנות הרוח של קאטו מילי מעל העיירה של מיקונוס, יוון", "The Kato Mili windmills above Mykonos town, Greece", "Les moulins de Kato Mili au-dessus de la ville de Mykonos, Grèce"), "Mariordo (Mario Roberto Durán Ortiz)", "CC BY-SA 4.0"),
        wm("3/38/Sunset_of_Mykonos.jpg", T("ונציה הקטנה במיקונוס בשקיעה", "Little Venice on Mykonos at sunset", "La Petite Venise de Mykonos au coucher du soleil"), "Roberto Faccenda", "CC BY-SA 2.0"),
        wm("9/96/Delos_3017.jpg", T("האתר הארכאולוגי באי דלוס, שייט יום ממיקונוס", "The archaeological site on Delos, a day trip from Mykonos", "Le site archéologique de Délos, excursion depuis Mykonos"), "Geraki", "CC BY-SA 3.0 gr"),
    ],
    "santorini": [
        wm("7/79/Oia_-_Santorini_-_Greece_-_16.jpg", T("בתים לבנים וכנסיות עם כיפות כחולות באויה, סנטוריני", "White houses and blue-domed churches in Oia, Santorini", "Maisons blanches et églises à coupole bleue à Oia, Santorin"), "Norbert Nagel", "CC BY-SA 3.0"),
        wm("d/d5/Fira_and_crater_rim_seen_from_the_caldera_-_Santorini_-_Greece_-_02.jpg", T("העיירה פירה על שפת הקלדרה בסנטוריני, מבט מהים", "Fira on the caldera rim of Santorini, seen from the sea", "Fira au bord de la caldeira de Santorin, vue de la mer"), "Norbert Nagel", "CC BY-SA 3.0"),
        wm("3/38/Santorin_%28GR%29%2C_Fira%2C_Caldera_--_2017_--_2608.jpg", T("הקלדרה של סנטוריני במבט מפירה", "The Santorini caldera seen from Fira", "La caldeira de Santorin vue de Fira"), "Dietmar Rabich", "CC BY-SA 4.0"),
    ],
    "corfu": [
        wm("3/30/Liston_Korfu.jpg", T("טיילת הליסטון בעיר העתיקה של קורפו, יוון", "The Liston arcade in Corfu Old Town, Greece", "Les arcades du Liston dans la vieille ville de Corfou, Grèce"), "Hajotthu", "CC BY-SA 3.0"),
        wm("d/de/Corfu_Old_Fortress_R02.jpg", T("המבצר הישן של קורפו מעל הים", "The Old Fortress of Corfu above the sea", "La vieille forteresse de Corfou au-dessus de la mer"), "Marc Ryckaert (MJJR)", "CC BY 3.0"),
        wm("1/1f/Paleokastritsa%2C_Corfu_-_Greece.jpg", T("מפרצי פלאוקסטריצה בחוף המערבי של קורפו", "The bays of Paleokastritsa on Corfu's west coast", "Les baies de Paléokastritsa sur la côte ouest de Corfou"), "Jocelyn777", "CC BY-SA 4.0"),
    ],
    "islands": [
        wm("1/1e/Naxos_%CE%9D%CE%AC%CE%BE%CE%BF%CF%82_Chora_2020-08-20_34_Portara_%CE%A0%CE%BF%CF%81%CF%84%CE%AC%CF%81%CE%B1_Blues_Star_Ferry_Delos.jpg", T("שער הפורטרה ליד העיר נקסוס, האיים הקיקלאדיים", "The Portara gateway by Naxos town, Cyclades", "La Portara près de la ville de Naxos, Cyclades"), "Manfred Werner (Tsui)", "CC BY-SA 4.0"),
        wm("9/9d/Naoussa_Harbour_-_panoramio.jpg", T("נמל הדייגים של נאוסה באי פארוס, יוון", "The fishing harbour of Naoussa on Paros, Greece", "Le port de pêche de Naoussa à Paros, Grèce"), "ian freeman", "CC BY-SA 3.0"),
        wm("5/5d/Navagio_beach_Zakynthos_3.jpg", T("חוף נבאג'יו וספינה הטרופה בזקינתוס, יוון", "Navagio beach and its shipwreck on Zakynthos, Greece", "La plage de Navagio et son épave à Zante, Grèce"), "kallerna", "CC BY-SA 4.0"),
    ],
}

# מלונות: מרחק הליכה (מטרים, דקות) מהמלון לבית חב״ד. נמדד במפה ב-26.12.2026.
# מרחקים מודדים במפה בלבד. אין ציונים או ביקורות.
TIER = {"budget": T("משתלם", "Budget", "Économique"), "mid": T("ביניים", "Mid-range", "Intermédiaire"), "lux": T("יוקרה", "Luxury", "Luxe")}
H = lambda name, slug, tier, dist, mins, note=None: {"name": name, "slug": slug, "tier": tier, "dist": dist, "mins": mins, "note": note}
HOTELS = {
    "athens": [
        H("Bonnie Athens by Stay Unique", "bonnie-by-nin-amp-bau", "budget", 60, 1),
        H("Ernest Suites Psiri", "ernest-suites-psiri", "budget", 80, 1),
        H("18 Micon Str.", "18-micon-str", "mid", 20, 1, T("ברחוב מיקונוס (Mykonou) - אותו רחוב של בית הקפה Parakalo", "On Mykonou Street - the same street as Parakalo café", "Rue Mykonou - la même rue que le café Parakalo")),
        H("Living Stone Boutique Hotel", "living-stone-christokopidou", "mid", 80, 1),
        H("Bellén Athens Hotel", "bellen-athens-eotel", "mid", 80, 1),
        H("Amaris Hotel & Spa", "noble-amp-spa-by-athens-prime", "lux", 80, 1),
    ],
    "thessaloniki": [
        H("Astoria Hotel Thessaloniki", "astoria", "mid", 0, 0, T("בית חב״ד והמסעדה הכשרה בתוך המלון. ארוחת בוקר כשרה בהזמנה מראש דרך חב״ד", "Chabad and the kosher restaurant are inside. Kosher breakfast by advance booking via Chabad", "Beth Habad et restaurant casher dans l'hôtel. Petit-déjeuner casher sur réservation via le Beth Habad")),
        H("Plaza Hotel, Philian Hotels", "plaza-art", "budget", 170, 2),
        H("Le Palace Hotel", "lepalacethessaloniki", "budget", 470, 7),
        H("Noa Hotel", "noa-hotel", "mid", 190, 3),
        H("Bahar Boutique Hotel", "bahar-boutique", "mid", 230, 3),
        H("Mediterranean Palace", "mediterraneanpalace_thessaloniki", "lux", 50, 1),
    ],
    "rhodes": [
        H("Caravel Hotel Apartments", "caravel", "budget", 120, 2),
        H("Blue Eyes Apartments", "blue-eyes-apartments", "budget", 150, 2),
        H("Atlantica Princess Hotel", "atlantica-princess", "mid", 1700, 23),
        H("Villa Di Mare Seaside Suites", "villa-di-mare-luxury-suites", "lux", 20, 1),
        H("Olympic Palace Hotel", "olympic-palace", "lux", 500, 7),
    ],
    "crete": [
        H("Charm Hotel Hersonissos", "solano", "budget", 350, 5),
        H("Dorian Boutique Hotel-Apartments", "dorian-hersonissos", "budget", 100, 2),
        H("ELEANA Beach Suites", "eleana-beach-suites-limenas-khersonesou", "mid", 90, 1),
        H("Lotus Rise Hotel", "memory-hersonissos1", "mid", 250, 4, T("מבוגרים בלבד", "Adults only", "Adultes uniquement")),
        H("Vasia Boulevard Hotel", "maragakis-beach", "lux", 130, 2, T("מבוגרים בלבד", "Adults only", "Adultes uniquement")),
        H("Creta Maris Resort", "creta-maris-beach-resort", "lux", 1300, 18, T("מארח גם תוכנית פסח כשרה", "Also hosts a kosher Pesach programme", "Accueille aussi un programme de Pessah casher")),
    ],
}

# אזורי לינה, טיפים ושאלות נפוצות
EXTRA = {
    "athens": {
        "h1": T("אוכל כשר ומסעדות כשרות באתונה", "Kosher food and kosher restaurants in Athens", "Casher et restaurants casher à Athènes"),
        "seo": T("אוכל כשר באתונה - בית חב״ד, מסעדות כשרות ומלונות קרובים", "Kosher food in Athens, Greece: Chabad, restaurants & hotels", "Casher à Athènes - Beth Habad, restaurants casher et hôtels proches"),
        "desc": T("אוכל כשר באתונה: בית חב״ד בפסירי, 3 מסעדות כשרות, מכולת כשרה, סעודות שבת בהרשמה ומלונות במרחק הליכה מבית חב״ד.",
                  "Kosher food in Athens: the Chabad House in Psiri, 3 kosher restaurants, a kosher grocery, Shabbat meals and hotels within walking distance.",
                  "Casher à Athènes : le Beth Habad de Psiri, 3 restaurants casher, une épicerie casher, les repas de Chabbat et des hôtels proches."),
        "stay": T("הכי נוח לישון בפסירי, ממש סביב בית חב״ד, או במונסטירקי ובטיסיו שבמרחק הליכה קצר. מפלאקה ההליכה לבית חב״ד לוקחת כרבע שעה. בפסירי יש הרבה ברים ומסעדות, ולכן בסופי שבוע יכול להיות רועש בלילה - כדאי לבקש חדר פנימי.",
                  "The easiest place to stay is Psiri, right around the Chabad House, or Monastiraki and Thissio a short walk away. From Plaka the walk takes about 15 minutes. Psiri is full of bars and restaurants, so weekend nights can be noisy - ask for a room at the back.",
                  "Le plus pratique est de loger à Psiri, autour du Beth Habad, ou à Monastiraki et Thissio, à quelques minutes à pied. Depuis Plaka, comptez environ un quart d'heure. Psiri est plein de bars et de restaurants : le week-end peut être bruyant la nuit, demandez une chambre sur cour."),
        "tips": [T("Gostijo סגורה בשישי ובשבת. לשבת נרשמים לסעודות בבית חב״ד מראש.", "Gostijo is closed Friday and Shabbat. For Shabbat, register in advance for the Chabad meals.", "Gostijo est fermé vendredi et Chabbat. Pour Chabbat, inscrivez-vous à l'avance aux repas du Beth Habad."),
                 T("לטיולי יום ולאיים אפשר לקחת אוכל ארוז מ-E-Kosher, שנמצאת באותו בניין של בית חב״ד.", "For day trips and the islands, pick up packed food from E-Kosher in the Chabad House building.", "Pour les excursions et les îles, prenez des plats emballés chez E-Kosher, dans l'immeuble du Beth Habad."),
                 T("באקרופוליס אין צל. מגיעים מוקדם, עם מים וכובע.", "There is no shade on the Acropolis. Go early, with water and a hat.", "Il n'y a pas d'ombre sur l'Acropole. Venez tôt, avec de l'eau et un chapeau.")],
        "faq": [(T("איפה יש מסעדה כשרה באתונה?", "Where is there a kosher restaurant in Athens?", "Où trouver un restaurant casher à Athènes ?"),
                 T("באתונה יש שלוש מסעדות כשרות: Gostijo הבשרית בבניין של בית חב״ד בפסירי, בית הקפה החלבי Parakalo ברחוב מיקונוס הסמוך, והביסטרו החלבי ASPENGR ליד מונסטירקי.", "Athens has three kosher restaurants: Gostijo (meat) in the Chabad House building in Psiri, Parakalo (dairy café) on nearby Mykonou Street, and the ASPENGR dairy bistro near Monastiraki.", "Athènes compte trois restaurants casher : Gostijo (viande) dans l'immeuble du Beth Habad à Psiri, le café lacté Parakalo rue Mykonou, et le bistrot lacté ASPENGR près de Monastiraki.")),
                (T("איפה בית חב״ד באתונה?", "Where is the Chabad House in Athens?", "Où est le Beth Habad d'Athènes ?"),
                 T("ברחוב איסופו (Aisopou) 10 בשכונת פסירי, כמה דקות הליכה מכיכר מונסטירקי. טלפון: +30 210 323 3825.", "At Aisopou 10 in Psiri, a few minutes' walk from Monastiraki Square. Phone: +30 210 323 3825.", "Au 10 rue Aisopou à Psiri, à quelques minutes de la place Monastiraki. Téléphone : +30 210 323 3825.")),
                (T("איפה לישון באתונה כדי ללכת ברגל לשבת?", "Where to stay in Athens to walk to Shabbat?", "Où loger à Athènes pour aller à pied à Chabbat ?"),
                 T("בפסירי, במונסטירקי או בטיסיו. כל המלונות בעמוד נמצאים כדקה הליכה מבית חב״ד.", "In Psiri, Monastiraki or Thissio. The hotels on this page are about a one-minute walk from the Chabad House.", "À Psiri, Monastiraki ou Thissio. Les hôtels de cette page sont à environ une minute à pied du Beth Habad.")),
                (T("אפשר לקנות מוצרים כשרים באתונה?", "Can I buy kosher products in Athens?", "Peut-on acheter des produits casher à Athènes ?"),
                 T("כן. במכולת E-Kosher שבבניין של בית חב״ד, ובסופרמרקטים לפי רשימת המוצרים של חב״ד יוון.", "Yes - at the E-Kosher grocery in the Chabad House building, and in supermarkets using the Chabad of Greece products list.", "Oui - à l'épicerie E-Kosher dans l'immeuble du Beth Habad, et au supermarché avec la liste de Chabad Grèce."))],
    },
    "thessaloniki": {
        "h1": T("אוכל כשר ובית חב״ד בסלוניקי", "Kosher food and Chabad in Thessaloniki", "Casher et Beth Habad à Thessalonique"),
        "seo": T("אוכל כשר בסלוניקי - בית חב״ד, מסעדה כשרה ומורשת יהודית", "Kosher Thessaloniki - Chabad, kosher restaurant & Jewish heritage", "Casher à Thessalonique - Beth Habad, restaurant casher et patrimoine juif"),
        "stay": T("כדאי לישון ליד מלון אסטוריה, בלדדיקה (Ladadika) שליד הנמל או סביב כיכר אריסטוטלוס. אסטוריה עצמו הוא הבחירה הכי נוחה לשבת, כי בית חב״ד והמסעדה בתוכו. בתי הכנסת יד לזיכרון ומונסטיריוטס נמצאים במרכז, במרחק הליכה.",
                  "Stay near the Astoria Hotel, in Ladadika by the port or around Aristotelous Square. The Astoria itself is the easiest choice for Shabbat, since Chabad and the restaurant are inside. The Yad Lezikaron and Monastiriotes synagogues are in the centre, within walking distance.",
                  "Logez près de l'hôtel Astoria, à Ladadika près du port ou autour de la place Aristote. L'Astoria est le plus pratique pour Chabbat, puisque le Beth Habad et le restaurant s'y trouvent. Les synagogues Yad Lezikaron et Monastiriotes sont dans le centre, à pied."),
        "tips": [T("אפשר להזמין משלוח של פיצה, פסטה וסלטים חלביים דרך חב״ד.", "Dairy pizza, pasta and salads can be delivered through Chabad.", "Pizzas, pâtes et salades lactées peuvent être livrées via le Beth Habad."),
                 T("המוזיאון היהודי ואנדרטת השואה הם חלק חשוב מהביקור בעיר.", "The Jewish Museum and the Holocaust memorial are an important part of a visit.", "Le Musée juif et le mémorial de la Shoah sont une étape importante."),
                 T("יש מקווה לגברים במעיין חם מחוץ לעיר. הפרטים באתר חב״ד סלוניקי.", "There is a men's mikveh in a hot spring outside the city - details on the Chabad of Thessaloniki site.", "Il existe un mikvé pour hommes dans une source chaude hors de la ville - détails sur le site du Beth Habad.")],
        "faq": [(T("יש מסעדה כשרה בסלוניקי?", "Is there a kosher restaurant in Thessaloniki?", "Y a-t-il un restaurant casher à Thessalonique ?"),
                 T("כן. מסעדת Hashalom הבשרית פועלת במלון אסטוריה, באותו מבנה של בית חב״ד. ההשגחה היא של חב״ד סלוניקי, בראשות הרב יואל קפלן.", "Yes - the Hashalom meat restaurant at the Astoria Hotel, in the same building as the Chabad House. It is supervised by Chabad of Thessaloniki under Rabbi Yoel Kaplan.", "Oui - le restaurant viande Hashalom à l'hôtel Astoria, dans le même bâtiment que le Beth Habad. La supervision est assurée par le Beth Habad de Thessalonique, sous la direction du Rav Yoël Kaplan.")),
                (T("איפה בית חב״ד בסלוניקי?", "Where is the Chabad House in Thessaloniki?", "Où est le Beth Habad de Thessalonique ?"),
                 T("ברחוב סלמינוס (Salaminos) 9, בתוך מלון אסטוריה ליד הנמל. ניהול: הרב יואל קפלן.", "At Salaminos 9, inside the Astoria Hotel near the port, run by Rabbi Yoel Kaplan.", "Au 9 rue Salaminos, dans l'hôtel Astoria près du port, dirigé par le Rav Yoël Kaplan.")),
                (T("יש בסלוניקי בתי כנסת פעילים?", "Are there active synagogues in Thessaloniki?", "Y a-t-il des synagogues actives à Thessalonique ?"),
                 T("כן: יד לזיכרון ומונסטיריוטס, ובית הכנסת של חב״ד במלון אסטוריה.", "Yes: Yad Lezikaron, Monastiriotes, and the Chabad synagogue at the Astoria Hotel.", "Oui : Yad Lezikaron, Monastiriotes et la synagogue Habad à l'hôtel Astoria."))],
    },
    "rhodes": {
        "h1": T("אוכל כשר ברודוס", "Kosher Rhodes", "Rhodes casher"),
        "seo": T("אוכל כשר ברודוס - בית חב״ד, מסעדת ירושלים ומלונות קרובים", "Kosher Rhodes - Chabad, Jerusalem restaurant & nearby hotels", "Casher à Rhodes - Beth Habad, restaurant Jérusalem et hôtels proches"),
        "stay": T("בית חב״ד נמצא באזור איקסיה, על הכביש לאורך החוף המערבי, כחמישה קילומטרים מהעיר העתיקה. מי שרוצה ללכת ברגל לסעודת שבת ישן באיקסיה עצמה, שיש בה מלונות חוף רבים. מי שמעדיף את העיר העתיקה צריך להתארגן מראש עם אוכל לשבת לקחת.",
                  "The Chabad House is in the Ixia area, on the west-coast road about 5 km from the Old Town. To walk to the Shabbat meal, stay in Ixia itself, which has plenty of beach hotels. If you prefer the Old Town, arrange Shabbat food to go in advance.",
                  "Le Beth Habad se trouve dans le secteur d'Ixia, sur la route de la côte ouest, à environ 5 km de la vieille ville. Pour aller à pied au repas de Chabbat, logez à Ixia, qui compte de nombreux hôtels de plage. Si vous préférez la vieille ville, prévoyez des plats de Chabbat à emporter."),
        "tips": [T("במסעדת ירושלים עמוס בערב, ולכן עדיף להגיע לפני 20:00.", "The Jerusalem restaurant gets busy in the evening - come before 20:00.", "Le restaurant Jérusalem est très fréquenté le soir - venez avant 20h."),
                 T("בית הכנסת קהל שלום ברובע היהודי של העיר העתיקה הוא בית הכנסת העתיק ביוון, ולידו מוזיאון יהודי רודוס.", "Kahal Shalom in the Old Town's Jewish quarter is the oldest synagogue in Greece, with the Jewish Museum of Rhodes next door.", "Kahal Shalom, dans le quartier juif de la vieille ville, est la plus ancienne synagogue de Grèce, avec le Musée juif de Rhodes à côté."),
                 T("ללינדוס נוסעים כשעה. כדאי לקחת אוכל מחב״ד ליום טיול.", "Lindos is about an hour's drive - take food from Chabad for the day.", "Lindos est à environ une heure de route - emportez de quoi manger du Beth Habad.")],
        "faq": [(T("איפה בית חב״ד ברודוס?", "Where is the Chabad House in Rhodes?", "Où est le Beth Habad de Rhodes ?"),
                 T("בשדרות איראקלידון (Iraklidon) 84, באזור איקסיה שבאיאליסוס, כחמישה קילומטרים מהעיר העתיקה. ניהול: הרב אורי מדינה.", "At Leoforos Iraklidon 84 in the Ixia area of Ialysos, about 5 km from the Old Town, run by Rabbi Uri Medina.", "Au 84 avenue Iraklidon, secteur d'Ixia à Ialyssos, à environ 5 km de la vieille ville, dirigé par le Rav Ouri Medina.")),
                (T("יש מסעדה כשרה ברודוס?", "Is there a kosher restaurant in Rhodes?", "Y a-t-il un restaurant casher à Rhodes ?"),
                 T("כן. מסעדת ירושלים הבשרית פועלת בבית חב״ד. הבשר והעוף גלאט, בשחיטת ליובאוויטש.", "Yes - the Jerusalem meat restaurant at the Chabad House, with glatt meat and poultry (Lubavitch shechita).", "Oui - le restaurant viande Jérusalem au Beth Habad, viande et volaille glatt (che'hita Loubavitch).")),
                (T("איפה לישון ברודוס לשבת?", "Where to stay in Rhodes for Shabbat?", "Où loger à Rhodes pour Chabbat ?"),
                 T("באיקסיה, ליד בית חב״ד. רוב המלונות בעמוד נמצאים 1-7 דקות הליכה ממנו.", "In Ixia, near the Chabad House. Most hotels on this page are a 1-7 minute walk away.", "À Ixia, près du Beth Habad. La plupart des hôtels de cette page sont à 1-7 minutes à pied.")),
                (T("יש תוכניות פסח כשרות ברודוס?", "Are there kosher Pesach programmes on Rhodes?", "Y a-t-il des programmes de Pessah casher à Rhodes ?"),
                 T("כן, לפסח 2027 פורסמו כמה תוכניות במלונות באי. הרשימה המלאה מופיעה בעמוד.", "Yes, several hotel programmes have been announced for Pesach 2027 - see the list on this page.", "Oui, plusieurs programmes ont été annoncés pour Pessah 2027 - voir la liste sur cette page."))],
    },
    "crete": {
        "h1": T("אוכל כשר ובית חב״ד בכרתים", "Kosher food and Chabad in Crete", "Casher et Beth Habad en Crète"),
        "seo": T("אוכל כשר בכרתים - בית חב״ד בחרסוניסוס, מסעדות כשרות ומלונות", "Kosher Crete - Chabad Hersonissos, kosher restaurants & hotels", "Casher en Crète - Beth Habad d'Hersonissos, restaurants casher et hôtels"),
        "stay": T("מי ששומר כשרות ישן בדרך כלל בחרסוניסוס, ליד בית חב״ד והטברנה. העיר נמצאת על החוף הצפוני, כחצי שעה מנמל התעופה של הרקליון. משם אפשר לצאת לטיולי יום לקנוסוס, לספינלונגה ולאלונדה. מי שמתכנן כמה ימים בחאניה או ברתימנו במערב האי צריך להזמין אוכל מראש.",
                  "Kosher-keeping travellers usually stay in Hersonissos, near the Chabad House and taverna, on the north coast about half an hour from Heraklion airport. It's a good base for day trips to Knossos, Spinalonga and Elounda. If you plan a few days in Chania or Rethymno in the west, order food in advance.",
                  "Les voyageurs casher logent généralement à Hersonissos, près du Beth Habad et de la taverne, sur la côte nord à environ une demi-heure de l'aéroport d'Héraklion. C'est une bonne base pour Cnossos, Spinalonga et Elounda. Pour quelques jours à La Canée ou Réthymnon, commandez à l'avance."),
        "tips": [T("בחורף בית חב״ד עובר למתכונת חורף. בודקים בוואטסאפ לפני ההגעה.", "In winter the Chabad House runs a reduced schedule - check on WhatsApp before you arrive.", "En hiver, le Beth Habad fonctionne en mode réduit - vérifiez par WhatsApp avant d'arriver."),
                 T("ביום שישי יש שוק אוכל לשבת, וערכות שבת נשלחות לפי אזור.", "There's a Friday food market for Shabbat, and Shabbat kits are delivered by area.", "Un marché alimentaire a lieu le vendredi, et des kits de Chabbat sont livrés selon la zone."),
                 T("כרתים גדולה. מחאניה לחרסוניסוס יש כשעתיים וחצי נסיעה.", "Crete is big - Chania to Hersonissos is about two and a half hours' drive.", "La Crète est grande - comptez environ deux heures et demie de La Canée à Hersonissos.")],
        "faq": [(T("איפה בית חב״ד בכרתים?", "Where is the Chabad House in Crete?", "Où est le Beth Habad de Crète ?"),
                 T("ברחוב אלפתריו ונזלו (Eleftheriou Venizelou) 44 בלימנס חרסוניסו (Limenas Chersonisou). יש בו טברנה כשרה ומכולת.", "At Eleftheriou Venizelou 44 in Limenas Chersonisou, with a kosher taverna and a grocery.", "Au 44 rue Eleftheriou Venizelou à Limenas Chersonisou, avec une taverne casher et une épicerie.")),
                (T("יש מסעדה כשרה למהדרין בכרתים?", "Is there a mehadrin kosher restaurant in Crete?", "Y a-t-il un restaurant casher mehadrin en Crète ?"),
                 T("כן. לחיים (Le Chaim) באנליפסי, בהשגחת EK למהדרין של הרב שניאור טורנהיים.", "Yes - Le Chaim in Analipsi, certified mehadrin by EK under Rabbi Shneor Turnheim.", "Oui - Le Chaim à Analipsi, certifié mehadrin par EK sous le Rav Chnéour Turnheim.")),
                (T("יש אוכל כשר בחאניה?", "Is there kosher food in Chania?", "Y a-t-il de la nourriture casher à La Canée ?"),
                 T("לא אותר עסק כשר קבוע בחאניה. מזמינים משלוח מראש. בחאניה יש בית הכנסת ההיסטורי עץ חיים.", "No regular kosher business was found in Chania - order a delivery in advance. Chania has the historic Etz Hayyim Synagogue.", "Aucun commerce casher permanent n'a été trouvé à La Canée - commandez une livraison. La ville abrite la synagogue historique Etz Hayyim.")),
                (T("יש פסח כשר בכרתים?", "Is there a kosher Pesach in Crete?", "Y a-t-il un Pessah casher en Crète ?"),
                 T("כן. לפסח 2027 פורסמו בכרתים כמה תוכניות כשרות במלונות. הרשימה המלאה מופיעה בעמוד.", "Yes, several kosher hotel programmes have been announced in Crete for Pesach 2027 - see the list on this page.", "Oui, plusieurs programmes casher ont été annoncés en Crète pour Pessah 2027 - voir la liste sur cette page."))],
    },
    "mykonos": {
        "seo": T("אוכל כשר במיקונוס - בית חב״ד עונתי ושבת", "Kosher Mykonos - seasonal Chabad & Shabbat", "Casher à Mykonos - Beth Habad saisonnier et Chabbat"),
        "stay": T("מיקום בית חב״ד נמסר בתיאום, ולכן כדאי לשאול אותם לפני שמזמינים לינה לשבת. רוב המבקרים ישנים בעיר מיקונוס (Chora) או בחופי הדרום.",
                  "The Chabad House location is shared on request, so ask them before booking a place for Shabbat. Most visitors stay in Mykonos Town (Chora) or on the south beaches.",
                  "L'emplacement du Beth Habad est communiqué sur demande : renseignez-vous avant de réserver pour Chabbat. La plupart des visiteurs logent à Mykonos-ville (Chora) ou sur les plages du sud."),
        "tips": [T("מחוץ לעונה אין שירות קבוע. בעונה, מפסח ועד אחרי סוכות, בודקים מול הבית מה פתוח.", "Outside the season there is no regular service. In season, from Pesach until after Sukkot, check with them what's on.", "Hors saison, pas de service régulier. En saison, de Pessah à l'après-Souccot, renseignez-vous sur ce qui est ouvert."),
                 T("בפסח מתקיימות באי תוכניות כשרות במלונות.", "Kosher hotel programmes run on the island over Pesach.", "Des programmes casher ont lieu à l'hôtel pendant Pessah.")],
        "faq": [(T("יש בית חב״ד במיקונוס?", "Is there a Chabad House on Mykonos?", "Y a-t-il un Beth Habad à Mykonos ?"),
                 T("כן, עונתי. הוא פתוח בדרך כלל מפסח ועד אחרי סוכות, בניהול הרב עוזיאל פרידלנד.", "Yes, seasonally - generally open from Pesach until after Sukkot, led by Rabbi Uziel Friedland.", "Oui, en saison - il est généralement ouvert de Pessah à l'après-Souccot, dirigé par le Rav Ouziel Friedland.")),
                (T("איך מזמינים סעודת שבת במיקונוס?", "How do I book a Shabbat meal on Mykonos?", "Comment réserver un repas de Chabbat à Mykonos ?"),
                 T("בוואטסאפ או במייל של בית חב״ד, כמה ימים מראש.", "By WhatsApp or email to the Chabad House, a few days ahead.", "Par WhatsApp ou e-mail au Beth Habad, quelques jours avant."))],
    },
    "santorini": {
        "h1": T("סנטוריני", "Kosher Santorini", "Santorin"),
        "seo": T("אוכל כשר בסנטוריני - איך מתארגנים לשבת ולארוחות", "Kosher Santorini - how to plan meals and Shabbat", "Casher à Santorin - organiser repas et Chabbat"),
        "stay": T("בפירה ובאימרוביגלי (Imerovigli) יש הכי הרבה אפשרויות, ואויה יקרה וצפופה יותר. לשבת עדיף לבחור חדר עם מטבחון ומקרר ולבדוק מראש איך נכנסים לחדר.",
                  "Fira and Imerovigli have the widest choice; Oia is pricier and busier. For Shabbat, pick a room with a kitchenette and fridge, and check how you'll get into the room.",
                  "Fira et Imerovigli offrent le plus de choix ; Oia est plus chère et plus fréquentée. Pour Chabbat, choisissez une chambre avec kitchenette et réfrigérateur, et vérifiez l'accès."),
        "tips": [T("מזמינים אוכל כמה ימים לפני ההגעה, ומתאמים את שעת המסירה מול המעבורת.", "Order food a few days before you arrive and time the handover with your ferry.", "Commandez quelques jours avant et coordonnez la remise avec votre ferry."),
                 T("את רשימת המוצרים הכשרים של חב״ד יוון אפשר להשתמש גם בסופרים באי.", "The Chabad of Greece products list works in the island's supermarkets too.", "La liste de Chabad Grèce fonctionne aussi dans les supermarchés de l'île.")],
        "faq": [(T("יש אוכל כשר בסנטוריני?", "Is there kosher food on Santorini?", "Y a-t-il de la nourriture casher à Santorin ?"),
                 T("לא מצאנו מסעדה כשרה קבועה. אפשר להזמין משלוח מאתונה.", "We found no permanent kosher restaurant. Delivery from Athens can be ordered.", "Nous n'avons trouvé aucun restaurant casher permanent. On peut se faire livrer depuis Athènes."))],
    },
    "corfu": {
        "seo": T("כשר בקורפו - קהילה יהודית, בית כנסת ואיך מתארגנים לאוכל", "Kosher Corfu - Jewish community, synagogue & food planning", "Casher à Corfou - communauté juive, synagogue et repas"),
        "stay": T("העיר העתיקה של קורפו נוחה למי שרוצה ללכת ברגל לרובע היהודי. מי שמעדיף חופים ישן בפלאוקסטריצה או בצפון האי, ובוחר דירה עם מטבחון.",
                  "Corfu Old Town is convenient for walking to the Jewish quarter. If you prefer beaches, stay in Paleokastritsa or the north and choose an apartment with a kitchenette.",
                  "La vieille ville de Corfou est pratique pour aller à pied au quartier juif. Pour les plages, logez à Paléokastritsa ou au nord, dans un appartement avec kitchenette."),
        "tips": [T("משלוח מאתונה מגיע במעבורת או בשליח. מזמינים כמה ימים מראש.", "Deliveries from Athens come by ferry or courier - order a few days ahead.", "Les livraisons depuis Athènes arrivent par ferry ou coursier - commandez quelques jours avant.")],
        "faq": [(T("יש בית חב״ד בקורפו?", "Is there a Chabad House on Corfu?", "Y a-t-il un Beth Habad à Corfou ?"),
                 T("לא אותר בית חב״ד פעיל בקורפו. יש באי קהילה יהודית ובית כנסת היסטורי בעיר העתיקה.", "No active Chabad House was found on Corfu. The island has a Jewish community and a historic synagogue in the Old Town.", "Aucun Beth Habad actif n'a été trouvé à Corfou. L'île a une communauté juive et une synagogue historique dans la vieille ville."))],
    },
    "islands": {
        "seo": T("כשר באיי יוון - פארוס, נקסוס, קוס, זקינתוס וקפלוניה", "Kosher on the Greek islands - Paros, Naxos, Kos, Zakynthos, Kefalonia", "Casher dans les îles grecques - Paros, Naxos, Kos, Zante, Céphalonie"),
        "stay": T("באיים בלי שירות כשר כדאי לחפש דירה או סוויטה עם מטבחון, מקרר ומפתח רגיל, קרוב לנמל - שם מקבלים את המשלוח.",
                  "On islands without kosher service, look for an apartment or suite with a kitchenette, fridge and regular key, close to the port where deliveries arrive.",
                  "Sur les îles sans service casher, cherchez un appartement avec kitchenette, réfrigérateur et clé classique, près du port où arrivent les livraisons."),
        "tips": [T("E-Kosher באתונה שולחת לרוב האיים, עד 3 ימי עבודה ובלי משלוחים בשבת, בראשון ובחגים. קובעים מסירה ליום חמישי.", "E-Kosher in Athens ships to most islands within up to 3 working days, with no deliveries on Saturday, Sunday or Jewish holidays. Set delivery for Thursday.", "E-Kosher à Athènes livre la plupart des îles en 3 jours ouvrés maximum, sans livraison le samedi, le dimanche ni les fêtes juives. Fixez la livraison au jeudi."),
                 T("פירות, ירקות ודגים טריים קונים מקומית לפי כללי הכשרות שלכם.", "Buy fresh fruit, vegetables and fish locally according to your kashrut standards.", "Achetez fruits, légumes et poisson frais sur place selon vos règles de cacherout.")],
        "faq": [(T("איך שומרים כשרות באי ביוון בלי בית חב״ד?", "How do I keep kosher on a Greek island without Chabad?", "Comment manger casher sur une île grecque sans Beth Habad ?"),
                 T("מזמינים משלוח מאתונה, קונים בסופר לפי רשימת חב״ד יוון ומבשלים בדירה עם מטבחון.", "Order a delivery from Athens, shop by the Chabad of Greece list, and cook in an apartment with a kitchenette.", "Commandez une livraison depuis Athènes, achetez selon la liste de Chabad Grèce et cuisinez dans un appartement avec kitchenette."))],
    },
}

# שמות יווניים בעברית - בפעם הראשונה בכל עמוד מוסיפים את ההגייה באנגלית
GREEK_NAMES = {
    "פסירי": "Psiri", "מונסטירקי": "Monastiraki", "פלאקה": "Plaka", "ליקבטוס": "Lycabettus", "טיסיו": "Thissio", "פיראוס": "Piraeus",
    "רפינה": "Rafina", "סוניו": "Sounion", "אנו פולי": "Ano Poli", "מודיאנו": "Modiano", "קפאני": "Kapani", "מונסטיריוטס": "Monastiriotes",
    "איאליסוס": "Ialysos", "איקסיה": "Ixia", "לינדוס": "Lindos", "קליתאה": "Kallithea", "חרסוניסוס": "Hersonissos", "אנליפסי": "Analipsi",
    "הרקליון": "Heraklion", "חאניה": "Chania", "רתימנו": "Rethymno", "קנוסוס": "Knossos", "סמריה": "Samaria", "באלוס": "Balos",
    "אלפונסי": "Elafonisi", "ספינלונגה": "Spinalonga", "אלונדה": "Elounda", "קאטו מילי": "Kato Mili", "דלוס": "Delos",
    "פלטיס יאלוס": "Platis Gialos", "פסרו": "Psarou", "אויה": "Oia", "פירה": "Fira", "אקרוטירי": "Akrotiri", "פלאוקסטריצה": "Paleokastritsa",
    "אכיליון": "Achilleion", "איגומניצה": "Igoumenitsa", "פארוס": "Paros", "נקסוס": "Naxos", "זקינתוס": "Zakynthos", "קפלוניה": "Kefalonia",
    "סקיאתוס": "Skiathos", "אגיוס ניקולאוס": "Agios Nikolaos", "קולימברי": "Kolymbari", "לוטראקי": "Loutraki", "נאפפליו": "Nafplio",
    "אניסארס": "Anissaras", "מרוסי": "Marousi", "אימרוביגלי": "Imerovigli", "קוס": "Kos", "לפקדה": "Lefkada", "חלקידיקי": "Chalkidiki",
    "סינטגמה": "Syntagma", "פילופאפוס": "Philopappos", "פייסטוס": "Phaistos", "מירבלו": "Mirabello", "מסרה": "Messara", "לסיתי": "Lasithi",
    "אריסטוטלוס": "Aristotelous", "סלמינוס": "Salaminos", "איסופו": "Aisopou", "מטאלה": "Matala", "קונדילאקי": "Kondylaki", "אניפאס": "Enipeas",
    "ליטוכורו": "Litochoro", "ורגינה": "Vergina", "לדאדיקה": "Ladadika", "מנדראקי": "Mandraki", "פריסה": "Perissa", "קמרי": "Kamari", "אנו מרה": "Ano Mera",
    "קריצה": "Kritsa", "איאליסוס": "Ialysos",
}

# צילומים ייחודיים לכתבות הבלוג (לא חוזרים על צילומי דפי היעדים)
from urllib.parse import quote as _q
def wmq(h, fn, alt, by, lic):
    return wm(h + "/" + _q(fn.replace(" ", "_"), safe="_-.()"), alt, by, lic)
BLOG_PHOTOS = {
    "agora": wmq("0/0b", "Temple of Hephaestus from ancient agora Athens.jpg", T("מקדש הפייסטוס באגורה העתיקה של אתונה", "The Temple of Hephaestus in the Ancient Agora of Athens", "Le temple d'Héphaïstos dans l'Agora antique d'Athènes"), "Jebulon", "CC0"),
    "koules": wmq("c/ca", "Venetian Fortress of Koules in Heraklion, Crete 003.jpg", T("מבצר קולס הוונציאני בנמל הרקליון, כרתים", "The Venetian Koules fortress at Heraklion harbour, Crete", "La forteresse vénitienne de Koules au port d'Héraklion, Crète"), "Moonik", "CC BY-SA 3.0"),
    "paros": wmq("c/cc", "Paros Parikia 02.jpg", T("פריקיה, העיירה הראשית של האי פארוס", "Parikia, the main town of Paros", "Parikia, la ville principale de Paros"), "Olaf Tausch", "CC BY 3.0"),
    "grandmaster": wmq("f/f6", "Palace of the Grand Master of the Knights of Rhodes, Greece.jpg", T("ארמון המאסטר הגדול בעיר העתיקה של רודוס", "The Palace of the Grand Master in Rhodes Old Town", "Le palais du Grand Maître dans la vieille ville de Rhodes"), "Julian Lupyan", "CC0"),
    "kahal_int": wmq("2/2d", "Rosi, Kahal Shalom Synagogue, int. 01.JPG", T("פנים בית הכנסת קהל שלום ברודוס, עם התיבה ורצפת החלוקים", "Inside Kahal Shalom synagogue in Rhodes, with the bimah and pebble floor", "L'intérieur de la synagogue Kahal Shalom à Rhodes, avec la bimah et le sol de galets"), "sailko", "CC BY-SA 3.0"),
    "anopoli": wmq("f/fe", "Thessaloniki - panoramio (4).jpg", T("מבט מהעיר העליונה של סלוניקי אל המפרץ", "View from Thessaloniki's upper town over the bay", "Vue de la ville haute de Thessalonique sur la baie"), "Mister No", "CC BY 3.0"),
    "mykonos_port": wmq("a/a6", "Old Port of Mykonos 01.jpg", T("הנמל הישן של מיקונוס, שממנו יוצאות הסירות לדלוס", "The old port of Mykonos, where boats leave for Delos", "Le vieux port de Mykonos, d'où partent les bateaux pour Délos"), "Bernard Gagnon", "CC BY-SA 3.0"),
    "akrotiri": wmq("0/06", "Archaeological site of Akrotiri - Santorini - July 12th 2012 - 43.jpg", T("האתר הארכאולוגי המקורה באקרוטירי, סנטוריני", "The covered archaeological site of Akrotiri, Santorini", "Le site archéologique couvert d'Akrotiri, Santorin"), "Norbert Nagel", "CC BY-SA 3.0"),
    "rethymno": wmq("7/7a", "Kreta (GR), Rethymno, Fortezza -- 2023 -- 8238.jpg", T("מבצר הפורטצה מעל העיר העתיקה של רתימנו, כרתים", "The Fortezza above Rethymno old town, Crete", "La Fortezza au-dessus de la vieille ville de Réthymnon, Crète"), "Dietmar Rabich", "CC BY-SA 4.0"),
    "knossos_fresco": wmq("d/dd", "Knossos North entrance bull fresco.jpg", T("ציור השור בכניסה הצפונית של ארמון קנוסוס, כרתים", "The bull fresco at the north entrance of the Knossos palace, Crete", "La fresque du taureau à l'entrée nord du palais de Cnossos, Crète"), "Jebulon", "CC0"),
    "etz_hayyim": wmq("7/7c", "Etz-Hayyim-Synagoge Chania.jpg", T("בית הכנסת עץ חיים ברובע היהודי של חאניה, כרתים", "Etz Hayyim synagogue in the Jewish quarter of Chania, Crete", "La synagogue Etz Hayyim dans le quartier juif de La Canée, Crète"), "Ahanta", "CC BY 3.0"),
    "delphi": wmq("b/b6", "Tholos of Delphi 02.jpg", T("הטולוס במקדש אתנה פרונאיה בדלפי", "The Tholos at the sanctuary of Athena Pronaia, Delphi", "La Tholos du sanctuaire d'Athéna Pronaia à Delphes"), "Bernard Gagnon", "CC BY-SA 4.0"),
}
