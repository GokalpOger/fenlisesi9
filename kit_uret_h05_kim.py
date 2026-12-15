import json
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# =====================================================================
# 1) Programatik doğrulama: dizilim → periyot / blok / grup
#    Aufbau (n + l) sırasıyla dizilim; Z 1-118 için "dizilim kuralı" ile
#    "tablo yerleşimi" (soy gaz sınırları) iki bağımsız yoldan karşılaştırılır.
# =====================================================================
SYM=['']+'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba'.split()
assert len(SYM)==57 and SYM[26]=='Fe' and SYM[36]=='Kr' and SYM[49]=='In' and SYM[53]=='I' and SYM[56]=='Ba'
ORDER=sorted([(n,l) for n in range(1,8) for l in range(4) if l<n and n+l<=8],key=lambda t:(t[0]+t[1],t[0]))
CAP=lambda l:2*(2*l+1)
assert ' '.join(f'{n}{"spdf"[l]}' for n,l in ORDER[:19])=='1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s 5f 6d 7p'
def mconf(Z):
    c={};left=Z
    for n,l in ORDER:
        if left<=0:break
        k=min(CAP(l),left);c[(n,l)]=k;left-=k
    assert left==0
    return c
# Deneysel istisnalar (grup hesabını değiştirmediklerini göstermek için)
EXC={24:{(4,0):1,(3,2):5},29:{(4,0):1,(3,2):10},41:{(5,0):1,(4,2):4},42:{(5,0):1,(4,2):5},44:{(5,0):1,(4,2):7},45:{(5,0):1,(4,2):8},46:{(5,0):0,(4,2):10},47:{(5,0):1,(4,2):10}}
def rconf(Z):
    c=dict(mconf(Z))
    if Z in EXC:c.update(EXC[Z])
    assert sum(c.values())==Z
    return c
def pos(Z):
    """(periyot, blok, grup): periyot = en büyük n, blok = son elektronun alt kabuğu, grup = s/p/d kuralı"""
    c=mconf(Z)
    P=max(n for (n,l),e in c.items() if e)
    last=[k for k in ORDER if c.get(k,0)][-1]
    b='spdf'[last[1]]
    if Z==2:return (1,'s',18)
    s=c.get((P,0),0)
    if b=='s':g=s
    elif b=='p':g=10+s+c.get((P,1),0)
    elif b=='d':g=s+c.get((P-1,2),0)
    else:g=None
    return (P,b,g)
NOBLE=[0,2,10,18,36,54,86,118]
def layout(Z):
    """Bağımsız yol: soy gaz sınırları + periyot uzunluğu → (periyot, grup ya da 'f')"""
    P=next(p for p in range(1,8) if Z<=NOBLE[p])
    i=Z-NOBLE[P-1];L=NOBLE[P]-NOBLE[P-1]
    if P==1:return (1,1 if i==1 else 18)
    if L==8:return (P,i if i<=2 else i+10)
    if L==18:return (P,i)
    if i<=2:return (P,i)
    if i<=16:return (P,'f')
    return (P,i-14)
for Z in range(1,119):
    P,b,g=pos(Z);lp,lg=layout(Z)
    assert P==lp,('periyot',Z)
    if lg=='f':assert b=='f',Z
    else:
        assert g==lg,('grup',Z,g,lg)
        assert b==('s' if (lg<=2 or Z==2) else 'p' if lg>=13 else 'd'),('blok',Z)
# f bloğu: 6. ve 7. periyotta 14'er element
assert [Z for Z in range(1,119) if pos(Z)[1]=='f']==list(range(57,71))+list(range(89,103))
# Periyot uzunlukları = 2, 8, 8, 18, 18, 32, 32 = 2n² (n = 1, 2, 2, 3, 3, 4, 4); alt kabuk kapasitelerinden de çıkar
PL=[NOBLE[i]-NOBLE[i-1] for i in range(1,8)]
assert PL==[2,8,8,18,18,32,32]==[2*k*k for k in (1,2,2,3,3,4,4)]
_per=[];_cur=0
for n,l in ORDER:
    if l==0 and _cur:_per.append(_cur);_cur=0
    _cur+=CAP(l)
_per.append(_cur);assert _per==PL
# İstisnalar grubu değiştirmez (Cr, Cu ve 5. periyottaki örnekler): grup = ns + (n−1)d gerçek dizilimle de aynı
for Z in EXC:
    P,b,g=pos(Z);c=rconf(Z)
    assert b=='d' and c.get((P,0),0)+c.get((P-1,2),0)==g,Z
def AB(g):return f'{g}A' if g<=2 else f'{g}B' if g<=7 else '8B' if g<=10 else '1B' if g==11 else '2B' if g==12 else f'{g-10}A'
assert [AB(g) for g in range(1,19)]==['1A','2A','3B','4B','5B','6B','7B','8B','8B','8B','1B','2B','3A','4A','5A','6A','7A','8A']
# Tablodaki yerden Z: önceki soy gazın Z'si + periyottaki sıra
def z_from(P,g):
    L=PL[P-1];base=NOBLE[P-1]
    i=(1 if g==1 else 2) if P==1 else (g if g<=2 else g-10) if L==8 else g
    Z=base+i;assert pos(Z)[0]==P and pos(Z)[2]==g;return Z
assert z_from(3,16)==16 and z_from(4,8)==26 and z_from(4,15)==33 and z_from(3,13)==13 and z_from(5,14)==50 and z_from(5,17)==53
# Aynı grupta bir alt periyot: 1-2. gruplarda Z + (bulunulan periyodun uzunluğu); 13-18. gruplarda Z + (alttaki periyodun uzunluğu)
def below(Z):
    P,b,g=pos(Z);Zb=z_from(P+1,g) if P>=1 else None;return Zb
assert below(11)==19==11+PL[2] and below(12)==20 and below(1)==3==1+PL[0]
assert below(13)==31==13+PL[3] and below(31)==49==31+PL[4] and below(6)==14==6+PL[2] and below(21)==39
# Dizilim yazımı (doldurma sırası, soy gaz kısaltmalı)
SUPD=str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')
sup=lambda n:str(n).translate(SUPD)
CORES=[(54,'[Xe]'),(36,'[Kr]'),(18,'[Ar]'),(10,'[Ne]'),(2,'[He]')]
def ionconf(Z,q=0):
    c=dict(rconf(Z))
    for _ in range(max(q,0)):
        k=max([k for k,e in c.items() if e]);c[k]-=1      # en büyük n, sonra en büyük l
    add=max(-q,0)
    for n,l in ORDER:
        if add==0:break
        k=min(CAP(l)-c.get((n,l),0),add);c[(n,l)]=c.get((n,l),0)+k;add-=k
    return c
def cstr(c,core=True):
    E=sum(c.values())
    if core:
        for cz,lab in CORES:
            mc=mconf(cz)
            if E>=cz and all(c.get(k,0)==v for k,v in mc.items()):
                rest=[k for k in ORDER if k not in mc and c.get(k,0)]
                return (lab+' '+' '.join(f'{n}{"spdf"[l]}{sup(c[(n,l)])}' for n,l in rest)).strip()
    return ' '.join(f'{n}{"spdf"[l]}{sup(c[(n,l)])}' for n,l in ORDER if c.get((n,l),0))
D=lambda Z,q=0,core=True:cstr(ionconf(Z,q),core)
# Metinde geçen dizilimler
for Z,s in {12:'[Ne] 3s²',13:'[Ne] 3s² 3p¹',14:'[Ne] 3s² 3p²',15:'[Ne] 3s² 3p³',16:'[Ne] 3s² 3p⁴',17:'[Ne] 3s² 3p⁵',19:'[Ar] 4s¹',20:'[Ar] 4s²',22:'[Ar] 4s² 3d²',23:'[Ar] 4s² 3d³',24:'[Ar] 4s¹ 3d⁵',25:'[Ar] 4s² 3d⁵',26:'[Ar] 4s² 3d⁶',27:'[Ar] 4s² 3d⁷',28:'[Ar] 4s² 3d⁸',29:'[Ar] 4s¹ 3d¹⁰',30:'[Ar] 4s² 3d¹⁰',31:'[Ar] 4s² 3d¹⁰ 4p¹',33:'[Ar] 4s² 3d¹⁰ 4p³',35:'[Ar] 4s² 3d¹⁰ 4p⁵',38:'[Kr] 5s²',49:'[Kr] 5s² 4d¹⁰ 5p¹',50:'[Kr] 5s² 4d¹⁰ 5p²',53:'[Kr] 5s² 4d¹⁰ 5p⁵',56:'[Xe] 6s²',5:'[He] 2s² 2p¹',6:'[He] 2s² 2p²'}.items():
    assert D(Z)==s,(Z,D(Z),s)
assert D(12,core=False)=='1s² 2s² 2p⁶ 3s²' and D(16,core=False)=='1s² 2s² 2p⁶ 3s² 3p⁴'
assert D(20,2)=='[Ar]' and D(15,-3)=='[Ar]' and D(26,3)=='[Ar] 3d⁵' and D(16,-2)=='[Ar]' and D(17,-1)=='[Ar]' and D(53,-1)=='[Xe]'
for Z,q in [(11,1),(12,2),(13,3),(7,-3),(8,-2),(9,-1)]:assert D(Z,q)=='[Ne]',(Z,q)
P_=lambda Z:pos(Z)
assert P_(26)==(4,'d',8) and P_(16)==(3,'p',16) and P_(13)==(3,'p',13) and P_(27)==(4,'d',9) and P_(15)==(3,'p',15)
assert P_(50)==(5,'p',14) and P_(38)==(5,'s',2) and P_(53)==(5,'p',17) and P_(56)==(6,'s',2) and P_(49)==(5,'p',13)
assert P_(25)==(4,'d',7) and P_(35)==(4,'p',17) and P_(22)==(4,'d',4) and P_(6)==(2,'p',14) and P_(14)==(3,'p',14) and P_(5)==(2,'p',13)
assert P_(19)==(4,'s',1) and P_(24)==(4,'d',6) and P_(29)==(4,'d',11) and P_(28)==(4,'d',10) and P_(30)==(4,'d',12) and P_(4)==(2,'s',2)
# 4. periyotta 3 eşleşmemiş elektronlu elementler (H4 köprüsü) ve yerleri
def unpaired(c):return sum((e if e<=2*l+1 else 2*(2*l+1)-e) for (n,l),e in c.items())
assert [Z for Z in range(19,37) if unpaired(rconf(Z))==3]==[23,27,33]
assert [AB(pos(Z)[2]) for Z in (23,27,33)]==['5B','8B','5A']
# Değerlik katmanında 4s¹ olan elementler (fen lisesi çözümlü): K, Cr, Cu → 1, 6, 11
assert [Z for Z in range(1,37) if rconf(Z).get((4,0),0)==1]==[19,24,29] and [pos(Z)[2] for Z in (19,24,29)]==[1,6,11]
# Grup deseni (Z ≤ 36): s → ns^g, d → ns² (n−1)d^(g−2) (Cr, Cu hariç), p → ns² np^(g−12) (He hariç)
for Z in range(1,37):
    P,b,g=pos(Z);c=rconf(Z)
    if Z in (2,24,29):continue
    if b=='s':assert c[(P,0)]==g
    elif b=='d':assert c[(P,0)]==2 and c[(P-1,2)]==g-2
    else:assert c[(P,0)]==2 and c[(P,1)]==g-12
POS=[None]+[list(pos(Z)) for Z in range(1,37)]
# Blok boyama hücreleri: [satır, sütun, Z (0 = gösterilmez), blok]
CELLS=[]
for P in range(1,8):
    for g in range(1,19):
        if P==1 and 1<g<18:continue
        if P in (2,3) and 2<g<13:continue
        if P in (6,7) and g==3:continue      # f bloğu bağlantı hücresi (*), boyanmaz
        Z=z_from(P,g) if P<=5 else (NOBLE[P-1]+g if g<=2 else NOBLE[P-1]+g+14)
        lp,lg=layout(Z);assert (lp,lg)==(P,g),(P,g,Z)
        CELLS.append([P,g,Z if Z<=36 else 0,pos(Z)[1]])
for r in (8,9):
    for k in range(14):CELLS.append([r,4+k,0,'f'])
