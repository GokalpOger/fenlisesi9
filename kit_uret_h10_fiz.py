import json, math, re
from fractions import Fraction as Fr
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
close=lambda a,b,t=1e-6:abs(a-b)<t
# FİZ.9.2.6 program sınırı: hareket grafikleri (x-t, v-t, a-t) YOK; ivmeli hareketle ilgili matematiksel işlem YOK.
# İvme yalnız kavram (hızın değişme hızı; sürat ya da yön değişimi). Hesaplar: Δx = x_son − x_ilk, yol, ortalama sürat = yol/süre,
# ortalama hız = yer değiştirme/süre, birim çevirme (km/sa ↔ m/s), sabit süratte süre = yol/sürat. Pistte π = 3 (çözümlü/test), simülasyonda π ≈ 3,14.

# ---------- sayısal doğrulamalar (metindeki her sayı burada yeniden hesaplanır) ----------
kmh=lambda ms:ms*3.6                 # m/s → km/sa
ms=lambda k:k/3.6                    # km/sa → m/s
# Neden merak: 15 km, 6 dk, sınır 120, göstergede 110
assert Fr(15)/Fr(6,60)==150 and Fr(6,60)==Fr(1,10) and 150>120>110 and Fr(15,120)*60==Fr(15,2)    # en kısa yasal süre 7,5 dk
# 3.2 konum: durak referans; fırın +300, eczane −200 ; fırın referans: durak −300, eczane −500 ; eczane→fırın Δx = +500 her iki durumda
assert 300-(-200)==500 and (300-300)-(-200-300)==500 and 0-300==-300 and -200-300==-500
# 3.3 üç yolculuk: E (0,0) → O (800 m doğu)
assert math.hypot(400,300)==500 and 500+500==1000 and 200+800+200==1200 and 800<1000<1200
# 3.4 koşucu: 400 m doğu, 100 m batı, 100 s
assert 400+100==500 and 400-100==300 and 500/100==5 and 300/100==3 and close(kmh(5),18) and close(kmh(3),10.8)
# 3.4 birim tablosu
assert all(close(kmh(v),k) for v,k in [(10,36),(15,54),(20,72),(25,90),(30,108)]) and round(ms(120),1)==33.3
# 3.4 ortalama sürat ≠ süratlerin ortalaması: 1 km 30 km/sa + 1 km 60 km/sa
assert Fr(1,30)+Fr(1,60)==Fr(1,20) and 2/Fr(1,20)==40 and (30+60)/2==45
# 3.5 iki çizgi 10 m arayla, 0,5 s → 20 m/s = 72 km/sa
assert 10/0.5==20 and close(kmh(20),72)
# Günlük 1: koridor 18 km, 7 dk 30 s, sınır 120 → 144 km/sa ; en kısa yasal süre 9 dk
assert Fr(18)/Fr(15,2*60)==144 and Fr(18,120)*60==9
# Günlük 2: ışıklar 400 m, 48 km/sa → 30 s ; 60 km/sa → 24 s (6 s erken)
assert close(400/ms(48),30) and close(400/ms(60),24) and 30-24==6
# Günlük 3: deprem toplanma alanı 900 m yol, 600 m kuş uçuşu, 15 dk
assert 900/(15*60)==1 and Fr(600,900)==Fr(2,3) and round(600/900,2)==0.67
# Günlük 4: telefon 1 s'de 14 m ; tünel 10 s'de 250 m
assert close(kmh(14),50.4) and 250/10==25 and close(kmh(25),90)
# Çözümlü T1: +2 → +9 → +5 ; referans 3 m doğuya
assert (9-2)+(9-5)==11 and 5-2==3 and [2-3,9-3,5-3]==[-1,6,2] and 2-(-1)==3
# Çözümlü T2: 45 km 30 dk
assert Fr(45)/Fr(1,2)==90 and close(ms(90),25) and 90*Fr(10,60)==15
# Çözümlü O1: 6 km doğu 20 dk, 2 km batı 10 dk
assert 6+2==8 and 6-2==4 and Fr(20+10,60)==Fr(1,2) and 8/Fr(1,2)==16 and 4/Fr(1,2)==8
# Çözümlü O2: koridor 12 km, 5 dk 20 s, sınır 120 ; kameralarda 110 ve 115
assert Fr(12)/Fr(320,3600)==135 and Fr(12,120)*60==6 and 5*60+20==320
# Çözümlü F1: R = 50 m, π = 3 ; 1,5 tur 60 s
P3=lambda r:2*3*r
assert P3(50)==300 and 1.5*300==450 and 2*50==100 and 450/60==7.5 and round(100/60,2)==1.67 and 2*300==600
# Çözümlü F2 + yeşil dalga simülasyonu (JS ydTrip ile aynı model)
def yd_trip(v,sync=True):
    m=v/3.6; t=0; stops=0; wait=0
    for i in range(1,5):
        t+=500/m; o=36*i if sync else 0
        ph=((t-o+15)%60+60)%60
        if ph>=30-1e-9: w=60-ph; t+=w; stops+=1; wait+=w
    return t,stops,wait
T50=yd_trip(50); T70=yd_trip(70); T30=yd_trip(30); TB=yd_trip(18.75); TN=yd_trip(50,False)
assert close(T50[0],144) and T50[1]==0 and close(500/ms(50),36) and close(kmh(500/36),50)
assert close(T70[0],129) and T70[1]==3 and round(500/ms(70),1)==25.7 and round(T70[2])==26 and round(kmh(2000/T70[0]),1)==55.8 and 144-129==15
assert close(500/96*3.6,18.75) and 36+60==96 and TB[1]==0 and close(TB[0],384)
assert close(T30[0],273) and T30[1]==2 and TN[1]==4 and close(TN[0],225)
# Gözlem soruları: koridor 12 km, kamera önü 90, aradaki 150 → 135 km/sa ; pist yarım tur → çap 100 m
assert Fr(2,90)+Fr(10,150)==Fr(4,45) and Fr(12)/Fr(4,45)==135 and 2*50==100
# Simülasyon varsayılanları: koridor 12 km, 110 / 150 km/sa, sınır 120
assert round(12/(2/110+10/150),1)==141.4
assert 12/(2/90+10/125)<=120<12/(2/90+10/130) and round(10/(0.1-2/90),1)==128.6      # koridor görevi 2: aradaki en çok ≈ 128 km/sa
# rf rotaları: (referans 0) düz 4→14, git-dön 4→16→10, üç bölüm 12→18→2→8
rfl=lambda r:sum(abs(r[i+1]-r[i]) for i in range(len(r)-1))
assert rfl([4,14])==10 and rfl([4,16,10])==18 and 10-4==6 and rfl([12,18,2,8])==28 and 8-12==-4
# Test
assert (5-(-3))+(5-1)==12 and 1-(-3)==4                                   # Q2
assert close(ms(90),25) and close(90*3.6,324) and 90/60==1.5             # Q3
assert 3+3==6 and Fr(6)/Fr(1,2)==12                                      # Q5
assert Fr(10)/Fr(5,60)==120 and 10/5==2                                  # Q6
assert 500-200==300 and (500-300)-(200-300)==300                         # Q8
assert close(kmh(600/40),54) and close(600/40/3.6,4.17,0.01) and round(40/600*1000,1)==66.7   # Q10
assert P3(50)/2==150 and 150/25==6 and 100/25==4                         # Q11
assert Fr(6,80)+Fr(6,120)==Fr(1,8) and Fr(12)/Fr(1,8)==96 and (80+120)/2==100 and Fr(6,80)*60==Fr(9,2)   # Q12
assert math.hypot(120,50)==130 and 120+50==170 and 170/100==1.7 and 130/100==1.3   # açık 14
# MINI
assert close(ms(72),20) and close(72*3.6,259.2) and 72/60==1.2

# ---------- statik görseller (grafik değil: harita, sayı doğrusu, sahne) ----------
NV,GD,OK,BD,IK,I2,LN,PP='var(--navy2)','var(--gold)','var(--ok)','var(--bad)','var(--ink)','var(--ink2)','var(--line)','var(--paper)'
def T(x,y,s,col=IK,a='middle',fs=13,fw=700):
    return '<text x="%s" y="%s" text-anchor="%s" style="fill:%s;font-size:%spx;font-weight:%s">%s</text>'%(x,y,a,col,fs,fw,s)
def ARW(x1,y1,x2,y2,col,w=3,dash=''):
    L=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L,(y2-y1)/L; hl=min(10,L*0.45); bx,by=x2-ux*hl,y2-uy*hl
    d=' stroke-dasharray="%s"'%dash if dash else ''
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" style="stroke:%s;stroke-width:%s"%s/>'%(x1,y1,bx,by,col,w,d)+
            '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" style="fill:%s"/>'%(x2,y2,bx-uy*hl*0.5,by+ux*hl*0.5,bx+uy*hl*0.5,by-ux*hl*0.5,col))
def SV(w,h,label,body):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s" style="max-width:%dpx;width:100%%">%s</svg>'%(w,h,label,w,body)
def PANELS(items):   # [(svg, başlık, açıklama)]
    return '<div class="grid2">'+''.join('<div class="card" style="margin:0"><b>%s</b><div class="svgwrap">%s</div><p style="font-size:15px;margin:6px 0 0">%s</p></div>'%(b,s,a) for s,b,a in items)+'</div>'
# 3.1 referans noktası: üç sahne
bus=SV(240,130,'Otobüsteki yolcu ve duraktaki kişi',
  '<rect x="0" y="108" width="240" height="22" style="fill:%s"/>'%LN+
  '<rect x="20" y="40" width="130" height="58" rx="8" style="fill:%s;opacity:.85"/>'%NV+
  ''.join('<rect x="%d" y="48" width="22" height="20" rx="3" style="fill:%s"/>'%(30+k*29,PP) for k in range(4))+
  '<circle cx="70" cy="56" r="6" style="fill:%s"/>'%IK+'<circle cx="45" cy="100" r="9" style="fill:%s"/><circle cx="125" cy="100" r="9" style="fill:%s"/>'%(IK,IK)+
  ARW(100,26,150,26,NV,3)+T(125,18,'otobüs',NV)+
  '<line x1="205" y1="50" x2="205" y2="108" style="stroke:%s;stroke-width:3"/><rect x="193" y="40" width="24" height="14" rx="3" style="fill:%s"/>'%(IK,OK)+
  '<circle cx="222" cy="80" r="6" style="fill:%s"/><line x1="222" y1="86" x2="222" y2="104" style="stroke:%s;stroke-width:3"/>'%(IK,IK)+T(205,34,'durak',OK))
ship=SV(240,130,'Körfezde ilerleyen gemi, güvertede yürüyen yolcu ve iskele',
  '<rect x="0" y="92" width="240" height="38" style="fill:%s;opacity:.35"/>'%GD+
  '<rect x="0" y="70" width="44" height="12" style="fill:%s"/><line x1="10" y1="82" x2="10" y2="110" style="stroke:%s;stroke-width:3"/><line x1="34" y1="82" x2="34" y2="110" style="stroke:%s;stroke-width:3"/>'%(I2,I2,I2)+T(24,62,'iskele',I2)+
  '<polygon points="80,72 220,72 205,100 95,100" style="fill:%s;opacity:.85"/>'%NV+'<rect x="120" y="52" width="60" height="20" style="fill:%s;opacity:.6"/>'%NV+
  '<circle cx="140" cy="44" r="5" style="fill:%s"/>'%IK+ARW(146,40,172,40,OK,2.5)+T(160,30,'yolcu',OK)+
  ARW(170,116,225,116,NV,3)+T(150,121,'gemi',NV,'end'))
esc=SV(240,130,'Yürüyen merdivende duran kişi',
  '<rect x="0" y="118" width="240" height="12" style="fill:%s"/>'%LN+
  '<polygon points="20,118 60,118 190,30 230,30 230,40 195,40 65,128 20,128" style="fill:%s;opacity:.8"/>'%I2+
  ''.join('<line x1="%d" y1="%d" x2="%d" y2="%d" style="stroke:%s;stroke-width:2"/>'%(60+k*26,118-k*17.6,74+k*26,118-k*17.6,PP) for k in range(5))+
  '<circle cx="128" cy="52" r="7" style="fill:%s"/><line x1="128" y1="59" x2="128" y2="78" style="stroke:%s;stroke-width:4"/>'%(IK,IK)+
  ARW(150,92,196,61,NV,3)+T(205,90,'merdiven',NV,'start' if False else 'middle'))
FIGREF=PANELS([(bus,'Görsel 1 · Otobüs','Koltukta oturan yolcu otobüse göre yerinde duruyor; duraktaki kişiye göre ise otobüsle birlikte ilerliyor.'),
               (ship,'Görsel 2 · Körfez\'de gemi','Güvertede yürüyen yolcu gemiye göre yavaş yürüyor; iskeleye göre ise gemiyle birlikte çok daha hızlı ilerliyor.'),
               (esc,'Görsel 3 · Yürüyen merdiven','Merdivende duran kişi bastığı basamağa göre hareketsiz; binanın duvarına göre yukarı çıkıyor.')])
# 3.2 konum: sokak üzerinde sayı doğrusu
def street():
    X=lambda m:40+(m+300)*0.55
    o=['<rect x="20" y="62" width="400" height="22" rx="4" style="fill:%s"/>'%LN]
    for m in range(-300,401,100):
        o.append('<line x1="%.1f" y1="62" x2="%.1f" y2="84" style="stroke:%s;stroke-width:1.5"/>'%(X(m),X(m),I2))
        o.append(T('%.1f'%X(m),102,('+' if m>0 else '')+str(m).replace('-','−'),I2,fs=12,fw=600))
    for m,ad,col in [(-200,'eczane',GD),(0,'durak',BD),(300,'fırın',NV)]:
        o.append('<circle cx="%.1f" cy="52" r="8" style="fill:%s"/>'%(X(m),col)); o.append(T('%.1f'%X(m),36,ad,col))
    o.append(T(40,122,'konum (m) · referans noktası: durak · + yön: doğu',I2,'start',12,600))
    o.append(ARW(360,16,412,16,IK,2.5)); o.append(T(354,20,'+ (doğu)',IK,'end',12))
    return SV(440,130,'Sokak boyunca sayı doğrusu: eczane −200 m, durak 0, fırın +300 m',''.join(o))
FIGKON=street()
# 3.3 üç yolculuk: aynı başlangıç ve bitiş
def trip(pts,label,yol):
    S=0.2; X=lambda x:20+x*S; Y=lambda y:80-y*S
    o=['<rect x="0" y="0" width="200" height="150" rx="6" style="fill:%s"/>'%PP]
    for gx in range(0,201,20): o.append('<line x1="%d" y1="0" x2="%d" y2="150" style="stroke:%s;stroke-width:.6"/>'%(gx,gx,LN))
    for gy in range(0,151,20): o.append('<line x1="0" y1="%d" x2="200" y2="%d" style="stroke:%s;stroke-width:.6"/>'%(gy,gy,LN))
    o.append('<polyline points="%s" style="fill:none;stroke:%s;stroke-width:4;stroke-linejoin:round"/>'%(' '.join('%.1f,%.1f'%(X(a),Y(b)) for a,b in pts),NV))
    o.append(ARW(X(0),Y(0)+16,X(800),Y(0)+16,GD,2.5,'5 3'))
    o.append('<circle cx="%.1f" cy="%.1f" r="6" style="fill:%s"/>'%(X(0),Y(0),IK)); o.append('<circle cx="%.1f" cy="%.1f" r="6" style="fill:%s"/>'%(X(800),Y(0),OK))
    o.append(T(X(0)+2,Y(0)-10,'E',IK,'middle',13)); o.append(T(X(800),Y(0)-10,'O',OK,'middle',13))
    o.append(T(100,144,'yol '+yol,NV,'middle',13))
    return SV(200,150,label,''.join(o))
FIGYOL=PANELS([(trip([(0,0),(800,0)],'Düz rota','800 m'),'A · Düz cadde','Evden (E) okula (O) doğrudan: alınan yol 800 m.'),
               (trip([(0,0),(400,300),(800,0)],'Marketten geçen rota','1000 m'),'B · Marketten geçerek','Önce 500 m kuzeydoğudaki markete, sonra 500 m güneydoğudaki okula: alınan yol 1000 m.'),
               (trip([(0,0),(0,-200),(800,-200),(800,0)],'Parkın kenarından dolanan rota','1200 m'),'C · Parkın kenarından','200 m güney, 800 m doğu, 200 m kuzey: alınan yol 1200 m.')])
