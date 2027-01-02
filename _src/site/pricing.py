"""Блок цін: дві картки й повний список цін є в самій сторінці; скрипт лише рахує суму за обраною кількістю людей."""
from html import escape
import json

from pricing_labels import LABELS, people
from strings_price import DOT, PEOPLE, PRO, SEAT, START, START_CARS, STORE_MAX, eur, pro


def render_prices(lang, cta, icon, stores=''):
    """stores — чиї це ціни, коли застосунок є і в App Store (перше речення примітки)"""
    t = LABELS[lang]
    config = dict(labels={k: t[k] for k in ('one', 'few', 'many', 'other', 'upTo')}, decimal='.' if lang in DOT else ',',
                  start=START, pro=PRO, seat=SEAT, people=PEOPLE, max=STORE_MAX)
    data = escape(json.dumps(config, ensure_ascii=False, separators=(',', ':')))
    cards = {
        'start': ('Старт' if lang in ('uk', 'ru') else 'Start', START, t['soloOnly'], t['solo'],
                  [people(lang, 1), t['cars'].replace('{n}', str(START_CARS)), t['bookings'], t['quotes'], t['chat'], t['money']]),
        'pro': ('Pro', PRO, t['crew'], None, [t['upTo'], t['unlimited'], t['voice'], t['vin'], t['team'], t['history']]),
    }

    def plan(key):
        title, price, subtitle, action, features = cards[key]
        rows = ''.join(f'<li{" class=\"team-size\"" if i == 0 else ""}>{icon("okc")}<span>{escape(x)}</span></li>' for i, x in enumerate(features))
        return f'''        <article class="plan {key}" data-plan="{key}" aria-labelledby="tier-{key}">
          <h3 id="tier-{key}">{title}</h3>
          <p class="plan-price"><strong>{eur(lang, price)}</strong> <span>/ {t['month']}</span></p>
          <p class="plan-sub">{subtitle}</p>
          <ul>{rows}</ul>
          {cta(cls='btn plan-link', place='price', text=action) if action else cta(cls='btn plan-link', place='price')}
        </article>'''

    steps = [(1, people(lang, 1), START), (PEOPLE, people(lang, PEOPLE).replace(str(PEOPLE), f'2–{PEOPLE}', 1), PRO)]
    steps += [(n, people(lang, n), pro(n)) for n in range(PEOPLE + 1, STORE_MAX + 1)]
    ladder = ''.join(f'<li data-people="{n}"><span>{name}</span><b>{eur(lang, sum_)}</b></li>' for n, name, sum_ in steps)
    return f'''  <section class="sec" id="price" aria-labelledby="h-price" data-calculator="{data}">
    <div class="wrap">
      <div class="price-heading">
        <h2 id="h-price">{t["title"]} <span>{t["accent"]}</span></h2>
        <p>{t["lead"]}</p>
        <img loading="lazy" decoding="async" src="/img/pricing-lift.webp" width="520" height="265" alt="">
      </div>
      <div class="price-controls" hidden>
        <div class="crew">
          <label for="people">{t['count']}</label>
          <div class="price-step">
            <button type="button" data-delta="-1" aria-label="{t['less']}">−</button>
            <input id="people" type="number" min="1" step="1" max="50" inputmode="numeric" value="{PEOPLE}" aria-describedby="crew-hint">
            <button type="button" data-delta="1" aria-label="{t['more']}">+</button>
          </div>
          <span id="crew-hint">{t['hint']}</span>
        </div>
      </div>
      <div class="price-cards">
{plan('start')}
{plan('pro')}
        <div class="plan price-all">
          <h3>{t['all']}</h3>
          <ol>{ladder}</ol>
          <p class="price-over" hidden>{t['over']}</p>
        </div>
      </div>
      <p class="price-note small"><svg class="ic" aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.5v.25"/></svg><span>{stores + t['note'][t['note'].index('.') + 1:] if stores else t['note']}</span></p>
      <span class="price-sr" role="status" aria-atomic="true"></span>
    </div>
  </section>'''
