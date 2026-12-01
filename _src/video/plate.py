# Український номер «AX 7781 KB» на фото Passat (Unsplash, фото спереду): малюємо табличку й кладемо на місце старої
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
S = 4                                  # малюємо в 4× і зменшуємо
W, H = 358 * S, 73 * S
pl = Image.new('RGB', (W, H), (246, 246, 242)); d = ImageDraw.Draw(pl)
d.rounded_rectangle((2*S, 2*S, W - 2*S, H - 2*S), radius=7*S, outline=(20, 20, 20), width=3*S)
band = 34 * S                          # синя смуга зліва з прапором і UA
d.rounded_rectangle((5*S, 5*S, 5*S + band, H - 5*S), radius=4*S, fill=(0, 61, 165))
fx, fy, fw, fh = 5*S + 7*S, 11*S, band - 14*S, 15*S
d.rectangle((fx, fy, fx + fw, fy + fh // 2), fill=(0, 87, 183)); d.rectangle((fx, fy + fh // 2, fx + fw, fy + fh), fill=(255, 213, 0))
d.rectangle((fx, fy, fx + fw, fy + fh), outline=(255, 255, 255), width=S)
fua = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15 * S)
tw = d.textlength('UA', font=fua); d.text((5*S + (band - tw) / 2, 37*S), 'UA', font=fua, fill=(255, 255, 255))
ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf', 60 * S)
txt = 'AX 7781 KB'
tl = Image.new('L', (int(d.textlength(txt, font=ft)) + 10, 80 * S), 0); ImageDraw.Draw(tl).text((0, -8 * S), txt, font=ft, fill=255)
bb = tl.getbbox(); tl = tl.crop(bb)
th = 50 * S; tw = int(tl.width * th / tl.height * 0.86)      # трохи вужче, як шрифт номерів
tl = tl.resize((min(tw, W - band - 22*S), th), Image.LANCZOS)
x0 = 5*S + band + (W - 5*S - band - tl.width) // 2; y0 = (H - th) // 2
pl.paste((22, 22, 22), (x0, y0), tl)
pl = pl.resize((358, 73), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))

ph = Image.open('src/p-1672052541260-b2c87da79518.jpg').convert('RGB')
# колір і світло як у фото: середнє старої таблички
old = np.asarray(ph.crop((612, 1395, 950, 1452))).reshape(-1, 3)
white = old[old.sum(1) > np.percentile(old.sum(1), 70)].mean(0)
k = white / np.array([246, 246, 242]); arr = np.asarray(pl).astype(float) * k
pl = Image.fromarray(arr.clip(0, 255).astype('uint8'))
# легкий шум зерна
noise = np.random.default_rng(7).normal(0, 3.2, (73, 358, 1)); pl = Image.fromarray((np.asarray(pl).astype(float) + noise).clip(0, 255).astype('uint8'))
ph.paste(pl, (602, 1387))
# кадр для застосунку: машина передом, номер ближче до центру
ph.save('work/passat-portrait.jpg', quality=90)        # кадр «камери» в ролику
fr = ph.crop((0, 600, 1600, 1800))
# номер машини на задньому плані — розмиваємо, щоб не читався
box = (1110, 200, 1250, 270); fr.paste(fr.crop(box).filter(ImageFilter.GaussianBlur(9)), box[:2])
fr.save('work/passat-front.jpg', quality=88)
ph.crop((540, 1330, 1020, 1510)).resize((960, 360)).save('/tmp/plate-new.png')
print('ok')
