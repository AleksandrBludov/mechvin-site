# Блок «Скільки коштує»: тексти розділу. Назви тарифів і пункти — з екрана «Тариф» застосунку (src/screens/Plan.jsx та його переклади)
import json
APP = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'plan-i18n.json'), encoding='utf-8'))
UK_KEYS = ['Безкоштовно', 'Майстерня Pro', 'міс', 'від {v}', 'Власник і 1 механік, {n} авто на місяць', 'Номер з фото, марка й модель — з бази за номером',
           'Кошторис із прайсу або вручну', 'Посилання клієнту й погодження', 'Ваші ціни з актів', 'Власник і до {n} механіків · кожен наступний +{v} / міс',
           'Авто без ліміту', 'Огляд і кошторис голосом', 'VIN і пробіг з фото', 'Кілька механіків', 'Історія авто й нагадування клієнтам',
           'Усе, що в Pro', 'Ваші постачальники: ціни, склади, наявність', 'Звіти, склад, зарплата всього персоналу', 'Повна версія на компʼютері']
APP['uk'] = {k: k for k in UK_KEYS}
FREE_CARS, PRO, SEAT, INCLUDED, CRM_FROM = 30, 15, 7, 2, 29   # з коду застосунку: solo.js FREE_CARS, api/crm.js PRO (щомісяця)
PRO_Q, SEAT_Q = 30, 15   # за 3 місяці (api/crm.js PRO.price.quarter, PRO.seat.quarter) → «від €10 на місяць»
# «від €10 на місяць при оплаті за 3 місяці» — та сама фраза, що на екрані «Тариф» застосунку; і доплата за механіка за 3 місяці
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

# Перший місяць безкоштовно й з усім (рішення 30.11.2026) → далі без оплати — безкоштовний тариф (рішення 4.12.2026):
# власник без механіків, до 30 авто на місяць; команда або більше авто — Pro; постачальники — CRMmech. Так само в застосунку (solo.js FREE_CARS)
TRIAL = {'uk': ('Перший місяць', 'Усе, що в Pro і CRMmech', 'Далі — безкоштовно, Pro або CRMmech'),
         'ru': ('Первый месяц', 'Всё, что в Pro и CRMmech', 'Дальше — бесплатно, Pro или CRMmech'),
         'en': ('First month', 'Everything in Pro and CRMmech', 'Then Free, Pro or CRMmech'),
         'pl': ('Pierwszy miesiąc', 'Wszystko z Pro i CRMmech', 'Potem za darmo, Pro lub CRMmech'),
         'de': ('Erster Monat', 'Alles aus Pro und CRMmech', 'Danach kostenlos, Pro oder CRMmech'),
         'cs': ('První měsíc', 'Vše z Pro i CRMmech', 'Pak zdarma, Pro nebo CRMmech'),
         'fr': ('Premier mois', 'Tout Pro et CRMmech', 'Ensuite gratuit, Pro ou CRMmech'),
         'es': ('Primer mes', 'Todo lo de Pro y CRMmech', 'Después, gratis, Pro o CRMmech')}
# Безкоштовно: (після першого місяця, власник без механіків, до N авто на місяць, кошторис і посилання клієнту, запис і гроші)
FREE = {'uk': ('Після першого місяця, без картки', 'Власник без механіків', 'До {n} авто на місяць', 'Кошторис і посилання клієнту', 'Запис, клієнти й гроші'),
        'ru': ('После первого месяца, без карты', 'Владелец без механиков', 'До {n} авто в месяц', 'Смета и ссылка клиенту', 'Запись, клиенты и деньги'),
        'en': ('After the first month, no card', 'Owner without mechanics', 'Up to {n} cars a month', 'Estimate and link for the client', 'Bookings, clients and money'),
        'pl': ('Po pierwszym miesiącu, bez karty', 'Właściciel bez mechaników', 'Do {n} aut miesięcznie', 'Kosztorys i link dla klienta', 'Zapisy, klienci i pieniądze'),
        'de': ('Nach dem ersten Monat, ohne Karte', 'Inhaber ohne Mechaniker', 'Bis zu {n} Autos im Monat', 'Kostenvoranschlag und Link für den Kunden', 'Termine, Kunden und Geld'),
        'cs': ('Po prvním měsíci, bez karty', 'Majitel bez mechaniků', 'Až {n} aut měsíčně', 'Rozpočet a odkaz pro klienta', 'Objednávky, klienti a peníze'),
        'fr': ('Après le premier mois, sans carte', 'Propriétaire sans mécanicien', 'Jusqu’à {n} voitures par mois', 'Devis et lien pour le client', 'Rendez-vous, clients et argent'),
        'es': ('Después del primer mes, sin tarjeta', 'Propietario sin mecánicos', 'Hasta {n} coches al mes', 'Presupuesto y enlace para el cliente', 'Citas, clientes y dinero')}

