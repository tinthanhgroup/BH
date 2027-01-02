const PUBLIC_FILES = new Set([
  'index.html', 'mobile.html', 'theo_doi_chinh_sach.html', 'quy_dinh_noi_bo.html',
  'nhacungcap.html', 'tac_vu.html', 'chung.css', 'giao-dien-1.css', 'kck.json',
]);
const STRIP_FILES = new Set(['data.json', 'data_history.json', 'data_weekly.json', 'data_monthly.json']);
const STRIP_FIELDS = ['giaVon', 'giaBan', 'ctHTV', 'quaKM', 'chiPhiKM', 'khaiThacPK', 'doanhSoPK', 'loiNhuanTam', 'congNo'];
const BLOCKED = /(^|\/)\.|\.(md|py|ps1|toml)$|^cloudflare\//i;
const SESSION_HOURS = 8;
const CACHE_SECONDS = 60;
const TYPES = {
  html: 'text/html; charset=utf-8', json: 'application/json; charset=utf-8', css: 'text/css; charset=utf-8',
  js: 'text/javascript; charset=utf-8', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', svg: 'image/svg+xml',
  ico: 'image/x-icon', webp: 'image/webp', pdf: 'application/pdf', txt: 'text/plain; charset=utf-8',
};

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const path = decodeURIComponent(url.pathname);

    if (path === '/__auth/login' && request.method === 'POST') return login(request, env);
    if (path === '/__auth/me') {
      const s = await readSession(request, env);
      return s ? json({ success: true, name: s.n, isAdmin: s.a, nhom: s.g }) : json({ success: false }, 401);
    }
    if (path === '/__auth/logout') return json({ success: true }, 200, { 'Set-Cookie': cookie('', 0) });

    if (request.method !== 'GET' && request.method !== 'HEAD') return new Response('Method not allowed', { status: 405 });

    let file, ref = env.GH_BRANCH;
    if (path.startsWith('/__trang-thai/')) { file = path.slice('/__trang-thai/'.length); ref = 'trang-thai'; }
    else file = path.replace(/^\/+/, '') || 'index.html';
    if (file.endsWith('/')) file += 'index.html';
    if (file.includes('..') || BLOCKED.test(file)) return new Response('Not found', { status: 404 });

    const session = await readSession(request, env);
    const isPublic = PUBLIC_FILES.has(file) || ref === 'trang-thai' || STRIP_FILES.has(file) || file === 'dms_bh.json';
    if (!session && !isPublic) {
      if (file.endsWith('.html')) return Response.redirect(url.origin + '/', 302);
      return json({ success: false, error: 'Cần đăng nhập' }, 401);
    }

    const gh = await githubFile(file, ref, env, ctx);
    if (!gh.ok) return new Response(gh.status === 404 ? 'Not found' : 'Upstream error ' + gh.status, { status: gh.status === 404 ? 404 : 502 });

    const ext = (file.split('.').pop() || '').toLowerCase();
    const headers = {
      'Content-Type': TYPES[ext] || 'application/octet-stream',
      'Cache-Control': 'private, no-store',
      'X-Content-Type-Options': 'nosniff',
      'Referrer-Policy': 'same-origin',
    };

    if (!session && (STRIP_FILES.has(file) || file === 'dms_bh.json')) {
      const data = JSON.parse(new TextDecoder().decode(gh.body));
      return new Response(JSON.stringify(file === 'dms_bh.json' ? dmsPublic(data) : stripData(data)), { headers });
    }
    return new Response(gh.body, { headers });
  },
};

async function githubFile(file, ref, env, ctx) {
  const api = `https://api.github.com/repos/${env.GH_OWNER}/${env.GH_REPO}/contents/${file.split('/').map(encodeURIComponent).join('/')}?ref=${ref}`;
  const cache = caches.default;
  const key = new Request('https://cache.bh/' + ref + '/' + file);
  const hit = await cache.match(key);
  if (hit) return { ok: true, status: 200, body: await hit.arrayBuffer() };
  const r = await fetch(api, {
    headers: { Authorization: 'Bearer ' + env.GH_TOKEN, Accept: 'application/vnd.github.raw', 'User-Agent': 'bh-worker' },
  });
  if (!r.ok) return { ok: false, status: r.status };
  const body = await r.arrayBuffer();
  ctx.waitUntil(cache.put(key, new Response(body, { headers: { 'Cache-Control': 'max-age=' + CACHE_SECONDS } })));
  return { ok: true, status: 200, body };
}

function stripRecords(list) {
  return (list || []).map(r => { const o = { ...r }; STRIP_FIELDS.forEach(k => delete o[k]); return o; });
}
function stripData(d) {
  if (Array.isArray(d.records)) d.records = stripRecords(d.records);
  if (Array.isArray(d.snapshots)) d.snapshots = d.snapshots.map(s => ({ ...s, records: stripRecords(s.records) }));
  return d;
}
function dmsPublic(d) {
  return { updated_at: d.updated_at, updated_vn: d.updated_vn, admin_nghi: d.admin_nghi || [] };
}

async function login(request, env) {
  let p;
  try { p = await request.json(); } catch (e) { return json({ success: false, error: 'Dữ liệu không hợp lệ' }, 400); }
  if (!p || !p.password) return json({ success: false, error: 'Thiếu mật khẩu' }, 400);
  let res;
  try {
    const r = await fetch(env.AUTH_URL, {
      method: 'POST', redirect: 'follow',
      body: JSON.stringify({ action: 'checkPassword', password: String(p.password), device: p.device || '—', browser: p.browser || '—' }),
    });
    res = await r.json();
  } catch (e) { return json({ success: false, error: 'Không kết nối được máy chủ xác thực' }, 502); }
  if (!res || !res.success) return json(res || { success: false, error: 'Mật khẩu không đúng' });
  const token = await sign({ n: res.name, a: !!res.isAdmin, g: res.nhom || '', e: Date.now() + SESSION_HOURS * 3600e3 }, env);
  return json(res, 200, { 'Set-Cookie': cookie(token, SESSION_HOURS * 3600) });
}

function cookie(v, maxAge) {
  return `bh_s=${v}; Path=/; Max-Age=${maxAge}; HttpOnly; Secure; SameSite=Lax`;
}

async function hmacKey(env) {
  return crypto.subtle.importKey('raw', new TextEncoder().encode(env.SESSION_KEY), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
}
function b64u(buf) {
  let s = ''; new Uint8Array(buf).forEach(b => s += String.fromCharCode(b));
  return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
function unb64u(s) {
  s = s.replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '=';
  return Uint8Array.from(atob(s), c => c.charCodeAt(0));
}
async function sign(obj, env) {
  const body = b64u(new TextEncoder().encode(JSON.stringify(obj)));
  const sig = await crypto.subtle.sign('HMAC', await hmacKey(env), new TextEncoder().encode(body));
  return body + '.' + b64u(sig);
}
async function readSession(request, env) {
  const m = (request.headers.get('Cookie') || '').match(/(?:^|;\s*)bh_s=([^;]+)/);
  if (!m) return null;
  const [body, sig] = m[1].split('.');
  if (!body || !sig) return null;
  try {
    const ok = await crypto.subtle.verify('HMAC', await hmacKey(env), unb64u(sig), new TextEncoder().encode(body));
    if (!ok) return null;
    const s = JSON.parse(new TextDecoder().decode(unb64u(body)));
    return s.e > Date.now() ? s : null;
  } catch (e) { return null; }
}

function json(obj, status = 200, extra = {}) {
  return new Response(JSON.stringify(obj), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...extra } });
}
