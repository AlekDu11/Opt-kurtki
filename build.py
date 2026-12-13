"""OPT KURTKI — генератор статичних сторінок тестового редизайну (v2).
Запуск: python3 build.py
Фото й товари — з чинного сайту opt-kurtki.com (з дозволу власників).
"""
import re
U = 'https://www.opt-kurtki.com/wp-content/uploads/'
SITE = 'https://www.opt-kurtki.com/product/'

RAW = [
 ("Жіноча куртка “VIVILONA” 5710","14 499","2026/08/img_5558-700x1050.jpg","zhinocha-kurtka-vivilona-5710/"),
 ("Чоловіча куртка “CITY CLASS” 259116","5 999","2026/08/img_5443-700x1050.jpg","cholovicha-kurtka-city-class-259116/"),
 ("Жіноча еко-шуба “ZLYA” 8716","6 299","2026/08/img_5640-700x1050.jpg","zhinocha-eko-shuba-zlya/"),
 ("Чоловіча куртка “SHARK FORCE” 1125","8 299","2026/08/img_5423-700x1050.jpg","cholovicha-kurtka-shark-force-1125/"),
 ("Жіночий бомбер “ZLYA” 6662","12 699","2026/08/img_5670-700x1050.jpg","zhinochyj-bomber-zlya-662/"),
 ("Жіночий короткий пуховик “VIVILONA” 1452-3","11 999","2026/08/img_5582-700x1050.jpg","zhinochyj-korotkyj-zymovyj-pukhovyk-vivilona-1452-3/"),
 ("Чоловіча куртка “INDACO” 1581","5 999","2026/08/img_5473-700x1050.jpg","cholovicha-kurtka-indaco-1581/"),
 ("Жіноче пальто-кімоно “ZLYA” 5036","11 499","2026/08/img_5705-700x1050.jpg","zhinoche-palto-kimono-zlya-5036/"),
 ("Жіноча куртка “VIVILONA” 7632","12 599","2026/08/img_5537-700x1050.jpg","zhinocha-kurtka-vivilona-7632/"),
 ("Чоловіча куртка “CITY CLASS” 2196733","7 199","2026/08/img_5432-700x1050.jpg","cholovicha-kurtka-city-class-2196733/"),
 ("Жіночий подовжений пуховик “VIVILONA” 1462-7","12 399","2026/08/img_5575-700x1050.jpg","zhinochyj-podovzhenyj-zymovyj-pukhovyk-vivilona-1462-7/"),
 ("Жіноча куртка “ZLYA” 2031","4 999","2026/08/img_5634-700x1050.jpg","zhinocha-kurtka-zlya-2031/"),
 ("Чоловіча куртка “SHARK FORCE” 1289","8 799","2026/08/img_5409-700x1050.jpg","cholovicha-kurtka-shark-force-1289/"),
 ("Жіноче коротке пальто “ZLYA” 26050","8 199","2026/08/img_5614-700x1050.jpg","zhinoche-korotke-palto-zlya-26050/"),
 ("Жіноча куртка “VIVILONA” 5710","14 499","2026/08/img_5558-700x1050.jpg","zhinocha-kurtka-vivilona-5710/"),
 ("Чоловіча куртка “SHARK FORCE” 401","8 999","2026/08/img_5394-700x1050.jpg","cholovicha-kurtka-shark-force-401/"),
 ("Жіночий бомбер “ZLYA” 693","12 599","2026/08/img_5679-700x1050.jpg","zhinochyj-bomber-zlya-693/"),
 ("Жіноча куртка “VIVILONA” 57301","13 799","2026/08/img_5563-700x1050.jpg","zhinocha-kurtka-vivilona-57301/"),
 ("Чоловіча куртка “INDACO” 1191","5 600","2026/08/img_5502-700x1050.jpg","cholovicha-kurtka-indaco-1191/"),
 ("Жіноче пальто єврозима “ZLYA” 8919","11 999","2026/08/img_5700-700x1050.jpg","zhinoche-palto-ievrozyma-zlya-8919/"),
 ("Жіночий короткий пуховик “VIVILONA” 57861","9 899","2026/08/img_5596-700x1050.jpg","zhinochyj-korotkyj-zymovyj-pukhovyk-vivilona-57861/"),
 ("Чоловіча куртка “CITY CLASS” 23068","5 899","2026/08/img_5532-1-700x1050.jpg","cholovicha-kurtka-city-class-23068/"),
 ("Жіноча еко-шуба “ZLYA” 8753","5 999","2026/08/img_5659-700x1050.jpg","zhinocha-eko-shuba-zlya-8753/"),
 ("Жіноча куртка “VIVILONA” 7720","14 099","2026/08/img_5571-700x1050.jpg","zhinocha-kurtka-vivilona-7720/"),
 ("Жіноче кімоно подовжене “ZLYA” 8916-125","10 999","2026/08/img_5692-700x1050.jpg","zhinoche-kimono-podovzhene-zlya-8916-125/"),
 ("Жіноча куртка “VIVILONA” 1255","9 550","2026/08/img_5609-700x1050.jpg","zhinocha-kurtka-vivilona-1255/"),
 ("Жіноча еко-шуба “ZLYA” 8753-1","6 199","2026/08/img_5649-700x1050.jpg","zhinocha-eko-shuba-zlya-8753-1/"),
 ("Жіноча куртка “VIVILONA” 7718","11 250","2026/08/img_5520-700x1050.jpg","zhinocha-kurtka-vivilona-7718/"),
]
seen = set(); PRODUCTS = []
for t, p, img, slug in RAW:
    if t in seen: continue
    seen.add(t)
    brand = re.search(r'“(.+?)”', t).group(1)
    g = 'w' if t.startswith('Жіно') else 'm'
    typ = 'Шуби' if 'шуба' in t else 'Пальто' if ('пальто' in t or 'кімоно' in t) else 'Пуховики' if 'пуховик' in t else 'Бомбери' if 'бомбер' in t else 'Куртки'
    name = t.replace('“', '').replace('”', '')
    PRODUCTS.append(dict(t=name, p=p, img=U + img, slug=slug, brand=brand, g=g, typ=typ))
