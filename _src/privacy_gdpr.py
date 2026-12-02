# Одноразово доповнює політику (en, ua, ru) розділами GDPR: контролер, правові підстави, хостинг,
# передача за межі ЄС, строки зберігання, права й скарга до наглядового органу. Потім: python3 build_privacy.py
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))

T = {
'en': dict(
  date='P|Last updated: 1 December 2026.',
  controller='P|Controller: MECHORBIT OÜ, registry code 17451190, Tuukri tn 19-202, 10120 Tallinn, Estonia, info@mechorbit.com. For the data of a workshop’s customers that the workshop enters in the app (section 1.4), the workshop is the controller; we process that data on its behalf and on its instructions.',
  hosting=['LI|Hosting: Hetzner Online GmbH (Germany) — the servers where the app’s data is stored. The mech.vin website is hosted on GitHub Pages (GitHub, Inc., USA), which processes visitors’ IP addresses to deliver the pages;',
           'LI|Google (Google Play) — when you install the app or pay for a subscription in it;'],
  legal=['H4|Legal Basis for Processing',
         'LI|Performance of a contract (Art. 6(1)(b) GDPR) — your account, the workshop, vehicles, estimates, bookings, the team and pay calculation;',
         'LI|Legitimate interests (Art. 6(1)(f) GDPR) — security, support, finding bugs and improving the app;',
         'LI|Legal obligation (Art. 6(1)(c) GDPR) — payment and accounting records;',
         'LI|The data of the workshop’s customers is processed on the workshop’s instructions (Art. 28 GDPR); the workshop is responsible for having a legal basis for it.'],
  transfers=['H4|Transfers Outside the EU',
             'P|Some providers are located outside the EU, for example OpenAI and GitHub in the USA. In such cases we rely on the European Commission’s adequacy decision for the EU–US Data Privacy Framework where the provider is certified under it, or on the European Commission’s standard contractual clauses.'],
  keep=' After an account is deleted, its data is deleted or anonymised, except records we must keep by law — for example, payment and accounting documents, which Estonian law requires us to keep for 7 years.',
  rights=['P|Under the GDPR you have the right to access your data, correct it, have it deleted, restrict its processing, receive it in a machine-readable format (portability) and object to processing based on legitimate interests. Email info@mechorbit.com — we will reply within one month.',
          'P|You can also lodge a complaint with the Estonian Data Protection Inspectorate (Andmekaitse Inspektsioon, www.aki.ee) or with the data protection authority of the EU country where you live or work. If you are outside the EU, contact the personal data protection authority in your country.'],
  contact='P|MECHORBIT OÜ · registry code 17451190 · Tuukri tn 19-202, 10120 Tallinn, Estonia · Email: info@mechorbit.com · Phone: +380 (68) 550 42 02',
  sec=('in section 5', 'in section {n}')),
'ua': dict(
  date='P|Оновлено 1 грудня 2026 року.',
  controller='P|Відповідальний за обробку даних (контролер): MECHORBIT OÜ, реєстраційний код 17451190, Tuukri tn 19-202, 10120 Tallinn, Естонія, info@mechorbit.com. Щодо даних клієнтів майстерні, які майстерня сама вносить у додаток (розділ 1.4), контролером є майстерня, а ми обробляємо ці дані від її імені й за її вказівками.',
  hosting=['LI|Хостингу: Hetzner Online GmbH (Німеччина) — сервери, на яких зберігаються дані додатка. Сайт mech.vin розміщено на GitHub Pages (GitHub, Inc., США) — він обробляє IP-адреси відвідувачів, щоб показувати сторінки;',
           'LI|Google (Google Play) — коли ви встановлюєте додаток або оплачуєте в ньому підписку;'],
  legal=['H4|Правові підстави обробки',
         'LI|Виконання договору (ст. 6(1)(b) GDPR) — ваш акаунт, майстерня, авто, кошториси, запис, команда й розрахунок зарплати;',
         'LI|Законний інтерес (ст. 6(1)(f) GDPR) — безпека, підтримка, пошук помилок і покращення додатка;',
         'LI|Юридичний обов’язок (ст. 6(1)(c) GDPR) — платіжні й бухгалтерські документи;',
         'LI|Дані клієнтів майстерні обробляються за вказівками майстерні (ст. 28 GDPR); за наявність підстави для їх обробки відповідає майстерня.'],
  transfers=['H4|Передача даних за межі ЄС',
             'P|Частина провайдерів розташована за межами ЄС, наприклад OpenAI і GitHub у США. У таких випадках ми спираємося на рішення Європейської комісії про адекватність для EU–US Data Privacy Framework, якщо провайдер сертифікований за ним, або на стандартні договірні умови Європейської комісії.'],
  keep=' Після видалення акаунта його дані видаляються або знеособлюються, крім записів, які ми зобов’язані зберігати за законом, — наприклад, платіжних і бухгалтерських документів, які за законом Естонії зберігаються 7 років.',
  rights=['P|За GDPR ви маєте право дізнатися, які дані про вас зберігаються, виправити їх, видалити, обмежити їх обробку, отримати їх у машиночитному форматі (перенесення) та заперечити проти обробки на підставі законного інтересу. Напишіть на info@mechorbit.com — відповімо протягом місяця.',
          'P|Також ви можете подати скаргу до Інспекції із захисту даних Естонії (Andmekaitse Inspektsioon, www.aki.ee) або до органу із захисту даних країни ЄС, де ви живете чи працюєте. Якщо ви за межами ЄС — до органу із захисту персональних даних своєї країни.'],
  contact='P|MECHORBIT OÜ · реєстраційний код 17451190 · Tuukri tn 19-202, 10120 Tallinn, Естонія · Email: info@mechorbit.com · Телефон: +380 (68) 550 42 02',
  sec=('з розділу 5', 'з розділу {n}')),
'ru': dict(
  date='P|Обновлено 1 декабря 2026 года.',
  controller='P|Ответственный за обработку данных (контролёр): MECHORBIT OÜ, регистрационный код 17451190, Tuukri tn 19-202, 10120 Tallinn, Эстония, info@mechorbit.com. В отношении данных клиентов мастерской, которые мастерская сама вносит в приложение (раздел 1.4), контролёром является мастерская, а мы обрабатываем эти данные от её имени и по её указаниям.',
  hosting=['LI|Хостингу: Hetzner Online GmbH (Германия) — серверы, на которых хранятся данные приложения. Сайт mech.vin размещён на GitHub Pages (GitHub, Inc., США) — он обрабатывает IP-адреса посетителей, чтобы показывать страницы;',
           'LI|Google (Google Play) — когда вы устанавливаете приложение или оплачиваете в нём подписку;'],
  legal=['H4|Правовые основания обработки',
         'LI|Исполнение договора (ст. 6(1)(b) GDPR) — ваш аккаунт, мастерская, авто, сметы, запись, команда и расчёт зарплаты;',
         'LI|Законный интерес (ст. 6(1)(f) GDPR) — безопасность, поддержка, поиск ошибок и улучшение приложения;',
         'LI|Юридическая обязанность (ст. 6(1)(c) GDPR) — платёжные и бухгалтерские документы;',
         'LI|Данные клиентов мастерской обрабатываются по указаниям мастерской (ст. 28 GDPR); за наличие основания для их обработки отвечает мастерская.'],
  transfers=['H4|Передача данных за пределы ЕС',
             'P|Часть провайдеров находится за пределами ЕС, например OpenAI и GitHub в США. В таких случаях мы опираемся на решение Европейской комиссии об адекватности для EU–US Data Privacy Framework, если провайдер сертифицирован по нему, или на стандартные договорные условия Европейской комиссии.'],
  keep=' После удаления аккаунта его данные удаляются или обезличиваются, кроме записей, которые мы обязаны хранить по закону, — например, платёжных и бухгалтерских документов, которые по закону Эстонии хранятся 7 лет.',
  rights=['P|По GDPR вы вправе узнать, какие данные о вас хранятся, исправить их, удалить, ограничить их обработку, получить их в машиночитаемом формате (перенос) и возразить против обработки на основании законного интереса. Напишите на info@mechorbit.com — ответим в течение месяца.',
          'P|Также вы можете подать жалобу в Инспекцию по защите данных Эстонии (Andmekaitse Inspektsioon, www.aki.ee) или в орган по защите данных страны ЕС, где вы живёте или работаете. Если вы за пределами ЕС — в орган по защите персональных данных своей страны.'],
  contact='P|MECHORBIT OÜ · регистрационный код 17451190 · Tuukri tn 19-202, 10120 Tallinn, Эстония · Email: info@mechorbit.com · Телефон: +380 (68) 550 42 02',
  sec=('из раздела 5', 'из раздела {n}')),
}

