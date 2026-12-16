import json, math, re
from fractions import Fraction as Fr
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
close=lambda a,b,t=1e-6:abs(a-b)<t
# FİZ.9.2.4 program sınırı: trigonometrik hesaplamalardan kaçınılır; bileşenlere ayırmada dik kartezyen koordinat sistemiyle sınırlı kalınır.
# Bu pakette bütün vektörler kareli düzlemde bileşenleriyle verilir; açı, sinüs, kosinüs yok. Büyüklük yalnız Pisagor ile.
# FİZ.9.2.5 sınırı: dört temel kuvvet matematiksel model kullanmadan karşılaştırılır (bağıl şiddet yalnız sıra olarak; sayısal oran yok).
# Denge (ΣF = 0) üst sınıf: kullanılmıyor. H4/H5 ve H10'da kullanılan 3-4-5, 5-12-13, 6-8-10 (ve katları), hissedilen rüzgâr, kano-akıntı bağlamları yok.

# ---------- sayısal doğrulamalar (metindeki her sayı burada yeniden hesaplanır) ----------
add=lambda *vs:tuple(sum(c) for c in zip(*vs))
mul=lambda k,v:tuple(k*c for c in v)
n2=lambda v:sum(c*c for c in v)
nrm=lambda v:math.sqrt(n2(v))
def yon(v):  # paketteki yönelim dili (JS uyYon ile aynı)
    x,y=v
    if x==0 and y==0: return 'yok'
    if y==0: return 'tam doğu' if x>0 else 'tam batı'
    if x==0: return 'tam kuzey' if y>0 else 'tam güney'
    b=('kuzey' if y>0 else 'güney')+('doğu' if x>0 else 'batı')+' tarafı'
    if abs(x)==abs(y): return b+', tam ortada'
    return b+', '+(('doğuya' if x>0 else 'batıya') if abs(x)>abs(y) else ('kuzeye' if y>0 else 'güneye'))+' daha yakın'
YASAK={(3,4),(5,12),(6,8)}   # ve katları
def yasak(v):
    a,b=sorted(abs(c) for c in v)
    return a>0 and any(a*q==b*p for p,q in YASAK)
# Neden merak + Günlük 2: iki halat (8, 3) ve (8, −3) kN
H1,H2=(8,3),(8,-3)
assert add(H1,H2)==(16,0) and n2(H1)==73 and round(nrm(H1),1)==8.5 and round(2*nrm(H1),1)==17.1 and not yasak(H1)
# 3.1 kareli düzlem: a = (5, 2) iki yerde, b = (−2, −4)
assert (6-1,3-1)==(5,2) and (13-8,8-6)==(5,2) and (3-5,5-9)==(-2,-4)
# 3.2 simülasyon varsayılanı ve metin: a = (5, 2), b = (−2, 3)
A0,B0=(5,2),(-2,3); R0=add(A0,B0)
assert R0==(3,5) and add(B0,A0)==R0 and n2(R0)==34 and round(nrm(R0),2)==5.83 and yon(R0)=='kuzeydoğu tarafı, kuzeye daha yakın'
# 3.3 tuzak: |a| + |b| ≈ 9 ama |R| ≈ 5,83
assert round(nrm(A0),2)==5.39 and round(nrm(B0),2)==3.61 and round(nrm(A0)+nrm(B0))==9 and nrm(R0)<=nrm(A0)+nrm(B0)
# 3.3 tablo örnekleri
assert yon((4,1))=='kuzeydoğu tarafı, doğuya daha yakın' and yon((-2,5))=='kuzeybatı tarafı, kuzeye daha yakın' and yon((-3,-3))=='güneybatı tarafı, tam ortada' and yon((1,-6))=='güneydoğu tarafı, güneye daha yakın'
# 3.4 a = (2, −1): 3a, ½a, −a, 0a ; animasyon a = (1, 2), b = (−3, 1): 2a + b = (−1, 5)
assert mul(3,(2,-1))==(6,-3) and mul(Fr(1,2),(2,-1))==(1,Fr(-1,2)) and mul(-1,(2,-1))==(-2,1)
assert add(mul(2,(1,2)),(-3,1))==(-1,5) and n2((-1,5))==26
# 3.5: sayı yok (matematiksel model yok)
# Günlük 1: kurye, blok = 100 m: 5 D, 2 K, 1 B, 4 K
K1=[(5,0),(0,2),(-1,0),(0,4)]; RK=add(*K1)
assert RK==(4,6) and sum(abs(c) for v in K1 for c in v)==12 and abs(RK[0])+abs(RK[1])==10 and n2(RK)==52 and round(nrm(RK),2)==7.21 and round(nrm(mul(100,RK)),1)==721.1
# Günlük 2: 16 kN doğu; boşa giden yan bileşenler 3 + 3
assert add(H1,H2)==(16,0) and round(2*nrm(H1)-16,1)==1.1
# Çözümlü
assert add((2,5),(4,-2))==(6,3) and n2((6,3))==45 and round(nrm((6,3)),1)==6.7 and yon((6,3))=='kuzeydoğu tarafı, doğuya daha yakın'        # T1
assert n2((20,21))==841 and nrm((20,21))==29 and 20+21==41 and yon((20,21))=='kuzeydoğu tarafı, kuzeye daha yakın'                       # T2
assert add((1,4),(3,-1),(-6,-1))==(-2,2) and n2((-2,2))==8 and round(nrm((-2,2)),1)==2.8 and yon((-2,2))=='kuzeybatı tarafı, tam ortada'   # O1
assert round(nrm((1,4))+nrm((3,-1))+nrm((-6,-1)),1)==13.4 and add((3,-1),(-6,-1),(1,4))==(-2,2)
assert add(mul(2,(3,-1)),mul(3,(1,2)))==(9,4) and n2((9,4))==97 and round(nrm((9,4)),1)==9.8 and mul(Fr(-1,2),(3,-1))==(Fr(-3,2),Fr(1,2)) # O2
assert [k for k in range(-10,11) if add((1,-2),mul(k,(2,3)))==(7,7)]==[3] and not [k for k in range(-20,21) if add((1,-2),mul(Fr(k,4),(2,3)))==(7,8)]  # F1
assert sorted(x for x in range(-20,21) if n2(add((2,3),(x,-1)))==20)==[-6,2] and add((2,3),(2,-1))==(4,2) and add((2,3),(-6,-1))==(-4,2)   # F2
# Test
assert add((4,1),(-3,5))==(1,6)                                                     # Q1: başlangıç (4, 1) + (−3, 5)
assert yon((-6,2))=='kuzeybatı tarafı, batıya daha yakın'                           # Q2
assert add((4,-2),(-1,5))==(3,3) and add((4,-2),mul(-1,(-1,5)))==(5,-7)               # Q3
assert add((1,4),mul(-1,(3,-2)))==(-2,6) and add((1,4),(3,-2))==(4,2)                 # Q5
assert n2((7,24))==625 and nrm((7,24))==25 and 7+24==31 and 24-7==17 and round(math.sqrt(31),1)==5.6   # Q6
assert add(mul(3,(-1,2)),mul(2,(2,1)))==(1,8) and add((-1,2),(2,1))==(1,3) and mul(5,(1,3))==(5,15) and add(mul(3,(1,2)),mul(2,(2,1)))==(7,8)  # Q7
a10=mul(Fr(1,2),add((6,2),(2,-4))); b10=mul(Fr(1,2),add((6,2),mul(-1,(2,-4))))       # Q10
assert a10==(4,-1) and b10==(2,3) and add(a10,b10)==(6,2) and add(a10,mul(-1,b10))==(2,-4)
sol11=[(m,n) for m in range(0,10) for n in range(0,10) if add(mul(m,(3,1)),mul(n,(-1,2)))==(4,13)]   # Q11
assert sol11==[(3,5)] and add(mul(5,(3,1)),mul(3,(-1,2)))==(12,11) and add(mul(2,(3,1)),mul(6,(-1,2)))==(0,14)
F13=add((25,4),(15,5))                                                              # açık 13
assert F13==(40,9) and nrm(F13)==41 and round(nrm((25,4)),1)==25.3 and round(nrm((15,5)),1)==15.8 and round(nrm((25,4))+nrm((15,5)),1)==41.1 and add((25,4),mul(2,(15,5)))==(55,14)
# MINI
# (−4, 2) → II. bölge
# Etkileşim: vektör avı a = (2, 1), b = (−1, 2); görevler
VA,VB=(2,1),(-1,2)
GOREV=[(1,3),(5,0),(0,5),(Fr(5,2),0)]
def va_coz(t):
    return [(Fr(m,2),Fr(n,2)) for m in range(-6,7) for n in range(-6,7) if add(mul(Fr(m,2),VA),mul(Fr(n,2),VB))==tuple(Fr(c) for c in t)]
assert va_coz(GOREV[0])==[(1,1)] and va_coz(GOREV[1])==[(2,-1)] and va_coz(GOREV[2])==[(1,2)] and va_coz(GOREV[3])==[(1,Fr(-1,2))]
assert not va_coz((1,0)) and add(mul(Fr(2,5),VA),mul(Fr(-1,5),VB))==(1,0)          # (*) kutusu: (1, 0) için m = 0,4, n = −0,2
# Gözlem: a = (4, −1), b = (−1, 3) → (3, 2), √13 ≈ 3,61
assert add((4,-1),(-1,3))==(3,2) and n2((3,2))==13 and round(nrm((3,2)),2)==3.61 and yon((3,2))=='kuzeydoğu tarafı, doğuya daha yakın'
# Köprü (H12 hazırlık): 6 D, 2 K, 2 B; 30 dk
assert add((6,0),(0,2),(-2,0))==(4,2) and n2((4,2))==20 and round(nrm((4,2)),2)==4.47 and round(nrm((4,2))/0.5,1)==8.9
# Yasak üçlüler hiçbir yeni vektörde yok
for v in [H1,A0,B0,R0,(6,3),(9,4),(-2,2),(3,3),(-2,6),(1,8),(4,-1),(2,3),(40,9),(4,6),(3,2),(4,2),(1,6),(-6,2),(7,24),(20,21),(-1,5),(5,2),(-2,-4)]:
    assert not yasak(v), v

# ---------- statik görsel: 3.1 kareli düzlem ----------
def T(x,y,s,c='f-ink',a='middle',fs=14,fw=700):
    return '<text x="%s" y="%s" text-anchor="%s" class="%s" font-size="%s" font-weight="%s">%s</text>'%(x,y,a,c,fs,fw,s)