BADGE = {0: 'Хіт', 2: 'Новинка', 4: 'Новинка', 7: 'Хіт'}
NEW = PRODUCTS[:12]
def P(part): return next(x for x in PRODUCTS if part in x['t'])

BRANDS = ['TOWMY', 'VIVILONA', 'QARLEVAR', 'VIVACANA', 'CORBONA', 'ZERO FROZEN', 'SNOW OWL', 'ZLYA', 'INDACO', 'ASTRID', 'CITY CLASS', 'OLANMEAR', 'SHARK FORCE', 'MALIDINU']
TG = 'https://t.me/DROBOTSKA'; VB = 'viber://chat?number=380970165265'
IG = 'https://www.instagram.com/opt_kurtki.ukraine/'; TT = 'https://vm.tiktok.com/ZMRJskhnw/'; FB = 'https://www.facebook.com/Opt-Kurtkicom-177451487693653'
ARR = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
I_TG = '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.9 4.3 18.7 19.4c-.2 1.1-.9 1.3-1.8.8l-4.9-3.6-2.4 2.3c-.3.3-.5.5-1 .5l.4-5 9.1-8.2c.4-.4-.1-.6-.6-.2L6.2 13 1.4 11.5c-1-.3-1-1 .2-1.5L20.5 2.9c.9-.3 1.6.2 1.4 1.4z"/></svg>'
I_VB = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'


def head(title, desc, active, og):
    nav = [('index.html', 'Головна'), ('catalog.html', 'Каталог'), ('delivery.html', 'Опт і доставка'), ('about.html', 'Про нас')]
    links = ''.join(f'<a href="{h}"' + (' class="on"' if h == active else '') + f'>{t}</a>' for h, t in nav)
    return f'''<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{og}">
<meta name="theme-color" content="#0A0A0B">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@700;800&family=Inter:wght@400;500;600;700&family=Playfair+Display:ital,wght@1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
<header class="hdr" id="hdr"><div class="wrap">
<a href="index.html" class="logo">Opt<b>·</b>Kurtki</a>
<nav class="nav" id="nav">{links}</nav>
<div class="hdr-r"><a class="tel" href="tel:+380970165265">+38 097 016 52 65</a><a href="index.html#price" class="btn btn-lime btn-sm">Оптовий прайс</a>
<button class="burger" aria-label="Меню" onclick="document.getElementById('nav').classList.toggle('open')"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg></button></div>
</div></header>
'''

