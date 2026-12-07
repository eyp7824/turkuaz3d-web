#!/usr/bin/env python3
"""Su Tesisatçısı ES statik site üretici.

Çalıştır:  python3 build.py
Tüm sayfaları, sitemap.xml ve robots.txt dosyalarını bu klasöre yazar.
Yorumlar data/yorumlar.json dosyasından okunur (yalnızca gerçek, onaylı müşteri yorumları).
Yeni bir bölge veya hizmet eklemeden önce işletmenin gerçekten o hizmeti
verdiğinden emin olun (uydurma kapsam iddiası Google profilinin askıya
alınmasına neden olabilir).
"""
import os, html

SITE = "https://sutesisatcisies.com"
TEL = "0531 854 75 21"
TEL_LINK = "+905318547521"
WA = "https://wa.me/905318547521?text=Merhaba%2C%20su%20tesisat%C4%B1%20ar%C4%B1zas%C4%B1%20i%C3%A7in%20bilgi%20almak%20istiyorum."
LASTMOD = "2026-12-03"
OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- HİZMETLER
SERVICES = [
 dict(slug="acil-su-tesisatcisi", ad="Acil Su Tesisatçısı", ikon="🚨",
  kisa="Ani su kaçağı, patlayan boru ve bekleyemeyecek arızalara hızlı müdahale.",
  title="Acil Su Tesisatçısı Bursa | Patlak Boru, Su Kaçağı | Su Tesisatçısı ES",
  desc="Bursa'da acil su tesisatçısı: patlayan boru, ani su kaçağı ve tesisat arızalarında hızlı müdahale. Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri. Ara: 0531 854 75 21.",
  h1="Bursa Acil Su Tesisatçısı",
  giris="Gece yarısı patlayan bir boru ya da tavandan damlayan su beklemeyi kaldırmaz. Su Tesisatçısı ES, Bursa'da acil tesisat arızalarında arayan müşterinin adresine gelip arızayı yerinde tespit eder ve onarır.",
  bolumler=[
   ("Acil durumda ilk yapmanız gerekenler","Arıza fark ettiğinizde önce evin ana su vanasını kapatın; vana genellikle su sayacının yanında ya da bina girişindedir. Elektrik prizlerine ve cihazlara su ulaştıysa sigortayı kapatın. Ardından bizi arayıp arızayı kısaca anlatın: ekip ne ile geleceğini önceden bilsin."),
   ("Hangi arızalara acil müdahale ediyoruz?","Patlayan veya çatlayan borular, bağlantı noktalarından fışkıran su, musluk ya da vana gövdesinden akan su, duvar ve tavandan sızan su ve ani basınç kaybı bu kapsamdadır. Her arıza yerinde görülmeden kesin çözüm vaat edilemez; ekibimiz önce sorunun kaynağını bulur, ardından onarımı yapar."),
   ("Çalışma saatleri","Pazartesi, salı, çarşamba, perşembe ve cumartesi günleri 24 saat; cuma 06:30-00:00; pazar 08:00-17:00 arasında hizmet veriyoruz. Telefon açıksa ulaşabilirsiniz; yoğunlukta WhatsApp'tan yazmanız da yeterli."),
  ],
  madde=["Patlayan veya çatlayan boru","Bağlantı yerlerinden su kaçağı","Duvar, tavan veya zeminde sızıntı","Musluk ve vana gövdesinden akan su","Ani basınç düşüşü veya su kesilmesi"],
  sss=[("Acil arızada ne kadar sürede gelirsiniz?","Süre bulunduğunuz mahalleye ve o anki yoğunluğa göre değişir. Aradığınızda adresinizi öğrenip tahmini varış bilgisini söyleriz; kesin süre vaat etmiyoruz."),
       ("Gece de çağırabilir miyim?","Pazartesi-perşembe ve cumartesi günleri 24 saat hizmet veriyoruz. Cuma ve pazar günlerinin saatleri farklıdır, çalışma saatleri bölümüne bakın."),
       ("Önce fiyat öğrenebilir miyim?","Evet. Arızayı telefonla veya WhatsApp'tan anlatırsanız tahmini ücret hakkında bilgi veririz. Kesin tutar, arıza yerinde görüldükten sonra netleşir.")]),
 dict(slug="boru-onarimi", ad="Boru Onarımı", ikon="🔧",
  kisa="Çatlak, kaçak veya paslanmış boruların onarımı ve yenilenmesi.",
  title="Boru Onarımı Bursa | Patlak ve Kaçak Boru Tamiri | Su Tesisatçısı ES",
  desc="Bursa'da su borusu onarımı: çatlak, kaçak, paslanmış ve patlak boruların tamiri, borulama. Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri. Ara: 0531 854 75 21.",
  h1="Bursa Boru Onarımı ve Borulama",
  giris="Su borusundaki küçük bir kaçak zamanla duvar nemine, boya dökülmesine ve yüksek su faturasına yol açar. Boru onarımında amacımız sorunu geçici değil, kaynağında çözmektir.",
  bolumler=[
   ("Boru sorunları nasıl anlaşılır?","Su sayacı hiçbir musluk açık değilken dönüyorsa, duvarda leke ya da küf oluşuyorsa, zeminde nem varsa ya da su faturanız sebepsiz artıyorsa tesisatta kaçak olabilir. Bu belirtilerden biri varsa vakit kaybetmeden arayın."),
   ("Onarım mı, yenileme mi?","Kaçak tek bir bağlantıdaysa onarım yeterli olabilir. Boru yaygın biçimde paslanmış veya yaşlanmışsa parça parça onarım tekrar arıza çıkarabilir; bu durumda ilgili hattın yenilenmesini seçenekleriyle birlikte anlatırız. Karar, yerinde görerek verilir."),
   ("Bakım ve tekrar arızayı önleme","Onarımdan sonra bağlantıları ve çevresindeki hattı kontrol ederiz. Eski binalarda sorun çoğu zaman tek noktada kalmaz; bu yüzden onarım sırasında gördüğümüz diğer riskleri de size bildiririz."),
  ],
  madde=["Çatlak ve patlak boru onarımı","Bağlantı ve ek yerlerinde kaçak","Paslanmış boru hatlarının yenilenmesi","Duvar içi ve görünür hat onarımı","Onarım sonrası kontrol"],
  sss=[("Duvar içindeki kaçağı bulabilir misiniz?","Belirtilere ve hattın yönüne bakarak kaçağın muhtemel yerini yerinde değerlendiririz. Bazı durumlarda kesin yer ancak kontrollü açım sırasında netleşir."),
       ("Boru onarımı ne kadar sürer?","Arızanın yerine ve boru tipine bağlıdır. Basit bir bağlantı onarımı kısa sürer; hat yenileme daha uzundur. Tahmini süreyi yerinde söyleriz."),
       ("Tesisatın tamamını yenilemek gerekir mi?","Her zaman değil. Önce arızanın sınırlı mı yaygın mı olduğuna bakarız ve gereksiz masraf çıkarmamaya çalışırız.")]),
 dict(slug="musluk-vana-tamiri", ad="Musluk ve Vana Tamiri", ikon="🚰",
  kisa="Damlatan musluk, çalışmayan vana ve batarya sorunlarının giderilmesi.",
  title="Musluk ve Vana Tamiri Bursa | Batarya, Damlatan Musluk | Su Tesisatçısı ES",
  desc="Bursa'da musluk, batarya ve vana tamiri: damlatan musluk, sıkışan vana, su kaçıran batarya onarımı ve değişimi. Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri.",
  h1="Bursa Musluk ve Vana Tamiri",
  giris="Damlayan bir musluk küçük görünür ama gün boyu fark ettirmeden su boşa akıtır. Çalışmayan bir vana ise acil durumda suyu kesemediğiniz anlamına gelir. Her ikisi de basit müdahalelerle çözülebilir.",
  bolumler=[
   ("Damlatan musluk ve batarya","Musluk damlatıyorsa çoğu zaman içindeki conta ya da kartuş yıpranmıştır. Kimi zaman onarım yeterli olur, kimi zaman bataryanın değişmesi daha ekonomik çıkar. Ne gerektiğini yerinde söyleriz."),
   ("Sıkışan veya su kaçıran vana","Ana vana, daire girişi vanası ve küvet ya da lavabo altındaki küçük vanalar uzun süre kullanılmayınca sıkışabilir. Acil bir kaçak anında kapanmayan vana büyük hasara yol açar. Bu yüzden vanaları bir kez kontrol ettirmenizi öneririz."),
   ("Değişim gerekiyorsa","Yeni musluk, batarya veya vana takılacaksa ürünü kendiniz alabilir ya da hangi tipin uygun olduğunu bizden öğrenebilirsiniz. Montajı aynı ziyarette tamamlarız."),
  ],
  madde=["Damlatan musluk onarımı","Batarya conta ve kartuş değişimi","Batarya montajı ve değişimi","Sıkışan ve kaçıran vana tamiri","Daire ve ana vana kontrolü"],
  sss=[("Musluk neden damlatır?","En sık neden içteki contanın veya kartuşun aşınmasıdır. Kireç birikimi de kapanmayı engelleyebilir."),
       ("Batarya değişimi mi onarım mı?","Batarya gövdesi sağlamsa genellikle iç parça değişimi yeterlidir. Gövde çatlamış, paslanmış veya parçası bulunmuyorsa değişim daha mantıklıdır."),
       ("Vanayı ben kapatamıyorsam ne yapmalıyım?","Zorlamayın; kırılırsa kaçak büyür. Binanın ana vanasını kapatıp bizi arayın.")]),
 dict(slug="tesisat-montaji", ad="Tesisat Montajı", ikon="🏠",
  kisa="Yeni ev, daire ve iş yerleri için su tesisatı montajı.",
  title="Su Tesisatı Montajı Bursa | Daire ve İş Yeri | Su Tesisatçısı ES",
  desc="Bursa'da su tesisatı montajı: yeni daire, ev, tadilat ve iş yerleri için tesisat döşeme ve bağlantı işleri. Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri.",
  h1="Bursa Su Tesisatı Montajı",
  giris="Yeni bir daire, yenilenen bir banyo ya da kurulacak bir iş yeri için su tesisatı baştan doğru yapılırsa yıllarca sorun çıkarmaz. Montaj işlerinde ölçü, bağlantı ve kontrol aşamalarına özen gösteririz.",
  bolumler=[
   ("Hangi işlerde montaj yapıyoruz?","Yeni yapılan veya tadilattaki daire ve evlerde su hattının döşenmesi, banyo ve mutfak noktalarının bağlanması, iş yerlerinde lavabo ve su noktası kurulumları bu kapsamdadır."),
   ("Tadilat öncesi görüşme","Tadilata başlamadan önce suyun nereden alınıp nereye gideceğini birlikte planlamak, sonradan duvar-zemin kırmayı önler. Telefonla ya da yerinde keşifle bilgi verebiliriz."),
   ("Montaj sonrası kontrol","İş bittikten sonra bağlantıları basınç altında kontrol ederiz; ilk günlerde sızıntı görürseniz tekrar bakarız."),
  ],
  madde=["Yeni daire ve ev su tesisatı","Banyo ve mutfak tesisat yenileme","Lavabo, batarya ve vana montajı","İş yeri su noktası kurulumu","Montaj sonrası sızdırmazlık kontrolü"],
  sss=[("Tadilat için keşif yapıyor musunuz?","Evet, yerinde görerek ne yapılacağını ve yaklaşık maliyeti anlatırız."),
       ("Malzemeyi kim temin ediyor?","Duruma göre değişir. Hangisinin size daha uygun olduğunu görüşmede netleştiririz."),
       ("İş yerlerine de montaj yapıyor musunuz?","Evet. Ev ve iş yerlerinde su tesisatı hizmeti veriyoruz.")]),
 dict(slug="ariza-tespiti", ad="Arıza Tespiti", ikon="🔍",
  kisa="Sorunun kaynağını doğru tespit ederek gereksiz masrafı önleriz.",
  title="Su Tesisatı Arıza Tespiti Bursa | Su Kaçağı Nerede? | Su Tesisatçısı ES",
  desc="Bursa'da su tesisatı arıza tespiti: sayaç döner, duvar nemli, fatura yüksek mi? Kaçağın kaynağını yerinde tespit ediyoruz. Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri.",
  h1="Bursa Su Tesisatı Arıza Tespiti",
  giris="Arızanın nerede olduğu bilinmeden yapılan onarım pahalıya patlar. Önce doğru teşhis, sonra gereken kadar müdahale: Arıza tespiti hizmetimizin mantığı budur.",
  bolumler=[
   ("Ne zaman arıza tespiti gerekir?","Su sayacı tüm musluklar kapalıyken dönüyorsa, tavan ya da duvarda leke, küf veya nem varsa, su basıncı sebepsiz düşüyorsa, ya da faturanız kullanımınıza göre çok yüksek geliyorsa tesisatta kaçak olabilir."),
   ("Nasıl çalışıyoruz?","Önce size belirtileri sorarız, ardından yerinde hattı ve bağlantıları kontrol ederek sorunun olası kaynağını daraltırız. Bulduğumuz arızayı ve çözüm seçeneklerini onarıma başlamadan önce anlatırız."),
   ("Tespitten sonra","Arıza basitse aynı ziyarette onarabiliriz. Daha kapsamlı bir müdahale gerekiyorsa size seçenekleri ve tahmini bilgiyi veririz; karar sizindir."),
  ],
  madde=["Sayaç testi ile kaçak şüphesi kontrolü","Duvar ve tavan sızıntısı değerlendirmesi","Basınç düşüklüğü nedeninin araştırılması","Yüksek su faturasının olası sebepleri","Tespit sonrası onarım seçenekleri"],
  sss=[("Sayacım dönüyor, kaçak mı var?","Tüm musluk ve cihazlar kapalıyken sayaç dönüyorsa büyük ihtimalle bir kaçak vardır. Bizi arayın, yerinde bakalım."),
       ("Su faturam neden yüksek geldi?","Sebep kaçak olabileceği gibi kullanım artışı veya sayaç sorunu da olabilir. Tesisatı kontrol ederek kaçak ihtimalini eleriz."),
       ("Duvarı kırmadan bulabilir misiniz?","Belirtilere göre mümkün olduğunca az müdahale ile bulmaya çalışırız; kesin yer bazen kontrollü açımla anlaşılır.")]),
 dict(slug="tesisat-bakimi", ad="Tesisat Bakımı", ikon="🛠️",
  kisa="Arızaları oluşmadan önlemek için düzenli kontrol ve bakım.",
  title="Su Tesisatı Bakımı Bursa | Kontrol ve Önleyici Bakım | Su Tesisatçısı ES",
  desc="Bursa'da su tesisatı bakımı: vana, bağlantı ve boru kontrolü ile arızaları oluşmadan önleyin. Ev ve iş yerleri için. Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri.",
  h1="Bursa Su Tesisatı Bakımı ve Kontrolü",
  giris="Tesisat arızaları çoğu zaman bir anda değil, haftalar süren küçük sızıntılarla başlar. Düzenli kontrol, acil çağrı ve büyük onarım masrafını azaltır.",
  bolumler=[
   ("Bakımda neye bakıyoruz?","Ana vana ve daire vanalarının çalışması, görünür bağlantı ve ek yerleri, musluk ve bataryaların sızdırmazlığı ve boru çevresinde nem veya paslanma izleri kontrol edilir."),
   ("Kimler için uygun?","Uzun süre kapalı kalan yazlık veya ikinci konutlar, eski binalardaki daireler, kiracı değişen evler ve iş yerleri için kontrol önemlidir. Özellikle uzun süre boş kalan evlerde sezon başında kontrol yaptırmak akıllıca olur."),
   ("Ne sıklıkla?","Kesin bir takvim yoktur; binanın yaşına ve kullanımına göre değişir. Genel olarak yılda bir kez göz atılması, ciddi arızaları erken yakalamaya yardımcı olur."),
  ],
  madde=["Ana vana ve daire vanası kontrolü","Bağlantı ve ek yeri kontrolü","Musluk ve batarya sızdırmazlık kontrolü","Pas ve nem izi değerlendirmesi","Kontrol sonrası kısa rapor ve öneriler"],
  sss=[("Bakım gerçekten gerekli mi?","Arıza çıkmadan yapılan kontrol, küçük bir sızıntıyı büyümeden yakalayabilir. Zorunlu değil, ama masraf ve hasar riskini azaltır."),
       ("Yazlık evimi sezon başında kontrol ettirebilir miyim?","Evet. Uzun süre kapalı kalan evlerde sezon başı kontrol faydalıdır. Mudanya ve çevresindeki yazlıklar için bize ulaşabilirsiniz."),
       ("Bakım için randevu gerekir mi?","Önceden arayıp uygun bir zaman konuşmak en rahatı.")]),
]