# 3.6 ivme: dört "fotoğraf dizisi" (eşit zaman aralıklarında konumlar ve hız okları)
def strobe(kind,label):
    o=['<rect x="0" y="0" width="200" height="110" rx="6" style="fill:%s"/>'%PP]
    if kind=='bus':
        xs=[14,22,38,62,94,134]; o.append('<line x1="8" y1="70" x2="192" y2="70" style="stroke:%s;stroke-width:2"/>'%LN)
        for i,x in enumerate(xs): o.append('<circle cx="%d" cy="70" r="5" style="fill:%s"/>'%(x,IK));
        for i,x in enumerate(xs[1:]):
            L=6+i*9; o.append(ARW(x,46-(i%2)*14,x+L,46-(i%2)*14,NV,2.5))
    elif kind=='bike':
        xs=[14,54,86,110,126,134]; o.append('<line x1="8" y1="70" x2="192" y2="70" style="stroke:%s;stroke-width:2"/>'%LN)
        for x in xs: o.append('<circle cx="%d" cy="70" r="5" style="fill:%s"/>'%(x,IK))
        for i,x in enumerate(xs[:-1]):
            L=42-i*9; o.append(ARW(x,46-(i%2)*14,x+L,46-(i%2)*14,NV,2.5))
    elif kind=='turn':
        cx,cy,r=40,100,80
        o.append('<path d="M 40 20 A 80 80 0 0 1 120 100" style="fill:none;stroke:%s;stroke-width:2"/>'%LN)
        for k in range(5):
            a=math.pi/2-k*math.pi/8; x,y=cx+r*math.cos(a),cy-r*math.sin(a); tx,ty=math.sin(a),math.cos(a)
            o.append('<circle cx="%.1f" cy="%.1f" r="5" style="fill:%s"/>'%(x,y,IK)); o.append(ARW(x,y,x+28*tx,y+28*ty,NV,2.5))
    else:
        xs=[14,44,74,104,134]; o.append('<line x1="8" y1="70" x2="192" y2="70" style="stroke:%s;stroke-width:2"/>'%LN)
        for x in xs: o.append('<circle cx="%d" cy="70" r="5" style="fill:%s"/>'%(x,IK)); o.append(ARW(x,46,x+24,46,NV,2.5))
    return SV(200,110,label,''.join(o))