FOOT = f'''<footer class="ftr"><div class="wrap">
<div class="cols">
<div><a href="index.html" class="logo" style="font-size:24px">Opt<b>·</b>Kurtki</a><span class="mut" style="max-width:300px">Куртки, пуховики й пальта оптом і в роздріб. 15 років на Хмельницькому речовому ринку.</span></div>
<div><h4>Зв'язок</h4><a href="tel:+380970165265">+38 (097) 016-52-65</a><a href="tel:+380679397843">+38 (067) 939-78-43</a><a href="mailto:opt.kurtki.khm@gmail.com">opt.kurtki.khm@gmail.com</a></div>
<div><h4>Месенджери</h4><a href="{TG}">Telegram</a><a href="{VB}">Viber</a><span class="mut">Пн–Нд 8:00–20:00</span></div>
<div><h4>Соцмережі</h4><a href="{IG}">Instagram</a><a href="{TT}">TikTok</a><a href="{FB}">Facebook</a></div>
</div>
<div class="wordmark" aria-hidden="true">Opt Kurtki</div>
<div class="copy"><span>© 2026 OPT KURTKI</span><span>Тестова версія редизайну</span></div>
</div></footer>
<div class="ai" id="ai" hidden>
<div class="ai-h"><div><b>ШІ-консультант</b><span>Підберу куртку й відповім про опт · 24/7</span></div><button type="button" class="ai-x" id="aiClose" aria-label="Закрити">✕</button></div>
<div class="ai-m" id="aiMsgs"><div class="msg bot">Привіт! Я ШІ-консультант OPT KURTKI 👋 Допоможу підібрати куртку, розповім про доставку й умови опту.</div></div>
<div class="ai-q" id="aiQuick"><button type="button">Жіночий пуховик до 12 000 ₴</button><button type="button">Як працює опт?</button><button type="button">Доставка й оплата</button><button type="button">Чоловіча куртка на зиму</button></div>
<div class="ai-l">Або напряму: <a href="{TG}">Telegram</a> · <a href="{VB}">Viber</a> · <a href="tel:+380970165265">Подзвонити</a></div>
<form class="ai-f" id="aiForm"><input id="aiInput" autocomplete="off" placeholder="Напишіть питання…" aria-label="Ваше питання"><button class="btn btn-lime" type="submit" aria-label="Надіслати">→</button></form>
</div>
<div class="float"><button type="button" class="ai-btn" id="aiOpen" aria-label="ШІ-консультант"><svg class="ai-ic" width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l1.9 5.6L19.5 9.5l-5.6 1.9L12 17l-1.9-5.6L4.5 9.5l5.6-1.9zM19 14l.9 2.6 2.6.9-2.6.9L19 21l-.9-2.6-2.6-.9 2.6-.9z"/></svg><span class="lbl">ШІ-консультант</span></button><a class="tg" href="{TG}" aria-label="Написати в Telegram">{I_TG}</a><a class="vb" href="{VB}" aria-label="Написати у Viber">{I_VB}</a></div>
<script src="assets/app.js"></script>
</body>
</html>
'''


def card(p, i=None, r=None):
    b = f'<span class="badge">{BADGE[i]}</span>' if i in BADGE else ''
    ra = f' data-r="{r}"' if r else ''
    return (f'<a class="pc" href="product.html" data-g="{p["g"]}" data-brand="{p["brand"]}" data-typ="{p["typ"]}"{ra}>'
            f'<div class="ph"><img src="{p["img"]}" alt="{p["t"]}" loading="lazy" width="700" height="1050">{b}'
            f'<div class="quick"><span>Детальніше</span><span>→</span></div></div>'
            f'<div class="br">{p["brand"]}</div><div class="nm">{p["t"]}</div>'
            f'<div class="pr"><b>{p["p"]} ₴</b><span>ОПТ від [ЦІНА]</span></div></a>')


def write(fn, s): open(fn, 'w', encoding='utf-8').write(s)