from icerik_ek import NEW_SERVICES, GUIDES
from gorseller import icon, write_assets
write_assets(OUT)
from anahtar_ek import EK_BOLUMLER, EK_SSS, GUIDES2, KONULAR
GUIDES = GUIDES + GUIDES2
_ORDER=["insaat-su-tesisati","acil-su-tesisatcisi","gider-acma","boru-onarimi","ariza-tespiti","musluk-vana-tamiri",
        "klozet-rezervuar-tamiri","pis-su-tesisati","banyo-mutfak-tesisati","tesisat-montaji","eski-tesisat-yenileme","tesisat-bakimi"]
SERVICES = sorted(SERVICES+NEW_SERVICES, key=lambda x:_ORDER.index(x["slug"]))
for _s in SERVICES:
    _s["bolumler"] = list(_s["bolumler"]) + EK_BOLUMLER.get(_s["slug"], [])
    _s["sss"] = list(_s["sss"]) + EK_SSS.get(_s["slug"], [])
    if _s["slug"]=="ariza-tespiti":
        _s["ad"]="Su Kaçağı ve Arıza Tespiti"
        _s["h1"]="Bursa Su Kaçağı Tespiti ve Su Tesisatı Arıza Tespiti"
        _s["title"]="Su Kaçağı Tespiti Bursa | Arıza Tespiti, Sayaç Dönüyor | Su Tesisatçısı ES"
        _s["desc"]="Bursa'da su kaçağı tespiti ve su tesisatı arıza tespiti: sayaç dönüyor, duvar nemli, fatura yüksek mi? Kaçağın kaynağını yerinde buluyoruz. Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri."

