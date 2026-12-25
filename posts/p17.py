# -*- coding: utf-8 -*-
"""שבת באתונה. מקורות (נבדק 25.12.2026): chabad.gr/shabbatform (מחירים וזמנים), Prayer-Times, Frequently-Asked-Questions, Hotels."""
from data import T
F = "https://www.chabad.gr/shabbatform"; H = "https://www.chabad.gr/templates/articlecco_cdo/aid/66382/jewish/Hotels.htm"; P = "https://www.chabad.gr/templates/articlecco_cdo/aid/5867390/jewish/Prayer-Times.htm"; Q = "https://www.chabad.gr/templates/articlecco_cdo/aid/668546/jewish/Frequently-Asked-Questions.htm"
def m(n): return T("%d דק׳" % n, "%d min" % n, "%d min" % n)
KEY = T("יש מפתח", "Key available", "Clé disponible")
POST = {
 "slug": "shabbat-in-athens", "date": "2026-12-27", "img": "athens", "dest": "athens",
 "title": T("שבת באתונה: סעודות, תפילות ומלונות עם מפתח רגיל", "Shabbat in Athens: meals, prayers and hotels with a real key", "Chabbat à Athènes : repas, offices et hôtels avec une vraie clé"),
 "desc": T("כמה עולה סעודת שבת בבית חב״ד אתונה, עד מתי משלמים, מתי התפילות, מה עם עירוב, ואילו מלונות בהליכה נותנים מפתח רגיל לשבת.",
           "What a Shabbat meal at Chabad of Athens costs, when to pay by, prayer times, whether there's an eruv, and which nearby hotels give a regular key for Shabbat.",
           "Prix du repas de Chabbat au Beth Habad d'Athènes, date limite de paiement, horaires des offices, érouv, et hôtels proches avec une clé classique."),
 "blocks": [
  ("box", (T("בקצרה", "At a glance", "En bref"), [
    T("סעודת ליל שבת בבית חב״ד: 40 € למבוגר. סעודת יום שבת: 30 €. נרשמים ומשלמים מראש באתר.", "Friday night dinner at Chabad: €40 per adult. Shabbat lunch: €30. Register and pay online in advance.", "Dîner du vendredi soir au Beth Habad : 40 € par adulte. Déjeuner de Chabbat : 30 €. Inscription et paiement en ligne à l'avance."),
    T("התשלום נסגר ביום שישי ב-14:00.", "Payment closes on Friday at 14:00.", "Le paiement est clos le vendredi à 14h."),
    T("אין עירוב באתונה.", "There is no eruv in Athens.", "Il n'y a pas d'érouv à Athènes."),
    T("בתי מלון ודירות עם מפתח רגיל יש כבר במרחק של דקה מבית חב״ד.", "Hotels and apartments with a regular key start one minute from Chabad.", "On trouve des hôtels et appartements avec clé classique à une minute du Beth Habad."),
  ])),
  ("p", T("אתונה היא המקום הקל ביותר ביוון לשבת. בית חב״ד, המסעדות הכשרות והמכולת נמצאים כולם בפסירי (Psiri), והאקרופוליס רחוק מהם הליכה נעימה. מה שקובע אם השבת תעבור בנוח הוא בעיקר שני דברים שסוגרים לפני הטיסה: ההרשמה לסעודות, והמלון.",
             "Athens is the easiest place in Greece for Shabbat. The Chabad House, the kosher restaurants and the grocery are all in Psiri, a pleasant walk from the Acropolis. Whether your Shabbat runs smoothly comes down to two things you settle before you fly: signing up for meals, and the hotel.",
             "Athènes est l'endroit le plus simple de Grèce pour Chabbat. Le Beth Habad, les restaurants casher et l'épicerie sont tous à Psiri, à une agréable marche de l'Acropole. Deux choses se règlent avant le vol : l'inscription aux repas et l'hôtel.")),
  ("h2", T("כמה עולה סעודת שבת בבית חב״ד אתונה", "What a Shabbat meal at Chabad of Athens costs", "Prix du repas de Chabbat au Beth Habad d'Athènes")),
  ("table", ([T("סעודה", "Meal", "Repas"), T("מבוגר", "Adult", "Adulte"), T("סטודנט", "Student", "Étudiant"), T("ילד 5-12", "Child 5-12", "Enfant 5-12")], [
    [T("ליל שבת", "Friday night", "Vendredi soir"), T("40 €", "€40", "40 €"), T("35 €", "€35", "35 €"), T("30 €", "€30", "30 €")],
    [T("יום שבת", "Shabbat lunch", "Déjeuner de Chabbat"), T("30 €", "€30", "30 €"), T("25 €", "€25", "25 €"), T("20 €", "€20", "20 €")]])),
  ("src", (T("ילדים עד גיל 4 בחינם. נבדק ב-25.12.2026, והמחירים עשויים להשתנות.", "Children up to 4 are free. Checked 25 Dec 2026; prices may change.", "Gratuit jusqu'à 4 ans. Vérifié le 25 déc. 2026, prix susceptibles de changer."), T("טופס ההרשמה של חב״ד יוון", "Chabad of Greece sign-up form", "Formulaire de Chabad Grèce"), F)),
  ("p", T("הסעודות מתקיימות במסעדה הכשרה שבבית חב״ד, ברחוב Aisopou 10. בליל שבת יש כמה סבבים, ובשבתות עמוסות חלקם מתמלאים, אז נרשמים ברגע שיש תאריך טיסה. לחגים יש טופס נפרד. מי שמעדיף לאכול בחדר יכול להזמין ארוחות שבת מהקייטרינג או מ-E-Kosher, לפחות 3-5 ימים מראש.",
             "Meals are served in the kosher restaurant at the Chabad House, Aisopou 10. Friday night has several sittings and on busy weeks some fill up, so sign up as soon as you have flight dates. Holidays have a separate form. If you'd rather eat in your room, order Shabbat meals from the catering service or E-Kosher at least 3-5 days ahead.",
             "Les repas ont lieu au restaurant casher du Beth Habad, 10 rue Aisopou. Le vendredi soir compte plusieurs services, parfois complets : inscrivez-vous dès que vos dates de vol sont fixées. Les fêtes ont un formulaire à part. Pour manger dans votre chambre, commandez auprès du traiteur ou d'E-Kosher au moins 3 à 5 jours avant.")),
  ("h2", T("תפילות ומניין", "Prayers and minyan", "Offices et minyan")),
  ("p", T("יש מניין לכל התפילות, בקומה השנייה של בית חב״ד. שחרית של שבת מתחילה ב-10:00. גם מי שבא רק לתפילה נרשם מראש באותו טופס, בלי תשלום. מי שנרשם לסעודה כבר רשום גם לתפילה.",
             "There's a minyan for all prayers, on the second floor of the Chabad House. Shabbat morning prayers start at 10:00. Coming only to pray? Register in advance on the same form, free of charge. Meal guests are already covered.",
             "Il y a un minyan pour tous les offices, au deuxième étage du Beth Habad. L'office du Chabbat matin commence à 10h. Pour la prière seule, inscrivez-vous aussi à l'avance sur le même formulaire, gratuitement. L'inscription au repas suffit.")),
  ("src", (T("נבדק ב-25.12.2026.", "Checked 25 Dec 2026.", "Vérifié le 25 déc. 2026."), T("זמני התפילות באתר חב״ד יוון", "Prayer times on the Chabad of Greece site", "Horaires des offices, site de Chabad Grèce"), P)),
  ("h2", T("מלונות באתונה עם מפתח רגיל לשבת", "Athens hotels with a regular key for Shabbat", "Hôtels à Athènes avec clé classique pour Chabbat")),
  ("p", T("ברוב המלונות החדשים פותחים את החדר בכרטיס מגנטי. חב״ד יוון מפרסם רשימה של עשרות מקומות לינה סביב בית חב״ד, ומציין איפה אפשר לקבל מפתח רגיל. אלה כמה מהם, לפי זמן הליכה:",
             "Most newer hotels open rooms with a magnetic card. Chabad of Greece publishes a list of dozens of places to stay around the Chabad House and notes where a regular key is available. Here are some, by walking time:",
             "La plupart des hôtels récents ouvrent les chambres avec une carte magnétique. Chabad Grèce publie une liste de dizaines d'hébergements autour du Beth Habad et indique où une clé classique est disponible. En voici quelques-uns :")),
  ("table", ([T("מקום", "Place", "Lieu"), T("הליכה לחב״ד", "Walk to Chabad", "À pied"), T("מפתח לשבת", "Shabbat key", "Clé de Chabbat")], [
    [T(*["Athens Lodge"]*3), m(1), KEY],
    [T(*["Bonnie Athens"]*3), m(1), T("מבקשים מראש", "Request in advance", "À demander à l'avance")],
    [T(*["MiCasa SuCasa"]*3), m(1), KEY],
    [T(*["Compass Lofts Athens"]*3), m(2), KEY],
    [T(*["Jason Inn Hotel"]*3), m(5), T("הצוות רגיל לאורחים שומרי שבת", "Staff used to Shabbat guests", "Personnel habitué aux hôtes de Chabbat")],
    [T(*["Attalos Hotel"]*3), m(5), T("הצוות עוזר עם הכרטיס", "Staff help with the card", "Le personnel aide avec la carte")],
    [T(*["Cecil Hotel"]*3), m(5), T("יש מפתח. דלת אוטומטית בכניסה, בעזרת הקבלה", "Key available. Automatic entrance door, reception helps", "Clé disponible. Porte automatique, aide de la réception")],
    [T(*["ASPENGR Monastiraki"]*3), m(6), T("יש מפתח. במקום יש ביסטרו חלבי כשר", "Key available. Kosher dairy bistro on site", "Clé disponible. Bistro lacté casher sur place")]])),
  ("src", (T("לפי הרשימה של חב״ד יוון, נבדק ב-25.12.2026. חב״ד מציין שהמלונות עצמם אינם כשרים ושאינו אחראי להם.", "Per the Chabad of Greece list, checked 25 Dec 2026. Chabad notes the hotels themselves are not kosher and that it isn't responsible for them.", "Selon la liste de Chabad Grèce, vérifiée le 25 déc. 2026. Chabad précise que ces hôtels ne sont pas casher et qu'il n'en est pas responsable."), T("רשימת המלונות המלאה", "The full hotel list", "La liste complète"), H)),
  ("book", [(T("Attalos Hotel", "Attalos Hotel", "Attalos Hotel"), "bsearch", "Attalos Hotel Athens"), (T("Jason Inn", "Jason Inn", "Jason Inn"), "bsearch", "Jason Inn Hotel Athens"), (T("Athens Lodge", "Athens Lodge", "Athens Lodge"), "bsearch", "Athens Lodge"), (T("כל המלונות ליד חב״ד", "All hotels near Chabad", "Tous les hôtels près du Beth Habad"), "near", "athens")]),
  ("tip", T("גם כשברשימה כתוב שיש מפתח, כותבים למלון לפני ההזמנה ומבקשים אישור במייל: מפתח רגיל לחדר, איך נכנסים לבניין בשבת, ובאיזו קומה החדר.", "Even when the list says there's a key, write to the hotel before booking and get it by email: a regular room key, how you enter the building on Shabbat, and which floor you're on.", "Même si la liste indique une clé, écrivez à l'hôtel avant de réserver et demandez une confirmation : clé classique, accès à l'immeuble le Chabbat, étage de la chambre.")),
  ("h2", T("אין עירוב: איך מתכוננים", "No eruv: how to prepare", "Pas d'érouv : comment se préparer")),
  ("p", T("לפי חב״ד יוון אין עירוב באתונה. מי שלא מטלטל בלי עירוב מתכנן בהתאם: שואלים את המלון אם אפשר להשאיר את המפתח בקבלה, ומי שבא עם תינוק ועגלה בוחר לינה ממש ליד בית חב״ד או שואל את הרב שלו איך לנהוג.",
             "According to Chabad of Greece there is no eruv in Athens. If you don't carry without one, plan for it: ask the hotel whether you can leave the key at reception, and with a baby and pushchair, stay right next to Chabad or ask your rabbi what to do.",
             "Selon Chabad Grèce, il n'y a pas d'érouv à Athènes. Si vous ne portez rien sans érouv, prévoyez-le : demandez à l'hôtel de garder la clé à la réception et, avec un bébé en poussette, logez tout près du Beth Habad ou demandez à votre rabbin.")),
  ("h2", T("יום שישי ומוצאי שבת", "Friday and Saturday night", "Vendredi et samedi soir")),
  ("ul", [
    T("בית הקפה החלבי Parakalo פתוח ביום שישי עד 15:00, והמכולת E-Kosher מ-10:00 עד 15:00. זה הזמן לחלות, ליין ולנשנושים.", "The dairy café Parakalo is open on Friday until 15:00 and the E-Kosher grocery from 10:00 to 15:00. That's the time for challah, wine and snacks.", "Le café lacté Parakalo est ouvert le vendredi jusqu'à 15h et l'épicerie E-Kosher de 10h à 15h : le moment d'acheter 'hallot, vin et en-cas."),
    T("Parakalo נפתח שוב במוצאי שבת, שעה אחרי צאת השבת, ונשאר פתוח עד חצות.", "Parakalo reopens on Saturday night, an hour after Shabbat ends, until midnight.", "Parakalo rouvre le samedi soir, une heure après la fin de Chabbat, jusqu'à minuit."),
    T("המסעדה הבשרית Gostijo פתוחה בימים ראשון עד חמישי.", "The meat restaurant Gostijo is open Sunday to Thursday.", "Le restaurant viande Gostijo est ouvert du dimanche au jeudi."),
    T("בדצמבר השבת נכנסת לפני חמש אחר הצהריים, אז לא מתכננים ליום שישי טיול רחוק.", "In December Shabbat starts before 5 pm, so don't plan a far day trip on Friday.", "En décembre, Chabbat commence avant 17h : pas de grande excursion le vendredi.")]),
  ("h2", T("מה עושים בשבת באתונה בהליכה", "What to do on foot on Shabbat", "Que faire à pied le Chabbat")),
  ("p", T("פסירי נמצאת בלב העיר העתיקה. ברגל מגיעים למונסטירקי, לסמטאות של פלאקה ולטיילת דיוניסיו אראופגיטו שלמרגלות האקרופוליס, רחוב להולכי רגל עם נוף אל הגבעה. הגן הלאומי ליד כיכר סינטגמה הוא מקום נוח לשבת בו בצל.",
             "Psiri sits in the heart of the old city. On foot you reach Monastiraki, the lanes of Plaka and Dionysiou Areopagitou, the pedestrian street below the Acropolis. The National Garden by Syntagma Square is a good place to sit in the shade.",
             "Psiri est au cœur de la vieille ville. À pied, on rejoint Monastiraki, les ruelles de Plaka et la rue piétonne Dionysiou Areopagitou, au pied de l'Acropole. Le Jardin national, près de la place Syntagma, est idéal pour s'asseoir à l'ombre.")),
  ("faq", [
    (T("כמה עולה סעודת שבת בבית חב״ד אתונה?", "How much is a Shabbat meal at Chabad of Athens?", "Combien coûte un repas de Chabbat au Beth Habad d'Athènes ?"), T("40 € למבוגר בליל שבת ו-30 € ביום שבת. לסטודנטים 35 € ו-25 €, ולילדים בני 5-12 30 € ו-20 €. נבדק בדצמבר 2026.", "€40 per adult on Friday night and €30 for Shabbat lunch. Students pay €35 and €25, children 5-12 €30 and €20. Checked December 2026.", "40 € par adulte le vendredi soir et 30 € le midi. Étudiants 35 € et 25 €, enfants de 5 à 12 ans 30 € et 20 €. Vérifié en décembre 2026.")),
    (T("יש עירוב באתונה?", "Is there an eruv in Athens?", "Y a-t-il un érouv à Athènes ?"), T("לא. כך מפרסם חב״ד יוון.", "No, according to Chabad of Greece.", "Non, selon Chabad Grèce.")),
    (T("אפשר לישון בבית חב״ד באתונה?", "Can you sleep at the Chabad House in Athens?", "Peut-on dormir au Beth Habad d'Athènes ?"), T("לא. בבית חב״ד אין חדרי לינה, אבל יש סביבו עשרות מלונות ודירות, חלקם במרחק של דקה.", "No. It has no rooms, but there are dozens of hotels and apartments around it, some a minute away.", "Non. Il n'a pas de chambres, mais des dizaines d'hôtels et d'appartements l'entourent, certains à une minute.")),
    (T("איפה כדאי לישון באתונה לשבת?", "Where should I stay in Athens for Shabbat?", "Où loger à Athènes pour Chabbat ?"), T("בפסירי, במונסטירקי או בטיסיו. מכולם הולכים ברגל לבית חב״ד.", "In Psiri, Monastiraki or Thissio. All are within walking distance of the Chabad House.", "À Psiri, Monastiraki ou Thissio, tous à distance de marche du Beth Habad."))]),
  ("links", [(T("בית חב״ד אתונה", "Chabad of Athens", "Beth Habad d'Athènes"), "chabad/athens/"), (T("מסעדות כשרות באתונה", "Kosher restaurants in Athens", "Restaurants casher à Athènes"), "blog/kosher-restaurants-athens/"), (T("זמני שבת", "Shabbat times", "Horaires de Chabbat"), "shabbat/"), (T("3 ימים באתונה", "3 days in Athens", "3 jours à Athènes"), "blog/athens-3-days-kosher/")]),
 ]}
