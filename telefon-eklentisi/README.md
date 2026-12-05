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

## Redmi / Xiaomi (HyperOS) için ek ayarlar

Redmi Note 15'te dokunma, kaydırma ve yazma için şunlar şart:

1. Ayarlar → Telefon hakkında → **HyperOS sürümü**'ne 7 kez dokun (Geliştirici seçenekleri açılır).
2. Ayarlar → Ek ayarlar → Geliştirici seçenekleri:
   - **USB hata ayıklama** aç
   - **USB hata ayıklama (Güvenlik ayarları)** aç (bunsuz `INJECT_EVENTS` hatası alınır; Mi hesabı ve SIM kart gerekebilir)
   - **Kablosuz hata ayıklama** aç (Wi-Fi'ye bağlıyken)
   - **USB yükleme** aç (isteğe bağlı)
3. Pil tasarrufu: Ayarlar → Uygulamalar → Tüm uygulamalar → ilgili uygulama → Pil → *Kısıtlama yok*; yoksa HyperOS arka planda kapatabilir.
4. Kablosuz hata ayıklama bazen telefon yeniden başlayınca veya Wi-Fi değişince kapanır; yeniden eşleştirmen gerekebilir.

## Notlar
- Türkçe karakterli yazım için telefona *ADBKeyBoard* uygulaması gerekir (ASCII metin onsuz çalışır).
- Kilit açma (PIN/parmak izi) bilerek yok; `uyandir` yalnızca ekranı açar.
- Bu eklenti telefona tam erişim verir; yalnızca güvendiğin bilgisayarda kullan.
- Eller kullanılamıyorsa: Claude mobil/masaüstü uygulamasındaki sesli konuşma ile birlikte kullanılabilir.
