# Блок «Скільки коштує»: тексти розділу. Назви тарифів і пункти — з екрана «Тариф» застосунку (src/screens/Plan.jsx та його переклади)
import json
APP = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'plan-i18n.json'), encoding='utf-8'))
UK_KEYS = ['Безкоштовно', 'Майстерня Pro', 'міс', 'від {v}', 'Власник і 1 механік, {n} авто на місяць', 'Номер з фото, марка й модель — з бази за номером',
           'Кошторис із прайсу або вручну', 'Посилання клієнту й погодження', 'Ваші ціни з актів', 'Власник і до {n} механіків · кожен наступний +{v} / міс',
           'Авто без ліміту', 'Огляд і кошторис голосом', 'VIN і пробіг з фото', 'Кілька механіків', 'Історія авто й нагадування клієнтам',
           'Усе, що в Pro', 'Ваші постачальники: ціни, склади, наявність', 'Звіти, склад, зарплата всього персоналу', 'Повна версія на компʼютері']
APP['uk'] = {k: k for k in UK_KEYS}
FREE_CARS, PRO, SEAT, INCLUDED, CRM_FROM = 30, 10, 5, 2, 29   # з коду застосунку: solo.js FREE_CARS, api/crm.js PRO

TEAM = {'uk': ('Власник і 2 механіки', 'Кожен наступний механік +{v} / міс'), 'ru': ('Владелец и 2 механика', 'Каждый следующий механик +{v} / мес'),
        'en': ('Owner and 2 mechanics', 'Each extra mechanic +{v} / mo'), 'pl': ('Właściciel i 2 mechaników', 'Każdy kolejny mechanik +{v} / mies.'),
        'de': ('Inhaber und 2 Mechaniker', 'Jeder weitere Mechaniker +{v} / Mon.'), 'cs': ('Majitel a 2 mechanici', 'Každý další mechanik +{v} / měs.'),
        'fr': ('Propriétaire et 2 mécaniciens', 'Chaque mécanicien en plus +{v} / mois'), 'es': ('Propietario y 2 mecánicos', 'Cada mecánico más +{v} / mes')}

def tiers(l):
    a = APP[l]; e = lambda n: f'€{n}'
    return [
        dict(name=a['Безкоштовно'], price=e(0), per='', seats='', ticks=[a['Власник і 1 механік, {n} авто на місяць'].replace('{n}', str(FREE_CARS)), a['Номер з фото, марка й модель — з бази за номером'], a['Кошторис із прайсу або вручну'], a['Посилання клієнту й погодження'], a['Ваші ціни з актів']]),
        dict(name=a['Майстерня Pro'], price=e(PRO), per=a['міс'], seats=TEAM[l][1].replace('{v}', e(SEAT)), ticks=[TEAM[l][0], a['Авто без ліміту'], a['Огляд і кошторис голосом'], a['VIN і пробіг з фото'], a['Історія авто й нагадування клієнтам']], pro=True),
        dict(name='CRMmech', price=e(CRM_FROM), per=a['міс'], seats='', ticks=[a['Усе, що в Pro'], a['Ваші постачальники: ціни, склади, наявність'], a['Звіти, склад, зарплата всього персоналу'], a['Повна версія на компʼютері']]),
    ]

