/* Original, explicit toy models. Initial HTML contains static figures without JS. */
(() => {
  'use strict';
  const SVG = 'http://www.w3.org/2000/svg';
  const number = (n, d = 2) => Number(n).toFixed(d);
  const pct = n => number(100 * n, 1) + '%';
  const handlers = {
    bond(lab, value) {
      const q = value('stretch'), u = 20 * q * q;
      const marker = lab.querySelector('[data-marker="bond"]');
      marker.setAttribute('cx', 45 + 280 * (q + .5));
      marker.setAttribute('cy', 160 - 120 * u / 6);
      return 'At ' + (q >= 0 ? '+' : '') + number(q) + ' Å, U = 20 × (' + number(q) + ')² = ' + number(u) + ' energy units. ' +
        (q > 0 ? 'The stretched bond experiences a restoring force that pulls it shorter.' :
          q < 0 ? 'The compressed bond experiences a restoring force that pushes it longer.' :
            'At the natural length, this term and its restoring force are zero.');
    },
    torsion(lab, value) {
      const angle = value('angle'), u = 1 + Math.cos(3 * angle * Math.PI / 180);
      let marker = lab.querySelector('[data-marker="torsion"]');
      if (!marker) {
        marker = document.createElementNS(SVG, 'circle');
        marker.dataset.marker = 'torsion'; marker.setAttribute('r', 6); marker.setAttribute('fill', '#b5642f');
        lab.querySelector('svg > g').append(marker);
      }
      marker.setAttribute('cx', 45 + 280 * angle / 360);
      marker.setAttribute('cy', 160 - 120 * u / 2.4);
      return 'At φ = ' + angle + '°, U / k = ' + number(u) + '. ' +
        (u < .025 ? 'This is near a preferred angle. Minima repeat at 60°, 180°, and 300°.' :
          u > 1.975 ? 'This is near a torsional barrier. A full 360° turn returns to the same energy.' :
            'Rotating further changes the energy periodically; it does not rise forever with angle.');
    },
    boltzmann(lab, value) {
      const t = value('temperature'), xs = [], weights = [];
      for (let i = 0; i <= 200; i++) {
        const q = -2 + i * .02, u = 1.6 * (q * q - 1) ** 2 + .35 * (q + 2);
        xs.push(q); weights.push(Math.exp(-u / t));
      }
      const z = weights.reduce((s, w) => s + w, 0) * .02;
      const path = weights.map((w, i) => (i ? 'L' : 'M') + number(44 + 70 * (xs[i] + 2)) + ',' + number(228 - 20 * w / z)).join(' ');
      lab.querySelector('[data-series="boltzmann"]').setAttribute('d', path);
      const left = weights.reduce((sum, w, i) => sum + (xs[i] < 0 ? w : 0), 0) * .02 / z;
      return 'At kBT = ' + number(t, 1) + ', the fixed toy potential gives ' + pct(left) + ' of the probability to q < 0. ' +
        'The green curve is normalized to area 1. Raising temperature broadens it and reduces the relative penalty for higher-energy conformations; the ochre potential stays fixed.';
    },
    population(lab, value) {
      const t = value('temperature'), g = value('multiplicity');
      const ratio = g * Math.exp(-1 / t), pB = ratio / (1 + ratio), pA = 1 - pB;
      for (const [key, p] of [['a', pA], ['b', pB]]) {
        const bar = lab.querySelector('[data-bar="' + key + '"]');
        bar.setAttribute('height', 100 * p); bar.setAttribute('y', 180 - 100 * p);
      }
      lab.querySelector('[data-population-label]').textContent = 'B: ' + g + ' arrangement' + (g === 1 ? '' : 's') + ', U = 1';
      return 'P(A) = ' + pct(pA) + '; P(B) = ' + pct(pB) + '. B/A = ' + g + ' × exp(−1/' + number(t, 1) + ') = ' + number(ratio) + '. ' +
        (pB > pA ? 'The combined weight of B’s arrangements wins, although each individual B arrangement is less likely than A.' :
          'A’s lower energy wins over B’s multiplicity at this temperature.');
    },
    alignment(lab) {
      const button = lab.querySelector('[data-control="align"]');
      if (!button.dataset.bound) {
        button.dataset.bound = 'true';
        button.addEventListener('click', () => {
          lab.dataset.aligned = lab.dataset.aligned === 'true' ? 'false' : 'true';
          lab.querySelector('.lab-output').textContent = handlers.alignment(lab);
        });
      }
      const aligned = lab.dataset.aligned === 'true';
      lab.querySelector('[data-align-copy]').setAttribute('transform', aligned ? 'translate(-160,0)' : '');
      button.textContent = aligned ? 'Show the unaligned comparison' : 'Align the translated copy';
      button.setAttribute('aria-pressed', String(aligned));
      return aligned ? 'After shifting the copy back by 5 Å, all corresponding atoms overlap and RMSD = 0 Å. No internal geometry was changed.' :
        'Before alignment, every atom differs by 5 Å, so RMSD = 5 Å. The entire difference comes from translation.';
    },
    force(lab, value) {
      const q = value('position'), force = -2 * q, u = q * q;
      const marker = lab.querySelector('[data-marker="force"]');
      marker.setAttribute('cx', 45 + 280 * (q + 1.2) / 2.4);
      marker.setAttribute('cy', 160 - 120 * u / 1.8);
      return 'For U = q² at q = ' + number(q) + ', U = ' + number(u) + ' and F = −2q = ' + number(force) + '. ' +
        (q > 0 ? 'The force points left, toward lower q.' : q < 0 ? 'The force points right, toward higher q.' :
          'The instantaneous force is zero, but an atom with nonzero velocity need not stop.');
    },
    timestep(lab, value) {
      const dt = value('dt'), steps = 1e9 / dt, pretty = steps.toLocaleString('en-US', {maximumFractionDigits: 0});
      lab.querySelector('[data-steps]').textContent = pretty + ' sequential updates';
      lab.querySelector('[data-dt]').textContent = 'at ' + number(dt, 1) + ' femtoseconds per update';
      return 'One microsecond / ' + number(dt, 1) + ' fs = ' + pretty + ' updates. ' +
        'This is a count calculation, not a stability test: a chosen timestep must still resolve the model’s fastest relevant motions.';
    },
    metropolis(lab, value) {
      const delta = value('delta'), t = value('temperature'), p = Math.min(1, Math.exp(-delta / t));
      lab.querySelector('[data-bar="accept"]').setAttribute('width', 300 * p);
      return 'ΔU = ' + number(delta, 1) + ' and kBT = ' + number(t, 1) + ' give acceptance probability ' + pct(p) + '. ' +
        (delta <= 0 ? 'A downhill or equal-energy proposal is accepted under the symmetric-proposal Metropolis rule.' :
          'An uphill move is sometimes accepted. Heating increases its acceptance probability; these moves do not define physical elapsed time.');
    },
    packing(lab, value) {
      const a = value('radiusA'), b = value('radiusB'), gap = 50 - a - b;
      lab.querySelector('[data-atom="a"]').setAttribute('r', a);
      lab.querySelector('[data-atom="b"]').setAttribute('r', b);
      return 'Radii ' + a + ' + ' + b + ' = ' + (a + b) + '; center separation = 50 toy units. ' +
        (gap < 0 ? 'The side chains overlap by ' + (-gap) + ' units in this schematic. A smaller neighbor could compensate.' :
          gap > 0 ? 'A gap of ' + gap + ' units remains. A compensating larger neighbor can restore close packing.' :
            'They just fit. Many paired size combinations can preserve packing, illustrating why contacting positions can coevolve.');
    },
    denoise(lab, value) {
      const noise = value('noise') / 100;
      for (const dot of lab.querySelectorAll('[data-atom-index]')) {
        const i = Number(dot.dataset.atomIndex);
        dot.setAttribute('cx', 55 + i * 12 + noise * 43 * Math.sin(i * 2.7));
        dot.setAttribute('cy', 105 + 40 * Math.sin(i * .45) + noise * 56 * Math.cos(i * 1.9));
      }
      return 'Synthetic noise amount: ' + number(100 * noise, 0) + '%. ' +
        (noise === 0 ? 'The illustrated coordinates match the known teaching target. A real predictor must infer an unknown target using learned information.' :
          'Lower the control to inspect removal of the known perturbation. This schematic does not simulate physics or run a trained denoising model.');
    }
  };
  function init(root) {
    for (const lab of root.querySelectorAll('[data-molecular]')) {
      if (lab.dataset.molecularReady) continue;
      const handler = handlers[lab.dataset.molecular];
      if (!handler) continue;
      lab.dataset.molecularReady = 'true';
      const value = name => Number(lab.querySelector('[data-control="' + name + '"]')?.value);
      const update = () => {
        for (const output of lab.querySelectorAll('[data-value]')) {
          const input = lab.querySelector('[data-control="' + output.dataset.value + '"]');
          if (input) output.value = input.value;
        }
        lab.querySelector('.lab-output').textContent = handler(lab, value);
      };
      for (const input of lab.querySelectorAll('input[type="range"]')) input.addEventListener('input', update);
      update();
    }
  }
  window.CS279Molecular = {init};
})();
