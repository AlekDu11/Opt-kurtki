"""Генерує статичні сторінки тестової версії сайту OPT KURTKI.
Запуск: python3 build.py  (створює *.html у корені репозиторію)
"""
U = 'https://www.opt-kurtki.com/wp-content/uploads/'
S = 'https://www.opt-kurtki.com/product/'

PRODUCTS = [
    # (стать, бренд, назва, ціна, фото, slug, бейдж)
    ('m', 'CITY CLASS', 'Чоловіча куртка CITY CLASS 259116', '5 999', '2026/08/img_5443-700x1050.jpg', 'cholovicha-kurtka-city-class-259116', 'Хіт'),
    ('w', 'ZLYA', 'Жіноча еко-шуба ZLYA 8716', '6 299', '2026/08/img_5640-700x1050.jpg', 'zhinocha-eko-shuba-zlya', 'Новинка'),
    ('m', 'SHARK FORCE', 'Чоловіча куртка SHARK FORCE 1125', '8 299', '2026/08/img_5423-700x1050.jpg', 'cholovicha-kurtka-shark-force-1125', ''),
    ('w', 'ZLYA', 'Жіноча куртка ZLYA 2031', '4 999', '2026/08/img_5634-700x1050.jpg', 'zhinocha-kurtka-zlya-2031', ''),
    ('m', 'INDACO', 'Чоловіча куртка INDACO 1581', '5 999', '2026/08/img_5473-700x1050.jpg', 'cholovicha-kurtka-indaco-1581', ''),
    ('w', 'ZLYA', 'Жіноча еко-шуба ZLYA 8753-1', '6 199', '2026/08/img_5649-700x1050.jpg', 'zhinocha-eko-shuba-zlya-8753-1', ''),
    ('m', 'CITY CLASS', 'Чоловіча куртка CITY CLASS 2196733', '7 199', '2026/08/img_5432-700x1050.jpg', 'cholovicha-kurtka-city-class-2196733', ''),
    ('w', 'ZLYA', 'Жіноча еко-шуба ZLYA 8753', '5 999', '2026/08/img_5659-700x1050.jpg', 'zhinocha-eko-shuba-zlya-8753', ''),
    ('m', 'SHARK FORCE', 'Чоловіча куртка SHARK FORCE 1289', '8 799', '2026/08/img_5409-700x1050.jpg', 'cholovicha-kurtka-shark-force-1289', ''),
    ('m', 'SHARK FORCE', 'Чоловіча куртка SHARK FORCE 401', '8 999', '2026/08/img_5394-700x1050.jpg', 'cholovicha-kurtka-shark-force-401', ''),
    ('m', 'INDACO', 'Чоловіча куртка INDACO 1191', '5 600', '2026/08/img_5502-700x1050.jpg', 'cholovicha-kurtka-indaco-1191', ''),
    ('m', 'CITY CLASS', 'Чоловіча куртка CITY CLASS 23068', '5 899', '2026/08/img_5532-1-700x1050.jpg', 'cholovicha-kurtka-city-class-23068', ''),
]
BRANDS = ['TOWMY', 'VIVILONA', 'QARLEVAR', 'VIVACANA', 'CORBONA', 'ZERO FROZEN', 'SNOW OWL', 'ZLYA', 'INDACO', 'ASTRID', 'CITY CLASS', 'OLANMEAR', 'SHARK FORCE', 'MALIDINU']
TG = 'https://t.me/DROBOTSKA'
VB = 'viber://chat?number=380970165265'
IG = 'https://www.instagram.com/opt_kurtki.ukraine/'
TT = 'https://vm.tiktok.com/ZMRJskhnw/'
FB = 'https://www.facebook.com/Opt-Kurtkicom-177451487693653'

ICON_TG = '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.9 4.3 18.7 19.4c-.2 1.1-.9 1.3-1.8.8l-4.9-3.6-2.4 2.3c-.3.3-.5.5-1 .5l.4-5 9.1-8.2c.4-.4-.1-.6-.6-.2L6.2 13 1.4 11.5c-1-.3-1-1 .2-1.5L20.5 2.9c.9-.3 1.6.2 1.4 1.4z"/></svg>'
ICON_VB = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'


