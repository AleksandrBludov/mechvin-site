# Рендер тематичних сторінок mech.vin (uk, ru) і блоку посилань на головній. Викликається з build.py.
import json, os, re
from html import escape as _esc
from PIL import Image
from landings import PAGES, SLUG, path, HOME, UI, C, LINK_TEXT

RU_ALT = {
    'crop-intake': 'Приёмка: Volkswagen Passat, запись на 13:00 найдена по номеру, клиент со скидкой −10%',
    'crop-point': 'Передние колодки: фото, статус «Нужна замена», голосовое замечание 0:08',
    'crop-client': 'Страница клиента: смета от мастерской на Volkswagen Golf, фото дефекта, замечание механика, работы с галочками и кнопка «Согласовать выбранное»',
    'crop-profit': 'Volkswagen Golf: будет прибыли — работы + наценка − механику; клиент согласовал смету',
}

def esc(s): return _esc(s, quote=True)

LANDING_CSS = '''<style>
/* тематичні сторінки */
.crumbs{padding:18px 0 0;font-size:14px;font-weight:600;color:var(--mut)}
.crumbs ol{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0}
.crumbs li+li::before{content:"/";margin-right:6px;color:var(--line)}
.crumbs a{color:var(--mut)}
.lp-hero{padding:clamp(24px,4vw,48px) 0 clamp(32px,5vw,56px)}
.lp-hero h1{max-width:18em;margin-top:14px}
.lp-hero .lead{margin-top:18px}
.lp-hero .row{margin-top:24px}
.lp-hero .small{margin-top:12px}
.shots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;align-items:start}
.shots figure{margin:0}
.shots figcaption{margin-top:10px;font-size:14px;font-weight:600;color:var(--mut);text-align:center}
.lp-text{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.lp-text h2{font-size:clamp(22px,2.2vw,28px);margin-bottom:12px}
.lp-text p{color:var(--mut);margin-top:10px}
.lp-text a,.lp-rel a,.shots a{color:inherit;font-weight:700;text-decoration-color:var(--y);text-decoration-thickness:2px;text-underline-offset:2px}
.lp-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;counter-reset:s}
.lp-steps li{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px}
.lp-steps .num{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:12px;background:var(--y);font-weight:800;margin-bottom:12px}
.lp-steps h3{font-size:18px;margin-bottom:6px}
.lp-steps p{color:var(--mut);font-size:15px}
.lp-rel{margin-top:28px;font-size:17px;max-width:52em}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.cards a{display:flex;flex-direction:column;gap:8px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;text-decoration:none;color:inherit}
.cards a:hover{border-color:#1b1b1b}
.cards b{font-size:19px;line-height:1.25}
.cards span{color:var(--mut);font-size:15px}
.cards em{font-style:normal;font-weight:800;margin-top:auto;padding-top:8px;text-decoration:underline;text-decoration-color:var(--y);text-decoration-thickness:2px;text-underline-offset:3px}
@media(max-width:960px){.shots,.lp-text,.cards{grid-template-columns:minmax(0,1fr)}.shots figure{max-width:420px;margin:0 auto;width:100%}.lp-steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.lp-steps{grid-template-columns:minmax(0,1fr)}}
</style>'''

def home_block(l):
    """Блок посилань на тематичні сторінки для головної uk/ru."""
    if l not in HOME: return ''
    t = HOME[l]
    cards = '\n'.join(
        f'        <a href="{path(p, l)}"><b>{esc(t["cards"][p][0])}</b><span>{esc(t["cards"][p][1])}</span><em>{esc(t["more"])} →</em></a>'
        for p in PAGES)
    return f'''
  <section class="sec" id="features" aria-labelledby="h-feat" style="padding-top:0">
    <div class="wrap">
      <div class="sec-h">
        <span class="lbl">{esc(t['lbl'])}</span>
        <h2 id="h-feat">{esc(t['h2'])}</h2>
      </div>
      <div class="cards">
{cards}
      </div>
    </div>
  </section>
'''

