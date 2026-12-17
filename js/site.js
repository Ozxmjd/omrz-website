// OnePlume marketing pages: header, mobile menu, price toggle, contact form.
(function () {
  'use strict';

  var hd = document.getElementById('hd');
  if (hd) {
    var onScroll = function () { hd.classList.toggle('scrolled', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    var btn = document.getElementById('menuBtn');
    if (btn) {
      btn.addEventListener('click', function () {
        var open = hd.classList.toggle('open');
        btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && hd.classList.contains('open')) { hd.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus(); }
      });
    }
  }

  // Monthly / yearly prices
  var cycleBtns = document.querySelectorAll('.cycle button');
  cycleBtns.forEach(function (b) {
    b.addEventListener('click', function () {
      var yearly = b.dataset.cycle === 'yearly';
      cycleBtns.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      document.querySelectorAll('.price').forEach(function (el) {
        el.textContent = yearly ? el.dataset.y : el.dataset.m;
        var s = document.createElement('small');
        s.textContent = yearly ? el.dataset.yper : el.dataset.mper;
        el.appendChild(s);
      });
      document.querySelectorAll('.price-note').forEach(function (el) {
        el.textContent = yearly ? el.dataset.y : el.dataset.m;
      });
    });
  });

  // Contact form: preselect topic from ?onderwerp=, then open the mail app with the message.
  var form = document.getElementById('contactForm');
  if (form) {
    var want = new URLSearchParams(location.search).get('onderwerp');
    if (want) {
      var box = form.querySelector('input[name="topic"][value="' + want.replace(/[^a-z]/g, '') + '"]');
      if (box) box.checked = true;
    }
    var msg = document.getElementById('formMsg');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.website && form.website.value) return; // bots
      var name = form.name.value.trim(), email = form.email.value.trim(), text = form.message.value.trim();
      if (!name || !email || !text || !form.email.checkValidity()) {
        msg.className = 'form-msg err'; msg.textContent = form.dataset.err; return;
      }
      var topics = Array.prototype.map.call(form.querySelectorAll('input[name="topic"]:checked'), function (c) { return c.dataset.label; });
      var lines = [text, '', '---', name];
      if (form.business.value.trim()) lines.push(form.business.value.trim());
      lines.push(email);
      if (form.phone.value.trim()) lines.push(form.phone.value.trim());
      var subject = 'Contact via oneplume.nl' + (topics.length ? ': ' + topics.join(', ') : '');
      msg.className = 'form-msg ok'; msg.textContent = form.dataset.ok;
      window.location.href = 'mailto:info@oneplume.nl?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
    });
  }
})();

// Phone in the hero: real client passes take turns, a stamp lands, a notification pops up.
(function () {
  'use strict';
  var deck = document.getElementById('deck');
  if (!deck) return;
  var cards = Array.prototype.slice.call(deck.querySelectorAll('.wp'));
  var toast = document.getElementById('toast');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var cur = 0, timers = [];

  function setCount(card, n) {
    var t = Number(card.dataset.total);
    card.querySelector('.wp-n').textContent = n + '/' + t;
    card.querySelector('.wp-n2').textContent = n + '/' + t;
    card.setAttribute('aria-label', card.dataset.name + ': ' + n + '/' + t);
  }
  function reset(card) {
    var start = Number(card.dataset.done);
    card.querySelectorAll('.wp-s').forEach(function (s, i) { s.classList.remove('pop'); s.classList.toggle('on', i < start); });
    setCount(card, start);
  }
  function place() {
    cards.forEach(function (c, i) {
      var d = (i - cur + cards.length) % cards.length;
      c.classList.remove('peek', 'back', 'out');
      if (d === 1) c.classList.add('peek');
      else if (d > 1) c.classList.add('back');
      c.setAttribute('aria-hidden', d === 0 ? 'false' : 'true');
    });
  }
  function stamp() {
    var card = cards[cur];
    var slots = card.querySelectorAll('.wp-s');
    var n = card.querySelectorAll('.wp-s.on').length;
    if (n >= slots.length) return;
    slots[n].classList.add('on', 'pop');
    setCount(card, n + 1);
    var left = slots.length - (n + 1);
    var tpl = left > 0 ? toast.dataset.ok : toast.dataset.full;
    document.getElementById('toastText').textContent = tpl.replace('{left}', left).replace('{reward}', card.dataset.reward);
    document.getElementById('toastName').textContent = card.dataset.name;
    document.getElementById('toastImg').src = card.dataset.logo;
    toast.classList.add('show');
  }
  function next() {
    toast.classList.remove('show');
    var old = cards[cur];
    old.classList.add('out');
    cur = (cur + 1) % cards.length;
    setTimeout(function () { reset(old); }, 900);
    place();
  }
  function cycle() {
    timers.push(setTimeout(stamp, 1100));
    timers.push(setTimeout(function () { toast.classList.remove('show'); }, 3600));
    timers.push(setTimeout(function () { next(); cycle(); }, 4600));
  }
  place();
  if (reduce) return;
  // Only animate while the phone is on screen.
  var running = false;
  var io = new IntersectionObserver(function (es) {
    var vis = es[0].isIntersecting;
    if (vis && !running) { running = true; cycle(); }
    if (!vis && running) { running = false; timers.forEach(clearTimeout); timers = []; toast.classList.remove('show'); }
  }, { threshold: .3 });
  io.observe(deck);
})();

