/* Enhances the static quizzes before compact-reader.js binds to the card list. */
(() => {
  'use strict';
  const all = (root, selector) => Array.from(root.querySelectorAll(selector));
  const find = (root, selector) => root.querySelector(selector);
  const key = n => 'digital-signatures:practice:v1:' + n;
  function read(n) {
    try {
      const data = JSON.parse(localStorage.getItem(key(n)));
      if (data && typeof data === 'object') return data;
    } catch {}
    return {};
  }
  function directory() {
    for (const deck of all(document, '[data-deck]')) {
      const n = deck.dataset.deck, marks = Object.values(read(n));
      const total = parseInt(find(deck,'.deck-line span').textContent, 10);
      const got = marks.filter(mark => mark === 'got').length;
      const again = marks.filter(mark => mark === 'again').length;
      find(deck,'.progress div').style.width = (got * 100 / total) + '%';
      find(deck,'.start span').textContent = got || again ? 'Resume · ' + got + ' mastered' + (again ? ' · ' + again + ' to review' : '') : 'Start lecture';
    }
  }
  const main = find(document, '[data-lecture]');
  if (!main) {
    directory();
    window.addEventListener('pageshow', directory);
    window.addEventListener('storage', directory);
    return;
  }
  const n = main.dataset.lecture;
  const marks = read(n);
  const cards = all(main,'.lesson-card');
  const menu = find(document,'#chapter-menu');
  const mode = new URLSearchParams(location.search).get('practice');
  const filtered = cards.filter(el => mode === 'oral' ? el.classList.contains('say') :
    mode === 'review' ? marks[el.id] === 'again' : true);
  // A review is a fixed list for this pass. An answer must not move the slider.
  const active = filtered.length ? filtered : cards;
  const ids = new Set(active.map(card => card.id));
  const sections = new Set(active.map(card => card.dataset.section));
  const practice = mode === 'oral' || mode === 'review';
  if (practice) {
    main.dataset.deckId += '-' + mode;
    cards.filter(card=>!ids.has(card.id)).forEach(card=>card.remove());
    all(menu,'#card-select option').filter(o=>!ids.has(o.value)).forEach(o=>o.remove());
    all(menu,'#section-select option').filter(o=>o.value && !sections.has(o.value)).forEach(o=>o.remove());
    find(document,'#deck-slider').max = active.length;
    find(menu,'.full-link').hidden = false;
    if (!filtered.length) {
      const note = document.createElement('p');
      note.className = 'no-js-note';
      note.textContent = 'Nothing left to review. Showing the full lecture.';
      main.prepend(note);
    }
  }
  find(menu,'.oral-link').textContent = 'Oral practice (' + cards.filter(c=>c.classList.contains('say')).length + ')';
  let saved = true;
  function progress() {
    const got = cards.filter(c=>marks[c.id] === 'got').length;
    const again = cards.filter(c=>marks[c.id] === 'again').length;
    find(menu,'.progress-label').textContent = got + ' of ' + cards.length + ' mastered · ' + again + ' to review. ' +
      (saved ? 'Saved in this browser.' : 'Storage unavailable. Marks last until you leave.');
    find(menu,'.review-link').hidden = !again;
    find(menu,'.review-link').textContent = 'Review mistakes & marked cards (' + again + ')';
    for (const option of all(menu,'#card-select option')) {
      option.dataset.label ||= option.textContent;
      const mark = marks[option.value];
      option.textContent = (mark === 'got' ? '✓ ' : mark === 'again' ? '↻ ' : '') + option.dataset.label;
    }
  }
  function sync(card) {
    all(card,'[data-grade]').forEach(button => button.setAttribute('aria-pressed',String(marks[card.id] === button.dataset.grade)));
  }
  function mark(card,grade) {
    if (saved) Object.assign(marks,read(n));
    marks[card.id] = grade;
    try { localStorage.setItem(key(n), JSON.stringify(marks)); } catch { saved = false; }
    sync(card);
    progress();
  }
  function shuffle(card) {
    const box = find(card,'.choices');
    if (!box) return;
    const buttons = all(box,'.choice');
    for (let i = buttons.length-1; i>0; i--) {
      const j = Math.floor(Math.random()*(i+1));
      [buttons[i],buttons[j]] = [buttons[j],buttons[i]];
    }
    buttons.forEach((b,i)=>{
      box.append(b);
      find(b,'.letter').textContent = 'ABC'[i];
      b.classList.remove('right-answer','miss');
      b.removeAttribute('aria-disabled');
    });
    const output = find(card,'.result');
    output.classList.remove('yes','no');
    const correct = buttons.find(b=>b.dataset.key===output.dataset.correct);
    output.textContent = 'Answer ' + find(correct,'.letter').textContent;
    all(card,'.correction').forEach(p=>p.hidden=true);
    box.classList.remove('answered');
  }
  function answer(card, pick) {
    const box = find(card,'.choices');
    if (!box || box.classList.contains('answered')) return;
    const result = find(card,'.result');
    const correct = find(box,'[data-key="'+result.dataset.correct+'"]');
    const letter = find(correct,'.letter').textContent;
    correct.classList.add('right-answer');
    box.classList.add('answered');
    all(box,'.choice').forEach(b=>b.setAttribute('aria-disabled','true'));
    if (!pick) {
      result.textContent = 'Answer ' + letter;
      if (!marks[card.id]) mark(card,'again');
    } else {
      const right = correct === pick;
      result.textContent = right ? 'Correct · ' + letter : 'You chose ' + find(pick,'.letter').textContent + ' · Correct answer ' + letter;
      result.classList.add(right ? 'yes' : 'no');
      if (!right) {
        pick.classList.add('miss');
        const correction = find(card,'[data-why="'+pick.dataset.key+'"]');
        const prefix = find(correction,'b') || document.createElement('b');
        prefix.textContent = 'Why not ' + find(pick,'.letter').textContent + '? ';
        correction.prepend(prefix);
        correction.hidden = false;
      }
      mark(card, right ? 'got' : 'again');
    }
  }
  function focusStep(flow,index) {
    const rows = all(flow,'.exchange');
    const step = index >= rows.length ? -1 : index;
    flow.dataset.step = step;
    const hidden = flow.classList.contains('rehearsing');
    for (const [i,row] of rows.entries()) {
      row.classList.toggle('highlight',i===step);
      row.classList.toggle('masked',hidden && i>step);
    }
    const switcher = find(flow,'.rehearse');
    switcher.setAttribute('aria-pressed',String(hidden));
    switcher.textContent = hidden ? 'Show all' : 'Hide labels';
    find(flow,'.earlier').disabled = step<0;
    find(flow,'.later').textContent = step === rows.length-1 ? '↺' : '→';
    find(flow,'output').textContent = step<0 && !hidden ? 'All steps' : (step+1) + ' / ' + rows.length;
    find(flow,'.later').setAttribute('aria-label',step===rows.length-1 ? 'Restart diagram' : (hidden ? 'Reveal the next label' : 'Highlight the next step'));
  }
  for (const [i,card] of active.entries()) {
    const details = find(card,'details.answer');
    const link = find(card,'.advance');
    if (i<active.length-1) {
      link.href = '#' + active[i+1].id;
      link.textContent = 'Next question →';
    } else {
      const again = document.createElement('a');
      again.href = './#q1';
      again.textContent = 'Replay lecture';
      link.before(again);
      if (practice) {
        link.href = './';
        link.textContent = 'Full lecture →';
      }
      const review = document.createElement('a');
      review.href = '?practice=review';
      review.className = 'again-link';
      link.parentElement.after(review);
    }
    if (practice && filtered.length) {
      find(card,'.kicker a').textContent += mode==='oral' ? ' · Oral' : ' · Review';
    }
    details.addEventListener('toggle',()=>{
      if (details.open) {
        answer(card,null);
        sync(card);
      } else if (!card.hidden) shuffle(card);
    });
  }
  // The shared reader handles same-page jumps and closes its menu.
  if (!practice) find(menu,'.routes a').setAttribute('href','#q1');
  menu.addEventListener('click', e=>{
    if (e.target.closest('[href="#q1"]') && window.CompactReader) {
      e.preventDefault();
      find(active[0],'details.answer').open = false;
      window.CompactReader.go('q1',{focus:true});
    }
  });
  progress();
  document.addEventListener('compact-reader:show',event=>{
    const card = event.detail.card;
    for (const hint of all(main,'.hint[open]')) hint.open = false;
    if (!find(card,'details.answer').open) shuffle(card);
    sync(card);
    for (const flow of all(card,'.sequence')) {
      flow.classList.remove('rehearsing');
      focusStep(flow,-1);
    }
  });
  const review = find(main,'.again-link');
  function finish() {
    const count = cards.filter(c=>marks[c.id]==='again').length;
    review.hidden = !count;
    review.textContent = 'Practise ' + count + ' marked ' + (count===1?'card':'cards') + ' →';
  }
  finish();
  main.addEventListener('click',e=>{
    const button = e.target.closest('button');
    if (!button) return;
    const card = button.closest('article');
    if (button.matches('.choice')) {
      if (button.getAttribute('aria-disabled')) return;
      const details = find(card,'details.answer');
      answer(card,button);
      details.open = true;
      // Keep the selection visible, moving just enough to expose its feedback.
      const offset = details.getBoundingClientRect().top - window.innerHeight * .42;
      if (offset > 0) window.scrollBy(0,offset);
    } else if (button.matches('[data-grade]')) {
      mark(card,button.dataset.grade);
    } else if (button.closest('.steppers')) {
      const flow = button.closest('.sequence');
      if (button.matches('.rehearse')) {
        flow.classList.toggle('rehearsing');
        focusStep(flow,-1);
      } else {
        focusStep(flow,Number(flow.dataset.step) + (button.matches('.later')?1:-1));
      }
    } else if (button.closest('.lab-controls')) {
      const lab = button.closest('.lab');
      const states = all(lab,'.state');
      all(lab,'button').forEach((b,i)=>{
        b.setAttribute('aria-pressed',String(b===button));
        states[i].hidden = b!==button;
      });
    }
    finish();
  });
  main.addEventListener('toggle',finish,true);
})();