def ARW(x1,y1,x2,y2,c,w=3.5,dash=''):
    L=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L,(y2-y1)/L; hl=min(11,L*0.45); bx,by=x2-ux*hl,y2-uy*hl
    d=' stroke-dasharray="%s"'%dash if dash else ''
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" class="s-%s" stroke-width="%s"%s/>'%(x1,y1,bx,by,c,w,d)+
            '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" class="f-%s"/>'%(x2,y2,bx-uy*hl*0.5,by+ux*hl*0.5,bx+uy*hl*0.5,by-ux*hl*0.5,c))
def grid31():
    C=25; X=lambda g:12+g*C; Y=lambda g:262-g*C
    o=[]
    for g in range(0,16): o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="s-ln" stroke-width="1"/>'%(X(g),Y(0),X(g),Y(10)))
    for g in range(0,11): o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" class="s-ln" stroke-width="1"/>'%(X(0),Y(g),X(15),Y(g)))
    o.append(ARW(X(1),Y(1),X(6),Y(1),'i2',2.5,'5 4')+ARW(X(6),Y(1),X(6),Y(3),'i2',2.5,'5 4')+ARW(X(1),Y(1),X(6),Y(3),'nv',4))
    o.append(T(X(3.5),Y(1)+20,'x: +5','f-i2',fs=14)+T(X(6)+8,Y(2)+5,'y: +2','f-i2','start',14)+T(X(3.2),Y(2.4),'a','f-nv',fs=16))
    o.append(ARW(X(8),Y(6),X(13),Y(8),'nv',4)+T(X(10.6),Y(8)-6,'a (kaydırıldı)','f-nv',fs=14)+T(X(10.5),Y(6)+20,'yine (5, 2)','f-i2',fs=14))
    o.append(ARW(X(5),Y(9),X(3),Y(9),'i2',2.5,'5 4')+ARW(X(3),Y(9),X(3),Y(5),'i2',2.5,'5 4')+ARW(X(5),Y(9),X(3),Y(5),'gd',4))
    o.append(T(X(4),Y(9)-8,'x: −2','f-i2',fs=14)+T(X(3)-8,Y(7)+5,'y: −4','f-i2','end',14)+T(X(4.5),Y(6.6),'b','f-gd',fs=16))
    o.append('<circle cx="%d" cy="%d" r="4" class="f-ink"/><circle cx="%d" cy="%d" r="4" class="f-ink"/><circle cx="%d" cy="%d" r="4" class="f-ink"/>'%(X(1),Y(1),X(8),Y(6),X(5),Y(9)))
    return '<svg viewBox="0 0 400 274" role="img" aria-label="Kareli düzlemde a = (5, 2) iki farklı yerde ve b = (−2, −4); kesikli oklar bileşenler">'+''.join(o)+'</svg>'
