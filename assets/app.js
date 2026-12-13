// OPT KURTKI — тестова версія: анімації та інтерактив без бекенду
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Шапка: прозора → скляна при прокрутці
  var hdr = $('#hdr');
  var onScroll = function () { if (hdr) hdr.classList.toggle('scrolled', window.scrollY > 30); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Поява блоків при прокрутці
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    $$('[data-r]').forEach(function (el) { io.observe(el); });
  } else { $$('[data-r]').forEach(function (el) { el.classList.add('in'); }); }

  // Лічильники
  var counted = false;
  var countUp = function () {
    if (counted) return; counted = true;
    $$('[data-count]').forEach(function (el) {
      var end = +el.dataset.count, suf = el.dataset.suf || '', t0 = null;
      if (reduce) { el.textContent = end + suf; return; }
      var step = function (t) { if (!t0) t0 = t; var p = Math.min((t - t0) / 1400, 1); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + suf; if (p < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    });
  };
  var meta = $('.hero-meta');
  if (meta && 'IntersectionObserver' in window) { new IntersectionObserver(function (e) { if (e[0].isIntersecting) countUp(); }).observe(meta); } else countUp();

  // Паралакс фото в hero
  var par = $$('[data-par]');
  if (par.length && !reduce && window.innerWidth > 980) {
    var tick = false;
    window.addEventListener('scroll', function () {
      if (tick) return; tick = true;
      requestAnimationFrame(function () {
        var y = window.scrollY;
        par.forEach(function (f) { var k = +f.dataset.par; var base = getComputedStyle(f).getPropertyValue('--rot') || ''; f.style.translate = '0 ' + (-y * k) + 'px'; });
        tick = false;
      });
    }, { passive: true });
  }

  // Карусель новинок
  var rail = $('#rail');
  $$('[data-rail]').forEach(function (b) {
    b.addEventListener('click', function () { rail.scrollBy({ left: +b.dataset.rail * rail.clientWidth * 0.8, behavior: 'smooth' }); });
  });

  // Форма заявки (поки без сервера — лист менеджеру)
  var form = $('#leadForm');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(form);
    var body = encodeURIComponent('Запит оптового прайсу\nІм\'я: ' + d.get('name') + '\nТелефон: ' + d.get('phone') + '\nКуди надіслати: ' + d.get('via'));
    $('#leadOk').style.display = 'block';
    window.location.href = 'mailto:opt.kurtki.khm@gmail.com?subject=' + encodeURIComponent('Оптовий прайс') + '&body=' + body;
  });

  // Галерея товару
  var big = $('#bigImg');
  $$('.thumbs button').forEach(function (b) {
    b.addEventListener('click', function () {
      big.src = b.dataset.src;
      $$('.thumbs button').forEach(function (x) { x.classList.remove('on'); }); b.classList.add('on');
    });
  });
  ['color', 'size'].forEach(function (k) {
    var items = $$('[data-pick="' + k + '"]');
    items.forEach(function (b) { b.addEventListener('click', function () { items.forEach(function (x) { x.classList.remove('on'); }); b.classList.add('on'); }); });
  });

  // Каталог: фільтри-чипи + сортування
  var grid = $('#grid');
  if (grid && $('#sort')) {
    var cards = $$('.pc', grid);
    var state = { g: new URLSearchParams(location.search).get('g') || '', typ: '', brand: '' };
    var price = function (c) { return parseInt($('.pr b', c).textContent.replace(/\D/g, ''), 10); };
    var sync = function () {
      $$('.chip[data-f]').forEach(function (c) { c.classList.toggle('on', state[c.dataset.f] === c.dataset.v); });
      var s = $('#sort').value, list = cards.slice(), n = 0;
      if (s === 'asc') list.sort(function (a, b) { return price(a) - price(b); });
      if (s === 'desc') list.sort(function (a, b) { return price(b) - price(a); });
      list.forEach(function (c) {
        var ok = (!state.g || c.dataset.g === state.g) && (!state.typ || c.dataset.typ === state.typ) && (!state.brand || c.dataset.brand === state.brand);
        c.style.display = ok ? '' : 'none'; if (ok) n++; grid.appendChild(c);
      });
      $('#count').textContent = n + ' з ' + cards.length;
    };
    $$('.chip[data-f]').forEach(function (c) { c.addEventListener('click', function () { state[c.dataset.f] = c.dataset.v; sync(); }); });
    $('#sort').addEventListener('change', sync);
    sync();
  }
})();
