"""Ролик для телефона в першому екрані mech.vin: 720×1558, 30 кадрів за секунду, без звуку й підписів, по колу.
Із запису (rec.py) беремо лише відрізки кроків, між ними — м'який перехід; головне на екрані обводить жовта рамка.

  python3 compose.py <мова>  →  video/demo-<мова>.mp4 і постер img/demo-poster.jpg (uk) чи img/<мова>/demo-poster.jpg

WORK — робоча папка rec.py. Кадр камери (авто спереду, кнопка затвора) — camera.jpg поруч.
"""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

L = sys.argv[1]
HERE = Path(__file__).resolve().parent; SITE = HERE.parents[1]
WORK = Path(os.environ.get('WORK', '/home/claude/video/work'))
W, H, FPS, XF = 720, 1558, 30, 0.35                     # XF — перехід між відрізками, с
K = W / 390                                             # точки екрана → пікселі ролика
YEL = np.array([255, 212, 59], np.float32)
m = json.loads((WORK / f'marks-{L}.json').read_text())
ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)
camera = np.asarray(Image.open(HERE / 'camera.jpg').convert('RGB')).astype(np.float32)
assert camera.shape == (H, W, 3)
# відрізки запису: (від, до)
SEGS = [(0.1, m['s1_out']), (m['s2a_in'], m['s2a_out']), (m['s2b_in'], m['s2b_out']), (m['s3_in'], m['r_out'])]


def layer(im):
    im = Image.alpha_composite(im.filter(ImageFilter.GaussianBlur(10)), im)
    a = np.asarray(im).astype(np.float32); return a[..., :3], a[..., 3:] / 255


def frame_around(rects, pad=7, radius=16, width=3.2):
    """Жовта рамка із сяйвом навколо кожного з прямокутників (точки екрана)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, y, w, h in filter(None, rects):
        d.rounded_rectangle([(x - pad) * K, (y - pad) * K, (x + w + pad) * K, (y + h + pad) * K], radius=radius * K, outline=(255, 212, 59, 255), width=round(width * K))
    return layer(im)


def button():
    """«+ Авто» — жовта кнопка: рамка темна, сяйво жовте."""
    x, y, w, h = m['rects']['plus'][0]; p = 5
    box = [(x - p) * K, (y - p) * K, (x + w + p) * K, (y + h + p) * K]
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle(box, radius=17 * K, outline=(255, 212, 59, 255), width=round(9 * K))
    glow = im.filter(ImageFilter.GaussianBlur(12)); ImageDraw.Draw(im).rounded_rectangle(box, radius=17 * K, outline=(20, 20, 20, 255), width=round(3 * K))
    a = np.asarray(Image.alpha_composite(glow, im)).astype(np.float32); return a[..., :3], a[..., 3:] / 255


HL = {k: frame_around(v) for k, v in m['rects'].items() if k != 'plus'}; HL['plus'] = button()
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
SHUTTER = np.clip(1 - np.abs(np.sqrt((xx - W // 2) ** 2 + (yy - (H - 128)) ** 2) - 58) / 10, 0, 1)[..., None]
put = lambda s, hl, v: s if v <= 0 else hl[0] * (hl[1] * v) + s * (1 - hl[1] * v)

dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', str(WORK / f'screen-{L}.mp4'), '-vf', f'scale={W}:{H}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
at, cur = -1, None
def record(t):                                          # кадри запису читаємо лише вперед
    global at, cur
    while at < round(t * FPS):
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        cur = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32); at += 1
    return cur


hold = {}
def screen(seg, t):
    s = record(t)
    if seg == 0:
        if t < m['plus']: return put(s, HL['plus'], ease((t - (m['plus'] - 1.1)) / .35))
        if t < m['pick'] + 0.16: hold['sheet'] = s
        if m['pick'] + 0.16 <= t < m['shot'] + 0.05:    # «Сфотографувати» відкриває камеру
            v = ease((t - m['pick'] - 0.16) / 0.22); s = hold['sheet'] * (1 - v) + camera * v
            u = (t - (m['shot'] - 0.35)) / 0.35
            if u > 0: al = np.clip(1 - np.abs(np.sqrt((xx - W // 2) ** 2 + (yy - (H - 128)) ** 2) - (52 + 14 * min(u, 1))) / 9, 0, 1)[..., None] * (1 - min(u, 1) * .6); s = s * (1 - al) + YEL * al
        if m['shot'] <= t < m['shot'] + 0.3: fl = (1 - (t - m['shot']) / 0.3) * .85; s = s * (1 - fl) + 255 * fl
        return put(s, HL['s1'], ease((t - m['read'] - .3) / .35))
    if seg == 1: return put(s, HL['s2a'], ease((t - m['hl2a']) / .35))
    if seg == 2: return put(s, HL['s2b'], ease((t - m['hl2b']) / .35))
    if t < m['approve']: return put(s, HL['s3'], ease((t - m['s3_in'] - 1.2) / .35))
    return put(s, HL['r'], ease((t - m['r_in'] - .7) / .35))


out = SITE / 'video' / f'demo-{L}.mp4'; tmp = WORK / f'.demo-{L}.mp4'
enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27',
                        '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-movflags', '+faststart', '-an', str(tmp)], stdin=subprocess.PIPE)
first = last = None; count = 0; tail = []; n_xf = int(XF * FPS)
def write(f):
    global first, last, count
    if first is None: first = f.copy()
    enc.stdin.write(f.clip(0, 255).astype(np.uint8).tobytes()); last = f; count += 1
for si, (a, b) in enumerate(SEGS):
    ts = [a + i / FPS for i in range(int((b - a) * FPS))]; keep = n_xf if si < len(SEGS) - 1 else 0; rest = []
    for i, t in enumerate(ts):
        f = screen(si, t)
        if i >= len(ts) - keep: rest.append(f); continue      # кінець відрізка йде в перехід до наступного
        if i < len(tail): v = ease((i + 1) / (len(tail) + 1)); f = tail[i] * (1 - v) + f * v
        write(f)
    tail = rest
end = last
for i in range(int(0.5 * FPS)): v = ease((i + 1) / (0.5 * FPS)); write(end * (1 - v) + first * v)
enc.stdin.close(); assert enc.wait() == 0; dec.stdout.close(); dec.wait(); os.replace(tmp, out)
poster = SITE / 'img' / ('' if L == 'uk' else L) / 'demo-poster.jpg'
Image.fromarray(first.clip(0, 255).astype(np.uint8)).save(poster, quality=80, optimize=True, progressive=True)
print(L, 'секунд', round(count / FPS, 1), 'МБ', round(out.stat().st_size / 1e6, 2))