FIG31=grid31()

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>İki halat çekiyor: kuvvetleri toplanıyor mu?</h1>
  <p class="lead">Deprem tatbikatında iki iş makinesi bir beton bloğunu iki halatla çekiyor. Kareli bir planda birinci halatın kuvveti 8 kN doğuya ve 3 kN kuzeye, ikincisininki 8 kN doğuya ve 3 kN güneye uzanıyor. Her halat yaklaşık 8,5 kN ile çekiyor. Blok 17 kN'luk bir kuvvetle mi çekilir? Hangi yöne gider? Bu hafta kuvvetleri kareli düzlemde <b>dik bileşenleriyle</b> toplayıp bu soruyu trigonometri kullanmadan cevaplayacağız; sonra doğadaki <b>dört temel kuvveti</b> karşılaştıracağız.</p>
  <div class="card"><b>Program çıktıları</b>
    <p><b>FİZ.9.2.4</b> Vektörlerin toplanmasında kullanılan uç uca ekleme ve paralelkenar yöntemi ile bileşenlerine ayırma işlemine ilişkin tümevarımsal akıl yürütebilme: a) yöntemleri inceleyerek örüntüleri bulur; b) genelleme yapar.</p>
    <p><b>FİZ.9.2.5</b> Doğadaki temel kuvvetleri karşılaştırabilme: a) özelliklerini belirler; b) benzerlikleri listeler; c) farklılıkları listeler.</p>
    <p class="sm">Sınır: trigonometrik hesaplamalardan kaçınılır, bileşenlere ayırmada dik kartezyen koordinat sistemiyle sınırlı kalınır; dört temel kuvvet matematiksel model kullanmadan karşılaştırılır.</p>
  </div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (Tema 2 · Kuvvet ve Hareket) · tahmini süre 80 dk</div>Kareli düzlemde bir vektörün bileşenlerini okumak · uç uca ekleme, paralelkenar ve bileşen yöntemlerinin aynı bileşkeyi verdiğini örüntüden genellemek · bileşkenin büyüklüğünü Pisagor ile, yönelimini bileşenlerin işaretinden bulmak · sayıyla çarpılmış vektörleri toplamak (zenginleştirme) · dört temel kuvvetin özelliklerini, benzerliklerini ve farklılıklarını listelemek.</div>
  <div class="box warn"><div class="t">Bu haftanın sınırları</div>Açı ve trigonometri yok: H4–H5'teki özel açılı bileşen hesapları 11. sınıfın önizlemesiydi. Bileşenleri kareleri sayarak buluyoruz. Dört temel kuvvette sayısal oran ya da formül yok; yalnız özellik ve sıralama.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen hafta: hareketin vektörleri</b><p>Yer değiştirme ve hız vektöreldir: büyüklükleri ve yönleri vardır. Ortalama hız, yer değiştirmenin yönündedir. Bu hafta vektörleri iki boyutta, kareli düzlemde topluyoruz.</p></div>
    <div class="card"><b>H3: vektör ve sayıyla çarpma</b><p>Vektörün büyüklüğü, doğrultusu ve yönü vardır. Büyüklüğü, doğrultusu ve yönü aynı iki vektör eşittir. k·<b>a</b> vektörünün büyüklüğü |k| katıdır; k negatifse yönü ters döner.</p></div>
    <div class="card"><b>H4–H5: bileşke ve kuvvet</b><p>Bileşke uç uca ekleme ve paralelkenarla bulunur; kuvvet bir vektördür. Dört temel kuvveti H5'te tanıdık; bu hafta onları karşılaştırıyoruz.</p></div>
    <div class="card"><b>Matematik köprüsü</b><p>Koordinat düzleminde noktanın bölgesi işaretlerden okunur: (+, +) I, (−, +) II, (−, −) III, (+, −) IV. Dik üçgende hipotenüs² = dik kenarların kareleri toplamı (Pisagor).</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Kareli düzlemde vektör ve bileşenleri</h3>
  <p><b>Gözle.</b> Kareli düzlemde sağ doğu (+x), yukarısı kuzey (+y); bir kare 1 birim. Aşağıda <b>a</b> iki farklı yerde, <b>b</b> bir yerde çizildi; kesikli oklar her vektörün başlangıcından ucuna önce yatay, sonra düşey gidişi gösteriyor.</p>
  <div class="svgwrap">%%FIG31%%</div>
  <p><b>Karşılaştır.</b> <b>a</b> nereye kaydırılırsa kaydırılsın 5 kare sağa, 2 kare yukarı gidiyor. <b>b</b> ise 2 kare sola, 4 kare aşağı gidiyor: sol ve aşağı gidişi eksi işaretiyle yazıyoruz.</p>
  <div class="box def"><div class="t">Genelleme → tanım: dik bileşenler</div><b>Bilgi:</b> Bir vektörün x ekseni boyunca gidişine <b>x bileşeni</b>, y ekseni boyunca gidişine <b>y bileşeni</b> denir ve <b>a</b> = (a<sub>x</sub>, a<sub>y</sub>) diye yazılır. Bileşen = uç koordinatı − başlangıç koordinatı. Sağ ve yukarı +, sol ve aşağı −. Eşit vektörlerin bileşenleri aynıdır; vektörü kaydırmak bileşenleri değiştirmez.</div>
  <h3>3.2 Üç yöntem, tek bileşke</h3>
  <p><b>Gözle.</b> Aşağıdaki simülasyonda <b>a</b> = (5, 2) ve <b>b</b> = (−2, 3) üç yolla toplanıyor. Yöntemleri sırayla seç, sonra okların uçlarını sürükleyip başka vektörlerle dene.</p>
  <div class="sim">
    <h3>Kareli düzlemde üç yöntem</h3>
    <div class="hint">Turuncu <b>a</b>, mavi <b>b</b>, yeşil bileşke <b>R</b>. Okların uçlarındaki halkaları sürükle (uçlar kareli noktalara oturur). Yöntem düğmeleriyle uç uca ekleme, paralelkenar ve bileşenler arasında geç; "▶ Göster" yapımı oynatır. Görev: (1) Üç yöntemde R aynı mı? (2) "Sıra" düğmesiyle b'yi önce ekle: R değişiyor mu? (3) R'nin bileşenleri a ve b'nin bileşenleriyle nasıl ilişkili?</div>
    <div class="ctrl" id="uyM"></div>
    <div class="ctrl"><button id="uyGo">▶ Göster</button><button class="alt" id="uySw">Sıra: önce a, sonra b</button><button class="alt" id="uyRs">↺ Sıfırla</button></div>
    <div class="svgwrap"><svg id="uySvg" viewBox="0 0 400 400" role="img" aria-label="Kareli düzlemde a ve b vektörleri ve bileşke R"><g id="uyG"></g><circle id="uyHa" r="12" cx="0" cy="0"/><circle id="uyHb" r="12" cx="0" cy="0"/></svg></div>
    <div class="readout rd" id="uyOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Uç uca eklemede b, a'nın ucuna kaydırılır; paralelkenarda ikisi aynı noktadan çizilir ve R ortak başlangıçtan çıkan köşegendir; bileşen yönteminde x'ler ve y'ler ayrı toplanır. Üçü aynı R'yi verir ve sıra sonucu değiştirmez.</div>
  <div class="box def"><div class="t">Genelleme → tanım: bileşke vektör</div><b>Bilgi:</b> İki ya da daha çok vektörün toplamına <b>bileşke vektör</b> denir. Kareli düzlemde bileşke, bileşenler ayrı ayrı toplanarak bulunur: <b>R</b> = (a<sub>x</sub> + b<sub>x</sub>, a<sub>y</sub> + b<sub>y</sub>). Uç uca ekleme ve paralelkenar yöntemi aynı oku çizer. Toplamada sıra önemsizdir: <b>a</b> + <b>b</b> = <b>b</b> + <b>a</b>.</div>
  <h3>3.3 Bileşkenin büyüklüğü ve yönelimi</h3>
  <p><b>Gözle.</b> <b>R</b> = (3, 5) okunun bileşenleri bir dik üçgen kurar: yatay kenar 3 kare, düşey kenar 5 kare, <b>R</b> hipotenüs.</p>
  <div class="box def"><div class="t">Genelleme → tanım: büyüklük ve yönelim</div><b>Bilgi:</b> Bileşkenin büyüklüğü Pisagor bağıntısıyla bulunur: |<b>R</b>| = √(R<sub>x</sub>² + R<sub>y</sub>²). (3, 5) için √34 ≈ 5,83 birim. Yönelimi işaretler söyler; büyüklüğü daha büyük olan bileşen, okun hangi yöne <b>daha yakın</b> olduğunu gösterir. Bileşenler eşit büyüklükteyse ok iki yönün tam ortasındadır.</div>
  <div class="tw"><table>
    <tr><th>Bileşenler</th><th>Bölge</th><th>Yönelim</th></tr>
    <tr><td>(4, 1)</td><td>(+, +) I</td><td>kuzeydoğu tarafı, doğuya daha yakın</td></tr>
    <tr><td>(−2, 5)</td><td>(−, +) II</td><td>kuzeybatı tarafı, kuzeye daha yakın</td></tr>
    <tr><td>(−3, −3)</td><td>(−, −) III</td><td>güneybatı tarafı, tam ortada</td></tr>
    <tr><td>(1, −6)</td><td>(+, −) IV</td><td>güneydoğu tarafı, güneye daha yakın</td></tr>
  </table></div>
  <div class="box warn"><div class="t">Tuzak: büyüklükler toplanmaz</div>3.2'deki <b>a</b> = (5, 2) ve <b>b</b> = (−2, 3) için |<b>a</b>| ≈ 5,39 ve |<b>b</b>| ≈ 3,61; toplamları yaklaşık 9 birim, ama |<b>R</b>| ≈ 5,83 birim. Farklı yönlerdeki vektörlerin bir kısmı birbirini götürür: |<b>R</b>| ≤ |<b>a</b>| + |<b>b</b>|; eşitlik yalnız aynı yönde.</div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>Açılı bir vektörün bileşenleri 11. sınıfta trigonometriyle (sinüs ve kosinüs) hesaplanır; H4–H5'teki özel üçgen hesapları bunun önizlemesiydi. Bu kutudaki bilgi bu haftanın sorularında kullanılmaz.</div>
  <h3>3.4 Sayıyla çarpılmış vektörleri toplama (zenginleştirme)</h3>
  <p><b>Gözle.</b> <b>a</b> = (2, −1) vektörünü farklı sayılarla çarpalım:</p>
  <div class="tw"><table>
    <tr><th>k</th><th>k·<b>a</b></th><th>Ne oldu?</th></tr>
    <tr><td>3</td><td>(6, −3)</td><td>aynı yön, 3 kat uzun</td></tr>
    <tr><td>½</td><td>(1; −0,5)</td><td>aynı yön, yarı uzunluk</td></tr>
    <tr><td>−1</td><td>(−2, 1)</td><td>zıt vektör: yön ters</td></tr>
    <tr><td>0</td><td>(0, 0)</td><td>sıfır vektör</td></tr>
  </table></div>
  <p><b>Karşılaştır.</b> Her satırda iki bileşen de aynı sayıyla çarpılıyor; işaretler k negatifken birlikte değişiyor.</p>
  <div class="box def"><div class="t">Genelleme → kural</div><b>Bilgi:</b> k·<b>a</b> = (k·a<sub>x</sub>, k·a<sub>y</sub>). Sayıyla çarpılmış vektörleri toplamak için önce her vektörü çarp, sonra bileşenleri topla: m·<b>a</b> + n·<b>b</b> = (m·a<sub>x</sub> + n·b<sub>x</sub>, m·a<sub>y</sub> + n·b<sub>y</sub>). Fark da bir toplamdır: <b>a</b> − <b>b</b> = <b>a</b> + (−1)·<b>b</b>; paralelkenarın öbür köşegeni bu farktır.</div>
  <h3>3.5 Dört temel kuvvet: benzer ve farklı yönler</h3>
  <p><b>Gözle.</b> Kuvvet de bir vektördür; az önceki toplama kuralları bütün kuvvetler için geçerlidir. Peki kuvvetler nereden gelir? Bilinen bütün etkileşimler dört temel kuvvete dayanır. Kimlik kartları (şiddete göre sıralı):</p>
  <div class="tw"><table>
    <tr><th>Kuvvet</th><th>Neye etki eder?</th><th>Menzil</th><th>Çeker mi, iter mi?</th><th>Nerede belirleyici?</th></tr>
    <tr><td>Güçlü çekirdek</td><td>proton ve nötronlar</td><td>çekirdek boyu kadar</td><td>çekirdekte bir arada tutar</td><td>atom çekirdeği</td></tr>
    <tr><td>Elektromanyetik</td><td>elektrik yüklü cisimler</td><td>çok uzaklara ulaşır</td><td>hem çeker hem iter</td><td>atom, molekül, ışık, sürtünme, itme</td></tr>
    <tr><td>Zayıf çekirdek</td><td>parçacıklar (ör. nötron)</td><td>çekirdek boyundan da kısa</td><td>parçacığın türünü değiştirir</td><td>nötronun protona dönüşmesi, Güneş'in enerjisi</td></tr>
    <tr><td>Kütle çekim</td><td>kütlesi olan her cisim, ne kadar küçük olursa olsun</td><td>çok uzaklara ulaşır</td><td>yalnız çeker</td><td>ağırlık, gezegenler, galaksiler</td></tr>
  </table></div>
  <div class="grid2">
    <div class="card"><b>Benzerlikler (dördünde ortak)</b><p>1) Hepsi iki cisim ya da parçacık arasındaki karşılıklı bir etkileşimdir. 2) Hepsi vektöreldir: büyüklüğü ve yönü vardır, öbür kuvvetlerle vektör olarak toplanır. 3) Hepsi temas gerektirmeden, aradaki boşluk üzerinden etki eder.</p></div>
    <div class="card"><b>Farklılıklar (karşılaştırma ölçütleri)</b><p>1) Neye etki ettiği: kütle, elektrik yükü ya da çekirdek parçacıkları. 2) Menzil: ikisi çok uzaklara ulaşır, ikisi çekirdek içinde kalır. 3) Şiddet sırası: güçlü &gt; elektromanyetik &gt; zayıf &gt; kütle çekim. 4) Çekip itme: yalnız çekme, hem çekme hem itme ya da tür değiştirme.</p></div>
  </div>
  <div class="box life"><div class="t">Çıkış kartları (ders sonunda kâğıda yaz)</div>A) Dört temel kuvvetin bir benzerliğini yaz. B) İki farklılık yaz ve hangi ölçütü kullandığını söyle. C) Bugün gördüğün bir olayı bir temel kuvvetle eşleştir (ör. masadaki bardağın düşmemesi). D) Hâlâ merak ettiğin bir soruyu yaz.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 class="h0">1 · Izgara sokaklarda kurye: hangi yoldan gidersen git</h3>
    <p><b>Durum:</b> İzmit'te sokakları ızgara gibi dik kesişen bir mahallede bir kurye bisikleti 5 blok doğuya, 2 blok kuzeye, 1 blok batıya ve 4 blok kuzeye gidiyor (1 blok = 100 m, örnek değerler).</p>
    <p><b>Kavramla bağ:</b> Her gidiş bir yer değiştirme vektörüdür; bileşke yer değiştirme, bileşenler ayrı toplanarak bulunur.</p>
    <p><b>Analiz:</b> x: 5 − 1 = 4 blok; y: 2 + 4 = 6 blok. <b>R</b> = (4, 6) blok. Kurye 12 blok (1200 m) yol aldı; ızgarada geri dönmeden en kısa yol 4 + 6 = 10 blok (1000 m). Kuş uçuşu uzaklık √(4² + 6²) = √52 ≈ 7,21 blok ≈ <b>721 m</b>.</p>
    <p><b>Sonuç:</b> Sıra ne olursa olsun bileşke aynıdır; yalnız doğu ve kuzey gidilen her rota 10 blok sürer. Batıya dönülen 1 blok, rotayı 2 blok uzattı.</p></div>
  <div class="card"><h3 class="h0">2 · Enkaz tatbikatı: iki halatla blok çekmek</h3>
    <p><b>Durum:</b> Kocaeli'de bir deprem tatbikatında iki iş makinesi bir beton bloğu çekiyor: <b>F</b><sub>1</sub> = (8, 3) kN, <b>F</b><sub>2</sub> = (8, −3) kN (doğu ve kuzey +; örnek değerler).</p>
    <p><b>Kavramla bağ:</b> Bloğa etki eden toplam kuvvet, iki kuvvetin bileşkesidir; bileşenlerle toplanır.</p>
    <p><b>Analiz:</b> x: 8 + 8 = 16 kN; y: 3 + (−3) = 0. Bileşke <b>16 kN doğuya</b>. Her halat √73 ≈ 8,5 kN çekiyor; büyüklükler toplamı ≈ 17,1 kN. Kuzey ve güney bileşenleri birbirini götürdü.</p>
    <p><b>Sonuç:</b> Yan bileşenler bloğu ilerletmez, halatları ve bağlantı noktalarını zorlar. Halatları blokun gideceği doğrultuya yakın tutmak hem daha etkili hem daha güvenlidir.</p></div>
  <div class="card"><h3 class="h0">3 · Güneş enerjili şarj: bir masada dört temel kuvvet</h3>
    <p><b>Durum:</b> Bir öğrenci telefonunu balkondaki güneş enerjili şarj cihazıyla şarj ediyor; telefon masanın üstünde duruyor.</p>
    <p><b>Kavramla bağ:</b> Bu sıradan sahnenin her parçası bir temel kuvvete dayanır.</p>
    <p><b>Analiz:</b> Telefonu aşağı çeken ağırlık <b>kütle çekim</b>dir. Masanın telefonu tutması, ekrana dokunma ve şarj akımı <b>elektromanyetik</b>tir. Güneş'in enerjisinin ilk adımında parçacıkların türü değişir: <b>zayıf çekirdek</b> kuvveti. Telefonun atomlarındaki çekirdekleri <b>güçlü çekirdek</b> kuvveti bir arada tutar.</p>
    <p><b>Sonuç:</b> Uzun menzilli iki kuvveti doğrudan hissederiz; kısa menzilli ikisi görünmez ama onlarsız ne madde ne Güneş ışığı olurdu.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Vektör avı: sayıyla çarp, uç uca ekle</h3>
    <div class="hint"><b>a</b> = (2, 1) ve <b>b</b> = (−1, 2) sabit. m ve n sürgüleriyle m·<b>a</b> + n·<b>b</b> vektörünü kur; ucu kırmızı halkaya (hedef) oturtmaya çalış. "▶ Kur" önce m·<b>a</b>'yı, sonra ucuna n·<b>b</b>'yi çizer. Görev: dört hedefi bul; Görev 2 ile Görev 4'ün katsayılarını karşılaştır.</div>
    <div class="ctrl" id="vaT"></div>
    <div class="ctrl">
      <label>m <input type="range" id="vaM" min="-3" max="3" step="0.5" value="1"><output id="vaMo">1</output></label>
      <label>n <input type="range" id="vaN" min="-3" max="3" step="0.5" value="0"><output id="vaNo">0</output></label>
    </div>
    <div class="ctrl"><button id="vaGo">▶ Kur</button><button class="alt" id="vaRs">↺ Sıfırla</button></div>
    <div class="svgwrap"><svg id="vaSvg" viewBox="0 0 400 400" role="img" aria-label="Kareli düzlemde m·a, n·b ve hedef nokta"></svg></div>
    <div class="readout rd" id="vaOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Sayıyla çarpılan vektörün iki bileşeninin de aynı sayıyla çarpıldığını ve çarpılmış vektörlerin uç uca eklenerek toplandığını. Hedef yarıya inince iki katsayı da yarıya iner; aynı doğrultuda olmayan iki vektörle düzlemdeki her noktaya uygun m ve n ile ulaşılır.</div>
  <div class="sim">
    <h3>Dört temel kuvvet: kimlik kartı ayıklayıcı</h3>
    <div class="hint">Her cümle için, cümlenin doğru olduğu kuvvetlerin düğmelerine dokun (birden çok seçebilirsin; "Hepsi" dördünü birden seçer). Sonra "Kontrol et". Dördünde de doğru olan cümleler <b>benzerlik</b>, yalnız bazılarında doğru olanlar <b>farklılık</b> listesine girer.</div>
    <div id="kkBox"></div>
    <div class="ctrl"><button id="kkGo">Kontrol et</button><button class="alt" id="kkRs">↺ Sıfırla</button></div>
    <div class="ctrl" id="kkF"></div>
    <div class="readout rd" id="kkOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Dört temel kuvveti formül kullanmadan karşılaştırmayı: ortak özellikler (etkileşim olmaları, vektörel olmaları, uzaklıkla zayıflamaları) benzerliktir; neye etki ettikleri, menzilleri, şiddet sıraları ve çekip itmeleri farklılıktır.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) "Kareli düzlemde üç yöntem" simülasyonunda <b>a</b> = (4, −1), <b>b</b> = (−1, 3) kur. R kaçtır, büyüklüğü ve yönelimi nedir? Sırayı değiştirince ne oluyor? &nbsp; 2) Vektör avında Görev 3'ü çöz. m ve n kaçtır? m·<b>a</b> ve n·<b>b</b>'nin bileşenlerini yaz. &nbsp; 3) Kimlik kartı ayıklayıcıda hangi cümleler benzerlik çıktı? Hangi cümle tam iki kuvvette doğru?</div>
  <div class="box life"><div class="t">Fen lisesi uygulaması (*) · Gerçek sayıyla çarpılmış vektörlerin toplanması</div>Program, bileşke hesaplanırken gerçek sayıyla çarpılmış vektörlerin toplanmasına yer verilmesini önerir. Görev: Vektör avındaki <b>a</b> ve <b>b</b> ile (1, 0) noktasına ulaşmak istiyorsun. Bileşenlerden iki eşitlik kur (x: 2m − n = 1, y: m + 2n = 0) ve m, n'yi bul. Neden sürgülerin 0,5'lik adımlarıyla bu hedefe ulaşılamıyor? Sonra kendi <b>a</b> ve <b>b</b> çiftini seç: hangi çiftlerle bazı noktalara hiç ulaşılamaz?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 class="h0">Temel · Kareli düzlemde <b>a</b> = (2, 5) ve <b>b</b> = (4, −2). Bileşkeyi bileşenlerle bul, büyüklüğünü ve yönelimini söyle.</h3>
    <ol class="steps"><li>x: 2 + 4 = 6; y: 5 + (−2) = 3. <b>R</b> = <b>(6, 3)</b>.<div class="why">Bileşenler kendi eksenlerinde, işaretleriyle toplanır.</div></li><li>|<b>R</b>| = √(6² + 3²) = √45 ≈ <b>6,7 birim</b>.<div class="why">R<sub>x</sub> ve R<sub>y</sub> dik kenarlar, R hipotenüstür.</div></li><li>İki bileşen +, x daha büyük: <b>kuzeydoğu tarafı, doğuya daha yakın</b>.<div class="why">İşaretler bölgeyi, büyük bileşen yakın olunan yönü verir.</div></li></ol></div>
  <div class="card"><h3 class="h0">Temel · Bir kutuya aynı anda 20 N doğuya ve 21 N kuzeye iki kuvvet etki ediyor. Bileşke kuvvet nedir?</h3>
    <ol class="steps"><li><b>R</b> = (20, 21) N.<div class="why">Biri tamamen x, öbürü tamamen y yönünde; bileşenler doğrudan yazılır.</div></li><li>|<b>R</b>| = √(400 + 441) = √841 = <b>29 N</b>.<div class="why">Dik kuvvetlerin büyüklükleri toplanmaz (41 N değil); Pisagor kullanılır.</div></li><li>Yönelim: kuzeydoğu tarafı, kuzeye biraz daha yakın (21 &gt; 20).<div class="why">Bileşenler neredeyse eşit olduğu için ok, iki yönün ortasına çok yakındır.</div></li></ol></div>
  <div class="card"><h3 class="h0">Orta · <b>a</b> = (1, 4), <b>b</b> = (3, −1), <b>c</b> = (−6, −1). <b>a</b> + <b>b</b> + <b>c</b> nedir? Toplama sırası değişirse ne olur?</h3>
    <ol class="steps"><li>x: 1 + 3 − 6 = −2; y: 4 − 1 − 1 = 2. <b>R</b> = <b>(−2, 2)</b>.<div class="why">Üç ya da daha çok vektörde de kural aynı: x'ler ayrı, y'ler ayrı.</div></li><li>|<b>R</b>| = √8 ≈ <b>2,8 birim</b>; kuzeybatı tarafı, tam ortada.<div class="why">|R<sub>x</sub>| = |R<sub>y</sub>| olduğu için ok kuzey ile batının tam ortasındadır.</div></li><li>Sıra değişse de R aynı; büyüklükler toplamı ≈ 13,4 birim iken |<b>R</b>| yalnız ≈ 2,8.<div class="why">Sayıların toplanma sırası sonucu değiştirmez; büyük kısmı birbirini götürdü.</div></li></ol></div>
  <div class="card"><h3 class="h0">Orta · <b>a</b> = (3, −1), <b>b</b> = (1, 2). 2<b>a</b> + 3<b>b</b> ve −½<b>a</b> vektörlerini bul.</h3>
    <ol class="steps"><li>2<b>a</b> = (6, −2), 3<b>b</b> = (3, 6).<div class="why">Sayıyla çarpmada iki bileşen de çarpılır.</div></li><li>2<b>a</b> + 3<b>b</b> = (6 + 3, −2 + 6) = <b>(9, 4)</b>; büyüklüğü √97 ≈ 9,8 birim.<div class="why">Çarpılmış vektörler sıradan vektörler gibi bileşenleriyle toplanır.</div></li><li>−½<b>a</b> = <b>(−1,5; 0,5)</b>: <b>a</b>'nın zıt yönünde, yarı uzunlukta.<div class="why">Negatif sayı yönü çevirir, |−½| = ½ uzunluğu yarıya indirir.</div></li></ol></div>
  <div class="card"><h3 class="h0">Fen lisesi · <b>a</b> = (1, −2), <b>b</b> = (2, 3). <b>a</b> + k·<b>b</b> = (7, 7) olması için k kaç olmalı? Hedef (7, 8) olsaydı?</h3>
    <ol class="steps"><li>x: 1 + 2k = 7 → k = 3. y: −2 + 3k = 7 → k = 3.<div class="why">Her bileşen ayrı bir eşitlik verir; iki eşitlik aynı k'yi vermelidir.</div></li><li>İkisi de k = <b>3</b>: (1, −2) + (6, 9) = (7, 7) ✓.<div class="why">Sonucu yerine koyarak doğrulamak işaret hatalarını yakalar.</div></li><li>(7, 8) için x'ten k = 3, y'den k = 10/3 çıkar: uygun k <b>yoktur</b>.<div class="why">(6, 10) vektörü <b>b</b> ile aynı doğrultuda değil; k·<b>b</b> yalnız <b>b</b>'nin doğrultusundaki vektörleri verir.</div></li></ol></div>
  <div class="card"><h3 class="h0">Fen lisesi · <b>a</b> = (2, 3), <b>b</b> = (x, −1). |<b>a</b> + <b>b</b>| = √20 olması için x kaç olabilir?</h3>
    <ol class="steps"><li><b>a</b> + <b>b</b> = (2 + x, 2).<div class="why">Önce bileşke bileşen olarak yazılır, sonra büyüklük kurulur.</div></li><li>(2 + x)² + 2² = 20 → (2 + x)² = 16 → 2 + x = 4 ya da −4.<div class="why">Karesi 16 olan iki sayı vardır; eksi kökü unutmak bir çözümü kaybettirir.</div></li><li>x = <b>2</b> ya da x = <b>−6</b>: bileşke (4, 2) ya da (−4, 2).<div class="why">İki bileşke aynı uzunlukta ama biri doğu, öbürü batı tarafında: y eksenine göre simetrik.</div></li></ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Aksi belirtilmedikçe doğu (sağ) +x, kuzey (yukarı) +y ve bir kare 1 birimdir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Bileşenler</b>Kareli düzlemde <b>a</b> = (a<sub>x</sub>, a<sub>y</sub>): sağ ve yukarı +, sol ve aşağı −. Kaydırılan vektörün bileşenleri değişmez. k·<b>a</b> = (k·a<sub>x</sub>, k·a<sub>y</sub>).</div>
    <div class="card"><b>Üç yöntem, tek bileşke</b>Uç uca ekleme, paralelkenar ve bileşen yöntemi aynı sonucu verir: <b>R</b> = (a<sub>x</sub> + b<sub>x</sub>, a<sub>y</sub> + b<sub>y</sub>). Sıra önemsizdir.</div>
    <div class="card"><b>Büyüklük ve yönelim</b>|<b>R</b>| = √(R<sub>x</sub>² + R<sub>y</sub>²). İşaretler bölgeyi, büyük bileşen yakın olunan yönü söyler. |<b>R</b>| ≤ |<b>a</b>| + |<b>b</b>|. Trigonometri yok.</div>
    <div class="card"><b>Dört temel kuvvet</b>Benzerlik: etkileşim, vektörel, uzaklıkla zayıflama. Farklılık: neye etki ettiği, menzil, şiddet sırası (güçlü &gt; elektromanyetik &gt; zayıf &gt; kütle çekim), çekip itme.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Bileşenleri işaretsiz okumak: sola ve aşağı gidişi de + yazmak.</li>
    <li>Bileşkenin büyüklüğünü vektörlerin büyüklüklerini toplayarak bulmak.</li>
    <li>Uç uca eklemede bileşkeyi iki ucu birleştirerek çizmek; paralelkenarda öbür köşegeni almak.</li>
    <li>k·<b>a</b>'da yalnız bir bileşeni çarpmak ya da k negatifken işaretleri değiştirmemek.</li>
    <li>Temel kuvvetlerde şiddet ile menzili karıştırmak: "en güçlü kuvvet her yerde baskındır" ya da "kütle çekim yalnız büyük cisimlere etki eder" demek.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü: Hafta 12</div><b>Hafta 12: Ünite 2 sentezi: nicelikler, vektörler, kuvvet, hareket.</b> Ölçme ve birimlerden hareketin kavramlarına kadar Tema 2'yi tek bir haritada birleştireceğiz. Hazırlık sorusu: Bir bisikletli 6 km doğuya, 2 km kuzeye, sonra 2 km batıya 30 dakikada gidiyor. Yer değiştirmenin bileşenleri, büyüklüğü ve ortalama hızın büyüklüğü nedir? Bisiklete etki eden ağırlık ve yolun tepkisi hangi temel kuvvetlere dayanır? <b>Ara Değerlendirme 2</b> Hafta 12'den sonra yapılacak ve H5–H12'yi kapsayacak.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