assert len(CELLS)==116 and sum(1 for c in CELLS if c[3]=='f')==28 and sum(1 for c in CELLS if c[3]=='d')==38 and sum(1 for c in CELLS if c[3]=='p')==36 and sum(1 for c in CELLS if c[3]=='s')==14
JSPOS=J(POS);JSCELLS=J(CELLS)

# =====================================================================
# 2) Sekmeler
# =====================================================================
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Bir elementin tablodaki adresi nasıl hesaplanır?</h1>
  <p class="lead">Periyodik tablo duvarda asılı bir poster değil, bir haritadır: her elementin satırı (periyot) ve sütunu (grup) elektron diziliminden hesaplanabilir. Geçen hafta demir için [Ar] 4s² 3d⁶ yazdık. Bu kısa satır demirin 4. satırda, 8. sütunda olduğunu söylüyor. Nasıl? Peki tablo neden bu kadar tuhaf biçimli: solda iki yüksek sütun, sağda altı sütun, ortada çukur bir bölge ve altta ayrı duran iki satır?</p>
  <div class="card">
    <p><b>Üç adım:</b> Önce <b>periyot</b>: dizilimdeki en büyük katman numarası (n). Sonra <b>blok</b>: son elektronun girdiği alt kabuk (s, p, d, f); tablonun şeklini bloklar açıklar. Son olarak <b>grup</b>: değerlik elektronlarından hesaplanan sütun numarası; hem 1-18 hem A/B sistemiyle. Ardından yolu tersinden yürüyeceğiz: tablodaki yerden dizilime ve atom numarasına. Haftanın sonunda aynı gruptaki elementlerin neden "akraba" olduğunu ve soy gaz dizilimine benzerliği göreceğiz.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Kocaeli'deki bir elektronik atık geri dönüşüm tesisinde eski telefonların devre kartlarından bakır, kalay, altın ve indiyum gibi metaller geri kazanılır; tek bir telefonda 30'dan fazla element bulunur. Ekranın saydam iletken tabakasındaki indiyumun dizilimi [Kr] 5s² 4d¹⁰ 5p¹'dir. Bu elementi daha önce hiç görmemiş olsan bile yalnız bu satırdan onun 5. periyotta ve 13. grupta olduğunu bulabilir misin? 3. sekmenin sonunda bulabileceksin.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 1 · Etkileşim → Atomdan Periyodik Tabloya)</div>Periyot ve grup kavramlarını tanımlamak · elektron diziliminden elementin periyodunu (en büyük n) ve grubunu bulmak · elementleri son elektronun girdiği alt kabuğa göre s, p, d ve f bloklarına ayırmak ve blokların genişliğini alt kabuk kapasitesiyle ilişkilendirmek · grup numaralarını 1-18 ve A/B sistemleri arasında dönüştürmek · tablodaki yerden (periyot, grup) elektron dizilimini ve atom numarasını bulmak · aynı gruptaki elementlerin değerlik dizilimlerinin benzerliğini ve A grubu elementlerinin iyon oluştururken soy gaz dizilimine ulaşmasını açıklamak · fen lisesi derinliği: iyon diziliminden elementin yerini bulmak, Cr ve Cu istisnalarının grubu değiştirmediğini göstermek, atom numarası 36'dan büyük elementlerin yerini n + l kuralıyla bulmak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: doldurma sırası</b><p>Aufbau (n + l kuralı): 1s 2s 2p 3s 3p <b>4s 3d</b> 4p. Kapasiteler s 2, p 6, d 10, f 14. Kısa yazım: [He], [Ne], [Ar]. İstisnalar: ₂₄Cr [Ar] 4s¹ 3d⁵, ₂₉Cu [Ar] 4s¹ 3d¹⁰. Bu hafta bu dizilimler birer "adres" olacak.</p></div>
    <div class="card"><b>Geçen haftadan: değerlik elektronu</b><p>Baş grup elementlerinde değerlik elektronu = en büyük n'deki elektronlar: ₁₆S [Ne] 3s² 3p⁴ → 6; ₃₅Br'de 3d¹⁰ sayılmaz → 7. Geçiş elementlerinin (Sc-Zn) değerliğini bu hafta grup numarasıyla birlikte ele alıyoruz.</p></div>
    <div class="card"><b>2 hafta önceden: atom numarası ve iyon</b><p>Z = proton sayısı; elementin kimliğidir. Nötr atomda elektron = Z; iyonda elektron = Z − yük. Periyodik tabloda elementler Z'ye göre artan sırayla dizilir: soldan sağa, yukarıdan aşağıya. İyonun dizilimi değişir ama Z değişmez. Bu ayrım bu hafta çok önemli.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Matematik H1 ve geçen haftanın 2n² formülü: periyotlardaki element sayıları 2, 8, 8, 18, 18, 32, 32'dir ve hepsi 2n² biçimindedir (n = 1, 2, 2, 3, 3, 4, 4). Biyoloji H2 sınıflandırma: canlıları ortak özelliklere göre basamaklara ayırdığımız gibi, periyodik tablo da elementleri ortak dizilim özelliklerine göre sütunlara (gruplara) yerleştirir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Tablonun iskeleti: periyot ve grup</h3>
  <p>Periyodik tabloda elementler atom numarasına göre soldan sağa dizilir. Yatay satırlara <b>periyot</b> denir; 7 periyot vardır. Dikey sütunlara <b>grup</b> denir; 18 grup vardır. Her periyot yeni bir katmanın <b>s alt kabuğuyla başlar</b> ve (1. periyot dışında) o katmanın <b>p alt kabuğu dolunca biter</b>; periyodun son elementi bir soy gazdır.</p>
  <table>
    <tr><th>Periyot</th><th>Dolan alt kabuklar</th><th>Element sayısı</th><th>Z aralığı</th></tr>
    <tr><td>1</td><td>1s</td><td>2</td><td>1-2 (He ile biter)</td></tr>
    <tr><td>2</td><td>2s 2p</td><td>8</td><td>3-10 (Ne)</td></tr>
    <tr><td>3</td><td>3s 3p</td><td>8</td><td>11-18 (Ar)</td></tr>
    <tr><td>4</td><td>4s 3d 4p</td><td>18</td><td>19-36 (Kr)</td></tr>
    <tr><td>5</td><td>5s 4d 5p</td><td>18</td><td>37-54 (Xe)</td></tr>
    <tr><td>6</td><td>6s 4f 5d 6p</td><td>32</td><td>55-86 (Rn)</td></tr>
    <tr><td>7</td><td>7s 5f 6d 7p</td><td>32</td><td>87-118 (Og)</td></tr>
  </table>
  <div class="formula"><div class="m">Periyot numarası = temel hâl dizilimindeki en büyük n</div><div class="why">Her periyot yeni bir katmanın s alt kabuğuyla açılır. Bir elementte elektron bulunan en dış katman hangisiyse, o katmanın açtığı periyottadır.</div></div>
  <div class="box warn"><div class="t">Tuzak: d bloğunda periyodu 3 sanmak</div>₂₆Fe: [Ar] 4s² 3d⁶. Son elektron 3d'ye girdi diye "3. periyot" denmez: dizilimdeki en büyük n, 4s'nin n'si olan <b>4</b>'tür. 3d alt kabuğu 4s'den sonra, 4. periyotta dolar. Kısa yol: kısa yazımdaki soy gaz bir önceki periyodun son elementidir; [Ar] gördüysen element 4. periyottadır, [Ne] gördüysen 3. periyottadır.</div>

  <h3>3.2 Bloklar: tablonun şekli nereden geliyor?</h3>
  <p>Bir elementin <b>bloğu</b>, Aufbau sırasına göre son elektronunun girdiği alt kabuğun türüdür. Bir blokta kaç sütun olduğu, o alt kabuğun kaç elektron aldığına eşittir: s alt kabuğu 2 elektron alır → s bloğu 2 sütundur; p → 6 sütun; d → 10 sütun; f → 14 sütun. Tablonun "iki kule + çukur + altı sütun" şekli bu sayıların ta kendisidir.</p>
  <table>
    <tr><th>Blok</th><th>Sütun</th><th>Gruplar</th><th>Değerlik dizilimi</th><th>Örnek</th></tr>
    <tr><td><b>s</b></td><td>2</td><td>1, 2 (+ He)</td><td>ns¹ ya da ns²</td><td>₁₉K [Ar] 4s¹</td></tr>
    <tr><td><b>p</b></td><td>6</td><td>13-18</td><td>ns² np¹ … ns² np⁶</td><td>₁₇Cl [Ne] 3s² 3p⁵</td></tr>
    <tr><td><b>d</b></td><td>10</td><td>3-12</td><td>ns² (n−1)d¹ … ns² (n−1)d¹⁰</td><td>₂₆Fe [Ar] 4s² 3d⁶</td></tr>
    <tr><td><b>f</b></td><td>14</td><td>tablonun altındaki iki satır</td><td>ns² (n−2)f …</td><td>6. ve 7. periyotta</td></tr>
  </table>
  <div class="box warn"><div class="t">Helyum istisnası</div>₂He: 1s². Son elektronu s alt kabuğuna girdiği için <b>s bloğu</b> elementidir; "ns²" kuralına göre 2. grupta olması beklenirdi. Ama 1. katmanda p alt kabuğu yoktur; 1s² helyumun değerlik katmanını <b>tamamen doldurur</b>. Bu yüzden helyum, değerlik katmanı tam dolu olan diğer soy gazlarla birlikte <b>18. grupta</b> gösterilir. Blok ile grup arasındaki kuralın tek istisnası budur.</div>
  <div class="sim">
    <h3>Dizilim → tabloda ışık</h3>
    <div class="hint">Atom numarasını kaydır ya da tablodaki bir hücreye dokun. Dizilimde en büyük n'ye ait kısım <b>kalın</b>, son elektronun girdiği alt kabuk <span style="color:var(--gold)"><b>altın renkli</b></span> yazılır. Aşağıdaki üç adım periyodu, bloğu ve grubu hesaplar. Aynı periyot ve aynı gruptaki elementler koyu tonla vurgulanır. Z = 18 → 19 → 20 → 21 ve Z = 30 → 31 geçişlerine özellikle bak.</div>
    <div class="ctrl">
      <button class="alt" id="ptPrev" aria-label="Bir önceki element">◀</button>
      <label>Z <input type="range" id="ptZ" min="1" max="36" value="26"><output id="ptZo">26</output></label>
      <button class="alt" id="ptNext" aria-label="Bir sonraki element">▶</button>
    </div>
    <div class="svgwrap"><svg id="ptSvg" viewBox="0 0 640 240" role="img" aria-label="Periyodik tablonun ilk dört periyodu"></svg></div>
    <div class="readout" id="ptOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Tablodaki yerin, dizilimin üç bilgisinden hesaplandığını: en büyük n satırı, son alt kabuk bloğu, değerlik elektronları sütunu belirler. Z = 18'den 19'a geçince yeni bir periyot başlar (4s açılır); Z = 21'de d bloğu araya girer ve 4. periyot 18 elemente uzar. Cr (24) ve Cu (29) istisna dizilimlerine sahip olsa da grupları değişmez: s + d toplamı yine 6 ve 11'dir.</div>

  <h3>3.3 Grup numarası: 1-18 ve A/B sistemi</h3>
  <p>Grup numarası, değerlik elektronlarından bulunur. Günümüzde IUPAC'ın önerdiği <b>1-18 sistemi</b> kullanılır; Türkiye'deki ders kitaplarında ve sınavlarda eski <b>A/B sistemi</b> de yaygındır. A grupları (s ve p blokları) <b>baş grup</b>, B grupları (d bloğu) <b>geçiş elementleri</b> olarak adlandırılır.</p>
  <table>
    <tr><th>Blok</th><th>1-18 sisteminde grup</th><th>A/B sisteminde</th><th>Örnek</th></tr>
    <tr><td>s</td><td>ns elektron sayısı → 1 ya da 2</td><td>1A, 2A</td><td>₂₀Ca 4s² → 2 (2A)</td></tr>
    <tr><td>p</td><td>10 + (ns + np) → 13-18</td><td>(ns + np)A → 3A-8A</td><td>₁₇Cl 3s² 3p⁵ → 10 + 7 = 17 (7A)</td></tr>
    <tr><td>d</td><td>ns + (n−1)d → 3-12</td><td>3B-7B, <b>8B (8, 9, 10)</b>, 1B (11), 2B (12)</td><td>₂₆Fe 4s² 3d⁶ → 2 + 6 = 8 (8B)</td></tr>
    <tr><td>f</td><td colspan="2">9. sınıfta grup numarası verilmez; tablonun altındaki iki satırda gösterilir</td><td>—</td></tr>
  </table>
  <div class="formula"><div class="m">A grubunda: grup harfinin önündeki sayı = değerlik elektronu sayısı</div><div class="why">₁₇Cl: 7A ve 7 değerlik elektronu. Helyum bu eşitliğe uymaz (8A ama 2 elektron). B gruplarında harfin önündeki sayı yer bilgisi verir ama tek başına yetmez: Fe, Co ve Ni'nin üçü de 8B'dir.</div></div>
  <div class="box warn"><div class="t">Tuzak: "7" iki farklı sütundur</div>₂₅Mn [Ar] 4s² 3d⁵ → 2 + 5 = <b>7. grup (7B)</b>, d bloğu. ₃₅Br [Ar] 4s² 3d¹⁰ 4p⁵ → 10 + (2 + 5) = <b>17. grup (7A)</b>, p bloğu. Aynı biçimde ₃₀Zn 2B (12. grup), ₂₀Ca 2A (2. grup); ₂₂Ti 4B (4. grup), ₆C 4A (14. grup). A/B harfi bilgi taşır; 1-18 sistemi bu karışıklığı önler. Bir de 8B'ye dikkat: tek bir harf üç sütunu (8, 9, 10: Fe, Co, Ni) kapsar.</div>
  <div class="box def"><div class="t">Fen lisesi: istisnalar grubu değiştirmez</div>₂₄Cr [Ar] 4s¹ 3d⁵ → 1 + 5 = <b>6</b> (6B). Aufbau beklentisi [Ar] 4s² 3d⁴ olsaydı da 2 + 4 = 6 olurdu. ₂₉Cu [Ar] 4s¹ 3d¹⁰ → 1 + 10 = <b>11</b> (1B). Bir elektronun 4s'den 3d'ye kayması s + d toplamını değiştirmez; bu yüzden d bloğunda grup hesabı istisnalardan etkilenmez. Tuzak: Cu'nun 4s¹'ine bakıp "1A" demek.</div>
  <div class="sim">
    <h3>Grup numarası çevirici</h3>
    <div class="hint">Grup numarasını 1'den 18'e kaydır. Sütun tabloda vurgulanır; altta bu grubun A/B karşılığı, bloğu, değerlik dizilimi deseni ve 1-36 arasındaki üyeleri dizilimleriyle birlikte yazılır. 2 ile 12'yi, 4 ile 14'ü, 7 ile 17'yi karşılaştır; 8, 9 ve 10'da A/B adının değişmediğine dikkat et.</div>
    <div class="ctrl"><label>Grup <input type="range" id="gcG" min="1" max="18" value="8"><output id="gcGo">8</output></label></div>
    <div class="svgwrap"><svg id="gcSvg" viewBox="0 0 640 240" role="img" aria-label="Vurgulanan grup sütunu"></svg></div>
    <div class="readout" id="gcOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aynı gruptaki elementlerin değerlik dizilimlerinin aynı desende olduğunu (örneğin 17. grup: ns² np⁵) ve grup numarasının bu desenden hesaplandığını. A/B sistemindeki harf bloğu gösterir: A → s ya da p, B → d. 1-18 sisteminde her sütunun tek bir numarası vardır; A/B sisteminde 8B üç sütunu birden kapsar.</div>

  <h3>3.4 Tersine yol: tablodaki yerden dizilime</h3>
  <p>Periyot ve grup biliniyorsa dizilim yazılabilir: periyot en dış katmanın n'sini, grup değerlik dizilimini verir. Atom numarası için önceki periyodun soy gazına, elementin kendi periyodundaki sırasını eklemek yeter.</p>
  <ol class="steps">
    <li>3. periyot, 16. grup: n = 3; 16. grup p bloğudur ve 16 − 10 = 6 değerlik elektronu → 3s² 3p⁴ → [Ne] 3s² 3p⁴ → Z = 10 + 6 = <b>16</b> (S).</li>
    <li>4. periyot, 8. grup: n = 4; d bloğu, 4s² 3d⁶ → [Ar] 4s² 3d⁶ → Z = 18 + 8 = <b>26</b> (Fe).</li>
    <li>4. periyot, 15. grup: 4s² 3d¹⁰ 4p³ → Z = 18 + 15 = <b>33</b> (As). 3d¹⁰'u unutup 18 + 2 + 3 = 23 bulmak tipik hatadır: 23 vanadyumdur ve 5. grupta (5B) yer alır.</li>
  </ol>
  <div class="formula"><div class="m">Z = (önceki soy gazın Z'si) + (periyottaki sıra)</div><div class="why">4. ve 5. periyotta sıra = grup numarası (18 sütunun hepsi dolu). 2. ve 3. periyotta d bloğu yoktur: 1-2. gruplarda sıra = grup, 13-18. gruplarda sıra = grup − 10.</div></div>
  <div class="box warn"><div class="t">Fen lisesi: aynı grupta bir alt periyoda inmek</div>₁₃Al'nin hemen altındaki element ₂₁Sc değil, ₃₁Ga'dır: 4. periyotta 3d'nin 10 elementi araya girer, 13 + 18 = 31. Kural: 13-18. gruplarda alttaki periyodun uzunluğu eklenir (Al → Ga: + 18); 1-2. gruplarda bulunulan periyodun uzunluğu eklenir (₁₁Na → ₁₉K: + 8, ₁₉K → ₃₇Rb: + 18).</div>

  <h3>3.5 Aynı grup, benzer dizilim: soy gaz dizilimine benzerlik</h3>
  <p>Aynı gruptaki elementlerin değerlik dizilimleri aynı desendedir: ₉F 2s² 2p⁵, ₁₇Cl 3s² 3p⁵, ₃₅Br 4s² 4p⁵ (dolu 3d¹⁰ iç katmandadır). Kimyasal tepkimelerde alınıp verilen elektronlar değerlik elektronları olduğundan, aynı gruptaki elementler benzer tepkimeler verir. Periyodik tablonun "sütun" düzeninin kimyadaki değeri buradan gelir.</p>
  <p><b>Soy gaz dizilimi:</b> 18. grup elementlerinin değerlik katmanı tam doludur: ns² np⁶ (He için 1s²). A grubu elementleri iyon oluştururken çoğu kez <b>en yakın soy gazın dizilimine</b> ulaşacak kadar elektron verir ya da alır. Tablodaki yer, bu sayıyı doğrudan gösterir:</p>
  <table>
    <tr><th>Grup</th><th>Örnek atom</th><th>Soy gaza en kısa yol</th><th>İyon ve dizilimi</th></tr>
    <tr><td>1A</td><td>₁₁Na [Ne] 3s¹</td><td>1 e⁻ verir</td><td>Na⁺ [Ne]</td></tr>
    <tr><td>2A</td><td>₁₂Mg [Ne] 3s²</td><td>2 e⁻ verir</td><td>Mg²⁺ [Ne]</td></tr>
    <tr><td>3A</td><td>₁₃Al [Ne] 3s² 3p¹</td><td>3 e⁻ verir</td><td>Al³⁺ [Ne]</td></tr>
    <tr><td>5A</td><td>₇N [He] 2s² 2p³</td><td>3 e⁻ alır</td><td>N³⁻ [Ne]</td></tr>
    <tr><td>6A</td><td>₈O [He] 2s² 2p⁴</td><td>2 e⁻ alır</td><td>O²⁻ [Ne]</td></tr>
    <tr><td>7A</td><td>₉F [He] 2s² 2p⁵</td><td>1 e⁻ alır</td><td>F⁻ [Ne]</td></tr>
  </table>
  <p>Altı iyonun hepsi 10 elektronludur ve neonla izoelektroniktir. B grubu elementleri için bu basit kural geçerli değildir: Fe²⁺ [Ar] 3d⁶ ve Fe³⁺ [Ar] 3d⁵ soy gaz dizilimine sahip değildir (H4).</p>
  <div class="box warn"><div class="t">Tuzak: iyonun dizilimine bakıp yer bulmak</div>Ca²⁺ iyonunun dizilimi [Ar]'dir (1s² 2s² 2p⁶ 3s² 3p⁶). Buna bakıp "3. periyot, 18. grup" demek yanlıştır: periyodik tablo <b>atomların</b> tablosudur. Önce atom numarasını bul (elektron sayısı + yük = 18 + 2 = 20), sonra nötr atomun dizilimini yaz: ₂₀Ca [Ar] 4s² → <b>4. periyot, 2A</b>.</div>

  <h3>3.6 Fen lisesi derinliği: Z &gt; 36 ve f bloğu</h3>
  <p>n + l kuralı 4p'den sonra da işler: 5s (5) → 4d (6) → 5p (6) → 6s (6) → 4f (7) → 5d (7) → 6p (7) → 7s (7) → … Eşit n + l'de küçük n önce gelir. Bu sırayla 36'dan büyük atom numaralı elementlerin de yeri bulunur:</p>
  <table>
    <tr><th>Element</th><th>Dizilim</th><th>Periyot · blok · grup</th></tr>
    <tr><td>₃₈Sr</td><td>[Kr] 5s²</td><td>5 · s · 2 (2A)</td></tr>
    <tr><td>₅₀Sn</td><td>[Kr] 5s² 4d¹⁰ 5p²</td><td>5 · p · 10 + 4 = 14 (4A)</td></tr>
    <tr><td>₅₃I</td><td>[Kr] 5s² 4d¹⁰ 5p⁵</td><td>5 · p · 10 + 7 = 17 (7A)</td></tr>
    <tr><td>₅₆Ba</td><td>[Xe] 6s²</td><td>6 · s · 2 (2A)</td></tr>
  </table>
  <p><b>f bloğu:</b> 6. ve 7. periyotlarda 2. gruptan sonra 4f ve 5f alt kabukları dolar; bu 14'er element, tabloyu çok genişletmemek için tablonun altında iki ayrı satırda gösterilir (lantanitler ve aktinitler). Tablodaki yerleri 6. ve 7. periyotlardır; 9. sınıfta grup numaraları sorulmaz.</p>
  <p style="font-size:15px;color:var(--ink2)">Not: Hidrojen (1s¹) dizilimine göre 1. grubun başında gösterilir; ancak birçok özelliği bu grubun diğer elementlerine benzemez. Grup özellikleri ve elementlerin metal, ametal, yarımetal olarak sınıflandırılması gelecek haftanın konusudur.</p>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Kocaeli'nin paslanmaz çeliği: tablonun aynı mahallesinden dört element</h3>
    <p><b>Durum:</b> Kocaeli'deki otomotiv yan sanayisinde ve beyaz eşya fabrikalarında kullanılan paslanmaz çelik, demire krom, nikel ve az miktarda mangan katılarak üretilir. Tarifteki dört metal tabloda yan yanadır.</p>
    <p><b>Kavramla bağ:</b> Dördü de 4. periyodun d bloğundadır: dizilimleri [Ar] ile başlar, en büyük n = 4'tür ve son elektronları 3d'ye girer.</p>
    <p><b>Hesap:</b> ₂₄Cr [Ar] 4s¹ 3d⁵ → 1 + 5 = 6 (6B) · ₂₅Mn [Ar] 4s² 3d⁵ → 2 + 5 = 7 (7B) · ₂₆Fe [Ar] 4s² 3d⁶ → 2 + 6 = 8 (8B) · ₂₈Ni [Ar] 4s² 3d⁸ → 2 + 8 = 10 (8B). Fe ve Ni farklı sütunlarda (8 ve 10) olduğu hâlde ikisi de "8B" adını taşır. Çeliğe sertlik veren karbon ise başka bir bölgededir: ₆C [He] 2s² 2p² → 2. periyot, 14. grup (4A).</p>
    <p><b>Sonuç:</b> Paslanmaz çeliğin metal bileşenleri, en dış katmanları aynı (4s) olan ve yalnız iç 3d elektron sayısıyla farklılaşan komşu elementlerdir. Tablo, bir fabrikanın hammadde listesini bile "mahallelere" ayırır.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfakta iyotlu tuz: klorun yerini neden iyot alabiliyor?</h3>
    <p><b>Durum:</b> Sofra tuzu sodyum klorürdür (NaCl). Guatr hastalığını önlemek için Türkiye'de satılan sofra tuzlarına iyot eklenir; iyot tuza genellikle potasyum iyodür (KI) ya da potasyum iyodat biçiminde katılır.</p>
    <p><b>Kavramla bağ:</b> ₁₇Cl [Ne] 3s² 3p⁵ → 3. periyot, 10 + 7 = 17. grup (7A). ₅₃I [Kr] 5s² 4d¹⁰ 5p⁵ → 5. periyot, 17. grup (7A). İkisinin değerlik dizilimi aynı desendedir: ns² np⁵.</p>
    <p><b>Hesap:</b> Yer kontrolü: Z = 36 (Kr) + 17 = 53 ✓. İkisi de bir elektron alarak soy gaz dizilimine ulaşır: Cl⁻ [Ar] (18 e), I⁻ [Xe] (54 e). Sodyum ise ₁₁Na [Ne] 3s¹ → 3. periyot, 1A; bir elektron vererek Na⁺ [Ne] olur. KI'deki potasyum da 1A grubundadır (₁₉K [Ar] 4s¹).</p>
    <p><b>Sonuç:</b> NaCl ile KI aynı "1A + 7A" kalıbındadır, çünkü aynı gruptaki elementler aynı değerlik dizilimine ve aynı iyon yüküne sahiptir. Tablonun sütunları mutfaktaki formülleri bile önceden söyler.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Telefonun yongası: silisyumun iki yanındaki komşular</h3>
    <p><b>Durum:</b> Telefon işlemcileri saflaştırılmış silisyum üzerine kurulur. Silisyumun elektriksel davranışını ayarlamak için içine çok az miktarda fosfor ya da bor katılır (katkılama). Telefonun anten yükselteçlerinde ise galyum arsenür (GaAs) yongaları kullanılır.</p>
    <p><b>Kavramla bağ:</b> ₁₄Si [Ne] 3s² 3p² → 3. periyot, 14. grup (4A): 4 değerlik elektronu. ₁₅P [Ne] 3s² 3p³ → 15. grup (5A): Si'den bir fazla. ₅B [He] 2s² 2p¹ → 2. periyot, 13. grup (3A): Si'den bir eksik.</p>
    <p><b>Analiz:</b> Silisyum kristalinde her atom komşularıyla 4 değerlik elektronunu paylaşır. Araya giren bir P atomu bir elektron fazlası, bir B atomu bir elektron eksiği getirir; yonganın iletkenliği bu fazlalık ve eksiklikle ayarlanır. GaAs'te ₃₁Ga [Ar] 4s² 3d¹⁰ 4p¹ (13. grup, 3 değerlik e) ile ₃₃As [Ar] 4s² 3d¹⁰ 4p³ (15. grup, 5 değerlik e) bir araya gelir: ortalama (3 + 5) / 2 = 4, yani silisyumun grubundaki gibi atom başına 4 değerlik elektronu.</p>
    <p><b>Sonuç:</b> Yonga mühendisleri tablonun 13, 14 ve 15. gruplarını bir "ayar düğmesi" gibi kullanır; seçimi belirleyen, gruptan okunan değerlik elektronu sayısıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Bisiklet kadrosu: karbon fiber mi, titanyum mu? İkisi de "4. grup" mu?</h3>
    <p><b>Durum:</b> Yarış bisikletlerinin kadroları alüminyum alaşımı, titanyum alaşımı ya da karbon fiberden yapılır. Bir bisiklet forumunda "titanyum ve karbon aynı gruptadır, ikisi de 4" yazılmıştır.</p>
    <p><b>Kavramla bağ:</b> ₂₂Ti [Ar] 4s² 3d² → 4. periyot, d bloğu, 2 + 2 = 4. grup (<b>4B</b>). ₆C [He] 2s² 2p² → 2. periyot, p bloğu, 10 + 4 = 14. grup (<b>4A</b>). ₁₃Al [Ne] 3s² 3p¹ → 3. periyot, p bloğu, 13. grup (3A).</p>
    <p><b>Analiz:</b> Ti ve C'nin A/B adlarında aynı rakam (4) vardır, ama 1-18 sisteminde 4 ile 14 farklı sütunlardır. Değerlik dizilimleri de farklı desendedir: 4s² 3d² ile 2s² 2p². Forumdaki iddia, A/B harfini görmezden gelmekten doğan tipik bir hatadır. Aynı grupta olmak için desen aynı olmalıdır: karbonun grup arkadaşı ₁₄Si'dir (3s² 3p²).</p>
    <p><b>Sonuç:</b> "Aynı rakam" aynı grup demek değildir. Grup adını yazarken ya 1-18 sistemini kullan ya da A/B harfini mutlaka ekle.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Blok boyama</h3>
    <div class="hint">Önce bir renk (s, p, d ya da f) seç, sonra hücrelere dokunarak boya. Üstteki grup numarasına dokunursan o sütunun tamamı, alttaki iki satırın yanındaki yıldıza dokunursan o satırın tamamı boyanır. "Kontrol et" kaç hücrenin doğru olduğunu ve ilk hatanın nedenini söyler. İpucu: blok, son elektronun girdiği alt kabuktur; bir bloğun genişliği o alt kabuğun elektron kapasitesidir. Helyuma dikkat!</div>
    <div class="ctrl" id="bbPal"></div>
    <div class="svgwrap"><svg id="bbSvg" viewBox="0 0 640 372" role="img" aria-label="Boyanacak boş periyodik tablo"></svg></div>
    <div class="ctrl"><button id="bbCheck">Kontrol et</button><button class="alt" id="bbShow">Çözümü göster</button><button class="alt" id="bbClear">Temizle</button></div>
    <div class="readout" id="bbOut" style="display:block">Bir renk seç ve boyamaya başla.</div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Tablonun şeklinin rastgele olmadığını: s bloğu 2, p bloğu 6, d bloğu 10, f bloğu 14 sütundur, çünkü bu alt kabuklar sırasıyla 2, 6, 10 ve 14 elektron alır. d bloğu 4. periyotta başlar (3d, 4s'den sonra dolar), f bloğu 6. periyotta (4f, 6s'den sonra). Helyum 18. sütunda dursa da s bloğu elementidir: grup ve blok her zaman aynı bilgiyi vermez.</div>
  <div class="sim">
    <h3>Bu elementi tanı</h3>
    <div class="hint">Her turda bir ipucu gelir: bir dizilim, bir iyonun dizilimi ya da tablodaki bir yer (periyot, grup, blok). Dört aday arasından elementi seç. Yanlış seçeneklerin her biri tipik bir hatadır; geri bildirim hangi hata olduğunu söyler ve doğru elementi tabloda gösterir. 10 tur.</div>
    <div id="tngame"></div>
    <div class="svgwrap"><svg id="tnSvg" viewBox="0 0 640 240" role="img" aria-label="Cevabın tablodaki yeri"></svg></div>
    <div class="ctrl"><button id="tnReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aynı bilgiye üç farklı kapıdan ulaşılabildiğini: dizilimden yere, yerden dizilime, iyondan atoma. İyon ipuçlarında önce atom numarası bulunur (elektron sayısı + yük); tablo atomların tablosudur. Grup ipuçlarında A/B harfi ve 8B'nin üç sütun olduğu akılda tutulmalıdır.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) "Dizilim → tabloda ışık" ile Z = 11, 19 ve 37'nin (37 tabloda yok; hesapla!) aynı grupta olduğunu doğrula: aradaki farklar neden 8 ve 18? &nbsp; 2) "Grup numarası çevirici"de 3. grubu seç: 1-36 arasında neden yalnız bir üyesi var? 13. grupta neden üç üye var? &nbsp; 3) Blok boyamada 18. sütunun tamamını p ile boya ve kontrol et: hangi hücre hatalı çıkıyor, neden?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · ₁₆S atomunun periyodu, bloğu ve grubu (1-18 ve A/B)</h3>
    <ol class="steps">
      <li>Dizilim: 1s² 2s² 2p⁶ 3s² 3p⁴ (2 + 2 + 6 + 2 + 4 = 16 ✓); kısa yazım [Ne] 3s² 3p⁴.<div class="why">Önce dizilim: yer bilgisinin tamamı dizilimin içindedir.</div></li>
      <li>En büyük n = 3 → <b>3. periyot</b>. Son elektron 3p'ye girdi → <b>p bloğu</b>.<div class="why">Periyot en dış katmandan, blok son doldurulan alt kabuktan okunur.</div></li>
      <li>Grup = 10 + (3s + 3p) = 10 + (2 + 4) = <b>16</b> → A/B sisteminde <b>6A</b>; değerlik elektronu 6.<div class="why">p bloğu 13. sütundan başlar; önündeki 1-2 (s) ve 3-12 (d) sütunları için 10 eklenir. A grubunda harfin önündeki sayı değerlik elektronu sayısıdır.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · 3. periyot, 13. grupta bulunan elementin dizilimi ve atom numarası</h3>
    <ol class="steps">
      <li>3. periyot → en dış katman n = 3; iç kısım [Ne].<div class="why">3. periyodun önündeki soy gaz neondur (2. periyodun sonu).</div></li>
      <li>13. grup → p bloğu, değerlik elektronu 13 − 10 = 3 → 3s² 3p¹.<div class="why">p bloğunda değerlik dizilimi ns² np^(grup − 12): 13. grup → np¹.</div></li>
      <li>Dizilim [Ne] 3s² 3p¹ → Z = 10 + 3 = <b>13</b> (alüminyum). Kontrol: periyottaki sıra = 13 − 10 = 3 ✓.<div class="why">2. ve 3. periyotta d bloğu olmadığı için 13. grup, periyodun 3. elementidir.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · ₂₇Co atomunun yeri; Fe, Co ve Ni neden aynı "8B" adını taşır?</h3>
    <ol class="steps">
      <li>₂₇Co: [Ar] 4s² 3d⁷. En büyük n = 4 → <b>4. periyot</b>; son elektron 3d'ye girdi → <b>d bloğu</b>.<div class="why">3d'nin n'si 3 olsa da elementte 4s elektronları vardır; periyodu 4s belirler.</div></li>
      <li>Grup = 4s + 3d = 2 + 7 = <b>9</b> → A/B sisteminde <b>8B</b>.<div class="why">d bloğunda grup = ns + (n−1)d; Cr ve Cu istisnalarında bile bu toplam değişmez.</div></li>
      <li>Fe (2 + 6 = 8), Co (9) ve Ni (2 + 8 = 10) üç ayrı sütundur ama eski sistemde üçüne birden 8B denir; bu yüzden "8B" bir elementin sütununu tek başına belirlemez.<div class="why">A/B sistemi, 1-18 sistemindeki 8, 9 ve 10. sütunları tek bir başlık altında toplar.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Y³⁻ iyonunun dizilimi 1s² 2s² 2p⁶ 3s² 3p⁶'dır. Y elementinin tablodaki yeri neresidir?</h3>
    <ol class="steps">
      <li>İyonda 18 elektron var. Yük −3 → atom 3 elektron almış → Z = 18 − 3 = <b>15</b>.<div class="why">Anyonun elektron sayısı Z'den fazladır: e = Z + 3. Tablo atomların tablosudur; önce Z bulunur.</div></li>
      <li>Nötr atom: ₁₅P [Ne] 3s² 3p³ → <b>3. periyot, p bloğu</b>, grup 10 + (2 + 3) = <b>15 (5A)</b>.<div class="why">İyonun diziliminden (3p⁶) okunursa "18. grup" gibi yanlış bir sonuç çıkar.</div></li>
      <li>Kontrol: 5A grubundaki bir atom 3 elektron alarak en yakın soy gazın (Ar) dizilimine ulaşır ✓.<div class="why">A gruplarında "soy gaza en kısa yol" grup numarasından okunur: 5A → 8 − 5 = 3 elektron alır.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · ₅₀Sn (lehimdeki kalay) ve ₃₈Sr atomlarının yerleri</h3>
    <ol class="steps">
      <li>Doldurma sırası Kr'den (36) sonra: 5s (n + l = 5) → 4d (6) → 5p (6). Eşit n + l'de küçük n önce: 4d, 5p'den önce dolar.<div class="why">1-36 için öğrendiğin n + l kuralı değişmez; yalnız sıra uzar.</div></li>
      <li>₅₀Sn: 14 elektron daha → 5s² 4d¹⁰ 5p² → [Kr] 5s² 4d¹⁰ 5p². En büyük n = 5 → <b>5. periyot</b>; son elektron 5p → <b>p bloğu</b>; grup 10 + (2 + 2) = <b>14 (4A)</b>. Kontrol: Z = 36 + 14 = 50 ✓.<div class="why">5. periyot 4. periyot gibi 18 elementliktir; sıra = grup numarası.</div></li>
      <li>₃₈Sr: [Kr] 5s² → <b>5. periyot, s bloğu, 2. grup (2A)</b>. Kalayın grup arkadaşları C, Si ve Ge'dir; stronsiyumunkiler Mg ve Ca'dır.<div class="why">Aynı grup = aynı değerlik deseni: Sn 5s² 5p² ↔ Si 3s² 3p²; Sr 5s² ↔ Ca 4s².</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · 1-36 arasında değerlik katmanında 4s¹ bulunan üç element ve grupları</h3>
    <ol class="steps">
      <li>Aufbau'ya göre 4s¹ yalnız ₁₉K'de görülür: [Ar] 4s¹. Ama iki istisna daha var: ₂₄Cr [Ar] 4s¹ 3d⁵ ve ₂₉Cu [Ar] 4s¹ 3d¹⁰.<div class="why">Geçen haftanın istisnaları: bir 4s elektronu 3d'ye geçerek yarı dolu ya da tam dolu d alt kabuğu oluşturur.</div></li>
      <li>K: s bloğu → grup = 4s = <b>1 (1A)</b>. Cr: d bloğu → 1 + 5 = <b>6 (6B)</b>. Cu: d bloğu → 1 + 10 = <b>11 (1B)</b>.<div class="why">Grubu bulmak için önce bloğa bakılır; aynı 4s¹ farklı bloklarda farklı grup verir.</div></li>
      <li>Üçü de 4. periyottadır, ama yalnız K 1A'dadır. Cu'nun 4s¹'ine bakıp "1A" demek tipik hatadır; Cu'nun A/B adı 1B'dir.<div class="why">Grup, yalnız en dış alt kabuktan değil, değerlik elektronlarının tamamından (s + d) hesaplanır.</div></li>
    </ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Periyot</b>Periyot = temel hâl dizilimindeki en büyük n. Her periyot ns ile başlar, np⁶ (soy gaz) ile biter. Uzunluklar 2, 8, 8, 18, 18, 32, 32. [Ar] ile başlayan kısa yazım → 4. periyot.</div>
    <div class="card"><b>Blok</b>Blok = son elektronun girdiği alt kabuk. s 2 sütun, p 6, d 10, f 14 (alt kabuk kapasitesi). d bloğu 4. periyotta, f bloğu 6. periyotta başlar. He: s bloğu ama 18. grup.</div>
    <div class="card"><b>Grup: 1-18 ↔ A/B</b>s: grup = ns (1A, 2A). p: 10 + (ns + np) (3A-8A). d: ns + (n−1)d (3B-7B, 8B = 8, 9, 10; 1B = 11; 2B = 12). Cr ve Cu istisnaları grubu değiştirmez (6, 11).</div>
    <div class="card"><b>Tersine yol ve soy gaz</b>Z = önceki soy gaz + periyottaki sıra (4. periyot 15. grup → 33). İyondan yer: önce Z (e + yük), sonra atomun dizilimi. A grubu iyonları soy gaz dizilimindedir: Na⁺, Mg²⁺, O²⁻, F⁻ → [Ne].</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>d bloğunda periyodu son alt kabuğun n'sinden okumak: Fe [Ar] 4s² 3d⁶ 3. periyot değil, 4. periyottur (en büyük n = 4).</li>
    <li>d bloğunda grubu yalnız d ya da yalnız s elektronlarıyla hesaplamak: Fe için 6 ya da 2 değil, 2 + 6 = 8; Cu'nun 4s¹'ine bakıp 1A demek (doğrusu 11. grup, 1B).</li>
    <li>A/B harfini karıştırmak: Zn 2B (12. grup) ile Ca 2A (2. grup), Ti 4B ile C 4A aynı grup değildir; 8B'nin üç sütun (8, 9, 10) olduğunu unutmak.</li>
    <li>İyonun diziliminden yer bulmak: Ca²⁺ [Ar] diye "3. periyot, 8A" demek; önce Z = 18 + 2 = 20 bulunur, Ca 4. periyot 2A'dadır.</li>
    <li>Tersine yolda 3d¹⁰'u ya da periyot uzunluğunu unutmak: 4. periyot 15. grup Z = 23 değil 33; Al'nin altındaki element Sc (21) değil Ga'dır (31). Helyumu 2A'ya yerleştirmek de bu ailedendir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Hafta 6: <b>periyodik tablonun gelişimi ve düzeni</b>. Bu hafta tablodaki yeri dizilimden hesapladık; gelecek hafta tablonun tarihine bakacağız: Mendeleyev elementleri neye göre sıraladı ve henüz bulunmamış elementlerin yerini nasıl boş bıraktı, Moseley sıralama ölçütünü neden değiştirdi? Ardından elementleri metal, ametal ve yarımetal olarak ayıracak, 1A, 2A, 7A ve 8A gruplarının (alkali metaller, toprak alkali metaller, halojenler, soy gazlar) ortak özelliklerini inceleyeceğiz. Hazırlık: "Dizilim → tabloda ışık" ile 1A, 2A, 7A ve 8A gruplarının 1-36 arasındaki üyelerini listele ve her grubun değerlik dizilimi desenini yaz.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# =====================================================================
# 3) Hatırlatma ve test
# =====================================================================
MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> ₁₉K atomunun 19. elektronu temel hâlde hangi alt kabuğa yerleşir?',"o":['4s','3d','4p','3p'],"a":0,"e":'n + l kuralı: 4s için 4 + 0 = 4, 3d için 3 + 2 = 5 → önce 4s dolar. 3p, argonda (18 e) zaten doludur; 4p, 3d\'den de sonra gelir. Bu hafta: 4s açıldığı için potasyum yeni bir periyodun (4. periyot) ilk elementidir.'},
 {"s":'<span class="tag">2 hafta önce</span> X³⁻ iyonunda 18 elektron ve 16 nötron vardır. X atomunun kütle numarası kaçtır?',"o":['31','34','37','15'],"a":0,"e":'Anyon 3 elektron almış: p = Z = 18 − 3 = 15. Kütle numarası A = p + n = 15 + 16 = 31 (X = fosfor). 34 elektronla nötronu toplamaktır; 37 yükü ters yönde eklemektir (18 + 3 + 16); 15 atom numarasıdır.'},
 {"s":'<span class="tag">4 hafta önce</span> Bir araştırmacı telefon ekranı camındaki ve pil elektrotlarındaki karbon dışı bileşiklerin (metal oksitler, tuzlar) yapısını inceliyor. Bu çalışma en çok hangi alt disipline girer?',"o":['Anorganik kimya','Organik kimya','Biyokimya','Polimer kimyası'],"a":0,"e":'Metaller, mineraller, tuzlar ve karbon dışı bileşikler anorganik kimyanın alanıdır (cam, çimento, katalizör, pil malzemesi). Organik kimya karbon bileşiklerini, biyokimya canlılardaki tepkimeleri, polimer kimyası uzun zincirli molekülleri inceler.'}]