FIGIVM=PANELS([(strobe('bus','Duraktan kalkan otobüs: aralıklar ve oklar büyüyor'),'Görsel A · Duraktan kalkan otobüs','Eşit zaman aralıklarında aldığı yollar ve hız okları büyüyor: <b>sürat artıyor</b>.'),
               (strobe('bike','Fren yapan bisiklet: aralıklar ve oklar küçülüyor'),'Görsel B · Fren yapan bisiklet','Aralıklar ve oklar küçülüyor: <b>sürat azalıyor</b>.'),
               (strobe('turn','Virajı sabit süratle dönen araç: oklar eşit uzunlukta ama yönleri değişiyor'),'Görsel C · Virajı sabit süratle dönen araç','Aralıklar ve okların uzunluğu eşit, ama <b>okların yönü değişiyor</b>.'),
               (strobe('train','Düz rayda sabit süratle giden tren: aralıklar ve oklar aynı'),'Görsel D · Düz rayda sabit süratli tren','Aralıklar, okların uzunluğu ve yönü hep aynı: <b>hiçbir şey değişmiyor</b>.')])

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Hiçbir kamerada sınırı aşmadın, ama ceza geldi: nasıl?</h1>
  <p class="lead">Kocaeli'den geçen bir otoyolda iki kamera arasındaki yol 15 km ve sürat sınırı 120 km/sa. Bir sürücü iki kameranın önünden geçerken de göstergesine bakıyor: 110 km/sa. Yine de birkaç gün sonra ceza geliyor. Kameralar hatalı mı? Kayıtlara göre araç iki kamera arasını <b>6 dakikada</b> geçmiş. İpucu: 6 dakika, saatin onda biridir. Bu sorunun cevabı bu haftanın iki kavramı arasındaki farkta saklı: <b>anlık sürat</b> ve <b>ortalama sürat</b>.</p>
  <div class="card">
    <p>H3'te yol ile yer değiştirmeyi, sürat ile hızı ayırdık; H7'de bu kavramları konum-zaman grafiğiyle de inceledik, H8'de ivmeli hareketi grafiklerle hesapladık. Öğretim programı 9. sınıfta bu kavramların <b>tanımlarını örneklerden ve görsellerden tümevarımla</b> çıkarmamızı istiyor: hesap yapıyoruz, ama hareket grafiği çizmiyoruz ve ivmeyle hesap yapmıyoruz (bunlar 10. sınıfın konusu). Bu hafta on bir kavramı (referans noktası, konum, alınan yol, yer değiştirme, sürat, anlık sürat, ortalama sürat, hız, anlık hız, ortalama hız, ivme) baştan ve sağlam tanımlarla kuruyoruz; sonra onları trafikte kullanıyoruz: ortalama hız koridoru, yeşil dalga ve yakıt tasarrufu.</p>
  </div>
  <div class="card"><b>Program çıktıları</b>
    <p><b>FİZ.9.2.6</b> Hareketin temel kavramlarının tanımlarına yönelik tümevarımsal akıl yürütebilme</p>
    <ul>
      <li>a) Hareketin temel kavramlarına yönelik örnekleri gözlemleyerek görseller arasındaki benzerlikleri bulur.</li>
      <li>b) Hareketin temel kavramlarına ilişkin genellemeler yapar.</li>
    </ul>
    <p style="font-size:15px">Kapsam: referans noktası, konum, alınan yol, yer değiştirme, sürat, anlık sürat, ortalama sürat, hız, anlık hız, ortalama hız, ivme. Sınır: matematiksel işlemler yapılır; hareket grafiklerinden ve ivmeli hareketle ilgili matematiksel işlemlerden kaçınılır.</p>
  </div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (Tema 2 · Kuvvet ve Hareket) · tahmini süre 80 dk</div>Görsellerdeki benzerliklerden referans noktası, konum, alınan yol ve yer değiştirme tanımlarına ulaşmak · referans noktası ya da pozitif yön değişince hangi niceliklerin değişip hangilerinin değişmediğini açıklamak · ortalama sürat (alınan yol / süre) ve ortalama hız (yer değiştirme / süre) hesaplamak, km/sa ile m/s arasında çeviri yapmak · anlık sürat ile anlık hızı ayırt etmek ve bir sürat göstergesinin neyi gösterip neyi göstermediğini açıklamak · ivmeyi "hızın değişmesi" olarak tanımak: hızlanma, yavaşlama ve yön değişiminin üçünde de ivme olduğunu genellemek · ortalama hız koridoru ve yeşil dalga gibi trafik uygulamalarını bu kavramlarla yorumlamak.</div>
  <div class="box life"><div class="t">Bu hafta nasıl düşüneceğiz? Tümevarım</div>Her kavram için aynı yolu izleyeceğiz: <b>gözle</b> (birkaç görsel ya da örnek) → <b>karşılaştır</b> (bunlarda ortak olan ne, farklı olan ne?) → <b>genelle</b> (ortak olanı tek cümleyle söyle) → <b>tanımla</b> (bilimsel adını ve gerekiyorsa matematiksel ifadesini ver) → <b>yeni örnekte dene</b>. Fizikçiler de kavramlara çoğu zaman böyle ulaşır: önce gözlem, sonra genelleme.</div>
  <div class="box warn"><div class="t">Bu haftanın sınırları</div>Hareket grafiği (konum-zaman, hız-zaman, ivme-zaman) yok; konumları yalnız bir sayı doğrusu ya da harita üzerinde gösteriyoruz. İvme yalnız kavram olarak tanımlanıyor: ivmeyle hesap, ivmeli hareket denklemi yok. Hesaplarımız alınan yol, yer değiştirme, ortalama sürat, ortalama hız ve birim çevirmeyle sınırlı. H7 ve H8'deki grafik ve ivme hesapları üst sınıf önizlemesiydi; bu haftanın testinde ve hatırlatma sorularında yer almıyor.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen hafta: hareket türleri</b><p>Hareketleri öteleme (cismin bütün noktalarının aynı yönde ve aynı miktarda yer değiştirmesi), dönme (bir eksen çevresinde) ve titreşim (bir denge konumu çevresinde gidip gelme) diye sınıflandırdık; bir cisim aynı anda birden fazla hareket yapabilir (yolda giden bisikletin tekerleği hem öteleme hem dönme yapar). Bu hafta "ne kadar, hangi yöne, ne kadar hızlı?" sorularını soruyoruz: bunun için referans noktası, konum, yer değiştirme ve hız gibi kavramlara ihtiyaç var.</p></div>
    <div class="card"><b>H3: skaler ve vektörel nicelikler</b><p>Skaler nicelik yalnız büyüklükle (sayı ve birim) anlatılır: süre, kütle, alınan yol, sürat. Vektörel niceliğin yönü de vardır: kuvvet, yer değiştirme, hız. Aynı doğrultudaki vektörleri bir yönü + seçip işaretlerle yazarız: +5 m doğuya, −5 m batıya 5 m demektir. Bu hafta bu ayrımı hareketin bütün kavramlarına uygulayacağız.</p></div>
    <div class="card"><b>H2: birim çevirme</b><p>1 km = 1000 m, 1 sa = 3600 s olduğundan 1 km/sa = 1000 m / 3600 s = 1/3,6 m/s. Yani km/sa'ten m/s'ye geçerken <b>3,6'ya böl</b>, m/s'den km/sa'e geçerken <b>3,6 ile çarp</b>: 72 km/sa = 20 m/s. Dakikayı saate çevirirken 60'a böl: 6 dk = 0,1 sa, 20 dk = 1/3 sa.</p></div>
    <div class="card"><b>H7 notu ve matematik köprüsü</b><p>H7'de bu haftanın kavramlarını konum-zaman grafiğiyle de çalışmıştık; o grafik bölümleri 10. sınıf konusunun önizlemesiydi. Bu hafta aynı kavramları grafik kullanmadan, tanım ve hesapla işliyoruz. Kullanacağımız matematik oran-orantıdır: sabit süratle giden bir aracın aldığı yol süreyle doğru orantılıdır (yol = sürat × süre), belli bir yolu alma süresi ise süratle ters orantılıdır (süre = yol / sürat).</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Referans noktası: "neye göre?"</h3>
  <p><b>Gözle.</b> Aşağıdaki üç görselde birer kişi var. Her birine "hareket ediyor mu?" diye sor.</p>
  %%FIGREF%%
  <p><b>Karşılaştır.</b> Üç görselde de aynı kişi için iki ayrı cevap verilebiliyor: otobüsteki yolcu otobüse göre duruyor ama duraktaki kişiye göre hareket ediyor; güvertedeki yolcu gemiye göre yavaş, iskeleye göre hızlı; merdivendeki kişi basamağa göre durgun, binaya göre hareketli. Ortak olan şu: "hareket ediyor" ya da "duruyor" cümlesi, <b>neye göre</b> baktığımızı söylemeden tamamlanmıyor.</p>
  <div class="box def"><div class="t">Genelleme → tanım: referans noktası</div><b>Bilgi:</b> Bir cismin hareketli mi durgun mu olduğu, gözlemin yapıldığı noktaya ve o noktada duran gözlemciye göre belirlenir. Hareketi tarif etmek için seçilen bu noktaya <b>referans noktası</b> denir. Bir cisim, referans noktasına göre konumu zamanla değişiyorsa o referansa göre <b>hareketli</b>, değişmiyorsa <b>durgundur</b>. Mutlak (her şeye göre) durgunluk yoktur: Dünya'ya göre duran bir bina, Güneş'e göre Dünya ile birlikte hareket eder.</div>
  <h3>3.2 Konum</h3>
  <p><b>Gözle.</b> Bir sokakta durağı referans noktası seçelim ve doğuyu + yön alalım. Fırın durağın 300 m doğusunda, eczane 200 m batısında:</p>
  <div class="svgwrap">%%FIGKON%%</div>
  <p><b>Karşılaştır.</b> "Fırın nerede?" sorusuna "300 m uzakta" demek yetmez: eczane de durağa 200 m uzaklıkta ama ters tarafta. Bir yeri tam söylemek için üç bilgi gerekiyor: <b>neye göre</b> (referans noktası), <b>ne kadar uzakta</b> ve <b>hangi yönde</b>.</p>
  <div class="box def"><div class="t">Genelleme → tanım: konum</div><b>Bilgi:</b> Bir cismin seçilen referans noktasına göre bulunduğu yere <b>konum</b> denir. Konum, referans noktasından cisme çizilen bir ok ile gösterilir: uzunluğu uzaklığı, yönü konumun yönünü verir. Bu yüzden konum <b>vektörel</b> bir niceliktir. Tek doğrultuda konumu işaretli bir sayıyla yazarız: fırın x = +300 m, eczane x = −200 m. Referans noktasını fırın seçseydik durak x = −300 m, eczane x = −500 m olurdu: <b>konum değerleri referans noktasına bağlıdır</b>.</div>
  <div class="sim">
    <h3>Cetvel üzerinde yürüyüş: referans noktası ve konum</h3>
    <div class="hint">Düz bir yolun üzerine 20 m'lik bir cetvel serdik. Bir rota seç ve "▶ Yürüt" ile yürüyüşü izle (ya da "İlerleme" sürgüsünü kullan). Turuncu oklar rotanın bölümleri, mavi kesikli ok yer değiştirme. Cetvelin altındaki sayılar, seçtiğin referans noktasına göre konum değerleridir. Görev: (1) Rota bitince "Referans noktası" sürgüsünü kaydır: hangi değerler değişiyor, hangileri değişmiyor? (2) "+ yön" düğmesiyle pozitif yönü ters çevir: ne değişiyor? (3) Hangi rotada alınan yol yer değiştirmenin büyüklüğüne eşit?</div>
    <div class="ctrl">
      <label>Referans noktası <input type="range" id="rfR" min="0" max="20" step="1" value="0"><output id="rfRo">0</output></label>
      <button class="alt" id="rfDir">+ yön: sağ (değiştir)</button>
    </div>
    <div class="ctrl">
      <label>İlerleme <input type="range" id="rfP" min="0" max="100" step="1" value="100"><output id="rfPo">100</output> %</label>
      <button id="rfGo">▶ Yürüt</button>
    </div>
    <div class="ctrl"><button class="alt" data-rfr="0">Düz gidiş</button><button class="alt" data-rfr="1">Git-dön</button><button class="alt" data-rfr="2">Üç bölüm</button></div>
    <div class="svgwrap"><svg id="rfSvg" viewBox="0 0 720 290" role="img" aria-label="Cetvel üzerinde yürüyen cisim, referans noktası, konum değerleri ve yer değiştirme oku"></svg></div>
    <div class="readout" id="rfOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Konumun referans noktasına bağlı olduğunu, yer değiştirmenin ve alınan yolun ise bağlı olmadığını: referans noktasını kaydırınca bütün konum değerleri aynı miktarda değişir, ama son konum ile ilk konumun farkı (yer değiştirme) aynı kalır. Pozitif yönü ters çevirmek konumların ve yer değiştirmenin işaretini değiştirir; yer değiştirmenin büyüklüğü ve alınan yol değişmez. Cisim yön değiştirmeden gidiyorsa alınan yol yer değiştirmenin büyüklüğüne eşittir, yön değiştiriyorsa ondan büyüktür.</div>

  <h3>3.3 Alınan yol ve yer değiştirme</h3>
  <p><b>Gözle.</b> Bir öğrencinin evden (E) okula (O) gittiği üç farklı gün. Turuncu çizgi izlediği rota, mavi kesikli ok evden okula çizilen ok.</p>
  %%FIGYOL%%
  <p><b>Karşılaştır.</b> Üç rotanın uzunluğu farklı (800, 1000, 1200 m), ama üçünde de başlangıç ve bitiş noktası aynı ve mavi ok aynı: 800 m doğuya. Mavi ok rotanın nereden geçtiğini "umursamıyor"; yalnız nereden başlayıp nerede bittiğine bakıyor.</p>
  <div class="box def"><div class="t">Genelleme → tanım: alınan yol ve yer değiştirme</div><b>Bilgi:</b> Hareket eden cismin izlediği rotanın toplam uzunluğuna <b>alınan yol</b> denir; yönü yoktur, skalerdir ve hep pozitiftir. Cismin ilk konumundan son konumuna çizilen oka <b>yer değiştirme</b> denir; büyüklüğü ve yönü vardır, vektöreldir. Tek doğrultuda: <b>Δx = x<sub>son</sub> − x<sub>ilk</sub></b>. Yer değiştirmenin büyüklüğü hiçbir zaman alınan yoldan büyük olamaz; ikisi yalnız cisim düz bir çizgi üzerinde yön değiştirmeden gittiğinde eşittir. Cisim başladığı yere dönerse yer değiştirme sıfırdır, ama alınan yol sıfır değildir.</div>
  <div class="formula"><div class="m">Δx = x<sub>son</sub> − x<sub>ilk</sub> &nbsp;·&nbsp; |Δx| ≤ alınan yol</div><div class="why">Δ (delta) "değişim" demektir: son değer eksi ilk değer. İşaret yönü taşır: Δx &gt; 0 ise + yönde, Δx &lt; 0 ise − yönde yer değiştirme.</div></div>
  <div class="box warn"><div class="t">Tuzak: "Yer değiştirme = gidilen mesafe"</div>Günlük dilde "10 km yol yaptım" ile "10 km öteye gittim" aynı anlamda kullanılır. Fizikte değildir: bir koşu pistinde 10 tur atan sporcu kilometrelerce yol alır, ama başladığı çizgide bitirirse yer değiştirmesi sıfırdır.</div>

  <h3>3.4 Sürat ve hız: ortalama değerler</h3>
  <p><b>Gözle.</b> Bir koşucu düz bir yolda 400 m doğuya koşuyor, sonra dönüp 100 m batıya koşuyor; bütün bunlar 100 s sürüyor. "Bu koşucu ne kadar hızlıydı?" sorusuna iki farklı cevap verilebilir:</p>
  <ol class="steps">
    <li>Koşucunun bacakları 400 + 100 = 500 m koştu: her saniyede ortalama 500 / 100 = <b>5 m/s</b>.<div class="why">Burada yönle ilgilenmedik; yalnız ne kadar yol alındığına baktık.</div></li>
    <li>Koşucu başladığı yerden 400 − 100 = 300 m doğuya gitti: her saniyede ortalama 300 / 100 = <b>3 m/s doğuya</b>.<div class="why">Burada yalnız ilk ve son konuma baktık; geri dönülen 100 m, ileri gidilen 100 m'yi götürdü.</div></li>
  </ol>
  <div class="box def"><div class="t">Genelleme → tanım: ortalama sürat ve ortalama hız</div><b>Bilgi:</b> Alınan yolun bu yolun alındığı süreye oranına <b>ortalama sürat</b> denir; skalerdir. Yer değiştirmenin geçen süreye oranına <b>ortalama hız</b> denir; vektöreldir ve yönü yer değiştirmenin yönüdür. <b>Sürat</b>, hareketin ne kadar çabuk olduğunu; <b>hız</b> ise hem ne kadar çabuk hem hangi yöne olduğunu anlatır. İkisinin de SI birimi m/s'dir; trafikte km/sa kullanılır.</div>
  <div class="formula"><div class="m">ortalama sürat = alınan yol / süre &nbsp;·&nbsp; ortalama hız = Δx / Δt</div><div class="why">Koşucu: ortalama sürat 5 m/s (18 km/sa), ortalama hız 3 m/s doğuya (10,8 km/sa). Yön değiştiren harekette ortalama sürat, ortalama hızın büyüklüğünden büyüktür.</div></div>
  <div style="overflow-x:auto"><table>
    <tr><th>km/sa</th><td>36</td><td>54</td><td>72</td><td>90</td><td>108</td><td>120</td></tr>
    <tr><th>m/s</th><td>10</td><td>15</td><td>20</td><td>25</td><td>30</td><td>≈ 33,3</td></tr>
  </table></div>
  <div class="box warn"><div class="t">Tuzak: ortalama sürat, süratlerin ortalaması değildir</div>Bir sürücü 1 km'yi 30 km/sa ile, sonraki 1 km'yi 60 km/sa ile gidiyor. Ortalama sürat (30 + 60)/2 = 45 km/sa değildir! Süreleri hesapla: 1/30 sa + 1/60 sa = 1/20 sa (3 dk). Ortalama sürat = 2 km / (1/20 sa) = <b>40 km/sa</b>. Sürücü yavaş bölümde daha uzun süre kaldığı için ortalama yavaş süratte daha yakındır. Ortalama her zaman "toplam yol / toplam süre" ile bulunur.</div>

  <h3>3.5 Anlık sürat ve anlık hız</h3>
  <p><b>Gözle.</b> Üç ölçüm aracı düşün: (1) otomobilin <b>sürat göstergesi</b> her an bir değer gösteriyor ve araç yavaşlayınca hemen düşüyor; (2) yol kenarındaki <b>radar</b> aracın tam önünden geçtiği anki süratini ölçüyor; (3) yola 10 m arayla çizilmiş iki çizgi arasını bir araç 0,5 s'de geçiyor: 10 / 0,5 = 20 m/s = 72 km/sa. Bu çok kısa sürede aracın sürati pek değişemez.</p>
  <p><b>Karşılaştır.</b> Üçünde de ortak olan: ölçüm <b>tek bir an</b> ya da çok kısa bir süre için yapılıyor. Koridordaki "6 dakikada 15 km" ise uzun bir sürenin ortalamasıdır. Kısa süreli ölçüm hareketin o anki durumunu, uzun süreli ölçüm bütün yolculuğu özetler.</p>
  <div class="box def"><div class="t">Genelleme → tanım: anlık sürat ve anlık hız</div><b>Bilgi:</b> Cismin belli bir andaki süratine <b>anlık sürat</b> denir: ortalama sürati gittikçe kısalan bir süre için hesaplarsak bulduğumuz değer anlık sürate yaklaşır. Cismin belli bir andaki hızına <b>anlık hız</b> denir: büyüklüğü anlık sürate eşittir, yönü cismin o anda gitmekte olduğu yöndür. Otomobilin göstergesi <b>anlık sürati</b> gösterir: araç geri giderken ya da virajı dönerken de yalnız bir sayı gösterir, yönü göstermez.</div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>"Süreyi gittikçe kısaltma" fikri, ileriki sınıflarda matematikte <b>türev</b> adıyla tam olarak tanımlanır: anlık hız, Δt sıfıra yaklaşırken Δx/Δt oranının yaklaştığı değerdir. Bu kutudaki ifade bu haftanın test sorularında kullanılmaz.</div>
  <div class="sim">
    <h3>Gösterge ve pusula: sürat mi, hız mı?</h3>
    <div class="hint">Sol tarafta bir aracın yukarıdan görünüşü, sağda sürat göstergesi ve pusula var (harita: yukarısı kuzey). Bir rota seç, "▶ Sür" ile izle ya da "Zaman" sürgüsünü kullan. Önce pusula kapalıyken göstergeye bak: hangi bilgi eksik? Sonra "Pusulayı ekle" kutusunu işaretle: aracın üstünde turuncu ok o anki hızı, soluk kesikli ok biraz önceki hızı gösterir. Görev: (1) Hangi rotalarda gösterge değeri hiç değişmediği hâlde hız değişiyor? (2) "Kavşak" rotasında hangi bölümlerde hız değişiyor? (3) Hız hiçbir zaman değişmeyen rota hangisi?</div>
    <div class="ctrl">
      <label>Sürat <input type="range" id="gpV" min="20" max="90" step="5" value="50"><output id="gpVo">50</output> km/sa</label>
      <label>Zaman <input type="range" id="gpT" min="0" max="100" step="1" value="30"><output id="gpTo">30</output> %</label>
    </div>
    <div class="ctrl"><button id="gpGo">▶ Sür</button><label><input type="checkbox" id="gpC"> Pusulayı ekle (yön bilgisi)</label></div>
    <div class="ctrl"><button class="alt" data-gpr="0">Düz yol</button><button class="alt" data-gpr="1">Viraj</button><button class="alt" data-gpr="2">Dairesel pist</button><button class="alt" data-gpr="3">Kavşak: yavaşla, dur, kalk</button></div>
    <div class="svgwrap"><svg id="gpSvg" viewBox="0 0 720 400" role="img" aria-label="Yukarıdan görünen araç, sürat göstergesi ve pusula"></svg></div>
    <div class="readout" id="gpOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Sürat göstergesinin yalnız anlık sürati verdiğini: virajda ve dairesel pistte gösterge sabit kalırken aracın gittiği yön, yani anlık hızı değişir. Anlık hızı tam söylemek için sürate yön bilgisi eklemek gerekir (pusula). Hız iki yoldan değişebilir: büyüklüğü (sürat) değişerek ya da yönü değişerek. Düz yolda sabit süratle giden aracın hızı hiç değişmez.</div>

  <h3>3.6 İvme: hız değişiyorsa</h3>
  <p><b>Gözle.</b> Aşağıdaki dört dizide bir cismin eşit zaman aralıklarındaki yerleri (noktalar) ve o anlardaki hızları (oklar) çizildi.</p>
  %%FIGIVM%%
  <p><b>Karşılaştır.</b> A, B ve C'de hız oklarında bir şey değişiyor: A'da uzunluk artıyor, B'de azalıyor, C'de uzunluk aynı ama yön dönüyor. D'de ise hiçbir şey değişmiyor. A, B ve C'nin ortak özelliği: <b>hız vektörü değişiyor</b>. D bu özelliği taşımayan karşı örnek.</p>
  <div class="box def"><div class="t">Genelleme → tanım: ivme</div><b>Bilgi:</b> Hızdaki değişimin ne kadar çabuk olduğunu anlatan niceliğe <b>ivme</b> denir: ivme, <b>hızın değişme hızıdır</b>. Hız bir vektör olduğu için ivme de vektöreldir. Hızın büyüklüğü (sürat) artıyorsa, azalıyorsa ya da hızın yönü değişiyorsa cisim <b>ivmeli</b> hareket eder. Düz bir yolda sabit süratle giden cismin hızı değişmez; ivmesi sıfırdır.</div>
  <div style="overflow-x:auto"><table>
    <tr><th>Hareket</th><th>Sürat değişiyor mu?</th><th>Yön değişiyor mu?</th><th>İvme var mı?</th></tr>
    <tr><td>Duraktan kalkan otobüs</td><td>evet, artıyor</td><td>hayır</td><td><b>var</b></td></tr>
    <tr><td>Kırmızı ışıkta duran bisiklet</td><td>evet, azalıyor</td><td>hayır</td><td><b>var</b></td></tr>
    <tr><td>Virajı sabit süratle dönen araç</td><td>hayır</td><td>evet</td><td><b>var</b></td></tr>
    <tr><td>Düz rayda sabit süratli tren</td><td>hayır</td><td>hayır</td><td>yok</td></tr>
  </table></div>
  <div class="box warn"><div class="t">Tuzaklar</div>1) <b>"Çok hızlı giden cismin ivmesi büyüktür."</b> Hayır: düz rayda sabit 300 km/sa ile giden hızlı tren çok hızlıdır ama hızı değişmediği için ivmesi sıfırdır; duraktan yeni kalkan otobüs yavaştır ama ivmelidir. İvme hızın büyüklüğüyle değil, <b>değişimiyle</b> ilgilidir. &nbsp; 2) <b>"Sürati sabitse ivmesi yoktur."</b> Hayır: yön değişimi de hız değişimidir. &nbsp; 3) Bu hafta ivmeyi yalnız tanıyoruz; ivmenin nasıl hesaplandığı ve ivmeli hareketin denklemleri 10. sınıf konusudur.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Otoyolda ortalama hız koridoru</h3>
    <p><b>Durum:</b> Kocaeli'den geçen bir otoyolda iki kamera arası 18 km, sürat sınırı 120 km/sa (değerler örnek). Bir sürücü kameraların önünden 100 km/sa ile geçiyor, aradaki yolda ise hızlanıyor. Sistem, plakayı iki kamerada okuyup geçiş süresini 7 dk 30 s olarak kaydediyor.</p>
    <p><b>Kavramla bağ:</b> Kameraların önündeki 100 km/sa <b>anlık sürat</b>; sistemin hesapladığı ise iki kamera arasındaki <b>ortalama sürat</b>: kameralar arasındaki yolun uzunluğu bölü geçiş süresi. Sistemin adı "ortalama hız" olsa da yol uzunluğunu kullandığı için fizik diliyle ölçtüğü ortalama sürattir.</p>
    <p><b>Hesap:</b> 7 dk 30 s = 7,5 dk = 0,125 sa. Ortalama sürat = 18 km / 0,125 sa = <b>144 km/sa</b>. Sınıra uyan bir sürücünün bu koridoru geçmesi en az 18 / 120 sa = 0,15 sa = <b>9 dk</b> sürer.</p>
    <p><b>Sonuç:</b> Ortalama sürat 120 km/sa'i aştığı için kameraların önünde yavaşlamak cezayı önlemez. Koridor sistemi, sürücüyü yolun tamamında sınıra uymaya yönlendirir; sürat arttıkça durma mesafesi ve çarpışmanın etkisi büyüdüğü için bu, can güvenliği için önemlidir. Bu örnekte yasal tolerans ve yönetmelik ayrıntıları ele alınmıyor.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Yeşil dalga ve yakıt tasarrufu</h3>
    <p><b>Durum:</b> İzmit'te ışıklı kavşakların art arda sıralandığı bir caddede ışıklar 400 m arayla yerleştirilmiş. Belediye ışıkları öyle ayarlamış ki her ışık, bir öncekinden 30 s sonra yeşile dönüyor (değerler örnek).</p>
    <p><b>Kavramla bağ:</b> Bu düzene <b>yeşil dalga</b> denir: belli bir sabit süratle giden sürücü her ışığa yeşil yanarken varır. Hangi sürat? İki ışık arasındaki yolu, ışıklar arasındaki gecikme süresinde alan sürat.</p>
    <p><b>Hesap:</b> Gereken sürat = 400 m / 30 s = 13,3 m/s ≈ <b>48 km/sa</b> (400 m / (48/3,6 m/s) = 30 s). 60 km/sa ile giden bir sürücü iki ışık arasını 24 s'de alır: her ışığa 6 s erken varır ve kırmızıya yakalanma olasılığı artar.</p>
    <p><b>Sonuç:</b> Yeşil dalgada daha hızlı gitmek genellikle kazandırmaz, çoğu zaman durup beklemeye yol açar. Her durup kalkışta araç yeniden hızlanmak için ek yakıt harcar, beklerken de motor rölantide yakıt yakar. Önerilen süratte durmadan gitmek yakıt tasarrufu sağlar, egzoz salımını ve trafikteki dur-kalk gerginliğini azaltır.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deprem tatbikatı: toplanma alanına giden yol</h3>
    <p><b>Durum:</b> Kocaeli'de bir aile deprem çantasını hazırlayıp evden mahallenin toplanma alanına yürüyor. Haritada toplanma alanı evin kuş uçuşu 600 m kuzeydoğusunda; sokakları izleyerek yürüdükleri yol ise 900 m ve yürüyüş 15 dk sürüyor.</p>
    <p><b>Kavramla bağ:</b> Kuş uçuşu uzaklık <b>yer değiştirmenin büyüklüğü</b>, sokaklardan yürünen 900 m <b>alınan yol</b>dur. Ev referans noktası seçilirse toplanma alanının konumu "600 m kuzeydoğu"dur.</p>
    <p><b>Hesap:</b> 15 dk = 900 s. Ortalama sürat = 900 m / 900 s = <b>1 m/s</b>. Ortalama hızın büyüklüğü = 600 m / 900 s ≈ <b>0,67 m/s</b>, yönü kuzeydoğu.</p>
    <p><b>Sonuç:</b> Tahliye planı yaparken haritadaki kuş uçuşu uzaklık yanıltıcıdır: varış süresini alınan yol ve yürüme sürati belirler. Yıkıntı ya da kapalı sokak yüzünden rota uzarsa yer değiştirme aynı kalır ama alınan yol ve süre artar. Bu yüzden tatbikatta gerçek rota yürünür.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Telefonun konum uygulaması: anlık sürati nasıl tahmin eder?</h3>
    <p><b>Durum:</b> Bir aile otomobille yolculuk ederken telefondaki harita uygulaması aracın süratini gösteriyor. Uygulama konumu yaklaşık her saniye güncelliyor; son 1 saniyede araç 14 m ilerlemiş. Araç bir tünele giriyor; sinyal kesiliyor ve uygulama tünelden çıkınca 10 s'de 250 m gidildiğini hesaplıyor.</p>
    <p><b>Kavramla bağ:</b> Çok kısa sürede (1 s) hesaplanan ortalama sürat, <b>anlık sürate</b> çok yakındır. Uzun sürede (10 s) hesaplanan değer ise o sürenin <b>ortalamasıdır</b>: tünelin içinde aracın yavaşlayıp hızlandığını göremez.</p>
    <p><b>Hesap:</b> 14 m / 1 s = 14 m/s = 14 · 3,6 = <b>50,4 km/sa</b>. Tünel: 250 m / 10 s = 25 m/s = <b>90 km/sa</b> (ortalama).</p>
    <p><b>Sonuç:</b> Uygulamanın gösterdiği değer, ölçüm aralığı kısaldıkça anlık sürate yaklaşır. Uygulama ardışık konumlardan ya da telefonun pusulasından (manyetik alan algılayıcısı) gidiş yönünü de bulabildiği için ekranda aracın yönünü de gösterir; sürat ile yön birlikte anlık hızı anlatır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Koşu pisti: tam turda yer değiştirme</h3>
    <div class="hint">Yarıçapı 50 m olan dairesel bir pist (yukarısı kuzey). Koşucu S noktasından başlayıp saat yönünün tersine sabit süratle koşuyor. "Tur" sürgüsüyle koşucunun ne kadar koştuğunu, "Sürat" sürgüsüyle süratini seç ya da "▶ Koş" ile izle. Turuncu çizgi alınan yol, mavi ok yer değiştirme, koşucunun üstündeki turuncu ok o anki hızı. Görev: (1) Yer değiştirme hangi tur değerlerinde en büyük, hangilerinde sıfır? (2) Ortalama sürat ile ortalama hızın büyüklüğü ne zaman en çok farklıdır? (3) Koşucunun sürati sabitken hızı da sabit mi?</div>
    <div class="ctrl">
      <label>Tur <input type="range" id="pkN" min="0" max="2" step="0.05" value="0.5"><output id="pkNo">0,5</output></label>
      <label>Sürat <input type="range" id="pkV" min="2" max="10" step="0.5" value="5"><output id="pkVo">5</output> m/s</label>
    </div>
    <div class="ctrl"><button id="pkGo">▶ Koş</button><button class="alt" data-pkn="0.25">Çeyrek tur</button><button class="alt" data-pkn="0.5">Yarım tur</button><button class="alt" data-pkn="1">Tam tur</button><button class="alt" data-pkn="1.5">1,5 tur</button><button class="alt" data-pkn="2">2 tur</button></div>
    <div class="svgwrap"><svg id="pkSvg" viewBox="0 0 720 380" role="img" aria-label="Dairesel pist, koşucu, alınan yol ve yer değiştirme oku"></svg></div>
    <div class="readout" id="pkOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Alınan yolun koştukça hep arttığını, yer değiştirmenin ise yalnız başlangıç ve şimdiki konuma bağlı olduğunu: yarım turda yer değiştirme pistin çapı kadardır (en büyük), tam turda sıfırdır. Bu yüzden tam turda ortalama hız sıfırken ortalama sürat sıfır değildir. Koşucunun sürati sabit olsa da hızının yönü sürekli değişir; dairesel pistte koşmak ivmeli bir harekettir.</div>
  <div class="sim">
    <h3>Ortalama hız koridoru: anlık mı, ortalama mı?</h3>
    <div class="hint">İki kamera arasındaki yolun uzunluğunu ve sürat sınırını seç. Araç her kameranın önündeki 1 km'de "kamera önü süratiyle", aradaki yolda "aradaki süratle" sabit süratle gidiyor (sürat değişimleri anında oluyor sayılır). "▶ Geçir" ile izle: gösterge anlık sürati, saat kameradan beri geçen süreyi gösterir. Kamera önündeki ölçüm (noktasal ölçüm) anlık sürate, koridor ölçümü ortalama sürate bakar. Görev: (1) "Kamerada yavaşlayan" ayarında hangi ölçüm cezaya yol açıyor? (2) Kamera önünde 90 km/sa ile geçen bir sürücü, 12 km'lik koridorda 120 km/sa sınırına uymak için aradaki yolda en çok kaç km/sa ile gidebilir? Dene!</div>
    <div class="ctrl">
      <label>Kameralar arası <input type="range" id="krD" min="5" max="20" step="1" value="12"><output id="krDo">12</output> km</label>
      <label>Sınır <input type="range" id="krL" min="80" max="140" step="10" value="120"><output id="krLo">120</output> km/sa</label>
    </div>
    <div class="ctrl">
      <label>Kamera önü <input type="range" id="krK" min="60" max="160" step="5" value="110"><output id="krKo">110</output> km/sa</label>
      <label>Aradaki <input type="range" id="krM" min="60" max="180" step="5" value="150"><output id="krMo">150</output> km/sa</label>
    </div>
    <div class="ctrl"><button id="krGo">▶ Geçir</button><button class="alt" data-krp="0">Kurala uyan</button><button class="alt" data-krp="1">Kamerada yavaşlayan</button><button class="alt" data-krp="2">Tam sınırda</button></div>
    <div class="svgwrap"><svg id="krSvg" viewBox="0 0 720 300" role="img" aria-label="İki kamera arasındaki yol, araç, sürat göstergesi ve süre"></svg></div>
    <div class="readout" id="krOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Anlık sürat ile ortalama sürat arasındaki farkı: kameranın önünde ölçülen değer yalnız o anı anlatır; koridor ise bütün yol için "toplam yol / toplam süre" hesaplar. Ortalama sürat, sürücünün en uzun süre kaldığı sürate yakındır; kısa bir yavaşlama ortalamayı pek değiştirmez. Koridoru sınıra uyarak geçmenin en kısa süresi "yol / sınır" kadardır.</div>
  <div class="sim">
    <h3>Yeşil dalga: aynı süratle, durmadan</h3>
    <div class="hint">2 km'lik bir caddede 500 m arayla dört ışık var. Her ışık 60 s'lik bir döngüde 30 s yeşil, 30 s kırmızı yanıyor. "Senkron" açıkken her ışığın yeşil penceresi bir öncekinden 36 s sonra açılıyor (yeşil dalga). Araç seçtiğin süratle sabit gidiyor; kırmızıda ışığın önünde durup yeşil yanınca aynı süratle yoluna devam ediyor (hızlanma ve yavaşlama anında oluyor sayılır). "▶ Sür" ile izle ya da "Zaman" sürgüsüyle gez. Görev: (1) Hangi süratte hiç durmadan geçiliyor? (2) 70 km/sa ile gitmek kaç saniye kazandırıyor, kaç kez durduruyor? (3) Senkronu kapat: 50 km/sa ile ne oluyor? (4) Bir bisikletli de yeşil dalgayı yakalayabilir mi?</div>
    <div class="ctrl">
      <label>Sürat <input type="range" id="ydV" min="15" max="80" step="1" value="50"><output id="ydVo">50</output> km/sa</label>
      <label>Zaman <input type="range" id="ydT" min="0" max="400" step="1" value="0"><output id="ydTo">0</output> s</label>
    </div>
    <div class="ctrl"><button id="ydGo">▶ Sür</button><label><input type="checkbox" id="ydS" checked> Işıklar senkron (yeşil dalga)</label></div>
    <div class="ctrl"><button class="alt" data-ydv="50">50 km/sa</button><button class="alt" data-ydv="70">70 km/sa</button><button class="alt" data-ydv="30">30 km/sa</button><button class="alt" data-ydv="18.75">Bisiklet: 18,75 km/sa</button></div>
    <div class="svgwrap"><svg id="ydSvg" viewBox="0 0 720 260" role="img" aria-label="Dört trafik ışığı olan cadde ve ilerleyen araç"></svg></div>
    <div class="readout" id="ydOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Yeşil dalganın, ışıklar arası yol ile ışıklar arası gecikme süresinin oranına eşit bir sürat için kurulduğunu (500 m / 36 s = 50 km/sa). Bu süratle giden araç hiç durmaz. Daha hızlı giden araç ışıklara erken varır ve kırmızıda bekler: varış süresi pek kısalmaz, ama durup kalkma sayısı (ve yakıt tüketimi) artar. Senkron bozulunca aynı süratle bile defalarca durulur. Bekleme süreleri de hesaba katıldığında ortalama sürat, seçilen süratten küçük olur.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Koşu pistinde koşucu 0,5 tur ve 1,5 tur koştuğunda yer değiştirme aynı mı? Alınan yol? (Pistin çapı 100 m.) &nbsp; 2) Koridor simülasyonunda 12 km, sınır 120 km/sa, kamera önü 90 km/sa, aradaki 150 km/sa seç. Ortalama sürat kaç km/sa? Ceza var mı? &nbsp; 3) Yeşil dalgada senkronu kapatıp 50 km/sa seç. Araç kaç kez duruyor, 4. ışıktan kaçıncı saniyede geçiyor? Senkron açıkken bu süre neydi? &nbsp; 4) Cetvel simülasyonunda "Git-dön" rotasını referans noktası 0 iken yürüt: alınan yol ve yer değiştirme kaç m? Referans noktasını 10 yapınca hangisi değişir?</div>
  <div class="box life"><div class="t">Fen lisesi uygulaması (*) 1 · Drama: hareket kavramlarıyla bir sahne</div>Öğretim programı fen liselerinde hareket kavramlarını bir drama ya da performans senaryosuyla canlandırmayı zorunlu tutar ve senaryoda <b>üçten fazla</b> kavram kullanılmasını ister. Görev: 1–2 dakikalık bir sahne yaz ve arkadaşlarınla canlandır. Roller kişi değil, görev olsun: "Sürücü", "Yolcu", "Durak tabelası (referans noktası)", "Koridor kamerası", "Pusula". Örnek iskelet: Yolcu "Ben duruyorum!" der; Durak tabelası "Bana göre gidiyorsun!" diye itiraz eder (referans noktası). Sürücü göstergeyi gösterip "Hep 110'la gittim." der; Koridor kamerası "Ama 15 km'yi 6 dakikada geçtin, ortalama süratin 150 km/sa." cevabını verir (anlık ve ortalama sürat). Pusula virajda araya girer: "Sürat aynı ama yön değişti, hızın değişti, demek ki ivmen var!" (hız ve ivme). Değerlendirme ölçütü: en az dört kavram doğru tanımıyla kullanılıyor mu? En az bir sayısal hesap (ortalama sürat ya da ortalama hız) doğru mu? Bir yanılgı sahnede düzeltiliyor mu?</div>
  <div class="box life"><div class="t">Fen lisesi uygulaması (*) 2 · Teknolojik model: sürat göstergesini hız göstergesine dönüştür</div>Otomobillerin göstergesi anlık sürati gösterir. Program, fen liselerinde bunu <b>hız göstergesine</b> dönüştürecek bir teknolojik model önerilmesini zorunlu tutar. Önerin şu soruları cevaplamalı: (1) Hız göstergesinin sürat göstergesine ek olarak hangi bilgiyi vermesi gerekir? (Yön.) (2) Yön bilgisi nereden alınabilir? (Örneğin manyetik pusula algılayıcısı ya da uydu konum sisteminin kısa aralıklarla ölçtüğü ardışık konumlar.) (3) Gösterge bu bilgiyi nasıl gösterecek? (Örneğin kadranın ortasında, gidiş yönünü gösteren ve uzunluğu süratle büyüyen bir ok.) (4) Model şu durumları doğru gösteriyor mu: geri vites, virajı sabit süratle dönme, kavşakta durma? Önerini bir çizim ve bir paragrafla sun; "Gösterge ve pusula" simülasyonu fikir verebilir.</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Düz bir pistte doğu + yön, başlangıç çizgisi referans noktası. Bir oyuncak araba x = +2 m'den x = +9 m'ye gidiyor, sonra geri dönüp x = +5 m'de duruyor. Alınan yol ve yer değiştirme nedir? Referans noktası başlangıç çizgisinin 3 m doğusuna taşınırsa ne değişir?</h3>
    <ol class="steps"><li>Alınan yol: (9 − 2) + (9 − 5) = 7 + 4 = <b>11 m</b>.<div class="why">Alınan yol iki bölümün uzunluklarının toplamıdır; geri dönülen bölüm de yola eklenir, çıkarılmaz.</div></li><li>Yer değiştirme: Δx = x<sub>son</sub> − x<sub>ilk</sub> = 5 − 2 = <b>+3 m</b> (3 m doğuya).<div class="why">Yer değiştirme yalnız ilk ve son konuma bakar; araç arada 9 m'ye kadar gitmiş olsa da sonuç değişmez.</div></li><li>Yeni referansla konumlar: 2 − 3 = −1 m, 9 − 3 = +6 m, 5 − 3 = +2 m. Yer değiştirme: 2 − (−1) = <b>+3 m</b>; yol yine 11 m.<div class="why">Referans noktasını kaydırmak bütün konumlardan aynı sayıyı çıkarır; farklar (yer değiştirme) ve uzunluklar (yol) değişmez.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Bir şehirlerarası otobüs 45 km'lik bir yolu 30 dakikada alıyor. Ortalama sürati km/sa ve m/s cinsinden kaçtır? Bu süre içinde gösterge bazen 70, bazen 110 km/sa gösterdiyse bu bir çelişki midir?</h3>
    <ol class="steps"><li>30 dk = 0,5 sa. Ortalama sürat = 45 km / 0,5 sa = <b>90 km/sa</b>.<div class="why">Süreyi saate çevirmek birimleri uyumlu yapar: km / sa → km/sa.</div></li><li>90 / 3,6 = <b>25 m/s</b>.<div class="why">1 km/sa = 1000 m / 3600 s = 1/3,6 m/s; km/sa'ten m/s'ye geçerken 3,6'ya bölünür.</div></li><li>Çelişki değil: 70 ve 110 km/sa <b>anlık</b> süratlerdir, 90 km/sa ise bütün yolun <b>ortalamasıdır</b>. Bu ortalamayla 10 dakikada 90 · (1/6) = 15 km yol alınır.<div class="why">Ortalama sürat, otobüsün aynı sürede aynı yolu sabit süratle alsaydı sahip olacağı sürattir; anlık değerler bunun üstünde ve altında olabilir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Doğu + alınan bir sahil yolunda bir bisikletli 6 km doğuya 20 dakikada, sonra 2 km batıya 10 dakikada gidiyor. Alınan yol, yer değiştirme, ortalama sürat ve ortalama hız nedir?</h3>
    <ol class="steps"><li>Alınan yol = 6 + 2 = <b>8 km</b>; yer değiştirme = (+6) + (−2) = <b>+4 km</b> (4 km doğuya).<div class="why">Yolda yönler önemsiz, yer değiştirmede işaretlerle toplanır (H3: aynı doğrultudaki vektörler).</div></li><li>Toplam süre = 20 + 10 = 30 dk = 0,5 sa. Ortalama sürat = 8 / 0,5 = <b>16 km/sa</b>.</li><li>Ortalama hız = 4 / 0,5 = <b>8 km/sa doğuya</b>.<div class="why">Ortalama hızı bulmak için yer değiştirme toplam süreye bölünür; dönüş bölümünün süresi de sayılır. Yön değiştiren harekette ortalama sürat ortalama hızın büyüklüğünden büyüktür.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · 12 km'lik bir ortalama hız koridorunda sınır 120 km/sa. Bir araç ilk kameradan 14:10:00'da, ikinciden 14:15:20'de geçiyor; kameralar aracın süratini 110 ve 115 km/sa ölçüyor. Araç sınırı aşmış mıdır? Sınıra uyan biri koridoru en az kaç dakikada geçer?</h3>
    <ol class="steps"><li>Geçiş süresi = 5 dk 20 s = 320 s = 320/3600 sa.<div class="why">Saat farkını önce saniyeye, sonra saate çevirmek birimleri km/sa ile uyumlu yapar.</div></li><li>Ortalama sürat = 12 km / (320/3600 sa) = 12 · 3600 / 320 = <b>135 km/sa</b> &gt; 120 km/sa: koridorda <b>sınır aşılmış</b>.<div class="why">Kameralardaki 110 ve 115 km/sa anlık değerlerdir; aracın aradaki yolda çok daha hızlı gittiğini ancak ortalama ortaya çıkarır.</div></li><li>En kısa yasal süre = 12 / 120 sa = 0,1 sa = <b>6 dk</b>. Araç 5 dk 20 s'de geçtiği için bu süreden kısa kalmış.<div class="why">Sınırdaki sürat, verilen yol için en kısa süreyi belirler: süre = yol / sürat. Koridoru bundan kısa sürede geçen herkes, en az bir yerde sınırı aşmıştır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Yarıçapı 50 m olan dairesel bir pistin en güney noktasından başlayan bir koşucu sabit süratle 1,5 tur koşup 60 s'de duruyor (π = 3 alın). Alınan yol, yer değiştirme, ortalama sürat ve ortalama hız nedir? Koşu boyunca koşucu ivmeli midir?</h3>
    <ol class="steps"><li>Pistin çevresi = 2 · π · r = 2 · 3 · 50 = 300 m. Alınan yol = 1,5 · 300 = <b>450 m</b>.<div class="why">Bir tur, çevre uzunluğu kadar yoldur; tam turlar da yola eklenir.</div></li><li>1 tam tur koşucuyu başlangıca getirir; kalan yarım tur onu pistin tam karşısına (en kuzey noktaya) götürür. Yer değiştirme = çap = <b>100 m kuzeye</b>.<div class="why">Yer değiştirme ilk ve son konumu birleştiren oktur; tam turlar "unutulur". Dairede iki nokta arasındaki en büyük uzaklık çaptır.</div></li><li>Ortalama sürat = 450 / 60 = <b>7,5 m/s</b>; ortalama hız = 100 / 60 ≈ <b>1,67 m/s kuzeye</b>. 2 tur koşsaydı ortalama hız sıfır olurdu.</li><li>Sürati sabit ama gittiği yön sürekli değişiyor: hızı değiştiği için koşucu <b>ivmelidir</b>.<div class="why">İvme hızın değişme hızıdır ve hız bir vektördür: yalnız yönün değişmesi de hız değişimidir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir caddede ışıklar 500 m arayla dizilmiş. Her ışık 60 s'lik döngüde 30 s yeşil yanıyor ve her ışığın yeşil penceresi bir öncekinden 36 s sonra açılıyor. (a) Yeşil dalganın sürati nedir? (b) Bir bisikletli hangi sabit süratle giderse o da hiç durmaz? (c) 70 km/sa ile giden bir sürücü ne kazanır?</h3>
    <ol class="steps"><li>(a) Sürat = 500 m / 36 s ≈ 13,9 m/s; 13,9 · 3,6 = <b>50 km/sa</b>.<div class="why">Yeşil dalga, ışıklar arası yolu ışıklar arası gecikmede alan sürate göre kurulur.</div></li><li>(b) Döngü 60 s olduğundan bir sonraki ışığa 36 + 60 = 96 s'de varan da yeşile denk gelir: 500 / 96 ≈ 5,2 m/s = <b>18,75 km/sa</b>.<div class="why">Işıklar her 60 s'de aynı duruma döner; 36 s'ye bir döngü eklemek aynı "yeşil" anına karşılık gelir. Bu, bisiklet için makul bir sürattir.</div></li><li>(c) 70 km/sa ile iki ışık arası ≈ 25,7 s sürer. Yeşil dalga simülasyonundaki modelde sürücü 1. ışıktan geçer, 2., 3. ve 4. ışıkta toplam yaklaşık 26 s bekler; 4. ışıktan 129. saniyede geçer. 50 km/sa ile giden sürücü hiç durmadan 144. saniyede geçer.<div class="why">Kazanç yalnız 15 s, ama 3 kez durup kalkmak var: bekleme dahil ortalama sürat 2000 m / 129 s ≈ 55,8 km/sa olur, seçilen 70 km/sa'ten çok küçüktür. Her duruş ek yakıt ve fren aşınması demektir.</div></li></ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Aksi belirtilmedikçe hareket düz bir yol boyuncadır ve doğu (sağ) yönü + alınır. Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Referans noktası ve konum</b>Hareket ya da durgunluk bir referans noktasına göre söylenir. Konum, referans noktasına göre uzaklık ve yönle verilen vektörel niceliktir; tek doğrultuda işaretli sayıyla yazılır. Referans noktası değişince konum değerleri değişir.</div>
    <div class="card"><b>Alınan yol ve yer değiştirme</b>Alınan yol: izlenen rotanın uzunluğu (skaler, hep pozitif). Yer değiştirme: ilk konumdan son konuma ok, Δx = x<sub>son</sub> − x<sub>ilk</sub> (vektörel). |Δx| ≤ yol; başlangıca dönülürse Δx = 0. Referans değişince ikisi de değişmez.</div>
    <div class="card"><b>Sürat ve hız</b>Ortalama sürat = alınan yol / süre (skaler); ortalama hız = yer değiştirme / süre (vektörel). Anlık sürat: o andaki sürat (gösterge); anlık hız: anlık sürat + o andaki yön. 1 km/sa = 1/3,6 m/s. Ortalama sürat, süratlerin ortalaması değildir.</div>
    <div class="card"><b>İvme (kavram)</b>İvme hızın değişme hızıdır, vektöreldir. Hızlanma, yavaşlama ve yön değişimi (sabit süratle dönme dahil) ivmeli harekettir; düz yolda sabit süratle gitmek ivmesizdir. Büyük hız büyük ivme demek değildir.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Yer değiştirmeyi alınan yolla karıştırmak: gidip dönülen yolu yer değiştirmede toplamak ya da başlangıca dönen cismin yolunu sıfır sanmak.</li>
    <li>"Referans noktası değişince yer değiştirme de değişir" sanmak: referans yalnız konum değerlerini değiştirir; pozitif yönün ters çevrilmesi ise yalnız işaretleri değiştirir.</li>
    <li>Ortalama sürati iki süratin ortalaması diye hesaplamak; ortalama hızda geri dönüş bölümünü ya da bekleme süresini toplam süreye katmamak.</li>
    <li>Göstergedeki değeri "hız" sanmak (gösterge anlık sürati gösterir, yön yoktur) ya da anlık değeri ortalama değerle karıştırmak (kamera önünde yavaşlamak ortalamayı düşürmez).</li>
    <li>"Sürati sabitse ivmesi yoktur" ya da "çok hızlı gidenin ivmesi büyüktür" demek: yön değişimi de ivmedir; ivme hızın değişimiyle ilgilidir, büyüklüğüyle değil. km/sa ile m/s çevirisinde 3,6 ile çarpma ve bölmeyi karıştırmak da bu listeye eklenebilir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü: Hafta 11</div><b>Hafta 11: Kuvvet ve vektör pekiştirme.</b> Bu hafta yer değiştirme ve hızın vektör olduğunu, pistte yer değiştirmenin yönünün koşucuyla birlikte döndüğünü gördük. Gelecek hafta vektörleri <b>kareli düzlemde</b>, dik bileşenleriyle (trigonometri kullanmadan) toplayacak ve doğadaki dört temel kuvveti karşılaştıracağız. Hazırlık sorusu: Kareli bir kâğıtta bir öğrenci 3 birim doğuya, sonra 4 birim kuzeye yürüyor. Alınan yol kaç birimdir? Yer değiştirmenin büyüklüğü kaç birimdir, nasıl bulunur? <b>Ara Değerlendirme 2</b> Hafta 12'den sonra yapılacak ve H5–H12'yi kapsayacak.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
