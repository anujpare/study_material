/* Exact finite probabilities and closed-form Laplace calculations; no simulation. */
(function () {
  'use strict';
  const initialized = new WeakSet();
  const text = (lab, key, value) => {
    const node = lab.querySelector('[data-value="' + key + '"]');
    if (node) node.textContent = value;
  };
  const number = (lab, key) => Number(lab.querySelector('[data-param="' + key + '"]').value);
  const bar = (lab, key, proportion) => {
    const node = lab.querySelector('[data-bar="' + key + '"]');
    if (node) node.style.width = (100 * proportion) + '%';
  };
  const curve = (mu, b) => {
    const points = [];
    for (let i = 0; i <= 320; i += 1) {
      const z = -8 + i / 20;
      const density = Math.exp(-Math.abs(z - mu) / b) / (2 * b);
      points.push((i === 0 ? 'M' : 'L') + (18 + (z + 8) * 284 / 16).toFixed(2) + ',' + (140 - 120 * density).toFixed(2));
    }
    return points.join(' ');
  };
  const update = {
    events(lab) {
      const event = lab.querySelector('[data-param="event"]').value;
      const probabilities = { high: [0.4, 0.2], low: [0.6, 0.8], all: [1, 1], empty: [0, 0] };
      const [p, q] = probabilities[event];
      text(lab, 'p', p.toFixed(2));
      text(lab, 'q', q.toFixed(2));
      text(lab, 'ratio', q === 0 ? 'undefined' : (p / q).toFixed(2));
      bar(lab, 'p', p);
      bar(lab, 'q', q);
    },
    histogram(lab) {
      const destination = number(lab, 'destination');
      const original = [4, 3, 3];
      const revised = original.slice();
      revised[0] -= 1;
      revised[destination] += 1;
      let total = 0;
      revised.forEach((value, i) => {
        const change = value - original[i];
        total += Math.abs(change);
        text(lab, 'count' + i, String(value));
        text(lab, 'change' + i, change < 0 ? '−' + Math.abs(change) : String(change));
      });
      text(lab, 'total', String(total));
    },
    laplace(lab) {
      const mu = number(lab, 'mu');
      const b = number(lab, 'b');
      text(lab, 'mu', mu.toFixed(1));
      text(lab, 'b', b.toFixed(1));
      text(lab, 'mean', mu.toFixed(1));
      text(lab, 'variance', (2 * b * b).toFixed(2));
      lab.querySelector('[data-curve="laplace"]').setAttribute('d', curve(mu, b));
      lab.querySelector('svg.dp-plot').setAttribute('aria-label', 'Laplace density with center ' + mu + ' and scale ' + b);
    },
    likelihood(lab) {
      const y = number(lab, 'y');
      const p = 0.5 * Math.exp(-Math.abs(y - 4));
      const q = 0.5 * Math.exp(-Math.abs(y - 5));
      text(lab, 'y', y.toFixed(1));
      text(lab, 'p', p.toFixed(4));
      text(lab, 'q', q.toFixed(4));
      text(lab, 'ratio', (p / q).toFixed(3));
      bar(lab, 'p', 2 * p);
      bar(lab, 'q', 2 * q);
    },
    accuracy(lab) {
      const n = number(lab, 'n');
      const epsilon = number(lab, 'epsilon');
      const countRadius = Math.log(20) / epsilon;
      text(lab, 'n', String(n));
      text(lab, 'epsilon', epsilon.toFixed(2));
      text(lab, 'count-radius', countRadius.toFixed(3));
      text(lab, 'fraction-radius', (countRadius / n).toFixed(6));
    },
    rr(lab) {
      const q = number(lab, 'q');
      text(lab, 'q', q.toFixed(2));
      text(lab, 'one', q.toFixed(2));
      text(lab, 'zero', (1 - q).toFixed(2));
      text(lab, 'epsilon', q === 1 ? 'no finite value' : Math.log(q / (1 - q)).toFixed(3));
      text(lab, 'signal', (2 * q - 1).toFixed(2));
      bar(lab, 'one', q);
      bar(lab, 'zero', 1 - q);
    }
  };
  window.DPRewriteLabs = {
    init(card) {
      const labs = [];
      if (card.matches && card.matches('[data-course-lab]')) labs.push(card);
      if (card.querySelectorAll) labs.push(...card.querySelectorAll('[data-course-lab]'));
      labs.forEach(lab => {
        const refresh = update[lab.dataset.courseLab];
        if (!refresh || initialized.has(lab)) return;
        initialized.add(lab);
        const run = () => refresh(lab);
        lab.querySelectorAll('[data-param]').forEach(control => {
          control.addEventListener('input', run);
          control.addEventListener('change', run);
        });
        run();
      });
    }
  };
}());