QUIZ_L=[
 # --- temel (4) ---
 {"s":'₁₂Mg atomunun elektron dizilimi 1s² 2s² 2p⁶ 3s²\'dir. Magnezyumun periyodik tablodaki yeri hangisidir?',"o":['3. periyot, 2A grubu','2. periyot, 2A grubu','3. periyot, 2B grubu','2. periyot, 8A grubu'],"a":0,"e":'En büyük n = 3 → 3. periyot; son elektron 3s\'ye girdi → s bloğu; grup = 3s elektron sayısı = 2 → 2A. 2B, 12. grubun (d bloğu) adıdır; 2p⁶\'ya bakıp 8A ya da 2. periyot demek dizilimin dış katmanını gözden kaçırmaktır.'},
 {"s":'Elektron dizilimi 1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d⁵ olan element hangi bloktadır?',"o":['d bloğu','s bloğu','p bloğu','f bloğu'],"a":0,"e":'Blok, son elektronun girdiği alt kabuktur: doldurma sırasında en son 3d dolmaktadır → d bloğu (₂₅Mn). 4s² en büyük n\'ye aittir ve periyodu (4) verir, bloğu değil; 3p⁶ iç katmandadır.'},
 {"s":'Bir elementin periyot numarası, temel hâldeki elektron diziliminde hangisine eşittir?',"o":['En büyük baş kuantum sayısına (n)','Değerlik elektronu sayısına','Dolu alt kabukların sayısına','Son alt kabuktaki elektron sayısına'],"a":0,"e":'Her periyot yeni bir katmanın s alt kabuğuyla başlar; elementte elektron bulunan en dış katmanın n\'si periyottur. Değerlik elektronu sayısı (A gruplarında) grubu verir; alt kabuk sayısı ya da son alt kabuktaki elektron sayısı yer bilgisi vermez.'},
 {"s":'A/B sisteminde <b>8B</b> olarak adlandırılan grup, 1-18 sisteminde hangi grupları kapsar?',"o":['8, 9 ve 10. grupları','Yalnız 8. grubu','Yalnız 18. grubu','16, 17 ve 18. grupları'],"a":0,"e":'d bloğunda ns + (n−1)d toplamı 8, 9 ve 10 olan üç sütun (Fe, Co, Ni sütunları) eski sistemde tek başlık altında 8B olarak toplanır. 18. grup 8A\'dır (soy gazlar).'},
 # --- orta (5) ---
 {"s":'₂₆Fe atomunun dizilimi [Ar] 4s² 3d⁶\'dır. Demirin periyodik tablodaki yeri hangisidir?',"o":['4. periyot, 8. grup (8B)','4. periyot, 6. grup (6B)','3. periyot, 8. grup (8B)','4. periyot, 2. grup (2A)'],"a":0,"e":'En büyük n = 4 → 4. periyot; son elektron 3d → d bloğu; grup = 4s + 3d = 2 + 6 = 8 → 8B. 6B yalnız d elektronlarını saymaktır; 2A yalnız 4s\'yi saymaktır; 3. periyot 3d\'nin n\'sine bakmaktır.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Telefon işlemcileri, saflaştırılmış silisyumdan (₁₄Si) üretilen yongalar üzerine kurulur.<br>Silisyumun periyodik tablodaki yeri hangisidir?',"o":['3. periyot, 14. grup (4A)','3. periyot, 2. grup (2A)','3. periyot, 4. grup (4B)','4. periyot, 14. grup (4A)'],"a":0,"e":'₁₄Si: [Ne] 3s² 3p² → n = 3 → 3. periyot; son elektron 3p → p bloğu; grup = 10 + (2 + 2) = 14 → 4A. 2A yalnız 3p\'deki 2 elektrona bakmaktır; 4B, A/B harfini karıştırmaktır (4B = 4. grup, d bloğu); 4. periyot değerlik sayısını periyotla karıştırmaktır.'},
 {"s":'X²⁺ iyonunun elektron dizilimi 1s² 2s² 2p⁶ 3s² 3p⁶\'dır. X elementinin periyodik tablodaki yeri hangisidir?',"o":['4. periyot, 2A grubu','3. periyot, 8A grubu','3. periyot, 6A grubu','4. periyot, 8A grubu'],"a":0,"e":'İyonda 18 elektron var; X²⁺ iki elektron vermiş → Z = 18 + 2 = 20 (Ca). Nötr Ca: [Ar] 4s² → 4. periyot, 2A. "3. periyot 8A" iyonun dizilimini atomunki sanmaktır (bu Ar\'nin yeri); 6A, yükü ters yönde kullanıp Z = 16 bulmaktır.'},
 {"s":'4. periyot, 15. grupta (5A) bulunan elementin değerlik katmanı dizilimi ve değerlik elektronu sayısı hangisidir?',"o":['4s² 4p³; 5','4s² 3d³; 5','4s² 4p³; 3','4s² 3d¹⁰ 4p³; 15'],"a":0,"e":'15. grup p bloğudur: ns² np³ → 4s² 4p³ (₃₃As: [Ar] 4s² 3d¹⁰ 4p³). Değerlik elektronu en dış katmandaki (n = 4) elektronlardır: 2 + 3 = 5; A/B adındaki 5 de bunu söyler. 3d¹⁰ tam dolu bir iç alt kabuktur, değerliğe katılmaz. 4s² 3d³, 5. grubun (5B, ₂₃V) dizilimidir; 3 yalnız p elektronlarını saymaktır; 15 grup numarasıdır, elektron sayısı değil.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Deprem çantasındaki el feneri pillerinin eksi kutbunda çinko (₃₀Zn) kullanılır. Çinkonun dizilimi [Ar] 4s² 3d¹⁰\'dur.<br>Çinkonun periyodik tablodaki yeri hangisidir?',"o":['4. periyot, 12. grup (2B)','4. periyot, 2. grup (2A)','4. periyot, 10. grup (8B)','3. periyot, 12. grup (2B)'],"a":0,"e":'En büyük n = 4; son elektron 3d → d bloğu; grup = 2 + 10 = 12 → 2B. 2A yalnız 4s²\'ye bakmaktır; 10. grup yalnız 3d¹⁰\'u saymaktır; 3. periyot 3d\'nin n\'sine bakmaktır.'},
 # --- fen lisesi (3) ---
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Telefon ekranlarındaki saydam iletken tabakada indiyum (₄₉In) kullanılır. İndiyumun dizilimi [Kr] 5s² 4d¹⁰ 5p¹\'dir.<br>İndiyumun periyodik tablodaki yeri hangisidir?',"o":['5. periyot, 13. grup (3A)','5. periyot, 1. grup (1A)','4. periyot, 13. grup (3A)','5. periyot, 3. grup (3B)'],"a":0,"e":'En büyük n = 5 → 5. periyot; son elektron 5p → p bloğu; grup = 10 + (2 + 1) = 13 → 3A. Kontrol: Z = 36 + 13 = 49 ✓. 1A yalnız 5p¹\'e bakmaktır; 4. periyot 4d\'nin n\'sine bakmaktır; 3B, A/B harfini karıştırmaktır.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Kocaeli\'deki kablo fabrikalarında iletken olarak bakır (₂₉Cu) kullanılır. Spektroskopik ölçümler bakırın dizilimini [Ar] 4s¹ 3d¹⁰ olarak verir.<br>Bakırın periyodik tablodaki yeri hangisidir?',"o":['4. periyot, 11. grup (1B)','4. periyot, 1. grup (1A)','4. periyot, 10. grup (8B)','3. periyot, 11. grup (1B)'],"a":0,"e":'Son elektron 3d\'de → d bloğu; grup = 4s + 3d = 1 + 10 = 11 → 1B. İstisna grubu değiştirmez: Aufbau beklentisi 4s² 3d⁹ de 2 + 9 = 11 verir. 1A, 4s¹\'e bakıp bloğu gözden kaçırmaktır; 10. grup yalnız 3d\'yi saymaktır; 3. periyot 3d\'nin n\'sine bakmaktır.'},
 {"s":'X ve Y aynı gruptadır. X 3. periyottadır ve atom numarası 13\'tür; Y, aynı grupta X\'in hemen altındadır (4. periyot). Y\'nin atom numarası kaçtır?',"o":['31','21','29','23'],"a":0,"e":'X = ₁₃Al: [Ne] 3s² 3p¹, 13. grup. Y de 13. grupta: [Ar] 4s² 3d¹⁰ 4p¹ → Z = 18 + 13 = 31 (Ga). 4. periyotta 3d\'nin 10 elementi araya girdiği için fark 8 değil 18\'dir. 21 (= 13 + 8) 3d\'yi unutmaktır ve Sc\'yi (3. grup, 3B) verir; 29 ve 23 de d bloğu elementleridir.'},
 # --- açık uçlu (2) ---
 {"open":True,"s":'₂₅Mn ve ₃₅Br atomlarının elektron dizilimlerini yaz; her birinin periyodunu, bloğunu ve grup numarasını (1-18 ve A/B) gerekçesiyle bul. İkisinin A/B adında da "7" bulunmasına karşın neden aynı grupta olmadıklarını açıkla.',"ans":'Mn: [Ar] 4s² 3d⁵ → en büyük n = 4 → 4. periyot; son elektron 3d → d bloğu; grup = 4s + 3d = 2 + 5 = 7 → 7B. Br: [Ar] 4s² 3d¹⁰ 4p⁵ → 4. periyot; son elektron 4p → p bloğu; grup = 10 + (2 + 5) = 17 → 7A. Değerlik dizilimleri farklı desendedir (4s² 3d⁵ ile 4s² 4p⁵); A harfi s/p bloğunu, B harfi d bloğunu gösterir. 1-18 sisteminde 7 ve 17 ayrı sütunlardır; aynı grupta olmak için değerlik deseni aynı olmalıdır.',"e":'İki doğru dizilim + periyot, blok, grup (7B ve 7A; 7 ve 17) + "farklı blok / farklı değerlik deseni" gerekçesi beklenir.'},
 {"open":True,"s":'Helyumun dizilimi 1s²\'dir ve son elektronu s alt kabuğuna girer. "s bloğu kuralına göre helyum 2A grubunda olmalıydı." Bu ifadeyi değerlendir: helyumun hangi blokta olduğunu ve neden 18. grupta (8A) gösterildiğini değerlik katmanı ve soy gaz dizilimi kavramlarıyla açıkla; ₄Be ile karşılaştır.',"ans":'Helyum son elektronu 1s\'ye girdiği için s bloğu elementidir. Ancak 1. katmanda p alt kabuğu yoktur; 1s² ile helyumun değerlik katmanı tamamen dolar. Değerlik katmanı tam dolu olan elementler (ns² np⁶ soy gaz dizilimi; He için 1s²) 18. grupta toplanır, bu yüzden He 8A\'da gösterilir. ₄Be ise 1s² 2s² dizilimindedir: değerlik katmanı n = 2\'dir ve bu katmanda 2p boş kalır; katman dolu değildir, bu yüzden Be 2. periyot 2A\'dadır. İfade yalnız blok kuralına bakmaktadır; grup yerleşiminde değerlik katmanının dolu olması belirleyicidir.',"e":'He s bloğu + değerlik katmanı (n = 1) tam dolu → soy gaz dizilimi → 18. grup + Be ile karşılaştırma (2. katmanda 2p boş, 2A) beklenir.'}]