for lang, d in T.items():
    p = f'{HERE}/privacy-{lang}.txt'
    L = open(p, encoding='utf-8').read().strip().split('\n')
    if any('17451190' in x for x in L): print(lang, 'already'); continue
    h4 = [i for i, x in enumerate(L) if x.startswith('H4|')]          # 12 розділів
    assert len(h4) == 12 and L[1].startswith('P|'), lang
    sec = lambda k: h4[k - 1]                                         # індекс заголовка розділу k
    out = []
    for i, x in enumerate(L):
        if i == 1: out.append(d['date']); continue
        if i == sec(4): out += d['legal']                             # нові підстави — перед «4. Що бачить клієнт»
        if i == sec(6): out += d['transfers']                         # передача за межі ЄС — після «5. Кому передаємо»
        if sec(5) < i < sec(6) and x.startswith('LI|') and i == sec(5) + 1:
            out += d['hosting']; continue                             # перший пункт розділу 5 — хостинг
        if sec(6) < i < sec(7) and x.startswith('P|') and i == sec(7) - 1:
            out.append(x + d['keep']); continue                       # строк зберігання
        if sec(8) < i < sec(9) and x.startswith('P|'):
            out += d['rights']; continue
        if i > sec(12) and x.startswith('P|'):
            out.append(d['contact']); continue
        out.append(x)
        if i == 3: out.append(d['controller'])                        # після вступу (рядок 4)
    # перенумерація розділів і посилання на «розділ 5» (кому передаємо)
    n, who = 0, None
    for i, x in enumerate(out):
        if x.startswith('H4|'):
            n += 1; title = re.sub(r'^\d+\.\s*', '', x[3:]); out[i] = f'H4|{n}. {title}'
            if title == L[sec(5)][3:].split('. ', 1)[1]: who = n
    a, b = d['sec']
    out = [x.replace(a, b.format(n=who)) for x in out]
    open(p, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(lang, 'sections', n, 'who-we-share =', who)