for k,v in [('%%FIGREF%%',FIGREF),('%%FIGKON%%',FIGKON),('%%FIGYOL%%',FIGYOL),('%%FIGIVM%%',FIGIVM)]:
    assert SEC.count(k)==1, k
    SEC=SEC.replace(k,v)
assert math.hypot(3,4)==5 and 3+4==7       # H11 hazırlık sorusu

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Düz bir yolda ilerleyen bir bisikletin tekerleği hangi hareket türlerini yapar?',"o":['Hem öteleme hem dönme','Yalnız öteleme','Yalnız dönme','Öteleme ve titreşim'],"a":0,"e":"Tekerleğin merkezi bisikletle birlikte ileri gider (öteleme), tekerlek de kendi ekseni çevresinde döner (dönme). \"Yalnız öteleme\" dönmeyi, \"yalnız dönme\" ise tekerleğin yolda ilerlediğini gözden kaçırmaktır; titreşim bir denge konumu çevresinde gidip gelmedir. Bu hafta tekerleğin merkezinin ötelemesini anlatan kavramları (konum, yer değiştirme, hız) tanımlıyoruz."},
 {"s":'<span class="tag">H3 · 7 hafta önce</span> Aşağıdaki niceliklerden hangisi vektöreldir?',"o":['Yer değiştirme','Alınan yol','Sürat','Süre'],"a":0,"e":"Yer değiştirmenin hem büyüklüğü hem yönü vardır (ör. 300 m doğuya): vektöreldir. Alınan yol, sürat ve süre yalnız büyüklükle anlatılır: skalerdir. Bu hafta aynı ikiliyi hızda da göreceğiz: sürat skaler, hız vektörel."},
 {"s":'<span class="tag">H2 · birim çevirme</span> Bir yolun sürat sınırı 72 km/sa\'tir. Bu sürat kaç m/s\'dir?',"o":['20 m/s','259,2 m/s','1,2 m/s','2 m/s'],"a":0,"e":"1 km/sa = 1000 m / 3600 s = 1/3,6 m/s, öyleyse 72 / 3,6 = 20 m/s. 259,2 bölmek yerine 3,6 ile çarpmak; 1,2 saati 60 s sanmak (72/60); 2 ise 1000 ile 3600'ün yerini karıştırıp bir sıfır kaybetmektir. Bu hafta trafik örneklerinde bu çeviriyi sık kullanacağız."}]

