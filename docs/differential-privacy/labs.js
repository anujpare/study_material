/* Exact illustrations, not Monte Carlo tests of a universal privacy guarantee. */
(() => {
  'use strict';
  const initialized = new WeakSet();
  const text = (lab, key, value) => {
    lab.querySelectorAll('[data-value="' + key + '"]').forEach(node => { node.textContent = value; });
  };
  const bar = (lab, key, value) => {
    const node = lab.querySelector('[data-bar="' + key + '"]');
    if (node) node.style.width = (100 * value).toFixed(4) + '%';
  };
  const param = (lab, key) => Number(lab.querySelector('[data-param="' + key + '"]').value);
  const signed = value => String(value).replace('-', '−');
  const survival = (threshold, center, scale) => threshold < center
    ? 1 - 0.5 * Math.exp((threshold - center) / scale)
    : 0.5 * Math.exp(-(threshold - center) / scale);

  const updates = {
    event(lab) {
      const threshold = param(lab, 'threshold');
      const p0 = survival(threshold, 40, 1);
      const p1 = survival(threshold, 41, 1);
      text(lab, 'threshold', threshold);
      text(lab, 'p0', (100 * p0).toFixed(1) + '%');
      text(lab, 'p1', (100 * p1).toFixed(1) + '%');
      text(lab, 'ratio', Math.max(p0 / p1, p1 / p0).toFixed(2) + '×');
      bar(lab, 'p0', p0);
      bar(lab, 'p1', p1);
    },
    epsilon(lab) {
      const epsilon = param(lab, 'epsilon');
      const factor = Math.exp(epsilon);
      text(lab, 'epsilon', epsilon.toFixed(2));
      text(lab, 'factor', factor.toFixed(2) + '×');
      text(lab, 'verdict', factor >= 2
        ? 'A 2× event ratio fits this bound. A proof must still check every event.'
        : 'A 2× event ratio exceeds this bound.');
    },
    histogram(lab) {
      const destination = param(lab, 'destination');
      const counts = [3, 3, 3];
      counts[destination] += 1;
      const changes = counts.map((count, i) => count - [4, 3, 3][i]);
      counts.forEach((count, i) => {
        lab.querySelector('[data-count="' + i + '"]').textContent = count;
        lab.querySelector('[data-delta="' + i + '"]').textContent =
          changes[i] > 0 ? '+' + changes[i] : signed(changes[i]);
      });
      text(lab, 'change', changes.reduce((total, delta) => total + Math.abs(delta), 0));
    },
    laplace(lab) {
      const mu = param(lab, 'mu');
      const scale = param(lab, 'scale');
      text(lab, 'mu', signed(mu));
      text(lab, 'scale', scale.toFixed(1));
      text(lab, 'mean', signed(mu));
      text(lab, 'variance', (2 * scale * scale).toFixed(1));
      const path = [];
      for (let i = 0; i <= 320; i += 1) {
        const x = -8 + i / 20;
        const density = Math.exp(-Math.abs(x - mu) / scale) / (2 * scale);
        path.push((i === 0 ? 'M' : 'L') + (18 + (x + 8) * 284 / 16).toFixed(2) + ',' + (126 - density * 100).toFixed(2));
      }
      lab.querySelector('[data-curve="laplace"]').setAttribute('d', path.join(' '));
      lab.querySelector('.density-plot').setAttribute('aria-label',
        'Laplace density with center ' + mu + ', scale ' + scale + ', and variance ' + 2 * scale * scale + '. The horizontal range shown is minus eight to eight.');
    },
    likelihood(lab) {
      const y = param(lab, 'y');
      const z0 = y - 40;
      const z1 = y - 41;
      text(lab, 'y', y);
      text(lab, 'noise0', signed(z0));
      text(lab, 'noise1', signed(z1));
      text(lab, 'ratio', Math.exp(Math.abs(z1) - Math.abs(z0)).toFixed(3));
    },
    rr(lab) {
      const percentage = param(lab, 'truth');
      const q = percentage / 100;
      text(lab, 'truth', percentage + '%');
      text(lab, 'one', percentage + '%');
      text(lab, 'zero', (100 - percentage) + '%');
      text(lab, 'ratio', q === 1 ? '∞' : (q / (1 - q)).toFixed(2) + '×');
      text(lab, 'epsilon', q === 1 ? 'no finite ε' : Math.log(q / (1 - q)).toFixed(3));
      bar(lab, 'one', q);
      bar(lab, 'zero', 1 - q);
    },
  };

  window.DPLabs = {
    init(card) {
      card.querySelectorAll('[data-dp-lab]').forEach(lab => {
        if (initialized.has(lab)) return;
        const update = updates[lab.dataset.dpLab];
        if (!update) return;
        initialized.add(lab);
        lab.querySelectorAll('input,select').forEach(control => {
          control.addEventListener('input', () => update(lab));
          control.addEventListener('change', () => update(lab));
        });
        update(lab);
      });
    },
  };
})();