LEAD = f'''<section class="lead-sec sec" id="price">
<div class="bgimg"><img src="{P('VIVILONA 7632')['img']}" alt="" loading="lazy"></div>
<div class="wrap lead-grid">
<div data-r>
<span class="eyebrow">Для магазинів і перекупників</span>
<h2 class="disp h2" style="margin:22px 0 24px">Прайс <span class="it lime">за 15 хвилин</span></h2>
<p style="font-size:19px;color:#C9C6BF;max-width:520px;margin:0">Залиште телефон — менеджер надішле актуальні оптові ціни й наявність у Telegram чи Viber.</p>
<div class="quote">«[Відгук оптового клієнта — місто, тип магазину, скільки працюєте разом]»</div>
</div>
<form class="glass" id="leadForm" data-r="2">
<label class="f">Ваше ім'я<input name="name" type="text" placeholder="Олена" required></label>
<label class="f">Телефон<input name="phone" type="tel" placeholder="+38 (0__) ___-__-__" required></label>
<label class="f">Куди надіслати<select name="via"><option>Telegram</option><option>Viber</option><option>Дзвінок</option></select></label>
<button class="btn btn-lime" type="submit" style="margin-top:6px">Отримати прайс <span class="arrow">→</span></button>
<div class="ok" id="leadOk">Дякуємо! Менеджер зв'яжеться з вами найближчим часом.</div>
<span class="mut" style="font-size:13px">Або напишіть одразу: <a href="{TG}" class="lime">Telegram</a> · <a href="{VB}" class="lime">Viber</a></span>
</form>
</div>
</section>'''

