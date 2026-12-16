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
