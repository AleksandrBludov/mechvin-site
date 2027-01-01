# Перевірка зібраного сайту: новий застосунок у Google Play, QR → /app/ (22.12.2026)
# Запуск після build.py: python3 -B _src/site/check_links.py
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
GP = 'https://play.google.com/store/apps/details?id=vin.mech.app'
LANGS = {'uk': 'index.html', **{l: f'{l}/index.html' for l in ('ru', 'en', 'pl', 'de', 'cs', 'fr', 'es')}}
fails = []


def check(ok, what):
    if not ok:
        print('FAIL ' + what)
        fails.append(what)


for l, p in LANGS.items():
    h = (ROOT / p).read_text(encoding='utf-8')
    check('com.expansecode' not in h, f'{p}: без старого застосунку')
    check('apps.apple.com' not in h, f'{p}: App Store ще не опубліковано')
    check(re.search(r'class="btn gp" href="' + re.escape(GP) + r'&amp;referrer=', h), f'{p}: кнопка Google Play на першому екрані')
    ctas = re.findall(r'<a [^>]*data-cta="(?:header|hero|price|start|final)"[^>]*>', h)
    check(len(ctas) >= 5 and all('app.mech.vin' in c for c in ctas), f'{p}: без JS кнопки ведуть у вебверсію')
    gp = [c for c in ctas if 'data-gp="' + GP in c]
    check(len(gp) >= len(ctas) - 1, f'{p}: кнопки «Почати» на Android ідуть у Google Play')
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
    app = next(x for x in ld['@graph'] if x.get('@type') == 'MobileApplication')
    check(app['installUrl'] == GP, f'{p}: schema.org — новий застосунок')
    faq = next(x for x in ld['@graph'] if x.get('@type') == 'FAQPage')
    check(faq['mainEntity'] and re.search(r'<details name="faq">(?:(?!</details>).)*' + re.escape(GP), h, re.S), f'{p}: «На якому телефоні працює?» — посилання на новий застосунок')
    check('mech.vin.app' not in h, f'{p}: застосунок зветься просто mech.vin (26.12.2026)')
# 01.01.2027: на Android посилання «Працюю сам» веде в Google Play, і правило для зелених кнопок робило текст білим на білому
css = (ROOT / 'pricing.css').read_text(encoding='utf-8')
rule = re.search(r'#price \.plan-link \{([^}]*)\}', css)
check(rule and re.search(r'(?<![-\w])color:\s*var\(--ink\)', rule.group(1)), 'pricing.css: кнопки тарифів мають власний темний текст')
app = (ROOT / 'app/index.html').read_text(encoding='utf-8')
check(GP in app and 'app.mech.vin' in app and 'noindex' in app, 'app/: Google Play і вебверсія')
check('com.expansecode' not in (ROOT / 'llms.txt').read_text(encoding='utf-8'), 'llms.txt: новий застосунок')
if fails:
    sys.exit(f'{len(fails)} FAIL')
print('ok: посилання на застосунок mech.vin')