# ================= INDEX
w1, m1, w2 = P('VIVILONA 5710'), P('CITY CLASS 259116'), P('ZLYA 8716')
marq = ''.join(f'<span>{b}</span>' for b in BRANDS) * 2
rail = ''.join(card(p, i) for i, p in enumerate(NEW))
index = head('OPT KURTKI — куртки та пуховики оптом і в роздріб, Хмельницький',
             'Куртки, пуховики й пальта оптом і в роздріб. 200+ моделей, 14 брендів, 15 років на ринку. Доставка Новою Поштою за 1–2 дні.',
             'index.html', w1['img']) + f'''
<main>
<section class="hero">
<div class="wrap">
<div>
<span class="eyebrow" data-r>Сезон зима 2026/27 · Хмельницький</span>
<h1 class="disp" data-r="2" style="margin-top:22px">Тепло<span class="it">для всієї України</span>оптом</h1>
<p class="lead" data-r="3">200+ моделей курток, пуховиків і пальт від 14 брендів. Окремі ціни для магазинів, відправка Новою Поштою за 1–2 дні.</p>
<div class="ctas" data-r="4"><a href="#price" class="btn btn-lime">Отримати оптовий прайс <span class="arrow">→</span></a><a href="catalog.html" class="btn btn-out">Дивитися каталог</a></div>
</div>
<div class="stack" data-r="2">
<span class="tag">−[X]% на опт</span>
<figure class="a" data-par="0.06"><img src="{w1['img']}" alt="{w1['t']}" width="700" height="1050"></figure>
<figure class="b" data-par="0.12"><img src="{m1['img']}" alt="{m1['t']}" width="700" height="1050"></figure>
<figure class="c" data-par="0.2"><img src="{w2['img']}" alt="{w2['t']}" width="700" height="1050"></figure>
</div>
</div>
<div class="wrap"><div class="hero-meta">
<div><b data-count="15">15</b><span>років на ринку</span></div>
<div><b data-count="200" data-suf="+">200+</b><span>моделей у наявності</span></div>
<div><b data-count="14">14</b><span>брендів</span></div>
<div><b>1–2 дні</b><span>доставка Новою Поштою</span></div>
</div></div>
</section>
<div style="overflow:hidden;padding:14px 0"><div class="marq" aria-hidden="true"><div class="track">{marq}</div></div></div>

<section class="sec">
<div class="wrap">
<div class="head"><div><span class="eyebrow" data-r>Колекції</span><h2 class="disp h2" data-r="2" style="margin-top:18px">Обери <span class="it">свій</span> стиль</h2></div></div>
<div class="split">
<a class="cat-card" href="catalog.html?g=w" data-r><img src="{P('VIVILONA 7720')['img']}" alt="Жіночі куртки" loading="lazy"><div class="in"><div><h3 class="disp">Жінкам</h3><span class="cnt">133 моделі · шуби, пальта, пуховики</span></div><span class="circle">{ARR}</span></div></a>
<a class="cat-card" href="catalog.html?g=m" data-r="2"><img src="{P('SHARK FORCE 1125')['img']}" alt="Чоловічі куртки" loading="lazy"><div class="in"><div><h3 class="disp">Чоловікам</h3><span class="cnt">71 модель · куртки, єврозима, пуховики</span></div><span class="circle">{ARR}</span></div></a>
</div>
</div>
</section>

<section class="sec" style="padding-top:0">
<div class="wrap">
<div class="head"><div><span class="eyebrow" data-r>Новинки</span><h2 class="disp h2" data-r="2" style="margin-top:18px">Щойно <span class="it">надійшли</span></h2></div>
<div class="rail-ctl"><button type="button" data-rail="-1" aria-label="Назад">←</button><button type="button" data-rail="1" aria-label="Вперед">→</button></div></div>
<div class="rail" id="rail">{rail}</div>
<div style="margin-top:36px"><a href="catalog.html" class="btn btn-out">Увесь каталог · 204 моделі <span class="arrow">→</span></a></div>
</div>
</section>

<section class="light sec">
<div class="wrap">
<div class="head"><div><span class="eyebrow" data-r>Умови співпраці</span><h2 class="disp h2" data-r="2" style="margin-top:18px">Опт без <span class="it">зайвих</span> питань</h2></div>
<p class="mut" style="max-width:420px;margin:0;font-size:17px" data-r="3">Працюємо з магазинами, ринковими точками та інтернет-продавцями по всій Україні.</p></div>
<div class="bento">
<div class="bx dark w2" data-r><span class="k">Мінімальне замовлення</span><div class="v">від [X] шт.</div><p>Змішуйте моделі й бренди в одному замовленні.</p></div>
<div class="bx photo h2r" data-r="2"><img src="{P('ZLYA 5036')['img']}" alt="Пальто-кімоно ZLYA" loading="lazy"><div class="cap">Нові поставки кожні 2–3 місяці</div></div>
<div class="bx lime" data-r="3"><span class="k" style="color:#3B4A00">Доставка</span><div class="v">1–2 дні</div><p style="color:#3B4A00">Нова Пошта або самовивіз з ринку</p></div>
<div class="bx" data-r><span class="k">Розміри</span><div class="v">XS–70</div><p>Повні ростовки або поштучно.</p></div>
<div class="bx" data-r="2"><span class="k">Оплата</span><div class="v">300 ₴</div><p>Передоплата входить у вартість. Карта або готівка в магазині.</p></div>
<div class="bx" data-r="3"><span class="k">Якість</span><div class="v">100%</div><p>Кожну річ перевіряємо на брак, повертаємо кошти, якщо не відповідає опису.</p></div>
</div>
</div>
</section>

<section class="sec">
<div class="wrap">
<div class="head"><div><span class="eyebrow" data-r>Як це працює</span><h2 class="disp h2" data-r="2" style="margin-top:18px">4 кроки <span class="it">до поставки</span></h2></div></div>
<ol class="steps">
<li data-r><h3>Заявка</h3><p>Форма на сайті, Telegram або Viber — як зручно.</p></li>
<li data-r="2"><h3>Прайс</h3><p>Менеджер надсилає оптові ціни й наявність.</p></li>
<li data-r="3"><h3>Підбір</h3><p>Збираємо моделі й розміри під ваш магазин.</p></li>
<li data-r="4"><h3>Відправка</h3><p>Нова Пошта в будь-яке місто за 1–2 дні.</p></li>
</ol>
</div>
</section>

{LEAD}

<section class="light sec">
<div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:56px">
<div><span class="eyebrow">FAQ</span><h2 class="disp h2" style="margin-top:18px">Часті <span class="it">питання</span></h2></div>
<div class="faq">
<details open><summary>Як оплатити замовлення?</summary><p>Онлайн — карткою повністю або передоплатою 300 ₴ (входить у вартість). Готівкою — у нашому магазині на Хмельницькому речовому ринку.</p></details>
<details><summary>Як швидко доставите?</summary><p>Новою Поштою по всій Україні за 1–2 дні з моменту передоплати, або самовивіз з ринку щодня 8:00–20:00.</p></details>
<details><summary>Чи є знижки на опт?</summary><p>Так, оптові партії мають окремі ціни. Роздрібним покупцям — регулярні розпродажі.</p></details>
<details><summary>Що з гарантією?</summary><p>Кожну річ перевіряємо на брак. Якщо товар не відповідає опису на сайті — повертаємо кошти.</p></details>
</div>
</div>
</section>
</main>
''' + FOOT
write('index.html', index)