def head(title, desc, active):
    nav = [('index.html', 'Головна'), ('catalog.html', 'Каталог'), ('delivery.html', 'Оплата, доставка й опт'), ('about.html', 'Про нас і контакти')]
    links = ''.join(f'<a href="{h}"{" class=\"on\"" if h == active else ""}>{t}</a>' for h, t in nav)
    return f'''<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{U}2026/08/img_5443-700x1050.jpg">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Manrope:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
<header class="hdr">
<div class="wrap">
<a href="index.html" class="logo">OPT<span>·</span>KURTKI</a>
<nav class="nav" id="nav">{links}</nav>
<div class="hdr-r">
<span class="lang muted" style="color:#A8A49C;font-size:14px">UA · RU</span>
<a class="tel" href="tel:+380970165265">+38 (097) 016-52-65</a>
<a href="index.html#price" class="btn btn-accent btn-sm">Оптовий прайс</a>
<button class="burger" aria-label="Меню" onclick="document.getElementById('nav').classList.toggle('open')"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
</div>
</div>
</header>
'''


FOOT = f'''<footer class="ftr">
<div class="wrap">
<div class="cols">
<div><a href="index.html" class="logo" style="font-size:20px">OPT<span>·</span>KURTKI</a><span style="color:#A8A49C">Куртки та пуховики оптом і в роздріб. Хмельницький речовий ринок.</span></div>
<div><strong>Телефони</strong><a href="tel:+380970165265">+38 (097) 016-52-65</a><a href="tel:+380679397843">+38 (067) 939-78-43</a><span style="color:#A8A49C">Пн–Нд 8:00–20:00</span></div>
<div><strong>Пишіть нам</strong><a href="mailto:opt.kurtki.khm@gmail.com">opt.kurtki.khm@gmail.com</a><a href="{TG}">Telegram</a><a href="{VB}">Viber</a></div>
<div><strong>Соцмережі</strong><a href="{IG}">Instagram</a><a href="{TT}">TikTok</a><a href="{FB}">Facebook</a></div>
</div>
<div class="copy">© 2026 OPT KURTKI · тестова версія редизайну</div>
</div>
</footer>
<div class="float"><a class="tg" href="{TG}" aria-label="Написати в Telegram">{ICON_TG}</a><a class="vb" href="{VB}" aria-label="Написати у Viber">{ICON_VB}</a></div>
<script src="assets/app.js"></script>
</body>
</html>
'''


def crumbs(*items):
    return '<div class="crumbs"><a href="index.html">Головна</a>' + ''.join(f'<span>/</span>{i}' for i in items) + '</div>'


def card(p, href='product.html'):
    g, brand, name, price, img, slug, badge = p
    b = f'<span class="badge">{badge}</span>' if badge else ''
    return f'''<a class="pc" href="{href}" data-g="{g}" data-brand="{brand}"><div class="ph"><img src="{U}{img}" alt="{name}" loading="lazy" width="700" height="1050">{b}</div><div class="br">{brand}</div><div class="nm">{name}</div><div class="pr"><b>{price} ₴</b><span>опт від [ЦІНА] ₴</span></div></a>'''


def write(fn, html):
    open(fn, 'w', encoding='utf-8').write(html)


PRICE_FORM = '''<section class="cta" id="price">
<div class="wrap">
<div style="flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:16px">
<h2 class="h2" style="color:#fff">Отримайте оптовий прайс за 15 хвилин</h2>
<p style="margin:0;font-size:18px;color:#FFE7D6">Залиште телефон — менеджер надішле прайс і наявність у зручний месенджер.</p>
<div class="row"><a href="%s" class="btn" style="background:#fff;color:#15171C">Написати в Telegram</a><a href="%s" class="btn btn-ghost" style="border-color:#FFD2B8">Написати у Viber</a></div>
</div>
<form id="leadForm">
<label class="f">Ваше ім'я<input name="name" type="text" placeholder="Олена" required></label>
<label class="f">Телефон<input name="phone" type="tel" placeholder="+38 (0__) ___-__-__" required></label>
<label class="f">Куди надіслати прайс<select name="via"><option>Telegram</option><option>Viber</option><option>Дзвінок</option></select></label>
<button class="btn btn-dark" type="submit">Отримати прайс</button>
<div class="ok" id="leadOk">Дякуємо! Менеджер зв'яжеться з вами найближчим часом.</div>
</form>
</div>
</section>''' % (TG, VB)

