"""Запис екрана для ролика в першому екрані mech.vin: справжній застосунок (демо), без звуку.
Одне авто від фото до прибутку — Passat AX 7781 KB: прийняли → огляд колодок (фото й голос) → кошторис → клієнт погодив → прибуток.

  у mechvin-web-v2: npm run build:native && npx vite preview --outDir dist-native --port 5182 &
  python3 rec.py <мова>  →  work/screen-<мова>.mp4 і work/marks-<мова>.json, далі compose.py

MECHVIN_REPO — де лежить mechvin-web-v2; WORK — робоча папка; FONT_CSS — Manrope, якщо немає fonts.googleapis.com.
"""
import asyncio, base64, importlib.util, json, os, shutil, subprocess, sys, time
from pathlib import Path
from playwright.async_api import async_playwright

LANG = sys.argv[1]
SITE = Path(__file__).resolve().parents[2]
REPO = Path(os.environ.get('MECHVIN_REPO', SITE.parent / 'mechvin-web-v2'))
WORK = Path(os.environ.get('WORK', '/home/claude/video/work')); TMP = Path(f'/tmp/rec-{LANG}')
spec = importlib.util.spec_from_file_location('shots', REPO / 'tools/store-shots.py')
shots = importlib.util.module_from_spec(spec); spec.loader.exec_module(shots)
FONT = Path(os.environ['FONT_CSS']).read_text() if os.environ.get('FONT_CSS') else ''
# ціна колодок для клієнта й закупка — у валюті мови демо (₴, Kč, zł, €), як запчастини в демо: ₴ × 0,75 / 0,13 / 0,03
PADS = {'uk': ('1650', '1200'), 'ru': ('1650', '1200'), 'cs': ('1240', '900'), 'pl': ('215', '155')}.get(LANG, ('50', '36'))
shutil.rmtree(TMP, ignore_errors=True); TMP.mkdir(); WORK.mkdir(parents=True, exist_ok=True)

# Дотик показуємо жовтим колом. Підказка «Говоріть…» під час запису голосу лише відволікає
TAP = """(() => { addEventListener('pointerdown', (e) => { const d = document.createElement('div'); d.className = '__tap';
  d.style.left = e.clientX + 'px'; d.style.top = e.clientY + 'px'; document.documentElement.append(d); setTimeout(() => d.remove(), 600); }, true); })()"""
