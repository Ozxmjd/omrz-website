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

// Hero: "Wij maken [x] voor [y]." Rotates through real work; both words can be chosen.
(function () {
  'use strict';
  var reel = document.getElementById('reel');
  if (!reel) return;
  var D = JSON.parse(document.getElementById('reelData').textContent);
  var imgs = reel.querySelectorAll('.reel-img');
  var credit = document.getElementById('reelCredit');
  var playBtn = document.getElementById('reelPlay');
  var words = { s: reel.querySelector('.word[data-pick="s"]'), c: reel.querySelector('.word[data-pick="c"]') };
  var menus = { s: reel.querySelector('.menu[data-pick="s"]'), c: reel.querySelector('.menu[data-pick="c"]') };
  var state = { s: D.reel[0][0], c: D.reel[0][1] };
  var idx = 0, timer = null, playing = !window.matchMedia('(prefers-reduced-motion: reduce)').matches, front = 0;

  function photoFor(s, c) { return D.pair[s + '|' + c] || D.sector[c] || null; }

  function setWord(which, value) {
    var t = words[which].querySelector('.word-t');
    var label = which === 's' ? D.serv[value] : D.sect[value];
    if (t.textContent === label) return;
    t.classList.add('leave');
    setTimeout(function () {
      t.textContent = label;
      t.classList.remove('leave'); t.classList.add('enter');
      void t.offsetWidth;
      t.classList.remove('enter');
    }, 260);
    menus[which].querySelectorAll('li').forEach(function (li) { li.setAttribute('aria-selected', li.dataset.v === value ? 'true' : 'false'); });
  }

  function render() {
    setWord('s', state.s); setWord('c', state.c);
    var p = photoFor(state.s, state.c);
    if (p) {
      var cur = imgs[front], nxt = imgs[1 - front];
      if (cur.getAttribute('src') !== p.src) {
        nxt.src = p.src;
        var swap = function () { nxt.classList.add('on'); cur.classList.remove('on'); front = 1 - front; };
        if (nxt.complete) swap(); else nxt.onload = swap;
      }
      reel.dataset.style = 'photo';
      credit.textContent = p.client + (p.city ? ' · ' + p.city : '');
      credit.href = p.href; credit.hidden = false;
    } else {
      imgs.forEach(function (i) { i.classList.remove('on'); });
      reel.dataset.style = D.style[state.s] || 'ink';
      credit.hidden = true;
    }
  }

  function step() { idx = (idx + 1) % D.reel.length; state.s = D.reel[idx][0]; state.c = D.reel[idx][1]; render(); }
  function start() { stop(); timer = setInterval(step, 4200); playing = true; playBtn.innerHTML = '<span class="ico-pause"></span>'; playBtn.setAttribute('aria-label', D.pause); }
  function stop() { if (timer) clearInterval(timer); timer = null; }
  function pause() { stop(); playing = false; playBtn.innerHTML = '<span class="ico-play"></span>'; playBtn.setAttribute('aria-label', D.play); }
  playBtn.addEventListener('click', function () { if (timer) pause(); else start(); });

  function close(which) { menus[which].hidden = true; words[which].setAttribute('aria-expanded', 'false'); }
  function open(which) {
    close(which === 's' ? 'c' : 's');
    pause();
    menus[which].hidden = false; words[which].setAttribute('aria-expanded', 'true');
    var sel = menus[which].querySelector('[aria-selected="true"]');
    menus[which].querySelectorAll('li').forEach(function (li) { li.tabIndex = -1; });
    (sel || menus[which].querySelector('li')).tabIndex = 0;
    (sel || menus[which].querySelector('li')).focus();
  }
  ['s', 'c'].forEach(function (w) {
    words[w].addEventListener('click', function (e) { e.stopPropagation(); if (menus[w].hidden) open(w); else close(w); });
    menus[w].addEventListener('click', function (e) {
      var li = e.target.closest('li'); if (!li) return;
      state[w] = li.dataset.v; close(w); render(); words[w].focus();
    });
    menus[w].addEventListener('keydown', function (e) {
      var items = Array.prototype.slice.call(menus[w].querySelectorAll('li'));
      var i = items.indexOf(document.activeElement);
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault(); var n = items[(i + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length];
        items.forEach(function (x) { x.tabIndex = -1; }); n.tabIndex = 0; n.focus();
      } else if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); document.activeElement.click(); }
      else if (e.key === 'Escape') { close(w); words[w].focus(); }
    });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.pick')) { close('s'); close('c'); } });

  // preload the real photos
  Object.keys(D.sector).concat(Object.keys(D.pair)).forEach(function (k) { var p = D.sector[k] || D.pair[k]; var i = new Image(); i.src = p.src; });
  render();
  if (playing) start(); else pause();
})();
