// Ціни в конфігурації — у центах. Картки й повний список цін видно й без скрипта: він лише рахує суму за кількістю людей.
(() => {
  'use strict';
  const root = document.querySelector('#price[data-calculator]');
  if (!root) return;
  const cfg = JSON.parse(root.dataset.calculator);
  const find = (selector) => root.querySelector(selector);
  const input = find('#people');
  const plural = new Intl.PluralRules(document.documentElement.lang);
  const eur = (cents) => '€' + (cents / 100).toFixed(2).replace('.', cfg.decimal);
  const max = Number(input.max);
  let people = cfg.people;

  function render() {
    const solo = people === 1;
    const pro = cfg.pro + cfg.seat * Math.max(0, people - cfg.people);
    const team = people <= cfg.people ? cfg.labels.upTo : (cfg.labels[plural.select(people)] || cfg.labels.other).replace('{n}', people);
    root.dataset.focus = solo ? 'start' : 'pro';
    find('.pro .plan-price strong').textContent = eur(pro);
    find('.pro .team-size span').textContent = team;
    find('[data-delta="-1"]').disabled = people === 1;
    find('[data-delta="1"]').disabled = people === max;
    // Рядок списку для цієї кількості людей: 2 і 3 — один рядок
    const row = solo ? 1 : Math.max(cfg.people, people);
    for (const li of root.querySelectorAll('.price-all li')) li.classList.toggle('on', Number(li.dataset.people) === row);
    find('.price-over').hidden = people <= cfg.max;
    const card = solo ? '.start' : '.pro';
    find('.price-sr').textContent = find(card + ' h3').textContent + ', ' + find(card + ' .team-size span').textContent + ', ' + find(card + ' .plan-price').textContent;
  }

  function set(value) {
    people = Math.min(max, Math.max(1, Math.trunc(value)));
    input.value = people;
    render();
  }

  for (const button of root.querySelectorAll('[data-delta]')) button.addEventListener('click', () => set(people + Number(button.dataset.delta)));
  input.addEventListener('input', () => { if (Number.isFinite(input.valueAsNumber)) set(input.valueAsNumber); });
  input.addEventListener('blur', () => { input.value = people; });
  input.addEventListener('keydown', (event) => { if (event.key === 'Enter') input.blur(); });
  render();
  root.classList.add('interactive');
  find('.price-controls').hidden = false;
})();