# ================= CATALOG
chips_g = '<button class="chip on" data-f="g" data-v="">Усі</button><button class="chip" data-f="g" data-v="w">Жінкам</button><button class="chip" data-f="g" data-v="m">Чоловікам</button>'
types = ['Куртки', 'Пуховики', 'Пальто', 'Шуби', 'Бомбери']
chips_t = '<button class="chip on" data-f="typ" data-v="">Усі типи</button>' + ''.join(f'<button class="chip" data-f="typ" data-v="{t}">{t}</button>' for t in types)
brands_in = sorted({p['brand'] for p in PRODUCTS})
chips_b = '<button class="chip on" data-f="brand" data-v="">Усі бренди</button>' + ''.join(f'<button class="chip" data-f="brand" data-v="{b}">{b}</button>' for b in brands_in)
grid = ''.join(card(p, i) for i, p in enumerate(PRODUCTS))
catalog = head('Каталог курток і пуховиків — OPT KURTKI', 'Жіночі та чоловічі куртки, пуховики, пальта й шуби від 14 брендів. Опт і роздріб.', 'catalog.html', w1['img']) + f'''
<main class="page-top">
<div class="wrap">
<div class="crumbs"><a href="index.html">Головна</a><span>/</span><span>Каталог</span></div>
<div class="head" style="margin-bottom:30px"><h1 class="disp h2">Каталог <span class="it">зима 26/27</span></h1><span class="mut">204 моделі на сайті · у тестовій версії — <span id="count"></span></span></div>
<div class="optbar"><strong>Ви магазин? Ціни для вас інші</strong><a href="index.html#price" class="btn btn-dark">Отримати оптовий прайс <span class="arrow">→</span></a></div>
<div class="toolbar"><div class="chips">{chips_g}</div><div class="chips">{chips_t}</div>
<select id="sort" style="width:auto;min-height:44px" aria-label="Сортування"><option value="pop">Популярні</option><option value="asc">Дешевші</option><option value="desc">Дорожчі</option></select></div>
<div class="chips" style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:30px">{chips_b}</div>
<div class="grid-p" id="grid">{grid}</div>
</div>
</main>
''' + FOOT
write('catalog.html', catalog)

