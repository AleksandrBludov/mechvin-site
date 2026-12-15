# Збирає mech.vin на 8 мовах: / (uk), /ru/, /en/, /pl/, /de/, /cs/, /fr/, /es/
import json, re, os, html as H, shutil
from PIL import Image
import sys
sys.path.insert(0, os.path.dirname(__file__))
from strings_a import S as SA
from strings_b import S as SB
S = {**SA, **SB}
from strings_price import P as PRICE, tiers as TIERS
from strings_install import I as INST
from consent import CSS as CC_CSS, banner as cc_banner, link as cc_link, script as cc_script
from urllib.parse import quote
import qrcode, qrcode.image.svg
PHOTO_ALT = {'uk': 'Приймання авто: фото зроблено, номер розпізнається — можна вже диктувати', 'ru': 'Приёмка авто: фото сделано, номер распознаётся — можно уже диктовать', 'en': 'Car check-in: photo taken, plate being recognised — you can start dictating', 'pl': 'Przyjęcie auta: zdjęcie zrobione, tablica jest rozpoznawana — można już dyktować', 'de': 'Fahrzeugannahme: Foto gemacht, Kennzeichen wird erkannt — Sie können schon diktieren', 'cs': 'Příjem auta: fotka pořízena, SPZ se rozpoznává — už můžete diktovat', 'fr': 'Réception du véhicule : photo prise, plaque en cours de lecture — vous pouvez déjà dicter', 'es': 'Recepción del coche: foto hecha, reconociendo la matrícula — ya puedes dictar'}

SITE = '/home/claude/mechvin-site'
BASE = open('' + os.path.join(os.path.dirname(__file__), 'base.html') + '', encoding='utf-8').read()   # поточна сторінка: стилі й іконки
LANGS = ['uk', 'ru', 'en', 'pl', 'de', 'cs', 'fr', 'es']
PATH = {l: '/' if l == 'uk' else f'/{l}/' for l in LANGS}
# Новий застосунок mech.vin (MECHORBIT OÜ, 15.12.2026): Google Play і App Store. Старий com.expansecode.mechvin не продає — на нього не ведемо
GP = 'https://play.google.com/store/apps/details?id=vin.mech.app'
AS = 'https://apps.apple.com/app/id6847009207'
# Кнопки: на Android — Google Play, на iPhone і iPad — App Store, на компʼютері — вебзастосунок (його ж бачить сторінка без JS)
APP = 'https://app.mech.vin/'
MO_LOC = {'uk': 'ua', 'ru': 'ru', 'en': 'en', 'es': 'es'}
BV_LOC = {'uk': 'ua', 'ru': 'ru', 'en': 'en'}
PRIV_LOC = {'uk': 'ua', 'ru': 'ru', 'en': 'en', 'de': 'de'}
# Реквізити компанії (Impressum) — одна сторінка /impressum, німецькою та англійською
IMPRINT = {'uk': 'Реквізити', 'ru': 'Реквизиты', 'en': 'Legal notice', 'pl': 'Nota prawna', 'de': 'Impressum', 'cs': 'Právní informace', 'fr': 'Mentions légales', 'es': 'Aviso legal'}
SHOTS = ['crop-agree', 'crop-client', 'crop-estimate', 'crop-intake', 'crop-money', 'crop-point', 'crop-profit', 'crop-salary',
         'crop-sched', 'crop-send', 'crop-signup', 'crop-team', 'phone-login', 'phone-point', 'phone-prices', 'phone-sched']