# ---------------------------------------------------------------- BÖLGELER
# mahalleler: yalnızca Google işletme profilinde listelenenler.
DISTRICTS = [
 dict(slug="mudanya", ad="Mudanya",
  giris="Su Tesisatçısı ES, Mudanya merkezli çalışır; bu yüzden ilçenin mahallelerine en kolay ve hızlı ulaştığımız bölge burasıdır.",
  ozel="Deniz kıyısındaki ilçelerde nem ve tuzlu hava, açıkta kalan boru ve bağlantı parçalarının daha çabuk paslanmasına yol açabilir. Mudanya'da çok sayıda yazlık ve ikinci konut da bulunur; uzun süre kapalı kalan evlerde sezon başında su açıldığında kaçaklar ortaya çıkabilir. Bu yüzden sezon öncesi tesisat kontrolü Mudanya'da özellikle işe yarar.",
  mah=[("Bademli","Mudanya'nın Bademli mahallesinde ev ve yazlıklarda tesisat arızası, boru onarımı ve musluk tamiri için arayabilirsiniz."),
       ("Güzelyalı Burgaz","Güzelyalı ve Burgaz çevresinde, özellikle sezonluk kullanılan evlerde sezon başı kontrol ve kaçak tespiti yapıyoruz.")],
  sss=[("Mudanya'da acil su tesisatçısı arıyorum, ne yapmalıyım?","Ana vanayı kapatıp 0531 854 75 21 numarasını arayın. Mudanya merkezli çalıştığımız için bu ilçede genellikle en kısa sürede ulaşmaya çalışırız; kesin süre adrese göre değişir."),
       ("Yazlığımın tesisatını sezon başında kontrol ettirebilir miyim?","Evet. Mudanya'daki yazlık ve ikinci konutlarda sezon başı kontrol yapıyoruz.")]),
 dict(slug="nilufer", ad="Nilüfer",
  giris="Nilüfer'de ev ve iş yerlerinde su tesisatı arızalarına, boru onarımına ve montaj işlerine gidiyoruz.",
  ozel="Nilüfer'de çok katlı apartman ve site tipi yapılar yaygındır. Bu binalarda bir dairedeki sızıntı alt dairelere de zarar verebildiği için acil müdahale ve doğru arıza tespiti önem kazanır. Site ve apartman yönetimleri için ortak alan arızalarında da bizi arayabilirsiniz.",
  mah=[("Esentepe","Esentepe'de daire, site ve iş yerlerinde su kaçağı, musluk-vana tamiri ve tesisat montajı hizmeti veriyoruz."),
       ("Minareliçavuş","Minareliçavuş çevresindeki konutlarda acil tesisat arızaları ve boru onarımı için bize ulaşabilirsiniz.")],
  sss=[("Nilüfer'de apartman yönetimi olarak hizmet alabilir miyiz?","Evet, ortak alan ve bina tesisatı arızaları için de arayabilirsiniz; önce arızayı telefonda anlatmanız yeterli."),
       ("Alt komşuya su sızıyor, ne yapayım?","Önce dairenizin ve gerekirse binanın vanasını kapatın, sonra bizi arayın. Kaçağın kaynağını bulup onarırız.")]),
 dict(slug="osmangazi", ad="Osmangazi",
  giris="Osmangazi (Osman Gazi), Bursa'nın merkez ilçesi ve hizmet verdiğimiz en geniş bölgedir; birçok mahallesine su tesisatı arızalarında ulaşıyoruz.",
  ozel="Merkez ilçelerde eski binaların oranı yüksektir. Yaşı ilerlemiş binalarda boru ve vanalar paslanıp zayıflayabilir; küçük bir arıza zincirleme sorun yaratabilir. Osmangazi'de hem eski hem yeni yapılarda kaçak tespiti, boru onarımı ve vana değişimi yapıyoruz.",
  mah=[("Yunuseli","Yunuseli'nde daire ve müstakil evlerde acil su kaçağı, boru onarımı ve musluk tamiri için arayabilirsiniz."),
       ("Gündoğdu","Gündoğdu'da su tesisatı arızası, vana tamiri ve tesisat montajı hizmeti veriyoruz."),
       ("Akpınar","Akpınar mahallesinde su kaçağı ve boru arızalarına müdahale ediyoruz."),
       ("Hamitler","Hamitler çevresinde evlere yönelik su tesisatı onarımı ve arıza tespiti yapıyoruz."),
       ("Hürriyet","Hürriyet mahallesinde acil tesisat arızaları, musluk ve vana tamiri için bize ulaşabilirsiniz."),
       ("Güneştepe","Güneştepe'de boru onarımı, kaçak tespiti ve bakım hizmeti sunuyoruz."),
       ("Bağlarbaşı","Bağlarbaşı'nda su tesisatı arızalarında ev ve iş yerlerine geliyoruz."),
       ("Emek Adnan Menderes","Emek Adnan Menderes mahallesinde acil su kaçağı ve tesisat tamiri hizmeti veriyoruz."),
       ("Dereçavuşköy","Dereçavuşköy'de su tesisatı arıza ve onarım işleri için bizi arayabilirsiniz."),
       ("Küçükbalıklı","Küçükbalıklı'da boru onarımı, musluk-vana tamiri ve acil arıza hizmeti veriyoruz.")],
  sss=[("Osmangazi'nin tüm mahallelerine geliyor musunuz?","Yukarıdaki mahallelere düzenli olarak gidiyoruz. Listede olmayan bir mahalleniz varsa arayıp sorun."),
       ("Eski binamda boru patladı, onarım yeter mi?","Önce arızanın tek noktada mı yaygın mı olduğuna bakarız. Gerekirse ilgili hattın yenilenmesini öneririz.")]),
 dict(slug="yildirim", ad="Yıldırım",
  giris="Yıldırım'da ev ve iş yerlerinde su tesisatı arızalarına ve onarım işlerine geliyoruz.",
  ozel="Yoğun nüfuslu ve yoğun yapılaşmış ilçelerde bir arıza hızla komşuları da etkileyebilir. Yıldırım'da hem eski hem yeni konutlarda acil arıza müdahalesi, boru ve musluk onarımı ile vana değişimi yapıyoruz.",
  mah=[],
  sss=[("Yıldırım'da hangi hizmetleri veriyorsunuz?","Acil tesisat arızası, boru onarımı, musluk ve vana tamiri, tesisat montajı, arıza tespiti ve bakım."),
       ("Mahallem listede yok, gelir misiniz?","Yıldırım genelinden talep alıyoruz; adresinizi telefonla ya da WhatsApp'tan iletin, uygunluğu hemen söyleyelim.")]),
 dict(slug="gemlik", ad="Gemlik",
  giris="Gemlik ve çevresinde ev, yazlık ve iş yerlerinde su tesisatı arızası, onarım ve montaj hizmeti veriyoruz.",
  ozel="Gemlik, kıyı şeridi ve sanayi bölgesiyle birlikte hem konut hem de iş yeri tesisatı ihtiyacı olan bir ilçedir. Kıyıda nem ve tuzlu hava boru ve bağlantı parçalarını zamanla etkileyebilir; sezonluk kullanılan evlerde de başlangıçta kaçak çıkabilir.",
  mah=[("Gemlik","Gemlik merkezde acil su kaçağı, boru onarımı ve musluk-vana tamiri için arayabilirsiniz."),
       ("Kurşunlu","Kurşunlu'da ev ve yazlıklarda tesisat arızası, kaçak tespiti ve sezon başı kontrol hizmeti veriyoruz.")],
  sss=[("Gemlik'e geliyor musunuz?","Evet, Gemlik merkez ve Kurşunlu başta olmak üzere ilçede hizmet veriyoruz."),
       ("Yazlıkta su açılınca kaçak çıktı, ne yapmalıyım?","Ana vanayı kapatın ve bizi arayın. Kaçağın yerini bulup onarırız.")]),
]

from bolgeler_ek import DIGER, YAKIN, EXTRA_DISTRICTS
for _d in DISTRICTS:
    _d["diger"]=DIGER.get(_d["slug"],[])
    _d["yakin"]=_d["slug"] in YAKIN
for _d in EXTRA_DISTRICTS:
    _d["diger"]=DIGER.get(_d["slug"],[])
    _d["yakin"]=_d["slug"] in YAKIN
_DORDER=["osmangazi","nilufer","yildirim","mudanya","gemlik","gursu","kestel","yenisehir","orhangazi","karacabey","inegol","mustafakemalpasa","iznik","orhaneli","keles","harmancik","buyukorhan"]
DISTRICTS = sorted(DISTRICTS+EXTRA_DISTRICTS, key=lambda x:_DORDER.index(x["slug"]))

