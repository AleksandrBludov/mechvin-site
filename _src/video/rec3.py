# Демо-ролик mech.vin для сайту: справжній застосунок (демо-режим), записаний з екрана, без звуку.
# rec3: одне авто від фото до прибутку — Passat AX 7781 KB: прийняли → огляд колодок (фото + голос) → кошторис → клієнт погодив → прибуток.
# python3 rec3.py <lang>  →  work/screen2-<lang>.mp4 + work/marks2-<lang>.json (далі compose3.py)
import asyncio, sys, os, time, base64, shutil, subprocess
from playwright.async_api import async_playwright

LANG = sys.argv[1]
URL = 'http://localhost:4320/'
WS = {'uk': 'Майстерня Олега', 'ru': 'Мастерская Олега', 'en': "Oleg's Garage", 'pl': 'Warsztat Olega',
      'de': 'Olegs Werkstatt', 'cs': 'Olegova dílna', 'fr': "Atelier d'Oleg", 'es': 'Taller de Oleg'}[LANG]
# ціна колодок для клієнта й закупка — у валюті мови демо (₴, Kč, zł, €)
PADS = {'uk': ('1650', '1200'), 'ru': ('1650', '1200'), 'cs': ('1240', '900'), 'pl': ('215', '155')}.get(LANG, ('50', '36'))   # як запчастини в демо: ₴ × 0,75 / 0,13 / 0,03
TMP = f'/tmp/rec-{LANG}'; OUT = '/home/claude/video/work'
shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP); os.makedirs(OUT, exist_ok=True)

