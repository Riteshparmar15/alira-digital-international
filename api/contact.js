/**
 * Vercel Serverless Function: /api/contact
 * Validates Form A (Website Growth Review) & Form B (Discovery Call),
 * enforces honeypot + rate limiting, and forwards to Web3Forms API.
 */

const RATE_WINDOW_MS = 60 * 1000;
const RATE_MAX_REQUESTS = 5;
const rateBuckets = new Map();

function getClientIp(req) {
  const fwd = req.headers['x-forwarded-for'];
  if (typeof fwd === 'string' && fwd.length) {
    return fwd.split(',')[0].trim();
  }
  return req.socket && req.socket.remoteAddress ? req.socket.remoteAddress : 'unknown';
}

function isRateLimited(ip) {
  const now = Date.now();
  const entry = rateBuckets.get(ip);
  if (!entry || now - entry.start > RATE_WINDOW_MS) {
    rateBuckets.set(ip, { start: now, count: 1 });
    return false;
  }
  entry.count += 1;
  return entry.count > RATE_MAX_REQUESTS;
}

function isValidEmail(val) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(val || '').trim());
}

function normalizeUrl(val) {
  const raw = String(val || '').trim();
  if (!raw) return '';
  const candidate = /^https?:\/\//i.test(raw) ? raw : 'https://' + raw;
  try {
    const parsed = new URL(candidate);
    if ((parsed.protocol === 'http:' || parsed.protocol === 'https:') && parsed.hostname.includes('.')) {
      return parsed.href;
    }
  } catch (e) {}
  return '';
}

module.exports = async function handler(req, res) {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');

  if (req.method !== 'POST') {
    return res.status(405).json({ success: false, message: 'Method not allowed.' });
  }

  const ip = getClientIp(req);
  if (isRateLimited(ip)) {
    return res.status(429).json({
      success: false,
      message: 'Too many requests. Please wait a minute before submitting again.'
    });
  }

  let body = req.body;
  if (typeof body === 'string') {
    try {
      body = JSON.parse(body);
    } catch (e) {
      return res.status(400).json({ success: false, message: 'Invalid JSON payload.' });
    }
  }
  if (!body || typeof body !== 'object') {
    return res.status(400).json({ success: false, message: 'Invalid request body.' });
  }

  // Honeypot check: silently accept spam bots without forwarding
  if (body.botcheck) {
    return res.status(200).json({
      success: true,
      message: 'Thank you for contacting ALIRA DIGITAL. Your request has been received successfully.'
    });
  }

  const formType = String(body.formType || '').trim();
  const name = String(body.name || '').trim();
  const business = String(body.business || '').trim();
  const email = String(body.email || '').trim();
  const market = String(body.market || '').trim();
  const source = String(body.source || req.headers.origin || 'https://alira-digital-international.vercel.app/').trim();
  const submittedAt = new Date().toISOString();

  if (!name) {
    return res.status(400).json({ success: false, message: 'Please enter your full name.' });
  }
  if (!email || !isValidEmail(email)) {
    return res.status(400).json({ success: false, message: 'Please enter a valid email address.' });
  }

  let subject = '';
  let payloadFields = {};

  if (formType === 'website_review') {
    const validUrl = normalizeUrl(body.url);
    const industry = String(body.industry || '').trim();
    const challenge = String(body.challenge || '').trim();
    const notes = String(body.notes || '').trim();

    if (!business) {
      return res.status(400).json({ success: false, message: 'Please enter your business name.' });
    }
    if (!validUrl) {
      return res.status(400).json({ success: false, message: 'Please enter a valid website URL.' });
    }
    if (!industry || !market) {
      return res.status(400).json({ success: false, message: 'Please select both Industry and Target Market.' });
    }
    if (!challenge) {
      return res.status(400).json({ success: false, message: 'Please describe your primary website challenge.' });
    }

    subject = 'New Website Growth Review Request — ALIRA DIGITAL';
    payloadFields = {
      Form_Type: 'Free Website Growth Review',
      Customer_Name: name,
      Business_Name: business,
      Customer_Email: email,
      Website_URL: validUrl,
      Industry: industry,
      Target_Market: market,
      Primary_Website_Challenge: challenge,
      Additional_Requirements: notes || 'None specified',
      Submission_Timestamp: submittedAt,
      Website_Source: source
    };
  } else if (formType === 'discovery_call') {
    const date = String(body.date || '').trim();
    const slot = String(body.slot || '').trim();
    const channel = String(body.channel || '').trim();
    const brief = String(body.brief || '').trim();

    if (!market || !slot || !channel) {
      return res.status(400).json({ success: false, message: 'Please select your market, time window, and call platform.' });
    }
    if (!brief) {
      return res.status(400).json({ success: false, message: 'Please share what your website should achieve.' });
    }

    subject = 'New Discovery Call Request — ALIRA DIGITAL';
    payloadFields = {
      Form_Type: 'Book a 15-Minute Discovery Call',
      Customer_Name: name,
      Business_Name: business || 'Not provided',
      Customer_Email: email,
      Market_Timezone: market,
      Preferred_Date: date || 'Flexible',
      Preferred_Time_Window: slot,
      Call_Platform: channel,
      Project_Goal: brief,
      Submission_Timestamp: submittedAt,
      Website_Source: source
    };
  } else {
    return res.status(400).json({ success: false, message: 'Unsupported form type.' });
  }

  const accessKey = process.env.WEB3FORMS_ACCESS_KEY || process.env.VITE_WEB3FORMS_ACCESS_KEY || '';
  if (!accessKey) {
    return res.status(503).json({
      success: false,
      message: 'Form delivery is not configured yet. Please set WEB3FORMS_ACCESS_KEY in Vercel Environment Variables.'
    });
  }

  try {
    const upstream = await fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json'
      },
      body: JSON.stringify({
        access_key: accessKey,
        subject: subject,
        from_name: 'ALIRA DIGITAL Website',
        replyto: email,
        ...payloadFields
      })
    });

    const data = await upstream.json().catch(() => ({}));
    if (!upstream.ok || !data.success) {
      return res.status(502).json({
        success: false,
        message: data.message || 'Unable to deliver your request right now. Please try again.'
      });
    }

    return res.status(200).json({
      success: true,
      message: 'Thank you for contacting ALIRA DIGITAL. Your request has been received successfully. Our team will review your information and get back to you within 1–2 business days.'
    });
  } catch (err) {
    return res.status(502).json({
      success: false,
      message: 'Network error while sending your request. Please try again or email info.aliradigital@gmail.com.'
    });
  }
};
