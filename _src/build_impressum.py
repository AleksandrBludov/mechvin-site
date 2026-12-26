# Impressum / Legal notice: python3 _src/build_impressum.py → /impressum.html (mech.vin/impressum)
# Дані — з виписки естонського комерційного реєстру від 05.03.2026 (Google Drive, «Full Extract English - MECHORBIT OÜ»).
# Особистий код директора на сайт не виносимо. Номер ПДВ (KMKR) не вказуємо, поки його не підтвердили.
import os
import re
# той самий стиль, що в політиці конфіденційності (build_privacy.py), без запуску її збирання
CSS = re.search(r'CSS = """(.*?)"""', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_privacy.py'), encoding='utf-8').read(), re.S).group(1)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGE = '''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Impressum · Legal notice — mech.vin</title>
<link rel="canonical" href="https://mech.vin/impressum">
<link rel="icon" href="/favicon.ico?v=4" sizes="any">
<link rel="stylesheet" href="/fonts/manrope.css">
<style>
''' + CSS + '''
.card{background:#fff;border-radius:14px;padding:18px 20px;margin:0 0 12px}
.card p{margin:0 0 6px}
</style>
</head>
<body>
<div class="wrap">
<div class="top"><a class="logo" href="/"><svg viewBox="0 0 1024 1024" aria-hidden="true"><path d="M512 24 C792.2 24 884.05887 24 942.02944 81.97056 C1000 139.94113 1000 231.8 1000 512 C1000 792.2 1000 884.05887 942.02944 942.02944 C884.05887 1000 792.2 1000 512 1000 C231.8 1000 139.94113 1000 81.97056 942.02944 C24 884.05887 24 792.2 24 512 C24 231.8 24 139.94113 81.97056 81.97056 C139.94113 24 231.8 24 512 24 Z" fill="#FFD11D" stroke="#141414" stroke-width="48"/><path fill="#141414" d="M693.22523 224.70875 L560.41659 357.51739 A20.35714 20.35714 0 0 0 560.41659 386.30674 L637.69326 463.58341 A20.35714 20.35714 0 0 0 666.48261 463.58341 L799.29125 330.77477 A186.42857 186.42857 0 0 1 556.82993 571.72086 L336.00727 792.54352 A73.92857 73.92857 0 0 1 231.45648 792.54352 A73.92857 73.92857 0 0 1 231.45648 687.99273 L452.27914 467.17007 A186.42857 186.42857 0 0 1 693.22523 224.70875 Z"/></svg><svg class="wm" viewBox="0 0 9136 1520" aria-hidden="true"><path transform="translate(-140 1480)" fill="#141414" d="M140 0V-1440H384L860 -484L1336 -1440H1580V0H1326V-860L908 0H812L394 -860V0ZM1820 0V-1440H2760V-1186H2092V-878H2640V-624H2092V-254H2760V0ZM3578 30Q3362 30 3206 -64Q3049 -158 2964 -327Q2880 -496 2880 -720Q2880 -944 2964 -1113Q3049 -1282 3206 -1376Q3362 -1470 3578 -1470Q3826 -1470 3994 -1347Q4163 -1224 4232 -1014L3958 -938Q3918 -1069 3823 -1142Q3728 -1214 3578 -1214Q3441 -1214 3350 -1153Q3258 -1092 3212 -981Q3166 -870 3166 -720Q3166 -570 3212 -459Q3258 -348 3350 -287Q3441 -226 3578 -226Q3728 -226 3823 -299Q3918 -372 3958 -502L4232 -426Q4163 -216 3994 -93Q3826 30 3578 30ZM4412 0V-1440H4684V-848H5328V-1440H5600V0H5328V-594H4684V0Z"/><path transform="translate(5860 1480)" fill="#F5B800" d="M450 0 10 -1440H290L650 -256L1016 -1440H1296L856 0ZM1496 0V-1440H1768V0ZM2098 0V-1440H2374L3000 -480V-1440H3276V0H3000L2374 -960V0Z"/></svg></a><span><a href="/de/">← Startseite</a><span class="langs"><a href="#en">EN</a></span></span></div>

<h1>Impressum</h1>
<p>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)</p>
<div class="card">
<p><b>MECHORBIT OÜ</b></p>
<p>Tuukri tn 19-202<br>10120 Tallinn<br>Estland</p>
</div>
<div class="card">
<p>Vertreten durch das Vorstandsmitglied (juhatuse liige): Oleksandr Bludov</p>
<p>Registergericht: Landgericht Tartu, Registerabteilung (Tartu Maakohus) — estnisches Handelsregister (Äriregister)</p>
<p>Registernummer (registrikood): 17451190</p>
</div>
<div class="card">
<p>E-Mail: <a href="mailto:info@mechorbit.com">info@mechorbit.com</a></p>
<p>Telefon: <a href="tel:+380685504202">+380 68 550 42 02</a></p>
</div>
<p>Verbraucherstreitbeilegung: Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>

<h2 id="en">Legal notice</h2>
<div class="card">
<p><b>MECHORBIT OÜ</b>, private limited company registered in Estonia</p>
<p>Tuukri tn 19-202, 10120 Tallinn, Estonia</p>
<p>Registry code: 17451190 (Estonian Commercial Register, Tartu County Court Registration Department)</p>
<p>Management board member: Oleksandr Bludov</p>
<p>E-mail: <a href="mailto:info@mechorbit.com">info@mechorbit.com</a> · Phone: <a href="tel:+380685504202">+380 68 550 42 02</a></p>
</div>
<p>mech.vin is part of MECH Orbit, operated by MECHORBIT OÜ.</p>
</div>
</body>
</html>
'''

open(f'{ROOT}/impressum.html', 'w', encoding='utf-8').write(PAGE)
print('ok')