assert len(QUIZ_L)==14 and sum(1 for q in QUIZ_L if not q.get('open'))==12 and sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 for q in QUIZ_L+MINI_L if not q.get('open')) and all(len(q['o'])==4 and len(set(q['o']))==4 for q in QUIZ_L+MINI_L if not q.get('open'))
_longest=sum(1 for q in QUIZ_L if not q.get('open') and all(len(q['o'][0])>len(x) for x in q['o'][1:]))
assert _longest<=4,('doğru seçenek en uzun',_longest)
# --- sayısal cevapların yeniden hesaplanması ---
def yer(Z,ab=True,paren=True):
    P,b,g=pos(Z);return f'{P}. periyot, {g}. grup ({AB(g)})'
assert MINI_L[0]['o'][0]=='4s' and ORDER.index((4,0))<ORDER.index((3,2)) and sum(CAP(l) for n,l in ORDER[:5])==18
assert MINI_L[1]['o'][0]==str((18-3)+16)
assert QUIZ_L[0]['o'][0]==f'{pos(12)[0]}. periyot, {AB(pos(12)[2])} grubu' and D(12,core=False)=='1s² 2s² 2p⁶ 3s²'
assert pos(25)[1]=='d' and D(25,core=False)=='1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d⁵' and QUIZ_L[1]['o'][0]=='d bloğu'
assert [g for g in range(1,19) if AB(g)=='8B']==[8,9,10] and QUIZ_L[3]['o'][0]=='8, 9 ve 10. grupları'
assert QUIZ_L[4]['o'][0]==yer(26) and QUIZ_L[5]['o'][0]==yer(14) and QUIZ_L[8]['o'][0]==yer(30) and QUIZ_L[9]['o'][0]==yer(49) and QUIZ_L[10]['o'][0]==yer(29)
for i,Z in [(4,26),(5,14),(8,30),(9,49),(10,29)]:assert all(o!=yer(Z) for o in QUIZ_L[i]['o'][1:])
assert D(20,2,core=False)=='1s² 2s² 2p⁶ 3s² 3p⁶' and QUIZ_L[6]['o'][0]==f'{pos(18+2)[0]}. periyot, {AB(pos(20)[2])} grubu' and pos(18)[2]==18 and pos(16)==(3,'p',16)
assert pos(z_from(4,15))==(4,'p',15) and z_from(4,15)==33 and pos(23)==(4,'d',5) and QUIZ_L[7]['o'][0]=='4s² 4p³; 5'
assert QUIZ_L[11]['o'][0]==str(below(13)) and pos(31)[2]==pos(13)[2]==13 and pos(21)==(4,'d',3) and 13+8==21 and pos(29)[1]==pos(23)[1]=='d'
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# "Bu elementi tanı" turları: [ipucu, seçenekler (Z), doğru indeks, açıklama]: her turda tek doğru seçenek olduğu doğrulanır
TN=[
 ['Dizilimi <b>[Ne] 3s² 3p⁴</b> olan element hangisidir?',[16,8,34,14],0,'n = 3 → 3. periyot; 3s² 3p⁴ → 10 + 6 = 16. grup (6A): kükürt. O (2s² 2p⁴) ve Se (4s² 4p⁴) aynı gruptadır ama periyotları 2 ve 4\'tür; Si 3p²\'dir.',lambda Z:D(Z)=='[Ne] 3s² 3p⁴'],
 ['<b>4. periyot, 2. grup (2A)</b> elementi hangisidir?',[20,12,30,22],0,'4. periyot, s bloğu, 4s² → [Ar] 4s²: kalsiyum. Mg 3. periyottadır; Zn 12. gruptadır (2B); Ti\'nin 4s²\'si de vardır ama son elektronu 3d\'de, grubu 2 + 2 = 4\'tür.',lambda Z:pos(Z)[:1]==(4,) and pos(Z)[2]==2],
 ['<b>4. periyot, 12. grup (2B)</b> elementi hangisidir?',[30,20,12,31],0,'12. grup d bloğudur: 4s² 3d¹⁰ → 2 + 10 = 12: çinko. 2A ile 2B karıştırılırsa Ca ya da Mg seçilir; Ga (31) 13. gruptadır.',lambda Z:pos(Z)[0]==4 and pos(Z)[2]==12],
 ['<b>3. periyot, p bloğu</b>; değerlik elektronu sayısı <b>5</b> olan element hangisidir?',[15,7,33,23],0,'3s² 3p³ → [Ne] 3s² 3p³: fosfor (15. grup, 5A). N ve As de 5A\'dadır ama periyotları 2 ve 4\'tür; V\'nin grubu 5\'tir (5B) ama 4. periyot ve d bloğudur.',lambda Z:pos(Z)[:2]==(3,'p') and pos(Z)[2]-10==5],
 ['<b>X²⁻</b> iyonunun dizilimi <b>[Ar]</b> (1s² 2s² 2p⁶ 3s² 3p⁶). X hangisidir?',[16,18,20,17],0,'İyonda 18 e; X²⁻ iki elektron almış → Z = 18 − 2 = 16: kükürt. Ar iyonun dizilimini atomunki sanmaktır; Ca, yükü ters yönde kullanmaktır (X²⁺ gibi); Cl⁻ de [Ar]\'dir ama yükü −1\'dir.',lambda Z:D(Z,-2)=='[Ar]'],
 ['Son elektronu <b>3d</b> alt kabuğuna giren ve <b>6. grupta (6B)</b> bulunan element hangisidir?',[24,34,25,26],0,'d bloğunda grup = 4s + 3d. Cr [Ar] 4s¹ 3d⁵ → 1 + 5 = 6. Fe\'nin 3d⁶\'sına bakıp 6 demek 4s\'yi unutmaktır (Fe 8. grup); Mn 2 + 5 = 7; Se 6A\'dır ama p bloğundadır.',lambda Z:pos(Z)[1]=='d' and pos(Z)[2]==6],
 ['₁₁Na ile <b>aynı grupta</b> ve hemen <b>altında</b> bulunan element hangisidir?',[19,12,29,3],0,'Na [Ne] 3s¹ → 1A. Altındaki 1A elementi [Ar] 4s¹: Z = 11 + 8 = 19, potasyum. Mg aynı periyotta yanındadır; Cu\'nun 4s¹\'i vardır ama 11. gruptadır (1B); Li, Na\'nın üstündedir.',lambda Z:Z==below(11)],
 ['<b>4. periyot, 15. grup (5A)</b> elementi hangisidir?',[33,23,15,35],0,'[Ar] 4s² 3d¹⁰ 4p³ → Z = 18 + 15 = 33: arsenik. 23 (V) 3d¹⁰\'u unutmaktır ve 5B\'yi verir; P 3. periyottadır; Br 17. gruptadır.',lambda Z:pos(Z)[0]==4 and pos(Z)[2]==15],
 ['<b>X³⁺</b> iyonunun dizilimi <b>[Ar] 3d⁵</b>. X hangisidir?',[26,23,25,24],0,'İyonda 18 + 5 = 23 e; X³⁺ üç elektron vermiş → Z = 23 + 3 = 26: demir (Fe³⁺, H4). V, elektron sayısını Z sanmaktır; Mn\'nin 2+ iyonu [Ar] 3d⁵\'tir ama burada yük 3+; Cr atomu 3d⁵ içerir ama nötrdür.',lambda Z:D(Z,3)=='[Ar] 3d⁵'],
 ['<b>1. periyot, 18. grup (8A)</b>; dizilimi s alt kabuğunda biten element hangisidir?',[2,4,10,1],0,'He 1s²: s bloğu ama değerlik katmanı tam dolu → 18. grup. Be (2s²) 2A\'dadır; Ne 18. gruptadır ama 2. periyottadır ve 2p\'de biter; H 1. gruptadır.',lambda Z:pos(Z)==(1,'s',18)]]
