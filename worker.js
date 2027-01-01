// Cloudflare Worker for AlleKlussers: handles POST /api/contact via
// Cloudflare Email Service (send_email binding "EMAIL").
// Static pages/assets are served directly from Cloudflare edge assets;
// only /api/* routes invoke this Worker first (see wrangler.jsonc).

const SENDER = {
  email: 'website@alleklussers.nl',
  name: 'AlleKlussers Website',
};
const RECIPIENT = 'alleklussers@gmail.com';
const MAX_BODY_BYTES = 16384;
const ALLOWED_ORIGINS = new Set([
  'https://www.alleklussers.nl',
  'https://alleklussers.nl',
]);
const EMAIL_TOKEN_RE =
  /[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+/;

function jsonResponse(body, status = 200, extraHeaders = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Cache-Control': 'no-store',
      'Strict-Transport-Security': 'max-age=31536000',
      'X-Content-Type-Options': 'nosniff',
      ...extraHeaders,
    },
  });
}

function isAllowedOrigin(request, requestUrl) {
  const origin = request.headers.get('Origin');
  if (origin) {
    return ALLOWED_ORIGINS.has(origin) || origin === requestUrl.origin;
  }
  const referer = request.headers.get('Referer');
  if (referer) {
    try {
      const refOrigin = new URL(referer).origin;
      return ALLOWED_ORIGINS.has(refOrigin) || refOrigin === requestUrl.origin;
    } catch {
      return false;
    }
  }
  return false;
}

function cleanLine(value, maxLen) {
  if (typeof value !== 'string') return '';
  return value
    .replace(/[\r\n\u0000-\u001f\u007f]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, maxLen);
}

function cleanBlock(value, maxLen) {
  if (typeof value !== 'string') return '';
  return value
    .replace(/\r\n?/g, '\n')
    .replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, '')
    .trim()
    .slice(0, maxLen);
}

function extractReplyTo(replyToRaw, contactRaw) {
  for (const candidate of [replyToRaw, contactRaw]) {
    const cleaned = cleanLine(candidate, 254);
    if (!cleaned) continue;
    const match = cleaned.match(EMAIL_TOKEN_RE);
    if (!match) continue;
    const addr = match[0].replace(/^\.+|\.+$/g, '');
    const parts = addr.split('@');
    if (
      parts.length === 2 &&
      addr.length <= 254 &&
      parts[0].length > 0 &&
      parts[0].length <= 64 &&
      !parts[0].includes('..') &&
      parts[1].split('.').pop().length >= 2
    ) {
      return addr;
    }
  }
  return null;
}

