# Збирає сторінки політики з _src/privacy-*.txt (рядки «ТЕГ|текст»): python3 _src/build_privacy.py
import html, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CSS = """:root{color-scheme:light}
body{margin:0;background:#F2F1EC;color:#141414;font:16px/1.6 Manrope,system-ui,sans-serif}
.wrap{max-width:780px;margin:0 auto;padding:28px max(5vw,16px) 64px}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:28px}
.logo{font-weight:800;text-decoration:none;color:#141414;font-size:18px}
.logo i{font-style:normal;background:#FFD21F;padding:0 5px;border-radius:4px;margin-left:4px}
.langs a{margin-left:10px}
a{color:#141414}
h1{font-size:clamp(28px,4vw,40px);line-height:1.1;letter-spacing:-.02em;margin:0 0 18px}
h2{font-size:21px;margin:30px 0 10px}
h3{font-size:17px;margin:20px 0 8px}
p,ul{margin:0 0 12px}
ul{padding-left:22px}
li{margin:4px 0}"""
LANGS = [('ua', 'uk', '← На головну'), ('ru', 'ru', '← На главную'), ('en', 'en', '← Home')]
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
<link rel="alternate" hreflang="x-default" href="https://mech.vin/ua/privacy-policy">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
<div class="wrap">
<div class="top"><a class="logo" href="{home}">MECH<i>VIN</i></a><span><a href="{home}">{html.escape(back)}</a><span class="langs">{langs}</span></span></div>
{chr(10).join(out)}
</div>
</body>
</html>
'''
for lang, code, back in LANGS:
    os.makedirs(f'{ROOT}/{lang}', exist_ok=True)
    open(f'{ROOT}/{lang}/privacy-policy.html', 'w', encoding='utf-8').write(build(lang, code, back))
print('ok')
