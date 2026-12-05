# Telefon eklentisi (Android, bilgisayarsız)

Claude, telefonundaki **Telefon Köprüsü** uygulamasıyla internet üzerinden doğrudan konuşur. Arada bilgisayar yok.

    Claude --(HTTPS)--> Cloudflare rölesi <--(HTTPS, telefon sürekli dinler)-- Telefon Köprüsü uygulaması

Yapabildikleri: ekranı okuma ve görüntü alma, dokunma/kaydırma, yazma (Türkçe dahil), geri/ana ekran,
uygulama ve bağlantı açma, bildirimleri okuma, çevirici ve SMS taslağı hazırlama, ekranı uyandırma.
Arama ve SMS yalnızca **hazırlanır**; göndermeden önce Claude senden onay ister. PIN/parola girmez.

## Parçalar
| Klasör | Ne |
|---|---|
| `android/` | Telefona kurulan uygulama (Java, erişilebilirlik servisi) |
| `relay/` | Cloudflare Worker rölesi (Durable Object) |
| `server/` + `skills/` | Claude'un kullandığı eklenti (MCP aracı + talimatlar) |

## Kurulum (bir kez)

**1) Gizli anahtar seç:** uzun rastgele bir metin (ör. 40 karakter). Her yerde aynısı kullanılacak.

**2) Röleyi yayınla** (Cloudflare hesabı gerekir). GitHub → Settings → Secrets → Actions'a ekle:
`CLOUDFLARE_API_TOKEN` (Workers düzenleme izni), `CLOUDFLARE_ACCOUNT_ID`, `TELEFON_TOKEN` (1. adımdaki anahtar).
Sonra Actions → *Telefon eklentisi (APK + röle)* → Run workflow. Röle adresi
`https://turkuaz-telefon-role.<hesap>.workers.dev` olur. (Bilgisayarda: `cd relay && npx wrangler secret put TOKEN && npx wrangler deploy`.)

**3) Uygulamayı telefona kur:** aynı workflow'un çıktısındaki `Telefon-Koprusu-APK` dosyasını (app-debug.apk)
telefonda indirip aç ("bilinmeyen kaynaklardan yükle" izni istenirse ver). Uygulamayı aç:
1. Röle adresini ve anahtarı yaz → **Kaydet**
2. **Erişilebilirlik** → *Telefon Köprüsü* → aç
3. **Bildirim erişimi** → *Telefon Köprüsü* → aç

**4) Claude'a bağla:** Claude Code ortamında `TELEFON_ROLE_URL` ve `TELEFON_TOKEN` değişkenlerini ayarla, sonra
`/plugin marketplace add ./telefon-eklentisi` ve `/plugin install telefon@turkuaz-eklentiler`. Bulut oturumunda
ortamın ağ izinlerine röle adresini (`*.workers.dev` alan adı) ekle.

## Redmi / Xiaomi (HyperOS) ayarları
- Uygulama bilgisi → **Pil tasarrufu → Kısıtlama yok**; **Otomatik başlat** açık; son uygulamalarda uygulamayı kilitle.
- Uygulama bilgisi → Diğer izinler → **Arka planda açılır pencere göster** ve **Kilit ekranında göster**: izin ver
  (yoksa uygulama açma komutları arka planda engellenebilir).
- Erişilebilirlik servisi bazen güncellemeden sonra kapanır; kapanırsa tekrar aç.

## Güvenlik
- Erişilebilirlik izni çok güçlüdür: bu uygulama ekrandaki her şeyi okuyup dokunabilir. Anahtarı kimseyle paylaşma;
  anahtarı bilen kişi telefonu yönetebilir. Şüphede anahtarı değiştir (secret + uygulama).
- Kilit açma (PIN/parmak izi) bilerek yok: telefon kilitliyken sadece ekranı uyandırabilir.
- Röle yalnızca anahtarla çalışır, mesajları saklamaz (bellekte, ~25 sn).

## Sınırlar
- Telefon internete bağlı ve ekran kilidi açık olmalı; kilitliyse Claude senden kilidi açmanı ister.
- Banka gibi bazı uygulamalar erişilebilirlik servislerini bilerek engeller; ekranı boş gösterebilir.