for clue,opts,a,ex,ok in TN:
    assert a==0 and len(set(opts))==4 and all(1<=z<=36 for z in opts)
    assert [ok(z) for z in opts]==[True,False,False,False],clue
assert below(11)==19 and D(17,-1)=='[Ar]' and D(25,2)=='[Ar] 3d⁵'
# Oyunda doğru seçenek hep ilk düğme olmasın: sabit permütasyonlarla karıştır
PERM=[[2,0,3,1],[1,3,0,2],[3,1,2,0],[0,2,1,3],[1,0,3,2],[2,3,0,1],[3,2,1,0],[1,2,0,3],[2,1,3,0],[0,3,2,1]]
TN_OUT=[]
for (c,o,a,e,_),pm in zip(TN,PERM):
    oo=[o[k] for k in pm];TN_OUT.append([c,oo,oo.index(o[a]),e])
assert sorted(t[2] for t in TN_OUT)==[0,0,0,1,1,1,2,2,3,3] or len(set(t[2] for t in TN_OUT))==4
TNJS=J(TN_OUT)

# =====================================================================
# 4) Simülasyon kodu
# =====================================================================
SIM=r"""
/* --- yardımcılar --- */
let TIMERS=[];function later(fn,ms){const t=setTimeout(fn,ms);TIMERS.push(t);return t;}
function stopAll(){TIMERS.forEach(clearTimeout);TIMERS=[];}
const SUP={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','+':'⁺','-':'⁻'};
const sup=s=>String(s).split('').map(c=>SUP[c]||c).join('');
const SUB={'0':'₀','1':'₁','2':'₂','3':'₃','4':'₄','5':'₅','6':'₆','7':'₇','8':'₈','9':'₉'};
const sub=s=>String(s).split('').map(c=>SUB[c]||c).join('');
const SUBS=[['1s',1,0],['2s',2,0],['2p',2,1],['3s',3,0],['3p',3,1],['4s',4,0],['3d',3,2],['4p',4,1]];
const CAPL=[2,6,10,14];
const SYM=__SYM__;
const ADI=['','Hidrojen','Helyum','Lityum','Berilyum','Bor','Karbon','Azot','Oksijen','Flor','Neon','Sodyum','Magnezyum','Alüminyum','Silisyum','Fosfor','Kükürt','Klor','Argon','Potasyum','Kalsiyum','Skandiyum','Titanyum','Vanadyum','Krom','Mangan','Demir','Kobalt','Nikel','Bakır','Çinko','Galyum','Germanyum','Arsenik','Selenyum','Brom','Kripton'];
function aufbau(e){const c=SUBS.map(()=>0);let left=e;for(let i=0;i<SUBS.length&&left>0;i++){const k=Math.min(CAPL[SUBS[i][2]],left);c[i]=k;left-=k;}return c;}
function confZ(Z){const c=aufbau(Z);if(Z===24){c[5]=1;c[6]=5;}if(Z===29){c[5]=1;c[6]=10;}return c;}
function fmtConf(c){return c.map((e,i)=>e?SUBS[i][0]+'<sup>'+e+'</sup>':'').filter(Boolean).join(' ');}
function shortConf(c){const cores=[[5,'[Ar]',18],[3,'[Ne]',10],[1,'[He]',2]];for(const [m,lab] of cores){let ok=true;for(let i=0;i<m;i++)if(c[i]!==CAPL[SUBS[i][2]])ok=false;const rest=c.slice(m).reduce((a,b)=>a+b,0);if(ok&&rest>0)return lab+' '+fmtConf(c.map((e,i)=>i<m?0:e));}return fmtConf(c);}
function AB(g){return g<=2?g+'A':g<=7?g+'B':g<=10?'8B':g===11?'1B':g===12?'2B':(g-10)+'A';}
/* Python ile doğrulanmış yer tablosu (Z 1-36): [periyot, blok, grup] */
const POS=__POS__;
function ptPos(Z){const c=confZ(Z);let P=0,last=-1;c.forEach((e,i)=>{if(e){P=Math.max(P,SUBS[i][1]);last=i;}});
  const b='spdf'[SUBS[last][2]];const at=(n,l)=>{const i=SUBS.findIndex(s=>s[1]===n&&s[2]===l);return i<0?0:c[i];};let g,calc;
  if(Z===2){g=18;calc='He: s bloğunda ama 1s² ile değerlik katmanı tam dolu → soy gazlarla birlikte 18. grup';}
  else if(b==='s'){g=at(P,0);calc='s bloğu: grup = '+P+'s elektron sayısı = '+g;}
  else if(b==='p'){const s=at(P,0),p=at(P,1);g=10+s+p;calc='p bloğu: grup = 10 + ('+P+'s + '+P+'p) = 10 + ('+s+' + '+p+') = '+g;}
  else{const s=at(P,0),d=at(P-1,2);g=s+d;calc='d bloğu: grup = '+P+'s + '+(P-1)+'d = '+s+' + '+d+' = '+g;}
  return {P,b,g,calc,last,c};}
POS.forEach((v,Z)=>{if(!v)return;const q=ptPos(Z);if(q.P!==v[0]||q.b!==v[1]||q.g!==v[2])throw new Error('Yer hesabı uyuşmuyor: Z='+Z);});
const BCOL=()=>({s:'#3b82f6',p:css('--gold'),d:css('--ok'),f:'#8b5cf6'});
/* 1-4. periyot tablosu (ortak çizim) */
function miniTable(svg,opt){svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),ln=css('--line'),BC=BCOL();const x0=26,cw=33,y0=42,rh=40;
  for(let g=1;g<=18;g++){const x=x0+(g-1)*cw;const hot=opt.col===g;
    if(hot)svg.appendChild(el('rect',{x:x,y:2,width:cw,height:y0+4*rh,rx:5,fill:gd,'fill-opacity':.18}));
    svg.appendChild(el('text',{x:x+cw/2,y:16,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:hot?gd:ink2},String(g)));
    svg.appendChild(el('text',{x:x+cw/2,y:30,'text-anchor':'middle','font-size':'9.5',fill:ink2},AB(g)));}
  for(let p=1;p<=4;p++)svg.appendChild(el('text',{x:x0-7,y:y0+(p-1)*rh+25,'text-anchor':'end','font-size':'12','font-weight':'700',fill:opt.row===p?gd:ink2},String(p)));
  for(let z=1;z<=36;z++){const [P,b,g]=POS[z];const x=x0+(g-1)*cw,y=y0+(P-1)*rh;const sel=z===opt.sel,mark=z===opt.mark;const near=!sel&&((opt.row&&P===opt.row)||(opt.col&&g===opt.col));
    const r=el('rect',{x:x+1,y:y+1,width:cw-2,height:rh-2,rx:4,fill:BC[b],'fill-opacity':sel?.9:near?.45:.15,stroke:sel?gd:mark?css('--bad'):ln,'stroke-width':sel||mark?3:1});
    if(opt.onPick){r.style.cursor='pointer';r.addEventListener('click',()=>opt.onPick(z));}svg.appendChild(r);
    svg.appendChild(el('text',{x:x+cw/2,y:y+18,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:sel?'#fff':ink,'pointer-events':'none'},SYM[z]));
    svg.appendChild(el('text',{x:x+cw/2,y:y+32,'text-anchor':'middle','font-size':'9.5',fill:sel?'#fff':ink2,'pointer-events':'none'},String(z)));}
  const ly=y0+4*rh+22;[['s','s bloğu'],['p','p bloğu'],['d','d bloğu']].forEach(([k,t],i)=>{svg.appendChild(el('rect',{x:x0+i*120,y:ly-11,width:14,height:14,rx:3,fill:BC[k],'fill-opacity':.6}));svg.appendChild(el('text',{x:x0+i*120+20,y:ly,'font-size':'12',fill:ink2},t));});
  svg.appendChild(el('text',{x:x0+360,y:ly,'font-size':'12',fill:ink2},'(f bloğu 6. periyotta başlar)'));}
/* --- Dizilim → tabloda ışık --- */
let PT={z:26};
function drawPT(){const Z=PT.z;$('#ptZ').value=Z;$('#ptZo').value=Z;const q=ptPos(Z);miniTable($('#ptSvg'),{sel:Z,row:q.P,col:q.g,onPick:z=>{PT.z=z;drawPT();}});
  const conf=q.c.map((e,i)=>{if(!e)return '';let s=SUBS[i][0]+'<sup>'+e+'</sup>';if(SUBS[i][1]===q.P)s='<b>'+s+'</b>';if(i===q.last)s='<span style="color:var(--gold);text-decoration:underline">'+s+'</span>';return s;}).filter(Boolean).join(' ');
  const sh=shortConf(q.c);const core=sh.startsWith('[')?sh.slice(0,4):'';const coreP={'[He]':1,'[Ne]':2,'[Ar]':3}[core];
  let m='<b style="font-size:20px">'+sub(Z)+SYM[Z]+'</b> '+ADI[Z]+' · '+conf+(core?' &nbsp;(kısa: '+sh+')':'');
  m+='<br>1) En büyük n = '+q.P+' → <b>'+q.P+'. periyot</b>'+(core?': '+core+' '+coreP+'. periyodun sonudur, element bir sonraki periyotta.':'.')+(q.b==='d'?' (3d\'nin n\'si 3 ama periyodu 4s belirler.)':'');
  m+='<br>2) Son elektron '+SUBS[q.last][0]+' alt kabuğuna girdi → <b>'+q.b+' bloğu</b>.';
  m+='<br>3) '+q.calc+' → <b>'+q.g+'. grup ('+AB(q.g)+')</b>'+(q.b!=='d'&&Z!==2?' · değerlik elektronu: '+(q.b==='s'?q.g:q.g-10):'')+'.';
  if(Z===24||Z===29)m+='<br><span style="color:var(--gold)"><b>İstisna:</b> Aufbau beklentisi '+shortConf(aufbau(Z))+' de aynı grubu verir: s + d toplamı değişmez.</span>';
  if(Z===1)m+='<br><span style="color:var(--ink2)">Hidrojen dizilimine göre 1. grupta gösterilir; özellikleri bu grubun diğer üyelerine benzemez (H6).</span>';
  if([2,10,18,36].includes(Z))m+='<br><span style="color:var(--ok)">Soy gaz: değerlik katmanı tam dolu; periyodun son elementi.</span>';
  if([3,11,19].includes(Z))m+='<br><span style="color:var(--ok)">Yeni bir periyodun ilk elementi: yeni katmanın s alt kabuğu açıldı.</span>';
  m+='<span id="ptRes" data-p="'+q.P+'" data-b="'+q.b+'" data-g="'+q.g+'"></span>';$('#ptOut').innerHTML=m;}
$('#ptZ').addEventListener('input',e=>{PT.z=+e.target.value;drawPT();});
$('#ptPrev').onclick=()=>{PT.z=Math.max(1,PT.z-1);drawPT();};$('#ptNext').onclick=()=>{PT.z=Math.min(36,PT.z+1);drawPT();};
/* --- Grup numarası çevirici --- */
function gcPattern(g){return g===1?'ns¹':g===2?'ns²':g<=12?'ns² (n−1)d'+sup(g-2):'ns² np'+sup(g-12);}
function drawGC(){const g=+$('#gcG').value;$('#gcGo').value=g;miniTable($('#gcSvg'),{col:g});
  const b=g<=2?'s':g<=12?'d':'p';const mem=[];for(let z=1;z<=36;z++)if(POS[z][2]===g)mem.push(z);
  let m='<b style="font-size:20px">'+g+'. grup = '+AB(g)+'</b> · '+b+' bloğu · değerlik deseni: <b>'+gcPattern(g)+'</b>';
  m+='<br>Hesap: '+(b==='s'?'grup = ns elektron sayısı':b==='p'?'grup = 10 + (ns + np) = 10 + '+(g-10):'grup = ns + (n−1)d = 2 + '+(g-2))+(b!=='d'?' · A grubu → değerlik elektronu '+(g<=2?g:g-10):' · B grubu (geçiş elementleri)');
  m+='<br>1-36 arasındaki üyeler: '+mem.map(z=>sub(z)+SYM[z]+' '+shortConf(confZ(z))).join(' · ');
  if(g>=8&&g<=10)m+='<br><span style="color:var(--gold)"><b>Dikkat:</b> 8, 9 ve 10. sütunların üçü de A/B sisteminde "8B" adını taşır.</span>';
  if(g===6||g===11)m+='<br><span style="color:var(--gold)"><b>İstisna:</b> '+(g===6?'Cr [Ar] 4s¹ 3d⁵ → 1 + 5 = 6':'Cu [Ar] 4s¹ 3d¹⁰ → 1 + 10 = 11 (1A değil!)')+'; desenden sapsa da grubu değişmez.</span>';
  if(g===18)m+='<br><span style="color:var(--gold)"><b>He:</b> 1s² (s bloğu); değerlik katmanı tam dolu olduğu için bu grupta.</span>';
  if(g>=3&&g<=12)m+='<br>d bloğu 4. periyotta başladığı için 1-36 arasında bu grubun yalnız bir üyesi var.';
  if(g===2||g===12)m+='<br>Karşılaştır: '+(g===2?'12. grup (2B) da ns² ile biter ama d bloğundadır (Zn).':'2. grup (2A) s bloğudur (Be, Mg, Ca).');
  $('#gcOut').innerHTML=m;}
$('#gcG').addEventListener('input',drawGC);
/* --- Blok boyama --- */
const CELLS=__CELLS__;
let BB={pick:'s',paint:CELLS.map(()=>'')};
const bbXY=(r,c)=>({x:24+(c-1)*33,y:r<=7?38+(r-1)*34:38+7*34+12+(r-8)*34});
function drawBBpal(){const pal=$('#bbPal');pal.innerHTML='';[['s','s'],['p','p'],['d','d'],['f','f'],['','Silgi']].forEach(([k,t])=>{const b=document.createElement('button');b.className=BB.pick===k?'':'alt';b.textContent=k?t+' bloğu':t;b.dataset.bb=k;b.onclick=()=>{BB.pick=k;drawBBpal();};pal.appendChild(b);});}
function drawBB(){const svg=$('#bbSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),ln=css('--line'),pp=css('--paper'),BC=BCOL();
  for(let g=1;g<=18;g++){const {x}=bbXY(1,g);const h=el('rect',{x:x+1,y:4,width:31,height:22,rx:4,fill:css('--sky'),stroke:ln,style:'cursor:pointer'});h.addEventListener('click',()=>{CELLS.forEach((c,i)=>{if(c[0]<=7&&c[1]===g)BB.paint[i]=BB.pick;});drawBB();});svg.appendChild(h);
    svg.appendChild(el('text',{x:x+16.5,y:20,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink,'pointer-events':'none'},String(g)));}
  for(let p=1;p<=7;p++)svg.appendChild(el('text',{x:16,y:bbXY(p,1).y+21,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink2},String(p)));
  [6,7].forEach((p,k)=>{const {x,y}=bbXY(p,3);svg.appendChild(el('rect',{x:x+1,y:y+1,width:31,height:32,rx:4,fill:'none',stroke:ink2,'stroke-dasharray':'3 3'}));svg.appendChild(el('text',{x:x+16.5,y:y+22,'text-anchor':'middle','font-size':'14',fill:ink2},k?'**':'*'));});
  [8,9].forEach((r,k)=>{const {x,y}=bbXY(r,3);const t=el('rect',{x:x+1,y:y+1,width:31,height:32,rx:4,fill:css('--sky'),stroke:ln,style:'cursor:pointer'});t.addEventListener('click',()=>{CELLS.forEach((c,i)=>{if(c[0]===r)BB.paint[i]=BB.pick;});drawBB();});svg.appendChild(t);svg.appendChild(el('text',{x:x+16.5,y:y+22,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:ink,'pointer-events':'none'},k?'**':'*'));});
  CELLS.forEach((c,i)=>{const {x,y}=bbXY(c[0],c[1]);const v=BB.paint[i];const r=el('rect',{x:x+1,y:y+1,width:31,height:32,rx:4,fill:v?BC[v]:pp,'fill-opacity':v?.7:1,stroke:ln,'stroke-width':1,style:'cursor:pointer'});
    r.addEventListener('click',()=>{BB.paint[i]=BB.pick;drawBB();});svg.appendChild(r);
    if(c[2])svg.appendChild(el('text',{x:x+16.5,y:y+21,'text-anchor':'middle','font-size':'11','font-weight':'600',fill:ink,'pointer-events':'none'},SYM[c[2]]));});
  const done=BB.paint.filter(Boolean).length;$('#bbOut').dataset.n=done;}
function bbCheck(){let ok=0,empty=0,first=null,he=false;CELLS.forEach((c,i)=>{const v=BB.paint[i];if(!v){empty++;return;}if(v===c[3])ok++;else{if(c[2]===2)he=true;if(!first)first=c;}});
  const N=CELLS.length;let m='Doğru: <b>'+ok+' / '+N+'</b> · boş: '+empty+' · hatalı: '+(N-ok-empty)+'.';
  if(ok===N)m='✔ <b>Tamam!</b> '+N+' hücrenin hepsi doğru. s bloğu 2 sütun (+ He), p 6, d 10, f 14: blok genişliği = alt kabuğun elektron kapasitesi.';
  else if(he)m+='<br>✘ <b>Helyum:</b> 18. sütunda durur ama dizilimi 1s²\'dir; son elektronu s alt kabuğuna girer → <b>s bloğu</b>.';
  else if(first){const [r,c]=first;let why='';if(r>=8)why='Alttaki iki satır 4f ve 5f alt kabuklarının dolduğu elementlerdir → f bloğu (14 sütun = f alt kabuğunun 14 elektronu).';else if(c<=2)why='1. ve 2. sütunlarda son elektron ns alt kabuğuna girer → s bloğu.';else if(c<=12)why='3-12. sütunlarda son elektron (n−1)d alt kabuğuna girer → d bloğu (10 sütun = d alt kabuğunun 10 elektronu).';else why='13-18. sütunlarda son elektron np alt kabuğuna girer → p bloğu (6 sütun).';m+='<br>✘ İlk hata: '+r+(r>=8?'. satır (alttaki f satırı)':'. periyot')+', '+c+'. sütun. '+why;}
  else if(empty)m+='<br>Boyanmamış hücreler var; sütun başlıklarına dokunarak hızlıca doldurabilirsin.';
  $('#bbOut').innerHTML=m;}
$('#bbCheck').onclick=bbCheck;$('#bbShow').onclick=()=>{BB.paint=CELLS.map(c=>c[3]);drawBB();$('#bbOut').innerHTML='Çözüm gösterildi. Dikkat: He (1. periyot, 18. sütun) s bloğudur; d bloğu 4. periyotta, f bloğu 6. periyotta başlar.';};
$('#bbClear').onclick=()=>{BB.paint=CELLS.map(()=>'');drawBB();$('#bbOut').textContent='Temizlendi. Bir renk seç ve boyamaya başla.';};
/* --- Bu elementi tanı --- */
const TN=__TN__;
let TG={i:0,s:0};
function drawTN(){const box=$('#tngame');if(TG.i>=TN.length){box.innerHTML='<div class="readout">Puan: '+TG.s+' / '+TN.length+(TG.s>=8?'. Harika, tablo artık senin haritan.':TG.s>=5?'. İyi; yanlışların geri bildirimlerini yeniden oku.':'. 3.1-3.5\'i yeniden çalış.')+'</div>';miniTable($('#tnSvg'),{});return;}
  const q=TN[TG.i];miniTable($('#tnSvg'),{});
  box.innerHTML='<div class="readout">'+(TG.i+1)+' / '+TN.length+' · Puan '+TG.s+'</div><div class="q"><div class="stem" style="font-size:18px">'+q[0]+'</div><div class="ctrl">'+q[1].map((z,j)=>'<button class="btn alt" data-tn="'+j+'">'+sub(z)+SYM[z]+'</button>').join('')+'</div><div class="fb" id="tnFb"></div></div>';
  box.querySelectorAll('[data-tn]').forEach(b=>b.onclick=()=>{const j=+b.dataset.tn,ok=j===q[2];if(ok)TG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-tn]').forEach(x=>x.disabled=true);
    const za=q[1][q[2]],p=POS[za];miniTable($('#tnSvg'),{sel:za,mark:ok?0:q[1][j]});
    $('#tnFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğru cevap: <b>'+sub(za)+SYM[za]+'</b>. ')+q[3]+' <i>('+sub(za)+SYM[za]+': '+p[0]+'. periyot, '+p[1]+' bloğu, '+p[2]+'. grup ('+AB(p[2])+'); kırmızı çerçeve senin seçimin.)</i> <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="tnNext">Sonraki →</button>';
    $('#tnNext').onclick=()=>{TG.i++;drawTN();};});}
$('#tnReset').onclick=()=>{TG={i:0,s:0};drawTN();};
""".replace('__SYM__',J(SYM[:37])).replace('__POS__',JSPOS).replace('__CELLS__',JSCELLS).replace('__TN__',TNJS)
assert '__' not in SIM.replace('__proto__','')

