// Creates the Airtable registration record and emails the delegate a confirmation.
//
// Environment variables (Vercel → Settings → Environment Variables):
//   AIRTABLE_TOKEN      Airtable personal access token, scopes: data.records:write
//   AIRTABLE_BASE_ID    e.g. appXXXXXXXXXXXXXX
//   AIRTABLE_TABLE      table name, default "Registrations"
//   RESEND_API_KEY      Resend API key (optional — omit to skip the email)
//   MAIL_FROM           e.g. "Oil and Gas Investment <summit@rmafcinvestmentsummit2026.org>"
//   MAIL_REPLY_TO       optional inbox that receives replies to the confirmation
//   MAIL_BCC            optional secretariat address copied on every confirmation
//   RESEND_AUDIENCE_ID  optional legacy audience id; omit to add registrants as global contacts
//   RESEND_SEGMENT_ID   segment every registrant joins so broadcasts reach them
//                       (default: the main "Summit participants" segment)
//   BLOB_READ_WRITE_TOKEN  added automatically when you create a Blob store
//   TERMII_API_KEY      optional; send an SMS receipt (see lib/sms.js for the sender ID)

import { sendSms, smsConfigured } from '../lib/sms.js';

const AIRTABLE_BASE_ID = process.env.AIRTABLE_BASE_ID || 'appoMRpjGyCkdRKob';

const TEXT = {
  required: 'A contact name and a valid email address are required.',
  server: 'Registration could not be saved. Please try again or email the secretariat.'
};

function reference() {
  const n = Math.floor(Math.random() * 9000) + 1000;
  return `RMAFC26-${n}`;
}

async function airtableCreate(fields) {
  const table = encodeURIComponent(process.env.AIRTABLE_TABLE || 'Registrations');
  const r = await fetch(`https://api.airtable.com/v0/${AIRTABLE_BASE_ID}/${table}`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${process.env.AIRTABLE_TOKEN}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ records: [{ fields }], typecast: true })
  });
  if (!r.ok) throw new Error(`Airtable ${r.status}: ${await r.text()}`);
  return r.json();
}

const escHtml = v => String(v == null ? '' : v).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

function confirmationHtml(d, ref) {
  return `<!doctype html><html><body style="margin:0;background:#f4f5f2;padding:28px 16px;font-family:Georgia,'Times New Roman',serif;color:#14203a;">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;margin:0 auto;background:#ffffff;border:1px solid #dcdfd8;">
    <tr><td align="center" style="background:#ffffff;padding:26px 30px 20px;border-bottom:3px solid #0b6b3a;">
      <img src="https://www.rmafcinvestmentsummit2026.org/assets/coat-of-arms.png" width="86" height="73" alt="Federal Republic of Nigeria coat of arms" style="display:block;margin:0 auto 10px;border:0;width:86px;height:73px;">
      <div style="font-family:Helvetica,Arial,sans-serif;font-size:13px;font-weight:700;letter-spacing:.14em;color:#c8102e;">THE PRESIDENCY</div>
      <div style="font-family:Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:.08em;color:#14203a;padding-top:4px;">Revenue Mobilisation Allocation and Fiscal Commission</div>
    </td></tr>
    <tr><td style="background:#0b1526;padding:26px 30px;">
      <div style="font-family:Helvetica,Arial,sans-serif;font-size:19px;font-weight:700;letter-spacing:.04em;color:#f2f4f1;">RMAFC SUMMIT 2026</div>
      <div style="font-family:Helvetica,Arial,sans-serif;font-size:10px;letter-spacing:.16em;color:#a9b4c7;padding-top:6px;">OIL &amp; GAS INVESTMENT &middot; BEIJING</div>
    </td></tr>
    <tr><td style="padding:30px;">
      <p style="margin:0 0 18px;font-size:17px;line-height:1.6;">Dear ${escHtml(d.fullName) || 'Delegate'},</p>
      <p style="margin:0 0 18px;font-size:17px;line-height:1.6;">Your registration for the 2026 Oil &amp; Gas Investment Summit, holding in February–March 2027 in Beijing, has been received by the Revenue Mobilisation Allocation and Fiscal Commission.</p>
      <table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="border-top:1px solid #dcdfd8;margin:0 0 22px;font-family:Helvetica,Arial,sans-serif;font-size:14px;">
        <tr><td style="padding:12px 0 4px;color:#61708c;">Reference</td><td style="padding:12px 0 4px;text-align:right;">${ref}</td></tr>
        <tr><td style="padding:4px 0;color:#61708c;">Category</td><td style="padding:4px 0;text-align:right;">${escHtml(d.category) || '—'}</td></tr>
        <tr><td style="padding:4px 0;color:#61708c;">Organization</td><td style="padding:4px 0;text-align:right;">${escHtml(d.company) || '—'}</td></tr>
        <tr><td style="padding:4px 0;color:#61708c;">Taking part as</td><td style="padding:4px 0;text-align:right;">${escHtml(d.participation) || '—'}</td></tr>
        <tr><td style="padding:4px 0;color:#61708c;">Delegates listed</td><td style="padding:4px 0;text-align:right;">${(d.delegates || []).length}</td></tr>
        <tr><td style="padding:4px 0 12px;color:#61708c;">Documents attached</td><td style="padding:4px 0 12px;text-align:right;">${(d.attachments || []).length}</td></tr>
      </table>
      <p style="margin:0 0 18px;font-size:17px;line-height:1.6;">The secretariat will be in touch with venue, hotel, airport, visa and local travel information, along with programme updates as sessions are confirmed.</p>
      <p style="margin:0;font-size:17px;line-height:1.6;">Revenue Mobilisation Allocation and Fiscal Commission</p>
    </td></tr>
  </table></body></html>`;
}