QUIZ_L=[
 {"s":"Yürüyen merdivende kıpırdamadan duran biri için \"hareket ediyor\" ve \"duruyor\" ifadelerinden hangisi doğrudur?","o":['İkisi de doğru olabilir; referans noktasına bağlıdır','Yalnız "hareket ediyor" doğrudur; kişi binaya göre yükselmektedir','Yalnız "duruyor" doğrudur; kişi adım atmamaktadır','İkisi de yanlıştır; hareket yalnız Güneş\'e göre tanımlanır'],"a":0,"e":"Kişi bastığı basamağa göre durgun, binanın duvarına göre hareketlidir. Hareket ve durgunluk bir referans noktasına göre söylenir; referans belirtilmeden iki ifade de tamamlanmaz. \"Yalnız hareket ediyor\" ve \"yalnız duruyor\" tek bir referansı tek doğru sanmak; \"yalnız Güneş'e göre\" ise mutlak bir referans olduğunu sanmaktır."},
 {"s":"Doğu + alınan düz bir yolda bir cisim x = −3 m'den x = +5 m'ye gidiyor, sonra geri dönüp x = +1 m'de duruyor. Cismin aldığı yol ve yer değiştirmesi nedir?","o":['Yol 12 m, yer değiştirme +4 m','Yol 4 m, yer değiştirme +12 m','Yol 12 m, yer değiştirme +12 m','Yol 8 m, yer değiştirme +4 m'],"a":0,"e":"Yol: (5 − (−3)) + (5 − 1) = 8 + 4 = 12 m. Yer değiştirme: x_son − x_ilk = 1 − (−3) = +4 m. \"Yol 4, yer değiştirme 12\" iki kavramı yer değiştirmek; \"ikisi de 12\" geri dönüşü yer değiştirmede de toplamak; \"yol 8\" ise geri dönülen bölümü yola katmamaktır."},
 {"tag":'bağlam',"s":"Kocaeli'de bir çevre yolunda sürat sınırı 90 km/sa'tir. Bu sınır kaç m/s'dir?","o":['25 m/s','324 m/s','1,5 m/s','250 m/s'],"a":0,"e":"90 km/sa = 90 · 1000 m / 3600 s = 90 / 3,6 = 25 m/s. 324 m/s 3,6 ile çarpmak; 1,5 m/s yalnız 60'a bölmek; 250 m/s ise 1000 ile 3600'ü karıştırıp bir basamak kaydırmaktır."},
 {"s":"Bir otomobilin göstergesinde okunan \"80 km/sa\" değeri hangi niceliktir?","o":['Anlık sürat','Anlık hız','Ortalama sürat','Ortalama hız'],"a":0,"e":"Gösterge o anki sürati gösterir ve yön bilgisi vermez (araç geri giderken ya da virajda da yalnız bir sayı görürüz). Anlık hız için yön de gerekir. Ortalama değerler ise bir süre boyunca alınan yol ya da yer değiştirme bölü o süreyle bulunur; gösterge bunu yapmaz."},
 {"tag":'bağlam',"s":"İzmit sahil yolunda bir sporcu 3 km doğuya koşup aynı yoldan başladığı noktaya dönüyor. Bütün koşu 30 dakika sürüyor. Sporcunun ortalama sürati ve ortalama hızı nedir?","o":['Ortalama sürat 12 km/sa, ortalama hız sıfır','Ortalama sürat 6 km/sa, ortalama hız 6 km/sa','Ortalama sürat sıfır, ortalama hız 12 km/sa','Ortalama sürat 12 km/sa, ortalama hız 12 km/sa doğuya'],"a":0,"e":"Alınan yol 3 + 3 = 6 km, süre 0,5 sa: ortalama sürat 6 / 0,5 = 12 km/sa. Sporcu başladığı yere döndüğü için yer değiştirme sıfır, ortalama hız da sıfırdır. \"6 km/sa\" süreyi 1 saat sanmak; \"ortalama sürat sıfır\" iki kavramı yer değiştirmek; \"12 km/sa doğuya\" ise dönüşü yer değiştirmeden düşmemektir."},
 {"tag":'bağlam',"s":"Uzunluğu 10 km olan bir ortalama hız koridorunda sürat sınırı 100 km/sa'tir. Bir aracın iki kameradaki anlık sürati 90 km/sa ölçülüyor; araç iki kamera arasını 5 dakikada geçiyor. Hangisi doğrudur?","o":['Ortalama sürati 120 km/sa olduğu için koridorda sınırı aşmıştır','Kameralardaki sürati 90 km/sa olduğu için sınırı aşmamıştır','Ortalama sürati 50 km/sa olduğu için sınırı aşmamıştır','Ortalama sürati 2 km/sa olduğu için sınırı aşmamıştır'],"a":0,"e":"5 dk = 5/60 sa = 1/12 sa; ortalama sürat 10 / (1/12) = 120 km/sa &gt; 100 km/sa. Kameralardaki 90 km/sa yalnız o anların süratidir. 50 km/sa süreyi 0,2 sa (12 dk) almak; 2 km/sa ise dakikayı saate çevirmeden bölmektir (10/5)."},
 {"s":"Doğu + alınan bir yolda bir araç, durağın 200 m doğusundan 500 m doğusuna gidiyor. Referans noktası olarak durak yerine durağın 300 m doğusundaki eczane seçilirse hangisi doğru olur?","o":['Aracın ilk ve son konumu değişir; yer değiştirmesi değişmez','Aracın yer değiştirmesi değişir; ilk ve son konumları değişmez','Aracın hem konumları hem yer değiştirmesi değişir','Aracın aldığı yol değişir; yer değiştirmesi değişmez'],"a":0,"e":"Durağa göre konumlar +200 m ve +500 m; eczaneye göre −100 m ve +200 m. Yer değiştirme iki durumda da +300 m (500 − 200 = 200 − (−100)). Referans noktası konum değerlerini değiştirir, farkları ve uzunlukları (yer değiştirme, yol) değiştirmez."},
 {"s":"Dairesel bir pistte sabit süratle giden bir oyuncak araba için hangisi doğrudur?","o":['Sürati sabittir ama hızının yönü değiştiği için ivmelidir','Sürati sabit olduğundan hızı da sabittir; ivmesi yoktur','Hızı sabittir ama sürati sürekli değişir; ivmelidir','İvmesi yoktur, çünkü ivme yalnız hızlanırken oluşur'],"a":0,"e":"Sürat (hızın büyüklüğü) sabit, ama arabanın gittiği yön sürekli değişiyor; hız bir vektör olduğu için hız değişiyor ve araba ivmelidir. \"Hızı da sabit\" sürat ile hızı karıştırmak; \"sürati değişir\" durumu tersine çevirmek; \"yalnız hızlanırken\" ise yavaşlama ve yön değişiminin de ivme olduğunu unutmaktır."},
 {"s":"Evden okula giden üç rota çiziliyor: biri düz, biri marketten geçen, biri parkın kenarından dolanan. Üç rotada başlangıç ve bitiş noktaları aynıdır, rotaların uzunlukları farklıdır. Bu görsellerden yapılabilecek doğru genelleme hangisidir?","o":['Başlangıç ve bitişi aynı olan hareketlerin yer değiştirmesi eşittir','Rota uzadıkça yer değiştirmenin büyüklüğü de artar','Yer değiştirmenin büyüklüğü her zaman alınan yola eşittir','En kısa rotada yer değiştirme en küçüktür'],"a":0,"e":"Yer değiştirme yalnız ilk ve son konuma bağlıdır; üç rotada da aynıdır. Alınan yol ise rotaya bağlıdır. \"Rota uzadıkça artar\" ve \"en kısa rotada en küçük\" yer değiştirmeyi yol gibi düşünmek; \"her zaman eşittir\" ise yalnız düz ve yön değiştirmeyen hareket için doğrudur."},
 {"tag":'bağlam',"s":"<b>Bilgi:</b> Yeşil dalgada ışıklar, belli bir sabit süratle giden aracın her ışığa yeşil yanarken varacağı biçimde art arda yakılır.<br>Bir caddede ışıklar 600 m arayla diziliyor ve her ışığın yeşili bir öncekinden 40 s sonra yanıyor. Bu yeşil dalgayı yakalamak için hangi sabit süratle gidilmelidir?","o":['54 km/sa','15 km/sa','4,2 km/sa','66,7 km/sa'],"a":0,"e":"Gereken sürat = 600 m / 40 s = 15 m/s = 15 · 3,6 = 54 km/sa. 15 km/sa m/s'yi km/sa sanmak; 4,2 km/sa 3,6 ile çarpmak yerine bölmek; 66,7 ise oranı ters kurmaktır (40 s / 0,6 km)."},
 {"s":"Yarıçapı 50 m olan dairesel bir pistte bir koşucu bir noktadan başlayıp yarım tur koşuyor ve bu 25 s sürüyor (π = 3 alın). Koşucunun ortalama sürati ve ortalama hızının büyüklüğü nedir?","o":['Ortalama sürat 6 m/s, ortalama hız 4 m/s','Ortalama sürat 4 m/s, ortalama hız 6 m/s','Ortalama sürat 6 m/s, ortalama hız 6 m/s','Ortalama sürat 6 m/s, ortalama hız sıfırdır'],"a":0,"e":"Yarım tur yolu = π · r = 3 · 50 = 150 m → 150 / 25 = 6 m/s. Yarım turda koşucu pistin tam karşısındadır: yer değiştirme çap kadar, 100 m → 100 / 25 = 4 m/s. \"4 ve 6\" iki kavramı yer değiştirmek; \"ikisi de 6\" yer değiştirmeyi yol sanmak; \"ortalama hız sıfır\" ise yarım turu tam turla karıştırmaktır."},
 {"tag":'bağlam',"s":"12 km'lik bir ortalama hız koridorunda sınır 100 km/sa'tir. Bir sürücü koridorun ilk 6 km'sini 80 km/sa, son 6 km'sini 120 km/sa sabit süratle gidiyor. Bu sürücü için hangisi doğrudur?","o":['Ortalama sürati 96 km/sa; koridorda sınırı aşmamıştır','Ortalama sürati 100 km/sa; tam sınırdadır','Ortalama sürati 120 km/sa; koridorda sınırı aşmıştır','Ortalama sürat hesaplanamaz; koridorun bütün anlık süratleri gerekir'],"a":0,"e":"Süreler: 6/80 = 0,075 sa (4,5 dk) ve 6/120 = 0,05 sa (3 dk); toplam 0,125 sa. Ortalama sürat 12 / 0,125 = 96 km/sa &lt; 100 km/sa. \"100 km/sa\" süratlerin ortalamasını almak (sürücü yavaş bölümde daha uzun kaldı); \"120\" yalnız en büyük anlık değere bakmak; \"hesaplanamaz\" ise ortalamanın yalnız toplam yol ve toplam süreyle bulunduğunu gözden kaçırmaktır."},
 {"open":True,"s":"Fen lisesi uygulaması: Otomobillerin göstergesi bir \"sürat göstergesi\"dir. (a) Bu göstergenin gösterdiği nicelik neden hız değildir? Bir örnekle açıkla. (b) Göstergeyi bir \"hız göstergesine\" dönüştürmek için hangi bilgi eklenmelidir ve bu bilgi hangi algılayıcı ya da yöntemle elde edilebilir? (c) Önerdiğin gösterge, virajı sabit 60 km/sa ile dönen bir aracı nasıl gösterir? Bu araç ivmeli midir? Neden?","ans":"(a) Gösterge yalnız büyüklüğü (anlık sürat) gösterir, yön bilgisi vermez. Örneğin araç doğuya da batıya da 60 km/sa ile gitse, geri viteste gitse ya da virajı dönse gösterge aynı \"60\" değerini gösterir; hız ise vektörel olduğundan yönü de içermelidir. (b) Yön bilgisi eklenmelidir: manyetik pusula algılayıcısı (telefonlardaki gibi) ya da uydu konum sisteminin kısa aralıklarla ölçtüğü ardışık konumlar aracın gidiş yönünü verir. Gösterge, örneğin kadranın ortasında gidiş yönünü gösteren ve uzunluğu süratle orantılı bir okla hem sürati hem yönü gösterebilir (ya da \"60 km/sa, kuzeydoğu\" gibi yazabilir). (c) Virajda sürat değeri 60 km/sa olarak sabit kalır, ama yön oku viraj boyunca döner (ör. doğudan kuzeye). Hızın yönü değiştiği için hız değişir; ivme hızın değişme hızı olduğundan araç ivmelidir.","e":"Ölçüt: (a) göstergenin yalnız anlık sürati gösterdiği, yön bilgisinin eksik olduğu ve doğru bir örnek; (b) yön bilgisinin eklenmesi ve uygun bir kaynak (pusula/manyetik algılayıcı, ardışık konum ölçümü) ile makul bir gösterim önerisi; (c) virajda sürat sabit, yön değişiyor → hız değişiyor → ivmeli yargısı."},
 {"open":True,"s":"Deprem tatbikatında bir öğrenci okul binasının kapısından çıkıp önce 120 m doğuya, sonra köşeden dönüp 50 m kuzeye yürüyerek toplanma alanına varıyor. Yürüyüş toplam 100 s sürüyor. (a) Alınan yolu ve yer değiştirmenin büyüklüğünü bul; yer değiştirmenin yönünü tarif et. (b) Ortalama sürati ve ortalama hızın büyüklüğünü hesapla. (c) Öğrenci köşeyi dönerken süratini hiç değiştirmediyse o sırada ivmesi var mıdır? (d) Referans noktası okul kapısı yerine toplanma alanı seçilseydi (a) ve (b)'deki sonuçlardan hangileri değişirdi?","ans":"(a) Alınan yol = 120 + 50 = 170 m. Yer değiştirme kapıdan toplanma alanına çizilen oktur; dik üçgenin hipotenüsü: √(120² + 50²) = √16900 = 130 m, yönü kuzeydoğu (doğuya daha yakın). (b) Ortalama sürat = 170 / 100 = 1,7 m/s; ortalama hızın büyüklüğü = 130 / 100 = 1,3 m/s (yönü yer değiştirmeyle aynı). (c) Evet: köşede gidiş yönü doğudan kuzeye döndüğü için hız değişir; sürat sabit olsa da ivme vardır. (d) Hiçbiri değişmez: referans noktası değişince yalnız konum değerleri değişir (ör. kapı artık toplanma alanının 130 m güneybatısında, batıya daha yakın bir yönde olur); yol, yer değiştirme, ortalama sürat ve ortalama hız aynı kalır.","e":"Ölçüt: yol 170 m ve yer değiştirme 130 m (Pisagor, H3), yön tarifi; 1,7 m/s ve 1,3 m/s; yön değişiminin ivme olduğu; referans değişince yalnız konumların değiştiği."}]

