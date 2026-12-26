# Збирає сторінки політики з _src/privacy-*.txt (рядки «ТЕГ|текст»): python3 _src/build_privacy.py
import html, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CSS = """:root{color-scheme:light}
body{margin:0;background:#F2F1EC;color:#141414;font:16px/1.6 Manrope,system-ui,sans-serif}
.wrap{max-width:780px;margin:0 auto;padding:28px max(5vw,16px) 64px}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:28px}
.logo{font-weight:800;text-decoration:none;color:#141414;font-size:18px}
.logo{display:flex;align-items:center;gap:7px}.logo svg{width:26px;height:26px}.logo i{font-style:normal;background:#FFD21F;color:#141414;padding:1px 6px 0;border-radius:5px;margin-left:2px}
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
<link rel="icon" href="/favicon.ico?v=3" sizes="any">
<link rel="stylesheet" href="/fonts/manrope.css">
<style>
{CSS}
</style>
</head>
<body>
<div class="wrap">
<div class="top"><a class="logo" href="{home}"><svg viewBox="0 0 64 64" aria-hidden="true"><rect x="2.1" y="2.1" width="59.8" height="59.8" rx="15.5" fill="#FFD21F" stroke="#141414" stroke-width="3.4"/><path transform="translate(9.47 11.41) scale(1.7968)" fill="#141414" d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></svg><span class="wm">MECH<i>VIN</i></span></a><span><a href="{home}">{html.escape(back)}</a><span class="langs">{langs}</span></span></div>
{chr(10).join(out)}
</div>
</body>
</html>
'''
for lang, code, back in LANGS:
    os.makedirs(f'{ROOT}/{lang}', exist_ok=True)
    open(f'{ROOT}/{lang}/privacy-policy.html', 'w', encoding='utf-8').write(build(lang, code, back))
print('ok')
