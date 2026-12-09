/* Deterministic illustrations of the stated formulas, not empirical DP tests. */
(() => {
  'use strict';
  const initialized = new WeakSet();
  const put = (lab, key, value) => {
    lab.querySelectorAll('[data-value="' + key + '"]').forEach(node => {
      node.textContent = value;
    });
  };
  const parameter = (lab, key) => Number(lab.querySelector('[data-param="' + key + '"]').value);
  const signed = value => String(value).replace('-', '−');
  const densityPath = (center, sigma) => {
    const points = [];
    for (let i = 0; i <= 320; i += 1) {
      const x = -8 + i / 20;
      const density = Math.exp(-((x - center) ** 2) / (2 * sigma ** 2)) / (sigma * Math.sqrt(2 * Math.PI));
      points.push((i === 0 ? 'M' : 'L') + (18 + (x + 8) * 284 / 16).toFixed(2) + ',' + (126 - density * 130).toFixed(2));
    }
    return points.join(' ');
  };
  const curve = (lab, name, center, sigma) => {
    lab.querySelector('[data-curve="' + name + '"]').setAttribute('d', densityPath(center, sigma));
  };
  const updates = {
    event(lab) {
      const p = [0.3, 0.3, 0.2, 0.2];
      const q = [0.2, 0.2, 0.3, 0.3];
      let a = 0, b = 0;
      lab.querySelectorAll('[data-choice]').forEach(button => {
        if (button.getAttribute('aria-pressed') === 'true') {
          const index = Number(button.dataset.choice);
          a += p[index];
          b += q[index];
        }
      });
      const gap = Math.abs(a - b);
      put(lab, 'p', a.toFixed(2));
      put(lab, 'q', b.toFixed(2));
      put(lab, 'gap', gap.toFixed(2));
      put(lab, 'verdict', gap > 0.1 + 1e-12
        ? 'This event exceeds the allowance of 0.10.'
        : 'This event fits the allowance of 0.10. The guarantee must hold for every event.');
    },
    gaussian(lab) {
      const sigma = parameter(lab, 'sigma');
      put(lab, 'sigma', sigma.toFixed(1));
      put(lab, 'variance', (sigma ** 2).toFixed(2));
      curve(lab, 'normal', 0, sigma);
      lab.querySelector('.density-plot').setAttribute('aria-label',
        'Gaussian density centered at zero with standard deviation ' + sigma +
        ' and variance ' + sigma ** 2 + '. The horizontal range shown is minus eight to eight.');
    },
    loss(lab) {
      const sigma = parameter(lab, 'sigma');
      const y = parameter(lab, 'y');
      const mean = 1 / (2 * sigma ** 2);
      const variance = 1 / sigma ** 2;
      put(lab, 'sigma', sigma.toFixed(1));
      put(lab, 'y', signed(y));
      put(lab, 'loss', signed((mean - y / sigma ** 2).toFixed(3)));
      put(lab, 'mean', mean.toFixed(3));
      put(lab, 'variance', variance.toFixed(3));
      curve(lab, 'left', 0, sigma);
      curve(lab, 'right', 1, sigma);
      const x = 18 + (y + 8) * 284 / 16;
      lab.querySelector('[data-marker="y"]').setAttribute('d', 'M' + x.toFixed(2) + ' 12V126');
      lab.querySelector('.density-plot').setAttribute('aria-label',
        'Output densities centered at zero and one with standard deviation ' + sigma +
        '. The marker selects output ' + y + ', whose privacy loss is ' +
        (mean - y / sigma ** 2).toFixed(3) + '.');
    },
    composition(lab) {
      const k = parameter(lab, 'k');
      const epsilon = parameter(lab, 'epsilon');
      const extraDelta = 1e-5;
      const perDelta = 1e-7;
      const basic = k * epsilon;
      const advanced = epsilon * Math.sqrt(2 * k * Math.log(1 / extraDelta))
        + k * epsilon * Math.tanh(epsilon / 2);
      put(lab, 'k', String(k));
      put(lab, 'epsilon', epsilon.toFixed(2));
      put(lab, 'basic', basic.toFixed(3));
      put(lab, 'advanced', advanced.toFixed(3));
      put(lab, 'delta', (k * perDelta + extraDelta).toFixed(7));
      put(lab, 'verdict', advanced < basic
        ? 'Advanced composition gives the smaller bound.'
        : 'Basic composition gives the smaller bound.');
    },
    exponential(lab) {
      const epsilon = parameter(lab, 'epsilon');
      // Subtracting the same score from every exponent cancels in normalization.
      const weights = [12, 10, 7].map(score => Math.exp(epsilon * (score - 12) / 2));
      const total = weights.reduce((sum, weight) => sum + weight, 0);
      put(lab, 'epsilon', epsilon.toFixed(1));
      weights.forEach((weight, i) => {
        const probability = weight / total;
        put(lab, 'p' + i, (100 * probability).toFixed(1) + '%');
        lab.querySelector('[data-bar="p' + i + '"]').style.width = (100 * probability).toFixed(4) + '%';
      });
      put(lab, 'verdict', epsilon === 0
        ? 'All weights equal one, so each course has the same probability.'
        : 'Higher scores are more likely; every course remains possible.');
    },
    stablehist(lab) {
      const count = parameter(lab, 'count');
      const epsilon = parameter(lab, 'epsilon');
      const b = 2 / epsilon;
      const threshold = 1 + b * Math.log(200);
      const distance = threshold - count;
      const survival = count === 0 ? 0 : distance >= 0
        ? 0.5 * Math.exp(-distance / b)
        : 1 - 0.5 * Math.exp(distance / b);
      put(lab, 'count', String(count));
      put(lab, 'epsilon', epsilon.toFixed(1));
      put(lab, 'threshold', threshold.toFixed(3));
      put(lab, 'survival', (100 * survival).toFixed(3) + '%');
      put(lab, 'verdict', count === 0
        ? 'An empty bin receives no noise and is never released.'
        : 'A present bin is noised, then thresholded.');
    },
  };

  window.ApproxDPLabs = {
    init(card) {
      card.querySelectorAll('[data-adp-lab]').forEach(lab => {
        if (initialized.has(lab)) return;
        const update = updates[lab.dataset.adpLab];
        if (!update) return;
        initialized.add(lab);
        lab.querySelectorAll('input,select').forEach(control => {
          control.addEventListener('input', () => update(lab));
          control.addEventListener('change', () => update(lab));
        });
        lab.querySelectorAll('[data-choice]').forEach(button => {
          button.addEventListener('click', () => {
            button.setAttribute('aria-pressed', String(button.getAttribute('aria-pressed') !== 'true'));
            update(lab);
          });
        });
        update(lab);
      });
    },
  };
})();
