// Спільне для серверних функцій: товари, ШІ (Gemini / Groq), Telegram.
import { createHmac } from 'node:crypto';
import { PRODUCTS } from './_products.js';

export { PRODUCTS };
export const SITE = 'https://opt-kurtki.vercel.app';
export const BOT_TOKEN = process.env.TELEGRAM_BOT_TOKEN || '';
export const MANAGERS = process.env.TELEGRAM_CHAT_ID || '';

export const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
export const hookSecret = () => createHmac('sha256', BOT_TOKEN || 'x').update('webhook').digest('hex').slice(0, 48);

export const tg = (method, body) =>
  fetch(`https://api.telegram.org/bot${BOT_TOKEN}/${method}`, {
    method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body ?? {}),
  }).then((r) => r.json()).catch(() => null);

export const send = (chat, text, markup) =>
  tg('sendMessage', { chat_id: chat, text, parse_mode: 'HTML', disable_web_page_preview: true, ...(markup ? { reply_markup: markup } : {}) });

/** Повідомлення в чат менеджерів (TELEGRAM_CHAT_ID). */
export async function notify(text, markup) {
  if (!BOT_TOKEN || !MANAGERS) return false;
  const r = await send(MANAGERS, text, markup);
  return !!r?.ok;
}

const FACTS = `Магазин OPT KURTKI (opt-kurtki.com), Хмельницький речовий ринок. Понад 15 років на ринку.
Асортимент: понад 200 моделей жіночих і чоловічих курток, пуховиків, пальт, еко-шуб, бомберів від 14 брендів (TOWMY, VIVILONA, QARLEVAR, VIVACANA, CORBONA, ZERO FROZEN, SNOW OWL, ZLYA, INDACO, ASTRID, CITY CLASS, OLANMEAR, SHARK FORCE, MALIDINU). Розміри від XS до 6XL і від 42 до 70. Наповнювачі: біо-пух, пух, пух/перо, верблюжа вовна.
Продаємо в роздріб і оптом. Оптові ціни й мінімальну партію повідомляє менеджер — кнопка «Отримати оптовий прайс» на сайті або Telegram.
Доставка: Нова Пошта по Україні, 1–2 дні з моменту передоплати; доставку оплачує покупець при отриманні за тарифами перевізника. Самовивіз з магазину на Хмельницькому речовому ринку.
Оплата: передоплата 300 грн (входить у вартість), решта карткою онлайн або при отриманні; готівкою — лише в магазині на ринку.
Гарантія: кожну річ перевіряють на брак; якщо товар не відповідає опису на сайті — повертають кошти.
Графік: щодня 8:00–20:00. Телефони: +38 (097) 016-52-65, +38 (067) 939-78-43. Email: opt.kurtki.khm@gmail.com. Telegram: @DROBOTSKA.`;

export const SYSTEM = `Ти — ШІ-консультант магазину верхнього одягу OPT KURTKI. Відповідай мовою покупця (українською за замовчуванням), коротко й дружньо: 2–5 речень, без markdown-заголовків.
Факти про магазин:
${FACTS}
Правила:
- Радь лише товари зі списку «Товари» нижче, з їхніми справжніми цінами. Не вигадуй моделей, цін, кольорів, розмірів чи знижок, яких немає.
- Оптових цін і мінімальної партії ти не знаєш: запропонуй залишити телефон у формі «Отримати оптовий прайс» або написати в Telegram.
- Якщо підходящого товару немає в списку — скажи, що на сайті понад 200 моделей, і запропонуй каталог або менеджера.
- Не обговорюй теми, не пов'язані з магазином.
Поверни лише JSON: {"text": "відповідь", "codes": [номери 0–4 товарів зі списку, які варто показати]}.`;

export const productList = () =>
  PRODUCTS.map((p, i) => `${i} | ${p.t} | ${p.typ} | ${p.g === 'w' ? 'жіноча' : 'чоловіча'} | ${p.p} грн`).join('\n');

let groqModel = null;
async function pickGroq(key) {
  if (groqModel) return groqModel;
  try {
    const j = await fetch('https://api.groq.com/openai/v1/models', { headers: { authorization: `Bearer ${key}` } }).then((r) => r.json());
    const ids = (j.data || []).map((m) => m.id).filter((id) => !/whisper|guard|tts|playai|orpheus|compound|prompt/i.test(id));
    for (const re of [/gpt-oss-120b/, /llama-4-maverick/, /kimi-k2/, /qwen3-32b/, /llama-4-scout/, /70b/, /gpt-oss-20b/]) {
      const m = ids.find((id) => re.test(id)); if (m) return (groqModel = m);
    }
    return (groqModel = ids[0] || 'llama-3.1-8b-instant');
  } catch { return 'llama-3.1-8b-instant'; }
}

/** msgs: [{me: bool, text}] → {text, codes} або null, якщо ключів немає / модель не відповіла. */
export async function askAI(msgs) {
  const gem = process.env.GEMINI_API_KEY, groq = process.env.GROQ_API_KEY;
  if (!gem && !groq) return { error: 'no-key' };
  const sys = `${SYSTEM}\n\nТовари (номер | назва | тип | стать | ціна):\n${productList()}`;
  let raw = '';
  if (gem) {
    const model = process.env.GEMINI_MODEL || 'gemini-flash-latest';
    const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
      method: 'POST', headers: { 'content-type': 'application/json', 'x-goog-api-key': gem },
      body: JSON.stringify({
        systemInstruction: { parts: [{ text: sys }] },
        contents: msgs.map((m) => ({ role: m.me ? 'user' : 'model', parts: [{ text: m.text }] })),
        generationConfig: { temperature: 0.4, maxOutputTokens: 600, responseMimeType: 'application/json',
          responseSchema: { type: 'OBJECT', properties: { text: { type: 'STRING' }, codes: { type: 'ARRAY', items: { type: 'INTEGER' } } }, required: ['text'] } },
      }),
    }).catch(() => null);
    if (r?.ok) { const j = await r.json().catch(() => null); raw = j?.candidates?.[0]?.content?.parts?.map((p) => p.text || '').join('') || ''; }
  }
  if (!raw && groq) {
    const r = await fetch('https://api.groq.com/openai/v1/chat/completions', {
      method: 'POST', headers: { 'content-type': 'application/json', authorization: `Bearer ${groq}` },
      body: JSON.stringify({ model: process.env.GROQ_MODEL || (await pickGroq(groq)), temperature: 0.4, max_tokens: 600,
        response_format: { type: 'json_object' },
        messages: [{ role: 'system', content: sys }, ...msgs.map((m) => ({ role: m.me ? 'user' : 'assistant', content: m.text }))] }),
    }).catch(() => null);
    if (r?.ok) { const j = await r.json().catch(() => null); raw = j?.choices?.[0]?.message?.content || ''; }
  }
  if (!raw) return { error: 'model' };
  let out = {};
  try { out = JSON.parse(raw); } catch { out = { text: raw }; }
  const codes = (out.codes || []).filter((c) => Number.isInteger(c) && PRODUCTS[c]).slice(0, 4);
  return { text: String(out.text || 'Вибачте, не зрозумів питання. Спробуйте інакше.').slice(0, 1500), codes };
}

export async function readJson(req) {
  if (req.body && typeof req.body === 'object') return req.body;
  try { return JSON.parse(req.body || '{}'); } catch { return {}; }
}
