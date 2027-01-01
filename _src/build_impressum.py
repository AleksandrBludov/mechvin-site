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
<meta name="description" content="Impressum · Legal notice: MECHORBIT OÜ, Tallinn, Estonia — company details and contacts of the mech.vin app.">
<link rel="canonical" href="https://mech.vin/impressum">
<link rel="icon" href="/favicon.ico?v=5" sizes="any">
<link rel="stylesheet" href="/fonts/manrope.css">
<style>
''' + CSS + '''
.card{background:#fff;border-radius:14px;padding:18px 20px;margin:0 0 12px}
.card p{margin:0 0 6px}
</style>
</head>
<body>
<div class="wrap">
<div class="top"><a class="logo" href="/"><svg viewBox="0 0 1024 1024" aria-hidden="true"><path d="M229.07 0H794.93A229.07 229.07 0 0 1 1024 229.07V794.93A229.07 229.07 0 0 1 794.93 1024H229.07A229.07 229.07 0 0 1 0 794.93V229.07A229.07 229.07 0 0 1 229.07 0Z" fill="#FFD11D"/><path fill="#141414" d="M663.12 211.2L546.75 327.57A24 24 0 0 0 546.75 361.51L600.49 415.25A24 24 0 0 0 634.43 415.25L750.8 298.88A174 174 0 0 1 520.88 528.8L311.84 737.84A62 62 0 0 1 224.16 737.84A62 62 0 0 1 224.16 650.16L433.2 441.12A174 174 0 0 1 663.12 211.2ZM90 304L90 238A148 148 0 0 1 238 90L304 90A38 38 0 0 1 304 166L238 166A72 72 0 0 0 166 238L166 304A38 38 0 0 1 90 304ZM720 90L786 90A148 148 0 0 1 934 238L934 304A38 38 0 0 1 858 304L858 238A72 72 0 0 0 786 166L720 166A38 38 0 0 1 720 90ZM304 934L238 934A148 148 0 0 1 90 786L90 720A38 38 0 0 1 166 720L166 786A72 72 0 0 0 238 858L304 858A38 38 0 0 1 304 934ZM579 720A37 37 0 0 1 653 720V804A37 37 0 0 1 579 804ZM687 647A37 37 0 0 1 761 647V877A37 37 0 0 1 687 877ZM795 702A37 37 0 0 1 869 702V822A37 37 0 0 1 795 822Z"/></svg><svg class="wm" viewBox="0 0 9136 1520" aria-hidden="true"><path transform="translate(-140 1480)" fill="#141414" d="M140 0V-1440H384L860 -484L1336 -1440H1580V0H1326V-860L908 0H812L394 -860V0ZM1820 0V-1440H2760V-1186H2092V-878H2640V-624H2092V-254H2760V0ZM3578 30Q3362 30 3206 -64Q3049 -158 2964 -327Q2880 -496 2880 -720Q2880 -944 2964 -1113Q3049 -1282 3206 -1376Q3362 -1470 3578 -1470Q3826 -1470 3994 -1347Q4163 -1224 4232 -1014L3958 -938Q3918 -1069 3823 -1142Q3728 -1214 3578 -1214Q3441 -1214 3350 -1153Q3258 -1092 3212 -981Q3166 -870 3166 -720Q3166 -570 3212 -459Q3258 -348 3350 -287Q3441 -226 3578 -226Q3728 -226 3823 -299Q3918 -372 3958 -502L4232 -426Q4163 -216 3994 -93Q3826 30 3578 30ZM4412 0V-1440H4684V-848H5328V-1440H5600V0H5328V-594H4684V0Z"/><path transform="translate(5860 1480)" fill="#F5B800" d="M450 0 10 -1440H290L650 -256L1016 -1440H1296L856 0ZM1496 0V-1440H1768V0ZM2098 0V-1440H2374L3000 -480V-1440H3276V0H3000L2374 -960V0Z"/></svg></a><span><a href="/de/">← Startseite</a><span class="langs"><a href="#en">EN</a></span></span></div>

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
