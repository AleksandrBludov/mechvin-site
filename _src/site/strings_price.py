# Блок «Скільки коштує»: тексти розділу. Назви тарифів і пункти — з екрана «Тариф» застосунку (src/screens/Plan.jsx та його переклади)
import json
APP = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'plan-i18n.json'), encoding='utf-8'))
UK_KEYS = ['Безкоштовно', 'Майстерня Pro', 'міс', 'від {v}', 'Власник і 1 механік, {n} авто на місяць', 'Номер з фото, марка й модель — з бази за номером',
           'Кошторис із прайсу або вручну', 'Посилання клієнту й погодження', 'Ваші ціни з актів', 'Власник і до {n} механіків · кожен наступний +{v} / міс',
           'Авто без ліміту', 'Огляд і кошторис голосом', 'VIN і пробіг з фото', 'Кілька механіків', 'Історія авто й нагадування клієнтам',
           'Усе, що в Pro', 'Ваші постачальники: ціни, склади, наявність', 'Звіти, склад, зарплата всього персоналу', 'Повна версія на компʼютері']
APP['uk'] = {k: k for k in UK_KEYS}
# Ціни — як у Google Play (рішення 05.12.2026): ціна сайту / 0,85, округлена до .99, з ПДВ. Таблиця — mechvin-store-subscriptions.csv
FREE_CARS, INCLUDED = 30, 2               # solo.js START_CARS (ліміт «Старту»); власник і 2 механіки в ціні
START = '9.99'                            # start_solo: «Старт» — та сама ціна в Google Play і на сайті, без надбавки
PRO, PRO_Q = '17.99', '35.99'             # pro_team_2, pro_q_team_2 → «від €12 на місяць при оплаті за 3 місяці»
PROCRM, PROCRM_Q = '51.99', '137.99'      # procrm_team_2, procrm_q_team_2 (Pro + CRMmech Start)
SEAT, SEAT_Q = '8', '17\u2060–\u206018'  # Фіксована доплата за місяць. За 3 місяці — діапазон.
DOT = {'en'}                              # десяткова крапка; решта мов — кома
def eur(l, v):
    return '€' + (str(v) if l in DOT else str(v).replace('.', ','))
# «від €12 на місяць при оплаті за 3 місяці» — та сама фраза, що на екрані «Тариф» застосунку; і доплата за механіка за 3 місяці
PROMO = {'uk': ('від {v} на місяць при оплаті за 3 місяці', 'або {q} за 3 місяці', '+{v} / міс або +{q} за 3 міс'),
         'ru': ('от {v} в месяц при оплате за 3 месяца', 'или {q} за 3 месяца', '+{v} / мес или +{q} за 3 мес'),
         'en': ('from {v} a month when paying for 3 months', 'or {q} for 3 months', '+{v} / mo or +{q} per 3 mo'),
         'pl': ('od {v} miesięcznie przy płatności za 3 miesiące', 'lub {q} za 3 miesiące', '+{v} / mies. lub +{q} za 3 mies.'),
         'de': ('ab {v} pro Monat bei Zahlung für 3 Monate', 'oder {q} für 3 Monate', '+{v} / Mon. oder +{q} für 3 Mon.'),
         'cs': ('od {v} měsíčně při platbě za 3 měsíce', 'nebo {q} za 3 měsíce', '+{v} / měs. nebo +{q} za 3 měs.'),
         'fr': ('à partir de {v} par mois en payant 3 mois', 'ou {q} pour 3 mois', '+{v} / mois ou +{q} pour 3 mois'),
         'es': ('desde {v} al mes pagando 3 meses', 'o {q} por 3 meses', '+{v} / mes o +{q} por 3 meses')}

TEAM = {'uk': ('Власник і 2 механіки', 'Кожен наступний механік +{v} / міс'), 'ru': ('Владелец и 2 механика', 'Каждый следующий механик +{v} / мес'),
        'en': ('Owner and 2 mechanics', 'Each extra mechanic +{v} / mo'), 'pl': ('Właściciel i 2 mechaników', 'Każdy kolejny mechanik +{v} / mies.'),
        'de': ('Inhaber und 2 Mechaniker', 'Jeder weitere Mechaniker +{v} / Mon.'), 'cs': ('Majitel a 2 mechanici', 'Každý další mechanik +{v} / měs.'),
        'fr': ('Propriétaire et 2 mécaniciens', 'Chaque mécanicien en plus +{v} / mois'), 'es': ('Propietario y 2 mecánicos', 'Cada mecánico más +{v} / mes')}

