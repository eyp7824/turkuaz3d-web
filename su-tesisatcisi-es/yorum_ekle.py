#!/usr/bin/env python3
"""Onaylanan bir müşteri yorumunu siteye ekler ve siteyi yeniden üretir.

Örnek:
  python3 yorum_ekle.py --ad "Ahmet K." --ilce nilufer --mahalle Görükle \
     --hizmet gider-acma --puan 5 --yorum "Mutfak gideri tıkanmıştı, aynı gün açıldı."

Yalnızca gerçek müşterilerden gelen yorumları ekleyin. Uydurma yorum
yasal olarak ve arama motorları açısından risklidir.
--hizmet ve --ilce değerleri sayfa adresindeki kısa adlardır
(örn. gider-acma, insaat-su-tesisati; osmangazi, nilufer, mudanya).
"""
import argparse, json, os, subprocess, sys, datetime
here = os.path.dirname(os.path.abspath(__file__))
f = os.path.join(here, "data", "yorumlar.json")
ap = argparse.ArgumentParser()
ap.add_argument("--ad", required=True); ap.add_argument("--yorum", required=True)
ap.add_argument("--puan", type=int, required=True, choices=range(1, 6))
ap.add_argument("--hizmet", default=""); ap.add_argument("--ilce", default="")
ap.add_argument("--mahalle", default=""); ap.add_argument("--tarih", default=datetime.date.today().isoformat())
a = ap.parse_args()
if len(a.yorum.strip()) < 20: sys.exit("Yorum en az 20 karakter olmalı.")
data = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
data.append({k: v for k, v in vars(a).items() if v != ""})
json.dump(data, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
subprocess.check_call([sys.executable, os.path.join(here, "build.py")])
print("Yorum eklendi. Toplam:", len(data))