# ---------- test yapı kontrolleri ----------
strip=lambda h:re.sub(r'<[^>]+>','',re.sub(r'<svg[\s\S]*?</svg>','',h)).replace('&lt;','<').replace('&gt;','>')
mc=[q for q in QUIZ_L if not q.get('open')]
assert len(mc)==12 and len(QUIZ_L)==14 and len(MINI_L)==3 and sum(1 for q in QUIZ_L if q.get('open'))==2
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc+MINI_L)
assert all(q.get('e') for q in QUIZ_L+MINI_L) and all(q.get('ans') for q in QUIZ_L if q.get('open'))
longest=sum(1 for q in mc if len(strip(q['o'][0]))>=max(len(strip(o)) for o in q['o'][1:]))
assert longest<=4, longest
ALL=SEC+J(QUIZ_L)+J(MINI_L)
QM=J(QUIZ_L)+J(MINI_L)
# program sınırı: grafik yok, ivme hesabı yok
assert 'grafi' not in QM.lower() and 'Δv' not in ALL and 'm/s²' not in ALL and 'v₀' not in ALL and '½' not in ALL
assert 'grafi' not in SEC.split('id="t3"')[1].lower() and SEC.lower().count('grafi')<=9   # yalnız t1–t2'deki sınır cümlelerinde
assert not re.search(r'konum-zaman grafiğ(i|inde) (çiz|eğim)|hız-zaman grafiğinin',ALL)
# "Fen lisesi derinliği" kutusuna özgü terimler test/mini/hatırlatma metninde yok
assert ALL.count('Fen lisesi derinliği (program dışı)')==1
assert all(w not in QM.lower() for w in ['türev','sıfıra yaklaş'])
assert 'Ali Han' not in ALL and '{{' not in ALL
for q in QUIZ_L: assert '<svg' not in q['s']
# t3–t8 yapı
assert SEC.count('class="sim"')==5 and SEC.count('class="hint"')==5 and SEC.count('Bu simülasyon neyi gösteriyor?')==5
sect=lambda a,b:SEC.split('id="%s"'%a)[1].split('id="%s"'%b)[0] if b else SEC.split('id="%s"'%a)[1]
t1,t3,t4,t5,t6,t8=sect('t1','t2'),sect('t3','t4'),sect('t4','t5'),sect('t5','t6'),sect('t6','t7'),sect('t8',None)
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2 and t3.count('<b>Bilgi:</b>')>=5
assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4
assert t8.count('<li>')==5 and 'Ara Değerlendirme 2' in t8 and 'Hafta 12' in t8 and 'H5–H12' in t8 and 'Hafta 11' in t8
assert t5.count('Fen lisesi uygulaması (*)')==2
CODES=['FİZ.9.2.6']
CRUMB='Fizik · Tema 2 Kuvvet ve Hareket · Hafta 10 · '+', '.join(CODES)
assert all(c in CRUMB and c in t1 for c in CODES) and 'Ünite' not in CRUMB
# HTML metninde çıplak "<" kalmasın (etiket dışı)
for blk in [SEC]+[q["s"] for q in QUIZ_L+MINI_L]+[o for q in mc+MINI_L for o in q["o"]]+[q["e"] for q in QUIZ_L+MINI_L]+[q['ans'] for q in QUIZ_L if q.get('open')]:
    assert not re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]
print('doğru seçeneğin en uzun (ya da eşit) olduğu ÇS sayısı:',longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'))

MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- yardımcılar --- */
function fmtN(v,d){if(d==null)d=2;const p=Math.pow(10,d);let r=Math.round(v*p)/p;if(Math.abs(r)<1e-12)r=0;return String(r).replace('.',',').replace('-','−');}
function sgnN(v,d){const r=fmtN(v,d);return (r!=='0'&&v>0?'+':'')+r;}
function arrow(svg,x1,y1,x2,y2,col,w,dash){const L=Math.hypot(x2-x1,y2-y1);if(L<1){svg.appendChild(el('circle',{cx:x1,cy:y1,r:4,fill:col}));return;}const ux=(x2-x1)/L,uy=(y2-y1)/L,hl=Math.min(13,L*0.5);const bx=x2-ux*hl,by=y2-uy*hl;svg.appendChild(el('line',{x1,y1,x2:bx,y2:by,stroke:col,'stroke-width':w||4,'stroke-linecap':'round','stroke-dasharray':dash||'none'}));svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(bx-uy*hl*0.5)+' '+(by+ux*hl*0.5)+' L'+(bx+uy*hl*0.5)+' '+(by-ux*hl*0.5)+' Z',fill:col}));}
function txt(svg,x,y,s,att){svg.appendChild(el('text',Object.assign({x,y,'font-size':'15','font-weight':'700',fill:css('--ink'),'text-anchor':'middle'},att||{}),s));}
function mmss(s){s=Math.round(s);const m=Math.floor(s/60),r=s%60;return m+' dk '+(r<10?'0':'')+r+' s';}
const YON=['doğu','kuzeydoğu','kuzey','kuzeybatı','batı','güneybatı','güney','güneydoğu'];
function yonAd(a){let k=Math.round(a/(Math.PI/4));k=((k%8)+8)%8;return YON[k];}

/* --- Cetvel üzerinde yürüyüş --- */
const RFR=[[4,14],[4,16,10],[12,18,2,8]];
let RF={r:1,dir:1,run:false,raf:0,last:0,p:1,prev:null,msg:''};
function rfLen(r){let L=0;for(let i=0;i<r.length-1;i++)L+=Math.abs(r[i+1]-r[i]);return L;}
function rfAt(r,d){for(let i=0;i<r.length-1;i++){const s=Math.abs(r[i+1]-r[i]);if(d<=s+1e-9)return r[i]+Math.sign(r[i+1]-r[i])*Math.max(0,d);d-=s;}return r[r.length-1];}
function rfStop(){RF.run=false;cancelAnimationFrame(RF.raf);$('#rfGo').textContent='▶ Yürüt';}
function rfDraw(){const route=RFR[RF.r],R=+$('#rfR').value,s=RF.dir,p=RF.run?RF.p:+$('#rfP').value/100,L=rfLen(route),d=p*L,cx=rfAt(route,d);
  $('#rfRo').value=R;$('#rfPo').value=Math.round(p*100);$('#rfDir').textContent='+ yön: '+(s>0?'sağ':'sol')+' (değiştir)';
  $$('[data-rfr]').forEach(b=>b.style.fontWeight=(+b.dataset.rfr===RF.r)?'700':'400');
  const K=w=>s*(w-R),X=w=>40+w*32;
  const svg=$('#rfSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper'),sk=css('--sky');
  if(s>0){arrow(svg,590,22,680,22,ink,2.5);txt(svg,582,27,'+ yön',{'text-anchor':'end'});}else{arrow(svg,130,22,40,22,ink,2.5);txt(svg,138,27,'+ yön',{'text-anchor':'start'});}
  let rem=d;for(let i=0;i<route.length-1;i++){const a=route[i],b=route[i+1],seg=Math.abs(b-a);if(rem<=1e-9)break;const e=a+Math.sign(b-a)*Math.min(rem,seg),y=60+i*26;arrow(svg,X(a),y,X(e),y,nv,4);
    if(Math.abs(e-a)>=2)txt(svg,(X(a)+X(e))/2,y-7,(i+1)+'. bölüm',{'font-size':'13',fill:i2});rem-=seg;}
  svg.appendChild(el('rect',{x:24,y:150,width:672,height:30,rx:4,fill:sk,stroke:ink,'stroke-width':1.2}));
  for(let w=0;w<=20;w++){svg.appendChild(el('line',{x1:X(w),y1:150,x2:X(w),y2:w%2?162:170,stroke:ink,'stroke-width':1.3}));if(w%2===0)txt(svg,X(w),200,fmtN(K(w)),{'font-size':'15',fill:w===R?bad:ink});}
  if(R%2)txt(svg,X(R),200,'0',{'font-size':'15',fill:bad});
  svg.appendChild(el('line',{x1:X(R),y1:142,x2:X(R),y2:186,stroke:bad,'stroke-width':3}));svg.appendChild(el('polygon',{points:(X(R)-8)+',224 '+(X(R)+8)+',224 '+X(R)+',210',fill:bad}));
  txt(svg,Math.min(Math.max(X(R),90),630),242,'referans noktası (x = 0)',{'font-size':'14',fill:bad});txt(svg,24,222,'konum (m)',{'font-size':'13',fill:i2,'text-anchor':'start','font-weight':'400'});
  svg.appendChild(el('circle',{cx:X(route[0]),cy:136,r:8,fill:pp,stroke:ink,'stroke-width':2}));svg.appendChild(el('circle',{cx:X(cx),cy:136,r:10,fill:ok}));
  const xi=K(route[0]),x=K(cx),dx=x-xi;
  if(Math.abs(cx-route[0])>1e-9){arrow(svg,X(route[0]),268,X(cx),268,gd,4,'7 4');txt(svg,(X(route[0])+X(cx))/2,260,'Δx = '+sgnN(dx)+' m',{'font-size':'15',fill:gd});}
  else txt(svg,X(cx),268,'Δx = 0',{'font-size':'15',fill:gd});
  let msg='';const P=RF.prev;
  if(P&&P.r===RF.r&&Math.abs(P.p-p)<1e-9&&(P.R!==R||P.s!==s)){
    if(P.s!==s)msg='+ yönü ters çevirdin: konumların ve Δx\'in işareti değişti ('+sgnN(P.dx)+' m → '+sgnN(dx)+' m); Δx\'in büyüklüğü ve alınan yol aynı kaldı.';
    else msg='Referans noktasını kaydırdın: ilk konum '+sgnN(P.xi)+' m → '+sgnN(xi)+' m, şimdiki konum '+sgnN(P.x)+' m → '+sgnN(x)+' m oldu; ama Δx = '+sgnN(dx)+' m ve alınan yol = '+fmtN(d)+' m değişmedi.';}
  else if(P&&P.r===RF.r&&Math.abs(P.p-p)<1e-9&&P.R===R&&P.s===s)msg=RF.msg;
  RF.msg=msg;RF.prev={R,s,xi,x,dx,p,r:RF.r};
  let h='İlk konum x<sub>ilk</sub> = <b>'+sgnN(xi)+' m</b> · şimdiki konum x = <b>'+sgnN(x)+' m</b><br>Yer değiştirme Δx = x − x<sub>ilk</sub> = <b>'+sgnN(dx)+' m</b> · alınan yol = <b>'+fmtN(d)+' m</b>'+(p>=1-1e-9?' (rota bitti)':'')+'<br><span style="font-size:15px">';
  h+=Math.abs(Math.abs(dx)-d)<1e-9?'Cisim şimdiye kadar yön değiştirmedi: alınan yol = |Δx|.':'Cisim yön değiştirdi: alınan yol ('+fmtN(d)+' m) &gt; |Δx| ('+fmtN(Math.abs(dx))+' m).';
  if(msg)h+='<br><b>'+msg+'</b>';
  $('#rfOut').innerHTML=h+'</span>';}
