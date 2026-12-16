"""Server-render the plan cards. JS only enhances selection and totals."""
from decimal import Decimal
from html import escape
import json

from pricing_labels import LABELS
from strings_price import (INCLUDED, PRO, PRO_Q, PROCRM, PROCRM_Q, SEAT,
                           SEAT_Q, DOT, P, tiers, eur)


def cents(value):
    return int(Decimal(value) * 100)


def seat_range(value):
    return [cents(part) for part in value.replace('\u2060', '').split('–')]


# Only the two submitted monthly Workshop Pro products have US prices.
# They are informational until approval. Never infer other App Store amounts.
US_PRO_REVIEW = {5: 3999, 6: 4999}


def render_prices(lang, cta, icon):
    t = LABELS[lang]
    _, start, pro, crm = tiers(lang)
    # Include only the strings needed when updating the page in place.
    dynamic = ['teamOne', 'teamFew', 'teamMany', 'teamOther', 'compare', 'collapse',
               'included', 'perDay', 'total', 'quarter', 'monthlyOnly', 'soloOnly']
    config = dict(
        labels={k: t[k] for k in dynamic}, month=pro['per'],
        decimal='.' if lang in DOT else ',', included=INCLUDED,
        pro=[cents(PRO), cents(PRO_Q)], crm=[cents(PROCRM), cents(PROCRM_Q)],
        extra=[[cents(SEAT)] * 2, seat_range(SEAT_Q)], ios=US_PRO_REVIEW,
    )
    data = escape(json.dumps(config, ensure_ascii=False, separators=(',', ':')))
    lead, _, next_step = t['lead'].partition('. ')
    first = start['ticks'][1]
    items = {
        'start': [first, t['bookings'], t['quotes'], t['money']],
        'pro': [t['team'], *pro['ticks'][1:4], t['approval']],
        'crm': [crm['ticks'][0], t['suppliers'], t['stock'], t['desktop']],
    }

    def plan(key, entry, subtitle, action):
        title = entry['name']
        mark = '<svg class="plan-tool" aria-hidden="true" viewBox="0 0 24 24"><use href="#logo"/></svg>' if key == 'pro' else ''
        rows = []
        for i, feature in enumerate(items[key]):
            klass = ' class="team-size"' if key == 'pro' and i == 0 else ''
            if key == 'pro' and i == 4:
                klass = ' class="mobile-approval"'
            rows.append(f'<li{klass}>{icon("okc")}<span>{escape(feature)}</span></li>')
        static = ''
        if entry.get('alt'):
            static = f'<p class="plan-fallback">{entry["alt"]} · {entry["seats"]}</p>'
        elif key == 'start':
            static = f'<p class="plan-fallback">{t["monthlyOnly"]}</p>'
        app = ''
        if key == 'pro':
            app = f'''<p class="other-store" hidden><span>{t['appNote']}</span> <b></b></p>'''
        return f'''      <article class="plan {key if key != 'crm' else 'procrm'}" data-plan="{key}" aria-labelledby="tier-{key}">
        <h3 id="tier-{key}">{title}{mark}</h3>
        <p class="plan-price"><strong>{entry["price"]}</strong> <span>/ {entry["per"]}</span></p>
        <p class="plan-sub">{subtitle}</p>
        {static}{app}
        <ul>{"".join(rows)}</ul>
        {cta(cls='btn plan-link', place='price', text=action)}
      </article>'''

    return f'''  <section class="sec" id="price" aria-labelledby="h-price" data-calculator="{data}">
    <div class="wrap">
      <div class="price-heading">
        <h2 id="h-price">{t["title"]} <span>{t["accent"]}</span></h2>
        <p>{lead}.<span> {next_step}</span></p>
        <img loading="lazy" decoding="async" src="/img/pricing-lift.webp" width="520" height="265" alt="">
      </div>
      <div class="price-controls" hidden>
        <div class="crew">
          <label for="mechanics">{t['count']}</label>
          <div class="price-step">
            <button type="button" data-delta="-1" aria-label="{t['less']}">−</button>
            <input id="mechanics" type="number" min="0" step="1" max="99" inputmode="numeric" value="{INCLUDED}" aria-describedby="crew-hint seat-fee">
            <button type="button" data-delta="1" aria-label="{t['more']}">+</button>
          </div>
          <span id="crew-hint">{t['hint']}</span>
        </div>
        <div class="price-period" role="group" aria-label="{t['billing']}">
          <button type="button" data-term="1" aria-pressed="true">{t['month']}</button>
          <button type="button" data-term="3" aria-pressed="false">{t['quarter']}</button>
        </div>
      </div>
      <p id="seat-fee"><span>{t['extraFee'].format(fee=eur(lang, SEAT))}</span><span hidden>{t['extraQuarter'].format(fee=eur(lang, SEAT_Q))}</span></p>
      <div class="price-cards" id="price-cards">
{plan('start', start, t['soloOnly'], t['solo'])}
{plan('pro', pro, t['total'], P[lang]['cta'])}
{plan('crm', crm, t['crm'], P[lang]['cta'])}
      </div>
      <p class="price-note small"><svg class="ic" aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.5v.25"/></svg><span>{t['estimates']}</span></p>
      <button class="price-compare" type="button" aria-controls="price-cards" aria-expanded="false" hidden>{t['compare']}</button>
      <span class="price-sr" role="status" aria-atomic="true"></span>
    </div>
  </section>'''