assert SEC.count('%%FIG31%%')==1
SEC=SEC.replace('%%FIG31%%',FIG31)

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Bir cismin ortalama hızının yönü hangi niceliğin yönüyle aynıdır?',"o":['Yer değiştirmenin','Anlık hızın','Alınan yolun','İvmenin'],"a":0,"e":"Ortalama hız = yer değiştirme / süre; süre skaler olduğundan yön yer değiştirmeden gelir. Anlık hızın yönü yolculuk boyunca değişebilir; alınan yolun yönü yoktur; ivme hızın değişimiyle ilgilidir. Bu hafta yer değiştirmeleri kareli düzlemde toplayacağız."},
 {"s":'<span class="tag">2 hafta önce</span> AVM girişindeki döner kapının bir kanadına çizilen ok, kapı dönerken ne yapar ve bu hareket hangi türdendir?',"o":['Ok yön değiştirir; dönme','Ok hep aynı yönü gösterir; öteleme','Kanat bir denge konumu çevresinde gidip gelir; titreşim','Kanat yer değiştirmez; hareket yoktur'],"a":0,"e":"Kanat düşey bir eksen çevresinde döner; üzerine çizilen ok sürekli yön değiştirir: dönme. Ötelemede ok hep aynı yönü gösterir; titreşimde bir denge konumu çevresinde gidip gelme olur. Kanadın noktaları yer değiştirir, yalnız eksendekiler yerinde kalır."},
 {"s":'<span class="tag">Matematik köprüsü</span> Koordinat düzleminde P(−4, 2) noktası hangi bölgededir?',"o":['II. bölge','I. bölge','III. bölge','IV. bölge'],"a":0,"e":"x negatif, y pozitif: II. bölge. I. bölgede ikisi +, III.'de ikisi −, IV.'te x +, y −'dir. Bu hafta bir vektörün bileşenlerinin işaretlerinden yönelimini aynı yolla okuyacağız: (−4, 2) kuzeybatı tarafını gösterir."}]

