# OPT KURTKI — тестова версія редизайну

Статичний сайт + серверні функції Vercel. Живе: https://opt-kurtki.vercel.app

## Що всередині
- `index.html`, `catalog.html`, `product.html`, `delivery.html`, `about.html` — генеруються з `build.py` (`python3 build.py`).
- Фото й товари — з чинного сайту opt-kurtki.com (з дозволу власників).
- `api/assistant.js` — ШІ-консультант на сайті (Gemini або Groq; радить лише товари з каталогу).
- `api/lead.js` — заявка «Отримати оптовий прайс» → чат менеджерів у Telegram (без Telegram — лист на пошту).
- `api/tg.js` — Telegram-бот: меню, каталог як Web App, запит прайсу з номером телефону, ШІ-відповіді, пересилання питань менеджерам і відповіді назад покупцю.
- `api/tg-setup.js` — підключає вебхук бота.

## Налаштування (Vercel → Project → Settings → Environment Variables)
| Змінна | Що це |
|---|---|
| `GEMINI_API_KEY` або `GROQ_API_KEY` | ключ ШІ (можна той самий, що в будторгу) |
| `TELEGRAM_BOT_TOKEN` | токен нового бота від @BotFather |
| `TELEGRAM_CHAT_ID` | id чату менеджерів (бот відповідає на `/chatid`) |

Після додавання змінних — Redeploy, потім відкрити `https://opt-kurtki.vercel.app/api/tg-setup` один раз.

Сторінки мають `noindex`, щоб тестова версія не конкурувала з основним сайтом у Google.
