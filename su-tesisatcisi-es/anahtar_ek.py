# -*- coding: utf-8 -*-
"""Arama araştırmasına dayalı ek içerik (build.py içe aktarır).

Kaynak: web araştırması (Armut hizmet kategorileri, rakip tesisat siteleri,
üretici destek sayfaları, haber siteleri). Arama HACMİ verisi yoktur;
bkz. SEO-PLANI.md.
"""

# Mevcut hizmet sayfalarına eklenen, aranan ifadeleri doğal başlık olarak içeren bölümler
EK_BOLUMLER = {
 "gider-acma": [
  ("Mutfak lavabosu (evye) tıkanıklığı açma","Mutfak giderleri evde en çok tıkanan giderlerdir; çünkü yağ ve yemek artığı boru çeperinde zamanla birikir. Evye yavaş boşalıyorsa, bulaşık makinesi suyunu atmıyorsa ya da gider kokuyorsa mutfak gideri tıkanıyor demektir. Yerinde bakıp sorunun sifonda mı, evye çıkışında mı, yoksa ana hatta mı olduğunu belirleriz."),
  ("Pimaş ve ana gider hattı tıkanıklığı","Pimaş olarak bilinen plastik pis su boruları ve ana gider hattı tıkandığında birden fazla gider aynı anda yavaşlar, klozetten ve yer süzgecinden geri tepme olur. Bu durumda tek bir sifonu açmak yetmez; hattın ilgili bölümüne müdahale gerekir."),
  ("Çamaşır ve bulaşık makinesi gideri tıkanıklığı","Makinelerin atık su hortumu lavabo ya da evye giderine bağlıdır. Gider tıkandığında makine suyu boşaltamaz veya su geri tepebilir. Sorun makinede mi giderde mi, ayırt etmeyi rehber yazımızda anlattık."),
 ],
 "klozet-rezervuar-tamiri": [
  ("Gömme rezervuar su kaçırıyor","Gömme rezervuarda sürekli su akması çoğunlukla iç takımdaki dolum valfi, şamandıra, tahliye contası ya da seviye ayarından kaynaklanır. Kumanda paneli açılarak iç takım kontrol edilir; parça modele göre değiştirilir. Doğru parçayı bulmak için marka ve model önemlidir."),
  ("Klozet su akıtıyor: nedenleri","Klozet kullanılmadığı halde su sesi geliyor veya klozet içinden ince bir su süzülüyorsa tahliye contası ya da şamandıra arızalı olabilir. Rezervuar vanasını kapatıp suyun akmaya devam edip etmediğine bakmak ilk teşhistir."),
  ("Lavabo altından su kaçırıyor","Lavabo altında su birikiyorsa sorun sifon bağlantısında, fleks (musluk bağlantı hortumu), köşe vanasında ya da batarya gövdesinde olabilir. Kuru bir kağıt havluyla bağlantıları sırayla silerek kaçağın yerini bulabilirsiniz."),
 ],
 "musluk-vana-tamiri": [
  ("Çeşme ve batarya tamiri","Mutfak çeşmesi, banyo bataryası, duş bataryası ve bahçe çeşmesi gibi tüm su noktalarında damlama, sızıntı, zor çevrilme ve basınç sorunlarını onarırız."),
  ("Kartuş ve conta değişimi","Tek kollu bataryalarda kartuş, vidalı musluklarda conta değişimi damlamayı çoğunlukla çözer. Kartuşlar farklı ölçülerde olabilir (35 mm ve 40 mm yaygındır); bu yüzden değiştirmeden önce eskisinin ölçüsü kontrol edilmelidir. Sorun bazen perlatör, nipel ya da eksantrik gibi yan parçalardan da gelir."),
 ],
 "insaat-su-tesisati": [
  ("Kaba inşaat su tesisatı","Kaba inşaat aşamasında su tesisatı, duvarlar örüldükten sonra ve sıva ile şap atılmadan önce döşenir. Bu aşamada kolon hatları, daire içi dağıtım ve pis su hatları yerleştirilir; sonradan müdahale zor olduğu için bu aşamada yapılan işin doğru ve test edilmiş olması gerekir."),
  ("Su tesisatı döşeme","Su tesisatı döşeme, boruların planlanan noktalara doğru çapta, eğimde ve bağlantı kalitesiyle yerleştirilmesidir. Temiz su, sıcak su ve pis su hatları ayrı ayrı döşenir. Döşeme sonrasında basınç testi yapılır."),
 ],
 "ariza-tespiti": [
  ("Kırmadan su kaçağı tespiti","Kırmadan su kaçağı tespiti, duvarı veya zemini kırmadan kaçağın yerini bulmayı hedefler. Sayaç ve basınç testi, termal kamera, akustik (ses) dinleme ve izleyici gaz gibi yöntemler kullanılabilir; hangisinin uygun olduğu tesisatın tipine ve kaçağın yerine bağlıdır. Yöntemlerin ayrıntısını rehber yazımızda anlattık."),
  ("Su kaçağı tamiri","Kaçağın yeri bulunduktan sonra onarım, borunun tipine ve konumuna göre yapılır: bağlantı değişimi, boru parçası değişimi ya da hat yenileme. Kırma gerekiyorsa mümkün olan en küçük alanda yapmaya çalışırız."),
 ],
 "boru-onarimi": [
  ("Su kaçağı tamiri","Çatlak, delinmiş veya bağlantısından kaçıran borular onarılır. Kaçağın yeri bilinmiyorsa önce arıza tespiti yapılır; yeri belliyse doğrudan onarıma geçilir."),
 ],
 "eski-tesisat-yenileme": [
  ("Su tesisatı yenileme","Su tesisatı yenileme; eski, paslı veya sık arıza veren hatların tamamen ya da kısmen yeni borularla değiştirilmesidir. Yenileme öncesinde hangi hattın değişeceği ve kırma gerekip gerekmediği netleştirilir."),
 ],
}

