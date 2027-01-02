"""Знімки застосунку mech.vin для сайту, 8 мов. Знімаємо збірку для телефона (така сама йде в Google Play і App Store), дані — демо.

  у mechvin-web-v2: npm run build:native && npx vite preview --outDir dist-native --port 5182 &
  python3 shoot.py [uk ru …]        → img/ (uk) і img/<мова>/

MECHVIN_REPO — де лежить mechvin-web-v2 (дати демо, назва майстерні й приймання авто — з його tools/store-shots.py, як на картинках магазинів).
FONT_CSS — файл зі шрифтом Manrope, якщо комп'ютер не дістає fonts.googleapis.com.
Обрізка — за межами елементів інтерфейсу, тому однаково працює для всіх мов. «Прийняти авто» — завжди машина спереди, з номером.
Потрібні playwright (chromium), opencv-python, Pillow.
"""
import importlib.util, io, os, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parents[2]
REPO = Path(os.environ.get('MECHVIN_REPO', SITE.parent / 'mechvin-web-v2'))
spec = importlib.util.spec_from_file_location('shots', REPO / 'tools/store-shots.py')
shots = importlib.util.module_from_spec(spec); spec.loader.exec_module(shots)
FONT = Path(os.environ['FONT_CSS']).read_text() if os.environ.get('FONT_CSS') else ''
URL, go = shots.URL, shots.go
DSF, W, H = 3, 390, 844
# Ціни запчастин у валюті демо (₴, Kč, zł, €): колодки й диск — клієнту й закупка за штуку
PARTS = {'uk': ((1650, 1200), (3200, 2500)), 'ru': ((1650, 1200), (3200, 2500)), 'cs': ((1240, 900), (2400, 1875)), 'pl': ((215, 155), (415, 325))}
EURO = ((50, 36), (96, 75))
# Застосунок на Android: є вхід через Google
ANDROID = "window.androidBridge={postMessage(){}};window.Capacitor={PluginHeaders:[{name:'GoogleSignIn',methods:[{name:'signIn',rtype:'promise'}]}]};"


def save(png, out, name, box=None):
    im = Image.open(io.BytesIO(png)).convert('RGB')
    if box: im = im.crop(tuple(round(v * DSF) for v in box))
    im.resize((720, round(im.height * 720 / im.width)), Image.LANCZOS).save(out / f'{name}.jpg', quality=84, optimize=True, progressive=True)