// Hero (Pentagram style): one collage with a small "Wij maken [x] voor [y]" bar that focuses a tile.
// Clicking a word blurs the whole page and shows a panel of choices (audience list has a search box).
(function () {
  'use strict';
  var hero = document.getElementById('reel');
  var dataEl = document.getElementById('reelData');
  if (!hero || !dataEl) return;
  var D = JSON.parse(dataEl.textContent);
  var lang = document.documentElement.lang || 'nl';
  var tiles = Array.prototype.slice.call(hero.querySelectorAll('.sl3'));
  var cap = document.getElementById('cap'), capName = document.getElementById('capName'), capDesc = document.getElementById('capDesc');
  var words = { s: hero.querySelector('.word[data-pick="s"]'), c: hero.querySelector('.word[data-pick="c"]') };
  var state = { s: D.reel[0][0], c: D.reel[0][1] };
  var openW = null, lastFocus = null, idx = 0, timer = null, resumeT = null, cur = null;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var caret = '<svg class="caret" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 8l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function cap1(x) { return x.charAt(0).toUpperCase() + x.slice(1); }
  function label(w, v) { return w === 's' ? D.serv[v] : (v === 'other' ? D.other : D.sect[v]); }
  function audFor(s) {
    var all = s === 'all' ? Object.keys(D.sect).filter(function (k) { return k !== 'any'; }) : (D.aud[s] || []);
    return ['any'].concat(all.filter(function (k, i, a) { return k !== 'any' && a.indexOf(k) === i && D.sect[k]; })
      .sort(function (a, b) { return D.sect[a].localeCompare(D.sect[b], lang); }));
  }

  // ---- overlay
  var ov = document.createElement('div');
  ov.className = 'picker'; ov.hidden = true;
  ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true');
  ov.innerHTML = '<button type="button" class="pk-close" aria-label="' + esc(D.close) + '"><span></span><span></span></button>' +
    '<div class="pk-panel"><input type="search" class="pk-search" placeholder="' + esc(D.search) + '" aria-label="' + esc(D.search) + '" autocomplete="off">' +
    '<div class="pk-chips" role="listbox"></div>' +
    '<p class="pk-sent"><span class="pk-f">' + esc(D.lead) + '</span> <button type="button" class="pk-w" data-w="s"></button> <span class="pk-f">' + esc(D.mid) + '</span> <button type="button" class="pk-w" data-w="c"></button></p></div>';
  document.body.appendChild(ov);
  var chips = ov.querySelector('.pk-chips'), search = ov.querySelector('.pk-search');
  var pkW = { s: ov.querySelector('.pk-w[data-w="s"]'), c: ov.querySelector('.pk-w[data-w="c"]') };

  function fillChips(q) {
    q = (q || '').trim().toLowerCase();
    var html;
    if (openW === 's') {
      html = Object.keys(D.serv).map(function (k) {
        return '<button type="button" role="option" class="chip" data-v="' + k + '" aria-selected="' + (k === state.s) + '">' + esc(cap1(D.serv[k])) + '</button>';
      }).join('');
    } else {
      var keys = audFor(state.s).filter(function (k) { return !q || D.sect[k].toLowerCase().indexOf(q) > -1; });
      html = keys.map(function (k) {
        return '<button type="button" role="option" class="chip" data-v="' + k + '" aria-selected="' + (k === state.c) + '">' + esc(cap1(D.sect[k])) + '</button>';
      }).join('');
      if (!keys.length) html = '<p class="pk-none">' + esc(D.none) + '</p>';
      html += '<button type="button" role="option" class="chip chip-other" data-v="other" aria-selected="' + (state.c === 'other') + '">' + esc(D.otherLabel) + '</button>';
    }
    chips.innerHTML = html;
    chips.setAttribute('aria-label', openW === 's' ? D.labS : D.labC);
  }
  function fillSentence() {
    ['s', 'c'].forEach(function (w) {
      pkW[w].innerHTML = esc(label(w, state[w])) + caret;
      pkW[w].classList.toggle('on', w === openW);
      pkW[w].setAttribute('aria-expanded', w === openW ? 'true' : 'false');
    });
  }
  function open(w) {
    if (!openW) lastFocus = document.activeElement;
    openW = w; stop(); if (resumeT) clearTimeout(resumeT);
    search.value = ''; search.hidden = (w === 's');
    fillChips(''); fillSentence();
    ov.hidden = false; document.documentElement.classList.add('pk-open');
    requestAnimationFrame(function () { ov.classList.add('in'); });
    ['s', 'c'].forEach(function (x) { words[x].setAttribute('aria-expanded', x === w ? 'true' : 'false'); });
    if (w === 'c' && window.matchMedia('(min-width: 761px)').matches) search.focus();
    else (chips.querySelector('[aria-selected="true"]') || chips.querySelector('.chip')).focus();
  }
  function close() {
    if (!openW) return;
    openW = null; ov.classList.remove('in');
    document.documentElement.classList.remove('pk-open');
    ['s', 'c'].forEach(function (x) { words[x].setAttribute('aria-expanded', 'false'); });
    setTimeout(function () { if (!openW) ov.hidden = true; }, 250);
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
    resumeLater();
  }
  function choose(v) {
    state[openW] = v;
    if (openW === 's' && state.c !== 'other' && audFor(v).indexOf(state.c) === -1) state.c = 'any';
    render(); close();
  }
  chips.addEventListener('click', function (e) { var b = e.target.closest('.chip'); if (b) choose(b.dataset.v); });
  ov.querySelector('.pk-close').addEventListener('click', close);
  ov.addEventListener('click', function (e) { if (e.target === ov) close(); });
  pkW.s.addEventListener('click', function () { open('s'); });
  pkW.c.addEventListener('click', function () { open('c'); });
  search.addEventListener('input', function () { fillChips(search.value); });
  search.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') { var f = chips.querySelector('.chip'); if (f) { e.preventDefault(); choose(f.dataset.v); } }
  });
  ov.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { e.preventDefault(); close(); return; }
    if (e.key === 'Tab') { // keep focus inside the overlay
      var f = Array.prototype.slice.call(ov.querySelectorAll('button, input:not([hidden])')).filter(function (x) { return x.offsetParent !== null; });
      if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    }
  });
  words.s.addEventListener('click', function () { open('s'); });
  words.c.addEventListener('click', function () { open('c'); });

  // ---- letters flip when a word changes
  function letters(t, text, cls) {
    t.innerHTML = '';
    Array.prototype.forEach.call(text, function (c, i) {
      var sp = document.createElement('span');
      sp.className = 'ch' + (cls ? ' ' + cls : '');
      sp.textContent = c;
      if (cls) sp.style.animationDelay = (i * 22) + 'ms';
      t.appendChild(sp);
    });
    t.setAttribute('aria-label', text);
  }
  function setWord(w, v) {
    var t = words[w].querySelector('.word-t');
    var lab = label(w, v);
    if ((t.getAttribute('aria-label') || t.textContent) === lab) return;
    if (reduce) { t.textContent = lab; t.setAttribute('aria-label', lab); return; }
    var old = t.getAttribute('aria-label') || t.textContent;
    letters(t, old, 'out');
    clearTimeout(t._tm);
    t._tm = setTimeout(function () { letters(t, lab, 'in'); }, 280 + Math.min(old.length, 24) * 22);
  }

  // ---- one photo in the middle; slides right to left
  function has(t, k, v) { return (' ' + t.dataset[k] + ' ').indexOf(' ' + v + ' ') > -1; }
  function match() {
    if (state.s === 'all') return null;
    return tiles.filter(function (t) { return has(t, 's', state.s) && has(t, 'c', state.c); })[0] ||
           tiles.filter(function (t) { return has(t, 'def', state.s); })[0] || hero.querySelector('.sl3-gen');
  }
  function show(nx) {
    if (!nx || nx === cur) return;
    var prev = cur; cur = nx;
    if (prev && !reduce) {
      nx.classList.add('now'); nx.classList.remove('out'); void nx.offsetWidth; nx.classList.remove('now');
      prev.classList.remove('on'); prev.classList.add('out');
      setTimeout(function () { if (prev !== cur) { prev.classList.add('now'); prev.classList.remove('out'); void prev.offsetWidth; prev.classList.remove('now'); } }, 900);
    } else if (prev) prev.classList.remove('on');
    nx.classList.add('on');
    tiles.forEach(function (t) { t.setAttribute('aria-hidden', t === nx ? 'false' : 'true'); });
  }
  function render() {
    setWord('s', state.s); setWord('c', state.c);
    var t = match();
    if (!t) { go(idx); return; }
    show(t);
    var gen = t.classList.contains('sl3-gen');
    capName.textContent = t.dataset.name;
    capDesc.textContent = gen ? (state.c === 'other' ? D.odesc : D.genDesc.replace('{s}', cap1(D.serv[state.s])).replace('{c}', D.sect[state.c] || '')) : t.dataset.desc;
    cap.href = t.getAttribute('href');
    if (gen) t.querySelector('.gen3-s').textContent = cap1(D.serv[state.s]) + ' ' + D.mid + ' ' + (state.c === 'other' || state.c === 'any' ? D.other : D.sect[state.c]);
  }
  function go(i) { idx = (i + D.reel.length) % D.reel.length; state.s = D.reel[idx][0]; state.c = D.reel[idx][1]; render(); }
  function stop() { if (timer) clearInterval(timer); timer = null; }
  function start() { stop(); if (!reduce) timer = setInterval(function () { go(idx + 1); }, 3800); }
  function resumeLater() { if (resumeT) clearTimeout(resumeT); resumeT = setTimeout(function () { if (!openW) start(); }, 9000); }
  document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); else if (!openW) start(); });
  function fitMocks() {
    hero.querySelectorAll('.tl-mock').forEach(function (m) {
      var c = m.firstElementChild; if (!c || !m.clientWidth) return;
      c.style.transform = 'translate(-50%, -50%)';
      var k = Math.min(m.clientWidth * .86 / c.offsetWidth, m.clientHeight * .9 / c.offsetHeight, 1);
      c.style.transform = 'translate(-50%, -50%) scale(' + k.toFixed(3) + ')';
    });
  }
  fitMocks(); window.addEventListener('resize', fitMocks);
  render(); start();
})();

