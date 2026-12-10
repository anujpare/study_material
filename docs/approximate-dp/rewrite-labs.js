/* Exact evaluations of the authored mechanisms and inequalities; no simulation. */
(() => {
  'use strict';

  const read = (lab, key) => Number(lab.querySelector(`[data-param="${key}"]`).value);
  const write = (lab, key, value) => {
    const node = lab.querySelector(`[data-value="${key}"]`);
    if (node) node.textContent = String(value);
  };
  const fixed = (value, places = 3) => (Math.abs(value) < 0.5 * 10 ** -places ? 0 : value).toFixed(places);

  const widgets = {
    events(lab) {
      const p = [0.3, 0.3, 0.2, 0.2];
      const q = [0.2, 0.2, 0.3, 0.3];
      const update = () => {
        let ps = 0, qs = 0;
        for (const box of lab.querySelectorAll('input[type="checkbox"]')) {
          if (box.checked) { ps += p[Number(box.value)]; qs += q[Number(box.value)]; }
        }
        write(lab, 'p', fixed(ps, 2));
        write(lab, 'q', fixed(qs, 2));
        write(lab, 'gap', fixed(ps - qs, 2));
        write(lab, 'verdict', Math.abs(ps - qs) <= 0.1 + 1e-12
          ? 'Both directions meet the proposed bound.'
          : 'At least one direction violates the proposed bound.');
      };
      lab.addEventListener('change', update);
      update();
    },
    loss(lab) {
      const update = (answer) => {
        const mass = answer === 1 ? 0.75 : 0.25;
        const neighboringMass = answer === 1 ? 0.25 : 0.75;
        const ratio = mass / neighboringMass;
        write(lab, 'mass', fixed(mass, 2));
        write(lab, 'ratio', fixed(ratio));
        write(lab, 'loss', fixed(Math.log(ratio)));
        for (const button of lab.querySelectorAll('[data-answer]')) {
          button.setAttribute('aria-pressed', String(Number(button.dataset.answer) === answer));
        }
      };
      for (const button of lab.querySelectorAll('[data-answer]')) {
        button.addEventListener('click', () => update(Number(button.dataset.answer)));
      }
      update(1);
    },
    'gaussian-loss'(lab) {
      const update = () => {
        const s = read(lab, 's'), g = read(lab, 'g');
        const mean = s * s / 2;
        write(lab, 's', fixed(s, 2));
        write(lab, 'g', fixed(g, 1));
        write(lab, 'mean', fixed(mean));
        write(lab, 'loss', fixed(mean - s * g));
      };
      lab.addEventListener('input', update);
      update();
    },
    composition(lab) {
      const update = () => {
        const k = read(lab, 'k'), epsilon = read(lab, 'epsilon');
        const delta0 = 1e-7, extraDelta = 1e-5;
        const fluctuation = epsilon * Math.sqrt(2 * k * Math.log(1 / extraDelta));
        const accumulation = k * epsilon * Math.expm1(epsilon) / (Math.exp(epsilon) + 1);
        write(lab, 'k', k);
        write(lab, 'epsilon', fixed(epsilon));
        write(lab, 'basic', fixed(k * epsilon));
        write(lab, 'advanced', fixed(fluctuation + accumulation));
        write(lab, 'delta', (k * delta0 + extraDelta).toFixed(7));
      };
      lab.addEventListener('input', update);
      update();
    },
    weights(lab) {
      const update = () => {
        const epsilon = read(lab, 'epsilon');
        // A common factor cancels from numerator and denominator. Subtracting
        // the best score is the same normalized distribution without overflow.
        const weights = [40, 35, 20].map(score => Math.exp(epsilon * (score - 40) / 2));
        const total = weights.reduce((sum, value) => sum + value, 0);
        write(lab, 'epsilon', fixed(epsilon, 2));
        ['a', 'b', 'c'].forEach((key, index) => {
          const probability = weights[index] / total;
          write(lab, key, `${fixed(100 * probability, 1)}%`);
          lab.querySelector(`[data-bar="${key}"]`).style.width = `${100 * probability}%`;
        });
      };
      lab.addEventListener('input', update);
      update();
    },
    histogram(lab) {
      const threshold = 1 + 2 * Math.log(200);
      const update = () => {
        const count = read(lab, 'count'), noise = read(lab, 'noise');
        const raw = count + noise;
        const release = raw >= threshold ? raw : 0;
        write(lab, 'count', count);
        write(lab, 'noise', noise);
        write(lab, 'raw', fixed(raw, 2));
        write(lab, 'release', fixed(release, 2));
        write(lab, 'error', fixed(Math.abs(release - count), 2));
      };
      lab.addEventListener('input', update);
      update();
    },
  };

  window.ApproxDPRewriteLabs = {
    init(root = document) {
      for (const lab of root.querySelectorAll('[data-course-lab]')) {
        const initialize = widgets[lab.dataset.courseLab];
        if (!initialize || lab.dataset.adprReady) continue;
        lab.dataset.adprReady = 'true';
        initialize(lab);
      }
    },
  };
})();