# Перший місяць безкоштовно й з усім (рішення 30.11.2026) → далі «Старт» €9,99 (рішення 10.12.2026, безкоштовного тарифу немає):
# власник без механіків, до 30 авто на місяць; команда або більше авто — Pro; постачальники — CRMmech. Так само в застосунку (solo.js START_CARS).
# Без оплати після першого місяця всі дані лишаються, а нових авто не прийняти.
TRIAL = {'uk': ('Перший місяць', 'Усе, що в Pro + CRM', 'Далі — Старт, Pro або Pro + CRM'),
         'ru': ('Первый месяц', 'Всё, что в Pro + CRM', 'Дальше — Старт, Pro или Pro + CRM'),
         'en': ('First month', 'Everything in Pro + CRM', 'Then Start, Pro or Pro + CRM'),
         'pl': ('Pierwszy miesiąc', 'Wszystko z Pro + CRM', 'Potem Start, Pro lub Pro + CRM'),
         'de': ('Erster Monat', 'Alles aus Pro + CRM', 'Danach Start, Pro oder Pro + CRM'),
         'cs': ('První měsíc', 'Vše z Pro + CRM', 'Pak Start, Pro nebo Pro + CRM'),
         'fr': ('Premier mois', 'Tout Pro + CRM', 'Ensuite Start, Pro ou Pro + CRM'),
         'es': ('Primer mes', 'Todo lo de Pro + CRM', 'Después, Start, Pro o Pro + CRM')}
# «Старт» €9,99: (після першого місяця, власник без механіків, до N авто на місяць, кошторис і посилання клієнту, запис і гроші)
FREE = {'uk': ('Після першого місяця', 'Власник без механіків', 'До {n} авто на місяць', 'Кошторис і посилання клієнту', 'Запис, клієнти й гроші'),
        'ru': ('После первого месяца', 'Владелец без механиков', 'До {n} авто в месяц', 'Смета и ссылка клиенту', 'Запись, клиенты и деньги'),
        'en': ('After the first month', 'Owner without mechanics', 'Up to {n} cars a month', 'Estimate and link for the client', 'Bookings, clients and money'),
        'pl': ('Po pierwszym miesiącu', 'Właściciel bez mechaników', 'Do {n} aut miesięcznie', 'Kosztorys i link dla klienta', 'Zapisy, klienci i pieniądze'),
        'de': ('Nach dem ersten Monat', 'Inhaber ohne Mechaniker', 'Bis zu {n} Autos im Monat', 'Kostenvoranschlag und Link für den Kunden', 'Termine, Kunden und Geld'),
        'cs': ('Po prvním měsíci', 'Majitel bez mechaniků', 'Až {n} aut měsíčně', 'Rozpočet a odkaz pro klienta', 'Objednávky, klienti a peníze'),
        'fr': ('Après le premier mois', 'Propriétaire sans mécanicien', 'Jusqu’à {n} voitures par mois', 'Devis et lien pour le client', 'Rendez-vous, clients et argent'),
        'es': ('Después del primer mes', 'Propietario sin mecánicos', 'Hasta {n} coches al mes', 'Presupuesto y enlace para el cliente', 'Citas, clientes y dinero')}

