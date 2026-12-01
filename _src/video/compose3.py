# Ролик «Крок 1, 2, 3 → результат»: 1080×1920, спокійний темп, у кожному кроці один-два екрани.
# Беремо з запису screen2-<lang>.mp4 лише відрізки кроків (marks2), між ними — м'який перехід.
# python3 compose3.py <lang>  →  out/screen-steps-<lang>.mp4 — лише екран телефона (для телефона на сайті), без підписів і фінальної картки
import asyncio, sys, os, json, subprocess, html as H
import numpy as np
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright
sys.path.insert(0, '/home/claude/build')
from strings_a import S as SA
from strings_b import S as SB
from strings_install import I as INST
S = {**SA, **SB}

L = sys.argv[1]
W, Hh, FPS = 720, 1558, 30
SX, SY, SW, SH = 0, 0, 720, 1558                 # увесь кадр — екран телефона
WORK = '/home/claude/video/work'; OUT = '/home/claude/video/out'
BGPHOTO = '/home/claude/video/src/w-1615906655593-ad0386982a0f.jpg'
XF = 0.35                                        # перехід між відрізками, с

STEP = {
 'uk': [('Крок 1', 'Сфотографуйте авто', 'Номер, марка й клієнт — самі'),
        ('Крок 2', 'Огляд — фото й голосом', 'Кошторис складається з вашого прайсу'),
        ('Крок 3', 'Посилання клієнту', 'Клієнт бачить фото й погоджує сам'),
        ('Результат', 'Клієнт погодив', 'І одразу видно ваш прибуток з авто')],
}
FREE = {'uk': 'Перший місяць — безкоштовно'}

FONT = '<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">'
LOGO = '<div class="logo"><span class="w">MECH</span><span class="v">VIN</span></div>'
BASECSS = '''html,body{margin:0;background:transparent}body{width:1080px;height:1920px;font-family:Manrope,sans-serif;overflow:hidden;position:relative}
.logo{display:flex;align-items:center;gap:10px;font-weight:800;letter-spacing:.04em}.logo .v{background:#FFD43B;color:#141414;padding:2px 12px;border-radius:10px}'''

