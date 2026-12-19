/**
 * Vercel Serverless Function: /api/config
 * Exposes the public Web3Forms access key from Vercel Environment Variables
 * so static HTML/JS can submit directly from the browser to api.web3forms.com.
 */
module.exports = function handler(req, res) {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'public, max-age=300');

  const key = process.env.WEB3FORMS_ACCESS_KEY || process.env.VITE_WEB3FORMS_ACCESS_KEY || '';
  if (!key) {
    return res.status(503).json({
      ok: false,
      message: 'Form delivery is not configured yet (missing WEB3FORMS_ACCESS_KEY).'
    });
  }

  return res.status(200).json({ ok: true, key: key });
};
