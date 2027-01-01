# Збирає сторінки політики з _src/privacy-*.txt (рядки «ТЕГ|текст»): python3 _src/build_privacy.py
import html, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CSS = """:root{color-scheme:light}
body{margin:0;background:#F2F1EC;color:#141414;font:16px/1.6 Manrope,system-ui,sans-serif}
.wrap{max-width:780px;margin:0 auto;padding:28px max(5vw,16px) 64px}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:28px}
.logo{font-weight:800;text-decoration:none;color:#141414;font-size:18px}
.logo{display:flex;align-items:center;gap:7px}.logo svg{width:26px;height:26px}.logo svg.wm{width:auto;height:13.7px;aspect-ratio:9136/1520;overflow:visible}
.langs a{margin-left:10px}
a{color:#141414}
h1{font-size:clamp(28px,4vw,40px);line-height:1.1;letter-spacing:-.02em;margin:0 0 18px}
h2{font-size:21px;margin:30px 0 10px}
h3{font-size:17px;margin:20px 0 8px}
p,ul{margin:0 0 12px}
ul{padding-left:22px}
li{margin:4px 0}"""
LANGS = [('ua', 'uk', '← На головну'), ('ru', 'ru', '← На главную'), ('en', 'en', '← Home'), ('de', 'de', '← Startseite')]
DESC = {
    'ua': 'Які дані збирає застосунок mech.vin, навіщо вони потрібні, кому передаються, скільки зберігаються і як їх видалити.',
    'ru': 'Какие данные собирает приложение mech.vin, зачем они нужны, кому передаются, сколько хранятся и как их удалить.',
    'en': 'What data the mech.vin app collects, why it is needed, who receives it, how long it is kept and how to delete it.',
    'de': 'Welche Daten die App mech.vin erhebt, wozu sie dienen, wer sie erhält, wie lange sie gespeichert und wie sie gelöscht werden.',
}
def build(lang, code, back):
    home = '/' if lang == 'ua' else f'/{lang}/'
    rows = [l.split('|', 1) for l in open(f'{HERE}/privacy-{lang}.txt', encoding='utf-8').read().strip().split('\n')]
    out, inlist, title = [], False, ''
    for tag, txt in rows:
        t = html.escape(txt)
        tag, _, anchor = tag.partition('#')         # H5#delete-messages|… — на цей пункт дають посилання
        if tag == 'LI':
            if not inlist: out.append('<ul>'); inlist = True
            out.append(f'<li>{t}</li>'); continue
        if inlist: out.append('</ul>'); inlist = False
        if tag == 'H1': title = txt; out.append(f'<h1>{t}</h1>')
        elif tag == 'H4': out.append(f'<h2>{t}</h2>')
        elif tag == 'H5': out.append(f'<h3 id="{anchor}">{t}</h3>' if anchor else f'<h3>{t}</h3>')
        else: out.append(f'<p>{t}</p>')
    if inlist: out.append('</ul>')
    langs = ' '.join(f'<a href="/{l}/privacy-policy">{l.upper()}</a>' for l, _, _ in LANGS if l != lang)
    return f'''<!DOCTYPE html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(DESC[lang])}">
<link rel="canonical" href="https://mech.vin/{lang}/privacy-policy">
<link rel="alternate" hreflang="uk" href="https://mech.vin/ua/privacy-policy">
<link rel="alternate" hreflang="ru" href="https://mech.vin/ru/privacy-policy">
<link rel="alternate" hreflang="en" href="https://mech.vin/en/privacy-policy">
<link rel="alternate" hreflang="de" href="https://mech.vin/de/privacy-policy">
<link rel="alternate" hreflang="x-default" href="https://mech.vin/ua/privacy-policy">
<link rel="icon" href="/favicon.ico?v=5" sizes="any">
<link rel="stylesheet" href="/fonts/manrope.css">
<style>
{CSS}
</style>
</head>
<body>
<div class="wrap">
<div class="top"><a class="logo" href="{home}"><svg viewBox="0 0 1024 1024" aria-hidden="true"><path d="M229.07 0H794.93A229.07 229.07 0 0 1 1024 229.07V794.93A229.07 229.07 0 0 1 794.93 1024H229.07A229.07 229.07 0 0 1 0 794.93V229.07A229.07 229.07 0 0 1 229.07 0Z" fill="#FFD11D"/><path fill="#141414" d="M663.12 211.2L546.75 327.57A24 24 0 0 0 546.75 361.51L600.49 415.25A24 24 0 0 0 634.43 415.25L750.8 298.88A174 174 0 0 1 520.88 528.8L311.84 737.84A62 62 0 0 1 224.16 737.84A62 62 0 0 1 224.16 650.16L433.2 441.12A174 174 0 0 1 663.12 211.2ZM90 304L90 238A148 148 0 0 1 238 90L304 90A38 38 0 0 1 304 166L238 166A72 72 0 0 0 166 238L166 304A38 38 0 0 1 90 304ZM720 90L786 90A148 148 0 0 1 934 238L934 304A38 38 0 0 1 858 304L858 238A72 72 0 0 0 786 166L720 166A38 38 0 0 1 720 90ZM304 934L238 934A148 148 0 0 1 90 786L90 720A38 38 0 0 1 166 720L166 786A72 72 0 0 0 238 858L304 858A38 38 0 0 1 304 934ZM579 720A37 37 0 0 1 653 720V804A37 37 0 0 1 579 804ZM687 647A37 37 0 0 1 761 647V877A37 37 0 0 1 687 877ZM795 702A37 37 0 0 1 869 702V822A37 37 0 0 1 795 822Z"/></svg><svg class="wm" viewBox="0 0 9136 1520" aria-hidden="true"><path transform="translate(-140 1480)" fill="#141414" d="M140 0V-1440H384L860 -484L1336 -1440H1580V0H1326V-860L908 0H812L394 -860V0ZM1820 0V-1440H2760V-1186H2092V-878H2640V-624H2092V-254H2760V0ZM3578 30Q3362 30 3206 -64Q3049 -158 2964 -327Q2880 -496 2880 -720Q2880 -944 2964 -1113Q3049 -1282 3206 -1376Q3362 -1470 3578 -1470Q3826 -1470 3994 -1347Q4163 -1224 4232 -1014L3958 -938Q3918 -1069 3823 -1142Q3728 -1214 3578 -1214Q3441 -1214 3350 -1153Q3258 -1092 3212 -981Q3166 -870 3166 -720Q3166 -570 3212 -459Q3258 -348 3350 -287Q3441 -226 3578 -226Q3728 -226 3823 -299Q3918 -372 3958 -502L4232 -426Q4163 -216 3994 -93Q3826 30 3578 30ZM4412 0V-1440H4684V-848H5328V-1440H5600V0H5328V-594H4684V0Z"/><path transform="translate(5860 1480)" fill="#F5B800" d="M450 0 10 -1440H290L650 -256L1016 -1440H1296L856 0ZM1496 0V-1440H1768V0ZM2098 0V-1440H2374L3000 -480V-1440H3276V0H3000L2374 -960V0Z"/></svg></a><span><a href="{home}">{html.escape(back)}</a><span class="langs">{langs}</span></span></div>
{chr(10).join(out)}
</div>
</body>
</html>
'''
for lang, code, back in LANGS:
    os.makedirs(f'{ROOT}/{lang}', exist_ok=True)
    open(f'{ROOT}/{lang}/privacy-policy.html', 'w', encoding='utf-8').write(build(lang, code, back))
print('ok')