TELEFON_SSS = ("Tahmini ücreti önceden öğrenebilir miyim?",
 "Evet. Arızayı telefonla veya WhatsApp'tan anlatırsanız tahmini ücret hakkında bilgi veririz. Kesin tutar arıza yerinde görüldükten sonra netleşir. Ödeme yalnızca nakit alınmaktadır.")

# ---------------------------------------------------------------- ORTAK
e = html.escape

def jsonld_sss(items):
    import json
    return json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]},
        ensure_ascii=False)

def jsonld_service(s,path):
    import json
    return json.dumps({"@context":"https://schema.org","@type":"Service","name":s["h1"],"serviceType":s["ad"],
      "url":SITE+path,"description":s["desc"],
      "provider":{"@type":"Plumber","name":"Su Tesisatçısı ES","telephone":"+905318547521","url":SITE+"/"},
      "areaServed":[{"@type":"AdministrativeArea","name":d+", Bursa"} for d in [x["ad"] for x in DISTRICTS]]},ensure_ascii=False)

def jsonld_article(g,path):
    import json
    return json.dumps({"@context":"https://schema.org","@type":"Article","headline":g["h1"],"description":g["desc"],
      "mainEntityOfPage":SITE+path,"dateModified":LASTMOD,"datePublished":LASTMOD,"inLanguage":"tr",
      "author":{"@type":"Organization","name":"Su Tesisatçısı ES"},
      "publisher":{"@type":"Organization","name":"Su Tesisatçısı ES","logo":{"@type":"ImageObject","url":SITE+"/assets/logo.png"}}},ensure_ascii=False)

PLUMBER = """{
 "@context":"https://schema.org","@type":"Plumber","name":"Su Tesisatçısı ES",
 "url":"%s/","telephone":"+905318547521","email":"bilgi@sutesisatcisies.com","foundingDate":"2008-02","logo":"%s/assets/logo.png","image":"%s/assets/og.jpg","paymentAccepted":"Cash",
 "description":"Bursa'da anahtar teslim inşaat su tesisatı, gider açma, su kaçağı tespiti, boru onarımı, musluk ve vana tamiri, acil tesisat arızası, pis su tesisatı ve tesisat yenileme.",
 "areaServed":%s,
 "openingHoursSpecification":[
  {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Saturday"],"opens":"00:00","closes":"23:59"},
  {"@type":"OpeningHoursSpecification","dayOfWeek":"Friday","opens":"06:30","closes":"23:59"},
  {"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"08:00","closes":"17:00"}]
}""" % (SITE,SITE,SITE,__import__("json").dumps([{"@type":"AdministrativeArea","name":d["ad"]+", Bursa"} for d in DISTRICTS],ensure_ascii=False))

LOGO = '<img src="/assets/logo-sm.png" width="40" height="40" alt="Su Tesisatçısı ES logosu">'

def crumbs(items):
    import json
    parts=[]
    for i,(n,u) in enumerate(items,1):
        parts.append({"@type":"ListItem","position":i,"name":n,"item":SITE+u})
    ld=json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":parts},ensure_ascii=False)
    vis=" › ".join(f'<a href="{u}">{e(n)}</a>' if i<len(items)-1 else e(n) for i,(n,u) in enumerate(items))
    return f'<div class="wrap crumbs">{vis}</div>', ld

def loc(ad):
    """Bulunma eki: Nilüfer'de, Mudanya'da, Gemlik'te (ünlü ve ünsüz uyumu)."""
    back="aıouAIOU"; front="eiöüEİÖÜ"
    last=next((c for c in reversed(ad) if c in back+front),"e")
    voiceless=ad[-1] in "çfhkpsştÇFHKPSŞT"
    return "'"+("t" if voiceless else "d")+("a" if last in back else "e")

def fit_title(t, n=60):
    parts=t.split(" | ")
    while len(" | ".join(parts))>n and len(parts)>1:
        parts.pop()
    return " | ".join(parts)

def fit_desc(d, n=158):
    if len(d)<=n: return d
    cut=d[:n]
    for sep in (". ", ", ", " "):
        i=cut.rfind(sep)
        if i>90: return cut[:i].rstrip(".,") + "."
    return cut

FOOT_SVC=''.join(f'<a href="/hizmetler/{s["slug"]}/">{s["ad"]}</a>' for s in SERVICES)
FOOT_DST=''.join(f'<a href="/bolgeler/{d["slug"]}/">{d["ad"]}</a>' for d in DISTRICTS)

def page(path, title, desc, body, ld=(), root=False):
    title=fit_title(title); desc=fit_desc(desc)
    if not YORUMLAR_AKTIF:
        for _x in ('<a href="/#yorumlar">Yorumlar</a>','<a href="/yorum-yap/">Yorum Yaz</a>','<a href="/#yorumlar">Müşteri Yorumları</a>'):
            body=body.replace(_x,"")
    scripts="".join(f'<script type="application/ld+json">{x}</script>' for x in ld)
    html_=f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="theme-color" content="#0b2a5b">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:url" content="{SITE}{path}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/style.css?v=3">
{scripts}
</head>
<body>
<div class="topline"><div class="wrap"><span>📍 Mudanya merkezli · Bursa'nın tüm ilçelerine gelir hizmet</span><a href="tel:{TEL_LINK}">☎ {TEL}</a></div></div>
<header><div class="wrap nav">
 <a class="brand" href="/" aria-label="Su Tesisatçısı ES">{LOGO}Su Tesisatçısı ES</a>
 <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="ana-menu" aria-label="Menüyü aç">☰</button>
 <nav class="nav-links" id="ana-menu" aria-label="Ana menü"><a href="/hizmetler/">Hizmetler</a><a href="/bursa-su-tesisatcisi/">Bölgeler</a><a href="/rehber/">Rehber</a><a href="/#yorumlar">Yorumlar</a><a href="/#sss">SSS</a><a href="/#iletisim">İletişim</a></nav>
 <a class="tel" href="tel:{TEL_LINK}">📞 Ara</a>
</div></header>
<script>(function(){{var b=document.querySelector('.menu-toggle'),n=document.getElementById('ana-menu');b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);}});}})();</script>
<main id="top">
{body}
<section class="cta" id="iletisim"><div class="wrap">
 <h2>Hemen Arayın</h2><p class="lead">Arızayı anlatın, size yardımcı olalım.</p>
 <a class="big-tel" href="tel:{TEL_LINK}">{TEL}</a>
 <div class="btns"><a class="btn call" href="tel:{TEL_LINK}">📞 Şimdi Ara</a><a class="btn wa" href="{WA}" rel="noopener">💬 WhatsApp</a></div>
</div></section>
</main>
<footer class="site-footer"><div class="wrap fgrid">
 <div><a class="brand" href="/">{LOGO}Su Tesisatçısı ES</a>
  <p>2008'den beri Bursa'da su tesisatı, gider açma, kaçak tespiti, tamir ve anahtar teslim inşaat tesisatı. Evlere ve iş yerlerine gelir hizmet.</p>
  <p><a href="tel:{TEL_LINK}"><strong>☎ {TEL}</strong></a><br><a href="{WA}" rel="noopener">💬 WhatsApp ile yazın</a><br><a href="mailto:bilgi@sutesisatcisies.com">✉ bilgi@sutesisatcisies.com</a></p></div>
 <div><h3>Hizmetlerimiz</h3><div class="flist">{FOOT_SVC}</div></div>
 <div><h3>Hizmet Bölgeleri</h3><div class="flist two">{FOOT_DST}</div></div>
 <div><h3>Bilgi</h3><div class="flist"><a href="/rehber/">Su Tesisatı Rehberi</a><a href="/#yorumlar">Müşteri Yorumları</a><a href="/yorum-yap/">Yorum Yaz</a><a href="/bursa-su-tesisatcisi/">Bursa Hizmet Bölgeleri</a><a href="/gizlilik-kvkk/">Gizlilik ve KVKK</a></div>
  <h3 style="margin-top:16px">Çalışma Saatleri</h3><p class="fhours">Pzt-Per ve Cmt: 24 saat<br>Cuma: 06:30-00:00<br>Pazar: 08:00-17:00</p></div>
