# -*- coding: utf-8 -*-
"""Bursa'nın tüm ilçeleri ve başlıca mahalleleri.

DİKKAT: Mahalle adları genel bilgiye dayanır ve işletme sahibi tarafından
doğrulanmalıdır. Hizmet verilmeyen bir yer varsa listeden silip
`python3 build.py` çalıştırın.
`yakin=True`: Mudanya merkezden kısa mesafede, acil arızaya uygun ilçeler.
`yakin=False`: uzak ilçeler; planlı işler (inşaat, yenileme) için keşifle.
"""

# Mevcut 5 ilçe için profildekilere EK mahalleler (chips olarak yazılır)
DIGER = {
 "mudanya": ["Zeytinbağı (Tirilye)", "Güzelyalı", "Halitpaşa", "Işıklar", "Kumyaka", "Altıntaş"],
 "nilufer": ["Görükle", "Özlüce", "Fethiye", "Beşevler", "Ataevler", "Konak", "Balat", "Gölyazı", "Hasanağa", "İhsaniye",
             "Dumlupınar", "Üçevler", "Ertuğrulgazi", "Odunluk", "Çalı", "Kayapa", "Gökçe", "Doğanköy", "Kızılcıklı", "Altınşehir", "Demirci"],
 "osmangazi": ["Çekirge", "Kükürtlü", "Soğanlı", "Demirtaş", "Piremir", "Panayır", "Vişne", "Setbaşı", "Altıparmak", "Şehreküstü", "Reyhan", "Hocataşkın"],
 "yildirim": ["Mimar Sinan", "Yiğitler", "Davutkadı", "Millet", "Yeniyurt", "Hacıseyit", "Yavuz Selim", "Emirsultan", "Ulus"],
 "gemlik": ["Büyükkumla", "Küçükkumla", "Umurbey", "Kumsaz", "Hamidiye", "Demirsubaşı"],
}

YAKIN = {"mudanya", "nilufer", "osmangazi", "yildirim", "gemlik", "gursu", "kestel", "yenisehir", "orhangazi"}