QUIZ_L=[
 {"s":"Bileşenleri (−3, 5) olan bir vektör kareli düzlemde (4, 1) noktasından başlıyor. Vektörün ucu hangi noktadadır?","o":['(1, 6)','(7, −4)','(−3, 5)','(−7, 4)'],"a":0,"e":"Uç = başlangıç + bileşenler: (4 − 3, 1 + 5) = (1, 6). (7, −4) bileşenleri çıkarmak; (−3, 5) bileşenleri nokta sanmak; (−7, 4) ise bileşenden başlangıcı çıkarmaktır."},
 {"s":"Bileşenleri (−6, 2) olan bir vektörün yönelimi hangisidir?","o":['Kuzeybatı tarafı, batıya daha yakın','Kuzeybatı tarafı, kuzeye daha yakın','Güneydoğu tarafı, doğuya daha yakın','Güneybatı tarafı, batıya daha yakın'],"a":0,"e":"x negatif (batı), y pozitif (kuzey): kuzeybatı tarafı. |−6| &gt; |2| olduğundan ok batıya daha yakındır. \"Kuzeye daha yakın\" büyük bileşeni karıştırmak; güneydoğu iki işareti de ters okumak; güneybatı ise y'nin işaretini ters okumaktır."},
 {"s":"Kareli düzlemde <b>a</b> = (4, −2) ve <b>b</b> = (−1, 5) vektörlerinin bileşkesi hangisidir?","o":['(3, 3)','(5, 3)','(3, 7)','(5, −7)'],"a":0,"e":"x: 4 + (−1) = 3; y: −2 + 5 = 3. (5, 3) −1'in eksisini atmak; (3, 7) −2'yi +2 okumak; (5, −7) ise toplamak yerine <b>a</b> − <b>b</b> hesaplamaktır."},
 {"tag":'bağlam',"s":"Saçını taradıktan sonra plastik bir tarağı küçük kâğıt parçalarına yaklaştırınca kâğıtların tarağa sıçradığını görüyorsun. Bu çekmeyi sağlayan temel kuvvet hangisidir?","o":['Elektromanyetik kuvvet','Kütle çekim kuvveti','Güçlü çekirdek kuvveti','Zayıf çekirdek kuvveti'],"a":0,"e":"Taranınca tarak elektrik yükü kazanır; yüklü cisimler arasındaki çekme elektromanyetiktir. Tarağın kütle çekimi kâğıdı kaldıracak kadar büyük değildir; güçlü ve zayıf kuvvetlerin etkisi çekirdek boyutunda kalır."},
 {"s":"<b>a</b> + <b>b</b> = (1, 4) ve <b>a</b> = (3, −2) ise <b>b</b> vektörü hangisidir?","o":['(−2, 6)','(4, 2)','(2, −6)','(−2, 2)'],"a":0,"e":"<b>b</b> = <b>R</b> − <b>a</b> = (1 − 3, 4 − (−2)) = (−2, 6). (4, 2) <b>R</b> ile <b>a</b>'yı toplamak; (2, −6) çıkarma sırasını ters almak; (−2, 2) ise −2'nin eksisini atmaktır."},
 {"tag":'bağlam',"s":"İzmit limanında bir vinç, bir konteyneri 24 m yukarı kaldırırken aynı sürede yükü 7 m doğuya taşıyor. Konteynerin yer değiştirmesinin büyüklüğü kaç m'dir?","o":['25 m','31 m','17 m','≈ 5,6 m'],"a":0,"e":"Yer değiştirme = (7, 24) m (doğu, yukarı): √(49 + 576) = √625 = 25 m. 31 m büyüklükleri toplamak, 17 m çıkarmak; ≈ 5,6 m ise √31 almaktır (kareleri almadan toplamak)."},
 {"s":"<b>a</b> = (−1, 2) ve <b>b</b> = (2, 1) ise 3<b>a</b> + 2<b>b</b> vektörü hangisidir?","o":['(1, 8)','(1, 3)','(7, 8)','(5, 15)'],"a":0,"e":"3<b>a</b> = (−3, 6), 2<b>b</b> = (4, 2); toplam (1, 8). (1, 3) katsayıları unutmak; (7, 8) −1'in işaretini atmak; (5, 15) ise 5·(<b>a</b> + <b>b</b>) gibi katsayıları toplamaktır."},
 {"s":"Aşağıdakilerden hangisi dört temel kuvvetin <b>hepsi</b> için doğrudur?","o":['İki cisim ya da parçacık arasındaki karşılıklı bir etkileşimdir','Yalnız çeker, hiçbir zaman itmez','Etkisi gezegenler arası uzaklıklara kadar ulaşır','Yalnız elektrik yüklü cisimlere etki eder'],"a":0,"e":"Dördü de etkileşimdir (benzerlik). \"Yalnız çeker\" yalnız kütle çekim için; \"gezegenler arası uzaklığa ulaşır\" kütle çekim ve elektromanyetik için doğrudur, çekirdek kuvvetlerinin menzili çok kısadır; \"yalnız yüklü cisimlere\" ise elektromanyetiğe özgüdür."},
 {"tag":'bağlam',"s":"Kocaeli'deki bir kazıda bulunan ahşap bir eşyanın yaşı karbon-14 yöntemiyle belirleniyor. <b>Bilgi:</b> Bu yöntem, karbon-14 çekirdeğindeki bir nötronun protona dönüşmesine dayanır. Bu dönüşümü sağlayan temel kuvvet hangisidir?","o":['Zayıf çekirdek kuvveti','Güçlü çekirdek kuvveti','Elektromanyetik kuvvet','Kütle çekim kuvveti'],"a":0,"e":"Bir parçacığın türünü değiştirebilen kuvvet zayıf çekirdek kuvvetidir. Güçlü kuvvet çekirdeği bir arada tutar ama nötronu protona çevirmez; elektromanyetik kuvvet yüklere etki eder, tür değiştirmez; kütle çekim bu ölçekte etkisizdir."},
 {"s":"<b>a</b> ve <b>b</b> ile kurulan paralelkenarın köşegenleri <b>a</b> + <b>b</b> = (6, 2) ve <b>a</b> − <b>b</b> = (2, −4) vektörleridir. <b>a</b> ve <b>b</b> hangisidir?","o":['<b>a</b> = (4, −1), <b>b</b> = (2, 3)','<b>a</b> = (2, 3), <b>b</b> = (4, −1)','<b>a</b> = (8, −2), <b>b</b> = (4, 6)','<b>a</b> = (4, −1), <b>b</b> = (−2, −3)'],"a":0,"e":"İki köşegeni topla: 2<b>a</b> = (8, −2) → <b>a</b> = (4, −1). Çıkar: 2<b>b</b> = (4, 6) → <b>b</b> = (2, 3). Doğrulama: (4, −1) + (2, 3) = (6, 2). İkinci seçenek <b>a</b> ile <b>b</b>'yi karıştırmak; üçüncüsü 2'ye bölmeyi unutmak; dördüncüsü <b>b</b>'yi ters işaretle almaktır."},
 {"tag":'bağlam',"s":"Bir robot süpürge \"A\" komutuyla (3, 1), \"B\" komutuyla (−1, 2) birim yer değiştiriyor. Başlangıç noktasından (4, 13) noktasına varması için kaç A ve kaç B komutu gerekir?","o":['3 A ve 5 B','5 A ve 3 B','4 A ve 13 B','2 A ve 6 B'],"a":0,"e":"m·(3, 1) + n·(−1, 2) = (4, 13): x için 3m − n = 4, y için m + 2n = 13 → m = 3, n = 5. Doğrulama: (9, 3) + (−5, 10) = (4, 13). 5 A ve 3 B (12, 11) noktasına; 2 A ve 6 B (0, 14) noktasına götürür; 4 A ve 13 B ise hedefin bileşenlerini komut sayısı sanmaktır."},
 {"s":"<b>Bilgi:</b> Nötron elektrik yükü taşımaz.<br>Bir atom çekirdeğindeki bir proton ile bir nötron arasındaki etkileşimler için hangisi doğrudur?","o":['Güçlü çekirdek kuvvetiyle birbirini çeker; aralarında elektriksel itme ya da çekme yoktur','Birbirini elektriksel olarak çeker; çekirdeği bu çekim bir arada tutar','Kütleleri çok küçük olduğu için aralarında kütle çekim kuvveti yoktur','Güçlü çekirdek kuvveti yalnız iki proton arasında etki eder'],"a":0,"e":"Güçlü kuvvet proton ve nötronların hepsini bir arada tutar. Nötron yüksüz olduğu için elektromanyetik itme ya da çekme yoktur. Kütle çekim kütlesi olan her cisme etki eder; burada çok küçüktür ama sıfır değildir."},
 {"open":True,"s":"İki öğrenci kareli zeminli bir salonda bir dolabı iki iple çekiyor: <b>F</b><sub>1</sub> = (25, 4) N, <b>F</b><sub>2</sub> = (15, 5) N. (a) Bileşke kuvvetin bileşenlerini ve büyüklüğünü bul. (b) Her ip kuvvetinin büyüklüğünü yaklaşık hesapla ve büyüklüklerin toplamını bileşkeyle karşılaştır; farkın neden küçük olduğunu açıkla. (c) İkinci öğrenci kuvvetini iki katına çıkarırsa (2<b>F</b><sub>2</sub>) bileşkenin bileşenleri ne olur? (d) Uç uca eklemede önce <b>F</b><sub>2</sub> çizilseydi (a)'daki sonuç değişir miydi?","ans":"(a) R = (25 + 15, 4 + 5) = (40, 9) N; |R| = √(1600 + 81) = √1681 = 41 N. (b) |F₁| = √641 ≈ 25,3 N, |F₂| = √250 ≈ 15,8 N; toplam ≈ 41,1 N, bileşke 41 N. Fark çok küçük, çünkü iki kuvvet de doğuya çok yakın, neredeyse aynı yöndedir; aynı yönde olsalardı eşit olurdu. (c) 2F₂ = (30, 10) N; F₁ + 2F₂ = (55, 14) N. (d) Değişmezdi: bileşenler toplanırken sıra önemsizdir, uç uca eklemede aynı uç noktasına varılır.","e":"Ölçüt: bileşenlerle (40, 9) ve Pisagor ile 41 N; büyüklükler toplamının bileşkeden büyük ya da eşit olduğu ve yakın yönlerde farkın küçüldüğü; 2F₂ = (30, 10) ve (55, 14); toplamada sıranın önemsizliği."},
 {"open":True,"s":"Bir bilim müzesi için \"dört temel kuvvet\" panosu hazırlıyorsun. (a) Her kuvvet için neye etki ettiğini ve menzilini yaz. (b) İki benzerlik ve iki farklılık listele. (c) Çekirdekteki protonlar birbirini elektriksel olarak iter. Çekirdeğin dağılmamasını temel kuvvetlerin bir farklılığıyla açıkla. (d) Panoda \"Kütle çekim en zayıf kuvvet olduğu için bir elmanın düşmesinde rolü yoktur.\" yazıyor. Bu cümleyi düzelt.","ans":"(a) Güçlü çekirdek: proton ve nötronlar, menzil çekirdek boyu kadar. Elektromanyetik: elektrik yüklü cisimler, çok uzaklara ulaşır. Zayıf çekirdek: parçacıklar (türlerini değiştirebilir), menzil çekirdek boyundan da kısa. Kütle çekim: kütlesi olan her cisim, çok uzaklara ulaşır. (b) Benzerlik: hepsi karşılıklı etkileşimdir; hepsi vektöreldir; hepsi temas gerektirmeden etki eder. Farklılık: neye etki ettikleri; menzilleri; şiddet sıraları; yalnız çekme ya da hem çekip hem itme. (c) Güçlü çekirdek kuvveti, çekirdek içindeki çok kısa uzaklıkta elektromanyetik itmeden daha güçlüdür ve proton-nötronları bir arada tutar; şiddet farkı. (d) Elmayı yere düşüren ağırlık kütle çekimdir. Şiddeti en küçük olsa da kütle çekim her kütleye etki eder ve çok uzaklara ulaşır; Dünya'nın büyük kütlesi bu etkiyi elma için belirgin kılar. Elma ile dal arasındaki bağ (elektromanyetik) koparsa elmayı düşüren kütle çekimdir.","e":"Ölçüt: dört kuvvet için doğru etki edilen nicelik ve menzil; en az iki doğru benzerlik ve ölçütü belirtilmiş iki farklılık; çekirdekte güçlü kuvvetin elektromanyetik itmeden güçlü olduğu; kütle çekimin elmanın düşmesindeki rolü (en zayıf olması etkisiz olduğu anlamına gelmez)."}]