def tiers(l):
    a = APP[l]; e = lambda n: f'€{n}'
    return [
        dict(name=TRIAL[l][0], price=e(0), per='', seats=TRIAL[l][2], ticks=[TRIAL[l][1], a['Огляд і кошторис голосом'], a['Ваші постачальники: ціни, склади, наявність']], trial=True),
        dict(name=a['Безкоштовно'], price=e(0), per='', seats=FREE[l][0], ticks=[FREE[l][1], FREE[l][2].replace('{n}', str(FREE_CARS)), FREE[l][3], FREE[l][4]], free=True),
        dict(name=a['Майстерня Pro'], price=e(PRO), per=a['міс'], alt=PROMO[l][1].replace('{q}', e(PRO_Q)), promo=PROMO[l][0].replace('{v}', e(PRO_Q // 3)),
             seats=TEAM[l][1].replace('+{v} / ' + TEAM[l][1].split('+{v} / ')[1], PROMO[l][2].replace('{v}', e(SEAT)).replace('{q}', e(SEAT_Q))),
             ticks=[TEAM[l][0], a['Авто без ліміту'], a['Огляд і кошторис голосом'], a['VIN і пробіг з фото'], a['Історія авто й нагадування клієнтам']], pro=True),
        dict(name='CRMmech', price=e(CRM_FROM), per=a['міс'], seats='', ticks=[a['Усе, що в Pro'], a['Ваші постачальники: ціни, склади, наявність'], a['Звіти, склад, зарплата всього персоналу'], a['Повна версія на компʼютері']]),
    ]

P = {
 'uk': dict(nav='Ціни', lbl='Ціни', h2a='Скільки', h2u='коштує.', lead='Перший місяць — усе безкоштовно, включно з постачальниками. Далі — безкоштовно для власника без механіків або Pro, коли є команда.', note='Без оплати після першого місяця працюєте безкоштовно: власник без механіків, до 30 авто на місяць. Будь-який оплачений тариф CRMmech уже включає Pro.', cta='Почати безкоштовно', sup=' З тарифом CRMmech.',
   q='Скільки коштує mech.vin?', a='Перший місяць — безкоштовно, з усім, що є в Pro і CRMmech, включно з вашими постачальниками. Далі — Майстерня Pro за €15 на місяць або €30 за 3 місяці (від €10 на місяць): авто без ліміту, огляд і кошторис голосом, VIN і пробіг з фото; власник і 2 механіки, кожен наступний +€7 на місяць або +€15 за 3 місяці. Або <a href="{CRM}">CRMmech</a> за €29 на місяць: усе, що в Pro, плюс ваші постачальники, звіти й склад на компʼютері. Якщо після першого місяця не оплачувати, працюєте безкоштовно: власник без механіків, до 30 авто на місяць, без голосу й VIN з фото.'),
 'ru': dict(nav='Цены', lbl='Цены', h2a='Сколько', h2u='стоит.', lead='Первый месяц — всё бесплатно, включая поставщиков. Дальше — бесплатно для владельца без механиков или Pro, когда есть команда.', note='Без оплаты после первого месяца работаете бесплатно: владелец без механиков, до 30 авто в месяц. Любой оплаченный тариф CRMmech уже включает Pro.', cta='Начать бесплатно', sup=' С тарифом CRMmech.',
   q='Сколько стоит mech.vin?', a='Первый месяц — бесплатно, со всем, что есть в Pro и CRMmech, включая ваших поставщиков. Дальше — Мастерская Pro за €15 в месяц или €30 за 3 месяца (от €10 в месяц): авто без лимита, осмотр и смета голосом, VIN и пробег с фото; владелец и 2 механика, каждый следующий +€7 в месяц или +€15 за 3 месяца. Или <a href="{CRM}">CRMmech</a> за €29 в месяц: всё, что в Pro, плюс ваши поставщики, отчёты и склад на компьютере. Если после первого месяца не платить, работаете бесплатно: владелец без механиков, до 30 авто в месяц, без голоса и VIN с фото.'),
 'en': dict(nav='Pricing', lbl='Pricing', h2a='What it', h2u='costs.', lead='The first month is free with everything, suppliers included. Then it’s free for an owner without mechanics, or Pro once you have a team.', note='If you don’t pay after the first month, you keep working for free: owner without mechanics, up to 30 cars a month. Any paid CRMmech plan already includes Pro.', cta='Start for free', sup=' With a CRMmech plan.',
   q='How much does mech.vin cost?', a='The first month is free, with everything in Pro and CRMmech, your suppliers included. After that — Workshop Pro at €15 a month or €30 for 3 months (from €10 a month): unlimited cars, inspection and estimate by voice, VIN and mileage from a photo; the owner and 2 mechanics, each extra one +€7 a month or +€15 for 3 months. Or <a href="{CRM}">CRMmech</a> at €29 a month: everything in Pro plus your suppliers, reports and stock on the computer. If you don’t pay after the first month, you keep working for free: owner without mechanics, up to 30 cars a month, without voice and VIN from a photo.'),
 'pl': dict(nav='Ceny', lbl='Ceny', h2a='Ile to', h2u='kosztuje.', lead='Pierwszy miesiąc — wszystko za darmo, razem z dostawcami. Potem — za darmo dla właściciela bez mechaników albo Pro, gdy masz zespół.', note='Bez opłaty po pierwszym miesiącu pracujesz za darmo: właściciel bez mechaników, do 30 aut miesięcznie. Każdy płatny plan CRMmech zawiera już Pro.', cta='Zacznij za darmo', sup=' W planie CRMmech.',
   q='Ile kosztuje mech.vin?', a='Pierwszy miesiąc jest za darmo, ze wszystkim, co jest w Pro i CRMmech, razem z Twoimi dostawcami. Potem — Warsztat Pro za €15 miesięcznie lub €30 za 3 miesiące (od €10 miesięcznie): auta bez limitu, przegląd i kosztorys głosem, VIN i przebieg ze zdjęcia; właściciel i 2 mechaników, każdy kolejny +€7 miesięcznie lub +€15 za 3 miesiące. Albo <a href="{CRM}">CRMmech</a> za €29 miesięcznie: wszystko z Pro oraz Twoi dostawcy, raporty i magazyn na komputerze. Bez opłaty po pierwszym miesiącu pracujesz za darmo: właściciel bez mechaników, do 30 aut miesięcznie, bez głosu i VIN ze zdjęcia.'),
 'de': dict(nav='Preise', lbl='Preise', h2a='Was es', h2u='kostet.', lead='Der erste Monat ist kostenlos, mit allem — auch mit Lieferanten. Danach kostenlos für Inhaber ohne Mechaniker – oder Pro, sobald Sie ein Team haben.', note='Ohne Zahlung nach dem ersten Monat arbeiten Sie kostenlos weiter: Inhaber ohne Mechaniker, bis zu 30 Autos im Monat. Jeder bezahlte CRMmech-Tarif enthält Pro bereits.', cta='Kostenlos starten', sup=' Mit einem CRMmech-Tarif.',
   q='Was kostet mech.vin?', a='Der erste Monat ist kostenlos, mit allem aus Pro und CRMmech, auch mit Ihren Lieferanten. Danach — Werkstatt Pro für €15 im Monat oder €30 für 3 Monate (ab €10 im Monat): unbegrenzt Fahrzeuge, Inspektion und Kostenvoranschlag per Sprache, VIN und Kilometerstand per Foto; Inhaber und 2 Mechaniker, jeder weitere +€7 im Monat oder +€15 für 3 Monate. Oder <a href="{CRM}">CRMmech</a> für €29 im Monat: alles aus Pro plus Ihre Lieferanten, Berichte und Lager am Computer. Ohne Zahlung nach dem ersten Monat arbeiten Sie kostenlos weiter: Inhaber ohne Mechaniker, bis zu 30 Autos im Monat, ohne Sprache und FIN aus dem Foto.'),
 'cs': dict(nav='Ceny', lbl='Ceny', h2a='Kolik to', h2u='stojí.', lead='První měsíc je vše zdarma, včetně dodavatelů. Pak zdarma pro majitele bez mechaniků, nebo Pro, když máte tým.', note='Bez platby po prvním měsíci pracujete zdarma: majitel bez mechaniků, až 30 aut měsíčně. Každý placený tarif CRMmech už zahrnuje Pro.', cta='Začít zdarma', sup=' S tarifem CRMmech.',
   q='Kolik stojí mech.vin?', a='První měsíc je zdarma, se vším z Pro i CRMmech, včetně vašich dodavatelů. Pak — Servis Pro za €15 měsíčně nebo €30 za 3 měsíce (od €10 měsíčně): auta bez limitu, prohlídka a rozpočet hlasem, VIN a nájezd z fotky; majitel a 2 mechanici, každý další +€7 měsíčně nebo +€15 za 3 měsíce. Nebo <a href="{CRM}">CRMmech</a> za €29 měsíčně: vše z Pro a k tomu vaši dodavatelé, přehledy a sklad na počítači. Bez platby po prvním měsíci pracujete zdarma: majitel bez mechaniků, až 30 aut měsíčně, bez hlasu a VIN z fotky.'),
 'fr': dict(nav='Prix', lbl='Prix', h2a='Combien ça', h2u='coûte.', lead='Le premier mois, tout est gratuit, fournisseurs compris. Ensuite, c’est gratuit pour un propriétaire sans mécanicien, ou Pro dès que vous avez une équipe.', note='Sans paiement après le premier mois, vous continuez gratuitement : propriétaire sans mécanicien, jusqu’à 30 voitures par mois. Tout forfait CRMmech payant inclut déjà Pro.', cta='Commencer gratuitement', sup=' Avec un forfait CRMmech.',
   q='Combien coûte mech.vin ?', a='Le premier mois est gratuit, avec tout Pro et CRMmech, vos fournisseurs compris. Ensuite — Atelier Pro à €15 par mois ou €30 pour 3 mois (dès €10 par mois) : voitures sans limite, contrôle et devis à la voix, VIN et kilométrage par photo ; le patron et 2 mécaniciens, chacun de plus +€7 par mois ou +€15 pour 3 mois. Ou <a href="{CRM}">CRMmech</a> à €29 par mois : tout Pro, plus vos fournisseurs, les rapports et le stock sur ordinateur. Sans paiement après le premier mois, vous continuez gratuitement : propriétaire sans mécanicien, jusqu’à 30 voitures par mois, sans voix ni VIN par photo.'),
 'es': dict(nav='Precios', lbl='Precios', h2a='Cuánto', h2u='cuesta.', lead='El primer mes todo es gratis, proveedores incluidos. Después, gratis para un propietario sin mecánicos, o Pro cuando tengas equipo.', note='Si no pagas después del primer mes, sigues trabajando gratis: propietario sin mecánicos, hasta 30 coches al mes. Cualquier plan de pago de CRMmech ya incluye Pro.', cta='Empezar gratis', sup=' Con un plan de CRMmech.',
   q='¿Cuánto cuesta mech.vin?', a='El primer mes es gratis, con todo lo de Pro y CRMmech, tus proveedores incluidos. Después, Taller Pro por €15 al mes o €30 por 3 meses (desde €10 al mes): coches sin límite, revisión y presupuesto por voz, VIN y kilometraje con una foto; el dueño y 2 mecánicos, cada uno más +€7 al mes o +€15 por 3 meses. O <a href="{CRM}">CRMmech</a> por €29 al mes: todo lo de Pro más tus proveedores, informes y almacén en el ordenador. Si no pagas después del primer mes, sigues trabajando gratis: propietario sin mecánicos, hasta 30 coches al mes, sin voz ni VIN desde una foto.'),
}
