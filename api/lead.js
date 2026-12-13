// Заявка з сайту → чат менеджерів у Telegram. POST {name, phone, via, page, product}
import { notify, esc, readJson } from './_lib.js';

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'method' });
  const b = await readJson(req);
  const phone = String(b.phone || '').slice(0, 40);
  if (phone.replace(/\D/g, '').length < 9) return res.status(400).json({ error: 'phone' });
  const text = `🧾 <b>Заявка на оптовий прайс</b>\n👤 ${esc(String(b.name || '—').slice(0, 80))}\n📞 ${esc(phone)}\n✉️ Куди надіслати: ${esc(String(b.via || '—').slice(0, 20))}` +
    (b.product ? `\n🧥 Товар: ${esc(String(b.product).slice(0, 120))}` : '') + `\n🌐 ${esc(String(b.page || '').slice(0, 120))}`;
  const ok = await notify(text);
  if (!ok) return res.status(503).json({ error: 'no-telegram' });
  return res.json({ ok: true });
}
