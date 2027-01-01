# Згода на cookie: без «Дозволити» сайт не завантажує жодного стороннього скрипта.
# Після згоди — Google Analytics 4, Meta Pixel і Microsoft Clarity. «Налаштування cookie» внизу сторінки — змінити вибір.
import html as H

IDS = {
    'ga': 'G-T1T4PP03KZ',   # GA4, ресурс mech-vin (акаунт MECHORBIT, forbludov@gmail.com), потік «mech.vin сайт»
    'px': '29315465891449860',  # Meta Pixel, набір даних «mech.vin Web» (Mechorbit Company, рекламний акаунт Mechorbit Ads Estonia)
    'cl': 'zmwgbv8e8l',     # Microsoft Clarity, проєкт mech.vin (forbludov@gmail.com)
}

C = {
    'uk': ('Ми використовуємо cookie Google Analytics, Meta і Microsoft Clarity, щоб бачити, звідки приходять відвідувачі й яка реклама працює. Без вашої згоди вони не завантажуються.', 'Дозволити', 'Відхилити', 'Налаштування cookie', 'Політика конфіденційності'),
    'ru': ('Мы используем cookie Google Analytics, Meta и Microsoft Clarity, чтобы видеть, откуда приходят посетители и какая реклама работает. Без вашего согласия они не загружаются.', 'Разрешить', 'Отклонить', 'Настройки cookie', 'Политика конфиденциальности'),
    'en': ('We use cookies from Google Analytics, Meta and Microsoft Clarity to see where visitors come from and which ads work. They don’t load without your consent.', 'Allow', 'Decline', 'Cookie settings', 'Privacy policy'),
    'pl': ('Używamy plików cookie Google Analytics, Meta i Microsoft Clarity, aby widzieć, skąd przychodzą odwiedzający i które reklamy działają. Bez Twojej zgody nie są ładowane.', 'Zezwól', 'Odrzuć', 'Ustawienia cookie', 'Polityka prywatności'),
    'de': ('Wir verwenden Cookies von Google Analytics, Meta und Microsoft Clarity, um zu sehen, woher Besucher kommen und welche Werbung wirkt. Ohne Ihre Einwilligung werden sie nicht geladen.', 'Erlauben', 'Ablehnen', 'Cookie-Einstellungen', 'Datenschutzerklärung'),
    'cs': ('Používáme cookies Google Analytics, Meta a Microsoft Clarity, abychom viděli, odkud návštěvníci přicházejí a která reklama funguje. Bez vašeho souhlasu se nenačítají.', 'Povolit', 'Odmítnout', 'Nastavení cookies', 'Zásady ochrany soukromí'),
    'fr': ('Nous utilisons des cookies de Google Analytics, Meta et Microsoft Clarity pour savoir d’où viennent les visiteurs et quelles publicités fonctionnent. Ils ne se chargent pas sans votre consentement.', 'Accepter', 'Refuser', 'Paramètres des cookies', 'Politique de confidentialité'),
    'es': ('Usamos cookies de Google Analytics, Meta y Microsoft Clarity para saber de dónde vienen los visitantes y qué anuncios funcionan. No se cargan sin tu consentimiento.', 'Aceptar', 'Rechazar', 'Configuración de cookies', 'Política de privacidad'),
}

CSS = '''
/* згода на cookie */
.cc{position:fixed;left:16px;right:16px;bottom:16px;z-index:40;max-width:560px;background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 24px 60px -24px rgb(0 0 0/.45);padding:18px 18px 16px;display:grid;gap:12px}
.cc[hidden]{display:none}
.cc p{font-size:15px;line-height:1.45;font-weight:600}
.cc p a{color:var(--mut)}
.cc .row{gap:10px}
.cc .btn{flex:1 1 0;min-height:48px}
@media(max-width:600px){.cc{left:10px;right:10px;bottom:10px;padding:16px}}
'''


def esc(s): return H.escape(s, quote=True)


def banner(l, priv):
    t, yes, no, _, more = C[l]
    return (f'<div class="cc" hidden role="dialog" aria-live="polite" aria-label="{esc(C[l][3])}">'
            f'<p>{esc(t)} <a href="{priv}">{esc(more)}</a></p>'
            f'<div class="row"><button type="button" class="btn dk" data-cc="no">{esc(no)}</button>'
            f'<button type="button" class="btn" data-cc="yes">{esc(yes)}</button></div></div>')


def link(l):
    return f'<a href="#" data-cc-open>{esc(C[l][3])}</a>'