P = {
 'uk': dict(nav='Ціни', lbl='Ціни', h2a='Скільки', h2u='коштує.', lead='Почніть безкоштовно. Платіть, коли знадобиться більше авто, голос або механіки.', note='Будь-який оплачений тариф CRMmech уже включає Pro.', cta='Почати безкоштовно', sup=' З тарифом CRMmech.',
   q='Скільки коштує mech.vin?', a='Безкоштовно — власник і 1 механік, до 30 авто на місяць: номер з фото, кошторис з прайсу, посилання клієнту. Майстерня Pro — €10 на місяць: авто без ліміту, огляд і кошторис голосом, VIN і пробіг з фото; власник і 2 механіки, кожен наступний +€5 на місяць. <a href="{CRM}">CRMmech</a> — €29 на місяць: усе, що в Pro, плюс ваші постачальники, звіти й склад на компʼютері.'),
 'ru': dict(nav='Цены', lbl='Цены', h2a='Сколько', h2u='стоит.', lead='Начните бесплатно. Платите, когда понадобится больше авто, голос или механики.', note='Любой оплаченный тариф CRMmech уже включает Pro.', cta='Начать бесплатно', sup=' С тарифом CRMmech.',
   q='Сколько стоит mech.vin?', a='Бесплатно — владелец и 1 механик, до 30 авто в месяц: номер с фото, смета из прайса, ссылка клиенту. Мастерская Pro — €10 в месяц: авто без лимита, осмотр и смета голосом, VIN и пробег с фото; владелец и 2 механика, каждый следующий +€5 в месяц. <a href="{CRM}">CRMmech</a> — €29 в месяц: всё, что в Pro, плюс ваши поставщики, отчёты и склад на компьютере.'),
 'en': dict(nav='Pricing', lbl='Pricing', h2a='What it', h2u='costs.', lead='Start for free. Pay when you need more cars, voice or mechanics.', note='Any paid CRMmech plan already includes Pro.', cta='Start for free', sup=' With a CRMmech plan.',
   q='How much does mech.vin cost?', a='Free — the owner and 1 mechanic, up to 30 cars a month: plate from a photo, estimates from your price list, a link for the customer. Workshop Pro — €10 a month: unlimited cars, inspection and estimate by voice, VIN and mileage from a photo; the owner and 2 mechanics, each extra one +€5 a month. <a href="{CRM}">CRMmech</a> — €29 a month: everything in Pro plus your suppliers, reports and stock on the computer.'),
 'pl': dict(nav='Ceny', lbl='Ceny', h2a='Ile to', h2u='kosztuje.', lead='Zacznij za darmo. Płać, gdy potrzebujesz więcej aut, głosu lub mechaników.', note='Każdy płatny plan CRMmech zawiera już Pro.', cta='Zacznij za darmo', sup=' W planie CRMmech.',
   q='Ile kosztuje mech.vin?', a='Za darmo — właściciel i 1 mechanik, do 30 aut miesięcznie: tablica ze zdjęcia, kosztorys z cennika, link dla klienta. Warsztat Pro — €10 miesięcznie: auta bez limitu, przegląd i kosztorys głosem, VIN i przebieg ze zdjęcia; właściciel i 2 mechaników, każdy kolejny +€5 miesięcznie. <a href="{CRM}">CRMmech</a> — €29 miesięcznie: wszystko z Pro oraz Twoi dostawcy, raporty i magazyn na komputerze.'),
 'de': dict(nav='Preise', lbl='Preise', h2a='Was es', h2u='kostet.', lead='Kostenlos starten. Zahlen Sie, wenn Sie mehr Autos, Sprache oder Mechaniker brauchen.', note='Jeder bezahlte CRMmech-Tarif enthält Pro bereits.', cta='Kostenlos starten', sup=' Mit einem CRMmech-Tarif.',
   q='Was kostet mech.vin?', a='Kostenlos — Inhaber und 1 Mechaniker, bis zu 30 Autos im Monat: Kennzeichen per Foto, Kostenvoranschlag aus der Preisliste, Link für den Kunden. Werkstatt Pro — €10 im Monat: unbegrenzt Fahrzeuge, Inspektion und Kostenvoranschlag per Sprache, VIN und Kilometerstand per Foto; Inhaber und 2 Mechaniker, jeder weitere +€5 im Monat. <a href="{CRM}">CRMmech</a> — €29 im Monat: alles aus Pro plus Ihre Lieferanten, Berichte und Lager am Computer.'),
 'cs': dict(nav='Ceny', lbl='Ceny', h2a='Kolik to', h2u='stojí.', lead='Začněte zdarma. Plaťte, až budete potřebovat víc aut, hlas nebo mechaniky.', note='Každý placený tarif CRMmech už zahrnuje Pro.', cta='Začít zdarma', sup=' S tarifem CRMmech.',
   q='Kolik stojí mech.vin?', a='Zdarma — majitel a 1 mechanik, až 30 aut měsíčně: SPZ z fotky, rozpočet z ceníku, odkaz pro zákazníka. Servis Pro — €10 měsíčně: auta bez limitu, prohlídka a rozpočet hlasem, VIN a nájezd z fotky; majitel a 2 mechanici, každý další +€5 měsíčně. <a href="{CRM}">CRMmech</a> — €29 měsíčně: vše z Pro a k tomu vaši dodavatelé, přehledy a sklad na počítači.'),
 'fr': dict(nav='Prix', lbl='Prix', h2a='Combien ça', h2u='coûte.', lead='Commencez gratuitement. Payez quand il vous faut plus de voitures, la voix ou des mécaniciens.', note='Tout forfait CRMmech payant inclut déjà Pro.', cta='Commencer gratuitement', sup=' Avec un forfait CRMmech.',
   q='Combien coûte mech.vin ?', a='Gratuit — le patron et 1 mécanicien, jusqu’à 30 voitures par mois : plaque par photo, devis à partir des tarifs, lien pour le client. Atelier Pro — €10 par mois : voitures sans limite, contrôle et devis à la voix, VIN et kilométrage par photo ; le patron et 2 mécaniciens, chacun de plus +€5 par mois. <a href="{CRM}">CRMmech</a> — €29 par mois : tout Pro, plus vos fournisseurs, les rapports et le stock sur ordinateur.'),
 'es': dict(nav='Precios', lbl='Precios', h2a='Cuánto', h2u='cuesta.', lead='Empieza gratis. Paga cuando necesites más coches, voz o mecánicos.', note='Cualquier plan de pago de CRMmech ya incluye Pro.', cta='Empezar gratis', sup=' Con un plan de CRMmech.',
   q='¿Cuánto cuesta mech.vin?', a='Gratis: el dueño y 1 mecánico, hasta 30 coches al mes: matrícula con una foto, presupuesto con tus tarifas, enlace para el cliente. Taller Pro: €10 al mes: coches sin límite, revisión y presupuesto por voz, VIN y kilometraje con una foto; el dueño y 2 mecánicos, cada uno más +€5 al mes. <a href="{CRM}">CRMmech</a>: €29 al mes: todo lo de Pro más tus proveedores, informes y almacén en el ordenador.'),
}