# ================= PRODUCT
pi = [U + s for s in ['2026/08/img_5443-700x1050.jpg', '2026/08/img_5444-700x1050.jpg', '2026/08/img_5532-1-700x1050.jpg', '2026/08/img_5432-700x1050.jpg']]
thumbs = ''.join(f'<button type="button"' + (' class="on"' if i == 0 else '') + f' data-src="{s}"><img src="{s}" alt="Фото {i+1}" loading="lazy"></button>' for i, s in enumerate(pi))
colors = ''.join(f'<button type="button" class="chip' + (' on' if i == 0 else '') + f'" data-pick="color"><span class="dot" style="background:{c}"></span>{n}</button>' for i, (n, c) in enumerate([('Синій', '#1E3A8A'), ('Чорний', '#111'), ('Шоколад', '#5A3A29'), ('Молочний', '#F1EBDD')]))
sizes = ''.join(f'<button type="button" class="chip" data-pick="size" style="min-width:56px;justify-content:center">{s}</button>' for s in ['48', '50', '52', '54', '56', '58', '60'])
specs = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in [('Бренд', 'CITY CLASS'), ('Артикул', '259116'), ('Сезон', 'Єврозима'), ('Наповнювач', 'Натуральний пух'), ('Особливості', 'Вітрозахисна, водовідштовхувальна, з капюшоном'), ('Стать', 'Чоловіча'), ('Розміри', '48–60')])
rel = ''.join(card(p) for p in [P('CITY CLASS 23068'), P('CITY CLASS 2196733'), P('INDACO 1581'), P('SHARK FORCE 1125')])
product = head('Чоловіча куртка CITY CLASS 259116 — OPT KURTKI', 'Легка тепла куртка CITY CLASS 259116 з натуральним пухом. Єврозима, розміри 48–60, 4 кольори. Опт і роздріб.', '', pi[0]) + f'''
<main class="page-top">
<div class="wrap">
<div class="crumbs"><a href="index.html">Головна</a><span>/</span><a href="catalog.html">Каталог</a><span>/</span><span>CITY CLASS 259116</span></div>
<div class="pp">
<div class="gal"><div class="thumbs">{thumbs}</div><div class="big"><img id="bigImg" src="{pi[0]}" alt="Чоловіча куртка CITY CLASS 259116" width="700" height="1050"></div></div>
<div class="info">
<div><span class="eyebrow">CITY CLASS · арт. 259116</span><h1 class="disp" style="margin-top:16px">Куртка <span class="it">City Class</span> 259116</h1></div>
<div class="prices"><div><small>Роздріб</small><b>5 999 ₴</b></div><div class="hl"><small>Опт від [X] шт.</small><b>[ЦІНА] ₴</b></div></div>
<div style="display:flex;flex-direction:column;gap:12px"><span class="eyebrow">Колір</span><div style="display:flex;flex-wrap:wrap;gap:8px">{colors}</div></div>
<div style="display:flex;flex-direction:column;gap:12px"><span class="eyebrow">Розмір</span><div style="display:flex;flex-wrap:wrap;gap:8px">{sizes}</div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px"><a href="{SITE}cholovicha-kurtka-city-class-259116/" class="btn btn-lime">Купити</a><a href="index.html#price" class="btn btn-out">Замовити оптом</a></div>
<div class="perks"><div><b>1–2 дні</b>Нова Пошта</div><div><b>Самовивіз</b>Хмельницький ринок</div><div><b>Повернення</b>якщо не як в описі</div></div>
<p style="margin:0;color:#C9C6BF;font-size:17px">Легка й тепла куртка з натуральним пуховим наповнювачем — зігріває в прохолодну погоду й майже не відчувається на плечах. В'язані рукави не сковують рухів за кермом. Для осені, м'якої зими та ранньої весни.</p>
<table class="specs"><tbody>{specs}</tbody></table>
</div>
</div>
<div class="head" style="margin-top:120px"><h2 class="disp h2">З цим <span class="it">купують</span></h2></div>
<div class="grid-p">{rel}</div>
</div>
</main>
''' + FOOT
write('product.html', product)

# ================= DELIVERY
def ic(k, t, b, r=''): return f'<div class="icard"{(" data-r=\"" + r + "\"") if r else ""}><span class="k">{k}</span><h3>{t}</h3><p>{b}</p></div>'
delivery = head('Опт, оплата і доставка — OPT KURTKI', 'Нова Пошта за 1–2 дні, самовивіз з Хмельницького ринку, передоплата 300 ₴. Умови для оптових покупців.', 'delivery.html', w1['img']) + f'''
<main class="page-top">
<div class="wrap">
<div class="crumbs"><a href="index.html">Головна</a><span>/</span><span>Опт і доставка</span></div>
<h1 class="disp h2" style="margin-bottom:56px">Опт, оплата <span class="it">і доставка</span></h1>
<div class="cards4">
{ic('Доставка', 'Нова Пошта', 'По всій Україні за 1–2 дні з моменту передоплати. Доставку оплачуєте при отриманні за тарифами перевізника.')}
{ic('Доставка', 'Самовивіз', 'З нашого магазину на Хмельницькому речовому ринку. Щодня 8:00–20:00.', '2')}
{ic('Оплата', 'Передоплата 300 ₴', 'Входить у вартість товару. Решту — карткою онлайн або при отриманні.', '3')}
{ic('Оплата', 'Готівка', 'Тільки в нашому фізичному магазині на ринку.', '4')}
</div>
</div>
<section class="light sec" style="margin-top:120px">
<div class="wrap">
<div class="head"><h2 class="disp h2">Для оптових <span class="it">покупців</span></h2><a href="index.html#price" class="btn btn-dark">Отримати прайс <span class="arrow">→</span></a></div>
<div class="bento">
<div class="bx dark w2"><span class="k">Мінімальне замовлення</span><div class="v">від [X] шт.</div><p>Можна змішувати моделі й бренди.</p></div>
<div class="bx lime"><span class="k" style="color:#3B4A00">Знижка на партію</span><div class="v">до [X]%</div></div>
<div class="bx"><span class="k">Розміри</span><div class="v">XS–70</div></div>
<div class="bx"><span class="k">Новинки</span><div class="v">2–3 міс.</div><p>Стабільні поставки нових моделей.</p></div>
<div class="bx w2"><span class="k">Гарантія</span><p style="font-size:18px;color:#222">Кожну річ перевіряємо на брак перед відправкою. Якщо товар не відповідає опису — повертаємо кошти. Дані постійних клієнтів зберігаються в кабінеті.</p></div>
<div class="bx"><span class="k">Асортимент</span><div class="v">14</div><p>брендів в одному місці</p></div>
</div>
</div>
</section>
</main>
''' + FOOT
write('delivery.html', delivery)