function escapeHtml(str) {
  return str
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function buildEmailBodies(fields) {
  const rows = [
    ['Naam', fields.name],
    ['Telefoon of e-mail', fields.contact],
    ['Postcode', fields.postcode],
    ['Plaats', fields.city],
    ['Soort werk', fields.service],
    ['Taal', fields.lang],
    ['Pagina', fields.page],
  ].filter(([, val]) => Boolean(val));

  const textLines = rows.map(([label, val]) => `${label}: ${val}`);
  textLines.push('', 'Omschrijving:', fields.description);

  const htmlRows = rows
    .map(
      ([label, val]) =>
        `<tr><th align="left" valign="top" style="padding:8px 12px;border:1px solid #e5e7eb;background:#f9fafb;white-space:nowrap;">${escapeHtml(label)}</th><td style="padding:8px 12px;border:1px solid #e5e7eb;">${escapeHtml(val)}</td></tr>`
    )
    .join('');

  const htmlDesc = escapeHtml(fields.description).replace(/\n/g, '<br>');
  const html = `<!doctype html><html><body style="font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#111827;line-height:1.5;margin:0;padding:16px;"><h2 style="margin:0 0 12px;font-size:18px;">Nieuwe offerteaanvraag via alleklussers.nl</h2><table cellpadding="0" cellspacing="0" style="border-collapse:collapse;width:100%;max-width:640px;font-size:14px;">${htmlRows}<tr><th align="left" valign="top" style="padding:8px 12px;border:1px solid #e5e7eb;background:#f9fafb;white-space:nowrap;">Omschrijving</th><td style="padding:8px 12px;border:1px solid #e5e7eb;">${htmlDesc}</td></tr></table></body></html>`;

  return {
    text: textLines.join('\n'),
    html,
  };
}

async function handleContact(request, env, url) {
  if (request.method !== 'POST') {
    return jsonResponse(
      { success: false, error: 'method_not_allowed' },
      405,
      { Allow: 'POST' }
    );
  }

  if (!isAllowedOrigin(request, url)) {
    return jsonResponse({ success: false, error: 'forbidden_origin' }, 403);
  }

  const contentLength = Number(request.headers.get('Content-Length') || '0');
  if (Number.isFinite(contentLength) && contentLength > MAX_BODY_BYTES) {
    return jsonResponse({ success: false, error: 'payload_too_large' }, 413);
  }

  let rawBody;
  try {
    rawBody = await request.text();
  } catch {
    return jsonResponse({ success: false, error: 'invalid_body' }, 400);
  }

  if (new TextEncoder().encode(rawBody).length > MAX_BODY_BYTES) {
    return jsonResponse({ success: false, error: 'payload_too_large' }, 413);
  }

  let data;
  try {
    data = JSON.parse(rawBody);
  } catch {
    return jsonResponse({ success: false, error: 'invalid_json' }, 400);
  }

  if (!data || typeof data !== 'object' || Array.isArray(data)) {
    return jsonResponse({ success: false, error: 'invalid_payload' }, 400);
  }

  // Honeypot: pretend success so bots do not retry.
  if (typeof data._honey === 'string' && data._honey.trim() !== '') {
    return jsonResponse({ success: true }, 200);
  }

  const fields = {
    name: cleanLine(data.Naam, 120),
    contact: cleanLine(data['Telefoon of e-mail'], 160),
    postcode: cleanLine(data.Postcode, 24),
    city: cleanLine(data.Plaats, 80),
    service: cleanLine(data['Soort werk'], 120) || 'Niet gekozen',
    description: cleanBlock(data.Omschrijving, 4000),
    lang: cleanLine(data.Taal, 16) || 'nl',
    page: cleanLine(data.Pagina, 200),
  };

  if (!fields.name || !fields.contact || !fields.description) {
    return jsonResponse({ success: false, error: 'missing_fields' }, 400);
  }

  // Test addresses (Cloudflare previews, local runs): check the form, send no mail.
  if (/(^|\.)workers\.dev$|^localhost$|^127\.0\.0\.1$/.test(url.hostname)) {
    return jsonResponse({ success: true, test: true }, 200);
  }

  if (!env.EMAIL || typeof env.EMAIL.send !== 'function') {
    console.error('EMAIL send_email binding is missing');
    return jsonResponse({ success: false, error: 'email_binding_missing' }, 500);
  }

  const subject = cleanLine(
    `Offerteaanvraag website: ${fields.service} (${fields.name})`,
    160
  );
  const { text, html } = buildEmailBodies(fields);
  const replyTo = extractReplyTo(data._replyto, fields.contact);

  const message = {
    to: RECIPIENT,
    from: SENDER,
    subject,
    text,
    html,
  };
  if (replyTo) {
    message.replyTo = replyTo;
  }

  try {
    await env.EMAIL.send(message);
    return jsonResponse({ success: true }, 200);
  } catch (err) {
    const code =
      err && typeof err === 'object' && 'code' in err && typeof err.code === 'string'
        ? err.code
        : undefined;
    const msg = err instanceof Error ? err.message : String(err);
    console.error('Email send failed:', code || 'UNKNOWN', msg);
    const status =
      code === 'E_RATE_LIMIT_EXCEEDED' || code === 'E_DAILY_LIMIT_EXCEEDED'
        ? 429
        : 502;
    return jsonResponse({ success: false, error: code || 'send_failed' }, status);
  }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/contact' || url.pathname === '/api/contact/') {
      return handleContact(request, env, url);
    }
    if (env.ASSETS) {
      return env.ASSETS.fetch(request);
    }
    return new Response('Not Found', { status: 404 });
  },
};
