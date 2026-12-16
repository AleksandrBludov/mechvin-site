// All prices in the configuration are integer cents, including ranges.
// Cards still show the base prices and supplements when scripting is disabled.
(() => {
  'use strict';
  const root = document.querySelector('#price[data-calculator]');
  if (!root) return;
  const cfg = JSON.parse(root.dataset.calculator);
  const t = cfg.labels;
  const find = (selector) => root.querySelector(selector);
  const count = find('#mechanics');
  const period = [...root.querySelectorAll('[data-term]')];
  const compare = find('.price-compare');
  const status = find('.price-sr');
  const plural = new Intl.PluralRules(document.documentElement.lang);
  const teamForms = {one: t.teamOne, few: t.teamFew, many: t.teamMany, other: t.teamOther};
  const currency = (cents, symbol = '€') =>
    symbol + (cents / 100).toFixed(2).replace('.', symbol === '$' ? '.' : cfg.decimal);
  const range = ([lo, hi]) => lo === hi ? currency(lo) : currency(lo) + '–' + currency(hi);
  const daily = (amount) => '≈ ' + t.perDay.replace('{price}', amount);
  let size = cfg.included;
  let months = 1;

  function render() {
    const term = months === 1 ? 0 : 1;
    const extra = Math.max(0, size - cfg.included);
    find('#seat-fee span:first-child').hidden = term === 1;
    find('#seat-fee span:last-child').hidden = term === 0;
    const team = size < cfg.included ? t.included :
      (teamForms[plural.select(size)] || t.teamOther).replace('{n}', size);
    const unit = '/ ' + (term ? t.quarter : cfg.month);
    const announcement = [];
    root.dataset.focus = size === 0 ? 'start' : 'pro';
    find('[data-delta="-1"]').disabled = size === 0;
    find('[data-delta="1"]').disabled = size === Number(count.max);
    for (const button of period) {
      button.setAttribute('aria-pressed', String(Number(button.dataset.term) === months));
    }
    find('.start .plan-sub').textContent = term ? t.soloOnly + ' · ' + t.monthlyOnly : t.soloOnly;
    find('.team-size span').textContent = team;
    if (size === 0) announcement.push(find('.start h3').textContent + ' ' + find('.start .plan-price').textContent);

    for (const key of ['pro', 'crm']) {
      const card = find('[data-plan="' + key + '"]');
      const totals = cfg.extra[term].map((fee) => cfg[key][term] + extra * fee);
      const summary = card.querySelector('.plan-sub');
      const price = range(totals);
      card.querySelector('.plan-price strong').textContent = price;
      card.querySelector('.plan-price span').textContent = unit;
      card.classList.toggle('is-range', totals[0] !== totals[1]);
      card.classList.toggle('is-large', price.length > 13);
      if (key === 'pro') {
        // Equivalent daily price assumes a 30-day month and the actual headcount.
        const days = months * 30;
        summary.textContent = size ? daily(range(totals.map(c => Math.round(c / (size * days))))) : t.total;
      } else if (term) {
        summary.textContent = '≈ ' + range(totals.map(c => Math.round(c / months))) + ' / ' + cfg.month;
      } else {
        summary.textContent = extra ? team : summary.dataset.default;
      }
      announcement.push(card.querySelector('h3').textContent + ' ' + price + ' ' + unit);
    }

    // Keep the pending US prices separate from Google Play estimates. A phone
    // model alone does not identify the customer's storefront or currency.
    const apple = find('.other-store');
    const usd = months === 1 && cfg.ios[size];
    apple.hidden = !usd;
    apple.querySelector('b').textContent = usd
      ? currency(usd, '$') + ' / ' + cfg.month + ' · ' + daily(currency(Math.round(usd / (30 * size)), '$'))
      : '';
    if (usd) announcement.push(apple.innerText);
    status.textContent = announcement.join('. ');
  }

  function setCount(value) {
    size = Math.min(Number(count.max), Math.max(0, Math.trunc(value)));
    count.value = size;
    render();
  }

  find('.procrm .plan-sub').dataset.default = find('.procrm .plan-sub').textContent;
  for (const button of root.querySelectorAll('[data-delta]')) {
    button.addEventListener('click', () => setCount(size + Number(button.dataset.delta)));
  }
  count.addEventListener('input', () => {
    if (Number.isFinite(count.valueAsNumber)) setCount(count.valueAsNumber);
  });
  count.addEventListener('blur', () => { count.value = size; });
  count.addEventListener('keydown', (event) => {
    if (event.key === 'Enter') count.blur();
  });
  for (const button of period) {
    button.addEventListener('click', () => {
      months = Number(button.dataset.term);
      render();
    });
  }
  compare.addEventListener('click', () => {
    const open = root.classList.toggle('comparing');
    compare.setAttribute('aria-expanded', String(open));
    compare.textContent = open ? t.collapse : t.compare;
    // Keep the comparison control reachable when the cards above it change.
    if (open) {
      find('.price-cards').scrollIntoView({block: 'start', behavior: 'instant'});
    } else {
      root.scrollIntoView({block: 'start', behavior: 'instant'});
    }
  });

  render();
  root.classList.add('interactive');
  find('.price-controls').hidden = false;
  compare.hidden = false;
})();
