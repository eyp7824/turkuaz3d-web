#!/usr/bin/env python3
"""Android telefonu ADB ile yöneten, bağımlılıksız MCP (stdio) sunucusu."""
import base64, json, os, re, subprocess, sys
import xml.etree.ElementTree as ET

ADB = os.environ.get("ADB_PATH", "adb")
SERIAL = os.environ.get("TELEFON_SERIAL", "")  # birden fazla cihaz varsa seri no / ip:port


def adb(*args, binary=False, timeout=30):
    cmd = [ADB] + (["-s", SERIAL] if SERIAL else []) + list(args)
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=timeout)
    except FileNotFoundError:
        raise RuntimeError("adb bulunamadı. Android platform-tools kurulu ve PATH'te olmalı (README'ye bak).")
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).decode("utf-8", "replace").strip() or "adb hatası")
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


def sh(cmd, **kw):
    return adb("shell", cmd, **kw)


def q(s):
    """Uzak kabuk için güvenli tek tırnaklama."""
    return "'" + str(s).replace("'", "'\\''") + "'"


# ---------- araçlar ----------
def devices(a):
    return adb("devices", "-l").strip()


def connect(a):
    return adb("connect", a["adres"]).strip()


def pair(a):
    return adb("pair", a["adres"], a["kod"]).strip()


def screenshot(a):
    png = adb("exec-out", "screencap", "-p", binary=True, timeout=60)
    return [{"type": "image", "data": base64.b64encode(png).decode(), "mimeType": "image/png"}]


def parse_ui(xml_text):
    out = []
    for n in ET.fromstring(xml_text).iter("node"):
        text = n.get("text") or n.get("content-desc") or ""
        rid = (n.get("resource-id") or "").split("/")[-1]
        clickable = n.get("clickable") == "true"
        if not (text or clickable):
            continue
        m = re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", n.get("bounds") or "")
        if not m:
            continue
        x1, y1, x2, y2 = map(int, m.groups())
        out.append(f"({(x1+x2)//2},{(y1+y2)//2}) {'[tıkla] ' if clickable else ''}{text!r} {rid}".rstrip())
    return "\n".join(out) or "(ekranda okunabilir öğe yok)"


def ui(a):
    sh("uiautomator dump /sdcard/_ui.xml")
    return parse_ui(adb("exec-out", "cat", "/sdcard/_ui.xml"))


def tap(a):
    sh(f"input tap {int(a['x'])} {int(a['y'])}")
    return "tamam"


def tap_text(a):
    want = a["metin"].lower()
    sh("uiautomator dump /sdcard/_ui.xml")
    for n in ET.fromstring(adb("exec-out", "cat", "/sdcard/_ui.xml")).iter("node"):
        t = (n.get("text") or n.get("content-desc") or "").lower()
        if want in t:
            m = re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", n.get("bounds") or "")
            if m:
                x1, y1, x2, y2 = map(int, m.groups())
                sh(f"input tap {(x1+x2)//2} {(y1+y2)//2}")
                return f"'{t}' öğesine dokunuldu"
    return f"'{a['metin']}' ekranda bulunamadı"


def swipe(a):
    sh(f"input swipe {int(a['x1'])} {int(a['y1'])} {int(a['x2'])} {int(a['y2'])} {int(a.get('sure_ms', 300))}")
    return "tamam"


def type_text(a):
    t = a["metin"]
    if t.isascii():
        sh("input text " + q(t.replace(" ", "%s")))
    else:  # Türkçe karakterler: ADBKeyBoard uygulaması gerekir
        sh("am broadcast -a ADB_INPUT_TEXT --es msg " + q(t))
    return "yazıldı"


KEYS = {"ana_ekran": 3, "geri": 4, "son_uygulamalar": 187, "guc": 26, "ses_arttir": 24,
        "ses_azalt": 25, "enter": 66, "sil": 67, "bildirimler": None}


def key(a):
    k = a["tus"]
    if k == "bildirimler":
        sh("cmd statusbar expand-notifications")
    elif k in KEYS:
        sh(f"input keyevent {KEYS[k]}")
    else:
        raise RuntimeError("Geçerli tuşlar: " + ", ".join(KEYS))
    return "tamam"


def open_app(a):
    sh(f"monkey -p {q(a['paket'])} -c android.intent.category.LAUNCHER 1")
    return "açıldı"


def list_apps(a):
    out = sh("pm list packages -3")
    return "\n".join(l.replace("package:", "") for l in out.splitlines())


def open_url(a):
    sh(f"am start -a android.intent.action.VIEW -d {q(a['url'])}")
    return "açıldı"


