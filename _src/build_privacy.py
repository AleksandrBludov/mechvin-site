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
def build(lang, code, back):
    home = '/' if lang == 'ua' else f'/{lang}/'
    rows = [l.split('|', 1) for l in open(f'{HERE}/privacy-{lang}.txt', encoding='utf-8').read().strip().split('\n')]
    out, inlist, title = [], False, ''
    for tag, txt in rows:
        t = html.escape(txt)
        if tag == 'LI':
            if not inlist: out.append('<ul>'); inlist = True
            out.append(f'<li>{t}</li>'); continue
        if inlist: out.append('</ul>'); inlist = False
        if tag == 'H1': title = txt; out.append(f'<h1>{t}</h1>')
        elif tag == 'H4': out.append(f'<h2>{t}</h2>')
        elif tag == 'H5': out.append(f'<h3>{t}</h3>')
        else: out.append(f'<p>{t}</p>')
    if inlist: out.append('</ul>')
    langs = ' '.join(f'<a href="/{l}/privacy-policy">{l.upper()}</a>' for l, _, _ in LANGS if l != lang)
    return f'''<!DOCTYPE html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="canonical" href="https://mech.vin/{lang}/privacy-policy">
<link rel="alternate" hreflang="uk" href="https://mech.vin/ua/privacy-policy">
<link rel="alternate" hreflang="ru" href="https://mech.vin/ru/privacy-policy">
<link rel="alternate" hreflang="en" href="https://mech.vin/en/privacy-policy">
<link rel="alternate" hreflang="de" href="https://mech.vin/de/privacy-policy">
<link rel="alternate" hreflang="x-default" href="https://mech.vin/ua/privacy-policy">
<link rel="icon" href="/favicon.ico?v=4" sizes="any">
<link rel="stylesheet" href="/fonts/manrope.css">
<style>
{CSS}
</style>
</head>
<body>
<div class="wrap">
<div class="top"><a class="logo" href="{home}"><svg viewBox="0 0 1024 1024" aria-hidden="true"><path d="M512 24 C792.2 24 884.05887 24 942.02944 81.97056 C1000 139.94113 1000 231.8 1000 512 C1000 792.2 1000 884.05887 942.02944 942.02944 C884.05887 1000 792.2 1000 512 1000 C231.8 1000 139.94113 1000 81.97056 942.02944 C24 884.05887 24 792.2 24 512 C24 231.8 24 139.94113 81.97056 81.97056 C139.94113 24 231.8 24 512 24 Z" fill="#FFD11D" stroke="#141414" stroke-width="48"/><path fill="#141414" d="M693.22523 224.70875 L560.41659 357.51739 A20.35714 20.35714 0 0 0 560.41659 386.30674 L637.69326 463.58341 A20.35714 20.35714 0 0 0 666.48261 463.58341 L799.29125 330.77477 A186.42857 186.42857 0 0 1 556.82993 571.72086 L336.00727 792.54352 A73.92857 73.92857 0 0 1 231.45648 792.54352 A73.92857 73.92857 0 0 1 231.45648 687.99273 L452.27914 467.17007 A186.42857 186.42857 0 0 1 693.22523 224.70875 Z"/></svg><svg class="wm" viewBox="0 0 9136 1520" aria-hidden="true"><path transform="translate(-140 1480)" fill="#141414" d="M140 0V-1440H384L860 -484L1336 -1440H1580V0H1326V-860L908 0H812L394 -860V0ZM1820 0V-1440H2760V-1186H2092V-878H2640V-624H2092V-254H2760V0ZM3578 30Q3362 30 3206 -64Q3049 -158 2964 -327Q2880 -496 2880 -720Q2880 -944 2964 -1113Q3049 -1282 3206 -1376Q3362 -1470 3578 -1470Q3826 -1470 3994 -1347Q4163 -1224 4232 -1014L3958 -938Q3918 -1069 3823 -1142Q3728 -1214 3578 -1214Q3441 -1214 3350 -1153Q3258 -1092 3212 -981Q3166 -870 3166 -720Q3166 -570 3212 -459Q3258 -348 3350 -287Q3441 -226 3578 -226Q3728 -226 3823 -299Q3918 -372 3958 -502L4232 -426Q4163 -216 3994 -93Q3826 30 3578 30ZM4412 0V-1440H4684V-848H5328V-1440H5600V0H5328V-594H4684V0Z"/><path transform="translate(5860 1480)" fill="#F5B800" d="M450 0 10 -1440H290L650 -256L1016 -1440H1296L856 0ZM1496 0V-1440H1768V0ZM2098 0V-1440H2374L3000 -480V-1440H3276V0H3000L2374 -960V0Z"/></svg></a><span><a href="{home}">{html.escape(back)}</a><span class="langs">{langs}</span></span></div>
{chr(10).join(out)}
</div>
</body>
</html>
'''
for lang, code, back in LANGS:
    os.makedirs(f'{ROOT}/{lang}', exist_ok=True)
    open(f'{ROOT}/{lang}/privacy-policy.html', 'w', encoding='utf-8').write(build(lang, code, back))
print('ok')
