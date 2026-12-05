# Telefon eklentisi (Android)

Claude Code'un Android telefonunu ADB ile kullanmasını sağlar. Ekran görüntüsü, ekran öğelerini okuma,
dokunma/kaydırma/yazma, uygulama açma, URL açma, çevirici ve SMS taslağı, bildirim okuma.
Arama ve SMS **yalnızca hazırlanır**; son adım için Claude kullanıcıdan onay ister.

## Kurulum

**Bilgisayarda:** Android platform-tools kur (`adb` PATH'te olsun).

**Telefonda (Android 11+):** Ayarlar → Geliştirici seçenekleri → *Kablosuz hata ayıklama* aç →
*Eşleştirme koduyla eşleştir* → bilgisayarda:

    adb pair IP:EŞLEŞTİRME_PORTU      # kodu gir
    adb connect IP:BAĞLANTI_PORTU

(Claude'a da "telefona bağlan" diyip `eslestir` / `baglan` araçlarını kullandırabilirsin.)

**Evin dışından:** Hem bilgisayara hem telefona Tailscale kur; telefonun Tailscale IP'siyle bağlan.

**Eklentiyi ekle (Claude Code):**

    /plugin marketplace add eyp7824/turkuaz3d-web   # marketplace.json telefon-eklentisi/ içinde
    # ya da yerelde: /plugin marketplace add ./telefon-eklentisi
    /plugin install telefon@turkuaz-eklentiler

Birden fazla cihaz varsa `TELEFON_SERIAL=ip:port` ortam değişkenini ayarla.

## Notlar
- Türkçe karakterli yazım için telefona *ADBKeyBoard* uygulaması gerekir (ASCII metin onsuz çalışır).
- Kilit açma (PIN/parmak izi) bilerek yok; `uyandir` yalnızca ekranı açar.
- Bu eklenti telefona tam erişim verir; yalnızca güvendiğin bilgisayarda kullan.
- Eller kullanılamıyorsa: Claude mobil/masaüstü uygulamasındaki sesli konuşma ile birlikte kullanılabilir.
