(() => {
  'use strict';
  const $ = s => document.querySelector(s);
  const cards = [...document.querySelectorAll('.question-card')];
  if (!cards.length) return;
  const byId = new Map(cards.map(c => [c.id,c]));
  const key = 'cs279-exam-study-v1';
  let state = {last:cards[0].id,marks:{},mode:'all'};
  try {
    const saved = JSON.parse(localStorage.getItem(key) || 'null');
    if (saved && typeof saved === 'object') {
      state.last = byId.has(saved.last) ? saved.last : cards[0].id;
      state.marks = Object.fromEntries(Object.entries(saved.marks || {}).filter(([id,m]) => byId.has(id) && ['understood','revisit'].includes(m)));
      state.mode = saved.mode === 'review' ? 'review' : 'all';
    }
  } catch (_) {}
  let current = null, route = [];
  // Reset this picker after each use so the current lecture can be restarted.
  const lecturePlaceholder = document.createElement('option');
  lecturePlaceholder.value = '';
  lecturePlaceholder.textContent = 'Choose a lecture…';
  lecturePlaceholder.disabled = true;
  $('#lecture-select').prepend(lecturePlaceholder);
  const save = () => { try { localStorage.setItem(key,JSON.stringify(state)); } catch (_) {} };
  const makeRoute = () => state.mode === 'review' ? cards.filter(c => state.marks[c.id] === 'revisit') : [...cards];
  const hashId = () => {try{return decodeURIComponent(location.hash.slice(1));}catch(_){return ''}};
  function closeMenu(focus = false) {
    $('#chapter-menu').hidden = true;
    $('#menu-backdrop').hidden = true;
    $('#menu-toggle').setAttribute('aria-expanded','false');
    if (focus) $('#menu-toggle').focus({preventScroll:true});
  }
  function openMenu() {
    $('#chapter-menu').hidden = false;
    $('#menu-backdrop').hidden = false;
    $('#menu-toggle').setAttribute('aria-expanded','true');
    $('#study-mode').focus({preventScroll:true});
  }
  function initLabs(card) {
    for (const module of [window.CS279Molecular,window.CS279Imaging,window.CS279Experimental]) module?.init(card);
  }
  function updateMarks(card) {
    const value = state.marks[card.id];
    for (const btn of card.querySelectorAll('[data-mark]')) btn.setAttribute('aria-pressed',String(btn.dataset.mark === value));
    let message = value === 'understood' ? 'Marked understood. You can revisit this question at any time.' : value === 'revisit' ? 'Saved for another attempt.' : '';
    if (state.mode === 'review' && value !== 'revisit') {
      const remaining = makeRoute().length;
      message = (value === 'understood' ? 'Marked understood. ' : 'Removed from the revisit list. ') +
        (remaining ? remaining + ' question' + (remaining === 1 ? ' remains' : 's remain') + ' to revisit. Use Next to continue.' : 'No questions remain to revisit. You can keep reading this question.');
    }
    card.querySelector('.study-status').textContent = message;
  }
  function updateMenu() {
    const marked = cards.filter(c => state.marks[c.id] === 'revisit');
    const understood = cards.filter(c => state.marks[c.id] === 'understood').length;
    $('#saved-progress').textContent = `${understood} / ${cards.length} understood · ${marked.length} to revisit. Progress stays in this browser.`;
    $('#study-mode').value = state.mode;
    $('#review-count').textContent = `Marked questions (${marked.length})`;
    const list = $('#saved-list'); list.replaceChildren();
    for (const c of marked) {
      const link = document.createElement('a'); link.href = '#'+c.id;
      link.textContent = `${c.dataset.number}. ${c.dataset.title}`; list.append(link);
    }
    $('#marked-section').hidden = !marked.length;
    $('#lecture-select').value='';
    if (current) $('#question-select').value=current.id;
  }
  function navigationTargets() {
    const i = route.indexOf(current);
    if (i >= 0) return {previous:route[i-1] || null,next:route[i+1] || null};
    if (!current || !route.length) return {previous:null,next:null};
    // A just-completed review stays on screen, but is no longer a navigation stop.
    const order = cards.indexOf(current);
    return {
      previous:route.filter(c=>cards.indexOf(c)<order).at(-1) || null,
      next:route.find(c=>cards.indexOf(c)>order) || route[0]
    };
  }
  function updateNav() {
    const i = route.indexOf(current), total = route.length;
    const heldReview = state.mode === 'review' && current && i < 0;
    $('#position').textContent = heldReview ? total + ' left' : total ? (i+1) + ' / ' + total : '0 / 0';
    const slider = $('#deck-slider'); slider.max = String(Math.max(total,1)); slider.value=String(Math.max(i+1,1)); slider.disabled=!total;
    slider.setAttribute('aria-valuetext',heldReview ?
      (total ? total + ' marked questions remain. Choose one to continue.' : 'No questions remain to revisit') :
      total ? 'Question ' + (i+1) + ' of ' + total + ': ' + current.dataset.title : 'No questions marked to revisit');
    const targets = navigationTargets();
    $('#previous').disabled=!targets.previous;$('#next').disabled=!targets.next;
    $('#next').setAttribute('aria-label',heldReview && total ? 'Continue to next marked question' : 'Next question');
    $('#bar-title').textContent=current ?
      (heldReview && !total ? 'Review complete · ' : current.dataset.lectureLabel + ' · ') + current.dataset.title :
      'CS279 · Nothing marked to revisit';
    $('#bar-title').title=$('#bar-title').textContent;
    updateMenu();
  }
  function show(id,{scroll=true,focus=false}={}) {
    const candidate=byId.get(id);
    current=route.includes(candidate) ? candidate : route[0] || null;
    for (const card of cards) {
      const active=card===current;
      card.hidden=!active;card.dataset.active=String(active);
      if (!active) card.querySelector('details.answer').open=false;
    }
    $('#empty-state').hidden=!!current;
    if (current) {
      state.last=current.id;
      document.title=`CS279 · ${current.dataset.number}. ${current.dataset.title}`;
      updateMarks(current);
      if(current.querySelector('details.answer').open)initLabs(current);
    }
    updateNav();save();closeMenu();
    if(scroll)window.scrollTo({top:0,behavior:'instant'});
    if(focus)(current?.querySelector('h1')||$('#empty-state h1')).focus({preventScroll:true});
  }
  function go(id,{replace=false,all=false,focus=false}={}) {
    if(!byId.has(id))return;
    if(all)state.mode='all';
    route=makeRoute();
    if(!route.some(c=>c.id===id)){state.mode='all';route=makeRoute();}
    const hash='#'+id;
    if(location.hash!==hash)history[replace?'replaceState':'pushState'](null,'',hash);
    show(id,{focus});
  }
  function mode(value) {
    state.mode=value === 'review' ? 'review' : 'all';route=makeRoute();save();
    if(route.length)go(route.includes(current)?current.id:route[0].id,{replace:true,focus:true});
    else show(null,{focus:true});
  }
  $('#menu-toggle').addEventListener('click',()=>$('#chapter-menu').hidden?openMenu():closeMenu(true));
  $('#menu-close').addEventListener('click',()=>closeMenu(true));
  $('#menu-backdrop').addEventListener('click',()=>closeMenu(true));
  $('#study-mode').addEventListener('change',e=>mode(e.target.value));
  $('#lecture-select').addEventListener('change',e=>{const c=cards.find(c=>c.dataset.lecture===e.target.value);if(c)go(c.id,{all:true,focus:true});});
  $('#question-select').addEventListener('change',e=>go(e.target.value,{all:true,focus:true}));
  $('#saved-list').addEventListener('click',e=>{const link=e.target.closest('a');if(link){e.preventDefault();go(link.hash.slice(1),{all:true,focus:true});}});
  $('#deck-slider').addEventListener('input',e=>{const c=route[Number(e.target.value)-1];if(c)go(c.id,{replace:true});});
  $('#previous').addEventListener('click',()=>{const target=navigationTargets().previous;if(target)go(target.id,{focus:true});});
  $('#next').addEventListener('click',()=>{const target=navigationTargets().next;if(target)go(target.id,{focus:true});});
  $('#return-all').addEventListener('click',()=>mode('all'));
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&!$('#chapter-menu').hidden){closeMenu(true);return;}
    if(!$('#chapter-menu').hidden && e.key==='Tab'){
      const controls=[...$('#chapter-menu').querySelectorAll('a,button,select,input')].filter(el=>el.getClientRects().length);
      const first=controls[0],last=controls.at(-1);
      if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus();}
      else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();}
      return;
    }
    if(!$('#chapter-menu').hidden||e.target.matches('input,textarea,select,button,summary,a')||e.target.isContentEditable||e.ctrlKey||e.altKey||e.metaKey)return;
    if(e.key==='ArrowRight'){e.preventDefault();$('#next').click();}
    if(e.key==='ArrowLeft'){e.preventDefault();$('#previous').click();}
  });
  for(const card of cards){
    const details=card.querySelector('details.answer');
    details.addEventListener('toggle',()=>{
      details.querySelector('.answer-label').textContent=details.open?'Hide answer':'Expand answer';
      if(details.open)initLabs(card);
    });
    card.querySelectorAll('[data-mark]').forEach(btn=>btn.addEventListener('click',()=>{
      const value=btn.dataset.mark;
      if(state.marks[card.id]===value)delete state.marks[card.id];else state.marks[card.id]=value;
      if(state.mode==='review')route=makeRoute();
      save();updateMarks(card);updateNav();
      // Keep the current answer readable; subsequent navigation uses only remaining reviews.
    }));
  }
  function historyChange(){const id=hashId();if(byId.has(id)){if(!route.some(c=>c.id===id)){state.mode='all';route=makeRoute();}show(id);}else if(location.hash)go(cards[0].id,{replace:true,all:true});}
  window.addEventListener('popstate',historyChange);
  window.addEventListener('hashchange',historyChange);
  const explicit=hashId();
  route=makeRoute();
  if(byId.has(explicit)&&!route.some(c=>c.id===explicit)){state.mode='all';route=makeRoute();}
  document.documentElement.classList.add('reader-ready');$('#reader').classList.add('enhanced');
  const initial=byId.has(explicit)?explicit:state.last;
  show(initial,{scroll:!!explicit});
  if(current&&location.hash!=='#'+current.id)history.replaceState(null,'','#'+current.id);
})();
