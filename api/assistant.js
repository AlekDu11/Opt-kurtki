// ШІ-консультант на сайті. POST {messages:[{me, text}]} → {text, codes}
import { askAI, readJson } from './_lib.js';

const hits = new Map();
const limited = (ip) => {
  const now = Date.now(), xs = (hits.get(ip) || []).filter((t) => now - t < 60_000);
  xs.push(now); hits.set(ip, xs); return xs.length > 12;
};

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'method' });
  if (limited(String(req.headers['x-forwarded-for'] || '?').split(',')[0])) return res.json({ text: 'Забагато запитань за хвилину — зачекайте трохи, будь ласка.', codes: [] });
  const body = await readJson(req);
  const msgs = (body.messages || []).filter((m) => typeof m?.text === 'string' && m.text.trim()).slice(-8).map((m) => ({ me: !!m.me, text: m.text.slice(0, 600) }));
  if (!msgs.some((m) => m.me)) return res.status(400).json({ error: 'empty' });
  const out = await askAI(msgs);
  if (out.error === 'no-key') return res.status(503).json(out);
  if (out.error) return res.status(502).json(out);
  return res.json(out);
}