// Maatwerk: quote form opens the mail app with everything filled in; service cards preselect a chip.
(function () {
  'use strict';
  var form = document.getElementById('quoteForm');
  if (!form) return;
  var msg = form.querySelector('.form-msg');
  function pick(v) { var b = form.querySelector('input[name="what"][value="' + v + '"]'); if (b) b.checked = true; }
  document.querySelectorAll('.sv-link[data-want]').forEach(function (a) { a.addEventListener('click', function () { pick(a.dataset.want); }); });
  var want = new URLSearchParams(location.search).get('dienst'); if (want) pick(want.replace(/[^a-z]/g, ''));
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (form.website.value) return;
    var name = form.name.value.trim(), email = form.email.value.trim(), text = form.message.value.trim();
    if (!name || !email || !text || !form.phone.value.trim() || form.phone.value.replace(/\D/g, '').length < 9 || !form.email.checkValidity()) { msg.className = 'form-msg err'; msg.textContent = form.dataset.err; return; }
    var what = Array.prototype.map.call(form.querySelectorAll('input[name="what"]:checked'), function (c) { return c.dataset.label; });
    var lines = [text, '', '---'];
    if (what.length) lines.push(what.join(', '));
    [['business'], ['branche'], ['site'], ['when'], ['budget']].forEach(function (k) { var v = form[k[0]].value.trim(); if (v) lines.push(form.querySelector('label[for="' + form[k[0]].id + '"]').textContent + ': ' + v); });
    lines.push(name, email); if (form.phone.value.trim()) lines.push(form.phone.value.trim());
    var subject = form.dataset.subject + (what.length ? ': ' + what.join(', ') : '');
    msg.className = 'form-msg ok'; msg.textContent = form.dataset.ok;
    window.location.href = 'mailto:info@oneplume.nl?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
  });
})();

// Stamp card stage: fan the cards out once it scrolls into view.
(function () {
  'use strict';
  var st = document.getElementById('stage');
  if (!st) return;
  if (!('IntersectionObserver' in window)) { st.classList.add('open'); return; }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { setTimeout(function () { st.classList.add('open'); }, 250); io.disconnect(); } });
  }, { threshold: 0.45 });
  io.observe(st);
})();

// Telefoon: meet kop en klantenband zodat de hero precies het eerste scherm vult.
(function () {
  var hero = document.querySelector('.hero4'); if (!hero) return;
  function fit() {
    var h = document.querySelector('header'), b = document.querySelector('.band');
    if (h) hero.style.setProperty('--hdr-h', h.offsetHeight + 'px');
    if (b) hero.style.setProperty('--band-h', b.offsetHeight + 'px');
  }
  fit(); window.addEventListener('resize', fit);
})();
