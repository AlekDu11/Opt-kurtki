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

  // Форма заявки: спершу в Telegram менеджерам через /api/lead, якщо не вийшло — лист на пошту
  var form = $('#leadForm');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(form), btn = $('button[type=submit]', form);
    var data = { name: d.get('name'), phone: d.get('phone'), via: d.get('via'), page: location.pathname };
    btn.disabled = true;
    fetch('/api/lead', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { if (!r.ok) throw 0; $('#leadOk').style.display = 'block'; form.reset(); })
      .catch(function () {
        $('#leadOk').style.display = 'block';
        var body = encodeURIComponent('Запит оптового прайсу\nІм\'я: ' + data.name + '\nТелефон: ' + data.phone + '\nКуди надіслати: ' + data.via);
        window.location.href = 'mailto:opt.kurtki.khm@gmail.com?subject=' + encodeURIComponent('Оптовий прайс') + '&body=' + body;
      })
      .finally(function () { btn.disabled = false; });
  });

  // ШІ-консультант
  var ai = $('#ai');
  if (ai) {
    var msgs = [], products = null, box = $('#aiMsgs'), inp = $('#aiInput');
    fetch('assets/products.json').then(function (r) { return r.json(); }).then(function (j) { products = j; }).catch(function () {});
    var add = function (cls, text) { var el = document.createElement('div'); el.className = 'msg ' + cls; el.textContent = text; box.appendChild(el); box.scrollTop = box.scrollHeight; return el; };
    var cards = function (codes) {
      if (!products || !codes || !codes.length) return;
      var wrap = document.createElement('div'); wrap.className = 'ai-p';
      codes.forEach(function (c) {
        var p = products[c]; if (!p) return;
        var a = document.createElement('a'); a.href = p.url; a.target = '_blank'; a.rel = 'noopener';
        var img = document.createElement('img'); img.src = p.img; img.alt = p.t; img.loading = 'lazy';
        var sp = document.createElement('span'); sp.textContent = p.t;
        var b = document.createElement('b'); b.textContent = p.p + ' ₴'; sp.appendChild(b);
        a.appendChild(img); a.appendChild(sp); wrap.appendChild(a);
      });
      box.appendChild(wrap); box.scrollTop = box.scrollHeight;
    };
    var ask = function (q) {
      q = (q || '').trim(); if (!q) return;
      $('#aiQuick').style.display = 'none';
      add('me', q); msgs.push({ me: true, text: q });
      var t = add('bot typing', 'Друкую…');
      fetch('/api/assistant', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ messages: msgs }) })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (x) {
          t.remove();
          if (!x.ok) throw x.j;
          add('bot', x.j.text); msgs.push({ me: false, text: x.j.text }); cards(x.j.codes);
        })
        .catch(function () { t.remove(); add('bot', 'Зараз не можу відповісти 🙈 Напишіть нам у Telegram @DROBOTSKA або залиште телефон у формі «Отримати оптовий прайс» — менеджер усе підкаже.'); });
    };
    $('#aiOpen').addEventListener('click', function () { ai.hidden = false; $('.float').style.display = 'none'; setTimeout(function () { inp.focus(); }, 50); });
    $('#aiClose').addEventListener('click', function () { ai.hidden = true; $('.float').style.display = ''; });
    $('#aiForm').addEventListener('submit', function (e) { e.preventDefault(); ask(inp.value); inp.value = ''; });
    $$('#aiQuick button').forEach(function (b) { b.addEventListener('click', function () { ask(b.textContent); }); });
  }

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
