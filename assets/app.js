// Тестова версія OPT KURTKI: дрібна інтерактивність без бекенду.
(function () {
  // Форма заявки: поки без сервера — відкриває лист менеджеру з даними.
  var form = document.getElementById('leadForm');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var body = 'Запит оптового прайсу%0AІм\'я: ' + encodeURIComponent(d.get('name')) +
        '%0AТелефон: ' + encodeURIComponent(d.get('phone')) + '%0AКуди надіслати: ' + encodeURIComponent(d.get('via'));
      document.getElementById('leadOk').style.display = 'block';
      window.location.href = 'mailto:opt.kurtki.khm@gmail.com?subject=' + encodeURIComponent('Оптовий прайс') + '&body=' + body;
    });
  }

  // Галерея на сторінці товару
  var big = document.getElementById('bigImg');
  document.querySelectorAll('.thumbs button').forEach(function (b) {
    b.addEventListener('click', function () {
      big.src = b.dataset.src;
      document.querySelectorAll('.thumbs button').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
    });
  });

  // Вибір кольору / розміру
  ['color', 'size'].forEach(function (k) {
    var items = document.querySelectorAll('[data-pick="' + k + '"]');
    items.forEach(function (b) {
      b.addEventListener('click', function () {
        items.forEach(function (x) { x.classList.remove('on'); });
        b.classList.add('on');
      });
    });
  });
  document.querySelectorAll('aside .chip').forEach(function (b) {
    b.addEventListener('click', function () { b.classList.toggle('on'); });
  });

  // Каталог: фільтр за статтю і брендом + сортування
  var grid = document.getElementById('grid');
  if (grid) {
    var cards = Array.prototype.slice.call(grid.children);
    var price = function (c) { return parseInt(c.querySelector('.pr b').textContent.replace(/\D/g, ''), 10); };
    var g0 = new URLSearchParams(location.search).get('g');
    if (g0) { var cb = document.querySelector('input[name="g"][value="' + g0 + '"]'); if (cb) cb.checked = true; }
    var apply = function () {
      var gs = Array.from(document.querySelectorAll('input[name="g"]:checked')).map(function (i) { return i.value; });
      var bs = Array.from(document.querySelectorAll('input[name="brand"]:checked')).map(function (i) { return i.value; });
      var sort = document.getElementById('sort').value;
      var list = cards.slice();
      if (sort === 'asc') list.sort(function (a, b) { return price(a) - price(b); });
      if (sort === 'desc') list.sort(function (a, b) { return price(b) - price(a); });
      var n = 0;
      list.forEach(function (c) {
        var ok = (!gs.length || gs.indexOf(c.dataset.g) > -1) && (!bs.length || bs.indexOf(c.dataset.brand) > -1);
        c.style.display = ok ? '' : 'none';
        if (ok) n++;
        grid.appendChild(c);
      });
      document.getElementById('count').textContent = 'Показано ' + n + ' з ' + cards.length + ' (тестова вибірка)';
    };
    document.querySelectorAll('aside input, #sort').forEach(function (i) { i.addEventListener('change', apply); });
    apply();
  }
})();