def tiers(l):
    a = APP[l]; e = lambda n: eur(l, n)
    seats = TEAM[l][1].replace('+{v} / ' + TEAM[l][1].split('+{v} / ')[1], PROMO[l][2].replace('+', '+\u2060').replace('{v}', e(SEAT)).replace('{q}', e(SEAT_Q)))
    return [
        dict(name=TRIAL[l][0], price=e(0), per='', seats=TRIAL[l][2], ticks=[TRIAL[l][1], a['Огляд і кошторис голосом'], a['Ваші постачальники: ціни, склади, наявність']], trial=True),
        dict(name='Старт' if l in ('uk', 'ru') else 'Start', price=e(START), per=a['міс'], seats=FREE[l][0], ticks=[FREE[l][1], FREE[l][2].replace('{n}', str(FREE_CARS)), FREE[l][3], FREE[l][4]], start=True),
        dict(name=a['Майстерня Pro'], price=e(PRO), per=a['міс'], alt=PROMO[l][1].replace('{q}', e(PRO_Q)), promo=PROMO[l][0].replace('{v}', e(12)),
             seats=seats, ticks=[TEAM[l][0], a['Авто без ліміту'], a['Огляд і кошторис голосом'], a['VIN і пробіг з фото'], a['Історія авто й нагадування клієнтам']], pro=True),
        dict(name='Pro + CRM', price=e(PROCRM), per=a['міс'], alt=PROMO[l][1].replace('{q}', e(PROCRM_Q)), promo=PROMO[l][0].replace('{v}', e(46)), seats=seats,
             ticks=[a['Усе, що в Pro'], a['Ваші постачальники: ціни, склади, наявність'], a['Звіти, склад, зарплата всього персоналу'], a['Повна версія на компʼютері']], procrm=True),
    ]