# ---------- test yapı kontrolleri ----------
strip=lambda h:re.sub(r'<[^>]+>','',re.sub(r'<svg[\s\S]*?</svg>','',h)).replace('&lt;','<').replace('&gt;','>')
mc=[q for q in QUIZ_L if not q.get('open')]
assert len(mc)==12 and len(QUIZ_L)==14 and len(MINI_L)==3 and sum(1 for q in QUIZ_L if q.get('open'))==2
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc+MINI_L)
assert all(q.get('e') for q in QUIZ_L+MINI_L) and all(q.get('ans') for q in QUIZ_L if q.get('open'))
longest=sum(1 for q in mc if len(strip(q['o'][0]))>max(len(strip(o)) for o in q['o'][1:]))
assert longest<=4, longest
ALL=SEC+J(QUIZ_L)+J(MINI_L)
QM=J(QUIZ_L)+J(MINI_L)
# program sınırı: trigonometri yok, açı yok, denge yok
assert all(w not in QM.lower() for w in ['sinüs','kosinüs','trigonometri','tanjant','°']) and not re.search(r'(?<![a-zçğıöşü])açı(lar|sı|nın|yı|ya|da)?(?![a-zçğıöşü])',QM.lower()) and 'ΣF' not in ALL and '°' not in ALL
assert SEC.lower().count('kosinüs')==1 and SEC.lower().count('sinüs')==2 and 'denge' not in (SEC+J(QUIZ_L)).lower()
assert ALL.count('Fen lisesi derinliği (program dışı)')==1
# dört temel kuvvet: matematiksel model yok (sayısal şiddet oranı, üslü sayı, formül yok)
t35=SEC.split('<h3>3.5')[1].split('</section>')[0]
assert not re.search(r'10<sup>|10\^|≈ ?10|F ?=|1/r|r²',t35+J(QUIZ_L[7:9])+J(QUIZ_L[11]))
# yasak bağlamlar ve üçlüler
assert all(w not in ALL.lower() for w in ['hissedilen rüzgâr','hissedilen rüzgar','kano','akıntı'])
assert not re.search(r'(\(3, 4\)|\(4, 3\)|\(5, 12\)|\(12, 5\)|\(6, 8\)|\(8, 6\)|√25\b|√169\b|√100\b)',ALL)
assert 'Ali Han' not in ALL and '{{' not in ALL and '—' not in ALL
for q in QUIZ_L: assert '<svg' not in q['s']
# t-yapısı
assert SEC.count('class="sim"')==3 and SEC.count('class="hint"')==3 and SEC.count('Bu simülasyon neyi gösteriyor?')==3
sect=lambda a,b:SEC.split('id="%s"'%a)[1].split('id="%s"'%b)[0] if b else SEC.split('id="%s"'%a)[1]
t1,t3,t4,t5,t6,t8=sect('t1','t2'),sect('t3','t4'),sect('t4','t5'),sect('t5','t6'),sect('t6','t7'),sect('t8',None)
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2 and t3.count('<b>Bilgi:</b>')>=4
assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
assert t4.count('<b>Durum:</b>')==3 and t4.count('<b>Sonuç:</b>')==3 and t4.count('<b>Analiz:</b>')==3
assert t8.count('<li>')==5 and 'Ara Değerlendirme 2' in t8 and 'Hafta 12' in t8 and 'H5–H12' in t8 and 'Ünite 2 sentezi' in t8
assert t5.count('Fen lisesi uygulaması (*)')==1 and 'Çıkış kartları' in t3
CODES=['FİZ.9.2.4','FİZ.9.2.5']
CRUMB='Fizik · Tema 2 Kuvvet ve Hareket · Hafta 11 · '+', '.join(CODES)
assert all(c in CRUMB and c in t1 for c in CODES) and 'Ünite' not in CRUMB
for blk in [SEC]+[q["s"] for q in QUIZ_L+MINI_L]+[o for q in mc+MINI_L for o in q["o"]]+[q["e"] for q in QUIZ_L+MINI_L]+[q['ans'] for q in QUIZ_L if q.get('open')]:
    assert not re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]