CSS = shots.CSS + """.rec>p.muted{visibility:hidden}
.__tap{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(255,212,59,.6);box-shadow:0 0 0 2px rgba(20,20,20,.25);pointer-events:none;z-index:2147483647;animation:__t .55s ease-out forwards}
@keyframes __t{from{transform:scale(.45);opacity:1}to{transform:scale(1.25);opacity:0}}"""
RECTS = """(sels) => sels.map((q) => {
  const els = q === 'PROFIT' ? (() => { const d = [...document.querySelectorAll('.kv dt')].pop(); return d ? [d, d.nextElementSibling].filter(Boolean) : []; })()
    : q === 'CLIENT' ? [document.querySelector('.client-card-b')?.parentElement].filter(Boolean) : [...document.querySelectorAll(q)].slice(0, 1);
  if (!els.length) return null;
  const rs = els.map((e) => e.getBoundingClientRect()), x = Math.min(...rs.map((r) => r.left)), y = Math.min(...rs.map((r) => r.top));
  return [x, y, Math.max(...rs.map((r) => r.right)) - x, Math.max(...rs.map((r) => r.bottom)) - y]; })"""


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--hide-scrollbars', '--force-device-scale-factor=2', '--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale=shots.LANGS[LANG][2], timezone_id='Europe/Kyiv', permissions=['microphone'])
        pg = await ctx.new_page(); errs = []; w = pg.wait_for_timeout
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.clock.install(time=shots.WHEN)
        host = shots.URL.split('//')[1]
        await pg.route('**/*', lambda r: r.continue_() if host in r.request.url else r.abort())

        async def go(to): assert await pg.evaluate(shots.NAV, to), to; await w(700)
        # до запису: демо з нейтральною назвою майстерні мовою сторінки
        await pg.goto(shots.URL + '/'); await pg.wait_for_selector('.demo-link, .demo-btn')
        await pg.add_style_tag(content=CSS + FONT); await pg.evaluate(TAP)
        if await pg.locator('.sheet .btn.o').count(): await pg.locator('.sheet .btn.o').first.click()
        await pg.locator('.demo-link, .demo-btn').first.click(); await pg.wait_for_selector('nav.nav')
        await go('/workshop'); await pg.locator('main input.in').nth(0).fill(shots.LANGS[LANG][3])
        await pg.locator('main label.field', has=pg.locator('input.in')).nth(1).locator('input').fill(shots.CITY[LANG])
        await go('/'); await pg.mouse.move(380, 830); await w(800)

        rects = {}
        async def rect(tag, sels): rects[tag] = await pg.evaluate(RECTS, sels)      # де на екрані головне для кроку — для жовтої рамки
        frames = []; cdp = await ctx.new_cdp_session(pg)
        def on_frame(prm):
            frames.append((time.monotonic(), prm['data'])); asyncio.ensure_future(cdp.send('Page.screencastFrameAck', {'sessionId': prm['sessionId']}))
        cdp.on('Page.screencastFrame', on_frame)
        await cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 92, 'maxWidth': 780, 'maxHeight': 1688, 'everyNthFrame': 1})
        t0 = time.monotonic(); marks = {}
        mark = lambda k: marks.__setitem__(k, round(time.monotonic() - t0, 3))

        # Крок 1: «+ Авто» → «Сфотографувати» → номер розпізнано, запис і клієнт зі знижкою
        await w(1900); await rect('plus', ['main .btn.sm.y']); mark('plus'); await pg.locator('main .btn.sm.y').first.click()
        await w(1100)
        async with pg.expect_file_chooser() as fc:
            mark('pick'); await pg.locator('.intake-pick .btn.y').click()
        await w(2000); await (await fc.value).set_files(str(REPO / 'tools/assets/passat.jpg')); mark('shot')
        await pg.wait_for_selector('.plate-chip'); await pg.wait_for_selector('.client-card-b'); await w(900); mark('read')
        await rect('s1', ['.plate-chip', 'CLIENT']); await w(3200); mark('s1_out')

        # поза кадром: механік Олег, «Прийняти й почати огляд» → передні колодки, «Потрібна заміна»
        await pg.locator('.pill').nth(1).click(); await w(300)
        await pg.click('.sticky-cta button.btn.o'); await w(1200)
        await pg.locator('.pt-name').first.click(); await w(900)
        await pg.locator('.chip.state').first.click(); await w(400); await pg.locator('.opt.a').first.click(); await w(800)

        # Крок 2: фото дефекту й голос, потім кошторис
        mark('s2a_in'); await w(1100)
        async with pg.expect_file_chooser() as fc: await pg.click('.two label.btn.o')
        await w(600); await (await fc.value).set_files(str(REPO / 'src/assets/brake-demo.jpg')); await w(1600)
        await pg.click('.two button.btn.o'); await w(2900)
        await pg.click('.rec button.btn.y'); await w(1400)
        await rect('s2a', ['.chip.state', '.voice']); mark('hl2a'); await w(2300); mark('s2a_out')
        await pg.locator('.sticky-cta button.btn.y').first.click(); await w(900)
        need = pg.locator('.price-btn.need')                                         # ціну колодок вписуємо поза кадром
        if await need.count():
            await need.first.click(); await w(300)
            f = pg.locator('.sheet input'); await f.nth(2).fill(PADS[0]); await f.nth(3).fill(PADS[1])
            await pg.locator('.sheet button.btn.y').first.click(); await w(500)
        await pg.evaluate('scrollTo(0, 0)'); await w(500)
        mark('s2b_in'); await w(1500)
        await pg.evaluate("""() => { const r = document.querySelector('.sum-card').getBoundingClientRect(), bar = document.querySelector('.sticky-cta').getBoundingClientRect();
            scrollBy({ top: r.bottom - bar.top + 26, behavior: 'smooth' }); }""")
        await w(1100); await rect('s2b', ['.sum-card']); mark('hl2b'); await w(2400); mark('s2b_out')

        # Крок 3: сторінка клієнта → погодив → прибуток
        for _ in range(3): await pg.locator('.sticky-cta button.btn.y').first.click(); await w(1000)
        await pg.wait_for_selector('.client main .list'); await w(300)
        mark('s3_in'); await w(3200); await rect('s3', ['.client .sticky-cta .btn.y'])
        await pg.locator('.client .sticky-cta button.btn.y').first.click(); mark('approve'); await w(1200)
        mark('r_in'); await w(600); await rect('r', ['PROFIT']); await w(3600); mark('r_out'); await w(300)

        end = time.monotonic(); marks['end'] = round(end - t0, 3); marks['rects'] = rects
        (WORK / f'marks-{LANG}.json').write_text(json.dumps(marks))
        await cdp.send('Page.stopScreencast')
        print(LANG, 'кадрів', len(frames), 'помилки', errs[:3], 'рамки', {k: bool(v and all(v)) for k, v in rects.items()})
        await b.close()

    # кадри → рівні 30 за секунду за справжнім часом: для кожного беремо останній знімок до цього моменту
    for i, (_, data) in enumerate(frames): (TMP / f'{i:05d}.jpg').write_bytes(base64.b64decode(data))
    n = int((end - t0) * 30); pick = []; j = 0
    for k in range(n):
        while j + 1 < len(frames) and frames[j + 1][0] <= t0 + k / 30: j += 1
        pick.append(j)
    rows = []; k = 0
    while k < n:                                   # однакові кадри підряд — одним рядком
        m = k
        while m + 1 < n and pick[m + 1] == pick[k]: m += 1
        rows.append(f"file '{TMP}/{pick[k]:05d}.jpg'\nduration {(m - k + 1) / 30:.5f}"); k = m + 1
    rows.append(f"file '{TMP}/{pick[-1]:05d}.jpg'")
    (TMP / 'list.txt').write_text('\n'.join(rows) + '\n')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(TMP / 'list.txt'), '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast',
                    '-crf', '16', '-profile:v', 'high', '-movflags', '+faststart', '-an', str(WORK / f'screen-{LANG}.mp4')], check=True)
    shutil.rmtree(TMP)

asyncio.run(main())
