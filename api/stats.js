const HASH_KEY = 'gallerielle:stats';

function getRedisConfig() {
  let url =
    process.env.UPSTASH_REDIS_REST_URL ||
    process.env.KV_REST_API_URL ||
    '';
  let token =
    process.env.UPSTASH_REDIS_REST_TOKEN ||
    process.env.KV_REST_API_TOKEN ||
    '';
  if (!url || !token) {
    for (const [key, val] of Object.entries(process.env)) {
      if (!val) continue;
      if (key.endsWith('_REDIS_REST_URL') || key.endsWith('_KV_REST_API_URL')) {
        const prefix = key.replace(/_URL$/, '');
        const tok = process.env[`${prefix}_TOKEN`];
        if (tok) {
          url = val;
          token = tok;
          break;
        }
      }
    }
  }
  if (!url || !token) return null;
  return { url: url.replace(/\/$/, ''), token };
}

async function redisCmd(cfg, args) {
  const res = await fetch(cfg.url, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${cfg.token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(args),
  });
  if (!res.ok) {
    throw new Error(`Redis HTTP ${res.status}`);
  }
  const data = await res.json();
  if (data.error) throw new Error(data.error);
  return data.result;
}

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
      return res.status(200).json({ connected: false, stats: {}, error: err.message });
    }
  }

  if (req.method === 'POST') {
    let body = req.body;
    if (typeof body === 'string') {
      try {
        body = JSON.parse(body);
      } catch (_) {
        return res.status(400).json({ error: 'Invalid JSON' });
      }
    }
    const id = String((body && body.id) || '').trim();
    const event = String((body && body.event) || '').trim();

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
      const [metric, delta] = spec;
      const field = `${id}:${metric}`;
      let nextVal = Number(await redisCmd(cfg, ['HINCRBY', HASH_KEY, field, delta]));
      if (nextVal < 0) {
        await redisCmd(cfg, ['HSET', HASH_KEY, field, 0]);
        nextVal = 0;
      }
      return res.status(200).json({ connected: true, id, metric, value: nextVal });
    } catch (err) {
      return res.status(500).json({ error: err.message });
    }
  }

  res.setHeader('Allow', 'GET, POST');
  return res.status(405).json({ error: 'Method not allowed' });
};