</div><div class="fbottom"><div class="wrap">© 2008–2026 Su Tesisatçısı ES · Mudanya, Bursa · Evlere yönelik hizmet, sabit bir mağaza adresi yoktur.</div></div></footer>
<a class="mail-float" href="mailto:bilgi@sutesisatcisies.com" aria-label="E-posta gönderin: bilgi@sutesisatcisies.com" title="E-posta gönderin"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm9 7.2L4.6 7 4 8l8 5.6L20 8l-.6-1L12 12.2Z"/></svg></a>
<a class="call-float" href="tel:{TEL_LINK}" aria-label="Hemen ara: {TEL}" title="Hemen ara"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8Z"/></svg></a>
<a class="whatsapp-float" href="{WA}" aria-label="WhatsApp ile yazın" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2C8.3 2 2 8.2 2 16c0 2.6.7 5 2 7.1L2.2 30l7.2-1.9c2 1.1 4.3 1.7 6.6 1.7 7.8 0 14-6.3 14-14S23.8 2 16 2Zm0 25.4c-2.1 0-4.1-.6-5.9-1.6l-.4-.2-4.3 1.1 1.2-4.2-.3-.4a11.2 11.2 0 0 1-1.8-6.1C4.5 9.6 9.7 4.5 16 4.5S27.5 9.6 27.5 16 22.3 27.4 16 27.4Zm6.4-8.5c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2s-.8 1-1 1.2c-.2.2-.4.3-.7.1-1.9-1-3.2-2.4-4.2-4.2-.2-.3 0-.5.1-.7.2-.2.4-.5.5-.6.2-.2.2-.4.3-.6 0-.2 0-.4-.1-.6-.1-.2-.7-1.8-1-2.4-.3-.6-.6-.5-.8-.5h-.7c-.2 0-.6.1-.9.5-.3.3-1.2 1.2-1.2 2.9s1.3 3.3 1.5 3.5c.2.2 2.6 4 6.3 5.6.9.4 1.6.6 2.2.7.9.3 1.7.2 2.3.1.7-.1 1.9-.8 2.1-1.6.3-.8.3-1.5.2-1.6s-.3-.2-.6-.4Z"/></svg></a>
</body></html>"""
    if not YORUMLAR_AKTIF:
        for _x in ('<a href="/#yorumlar">Yorumlar</a>','<a href="/yorum-yap/">Yorum Yaz</a>','<a href="/#yorumlar">Müşteri Yorumları</a>'):
            html_=html_.replace(_x,"")
    d=os.path.join(OUT,path.strip("/"))
    os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w",encoding="utf-8").write(html_)

def faq_html(items):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in items)

def link_grid(pairs):
    return '<div class="links">'+"".join(f'<a href="{u}">{e(n)}</a>' for n,u in pairs)+'</div>'

SVC_LINKS=[(s["ad"],f"/hizmetler/{s['slug']}/") for s in SERVICES]
DIST_LINKS=[(d["ad"]+" Su Tesisatçısı",f"/bolgeler/{d['slug']}/") for d in DISTRICTS]
pages=["/"]

HOURS_TABLE="""<table>
<tr><td>Pazartesi</td><td>24 saat</td></tr><tr><td>Salı</td><td>24 saat</td></tr>
<tr><td>Çarşamba</td><td>24 saat</td></tr><tr><td>Perşembe</td><td>24 saat</td></tr>
<tr><td>Cuma</td><td>06:30 – 00:00</td></tr><tr><td>Cumartesi</td><td>24 saat</td></tr>
<tr><td>Pazar</td><td>08:00 – 17:00</td></tr></table>"""

# ---------------------------------------------------------------- YORUMLAR
import json as _json
YORUMLAR_AKTIF = False   # True yapılırsa yorum bölümü, yorum formu ve bağlantıları yeniden açılır.
FORM_ENDPOINT = ""   # İleride bir form servisi (örn. Cloudflare Worker) adresi yazılırsa yorumlar oraya gider.
AYLAR = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
_YP = os.path.join(OUT, "data", "yorumlar.json")
YORUMLAR = _json.load(open(_YP, encoding="utf-8")) if os.path.exists(_YP) else []
_SVC_AD = {s["slug"]: s["ad"] for s in SERVICES}
_DST_AD = {d["slug"]: d["ad"] for d in DISTRICTS}
YORUMLAR = [y for y in YORUMLAR if 1 <= int(y.get("puan", 0)) <= 5 and y.get("yorum")]
YORUMLAR.sort(key=lambda y: y.get("tarih", ""), reverse=True)

def _tarih(t):
    try:
        y, m, d = t.split("-"); return f"{int(d)} {AYLAR[int(m)-1]} {y}"
    except Exception:
        return ""

def yildiz(p):
    return "★" * p + "☆" * (5 - p)

def yorum_kart(y):
    yer = ", ".join(x for x in [y.get("mahalle", ""), _DST_AD.get(y.get("ilce", ""), "")] if x)
    hiz = _SVC_AD.get(y.get("hizmet", ""), "")
    alt = " · ".join(x for x in [hiz, yer, _tarih(y.get("tarih", ""))] if x)
    return (f'<article class="rev"><div class="stars" aria-label="{int(y["puan"])} yıldız">{yildiz(int(y["puan"]))}</div>'
            f'<p>{html.escape(y["yorum"])}</p><div class="rev-by"><strong>{html.escape(y.get("ad","Müşteri"))}</strong>'
            f'<span>{html.escape(alt)}</span></div></article>')

def yorum_ozet(liste):
    if not liste: return ""
    ort = sum(int(y["puan"]) for y in liste) / len(liste)
    return f'<p class="rev-sum"><span class="stars">{yildiz(round(ort))}</span> <strong>{ort:.1f}</strong> / 5 · {len(liste)} müşteri yorumu</p>'

def yorum_cta(hizmet="", ilce=""):
    if not YORUMLAR_AKTIF: return ""
    q = "?" + "&".join(x for x in [f"hizmet={hizmet}" if hizmet else "", f"ilce={ilce}" if ilce else ""] if x) if (hizmet or ilce) else ""
    return (f'<div class="btns" style="justify-content:flex-start;margin-top:14px"><a class="btn call" href="/yorum-yap/{q}">⭐ Yorum Yazın</a></div>')

def yorum_bolumu(limit=6):
    """Ana sayfa yorum bölümü."""
    if not YORUMLAR_AKTIF: return ""
    liste = YORUMLAR[:limit]
    if liste:
        govde = yorum_ozet(YORUMLAR) + '<div class="revgrid">' + "".join(yorum_kart(y) for y in liste) + "</div>"
        if len(YORUMLAR) > limit:
            govde += '<p style="margin-top:14px"><a href="/yorumlar/"><strong>Tüm yorumları gör →</strong></a></p>'
    else:
        govde = '<div class="card"><h3>Hizmet aldınız mı?</h3><p>Deneyiminizi paylaşın; diğer müşterilere yardımcı olun. Yorumunuz kontrol edildikten sonra bu sayfada yayınlanır.</p></div>'
    return (f'<section id="yorumlar"><div class="wrap"><h2>Müşteri Yorumları</h2>'
            f'<p class="lead">Hizmet aldığımız müşterilerin gerçek deneyimleri. Yorumlar yalnızca müşterilerimizden gelir ve kontrol edildikten sonra yayınlanır.</p>'
            f'{govde}{yorum_cta()}</div></section>')

def yorum_blok(hizmet="", ilce=""):
    """Hizmet ve ilçe sayfaları için ilgili yorumlar + çağrı."""
    if not YORUMLAR_AKTIF: return ""
    liste = [y for y in YORUMLAR if (hizmet and y.get("hizmet") == hizmet) or (ilce and y.get("ilce") == ilce)][:4]
    ic = ""
    if liste:
        ic = "<h2>Müşteri yorumları</h2>" + yorum_ozet(liste) + '<div class="revgrid">' + "".join(yorum_kart(y) for y in liste) + "</div>"
    return ic + yorum_cta(hizmet, ilce)

# ---------------------------------------------------------------- ANA SAYFA
home_faq=[
 ("Bursa'nın hangi ilçelerine su tesisatçısı olarak geliyorsunuz?","Bursa'nın tüm ilçelerine hizmet veriyoruz: Osmangazi, Nilüfer, Yıldırım, Mudanya, Gemlik, Gürsu, Kestel, Yenişehir, Orhangazi, Karacabey, İnegöl, Mustafakemalpaşa, İznik, Orhaneli, Keles, Harmancık ve Büyükorhan. Uzak ilçelerde planlı işler için keşifle geliriz."),
 ("Acil su kaçağında ilk ne yapmalıyım?","Önce evin ana su vanasını kapatın, ardından bizi arayın. Elektrik prizlerine su ulaştıysa sigortayı da kapatın."),
 TELEFON_SSS,
 ("Ev dışında iş yerlerine de hizmet veriyor musunuz?","Evet, ev ve iş yerlerinde su tesisatı hizmeti veriyoruz."),
 ("Sıfırdan inşaat için anahtar teslim su tesisatı yapıyor musunuz?","Evet. Temiz su, pis su, kolon hattı, daire içi dağıtım, basınç testi ve armatür montajına kadar tüm aşamaları yapıyoruz."),
 ("Tıkanık gideri açıyor musunuz?","Evet. Lavabo, mutfak, banyo, klozet ve ana gider tıkanıklıklarını açıyoruz."),
]
home_body=f"""
<div class="hero"><div class="wrap hero-grid"><div>
 <h1>Bursa Su Tesisatçısı · Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri</h1>
 <p>Sıfırdan inşaatta anahtar teslim su tesisatı, gider açma, su kaçağı tespiti, boru onarımı, musluk ve vana tamiri. 2008'den beri Bursa'da evlere, inşaatlara ve iş yerlerine gelen deneyimli ekiple güvenli, hızlı ve ekonomik hizmet.</p>
 <div class="btns"><a class="btn call" href="tel:{TEL_LINK}">📞 {TEL}</a><a class="btn wa" href="{WA}" rel="noopener">💬 WhatsApp'tan Yazın</a></div>
 <div class="badges"><span>2008'den beri</span><span>Evinize gelir</span><span>Acil arıza hizmeti</span><span>İnşaat tesisatı</span><span>Gider açma</span></div>
