// Receives "Request a meeting" / "Express interest" submissions from the company
// showcase pages, emails them to the summit secretariat, and sends the requester
// a short acknowledgement.
// Env: RESEND_API_KEY, MAIL_FROM (shared with register.js); optional MEETING_TO.

const TO = process.env.MEETING_TO || 'summit@rmafcinvestmentsummit2026.org';
const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const clip = (s, n) => String(s == null ? '' : s).trim().slice(0, n);

async function send(payload) {
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${process.env.RESEND_API_KEY}` },
    body: JSON.stringify(payload),
  });
  if (!r.ok) throw new Error(`Resend ${r.status}: ${await r.text()}`);
}

function row(k, v) {
  return `<tr><td style="padding:6px 14px 6px 0;color:#61708c;vertical-align:top;white-space:nowrap;">${k}</td><td style="padding:6px 0;">${v || '—'}</td></tr>`;
}

export default async function handler(req, res) {
  if (req.method === 'OPTIONS') return res.status(204).end();
  if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });
  let d;
  try { d = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {}); } catch { return res.status(400).json({ error: 'bad request' }); }
  if (d.website) return res.status(200).json({ ok: true }); // honeypot

  const f = {
    company: clip(d.company, 120), slug: clip(d.slug, 60).replace(/[^a-z0-9-]/g, ''), kind: d.kind === 'interest' ? 'interest' : 'meeting',
    name: clip(d.name, 120), org: clip(d.organisation, 160), email: clip(d.email, 160), phone: clip(d.phone, 60),
    country: clip(d.country, 80), message: clip(d.message, 2000), lang: d.lang === 'zh' ? 'zh' : 'en',
  };
  if (!f.company || !f.name || !f.org || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email)) {
    return res.status(400).json({ error: f.lang === 'zh' ? '请填写姓名、单位和有效的电子邮箱。' : 'Please add your name, organisation and a valid email.' });
  }
  if (!process.env.RESEND_API_KEY || !process.env.MAIL_FROM) return res.status(503).json({ error: 'unavailable' });

  const what = f.kind === 'interest' ? 'Expression of interest' : 'Meeting request';
  const page = f.slug ? `https://www.rmafcinvestmentsummit2026.org/${f.slug}` : '';
  try {
    await send({
      from: process.env.MAIL_FROM,
      to: [TO],
      reply_to: f.email,
      subject: `${what}: ${f.company} — ${f.name}, ${f.org}`,
      html: `<div style="font-family:Helvetica,Arial,sans-serif;font-size:15px;color:#0f1a2e;line-height:1.5;">
        <p style="margin:0 0 4px;font-size:12px;letter-spacing:.12em;color:#0d7a4f;">${esc(what.toUpperCase())}</p>
        <h2 style="margin:0 0 16px;font-size:20px;">${esc(f.company)}</h2>
        <table role="presentation" cellpadding="0" cellspacing="0" style="font-size:15px;">
          ${row('Name', esc(f.name))}${row('Organisation', esc(f.org))}${row('Email', `<a href="mailto:${esc(f.email)}">${esc(f.email)}</a>`)}
          ${row('Phone / WeChat', esc(f.phone))}${row('Country', esc(f.country))}${row('Page language', f.lang === 'zh' ? 'Chinese' : 'English')}
          ${row('Page', page ? `<a href="${page}">${page}</a>` : '')}
        </table>
        <p style="margin:18px 0 6px;color:#61708c;">Message</p>
        <div style="white-space:pre-wrap;border-left:3px solid #0d7a4f;padding:6px 12px;background:#f6f6f3;">${esc(f.message) || '—'}</div>
        <p style="margin:18px 0 0;font-size:13px;color:#61708c;">Reply to this email to answer the requester directly.</p></div>`,
      text: `${what}: ${f.company}\n\nName: ${f.name}\nOrganisation: ${f.org}\nEmail: ${f.email}\nPhone/WeChat: ${f.phone || '-'}\nCountry: ${f.country || '-'}\nPage: ${page}\n\nMessage:\n${f.message || '-'}\n`,
    });
  } catch (e) {
    console.error('meeting notify failed', e);
    return res.status(502).json({ error: 'send failed' });
  }

  const zh = f.lang === 'zh';
  const ack = zh
    ? { s: `已收到您的请求 — ${f.company}`, p: [`尊敬的${esc(f.name)}：`, `感谢您通过RMAFC油气投资峰会提交关于<b>${esc(f.company)}</b>的${f.kind === 'interest' ? '合作意向' : '会谈请求'}。峰会秘书处已收到您的请求，并将与您联系，安排后续事宜。`, '如有任何问题，请直接回复本邮件。', 'RMAFC油气投资峰会秘书处'] }
    : { s: `We've received your request — ${f.company}`, p: [`Dear ${esc(f.name)},`, `Thank you for your ${f.kind === 'interest' ? 'expression of interest in' : 'meeting request with'} <b>${esc(f.company)}</b> through the RMAFC Oil &amp; Gas Investment Summit. The summit secretariat has received it and will be in touch to arrange next steps.`, 'If you have any questions, simply reply to this email.', 'Summit Secretariat, RMAFC Oil &amp; Gas Investment Summit'] };
  try {
    await send({
      from: process.env.MAIL_FROM, to: [f.email], reply_to: TO, subject: ack.s,
      html: `<div style="font-family:Helvetica,Arial,sans-serif;font-size:16px;color:#0f1a2e;line-height:1.6;max-width:560px;">${ack.p.map((x) => `<p style="margin:0 0 14px;">${x}</p>`).join('')}</div>`,
      text: ack.p.join('\n\n').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&'),
    });
  } catch (e) { console.error('meeting ack failed', e); }

  return res.status(200).json({ ok: true });
}