async function sendConfirmation(d, ref) {
  if (!process.env.RESEND_API_KEY || !process.env.MAIL_FROM) return;
  const payload = {
    from: process.env.MAIL_FROM,
    to: [d.email],
    subject: `Registration received — RMAFC Summit 2026 (${ref})`,
    html: confirmationHtml(d, ref)
  };
  if (process.env.MAIL_BCC) payload.bcc = [process.env.MAIL_BCC];
  if (process.env.MAIL_REPLY_TO) payload.reply_to = process.env.MAIL_REPLY_TO;
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${process.env.RESEND_API_KEY}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(payload)
  });
  if (!r.ok) console.error('confirmation email failed', await r.text());
}

// Adds the registrant to Resend Contacts and to the main mailing segment, so
// every registrant receives the summit broadcasts. Uses a global contact unless
// RESEND_AUDIENCE_ID is set (legacy audiences). Needs a full-access API key:
// a sending-only key can send the confirmation but cannot create contacts.
const RESEND_SEGMENT_ID = process.env.RESEND_SEGMENT_ID || 'dc8fa623-857b-4eeb-9c88-66be5f9774b5';

async function addContact(d) {
  if (!process.env.RESEND_API_KEY) return;
  const email = String(d.email).trim();
  const parts = String(d.fullName || '').trim().split(/\s+/);
  const audience = process.env.RESEND_AUDIENCE_ID;
  const headers = {
    Authorization: `Bearer ${process.env.RESEND_API_KEY}`,
    'Content-Type': 'application/json'
  };
  const url = audience
    ? `https://api.resend.com/audiences/${audience}/contacts`
    : 'https://api.resend.com/contacts';
  const r = await fetch(url, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      email,
      first_name: parts[0] || '',
      last_name: parts.slice(1).join(' '),
      unsubscribed: false
    })
  });
  // An existing contact is fine: it still needs to be in the segment.
  if (!r.ok) console.error('add contact failed', r.status, await r.text());
  if (audience || !RESEND_SEGMENT_ID) return;
  const s = await fetch(
    `https://api.resend.com/contacts/${encodeURIComponent(email)}/segments/${RESEND_SEGMENT_ID}`,
    { method: 'POST', headers }
  );
  if (!s.ok) console.error('add to segment failed', s.status, await s.text());
}

