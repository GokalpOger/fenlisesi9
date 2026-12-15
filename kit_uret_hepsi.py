# Bütün haftalık paketleri (H01-H10…) şablondan yeniden üretir. Kullanım: python3 kit_uret_hepsi.py
# Ara değerlendirme (AD) paketleri ayrı şablondan üretilir, burada yok.
import glob,os,subprocess,sys
HERE=os.path.dirname(os.path.abspath(__file__))
bet=[os.path.join(HERE,'kit_uret_h0102.py')]+sorted(f for f in glob.glob(os.path.join(HERE,'kit_uret_h[0-9][0-9]_*.py')))
hata=0
for b in bet:
    r=subprocess.run([sys.executable,b],cwd=HERE,capture_output=True,text=True)
    if r.returncode:hata+=1;print('HATA',os.path.basename(b),r.stderr[-600:])
r=subprocess.run([sys.executable,os.path.join(HERE,'kit_tekrar_uret.py')],cwd=HERE,capture_output=True,text=True)
if r.returncode:hata+=1;print('HATA kit_tekrar_uret.py',r.stderr[-600:])
else:print(r.stdout.strip())
print('üretilen betik:',len(bet),'· hata:',hata);sys.exit(1 if hata else 0)