def page_bg():
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">{FONT}<style>{BASECSS}
.ph{{position:absolute;inset:-60px;background:url("file://{BGPHOTO}") center/cover;filter:blur(16px) brightness(.38) saturate(.8)}}
.shade{{position:absolute;inset:0;background:linear-gradient(#000d,#0000 30%)}}
.top{{position:absolute;top:44px;left:0;right:0;display:flex;justify-content:center}} .top .logo{{font-size:34px;color:#fff}}
.bez{{position:absolute;left:{SX-22}px;top:{SY-34}px;width:{SW+44}px;height:{SH+90}px;border-radius:80px;background:#0d0d0d;
 box-shadow:0 60px 120px -30px #000,inset 0 0 0 3px #2a2a2a}}
.notch{{position:absolute;left:50%;top:{SY-23}px;width:120px;height:12px;margin-left:-60px;border-radius:8px;background:#222}}
</style></head><body><div class="ph"></div><div class="shade"></div><div class="top">{LOGO}</div><div class="bez"></div><div class="notch"></div></body></html>'''

def page_cap(label, title, sub):
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">{FONT}<style>{BASECSS}body{{height:330px}}
.c{{position:absolute;left:60px;right:60px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;gap:14px}}
.l{{background:#FFD43B;color:#141414;font-weight:800;font-size:38px;padding:6px 20px;border-radius:12px;letter-spacing:.02em}}
.t{{font-weight:800;font-size:88px;line-height:1.05;letter-spacing:-.02em;text-shadow:0 4px 24px #000c}}
.s{{font-weight:700;font-size:44px;line-height:1.2;color:#ffffffd0;text-shadow:0 3px 16px #000c}}
</style></head><body><div class="c" id="c"><div class="l">{H.escape(label)}</div><div class="t" id="t">{H.escape(title)}</div><div class="s">{H.escape(sub)}</div></div>
<script>document.fonts.ready.then(()=>{{const c=document.getElementById('c'),t=document.getElementById('t');let f=88;while(c.scrollHeight>325&&f>52){{f-=2;t.style.fontSize=f+'px'}}document.body.dataset.ready=1}})</script></body></html>'''

def page_end():
    T = S[L]; IN = INST[L]
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">{FONT}<style>{BASECSS}body{{background:#F2F1EC;color:#141414}}
.box{{position:absolute;left:90px;right:90px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:56px}}
.box .logo{{font-size:52px}} h1{{margin:0;font-size:104px;line-height:1.02;letter-spacing:-.03em;font-weight:800}}
h1 u{{text-decoration:none;box-shadow:inset 0 -22px #FFD43B}} .free{{font-size:46px;font-weight:700;color:#5B5850}}
.btn{{align-self:flex-start;background:#15803D;color:#fff;font-weight:800;font-size:48px;padding:34px 52px;border-radius:26px}}
.small{{font-size:34px;font-weight:700;color:#5B5850}}
</style></head><body><div class="box">{LOGO}<h1>{H.escape(T['h1a'])} <u>{H.escape(T['h1u'])}</u></h1>
<div class="free">{H.escape(FREE[L])}</div><div class="btn">{H.escape(IN['cta'])} →</div><div class="small">Android · Google Play · mech.vin</div></div></body></html>'''

async def render_layers():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': W, 'height': Hh})
        async def shot(html, path, h=Hh, transparent=False, wait_ready=False):
            f = f'{WORK}/_layer.html'; open(f, 'w', encoding='utf-8').write(html)
            await pg.set_viewport_size({'width': W, 'height': h})
            await pg.goto('file://' + f); await pg.evaluate('document.fonts.ready')
            if wait_ready: await pg.wait_for_selector('body[data-ready]')
            await pg.wait_for_timeout(200)
            await pg.screenshot(path=path, omit_background=transparent)
        await shot(page_bg(), f'{WORK}/bg2.png')
        for k, c in enumerate(STEP[L]): await shot(page_cap(*c), f'{WORK}/cap2-{L}-{k}.png', h=330, transparent=True, wait_ready=True)
        await shot(page_end(), f'{WORK}/end-{L}.png')
        await b.close()

def rounded_mask(w, h, r):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    cx = np.clip(x, r, w - 1 - r); cy = np.clip(y, r, h - 1 - r)
    d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2)
    return np.clip(r + .5 - d, 0, 1)[..., None]

ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)

def zoomed(img, z, fx, fy):
    """Наближення всередині екрана: z>1 — крупніше, (fx, fy) — точка фокусу в частках екрана."""
    if z <= 1.001: return img
    cw, ch = SW / z, SH / z
    x0 = min(max(fx * SW - cw / 2, 0), SW - cw); y0 = min(max(fy * SH - ch / 2, 0), SH - ch)
    im = Image.fromarray(img.astype(np.uint8)).resize((SW, SH), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    return np.asarray(im).astype(np.float32)

def main():
    m = json.load(open(f'{WORK}/marks2-{L}.json'))
    # відрізки запису: (від, до, крок, наближення(t_запису) → (z, fx, fy))
    rec_ok = m['shot'] + 2.7                    # номер розпізнано
    segs = [(max(0.1, m['plus'] - 2.0), m['s1_out'], 0), (m['s2a_in'], m['s2a_out'], 1), (m['s2b_in'], m['s2b_out'], 1), (m['s3_in'], m['r_out'], 2)]
    step_at = lambda seg, t: 3 if (seg == 3 and t >= m['approve'] + 0.7) else segs[seg][2]

    CY = 105
    # кадр камери: фото авто на весь екран, кнопка затвора
    vf = Image.open(f'{WORK}/passat-portrait.jpg').convert('RGB'); r = SW / SH
    cw = int(vf.height * r); x0 = (vf.width - cw) // 2
    vf = vf.crop((x0, 0, x0 + cw, vf.height)).resize((SW, SH), Image.LANCZOS).convert('RGBA')
    ov = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle((0, SH - 250, SW, SH), fill=(0, 0, 0, 120)); d.rectangle((0, 0, SW, 76), fill=(0, 0, 0, 90))
    cx, cy = SW // 2, SH - 128
    d.ellipse((cx - 66, cy - 66, cx + 66, cy + 66), outline=(255, 255, 255, 255), width=7); d.ellipse((cx - 51, cy - 51, cx + 51, cy + 51), fill=(255, 255, 255, 235))
    vf = np.asarray(Image.alpha_composite(vf, ov).convert('RGB')).astype(np.float32)
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)               # коло дотику на кнопці затвора
    px, py, pw, ph_ = [v * SW / 390 for v in m['rects']['plus'][0]]; pcx, pcy = px + pw / 2, py + ph_ / 2
    PD = np.sqrt((xx - pcx) ** 2 + (yy - pcy) ** 2)[..., None]; kk = SW / 390
    def PLUS_TAP(img, u):
        p = u / 0.5; rad = (20 + 22 * p) * kk; fade = 1 - ease((p - .55) / .45)
        dot = np.clip(rad - PD, 0, 1) * 0.38 * fade                       # темна крапка під пальцем
        ring = np.clip(1 - np.abs(PD - rad) / (3 * kk), 0, 1) * 0.95 * fade   # біле кільце
        img = img * (1 - dot) + np.array([20, 20, 20], np.float32) * dot
        return img * (1 - ring) + 255 * ring
    TAP = np.clip(1 - np.abs(np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) - 58) / 10, 0, 1)[..., None]

    from PIL import ImageFilter
    k = SW / 390; HL = {}
    for tag, rs in m['rects'].items():
        im = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for r_ in rs:
            if not r_: continue
            x, y, w_, h_ = [v * k for v in r_]; p_ = 7 * k
            d.rounded_rectangle((x - p_, y - p_, x + w_ + p_, y + h_ + p_), radius=16 * k, outline=(255, 212, 59, 255), width=int(3.2 * k))
        glow = im.filter(ImageFilter.GaussianBlur(10)); im = Image.alpha_composite(glow, im)
        a_ = np.asarray(im).astype(np.float32); HL[tag] = (a_[..., :3], a_[..., 3:] / 255)
    x, y, w_, h_ = [v * k for v in m['rects']['plus'][0]]; p_ = 6 * k
    im = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - p_, y - p_, x + w_ + p_, y + h_ + p_), radius=(h_ / 2 + p_), outline=(255, 212, 59, 255), width=int(9 * k))
    glow = im.filter(ImageFilter.GaussianBlur(12))
    d2 = ImageDraw.Draw(im); d2.rounded_rectangle((x - p_, y - p_, x + w_ + p_, y + h_ + p_), radius=(h_ / 2 + p_), outline=(20, 20, 20, 255), width=int(3.5 * k))
    im = Image.alpha_composite(glow, im); a_ = np.asarray(im).astype(np.float32); HL['plus'] = (a_[..., :3], a_[..., 3:] / 255)
    dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', f'{WORK}/screen2-{L}.mp4', '-vf', f'scale={SW}:{SH}:flags=lanczos',
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    fsz = SW * SH * 3; ri = [-1]; cur = [None]
    def frame_at(t):                              # кадри запису читаємо лише вперед
        k = int(round(t * FPS))
        while ri[0] < k:
            raw = dec.stdout.read(fsz)
            if len(raw) < fsz: break
            cur[0] = np.frombuffer(raw, np.uint8).reshape(SH, SW, 3).astype(np.float32); ri[0] += 1
        return cur[0]

    FZ = {}
    def screen(seg, t):
        s = frame_at(t)
        # «+» відкриває камеру одразу: тримаємо кадр «Мої авто» з дотиком, далі — кадр камери (екран застосунку між ними не показуємо)
        if seg == 0 and t < m['plus'] - 0.02:
            FZ['home'] = s
            if t >= m['plus'] - 1.3:                               # перед натиском — рамка навколо «+ Авто»
                v = ease((t - (m['plus'] - 1.3)) / .35); rgb, al = HL['plus']; s = rgb * (al * v) + s * (1 - al * v)
        if seg == 0 and m['plus'] - 0.02 <= t < m['shot'] + 0.05:
            u = t - m['plus']; s = FZ['home'].copy()
            rgb, al = HL['plus']; s = rgb * al + s * (1 - al)
            if u < 0.5:                                            # дотик до «+ Авто»: жовта крапка й біле кільце
                s = PLUS_TAP(s, u)
            v = ease((u - 0.42) / 0.22); s = s * (1 - v) + vf * v
        if seg == 0 and m['shot'] - 0.35 <= t < m['shot']:           # палець на кнопці затвора
            u = (t - (m['shot'] - 0.35)) / 0.35; rr = 36 + 24 * u
            al = TAP * (1 - u) * 0.9; s = s * (1 - al) + np.array([255, 212, 59], np.float32) * al
        if seg == 0 and m['shot'] <= t < m['shot'] + 0.3:
            fl = 1 - (t - m['shot']) / 0.3; s = s * (1 - fl * .85) + 255 * fl * .85
        hl = None                                 # жовта рамка навколо головного на екрані
        if seg == 0 and t >= rec_ok + .6: hl, a0 = HL['s1'], rec_ok + .6
        elif seg == 1 and t >= m.get('hl2a', m['s2a_in'] + .8): hl, a0 = HL['s2a'], m.get('hl2a', m['s2a_in'] + .8)
        elif seg == 2 and t >= m.get('hl2b', m['s2b_in'] + .7): hl, a0 = HL['s2b'], m.get('hl2b', m['s2b_in'] + .7)
        elif seg == 3 and m['s3_in'] + 1.2 <= t < m['approve']: hl, a0 = HL['s3'], m['s3_in'] + 1.2
        elif seg == 3 and t >= m['r_in'] + .5: hl, a0 = HL['r'], m['r_in'] + .5
        if hl is not None:
            v = ease((t - a0) / .35); rgb, al = hl; s = rgb * (al * v) + s * (1 - al * v)
        return s

    def compose(scr, *_a, **_k):
        return scr

    tmp = f'{OUT}/.screen-steps-{L}.tmp.mp4'
    enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{Hh}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '26', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                            '-movflags', '+faststart', '-an', tmp], stdin=subprocess.PIPE)
    FIRST = []
    def out(f):
        if not FIRST: FIRST.append(f.copy())
        enc.stdin.write(f.clip(0, 255).astype(np.uint8).tobytes())
    n_xf = int(XF * FPS); pending = []; last_cap = 0; chg = None; nfr = 0; last_frame = None
    for si, (a, b, _) in enumerate(segs):
        ts = [a + i / FPS for i in range(int((b - a) * FPS))]
        hold = n_xf if si < len(segs) - 1 else 0     # кінець відрізка йде в перехід до наступного
        new_pending = []
        for i, t in enumerate(ts):
            scr = screen(si, t); k = step_at(si, t)
            if i >= len(ts) - hold:
                new_pending.append((scr, k)); continue
            if i < len(pending):                      # м'який перехід між відрізками
                v = ease((i + 1) / (len(pending) + 1)); pscr, pk = pending[i]
                f = compose(pscr * (1 - v) + scr * v, k, pk, v); last_cap = k
            else:
                if k != last_cap: chg = (last_cap, k, t); last_cap = k
                if chg and chg[1] == k and t - chg[2] < 0.3: f = compose(scr, k, chg[0], ease((t - chg[2]) / 0.3))
                else: f = compose(scr, k)
            out(f); nfr += 1; last_frame = f
        pending = new_pending
    for i in range(int(0.5 * FPS)):
        e = ease((i + 1) / (0.5 * FPS)); out(last_frame * (1 - e) + FIRST[0] * e); nfr += 1
    enc.stdin.close(); enc.wait(); dec.stdout.close(); dec.wait()
    if enc.returncode == 0: os.replace(tmp, f'{OUT}/screen-steps-{L}.mp4')
    print(L, 'frames', nfr, 'sec', round(nfr / FPS, 1), 'enc', enc.returncode)

main()