</div><div class="hero-art"><img src="/assets/img/hero-tesisat.svg" width="480" height="360" alt="Su tesisatı: boru hattı, vana, İngiliz anahtarı ve su damlaları çizimi" fetchpriority="high"></div></div></div>

<section id="hizmetler"><div class="wrap">
 <h2>Su Tesisatı Hizmetlerimiz</h2>
 <p class="lead">Yeni inşaattan eski tesisatın yenilenmesine, acil arızadan gider açmaya kadar her hizmetin ayrı sayfasında neleri yaptığımızı ve nasıl çalıştığımızı anlattık.</p>
 <div class="grid">
"""+"".join(f'<a class="card" style="text-decoration:none" href="/hizmetler/{s["slug"]}/">{icon(s["slug"])}<h3>{e(s["ad"])}</h3><p>{e(s["kisa"])}</p></a>' for s in SERVICES)+f"""
 </div></div></section>

<section class="alt" id="konular"><div class="wrap">
 <h2>Sık Aranan Su Tesisatı Konuları</h2>
 <p class="lead">İnsanların en çok sorduğu arıza ve hizmet konuları. Her birinin ayrıntısını ilgili sayfada bulabilirsiniz.</p>
 {link_grid(KONULAR)}
</div></section>

{yorum_bolumu()}

<section class="alt" id="bolgeler"><div class="wrap">
 <h2>Bursa'da Hizmet Bölgelerimiz</h2>
 <p class="lead">Mudanya merkezli olarak Bursa'nın tüm ilçelerine gelir hizmet veriyoruz. Mahalle ve bölge bilgisi için ilçe sayfalarına bakın.</p>
 {link_grid(DIST_LINKS)}
 <p class="lead" style="margin-top:16px">Tüm bölgeleri görmek için <a href="/bursa-su-tesisatcisi/"><strong>Bursa su tesisatçısı hizmet bölgeleri</strong></a> sayfasına gidin.</p>
</div></section>

<section id="rehber"><div class="wrap">
 <h2>Su Tesisatı Rehberi</h2>
 <p class="lead">En çok sorulan sorulara kısa ve anlaşılır yanıtlar.</p>
 {link_grid([(g["h1"],f"/rehber/{g['slug']}/") for g in GUIDES])}
</div></section>

<section class="alt" id="saatler"><div class="wrap two">
 <div><h2>Çalışma Saatleri</h2><p class="lead" style="margin-bottom:16px">Acil durumlarda öncelikle arayın.</p>{HOURS_TABLE}</div>
 <div><h2>Neden Su Tesisatçısı ES?</h2>
  <div class="card"><h3>Evinize gelir</h3><p>Sabit bir dükkâna gitmenize gerek yok; arızayı adresinizde çözeriz.</p></div><br>
  <div class="card"><h3>Önce teşhis, sonra onarım</h3><p>Sorunu anlatır, seçenekleri açıklar, ona göre ilerleriz.</p></div><br>
  <div class="card"><h3>2008'den beri</h3><p>Bursa'da yıllara dayanan tesisat deneyimi.</p></div>
 </div>
</div></section>

<section id="sss"><div class="wrap">
 <h2>Sık Sorulan Sorular</h2>
 <p class="lead">Aklınıza takılanları kısaca yanıtladık.</p>
 {faq_html(home_faq)}
</div></section>
"""
page("/","Bursa Su Tesisatçısı ES | Gider Açma, Boru, İnşaat Tesisatı",
 "Bursa su tesisatçısı: anahtar teslim inşaat su tesisatı, gider açma, su kaçağı tespiti, boru onarımı, musluk ve vana tamiri, acil arıza. Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri. Ara: 0531 854 75 21.",
 home_body,[PLUMBER,jsonld_sss(home_faq)])

# ---------------------------------------------------------------- HİZMET SAYFALARI
cr,crld=crumbs([("Ana Sayfa","/"),("Hizmetler","/hizmetler/")])
idx_body=cr+f"""
<div class="page-hero"><div class="wrap"><h1>Bursa Su Tesisatı Hizmetleri</h1>
<p>Acil arızadan montaja kadar su tesisatıyla ilgili hizmetlerimiz.</p></div></div>
<section><div class="wrap prose"><div class="grid">"""+"".join(f'<a class="card" style="text-decoration:none" href="/hizmetler/{s["slug"]}/">{icon(s["slug"])}<h3>{e(s["ad"])}</h3><p>{e(s["kisa"])}</p></a>' for s in SERVICES)+"""</div></div></section>"""
page("/hizmetler/","Su Tesisatı Hizmetleri Bursa | Su Tesisatçısı ES",
 "Bursa su tesisatı hizmetleri: acil arıza, boru onarımı, musluk ve vana tamiri, tesisat montajı, arıza tespiti ve bakım. Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri.",
 idx_body,[crld])
pages.append("/hizmetler/")

for s in SERVICES:
    path=f"/hizmetler/{s['slug']}/"
    cr,crld=crumbs([("Ana Sayfa","/"),("Hizmetler","/hizmetler/"),(s["ad"],path)])
    sss=s["sss"]
    rel=[(g["h1"],f"/rehber/{g['slug']}/") for g in GUIDES if s["slug"] in g["ilgili"]]
    rel_html=("<h2>İlgili rehber yazıları</h2>"+link_grid(rel)) if rel else ""
    body=cr+f"""
<div class="page-hero"><div class="wrap">{icon(s['slug'])}<h1>{e(s['h1'])}</h1><p>{e(s['giris'])}</p>
<div class="btns" style="justify-content:flex-start;margin-top:18px"><a class="btn call" href="tel:{TEL_LINK}">📞 {TEL}</a><a class="btn wa" href="{WA}" rel="noopener">💬 WhatsApp</a></div></div></div>
<section><div class="wrap prose">
"""+"".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h,p in s["bolumler"])+f"""
<h2>{e(s['ad'])} kapsamında yaptıklarımız</h2><ul>{''.join(f'<li>{e(m)}</li>' for m in s['madde'])}</ul>
<h2>Hizmet verdiğimiz bölgeler</h2><p>Bu hizmeti Bursa'da şu ilçelerde veriyoruz:</p>{link_grid(DIST_LINKS)}
{yorum_blok(hizmet=s["slug"])}
{rel_html}
<h2>Diğer hizmetlerimiz</h2>{link_grid([l for l in SVC_LINKS if l[1]!=path])}
</div></section>
<section class="alt"><div class="wrap"><h2>Sık Sorulan Sorular</h2>{faq_html(sss)}</div></section>"""
    page(path,s["title"],s["desc"],body,[PLUMBER,crld,jsonld_sss(sss),jsonld_service(s,path)])
    pages.append(path)

# ---------------------------------------------------------------- BÖLGE SAYFALARI
for d in DISTRICTS:
    path=f"/bolgeler/{d['slug']}/"
    cr,crld=crumbs([("Ana Sayfa","/"),("Bursa Hizmet Bölgeleri","/bursa-su-tesisatcisi/"),(d["ad"],path)])
    sss=d["sss"]+[TELEFON_SSS]
    mah_html=""
    if d["mah"]:
        mah_html="<h2>"+e(d["ad"])+" mahalleleri</h2>"+"".join(f"<h3 style='margin-top:14px;color:var(--navy)'>{e(m)}</h3><p>{e(t)}</p>" for m,t in d["mah"])
    if d["diger"]:
        mah_html+=f"<h2>{e(d['ad'])} bölgesinde hizmet verdiğimiz diğer mahalleler</h2><p>{e(', '.join(d['diger']))} ve çevresinde su tesisatı, gider açma, boru ve musluk tamiri ile anahtar teslim inşaat tesisatı hizmeti veriyoruz. Listede mahallenizi görmüyorsanız arayın; uygunluğu hemen söyleyelim.</p><div class='chips'>"+"".join(f"<span>{e(m)}</span>" for m in d["diger"])+"</div>"
    if not d["yakin"]:
        mah_html+=f"<div class='note'><strong>Önemli bilgi:</strong> Mudanya merkezli çalıştığımız için {e(d['ad'])}{loc(d['ad'])} planlı işleri (inşaat tesisatı, yenileme, tamir) yerinde keşifle ve randevuyla yapıyoruz. Acil arızada uzaklık nedeniyle varış süresi uzun olabilir; önce arayıp uygunluğu öğrenin.</div>"
    body=cr+f"""
