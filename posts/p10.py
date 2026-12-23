# -*- coding: utf-8 -*-
"""מסעדות כשרות ביוון - כתבת עוגן לחיפושים נפוצים. הטבלאות נבנות מ-data.P, כך שהן תמיד תואמות לדפי היעד."""
from data import T, P, STATUS

NO_LEVEL = T("לא צוין במקור", "Not stated by the source", "Non précisé par la source")
ORDER = T("ארוחות בהזמנה", "Meals to order", "Repas sur commande")

def _rows(dest):
    rows = []
    for p in P:
        if p["dest"] != dest or p["cat"] not in ("food", "shop"): continue
        rows.append([p["name"], p.get("kind") or ORDER, p.get("level") or NO_LEVEL, STATUS[p["status"]]])
    return rows

HEAD = [T("מקום", "Place", "Lieu"), T("סוג", "Type", "Type"), T("כשרות לפי המקור", "Kashrut per the source", "Cacherout selon la source"), T("סימון", "Label", "Mention")]
def table(dest): return ("table", (HEAD, _rows(dest)))

POST = {
 "slug": "kosher-restaurants-greece", "date": "2026-12-09", "img": "athens", "dest": "athens",
 "title": T("מסעדות כשרות ביוון 2027: הרשימה לפי עיר ואי",
            "Kosher food in Greece: every kosher restaurant by city and island (updated 2026)",
            "Manger casher en Grèce : tous les restaurants casher par ville et par île (mis à jour 2026)"),
 "desc": T("איפה אוכלים כשר ביוון: מסעדות כשרות באתונה, בסלוניקי, ברודוס ובכרתים, מה יש במיקונוס ובסנטוריני, ומה עושים באיים בלי מסעדה. כל מקום עם רמת הכשרות לפי המקור הרשמי.",
           "Where to eat kosher in Greece: kosher restaurants in Athens, Thessaloniki, Rhodes and Crete, what exists on Mykonos and Santorini, and what to do on islands with no restaurant. Every place with its kashrut level per the official source.",
           "Où manger casher en Grèce : restaurants casher à Athènes, Thessalonique, Rhodes et en Crète, ce qui existe à Mykonos et Santorin, et que faire sur les îles sans restaurant. Chaque adresse avec son niveau de cacherout selon la source officielle."),
 "blocks": [
  ("box", (T("בקצרה", "At a glance", "En bref"), [
    T("מסעדות כשרות קבועות יש ביוון בארבעה מקומות: אתונה, סלוניקי, רודוס וכרתים.", "Greece has year-round kosher restaurants in four places: Athens, Thessaloniki, Rhodes and Crete.", "La Grèce a des restaurants casher à l'année dans quatre endroits : Athènes, Thessalonique, Rhodes et la Crète."),
    T("באתונה יש הכי הרבה: מסעדה בשרית, בית קפה חלבי, ביסטרו חלבי ומכולת שעושה משלוחים.", "Athens has the most: a meat restaurant, a dairy café, a dairy bistro and a grocery that delivers.", "Athènes en a le plus : un restaurant viande, un café lacté, un bistro lacté et une épicerie qui livre."),
    T("במיקונוס יש אוכל כשר רק בעונה, דרך בית חב״ד. בסנטוריני ובקורפו אין מסעדה כשרה.", "On Mykonos kosher food is seasonal only, through Chabad. Santorini and Corfu have no kosher restaurant.", "À Mykonos, le casher n'existe qu'en saison, via le Beth Habad. Santorin et Corfou n'ont pas de restaurant casher."),
    T("ברוב המסעדות הכשרות ביוון סגור בשבת. אוכל לשבת מזמינים מראש.", "Most kosher restaurants in Greece close on Shabbat. Order Shabbat food in advance.", "La plupart des restaurants casher de Grèce ferment le Chabbat. Commandez les repas de Chabbat à l'avance."),
  ])),
  ("p", T("מי שמחפש מסעדה כשרה ביוון מוצא הרבה רשימות ישנות: מקומות שנסגרו, תעודות שפג תוקפן וטלפונים שלא עונים. כאן ריכזנו רק מקומות שמופיעים במקור רשמי - אתר בית חב״ד, הגוף המשגיח או העסק עצמו - עם תאריך הבדיקה. הטבלאות נבנות מאותם נתונים שמופיעים בדפי היעדים שלנו, כך שהן מתעדכנות יחד.",
             "Search for a kosher restaurant in Greece and you'll find plenty of old lists: closed places, expired certificates and phones nobody answers. Here we list only places that appear in an official source - a Chabad House website, the supervising body or the business itself - with the date we checked. The tables are built from the same data as our destination pages, so they update together.",
             "Cherchez un restaurant casher en Grèce et vous trouverez beaucoup de vieilles listes : adresses fermées, certificats expirés, téléphones qui ne répondent pas. Ici, nous ne listons que des lieux qui figurent dans une source officielle - site d'un Beth Habad, organisme de surveillance ou établissement lui-même - avec la date de vérification. Les tableaux sont construits à partir des mêmes données que nos pages destinations, et se mettent à jour avec elles.")),
  ("h2", T("מסעדות כשרות באתונה", "Kosher restaurants in Athens", "Restaurants casher à Athènes")),
  ("p", T("אתונה היא המקום הנוח ביותר ביוון לאכול כשר. כמעט הכל מרוכז בשכונת פסירי, כמה דקות הליכה מכיכר מונסטירקי: בבניין של בית חב״ד פועלת Gostijo הבשרית, ובאותה סביבה בית הקפה החלבי Parakalo והמכולת E-Kosher. שתי המסעדות של חב״ד אתונה הן כשרות למהדרין בהשגחת הרב מנדל הנדל.",
             "Athens is the easiest place in Greece to eat kosher. Almost everything is in Psiri, a few minutes' walk from Monastiraki Square: Gostijo, the meat restaurant, is in the Chabad House building, with the Parakalo dairy café and the E-Kosher grocery nearby. Both Chabad of Athens restaurants are kosher mehadrin under Rabbi Mendel Hendel.",
             "Athènes est l'endroit le plus simple de Grèce pour manger casher. Presque tout se trouve à Psiri, à quelques minutes à pied de la place Monastiraki : Gostijo, le restaurant viande, est dans l'immeuble du Beth Habad, avec le café lacté Parakalo et l'épicerie E-Kosher tout près. Les deux restaurants du Beth Habad d'Athènes sont casher mehadrin sous la supervision du Rav Mendel Hendel.")),
  table("athens"),
  ("tip", T("Gostijo פתוחה בימים א-ה, ו-Parakalo פתוח גם בשישי בבוקר ובמוצאי שבת. את השעות המעודכנות בודקים בדף אתונה לפני שיוצאים.",
             "Gostijo opens Sunday to Thursday; Parakalo also opens Friday morning and after Shabbat. Check current hours on our Athens page before heading out.",
             "Gostijo ouvre du dimanche au jeudi ; Parakalo ouvre aussi le vendredi matin et après Chabbat. Vérifiez les horaires à jour sur notre page Athènes avant d'y aller.")),
  ("h2", T("מסעדה כשרה בסלוניקי", "Kosher restaurant in Thessaloniki", "Restaurant casher à Thessalonique")),
  ("p", T("בסלוניקי המסעדה הכשרה היא Hashalom, בתוך מלון Astoria ליד הנמל. היא בשרית ובהשגחת חב״ד סלוניקי, ויש בה ישיבה, איסוף, משלוחים ואוכל מוכן לשבת. המסעדה שייכת למלון, וסעודות השבת של חב״ד מתקיימות בה. בעיר יש גם מכולת של חב״ד ושירותי משלוח וקייטרינג.",
             "In Thessaloniki the kosher restaurant is Hashalom, inside the Astoria Hotel near the port. It serves meat under Chabad of Thessaloniki supervision, with dine-in, takeaway, delivery and ready Shabbat food. The restaurant belongs to the hotel, and Chabad's Shabbat meals are held there. The city also has a Chabad grocery plus delivery and catering services.",
             "À Thessalonique, le restaurant casher est Hashalom, dans l'hôtel Astoria près du port. Il sert de la viande sous la supervision du Beth Habad de Thessalonique : sur place, à emporter, en livraison, avec des plats prêts pour Chabbat. Le restaurant appartient à l'hôtel, et les repas de Chabbat du Beth Habad s'y tiennent. La ville a aussi une épicerie du Beth Habad et des services de livraison et de traiteur.")),
  table("thessaloniki"),
  ("h2", T("מסעדה כשרה ברודוס", "Kosher restaurant in Rhodes", "Restaurant casher à Rhodes")),
  ("p", T("ברודוס פועלת מסעדת ירושלים, בשרית גלאט עם שחיטת ליובאוויטש, באותו מבנה של בית חב״ד באיקסיה שבאיאליסוס. זה כחמישה קילומטרים מהעיר העתיקה, כך שמי שלן בעיר העתיקה צריך מונית או אוטובוס. בערב היא עמוסה, ועדיף להגיע לפני 20:00.",
             "Rhodes has the Jerusalem Restaurant, glatt meat with Lubavitch shechita, in the same building as Chabad in Ixia, Ialysos. That's about five kilometres from the Old Town, so if you stay in the Old Town you'll need a taxi or bus. Evenings are busy - come before 20:00.",
             "Rhodes a le restaurant Jérusalem, viande glatt avec che'hita Loubavitch, dans le même bâtiment que le Beth Habad à Ixia, Ialyssos. C'est à environ cinq kilomètres de la vieille ville : depuis la vieille ville, il faut un taxi ou un bus. Le soir, c'est plein - venez avant 20h.")),
  table("rhodes"),
  ("h2", T("אוכל כשר בכרתים", "Kosher food in Crete", "Manger casher en Crète")),
  ("p", T("בכרתים כל השירות הכשר מרוכז בצפון, באזור חרסוניסוס: הטברנה והמכולת של בית חב״ד, ובאנליפסי הסמוכה Le Chaim, מסעדה ישראלית שמצהירה על כשרות למהדרין. מי שלן ברתימנו או בחאניה רחוק מזה שעה וחצי עד שעתיים נסיעה, ולכן מתארגן מראש. בחורף בית חב״ד עובד במתכונת מצומצמת, ומתאמים איתו בוואטסאפ.",
             "In Crete all kosher service is in the north, around Hersonissos: the Chabad House taverna and grocery, and in nearby Analipsi Le Chaim, an Israeli restaurant that states kosher mehadrin. If you stay in Rethymno or Chania you're 1.5 to 2 hours away, so plan ahead. In winter Chabad runs a reduced schedule - arrange by WhatsApp.",
             "En Crète, tout le casher est au nord, autour d'Hersonissos : la taverne et l'épicerie du Beth Habad, et dans la proche Analipsi, Le Chaim, un restaurant israélien qui se déclare casher mehadrin. Depuis Réthymnon ou La Canée, c'est à 1 h 30 à 2 h de route : organisez-vous à l'avance. En hiver, le Beth Habad fonctionne en horaire réduit - prenez contact par WhatsApp.")),
  table("crete"),
  ("h2", T("אוכל כשר במיקונוס ובסנטוריני", "Kosher food on Mykonos and Santorini", "Manger casher à Mykonos et Santorin")),
  ("p", T("במיקונוס בית חב״ד עונתי: הוא נפתח לקראת פסח ופועל בקיץ, עם ארוחות, אוכל מהיר וסעודות שבת. מחוץ לעונה אין שירות קבוע. בסנטוריני לא מצאנו מסעדה כשרה או בית חב״ד. הפתרון בשני האיים הוא משלוח מ-E-Kosher באתונה ודירה עם מטבחון.",
             "On Mykonos Chabad is seasonal: it opens before Pesach and runs through summer, with meals, fast food and Shabbat dinners. Off-season there's no regular service. On Santorini we found no kosher restaurant or Chabad House. The option on both islands is delivery from E-Kosher in Athens and an apartment with a kitchenette.",
             "À Mykonos, le Beth Habad est saisonnier : il ouvre avant Pessah et fonctionne l'été, avec repas, restauration rapide et repas de Chabbat. Hors saison, pas de service régulier. À Santorin, nous n'avons trouvé ni restaurant casher ni Beth Habad. La solution sur les deux îles : une livraison d'E-Kosher depuis Athènes et un appartement avec kitchenette.")),
  table("mykonos"),
  table("santorini"),
  ("h2", T("קורפו ושאר האיים: בלי מסעדה כשרה", "Corfu and the other islands: no kosher restaurant", "Corfou et les autres îles : pas de restaurant casher")),
  ("p", T("בקורפו יש קהילה יהודית קטנה ובית כנסת היסטורי, אבל לא מצאנו בית חב״ד או עסק עם תעודת כשרות. כך גם ברוב האיים הקטנים, כמו פארוס, נקסוס וזקינתוס. מה שעובד: משלוח מאתונה, מוצרים עם הכשר מהסופר, ופירות וירקות מהשוק. בכתבה על קניות בסופר היווני פירטנו מה מחפשים על האריזות.",
             "Corfu has a small Jewish community and a historic synagogue, but we found no Chabad House or certified business. The same goes for most small islands, such as Paros, Naxos and Zakynthos. What works: delivery from Athens, supermarket products with a hechsher, and fruit and vegetables from the market. Our article on Greek supermarket shopping explains what to look for on the packaging.",
             "Corfou a une petite communauté juive et une synagogue historique, mais nous n'avons trouvé ni Beth Habad ni établissement certifié. Il en va de même pour la plupart des petites îles, comme Paros, Naxos et Zante. Ce qui marche : une livraison depuis Athènes, des produits avec hechsher au supermarché, et fruits et légumes du marché. Notre article sur les courses au supermarché grec explique quoi regarder sur les emballages.")),
  ("h2", T("אוכל כשר ביוון: סופרמרקטים ומוצרים", "Kosher food in Greece: supermarkets and products", "Manger casher en Grèce : supermarchés et produits")),
  ("p", T("אין ביוון סופרמרקט כשר, אבל ברשתות הגדולות AB Vassilopoulos ו-Sklavenitis יש מוצרים כשרים רבים. קונים לפי רשימת המוצרים של חב״ד יוון: מוצר כשר רק כשמופיע עליו הסמל, המקור או הקוד שברשימה, והסניף עצמו אינו תחת השגחה. בשר, לחם, יין וגבינות קונים במכולות הכשרות באתונה, בסלוניקי ובכרתים, או במשלוח.",
             "Greece has no kosher supermarket, but the big chains, AB Vassilopoulos and Sklavenitis, carry plenty of kosher products. Shop by the Chabad of Greece products list: a product is kosher only when it carries the symbol, origin or code on the list, and the store itself isn't supervised. Meat, bread, wine and cheese: buy them at the kosher groceries in Athens, Thessaloniki and Crete, or by delivery.",
             "Pas de supermarché casher en Grèce, mais les grandes chaînes AB Vassilopoulos et Sklavenitis ont beaucoup de produits casher. Faites vos courses selon la liste de Chabad Grèce : un produit n'est casher que s'il porte le symbole, l'origine ou le code de la liste, et le magasin lui-même n'est pas sous surveillance. Viande, pain, vin et fromage : dans les épiceries casher d'Athènes, Thessalonique et de Crète, ou en livraison.")),
  ("links", [(T("סופרמרקט כשר ביוון: המדריך", "Kosher supermarket shopping in Greece", "Le supermarché casher en Grèce"), "blog/kosher-supermarket-greece/"), (T("מוצרים כשרים בסופר", "Kosher supermarket products", "Produits casher au supermarché"), "products/")]),
  ("h2", T("איך לבדוק מסעדה כשרה ביוון", "How to check a kosher restaurant in Greece", "Comment vérifier un restaurant casher en Grèce")),
  ("ol", [
    T("מבקשים לראות תעודה בתוקף, עם שם הגוף המשגיח ותאריך.", "Ask to see a valid certificate with the supervisor's name and a date.", "Demandez un certificat valide, avec le nom de l'organisme et une date."),
    T("בודקים שהגוף המשגיח מפרסם את המסעדה בעצמו. מסעדה שמצהירה על עצמה היא לא אותו דבר.", "Check that the supervising body lists the restaurant itself. A restaurant describing itself is not the same.", "Vérifiez que l'organisme de surveillance mentionne lui-même le restaurant. Un restaurant qui se décrit n'est pas la même chose."),
    T("כשיש ספק, שואלים את בית חב״ד הקרוב. הם מכירים את המקומות ויודעים מה השתנה.", "When in doubt, ask the nearest Chabad House. They know the places and what has changed.", "En cas de doute, demandez au Beth Habad le plus proche. Ils connaissent les adresses et savent ce qui a changé."),
    T("בעונה, ובמיוחד בפסח, מזמינים מקום ואוכל לשבת מראש.", "In season, and especially at Pesach, book tables and Shabbat food in advance.", "En saison, et surtout à Pessah, réservez table et repas de Chabbat à l'avance."),
  ]),
  ("p", T("בכל כרטיס בדפי היעדים שלנו כתוב על מה הרשומה מבוססת: האתר של בית חב״ד, הגוף המשגיח, רשימה של חב״ד המקומי או העסק עצמו. ההסבר המלא נמצא בדף איך אנחנו בודקים.",
             "Every card on our destination pages says what the listing rests on: the Chabad House's site, the supervising body, a local Chabad listing or the business itself. The full explanation is on our how-we-check page.",
             "Chaque fiche de nos pages destinations indique sur quoi elle repose : site du Beth Habad, organisme de surveillance, liste du Beth Habad local ou établissement lui-même. L'explication complète est sur notre page Comment nous vérifions.")),
  ("faq", [
    (T("איפה יש אוכל כשר ביוון?", "Where can you find kosher food in Greece?", "Où trouver à manger casher en Grèce ?"),
     T("מסעדות כשרות קבועות יש באתונה, בסלוניקי, ברודוס ובכרתים, ובמיקונוס יש אוכל כשר בעונה דרך בית חב״ד. בשאר האיים מזמינים משלוח מאתונה וקונים מוצרים עם הכשר בסופר.", "There are year-round kosher restaurants in Athens, Thessaloniki, Rhodes and Crete, and seasonal kosher food on Mykonos through Chabad. On the other islands, order delivery from Athens and buy hechshered supermarket products.", "Des restaurants casher à l'année à Athènes, Thessalonique, Rhodes et en Crète, et du casher en saison à Mykonos via le Beth Habad. Sur les autres îles, faites-vous livrer depuis Athènes et achetez des produits avec hechsher au supermarché.")),
    (T("יש מסעדות כשרות באתונה?", "Are there kosher restaurants in Athens?", "Y a-t-il des restaurants casher à Athènes ?"),
     T("כן. Gostijo הבשרית ובית הקפה החלבי Parakalo, שתיהן כשרות למהדרין בהשגחת חב״ד אתונה, וגם הביסטרו החלבי ASPENGR. כולן במרכז העיר, ליד מונסטירקי.", "Yes. Gostijo (meat) and the Parakalo dairy café, both kosher mehadrin under Chabad of Athens, plus the ASPENGR dairy bistro. All are in the centre, near Monastiraki.", "Oui. Gostijo (viande) et le café lacté Parakalo, tous deux casher mehadrin sous le Beth Habad d'Athènes, ainsi que le bistro lacté ASPENGR. Tous au centre, près de Monastiraki.")),
    (T("יש מסעדה כשרה בכרתים?", "Is there a kosher restaurant in Crete?", "Y a-t-il un restaurant casher en Crète ?"),
     T("כן, באזור חרסוניסוס: הטברנה של בית חב״ד, ו-Le Chaim באנליפסי. במערב האי אין מסעדה כשרה.", "Yes, around Hersonissos: the Chabad House taverna, and Le Chaim in Analipsi. There's no kosher restaurant in the west of the island.", "Oui, autour d'Hersonissos : la taverne du Beth Habad, et Le Chaim à Analipsi. Pas de restaurant casher dans l'ouest de l'île.")),
    (T("יש אוכל כשר במיקונוס?", "Is there kosher food on Mykonos?", "Y a-t-il du casher à Mykonos ?"),
     T("רק בעונה. בית חב״ד מיקונוס נפתח לקראת פסח ופועל בקיץ. מחוץ לעונה מזמינים משלוח מאתונה.", "Only in season. Chabad of Mykonos opens before Pesach and runs through summer. Off-season, order delivery from Athens.", "Seulement en saison. Le Beth Habad de Mykonos ouvre avant Pessah et fonctionne l'été. Hors saison, faites-vous livrer depuis Athènes.")),
    (T("יש מסעדה כשרה בסנטוריני?", "Is there a kosher restaurant on Santorini?", "Y a-t-il un restaurant casher à Santorin ?"),
     T("לא מצאנו. מזמינים משלוח מ-E-Kosher באתונה ושוכרים דירה עם מטבחון.", "We found none. Order delivery from E-Kosher in Athens and rent an apartment with a kitchenette.", "Nous n'en avons trouvé aucun. Faites-vous livrer par E-Kosher depuis Athènes et louez un appartement avec kitchenette.")),
    (T("המסעדות הכשרות ביוון פתוחות בשבת?", "Are kosher restaurants in Greece open on Shabbat?", "Les restaurants casher de Grèce ouvrent-ils le Chabbat ?"),
     T("לא. סעודות שבת מתקיימות בבתי חב״ד בהרשמה מראש, ואפשר להזמין אוכל מוכן לשבת בכמה מהמקומות.", "No. Shabbat meals are held at Chabad Houses by advance registration, and several places sell ready Shabbat food.", "Non. Les repas de Chabbat ont lieu dans les Beth Habad sur inscription, et plusieurs adresses vendent des plats prêts pour Chabbat.")),
  ]),
  ("links", [(T("אתונה", "Athens", "Athènes"), "d/athens/"), (T("סלוניקי", "Thessaloniki", "Thessalonique"), "d/thessaloniki/"), (T("רודוס", "Rhodes", "Rhodes"), "d/rhodes/"), (T("כרתים", "Crete", "Crète"), "d/crete/"), (T("שבת באיי יוון", "Shabbat on the Greek islands", "Chabbat dans les îles grecques"), "blog/shabbat-on-greek-islands/"), (T("קניות כשרות בסופר", "Kosher supermarket shopping", "Courses casher au supermarché"), "blog/kosher-supermarket-greece/"), (T("איך אנחנו בודקים", "How we check", "Comment nous vérifions"), "how-we-check/")]),
 ],
}