P = {
 'uk': dict(nav='Ціни', lbl='Ціни', h2a='Скільки', h2u='коштує.', lead='Перший місяць — усе безкоштовно, включно з постачальниками. Далі — Старт за €9,99 на місяць для власника без механіків або Pro, коли є команда.', note='Без оплати після першого місяця всі дані лишаються, а нові авто — з тарифом. Ціни Google Play, з ПДВ. В Україні — оплата в гривні за курсом НБУ.', cta='Почати безкоштовно', sup=' З тарифом CRMmech.',
   q='Скільки коштує mech.vin?', a='Перший місяць — безкоштовно, з усім, що є в Pro + CRM, включно з вашими постачальниками. Далі — Старт за €9,99 на місяць для власника без механіків (до 30 авто на місяць) або Майстерня Pro за €17,99 на місяць або €35,99 за 3 місяці (від €12 на місяць): авто без ліміту, огляд і кошторис голосом, VIN і пробіг з фото; власник і 2 механіки, кожен наступний +€{seat} на місяць. Або Pro + CRM за €51,99 на місяць: усе, що в Pro, плюс <a href="{CRM}">CRMmech</a> — ваші постачальники, звіти й склад на компʼютері. Ціни Google Play, з ПДВ; в Україні — оплата в гривні за курсом НБУ. Якщо після першого місяця не оплатити, усі дані лишаються, а нові авто можна приймати лише з тарифом.'),
 'ru': dict(nav='Цены', lbl='Цены', h2a='Сколько', h2u='стоит.', lead='Первый месяц — всё бесплатно, включая поставщиков. Дальше — Старт за €9,99 в месяц для владельца без механиков или Pro, когда есть команда.', note='Без оплаты после первого месяца все данные остаются, а новые авто — с тарифом. Цены Google Play, с НДС; магазин может показать их в вашей валюте.', cta='Начать бесплатно', sup=' С тарифом CRMmech.',
   q='Сколько стоит mech.vin?', a='Первый месяц — бесплатно, со всем, что есть в Pro + CRM, включая ваших поставщиков. Дальше — Старт за €9,99 в месяц для владельца без механиков (до 30 авто в месяц) или Мастерская Pro за €17,99 в месяц или €35,99 за 3 месяца (от €12 в месяц): авто без лимита, осмотр и смета голосом, VIN и пробег с фото; владелец и 2 механика, каждый следующий +€{seat} в месяц. Или Pro + CRM за €51,99 в месяц: всё, что в Pro, плюс <a href="{CRM}">CRMmech</a> — ваши поставщики, отчёты и склад на компьютере. Цены Google Play, с НДС. Если после первого месяца не оплатить, все данные остаются, а новые авто можно принимать только с тарифом.'),
 'en': dict(nav='Pricing', lbl='Pricing', h2a='What it', h2u='costs.', lead='The first month is free with everything, suppliers included. Then Start at €9.99 a month for an owner without mechanics, or Pro once you have a team.', note='If you don’t pay after the first month, all your data stays; new cars need a plan. Google Play prices, VAT included; the store may show them in your currency.', cta='Start for free', sup=' With a CRMmech plan.',
   q='How much does mech.vin cost?', a='The first month is free, with everything in Pro + CRM, your suppliers included. After that — Start at €9.99 a month for an owner without mechanics (up to 30 cars a month), or Workshop Pro at €17.99 a month or €35.99 for 3 months (from €12 a month): unlimited cars, inspection and estimate by voice, VIN and mileage from a photo; the owner and 2 mechanics, each extra one +€{seat} a month. Or Pro + CRM at €51.99 a month: everything in Pro plus <a href="{CRM}">CRMmech</a> — your suppliers, reports and stock on the computer. Google Play prices, VAT included. If you don’t pay after the first month, all your data stays, and new cars can only be added with a plan.'),
 'pl': dict(nav='Ceny', lbl='Ceny', h2a='Ile to', h2u='kosztuje.', lead='Pierwszy miesiąc — wszystko za darmo, razem z dostawcami. Potem — Start za €9,99 miesięcznie dla właściciela bez mechaników albo Pro, gdy masz zespół.', note='Bez opłaty po pierwszym miesiącu wszystkie dane zostają, a nowe auta — z planem. Ceny Google Play z VAT; sklep może pokazać je w Twojej walucie.', cta='Zacznij za darmo', sup=' W planie CRMmech.',
   q='Ile kosztuje mech.vin?', a='Pierwszy miesiąc jest za darmo, ze wszystkim, co jest w Pro + CRM, razem z Twoimi dostawcami. Potem — Start za €9,99 miesięcznie dla właściciela bez mechaników (do 30 aut miesięcznie) albo Warsztat Pro za €17,99 miesięcznie lub €35,99 za 3 miesiące (od €12 miesięcznie): auta bez limitu, przegląd i kosztorys głosem, VIN i przebieg ze zdjęcia; właściciel i 2 mechaników, każdy kolejny +€{seat} miesięcznie. Albo Pro + CRM za €51,99 miesięcznie: wszystko z Pro oraz <a href="{CRM}">CRMmech</a> — Twoi dostawcy, raporty i magazyn na komputerze. Ceny Google Play z VAT. Bez opłaty po pierwszym miesiącu wszystkie dane zostają, a nowe auta można przyjmować tylko z planem.'),
 'de': dict(nav='Preise', lbl='Preise', h2a='Was es', h2u='kostet.', lead='Der erste Monat ist kostenlos, mit allem — auch mit Lieferanten. Danach Start für €9,99 im Monat für Inhaber ohne Mechaniker – oder Pro, sobald Sie ein Team haben.', note='Ohne Zahlung nach dem ersten Monat bleiben alle Daten erhalten; neue Autos nur mit Tarif. Google-Play-Preise inkl. MwSt.; der Store kann sie in Ihrer Währung anzeigen.', cta='Kostenlos starten', sup=' Mit einem CRMmech-Tarif.',
   q='Was kostet mech.vin?', a='Der erste Monat ist kostenlos, mit allem aus Pro + CRM, auch mit Ihren Lieferanten. Danach — Start für €9,99 im Monat für Inhaber ohne Mechaniker (bis zu 30 Autos im Monat) oder Werkstatt Pro für €17,99 im Monat oder €35,99 für 3 Monate (ab €12 im Monat): unbegrenzt Fahrzeuge, Inspektion und Kostenvoranschlag per Sprache, VIN und Kilometerstand per Foto; Inhaber und 2 Mechaniker, jeder weitere +€{seat} im Monat. Oder Pro + CRM für €51,99 im Monat: alles aus Pro plus <a href="{CRM}">CRMmech</a> — Ihre Lieferanten, Berichte und Lager am Computer. Google-Play-Preise inkl. MwSt. Ohne Zahlung nach dem ersten Monat bleiben alle Daten erhalten, neue Autos lassen sich nur mit Tarif aufnehmen.'),
 'cs': dict(nav='Ceny', lbl='Ceny', h2a='Kolik to', h2u='stojí.', lead='První měsíc je vše zdarma, včetně dodavatelů. Pak Start za €9,99 měsíčně pro majitele bez mechaniků, nebo Pro, když máte tým.', note='Bez platby po prvním měsíci všechna data zůstávají, nová auta jen s tarifem. Ceny Google Play s DPH; obchod je může ukázat ve vaší měně.', cta='Začít zdarma', sup=' S tarifem CRMmech.',
   q='Kolik stojí mech.vin?', a='První měsíc je zdarma, se vším z Pro + CRM, včetně vašich dodavatelů. Pak — Start za €9,99 měsíčně pro majitele bez mechaniků (až 30 aut měsíčně), nebo Servis Pro za €17,99 měsíčně nebo €35,99 za 3 měsíce (od €12 měsíčně): auta bez limitu, prohlídka a rozpočet hlasem, VIN a nájezd z fotky; majitel a 2 mechanici, každý další +€{seat} měsíčně. Nebo Pro + CRM za €51,99 měsíčně: vše z Pro a k tomu <a href="{CRM}">CRMmech</a> — vaši dodavatelé, přehledy a sklad na počítači. Ceny Google Play s DPH. Bez platby po prvním měsíci všechna data zůstávají a nová auta lze přijímat jen s tarifem.'),
 'fr': dict(nav='Prix', lbl='Prix', h2a='Combien ça', h2u='coûte.', lead='Le premier mois, tout est gratuit, fournisseurs compris. Ensuite, Start à €9,99 par mois pour un propriétaire sans mécanicien, ou Pro dès que vous avez une équipe.', note='Sans paiement après le premier mois, toutes vos données restent ; nouvelles voitures avec une formule. Prix Google Play TVA incluse ; le store peut les afficher dans votre devise.', cta='Commencer gratuitement', sup=' Avec un forfait CRMmech.',
   q='Combien coûte mech.vin ?', a='Le premier mois est gratuit, avec tout Pro + CRM, vos fournisseurs compris. Ensuite — Start à €9,99 par mois pour un propriétaire sans mécanicien (jusqu’à 30 voitures par mois), ou Atelier Pro à €17,99 par mois ou €35,99 pour 3 mois (dès €12 par mois) : voitures sans limite, contrôle et devis à la voix, VIN et kilométrage par photo ; le patron et 2 mécaniciens, chacun de plus +€{seat} par mois. Ou Pro + CRM à €51,99 par mois : tout Pro, plus <a href="{CRM}">CRMmech</a> — vos fournisseurs, les rapports et le stock sur ordinateur. Prix Google Play TVA incluse. Sans paiement après le premier mois, toutes vos données restent, et les nouvelles voitures ne s’ajoutent qu’avec une formule.'),
 'es': dict(nav='Precios', lbl='Precios', h2a='Cuánto', h2u='cuesta.', lead='El primer mes todo es gratis, proveedores incluidos. Después, Start por €9,99 al mes para un propietario sin mecánicos, o Pro cuando tengas equipo.', note='Si no pagas después del primer mes, todos tus datos se conservan; coches nuevos con un plan. Precios de Google Play con IVA; la tienda puede mostrarlos en tu moneda.', cta='Empezar gratis', sup=' Con un plan de CRMmech.',
   q='¿Cuánto cuesta mech.vin?', a='El primer mes es gratis, con todo lo de Pro + CRM, tus proveedores incluidos. Después, Start por €9,99 al mes para un propietario sin mecánicos (hasta 30 coches al mes), o Taller Pro por €17,99 al mes o €35,99 por 3 meses (desde €12 al mes): coches sin límite, revisión y presupuesto por voz, VIN y kilometraje con una foto; el dueño y 2 mecánicos, cada uno más +€{seat} al mes. O Pro + CRM por €51,99 al mes: todo lo de Pro más <a href="{CRM}">CRMmech</a> — tus proveedores, informes y almacén en el ordenador. Precios de Google Play con IVA. Si no pagas después del primer mes, todos tus datos se conservan y solo puedes añadir coches nuevos con un plan.'),
}

# FAQ і структуровані дані мають ту саму доплату, що й калькулятор.
for lang, info in P.items():
    info['a'] = info['a'].replace('{seat}', SEAT)