# ---------------- index
home_cards = ''.join(card(p) for p in PRODUCTS[:8])
brands = ''.join(f'<a href="catalog.html">{b}</a>' for b in BRANDS)
index = head('Куртки та пуховики оптом і в роздріб — OPT KURTKI, Хмельницький',
             'Куртки та пуховики оптом і в роздріб. 15 років на ринку, магазин на Хмельницькому ринку, доставка Новою Поштою. Оптовий прайс — у Telegram.', 'index.html') + f'''
<main>
<section class="hero">
<div class="wrap">
<div class="hero-txt">
<span class="pill">Сезон зима 2026/27 · нові поставки</span>
<h1>Куртки та пуховики оптом з Хмельницького</h1>
<p>Понад 200 моделей від 14 брендів — від демісезону до пуховиків, розміри від XS до 70. Оптові ціни для магазинів, відправка Новою Поштою за 1–2 дні.</p>
<div class="row"><a href="#price" class="btn btn-accent">Отримати оптовий прайс</a><a href="catalog.html" class="btn btn-ghost">Купити в роздріб</a></div>
<div class="stats"><div><b>15 років</b><span>на ринку верхнього одягу</span></div><div><b>200+</b><span>моделей у наявності</span></div><div><b>100%</b><span>речей перевіряємо на брак</span></div></div>
</div>
<div class="hero-img"><img src="{U}2025/06/5353066922578671256-1.png" alt="Модель у зимовій куртці OPT KURTKI" width="800" height="1000"></div>
</div>
</section>

<section class="section" id="opt" style="padding-bottom:40px">
<div class="wrap" style="display:flex;flex-direction:column;gap:32px">
<div class="row between"><h2 class="h2">Умови для оптовиків</h2><p class="muted" style="margin:0;max-width:420px">Працюємо з магазинами, ринковими точками та інтернет-продавцями.</p></div>
<div class="grid g-auto">
<div class="card term"><div class="k">Мінімальне замовлення</div><div class="v">від [X] шт.</div><p>Можна змішувати моделі та бренди в одному замовленні.</p></div>
<div class="card term"><div class="k">Розміри</div><div class="v">XS–6XL, 42–70</div><p>Повні ростовки або поштучно — під ваш асортимент.</p></div>
<div class="card term"><div class="k">Оплата</div><div class="v">Карта або передоплата</div><p>Готівкою — у нашому магазині на Хмельницькому речовому ринку.</p></div>
<div class="card term"><div class="k">Доставка</div><div class="v">1–2 дні</div><p>Нова Пошта по всій Україні або самовивіз. Передоплата 300 ₴ входить у вартість.</p></div>
</div>
</div>
</section>

<section class="section" style="padding-top:40px">
<div class="wrap" style="display:flex;flex-direction:column;gap:32px">
<div class="row between"><h2 class="h2">Новинки сезону</h2>
<div class="row" style="gap:8px"><a href="catalog.html?g=m" class="btn btn-dark btn-sm">Чоловікам · 71</a><a href="catalog.html?g=w" class="btn btn-line btn-sm">Жінкам · 133</a><a href="catalog.html" class="btn btn-line btn-sm">Весь каталог →</a></div></div>
<div class="grid g-prod">{home_cards}</div>
</div>
</section>

<section style="padding:0 0 72px">
<div class="wrap" style="display:flex;flex-direction:column;gap:20px">
<div style="font-size:14px;font-weight:700;color:var(--muted);letter-spacing:1px">14 БРЕНДІВ В АСОРТИМЕНТІ</div>
<div class="brands">{brands}</div>
</div>
</section>

<section class="section" style="background:#fff">
<div class="wrap" style="display:flex;flex-direction:column;gap:32px">
<h2 class="h2">Як замовити оптом</h2>
<ol class="steps grid g-auto" style="gap:24px">
<li><span class="n">01</span><strong style="font-size:19px">Залиште заявку</strong><p>Через форму, Telegram або Viber.</p></li>
<li><span class="n">02</span><strong style="font-size:19px">Отримайте прайс</strong><p>Менеджер надішле актуальні оптові ціни та наявність.</p></li>
<li><span class="n">03</span><strong style="font-size:19px">Зберіть замовлення</strong><p>Підберемо моделі й розміри під ваш магазин.</p></li>
<li><span class="n">04</span><strong style="font-size:19px">Отримайте посилку</strong><p>Відправимо Новою Поштою в будь-яке місто України.</p></li>
</ol>
</div>
</section>

<section class="section">
<div class="wrap" style="display:flex;flex-wrap:wrap;gap:48px;align-items:center">
<div style="flex:1 1 420px;aspect-ratio:4/3;border-radius:28px;overflow:hidden;background:var(--line)"><img src="{U}2026/08/img_5444-700x1050.jpg" alt="Куртка CITY CLASS" style="width:100%;height:100%;object-fit:cover" loading="lazy"></div>
<div style="flex:1 1 460px;min-width:0;display:flex;flex-direction:column;gap:20px">
<h2 class="h2">Чому з нами працюють</h2>
<ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:16px;font-size:17px">
<li><strong>Перевірені постачальники.</strong> Якісні матеріали та фурнітура, кожну річ перевіряємо перед відправкою.</li>
<li><strong>Власний магазин.</strong> Можна приїхати на Хмельницький речовий ринок і побачити товар наживо.</li>
<li><strong>Новинки кожні 2–3 місяці.</strong> Модні фасони та кольори сезону.</li>
<li><strong>Повернення коштів</strong>, якщо товар не відповідає опису на сайті.</li>
</ul>
<div class="card dark"><div style="color:#E7E5E0">«[Відгук оптового клієнта: місто, тип магазину, скільки часу працюєте разом]»</div><div style="font-size:14px;color:#A8A49C;margin-top:12px">[Ім'я, магазин, місто]</div></div>
</div>
</div>
</section>

{PRICE_FORM}

<section class="section" id="faq">
<div class="wrap" style="display:flex;flex-direction:column;gap:16px;max-width:880px">
<h2 class="h2" style="margin-bottom:8px">Часті запитання</h2>
<details class="card" open><summary>Як оплатити замовлення?</summary><p>Онлайн — банківською карткою, повністю або передоплатою 300 ₴. Готівкою — у нашому магазині на Хмельницькому речовому ринку.</p></details>
<details class="card"><summary>Як відбувається доставка?</summary><p>Новою Поштою по всій Україні за 1–2 дні з моменту передоплати, або самовивіз з ринку.</p></details>
<details class="card"><summary>Чи є знижки на опт?</summary><p>Так, оптові партії мають окремі ціни. Роздрібним покупцям — регулярні розпродажі.</p></details>
<details class="card"><summary>Чи є гарантія якості?</summary><p>Кожну річ перевіряємо на брак. Якщо товар не відповідає опису — повертаємо кошти.</p></details>
</div>
</section>
</main>
''' + FOOT
write('index.html', index)

