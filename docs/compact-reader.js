/* Single-card enhancement for new teaching decks; HTML remains the no-JS reader. */
(() => {
  'use strict';
  const reader = document.querySelector('[data-compact-reader]');
  if (!reader) return;
  const cards = [...reader.querySelectorAll('.lesson-card')];
  if (!cards.length) return;
  const byId = new Map(cards.map(card => [card.id, card]));
  const aliases = new Map([...reader.querySelectorAll('[data-card-alias]')].map(anchor => [anchor.id, anchor.dataset.cardAlias]));
  const resolve = id => byId.has(id) ? id : aliases.get(id);
  const $ = selector => document.querySelector(selector);
  const menu = $('#chapter-menu');
  const footer = $('.bottom-bar');
  const key = 'pets-compact-reader:' + reader.dataset.deckId + ':v1';
  const deckLabel = reader.dataset.deckLabel || document.title;
  let savedLast = cards[0].id;
  try { const saved = JSON.parse(localStorage.getItem(key) || 'null'); if (resolve(saved?.last)) savedLast = resolve(saved.last); } catch (_) {}
  let current = null;
  const hashId = () => { try { return decodeURIComponent(location.hash.slice(1)); } catch (_) { return ''; } };
  const save = () => { try { localStorage.setItem(key, JSON.stringify({last:current.id})); } catch (_) {} };
  function closeMenu(focus = false) {
    menu.hidden = true;
    $('#menu-backdrop').hidden = true;
    $('#menu-toggle').setAttribute('aria-expanded', 'false');
    reader.inert = false;
    footer.inert = false;
    document.body.classList.remove('menu-open');
    if (focus) $('#menu-toggle').focus({preventScroll:true});
  }
  function openMenu() {
    menu.hidden = false;
    $('#menu-backdrop').hidden = false;
    $('#menu-toggle').setAttribute('aria-expanded', 'true');
    reader.inert = true;
    footer.inert = true;
    document.body.classList.add('menu-open');
    $('#section-select').focus({preventScroll:true});
  }
  function initLabs(card) {
    const module = window[reader.dataset.labModule];
    if (module && typeof module.init === 'function') module.init(card);
  }
  function updateNav() {
    const index = cards.indexOf(current);
    $('#previous').disabled = index === 0;
    $('#next').disabled = index === cards.length - 1;
    $('#position').textContent = (index + 1) + ' / ' + cards.length;
    $('#deck-slider').value = String(index + 1);
    $('#deck-slider').setAttribute('aria-valuetext', 'Slide ' + (index + 1) + ' of ' + cards.length + ': ' + current.dataset.title);
    $('#bar-title').textContent = current.dataset.title;
    $('#bar-title').title = current.dataset.title;
    $('#card-select').value = current.id;
    $('#section-select').value = '';
    $('#reader-announcement').textContent = 'Slide ' + (index + 1) + ' of ' + cards.length + '. ' + current.dataset.title;
  }
  function show(id, {scroll = true, focus = false} = {}) {
    current = byId.get(id) || cards[0];
    for (const card of cards) {
      card.hidden = card !== current;
      card.dataset.active = String(card === current);
      if (card !== current) card.querySelectorAll('details.answer').forEach(answer => { answer.open = false; });
    }
    closeMenu();
    updateNav();
    save();
    document.title = deckLabel + ' · ' + current.dataset.number + '. ' + current.dataset.title;
    initLabs(current);
    reader.dispatchEvent(new CustomEvent('compact-reader:show', {bubbles:true, detail:{card:current, index:cards.indexOf(current), total:cards.length}}));
    if (scroll) window.scrollTo({top:0, behavior:'instant'});
    if (focus) current.querySelector('h1').focus({preventScroll:true});
  }
  function go(id, {replace = false, focus = false} = {}) {
    id = resolve(id);
    if (!id) return;
    const hash = '#' + id;
    if (location.hash !== hash) history[replace ? 'replaceState' : 'pushState'](null, '', hash);
    show(id, {focus});
  }
  function previous() { const target = cards[cards.indexOf(current) - 1]; if (target) go(target.id, {focus:true}); }
  function next() { const target = cards[cards.indexOf(current) + 1]; if (target) go(target.id, {focus:true}); }
  $('#menu-toggle').addEventListener('click', () => menu.hidden ? openMenu() : closeMenu(true));
  $('#menu-close').addEventListener('click', () => closeMenu(true));
  $('#menu-backdrop').addEventListener('click', () => closeMenu(true));
  $('#previous').addEventListener('click', previous);
  $('#next').addEventListener('click', next);
  $('#section-select').addEventListener('change', event => { const card = cards.find(candidate => candidate.dataset.section === event.target.value); if (card) go(card.id, {focus:true}); });
  $('#card-select').addEventListener('change', event => go(event.target.value, {focus:true}));
  $('#deck-slider').addEventListener('input', event => { const card = cards[Number(event.target.value) - 1]; if (card) go(card.id, {replace:true}); });
  reader.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]');
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    let id;
    try { id = decodeURIComponent(link.hash.slice(1)); } catch (_) { return; }
    if (resolve(id)) { event.preventDefault(); go(id, {focus:true}); }
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && !menu.hidden) { event.preventDefault(); closeMenu(true); return; }
    if (!menu.hidden && event.key === 'Tab') {
      const focusable = [...menu.querySelectorAll('a[href],button:not(:disabled),select:not(:disabled),input:not(:disabled)')].filter(el => el.getClientRects().length);
      const first = focusable[0], last = focusable.at(-1);
      if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
      else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
      return;
    }
    if (!menu.hidden || event.target.closest('input,textarea,select,button,summary,a,[contenteditable="true"]') || event.ctrlKey || event.altKey || event.metaKey) return;
    if (event.key === 'ArrowRight') { event.preventDefault(); next(); }
    if (event.key === 'ArrowLeft') { event.preventDefault(); previous(); }
  });
  for (const card of cards) card.querySelectorAll('details.answer').forEach(answer => answer.addEventListener('toggle', () => { if (answer.open) initLabs(card); }));
  function historyChange() {
    const id = hashId();
    if (resolve(id)) go(id, {replace:true});
    else if (location.hash) go(cards[0].id, {replace:true});
  }
  window.addEventListener('popstate', historyChange);
  window.addEventListener('hashchange', historyChange);
  let printAnswers = [];
  window.addEventListener('beforeprint', () => {
    printAnswers = [...reader.querySelectorAll('details.answer')].map(answer => [answer,answer.open]);
    printAnswers.forEach(([answer]) => { answer.open = true; });
  });
  window.addEventListener('afterprint', () => printAnswers.forEach(([answer,open]) => { answer.open = open; }));
  document.documentElement.classList.add('reader-ready');
  reader.classList.add('enhanced');
  const explicit = hashId();
  show(resolve(explicit) || savedLast, {scroll:!!explicit});
  if (location.hash !== '#' + current.id) history.replaceState(null, '', '#' + current.id);
  window.CompactReader = Object.freeze({go, next, previous, get currentId() { return current.id; }});
})();
