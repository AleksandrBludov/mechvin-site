# Знімки застосунку mech.vin для сайту однією мовою: python3 shoot.py <lang> <out_dir>
# Обрізка — за межами елементів інтерфейсу, тому однаково працює для всіх мов.
import asyncio, sys, os
from playwright.async_api import async_playwright
from PIL import Image

LANG, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
RAW = f'/tmp/raw-{LANG}'; os.makedirs(RAW, exist_ok=True)
URL = 'http://localhost:4320/'
WS = {'uk': 'Майстерня Олега', 'ru': 'Мастерская Олега', 'en': "Oleg's Garage", 'pl': 'Warsztat Olega',
      'de': 'Olegs Werkstatt', 'cs': 'Olegova dílna', 'fr': "Atelier d'Oleg", 'es': 'Taller de Oleg'}[LANG]
HIDE = ".demo-bar,.toast,.client-demo{display:none!important}"
DSF = 3
PAD = 8

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=DSF)
        await ctx.add_init_script(f"localStorage.setItem('mechvin-lang','{LANG}')")
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))

        async def hide():
            await pg.add_style_tag(content=HIDE); await pg.wait_for_timeout(250)

        async def box(sel, nth=0):
            r = await pg.locator(sel).nth(nth).bounding_box()
            assert r, f'no element {sel}'
            r['y'] += await pg.evaluate('scrollY')
            return r

        async def full(name, h=844):
            await pg.set_viewport_size({'width': 390, 'height': h}); await hide(); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{RAW}/{name}.png')
            im = Image.open(f'{RAW}/{name}.png').convert('RGB')
            im.resize((720, round(im.height * 720 / im.width)), Image.LANCZOS).save(f'{OUT}/{name}.jpg', quality=84, optimize=True, progressive=True)

        async def crop(name, top_sel, bottom_sel, top_nth=0, bottom_nth=0, h=None, pad=PAD, pt=None, cta=False):
            if h: await pg.set_viewport_size({'width': 390, 'height': h})
            await hide()
            await pg.evaluate("(CTA) => { const st=document.createElement('style'); st.id='nonav'; st.textContent='nav{display:none!important}'+(CTA?'':'.sticky-cta{display:none!important}')+''; document.head.appendChild(st); }", cta)
            t = await box(top_sel, top_nth); bt = await box(bottom_sel, bottom_nth)
            y0 = max(0, t['y'] - (pad if pt is None else pt)); y1 = bt['y'] + bt['height'] + pad
            await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'{RAW}/{name}.png', full_page=True)
            im = Image.open(f'{RAW}/{name}.png').convert('RGB')
            sy = lambda v: round(v * DSF)
            c = im.crop((0, sy(y0), im.width, min(im.height, sy(y1))))
            c.resize((720, round(c.height * 720 / c.width)), Image.LANCZOS).save(f'{OUT}/{name}.jpg', quality=84, optimize=True, progressive=True)
            await pg.evaluate("document.getElementById('nonav')?.remove()")
            await pg.set_viewport_size({'width': 390, 'height': 844})

        async def fresh_demo():
            await pg.goto(URL); await pg.wait_for_timeout(500)
            await pg.evaluate(f"localStorage.clear(); localStorage.setItem('mechvin-lang','{LANG}')")
            await pg.reload(); await pg.wait_for_timeout(800)
            await pg.click('button.demo-btn'); await pg.wait_for_timeout(1000)
            name = WS.replace("'", "\\'")
            await pg.evaluate(f"(() => {{ const k='mechvin-v2-state'; const s=JSON.parse(localStorage.getItem(k)); s.solo.ws.name='{name}'; localStorage.setItem(k, JSON.stringify(s)); }})()")
            await pg.reload(); await pg.wait_for_timeout(1000)

        # 1. Вхід і реєстрація
        await pg.goto(URL); await pg.wait_for_timeout(900)
        await full('phone-login')
        await pg.click('p.signup-link button.link'); await pg.wait_for_timeout(500)
        await pg.fill('input[type=email]', 'oleg.master@example.com'); await pg.fill('input[type=password]', 'demo-pass-123')
        await pg.click('main button.btn.y'); await pg.wait_for_timeout(800)
        await pg.locator('form.login-form input.in').first.focus(); await pg.wait_for_timeout(200)
        await crop('crop-signup', 'form.login-form .back-link', 'form.login-form button.btn.y')
        await pg.evaluate("document.activeElement && document.activeElement.blur()"); await pg.wait_for_timeout(200)
        await full('phone-signup')

        # 2. Демо: головна, приймання авто
        await fresh_demo()
        await crop('crop-team', 'section.now', 'section.now')
        await pg.click('.add-car'); await pg.wait_for_timeout(700)
        # Приймання авто: фото завжди спереду, з номером у кадрі, не збоку (рішення Олександра 26.12.2026)
        await pg.set_input_files('label.shot input', '/home/claude/repo-v2/tools/assets/passat.jpg'); await pg.wait_for_selector('.plate-chip'); await pg.wait_for_timeout(900)
        await full('phone-photo')
        await crop('crop-intake', 'p.car-line', '.client-card')
        await pg.click('header.bar button.icon-btn'); await pg.wait_for_timeout(700)

        # 3. Огляд
        await pg.click('section.now button.btn.y'); await pg.wait_for_timeout(1000)
        await full('phone-point')
        await crop('crop-point', 'main .gal', 'main .voice')

        # 4. Кошторис
        await pg.click('.sticky-cta button.btn.y'); await pg.wait_for_timeout(1000)
        parts = [(1650, 1200), (3200, 2500)]; pi = 0
        for _ in range(6):
            need = pg.locator('.price-btn.need')
            if not await need.count(): break
            await need.first.click(); await pg.wait_for_timeout(350)
            ins = pg.locator('.sheet input'); pr, co = parts[min(pi, 1)]; pi += 1
            await ins.nth(2).fill(str(pr)); await ins.nth(3).fill(str(co))
            await pg.locator('.sheet button.btn.y').first.click(); await pg.wait_for_timeout(350)
        await crop('crop-estimate', 'main h2.h', 'main .list .est-line', 0, 2)

        # 5. Надіслати клієнту
        await pg.click('.sticky-cta button.btn.y'); await pg.wait_for_timeout(1000)
        await crop('crop-send', 'main .send-sum', 'main .toggle-row')
        await pg.click('.sticky-cta button.btn.y'); await pg.wait_for_timeout(1000)

        # 6. Сторінка клієнта
        await pg.click('.sticky-cta button.btn.y'); await pg.wait_for_timeout(1100)
        await hide()
        lst = await box('.client main .list')
        cta = await box('.client .sticky-cta')
        vh = round(lst['y'] + lst['height'] + cta['height'] + 14)
        await pg.set_viewport_size({'width': 390, 'height': vh}); await pg.wait_for_timeout(400)
        await crop('crop-client', '.client header.client-h', '.client .sticky-cta', h=vh, cta=True)
        await crop('crop-agree', '.client main .card', '.client .sticky-cta', h=vh, cta=True)
        await pg.set_viewport_size({'width': 390, 'height': 844})

        # 7. Погодив → наряд з прибутком
        await pg.click('.client .sticky-cta button.btn.y'); await pg.wait_for_timeout(1300)
        await crop('crop-profit', 'main .car-h', 'main .est-tile', pt=2)

        # 8. Вкладки: Запис, Гроші, Прайс
        await fresh_demo()
        await pg.click('nav a >> nth=1'); await pg.wait_for_timeout(900)
        await full('phone-sched')
        await crop('crop-sched', 'main .sch-day', 'main .sch', pad=4)
        await pg.click('nav a >> nth=2'); await pg.wait_for_timeout(900)
        await crop('crop-money', 'main h1.t', 'main .car-money', 0, 1)
        await crop('crop-salary', 'xpath=(//main//div[contains(concat(" ",normalize-space(@class)," ")," sal-card ")])[1]/preceding-sibling::h2[1]', 'main .sal-card')
        await pg.click('nav a >> nth=3'); await pg.wait_for_timeout(900)
        await full('phone-prices')

        # 9. Клієнти і знижки: картка клієнта зі знижкою й історією
        await pg.click('nav a >> nth=4'); await pg.wait_for_timeout(900)
        await pg.locator('main .row').nth(1).click(); await pg.wait_for_timeout(900)
        await pg.locator('main .list button.row').nth(1).click(); await pg.wait_for_timeout(900)
        await crop('crop-clients', '.sheet .sheet-h', '.sheet button.link-btn', h=1000, pt=0)

        print(LANG, 'errors:', errs[:3])
        await b.close()

asyncio.run(main())