function rfLoop(ts){if(!RF.run)return;const dt=Math.min(0.05,Math.max(0,(ts-RF.last)/1000));RF.last=ts;RF.p=Math.min(1,RF.p+dt/4);$('#rfP').value=Math.round(RF.p*100);rfDraw();if(RF.p>=1){rfStop();rfDraw();return;}RF.raf=requestAnimationFrame(rfLoop);}
$('#rfGo').onclick=()=>{if(RF.run){rfStop();return;}if(!motionOn()){$('#rfP').value=100;rfDraw();return;}RF.p=+$('#rfP').value>=100?0:+$('#rfP').value/100;RF.run=true;$('#rfGo').textContent='⏸ Durdur';RF.last=performance.now();RF.raf=requestAnimationFrame(rfLoop);};
$('#rfR').addEventListener('input',rfDraw);$('#rfP').addEventListener('input',()=>{rfStop();rfDraw();});
$('#rfDir').onclick=()=>{RF.dir*=-1;rfDraw();};
$$('[data-rfr]').forEach(b=>b.onclick=()=>{rfStop();RF.r=+b.dataset.rfr;$('#rfP').value=100;rfDraw();});

/* --- Gösterge ve pusula --- */
const GPA=Math.PI*120/2,GPC=2*Math.PI*150;
const GPL=[380,220+GPA+180,GPC,380];
let GP={r:1,run:false,raf:0,last:0,u:0.3};
function gpF(u){if(u<0.25)return u;if(u<0.42){const t=u-0.25;return 0.25+t-t*t/0.34;}if(u<0.58)return 0.335;if(u<0.75){const t=u-0.58;return 0.335+t*t/0.34;}return 0.42+u-0.75;}
function gpSp(u){if(u<0.25)return 1;if(u<0.42)return 1-(u-0.25)/0.17;if(u<0.58)return 0;if(u<0.75)return (u-0.58)/0.17;return 1;}
function gpAt(r,u){u=Math.max(0,Math.min(1,u));
  if(r===0)return {x:40+380*u,y:200,a:0,f:1,ph:'s'};
  if(r===3){const sd=380*gpF(u)/0.67,f=gpSp(u);return {x:40+sd,y:200,a:0,f,ph:u<0.25?'s':u<0.42?'y':u<0.58?'d':u<0.75?'h':'s'};}
  if(r===1){const sd=u*GPL[1];if(sd<=220)return {x:40+sd,y:340,a:0,f:1,ph:'s'};if(sd<=220+GPA){const th=-Math.PI/2+(sd-220)/120;return {x:260+120*Math.cos(th),y:220-120*Math.sin(th),a:th+Math.PI/2,f:1,ph:'v'};}return {x:380,y:220-(sd-220-GPA),a:Math.PI/2,f:1,ph:'s'};}
  const th=-Math.PI/2+2*Math.PI*u;return {x:230+150*Math.cos(th),y:200-150*Math.sin(th),a:th+Math.PI/2,f:1,ph:'v'};}
function gpStop(){GP.run=false;cancelAnimationFrame(GP.raf);$('#gpGo').textContent='▶ Sür';}
function gpDraw(){const V=+$('#gpV').value,u=GP.run?GP.u:+$('#gpT').value/100,cmp=$('#gpC').checked,r=GP.r;$('#gpVo').value=V;$('#gpTo').value=Math.round(u*100);
  $$('[data-gpr]').forEach(b=>b.style.fontWeight=(+b.dataset.gpr===r)?'700':'400');
  const svg=$('#gpSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper'),sk=css('--sky');
  svg.appendChild(el('rect',{x:6,y:6,width:448,height:388,rx:8,fill:pp,stroke:ln}));txt(svg,20,28,'harita (yukarısı kuzey)',{'font-size':'13',fill:i2,'text-anchor':'start','font-weight':'400'});
  const pts=[];for(let k=0;k<=120;k++){const q=gpAt(r,k/120);pts.push(q.x.toFixed(1)+','+q.y.toFixed(1));}
  svg.appendChild(el('polyline',{points:pts.join(' '),fill:'none',stroke:ln,'stroke-width':26,'stroke-linejoin':'round','stroke-linecap':'round'}));
  if(r===3){const sx=40+380*0.335/0.67;svg.appendChild(el('line',{x1:sx+8,y1:184,x2:sx+8,y2:216,stroke:bad,'stroke-width':4}));svg.appendChild(el('circle',{cx:sx+8,cy:166,r:8,fill:u>0.42&&u<0.58?bad:ok}));txt(svg,sx+8,240,'kavşak',{'font-size':'13',fill:i2});}
  const c=gpAt(r,u),spd=V*c.f,deg=-c.a*180/Math.PI;
  const car=el('g',{transform:'rotate('+deg.toFixed(1)+' '+c.x.toFixed(1)+' '+c.y.toFixed(1)+')'});car.appendChild(el('rect',{x:c.x-16,y:c.y-9,width:32,height:18,rx:5,fill:i2}));car.appendChild(el('rect',{x:c.x+4,y:c.y-7,width:8,height:14,rx:2,fill:pp}));svg.appendChild(car);
  if(cmp){const L=18+spd*0.9;if(u>=0.06){const b=gpAt(r,u-0.06),Lb=18+V*b.f*0.9;if(V*b.f>0.5)arrow(svg,c.x,c.y,c.x+Lb*Math.cos(b.a),c.y-Lb*Math.sin(b.a),i2,2.5,'5 4');}
    if(spd>0.5)arrow(svg,c.x,c.y,c.x+L*Math.cos(c.a),c.y-L*Math.sin(c.a),nv,4);}
  const dx0=590,dy0=130,R0=88;svg.appendChild(el('circle',{cx:dx0,cy:dy0,r:R0,fill:pp,stroke:ink,'stroke-width':2}));
  for(let k=0;k<=120;k+=20){const an=(210-k*2)*Math.PI/180;svg.appendChild(el('line',{x1:dx0+(R0-4)*Math.cos(an),y1:dy0-(R0-4)*Math.sin(an),x2:dx0+(R0-14)*Math.cos(an),y2:dy0-(R0-14)*Math.sin(an),stroke:ink,'stroke-width':2}));txt(svg,dx0+(R0-28)*Math.cos(an),dy0-(R0-28)*Math.sin(an)+5,String(k),{'font-size':'13','font-weight':'400'});}
  const na=(210-Math.min(120,spd)*2)*Math.PI/180;svg.appendChild(el('line',{x1:dx0,y1:dy0,x2:dx0+(R0-18)*Math.cos(na),y2:dy0-(R0-18)*Math.sin(na),stroke:bad,'stroke-width':4,'stroke-linecap':'round'}));svg.appendChild(el('circle',{cx:dx0,cy:dy0,r:6,fill:ink}));
  txt(svg,dx0,dy0+42,fmtN(spd,0)+' km/sa',{'font-size':'18'});txt(svg,dx0,24,'Gösterge (sürat)',{'font-size':'14',fill:i2});
  const cx0=590,cy0=315,Rc=56;svg.appendChild(el('circle',{cx:cx0,cy:cy0,r:Rc,fill:cmp?pp:ln,stroke:ink,'stroke-width':2}));
  [['K',0,-1],['D',1,0],['G',0,1],['B',-1,0]].forEach(([s,a,b])=>txt(svg,cx0+a*(Rc-13),cy0+b*(Rc-13)+5,s,{'font-size':'13',fill:i2}));
  txt(svg,cx0,252,'Pusula (yön)',{'font-size':'14',fill:i2});
  if(cmp&&spd>0.5)arrow(svg,cx0,cy0,cx0+(Rc-20)*Math.cos(c.a),cy0-(Rc-20)*Math.sin(c.a),nv,4);else if(cmp)svg.appendChild(el('circle',{cx:cx0,cy:cy0,r:5,fill:nv}));else txt(svg,cx0,cy0+5,'yön yok',{'font-size':'13',fill:i2});
  let why,acc;
  if(c.ph==='v'){acc=true;why='sürat sabit ama gidiş yönü değişiyor';}
  else if(c.ph==='y'){acc=true;why='yön aynı ama sürat azalıyor (yavaşlama)';}
  else if(c.ph==='h'){acc=true;why='yön aynı ama sürat artıyor (hızlanma)';}
  else if(c.ph==='d'){acc=false;why='araç kavşakta duruyor; hızı sıfır ve şu an değişmiyor';}
  else {acc=false;why='sürat de yön de değişmiyor';}
  let h='Gösterge: anlık sürat = <b>'+fmtN(spd,0)+' km/sa</b><br>Anlık hız: '+(cmp?(spd>0.5?'<b>'+fmtN(spd,0)+' km/sa, '+yonAd(c.a)+' yönünde</b>':'<b>sıfır</b>'):'<b>göstergeden bilinemez</b>: yön bilgisi yok (pusulayı ekle)')+'<br><span style="font-size:15px">Hız şu an değişiyor mu? '+(acc?'<b>Evet</b>: '+why+' → araç <b>ivmeli</b>.':'<b>Hayır</b>: '+why+' → şu an ivme yok.');
  if(r===2||r===1)h+=' Göstergeye bakan biri bu rotada '+(r===2?'hiçbir değişiklik':'virajda bir değişiklik')+' görmez; hızın değiştiğini ancak yön bilgisi gösterir.';
  $('#gpOut').innerHTML=h+'</span>';}
function gpLoop(ts){if(!GP.run)return;const dt=Math.min(0.05,Math.max(0,(ts-GP.last)/1000));GP.last=ts;GP.u=Math.min(1,GP.u+dt/7);$('#gpT').value=Math.round(GP.u*100);gpDraw();if(GP.u>=1){gpStop();gpDraw();return;}GP.raf=requestAnimationFrame(gpLoop);}
$('#gpGo').onclick=()=>{if(GP.run){gpStop();return;}if(!motionOn()){gpDraw();return;}GP.u=+$('#gpT').value>=100?0:+$('#gpT').value/100;GP.run=true;$('#gpGo').textContent='⏸ Durdur';GP.last=performance.now();GP.raf=requestAnimationFrame(gpLoop);};
['#gpV','#gpC'].forEach(s=>$(s).addEventListener(s==='#gpC'?'change':'input',gpDraw));$('#gpT').addEventListener('input',()=>{gpStop();gpDraw();});
$$('[data-gpr]').forEach(b=>b.onclick=()=>{gpStop();GP.r=+b.dataset.gpr;$('#gpT').value=GP.r===3?35:30;gpDraw();});

/* --- Koşu pisti --- */
let PK={run:false,raf:0,last:0,n:0.5};
function pkStop(){PK.run=false;cancelAnimationFrame(PK.raf);$('#pkGo').textContent='▶ Koş';}
function pkDraw(){const n=PK.run?PK.n:+$('#pkN').value,v=+$('#pkV').value;$('#pkNo').value=fmtN(n);$('#pkVo').value=fmtN(v,1);
  const R=50,yol=2*Math.PI*R*n,th=-Math.PI/2+2*Math.PI*n,dmx=R*Math.cos(th),dmy=R*Math.sin(th)+R,dm=Math.hypot(dmx,dmy),t=yol/v;
  const svg=$('#pkSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper'),sk=css('--sky');
  const cx=230,cy=190,r=150,P=(a,rr)=>[cx+rr*Math.cos(a),cy-rr*Math.sin(a)];
  svg.appendChild(el('circle',{cx,cy,r,fill:'none',stroke:ln,'stroke-width':30}));svg.appendChild(el('circle',{cx,cy,r:r-15,fill:'none',stroke:pp,'stroke-width':1.5,'stroke-dasharray':'6 6'}));
  txt(svg,cx,cy-r-24,'K',{'font-size':'13',fill:i2});txt(svg,cx+r+26,cy+5,'D',{'font-size':'13',fill:i2});
  const S=P(-Math.PI/2,r);svg.appendChild(el('line',{x1:S[0],y1:S[1]-17,x2:S[0],y2:S[1]+17,stroke:bad,'stroke-width':4}));txt(svg,S[0]-14,S[1]+36,'S (başlangıç)',{'font-size':'13',fill:bad,'text-anchor':'end'});
  for(let lap=0;lap<2;lap++){const a0=lap,a1=Math.min(n,lap+1);if(a1<=a0)break;const rr=r-lap*9,pts=[];const N=Math.max(2,Math.round((a1-a0)*120));for(let k=0;k<=N;k++){const q=P(-Math.PI/2+2*Math.PI*(a0+(a1-a0)*k/N),rr);pts.push(q[0].toFixed(1)+','+q[1].toFixed(1));}svg.appendChild(el('polyline',{points:pts.join(' '),fill:'none',stroke:nv,'stroke-width':5,'stroke-linecap':'round',opacity:lap?0.6:1}));}
  const Q=P(th,r);
  if(dm>0.5)arrow(svg,S[0],S[1],Q[0],Q[1],gd,4,'8 5');
  if(n>0)arrow(svg,Q[0],Q[1],Q[0]+48*Math.cos(th+Math.PI/2),Q[1]-48*Math.sin(th+Math.PI/2),nv,4);
  svg.appendChild(el('circle',{cx:Q[0],cy:Q[1],r:10,fill:ok,stroke:pp,'stroke-width':2}));
  svg.appendChild(el('line',{x1:cx-r,y1:cy,x2:cx+r,y2:cy,stroke:i2,'stroke-width':1,'stroke-dasharray':'3 4'}));txt(svg,cx-r/2,cy-6,'çap 100 m',{'font-size':'12',fill:i2,'font-weight':'400'});
  const bx=440;[['Yol sayacı',fmtN(yol,1)+' m',nv],['Yer değiştirme',fmtN(dm,1)+' m',gd],['Süre',fmtN(t,1)+' s',ink]].forEach(([a,b,col],i)=>{svg.appendChild(el('rect',{x:bx,y:40+i*95,width:262,height:78,rx:8,fill:sk}));txt(svg,bx+14,66+i*95,a,{'font-size':'15',fill:i2,'text-anchor':'start'});txt(svg,bx+14,102+i*95,b,{'font-size':'26',fill:col,'text-anchor':'start'});});
  const frac=n-Math.floor(n);let note;
  if(n<1e-9)note='Koşucu henüz başlamadı.';
  else if(frac<1e-9)note='Tam tur: koşucu başladığı yere döndü. Yer değiştirme ve ortalama hız <b>sıfır</b>; alınan yol ve ortalama sürat sıfır değil.';
  else if(Math.abs(frac-0.5)<1e-9)note='Koşucu pistin tam karşısında: yer değiştirme <b>en büyük</b> değerinde, çap kadar (100 m).';
  else note='Mavi ok yalnız S ile şimdiki konumu birleştiriyor; koşulan tam turları "hatırlamıyor".';
  let h='Koşulan: <b>'+fmtN(n)+' tur</b> · alınan yol = 2 · π · r · tur ≈ <b>'+fmtN(yol,1)+' m</b> (π ≈ 3,14)<br>Yer değiştirme: <b>'+fmtN(dm,1)+' m</b>'+(dm>0.5?' (S\'ye göre '+yonAd(Math.atan2(dmy,dmx))+' yönünde)':'')+' · süre = yol / sürat = '+fmtN(t,1)+' s<br>';
  h+='Ortalama sürat = <b>'+fmtN(n>0?v:0,1)+' m/s</b> · ortalama hızın büyüklüğü = |Δx| / süre = <b>'+fmtN(t>0?dm/t:0,2)+' m/s</b><br><span style="font-size:15px">'+note+(n>0?' Sürat sabit, ama turuncu hız oku koşucuyla birlikte dönüyor: hız değişiyor, hareket <b>ivmeli</b>.':'')+'</span>';
  $('#pkOut').innerHTML=h;}