<div class="page-hero"><div class="wrap"><h1>{e(d['ad'])} Su Tesisatçısı · Gider Açma, Tamir, İnşaat Tesisatı</h1><p>{e(d['giris'])}</p>
<div class="btns" style="justify-content:flex-start;margin-top:18px"><a class="btn call" href="tel:{TEL_LINK}">📞 {TEL}</a><a class="btn wa" href="{WA}" rel="noopener">💬 WhatsApp</a></div></div></div>
<section><div class="wrap prose">
<h2>{e(d['ad'])}{loc(d['ad'])} su tesisatı hizmeti</h2><p>{e(d['ozel'])}</p>
<p>{e(d['ad'])}{loc(d['ad'])} verdiğimiz hizmetler:</p>{link_grid(SVC_LINKS)}
{mah_html}
{yorum_blok(ilce=d["slug"])}
<h2>{e(d['ad'])} çalışma saatleri</h2>{HOURS_TABLE}
<h2>Diğer hizmet bölgelerimiz</h2>{link_grid([l for l in DIST_LINKS if l[1]!=path])}
</div></section>
<section class="alt"><div class="wrap"><h2>Sık Sorulan Sorular</h2>{faq_html(sss)}</div></section>"""
    page(path,f"{d['ad']} Su Tesisatçısı | Gider Açma, Boru Tamiri, Acil Arıza",
      f"{d['ad']}, Bursa'da su tesisatçısı: acil su kaçağı, gider açma, boru onarımı, musluk ve vana tamiri, anahtar teslim inşaat tesisatı. 2008'den beri. Ara: 0531 854 75 21.",
      body,[PLUMBER,crld,jsonld_sss(sss)])
    pages.append(path)

# ---------------------------------------------------------------- BURSA ANA SAYFASI
path="/bursa-su-tesisatcisi/"
cr,crld=crumbs([("Ana Sayfa","/"),("Bursa Hizmet Bölgeleri",path)])
bursa_faq=[("Bursa'da hangi ilçelere hizmet veriyorsunuz?","Bursa'nın 17 ilçesine hizmet veriyoruz. Osmangazi, Nilüfer, Yıldırım, Mudanya, Gemlik ve yakın ilçelerde acil arızaya hızlı ulaşırız; uzak ilçelerde planlı işler için keşifle geliriz."),
           ("Mudanya'da mısınız?","Evet, Mudanya merkezli çalışıyoruz; sabit bir mağaza adresi yoktur, evinize ve iş yerinize geliriz."),TELEFON_SSS]
MAH_OZET="".join(
  f"<h3 style='margin-top:14px'><a href='/bolgeler/{d['slug']}/'>{e(d['ad'])} su tesisatçısı</a></h3><p>"
  + (e(d['ad'])+": "+e(", ".join([m for m,_ in d['mah']]+d['diger']))+" ve çevresi." if (d['mah'] or d['diger']) else e(d['ad'])+" merkez ve çevre yerleşimleri.")
  + ("" if d['yakin'] else " Planlı işler için keşifle.")+"</p>" for d in DISTRICTS)
body=cr+f"""
<div class="page-hero"><div class="wrap"><h1>Bursa Su Tesisatçısı · Hizmet Bölgeleri</h1>
<p>Mudanya merkezli Su Tesisatçısı ES, Bursa'nın 17 ilçesinde su tesisatı, gider açma, onarım ve anahtar teslim montaj hizmeti verir.</p></div></div>
<section><div class="wrap prose">
<h2>Bursa'da su tesisatçısı arayanlar için</h2>
<p>Bursa'da su tesisatı arızası çıktığında en çok işe yarayan şey, adresinize gelebilen deneyimli bir ekibe hızla ulaşmaktır. 2008'den beri Mudanya merkezli çalışıyor, Bursa'nın birçok bölgesine gidiyoruz. Hizmetlerimiz anahtar teslim inşaat tesisatı, acil arıza, gider açma, su kaçağı tespiti, boru onarımı, musluk ve vana tamiri, klozet ve rezervuar tamiri, pis su tesisatı, banyo ve mutfak tesisatı, eski tesisat yenileme ve bakımdır.</p>
<h2>Hizmet verdiğimiz ilçeler</h2>{link_grid(DIST_LINKS)}
<h2>İlçe ilçe başlıca mahalleler</h2>
{MAH_OZET}
<h2>Hizmetlerimiz</h2>{link_grid(SVC_LINKS)}
<h2>Çalışma saatleri</h2>{HOURS_TABLE}
<p>Listede olmayan bir ilçeden arıyorsanız yine de arayın; uygunluğu öğrenelim.</p>
</div></section>
<section class="alt"><div class="wrap"><h2>Sık Sorulan Sorular</h2>{faq_html(bursa_faq)}</div></section>"""
page(path,"Bursa Su Tesisatçısı | Tüm İlçeler ve Mahalleler | Su Tesisatçısı ES",
 "Bursa su tesisatçısı hizmet bölgeleri: Osmangazi, Nilüfer, Yıldırım, Mudanya ve Bursa'nın tüm ilçeleri. Gider açma, su kaçağı, boru ve musluk tamiri, inşaat tesisatı.",
 body,[PLUMBER,crld,jsonld_sss(bursa_faq)])
pages.append(path)

# ---------------------------------------------------------------- REHBER
GUIDE_LINKS=[(g["h1"],f"/rehber/{g['slug']}/") for g in GUIDES]
cr,crld=crumbs([("Ana Sayfa","/"),("Rehber","/rehber/")])
idx=cr+f"""
<div class="page-hero"><div class="wrap"><h1>Su Tesisatı Rehberi</h1>
<p>Su kaçağı, tıkanıklık, boru patlaması, inşaat tesisatı ve fiyatlar hakkında en çok sorulan sorulara sade yanıtlar.</p></div></div>
<section><div class="wrap prose">"""+"".join(f'<h2><a href="/rehber/{g["slug"]}/" style="text-decoration:none">{e(g["h1"])}</a></h2><p>{e(g["giris"])}</p>' for g in GUIDES)+"</div></section>"
page("/rehber/","Su Tesisatı Rehberi | Kaçak, Tıkanıklık, Boru, İnşaat Tesisatı | Su Tesisatçısı ES",
 "Su tesisatı rehberi: su kaçağı nasıl anlaşılır, boru patlayınca ne yapılır, lavabo tıkanıklığı nasıl açılır, inşaatta su tesisatı aşamaları ve fiyatlar.",idx,[crld])
pages.append("/rehber/")
svc_by={s["slug"]:s for s in SERVICES}
for g in GUIDES:
    path=f"/rehber/{g['slug']}/"
    cr,crld=crumbs([("Ana Sayfa","/"),("Rehber","/rehber/"),(g["h1"],path)])
    rel=[(svc_by[x]["ad"],f"/hizmetler/{x}/") for x in g["ilgili"]]
    others=[l for l in GUIDE_LINKS if l[1]!=path]
    body=cr+f"""
<div class="page-hero"><div class="wrap"><h1>{e(g['h1'])}</h1><p>{e(g['giris'])}</p></div></div>
<section><div class="wrap prose">
"""+"".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h,p in g["bolumler"])+f"""
<div class="note"><strong>Yardım lazım mı?</strong> Bursa'nın tüm ilçelerinde yerinde bakıyoruz: <a href="tel:{TEL_LINK}"><strong>{TEL}</strong></a></div>
<h2>İlgili hizmetlerimiz</h2>{link_grid(rel)}
<h2>Diğer rehber yazıları</h2>{link_grid(others)}
</div></section>
<section class="alt"><div class="wrap"><h2>Sık Sorulan Sorular</h2>{faq_html(g['sss'])}</div></section>"""
    page(path,g["title"],g["desc"],body,[crld,jsonld_sss(g["sss"]),jsonld_article(g,path)])
    pages.append(path)

# ---------------------------------------------------------------- YORUM YAZ SAYFASI
def noindex_page(path, title, body, extra_head=""):
    page(path, title, "Su Tesisatçısı ES hizmeti hakkında yorum yazın.", body, [])
    p=os.path.join(OUT,path.strip("/"),"index.html")
    t=open(p,encoding="utf-8").read().replace('<meta name="theme-color"','<meta name="robots" content="noindex,follow">\n<meta name="theme-color"',1)
    open(p,"w",encoding="utf-8").write(t)

_svc_opts="".join(f'<option value="{s["slug"]}">{html.escape(s["ad"])}</option>' for s in SERVICES)
_dst_opts="".join(f'<option value="{d["slug"]}">{html.escape(d["ad"])}</option>' for d in DISTRICTS)
cr,crld=crumbs([("Ana Sayfa","/"),("Yorum Yaz","/yorum-yap/")])
form_body=cr+f"""
<div class="page-hero"><div class="wrap"><h1>Hizmetimizi Değerlendirin</h1>
<p>Su Tesisatçısı ES'den hizmet aldıysanız deneyiminizi paylaşın. Yorumunuz kontrol edildikten sonra sitede yayınlanır.</p></div></div>
<section><div class="wrap prose">
<form id="yf" class="yform" novalidate>
 <label>Adınız (soyadınızın baş harfi yeterli, örn. Ahmet K.)<input name="ad" required maxlength="40" autocomplete="given-name"></label>
 <label>Hangi hizmeti aldınız?<select name="hizmet"><option value="">Seçin</option>{_svc_opts}</select></label>
 <label>İlçe<select name="ilce"><option value="">Seçin</option>{_dst_opts}</select></label>
 <label>Mahalle (isteğe bağlı)<input name="mahalle" maxlength="40"></label>
 <fieldset><legend>Puanınız</legend><div class="starpick">
  <input type="radio" name="puan" id="p5" value="5"><label for="p5" title="5 yıldız">★</label>
  <input type="radio" name="puan" id="p4" value="4"><label for="p4" title="4 yıldız">★</label>
  <input type="radio" name="puan" id="p3" value="3"><label for="p3" title="3 yıldız">★</label>
  <input type="radio" name="puan" id="p2" value="2"><label for="p2" title="2 yıldız">★</label>
  <input type="radio" name="puan" id="p1" value="1"><label for="p1" title="1 yıldız">★</label>
 </div></fieldset>
 <label>Yorumunuz<textarea name="yorum" rows="5" required minlength="20" maxlength="800" placeholder="Ne yapıldı, nasıl bir deneyim yaşadınız? (en az 20 karakter)"></textarea></label>
 <input type="text" name="web" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
 <label class="chk"><input type="checkbox" name="onay" required> Adımın ve yorumumun sitede yayınlanmasını kabul ediyorum. Yorumumun gerçek bir deneyime dayandığını onaylıyorum.</label>
 <button class="btn call" type="submit">Yorumu Gönder</button>
 <p id="ymsg" class="note" style="display:none"></p>