style = re.search(r'<style>.*?</style>', BASE, re.S).group(0)
style = style.replace('</style>', '''
/* перемикач мови */
.langs{position:relative}
.langs summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;gap:4px;font-weight:800;font-size:14px;padding:8px 4px;min-height:44px}
.langs summary::-webkit-details-marker{display:none}
.langs summary::after{content:"";width:7px;height:7px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg) translateY(-2px);margin-left:4px}
.langs .lm{position:absolute;right:0;top:100%;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 18px 40px -18px rgb(0 0 0/.35);padding:6px;display:grid;min-width:170px;z-index:20}
.langs .lm a{text-decoration:none;padding:9px 12px;border-radius:8px;font-weight:600;font-size:15px;display:flex;justify-content:space-between;gap:12px}
.langs .lm a:hover{background:var(--bg)}
.langs .lm a[aria-current]{background:var(--ysoft);font-weight:800}
.langs .lm small{color:var(--mut);font-weight:700}
.foot-langs{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:14px}
.foot-langs a{display:inline;padding:0;color:#A9A49B}
.foot-langs a[aria-current]{color:#fff}
/* «Kfz-Mechaniker» не розриваємо на дефісі */
html[lang="de"] h1 .u{white-space:nowrap}
@media(max-width:340px){html[lang="de"] h1 .u{white-space:normal}}
.own-shot{max-width:440px;margin-left:auto;border-color:#000}
.clients-shot{max-width:380px;margin:0 auto}
/* QR на компʼютері, посилання на магазини */
.qr{display:none}
@media(min-width:961px) and (hover:hover){.qr{display:flex;align-items:center;gap:14px;margin-top:4px}.qr img{width:96px;height:96px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:6px}.qr span{font-size:14px;font-weight:600;color:var(--mut);max-width:15em}}
.stores{font-size:14px;font-weight:700;margin-top:6px}
.stores a{color:inherit}
/* «Три кроки»: три телефони однакового розміру на одній лінії */
.how3>div{display:flex;flex-direction:column}
.how3>div>span{margin-bottom:18px}
.how3 .phone{margin-top:auto;width:min(100%,250px);align-self:center}
/* MECH і VIN — одним словом: між ними лише 2px */
.logo .wm{display:inline-flex;align-items:center;flex:none}.logo .wm i{margin-left:2px}
/* логотип ніколи не стискається (інакше «VIN» вилазить за жовту плашку) — на вузьких телефонах місце віддає кнопка */
.logo,.logo svg,.logo i{flex:none}
@media(max-width:400px){
  .top .wrap{gap:8px}
  .logo{font-size:18px;gap:6px}.logo svg{width:24px;height:24px}.logo i{padding:1px 5px 0}
  .top .btn.sm{padding:0 10px;font-size:14px;gap:6px}
  .top .btn.sm svg{display:none}
  .langs summary{padding:8px 2px}
}
@media(max-width:350px){.langs summary::after{display:none}}
@media(max-width:960px){.top .langs{margin-left:auto}}
/* розділи вгорі */
.menu a.on{box-shadow:inset 0 -3px var(--y)}
.secnav{display:none}
@media(max-width:960px){
  html{scroll-padding-top:118px}
  /* на телефоні — вкладки на всю ширину дрібними великими літерами, як підписи розділів; поточний — яскравіший і підкреслений жовтим; шапка майже непрозора */
  .top{background:color-mix(in srgb,var(--bg) 97%,transparent)}
  /* вкладки — щільною групою по центру; якщо мова довга й не влазить (.fit, ставить скрипт) — на всю ширину, крайні по лінії тексту */
  .secnav{display:flex;justify-content:center;gap:clamp(8px,3.5vw,16px);padding:0 16px;border-top:1px solid var(--line)}
  .secnav.fit{justify-content:space-between;gap:0;padding:0 max(5vw,16px)}
  .secnav.fit a{padding:0 6px}.secnav.fit a:first-child{padding-left:0}.secnav.fit a:last-child{padding-right:0}
  .secnav a{display:flex;align-items:center;justify-content:center;min-height:44px;padding:0 8px;font-weight:800;font-size:12.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--ink);opacity:.55;text-decoration:none;white-space:nowrap;box-shadow:inset 0 -3px transparent;transition:opacity .2s,box-shadow .2s}
  .secnav a.on{opacity:1;box-shadow:inset 0 -3px var(--y)}
}
@media(max-width:350px){.secnav a,.secnav.fit a{letter-spacing:.02em;font-size:11.5px;padding:0 4px}}   /* найвужчі телефони: усі вкладки в один рядок */
/* ціни */
.tiers{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:8px;align-items:stretch}
@media(max-width:1100px){.tiers{grid-template-columns:repeat(2,minmax(0,1fr))}}
.tier{background:#fff;border:1px solid var(--line);border-radius:22px;padding:26px 24px;display:flex;flex-direction:column;gap:12px}
.tier h3{font-size:20px;font-weight:800}
.tier .pr{font-size:46px;font-weight:800;letter-spacing:-.03em;line-height:1}
.tier .pr small{font-size:17px;font-weight:700;letter-spacing:0;color:var(--mut)}
.tier .seats{font-size:14px;font-weight:600;color:var(--mut);margin-top:auto;padding-top:6px}
.tier ul{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:10px}
.tier li{display:flex;gap:10px;align-items:flex-start;font-weight:600;font-size:15px;line-height:1.35}
.tier li .ic{width:18px;height:18px;flex:none;margin-top:1px;color:#15803D}
.tier.pro{background:#141414;color:#fff;border-color:#141414;box-shadow:0 30px 60px -34px rgb(0 0 0/.55)}
.tier.pro .pr small,.tier.pro .seats{color:#C9C4BB}
.tier .alt{margin:-4px 0 0;font-size:15px;font-weight:700;color:var(--mut)}
.tier.pro .alt{color:#C9C4BB}
.tier .promo{align-self:flex-start;margin:8px 0 2px;padding:4px 10px;border-radius:8px;background:#FFD21F;color:#141414;font-size:14px;font-weight:800}
.tier.pro li .ic{color:var(--y)}
.tiers-foot{margin-top:22px;align-items:center}
@media(max-width:860px){.tiers{grid-template-columns:minmax(0,1fr);max-width:460px}}
.st.noshot{grid-template-columns:44px minmax(0,1fr)}
/* телефон і планшет: знімки екранів — по центру */
@media(max-width:960px){
  .wr .slice,.slice.max{justify-self:center;width:100%;max-width:360px}
  .st .slice{grid-column:1/-1}
  .own-shot{margin:0 auto}
  .feat .phone,.how3 .phone{margin-left:auto;margin-right:auto}
  .how3 .slice{max-width:360px;margin-left:auto;margin-right:auto}
}
</style>''')
style = style.replace('</style>', CC_CSS + '</style>')
sprite = BASE[BASE.index('<svg width="0" height="0"'):BASE.index('</svg>', BASE.rindex('</symbol>')) + 6]

