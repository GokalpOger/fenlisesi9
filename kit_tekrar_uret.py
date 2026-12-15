# Hızlı tekrar kartlarını (kit_ek/<paket>.json içindeki "tekrar") ana sayfa için tek dosyada toplar.
# Kullanım: python3 kit_tekrar_uret.py  →  tekrar_kartlari.js (index.html bunu yükler)
import glob,json,os,re
HERE=os.path.dirname(os.path.abspath(__file__))
out={}
for f in sorted(glob.glob(os.path.join(HERE,'kit_ek','*.json'))):
    d=json.load(open(f,encoding='utf-8'));p=os.path.basename(f)[:-5]
    if not d.get('tekrar'):continue
    html=os.path.join(HERE,p+'.html');ad=p
    if os.path.exists(html):
        m=re.search(r'<title>([^<]*)',open(html,encoding='utf-8').read())
        if m:ad=m.group(1).split(' · ')[-1].strip()
    out[p]={'ad':ad,'k':[[k['on'],k['arka'],k['bolum']] for k in d['tekrar']]}
js='/* Otomatik üretildi: python3 kit_tekrar_uret.py. Elle düzenleme. */\nwindow.TEKRAR='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n'
open(os.path.join(HERE,'tekrar_kartlari.js'),'w',encoding='utf-8').write(js)
print('tekrar_kartlari.js:',len(out),'paket,',sum(len(v['k']) for v in out.values()),'kart')