# ================= ABOUT
about = head('Про нас і контакти — OPT KURTKI', 'OPT KURTKI — 15 років продаємо куртки оптом і в роздріб. Хмельницький речовий ринок, щодня 8:00–20:00.', 'about.html', w1['img']) + f'''
<main class="page-top">
<div class="wrap">
<div class="crumbs"><a href="index.html">Головна</a><span>/</span><span>Про нас</span></div>
<div class="pp" style="align-items:center">
<div>
<h1 class="disp h2">Від торгової точки <span class="it lime">до онлайн-магазину</span></h1>
<p style="font-size:19px;color:#C9C6BF;margin:30px 0 0">Понад 15 років продаємо жіночі та чоловічі куртки — від легких демісезонних до зимових пуховиків. Працюємо з перевіреними постачальниками й брендами, які мають стабільний попит.</p>
<p style="font-size:19px;color:#C9C6BF">Продаємо в роздріб і оптом. Розмірна сітка від XS до 70 — підберемо й для нестандартних параметрів.</p>
</div>
<div class="big" data-r><img src="{P('ZLYA 8919')['img']}" alt="Пальто ZLYA" loading="lazy"></div>
</div>
<div class="hero-meta" style="margin-top:90px">
<div><b data-count="15" data-suf="+">15+</b><span>років на ринку</span></div>
<div><b data-count="200" data-suf="+">200+</b><span>моделей</span></div>
<div><b data-count="14">14</b><span>брендів</span></div>
<div><b>7/7</b><span>щодня 8:00–20:00</span></div>
</div>
</div>
<section class="sec" id="contacts">
<div class="wrap pp">
<div style="display:flex;flex-direction:column;gap:26px">
<h2 class="disp h2">Контакти</h2>
<div><span class="eyebrow">Адреса</span><p style="font-size:22px;margin:8px 0 0">Хмельницький речовий ринок</p></div>
<div><span class="eyebrow">Телефони</span><p style="font-size:22px;margin:8px 0 0"><a href="tel:+380970165265">+38 (097) 016-52-65</a><br><a href="tel:+380679397843">+38 (067) 939-78-43</a></p></div>
<div><span class="eyebrow">Email</span><p style="font-size:22px;margin:8px 0 0"><a href="mailto:opt.kurtki.khm@gmail.com">opt.kurtki.khm@gmail.com</a></p></div>
<div style="display:flex;flex-wrap:wrap;gap:10px"><a href="{TG}" class="btn btn-lime btn-sm">Telegram</a><a href="{VB}" class="btn btn-out btn-sm">Viber</a><a href="{IG}" class="btn btn-out btn-sm">Instagram</a></div>
</div>
<iframe class="map" loading="lazy" title="Карта: Хмельницький речовий ринок" src="https://www.google.com/maps?q=%D0%A5%D0%BC%D0%B5%D0%BB%D1%8C%D0%BD%D0%B8%D1%86%D1%8C%D0%BA%D0%B8%D0%B9%20%D1%80%D0%B5%D1%87%D0%BE%D0%B2%D0%B8%D0%B9%20%D1%80%D0%B8%D0%BD%D0%BE%D0%BA&output=embed"></iframe>
</div>
</section>
</main>
''' + FOOT
write('about.html', about)
import json
js = [dict(t=p['t'], p=p['p'], g=p['g'], typ=p['typ'], brand=p['brand'], img=p['img'], url=SITE + p['slug']) for p in PRODUCTS]
write('api/_products.js', '// Згенеровано build.py — не редагуйте вручну\nexport const PRODUCTS = ' + json.dumps(js, ensure_ascii=False, indent=1) + ';\n')
write('assets/products.json', json.dumps(js, ensure_ascii=False))
print('built', len(PRODUCTS), 'products')
