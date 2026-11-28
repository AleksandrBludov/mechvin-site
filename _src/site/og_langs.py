import asyncio, sys, shutil
sys.path.insert(0,'/home/claude/build')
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
tpl=open('/home/claude/og/og.html',encoding='utf-8').read()
shutil.copy('/home/claude/mechvin-site/img/brake.jpg','/home/claude/og/brake.jpg')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1200,'height':630})
        for l,T in S.items():
            shutil.copy(f'/home/claude/mechvin-site/img/{"" if l=="uk" else l+"/"}phone-point.jpg',f'/home/claude/og/phone-{l}.jpg')
            h=tpl.replace('lang="uk"',f'lang="{T["html_lang"]}"').replace('src="phone-point.jpg"',f'src="phone-{l}.jpg"')
            h=h.replace('<div class="lbl">Для механіка, який працює на себе</div>',f'<div class="lbl">{T["eyebrow"]}</div>')
            h=h.replace('<h1>Мобільний додаток <span>автомеханіка</span></h1>',f'<h1>{T["h1a"]} <span>{T["h1u"].rstrip(".")}</span></h1>')
            h=h.replace('<p>Огляд фото й голосом, кошторис клієнту посиланням, запис і прибуток з кожного авто.</p>',f'<p>{P[l]}</p>')
            open(f'/home/claude/og/og-{l}.html','w',encoding='utf-8').write(h)
            await pg.goto(f'file:///home/claude/og/og-{l}.html'); await pg.wait_for_timeout(900)
            # підганяємо розмір заголовка, щоб текст не наїжджав на телефон і не вилазив знизу
            await pg.add_style_tag(content='.t{width:560px}h1{hyphens:none;overflow-wrap:normal}p{font-size:24px}')
            for fs in range(76,40,-2):
                ok=await pg.evaluate(f"(()=>{{const h=document.querySelector('h1');h.style.fontSize='{fs}px';const t=document.querySelector('.t').getBoundingClientRect();const words=[...h.querySelectorAll('*')];return t.bottom<600 && h.scrollWidth<=h.clientWidth+1}})()")
                if ok: break
            await pg.screenshot(path=f'/tmp/og-{l}.png')
            out='/home/claude/mechvin-site/img/og.jpg' if l=='uk' else f'/home/claude/mechvin-site/img/og-{l}.jpg'
            Image.open(f'/tmp/og-{l}.png').convert('RGB').save(out,quality=86,optimize=True,progressive=True)
            print(l,fs)
        await b.close()
asyncio.run(main())
