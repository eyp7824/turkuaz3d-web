# Su Tesisatçısı ES: SEO Araştırma ve İçerik Planı

Güncelleme: 3 Aralık 2026

## Önemli sınırlama

Google Keyword Planner, Semrush veya Ahrefs gibi **arama hacmi** veren bir araca erişim yoktu. Aşağıdaki liste, sahada gerçekten kullanılan arama ifadeleridir; **aylık arama sayısı içermez** ve sıralama garantisi vermez. Gerçek hacim için Google Keyword Planner (konum: Türkiye) veya Google Search Console kullanılmalıdır. Site yayına girip sorgu verisi biriktikçe bu plan güncellenmelidir.

## Araştırmadan çıkan bulgular

- **Armut hizmet kategorileri** (tesisat alanında yaygın kullanılan hizmet adları): su tesisatçısı, su tesisatı montaj, su tesisatı döşeme, kaba inşaat su tesisatı, temiz su tesisatı, su tesisatı yenileme, su kaçağı tespiti, kırmadan su kaçağı tespiti, su kaçağı tamiri, vana tamiri, su gideri tamiri, musluk ve batarya tamiri, çeşme tamiri, lavabo altından su kaçırıyor, gömme rezervuar su kaçırıyor, mutfak lavabosu açma.
- **Rakip tesisat siteleri** başlıkları: su tesisatçısı + su kaçağı tespiti + gider açma üçlüsü; "kırmadan dökmeden", "kamera ile arıza tespiti", "termal kamera", "pimaş tıkanıklığı açma", "lavabo tıkanıklığı açma", "petek temizliği", yerden ısıtma kaçağı. İlçe adı eklenerek yazılıyor.
- **Talep verisi (Armut, 2018-2019, eski):** su tesisatı en çok talep edilen hizmetlerden biri; en sık sorun bozuk sifon ve klozet, ikincisi musluk onarımı; talep Haziran'da en yüksek, Şubat'ta en düşük.
- **Teknik içerik:** kırmadan kaçak tespitinde sayaç ve basınç testi, termal kamera, akustik dinleme, izleyici gaz yöntemleri; gömme rezervuar arızalarının çoğu iç takım kaynaklı; makine gideri sorunları hortum, filtre, pompa (cihaz tarafı) veya ortak gider (tesisat tarafı) olarak ayrılıyor; batarya kartuşları 35 mm ve 40 mm ölçüsünde yaygın.
- **Fiyat sayfaları** kullanıcı taleplerine dayalı ve çok değişken; sitede **rakam yazılmadı**.

## Kapsanan konu ve sayfa eşleşmesi

| Arama niyeti | Sayfa |
| --- | --- |
| su tesisatçısı bursa, bursa su tesisatçısı | `/`, `/bursa-su-tesisatcisi/`, 17 ilçe sayfası |
| su kaçağı tespiti, su kaçağı tamiri | `/hizmetler/ariza-tespiti/`, `/hizmetler/boru-onarimi/` |
| kırmadan su kaçağı tespiti | `/rehber/kirmadan-su-kacagi-tespiti-nasil-yapilir/` |
| gider açma, tıkanıklık açma, pimaş | `/hizmetler/gider-acma/` |
| mutfak lavabosu tıkandı | `/rehber/mutfak-gideri-tikanikligi-nasil-acilir/` |
| çamaşır/bulaşık makinesi gideri tıkandı | `/rehber/camasir-bulasik-makinesi-gider-tikanikligi/` |
| gömme rezervuar su kaçırıyor, klozet su akıtıyor | `/rehber/gomme-rezervuar-su-kaciriyor/`, `/hizmetler/klozet-rezervuar-tamiri/` |
| lavabo altından su kaçırıyor | `/rehber/lavabo-altindan-su-kaciriyor/` |
| banyo gideri kokuyor | `/rehber/banyo-gideri-kokuyor/` |
| musluk batarya tamiri, çeşme tamiri | `/hizmetler/musluk-vana-tamiri/` |
| batarya kartuşu değişimi | `/rehber/batarya-kartusu-nasil-degistirilir/` |
| su sayacı dönüyor, su faturası yüksek | `/rehber/su-sayaci-donuyor-kacak/` |
| kaba inşaat su tesisatı, su tesisatı döşeme, anahtar teslim | `/hizmetler/insaat-su-tesisati/`, `/rehber/insaatta-su-tesisati-asamalari/` |
| su tesisatı yenileme, PPR boru | `/hizmetler/eski-tesisat-yenileme/`, `/rehber/ppr-boru-nedir/` |
| pis su tesisatı | `/hizmetler/pis-su-tesisati/` |
| acil / 7/24 su tesisatçısı | `/hizmetler/acil-su-tesisatcisi/` |
| tesisatçı fiyatları, tesisatçı seçimi | `/rehber/su-tesisatcisi-ucretleri-neye-gore-belirlenir/`, `/rehber/tesisatci-secerken-dikkat-edilmesi-gerekenler/` |
| yazlık tesisat kontrolü | `/rehber/yazlik-ev-su-tesisati-kontrolu/` |

## Dürüstlük kuralları (sitede uygulanan)

- Cihaz iddiası yok: termal kamera, ses dinleme vb. yalnızca **yöntem olarak anlatıldı**; işletmenin bu cihazlara sahip olduğu iddia edilmedi. İşletme sahibi hangi cihazları kullandığını doğrularsa hizmet sayfalarına yazılmalıdır.
- Fiyat rakamı, arama hacmi, sıralama, "1 numara" gibi doğrulanamaz iddia yok.
- Yorum sistemi şimdilik KAPALI (`YORUMLAR_AKTIF = False`, build.py). Gerçek yorumlar toplanınca True yapılır; yorumlar yalnızca gerçek müşterilerden gelir (`data/yorumlar.json`), uydurma yorum eklenmez.
- Mahalle sayfaları açılmadı (kapı sayfası riski); mahalleler ilçe sayfalarında.
- Mahalle adları ve uzak ilçeler işletme sahibince doğrulanmalıdır.

## Kaynaklar

- Armut hizmet kategorileri ve fiyat sayfaları: https://armut.com/su-tesisatcisi , https://armut.com/bursa-su-tesisatcisi , https://armut.com/bursa-su-kacagi-tespiti
- Armut talep araştırması (2019): https://indigodergisi.com/2019/09/tamir-su-tesisatcisi-iphone-tamiri
- Kırmadan kaçak tespiti yöntemleri: https://www.habergazetesi.com.tr/su-kacagi-tespiti-nasil-yapiliyor
- Rakip site örnekleri: https://asyatesisat.com/ , https://zorlusutesisat.com/
- Makine su tahliyesi (üretici destek): https://www.arcelik.com.tr/destek/beyaz-esya/camasir-makinesi/camasir-makinesi-suyu-bosaltmiyor

## Yapılacaklar

1. Siteyi yayına alıp Google Search Console'a sitemap'i göndermek.
2. Gerçek sorgu verisi gelince en çok gösterim alan ifadelere göre başlıkları ve yeni rehberleri güncellemek.
3. Müşterilerden yorum toplamak; yapılan işlerden fotoğraf eklemek.
4. Haziran öncesi yaz sezonu içeriklerini (yazlık, klozet, musluk) güncel tutmak.