function pkLoop(ts){if(!PK.run)return;const dt=Math.min(0.05,Math.max(0,(ts-PK.last)/1000));PK.last=ts;PK.n=Math.min(2,PK.n+dt/4);$('#pkN').value=PK.n;pkDraw();if(PK.n>=2){pkStop();$('#pkN').value=2;pkDraw();return;}PK.raf=requestAnimationFrame(pkLoop);}
$('#pkGo').onclick=()=>{if(PK.run){pkStop();return;}if(!motionOn()){$('#pkN').value=2;pkDraw();return;}PK.n=+$('#pkN').value>=2?0:+$('#pkN').value;PK.run=true;$('#pkGo').textContent='⏸ Durdur';PK.last=performance.now();PK.raf=requestAnimationFrame(pkLoop);};
$('#pkN').addEventListener('input',()=>{pkStop();pkDraw();});$('#pkV').addEventListener('input',pkDraw);
$$('[data-pkn]').forEach(b=>b.onclick=()=>{pkStop();$('#pkN').value=b.dataset.pkn;pkDraw();});

/* --- Ortalama hız koridoru --- */
const KRP=[[110,110],[90,150],[120,120]];
let KR={run:false,raf:0,last:0,tau:-1};
function krC(){const D=+$('#krD').value,L=+$('#krL').value,vk=+$('#krK').value,vm=+$('#krM').value,t1=1/vk,t2=(D-2)/vm,T=2*t1+t2;return {D,L,vk,vm,t1,t2,T,vo:D/T};}
function krAt(c,tau){if(tau<=c.t1)return {x:c.vk*tau,v:c.vk};if(tau<=c.t1+c.t2)return {x:1+c.vm*(tau-c.t1),v:c.vm};return {x:Math.min(c.D,c.D-1+c.vk*(tau-c.t1-c.t2)),v:c.vk};}
function krStop(){KR.run=false;cancelAnimationFrame(KR.raf);$('#krGo').textContent='▶ Geçir';}
function krDraw(){const c=krC();$('#krDo').value=c.D;$('#krLo').value=c.L;$('#krKo').value=c.vk;$('#krMo').value=c.vm;
  const tau=KR.tau<0?c.T:Math.min(KR.tau,c.T),st=krAt(c,tau);
  const svg=$('#krSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper'),sk=css('--sky');
  const X=k=>60+k/c.D*600;
  svg.appendChild(el('rect',{x:30,y:150,width:660,height:56,rx:4,fill:ln}));for(let x=40;x<690;x+=44)svg.appendChild(el('rect',{x,y:176,width:24,height:4,fill:pp}));
  [[0,1],[c.D-1,c.D]].forEach(([a,b])=>svg.appendChild(el('rect',{x:X(a),y:150,width:X(b)-X(a),height:56,fill:gd,opacity:.22})));
  [[0,'A kamerası'],[c.D,'B kamerası']].forEach(([k,s])=>{svg.appendChild(el('line',{x1:X(k),y1:98,x2:X(k),y2:150,stroke:ink,'stroke-width':3}));svg.appendChild(el('rect',{x:X(k)-14,y:86,width:28,height:16,rx:3,fill:ink}));svg.appendChild(el('circle',{cx:X(k)+(k?-14:14),cy:94,r:5,fill:gd}));txt(svg,X(k),78,s,{'font-size':'14'});});
  txt(svg,(X(0)+X(1))/2,226,'1 km',{'font-size':'12',fill:i2,'font-weight':'400'});txt(svg,(X(c.D-1)+X(c.D))/2,226,'1 km',{'font-size':'12',fill:i2,'font-weight':'400'});
  txt(svg,(X(1)+X(c.D-1))/2,226,fmtN(c.D-2)+' km',{'font-size':'12',fill:i2,'font-weight':'400'});
  const px=X(st.x);svg.appendChild(el('rect',{x:px-18,y:158,width:36,height:18,rx:5,fill:nv}));
  svg.appendChild(el('rect',{x:30,y:14,width:250,height:46,rx:8,fill:sk}));txt(svg,44,44,'Gösterge: '+fmtN(st.v,0)+' km/sa',{'font-size':'20','text-anchor':'start',fill:st.v>c.L?bad:ink});
  svg.appendChild(el('rect',{x:440,y:14,width:250,height:46,rx:8,fill:sk}));txt(svg,454,44,'Süre: '+mmss(tau*3600),{'font-size':'20','text-anchor':'start'});
  const pt=c.vk>c.L,kr=c.vo>c.L+1e-9;
  let h='Kamera önünde ölçülen anlık sürat: A\'da <b>'+c.vk+' km/sa</b>, B\'de <b>'+c.vk+' km/sa</b> → noktasal ölçüm: '+(pt?'<b style="color:var(--bad)">sınır aşılmış</b>':'sınır aşılmamış')+'<br>';
  h+='A–B arası süre: <b>'+mmss(c.T*3600)+'</b> → ortalama sürat = '+fmtN(c.D)+' km / '+mmss(c.T*3600)+' = <b>'+fmtN(c.vo,1)+' km/sa</b> → koridor ölçümü: '+(kr?'<b style="color:var(--bad)">sınır aşılmış</b>':'<b style="color:var(--ok)">sınır aşılmamış</b>')+'<br>';
  h+='<span style="font-size:15px">Sınıra uyarak en kısa geçiş süresi = '+fmtN(c.D)+' km / '+c.L+' km/sa = '+mmss(c.D/c.L*3600)+'.';
  if(c.vk!==c.vm)h+=' Aradaki '+fmtN(c.D-2)+' km\'de gösterge '+c.vm+' km/sa gösterdi ve zamanın çoğu ('+mmss(c.t2*3600)+') orada geçti: ortalama sürat bu değere daha yakın.';
  if(kr&&!pt)h+=' <b>Kamerada yavaşlamak cezayı önlemedi.</b>';
  $('#krOut').innerHTML=h+'</span>';}
function krLoop(ts){if(!KR.run)return;const c=krC(),dt=Math.min(0.05,Math.max(0,(ts-KR.last)/1000));KR.last=ts;KR.tau=Math.min(c.T,KR.tau+dt*c.T/6);krDraw();if(KR.tau>=c.T){krStop();KR.tau=-1;krDraw();return;}KR.raf=requestAnimationFrame(krLoop);}
$('#krGo').onclick=()=>{if(KR.run){krStop();KR.tau=-1;krDraw();return;}if(!motionOn()){KR.tau=-1;krDraw();return;}KR.tau=0;KR.run=true;$('#krGo').textContent='⏸ Durdur';KR.last=performance.now();KR.raf=requestAnimationFrame(krLoop);};
['#krD','#krL','#krK','#krM'].forEach(s=>$(s).addEventListener('input',()=>{krStop();KR.tau=-1;krDraw();}));
$$('[data-krp]').forEach(b=>b.onclick=()=>{krStop();KR.tau=-1;const p=KRP[+b.dataset.krp];$('#krK').value=p[0];$('#krM').value=p[1];krDraw();});

/* --- Yeşil dalga --- */
let YD={v:50,t:0,run:false,raf:0,last:0};
function ydGreen(i,t,sync){const o=sync?36*i:0;return ((((t-o+15)%60)+60)%60)<30;}
function ydTrip(v,sync){const m=v/3.6,seg=[];let t=0,stops=0,wait=0;
  for(let i=1;i<=4;i++){const ta=t+500/m;seg.push({t0:t,t1:ta,x0:500*(i-1),x1:500*i});t=ta;const o=sync?36*i:0,ph=((((t-o+15)%60)+60)%60);
    if(ph>=30-1e-9){const w=60-ph;seg.push({t0:t,t1:t+w,x0:500*i,x1:500*i});t+=w;stops++;wait+=w;}}
  return {seg,T:t,stops,wait};}
function ydPos(tr,t){for(const s of tr.seg){if(t<=s.t1)return {x:s.x0+(s.x1-s.x0)*(s.t1>s.t0?(t-s.t0)/(s.t1-s.t0):1),w:s.x1===s.x0};}return {x:2000,w:false};}
function ydStop(){YD.run=false;cancelAnimationFrame(YD.raf);$('#ydGo').textContent='▶ Sür';}
function ydDraw(){const sync=$('#ydS').checked,tr=ydTrip(YD.v,sync),t=Math.min(YD.t,Math.max(tr.T,0)),pos=ydPos(tr,t);$('#ydVo').value=fmtN(YD.v);$('#ydTo').value=Math.round(YD.t);
  const svg=$('#ydSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper'),sk=css('--sky');
  const X=m=>40+m*0.32;
  svg.appendChild(el('rect',{x:20,y:150,width:680,height:44,rx:4,fill:ln}));for(let x=30;x<700;x+=40)svg.appendChild(el('rect',{x,y:170,width:20,height:4,fill:pp}));
  for(let i=1;i<=4;i++){const g=ydGreen(i,YD.t,sync),x=X(500*i);svg.appendChild(el('line',{x1:x,y1:72,x2:x,y2:150,stroke:ink,'stroke-width':3}));svg.appendChild(el('rect',{x:x-14,y:52,width:28,height:46,rx:6,fill:ink}));
    svg.appendChild(el('circle',{cx:x,cy:65,r:8,fill:g?'#3a3a3a':'#e03131'}));svg.appendChild(el('circle',{cx:x,cy:86,r:8,fill:g?'#2fb344':'#3a3a3a'}));txt(svg,x,220,(500*i)+' m',{'font-size':'13',fill:i2,'font-weight':'400'});txt(svg,x,40,i+'. ışık',{'font-size':'13',fill:i2});}
  txt(svg,X(0),220,'0',{'font-size':'13',fill:i2,'font-weight':'400'});
  const px=X(pos.x);svg.appendChild(el('rect',{x:px-22,y:157,width:30,height:16,rx:5,fill:nv}));
  txt(svg,30,26,'t = '+fmtN(YD.t,0)+' s',{'font-size':'17','text-anchor':'start'});txt(svg,700,248,sync?'senkron: yeşil dalga':'senkron kapalı',{'font-size':'13',fill:i2,'text-anchor':'end','font-weight':'400'});
  const ref=ydTrip(50,true),m=YD.v/3.6;
  let h='Sürat <b>'+fmtN(YD.v)+' km/sa</b> ('+fmtN(m,1)+' m/s): iki ışık arası 500 m → <b>'+fmtN(500/m,1)+' s</b><br>';
  h+='Durma sayısı: <b>'+tr.stops+'</b> · toplam bekleme: <b>'+fmtN(tr.wait,0)+' s</b> · 4. ışıktan geçiş: <b>'+fmtN(tr.T,0)+' s</b> ('+mmss(tr.T)+')<br>';
  h+='Bekleme dahil ortalama sürat = 2000 m / '+fmtN(tr.T,0)+' s = <b>'+fmtN(2000/tr.T*3.6,1)+' km/sa</b><br><span style="font-size:15px">';
  h+=YD.t>=tr.T?'Araç 4. ışıktan geçti. ':YD.t<1e-9?'Araç başlangıçta (0 m); "▶ Sür" ile başlat. ':(pos.w?'Araç şu an kırmızı ışıkta bekliyor. ':'Araç şu an '+fmtN(pos.x,0)+' m\'de ilerliyor. ');
  if(sync)h+=tr.stops===0?'Hiç durmadan geçti: yeşil dalgayı yakaladı.':'Karşılaştır: 50 km/sa ile durmadan '+fmtN(ref.T,0)+' s. ';
  else h+='Işıklar senkron değil: aynı süratle bile durup kalkmak gerekiyor.';
  if(tr.stops>0)h+=' Her duruşta yeniden hızlanmak ek yakıt ister; beklerken motor rölantide yakıt harcar.';
  $('#ydOut').innerHTML=h+'</span>';}
function ydLoop(ts){if(!YD.run)return;const dt=Math.min(0.05,Math.max(0,(ts-YD.last)/1000)),T=ydTrip(YD.v,$('#ydS').checked).T;YD.last=ts;YD.t=Math.min(T,YD.t+dt*40);$('#ydT').value=YD.t;ydDraw();if(YD.t>=T){ydStop();ydDraw();return;}YD.raf=requestAnimationFrame(ydLoop);}
$('#ydGo').onclick=()=>{if(YD.run){ydStop();return;}const T=ydTrip(YD.v,$('#ydS').checked).T;if(!motionOn()){YD.t=T;$('#ydT').value=YD.t;ydDraw();return;}if(YD.t>=T-1e-9)YD.t=0;YD.run=true;$('#ydGo').textContent='⏸ Durdur';YD.last=performance.now();YD.raf=requestAnimationFrame(ydLoop);};
$('#ydV').addEventListener('input',()=>{ydStop();YD.v=+$('#ydV').value;YD.t=0;$('#ydT').value=0;ydDraw();});
$('#ydT').addEventListener('input',()=>{ydStop();YD.t=+$('#ydT').value;ydDraw();});
$('#ydS').addEventListener('change',()=>{ydStop();YD.t=0;$('#ydT').value=0;ydDraw();});
$$('[data-ydv]').forEach(b=>b.onclick=()=>{ydStop();YD.v=+b.dataset.ydv;$('#ydV').value=Math.round(YD.v);YD.t=0;$('#ydT').value=0;ydDraw();});

function stopAll(){if(typeof RF!=='undefined'&&RF.run)rfStop();if(typeof GP!=='undefined'&&GP.run)gpStop();if(typeof PK!=='undefined'&&PK.run)pkStop();if(typeof KR!=='undefined'&&KR.run){krStop();KR.tau=-1;krDraw();}if(typeof YD!=='undefined'&&YD.run)ydStop();}
"""
# JS içindeki sabitler Python doğrulamalarıyla aynı olmalı
assert "const RFR=[[4,14],[4,16,10],[12,18,2,8]];" in SIM and 'id="rfR" min="0" max="20" step="1" value="0"' in SEC
assert "ydTrip(v,sync){const m=v/3.6" in SIM and "const o=sync?36*i:0,ph=((((t-o+15)%60)+60)%60);" in SIM and "if(ph>=30-1e-9){const w=60-ph;" in SIM and "500*i" in SIM
assert 'data-ydv="18.75"' in SEC and 'data-ydv="70"' in SEC and 'id="ydS" checked' in SEC
assert "const KRP=[[110,110],[90,150],[120,120]];" in SIM and "t1=1/vk,t2=(D-2)/vm,T=2*t1+t2" in SIM
assert 'id="krD" min="5" max="20" step="1" value="12"' in SEC and 'id="krK" min="60" max="160" step="5" value="110"' in SEC and 'id="krM" min="60" max="180" step="5" value="150"' in SEC and 'id="krL" min="80" max="140" step="10" value="120"' in SEC
assert round(12/(2/90+10/150))==135 and 12/120*60==6
assert "const R=50,yol=2*Math.PI*R*n" in SIM
assert not re.search(r'^(?:const|let|function)\s+(fmt|plain|el|css|go|tick|save|state|body|bar|h|S|KEY|TABS|grade|report|flush|shuf|makeQ|NS|MINI|QUIZ|\$|\$\$|motionOn)\b',SIM,re.M)
assert 'grafi' not in SIM.lower()

OUT='fiz-h10.html'
build({'TITLE':'Fizik 9 · Hafta 10 · Hareketin temel kavramları','CRUMB':CRUMB,'SUBTITLE':'Referans noktası, konum, yol ve yer değiştirme, sürat ve hız (ortalama, anlık), ivme kavramı: grafiksiz, tümevarımla','PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Tema 2 · Hafta 10 · FİZ.9.2.6','KEY':'ah9-fiz-h10','PACKAGE':'Fizik 9 · Tema 2 · Hafta 10 · Hareketin temel kavramları (FİZ.9.2.6)','PAKET':'fiz-h10','HAFTA':'10','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'rfDraw();gpDraw();pkDraw();krDraw();ydDraw();window.QUIZ=QUIZ;window.MINI=MINI;'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