print('doğru seçeneğin tek başına en uzun olduğu ÇS sayısı:',longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'))

MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
document.head.insertAdjacentHTML('beforeend','<style>.s-nv{stroke:var(--navy2)}.f-nv{fill:var(--navy2)}.s-gd{stroke:var(--gold)}.f-gd{fill:var(--gold)}.s-ok{stroke:var(--ok)}.f-ok{fill:var(--ok)}.s-i2{stroke:var(--ink2)}.f-i2{fill:var(--ink2)}.s-ln{stroke:var(--line)}.f-ink{fill:var(--ink)}.readout.rd{display:block}.sm{font-size:15px}h3.h0{margin-top:0}.kkr{border-top:1px solid var(--line);padding:8px 0 2px}.kkr p{margin:0 0 4px}.kkr .ctrl{margin:4px 0}.kkm{font-weight:700;margin-left:6px}.kkm.ok{color:var(--ok)}.kkm.no{color:var(--bad)}.kkr.hid{display:none}#uyHa,#uyHb{fill:var(--paper);stroke-width:3}#uyHa{stroke:var(--navy2)}#uyHb{stroke:var(--gold)}</style>');
/* --- yardımcılar --- */
function fmtN(v,d){if(d==null)d=2;const p=Math.pow(10,d);let r=Math.round(v*p)/p;if(Math.abs(r)<1e-12)r=0;return String(r).replace('.',',').replace('-','−');}
function vP(v){const f=v.some(c=>Math.abs(c-Math.round(c))>1e-9);return '('+fmtN(v[0])+(f?'; ':', ')+fmtN(v[1])+')';}
function arrow(svg,x1,y1,x2,y2,col,w,dash,op){const L=Math.hypot(x2-x1,y2-y1);if(L<1)return;const ux=(x2-x1)/L,uy=(y2-y1)/L,hl=Math.min(12,L*0.5);const bx=x2-ux*hl,by=y2-uy*hl;const g=el('g',{opacity:op==null?1:op});g.appendChild(el('line',{x1,y1,x2:bx,y2:by,stroke:col,'stroke-width':w||4,'stroke-linecap':'round','stroke-dasharray':dash||'none'}));g.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(bx-uy*hl*0.5)+' '+(by+ux*hl*0.5)+' L'+(bx+uy*hl*0.5)+' '+(by-ux*hl*0.5)+' Z',fill:col}));svg.appendChild(g);}
function txt(svg,x,y,s,att){svg.appendChild(el('text',Object.assign({x,y,'font-size':'15','font-weight':'700',fill:css('--ink'),'text-anchor':'middle'},att||{}),s));}
function uyYon(x,y){if(Math.abs(x)<1e-9&&Math.abs(y)<1e-9)return 'yok (sıfır vektör)';if(Math.abs(y)<1e-9)return x>0?'tam doğu':'tam batı';if(Math.abs(x)<1e-9)return y>0?'tam kuzey':'tam güney';
  const b=(y>0?'kuzey':'güney')+(x>0?'doğu':'batı')+' tarafı';if(Math.abs(Math.abs(x)-Math.abs(y))<1e-9)return b+', tam ortada';return b+', '+(Math.abs(x)>Math.abs(y)?(x>0?'doğuya':'batıya'):(y>0?'kuzeye':'güneye'))+' daha yakın';}
function kokS(x,y){const s=x*x+y*y,r=Math.sqrt(s);if(Math.abs(r-Math.round(r))<1e-9)return fmtN(r);return '√'+fmtN(s)+' ≈ '+fmtN(r);}
function izgara(g,X,Y,N){const ln=css('--line'),i2=css('--ink2');for(let k=-N;k<=N;k++){g.appendChild(el('line',{x1:X(k),y1:Y(-N),x2:X(k),y2:Y(N),stroke:k?ln:i2,'stroke-width':k?1:1.8}));g.appendChild(el('line',{x1:X(-N),y1:Y(k),x2:X(N),y2:Y(k),stroke:k?ln:i2,'stroke-width':k?1:1.8}));}
  txt(g,X(N)-2,Y(0)-8,'x (doğu)',{'text-anchor':'end','font-size':'14',fill:i2,'font-weight':'400'});txt(g,X(0)+6,Y(N)+18,'y (kuzey)',{'text-anchor':'start','font-size':'14',fill:i2,'font-weight':'400'});}

/* --- Kareli düzlemde üç yöntem --- */
const UYC=23,UYN=8,UYK=5,uyX=x=>200+x*UYC,uyY=y=>200-y*UYC;
const UY0={a:[5,2],b:[-2,3]};
let UY={a:UY0.a.slice(),b:UY0.b.slice(),m:0,sw:false,p:1,run:false,raf:0,last:0};
function uyStop(){UY.run=false;cancelAnimationFrame(UY.raf);$('#uyGo').textContent='▶ Göster';}
function uyDraw(){const g=$('#uyG');g.innerHTML='';const a=UY.a,b=UY.b,R=[a[0]+b[0],a[1]+b[1]],p=UY.p;
  const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),i2=css('--ink2');izgara(g,uyX,uyY,UYN);
  const O=[uyX(0),uyY(0)],P=v=>[uyX(v[0]),uyY(v[1])];
  const f=UY.sw?b:a,s=UY.sw?a:b,cf=UY.sw?gd:nv,cs=UY.sw?nv:gd;
  if(UY.m===0){arrow(g,O[0],O[1],...P(s),cs,3,'5 5',0.4);arrow(g,O[0],O[1],...P(f),cf,4.5);const t=[f[0]*p,f[1]*p];arrow(g,uyX(t[0]),uyY(t[1]),uyX(t[0]+s[0]),uyY(t[1]+s[1]),cs,4.5);}
  else if(UY.m===1){arrow(g,O[0],O[1],...P(a),nv,4.5);arrow(g,O[0],O[1],...P(b),gd,4.5);
    arrow(g,...P(a),uyX(a[0]+b[0]*p),uyY(a[1]+b[1]*p),gd,2.5,'6 5');arrow(g,...P(b),uyX(b[0]+a[0]*p),uyY(b[1]+a[1]*p),nv,2.5,'6 5');}
  else{arrow(g,O[0],O[1],...P(a),nv,3,'5 5',0.4);arrow(g,O[0],O[1],...P(b),gd,3,'5 5',0.4);const q=Math.min(1,p*2),r=Math.max(0,p*2-1);
    arrow(g,O[0],O[1]+5,uyX(a[0]*q),uyY(0)+5,nv,4.5);if(q>=1)arrow(g,uyX(a[0]),uyY(0)+12,uyX(a[0]+b[0]*r),uyY(0)+12,gd,4.5);
    if(r>0){arrow(g,uyX(R[0])+5,uyY(0),uyX(R[0])+5,uyY(a[1]*Math.min(1,r*2)),nv,4.5);if(r>=0.5)arrow(g,uyX(R[0])+12,uyY(a[1]),uyX(R[0])+12,uyY(a[1]+b[1]*(r*2-1)),gd,4.5);}}
  if(p>=1){arrow(g,O[0],O[1],...P(R),ok,5);if(R[0]||R[1])txt(g,uyX(R[0]/2)-12,uyY(R[1]/2)-8,'R',{fill:ok,'font-size':'17'});}
  txt(g,uyX(a[0]/2)+(a[1]>=0?10:-10),uyY(a[1]/2)+(a[1]>=0?18:-8),'a',{fill:nv,'font-size':'17'});
  txt(g,uyX(b[0]/2)-12,uyY(b[1]/2)-8,'b',{fill:gd,'font-size':'17'});
  const ha=$('#uyHa'),hbb=$('#uyHb');ha.setAttribute('cx',uyX(a[0]));ha.setAttribute('cy',uyY(a[1]));hbb.setAttribute('cx',uyX(b[0]));hbb.setAttribute('cy',uyY(b[1]));
  const ad=['Uç uca: '+(UY.sw?'a, b\'nin ucuna':'b, a\'nın ucuna')+' kaydırıldı; R ilk başlangıçtan son uca.','Paralelkenar: a ve b aynı noktadan çizildi; R ortak başlangıçtan çıkan köşegen.','Bileşenler: x\'ler ayrı, y\'ler ayrı toplandı.'][UY.m];
  let h='<b>a</b> = '+vP(a)+' · <b>b</b> = '+vP(b)+'<br>R = ('+fmtN(a[0])+' + '+(b[0]<0?'('+fmtN(b[0])+')':fmtN(b[0]))+', '+fmtN(a[1])+' + '+(b[1]<0?'('+fmtN(b[1])+')':fmtN(b[1]))+') = <b>'+vP(R)+'</b><br>|R| = '+kokS(R[0],R[1])+' birim · '+uyYon(R[0],R[1])+'<br><span class="sm">'+ad+' Üç yöntemde de aynı R.</span>';
  $('#uyOut').innerHTML=h;$('#uySw').textContent=UY.sw?'Sıra: önce b, sonra a':'Sıra: önce a, sonra b';}
function uyLoop(ts){if(!UY.run)return;const dt=Math.min(0.05,Math.max(0,(ts-UY.last)/1000));UY.last=ts;UY.p=Math.min(1,UY.p+dt/1.4);uyDraw();if(UY.p>=1){uyStop();return;}UY.raf=requestAnimationFrame(uyLoop);}
function uyPlay(){uyStop();if(!motionOn()){UY.p=1;uyDraw();return;}UY.p=0;UY.run=true;$('#uyGo').textContent='⏸ Durdur';UY.last=performance.now();UY.raf=requestAnimationFrame(uyLoop);}
function uyInit(){k5seg($('#uyM'),['Uç uca','Paralelkenar','Bileşenler'],0,i=>{UY.m=i;uyPlay();});
  const svg=$('#uySvg');[['a','#uyHa'],['b','#uyHb']].forEach(([k,s])=>k5drag(svg,$(s),q=>{const nx=Math.max(-UYK,Math.min(UYK,Math.round((q.x-200)/UYC))),ny=Math.max(-UYK,Math.min(UYK,Math.round((200-q.y)/UYC)));
    const o=k==='a'?UY.b:UY.a;if(Math.abs(nx+o[0])>UYN||Math.abs(ny+o[1])>UYN)return;if(UY[k][0]===nx&&UY[k][1]===ny)return;uyStop();UY[k]=[nx,ny];UY.p=1;uyDraw();}));
  $('#uyGo').onclick=()=>{if(UY.run){uyStop();UY.p=1;uyDraw();return;}uyPlay();};
  $('#uySw').onclick=()=>{UY.sw=!UY.sw;if(UY.m!==0)$('#uyM button[data-i="0"]').click();else uyPlay();};
  $('#uyRs').onclick=()=>{uyStop();UY.a=UY0.a.slice();UY.b=UY0.b.slice();UY.sw=false;UY.p=1;$('#uyM button[data-i="0"]').click();uyStop();UY.p=1;uyDraw();};
  uyDraw();}