def dial(a):
    """Arama EKRANINI açar; aramayı başlatmak için ayrıca onay gerekir."""
    sh(f"am start -a android.intent.action.DIAL -d {q('tel:' + a['numara'])}")
    return "çevirici açıldı (arama başlatılmadı)"


def sms_draft(a):
    sh(f"am start -a android.intent.action.SENDTO -d {q('smsto:' + a['numara'])} --es sms_body {q(a['metin'])}")
    return "SMS taslağı açıldı (gönderilmedi)"


def wake(a):
    sh("input keyevent 224")
    if a.get("kaydir"):
        sh("input swipe 540 1800 540 600 200")
    return "ekran uyandırıldı"


def notifications(a):
    out = sh("dumpsys notification --noredact")
    items = re.findall(r"pkg=(\S+).*?android.title=(?:String \()?([^\n]*?)\)?\n.*?android.text=(?:String \()?([^\n]*?)\)?\n", out, re.S)
    return "\n".join(f"{p}: {t} — {x}" for p, t, x in items[:30]) or "(bildirim yok / okunamadı)"


def screen_size(a):
    return sh("wm size").strip()


def S(props=None, req=None):
    return {"type": "object", "properties": props or {}, "required": req or []}


STR, NUM = {"type": "string"}, {"type": "number"}
TOOLS = {
    "cihazlar": (devices, "Bağlı Android cihazları listeler.", S()),
    "baglan": (connect, "Kablosuz ADB ile telefona bağlanır (ip:port).", S({"adres": STR}, ["adres"])),
    "eslestir": (pair, "Kablosuz hata ayıklama eşleştirmesi (ip:port + 6 haneli kod).", S({"adres": STR, "kod": STR}, ["adres", "kod"])),
    "ekran_goruntusu": (screenshot, "Telefon ekranının görüntüsünü alır.", S()),
    "ekran_ogeleri": (ui, "Ekrandaki metin/tıklanabilir öğeleri koordinatlarıyla listeler (görüntüden daha güvenilir).", S()),
    "dokun": (tap, "Verilen x,y koordinatına dokunur.", S({"x": NUM, "y": NUM}, ["x", "y"])),
    "metne_dokun": (tap_text, "Ekranda verilen metni içeren öğeye dokunur.", S({"metin": STR}, ["metin"])),
    "kaydir": (swipe, "Kaydırma hareketi.", S({"x1": NUM, "y1": NUM, "x2": NUM, "y2": NUM, "sure_ms": NUM}, ["x1", "y1", "x2", "y2"])),
    "yaz": (type_text, "Odaktaki alana metin yazar.", S({"metin": STR}, ["metin"])),
    "tus": (key, "Donanım/sistem tuşu: " + ", ".join(KEYS), S({"tus": STR}, ["tus"])),
    "uygulama_ac": (open_app, "Paket adıyla uygulama açar (ör. com.whatsapp).", S({"paket": STR}, ["paket"])),
    "uygulamalar": (list_apps, "Yüklü kullanıcı uygulamalarının paket adları.", S()),
    "url_ac": (open_url, "Bir bağlantıyı telefonda açar.", S({"url": STR}, ["url"])),
    "ara": (dial, "Çeviriciyi numarayla açar; aramayı BAŞLATMAZ.", S({"numara": STR}, ["numara"])),
    "sms_taslagi": (sms_draft, "SMS taslağı açar; GÖNDERMEZ.", S({"numara": STR, "metin": STR}, ["numara", "metin"])),
    "uyandir": (wake, "Ekranı uyandırır (kaydir=true ile kilit ekranını kaydırır; PIN girmez).", S({"kaydir": {"type": "boolean"}})),
    "bildirimler": (notifications, "Bildirim başlıklarını/metinlerini okur.", S()),
    "ekran_boyutu": (screen_size, "Ekran çözünürlüğü.", S()),
}


# ---------- MCP / JSON-RPC ----------
def reply(i, result=None, error=None):
    msg = {"jsonrpc": "2.0", "id": i}
    msg.update({"error": error} if error else {"result": result})
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()


def handle(m):
    meth, i = m.get("method"), m.get("id")
    if i is None:
        return  # bildirim
    if meth == "initialize":
        reply(i, {"protocolVersion": m["params"].get("protocolVersion", "2024-11-05"),
                  "capabilities": {"tools": {}}, "serverInfo": {"name": "telefon", "version": "0.1.0"}})
    elif meth == "tools/list":
        reply(i, {"tools": [{"name": n, "description": d, "inputSchema": s} for n, (_, d, s) in TOOLS.items()]})
    elif meth == "tools/call":
        name, args = m["params"]["name"], m["params"].get("arguments") or {}
        try:
            res = TOOLS[name][0](args)
            content = res if isinstance(res, list) else [{"type": "text", "text": res}]
            reply(i, {"content": content})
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