def home_footer_links(l):
    if l not in HOME: return ''
    return ''.join(f'<a href="{path(p, l)}">{esc(HOME[l]["cards"][p][0])}</a>' for p in PAGES)

def render(page, l, B):
    """page — ключ сторінки, l — uk/ru, B — модуль build (спільні стилі, спрайт, кнопки)."""
    from strings_a import S as SA
    from strings_b import S as SB
    S = {**SA, **SB}
    from strings_install import I as INST
    from consent import banner as cc_banner, link as cc_link, script as cc_script
    from urllib.parse import quote
    T, IN, U, P = S[l], INST[l], UI[l], C[l][page]
    url = 'https://mech.vin' + path(page, l)
    home_url = 'https://mech.vin' + U['home_href']
    MO = f'https://mechorbit.com/{"ua" if l == "uk" else "ru"}'
    BV = f'https://book.vin/{"ua" if l == "uk" else "ru"}'
    CRM = 'https://app.crmmech.com'
    PRIV = f'/{l if l == "ru" else "ua"}/privacy-policy'
    mo_name = 'MECH Orbit — програма для СТО' if l == 'uk' else 'MECH Orbit — программа для СТО'
    bv_name = 'Bookvin'
    imgdir = '/img/' if l == 'uk' else '/img/ru/'

    def play(place):
        return f'{B.APP}?start=signup&lang={l}&utm_source=mech.vin&utm_medium=site&utm_campaign={l}&utm_content={place}'
    def gp(place):
        return B.PLAY + '&referrer=' + quote(f'utm_source=mech.vin&utm_medium=site&utm_campaign={l}&utm_content={place}', safe='')
    def signin(place):
        return f'{B.APP}?lang={l}&utm_source=mech.vin&utm_medium=site&utm_campaign={l}&utm_content={place}'
    ARR = B.ARR

    def link_page(p):
        return f'<a href="{path(p, l)}">{esc(LINK_TEXT[l][p])}</a>'
    def fill(s):
        s = esc(s)
        s = s.replace('{MO}', f'<a href="{MO}">{esc(mo_name)}</a>').replace('{BV}', f'<a href="{BV}">{bv_name}</a>').replace('{CRM}', f'<a href="{CRM}">CRMmech</a>')
        for p in PAGES:
            s = s.replace('{' + p + '}', link_page(p))
        return s
    strip = lambda h: _esc_back(re.sub(r'<[^>]+>', '', h))

    def img(name, alt, lazy=True):
        w, h = Image.open(f'{B.SITE}/img/{"" if l == "uk" else "ru/"}{name}.jpg').size
        cls = ' class="phone-img"' if name.startswith('phone-') else ''
        return f'<img{" loading=\"lazy\"" if lazy else ""}{cls} src="{imgdir}{name}.jpg" alt="{esc(alt)}" width="{w}" height="{h}">'

    # ---- schema
    faq_items = P['faq']
    graph = [
        {"@type": "Organization", "@id": "https://mechorbit.com/#organization", "name": "MECH Orbit", "legalName": "MECHORBIT OÜ", "url": MO, "email": "info@mechorbit.com"},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": P['title'], "description": P['desc'], "inLanguage": T['html_lang'],
         "isPartOf": {"@id": "https://mech.vin/#website"}, "about": {"@id": "https://mech.vin/#app"},
         "breadcrumb": {"@id": url + "#breadcrumb"}, "primaryImageOfPage": f"https://mech.vin{imgdir}{P['shots'][0][0]}.jpg"},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": U['home'], "item": home_url},
            {"@type": "ListItem", "position": 2, "name": P['crumb'], "item": url}]},
        {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": T['html_lang'],
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]},
    ]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(',', ':'))
    og = f'https://mech.vin/img/og{"" if l == "uk" else "-" + l}.jpg'
    alts = '\n'.join(f'<link rel="alternate" hreflang="{x}" href="https://mech.vin{path(page, x)}">' for x in ('uk', 'ru'))
    alts += f'\n<link rel="alternate" hreflang="x-default" href="https://mech.vin{path(page, "uk")}">'
    other = 'ru' if l == 'uk' else 'uk'

    head = f'''<!DOCTYPE html>
<html lang="{T['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(P['title'])}</title>
<meta name="description" content="{esc(P['desc'])}">
<meta name="theme-color" content="#F2F1EC">
<link rel="canonical" href="{url}">
{alts}
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="application-name" content="mech.vin">
<meta property="og:type" content="website">
<meta property="og:site_name" content="mech.vin">
<meta property="og:locale" content="{T['og_locale']}">
<meta property="og:locale:alternate" content="{S[other]['og_locale']}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(P['title'])}">
<meta property="og:description" content="{esc(P['desc'])}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(P['title'])}">
<meta name="twitter:description" content="{esc(P['desc'])}">
<meta name="twitter:image" content="{og}">
<link rel="icon" href="/favicon.ico?v=5" sizes="16x16 32x32 48x48 64x64">
<link rel="icon" type="image/svg+xml" href="/favicon.svg?v=5" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v=5">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=5">
<link rel="preload" href="/fonts/manrope-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/manrope.css">
<script type="application/ld+json">{ld}</script>
{B.style}
{LANDING_CSS}
</head>'''

    shots = []
    for k, (name, alt, cap) in enumerate(P['shots']):
        if alt is None:
            alt = RU_ALT.get(name) or B.PHOTO_ALT[l]
        if name == 'phone-photo':
            alt = B.PHOTO_ALT[l]
        shots.append(f'        <figure><div class="slice">{img(name, alt, lazy=k > 0)}</div><figcaption>{esc(cap)}</figcaption></figure>')
    text = '\n'.join(f'        <div><h2>{esc(h)}</h2>' + ''.join(f'<p>{fill(p)}</p>' for p in ps) + '</div>' for h, ps in P['sections'])
    steps = '\n'.join(f'        <li><span class="num">0{k + 1}</span><h3>{esc(h)}</h3><p>{esc(d)}</p></li>' for k, (h, d) in enumerate(P['steps']))
    faq = '\n'.join(f'          <details name="faq"{" open" if k == 0 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for k, (q, a) in enumerate(faq_items))
    others = '\n'.join(f'        <a href="{path(p, l)}"><b>{esc(HOME[l]["cards"][p][0])}</b><span>{esc(HOME[l]["cards"][p][1])}</span><em>{esc(HOME[l]["more"])} →</em></a>' for p in PAGES if p != page)
    foot_pages = ''.join(f'<a href="{path(p, l)}">{esc(HOME[l]["cards"][p][0])}</a>' for p in PAGES)
    foot_langs = (f'<a href="{path(page, "uk")}" hreflang="uk" lang="uk"{" aria-current=\"page\"" if l == "uk" else ""}>Українська</a>'
                  f'<a href="{path(page, "ru")}" hreflang="ru" lang="ru"{" aria-current=\"page\"" if l == "ru" else ""}>Русский</a>')
    langmenu = (f'<a href="{path(page, "uk")}" hreflang="uk" lang="uk"{" aria-current=\"page\"" if l == "uk" else ""}>Українська<small>UA</small></a>'
                f'<a href="{path(page, "ru")}" hreflang="ru" lang="ru"{" aria-current=\"page\"" if l == "ru" else ""}>Русский<small>RU</small></a>')
    nav = ''.join(f'<a href="{h}">{esc(b)}</a>' for h, b in (('#shots', U['demo']), ('#steps', U['steps_lbl']), ('#faq', U['faq_lbl'])))

    body = f'''
<body>
{B.sprite}
<header class="top">
  <div class="wrap">
    <a class="logo" href="{U['home_href']}" aria-label="{esc(T['home_aria'])}"><svg aria-hidden="true"><use href="#logo"/></svg><svg class="wm" viewBox="0 0 9136 1520" aria-hidden="true"><use href="#word"/></svg></a>
    <nav class="menu" aria-label="{esc(T['nav_aria'])}">
      {nav}
    </nav>
    <details class="langs"><summary aria-label="{esc(T['lang_aria'])}">{T['code']}</summary><div class="lm">{langmenu}</div></details>
    <a class="signin" href="{signin('header-login')}" target="_blank" rel="noopener" data-cta="header-login">{IN['login']}</a>
    <a class="btn dk sm" href="{play(page + '-header')}" target="_blank" rel="noopener" data-cta="header" data-gp="{esc(gp(page + '-header'))}">{T['download']} {ARR}</a>
  </div>
</header>

<main id="top">
  <nav class="crumbs" aria-label="{esc(U['crumbs'])}">
    <div class="wrap"><ol><li><a href="{U['home_href']}">{esc(U['home'])}</a></li><li aria-current="page">{esc(P['crumb'])}</li></ol></div>
  </nav>
  <section class="lp-hero" aria-labelledby="h1">
    <div class="wrap">
      <span class="lbl">{esc(P['label'])}</span>
      <h1 id="h1">{esc(P['h1'])}</h1>
      <p class="lead">{esc(P['lead'])}</p>
      <div class="row">
        <a class="btn gp" href="{esc(gp(page + '-hero'))}" target="_blank" rel="noopener" data-cta="hero-play">{IN['play']} {ARR}</a>
        <a class="btn web" href="{play(page + '-hero')}" target="_blank" rel="noopener" data-cta="hero">{IN['web']}</a>
      </div>
      <p class="small">{esc(U['small'])}</p>
      <p class="signin-row">{IN['login_q']} <a href="{signin('hero-login')}" target="_blank" rel="noopener" data-cta="hero-login">{IN['login_a']}</a></p>
    </div>
  </section>

  <section class="sec" id="shots" aria-label="{esc(U['demo'])}" style="padding-top:0">
    <div class="wrap">
      <div class="sec-h">
        <p class="demo">{esc(U['demo'])} <span>{esc(U['demo_tag'])}</span></p>
      </div>
      <div class="shots">
{chr(10).join(shots)}
      </div>
    </div>
  </section>

  <section class="sec" aria-label="{esc(P['crumb'])}" style="padding-top:0">
    <div class="wrap">
      <div class="lp-text">
{text}
      </div>
    </div>
  </section>

  <section class="sec" id="steps" aria-labelledby="h-steps" style="padding-top:0">
    <div class="wrap">
      <div class="sec-h">
        <span class="lbl">{esc(U['steps_lbl'])}</span>
        <h2 id="h-steps">{esc(U['steps_h2'])}</h2>
      </div>
      <ol class="lp-steps">
{steps}
      </ol>
      <p class="lp-rel">{fill(P['related'])}</p>
      <p class="lp-rel">{fill(P['eco'])}</p>
    </div>
  </section>

  <section class="sec" id="faq" aria-labelledby="h-q" style="padding-top:0">
    <div class="wrap">
      <div class="faq" style="margin-top:0">
        <div><span class="lbl">{esc(U['faq_lbl'])}</span><h2 id="h-q" style="margin-top:14px;font-size:clamp(28px,3.2vw,42px)">{esc(U['faq_h2'])}</h2><p class="small" style="margin-top:12px;font-size:15px">{esc(U['faq_ask'])} <a href="mailto:info@mechorbit.com">info@mechorbit.com</a>.</p></div>
        <div>
{faq}
        </div>
      </div>
    </div>
  </section>

  <section class="sec" aria-labelledby="h-other" style="padding-top:0">
    <div class="wrap">
      <div class="sec-h"><h2 id="h-other">{esc(U['other'])}</h2></div>
      <div class="cards">
{others}
        <a href="{U['home_href']}"><b>{esc(HOME[l]['h2'])}</b><span>{esc(T['foot_tag'])}</span><em>{esc(U['home'])} →</em></a>
      </div>
    </div>
  </section>

  <section class="final" aria-labelledby="h-final">
    <svg class="bg" viewBox="0 0 24 24" aria-hidden="true"><use href="#wr"/></svg>
    <div class="wrap">
      <div><h2 id="h-final">{esc(P['fin_h2'])}</h2><p>{esc(P['fin_p'])}</p></div>
      <a class="btn dk" href="{play(page + '-final')}" target="_blank" rel="noopener" data-cta="final" data-gp="{esc(gp(page + '-final'))}">{T['cta']} {ARR}</a>
    </div>
  </section>
</main>
<footer>
  <div class="wrap">
    <div class="cols">
      <div><a class="logo" href="{U['home_href']}" aria-label="{esc(T['home_aria'])}" style="color:#fff;padding:0"><svg aria-hidden="true"><use href="#logo"/></svg><svg class="wm" viewBox="0 0 9136 1520" aria-hidden="true"><use href="#word-dark"/></svg></a><p style="color:#A9A49B;margin-top:8px">{esc(T['foot_tag'])}</p><nav class="foot-langs" aria-label="{esc(T['lang_aria'])}">{foot_langs}</nav></div>
      <div><h3>{esc(U['foot_pages'])}</h3><a href="{U['home_href']}">{esc(HOME[l]['h2'])}</a>{foot_pages}</div>
      <div><h3>{T['foot_eco']}</h3><a href="{MO}">{T['foot_mo']}</a><a href="{CRM}">CRMmech</a><a href="{BV}">Bookvin</a><a href="https://mechorbit.com/{"ua" if l == "uk" else "ru"}/academy">{T['foot_acad']}</a></div>
    </div>
    <p class="low">© 2026 MECHORBIT OÜ · <a href="/impressum">{B.IMPRINT[l]}</a> · <a href="{PRIV}">{T['privacy']}</a> · <a href="https://mechorbit.com/{"ua" if l == "uk" else "ru"}/terms-of-use" target="_blank" rel="noopener">{T['terms']}</a> · <a href="https://mechorbit.com/{"ua" if l == "uk" else "ru"}/public-offer" target="_blank" rel="noopener">{T['offer']}</a> · {cc_link(l)}</p>
  </div>
</footer>

{cc_banner(l, PRIV)}
<div class="lb" hidden role="dialog" aria-modal="true" aria-label="{esc(T['lb_aria'])}"><img alt=""><button aria-label="{esc(T['close'])}">×</button></div>
<script>
(() => {{
  const lb = document.querySelector('.lb'), lbImg = lb.querySelector('img');
  document.querySelectorAll('.slice img').forEach((im) => im.addEventListener('click', () => {{ lbImg.src = im.currentSrc || im.src; lbImg.alt = im.alt; lb.hidden = false; lb.querySelector('button').focus(); }}));
  lb.addEventListener('click', () => {{ lb.hidden = true; }});
  addEventListener('keydown', (e) => {{ if (e.key !== 'Escape') return; if (!lb.hidden) lb.hidden = true; document.querySelectorAll('details.langs[open]').forEach((d) => d.open = false); }});
  document.addEventListener('click', (e) => {{ document.querySelectorAll('details.langs[open]').forEach((d) => {{ if (!d.contains(e.target)) d.open = false; }}); }});
  if (matchMedia('(max-width:600px)').matches) document.querySelectorAll('details[name="faq"][open]').forEach((d) => d.open = false);
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  if (!ios && /Android/i.test(navigator.userAgent)) document.querySelectorAll('a[data-gp]').forEach((a) => {{ a.href = a.dataset.gp; }});
  if (ios) document.documentElement.classList.add('ios');
}})();
</script>{cc_script()}
</body>
</html>
'''
    out_dir = os.path.join(B.SITE, path(page, l).strip('/'))
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, 'index.html')
    open(out, 'w', encoding='utf-8').write(head + body)
    return out

def _esc_back(s):
    import html
    return html.unescape(s)

def build_landings(B):
    return [render(p, l, B) for l in ('uk', 'ru') for p in PAGES]