EK_SSS = {
 "gider-acma":[("Mutfak lavabosu tıkandı, ne yapmalıyım?","Önce evyenin altındaki sifonu kontrol edin, yağı kaynar suyla değil ılık suyla ve deterjanla çözmeyi deneyin. Düzelmezse ana hatta tıkanıklık olabilir; bizi arayın.")],
 "klozet-rezervuar-tamiri":[("Gömme rezervuar neden sürekli su akıtır?","Genellikle iç takımdaki dolum valfi, şamandıra ya da tahliye contası bozulmuştur. Kumanda panelini açıp iç takımı kontrol etmek gerekir.")],
 "ariza-tespiti":[("Kırmadan su kaçağı tespiti her zaman mümkün mü?","Çoğu durumda kırmadan kaçağın yerini daraltmak mümkündür, ancak kesin yeri bazen kontrollü bir açımla doğrulamak gerekir.")],
}

GUIDES2 = [
 dict(slug="kirmadan-su-kacagi-tespiti-nasil-yapilir", ilgili=["ariza-tespiti","boru-onarimi"],
  title="Kırmadan Su Kaçağı Tespiti Nasıl Yapılır? Yöntemler | Su Tesisatçısı ES",
  desc="Kırmadan su kaçağı tespiti nasıl yapılır? Sayaç ve basınç testi, termal kamera, ses dinleme ve izleyici gaz yöntemleri. Hangisi ne zaman uygun? Bursa rehberi.",
  h1="Kırmadan Su Kaçağı Tespiti Nasıl Yapılır? Yöntemler",
  giris="Duvarı veya zemini kırmadan kaçağın yerini bulmak mümkün müdür? Çoğu durumda evet; ama her yöntem her tesisata uymaz. İşte yaygın kullanılan yöntemler ve ne zaman hangisi tercih edilir.",
  bolumler=[
   ("1. Sayaç ve basınç testi","Tüm su kullanımı durdurulup sayacın dönüp dönmediğine bakılır. Hat basınçlandırılıp manometreyle izlenebilir; basınç düşüyorsa hatta kaçak vardır. Bu yöntem kaçağın var olup olmadığını gösterir, yerini tek başına bulmaz."),
   ("2. Termal kamera","Kızılötesi görüntüleme, boru hattındaki sıcaklık farkını yüzeyde gösterir. Sıcak su hatlarında ve yerden ısıtmada sızan sıcak su zeminde veya duvarda sıcak bir alan oluşturur ve kamera bunu yakalar. Soğuk su hatlarında etkisi daha sınırlı olabilir."),
   ("3. Akustik (ses) dinleme","Hat basınçlandırılır ve sızıntının sesi hassas mikrofonlarla dinlenir. Sesin şiddetinden kaçağın konumu daraltılır. Gürültülü ortamlarda ve plastik borularda zorluk çıkabilir."),
   ("4. İzleyici gaz yöntemi","Hatta özel bir izleyici gaz verilir; gaz kaçak noktasından yüzeye çıkarak yeri işaretler. Diğer yöntemlerle sonuç alınamadığında başvurulan bir yöntemdir."),
   ("Yöntemler birlikte kullanılır","Uygulamada tek bir yöntem yerine birkaçı birlikte kullanılır; çapraz kontrol yanlış tespit riskini azaltır. Cihazla yapılan tespit çoğu zaman aynı gün sonuç verir; kırma ile arama ise günler sürebilir."),
   ("Kırmadan tespit her zaman yeterli mi?","Yöntemler kaçağın yerini daraltır ama kesin noktayı doğrulamak için bazen küçük, kontrollü bir açım gerekir. Hizmet alırken hangi yöntemin kullanılacağını, sonucun raporlanıp raporlanmadığını ve garanti verilip verilmediğini sorun."),
   ("Kaçak şüphesinde ilk adım","Önce sayaç testini yapın, ana vanayı kapatın ve belirtileri not edin. Bursa'da kaçak şüpheniz varsa bize ulaşabilirsiniz; hangi yöntemin uygun olacağını yerinde değerlendiririz."),
  ],
  sss=[("Kırmadan su kaçağı tespiti ne kadar sürer?","Tesisatın büyüklüğüne ve kaçağın yerine göre değişir. Basit durumlarda kısa sürede sonuç alınabilir."),
       ("Termal kamera her kaçağı bulur mu?","Hayır; en çok sıcak su ve yerden ısıtma hatlarında etkilidir. Diğer durumlarda başka yöntemlerle desteklenir."),
       ("Tespit raporu veriliyor mu?","Hizmet alacağınız firmadan raporun ve garantinin kapsamını yazılı olarak isteyin.")]),

 dict(slug="gomme-rezervuar-su-kaciriyor", ilgili=["klozet-rezervuar-tamiri","acil-su-tesisatcisi"],
  title="Gömme Rezervuar Su Kaçırıyor: Nedenleri ve Çözümü | Su Tesisatçısı ES",
  desc="Gömme rezervuar sürekli su akıtıyor mu? Şamandıra, dolum valfi, tahliye contası ve seviye ayarı arızaları, renk testi ve çözüm yolları. Bursa tesisatçı rehberi.",
  h1="Gömme Rezervuar Su Kaçırıyor: Nedenleri ve Çözümü",
  giris="Klozet kullanılmadığı halde su sesi geliyor, klozetten su süzülüyor ya da rezervuar sürekli doluyor mu? Bu, rezervuarın iç takımında bir arıza olduğunu gösterir. Çoğu zaman küçük bir parça değişimiyle çözülür.",
  bolumler=[
   ("Neden su kaçırır?","En sık nedenler dolum valfi ya da şamandıranın bozulması, tahliye contasının eskimesi, seviye ayarının yanlış olması ve kirlenme ya da kireç birikimidir. Tahliye contası sızdırıyorsa su rezervuardan klozete sürekli süzülür; dolum valfi kapatmıyorsa rezervuar taşar."),
   ("Basit teşhis: vana testi","Klozetin vanasını kapatın ve rezervuarın boşalmasını bekleyin. Vana kapalıyken su akışı duruyorsa sorun rezervuar içindedir; vana kapalıyken bile sızıntı varsa vana veya bağlantı sorunludur."),
   ("Renk testi","Rezervuara birkaç damla gıda boyası damlatın ve yarım saat bekleyin. Klozet içinde boya görünüyorsa tahliye contası sızdırıyor demektir."),
   ("Gömme rezervuarda onarım","Gömme rezervuarlarda kumanda paneli açılarak iç takıma ulaşılır. Parçalar marka ve modele göre değişir; doğru parçayı bulmak için model bilgisi gerekir. Arızalı parça (dolum valfi, tahliye mekanizması, conta) değiştirilir."),
   ("Ne zaman tesisatçı çağırmalı?","Panel açılamıyorsa, parçayı bulamıyorsanız ya da sorun tekrarlıyorsa ve duvarda nem görüyorsanız bir tesisatçıya başvurun. Gömme rezervuarda duvar içine kaçak şüphesi varsa kontrol gerekir."),
  ],
  sss=[("Rezervuar su akıtınca fatura artar mı?","Evet; sessiz akan bir rezervuar gün boyunca ciddi miktarda su harcayabilir."),
       ("Parçayı kendim değiştirebilir miyim?","Basit parçalar için mümkündür; ancak model uyumuna dikkat edin. Emin değilseniz bize yaptırın."),
       ("Bursa'da rezervuar tamiri yapıyor musunuz?","Evet; Bursa'nın birçok ilçesinde hizmet veriyoruz.")]),

 dict(slug="banyo-gideri-kokuyor", ilgili=["gider-acma","pis-su-tesisati"],
  title="Banyo Gideri Kokuyor: Nedenleri ve Kalıcı Çözüm | Su Tesisatçısı ES",
  desc="Banyo gideri neden kokar? Kuruyan sifon, tıkanıklık ve hatalı tesisat nedenleri, evde yapılacaklar ve kalıcı çözüm. Bursa gider açma ve pis su tesisatı rehberi.",
  h1="Banyo Gideri Kokuyor: Nedenleri ve Kalıcı Çözüm",
  giris="Banyo veya yer süzgecinden gelen kanalizasyon kokusu rahatsız edicidir ve çoğu zaman nedeni bellidir. Kokuyu örtmek yerine kaynağını bulmak kalıcı çözüm sağlar.",
  bolumler=[
   ("1. Sifonun suyu kurumuş olabilir","Sifon, gider borusundaki U şeklinde su tutan bir kısımdır ve kanalizasyon kokusunun eve girmesini engeller. Uzun süre kullanılmayan duş, yer süzgeci ya da lavabo sifonunda su buharlaşırsa koku yükselir. Düzenli olarak su dökerek sifonu dolu tutun."),
   ("2. Tıkanıklık ve birikinti","Saç, sabun artığı ve kir boru içinde birikerek koku yapar. Su yavaş akıyorsa ya da gider ses çıkarıyorsa tıkanıklık vardır. Giderin temizlenmesi gerekir."),
   ("3. Sifon veya havalandırma eksikliği","Sifon hiç takılmamış ya da hatalı takılmışsa, ayrıca hattın havalandırması eksikse koku sürekli olur. Bu durum tesisatçı kontrolü gerektirir."),
   ("4. Hatta çatlak veya bağlantı sorunu","Pis su hattında çatlak ya da sızdıran bağlantı da koku yayabilir. Kokuyla birlikte zeminde nem veya leke varsa hattın kontrol edilmesi gerekir."),
   ("Ev yapımı yöntemler","Karbonat ve sirke gibi yöntemler hijyen için geçici katkı sağlayabilir ama kalıcı çözüm değildir; asıl nedeni gidermez. Kuvvetli kimyasalları boru ve bağlantılara zarar verebileceği için önermiyoruz."),
   ("Kalıcı çözüm","Koku sifonu doldurduktan sonra geçmiyorsa ya da tekrar ediyorsa pis su hattı yerinde incelenmelidir."),
  ],
  sss=[("Banyo gideri kokusu kendiliğinden geçer mi?","Sifon kuruduğu için olan kokular su dökünce geçer; ancak diğer nedenlerde kendiliğinden geçmez."),
       ("Gider kokusu sağlığa zararlı mı?","Sürekli koku, hattın sızdırdığının işareti olabilir. Kontrol ettirmenizi öneririz.")]),

 dict(slug="camasir-bulasik-makinesi-gider-tikanikligi", ilgili=["gider-acma","pis-su-tesisati"],
  title="Çamaşır ve Bulaşık Makinesi Gideri Tıkandı: Makine mi, Gider mi? | Su Tesisatçısı ES",
  desc="Çamaşır veya bulaşık makinesi su tahliye etmiyor: sorun makinede mi giderde mi? Hortum, filtre, sifon ve ana hat tıkanıklığını ayırt etme rehberi. Bursa gider açma.",
  h1="Çamaşır ve Bulaşık Makinesi Gideri Tıkandı: Makine mi, Gider mi?",
  giris="Makine suyu boşaltmıyorsa ya da giderden geri su geliyorsa sorun iki yerde olabilir: cihazın kendisinde veya evin gider hattında. Doğru tarafı bulmak gereksiz servis ve tesisatçı masrafını önler.",
  bolumler=[
   ("Cihaz tarafındaki nedenler","Atık su hortumunun bükülmesi veya tıkanması, filtrenin dolması ve tahliye pompasının tıkanması ya da arızası makine kaynaklı sorunlardır. Üretici destek sayfaları önce hortum ve filtrenin kontrolünü önerir. Pompa arızası için yetkili servis gerekir."),
   ("Gider tarafındaki nedenler","Makinenin atık su hortumu çoğunlukla lavabo veya evye giderine bağlıdır. Bu gider tıkandığında makine suyu boşaltamaz, hatta su makineye geri akabilir. Bu durumda sorun makinede değil giderdedir."),
   ("Nasıl ayırt edilir?","Aynı giderin bağlı olduğu lavabo veya evye de yavaş boşalıyorsa sorun gider hattındadır. Makine çalışmadığı halde içinde su birikiyorsa, ya da bulaşık makinesinin içine mutfak giderinden su geliyorsa gider kontrol edilmelidir."),
   ("Sırayla yapılacaklar","Önce makinenin içindeki suyu boşaltın, hortumun bükülmediğini kontrol edin, filtreyi temizleyin. Sorun sürüyorsa lavabo veya evye giderini kontrol edin. Gider tıkalıysa gider açma gerekir. Hâlâ çözülmediyse yetkili servise başvurun."),
   ("Dikkat","Elektronik parçalara zarar vermemek için bilgi sahibi olmadan cihazın içine müdahale etmeyin; fişi çekmeden filtreyi açmayın."),
  ],
  sss=[("Makine suyu boşaltmıyor, tesisatçı mı servis mi?","Hortum ve filtre temizse ve bağlı olduğu gider de yavaşsa tesisatçı; aksi halde servis."),
       ("Giderden makineye su geri geliyor, neden?","Gider hattı tıkalıdır ya da sifon hatalıdır. Giderin açılması gerekir.")]),

 dict(slug="su-sayaci-donuyor-kacak", ilgili=["ariza-tespiti","boru-onarimi"],
  title="Su Sayacı Dönüyor ama Musluk Kapalı: Kaçak mı? Su Faturası Yüksek Geldi | Su Tesisatçısı ES",
  desc="Su sayacı dönüyorsa kaçak mı var? Sayaç testi, klozet ve makine bağlantılarını kontrol etme ve su faturası yüksek gelirse yapılacaklar. Bursa tesisatçı rehberi.",
  h1="Su Sayacı Dönüyor ama Musluk Kapalı: Kaçak mı? Su Faturası Yüksek Geldi",
  giris="Tüm musluklar kapalıyken sayaç dönüyorsa genellikle tesisatta sürekli bir su kaybı vardır. Bu yazıda önce neleri kontrol edeceğinizi, sonra fatura yüksek geldiğinde ne yapabileceğinizi anlatıyoruz.",
  bolumler=[
   ("1. Sayaç testi","Tüm musluk ve cihazları kapatın, sayaç okumasını not edin ve birkaç saat sonra tekrar bakın. Sayaç ilerlemişse kaçak büyük olasılıkla vardır."),
   ("2. Klozeti kontrol edin","Klozet tankından sessizce akan su en sık görülen nedenlerden biridir. Klozet vanasını kapatıp sayacı tekrar kontrol edin. Sayaç duruyorsa kaçak rezervuardadır."),
   ("3. Cihaz bağlantıları","Çamaşır ve bulaşık makinesi bağlantılarındaki hortum ve conta arızaları da sık görülür. Bağlantı noktalarını kuru bezle silerek nem arayın."),
   ("4. Zemin ve duvar","Parke veya laminat altında nem, banyo ya da mutfakta yıpranmış derz, yerden ısıtma veya duvar içi hat kaçağının işareti olabilir."),
   ("5. Sayaç arızası","Tüm kontroller temizse sayaç bozuk olabilir. Bu durumda su idaresine başvurup sayaç kontrolü isteyebilirsiniz."),
   ("Su faturası yüksek geldiyse","Önce yukarıdaki kontrolleri yapın. Kaçak varsa onarın. Fatura itirazı veya sayaç kontrolü için su idaresine başvurun; Bursa'da bu kurum BUSKİ'dir. Başvuru koşulları ve işleyiş kurumdan kurum değişir, güncel bilgi için kurumun kendi duyurularına bakın."),
  ],
  sss=[("Kaçak varsa fatura nasıl düşer?","Kaçağı onarmak yeni faturaları normale döndürür. Geçmiş faturalar için su idaresinin kendi prosedürüne bakmanız gerekir."),
       ("Kaçağı kendim bulabilir miyim?","Klozet ve cihaz bağlantılarını kontrol edebilirsiniz; duvar içi için tesisatçı gerekir.")]),

 dict(slug="lavabo-altindan-su-kaciriyor", ilgili=["klozet-rezervuar-tamiri","musluk-vana-tamiri"],
  title="Lavabo Altından Su Kaçırıyor: Nedenleri ve Çözümü | Su Tesisatçısı ES",
  desc="Lavabo altından su mu damlıyor? Sifon bağlantısı, fleks hortum, köşe vana ve batarya nedenleri, kaçağın yerini bulma yöntemi ve çözümü. Bursa tesisatçı rehberi.",
  h1="Lavabo Altından Su Kaçırıyor: Nedenleri ve Çözümü",
  giris="Lavabo veya evye dolabının altında su birikmesi çoğu zaman küçük bir bağlantı sorunundan kaynaklanır. Kaçak uzun süre fark edilmezse dolap ve zemin zarar görür.",
  bolumler=[
   ("Kaçağın yerini bulma","Kuru bir kağıt havlu ya da bez alıp bağlantıları sırayla silin: sifon, fleks hortumlar, köşe vanalar ve batarya altı. Hangi noktada ıslanıyorsa kaçak oradadır. Musluğu açıp kapatırken de bakın."),
   ("1. Sifon bağlantısı","Lavabo gideri açıkken su damlıyorsa sorun büyük olasılıkla sifon bağlantısındadır. Gevşeyen somun ya da eskiyen conta sızdırır. Sıkmak ya da contayı değiştirmek çözer."),
   ("2. Fleks (bağlantı) hortumu","Bataryayı vanaya bağlayan esnek hortum zamanla eskir ve uçlarından sızdırabilir. Basınç altında damlıyorsa fleksi değiştirmek gerekir."),
   ("3. Köşe vana","Vananın gövdesi ya da bağlantısı sızdırabilir. Vana sıkışmışsa zorlamayın; kırılırsa kaçak büyür."),
   ("4. Batarya gövdesi","Batarya gövdesinden sızan su aşağı akıp dolaba damlayabilir. Bu durumda batarya onarımı ya da değişimi gerekir."),
   ("Acil durumda","Suyu köşe vanadan ya da ana vanadan kapatın, kovayı yerleştirin ve bizi arayın."),
  ],
  sss=[("Lavabo altı kaçağı kendiliğinden geçer mi?","Hayır; zamanla büyür ve dolabı, zemini bozar."),
       ("Bu işi kendim yapabilir miyim?","Sifon somunu sıkmak gibi basit işleri yapabilirsiniz. Vana veya batarya sorunlarında tesisatçı çağırmak daha güvenlidir.")]),

 dict(slug="mutfak-gideri-tikanikligi-nasil-acilir", ilgili=["gider-acma","pis-su-tesisati"],
  title="Mutfak Gideri (Evye) Tıkanıklığı Nasıl Açılır? | Su Tesisatçısı ES",
  desc="Mutfak lavabosu tıkandı, nasıl açılır? Yağ birikimi, sifon temizliği, evde güvenli yöntemler ve ne zaman tesisatçı çağırmalı. Bursa gider açma rehberi.",
  h1="Mutfak Gideri (Evye) Tıkanıklığı Nasıl Açılır?",
  giris="Mutfak evyesi yavaş boşalıyor ya da hiç boşalmıyorsa en olası neden yağ ve yemek artığı birikimidir. Çoğu zaman evde güvenli adımlarla açılabilir.",
  bolumler=[
   ("Neden tıkanır?","Kızgın yağ lavaboya dökülünce soğuyup borunun iç yüzeyine yapışır, üstüne yemek artıkları birikir. Zamanla boru daralır ve tıkanır. Bulaşık makinesi bağlıysa o da etkilenir."),
   ("1. Sifonu temizleyin","Evyenin altındaki sifonu, altına kova koyarak sökün ve içindekini temizleyin. Birikinti çoğunlukla burada olur."),
   ("2. Pompa deneyin","Evyenin diğer çıkışını ıslak bezle kapatıp pompayı gider üzerinde birkaç kez bastırıp çekin."),
   ("3. Yağı çözmek için ılık su ve deterjan","Bulaşık deterjanlı ılık su yağı çözmeye yardımcı olur. Kaynar su plastik borulara ve bağlantılara zarar verebileceği için önermiyoruz."),
   ("Ne zaman tesisatçı çağırmalı?","Sifonu temizlemenize rağmen su çekmiyorsa, banyodaki giderler de yavaşsa ya da geri tepme varsa tıkanıklık ana hattadır; gider açma gerekir."),
   ("Tıkanıklığı önlemek","Yağı lavaboya dökmek yerine kapalı kapta biriktirip çöpe atın, evye süzgecini kullanın ve giderleri ara sıra ılık suyla durulayın."),
  ],
  sss=[("Mutfak lavabosuna kimyasal dökmeli miyim?","Sık sık önermiyoruz; borulara zarar verebilir ve tıkanıklık açılmazsa tehlikeli olur."),
       ("Tıkanıklık sürekli tekrarlıyor, neden?","Borunun içi yağla daralmış ya da eğim bozulmuş olabilir. Yerinde inceleme gerekir.")]),

 dict(slug="batarya-kartusu-nasil-degistirilir", ilgili=["musluk-vana-tamiri"],
  title="Batarya Kartuşu Nasıl Değiştirilir? 35 mm ve 40 mm Ölçü | Su Tesisatçısı ES",
  desc="Damlatan bataryanın kartuşu nasıl değiştirilir? Kartuş ölçüsü (35 mm, 40 mm), perlatör, eksantrik ve conta kontrolü, adım adım rehber. Bursa musluk tamiri.",
  h1="Batarya Kartuşu Nasıl Değiştirilir? Ölçü Seçimi ve Adımlar",
  giris="Tek kollu batarya damlatıyor veya kol sertleşmişse sorun çoğunlukla kartuştadır. Doğru ölçüde yeni kartuş takmak bataryayı yeniden kullanılabilir hale getirir.",
  bolumler=[
   ("Kartuş nedir?","Kartuş, tek kollu bataryada suyun açılıp kapanmasını ve sıcak soğuk karışımını sağlayan parçadır. Zamanla aşınır ve kapama yüzeyi bozulur."),
   ("Doğru ölçüyü seçin","Kartuşlar farklı ölçülerde bulunur; en yaygın ölçüler 35 mm ve 40 mm'dir. Yanlış ölçü takılmaz ya da sızdırır. En güvenlisi eski kartuşu çıkarıp yanınızda götürmek ya da ölçüsünü almaktır."),
   ("Adımlar","Önce suyu kapatın. Kolun üzerindeki kapağı açıp altındaki vidayı sökün, kolu çıkarın. Başlığı ve sabitleme somununu çıkarıp eski kartuşu İngiliz anahtarı ya da uygun aletle sökün. Yenisini yerine takıp parçaları ters sırayla sabitleyin, suyu açıp kontrol edin."),
   ("Sorun yalnızca kartuşta olmayabilir","Perlatör, nipel, eksantrik ve contalar da bataryanın aşınan parçalarıdır. Kartuşu değiştirdiğiniz halde sorun sürüyorsa bunları da kontrol edin."),
   ("Onarım mı, yeni batarya mı?","Gövde sağlam ve parçası bulunabiliyorsa kartuş değişimi mantıklıdır. Batarya eski, paslı ya da parçası bulunmuyorsa yenisi daha ekonomiktir."),
   ("Tesisatçıdan teklif alırken","İşçilik ve malzemenin dahil olup olmadığını ve garanti kapsamını sorun."),
  ],
  sss=[("Kartuş kaç yılda bir değişir?","Kullanıma ve suyun kireç düzeyine göre değişir; sabit bir süre yoktur."),
       ("Kartuşu değiştirdim ama hâlâ damlatıyor, neden?","Ölçü yanlış olabilir ya da sorun contada, eksantrikte veya bataryanın gövdesinde olabilir.")]),

 dict(slug="tesisatci-secerken-dikkat-edilmesi-gerekenler", ilgili=["acil-su-tesisatcisi","insaat-su-tesisati"],
  title="Su Tesisatçısı Seçerken Nelere Dikkat Edilmeli? 8 İpucu | Su Tesisatçısı ES",
  desc="Su tesisatçısı nasıl seçilir? Fiyat ve malzeme sorusu, yazılı teklif, garanti, yorumlar ve acil durumda dikkat edilecekler. Bursa için pratik rehber.",
  h1="Su Tesisatçısı Seçerken Nelere Dikkat Edilmeli?",
  giris="Acil bir arıza yaşarken aceleyle seçilen usta sonradan pahalıya mal olabilir. Aramadan önce ve usta gelince sorulacak birkaç basit soru sizi korur.",
  bolumler=[
   ("1. Arızayı telefonda anlatın","Sorunu anlatınca ne olabileceği ve tahmini ücret hakkında bilgi alın. Arıza görülmeden kesin fiyat verilmez; ama tahmini aralık söylenebilir."),
   ("2. İşe başlamadan önce ücreti konuşun","Usta arızayı görünce size iş kapsamını ve ücreti söylemeli. Onaydan önce işe başlanması sonradan anlaşmazlık çıkarır."),
   ("3. Malzeme dahil mi?","Teklifte işçilik ve malzemenin ayrı mı birlikte mi olduğunu netleştirin. Değişen parçanın markası ve türünü sorun."),
   ("4. Garanti sorun","Yapılan işe verilen garanti süresini ve neyi kapsadığını sorun. Mümkünse yazılı isteyin."),
   ("5. Ayrıntılı teklifi yazılı alın","Büyük işlerde (tesisat yenileme, inşaat tesisatı) iş kapsamı, malzeme, süre ve ücreti yazılı hale getirin."),
   ("6. Yorumlara bakın","Daha önce hizmet almış müşterilerin deneyimleri fikir verir. Yorumun gerçek bir müşteriden geldiğinden emin olun."),
   ("7. Çok ucuz teklife dikkat","Çevreden belirgin biçimde düşük teklif, kalitesiz malzeme ya da sonradan eklenen masraflar anlamına gelebilir."),
   ("8. Acil arızada önce vanayı kapatın","Usta gelene kadar ana vanayı kapatarak hasarı sınırlayın."),
  ],
  sss=[("Tesisatçı kesin fiyat verir mi?","Arıza görülmeden kesin fiyat zordur; ama tahmini bilgi alınabilir."),
       ("Ödeme nasıl yapılır?","Firmadan firmaya değişir. Biz yalnızca nakit alıyoruz; çalışmadan önce ödeme yöntemini sorun.")]),

 dict(slug="yazlik-ev-su-tesisati-kontrolu", ilgili=["tesisat-bakimi","ariza-tespiti"],
  title="Yazlık Ev Su Tesisatı Sezon Başı Kontrolü | Mudanya, Orhangazi, İznik | Su Tesisatçısı ES",
  desc="Yazlık evde su tesisatı sezon başında nasıl kontrol edilir? Ana vana, kaçak, sifon ve rezervuar kontrolü ile kış öncesi boşaltma. Mudanya, Gemlik, Orhangazi rehberi.",
  h1="Yazlık Ev Su Tesisatı Sezon Başı Kontrolü",
  giris="Aylarca kapalı kalan yazlıkta su açıldığı gün ortaya çıkan kaçaklar büyük hasara yol açabilir. Birkaç basit kontrol sezonu rahat geçirmenize yardımcı olur.",
  bolumler=[
   ("1. Suyu yavaş açın","Ana vanayı birden tam açmak yerine yavaş açın ve hatları dinleyin. Bir yerde fışkıran ya da sızan su varsa hemen kapatın."),
   ("2. Sayaç testi","Tüm muslukları kapatıp sayacın hareket edip etmediğine bakın. Hareket ediyorsa kaçak vardır."),
   ("3. Görünür hatlar ve bağlantılar","Fleks hortumlar, köşe vanalar, batarya altları ve makine bağlantılarını gözle ve elle kontrol edin."),
   ("4. Sifonlar ve koku","Uzun süre kullanılmayan duş, yer süzgeci ve lavabo sifonlarındaki su kuruyabilir ve koku yapar. Su dökerek doldurun."),
   ("5. Rezervuar","Rezervuarı doldurup su akıtmadığını kontrol edin."),
   ("6. Kış öncesi hazırlık","Uzun süre kapalı kalacak evde suyu kesip hatları boşaltmak, soğukta donma riskini azaltır. Dışarıda kalan boruları yalıtın."),
   ("Mudanya, Gemlik, Orhangazi ve İznik","Kıyıda nem ve tuzlu hava bağlantı parçalarını zamanla etkileyebilir. Bu bölgelerde sezon başı ve sezon sonu kontrol özellikle faydalıdır."),
  ],
  sss=[("Sezon başı kontrol ne kadar sürer?","Evin büyüklüğüne bağlıdır; çoğu yazlıkta kısa sürede tamamlanır."),
       ("Suyu kışın tamamen boşaltmak gerekir mi?","Soğuk bölgelerde ve uzun süre kapalı kalacak evlerde donma riskine karşı önerilir.")]),
]

