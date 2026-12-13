// Підключає вебхук бота до цього сайту й налаштовує меню команд. Можна відкривати повторно.
import { tg, BOT_TOKEN, hookSecret } from './_lib.js';

export default async function handler(req, res) {
  if (!BOT_TOKEN) return res.status(503).json({ error: 'Не вказано TELEGRAM_BOT_TOKEN у Vercel' });
  const host = req.headers['x-forwarded-host'] || req.headers.host;
  const hook = await tg('setWebhook', { url: `https://${host}/api/tg`, secret_token: hookSecret(), allowed_updates: ['message'] });
  await tg('setMyCommands', { commands: [
    { command: 'start', description: 'Головне меню' },
    { command: 'price', description: 'Оптовий прайс' },
    { command: 'delivery', description: 'Доставка й оплата' },
    { command: 'contacts', description: 'Контакти' },
    { command: 'help', description: 'Написати менеджеру' },
  ] });
  await tg('setMyDescription', { description: 'Куртки, пуховики й пальта оптом і в роздріб з Хмельницького. Каталог, оптовий прайс і ШІ-консультант 24/7.' });
  const me = await tg('getMe');
  return res.json({ webhook: !!hook?.ok, bot: me?.result?.username ? `@${me.result.username}` : null, description: hook?.description || '' });
}