# ---------------- catalog
def fg(title, name, opts):
    o = ''.join(f'<label><input type="checkbox" name="{name}" value="{v}">{t} <em>{c}</em></label>' for v, t, c in opts)
    return f'<div class="fg"><strong style="margin-bottom:4px">{title}</strong>{o}</div>'

filters = (fg('Стать', 'g', [('w', 'Жіноча', 133), ('m', 'Чоловіча', 71)]) +
           fg('Бренд', 'brand', [('CITY CLASS', 'CITY CLASS', 7), ('SHARK FORCE', 'SHARK FORCE', 6), ('INDACO', 'INDACO', 10), ('ZLYA', 'ZLYA', 11)]) +
           fg('Тип куртки', 't', [('', 'Зимові', 177), ('', 'Пальто', 18), ('', 'Пуховики', 16), ('', 'Демісезонні', 11), ('', 'Єврозима', 8)]) +
           fg('Наповнювач', 'f', [('', 'Біо пух', 156), ('', 'Пух', 26), ('', 'Пух/Перо', 12), ('', 'Верблюжа вовна', 5)]))
sizes = ''.join(f'<button class="chip" type="button">{s}</button>' for s in ['S', 'M', 'L', 'XL', 'XXL', '3XL', '46', '48', '50', '52', '54', '56'])
cat_cards = ''.join(card(p) for p in PRODUCTS)
catalog = head('Каталог курток і пуховиків — OPT KURTKI', 'Понад 200 моделей жіночих і чоловічих курток, пуховиків і пальт від 14 брендів. Опт і роздріб, доставка Новою Поштою.', 'catalog.html') + f'''
<main class="section" style="padding-top:32px">
<div class="wrap" style="display:flex;flex-direction:column;gap:24px">
{crumbs('Каталог')}
<div class="row between"><h1 class="h2" style="font-size:44px">Каталог курток</h1><span class="muted">204 моделі · 14 брендів</span></div>
<div class="optbar"><div><strong style="font-size:18px">Ви магазин чи оптовий покупець?</strong><div style="color:#D4D1CB">Отримайте прайс з оптовими цінами на весь каталог.</div></div><a href="index.html#price" class="btn btn-accent">Отримати оптовий прайс</a></div>
<div class="cat">
<aside>{filters}<div style="display:flex;flex-direction:column;gap:10px"><strong>Розмір</strong><div class="row" style="gap:8px">{sizes}</div></div>
<p class="muted" style="font-size:13px;margin:0">У тестовій версії працюють фільтри «Стать» і «Бренд». Решта підключиться з бази WooCommerce.</p></aside>
<div class="main">
<div class="row between" style="align-items:center"><span class="muted" id="count"></span>
<label style="display:flex;align-items:center;gap:10px;font-size:14px">Сортувати<select id="sort" style="width:auto;min-height:44px"><option value="pop">Спочатку популярні</option><option value="asc">Від дешевших</option><option value="desc">Від дорожчих</option></select></label></div>
<div class="grid g-prod" id="grid">{cat_cards}</div>
</div>
</div>
</div>
</main>
''' + FOOT
write('catalog.html', catalog)