# Скрипт без фігурних дужок f-рядка: вставляється в build.py як звичайний рядок
JS = '''
<script>
(() => {
  const K = 'mv-consent', ID = %IDS%;
  const box = document.querySelector('.cc');
  if (!box) return;
  const get = () => { try { return localStorage.getItem(K); } catch (e) { return null; } };
  const put = (v) => { try { localStorage.setItem(K, v); } catch (e) {} };
  const add = (src) => { const s = document.createElement('script'); s.async = true; s.src = src; document.head.appendChild(s); };
  let on = false;
  const load = () => {
    if (on) return; on = true;
    window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); };
    gtag('consent', 'default', { ad_storage: 'granted', analytics_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted' });
    gtag('js', new Date()); gtag('config', ID.ga);
    add('https://www.googletagmanager.com/gtag/js?id=' + ID.ga);
    if (ID.px) {
      const f = window.fbq = function () { f.callMethod ? f.callMethod.apply(f, arguments) : f.queue.push(arguments); };
      if (!window._fbq) window._fbq = f; f.push = f; f.loaded = true; f.version = '2.0'; f.queue = [];
      add('https://connect.facebook.net/en_US/fbevents.js');
      fbq('init', ID.px); fbq('track', 'PageView');
    }
    window.clarity = window.clarity || function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
    add('https://www.clarity.ms/tag/' + ID.cl);
    clarity('consentv2', { ad_Storage: 'granted', analytics_Storage: 'granted' });
  };
  // Відкликали згоду — прибираємо cookie сервісів і перезавантажуємо сторінку без них
  const wipe = () => document.cookie.split(';').map((c) => c.split('=')[0].trim())
    .filter((n) => /^(_ga|_gid|_gcl|_fbp|_fbc|_clck|_clsk|CLID|MUID)/.test(n))
    .forEach((n) => ['', location.hostname, '.' + location.hostname].forEach((d) => { document.cookie = n + '=; Max-Age=0; path=/' + (d ? '; domain=' + d : ''); }));
  const show = (v) => { box.hidden = !v; if (v) box.querySelector('[data-cc=yes]').focus(); };
  const pick = (yes) => {
    const was = get(); put(yes ? 'granted' : 'denied'); show(false);
    if (yes) load(); else if (was === 'granted') { wipe(); location.reload(); }
  };
  box.querySelector('[data-cc=yes]').addEventListener('click', () => pick(true));
  box.querySelector('[data-cc=no]').addEventListener('click', () => pick(false));
  document.querySelectorAll('[data-cc-open]').forEach((a) => a.addEventListener('click', (e) => { e.preventDefault(); show(true); }));
  const c = get();
  if (c === 'granted') load(); else if (!c) box.hidden = false;
  // Кнопки «Завантажити в Google Play» — подія для GA4 і Meta (лише після згоди)
  document.addEventListener('click', (e) => {
    const a = e.target.closest('[data-cta]');
    if (!a || !on) return;
    const place = a.dataset.cta;
    if (window.gtag) gtag('event', 'play_click', { place });
    if (window.fbq) fbq('trackCustom', 'PlayClick', { place });
  });
})();
</script>'''


# Звідки прийшов відвідувач (01.01.2027): реклама чи сайт, який привів його на mech.vin, їде далі в посиланнях на застосунок
# (app.mech.vin і Google Play), і CRM бачить його при реєстрації СТО. Без цього там завжди було «mech.vin».
# На сайт нічого не надсилаємо. Між сторінками сайту пам'ятаємо (sessionStorage), і номер рекламного кліку передаємо, лише зі згодою.
SOURCE_JS = '''
<script>
(() => {
  const K = 'mv-source', TAGS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'utm_id', 'mo_ref', 'mo_land'], CLICKS = ['gclid', 'gbraid', 'wbraid', 'fbclid'];
  const agreed = () => { try { return localStorage.getItem('mv-consent') === 'granted'; } catch (e) { return false; } };
  const q = new URLSearchParams(location.search), here = location.hostname.replace(/^www\\./, ''), now = {};
  [...TAGS, ...CLICKS].forEach((k) => { const v = (q.get(k) || '').slice(0, 300); if (v) now[k] = v; });
  let from = '';
  try { from = new URL(document.referrer).hostname.replace(/^www\\./, ''); } catch (e) {}
  if (!now.utm_source) {
    if (now.gclid || now.gbraid || now.wbraid) Object.assign(now, { utm_source: 'google', utm_medium: 'cpc' });
    else if (now.fbclid) Object.assign(now, { utm_source: 'facebook', utm_medium: 'social' });
    else if (from && from !== here && from !== 'app.mech.vin') Object.assign(now, { utm_source: from, utm_medium: 'referral', mo_ref: 'https://' + from + '/' });
  }
  const source = () => {
    let s = now.utm_source ? { mo_land: here + location.pathname, ...now } : null;
    if (agreed()) try {
      if (s) sessionStorage.setItem(K, JSON.stringify(s)); else s = JSON.parse(sessionStorage.getItem(K));
    } catch (e) {}
    else if (s) CLICKS.forEach((k) => delete s[k]);
    return s;
  };
  source();
  const carry = (e) => {
    const a = e.target.closest && e.target.closest('a[href]'), s = a && source();
    if (!s) return;
    try {
      const to = new URL(a.href);
      // «кампанія» й «оголошення» нашої кнопки — це мова й місце на сторінці: до чужого джерела їх не домішуємо
      if (to.hostname === 'app.mech.vin') { TAGS.forEach((k) => to.searchParams.delete(k)); Object.entries(s).forEach(([k, v]) => to.searchParams.set(k, v)); }
      else if (to.hostname === 'play.google.com') {
        const tags = new URLSearchParams(to.searchParams.get('referrer') || '');
        TAGS.forEach((k) => tags.delete(k));
        Object.entries(s).forEach(([k, v]) => tags.set(k, v));
        to.searchParams.set('referrer', tags.toString());
      } else return;
      a.href = to.href;
    } catch (err) {}
  };
  ['click', 'auxclick', 'contextmenu'].forEach((t) => document.addEventListener(t, carry, true));
})();
</script>'''


def script():
    import json
    return JS.replace('%IDS%', json.dumps(IDS)) + SOURCE_JS
