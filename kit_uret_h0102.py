# 1. ve 2. hafta paketleri (elle hazırlanmıştı) şablondan üretilir.
# Yer tutucu değerleri kit_h0102/<paket>.json dosyalarında durur. Kullanım: python3 kit_uret_h0102.py
import json,os,glob
from kit_build import build
HERE=os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(HERE,'kit_h0102','*.json'))):
    cfg=json.load(open(f,encoding='utf-8'))
    build(cfg,os.path.join(HERE,os.path.basename(f).replace('.json','.html')))