# Ana sayfada "Sık Aranan Konular" bağlantıları (doğal ifadelerle)
KONULAR = [
 ("Su kaçağı tespiti","/hizmetler/ariza-tespiti/"),
 ("Kırmadan su kaçağı tespiti","/rehber/kirmadan-su-kacagi-tespiti-nasil-yapilir/"),
 ("Gider açma","/hizmetler/gider-acma/"),
 ("Mutfak lavabosu tıkandı","/rehber/mutfak-gideri-tikanikligi-nasil-acilir/"),
 ("Çamaşır makinesi gideri tıkandı","/rehber/camasir-bulasik-makinesi-gider-tikanikligi/"),
 ("Gömme rezervuar su kaçırıyor","/rehber/gomme-rezervuar-su-kaciriyor/"),
 ("Lavabo altından su kaçırıyor","/rehber/lavabo-altindan-su-kaciriyor/"),
 ("Banyo gideri kokuyor","/rehber/banyo-gideri-kokuyor/"),
 ("Musluk ve batarya tamiri","/hizmetler/musluk-vana-tamiri/"),
 ("Batarya kartuşu değişimi","/rehber/batarya-kartusu-nasil-degistirilir/"),
 ("Su sayacı dönüyor, kaçak mı?","/rehber/su-sayaci-donuyor-kacak/"),
 ("Acil su tesisatçısı","/hizmetler/acil-su-tesisatcisi/"),
 ("Kaba inşaat su tesisatı","/hizmetler/insaat-su-tesisati/"),
 ("Su tesisatı yenileme","/hizmetler/eski-tesisat-yenileme/"),
 ("Pis su (pimaş) tesisatı","/hizmetler/pis-su-tesisati/"),
 ("Tesisatçı seçerken dikkat edilecekler","/rehber/tesisatci-secerken-dikkat-edilmesi-gerekenler/"),
]