</form>
<p style="margin-top:18px"><small>Telefon numaranız veya adresiniz yayınlanmaz. Yalnızca yazdığınız ad, puan ve yorum görünür.</small></p>
</div></section>
<script>
(function(){{
 var EP={_json.dumps(FORM_ENDPOINT)}, WA="https://wa.me/905318547521?text=";
 var p=new URLSearchParams(location.search), f=document.getElementById('yf');
 if(p.get('hizmet'))f.hizmet.value=p.get('hizmet'); if(p.get('ilce'))f.ilce.value=p.get('ilce');
 f.addEventListener('submit',function(ev){{
  ev.preventDefault(); var m=document.getElementById('ymsg'); m.style.display='block';
  if(f.web.value){{return;}}
  var puan=(f.puan.value||''); 
  if(!f.ad.value.trim()||!puan||f.yorum.value.trim().length<20||!f.onay.checked){{m.textContent='Lütfen adınızı, puanınızı, en az 20 karakterlik yorumunuzu yazın ve onay kutusunu işaretleyin.';return;}}
  var d={{ad:f.ad.value.trim(),hizmet:f.hizmet.value,ilce:f.ilce.value,mahalle:f.mahalle.value.trim(),puan:+puan,yorum:f.yorum.value.trim()}};
  if(EP){{
   fetch(EP,{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}})
    .then(function(r){{if(!r.ok)throw 0;m.textContent='Teşekkürler! Yorumunuz alındı; kontrol edildikten sonra yayınlanacak.';f.reset();}})
    .catch(function(){{m.textContent='Gönderilemedi. Lütfen tekrar deneyin veya WhatsApp\\'tan yazın.';}});
  }} else {{
   var t='YENİ YORUM\\nAd: '+d.ad+'\\nPuan: '+d.puan+'/5\\nHizmet: '+(f.hizmet.selectedOptions[0].text)+'\\nİlçe: '+(f.ilce.selectedOptions[0].text)+(d.mahalle?'\\nMahalle: '+d.mahalle:'')+'\\nYorum: '+d.yorum+'\\n(Yayınlanmasını onaylıyorum)';
   m.textContent='WhatsApp açılıyor. Mesajı göndermeniz yeterli; yorumunuz kontrol edildikten sonra yayınlanacak.';
   window.open(WA+encodeURIComponent(t),'_blank');
  }}
 }});
}})();
</script>"""
if YORUMLAR_AKTIF:
    noindex_page("/yorum-yap/","Yorum Yaz | Su Tesisatçısı ES",form_body)
else:
    import shutil
    for _d in ("yorum-yap","yorumlar"):
        shutil.rmtree(os.path.join(OUT,_d),ignore_errors=True)

if YORUMLAR and YORUMLAR_AKTIF:
    cr,crld=crumbs([("Ana Sayfa","/"),("Müşteri Yorumları","/yorumlar/")])
    body=cr+f"""<div class="page-hero"><div class="wrap"><h1>Müşteri Yorumları</h1><p>Su Tesisatçısı ES'den hizmet alan müşterilerin gerçek yorumları.</p></div></div>
<section><div class="wrap prose">{yorum_ozet(YORUMLAR)}<div class="revgrid">{''.join(yorum_kart(y) for y in YORUMLAR)}</div>{yorum_cta()}</div></section>"""
    page("/yorumlar/","Müşteri Yorumları | Su Tesisatçısı ES","Su Tesisatçısı ES müşterilerinin gerçek yorumları: Bursa'da su tesisatı, gider açma ve tamir deneyimleri.",body,[crld])
    pages.append("/yorumlar/")

# ---------------------------------------------------------------- GİZLİLİK / KVKK
cr,crld=crumbs([("Ana Sayfa","/"),("Gizlilik ve KVKK","/gizlilik-kvkk/")])
YK_VERI="Yorum formunda yazdığınız ad (veya ad ve soyadın baş harfi), hizmet, ilçe, mahalle, puan ve yorum metni. " if YORUMLAR_AKTIF else ""
YK_YAYIN="<h2>Yayınlanan bilgiler</h2><p>Yorum yayınlandığında yalnızca ad, puan, hizmet, ilçe ve mahalle ile yorum metniniz görünür. Telefon numaranız ve adresiniz yayınlanmaz.</p>" if YORUMLAR_AKTIF else ""
YK_AMAC="Yorumunuzu onayınızla sitede yayınlamak; " if YORUMLAR_AKTIF else ""
YK_SEBEP="açık rızanız ve " if YORUMLAR_AKTIF else ""
YK_HAK="ve yayınlanan yorumunuzun kaldırılmasını isteme " if YORUMLAR_AKTIF else ""
gz_body=cr+f"""<div class="page-hero"><div class="wrap"><h1>Gizlilik ve KVKK Aydınlatma Metni</h1><p>Kişisel verilerinizin nasıl işlendiğini bu sayfada özetliyoruz.</p></div></div>
<section><div class="wrap prose">
<h2>Veri sorumlusu</h2><p>Su Tesisatçısı ES, Mudanya / Bursa. İletişim: <a href="tel:{TEL_LINK}">{TEL}</a>.</p>
<h2>Hangi verileri işliyoruz?</h2><p>{YK_VERI}Bizi telefonla ya da WhatsApp'tan aradığınızda ilettiğiniz bilgiler (ad, adres, arıza bilgisi, telefon numarası).</p>
<h2>Amaç ve hukuki sebep</h2><p>{YK_AMAC}Arıza ve hizmet taleplerinize dönmek ve hizmeti yürütmek. Hukuki sebepler {YK_SEBEP}sözleşmenin kurulması ve ifasıdır.</p>
{YK_YAYIN}<h2>Saklama ve paylaşım</h2><p>Verileriniz hizmetin ve yorumun yayın süresi boyunca ve yasal yükümlülükler kadar saklanır. Üçüncü kişilerle satış veya pazarlama amacıyla paylaşılmaz. WhatsApp üzerinden iletilen mesajlar WhatsApp'ın kendi koşullarına tabidir.</p>
<h2>Çerezler</h2><p>Bu site şu an reklam veya takip çerezi kullanmamaktadır.</p>
<h2>Haklarınız</h2><p>6698 sayılı KVKK'nın 11. maddesi kapsamında verilerinizin işlenip işlenmediğini öğrenme, düzeltme ve silme {YK_HAK}haklarına sahipsiniz. Taleplerinizi telefonla veya WhatsApp'tan iletebilirsiniz.</p>
</div></section>"""
noindex_page("/gizlilik-kvkk/","Gizlilik ve KVKK | Su Tesisatçısı ES",gz_body)

# ---------------------------------------------------------------- 404, SITEMAP, ROBOTS
open(os.path.join(OUT,"404.html"),"w",encoding="utf-8").write(f"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Sayfa bulunamadı | Su Tesisatçısı ES</title><link rel="stylesheet" href="/assets/style.css?v=3"></head><body><div class="wrap" style="padding:60px 20px;text-align:center"><h1>Sayfa bulunamadı</h1><p style="margin:14px 0">Aradığınız sayfa yok. <a href="/"><strong>Ana sayfaya dönün</strong></a> ya da hemen arayın: <a href="tel:{TEL_LINK}"><strong>{TEL}</strong></a></p></div></body></html>""")
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{SITE}{p}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for p in pages)+"</urlset>\n"
open(os.path.join(OUT,"sitemap.xml"),"w",encoding="utf-8").write(sm)
open(os.path.join(OUT,"robots.txt"),"w",encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print(len(pages),"sayfa üretildi")