# ---------------- product
imgs = ['2026/08/img_5443-700x1050.jpg', '2026/08/img_5444-700x1050.jpg', '2026/08/img_5532-1-700x1050.jpg', '2026/08/img_5432-700x1050.jpg']
thumbs = ''.join(f'<button type="button"{" class=\"on\"" if i == 0 else ""} data-src="{U}{s}"><img src="{U}{s}" alt="Фото {i+1}" loading="lazy"></button>' for i, s in enumerate(imgs))
colors = ''.join(f'<button type="button" class="chip{" on" if i == 0 else ""}" data-pick="color"><span class="dot" style="background:{c}"></span>{n}</button>' for i, (n, c) in enumerate([('Синій', '#1E3A8A'), ('Чорний', '#111'), ('Шоколад', '#5A3A29'), ('Молочний', '#F1EBDD')]))
psizes = ''.join(f'<button type="button" class="chip" data-pick="size" style="min-width:52px;justify-content:center">{s}</button>' for s in ['48', '50', '52', '54', '56', '58', '60'])
specs = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in [('Бренд', 'CITY CLASS'), ('Артикул', '259116'), ('Тип куртки', 'Єврозима'), ('Наповнювач', 'Натуральний пух'), ('Особливості', 'Вітрозахисна, водовідштовхувальна, з капюшоном'), ('Стать', 'Чоловіча'), ('Розміри', '48–60')])
related = ''.join(card(p) for p in [PRODUCTS[11], PRODUCTS[6], PRODUCTS[4], PRODUCTS[2]])
product = head('Чоловіча куртка CITY CLASS 259116 — OPT KURTKI', 'Легка тепла чоловіча куртка CITY CLASS 259116 з натуральним пухом, єврозима. Розміри 48–60, 4 кольори. Опт і роздріб.', '') + f'''
<main class="section" style="padding-top:32px">
<div class="wrap" style="display:flex;flex-direction:column;gap:24px">
{crumbs('<a href="catalog.html">Каталог</a>', 'CITY CLASS 259116')}
<div class="pp">
<div class="gal"><div class="big"><img id="bigImg" src="{U}{imgs[0]}" alt="Чоловіча куртка CITY CLASS 259116" width="700" height="1050"></div><div class="thumbs">{thumbs}</div></div>
<div class="info">
<div class="row" style="gap:8px"><span style="background:#FDE7DA;color:#9A3412;font-size:13px;font-weight:700;padding:6px 12px;border-radius:999px">Є в наявності</span><span style="background:#fff;font-size:13px;font-weight:700;padding:6px 12px;border-radius:999px">Єврозима</span></div>
<div><div class="muted" style="font-size:14px;font-weight:700">CITY CLASS · арт. 259116</div><h1 style="font-size:34px;margin-top:8px">Чоловіча куртка CITY CLASS 259116</h1></div>
<div class="prices"><div class="card"><div class="muted" style="font-size:13px">Роздріб</div><div class="display">5 999 ₴</div></div><div class="card dark"><div style="font-size:13px;color:var(--peach)">Опт від [X] шт.</div><div class="display">[ЦІНА] ₴</div></div></div>
<div style="display:flex;flex-direction:column;gap:10px"><strong>Колір</strong><div class="row" style="gap:8px">{colors}</div></div>
<div style="display:flex;flex-direction:column;gap:10px"><strong>Розмір</strong><div class="row" style="gap:8px">{psizes}</div></div>
<div class="row" style="gap:12px"><a href="https://www.opt-kurtki.com/product/cholovicha-kurtka-city-class-259116/" class="btn btn-accent" style="flex:1 1 200px">Купити</a><a href="index.html#price" class="btn btn-line" style="flex:1 1 200px;border-color:#15171C">Замовити оптом</a></div>
<div class="mini"><div class="card"><strong>1–2 дні</strong><br><span class="muted">Нова Пошта по Україні</span></div><div class="card"><strong>Самовивіз</strong><br><span class="muted">Хмельницький речовий ринок</span></div><div class="card"><strong>Повернення</strong><br><span class="muted">якщо не відповідає опису</span></div></div>
<p style="margin:0;font-size:16px;color:#3A3D44">Легка й тепла куртка з натуральним пуховим наповнювачем: зігріває в прохолодну погоду й майже не відчувається на плечах. Комбінований дизайн із в'язаними рукавами не сковує рухів за кермом — зручна для міста й поїздок авто. Для осені, м'якої зими та ранньої весни.</p>
<table class="specs"><tbody>{specs}</tbody></table>
</div>
</div>
<h2 class="h2" style="margin-top:56px">З цим купують</h2>
<div class="grid g-prod">{related}</div>
</div>
</main>
''' + FOOT
write('product.html', product)

