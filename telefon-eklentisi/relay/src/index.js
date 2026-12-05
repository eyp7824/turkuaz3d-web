// Claude <-> telefon rölesi.
//   Claude : POST /cmd        {action, args}  -> telefon yanıtlayana kadar bekler (en çok 25 sn)
//   Telefon: GET  /poll                       -> sıradaki komut (long-poll) veya 204
//   Telefon: POST /result/:id {...}           -> komutun sonucu
// Tüm isteklerde "Authorization: Bearer <TOKEN>" gerekir.

const json = (o, status = 200) =>
  new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json' } });

function esit(a, b) {
  if (a.length !== b.length) return false;
  let f = 0;
  for (let i = 0; i < a.length; i++) f |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return f === 0;
}

export default {
  async fetch(req, env) {
    const gelen = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
    if (!env.TOKEN || !esit(gelen, env.TOKEN)) return json({ hata: 'yetkisiz' }, 401);
    const id = env.ROLE.idFromName('tek');
    return env.ROLE.get(id).fetch(req);
  },
};

export class Role {
  constructor() {
    this.kuyruk = [];      // telefona gidecek komutlar
    this.bekleyenTel = []; // /poll bekleyenleri
    this.sonuc = new Map(); // id -> çözücü
  }

  async fetch(req) {
    const url = new URL(req.url);
    if (req.method === 'POST' && url.pathname === '/cmd') {
      const { action, args } = await req.json();
      if (!action) return json({ hata: 'action gerekli' }, 400);
      const id = crypto.randomUUID();
      const cevap = new Promise((coz) => {
        const t = setTimeout(() => { this.sonuc.delete(id); coz({ hata: 'telefon yanıt vermedi (kapalı/bağlantısız olabilir)' }); }, 25000);
        this.sonuc.set(id, (s) => { clearTimeout(t); coz(s); });
      });
      const cmd = { id, action, args: args || {} };
      const tel = this.bekleyenTel.shift();
      if (tel) tel(cmd); else this.kuyruk.push(cmd);
      return json(await cevap);
    }
    if (req.method === 'GET' && url.pathname === '/poll') {
      const cmd = this.kuyruk.shift();
      if (cmd) return json(cmd);
      const cmdp = await new Promise((coz) => {
        const t = setTimeout(() => {
          this.bekleyenTel = this.bekleyenTel.filter((f) => f !== bekle);
          coz(null);
        }, 25000);
        const bekle = (c) => { clearTimeout(t); coz(c); };
        this.bekleyenTel.push(bekle);
      });
      return cmdp ? json(cmdp) : new Response(null, { status: 204 });
    }
    const m = url.pathname.match(/^\/result\/([\w-]+)$/);
    if (req.method === 'POST' && m) {
      const coz = this.sonuc.get(m[1]);
      if (coz) { this.sonuc.delete(m[1]); coz(await req.json()); }
      return json({ tamam: true });
    }
    return json({ hata: 'yok' }, 404);
  }
}
