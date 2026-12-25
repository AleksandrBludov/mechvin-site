# Картинки для соцмереж: img/og.jpg (українська) і img/og-<мова>.jpg; перший кадр ролика — img[/<мова>]/demo-poster.jpg.
# Шаблон — og.html, тексти — strings_a/b.py, екран телефона — img[/<мова>]/phone-point.jpg, шрифт — свій (fonts/).
# Запуск: python3 -B _src/site/og_langs.py (потрібні playwright, Pillow, opencv). Після зміни — build.py: він ставить ?v=
import asyncio, pathlib, shutil, sys, tempfile
HERE=pathlib.Path(__file__).resolve().parent; ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
from strings_a import S as A
from strings_b import S as B
from playwright.async_api import async_playwright
from PIL import Image
S={**A,**B}
P={'uk':'Огляд фото й голосом, кошторис клієнту посиланням, запис і прибуток з кожного авто.',
 'ru':'Осмотр фото и голосом, смета клиенту ссылкой, запись и прибыль с каждого авто.',
 'en':'Inspection by photo and voice, estimates sent as a link, bookings and profit on every car.',
 'pl':'Przegląd zdjęciami i głosem, kosztorys w linku, rezerwacje i zysk z każdego auta.',
 'de':'Prüfung per Foto und Sprache, Kostenvoranschlag als Link, Termine und Gewinn pro Auto.',
 'cs':'Prohlídka fotkou a hlasem, rozpočet odkazem, objednávky a zisk z každého auta.',
 'fr':'Contrôle par photo et voix, devis envoyé par lien, réservations et bénéfice par voiture.',
 'es':'Revisión con fotos y voz, presupuesto por enlace, reservas y beneficio de cada coche.'}
img=lambda l,f: ROOT/'img'/('' if l=='uk' else l)/f
async def main():
    tmp=pathlib.Path(tempfile.mkdtemp()); shutil.copytree(ROOT/'fonts',tmp/'fonts'); shutil.copy(ROOT/'img/brake.jpg',tmp/'brake.jpg')
    (tmp/'fonts/manrope.css').write_text((ROOT/'fonts/manrope.css').read_text('utf8').replace('url(/fonts/','url('),'utf8')
    tpl=(HERE/'og.html').read_text('utf8')
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1200,'height':630})
        for l,T in S.items():
            shutil.copy(img(l,'phone-point.jpg'),tmp/f'phone-{l}.jpg')
            h=tpl
            for old,new in (('lang="uk"',f'lang="{T["html_lang"]}"'),('src="phone-point.jpg"',f'src="phone-{l}.jpg"'),
                            ('<div class="lbl">Для механіка, який працює на себе</div>',f'<div class="lbl">{T["eyebrow"]}</div>'),
                            ('<h1>Мобільний додаток <span>автомеханіка</span></h1>',f'<h1>{T["h1a"]} <span>{T["h1u"].rstrip(".")}</span></h1>'),
                            ('<p>Огляд фото й голосом, кошторис клієнту посиланням, запис і прибуток з кожного авто.</p>',f'<p>{P[l]}</p>')):
                assert h.count(old)==1,(l,old)
                h=h.replace(old,new)
            (tmp/f'og-{l}.html').write_text(h,'utf8')
            await pg.goto((tmp/f'og-{l}.html').as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            assert await pg.evaluate("document.fonts.check('800 40px Manrope')"),'шрифт'
            # підганяємо розмір заголовка, щоб текст не наїжджав на телефон і не вилазив знизу
            await pg.add_style_tag(content='.t{width:560px}h1{hyphens:none;overflow-wrap:normal}p{font-size:24px}')
            for fs in range(76,40,-2):
                if await pg.evaluate(f"(()=>{{const h=document.querySelector('h1');h.style.fontSize='{fs}px';return document.querySelector('.t').getBoundingClientRect().bottom<600&&h.scrollWidth<=h.clientWidth+1}})()"): break
            await pg.screenshot(path=str(tmp/f'{l}.png'))
            Image.open(tmp/f'{l}.png').convert('RGB').save(ROOT/'img'/('og.jpg' if l=='uk' else f'og-{l}.jpg'),quality=86,optimize=True,progressive=True)
            print(l,fs)
        await b.close()
    shutil.rmtree(tmp)
def posters():
    import cv2
    for l in S:
        ok,f=cv2.VideoCapture(str(ROOT/'video'/f'demo-{l}.mp4')).read(); assert ok,l
        Image.fromarray(f[:,:,::-1]).save(img(l,'demo-poster.jpg'),quality=86,optimize=True,progressive=True)
asyncio.run(main()); posters()