# ---------------- delivery
def info(k, t, b):
    return f'<div class="card term"><div class="k">{k}</div><div class="v" style="font-size:22px">{t}</div><p>{b}</p></div>'

delivery = head('Оплата, доставка та умови опту — OPT KURTKI', 'Доставка Новою Поштою за 1–2 дні, самовивіз з Хмельницького ринку, передоплата 300 ₴. Умови для оптових покупців.', 'delivery.html') + f'''
<main>
<section class="section" style="padding-top:32px">
<div class="wrap" style="display:flex;flex-direction:column;gap:32px">
{crumbs('Оплата, доставка та опт')}
<h1 class="h2" style="font-size:44px">Оплата, доставка та умови опту</h1>
<div class="grid g-auto">
{info('Доставка', 'Нова Пошта', 'Відправка по всій Україні. Термін — 1–2 дні з моменту передоплати. Доставку оплачуєте при отриманні за тарифами перевізника.')}
{info('Доставка', 'Самовивіз', 'Заберіть замовлення в нашому магазині на Хмельницькому речовому ринку. Пн–Нд 8:00–20:00.')}
{info('Оплата', 'Передоплата 300 ₴', 'Сума входить у вартість товару. Решту — карткою онлайн або при отриманні.')}
{info('Оплата', 'Готівкою', 'Тільки в нашому фізичному магазині на ринку.')}
</div>
</div>
</section>
<section class="section dark">
<div class="wrap" style="display:flex;flex-wrap:wrap;gap:48px">
<div style="flex:1 1 400px;min-width:0;display:flex;flex-direction:column;gap:18px">
<h2 class="h2">Для оптових покупців</h2>
<p style="margin:0;font-size:17px;color:#D4D1CB">Працюємо з магазинами, ринковими точками та інтернет-продавцями по всій Україні. Окремі ціни на партії, допомога з підбором асортименту під ваш регіон.</p>
<a href="index.html#price" class="btn btn-accent" style="align-self:flex-start">Отримати оптовий прайс</a>
</div>
<div class="grid" style="flex:1 1 460px;min-width:0;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px">
<div class="dbox"><div class="k">Мінімальне замовлення</div><div class="v">від [X] шт.</div></div>
<div class="dbox"><div class="k">Знижка на партію</div><div class="v">до [X]%</div></div>
<div class="dbox"><div class="k">Розміри</div><div class="v">XS–6XL, 42–70</div></div>
<div class="dbox"><div class="k">Новинки</div><div class="v">кожні 2–3 міс.</div></div>
</div>
</div>
</section>
<section class="section">
<div class="wrap" style="display:flex;flex-direction:column;gap:20px;max-width:880px">
<h2 class="h2">Гарантія та повернення</h2>
<p style="margin:0;font-size:17px;color:#3A3D44">Кожну річ перевіряємо на брак перед відправкою. Якщо куртка не відповідає параметрам, заявленим на сайті, повертаємо кошти. Постійним клієнтам не потрібно щоразу вводити дані доставки — вони зберігаються в особистому кабінеті.</p>
</div>
</section>
</main>
''' + FOOT
write('delivery.html', delivery)

