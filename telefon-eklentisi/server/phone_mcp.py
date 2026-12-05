#!/usr/bin/env python3
"""Claude -> röle -> telefon. Bağımlılıksız MCP (stdio) sunucusu.
Ortam değişkenleri: TELEFON_ROLE_URL, TELEFON_TOKEN"""
import json, os, sys, urllib.request, urllib.error

URL = os.environ.get("TELEFON_ROLE_URL", "").rstrip("/")
TOKEN = os.environ.get("TELEFON_TOKEN", "")


def role(action, args=None):
    if not URL or not TOKEN:
        raise RuntimeError("TELEFON_ROLE_URL ve TELEFON_TOKEN ayarlanmamış (README'ye bak).")
    req = urllib.request.Request(
        URL + "/cmd", data=json.dumps({"action": action, "args": args or {}}).encode(),
        headers={"Authorization": "Bearer " + TOKEN, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Röle hatası {e.code}" + (" (token yanlış)" if e.code == 401 else ""))
    except Exception as e:
        raise RuntimeError(f"Röleye ulaşılamadı: {e}")


def metin(action, key=None):
    def f(a):
        r = role(action, a)
        if "hata" in r:
            raise RuntimeError(r["hata"])
        return json.dumps(r.get(key) if key else r, ensure_ascii=False)
    return f


def ekran(a):
    r = role("screenshot")
    if "hata" in r:
        raise RuntimeError(r["hata"])
    return [{"type": "image", "data": r["jpeg_base64"], "mimeType": "image/jpeg"}]


def S(props=None, req=None):
    return {"type": "object", "properties": props or {}, "required": req or []}


STR, NUM = {"type": "string"}, {"type": "number"}
TOOLS = {
    "ping": (metin("ping"), "Telefonun bağlı olup olmadığını dener.", S()),
    "ekran_ogeleri": (metin("tree", "ogeler"), "Ekrandaki metin/tıklanabilir öğeleri x,y koordinatlarıyla verir (ana okuma aracı).", S()),
    "ekran_goruntusu": (ekran, "Ekran görüntüsü.", S()),
    "dokun": (metin("tap"), "x,y koordinatına dokunur.", S({"x": NUM, "y": NUM}, ["x", "y"])),
    "metne_dokun": (metin("click_text"), "Ekranda metni içeren öğeye tıklar.", S({"text": STR}, ["text"])),
    "kaydir": (metin("swipe"), "Kaydırma.", S({"x1": NUM, "y1": NUM, "x2": NUM, "y2": NUM, "ms": NUM}, ["x1", "y1", "x2", "y2"])),
    "yaz": (metin("type"), "Odaktaki alana yazar (Türkçe karakter dahil). replace=true mevcut metni siler.", S({"text": STR, "replace": {"type": "boolean"}}, ["text"])),
    "tus": (metin("key"), "geri, ana_ekran, son_uygulamalar, bildirimler, hizli_ayarlar, kilitle", S({"name": STR}, ["name"])),
    "uygulama_ac": (metin("open_app"), "Uygulamayı adıyla veya paket adıyla açar.", S({"name": STR}, ["name"])),
    "uygulamalar": (metin("apps", "uygulamalar"), "Yüklü uygulamalar.", S()),
    "url_ac": (metin("open_url"), "Bağlantı açar.", S({"url": STR}, ["url"])),
    "ara": (metin("dial"), "Çeviriciyi numarayla açar; aramayı BAŞLATMAZ.", S({"number": STR}, ["number"])),
    "sms_taslagi": (metin("sms_draft"), "SMS taslağı açar; GÖNDERMEZ.", S({"number": STR, "text": STR}, ["number", "text"])),
    "uyandir": (metin("wake"), "Ekranı uyandırır (kilidi açmaz).", S()),
    "bildirimler": (metin("notifications", "bildirimler"), "Son gelen bildirimler.", S()),
}


def reply(i, result=None, error=None):
    msg = {"jsonrpc": "2.0", "id": i}
    msg.update({"error": error} if error else {"result": result})
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()


def handle(m):
    meth, i = m.get("method"), m.get("id")
    if i is None:
        return
    if meth == "initialize":
        reply(i, {"protocolVersion": m["params"].get("protocolVersion", "2024-11-05"),
                  "capabilities": {"tools": {}}, "serverInfo": {"name": "telefon", "version": "0.2.0"}})
    elif meth == "tools/list":
        reply(i, {"tools": [{"name": n, "description": d, "inputSchema": s} for n, (_, d, s) in TOOLS.items()]})
    elif meth == "tools/call":
        name, args = m["params"]["name"], m["params"].get("arguments") or {}
        try:
            res = TOOLS[name][0](args)
            reply(i, {"content": res if isinstance(res, list) else [{"type": "text", "text": res}]})
        except Exception as e:
            reply(i, {"content": [{"type": "text", "text": f"Hata: {e}"}], "isError": True})
    elif meth == "ping":
        reply(i, {})
    else:
        reply(i, error={"code": -32601, "message": "bilinmeyen yöntem"})


if __name__ == "__main__":
    for line in sys.stdin:
        if line.strip():
            handle(json.loads(line))
