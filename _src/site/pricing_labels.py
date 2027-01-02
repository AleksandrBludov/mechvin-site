"""Підписи блоку цін. one/few/many/other відповідають Intl.PluralRules і формам числівника в plural()."""

LABELS = {
    'uk': dict(title='Перший місяць', accent='безкоштовно', lead='З усім, що є в Pro. Далі платите лише за кількість людей.',
               count='Людей у застосунку', hint='Разом із власником', less='Прибрати людину', more='Додати людину', month='міс',
               one='{n} людина', few='{n} людини', many='{n} людей', other='{n} людини', upTo='До 3 людей',
               solo='Працюю сам', soloOnly='Тільки для власника', crew='Власник і співробітники',
               cars='До {n} авто на місяць', bookings='Запис клієнтів', quotes='Кошториси й погодження', money='Облік грошей',
               unlimited='Авто без ліміту', voice='Огляд і кошторис голосом', vin='VIN і пробіг з фото', history='Історія авто й нагадування клієнтам', chat='Чат із клієнтами', team='Чат команди',
               all='Усі ціни за місяць', over='Понад 11 людей — оплата карткою на app.mech.vin.',
               note='Ціни Google Play. Підписка поновлюється щомісяця, скасувати можна будь-коли. Суму видно до оплати.'),
    'ru': dict(title='Первый месяц', accent='бесплатно', lead='Со всем, что есть в Pro. Дальше платите только за количество людей.',
               count='Людей в приложении', hint='Вместе с владельцем', less='Убрать человека', more='Добавить человека', month='мес',
               one='{n} человек', few='{n} человека', many='{n} человек', other='{n} человека', upTo='До 3 человек',
               solo='Работаю сам', soloOnly='Только для владельца', crew='Владелец и сотрудники',
               cars='До {n} авто в месяц', bookings='Запись клиентов', quotes='Сметы и согласование', money='Учёт денег',
               unlimited='Авто без лимита', voice='Осмотр и смета голосом', vin='VIN и пробег с фото', history='История авто и напоминания клиентам', chat='Чат с клиентами', team='Чат команды',
               all='Все цены за месяц', over='Больше 11 человек — оплата картой на app.mech.vin.',
               note='Цены Google Play. Подписка продлевается каждый месяц, отменить можно в любой момент. Сумму видно до оплаты.'),
    'en': dict(title='First month', accent='free', lead='With everything in Pro. After that you pay only for the number of people.',
               count='People using the app', hint='Including the owner', less='Remove a person', more='Add a person', month='mo',
               one='{n} person', few='{n} people', many='{n} people', other='{n} people', upTo='Up to 3 people',
               solo='I work alone', soloOnly='Owner only', crew='Owner and employees',
               cars='Up to {n} cars a month', bookings='Customer bookings', quotes='Estimates and approvals', money='Income and expenses',
               unlimited='Unlimited cars', voice='Inspection and estimate by voice', vin='VIN and mileage from a photo', history='Vehicle history and customer reminders', chat='Chat with customers', team='Team chat',
               all='All prices per month', over='More than 11 people: pay by card at app.mech.vin.',
               note='Google Play prices. The subscription renews monthly, cancel any time. You see the total before you pay.'),
    'pl': dict(title='Pierwszy miesiąc', accent='gratis', lead='Ze wszystkim, co jest w Pro. Potem płacisz tylko za liczbę osób.',
               count='Osoby w aplikacji', hint='Razem z właścicielem', less='Usuń osobę', more='Dodaj osobę', month='mies.',
               one='{n} osoba', few='{n} osoby', many='{n} osób', other='{n} osoby', upTo='Do 3 osób',
               solo='Pracuję sam', soloOnly='Tylko dla właściciela', crew='Właściciel i pracownicy',
               cars='Do {n} aut miesięcznie', bookings='Umawianie wizyt', quotes='Kosztorysy i akceptacja', money='Przychody i wydatki',
               unlimited='Auta bez limitu', voice='Przegląd i kosztorys głosem', vin='VIN i przebieg ze zdjęcia', history='Historia auta i przypomnienia dla klientów', chat='Czat z klientami', team='Czat zespołu',
               all='Wszystkie ceny za miesiąc', over='Powyżej 11 osób — płatność kartą na app.mech.vin.',
               note='Ceny Google Play. Subskrypcja odnawia się co miesiąc, możesz ją anulować w każdej chwili. Kwotę widać przed płatnością.'),
    'de': dict(title='Erster Monat', accent='kostenlos', lead='Mit allem aus Pro. Danach zahlen Sie nur nach Anzahl der Personen.',
               count='Personen in der App', hint='Einschließlich Inhaber', less='Person entfernen', more='Person hinzufügen', month='Monat',
               one='{n} Person', few='{n} Personen', many='{n} Personen', other='{n} Personen', upTo='Bis 3 Personen',
               solo='Ich arbeite allein', soloOnly='Nur für den Inhaber', crew='Inhaber und Mitarbeiter',
               cars='Bis zu {n} Autos im Monat', bookings='Terminplanung', quotes='Kostenvoranschläge und Freigaben', money='Einnahmen und Ausgaben',
               unlimited='Autos ohne Limit', voice='Inspektion und Kostenvoranschlag per Sprache', vin='VIN und Kilometerstand per Foto', history='Fahrzeughistorie und Kundenerinnerungen', chat='Chat mit Kunden', team='Teamchat',
               all='Alle Preise pro Monat', over='Mehr als 11 Personen: Zahlung per Karte auf app.mech.vin.',
               note='Google-Play-Preise. Das Abo verlängert sich monatlich und ist jederzeit kündbar. Den Betrag sehen Sie vor der Zahlung.'),
    'cs': dict(title='První měsíc', accent='zdarma', lead='Se vším, co je v Pro. Pak platíte jen podle počtu lidí.',
               count='Lidé v aplikaci', hint='Včetně majitele', less='Odebrat člověka', more='Přidat člověka', month='měs.',
               one='{n} člověk', few='{n} lidé', many='{n} lidí', other='{n} lidí', upTo='Až 3 lidé',
               solo='Pracuji sám', soloOnly='Pouze pro majitele', crew='Majitel a zaměstnanci',
               cars='Až {n} aut měsíčně', bookings='Objednávání zákazníků', quotes='Rozpočty a schvalování', money='Příjmy a výdaje',
               unlimited='Auta bez limitu', voice='Prohlídka a rozpočet hlasem', vin='VIN a nájezd z fotky', history='Historie auta a připomínky zákazníkům', chat='Chat se zákazníky', team='Týmový chat',
               all='Všechny ceny za měsíc', over='Více než 11 lidí: platba kartou na app.mech.vin.',
               note='Ceny Google Play. Předplatné se obnovuje každý měsíc, zrušit ho můžete kdykoli. Částku vidíte před platbou.'),
    'fr': dict(title='Premier mois', accent='offert', lead='Avec tout ce que contient Pro. Ensuite, vous payez selon le nombre de personnes.',
               count='Personnes dans l’appli', hint='Propriétaire compris', less='Retirer une personne', more='Ajouter une personne', month='mois',
               one='{n} personne', few='{n} personnes', many='{n} personnes', other='{n} personnes', upTo='Jusqu’à 3 personnes',
               solo='Je travaille seul', soloOnly='Propriétaire seul', crew='Propriétaire et employés',
               cars='Jusqu’à {n} voitures par mois', bookings='Prise de rendez-vous', quotes='Devis et validation', money='Recettes et dépenses',
               unlimited='Voitures sans limite', voice='Contrôle et devis à la voix', vin='VIN et kilométrage par photo', history='Historique du véhicule et rappels aux clients', chat='Chat avec les clients', team='Chat de l’équipe',
               all='Tous les prix par mois', over='Plus de 11 personnes : paiement par carte sur app.mech.vin.',
               note='Prix Google Play. L’abonnement se renouvelle chaque mois, résiliable à tout moment. Vous voyez le montant avant de payer.'),
    'es': dict(title='Primer mes', accent='gratis', lead='Con todo lo que incluye Pro. Después pagas solo por el número de personas.',
               count='Personas en la app', hint='Incluido el propietario', less='Quitar una persona', more='Añadir una persona', month='mes',
               one='{n} persona', few='{n} personas', many='{n} personas', other='{n} personas', upTo='Hasta 3 personas',
               solo='Trabajo solo', soloOnly='Solo para el propietario', crew='Propietario y empleados',
               cars='Hasta {n} coches al mes', bookings='Gestión de citas', quotes='Presupuestos y aprobación', money='Ingresos y gastos',
               unlimited='Coches sin límite', voice='Revisión y presupuesto por voz', vin='VIN y kilometraje con una foto', history='Historial del vehículo y recordatorios a clientes', chat='Chat con los clientes', team='Chat del equipo',
               all='Todos los precios al mes', over='Más de 11 personas: pago con tarjeta en app.mech.vin.',
               note='Precios de Google Play. La suscripción se renueva cada mes y puedes cancelarla cuando quieras. Ves el importe antes de pagar.'),
}


def form(lang, n):
    """Форма слова після цілого числа — як Intl.PluralRules (uk, ru, pl, cs; решта — однина й множина)."""
    if lang in ('uk', 'ru'):
        if n % 10 == 1 and n % 100 != 11:
            return 'one'
        return 'few' if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else 'many'
    if lang == 'pl':
        if n == 1:
            return 'one'
        return 'few' if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else 'many'
    if lang == 'cs':
        return 'one' if n == 1 else 'few' if n in (2, 3, 4) else 'other'
    return 'one' if n == 1 else 'other'


def people(lang, n):
    return LABELS[lang][form(lang, n)].replace('{n}', str(n))