export default async function handler(req, res) {
  if (req.method === 'OPTIONS') return res.status(204).end();
  if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });

  const d = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  if (!d.fullName || !String(d.fullName).trim() || !String(d.email || '').includes('@')) {
    return res.status(400).json({ error: TEXT.required });
  }

  const ref = reference();
  const clean = v => String(v == null ? '' : v).trim().slice(0, 2000);
  // Up to 3 delegates, as on the TopCo registration form: name, position, mobile, email.
  const delegates = (Array.isArray(d.delegates) ? d.delegates : []).slice(0, 3)
    .map(x => ({ name: clean(x && x.name), position: clean(x && x.position), mobile: clean(x && x.mobile), email: clean(x && x.email) }))
    .filter(x => x.name || x.email || x.mobile);
  const delegateText = delegates
    .map((x, i) => `${i + 1}. ${[x.name, x.position, x.mobile, x.email].filter(Boolean).join(' · ')}`).join('\n');
  const attachments = Array.isArray(d.attachments) ? d.attachments.slice(0, 20) : [];

  const base = {
    Reference: ref,
    Category: d.category || '',
    'Full name': String(d.fullName).trim(),
    Organization: d.company || '',
    Position: d.position || '',
    Country: d.country || '',
    Email: String(d.email).trim(),
    Phone: d.phone || '',
    'Area of interest': d.interest || '',
    'Dietary requirements': d.dietary || '',
    'Investment interests': d.investment || '',
    'Other information': d.other || '',
    Documents: attachments.map(a => ({ url: a.url, filename: a.filename })),
    Status: 'New',
    'Submitted at': new Date().toISOString()
  };
  // Newer fields. If the Airtable table has no column for them yet, the record
  // is saved without them and they are written into "Other information" instead.
  const extra = {
    'Company address': d.address || '',
    'Company website': clean(d.website),
    'Business type': clean(d.businessType),
    'Main products & services': clean(d.products),
    'Legal representative': clean(d.legalRep),
    'Legal representative mobile': clean(d.legalRepMobile),
    Delegates: delegateText,
    Participation: clean(d.participation),
    'Preferred booth': clean(d.booth),
    'Connect with government': clean(d.govConnect),
    'Fundraise amount': d.fundraise || '',
    'Investible amount': d.investible || '',
    'Project stage': d.stage || '',
    'Partnership sought': d.partnership || '',
    'Licence or asset': d.asset || '',
    'Project location': d.location || '',
    'Capacity or output': d.capacity || '',
    'Source campaign': String(d.source || '').slice(0, 120)
  };

  try {
    // Drop any column Airtable does not know yet, one at a time, and keep its
    // value in "Other information" so nothing the delegate typed is lost.
    // Empty values are left out, so an older field nobody filled in cannot block the save.
    const cols = Object.fromEntries(Object.entries(extra).filter(([, v]) => v));
    const moved = [];
    for (let attempt = 0; ; attempt++) {
      try {
        const note = moved.filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`).join('\n');
        const other = [base['Other information'], note].filter(Boolean).join('\n\n');
        await airtableCreate({ ...base, ...cols, 'Other information': other });
        break;
      } catch (err) {
        const msg = String(err && err.message);
        if (!/UNKNOWN_FIELD_NAME/.test(msg) || attempt >= Object.keys(extra).length) throw err;
        const name = (msg.match(/Unknown field name: \\?"([^"\\]+)\\?"/) || [])[1];
        const drop = name && name in cols ? [name] : Object.keys(cols);
        console.error('airtable: no column for', drop.join(', '), '- saving in Other information');
        for (const k of drop) { moved.push([k, cols[k]]); delete cols[k]; }
        if (!drop.length) throw err;
      }
    }
  } catch (err) {
    console.error('airtable failed', err);
    return res.status(500).json({ error: TEXT.server });
  }

  try {
    await sendConfirmation({ ...d, attachments }, ref);
  } catch (err) {
    console.error('email failed', err);
  }

  // SMS receipt: transactional, so it goes on the DND route and carries no marketing.
  if (smsConfigured() && d.phone) {
    try {
      const first = String(d.fullName).trim().split(/\s+/)[0];
      const r = await sendSms(d.phone, `RMAFC Summit: ${first.slice(0, 20)}, your registration is received. Ref ${ref}. Beijing, Feb–Mar 2027. Info: summit@rmafcinvestmentsummit2026.org`);
      if (!r.ok) console.error('sms failed', r.error);
    } catch (err) {
      console.error('sms failed', err);
    }
  }

  try {
    await addContact(d);
  } catch (err) {
    console.error('contact failed', err);
  }

  return res.status(200).json({ ok: true, reference: ref });
}
