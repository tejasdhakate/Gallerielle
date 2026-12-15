const crypto = require('crypto');
const { getRedisConfig, redisCmd, readJsonBody } = require('./_redis');

const USERS_HASH = 'gallerielle:users';
const COOKIE_NAME = 'gallerielle_session';
const SESSION_MAX_AGE_SEC = 60 * 60 * 24 * 30;

function getAuthSecret(cfg) {
  const raw =
    process.env.AUTH_SECRET ||
    process.env.SESSION_SECRET ||
    (cfg ? `gallerielle-hmac:${cfg.token}` : 'gallerielle-local-fallback');
  return crypto.createHash('sha256').update(raw).digest();
}

function hashPassword(password) {
  const salt = crypto.randomBytes(16).toString('hex');
  const derived = crypto.scryptSync(password, salt, 64).toString('hex');
  return `${salt}:${derived}`;
}

function verifyPassword(password, storedHash) {
  const [salt, hex] = String(storedHash || '').split(':');
  if (!salt || !hex) return false;
  const expected = Buffer.from(hex, 'hex');
  const actual = crypto.scryptSync(password, salt, 64);
  if (expected.length !== actual.length) return false;
  return crypto.timingSafeEqual(expected, actual);
}

function signSession(payload, secret) {
  const data = Buffer.from(JSON.stringify(payload), 'utf8').toString('base64url');
  const sig = crypto.createHmac('sha256', secret).update(data).digest('base64url');
  return `${data}.${sig}`;
}

function verifySession(token, secret) {
  if (!token || !token.includes('.')) return null;
  const [data, sig] = token.split('.');
  const expectedSig = crypto.createHmac('sha256', secret).update(data).digest('base64url');
  const a = Buffer.from(sig || '');
  const b = Buffer.from(expectedSig);
  if (a.length !== b.length || !crypto.timingSafeEqual(a, b)) return null;
  try {
    const parsed = JSON.parse(Buffer.from(data, 'base64url').toString('utf8'));
    if (!parsed || !parsed.email || (parsed.exp && Date.now() > parsed.exp)) return null;
    return { name: String(parsed.name || ''), email: String(parsed.email) };
  } catch (_) {
    return null;
  }
}

function parseCookies(req) {
  const header = String(req.headers.cookie || '');
  const out = {};
  for (const part of header.split(';')) {
    const idx = part.indexOf('=');
    if (idx <= 0) continue;
    const k = part.slice(0, idx).trim();
    const v = part.slice(idx + 1).trim();
    try {
      out[k] = decodeURIComponent(v);
    } catch (_) {
      out[k] = v;
    }
  }
  return out;
}

function setSessionCookie(res, req, token) {
  const isHttps =
    req.headers['x-forwarded-proto'] === 'https' ||
    (req.socket && req.socket.encrypted);
  const parts = [
    `${COOKIE_NAME}=${encodeURIComponent(token)}`,
    'Path=/',
    'HttpOnly',
    'SameSite=Lax',
    `Max-Age=${SESSION_MAX_AGE_SEC}`,
  ];
  if (isHttps) parts.push('Secure');
  res.setHeader('Set-Cookie', parts.join('; '));
}

function clearSessionCookie(res, req) {
  const isHttps =
    req.headers['x-forwarded-proto'] === 'https' ||
    (req.socket && req.socket.encrypted);
  const parts = [`${COOKIE_NAME}=`, 'Path=/', 'HttpOnly', 'SameSite=Lax', 'Max-Age=0'];
  if (isHttps) parts.push('Secure');
  res.setHeader('Set-Cookie', parts.join('; '));
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  const cfg = getRedisConfig();
  const secret = getAuthSecret(cfg);

  if (req.method === 'GET') {
    const cookies = parseCookies(req);
    const user = verifySession(cookies[COOKIE_NAME], secret);
    if (!user) {
      return res.status(200).json({ authenticated: false, user: null });
    }
    return res.status(200).json({ authenticated: true, user });
  }

  if (req.method === 'POST') {
    const body = await readJsonBody(req);
    if (!body) {
      return res.status(400).json({ error: 'Invalid request body.' });
    }
    const action = String(body.action || '').trim();

    if (action === 'logout') {
      clearSessionCookie(res, req);
      return res.status(200).json({ authenticated: false, user: null });
    }

    if (!cfg) {
      return res.status(503).json({ error: 'Account database is currently unavailable.' });
    }

    const email = String(body.email || '').trim().toLowerCase();
    const password = String(body.password || '');

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
      return res.status(400).json({ error: 'Please enter a valid email address.' });
    }
    if (password.length < 6 || password.length > 128) {
      return res.status(400).json({ error: 'Password must be at least 6 characters.' });
    }

    try {
      if (action === 'signup') {
        const name = String(body.name || '').trim().replace(/\s+/g, ' ');
        if (name.length < 2 || name.length > 60) {
          return res.status(400).json({ error: 'Please enter your name (2–60 characters).' });
        }
        const existing = await redisCmd(cfg, ['HGET', USERS_HASH, email]);
        if (existing) {
          return res.status(409).json({ error: 'An account already exists with this email. Please log in.' });
        }
        const record = {
          name,
          email,
          passwordHash: hashPassword(password),
          createdAt: new Date().toISOString(),
        };
        await redisCmd(cfg, ['HSET', USERS_HASH, email, JSON.stringify(record)]);
        const user = { name, email };
        const token = signSession(
          { ...user, exp: Date.now() + SESSION_MAX_AGE_SEC * 1000 },
          secret
        );
        setSessionCookie(res, req, token);
        return res.status(201).json({ authenticated: true, user });
      }

      if (action === 'login') {
        const raw = await redisCmd(cfg, ['HGET', USERS_HASH, email]);
        if (!raw) {
          return res.status(401).json({ error: 'Invalid email or password.' });
        }
        const record = JSON.parse(raw);
        if (!verifyPassword(password, record.passwordHash)) {
          return res.status(401).json({ error: 'Invalid email or password.' });
        }
        const user = { name: record.name, email: record.email };
        const token = signSession(
          { ...user, exp: Date.now() + SESSION_MAX_AGE_SEC * 1000 },
          secret
        );
        setSessionCookie(res, req, token);
        return res.status(200).json({ authenticated: true, user });
      }

      return res.status(400).json({ error: 'Unsupported action.' });
    } catch (err) {
      return res.status(500).json({ error: 'Could not process account request. Please try again.' });
    }
  }

  res.setHeader('Allow', 'GET, POST');
  return res.status(405).json({ error: 'Method not allowed' });
};