# ---------------- about
about = head('Про нас і контакти — OPT KURTKI', 'OPT KURTKI — понад 15 років продаємо жіночі та чоловічі куртки оптом і в роздріб. Хмельницький речовий ринок, Пн–Нд 8:00–20:00.', 'about.html') + f'''
<main>
<section class="section" style="padding-top:32px">
<div class="wrap" style="display:flex;flex-direction:column;gap:32px">
{crumbs('Про нас і контакти')}
<div style="display:flex;flex-wrap:wrap;gap:48px;align-items:center">
<div style="flex:1 1 480px;min-width:0;display:flex;flex-direction:column;gap:20px">
<h1 class="h2" style="font-size:42px">Від торгової точки до онлайн-магазину верхнього одягу</h1>
<p style="margin:0;font-size:18px;color:#3A3D44">OPT KURTKI понад 15 років продає жіночі та чоловічі куртки — від легких демісезонних моделей до зимових пуховиків. Працюємо лише з перевіреними постачальниками та брендами, які мають стабільний попит.</p>
<p style="margin:0;font-size:18px;color:#3A3D44">Гнучка система продажів: продаємо в роздріб і оптом. Широка розмірна сітка — від XS до 70 розміру, тож підберемо куртку й для нестандартних параметрів.</p>
</div>
<div style="flex:1 1 400px;aspect-ratio:4/3;border-radius:28px;overflow:hidden;background:var(--line)"><img src="{U}2026/08/img_5640-700x1050.jpg" alt="Жіноча еко-шуба ZLYA" style="width:100%;height:100%;object-fit:cover" loading="lazy"></div>
</div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px">
<div class="card"><div class="big-n">15+</div><div class="muted">років на ринку</div></div>
<div class="card"><div class="big-n">200+</div><div class="muted">моделей у каталозі</div></div>
<div class="card"><div class="big-n">14</div><div class="muted">брендів</div></div>
<div class="card"><div class="big-n">7/7</div><div class="muted">працюємо щодня 8:00–20:00</div></div>
</div>
</div>
</section>
<section class="section" style="background:#fff" id="contacts">
<div class="wrap" style="display:flex;flex-wrap:wrap;gap:48px">
<div style="flex:1 1 380px;min-width:0;display:flex;flex-direction:column;gap:18px">
<h2 class="h2">Контакти</h2>
<div style="display:flex;flex-direction:column;gap:14px;font-size:17px">
<div><div class="muted" style="font-size:14px">Адреса</div><strong>Хмельницький речовий ринок</strong></div>
<div><div class="muted" style="font-size:14px">Телефони</div><a href="tel:+380970165265" style="font-weight:700;text-decoration:none">+38 (097) 016-52-65</a><br><a href="tel:+380679397843" style="font-weight:700;text-decoration:none">+38 (067) 939-78-43</a></div>
<div><div class="muted" style="font-size:14px">Email</div><a href="mailto:opt.kurtki.khm@gmail.com" style="font-weight:700">opt.kurtki.khm@gmail.com</a></div>
<div><div class="muted" style="font-size:14px">Графік</div><strong>Пн–Нд 8:00–20:00</strong></div>
</div>
<div class="row" style="gap:10px"><a href="{TG}" class="btn btn-accent btn-sm">Telegram</a><a href="{VB}" class="btn btn-line btn-sm" style="border-color:#15171C">Viber</a><a href="{IG}" class="btn btn-line btn-sm">Instagram</a></div>
</div>
<iframe class="map" style="flex:1 1 460px;min-width:0" loading="lazy" title="Карта: Хмельницький речовий ринок" src="https://www.google.com/maps?q=%D0%A5%D0%BC%D0%B5%D0%BB%D1%8C%D0%BD%D0%B8%D1%86%D1%8C%D0%BA%D0%B8%D0%B9%20%D1%80%D0%B5%D1%87%D0%BE%D0%B2%D0%B8%D0%B9%20%D1%80%D0%B8%D0%BD%D0%BE%D0%BA&output=embed"></iframe>
</div>
</section>
</main>
''' + FOOT
write('about.html', about)
print('built')