# Демо-плашку й спливні підказки ховаємо, як і на знімках сайту. Дотик показуємо жовтим колом.
INIT = """
(() => {
  const css = `.demo-bar,.toast,.client-demo{display:none!important} .rec>p.muted{visibility:hidden}
  .__tap{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(255,212,59,.6);
  box-shadow:0 0 0 2px rgba(20,20,20,.25);pointer-events:none;z-index:2147483647;animation:__t .55s ease-out forwards}
  @keyframes __t{from{transform:scale(.45);opacity:1}to{transform:scale(1.25);opacity:0}}`;
  const add = () => { if (document.getElementById('__rec')) return; const s = document.createElement('style'); s.id='__rec'; s.textContent = css; document.head.appendChild(s); };
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', add) : add();
  addEventListener('pointerdown', e => { const d = document.createElement('div'); d.className='__tap';
    d.style.left = e.clientX+'px'; d.style.top = e.clientY+'px'; document.documentElement.appendChild(d); setTimeout(() => d.remove(), 600); }, true);
})();
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--hide-scrollbars', '--force-device-scale-factor=2'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, has_touch=False)
        await ctx.add_init_script(f"localStorage.setItem('mechvin-lang','{LANG}')")
        await ctx.add_init_script(INIT)
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        w = pg.wait_for_timeout

        # демо з назвою майстерні мовою сторінки — до початку запису
        await pg.goto(URL); await w(500)
        await pg.evaluate(f"localStorage.clear(); localStorage.setItem('mechvin-lang','{LANG}')")
        await pg.reload(); await w(800)
        await pg.click('button.demo-btn'); await w(1000)
        name = WS.replace("'", "\\'")
        await pg.evaluate(f"(() => {{ const k='mechvin-v2-state'; const s=JSON.parse(localStorage.getItem(k)); s.solo.ws.name='{name}'; localStorage.setItem(k, JSON.stringify(s)); }})()")
        await pg.reload(); await w(1500)
        await pg.mouse.move(380, 830)

        RECTS = {}
        async def rects(tag, sels):                     # де на екрані головне для кроку — для жовтої рамки в ролику
            RECTS[tag] = await pg.evaluate("""(sels) => sels.map((q) => {
                let els = q === 'LASTKV' ? (() => { const d=[...document.querySelectorAll('.kv dt')].pop(), v=d && d.nextElementSibling; return d ? [d, v].filter(Boolean) : []; })()
                        : q === 'CLIENT' ? [document.querySelector('.client-card-b')?.parentElement].filter(Boolean) : [...document.querySelectorAll(q)].slice(0, 1);
                if (!els.length) return null;
                const rs = els.map((e) => e.getBoundingClientRect());
                const x = Math.min(...rs.map(r=>r.left)), y = Math.min(...rs.map(r=>r.top)), x2 = Math.max(...rs.map(r=>r.right)), y2 = Math.max(...rs.map(r=>r.bottom));
                return [x, y, x2 - x, y2 - y]; })""", sels)
        frames = []; cdp = await ctx.new_cdp_session(pg)
        def on_frame(prm):
            frames.append((time.monotonic(), prm['data']))
            asyncio.ensure_future(cdp.send('Page.screencastFrameAck', {'sessionId': prm['sessionId']}))
        cdp.on('Page.screencastFrame', on_frame)
        await cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 92, 'maxWidth': 780, 'maxHeight': 1688, 'everyNthFrame': 1})
        T0 = time.monotonic(); marks = {}
        mark = lambda k: marks.__setitem__(k, round(time.monotonic() - T0, 3))
        # Ролик «крок 1, 2, 3 → результат»: у ролик ідуть лише відрізки s1…r, решта (вписування цін, надсилання) вирізається
        await w(1000); mark('s1_in')                                    # «Мої авто»
        await w(900)
        await rects('plus', ['.add-car']); mark('plus')
        async with pg.expect_file_chooser() as fc:                      # «+» одразу відкриває камеру
            await pg.click('.add-car')
        mark('cam'); await w(2000)
        await (await fc.value).set_files('/home/claude/video/work/passat-front.jpg')
        mark('shot')
        await w(2700); await rects('s1', ['.plate-chip', 'CLIENT']); await w(3200); mark('s1_out')   # номер розпізнано, запис і клієнт зі знижкою

        # поза кадром: механік Олег і «Прийняти й почати огляд» → передні колодки, стан «Потрібна заміна»
        await pg.locator('.pill').nth(1).click(); await w(400)
        await pg.click('.sticky-cta button.btn.o'); await w(1300)
        await pg.locator('.pt-name').first.click(); await w(1000)
        await pg.click('.chip.state'); await w(500); await pg.click('.opt.a'); await w(800)

        mark('s2a_in'); await w(1100)                                   # огляд того ж Passat: фото дефекту й голос
        async with pg.expect_file_chooser() as fc:
            await pg.click('.two label.btn.o')
        await w(700); await (await fc.value).set_files('/home/claude/video/work/brake-defect.jpg'); await w(1700)
        await pg.click('.two button.btn.o'); await w(2900)
        await pg.click('.rec button.btn.y'); await w(1400)
        await rects('s2a', ['.chip.state', '.voice-b']); mark('hl2a'); await w(2300); mark('s2a_out')

        await pg.click('.sticky-cta button.btn.y'); await w(900)        # «Скласти кошторис»; ціну колодок вписуємо поза кадром
        need = pg.locator('.price-btn.need')
        if await need.count():
            await need.first.click(); await w(300)
            ins = pg.locator('.sheet input'); pr, co = PADS; await ins.nth(2).fill(pr); await ins.nth(3).fill(co)
            await pg.locator('.sheet button.btn.y').first.click(); await w(500)
        await pg.evaluate('scrollTo(0, 0)'); await w(500)
        mark('s2b_in'); await w(1500)                                   # кошторис: робота з прайсу, запчастина, знижка клієнта, разом
        await pg.evaluate("""(() => { const c = document.querySelector('.sum-card'); if (!c) return;
            const r = c.getBoundingClientRect(); scrollBy({ top: r.bottom - (innerHeight - 150), behavior: 'smooth' }); })()""")
        await w(1100); await rects('s2b', ['.sum-card']); mark('hl2b'); await w(2400); mark('s2b_out')

        await pg.click('.sticky-cta button.btn.y'); await w(900)        # «Надіслати клієнту»
        await pg.click('.sticky-cta button.btn.y'); await w(900)        # «Скопіювати посилання»
        await pg.click('.sticky-cta button.btn.y'); await w(1100)       # «Сторінка клієнта»
        mark('s3_in'); await w(3200); await rects('s3', ['.sticky-cta .btn.y'])                                    # сторінка клієнта
        await pg.click('.client .sticky-cta button.btn.y'); mark('approve'); await w(1200)
        mark('r_in'); await w(4200); mark('r_out'); await rects('r', ['LASTKV', '.est-tile'])                      # «Клієнт погодив», «Буде прибутку»
        await w(300)

        t_end = time.monotonic(); marks['end'] = round(t_end - T0, 3)
        import json; marks['rects'] = RECTS; json.dump(marks, open(f'{OUT}/marks2-{LANG}.json', 'w'))
        await cdp.send('Page.stopScreencast')
        print(LANG, 'frames', len(frames), 'errors', errs[:3], 'rects', {k: bool(v and all(v)) for k, v in RECTS.items()})
        await b.close()

    # кадри → рівні 30 fps за реальним часом: для кожного кадру виходу беремо останній знімок до цього моменту
    for i, (t, data) in enumerate(frames):
        open(f'{TMP}/{i:05d}.jpg', 'wb').write(base64.b64decode(data))
    t0 = T0; n = int((t_end - t0) * 30); pick = []; j = 0
    for k in range(n):
        tk = t0 + k / 30
        while j + 1 < len(frames) and frames[j + 1][0] <= tk: j += 1
        pick.append(j)
    lst = []; k = 0
    while k < n:                                   # однакові кадри підряд — одним рядком
        m = k
        while m + 1 < n and pick[m + 1] == pick[k]: m += 1
        lst.append(f"file '{TMP}/{pick[k]:05d}.jpg'\nduration {(m - k + 1) / 30:.5f}"); k = m + 1
    lst.append(f"file '{TMP}/{pick[-1]:05d}.jpg'")
    open(f'{TMP}/list.txt', 'w').write('\n'.join(lst) + '\n')
    tmp = f'{OUT}/.screen2-{LANG}.tmp.mp4'
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/list.txt',
                        '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '16', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', tmp])
    if r.returncode == 0: os.replace(tmp, f'{OUT}/screen2-{LANG}.mp4')
    print('ffmpeg', r.returncode)

asyncio.run(main())
