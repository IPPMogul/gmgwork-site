// Founders page motion: typed prompt, plan pages, counting stats.
// Without JS or with reduced motion, everything shows in its final state.
(function () {
  [].forEach.call(document.querySelectorAll('.compare-box'), function (box) {
    var input = box.querySelector('input'), grip = document.createElement('div');
    var set = function (v) { box.style.setProperty('--cut', v + '%'); input.value = v; };
    grip.className = 'grip'; box.appendChild(grip);
    input.addEventListener('input', function () { set(this.value); });
    grip.addEventListener('pointerdown', function (e) { grip.setPointerCapture(e.pointerId); e.preventDefault(); });
    grip.addEventListener('pointermove', function (e) {
      if (!grip.hasPointerCapture(e.pointerId)) return;
      var r = box.getBoundingClientRect();
      set(Math.min(100, Math.max(0, (e.clientX - r.left) / r.width * 100)));
    });
  });

  var cards = document.querySelectorAll('.choices li[data-demo]'), panels = document.querySelectorAll('.viewer .compare');
  var pick = function (id, scroll) {
    [].forEach.call(panels, function (p) { p.hidden = p.dataset.skill !== id; });
    [].forEach.call(cards, function (c) { c.setAttribute('aria-pressed', c.dataset.demo === id); });
    if (scroll && matchMedia('(max-width:900px)').matches) document.querySelector('.viewer').scrollIntoView({ block: 'start' });
  };
  [].forEach.call(cards, function (card) {
    var id = card.dataset.demo;
    card.tabIndex = 0; card.setAttribute('role', 'button');
    card.addEventListener('click', function () { pick(id, true); });
    card.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(id, true); } });
  });
  if (cards.length) pick(cards[0].dataset.demo, false);


  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;

  function onView(el, fn, threshold) {
    var io = new IntersectionObserver(function (entries) {
      if (entries[0].isIntersecting) { io.disconnect(); fn(); }
    }, { threshold: threshold });
    io.observe(el);
  }

  var fan = document.querySelector('.plan-pages');
  if (fan) {
    fan.classList.add('wait');
    onView(fan, function () { fan.classList.remove('wait'); }, 0.2);
  }

  var demo = document.querySelector('.demo'), you = demo && demo.querySelector('.you');
  if (you) {
    var text = you.textContent, rest = [].slice.call(demo.children, 1);
    var typed = document.createElement('span'), hidden = document.createElement('span');
    var sr = document.createElement('span');
    sr.className = 'sr-only'; sr.textContent = text;
    typed.setAttribute('aria-hidden', 'true'); hidden.setAttribute('aria-hidden', 'true');
    hidden.style.visibility = 'hidden'; hidden.textContent = text;   // reserves the final height
    you.textContent = ''; you.append(sr, typed, hidden);
    rest.forEach(function (el) { el.classList.add('wait'); });
    onView(demo, function () {
      var i = 0;
      you.classList.add('typing');
      var timer = setInterval(function () {
        i += 1;
        typed.textContent = text.slice(0, i); hidden.textContent = text.slice(i);
        if (i < text.length) return;
        clearInterval(timer); you.classList.remove('typing');
        rest.forEach(function (el, n) { setTimeout(function () { el.classList.remove('wait'); }, 250 + n * 450); });
      }, 28);
    }, 0.3);
  }

  [].forEach.call(document.querySelectorAll('.stats b'), function (b) {
    var full = b.textContent, match = full.match(/\d+/);
    if (!match) return;
    var end = +match[0];
    onView(b, function () {
      var start = null;
      requestAnimationFrame(function step(now) {
        if (start === null) start = now;
        var p = Math.min(1, (now - start) / 1100);
        b.textContent = full.replace(match[0], Math.round(end * (1 - Math.pow(1 - p, 3))));
        if (p < 1) requestAnimationFrame(step);
      });
    }, 0.8);
  });
})();