/* --- Vektör avı --- */
const VAC=20,VAN=9,vaX=x=>200+x*VAC,vaY=y=>200-y*VAC,VAa=[2,1],VAb=[-1,2];
const VAT=[[1,3],[5,0],[0,5],[2.5,0]];
let VA={t:0,p:2,run:false,raf:0,last:0,ok:[0,0,0,0]};
function vaStop(){VA.run=false;cancelAnimationFrame(VA.raf);$('#vaGo').textContent='▶ Kur';}
function vaDraw(){const m=+$('#vaM').value,n=+$('#vaN').value,p=VA.p;$('#vaMo').value=fmtN(m);$('#vaNo').value=fmtN(n);
  const svg=$('#vaSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),i2=css('--ink2');izgara(svg,vaX,vaY,VAN);
  const ma=[m*VAa[0],m*VAa[1]],nb=[n*VAb[0],n*VAb[1]],R=[ma[0]+nb[0],ma[1]+nb[1]],T=VAT[VA.t];
  arrow(svg,vaX(0),vaY(0),vaX(VAa[0]),vaY(VAa[1]),nv,2.5,'4 4',0.5);arrow(svg,vaX(0),vaY(0),vaX(VAb[0]),vaY(VAb[1]),gd,2.5,'4 4',0.5);
  svg.appendChild(el('circle',{cx:vaX(T[0]),cy:vaY(T[1]),r:10,fill:'none',stroke:bad,'stroke-width':3}));
  const q=Math.min(1,p),r=Math.max(0,Math.min(1,p-1));
  arrow(svg,vaX(0),vaY(0),vaX(ma[0]*q),vaY(ma[1]*q),nv,4.5);if(p>1)arrow(svg,vaX(ma[0]),vaY(ma[1]),vaX(ma[0]+nb[0]*r),vaY(ma[1]+nb[1]*r),gd,4.5);
  if(p>=2)arrow(svg,vaX(0),vaY(0),vaX(R[0]),vaY(R[1]),ok,3.5,'7 4');
  txt(svg,vaX(T[0])+(T[0]?0:34),vaY(T[1])+(T[1]>0?-16:30),'hedef',{fill:bad,'font-size':'14',stroke:css('--paper'),'stroke-width':'4','paint-order':'stroke'});
  const hit=Math.abs(R[0]-T[0])<1e-9&&Math.abs(R[1]-T[1])<1e-9;if(hit&&p>=2)VA.ok[VA.t]=1;
  let h='m·a = '+fmtN(m)+'·(2, 1) = '+vP(ma)+' · n·b = '+fmtN(n)+'·(−1, 2) = '+vP(nb)+'<br>R = m·a + n·b = <b>'+vP(R)+'</b> · hedef '+vP(T)+': '+(hit?'<b style="color:var(--ok)">✓ ulaştın</b>':'henüz değil')+'<br><span class="sm">Çözülen görev: '+VA.ok.reduce((s,x)=>s+x,0)+'/4</span>';
  $('#vaOut').innerHTML=h;}
function vaLoop(ts){if(!VA.run)return;const dt=Math.min(0.05,Math.max(0,(ts-VA.last)/1000));VA.last=ts;VA.p=Math.min(2,VA.p+dt/0.8);vaDraw();if(VA.p>=2){vaStop();return;}VA.raf=requestAnimationFrame(vaLoop);}
function vaInit(){k5seg($('#vaT'),['Görev 1','Görev 2','Görev 3','Görev 4'],0,i=>{VA.t=i;vaStop();VA.p=2;vaDraw();});
  ['#vaM','#vaN'].forEach(s=>$(s).addEventListener('input',()=>{vaStop();VA.p=2;vaDraw();}));
  $('#vaGo').onclick=()=>{if(VA.run){vaStop();VA.p=2;vaDraw();return;}if(!motionOn()){VA.p=2;vaDraw();return;}VA.p=0;VA.run=true;$('#vaGo').textContent='⏸ Durdur';VA.last=performance.now();VA.raf=requestAnimationFrame(vaLoop);};
  $('#vaRs').onclick=()=>{vaStop();$('#vaM').value=1;$('#vaN').value=0;VA.ok=[0,0,0,0];VA.p=2;$('#vaT button[data-i="0"]').click();};
  vaDraw();}

/* --- Dört temel kuvvet: kimlik kartı ayıklayıcı --- */
const KKF=['Kütle çekim','Elektromanyetik','Güçlü','Zayıf'];
const KKS=[['İki cisim ya da parçacık arasındaki karşılıklı bir etkileşimdir.',[1,1,1,1]],['Büyüklüğü ve yönü vardır; öbür kuvvetlerle vektör olarak toplanır.',[1,1,1,1]],['Temas gerektirmeden, aradaki boşluk üzerinden etki eder.',[1,1,1,1]],
 ['Kütlesi olan her cisme etki eder; yalnız çeker.',[1,0,0,0]],['Elektrik yüklü cisimler arasında etki eder; hem çeker hem iter.',[0,1,0,0]],['Çok uzaklara ulaşır.',[1,1,0,0]],
 ['Etkisi yalnız atom çekirdeği boyutunda görülür.',[0,0,1,1]],['Dört kuvvetin en güçlüsüdür; çekirdekteki proton ve nötronları bir arada tutar.',[0,0,1,0]],['Bir parçacığın türünü değiştirebilir (ör. nötronun protona dönüşmesi).',[0,0,0,1]]];
let KK={s:KKS.map(()=>[0,0,0,0]),chk:false,f:0};
function kkRows(){const box=$('#kkBox');box.innerHTML='';KKS.forEach((q,i)=>{const d=document.createElement('div');d.className='kkr';d.dataset.i=i;
  d.innerHTML='<p>'+(i+1)+') '+q[0]+'<span class="kkm"></span></p><div class="ctrl">'+KKF.map((f,j)=>'<button type="button" class="alt" data-kk="'+i+'-'+j+'" aria-pressed="false">'+f+'</button>').join('')+'<button type="button" class="alt" data-kh="'+i+'">Hepsi</button></div>';box.appendChild(d);});
  $$('[data-kk]').forEach(b=>b.onclick=()=>{const [i,j]=b.dataset.kk.split('-').map(Number);KK.s[i][j]=1-KK.s[i][j];KK.chk=false;kkDraw();});
  $$('[data-kh]').forEach(b=>b.onclick=()=>{const i=+b.dataset.kh,all=KK.s[i].every(x=>x);KK.s[i]=KK.s[i].map(()=>all?0:1);KK.chk=false;kkDraw();});}
function kkDraw(){KKS.forEach((q,i)=>{for(let j=0;j<4;j++){const b=$('[data-kk="'+i+'-'+j+'"]');const on=!!KK.s[i][j];b.className=on?'':'alt';b.setAttribute('aria-pressed',on);}
  const r=$('.kkr[data-i="'+i+'"]'),mk=r.querySelector('.kkm'),good=q[1].every((x,j)=>x===KK.s[i][j]);mk.className='kkm'+(KK.chk?(good?' ok':' no'):'');mk.textContent=KK.chk?(good?'✓':'✗'):'';
  const mine=KK.s[i].every(x=>x),any=KK.s[i].some(x=>x);r.classList.toggle('hid',(KK.f===1&&!mine)||(KK.f===2&&(mine||!any)));});
  let h='';if(KK.chk){const n=KKS.filter((q,i)=>q[1].every((x,j)=>x===KK.s[i][j])).length;h='Doğru: <b>'+n+'/'+KKS.length+'</b>.';
    if(n===KKS.length){h+=' Benzerlik (dördünde ortak): 1, 2, 3. Farklılık: 4–9 (neye etki ettiği, menzil, şiddet, çekip itme).';}
    else h+=' ✗ işaretli cümlelerde 3.5\'teki kimlik kartları tablosunun ilgili sütununa bak ve düzelt.';}
  else h='Seçimlerini yap, sonra "Kontrol et".';$('#kkOut').innerHTML=h;}
function kkInit(){kkRows();k5seg($('#kkF'),['Tümü','Benim benzerliklerim','Benim farklılıklarım'],0,i=>{KK.f=i;kkDraw();});
  $('#kkGo').onclick=()=>{KK.chk=true;kkDraw();};$('#kkRs').onclick=()=>{KK.s=KKS.map(()=>[0,0,0,0]);KK.chk=false;$('#kkF button[data-i="0"]').click();kkDraw();};kkDraw();}

function stopAll(){if(typeof UY!=='undefined'&&UY.run){uyStop();UY.p=1;uyDraw();}if(typeof VA!=='undefined'&&VA.run){vaStop();VA.p=2;vaDraw();}}
"""
# JS içindeki sabitler Python doğrulamalarıyla aynı olmalı
assert "const UY0={a:[5,2],b:[-2,3]};" in SIM and tuple(A0)==(5,2) and tuple(B0)==(-2,3)
assert "VAa=[2,1],VAb=[-1,2]" in SIM and "const VAT=[[1,3],[5,0],[0,5],[2.5,0]];" in SIM and [tuple(map(float,t)) for t in GOREV]==[(1,3),(5,0),(0,5),(2.5,0)]
assert 'id="vaM" min="-3" max="3" step="0.5" value="1"' in SEC and 'id="vaN" min="-3" max="3" step="0.5" value="0"' in SEC
assert all(max(abs(m),abs(n))<=3 and (2*m)==int(2*m) and (2*n)==int(2*n) for t in GOREV for m,n in va_coz(t))
assert "UYK=5" in SIM and all(max(abs(c) for c in v)<=5 for v in [A0,B0,(4,-1),(-1,3)]) and max(abs(c) for c in R0)<=8
# kimlik kartı ayıklayıcı: benzerlikler 1-3 (dördünde ortak), tam iki kuvvette doğru olanlar 6 ve 7
KKM=[[1,1,1,1],[1,1,1,1],[1,1,1,1],[1,0,0,0],[0,1,0,0],[1,1,0,0],[0,0,1,1],[0,0,1,0],[0,0,0,1]]
assert [i+1 for i,m in enumerate(KKM) if all(m)]==[1,2,3] and [i+1 for i,m in enumerate(KKM) if sum(m)==2]==[6,7]
assert SIM.count('[1,1,1,1]]')==3 and "[1,0,0,0]],['Elektrik" in SIM and "[0,1,0,0]],['Çok uzaklara ulaşır.',[1,1,0,0]]" in SIM and "[0,0,1,1]],['Dört" in SIM and "[0,0,1,0]],['Bir parçacığın" in SIM and "[0,0,0,1]]];" in SIM
assert 'requestAnimationFrame' in SIM and 'k5drag(' in SIM and 'k5seg(' in SIM and 'setInterval' not in SIM
assert not re.search(r'^(?:const|let|function)\s+(fmt|plain|el|css|go|tick|save|state|body|bar|h|S|KEY|TABS|grade|report|flush|shuf|makeQ|NS|MINI|QUIZ|\$|\$\$|motionOn)\b',SIM,re.M)
assert '—' not in SIM and not re.search(r'#[0-9a-fA-F]{3,6}\b',SIM)

OUT='fiz-h11.html'
build({'TITLE':'Fizik 9 · Hafta 11 · Kuvvet ve vektör pekiştirme','CRUMB':CRUMB,'SUBTITLE':'Kareli düzlemde dik bileşenlerle bileşke (trigonometrisiz), sayıyla çarpılmış vektörlerin toplanması ve dört temel kuvvetin benzerlik ve farkları','PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Tema 2 · Hafta 11 · FİZ.9.2.4, FİZ.9.2.5','KEY':'ah9-fiz-h11','PACKAGE':'Fizik 9 · Tema 2 · Hafta 11 · Kuvvet ve vektör pekiştirme (FİZ.9.2.4, FİZ.9.2.5)','PAKET':'fiz-h11','HAFTA':'11','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'uyInit();vaInit();kkInit();window.QUIZ=QUIZ;window.MINI=MINI;'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
