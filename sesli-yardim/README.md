# Sesli Yardım — Android kaynak projesi

**Durum:** Kaynak kod prototipi. Android SDK ve internet bağlantılı bağımlılık indirme ortamı bulunmadığından APK derlenmedi, telefonda denenmedi. Kullanıma hazır bir erişilebilirlik ürünü değildir.

## Kapsam
- Android 10+ hedefi; ARM cihazlar. APK'da internet izni yok. Vosk Türkçe ASR ve konuşmacı vektörü, Piper DFKI Türkçe ses (Sherpa-ONNX). Model ve AAR derleme öncesi indirilir; kullanım sırasında indirme gerekmez.
- Ekran kapalıyken aktif mikrofon foreground service; kullanıcı görünür ekrandan başlatır, kalıcı bildirim gösterilir. Yeniden başlatmadan sonra elle başlatma gerekir. Xiaomi/HyperOS arka plan kısıtları ve Android mikrofon önceliği gerçek cihazda test edilmelidir.
- Beş uzun ses örneğiyle konuşmacı profili; ham kayıt saklanmaz. Vektörler uygulama özel depolamasında. Eşik deneysel, kalibrasyon gerektirir; kısa kelimeler, konuşma engeli ve kayıtla taklit sorun oluşturabilir. Güvenli kimlik doğrulama değildir.
- Varsayılan telefon uygulaması rolü: gelen arama ismi, cevapla/reddet, normal arama ekranı, hoparlör, DTMF. Bluetooth, çift SIM seçimi, çoklu arama ve çağrı bekletme eksik/test edilmemiştir. Aktif görüşmede ASR duraklatılır. Sistem zil sesi ile anons çakışması test edilmelidir.
- Varsayılan uyandırma sözcüğü Asistan (Türkçe ASR sözlüğü nedeniyle). ChatGPT ayardan seçilebilir, doğruluğu garanti değil. Özel isimler rehberde açıkça eşlenir; belirsiz eşleşmede aramaz. Sesli onay varsayılan açık, ayardan kapatılabilir.
- Erişilebilir büyük kontroller ve sistem yazı boyutu. Kadın ses modeli bu sürümde yok; onaylanan DFKI modeline öncelik verildi.
- Normal telefon şebekesi gereklidir. Acil yardım sistemi değildir; 112 gibi acil numaralar için sistem telefon uygulaması kullanılmalıdır.

## Derleme
JDK 17, Android SDK 35, Gradle 8.9 gerekir. İnternet yalnızca geliştirici bilgisayarında derleme bağımlılıkları ve modelleri indirmek için gereklidir.

```
bash scripts/prepare-models.sh
gradle :app:testDebugUnitTest :app:assembleDebug
```
APK: `app/build/outputs/apk/debug/app-debug.apk`. Bu komutlar burada çalıştırılmadı. APK debug imzalıdır; yayın için bağımsız imzalama anahtarı gerekir. Dahili GitHub Actions iş akışı yeni, özel bir depoya yüklenip çalıştırılabilir. Depo oluşturulmadı, iş akışı tetiklenmedi.

## Model ve lisanslar
- https://alphacephei.com/vosk/models (Türkçe ve speaker model Apache 2.0)
- https://k2-fsa.github.io/sherpa/onnx/tts/all/Turkish/vits-piper-tr_TR-dfki-medium.html
- https://huggingface.co/rhasspy/piper-voices/tree/main/tr/tr_TR/dfki/medium (DFKI model card ve lisansını dağıtımdan önce kontrol edin; yeniden dağıtım/ticari kullanım kısıtları olabilir.)
- https://github.com/k2-fsa/sherpa-onnx (runtime)

## Kabul testleri (gerçek cihaz zorunlu)
1. Uçak modu + Wi-Fi kapalı: profil kaydı, ses örneği ve yerel komut tanıma çalışır. Arama için uçak modunu kapatıp mobil veriyi kapalı tutun.
2. Ekranı kilitleyin; 1, 10, 60 dakika sonra güvenilir şekilde komut alın. Redmi/HyperOS pil tasarrufu açık/kapalı ayrı ayrı test edin.
3. Doğru ve farklı sesler, TV sesi ve hoparlörden oynatılan kayıt; yanlış arama olmamalı. Kişiye özel eşik ölçümü.
4. Rehberde olmayan/aynı adlı kişiler, iki numara, Türkçe ekler. Yanlış kişiyi aramamalı.
5. Gelen arama: ekran kilitli, isim anonsu ve cevapla/reddet. Zil sesi, kulaklık, Bluetooth ve ikinci SIM senaryoları.
6. İzin iptali, mikrofon engeli, yeniden başlatma, telefon rolü kaldırma, uzun süre pil tüketimi.
7. Görme/hareket/konuşma güçlüğü bulunan gerçek kullanıcılarla, gözetimli kullanım denemesi.

## Düzeltmeler (derleme denemesi sonrası)
- `ListenService`: Vosk sınıfı `SpkModel` değil `SpeakerModel`.
- `Contacts`: `Phone` sınıfı değer olarak kullanılamaz, `Phone.CONTENT_URI` vb. doğrudan kullanıldı.
- `MainActivity`: `textSize` Float olmalı (`size.toFloat()`).
- `app/build.gradle.kts`: küçük Türkçe Vosk modelinde dosya `asr/final.mdl` yolunda (`asr/am/` yok), kontrol düzeltildi.
- `ListenService`: dinleme durdurulunca yanlış "Dinleme hatası" mesajı gösterilmesi giderildi.
- Yalnızca arm64-v8a. Derleme ve birim test (`CommandsTest`) geçti; gerçek cihazda denenmedi.