def shoot(b, lang):
    out = SITE / 'img' / ('' if lang == 'uk' else lang); out.mkdir(parents=True, exist_ok=True)
    errs = []

    def page(init=''):
        c = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=DSF, locale=shots.LANGS[lang][2], timezone_id='Europe/Kyiv', has_touch=True, is_mobile=True, permissions=['microphone'])
        if init: c.add_init_script(init)
        pg = c.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.install(time=shots.WHEN)
        host = URL.split('//')[1]
        pg.route('**/*', lambda r: r.continue_() if host in r.request.url else r.abort())
        pg.goto(URL + '/'); pg.wait_for_selector('.demo-link, .demo-btn', timeout=20000)
        pg.add_style_tag(content=shots.CSS + FONT)
        if pg.locator('.sheet .btn.o').count(): pg.locator('.sheet .btn.o').first.click()      # згода на статистику
        pg.wait_for_timeout(600); pg.evaluate('document.fonts.ready')
        return pg

    def phone(pg, name):
        pg.evaluate('scrollTo(0, 0)'); pg.wait_for_timeout(350); save(pg.screenshot(), out, name)

    def crop(pg, name, top, bottom, pad=8, pt=None, h=2400, keep=()):
        """Від верху top до низу bottom. Вікно високе: усе видно без прокрутки, смуга внизу нічого не закриває."""
        pg.set_viewport_size({'width': W, 'height': h})
        hide = [q for q in ('nav.nav', '.sticky-cta') if q not in keep]
        pg.evaluate("(q) => { const s = document.createElement('style'); s.id = 'hide'; s.textContent = q.map((x) => x + '{display:none!important}').join(''); document.head.append(s); scrollTo(0, 0); }", hide)
        pg.wait_for_timeout(450)
        find = lambda q: (q if not isinstance(q, str) else pg.locator(q).first)
        t, z = find(top).bounding_box(), find(bottom).bounding_box()
        save(pg.screenshot(), out, name, (0, max(0, t['y'] - (pad if pt is None else pt)), W, min(h, z['y'] + z['height'] + pad)))
        pg.evaluate("document.getElementById('hide').remove()"); pg.set_viewport_size({'width': W, 'height': H}); pg.wait_for_timeout(200)

    # 1. Вхід і реєстрація
    pg = page(ANDROID)
    phone(pg, 'phone-login')
    pg.locator('.mail-btn').click(); pg.wait_for_timeout(400)
    pg.locator('p.signup-link button.link').click(); pg.wait_for_timeout(400)
    pg.fill('input[type=email]', 'oleg.master@example.com'); pg.fill('input[type=password]', 'demo-pass-123')
    pg.locator('main form button[type=submit]').click(); pg.wait_for_timeout(900)
    pg.evaluate('document.activeElement && document.activeElement.blur()')
    phone(pg, 'phone-signup'); pg.context.close()

    # 2. Один Passat від фото до прибутку: приймання → огляд фото й голосом → кошторис → сторінка клієнта
    pg = page()
    pg.locator('.demo-link, .demo-btn').first.click(); pg.wait_for_selector('nav.nav', timeout=15000)
    shots.workshop(pg, lang)
    shots.accept(pg); phone(pg, 'phone-photo')
    crop(pg, 'crop-intake', 'p.car-line', '.client-card')
    pg.locator('.pill').nth(1).click(); pg.locator('.sticky-cta button.btn.o').click(); pg.wait_for_timeout(900)
    pg.locator('.pt-name').first.click(); pg.wait_for_timeout(500)
    pg.locator('.chip.state').first.click(); pg.wait_for_timeout(300); pg.locator('.opt.a').first.click(); pg.wait_for_timeout(300)
    pg.locator('.two label.btn.o input').set_input_files(str(REPO / 'src/assets/brake-demo.jpg')); pg.clock.run_for(1500); pg.wait_for_timeout(500)
    pg.locator('header.bar button.icon-btn').first.click(); pg.wait_for_timeout(500)
    pg.locator('.warn').nth(1).click(); pg.wait_for_timeout(300)                                       # передні диски — «Рекомендовано»
    pg.locator('.sticky-cta button.btn.y').first.click(); pg.wait_for_timeout(900)
    for price, cost in PARTS.get(lang, EURO):
        pg.locator('.price-btn.need').first.click(); pg.wait_for_timeout(350)
        f = pg.locator('.sheet input'); f.nth(2).fill(str(price)); f.nth(3).fill(str(cost))
        pg.locator('.sheet button.btn.y').first.click(); pg.wait_for_timeout(350)
    crop(pg, 'crop-estimate', 'main h2.h', pg.locator('main .list .est-line').nth(2))
    pg.locator('.sticky-cta button.btn.y').first.click(); pg.wait_for_timeout(700)
    crop(pg, 'crop-send', 'main .send-sum', 'main .toggle-row')
    pg.locator('.sticky-cta button.btn.y').first.click(); pg.wait_for_timeout(700)
    pg.locator('.sticky-cta button.btn.y').first.click(); pg.wait_for_timeout(900)
    pg.wait_for_selector('.client main .list')
    lst, cta = pg.locator('.client main .list').bounding_box(), pg.locator('.client .sticky-cta').bounding_box()
    tall = round(lst['y'] + lst['height'] + cta['height'] + 46)
    crop(pg, 'crop-client', '.client header.client-h', '.client .sticky-cta', h=tall, keep=('.sticky-cta',), pad=0)
    crop(pg, 'crop-agree', '.client main .list', '.client .sticky-cta', h=tall, keep=('.sticky-cta',), pad=0, pt=12)

    # 3. Решта екранів демо: наряд із прибутком, огляд із голосом, запис, звіт, зарплата, прайс, чати
    go(pg, '/job/1042'); crop(pg, 'crop-profit', 'main .car-h', 'main .est-tile', pt=2)
    go(pg, '/job/1042/point/brakes-front.pads'); phone(pg, 'phone-point')
    crop(pg, 'crop-point', 'main .gal', 'main .voice')
    go(pg, '/schedule'); phone(pg, 'phone-sched')
    crop(pg, 'crop-sched', 'main .sch-day', 'main .sch', pad=4, h=1300)
    go(pg, '/reports')
    crop(pg, 'crop-money', 'main .rep-head', pg.locator('main .rep-table.cars .rt-row').nth(3), pad=0, pt=4)
    go(pg, '/money/salary'); pg.locator('.sal-fold').first.click(); pg.wait_for_timeout(500)
    crop(pg, 'crop-salary', 'main .sal-h', 'main .sal-card')
    go(pg, '/prices'); phone(pg, 'phone-prices')
    for name, path, h in (('crop-chat', '/chats/client/3', 690), ('crop-team-chat', '/chats/team/car/1042', 560)):
        pg.set_viewport_size({'width': W, 'height': h}); go(pg, path); pg.wait_for_timeout(700); save(pg.screenshot(), out, name)
    pg.context.close()
    print(lang, 'ok', errs[:3])


if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        for lang in [a for a in sys.argv[1:] if a in shots.LANGS] or list(shots.LANGS): shoot(b, lang)
        b.close()
