const { getRedisConfig, redisCmd, readJsonBody } = require('./_redis');

const HASH_KEY = 'gallerielle:stats';

function parseHashArray(arr) {
  const out = {};
  if (!Array.isArray(arr)) return out;
  for (let i = 0; i < arr.length; i += 2) {
    const field = String(arr[i] || '');
    const val = Number(arr[i + 1] || 0);
    const [code, metric] = field.split(':');
    if (!code || !metric) continue;
    if (!out[code]) out[code] = { likes: 0, views: 0, downloads: 0 };
    if (metric === 'likes' || metric === 'views' || metric === 'downloads') {
      out[code][metric] = Math.max(0, Number.isFinite(val) ? val : 0);
    }
  }
  return out;
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  const cfg = getRedisConfig();

  if (req.method === 'GET') {
    if (!cfg) {
      return res.status(200).json({ connected: false, stats: {} });
    }
    try {
      const raw = await redisCmd(cfg, ['HGETALL', HASH_KEY]);
      return res.status(200).json({ connected: true, stats: parseHashArray(raw) });
    } catch (err) {
      console.error('Stats GET error:', err);
      return res.status(200).json({ connected: false, stats: {} });
    }
  }

  if (req.method === 'POST') {
    const origin = String(req.headers.origin || '').trim();
    const host = String(req.headers.host || '').trim();
    if (origin) {
      try {
        const originHost = new URL(origin).host;
        const allowed = originHost === host || originHost === 'gallerielle.vercel.app';
        if (!allowed) {
          return res.status(403).json({ error: 'Forbidden origin' });
        }
      } catch {
        return res.status(403).json({ error: 'Invalid origin' });
      }
    }

    const body = await readJsonBody(req);
    if (!body) {
      return res.status(400).json({ error: 'Invalid JSON' });
    }
    const id = String(body.id || '').trim();
    const event = String(body.event || '').trim();

    if (!/^\d{3}$/.test(id) || Number(id) < 1 || Number(id) > 500) {
      return res.status(400).json({ error: 'Invalid template id' });
    }

    const eventMap = {
      view: ['views', 1],
      download: ['downloads', 1],
      like: ['likes', 1],
      unlike: ['likes', -1],
    };
    const spec = eventMap[event];
    if (!spec) {
      return res.status(400).json({ error: 'Invalid event' });
    }

    if (!cfg) {
      return res.status(200).json({ connected: false, updated: false });
    }

    try {
      // Lightweight Redis-backed IP rate limit (60 POST requests / 60s)
      const fwd = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim();
      const clientIp = (fwd || req.socket?.remoteAddress || 'unknown').replace(/[^a-zA-Z0-9.:_-]/g, '');
      const rlKey = `gallerielle:rl:${clientIp}`;
      const hits = Number(await redisCmd(cfg, ['INCR', rlKey]));
      if (hits === 1) {
        await redisCmd(cfg, ['EXPIRE', rlKey, 60]);
      }
      if (hits > 60) {
        res.setHeader('Retry-After', '60');
        return res.status(429).json({ error: 'Too many requests' });
      }

      const [metric, delta] = spec;
      const field = `${id}:${metric}`;
      let nextVal = Number(await redisCmd(cfg, ['HINCRBY', HASH_KEY, field, delta]));
      if (nextVal < 0) {
        await redisCmd(cfg, ['HSET', HASH_KEY, field, 0]);
        nextVal = 0;
      }
      return res.status(200).json({ connected: true, id, metric, value: nextVal });
    } catch (err) {
      console.error('Stats POST error:', err);
      return res.status(500).json({ error: 'Internal server error' });
    }
  }

  res.setHeader('Allow', 'GET, POST');
  return res.status(405).json({ error: 'Method not allowed' });
};
