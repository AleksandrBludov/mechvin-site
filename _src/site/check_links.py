# Перевірка зібраного сайту: кнопки й посилання ведуть у новий mech.vin у Google Play і App Store (15.12.2026)
# Запуск: python3 -B _src/site/check_links.py [папка сайту]  — після build.py
import json, re, sys, pathlib
from PIL import Image

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2])
GP = 'play.google.com/store/apps/details?id=vin.mech.app'
AS = 'https://apps.apple.com/app/id6847009207'
OLD = 'com.expansecode.mechvin'
PAGES = ['index.html'] + [f'{l}/index.html' for l in ('ru', 'en', 'pl', 'de', 'cs', 'fr', 'es')]
fails = []


def check(ok, what):
    print(('ok   ' if ok else 'FAIL ') + what)
    if not ok:
        fails.append(what)


for p in PAGES:
    h = (ROOT / p).read_text(encoding='utf-8')
    check(OLD not in h, f'{p}: без старого застосунку')
    ctas = re.findall(r'<a [^>]*data-cta="[^"]+"[^>]*>', h)
    check(len(ctas) >= 4 and all(GP in c and f'data-as="{AS}"' in c for c in ctas), f'{p}: {len(ctas)} кнопок мають Google Play і App Store')
    check('a.href = ios ? a.dataset.as : a.dataset.gp' in h, f'{p}: на телефоні кнопка веде в магазин')
    check('ios-note' not in h, f'{p}: без «версії для iPhone немає»')
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1))
    app = next(x for x in ld['@graph'] if x.get('@type') == 'MobileApplication')
    check(app['operatingSystem'] == 'Android, iOS' and any(GP in u for u in app['sameAs']) and AS in app['sameAs'], f'{p}: дані для пошуку — Android і iOS')
    faq = next(x for x in ld['@graph'] if x.get('@type') == 'FAQPage')
    check(GP in h and h.count(AS) >= 3, f'{p}: посилання на обидва магазини в тексті')
    check('Google Play' in json.dumps(faq, ensure_ascii=False) and 'App Store' in json.dumps(faq, ensure_ascii=False), f'{p}: питання «На якому телефоні» — про обидва магазини')

app = (ROOT / 'app/index.html').read_text(encoding='utf-8')
check(GP in app and AS in app and 'noindex' in app and 'app.mech.vin' in app, 'app/: QR веде в магазин телефона, компʼютер — у вебзастосунок')
check(OLD not in (ROOT / 'llms.txt').read_text(encoding='utf-8') and AS in (ROOT / 'llms.txt').read_text(encoding='utf-8'), 'llms.txt: новий застосунок')
for f in ('favicon.ico', 'favicon-32.png', 'apple-touch-icon.png', 'icon-192.png'):
    px = Image.open(ROOT / f).convert('RGB').getpixel((1, 1))
    check(px[0] > 240 and px[1] > 190 and px[2] < 70, f'{f}: нова іконка (жовте тло)')

if fails:
    sys.exit(f'{len(fails)} FAIL')
print('ok: посилання на новий mech.vin')