EXTRA_DISTRICTS = [
 dict(slug="gursu", ad="Gürsu",
  giris="Gürsu'da ev, daire ve iş yerlerinde su tesisatı arızası, gider açma, boru onarımı ve tesisat montajı hizmeti veriyoruz.",
  ozel="Gürsu, Bursa merkezine bitişik; sanayi ve konutun iç içe olduğu, son yıllarda yeni yapılaşmanın arttığı bir ilçedir. Yeni yapılan site ve apartmanlarda anahtar teslim su tesisatı, eski konutlarda ise boru yenileme ve kaçak tespiti en sık ihtiyaç duyulan işlerdir. İş yerleri ve atölyeler için de su ve gider tesisatı yapıyoruz.",
  mah=[], sss=[("Gürsu'da su tesisatçısı olarak hangi işleri yapıyorsunuz?","Acil arıza, gider açma, boru onarımı, musluk ve vana tamiri, banyo ve mutfak tesisatı, inşaat tesisatı ve eski tesisat yenileme."),
               ("Gürsu'da yeni inşaat için tesisat yapıyor musunuz?","Evet. Temiz su, pis su ve daire içi dağıtımı baştan anahtar teslim yapıyoruz.")]),
 dict(slug="kestel", ad="Kestel",
  giris="Kestel'de ev ve iş yerlerinde acil su tesisatı arızası, gider açma, boru ve musluk tamiri, inşaat tesisatı hizmeti veriyoruz.",
  ozel="Kestel, Bursa'nın doğusunda, sanayi bölgeleri ve yeni konut alanlarıyla büyüyen bir ilçedir. Hem yeni binalarda tesisat montajına hem de eski konutlarda tamir ve yenilemeye ihtiyaç duyulur. İş yerleri ve fabrikalara bağlı sosyal tesisler için de su ve gider tesisatı çalışması yapıyoruz.",
  mah=[], sss=[("Kestel'de gider açma hizmeti veriyor musunuz?","Evet. Lavabo, mutfak, banyo, klozet ve ana gider tıkanıklıklarını açıyoruz."),
               ("Kestel'e acil arızada ne kadar sürede gelirsiniz?","Süre, o anki yoğunluğa ve adrese göre değişir. Arayınca tahmini varış bilgisini söyleriz.")]),
 dict(slug="yenisehir", ad="Yenişehir",
  giris="Yenişehir'de ev, iş yeri ve inşaatlarda su tesisatı, gider açma ve tamir hizmeti veriyoruz.",
  ozel="Yenişehir, Bursa'nın doğusunda, Yenişehir Havalimanı ile de bilinen bir ilçedir. Yeni konut ve iş yeri yapımının sürdüğü bölgede anahtar teslim su tesisatı, mevcut binalarda ise tamir ve yenileme hizmeti veriyoruz. Merkezden uzaklık nedeniyle planlı işlerde önceden keşifle randevu vermek en rahatıdır.",
  mah=[], sss=[("Yenişehir'de inşaat su tesisatı yapıyor musunuz?","Evet. Büyüklüğüne göre yerinde keşifle iş planı çıkarırız."),
               ("Yenişehir'e acil arızada geliyor musunuz?","Evet; ancak uzaklık nedeniyle varış süresi uzun olabilir. Arayınca durumu birlikte değerlendiririz.")]),
 dict(slug="orhangazi", ad="Orhangazi",
  giris="Orhangazi'de ev, yazlık ve iş yerlerinde su tesisatı, gider açma ve onarım hizmeti veriyoruz.",
  ozel="Orhangazi, İznik Gölü'nün kıyısında yer alan; konut, sanayi ve yazlık kullanımının bir arada görüldüğü bir ilçedir. Göl çevresindeki sezonluk evlerde uzun süre kapalı kalan tesisatın sezon başı kontrolü, merkezdeki binalarda ise gider ve boru onarımı sık yapılan işlerdir.",
  mah=[], sss=[("Orhangazi'de yazlık tesisat kontrolü yapıyor musunuz?","Evet. Sezon başı su tesisatı ve vana kontrolü yapıyoruz."),
               ("Orhangazi'de tıkanık gider açıyor musunuz?","Evet; lavabo, banyo, mutfak ve klozet gider tıkanıklıklarını açıyoruz.")]),
 dict(slug="karacabey", ad="Karacabey",
  giris="Karacabey'de ev, çiftlik evi, işletme ve inşaatlarda su tesisatı ve gider hizmeti veriyoruz.",
  ozel="Karacabey, Bursa'nın batısında, tarım ve hayvancılığın yoğun olduğu geniş bir ilçedir. Çiftlik evleri, işletmeler ve yeni konutlarda su tesisatı, gider hattı ve tamir işlerine ihtiyaç duyulur. Mudanya merkezli çalıştığımız için bu ilçedeki işleri çoğunlukla keşifle ve randevulu planlarız; acil arızada uzaklık nedeniyle varış süresi uzayabilir.",
  mah=[], sss=[("Karacabey'e gelir misiniz?","Evet; planlı işlerde keşifle, acil durumlarda uygunluğa göre geliriz. Önce arayın."),
               ("Çiftlik ve işletme tesisatı yapıyor musunuz?","Evet; su ve gider tesisatı işlerini keşifle üstleniriz.")]),
 dict(slug="inegol", ad="İnegöl",
  giris="İnegöl'de ev, iş yeri, atölye ve inşaatlarda su tesisatı, gider açma ve tamir hizmeti veriyoruz.",
  ozel="İnegöl, Bursa'nın en kalabalık ilçelerinden biri ve mobilya sektörüyle tanınır. Çok sayıda atölye, mağaza ve yeni konutun bulunduğu ilçede iş yeri su tesisatı, anahtar teslim inşaat tesisatı ve eski binalarda boru yenileme işlerine ihtiyaç duyulur. Merkezden uzaklık nedeniyle planlı işlerde önceden keşifle randevu vermenizi öneririz.",
  mah=[], sss=[("İnegöl'de iş yeri ve atölye tesisatı yapıyor musunuz?","Evet; su ve gider tesisatı için keşif yapıp iş planı çıkarıyoruz."),
               ("İnegöl'e acil arızada gelir misiniz?","Uzaklık nedeniyle varış süresi uzun olabilir; arayınca uygunluğu birlikte değerlendiririz.")]),
 dict(slug="mustafakemalpasa", ad="Mustafakemalpaşa",
  giris="Mustafakemalpaşa'da ev, iş yeri ve inşaatlarda su tesisatı, gider açma ve tamir hizmeti veriyoruz.",
  ozel="Mustafakemalpaşa, Bursa'nın batısında tarım ve sanayinin birlikte geliştiği bir ilçedir. Konutlarda tamir, tıkanıklık açma ve eski tesisat yenileme, yeni yapılarda ise anahtar teslim tesisat işlerine ihtiyaç duyulur. İlçeye planlı işler için keşifle gidiyoruz.",
  mah=[], sss=[("Mustafakemalpaşa'da gider açma yapıyor musunuz?","Evet; uygunluğa göre randevu veriyoruz."),
               ("Keşif için nasıl randevu alırım?","0531 854 75 21 numarasını arayabilir veya WhatsApp'tan yazabilirsiniz.")]),
 dict(slug="iznik", ad="İznik",
  giris="İznik'te ev, yazlık, otel ve pansiyonlarda su tesisatı, gider açma ve onarım hizmeti veriyoruz.",
  ozel="İznik, tarihi dokusu ve İznik Gölü ile tanınan bir ilçedir. Tarihi bölgedeki eski yapılarda boru ve gider onarımı, göl çevresindeki yazlık ve turizm tesislerinde ise sezon başı tesisat kontrolü ve yenileme işlerine ihtiyaç duyulur. Tarihi yapılarda müdahale öncesinde yerinde keşif şarttır.",
  mah=[], sss=[("İznik'te yazlık ve pansiyon tesisatı yapıyor musunuz?","Evet; keşifle sezon öncesi kontrol ve onarım yapıyoruz."),
               ("Eski yapılarda boru yenileme yapıyor musunuz?","Evet; önce yerinde inceleyip uygun çözümü anlatıyoruz.")]),
 dict(slug="orhaneli", ad="Orhaneli",
  giris="Orhaneli'de ev ve iş yerlerinde su tesisatı, gider açma ve onarım işlerini keşifle üstleniyoruz.",
  ozel="Orhaneli, Bursa'nın güneyinde, dağlık ve kırsal karakterli bir ilçedir. Soğuk günlerin fazla olduğu bölgelerde dışarıda kalan veya ısıtılmayan alandaki borular donup çatlayabilir; bu yüzden kış öncesi tesisat kontrolü ve boru yalıtımı önem taşır. İlçeye planlı işlerde keşifle geliyoruz.",
  mah=[], sss=[("Orhaneli'de boru donmasına karşı ne yapılır?","Açıkta kalan boruları yalıtmak, uzun süre kapalı kalacak evlerde suyu kesip hattı boşaltmak iyi bir önlemdir."),
               ("Orhaneli'ye gelir misiniz?","Planlı işlerde evet; önce arayıp uygunluğu öğrenin.")]),
 dict(slug="keles", ad="Keles",
  giris="Keles'te ev ve iş yerlerinde su tesisatı, tamir ve gider açma işlerini keşifle üstleniyoruz.",
  ozel="Keles, Bursa'nın güneyinde, Uludağ'ın güney eteklerine yakın, dağlık ve soğuk iklimli bir ilçedir. Kışın boruların donma riski yüksektir; kış öncesi tesisat kontrolü ve açıkta kalan hatların yalıtımı arızaları önler. İlçedeki işleri keşifle ve randevuyla planlıyoruz.",
  mah=[], sss=[("Keles'te kış öncesi tesisat kontrolü yapıyor musunuz?","Evet; vana, bağlantı ve açıkta kalan hatları kontrol ediyoruz."),
               ("Keles'e acil arızada gelir misiniz?","Uzaklık nedeniyle varış süresi uzun olabilir; arayınca durumu değerlendiririz.")]),
 dict(slug="harmancik", ad="Harmancık",
  giris="Harmancık'ta ev ve iş yerlerinde su tesisatı ve tamir işlerini keşifle üstleniyoruz.",
  ozel="Harmancık, Bursa'nın güneyinde, dağlık ve küçük ölçekli bir ilçedir. Kırsal yerleşimlerde ve eski evlerde boru onarımı, gider tıkanıklığı ve donma kaynaklı arızalar sık görülür. İlçedeki işleri keşifle ve randevuyla yapıyoruz.",
  mah=[], sss=[("Harmancık'ta tamir hizmeti veriyor musunuz?","Planlı işlerde evet; önce arayıp adresi ve arızayı iletin."),
               ("Köy evlerinde tesisat yapıyor musunuz?","Evet; yerinde keşifle iş kapsamını belirliyoruz.")]),
 dict(slug="buyukorhan", ad="Büyükorhan",
  giris="Büyükorhan'da ev ve iş yerlerinde su tesisatı ve tamir işlerini keşifle üstleniyoruz.",
  ozel="Büyükorhan, Bursa'nın güneyinde, kırsal yapısı ağır basan küçük bir ilçedir. Köy ve kasaba evlerinde su tesisatı, gider onarımı ve donma sonrası boru tamiri en sık ihtiyaç duyulan işlerdir. İlçeye planlı işlerde keşifle gidiyoruz.",
  mah=[], sss=[("Büyükorhan'a gelir misiniz?","Planlı işlerde evet; önce arayıp uygunluğu öğrenin."),
               ("Büyükorhan'da gider açma yapıyor musunuz?","Evet; keşif ve randevuyla yapıyoruz.")]),
]
