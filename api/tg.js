// Telegram-бот OPT KURTKI (вебхук). Без бази даних: заявки й питання пересилаються в чат менеджерів.
import { send, tg, notify, esc, hookSecret, askAI, PRODUCTS, SITE, MANAGERS, readJson } from './_lib.js';

const MENU = {
  keyboard: [
    [{ text: '🛍 Каталог', web_app: { url: `${SITE}/catalog` } }, { text: '💰 Оптовий прайс' }],
    [{ text: '🚚 Доставка й оплата' }, { text: '📞 Контакти' }],
    [{ text: '💬 Написати менеджеру' }],
  ],
  resize_keyboard: true, is_persistent: true,
};
const ASK_PHONE = { keyboard: [[{ text: '📱 Надіслати номер', request_contact: true }], [{ text: '↩️ Меню' }]], resize_keyboard: true, one_time_keyboard: true };
const who = (f) => [f?.first_name, f?.last_name].filter(Boolean).join(' ') || (f?.username ? `@${f.username}` : 'Покупець');
// Пам'ять діалогу ШІ (живе, поки «теплий» сервер; цього достатньо для коротких розмов)
const dialog = new Map();

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(200).send('ok');
  if (req.headers['x-telegram-bot-api-secret-token'] !== hookSecret()) return res.status(403).send('no');
  const u = await readJson(req);
  const m = u?.message;
  const chat = m?.chat?.id;
  if (!chat) return res.json({ ok: true });
  const text = String(m.text || '');
  const from = m.from || {};

  // службова команда: дізнатися id чату (для TELEGRAM_CHAT_ID)
  if (/^\/chatid/.test(text)) { await send(chat, `ID цього чату: <code>${chat}</code>\nВкажіть його в Vercel як TELEGRAM_CHAT_ID.`); return res.json({ ok: true }); }

  // чат менеджерів: відповідь на переслане питання йде покупцю
  if (MANAGERS && String(chat) === String(MANAGERS)) {
    const to = (m.reply_to_message?.text || '').match(/\[tg:(\d+)\]/);
    if (to && text && !text.startsWith('/')) {
      await send(to[1], `💬 <b>Менеджер OPT KURTKI:</b>\n${esc(text)}`);
      await send(chat, '✅ Відповідь надіслано покупцю.');
    }
    return res.json({ ok: true });
  }
  if (m.chat.type !== 'private') return res.json({ ok: true });

  if (m.contact) {
    const phone = '+' + String(m.contact.phone_number).replace(/\D/g, '');
    await notify(`💰 <b>Запит оптового прайсу з Telegram</b>\n👤 ${esc(who(from))}${from.username ? ` (@${esc(from.username)})` : ''}\n📞 ${esc(phone)}\n\n<i>Відповісти в боті — відповіддю на це повідомлення</i> [tg:${from.id}]`);
    await send(chat, 'Дякуємо! Менеджер надішле оптовий прайс сюди найближчим часом (щодня 8:00–20:00).', MENU);
    return res.json({ ok: true });
  }

  if (/^\/start|^\/menu|^↩️/.test(text)) {
    await send(chat, `Вітаю${from.first_name ? `, ${esc(from.first_name)}` : ''}! Це бот <b>OPT KURTKI</b> — куртки, пуховики й пальта оптом і в роздріб з Хмельницького.\n\n🛍 Каталог відкривається прямо в Telegram\n💰 Оптовий прайс — за 15 хвилин\n🤖 Питайте що завгодно — відповім одразу, а складне передам менеджеру`, MENU);
    return res.json({ ok: true });
  }
  if (/^💰|^\/price/.test(text)) { await send(chat, 'Надішліть номер телефону — менеджер скине оптові ціни й наявність 👇', ASK_PHONE); return res.json({ ok: true }); }
  if (/^🚚|^\/delivery/.test(text)) {
    await send(chat, '🚚 <b>Доставка</b>\nНова Пошта по Україні — 1–2 дні з моменту передоплати. Доставку оплачуєте при отриманні за тарифами перевізника. Або самовивіз з Хмельницького речового ринку.\n\n💳 <b>Оплата</b>\nПередоплата 300 ₴ (входить у вартість), решта — карткою або при отриманні. Готівкою — у магазині на ринку.\n\n✅ Кожну річ перевіряємо на брак, повертаємо кошти, якщо не відповідає опису.', MENU);
    return res.json({ ok: true });
  }
  if (/^📞|^\/contacts/.test(text)) {
    await send(chat, '📍 Хмельницький речовий ринок\n🕗 Щодня 8:00–20:00\n📞 +38 (097) 016-52-65\n📞 +38 (067) 939-78-43\n✉️ opt.kurtki.khm@gmail.com', { inline_keyboard: [[{ text: '🌐 Сайт', url: SITE }, { text: '📸 Instagram', url: 'https://www.instagram.com/opt_kurtki.ukraine/' }]] });
    return res.json({ ok: true });
  }
  if (/^💬|^\/help/.test(text)) { dialog.set(from.id, 'manager'); await send(chat, 'Напишіть питання одним повідомленням — я передам його менеджеру, відповідь прийде сюди.'); return res.json({ ok: true }); }

  if (text && !text.startsWith('/')) {
    if (dialog.get(from.id) === 'manager') {
      dialog.delete(from.id);
      await notify(`💬 <b>Питання від покупця</b>\n👤 ${esc(who(from))}${from.username ? ` (@${esc(from.username)})` : ''}\n\n${esc(text.slice(0, 1500))}\n\n<i>Відповідайте відповіддю на це повідомлення</i> [tg:${from.id}]`);
      await send(chat, 'Передали менеджеру — відповідь прийде сюди в робочий час.', MENU);
      return res.json({ ok: true });
    }
    // будь-яке інше питання — ШІ-консультант
    await tg('sendChatAction', { chat_id: chat, action: 'typing' });
    const hist = (dialog.get(`h${from.id}`) || []).slice(-6);
    hist.push({ me: true, text: text.slice(0, 600) });
    const out = await askAI(hist);
    if (out.error) { await send(chat, 'Зараз передам ваше питання менеджеру 🙌'); await notify(`💬 <b>Питання з бота</b>\n👤 ${esc(who(from))}\n\n${esc(text)}\n\n[tg:${from.id}]`); return res.json({ ok: true }); }
    hist.push({ me: false, text: out.text }); dialog.set(`h${from.id}`, hist);
    const btns = out.codes.map((c) => [{ text: `${PRODUCTS[c].t} — ${PRODUCTS[c].p} ₴`, url: PRODUCTS[c].url }]);
    btns.push([{ text: '🛍 Увесь каталог', web_app: { url: `${SITE}/catalog` } }]);
    await send(chat, esc(out.text), { inline_keyboard: btns });
  }
  return res.json({ ok: true });
}
