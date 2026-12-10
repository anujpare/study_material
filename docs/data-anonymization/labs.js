/* Deterministic examples. Neither error directions nor observations are sampled. */
(function () {
  'use strict';
  const initialized = new WeakSet();
  const profiles = [[1, 0, 1, 1], [1, 0, 0, 1], [1, 1, 1, 0], [0, 0, 1, 1]];
  const trueBits = [1, 0, 1, 0];
  const value = (lab, key) => lab.querySelector('[data-param="' + key + '"]').value;
  const number = (lab, key) => Number(value(lab, key));
  const text = (lab, key, result) => {
    const node = lab.querySelector('[data-value="' + key + '"]');
    if (node) node.textContent = result;
  };
  const format = (x, places = 3) => (Math.abs(x) < 1e-12 ? 0 : x).toFixed(places).replace('-', '−');

  function groupValues(level) {
    const ages = [21, 23, 41, 43];
    const labels = level === 'exact' ? ages.map(String) : level === 'decades' ? ['20–29', '20–29', '40–49', '40–49'] : ages.map(() => 'Hidden');
    const counts = labels.map(label => labels.filter(other => other === label).length);
    return { labels, k: Math.min(...counts) };
  }
  function matchingRows(known) {
    return profiles.map(row => row.slice(0, known).every((bit, i) => bit === profiles[0][i]));
  }
  function ageValues(younger) {
    return { younger, middle: 30, older: 102 - younger, sum: 132, mean: 44 };
  }
  function witnessValues(upward, downward) {
    // For any subset, count differences lie in [-downward, upward].
    // Each endpoint is attained by choosing only its one-direction errors.
    const gap = Math.max(upward, downward) / 8;
    return { mistakes: upward + downward, gap, compatible: gap <= 1 / 4 };
  }
  function hadamardMatrix(size) {
    if (size === 1) return [[1]];
    const half = hadamardMatrix(size / 2);
    return half.map(row => row.concat(row)).concat(half.map(row => row.concat(row.map(x => -x))));
  }
  function calculateHadamard(error, pattern) {
    const h = hadamardMatrix(4);
    // First compute legal, normalized subset answers. The first is the total.
    const exact = h.map(row => row.reduce((sum, sign, i) => sum + (sign === 1 ? trueBits[i] : 0), 0) / 4);
    const signs = pattern === 'mixed' ? [-1, 1, 1, 1] : [1, 1, 1, 1];
    const replies = exact.map((x, i) => x + error * signs[i]);
    const signed = replies.map((x, j) => j === 0 ? x : 2 * x - replies[0]);
    const estimate = trueBits.map((_, i) => h.reduce((sum, row, j) => sum + row[i] * signed[j], 0));
    // The declared tie convention is estimate >= 1/2 -> 1.
    const rounded = estimate.map(x => x >= 0.5 ? 1 : 0);
    const errors = rounded.filter((x, i) => x !== trueBits[i]).length;
    const squared = estimate.reduce((sum, x, i) => sum + (x - trueBits[i]) ** 2, 0);
    return { exact, replies, signed, estimate, rounded, errors, length: Math.sqrt(squared), radius: 12 * error };
  }

  const update = {
    groups(lab) {
      const current = groupValues(value(lab, 'level'));
      current.labels.forEach((label, i) => {
        text(lab, 'age' + i, label);
        lab.querySelector('tbody').rows[i].dataset.group = String(Array.from(new Set(current.labels)).indexOf(label));
      });
      text(lab, 'k', String(current.k));
    },
    profile(lab) {
      const known = number(lab, 'known');
      const matches = matchingRows(known);
      text(lab, 'known', String(known));
      text(lab, 'matches', String(matches.filter(Boolean).length));
      lab.querySelectorAll('[data-row]').forEach((row, i) => {
        row.classList.toggle('anon-rejected', !matches[i]);
        row.setAttribute('aria-label', 'Row ' + (i + 1) + (matches[i] ? ' matches the observed positions' : ' is ruled out by the observed positions'));
        row.querySelectorAll('td').forEach((cell, j) => cell.classList.toggle('anon-known', j < known));
      });
    },
    ages(lab) {
      const current = ageValues(number(lab, 'younger'));
      Object.entries(current).forEach(([key, result]) => text(lab, key, String(result)));
      text(lab, 'young', String(current.younger));
    },
    witness(lab) {
      const upward = number(lab, 'upward');
      const downward = number(lab, 'downward');
      const current = witnessValues(upward, downward);
      text(lab, 'upward', String(upward));
      text(lab, 'downward', String(downward));
      text(lab, 'mistakes', String(current.mistakes));
      text(lab, 'gap', format(current.gap));
      text(lab, 'status', current.compatible ? 'A common bounded-error transcript is possible.' : 'No common bounded-error transcript is possible.');
      lab.querySelector('[data-bar="gap"]').style.width = (200 * current.gap) + '%';
      lab.querySelector('.anon-gap-track').setAttribute('aria-label', 'Largest answer gap ' + current.gap + '; compatibility limit is one quarter; scale runs from zero to one half');
    },
    hadamard(lab) {
      const error = number(lab, 'error');
      const current = calculateHadamard(error, value(lab, 'pattern'));
      text(lab, 'error', format(error));
      current.estimate.forEach((x, i) => text(lab, 'estimate' + i, format(x)));
      current.rounded.forEach((x, i) => text(lab, 'rounded' + i, String(x)));
      text(lab, 'errors', String(current.errors));
      text(lab, 'length', format(current.length, 4));
      text(lab, 'radius', format(current.radius, 4));
    }
  };
  window.AnonymizationLabs = {
    groupValues, matchingRows, ageValues, witnessValues, hadamardMatrix, calculateHadamard,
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