build({'TITLE':'Kimya 9 · Hafta 5 · Periyodik Tabloda Yer Bulma','CRUMB':'Kimya · Ünite 1 Etkileşim · Atomdan Periyodik Tabloya · Hafta 5','SUBTITLE':'Dizilimden periyot ve grup; s, p, d, f blokları; 1-18 ve A/B numaralandırma; soy gaz dizilimine benzerlik','PALETTE':PALETTES['kim'],'FOOT':'Fen Lisesi 9 · Kimya · Ünite 1 · Hafta 5','KEY':'ah9-kim-h05','PACKAGE':'Kimya 9 · Ünite 1 · Hafta 5 · Periyodik tabloda yer bulma','PAKET':'kim-h05','HAFTA':'5','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawPT();drawGC();drawBBpal();drawBB();drawTN();'},'kim-h05.html')
# Doğrulama özeti (QA için): Z 1-36 yer tablosu
import os,sys
if len(sys.argv)>1:open(sys.argv[1],'w').write(J({'pos':POS,'tn':[t[1][t[2]] for t in TN_OUT],'tni':[t[2] for t in TN_OUT]}))   # isteğe bağlı: QA için yer tablosunu dışa aktar
print('doğru seçenek en uzun:',_longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'),'· Z 1-118 yer kontrolü geçti')