def esc(s): return H.escape(s, quote=True)
def ic(k): return f'<svg class="ic"><use href="#{k}"/></svg>'
ARR = ic('arr')

def build(l):
    T = S[l]
    root = '' if l == 'uk' else '../'
    imgdir = f'{root}img/' if l == 'uk' else f'{root}img/{l}/'
    def img(name, alt, lazy=True):
        w, h = Image.open(f'{SITE}/img/{"" if l == "uk" else l + "/"}{name}.jpg').size
        return f'<img{" loading=\"lazy\"" if lazy else ""} src="{imgdir}{name}.jpg" alt="{esc(alt)}" width="{w}" height="{h}">'
    MO = f'https://mechorbit.com/{MO_LOC.get(l, "en")}'
    BV = f'https://book.vin/{BV_LOC.get(l, "en")}'
    CRM = 'https://app.crmmech.com'
    PRIV = f'/{PRIV_LOC.get(l, "en")}/privacy-policy'
    url = 'https://mech.vin' + PATH[l]
    IN = INST[l]
    def play(place):
        # ?start=signup — одразу реєстрація, ?lang — мова цієї сторінки (застосунок, PR #11 у mechvin-web-v2)
        return f'{APP}?start=signup&lang={l}&utm_source=mech.vin&utm_medium=site&utm_campaign={l}&utm_content={place}'
    def gp(place):
        # Google Play: мітки кампанії — через referrer (їх читає встановлення)
        return GP + '&referrer=' + quote(f'utm_source=mech.vin&utm_medium=site&utm_campaign={l}&utm_content={place}', safe='')
    cta = lambda cls='btn', place='cta', text=None: f'<a class="{cls}" href="{play(place)}" data-gp="{esc(gp(place))}" data-as="{AS}" target="_blank" rel="noopener" data-cta="{place}">{text or T["cta"]} {ARR}</a>'
    fill = lambda s: s.replace('{MO}', MO).replace('{CRM}', CRM).replace('{BV}', BV).replace('{PLAY}', play('faq')).replace('{GP}', esc(gp('faq'))).replace('{AS}', AS)

    alts = '\n'.join(f'<link rel="alternate" hreflang="{S[x]["html_lang"]}" href="https://mech.vin{PATH[x]}">' for x in LANGS)
    alts += '\n<link rel="alternate" hreflang="x-default" href="https://mech.vin/en/">'
    PR = PRICE[l]
    faq_items = [(q, fill(a)) for q, a in T['faq']]
    faq_items.insert(1, (PR['q'], fill(PR['a'])))
    strip = lambda h: H.unescape(re.sub(r'<[^>]+>', '', h))
    # Телефон у героблоці: ролик «крок 1, 2, 3 → результат» розміром з екран, якщо він є для мови; інакше — знімок
    vfile = f'{SITE}/video/demo-{l}.mp4'
    if os.path.exists(vfile):
        hero_phone = (f'<video class="demo-v" autoplay muted loop playsinline preload="metadata" poster="{imgdir}demo-poster.jpg" '
                      f'width="720" height="1558" aria-label="{esc(T["alt_phone"])}"><source src="{root}video/demo-{l}.mp4" type="video/mp4"></video>')
    else:
        hero_phone = img('phone-point', T['alt_phone'], lazy=False)
    org = {"@type": "Organization", "@id": "https://mechorbit.com/#organization", "name": "MECH Orbit", "legalName": "MECHORBIT OÜ", "url": MO, "email": "info@mechorbit.com", "sameAs": ["https://t.me/mechorbit"]}
    graph = [org,
      {"@type": "WebSite", "@id": "https://mech.vin/#website", "url": "https://mech.vin/", "name": "mech.vin", "inLanguage": [S[x]['html_lang'] for x in LANGS], "publisher": {"@id": "https://mechorbit.com/#organization"}},
      {"@type": "MobileApplication", "@id": "https://mech.vin/#app", "name": "mech.vin", "alternateName": "MechVin", "url": url,
       "description": T['ld_desc'], "operatingSystem": "Android, iOS", "applicationCategory": "BusinessApplication", "applicationSubCategory": T['ld_sub'],
       "offers": [{"@type": "Offer", "name": TIERS(l)[0]['name'], "price": "0", "priceCurrency": "EUR", "url": url + "#price"},
                  {"@type": "Offer", "name": next(x for x in TIERS(l) if x.get('start'))['name'], "price": "9.99", "priceCurrency": "EUR", "url": url + "#price", "priceSpecification": {"@type": "UnitPriceSpecification", "price": "9.99", "priceCurrency": "EUR", "unitCode": "MON"}},
                  {"@type": "Offer", "name": next(x for x in TIERS(l) if x.get('pro'))['name'], "price": "17.99", "priceCurrency": "EUR", "url": url + "#price", "priceSpecification": {"@type": "UnitPriceSpecification", "price": "17.99", "priceCurrency": "EUR", "unitCode": "MON"}},
                  {"@type": "Offer", "name": "Pro + CRM", "price": "51.99", "priceCurrency": "EUR", "url": url + "#price", "priceSpecification": {"@type": "UnitPriceSpecification", "price": "51.99", "priceCurrency": "EUR", "unitCode": "MON"}}],
       "installUrl": GP, "downloadUrl": GP, "sameAs": [GP, AS], "inLanguage": [S[x]['html_lang'] for x in LANGS], "featureList": T['ld_feat'],
       "screenshot": [f'https://mech.vin/{imgdir.replace("../", "")}{n}.jpg' for n in ('phone-point', 'phone-sched', 'phone-prices')],
       "publisher": {"@id": "https://mechorbit.com/#organization"},
       "isPartOf": {"@type": "SoftwareApplication", "name": "MECH Orbit", "url": MO, "applicationCategory": "BusinessApplication"}},
      {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": T['title'], "description": T['desc'], "inLanguage": T['html_lang'], "isPartOf": {"@id": "https://mech.vin/#website"}, "about": {"@id": "https://mech.vin/#app"}, "primaryImageOfPage": "https://mech.vin/img/og.jpg"},
      {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": T['html_lang'], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq_items]}]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(',', ':'))
    og = f'https://mech.vin/img/og{"" if l == "uk" else "-" + l}.jpg'

    head = f'''<!DOCTYPE html>
<html lang="{T['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(T['title'])}</title>
<meta name="description" content="{esc(T['desc'])}">
<meta name="theme-color" content="#F2F1EC">
<link rel="canonical" href="{url}">
{alts}
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="application-name" content="mech.vin">
<meta property="og:type" content="website">
<meta property="og:site_name" content="mech.vin">
<meta property="og:locale" content="{T['og_locale']}">
{chr(10).join(f'<meta property="og:locale:alternate" content="{S[x]["og_locale"]}">' for x in LANGS if x != l)}
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(T['og_title'])}">
<meta property="og:description" content="{esc(T['desc'])}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(T['og_alt'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(T['og_title'])}">
<meta name="twitter:description" content="{esc(T['desc'])}">
<meta name="twitter:image" content="{og}">
<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<link rel="preload" href="/fonts/manrope-{'cyrillic' if l in ('uk', 'ru') else 'latin'}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/manrope.css">
<script type="application/ld+json">{ld}</script>
{style}
</head>'''

    langmenu = ''.join(f'<a href="{root}{"" if x == "uk" else x + "/"}" hreflang="{S[x]["html_lang"]}" lang="{S[x]["html_lang"]}"{" aria-current=\"page\"" if x == l else ""}>{S[x]["name"]}<small>{S[x]["code"]}</small></a>' for x in LANGS)
    nav = ''.join(f'<a href="#{a}">{b}</a>' for a, b in zip(['why', 'price', 'start', 'faq'], [T['nav'][0], PR['nav'], T['nav'][3], T['nav'][4]]))
    why = '\n'.join(f'      <div class="wr"><div class="wr-t"><p class="was">{ic("x")}<s>{w}</s></p><h3>{h3}</h3><p class="win">{ic("okc")}{win}</p></div><div class="slice">{img(n, alt)}</div></div>'
                    for (w, h3, win, alt), n in zip(T['why'], ['crop-agree', 'crop-send', 'crop-estimate', 'crop-sched', 'crop-money', 'crop-salary']))
    steps = []
    for k, ((h3, d, win, alt), n) in enumerate(zip(T['steps'], ['crop-intake', 'crop-point', 'crop-estimate', 'crop-client', 'crop-profit'])):
        shot = f'\n          <div class="slice max">{img(n, alt)}</div>' if k in (0, 4) else ''
        steps.append(f'<li class="st{" band st5" if k == 4 else ""}{"" if shot else " noshot"}"><span class="num">0{k + 1}</span>\n          <div class="st-t"><h3>{h3}</h3><p>{d}</p><p class="win">{ic("okc")}{win}</p></div>{shot}\n        </li>')
        if k == 3: steps.append(f'<li class="agreed"><hr><span class="pill-ok">{ic("okc")}{T["agreed"]}</span><hr></li>')
    def ul(items, icons):
        return '\n'.join(f'          <li>{ic(i)}<div><b>{b}</b><span{" class=k" if re.search(r"\d", s) else ""}>{s}</span></div></li>' for (b, s), i in zip(items, icons))
    checks = '\n'.join(f'          <li>{ic(i)}<div><b>{b}</b><br><span style="font-weight:500;color:#C9C4BB">{s}</span></div></li>' for (b, s), i in zip(T['own'][:2], ['usr', 'eye']))
    st = T['start']
    faq = '\n'.join(f'          <details name="faq"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(faq_items))
    foot_langs = ''.join(f'<a href="{root}{"" if x == "uk" else x + "/"}" hreflang="{S[x]["html_lang"]}" lang="{S[x]["html_lang"]}"{" aria-current=\"page\"" if x == l else ""}>{S[x]["name"]}</a>' for x in LANGS)
    mo = MO_LOC.get(l, 'en')
    tiers_html = '\n'.join(f'''        <div class="tier{' pro' if x.get('pro') else ''}"><h3>{x['name']}</h3><p class="pr">{x['price']}{f'<small> / {x["per"]}</small>' if x['per'] else ''}</p>{f'<p class="alt">{x["alt"]}</p><p class="promo">{x["promo"]}</p>' if x.get('promo') else ''}<ul>{''.join(f'<li>{ic("okc")}<span>{t}</span></li>' for t in x['ticks'])}</ul>{f'<p class="seats">{x["seats"]}</p>' if x['seats'] else ''}</div>''' for x in TIERS(l))

    body = f'''
<body>
{sprite}
<header class="top">
  <div class="wrap">
    <a class="logo" href="#top" aria-label="{esc(T['home_aria'])}"><svg aria-hidden="true"><use href="#logo"/></svg><span class="wm">MECH<i>VIN</i></span></a>
    <nav class="menu" aria-label="{esc(T['nav_aria'])}">
      {nav}
    </nav>
    <details class="langs"><summary aria-label="{esc(T['lang_aria'])}">{T['code']}</summary><div class="lm">{langmenu}</div></details>
    <a class="btn dk sm" href="{play('header')}" data-gp="{esc(gp('header'))}" data-as="{AS}" target="_blank" rel="noopener" data-cta="header">{T['download']} {ARR}</a>
  </div>
  <nav class="secnav" aria-label="{esc(T['nav_aria'])}">{nav}</nav>
</header>

<main id="top">
  <section class="hero" aria-labelledby="h1">
    <div class="wrap">
      <div class="hero-t">
        <span class="lbl">{T['eyebrow']}</span>
        <h1 id="h1">{T['h1a']} <span class="u">{T['h1u']}</span></h1>
        <p class="lead">{T['lead']}</p>
        <div class="row">
          {cta(place='hero', text=IN['cta'])}
          <a class="ghost" href="#why">{T['ghost']}</a>
        </div>
        <p class="small">{T['small']}</p>
        <p class="stores"><a href="{esc(gp('hero-store'))}" target="_blank" rel="noopener">Google Play</a> · <a href="{AS}" target="_blank" rel="noopener">App Store</a></p>
        <div class="qr"><img src="{root}img/qr-{l}.svg" alt="QR: mech.vin" width="96" height="96"><span>{IN['qr']}</span></div>
      </div>
      <div class="stage">
        <div class="photo"><img src="{root}img/brake.jpg" alt="{esc(T['alt_brake'])}" width="1200" height="701"></div>
        <div class="phone">{hero_phone}</div>
        <div class="chip"><span class="ok">{ic('okc')}</span><span><b>{T['chip_b']}</b>{T['chip']}</span></div>
      </div>
    </div>
  </section>

  <section class="sec" id="why" aria-labelledby="h-why">
    <div class="wrap">
      <div class="sec-h">
        <span class="lbl">{T['why_lbl']}</span>
        <h2 id="h-why">{T['why_h2a']} <span class="u">{T['why_h2u']}</span></h2>
        <p class="demo">{T['demo']} <span>{T['demo_tag']}</span></p>
      </div>
      <div class="why">
{why}
      </div>
    </div>
  </section>

  <section class="sec" id="price" aria-labelledby="h-price" style="padding-top:0">
    <div class="wrap">
      <div class="sec-h"><span class="lbl">{PR['lbl']}</span><h2 id="h-price">{PR['h2a']} <span class="u">{PR['h2u']}</span></h2><p class="tt">{PR['lead']}</p></div>
      <div class="tiers">
{tiers_html}
      </div>
      <div class="row tiers-foot">{cta(place='price', text=PR['cta'])}<span class="small">{PR['note']}</span></div>
    </div>
  </section>

  <section class="sec" id="start" aria-labelledby="h-s" style="padding-top:0">
    <div class="wrap">
      <span class="lbl">{T['s_lbl']}</span>
      <h2 id="h-s" style="margin-top:14px">{T['s_h2a']} <span class="u">{T['s_h2u']}</span></h2>
      <div class="how3">
        <div><em>01</em><b>{st[0][0]}</b><span>{st[0][1]}</span><div class="phone">{img('phone-login', st[0][2])}</div></div>
        <div><em>02</em><b>{st[1][0]}</b><span>{st[1][1]}</span><div class="phone">{img('phone-signup', st[1][2])}</div></div>
        <div><em>03</em><b>{st[2][0]}</b><span>{st[2][1]}</span><div class="phone">{img('phone-photo', PHOTO_ALT[l])}</div></div>
      </div>
      <div class="row">{cta(place='start')}<span class="small">{T['small2']}</span></div>
    </div>
  </section>

  <section class="sec" id="faq" aria-labelledby="h-q" style="padding-top:0">
    <div class="wrap">
      <div class="faq" style="margin-top:0">
        <div><span class="lbl">{T['q_lbl']}</span><h2 id="h-q" style="margin-top:14px;font-size:clamp(28px,3.2vw,42px)">{T['q_h2a']} <span class="u">{T['q_h2u']}</span></h2><p class="small" style="margin-top:12px;font-size:15px">{T['q_ask']} <a href="mailto:info@mechorbit.com">info@mechorbit.com</a>.</p></div>
        <div>
{faq}
        </div>
      </div>
    </div>
  </section>

  <section class="final" aria-labelledby="h-final">
    <svg class="bg" viewBox="0 0 24 24" aria-hidden="true"><use href="#logo"/></svg>
    <div class="wrap">
      <div><h2 id="h-final">{T['fin_h2']}</h2><p>{T['fin_p']}</p></div>
      {cta('btn dk', place='final')}
    </div>
  </section>
</main>
<footer>
  <div class="wrap">
    <div class="cols">
      <div><a class="logo" href="#top" style="color:#fff;padding:0"><svg aria-hidden="true"><use href="#logo"/></svg>MECH <i style="color:#141414">VIN</i></a><p style="color:#A9A49B;margin-top:8px">{T['foot_tag']}</p><nav class="foot-langs" aria-label="{esc(T['lang_aria'])}">{foot_langs}</nav></div>
      <div><h4>{T['foot_eco']}</h4><a href="{MO}">{T['foot_mo']}</a><a href="{CRM}">CRMmech</a><a href="{BV}">Bookvin</a><a href="https://mechorbit.com/{mo}/academy">{T['foot_acad']}</a></div>
      <div><h4>{T['foot_contacts']}</h4><a href="mailto:info@mechorbit.com">info@mechorbit.com</a><a href="https://t.me/mechorbit" target="_blank" rel="noopener">Telegram · @mechorbit</a></div>
    </div>
    <p class="low">© 2026 MECHORBIT OÜ · <a href="/impressum">{IMPRINT[l]}</a> · <a href="{PRIV}">{T['privacy']}</a> · <a href="https://mechorbit.com/{mo}/terms-of-use" target="_blank" rel="noopener">{T['terms']}</a> · <a href="https://mechorbit.com/{mo}/public-offer" target="_blank" rel="noopener">{T['offer']}</a> · {cc_link(l)}</p>
  </div>
</footer>

{cc_banner(l, PRIV)}
<div class="lb" hidden role="dialog" aria-modal="true" aria-label="{esc(T['lb_aria'])}"><img alt=""><button aria-label="{esc(T['close'])}">×</button></div>
<script>
(() => {{
  const lb = document.querySelector('.lb'), lbImg = lb.querySelector('img');
  document.querySelectorAll('.slice img, .phone img').forEach((im) => im.addEventListener('click', () => {{ lbImg.src = im.currentSrc || im.src; lbImg.alt = im.alt; lb.hidden = false; lb.querySelector('button').focus(); }}));
  lb.addEventListener('click', () => {{ lb.hidden = true; }});
  addEventListener('keydown', (e) => {{ if (e.key !== 'Escape') return; if (!lb.hidden) lb.hidden = true; document.querySelectorAll('details.langs[open]').forEach((d) => d.open = false); }});
  document.addEventListener('click', (e) => {{ document.querySelectorAll('details.langs[open]').forEach((d) => {{ if (!d.contains(e.target)) d.open = false; }}); }});
  if (matchMedia('(max-width:600px)').matches) document.querySelectorAll('details[name="faq"][open]').forEach((d) => d.open = false);
  const dv = document.querySelector('.demo-v');
  if (dv) {{
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData);
    if (still) {{ dv.removeAttribute('autoplay'); dv.preload = 'none'; dv.pause(); dv.currentTime = 0; }}
    else if ('IntersectionObserver' in window) new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting ? dv.play().catch(() => {{}}) : dv.pause())).observe(dv);
  }}
  // кнопки: на iPhone і iPad — App Store, на Android — Google Play; на компʼютері лишається вебзастосунок
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const android = /Android/i.test(navigator.userAgent);
  if (ios || android) document.querySelectorAll('a[data-cta]').forEach((a) => {{ a.href = ios ? a.dataset.as : a.dataset.gp; }});
  // поточний розділ підсвічується в меню й у рядку розділів
  const links = [...document.querySelectorAll('.menu a, .secnav a')], bar = document.querySelector('.secnav');
  const mark = (id) => links.forEach((a) => {{
    const on = a.getAttribute('href') === '#' + id; a.classList.toggle('on', on);
    if (on && a.parentElement === bar) bar.scrollTo({{ left: a.offsetLeft - 16, behavior: 'smooth' }});
  }});
  // вкладки по центру; якщо в цій мові не влазять — розтягуємо на всю ширину
  const fit = () => {{
    if (!bar) return; bar.classList.remove('fit');
    const cs = getComputedStyle(bar), a = [...bar.children];
    const need = a.reduce((s, e) => s + e.offsetWidth, 0) + (parseFloat(cs.columnGap) || 0) * (a.length - 1) + parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
    bar.classList.toggle('fit', need > bar.clientWidth + 0.5);
  }};
  fit(); addEventListener('resize', fit); document.fonts?.ready.then(fit);
  const secs = [...document.querySelectorAll('main section[id]')].filter((x) => links.some((a) => a.getAttribute('href') === '#' + x.id));
  const spy = () => {{ const y = scrollY + innerHeight * 0.3; let cur = ''; secs.forEach((x) => {{ if (x.offsetTop <= y) cur = x.id; }}); mark(cur); }};
  addEventListener('scroll', spy, {{ passive: true }}); spy();
}})();
</script>{cc_script()}
</body>
</html>
'''
    q = qrcode.QRCode(border=1, error_correction=qrcode.constants.ERROR_CORRECT_M, image_factory=qrcode.image.svg.SvgPathImage)
    q.add_data(f'https://mech.vin/app/?lang={l}'); q.make(fit=True)
    q.make_image().save(f'{SITE}/img/qr-{l}.svg')
    out = f'{SITE}/index.html' if l == 'uk' else f'{SITE}/{l}/index.html'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(head + body)
    return out

def app_page():
    # mech.vin/app/ — адреса з QR: телефон сам іде в свій магазин, компʼютер — у вебзастосунок
    gp = GP + '&referrer=' + quote('utm_source=mech.vin&utm_medium=qr', safe='')
    page = f'''<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>mech.vin</title>
<link rel="icon" href="/favicon.ico" sizes="any">
<script>
(function () {{
  var q = new URLSearchParams(location.search), l = q.get('lang') || 'uk';
  var ua = navigator.userAgent;
  var ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var gp = {json.dumps(GP)} + '&referrer=' + encodeURIComponent('utm_source=mech.vin&utm_medium=qr&utm_campaign=' + l);
  var web = {json.dumps(APP)} + '?start=signup&lang=' + encodeURIComponent(l) + '&utm_source=mech.vin&utm_medium=qr&utm_campaign=' + encodeURIComponent(l);
  location.replace(ios ? {json.dumps(AS)} : /Android/i.test(ua) ? gp : web);
}})();
</script>
<style>body{{font:600 17px/1.5 system-ui,sans-serif;margin:0;padding:48px 24px;text-align:center;background:#F2F1EC;color:#141414}}a{{color:inherit;display:block;margin:12px 0}}</style>
</head>
<body>
<p><a href="{esc(gp)}">Google Play</a><a href="{AS}">App Store</a><a href="{APP}">app.mech.vin</a></p>
</body>
</html>
'''
    out = f'{SITE}/app/index.html'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
    return out


if __name__ == '__main__':
    for l in LANGS:
        print(build(l))
    print(app_page())
