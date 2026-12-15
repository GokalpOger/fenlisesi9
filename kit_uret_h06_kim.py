import json
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# =====================================================================
# 1) Veri ve programatik doğrulama
#    Atom kütleleri: IUPAC standart değerleri (yuvarlatılmış). Tc kararlı
#    izotopu olmadığı için kütle sıralama kontrolüne alınmaz.
# =====================================================================
SYM=['']+'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba'.split()
assert len(SYM)==57 and SYM[18]=='Ar' and SYM[19]=='K' and SYM[27]=='Co' and SYM[28]=='Ni' and SYM[52]=='Te' and SYM[53]=='I'
MASS=[0,1.008,4.0026,6.94,9.0122,10.81,12.011,14.007,15.999,18.998,20.180,22.990,24.305,26.982,28.085,30.974,32.06,35.45,39.95,39.098,40.078,
      44.956,47.867,50.942,51.996,54.938,55.845,58.933,58.693,63.546,65.38,69.723,72.630,74.922,78.971,79.904,83.798,
      85.468,87.62,88.906,91.224,92.906,95.95,None,101.07,102.91,106.42,107.87,112.41,114.82,118.71,121.76,127.60,126.90,131.29,132.91,137.33]
assert len(MASS)==57
M=lambda s:MASS[SYM.index(s)]
# Kütle sırası ile atom numarası sırasının çeliştiği komşu çiftler (Z 1-54): yalnız Ar-K, Co-Ni, Te-I
INV=[(z,z+1) for z in range(1,54) if MASS[z] and MASS[z+1] and MASS[z]>MASS[z+1]]
assert INV==[(18,19),(27,28),(52,53)],INV
# Tc'yi (≈98) atlayınca da başka ters çift yok
assert MASS[42]<98<MASS[44]
# Döbereiner üçlüleri: ortadaki elementin kütlesi ≈ uçların ortalaması
TRI=[('Li','Na','K'),('Ca','Sr','Ba'),('Cl','Br','I')]
TRIAV=[round((M(a)+M(c))/2,2) for a,b,c in TRI]
assert TRIAV==[23.02,88.70,81.18] or TRIAV==[23.02,88.7,81.18],TRIAV
assert abs(TRIAV[0]-M('Na'))<0.05 and abs(TRIAV[1]-M('Sr'))<1.2 and abs(TRIAV[2]-M('Br'))<1.3
# Mendeleyev'in boşlukları: komşuların ortalaması (bugünkü değerlerle)
def eka(up,dn,lf,rt):
    v=(M(up)+M(dn))/2;h=(M(lf)+M(rt))/2;return round(v,2),round(h,2),round((v+h)/2,2)
EAL=eka('Al','In','Zn','Ge');ESI=eka('Si','Sn','Ga','As')
assert EAL==(70.9,69.0,69.95) or EAL==(70.90,69.01,69.95),EAL
assert ESI[0]==73.4 and ESI[1]==72.32 and ESI[2]==72.86,ESI
# Öngörü–ölçüm bağıl farkları (metindeki yüzdeler)
pct=lambda pred,meas:round(abs(pred-meas)/meas*100,1)
assert pct(68,M('Ga'))==2.5 and pct(72,M('Ge'))==0.9
assert pct(5.9,5.91)==0.2 and pct(5.5,5.32)==3.4 and round(pct(4.7,5.91))==20
# Galyum avuçta erir: erime noktası 29,8 °C < vücut sıcaklığı ≈ 37 °C
assert 29.8<37
# Argonun havaya göre yoğunluğu (0 °C, 1 atm): 1,784 g/L ÷ 1,293 g/L
assert round(1.784/1.293,2)==1.38
# Lityum ve demirin yoğunlukları: 0,534 ve 7,874 g/cm³
assert round(7.874/0.534,1)==14.7
# Moseley: Kα frekansı f ≈ (3/4)·cR∞·(Z−1)², cR∞ = 3,2898·10¹⁵ Hz → √f = k·(Z−1)
K_MOS=(0.75*3.2898e15)**0.5
assert round(K_MOS/1e7,2)==4.97
SQF=lambda Z:K_MOS*(Z-1)
# Fen lisesi çözümlü: f_X = 4·f_Na → (Z−1) = 2·(11−1) → Z = 21 (Sc)
ZX=1+2*(11-1);assert ZX==21 and abs((SQF(ZX)/SQF(11))**2-4)<1e-9 and SYM[ZX]=='Sc'
# Sıralama ölçütü simülasyonu: Z 13-30 kütleye göre dizilince K 6. sıraya (18. sütun), Ni 15. sıraya (9. sütun) düşer
SRT=list(range(13,31));BYM=sorted(SRT,key=lambda z:MASS[z])
COLS=[13,14,15,16,17,18]+list(range(1,13))
assert BYM.index(19)==5 and COLS[5]==18 and BYM.index(18)==6 and COLS[6]==1
assert BYM.index(28)==14 and COLS[14]==9 and BYM.index(27)==15 and COLS[15]==10
assert [z for k,z in enumerate(BYM) if z!=SRT[k]]==[19,18,28,27]
# Ar havadan ağırdır ama kütle sırasında Ca'dan önce gelir (Ar 39,95 < Ca 40,08): yalnız K ile yer değiştirir
assert MASS[18]<MASS[20]

# Z 1-36 için tablo yerleşimi (soy gaz sınırlarından) ve sınıflar
NOBLE=[0,2,10,18,36]
def layout(Z):
    P=next(p for p in range(1,5) if Z<=NOBLE[p]);i=Z-NOBLE[P-1];L=NOBLE[P]-NOBLE[P-1]
    if P==1:return (1,1 if i==1 else 18)
    if L==8:return (P,i if i<=2 else i+10)
    return (P,i)
MPOS=[None]+[list(layout(Z)) for Z in range(1,37)]
assert MPOS[2]==[1,18] and MPOS[5]==[2,13] and MPOS[13]==[3,13] and MPOS[31]==[4,13] and MPOS[26]==[4,8]
CLS={1:'a',2:'s',5:'y',6:'a',7:'a',8:'a',9:'a',10:'s',14:'y',15:'a',16:'a',17:'a',18:'s',32:'y',33:'y',34:'a',35:'a',36:'s'}
MAMC=['']+[CLS.get(Z,'m') for Z in range(1,37)]
cnt={k:MAMC.count(k) for k in 'mays'}
assert cnt=={'m':18,'a':10,'y':4,'s':4},cnt
assert [Z for Z in range(1,37) if MAMC[Z]=='y']==[5,14,32,33] and [Z for Z in range(1,37) if MAMC[Z]=='s']==[2,10,18,36]
# Soy gazlar 18. sütunda; yarımetaller merdivenin (13|14 ve 2. periyotta 12|13) sağındaki ilk sütunlarda
assert all(MPOS[Z][1]==18 for Z in (2,10,18,36)) and [MPOS[Z] for Z in (5,14,32,33)]==[[2,13],[3,14],[4,14],[4,15]]
# Grup aileleri (Z ≤ 36 üyeleri) ve değerlik desenleri
FAMZ={'1A':[3,11,19],'2A':[4,12,20],'7A':[9,17,35],'8A':[2,10,18,36]}
assert all(MPOS[z][1]==1 for z in FAMZ['1A']) and all(MPOS[z][1]==2 for z in FAMZ['2A']) and all(MPOS[z][1]==17 for z in FAMZ['7A']) and all(MPOS[z][1]==18 for z in FAMZ['8A'])
assert MPOS[1][1]==1 and MAMC[1]=='a'   # H 1. sütunda ama ametal
MAMD=['',
 'renksiz gaz (H₂ molekülleri); elektriği iletmez; tablonun 1. sütununda durur',
 'renksiz, tek atomlu gaz; bilinen hiçbir bileşiği yoktur',
 'gümüş renkli, parlak; bıçakla kesilecek kadar yumuşak; elektriği iletir; sudan hafiftir',
 'gri, parlak, hafif ve sert bir katı; elektriği iletir',
 'koyu renkli, çok sert ve kırılgan bir katı; elektriği az iletir',
 'grafit: siyah, kaygan, elektriği iletir · elmas: saydam, çok sert, iletmez (iki allotrop)',
 'renksiz gaz (N₂); havanın yaklaşık %78\'i',
 'renksiz gaz (O₂); havanın yaklaşık %21\'i',
 'açık sarı, çok etkin bir gaz (F₂)',
 'renksiz, tek atomlu gaz; tabelalarda kırmızı-turuncu ışık verir',
 'gümüş renkli, parlak, çok yumuşak; elektriği iyi iletir; suyla hızlı tepkime verir',
 'gümüş beyazı, parlak, hafif; işlenebilir; elektriği iletir; yanınca göz kamaştırıcı beyaz ışık verir',
 'gümüş renkli, parlak; folyo ve tel yapılabilir; elektriği çok iyi iletir',
 'gri, metal gibi parlak ama kırılgan; elektriği metallerden az iletir (yarı iletken)',
 'beyaz ya da kırmızı allotropları olan mat bir katı; kırılgan; elektriği iletmez',
 'sarı, mat, kırılgan bir katı; elektriği iletmez',
 'sarımsı yeşil gaz (Cl₂)',
 'renksiz, tek atomlu gaz; havanın yaklaşık %0,93\'ü',
 'gümüş renkli, parlak, çok yumuşak; elektriği iyi iletir; suyla şiddetli tepkime verir',
 'gümüş grisi, parlak; elektriği iletir; soğuk suyla tepkime verir',
 'gümüş renkli, parlak, işlenebilir; elektriği iletir',
 'gümüş grisi, parlak, hafif ve çok dayanıklı; işlenebilir; elektriği iletir',
 'gri, parlak, sert; işlenebilir; elektriği iletir',
 'gümüş renkli, çok parlak ve sert; kaplamalarda kullanılır; elektriği iletir',
 'gri, parlak, sert ve kırılgan bir metal; elektriği iletir',
 'gri, parlak; dövülebilir; elektriği iletir; mıknatısa çekilir',
 'gümüş grisi, parlak, sert; elektriği iletir; mıknatısa çekilir',
 'gümüş renkli, parlak; işlenebilir; elektriği iletir; mıknatısa çekilir',
 'kızıl renkli, parlak; tel ve levha yapılabilir; elektriği çok iyi iletir',
 'mavimsi beyaz, parlak; elektriği iletir',
 'gümüş renkli, parlak; 29,8 °C\'de erir; elektriği iletir',
 'gri-beyaz, metal gibi parlak ama kırılgan; elektriği az iletir (yarı iletken)',
 'gri, metal gibi parlak ama kırılgan; elektriği metallerden az iletir',
 'gri ya da kırmızı bir katı; kırılgan; elektriği az iletir, ışık alınca iletkenliği artar',
 'kırmızımsı kahverengi, kolay buharlaşan bir sıvı (Br₂); elektriği iletmez',
 'renksiz, tek atomlu gaz']
assert len(MAMD)==37

# =====================================================================
# 2) Sekmeler
# =====================================================================
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Henüz bulunmamış bir elementin özellikleri önceden bilinebilir mi?</h1>
  <p class="lead">1871'de Rus kimyager Dmitri Mendeleyev, kimsenin görmediği bir metali tarif etti: atom kütlesi yaklaşık 68, yoğunluğu 5,9 g/cm³, erime noktası düşük, oksidinin formülü alüminyum oksitinkine benzer. Dört yıl sonra Fransa'da bu metal bulundu ve adı <b>galyum</b> kondu; ölçülen değerler öngörülerle şaşırtıcı biçimde uyuştu. Mendeleyev bunu nasıl yaptı? Ve tablosu neden yine de birkaç yerde "ters" sıralıydı?</p>
  <div class="card">
    <p><b>Bu haftanın yolculuğu:</b> Önce 19. yüzyıl kimyagerlerinin elementlerde düzen arayışını izleyeceğiz: Döbereiner'in üçlüleri, Newlands'in oktavları ve Mendeleyev'in boşluklu tablosu. Sonra Moseley'in X-ışını ölçümleriyle sıralama ölçütünün <b>atom kütlesinden atom numarasına</b> nasıl geçtiğini göreceğiz. Ardından tabloyu bölgelere ayıracağız: <b>metaller, ametaller, yarımetaller ve soy gazlar</b>. Son olarak tablonun dört ünlü ailesini tanıyacağız: <b>alkali metaller, toprak alkali metaller, halojenler, soy gazlar</b>.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Telefonların küçük ve hızlı şarj aletlerinin bir kısmında galyum nitrür (GaN) yarı iletkenleri kullanılır. Saf galyum ise 29,8 °C'de erir: avucunda tutarsan vücut sıcaklığıyla (yaklaşık 37 °C) sıvılaşır. Mendeleyev bu metali hiç görmeden "erime noktası düşük olacak" demişti. Tablodaki bir boşluktan bir elementin özelliklerini çıkarmak nasıl mümkün olabilir? 3. sekmenin sonunda, 5. sekmede de kendi tahminini yaparak göreceksin.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 1 · Etkileşim → Atomdan Periyodik Tabloya)</div>Periyodik tablonun tarihsel gelişimini (Döbereiner, Newlands, Mendeleyev, Moseley) bilimin doğası açısından açıklamak · Mendeleyev'in sıralama ölçütünü ve boşluk bırakarak yaptığı öngörüleri (eka-alüminyum → galyum, eka-silisyum → germanyum) değerlendirmek · Moseley'in atom numarası ölçütünün atom kütlesi sırasındaki çelişkileri (Ar-K, Co-Ni, Te-I) nasıl giderdiğini açıklamak · elementleri metal, ametal, yarımetal ve soy gaz olarak sınıflandırmak ve özelliklerini karşılaştırmak · alkali metallerin, toprak alkali metallerin, halojenlerin ve soy gazların ortak özelliklerini değerlik dizilimleriyle ilişkilendirmek · fen lisesi derinliği: Moseley ilişkisiyle (√f ∝ Z − 1) atom numarası bulmak, halojenlerde yer değiştirme tepkimelerini yorumlamak, soy gazların "tepkimesizliğinin" sınırını tartışmak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: tablodaki adres</b><p>Periyot = en büyük n; blok = son elektronun girdiği alt kabuk; grup: s → ns, p → 10 + (ns + np), d → ns + (n−1)d. ₃₁Ga [Ar] 4s² 3d¹⁰ 4p¹ → 4. periyot, 13. grup (3A). Bu hafta aynı sütunlara adlarıyla bakacağız: 1A, 2A, 7A, 8A.</p></div>
    <div class="card"><b>2 hafta önceden: değerlik deseni</b><p>Aynı gruptaki elementlerin değerlik dizilimi aynı desendedir: 1A → ns¹, 2A → ns², 7A → ns² np⁵, 8A → ns² np⁶ (He: 1s²). Grup ailelerinin benzer davranışı bu desenden gelir: ns¹ olan bir elektron verir, ns² np⁵ olan bir elektron alır.</p></div>
    <div class="card"><b>4 hafta önceden: atom modelleri zaman çizelgesi</b><p>Dalton (1800'lerin başı): bölünmez atom · Thomson (1897): elektron · Rutherford (1911): çekirdek · Bohr (1913): enerji düzeyleri. Mendeleyev tablosunu <b>1869</b>'da, yani elektron ve çekirdek bilinmeden kurdu; Moseley'in çalışması ise (1913) çekirdeğin keşfinden sonradır. Bu sıra, iki ölçütün neden farklı olduğunu açıklar.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Matematik H5-H6 doğrusal fonksiyon: Moseley'in grafiğinde X-ışını frekansının karekökü atom numarasının doğrusal bir fonksiyonudur; her elementte aynı miktarda artar (sabit eğim). Biyoloji H2 sınıflandırma: doğal sınıflandırma yalnız düzenlemekle kalmaz, öngörü de yapar; Mendeleyev'in tablosu henüz bulunmamış elementlerin özelliklerini öngörerek bunun kimyadaki en ünlü örneği oldu.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Düzen arayışı: üçlüler ve oktavlar</h3>
  <p>19. yüzyılın başında bilinen element sayısı hızla arttı ve kimyagerler bu elementler arasında bir düzen aradı. Elinde güvenilir iki bilgi vardı: elementlerin <b>atom kütleleri</b> ve <b>kimyasal davranışları</b> (örneğin oksijen ve klorla hangi oranlarda birleştikleri).</p>
  <p><b>Döbereiner'in üçlüleri (1829):</b> Alman kimyager Johann Döbereiner, kimyasal özellikleri benzer bazı üçlülerde ortadaki elementin atom kütlesinin, uçtaki ikisinin ortalamasına yakın olduğunu fark etti.</p>
  <table>
    <tr><th>Üçlü</th><th>Uçların ortalaması</th><th>Ortadaki elementin kütlesi</th></tr>
    <tr><td>Li · Na · K</td><td>(6,94 + 39,10) / 2 = 23,02</td><td>Na: 22,99</td></tr>
    <tr><td>Ca · Sr · Ba</td><td>(40,08 + 137,33) / 2 = 88,70</td><td>Sr: 87,62</td></tr>
    <tr><td>Cl · Br · I</td><td>(35,45 + 126,90) / 2 = 81,18</td><td>Br: 79,90</td></tr>
  </table>
  <p><b>Newlands'in oktavları (1860'ların ortası):</b> İngiliz kimyager John Newlands, elementleri atom kütlesine göre dizince her sekizinci elementin bir öncekine benzediğini ileri sürdü (müzikteki oktav gibi). Kural hafif elementlerde işledi ama ağır elementlerde bozuldu; bu yüzden döneminde pek kabul görmedi. Bugün bakınca iki fikrin de doğru bir çekirdeği vardı: üçlüler aslında aynı <b>grubun</b> üyeleridir; "sekizde bir tekrar" ise 2. ve 3. periyotların 8'er elementli olmasından gelir (H5).</p>

  <h3>3.2 Mendeleyev'in tablosu (1869) ve boşlukların gücü</h3>
  <p>Rus kimyager <b>Dmitri Mendeleyev</b> 1869'da o güne kadar bilinen 63 elementi bir tabloda düzenledi. Almanya'da Lothar Meyer de aynı yıllarda benzer bir tablo üzerinde bağımsız olarak çalışıyordu. Mendeleyev'in yaklaşımının üç cesur yanı vardı:</p>
  <ol class="steps">
    <li><b>Ölçüt:</b> Elementleri <b>artan atom kütlesine</b> göre dizdi, ama kimyasal özellikleri benzer olanları <b>aynı sütuna</b> gelecek biçimde yerleştirdi.<div class="why">Atom kütlesi o dönemde ölçülebilen en temel nicelikti; elektron (1897) ve çekirdek (1911) henüz bilinmiyordu.</div></li>
    <li><b>Boşluklar:</b> Bir sonraki elementin özellikleri sütuna uymuyorsa onu zorla yerleştirmedi; araya <b>boş yer</b> bıraktı ve bu yerlerde henüz bulunmamış elementler olduğunu ileri sürdü. Bunlara Sanskritçe "bir" anlamındaki ön ekle <b>eka-alüminyum</b> (alüminyumun bir altındaki), <b>eka-silisyum</b>, <b>eka-bor</b> gibi adlar verdi.<div class="why">Tablo yalnız bilineni düzenlemekle kalmadı, sınanabilir öngörüler üretti.</div></li>
    <li><b>Sıra değişikliği:</b> Tellürün atom kütlesi (127,6) iyodunkinden (126,9) büyük olduğu hâlde tellürü iyottan önce yerleştirdi; böylece iyot, klor ve bromla aynı sütuna düştü. Mendeleyev tellürün kütlesinin yanlış ölçüldüğünü düşünüyordu.<div class="why">Özellik benzerliğini kütle sırasından daha önemli saydı. Kütle aslında doğru ölçülmüştü; çelişkinin gerçek açıklaması 44 yıl sonra geldi (3.3).</div></li>
  </ol>
  <div class="formula"><div class="m">Mendeleyev'in periyodik yasası: Elementlerin özellikleri atom kütlelerinin periyodik bir fonksiyonudur.</div><div class="why">"Periyodik": özellikler belirli aralıklarla tekrar eder. Bu yasa 1913'ten sonra atom kütlesi yerine atom numarasıyla yeniden yazıldı.</div></div>
  <p><b>Öngörüler ve sonuçlar:</b> Mendeleyev 1871'de boşluklardaki elementlerin özelliklerini, komşu elementlerin özelliklerinden ara değer çıkararak ayrıntılı biçimde öngördü. Üç öngörüsü kısa sürede doğrulandı: eka-alüminyum → <b>galyum</b> (1875, Fransa), eka-bor → <b>skandiyum</b> (1879, İsveç), eka-silisyum → <b>germanyum</b> (1886, Almanya).</p>
  <table>
    <tr><th>Özellik</th><th>Eka-alüminyum (öngörü)</th><th>Galyum (ölçülen)</th><th>Eka-silisyum (öngörü)</th><th>Germanyum (ölçülen)</th></tr>
    <tr><td>Atom kütlesi</td><td>yaklaşık 68</td><td>69,7</td><td>yaklaşık 72</td><td>72,6</td></tr>
    <tr><td>Yoğunluk (g/cm³)</td><td>5,9</td><td>5,9</td><td>5,5</td><td>5,3</td></tr>
    <tr><td>Oksit formülü</td><td>Ea₂O₃</td><td>Ga₂O₃</td><td>EsO₂</td><td>GeO₂</td></tr>
    <tr><td>Diğer</td><td>erime noktası düşük</td><td>29,8 °C'de erir</td><td>klorürü EsCl₄</td><td>GeCl₄</td></tr>
  </table>
  <div class="box warn"><div class="t">Galyumun yoğunluğu: öngörü ölçümü düzeltirse</div>Galyumu bulan Paul-Émile Lecoq de Boisbaudran, ilk ölçümünde yoğunluğu <b>4,7 g/cm³</b> buldu. Mendeleyev ona, eka-alüminyum için 5,9 g/cm³ öngördüğünü ve örneğin saf olmayabileceğini yazdı. Saflaştırılmış galyumla yinelenen ölçüm <b>5,9 g/cm³</b> verdi. İlk ölçüm yaklaşık %20 sapmıştı; öngörü ise %0,2 içindeydi. Bu, iyi bir kuramın deneyi yönlendirebileceğini gösterir; ama kuramın her zaman haklı olduğu anlamına gelmez: son sözü yine dikkatli bir ölçüm söyledi.</div>
  <div class="box def"><div class="t">Fen lisesi: atom kütlesi öngörüleri ne kadar iyiydi?</div>Bağıl fark = |öngörü − ölçüm| / ölçüm × %100. Galyum: |68 − 69,7| / 69,7 ≈ %2,5. Germanyum: |72 − 72,6| / 72,6 ≈ %0,9; yoğunlukta |5,5 − 5,3| / 5,3 ≈ %3,4. Yöntemin özü basittir: bir elementin özellikleri, tablodaki dört komşusunun (üst, alt, sol, sağ) arasındadır. 5. sekmedeki oyunda aynı yöntemi kendin uygulayacaksın.</div>

  <h3>3.3 Moseley ve atom numarası (1913)</h3>
  <p>Mendeleyev'in tablosunda kütle sırasıyla özellik sırasının çeliştiği birkaç yer kalmıştı. 1890'larda soy gazlar bulununca (argon 1894; helyum, neon, kripton, ksenon 1895-1898) tabloya yeni bir sütun eklendi ve yeni bir çelişki doğdu: argonun kütlesi (39,95) potasyumunkinden (39,10) büyüktü. Kütleye göre dizilse tepkimeye çok yatkın potasyum, tepkimesiz gazların sütununa düşecekti.</p>
  <p>İngiliz fizikçi <b>Henry Moseley</b> 1913'te farklı metallerden çıkan X-ışınlarının frekanslarını ölçtü. Her elementin belirli bir X-ışını çizgisinin frekansının karekökü, tablodaki sıra numarasıyla <b>doğrusal</b> artıyordu. Bu sıra numarası, Rutherford ve Bohr'un çalışmalarıyla anlamı yeni anlaşılan bir büyüklüğe karşılık geliyordu: <b>çekirdeğin pozitif yükü, yani proton sayısı</b>. Böylece her elemente kesin bir <b>atom numarası (Z)</b> verilebildi.</p>
  <div class="formula"><div class="m">Modern periyodik yasa: Elementlerin özellikleri atom numaralarının periyodik bir fonksiyonudur.</div><div class="why">Modern tabloda elementler artan atom numarasına göre dizilir. Atom numarası elementin kimliğidir (H3); kütle ise izotop karışımına göre değişir.</div></div>
  <table>
    <tr><th>Çift</th><th>Atom kütlesi</th><th>Atom numarası</th><th>Özellikler neyi söyler?</th></tr>
    <tr><td>Ar – K</td><td>39,95 &gt; 39,10</td><td>18 &lt; 19</td><td>Ar soy gazlarla, K alkali metallerle aynı sütunda olmalı</td></tr>
    <tr><td>Co – Ni</td><td>58,93 &gt; 58,69</td><td>27 &lt; 28</td><td>Co 9. grupta (4s² 3d⁷), Ni 10. grupta (4s² 3d⁸)</td></tr>
    <tr><td>Te – I</td><td>127,6 &gt; 126,9</td><td>52 &lt; 53</td><td>I halojenlerle (Cl, Br) aynı sütunda olmalı</td></tr>
  </table>
  <p>Üç çiftte de atom numarası sırası özelliklerin istediği sırayla <b>aynıdır</b>; Mendeleyev'in sezgiyle yaptığı Te-I değişikliği böylece fiziksel bir gerekçe kazandı. Moseley'in ölçümleri, o güne kadar sıralamada eksik kalan yerleri de kesin olarak gösterdi: atom numarası 43, 61, 72 ve 75 olan elementler henüz bulunmamıştı. Bunlar sonraki yıllarda bulundu; 43 numaralı teknesyum yapay olarak elde edilen ilk elementtir. Moseley 1915'te Çanakkale Savaşı'nda 27 yaşında hayatını kaybetti.</p>
  <div class="box warn"><div class="t">Tuzak: "Mendeleyev atom numarasına göre sıraladı"</div>Mendeleyev'in elinde atom numarası diye bir bilgi yoktu; elektron 1897'de, çekirdek 1911'de bulundu. Onun ölçütü <b>atom kütlesi + özellik benzerliği</b>, Moseley'den sonraki ölçüt <b>atom numarası</b>dır. Bir başka tuzak: "Modern tabloda kütle hep artar". Hayır, Ar-K, Co-Ni ve Te-I çiftlerinde atom numarası artarken kütle azalır.</div>
  <div class="sim">
    <h3>Sıralama ölçütü: atom kütlesi mi, atom numarası mı?</h3>
    <div class="hint">Al'den (Z = 13) Zn'ye (Z = 30) kadar 18 element iki ölçütle sıralanır. Kartların üstündeki sayı, o sıradaki elementin tabloda düşeceği <b>sütun</b>dur; kartın altında atom numarası ve atom kütlesi yazar. Alttaki grafik, Moseley yasasıyla hesaplanmış X-ışını frekansının karekökünü (√f) sıraya göre çizer. "Atom kütlesine göre" düğmesine bas: hangi kartlar kırmızıya döndü, grafikte ne oldu? Kaydırıcıyla tek tek elementleri incele.</div>
    <div class="ctrl"><button class="alt" id="srtMass">Atom kütlesine göre (Mendeleyev)</button><button id="srtZ">Atom numarasına göre (Moseley)</button></div>
    <div class="ctrl"><label>Sıra <input type="range" id="srtI" min="1" max="18" value="6"><output id="srtIo">6</output></label></div>
    <div class="svgwrap"><svg id="srtSvg" viewBox="0 0 640 270" role="img" aria-label="İki ölçütle sıralanmış element kartları ve kök frekans grafiği"></svg></div>
    <div class="readout" id="srtOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Atom kütlesi sırasının iki yerde (K-Ar ve Ni-Co) özellik sırasıyla çeliştiğini: kütleye göre K soy gaz sütununa, Ar alkali metal sütununa düşer. Moseley'in ölçtüğü √f ise atom numarasıyla kusursuz bir doğru çizer; her adımda aynı miktarda artar. Doğrunun kırılmadan ilerlemesi, atom numarasının elementlerin "gerçek" sıra numarası olduğunun kanıtıdır.</div>

  <h3>3.4 Metaller, ametaller, yarımetaller ve soy gazlar</h3>
  <p>Elementler fiziksel ve kimyasal özelliklerine göre gruplanabilir. Bu derste dört sınıf kullanacağız: <b>metal, ametal, yarımetal, soy gaz</b>. (Bazı kaynaklar soy gazları ametallerin içinde sayar.) Tabloda p bloğunda basamak biçiminde çizilen <b>merdiven çizgisi</b> (B, Si, Ge, As, Sb, Te boyunca) metalleri ametallerden ayırır: metaller solda, ametaller sağ üstte, yarımetaller çizginin iki yanındadır. Elementlerin büyük çoğunluğu (yaklaşık beşte dördü) metaldir.</p>
  <table>
    <tr><th>Özellik</th><th>Metal</th><th>Ametal</th><th>Yarımetal</th></tr>
    <tr><td>Görünüş</td><td>parlak (metalik parlaklık)</td><td>genelde mat</td><td>metal gibi parlak</td></tr>
    <tr><td>Isı ve elektrik iletkenliği</td><td>iyi iletken</td><td>kötü iletken (grafit hariç)</td><td>metalden az, ametalden çok; yarı iletken</td></tr>
    <tr><td>İşlenebilirlik</td><td>tel ve levha hâline gelir (dövülebilir)</td><td>katı olanlar kırılgan</td><td>kırılgan</td></tr>
    <tr><td>Oda koşulunda hâl</td><td>katı (cıva sıvı)</td><td>gaz (H₂, N₂, O₂, F₂, Cl₂), sıvı (Br₂), katı (C, P, S, I)</td><td>katı</td></tr>
    <tr><td>Kimyasal eğilim</td><td>elektron vererek katyon oluşturur</td><td>metallerden elektron alarak anyon oluşturur; kendi aralarında elektron ortaklaşır</td><td>ara davranış</td></tr>
    <tr><td>Örnek</td><td>Na, Mg, Al, Fe, Cu</td><td>H, C, N, O, S, Cl</td><td>B, Si, Ge, As</td></tr>
  </table>
  <p><b>Soy gazlar</b> (He, Ne, Ar, Kr, Xe, Rn) 18. gruptadır: oda koşulunda renksiz, kokusuz, <b>tek atomlu</b> gazlardır; değerlik katmanları tam dolu olduğundan tepkimeye girme eğilimleri çok düşüktür.</p>
  <div class="box warn"><div class="t">Tuzak: merdivene bitişik her element yarımetal değildir</div>Alüminyum merdiven çizgisinin hemen solundadır ama <b>metaldir</b>: parlaktır, folyo yapılır, elektriği çok iyi iletir. Yarımetaller çizgiye değen belirli elementlerdir: B, Si, Ge, As, Sb, Te (bazı kaynaklar Po ve At'yi de ekler). İki istisnayı da unutma: <b>hidrojen</b> 1. sütunda durur ama ametaldir; <b>grafit</b> bir ametal (karbon) olduğu hâlde elektriği iletir.</div>
  <div class="box def"><div class="t">Fen lisesi: yarı iletken ne demek?</div>Metallerin elektrik iletkenliği sıcaklık arttıkça <b>azalır</b>; silisyum ve germanyum gibi yarımetallerinkiyse sıcaklık arttıkça <b>artar</b>. Ayrıca çok az miktarda başka element katılarak (katkılama, H5) iletkenlikleri istenen düzeye ayarlanabilir. Telefonların işlemcileri ve güneş panelleri bu yüzden silisyum üzerine kurulur; germanyum ise fiber optik kabloların camında kırma indisini ayarlamak için kullanılır.</div>

  <h3>3.5 Grup aileleri: alkali, toprak alkali, halojen, soy gaz</h3>
  <p>Aynı gruptaki elementler aynı değerlik desenine sahip olduğundan (H5) benzer tepkimeler verir. Bazı grupların özel adları vardır:</p>
  <table>
    <tr><th>Grup</th><th>Aile</th><th>Değerlik deseni</th><th>Tipik davranış</th><th>Ortak özellikler</th></tr>
    <tr><td>1 (1A)</td><td><b>Alkali metaller</b>: Li, Na, K, Rb, Cs, Fr</td><td>ns¹</td><td>1 e⁻ verir → X⁺</td><td>Yumuşak (bıçakla kesilir), parlak, hafif; Li, Na, K sudan hafiftir. Çok etkin: havada hızla kararır, suyla tepkimeye girip H₂ açığa çıkarır. Doğada serbest hâlde bulunmaz; gazyağı ya da parafin yağı altında saklanır. Alev renkleri: Li kırmızı, Na sarı, K leylak.</td></tr>
    <tr><td>2 (2A)</td><td><b>Toprak alkali metaller</b>: Be, Mg, Ca, Sr, Ba, Ra</td><td>ns²</td><td>2 e⁻ verir → X²⁺</td><td>Aynı periyottaki alkali metalden daha sert ve erime noktası daha yüksektir (Na 97,8 °C, Mg 650 °C). Daha az etkindir: Be suyla tepkime vermez, Mg soğuk suyla çok yavaş, Ca belirgin tepkime verir. Mg yanınca göz kamaştırıcı beyaz ışık verir; Sr bileşikleri alevi kırmızıya, Ba bileşikleri yeşile boyar.</td></tr>
    <tr><td>17 (7A)</td><td><b>Halojenler</b>: F, Cl, Br, I, At</td><td>ns² np⁵</td><td>1 e⁻ alır → X⁻</td><td>Ametaldir; iki atomlu moleküller (X₂) hâlinde bulunur. Oda koşulunda F₂ açık sarı gaz, Cl₂ sarımsı yeşil gaz, Br₂ kırmızımsı kahverengi sıvı, I₂ gri-siyah katıdır (ısıtılınca mor buhar verir). "Halojen" Yunanca "tuz oluşturan" demektir: metallerle tuz (NaCl, KI) oluşturur. En etkin ametal flordur.</td></tr>
    <tr><td>18 (8A)</td><td><b>Soy gazlar</b>: He, Ne, Ar, Kr, Xe, Rn</td><td>ns² np⁶ (He 1s²)</td><td>elektron alıp verme eğilimi çok düşük</td><td>Renksiz, kokusuz, tek atomlu gazlar. He balonlarda (havadan hafif, yanmaz), Ne tabelalarda, Ar kaynakta ve ampullerde koruyucu gaz olarak kullanılır. Havanın yaklaşık %0,93'ü argondur. Rn radyoaktiftir.</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: hidrojen bir alkali metal değildir</div>Hidrojen (1s¹) dizilimi yüzünden 1. sütunun başında gösterilir; ama renksiz bir gazdır, iki atomlu moleküller (H₂) oluşturur ve <b>ametaldir</b>. "1. grup = alkali metaller" denildiğinde hidrojen dışarıda kalır. Benzer biçimde helyum 18. gruptadır, toprak alkali değildir (H5).</div>
  <div class="sim">
    <h3>Grup aileleri kartları</h3>
    <div class="hint">Bir aile seç; kart ailenin değerlik desenini, iyon yükünü ve ortak özelliklerini gösterir. Üyeler oda koşulundaki hâllerine göre renklendirilir (halojenlerde kendi renkleriyle). Kaydırıcıyla üyeleri tek tek incele: aşağı indikçe ne değişiyor, ne aynı kalıyor? Hidrojenin hangi kartta neden "konuk" olduğuna bak.</div>
    <div class="ctrl" id="famBtns"></div>
    <div class="ctrl"><label>Üye <input type="range" id="famI" min="1" max="6" value="1"><output id="famIo">1</output></label></div>
    <div class="svgwrap"><svg id="famSvg" viewBox="0 0 640 150" role="img" aria-label="Seçilen ailenin üyeleri"></svg></div>
    <div class="readout" id="famOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir ailenin bütün üyelerinde aynı kalanın değerlik deseni ve iyon yükü olduğunu (1A: ns¹, X⁺; 2A: ns², X²⁺; 7A: ns² np⁵, X⁻; 8A: dolu katman), değişenin ise fiziksel özellikler ve etkinlik olduğunu. Halojenlerde aşağı indikçe hâl gazdan sıvıya ve katıya, renk açık sarıdan gri-siyaha döner; alkali metallerde suyla tepkime giderek şiddetlenir. Bu eğilimlerin nedenini (atom yarıçapı, iyonlaşma enerjisi) gelecek hafta öğreneceğiz.</div>

  <h3>3.6 Fen lisesi derinliği: yer değiştirme ve "tepkimesiz" gazlar</h3>
  <p><b>Halojenlerde yer değiştirme:</b> Halojenlerin tepkime etkinliği F &gt; Cl &gt; Br &gt; I sırasıyla azalır. Daha etkin bir halojen, daha az etkin halojenin iyonundan elektronu alarak onu elementel hâle getirir: Cl₂ + 2Br⁻ → 2Cl⁻ + Br₂. Ters yönde tepkime olmaz: I₂, Br⁻ ya da Cl⁻ iyonlarıyla tepkimeye girmez. Brom endüstride deniz suyundaki ve tuzlu göllerdeki bromür iyonlarından klor gazıyla bu yolla elde edilir.</p>
  <p><b>Soy gazlar hiç mi tepkime vermez?</b> Uzun süre öyle sanıldı. 1962'de ilk soy gaz bileşiği ksenonla elde edildi; bugün XeF₂ ve XeF₄ gibi ksenon florürleri bilinir. Ancak helyum ve neonun kararlı bir bileşiği bilinmez. Doğru ifade "hiç tepkime vermez" değil, "tepkime eğilimi çok düşüktür"dür.</p>
  <p style="font-size:15px;color:var(--ink2)">Not: Alkali metallerde aşağı indikçe artan, halojenlerde ise azalan etkinliği burada gözlem olarak verdik. Nedenini açıklayan periyodik özellikler (atom yarıçapı, iyonlaşma enerjisi) gelecek haftanın konusudur.</p>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Telefonun hızlı şarj aleti: Mendeleyev'in eka-alüminyumu cebinde</h3>
    <p><b>Durum:</b> Telefonların küçük ve hızlı şarj aletlerinin bir kısmında galyum nitrür (GaN) yarı iletkenler kullanılır; LED lambaların ışık veren yongalarında da galyum bileşikleri bulunur. Saf galyum ise ilginç bir metaldir: avuçta eriyebilir.</p>
    <p><b>Kavramla bağ:</b> ₃₁Ga [Ar] 4s² 3d¹⁰ 4p¹ → 4. periyot, 13. grup (3A), alüminyumun hemen altında: Mendeleyev'in 1869 tablosundaki boşluk tam burasıydı. Galyum bir metaldir: gümüş renkli ve parlaktır, elektriği iletir.</p>
    <p><b>Hesap:</b> Mendeleyev'in atom kütlesi öngörüsü 68, ölçülen 69,7: bağıl fark |68 − 69,7| / 69,7 ≈ %2,5. Yoğunluk öngörüsü 5,9 g/cm³, ölçülen 5,9 g/cm³. "Erime noktası düşük" öngörüsü: galyum 29,8 °C'de erir; vücut sıcaklığı yaklaşık 37 °C olduğundan 37 − 29,8 = 7,2 °C fark avuçta erimesine yeter.</p>
    <p><b>Sonuç:</b> 150 yıl önce tablodaki bir boşluktan öngörülen element, bugün cebimizdeki şarj aletinin içinde. Bir sınıflandırma, doğru kurulduğunda bilinmeyeni de gösterir.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Kocaeli'nin metal atölyeleri: kaynakta argon kalkanı</h3>
    <p><b>Durum:</b> Kocaeli'deki otomotiv yan sanayisinde ve metal işleme atölyelerinde yaygın kaynak yöntemlerinin bazılarında erimiş metal, argon gazıyla örtülür. Amaç, sıcak metalin havadaki oksijen ve nemle tepkimeye girip kaynağın zayıflamasını önlemektir.</p>
    <p><b>Kavramla bağ:</b> ₁₈Ar [Ne] 3s² 3p⁶ → 18. grup (8A), soy gaz. Değerlik katmanı tam dolu olduğundan elektron alıp verme eğilimi çok düşüktür; erimiş metal sıcaklığında bile tepkimeye girmez.</p>
    <p><b>Hesap:</b> Aynı koşulda (0 °C, 1 atm) argonun yoğunluğu 1,784 g/L, havanınki 1,293 g/L: 1,784 / 1,293 ≈ 1,38. Argon havadan yaklaşık 1,38 kat yoğun olduğu için kaynak bölgesinin üzerinde bir "örtü" oluşturur. Üstelik havanın yaklaşık %0,93'ü argondur; sıvılaştırılmış havadan ayrılarak ucuza elde edilir.</p>
    <p><b>Sonuç:</b> Soy gazların "tembelliği" sanayide bir üstünlüktür. Aynı nedenle akkor ampullerin içine de argon doldurulur: sıcak flaman tepkimeye girmez.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Kartepe yolunda buzlanma ve şebeke suyu: tuz yapan aile</h3>
    <p><b>Durum:</b> Kışın Kartepe yolunda buzlanmaya karşı yollara tuz serpilir; bunun için sodyum klorür (NaCl) ve kalsiyum klorür (CaCl₂) kullanılır. Şehirlerin şebeke suyu ise mikroplara karşı klorla dezenfekte edilir.</p>
    <p><b>Kavramla bağ:</b> ₁₇Cl [Ne] 3s² 3p⁵ → 7A, halojen: bir elektron alarak Cl⁻ olur. ₁₁Na [Ne] 3s¹ → 1A, alkali metal: bir elektron vererek Na⁺ olur. ₂₀Ca [Ar] 4s² → 2A, toprak alkali metal: iki elektron vererek Ca²⁺ olur.</p>
    <p><b>Analiz:</b> Bir Na⁺ bir Cl⁻ ile yükünü dengeler → NaCl. Bir Ca²⁺'nın yükünü dengelemek için iki Cl⁻ gerekir → CaCl₂. Klor tek başına sarımsı yeşil, zehirli bir gazdır (Cl₂); suya çok küçük miktarlarda katıldığında mikropları öldürür. Tuzun içindeki klorür iyonu ise zararsızdır: element ile iyonu aynı şey değildir.</p>
    <p><b>Sonuç:</b> "Halojen" adı (tuz oluşturan) boşuna değildir: 1A ve 2A metalleriyle tuz oluşturur. Formüllerdeki 1:1 ve 1:2 oranları, grup numaralarından okunan iyon yüklerinden gelir.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Elektrikli bisikletin bataryası: neden lityum?</h3>
    <p><b>Durum:</b> Elektrikli bisikletlerin ve telefonların bataryaları lityum iyon pillerdir. Bisiklet üreticileri için bataryanın hafif olması çok önemlidir.</p>
    <p><b>Kavramla bağ:</b> ₃Li [He] 2s¹ → 2. periyot, 1A: alkali metal. Tek değerlik elektronunu kolayca verir ve Li⁺ iyonu oluşturur; pilde enerji, Li⁺ iyonlarının elektrotlar arasında taşınmasıyla depolanır.</p>
    <p><b>Hesap:</b> Lityumun yoğunluğu 0,534 g/cm³, demirinki 7,874 g/cm³: 7,874 / 0,534 ≈ 14,7. Aynı hacimdeki lityum demirden yaklaşık 15 kat hafiftir; lityum en düşük yoğunluklu metaldir ve suda yüzer. Alkali metallerin bu hafifliği ve tek elektron verme kolaylığı onu pil için ideal yapar.</p>
    <p><b>Sonuç:</b> Bataryanın kimyası, tablonun en solundaki ailenin ortak özelliklerine (ns¹, X⁺, düşük yoğunluk) dayanır. Ama aynı aile özelliği bir uyarı da taşır: alkali metaller suyla tepkimeye girer, bu yüzden lityum metali nemden korunarak işlenir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Mendeleyev boşluk tahmini oyunu</h3>
    <div class="hint">Bir boşluk seç: eka-alüminyum ya da eka-silisyum. Ortadaki "?" hücresinin dört komşusunun atom kütleleri verilmiştir (oyunda bugünkü değerler kullanılır; Mendeleyev'in elindeki değerler biraz farklıydı). Kaydırıcıyla (ince ayar için −0,5 ve +0,5 düğmeleriyle) atom kütlesi tahminini yap; istersen "üst-alt" ve "sol-sağ" ortalamalarını ipucu olarak aç. Sonra "Tahmini kontrol et"e bas. Son adım: grup arkadaşının oksit formülüne bakarak boşluktaki elementin oksit formülünü seç.</div>
    <div class="ctrl" id="ekaBtns"></div>
    <div class="ctrl"><label>Tahminin <input type="range" id="ekaM" min="20" max="130" step="0.5" value="70"><output id="ekaMo">70,0</output></label><button class="alt" id="ekaMm" aria-label="Tahmini 0,5 azalt">−0,5</button><button class="alt" id="ekaMp" aria-label="Tahmini 0,5 artır">+0,5</button></div>
    <div class="ctrl"><button class="alt" id="ekaV">İpucu: üst-alt ortalaması</button><button class="alt" id="ekaH">İpucu: sol-sağ ortalaması</button><button id="ekaChk">Tahmini kontrol et</button></div>
    <div class="svgwrap"><svg id="ekaSvg" viewBox="0 0 640 250" role="img" aria-label="Boşluk ve dört komşusu, sayı doğrusunda tahmin"></svg></div>
    <div class="readout" id="ekaOut" style="display:block"></div>
    <div id="ekaOxQ"></div>
    <div id="ekaTbl"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Mendeleyev'in öngörü yönteminin özünü: tabloda bir elementin özellikleri, komşularının özellikleri arasında yer alır. Dört komşunun ortalaması ölçülen değere %1'den daha yakın sonuç verir. Oksit formülü ise grup arkadaşından okunur (Al₂O₃ → Ga₂O₃, SiO₂ → GeO₂): aynı gruptaki elementler aynı tür bileşikler oluşturur. Öngörünün değeri, sonradan yapılan ölçümlerle sınanabilir olmasındadır.</div>
  <div class="sim">
    <h3>Metal mi, ametal mi, yarımetal mi?</h3>
    <div class="hint">Önce bir sınıf seç, sonra tablodaki hücrelere dokunarak boya; üstteki sütun numarasına dokunursan o sütunun tamamı boyanır. Dokunduğun elementin gözlenebilir özellikleri (görünüş, iletkenlik, işlenebilirlik, hâl) altta yazılır: sınıfı bu özelliklerden çıkar. "Kontrol et" kaç hücrenin doğru olduğunu ve ilk hatanın nedenini söyler; "Merdiven çizgisi" metal-ametal sınırını çizer. Hidrojene, alüminyuma ve germanyuma dikkat!</div>
    <div class="ctrl" id="mamPal"></div>
    <div class="svgwrap"><svg id="mamSvg" viewBox="0 0 640 214" role="img" aria-label="Sınıflandırılacak ilk 36 element"></svg></div>
    <div class="ctrl"><button id="mamChk">Kontrol et</button><button class="alt" id="mamStair">Merdiven çizgisi</button><button class="alt" id="mamShow">Çözümü göster</button><button class="alt" id="mamClr">Temizle</button></div>
    <div class="readout" id="mamInfo" style="display:block">Bir sınıf seç ve bir hücreye dokun.</div>
    <div class="readout" id="mamOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Metallerin tablonun solunu ve ortasını kapladığını (ilk 36 elementin 18'i), ametallerin sağ üstte toplandığını, yarımetallerin (B, Si, Ge, As) merdiven çizgisinin iki yanında durduğunu ve soy gazların 18. sütunu doldurduğunu. Sınıf, tablodaki yerden tahmin edilebilir; ama gerçek ölçüt gözlenebilir özelliklerdir. İstisnalar (1. sütundaki ametal H, merdivene bitişik metal Al, iletken ametal grafit) yerin tek başına yetmediğini gösterir.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) "Sıralama ölçütü" simülasyonunda kütle sırasına geçince √f grafiğinde kaç kırılma görüyorsun? Her kırılma hangi element çiftine karşılık geliyor? &nbsp; 2) Boşluk oyununda dört komşunun ortalaması mı, yalnız üst-alt ortalaması mı ölçülen değere daha yakın? Neden? &nbsp; 3) "Grup aileleri kartları"nda halojenlerin hâli aşağı doğru nasıl değişiyor? 7A'nın bütün üyelerinde aynı kalan özellik ne? &nbsp; 4) Metal-ametal tablosunda 2., 3. ve 4. periyotlarda ilk ametal (ya da yarımetal) hangi sütunda başlıyor?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · ₁₁Na, ₁₄Si, ₁₇Cl ve ₁₈Ar elementlerini sınıflandır</h3>
    <ol class="steps">
      <li>Dördü de 3. periyottadır. Sütunlar: Na 1, Si 14, Cl 17, Ar 18 (H5 yöntemiyle: Na 3s¹ → 1; Si 3s² 3p² → 14; Cl 3s² 3p⁵ → 17; Ar 3s² 3p⁶ → 18).<div class="why">Önce yer: sınıflar tabloda bölgeler hâlinde toplanır.</div></li>
      <li>Na merdivenin solunda → <b>metal</b> (parlak, yumuşak, iletken). Si merdivene değer → <b>yarımetal</b> (parlak ama kırılgan, yarı iletken).<div class="why">Yarımetaller merdiven çizgisinin iki yanındaki belirli elementlerdir: B, Si, Ge, As, Sb, Te.</div></li>
      <li>Cl sağ üstte → <b>ametal</b> (sarımsı yeşil gaz, iletmez). Ar 18. sütunda → <b>soy gaz</b> (renksiz, tek atomlu, tepkime eğilimi çok düşük).<div class="why">Bir periyotta soldan sağa metal → yarımetal → ametal → soy gaz sırası görülür.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · ₃Li, ₂₀Ca, ₃₅Br ve ₃₆Kr hangi ailededir, nasıl davranır?</h3>
    <ol class="steps">
      <li>Li [He] 2s¹ → 1A: <b>alkali metal</b>; bir elektron verir → Li⁺. Ca [Ar] 4s² → 2A: <b>toprak alkali metal</b>; iki elektron verir → Ca²⁺.<div class="why">s bloğunda grup = ns elektron sayısı; A grubunda bu sayı verilen elektron sayısıdır.</div></li>
      <li>Br [Ar] 4s² 3d¹⁰ 4p⁵ → 17. grup (7A): <b>halojen</b>; bir elektron alır → Br⁻ ([Kr] dizilimi). Oda koşulunda kırmızımsı kahverengi bir sıvıdır.<div class="why">ns² np⁵ deseni bir eksik elektronla soy gaz dizilimine ulaşır.</div></li>
      <li>Kr [Ar] 4s² 3d¹⁰ 4p⁶ → 18. grup (8A): <b>soy gaz</b>; değerlik katmanı dolu, tek atomlu gaz; elektron alıp verme eğilimi çok düşüktür.<div class="why">Ailenin adı değerlik deseninden okunur; aynı desen aynı davranış demektir.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Eka-alüminyumun atom kütlesini komşulardan tahmin et</h3>
    <ol class="steps">
      <li>Boşluğun üstünde Al (26,98), altında In (114,82) vardır: üst-alt ortalaması (26,98 + 114,82) / 2 = <b>70,90</b>.<div class="why">Aynı gruptaki elementlerin özellikleri yukarıdan aşağıya düzenli değişir; ortadaki değer uçların arasındadır (Döbereiner'in üçlü fikri).</div></li>
      <li>Solunda Zn (65,38), sağında Ge (72,63) vardır: sol-sağ ortalaması (65,38 + 72,63) / 2 ≈ <b>69,01</b>. Dört komşunun ortalaması (70,90 + 69,01) / 2 ≈ <b>69,95</b>.<div class="why">Periyot boyunca da kütle düzenli artar; iki yönü birleştirmek tek yönün hatasını azaltır.</div></li>
      <li>Ölçülen değer (galyum) 69,72: tahminin bağıl farkı |69,95 − 69,72| / 69,72 ≈ %0,3. Mendeleyev'in kendi öngörüsü 68'di (%2,5).<div class="why">Mendeleyev germanyumun kütlesini bilmiyordu; o da boştu. Bugünkü değerlerle yöntemin gücü daha açık görünür.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Kütle sırası neden yetmez? Ar-K ve Co-Ni</h3>
    <ol class="steps">
      <li>Ar 39,95, K 39,10: kütleye göre K önce gelir. Co 58,93, Ni 58,69: kütleye göre Ni önce gelir.<div class="why">Atom kütlesi izotopların ortalamasıdır; ağır izotopu bol olan bir element, atom numarası büyük komşusundan ağır olabilir.</div></li>
      <li>Kütleye göre dizilseydi K, Cl'den sonraki sütuna yani soy gazların sütununa; Ar ise alkali metallerin sütununa düşerdi. Bu, iki elementin bilinen özellikleriyle açıkça çelişir.<div class="why">Tablonun amacı benzer özellikteki elementleri aynı sütunda toplamaktır.</div></li>
      <li>Atom numaraları: Ar 18 &lt; K 19; Co 27 &lt; Ni 28. Atom numarasına göre sıralama, özelliklerin istediği sırayı verir: Ar 18. grup, K 1. grup; Co 9. grup (4s² 3d⁷), Ni 10. grup (4s² 3d⁸).<div class="why">Moseley'in ölçütü çelişkiyi ortadan kaldırdı: tabloyu belirleyen proton sayısıdır.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Kα frekansı ₁₁Na'nınkinin 4 katı olan elementi bul</h3>
    <ol class="steps">
      <li>Moseley ilişkisi: √f = k · (Z − 1) → f ∝ (Z − 1)². Oran yazılır: f<sub>X</sub> / f<sub>Na</sub> = (Z<sub>X</sub> − 1)² / (11 − 1)² = 4.<div class="why">k sabiti bütün elementler için aynıdır; oran alınınca sadeleşir.</div></li>
      <li>(Z<sub>X</sub> − 1)² = 4 · 100 = 400 → Z<sub>X</sub> − 1 = 20 → <b>Z<sub>X</sub> = 21</b>.<div class="why">Frekans karesel arttığı için frekansın 4 katı, (Z − 1) değerinin 2 katı demektir; Z'nin 2 katı (22) değildir.</div></li>
      <li>Z = 21 skandiyumdur: Mendeleyev'in "eka-bor" diye öngördüğü ve 1879'da bulunan element. Kontrol: (21 − 1)² / (11 − 1)² = 400 / 100 = 4 ✓.<div class="why">Moseley bu ilişkiyle her elementin atom numarasını ölçümden belirleyebildi ve eksik numaraları gösterdi.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Eka-silisyum öngörüsünü germanyumla sına</h3>
    <ol class="steps">
      <li>Atom kütlesi: öngörü 72, ölçüm 72,6 → |72 − 72,6| / 72,6 ≈ %0,9. Yoğunluk: öngörü 5,5 g/cm³, ölçüm 5,3 g/cm³ → |5,5 − 5,3| / 5,3 ≈ %3,4.<div class="why">Bağıl fark, farkın ölçülen değere oranıdır; farklı birimlerdeki öngörüleri karşılaştırmayı sağlar.</div></li>
      <li>Oksit formülü: eka-silisyum silisyumun grubunda olduğundan formül SiO₂ gibi EsO₂ öngörüldü; germanyumun oksidi <b>GeO₂</b>'dir ✓. Klorürü EsCl₄ öngörüldü; GeCl₄ ✓.<div class="why">Aynı gruptaki elementler aynı değerlik desenine (ns² np²) sahip olduğundan aynı tür bileşikler oluşturur.</div></li>
      <li>Sonuç: öngörüler hem nicel (%1-4 içinde) hem nitel (formüller) olarak doğrulandı. Bu başarı, tablonun yalnız bir liste değil, sınanabilir bir kuram olduğunu gösterdi ve tablonun kabul görmesini hızlandırdı.<div class="why">Bilimde bir modelin gücü, henüz bilinmeyen hakkında sınanabilir öngörü yapabilmesiyle ölçülür.</div></li>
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
    <div class="card"><b>Mendeleyev (1869)</b>Ölçüt: artan atom kütlesi + benzer özellikler aynı sütunda. Boşluklar bıraktı ve öngördü: eka-alüminyum → Ga (1875), eka-bor → Sc (1879), eka-silisyum → Ge (1886). Te'yi I'dan önce koydu.</div>
    <div class="card"><b>Moseley (1913)</b>X-ışını frekansı: √f ∝ (Z − 1). Sıra numarası = çekirdek yükü = atom numarası. Modern periyodik yasa: özellikler atom numarasının periyodik fonksiyonudur. Ar-K, Co-Ni, Te-I çelişkileri çözüldü.</div>
    <div class="card"><b>Metal · ametal · yarımetal · soy gaz</b>Metal: parlak, iletken, işlenebilir, katyon (Hg sıvı). Ametal: mat, kötü iletken, kırılgan (grafit iletir; Br sıvı; H ametal). Yarımetal: B, Si, Ge, As, Sb, Te; parlak, kırılgan, yarı iletken. Soy gaz: tek atomlu, tepkime eğilimi çok düşük.</div>
    <div class="card"><b>Grup aileleri</b>1A alkali (ns¹, X⁺, suyla H₂; H hariç) · 2A toprak alkali (ns², X²⁺, daha az etkin, daha sert) · 7A halojen (ns² np⁵, X⁻, X₂ molekülü; F₂ Cl₂ gaz, Br₂ sıvı, I₂ katı) · 8A soy gaz (dolu katman; He, Ne, Ar kullanımları).</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Mendeleyev'in elementleri atom numarasına ya da elektron dizilimine göre sıraladığını sanmak: o dönemde elektron ve çekirdek bilinmiyordu; ölçüt atom kütlesi ve özellik benzerliğiydi.</li>
    <li>Modern tabloda atom kütlesinin her zaman arttığını sanmak: Ar (39,95) &gt; K (39,10), Co &gt; Ni, Te &gt; I; sırayı atom numarası belirler.</li>
    <li>Merdiven çizgisine bitişik her elementi yarımetal saymak: Al metaldir; yarımetaller B, Si, Ge, As, Sb, Te'dir. "Yarımetal = metal ile ametalin karışımı" da yanlıştır; bunlar ara özellikli elementlerdir.</li>
    <li>Hidrojeni alkali metal, helyumu toprak alkali saymak; "alkali" (1A) ile "toprak alkali"yi (2A) karıştırmak.</li>
    <li>Halojenlerin hepsini gaz sanmak (Br₂ sıvı, I₂ katı) ya da soy gazlar için "hiçbir koşulda bileşik oluşturmaz" demek (ksenon florürleri bilinir; doğru ifade "tepkime eğilimi çok düşük").</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Hafta 7: <b>periyodik özellikler I (atom yarıçapı ve iyonlaşma enerjisi)</b>. Bu hafta alkali metallerin aşağı doğru daha şiddetli tepkime verdiğini, halojenlerin ise aşağı doğru daha az etkin olduğunu gözlem olarak gördük. Gelecek hafta nedenini soracağız: atomun büyüklüğü bir grupta ve periyotta nasıl değişir, bir atomdan elektron koparmak neden bazı elementlerde çok kolay, bazılarında çok zordur? Hazırlık: "Grup aileleri kartları"nda 1A ve 7A üyelerini yukarıdan aşağıya incele ve her birinin değerlik elektronlarının hangi katmanda (n) olduğunu yaz.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# =====================================================================
# 3) Hatırlatma ve test
# =====================================================================
MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> ₃₁Ga atomunun dizilimi [Ar] 4s² 3d¹⁰ 4p¹\'dir. Galyumun periyodik tablodaki yeri hangisidir?',"o":['4. periyot, 13. grup (3A)','4. periyot, 1. grup (1A)','4. periyot, 3. grup (3B)','3. periyot, 13. grup (3A)'],"a":0,"e":'En büyük n = 4 → 4. periyot; son elektron 4p → p bloğu; grup = 10 + (2 + 1) = 13 → 3A. Kontrol: 18 + 13 = 31 ✓. 1A yalnız 4p¹\'e bakmaktır; 3B, A/B harfini karıştırmaktır; 3. periyot 3d\'nin n\'sine bakmaktır. Bu hafta: Mendeleyev tam bu yeri, alüminyumun altını, boş bırakıp burada bulunması gereken elemente "eka-alüminyum" adını verdi; galyum 1875\'te bulundu.'},
 {"s":'<span class="tag">2 hafta önce</span> ₉F atomunun temel hâl elektron dizilimi hangisidir?',"o":['1s² 2s² 2p⁵','1s² 2s² 2p⁶','1s² 2s¹ 2p⁶','1s² 2p⁷'],"a":0,"e":'9 elektron: 1s² (2) → 2s² (4) → 2p⁵ (9). 1s² 2s² 2p⁶ 10 elektronludur (F⁻ iyonu); 2s¹ 2p⁶ Aufbau sırasını bozar; p alt kabuğu en çok 6 elektron alır, 2p⁷ olamaz. Bu hafta: ns² np⁵ deseni halojenlerin (7A) ortak dizilimidir.'},
 {"s":'<span class="tag">4 hafta önce</span> Mendeleyev periyodik tablosunu 1869\'da yayımladığında aşağıdakilerden hangisi henüz bilinmiyordu?',"o":['Elektronun varlığı','Birçok elementin atom kütlesi','Dalton\'un atom teorisi','Oksijen elementi'],"a":0,"e":'Elektron, Thomson\'un katot ışını deneyleriyle 1897\'de keşfedildi; çekirdek 1911\'de (Rutherford) ortaya kondu. Atom kütleleri ölçülüyordu ve Mendeleyev tablosunu bunlara dayandırdı; Dalton\'un teorisi 1800\'lerin başından beri biliniyordu; oksijen 1770\'lerde bulunmuştu. Bu yüzden Mendeleyev atom numarasını kullanamazdı.'}]

QUIZ_L=[
 # --- temel (4) ---
 {"s":'Mendeleyev 1869\'da hazırladığı periyodik tabloda elementleri temel olarak hangi ölçüte göre sıraladı?',"o":['Artan atom kütlesine ve benzer özelliklere göre','Artan atom numarasına göre','Değerlik elektronlarını içeren dizilimlerine göre','Oda koşulundaki fiziksel hâllerine göre'],"a":0,"e":'Mendeleyev atom kütlesini temel aldı ve kimyasal özellikleri benzer elementleri aynı sütuna koydu; gerektiğinde sırayı özelliğe göre değiştirdi (Te-I). Atom numarası ölçütü Moseley\'in 1913 çalışmalarıyla geldi; elektron 1897\'de keşfedildiği için dizilim kullanılamazdı; fiziksel hâl sıralama ölçütü değildir.'},
 {"s":'Modern periyodik tabloda elementler hangi niceliğe göre artan sırayla dizilir?',"o":['Atom numarası (proton sayısı)','Atom kütlesi','Nötron sayısı','Değerlik elektronlarının sayısı'],"a":0,"e":'Moseley\'den (1913) bu yana sıra numarası çekirdek yükü, yani atom numarasıdır. Atom kütlesi sırası Ar-K, Co-Ni ve Te-I çiftlerinde bozulur; nötron sayısı aynı elementin izotoplarında bile farklıdır; değerlik elektronu sayısı periyot boyunca artar ama her periyotta yeniden başlar.'},
 {"s":'Aşağıdaki elementlerden hangisi <b>yarımetaldir</b>?',"o":['₁₄Si (silisyum)','₁₃Al (alüminyum)','₁₆S (kükürt)','₁₈Ar (argon)'],"a":0,"e":'Si merdiven çizgisine değen yarımetallerdendir (B, Si, Ge, As, Sb, Te): metal gibi parlak ama kırılgandır, elektriği metallerden az iletir. Al merdivenin hemen solunda olsa da metaldir (parlak, işlenebilir, iyi iletken); S ametaldir; Ar soy gazdır.'},
 {"s":'Aşağıdaki grup–aile eşleştirmelerinden hangisi doğrudur?',"o":['17. grup (7A) – halojenler','1. grup (1A) – toprak alkali metaller','2. grup (2A) – alkali metaller','18. grup (8A) – halojenler'],"a":0,"e":'1A alkali metaller (ns¹), 2A toprak alkali metaller (ns²), 7A halojenler (ns² np⁵), 8A soy gazlardır (ns² np⁶). "Alkali" ile "toprak alkali" adları sık karıştırılır; halojenler soy gazların hemen solundadır.'},
 # --- orta (5) ---
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Kocaeli\'deki metal işleme atölyelerinde bazı kaynak yöntemlerinde erimiş metal, havadaki oksijenle tepkimeye girmesin diye argon gazıyla örtülür.<br>Bu iş için argonun seçilmesinin temel nedeni hangisidir?',"o":['Değerlik katmanı dolu, tepkime eğilimi çok düşük bir soy gazdır','Havadan hafif olduğu için kaynak bölgesinden hızla uzaklaşır','Bir halojen olduğu için metal yüzeyindeki pası çözüp temizler','Bir metal olduğu için erimiş metale karışıp onu sertleştirir'],"a":0,"e":'Argon 18. grupta (8A) bir soy gazdır: [Ne] 3s² 3p⁶, değerlik katmanı tam dolu; tepkimeye girme eğilimi çok düşüktür. Argon havadan ağırdır (aynı koşulda yaklaşık 1,38 kat yoğun), bu yüzden bölgeyi örter; halojen ya da metal değildir.'},
 {"s":'Mendeleyev, atom kütlesi daha büyük olan tellürü (Te: 127,6) iyottan (I: 126,9) önce yerleştirdi; böylece iyot, klor ve bromla aynı sütuna düştü. Bu yerleşim bugün hangi bilgiyle doğrulanır?',"o":['Tellürün atom numarası (52) iyodunkinden (53) küçüktür','Tellürün atom kütlesi aslında iyodunkinden küçüktür','Tellür ve iyot aynı gruptadır, sıraları önemsizdir','Tellür bir halojendir, iyot ise bir soy gazdır'],"a":0,"e":'Modern tabloda sıra atom numarasıyla belirlenir: Te 52, I 53. Te\'nin atom kütlesi gerçekten büyüktür (127,6 > 126,9); Mendeleyev kütlenin yanlış ölçüldüğünü sanmıştı ama ölçüm doğruydu. Te 16. grupta (6A), I 17. grupta (7A, halojen) yer alır.'},
 {"s":'X, Y ve Z elementlerinin bazı özellikleri:<br>X: gri ve parlak ama kırılgan; elektriği metallerden az, ametallerden çok iletir.<br>Y: sarı, mat ve kırılgan; elektriği iletmez.<br>Z: parlak; tel ve levha hâline getirilebilir; elektriği iyi iletir.<br>Bu elementler için hangi sınıflandırma doğrudur?',"o":['X yarımetal, Y ametal, Z metal','X metal, Y ametal, Z yarımetal','X ametal, Y yarımetal, Z metal','X yarımetal, Y metal, Z ametal'],"a":0,"e":'Parlak ama kırılgan, ara iletkenlik → yarımetal (Si gibi). Mat, kırılgan, yalıtkan → ametal (S gibi). Parlak, işlenebilir, iyi iletken → metal. Parlaklık tek başına metal olmanın kanıtı değildir: yarımetaller de parlaktır ama kırılgandır.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Mutfaktaki sofra tuzunda sodyum, Na⁺ iyonu olarak bulunur. Sodyum metali ise laboratuvarda gazyağı ya da parafin yağı içinde saklanır.<br>Sodyum metalinin bu şekilde saklanmasının nedeni hangisidir?',"o":['Havadaki oksijen ve nemle kolayca tepkimeye girmesi','Oda sıcaklığında hızla buharlaşıp kaybolması','Soy gaz dizilimine sahip olup havada kararlı olması','Işık alınca bozunup klor gazı açığa çıkarması'],"a":0,"e":'Na bir alkali metaldir ([Ne] 3s¹); tek değerlik elektronunu kolayca vererek havadaki oksijen ve su buharıyla tepkimeye girer, suyla hızlı tepkime verip H₂ açığa çıkarır. Gazyağı onu hava ve nemden yalıtır. Na soy gaz dizilimine ancak Na⁺ iyonu olunca ulaşır; buharlaşma ve ışıkla bozunma geçerli nedenler değildir.'},
 {"s":'Mendeleyev eka-silisyumun atom kütlesini komşu elementlerin değerlerinden tahmin etti. Bugünkü değerlerle aynı yöntem uygulansın: üstündeki Si 28,1; altındaki Sn 118,7; solundaki Ga 69,7; sağındaki As 74,9. Dört komşunun ortalaması yaklaşık kaçtır?',"o":['72,9','73,4','72,3','145,7'],"a":0,"e":'(28,1 + 118,7 + 69,7 + 74,9) / 4 = 291,4 / 4 ≈ 72,9. Germanyumun ölçülen atom kütlesi 72,6\'dır; Mendeleyev 72 öngörmüştü. 73,4 yalnız üst-alt, 72,3 yalnız sol-sağ ortalamasıdır; 145,7 toplamı 2\'ye bölmektir.'},
 # --- fen lisesi (3) ---
 {"s":'<b>Bilgi:</b> Atom kütleleri: Ar 39,95; K 39,10. Atom numaraları: Ar 18, K 19.<br>Elementler yalnız atom kütlesine göre sıralansaydı 3. ve 4. periyot sınırında nasıl bir sorun ortaya çıkardı?',"o":['K soy gazların sütununa, Ar alkali metallerin sütununa düşerdi','Ar ve K aynı sütuna düşer, aynı grupta yer alırdı','Hiçbir sorun çıkmazdı; iki sıralama bu elementlerde aynıdır','K halojenlerin sütununa, Ar toprak alkali metallerin sütununa düşerdi'],"a":0,"e":'Kütleye göre K (39,10) Ar\'dan (39,95) önce gelir: Cl\'den sonraki 18. sütuna tepkimeye çok yatkın bir metal (K), 1. sütuna ise tepkime eğilimi çok düşük bir gaz (Ar) düşerdi. Atom numarasına göre (18 < 19) Ar soy gazlarla, K alkali metallerle yer alır. Moseley\'in ölçütü bu çelişkiyi ortadan kaldırdı.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Brom, deniz suyundaki bromür iyonlarından klor gazıyla elde edilir: Cl₂ + 2Br⁻ → 2Cl⁻ + Br₂. Halojenlerde tepkime etkinliği F &gt; Cl &gt; Br &gt; I sırasıyla azalır; daha etkin halojen, daha az etkin halojenin iyonunu elementel hâle getirir.<br>Aşağıdaki karışımlardan hangisinde tepkime <b>beklenmez</b>?',"o":['I₂ + NaBr çözeltisi','Cl₂ + NaI çözeltisi','Br₂ + NaI çözeltisi','Cl₂ + NaBr çözeltisi'],"a":0,"e":'I, Br\'den daha az etkindir; Br⁻ iyonunu Br₂\'ye çeviremez, tepkime olmaz. Cl₂ hem I⁻ hem Br⁻ iyonlarını, Br₂ ise I⁻ iyonlarını elementel hâle getirir (Br₂ + 2I⁻ → 2Br⁻ + I₂). Etkinlik sırasının nedeni gelecek haftaların konusudur.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Telefonların bazı hızlı şarj aletlerinde galyum nitrür (GaN) yarı iletkenleri kullanılır. Galyumu 1875\'te bulan Lecoq de Boisbaudran yoğunluğunu ilk ölçümde 4,7 g/cm³ buldu. Mendeleyev, eka-alüminyum için 5,9 g/cm³ öngördüğünü belirterek örneğin yeniden incelenmesini önerdi; saflaştırılmış örnekte değer 5,9 g/cm³ çıktı.<br>Bu olay bilimin doğası hakkında en iyi hangisini gösterir?',"o":['Bir kuram, henüz yapılmamış ölçümler için sınanabilir öngörüler üretebilir','Kuramsal öngörüler her durumda ölçümlerden daha güvenilirdir','Bir ölçüm bir kez yapıldıktan sonra yinelenmesine gerek kalmaz','Mendeleyev\'in tablosu atom numarasına dayandığı için öngörüleri hep doğru çıkmıştır'],"a":0,"e":'Tablo, eka-alüminyumun özelliklerini önceden öngördü ve bu öngörü ölçümle sınandı; son sözü saf örnekle yinelenen dikkatli ölçüm söyledi. Kuram her durumda ölçümden üstün değildir; ölçümlerin yinelenmesi bilimin temelidir; Mendeleyev\'in tablosu atom kütlesine dayanıyordu.'},
 # --- açık uçlu (2) ---
 {"open":True,"s":'Kobalt (₂₇Co, atom kütlesi 58,93) ve nikel (₂₈Ni, 58,69) örneğiyle Mendeleyev\'in sıralama ölçütünü modern ölçütle karşılaştır: Elementler yalnız atom kütlesine göre dizilseydi bu ikisinin sırası nasıl olurdu? Moseley sıralamayı hangi büyüklüğe dayandırdı ve bu büyüklüğü nasıl belirledi? Modern periyodik yasayı bir cümleyle yaz.',"ans":'Kütleye göre Ni (58,69) Co\'dan (58,93) önce gelirdi. Moseley (1913) elementlerin X-ışını frekanslarını ölçtü; frekansın karekökü sıra numarasıyla doğrusal artıyordu (√f ∝ Z − 1). Bu sıra numarası çekirdeğin yükü, yani atom numarasıdır: Co 27, Ni 28. Atom numarasına göre Co önce gelir; dizilimler de bunu destekler: Co 4s² 3d⁷ → 9. grup, Ni 4s² 3d⁸ → 10. grup. Modern periyodik yasa: elementlerin özellikleri atom numaralarının periyodik bir fonksiyonudur.',"e":'Kütle sırasında Ni önce + Moseley: X-ışını frekansı, √f ∝ (Z − 1), atom numarası = çekirdek yükü + Co 27 < Ni 28 + modern periyodik yasa beklenir.'},
 {"open":True,"s":'₃Li, ₁₂Mg, ₁₇Cl ve ₁₈Ar elementlerinin her biri için grup ailesini (alkali, toprak alkali, halojen, soy gaz), sınıfını (metal, ametal, soy gaz) ve oda koşulundaki fiziksel hâlini yaz. Li ve Mg\'nin oluşturduğu iyonları, Cl\'nin oluşturduğu iyonu ve Ar\'nin neden bileşik oluşturmaya yatkın olmadığını değerlik dizilimleriyle açıkla.',"ans":'Li [He] 2s¹: 1A alkali metal, katı; 1 e⁻ verir → Li⁺ ([He]). Mg [Ne] 3s²: 2A toprak alkali metal, katı; 2 e⁻ verir → Mg²⁺ ([Ne]). Cl [Ne] 3s² 3p⁵: 7A halojen, ametal, gaz (Cl₂, sarımsı yeşil); 1 e⁻ alır → Cl⁻ ([Ar]). Ar [Ne] 3s² 3p⁶: 8A soy gaz, tek atomlu gaz; değerlik katmanı tam dolu olduğundan elektron alıp verme eğilimi çok düşüktür.',"e":'Dört aile + sınıf + hâl (katı, katı, gaz, gaz) + Li⁺, Mg²⁺, Cl⁻ ve değerlik dizilimleriyle gerekçe + Ar için dolu değerlik katmanı beklenir.'}]
assert len(QUIZ_L)==14 and sum(1 for q in QUIZ_L if not q.get('open'))==12 and sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 for q in QUIZ_L+MINI_L if not q.get('open')) and all(len(q['o'])==4 and len(set(q['o']))==4 for q in QUIZ_L+MINI_L if not q.get('open'))
_longest=sum(1 for q in QUIZ_L if not q.get('open') and all(len(q['o'][0])>len(x) for x in q['o'][1:]))
assert _longest<=4,('doğru seçenek en uzun',_longest)
# --- sayısal / olgusal cevapların yeniden hesaplanması ---
fmt1=lambda v:f'{v:.1f}'.replace('.',',')
assert MINI_L[0]['o'][0]=='4. periyot, 13. grup (3A)' and MPOS[13][1]==13 and 18+13==31
assert MINI_L[1]['o'][0]=='1s² 2s² 2p⁵' and 2+2+5==9
assert 1869<1897<1911 and MINI_L[2]['o'][0]=='Elektronun varlığı'
_q9=[28.1,118.7,69.7,74.9]
assert QUIZ_L[8]['o']==[fmt1(round(sum(_q9)/4,1)),fmt1((_q9[0]+_q9[1])/2),fmt1((_q9[2]+_q9[3])/2),fmt1(round(sum(_q9)/2,1))],QUIZ_L[8]['o']
assert round(sum(_q9),1)==291.4 and abs(sum(_q9)/4-M('Ge'))<0.3
assert MASS[52]>MASS[53] and (52,53) in INV and '(52)' in QUIZ_L[5]['o'][0] and '(53)' in QUIZ_L[5]['o'][0]
assert (18,19) in INV and MPOS[18][1]==18 and MPOS[19][1]==1
assert (27,28) in INV and MASS[27]==58.933 and MASS[28]==58.693
# Halojen yer değiştirme: etkinlik sırası F > Cl > Br > I; X₂ + Y⁻ yalnız X Y'den önceyse tepkime verir
HAL=['F','Cl','Br','I']
def reacts(x2,yion):return HAL.index(x2)<HAL.index(yion)
_mix=[('I','Br'),('Cl','I'),('Br','I'),('Cl','Br')]
assert [reacts(a,b) for a,b in _mix]==[False,True,True,True]
assert [f'{a}₂ + Na{b} çözeltisi' for a,b in _mix]==QUIZ_L[10]['o']
assert round(pct(4.7,5.9))==20 and pct(5.9,5.91)==0.2
assert MAMC[14]=='y' and MAMC[13]=='m' and MAMC[16]=='a' and MAMC[18]=='s'
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# =====================================================================
# 4) Simülasyon verileri
# =====================================================================
FAMS=[
 {'k':'1A','ad':'Alkali metaller','g':1,'desen':'ns¹','iyon':'X⁺ (1 e⁻ verir)','sinif':'metal',
  'ozet':'Yumuşak, parlak, hafif metaller; çok etkin. Havada hızla kararır, suyla tepkimeye girip hidrojen gazı açığa çıkarır ve bazik çözelti oluşturur. Doğada yalnız bileşikleri hâlinde bulunur.',
  'konuk':'Hidrojen (1s¹) bu sütunun başında gösterilir ama renksiz bir gaz ve ametaldir: alkali metal değildir.',
  'uye':[[3,'Li','Lityum','katı','Alev rengi kırmızı. Suyla ılımlı tepkime verir. En düşük yoğunluklu metal (0,534 g/cm³); pillerde kullanılır.'],
         [11,'Na','Sodyum','katı','Alev rengi sarı (sodyum buharlı sokak lambalarının sarısı). Suyla hızlı tepkime verir, su yüzeyinde koşturur.'],
         [19,'K','Potasyum','katı','Alev rengi leylak (açık mor). Suyla şiddetli tepkime verir; açığa çıkan hidrojen alev alabilir.'],
         [37,'Rb','Rubidyum','katı','Suyla potasyumdan da şiddetli tepkime verir.'],
         [55,'Cs','Sezyum','katı','Yaklaşık 28 °C\'de erir. Suyla patlayarak tepkime verir.'],
         [87,'Fr','Fransiyum','radyoaktif','Radyoaktif; doğada son derece az bulunur.']]},
 {'k':'2A','ad':'Toprak alkali metaller','g':2,'desen':'ns²','iyon':'X²⁺ (2 e⁻ verir)','sinif':'metal',
  'ozet':'Aynı periyottaki alkali metalden daha sert, erime noktası daha yüksek ve daha az etkin metaller. Bileşikleri kayaçlarda ve toprakta yaygındır.',
  'konuk':'',
  'uye':[[4,'Be','Berilyum','katı','Hafif ve sert. Suyla tepkime vermez.'],
         [12,'Mg','Magnezyum','katı','Soğuk suyla çok yavaş tepkime verir. Yanınca göz kamaştırıcı beyaz ışık verir; hafif alaşımlarda kullanılır.'],
         [20,'Ca','Kalsiyum','katı','Soğuk suyla belirgin tepkime verir, gaz çıkar. Alev rengi turuncu-kırmızı. Kemik, diş, mermer ve kireç taşında bileşikleri bulunur.'],
         [38,'Sr','Stronsiyum','katı','Bileşikleri alevi kırmızıya boyar; havai fişeklerin kırmızısı.'],
         [56,'Ba','Baryum','katı','Bileşikleri alevi yeşile boyar; havai fişeklerin yeşili.'],
         [88,'Ra','Radyum','radyoaktif','Radyoaktif.']]},
 {'k':'7A','ad':'Halojenler','g':17,'desen':'ns² np⁵','iyon':'X⁻ (1 e⁻ alır)','sinif':'ametal',
  'ozet':'İki atomlu moleküller (X₂) oluşturan, çok etkin ametaller. Metallerle tuz oluşturur ("halojen": tuz oluşturan). Etkinlik aşağı doğru azalır: F > Cl > Br > I.',
  'konuk':'',
  'uye':[[9,'F','Flor','gaz','Açık sarı gaz (F₂). En etkin ametal. Diş macunlarında florür bileşikleri bulunur.'],
         [17,'Cl','Klor','gaz','Sarımsı yeşil, zehirli gaz (Cl₂). Şebeke suyunun dezenfeksiyonunda kullanılır; sofra tuzunda Cl⁻ iyonu vardır.'],
         [35,'Br','Brom','sıvı','Kırmızımsı kahverengi sıvı (Br₂); oda koşulunda sıvı olan tek ametal. Deniz suyundaki bromürden klorla elde edilir.'],
         [53,'I','İyot','katı','Gri-siyah, parlak katı (I₂); ısıtılınca mor buhar verir. İyotlu tuzda ve yara antiseptiklerinde kullanılır.'],
         [85,'At','Astatin','radyoaktif','Radyoaktif; doğada son derece az bulunur.']]},
 {'k':'8A','ad':'Soy gazlar','g':18,'desen':'ns² np⁶ (He: 1s²)','iyon':'iyon oluşturma eğilimi çok düşük','sinif':'soy gaz',
  'ozet':'Renksiz, kokusuz, tek atomlu gazlar. Değerlik katmanları tam dolu olduğundan elektron alıp verme eğilimleri çok düşüktür. 1890\'larda bulundular ve tabloya yeni bir sütun olarak eklendiler.',
  'konuk':'',
  'uye':[[2,'He','Helyum','gaz','Havadan hafif ve yanmaz: balonlarda kullanılır. Bilinen kararlı bileşiği yoktur.'],
         [10,'Ne','Neon','gaz','Elektrik akımı geçince kırmızı-turuncu ışık verir: neon tabelalar.'],
         [18,'Ar','Argon','gaz','Havanın yaklaşık %0,93\'ü. Kaynakta ve akkor ampullerde koruyucu gaz.'],
         [36,'Kr','Kripton','gaz','Bazı özel lambalarda kullanılır.'],
         [54,'Xe','Ksenon','gaz','Araç farlarındaki ksenon lambalar. İlk soy gaz bileşiği 1962\'de ksenonla elde edildi.'],
         [86,'Rn','Radon','radyoaktif','Radyoaktif bir gaz.']]}]
for f in FAMS:
    for z,s,ad,hal,_ in f['uye']:
        if z<=56:assert SYM[z]==s,(z,s)
    if f['k'] in FAMZ:assert [u[0] for u in f['uye'] if u[0]<=36]==FAMZ[f['k']]
EKA=[
 {'ad':'Eka-alüminyum','el':'Ga','elad':'galyum','Z':31,'up':['Al',M('Al')],'dn':['In',M('In')],'lf':['Zn',M('Zn')],'rt':['Ge',M('Ge')],'meas':M('Ga'),'mend':68,
  'ox':['E₂O₃','EO₂','EO','E₂O'],'oxa':0,'oxwhy':'Grup arkadaşı alüminyumun oksidi Al₂O₃\'tür; aynı gruptaki element aynı tür oksit oluşturur → Ea₂O₃. Galyumun oksidi gerçekten Ga₂O₃\'tür.',
  'tbl':[['Atom kütlesi','yaklaşık 68','69,7'],['Yoğunluk (g/cm³)','5,9','5,9 (ilk ölçüm 4,7)'],['Erime noktası','düşük','29,8 °C'],['Oksit formülü','Ea₂O₃','Ga₂O₃'],['Bulunuşu','—','1875, Fransa (Lecoq de Boisbaudran)']]},
 {'ad':'Eka-silisyum','el':'Ge','elad':'germanyum','Z':32,'up':['Si',M('Si')],'dn':['Sn',M('Sn')],'lf':['Ga',M('Ga')],'rt':['As',M('As')],'meas':M('Ge'),'mend':72,
  'ox':['EO₂','E₂O₃','EO','E₂O₅'],'oxa':0,'oxwhy':'Grup arkadaşı silisyumun oksidi SiO₂\'dir; aynı gruptaki element aynı tür oksit oluşturur → EsO₂. Germanyumun oksidi gerçekten GeO₂\'dir.',
  'tbl':[['Atom kütlesi','yaklaşık 72','72,6'],['Yoğunluk (g/cm³)','5,5','5,3'],['Oksit formülü','EsO₂','GeO₂'],['Klorür formülü','EsCl₄','GeCl₄'],['Bulunuşu','—','1886, Almanya (Winkler)']]}]
for e in EKA:
    assert MPOS[e['Z']-1][1]==e['Z']-1-18 and SYM[e['Z']]==e['el']
    four=(e['up'][1]+e['dn'][1]+e['lf'][1]+e['rt'][1])/4
    assert abs(four-e['meas'])/e['meas']<0.01      # dört komşu ortalaması %1 içinde
    assert abs(e['mend']-e['meas'])/e['meas']<0.03
assert EKA[0]['tbl'][0][2]==fmt1(M('Ga')) and EKA[1]['tbl'][0][2]==fmt1(M('Ge'))
ADI=['','Hidrojen','Helyum','Lityum','Berilyum','Bor','Karbon','Azot','Oksijen','Flor','Neon','Sodyum','Magnezyum','Alüminyum','Silisyum','Fosfor','Kükürt','Klor','Argon','Potasyum','Kalsiyum','Skandiyum','Titanyum','Vanadyum','Krom','Mangan','Demir','Kobalt','Nikel','Bakır','Çinko','Galyum','Germanyum','Arsenik','Selenyum','Brom','Kripton']
assert len(ADI)==37

# =====================================================================
# 5) Simülasyon kodu
# =====================================================================
SIM=r"""
/* --- yardımcılar --- */
let TIMERS=[];function later(fn,ms){const t=setTimeout(fn,ms);TIMERS.push(t);return t;}
function stopAll(){TIMERS.forEach(clearTimeout);TIMERS=[];}
const SUB={'0':'₀','1':'₁','2':'₂','3':'₃','4':'₄','5':'₅','6':'₆','7':'₇','8':'₈','9':'₉'};
const sub=s=>String(s).split('').map(c=>SUB[c]||c).join('');
const tr=(v,d)=>v.toFixed(d).replace('.',',');
const SYM=__SYM__;const ADI=__ADI__;const MASS=__MASS__;
/* --- Sıralama ölçütü: atom kütlesi mi, atom numarası mı? --- */
const SRT_Z=[];for(let z=13;z<=30;z++)SRT_Z.push(z);
const SRT_COL=[13,14,15,16,17,18,1,2,3,4,5,6,7,8,9,10,11,12];
const KMOS=__KMOS__;const sqf=z=>KMOS*(z-1);
let SRT={mode:'z',i:6};
function srtOrder(){return SRT.mode==='z'?SRT_Z.slice():SRT_Z.slice().sort((a,b)=>MASS[a]-MASS[b]);}
function drawSRT(){const svg=$('#srtSvg');svg.innerHTML='';const ord=srtOrder();const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),bad=css('--bad'),ok=css('--ok'),ln=css('--line'),nv=css('--navy2');
  $('#srtMass').className=SRT.mode==='m'?'':'alt';$('#srtZ').className=SRT.mode==='z'?'':'alt';$('#srtI').value=SRT.i;$('#srtIo').value=SRT.i;
  const x0=14,cw=34;
  svg.appendChild(el('text',{x:2,y:13,'font-size':'9',fill:ink2},'sütun'));
  ord.forEach((z,k)=>{const x=x0+k*cw;const wrong=z!==SRT_Z[k];const sel=k===SRT.i-1;
    svg.appendChild(el('text',{x:x+cw/2,y:26,'text-anchor':'middle','font-size':'11','font-weight':'700',fill:wrong?bad:ink2},String(SRT_COL[k])));
    svg.appendChild(el('rect',{x:x+1,y:31,width:cw-2,height:52,rx:4,fill:wrong?bad:ok,'fill-opacity':sel?.55:.18,stroke:sel?gd:ln,'stroke-width':sel?3:1}));
    svg.appendChild(el('text',{x:x+cw/2,y:51,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:ink},SYM[z]));
    svg.appendChild(el('text',{x:x+cw/2,y:65,'text-anchor':'middle','font-size':'9.5',fill:ink2},'Z '+z));
    svg.appendChild(el('text',{x:x+cw/2,y:78,'text-anchor':'middle','font-size':'9',fill:ink2},tr(MASS[z],1)));});
  const py0=250,ph=140,ymin=55,ymax=150,Y=v=>py0-(v-ymin)/(ymax-ymin)*ph,X=k=>x0+k*cw+cw/2;
  svg.appendChild(el('line',{x1:x0,y1:py0,x2:x0+18*cw,y2:py0,stroke:ink2}));svg.appendChild(el('line',{x1:x0,y1:py0,x2:x0,y2:py0-ph-6,stroke:ink2}));
  [60,90,120,150].forEach(v=>{svg.appendChild(el('line',{x1:x0,y1:Y(v),x2:x0+18*cw,y2:Y(v),stroke:ln,'stroke-dasharray':'2 3'}));svg.appendChild(el('text',{x:x0+3,y:Y(v)-2,'font-size':'9',fill:ink2},String(v)));});
  svg.appendChild(el('text',{x:x0+40,y:py0-ph+2,'font-size':'11',fill:ink2},'√f (×10⁷ Hz^½); Moseley: √f ∝ (Z − 1)'));
  const pts=ord.map((z,k)=>X(k)+','+Y(sqf(z)/1e7)).join(' ');
  svg.appendChild(el('polyline',{points:pts,fill:'none',stroke:SRT.mode==='z'?ok:bad,'stroke-width':2.5}));
  ord.forEach((z,k)=>{const wrong=z!==SRT_Z[k];svg.appendChild(el('circle',{cx:X(k),cy:Y(sqf(z)/1e7),r:k===SRT.i-1?6:3.5,fill:wrong?bad:nv,stroke:k===SRT.i-1?gd:'none','stroke-width':2}));});
  const z=ord[SRT.i-1],wrong=z!==SRT_Z[SRT.i-1];
  let m='<b>'+(SRT.mode==='z'?'Atom numarasına göre':'Atom kütlesine göre')+'</b> · '+SRT.i+'. sıra: <b>'+sub(z)+SYM[z]+'</b> '+ADI[z]+' · Z = '+z+' · atom kütlesi '+tr(MASS[z],2)+' · √f ≈ '+tr(sqf(z)/1e7,1)+' ×10⁷ Hz^½ · düştüğü sütun: <b>'+SRT_COL[SRT.i-1]+'</b>';
  if(wrong){const why={19:'K tepkimeye çok yatkın bir alkali metaldir ama bu sırada soy gazların sütununa (18) düşer.',18:'Ar tepkime eğilimi çok düşük bir soy gazdır ama bu sırada alkali metallerin sütununa (1) düşer.',28:'Ni, Co\'nun yerine 9. sütuna düşer; dizilimi 4s² 3d⁸ olan Ni\'nin sütunu 10\'dur.',27:'Co, Ni\'nin yerine 10. sütuna düşer; dizilimi 4s² 3d⁷ olan Co\'nun sütunu 9\'dur.'}[z];m+='<br><span style="color:var(--bad)">✘ '+why+'</span>';}
  if(SRT.mode==='m')m+='<br>Kütle sırası iki yerde bozulur: <b>K-Ar</b> (39,10 &lt; 39,95) ve <b>Ni-Co</b> (58,69 &lt; 58,93). Grafik bu iki yerde kırılır: √f sıra boyunca düzgün artmıyor.';
  else m+='<br><span style="color:var(--ok)">✔ Atom numarası sırasında her element kendi sütununda; √f her adımda aynı miktarda (≈ '+tr(KMOS/1e7,2)+' ×10⁷) artar: kusursuz bir doğru.</span>';
  $('#srtOut').innerHTML=m;}
$('#srtMass').onclick=()=>{SRT.mode='m';drawSRT();};$('#srtZ').onclick=()=>{SRT.mode='z';drawSRT();};
$('#srtI').addEventListener('input',e=>{SRT.i=+e.target.value;drawSRT();});
/* --- Grup aileleri kartları --- */
const FAMS=__FAMS__;
let FM={f:0,i:1};
const STC={'katı':'#64748b','sıvı':'#b45309','gaz':'#38bdf8','radyoaktif':'#a855f7'};
const HALC={9:'#e7dd6a',17:'#a3c93a',35:'#8b2d16',53:'#4b3a5a'};
function drawFamBtns(){const box=$('#famBtns');box.innerHTML='';FAMS.forEach((f,j)=>{const b=document.createElement('button');b.className=j===FM.f?'':'alt';b.textContent=f.k+' · '+f.ad;b.dataset.fam=j;b.onclick=()=>{FM.f=j;FM.i=1;drawFamBtns();drawFam();};box.appendChild(b);});}
function drawFam(){const f=FAMS[FM.f];const n=f.uye.length;FM.i=Math.min(Math.max(1,FM.i),n);const r=$('#famI');r.max=n;r.value=FM.i;$('#famIo').value=FM.i;
  const svg=$('#famSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),ln=css('--line');
  const w=92,x0=(640-n*w)/2;
  f.uye.forEach((u,k)=>{const [z,s,ad,hal]=u;const x=x0+k*w;const sel=k===FM.i-1;const col=HALC[z]||STC[hal];
    const t=el('rect',{x:x+4,y:8,width:w-8,height:92,rx:8,fill:col,'fill-opacity':sel?.85:.35,stroke:sel?gd:ln,'stroke-width':sel?3:1,style:'cursor:pointer'});t.addEventListener('click',()=>{FM.i=k+1;drawFam();});svg.appendChild(t);
    svg.appendChild(el('text',{x:x+w/2,y:30,'text-anchor':'middle','font-size':'12',fill:sel?'#fff':ink2,'pointer-events':'none'},'Z = '+z));
    svg.appendChild(el('text',{x:x+w/2,y:62,'text-anchor':'middle','font-size':'26','font-weight':'700',fill:sel?'#fff':ink,'pointer-events':'none'},s));
    svg.appendChild(el('text',{x:x+w/2,y:88,'text-anchor':'middle','font-size':'11',fill:sel?'#fff':ink2,'pointer-events':'none'},hal));});
  let lx=20;[['katı','katı'],['sıvı','sıvı'],['gaz','gaz'],['radyoaktif','radyoaktif']].forEach(([k,t])=>{svg.appendChild(el('rect',{x:lx,y:118,width:14,height:14,rx:3,fill:STC[k],'fill-opacity':.6}));svg.appendChild(el('text',{x:lx+19,y:129,'font-size':'12',fill:ink2},t));lx+=105;});
  if(FM.f===2)svg.appendChild(el('text',{x:lx,y:129,'font-size':'12',fill:ink2},'(halojenler kendi renkleriyle)'));
  const u=f.uye[FM.i-1];
  let m='<b style="font-size:19px">'+f.k+' ('+f.g+'. grup) · '+f.ad+'</b> · değerlik deseni <b>'+f.desen+'</b> · '+f.iyon+' · '+f.sinif;
  m+='<br>'+f.ozet;
  m+='<br><b>'+sub(u[0])+u[1]+' '+u[2]+'</b> ('+u[3]+'): '+u[4];
  if(f.konuk)m+='<br><span style="color:var(--gold)"><b>Konuk:</b> '+f.konuk+'</span>';
  if(FM.f===0)m+='<br><i>Aşağı indikçe suyla tepkime şiddetlenir (Li &lt; Na &lt; K). Nedeni H7\'de.</i>';
  if(FM.f===2)m+='<br><i>Aşağı indikçe hâl gaz → sıvı → katı, renk koyulaşır; etkinlik azalır (F &gt; Cl &gt; Br &gt; I).</i>';
  m+='<span id="famRes" data-f="'+f.k+'" data-z="'+u[0]+'"></span>';
  $('#famOut').innerHTML=m;}
$('#famI').addEventListener('input',e=>{FM.i=+e.target.value;drawFam();});
/* --- Mendeleyev boşluk tahmini oyunu --- */
const EKA=__EKA__;
let EK={g:0,est:[70,70],hv:[false,false],hh:[false,false],chk:[false,false],ox:[-1,-1]};
const OXP=[[2,0,3,1],[1,3,0,2]];
function drawEKAbtns(){const box=$('#ekaBtns');box.innerHTML='';EKA.forEach((q,j)=>{const b=document.createElement('button');b.className=j===EK.g?'':'alt';b.textContent=q.ad+(EK.chk[j]?' ✓':'');b.dataset.eka=j;b.onclick=()=>{EK.g=j;drawEKAbtns();drawEKA();};box.appendChild(b);});}
const ekaX=v=>30+(v-20)/110*580;
function drawEKA(){const g=EK.g,q=EKA[g];const svg=$('#ekaSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),ok=css('--ok'),ln=css('--line'),nv=css('--navy2'),pp=css('--paper');
  $('#ekaM').value=EK.est[g];$('#ekaMo').value=tr(EK.est[g],1);
  const cx=320,cy=82,w=76,h=50;
  const T=[[q.up,cx,cy-56,'üst'],[q.dn,cx,cy+56,'alt'],[q.lf,cx-90,cy,'sol'],[q.rt,cx+90,cy,'sağ']];
  T.forEach(([e,x,y,lab])=>{svg.appendChild(el('rect',{x:x-w/2,y:y-h/2,width:w,height:h,rx:6,fill:pp,stroke:nv,'stroke-width':1.5}));
    svg.appendChild(el('text',{x:x,y:y-3,'text-anchor':'middle','font-size':'17','font-weight':'700',fill:ink},e[0]));
    svg.appendChild(el('text',{x:x,y:y+16,'text-anchor':'middle','font-size':'12',fill:ink2},tr(e[1],2)));});
  svg.appendChild(el('rect',{x:cx-w/2,y:cy-h/2,width:w,height:h,rx:6,fill:EK.chk[g]?ok:gd,'fill-opacity':.3,stroke:EK.chk[g]?ok:gd,'stroke-width':3}));
  svg.appendChild(el('text',{x:cx,y:cy-3,'text-anchor':'middle','font-size':'17','font-weight':'700',fill:ink},EK.chk[g]?q.el:'?'));
  svg.appendChild(el('text',{x:cx,y:cy+16,'text-anchor':'middle','font-size':'12',fill:ink2},EK.chk[g]?tr(q.meas,2):'tahmin '+tr(EK.est[g],1)));
  const ly=200;svg.appendChild(el('line',{x1:ekaX(20),y1:ly,x2:ekaX(130),y2:ly,stroke:ink2}));
  for(let v=20;v<=130;v+=10){svg.appendChild(el('line',{x1:ekaX(v),y1:ly-4,x2:ekaX(v),y2:ly+4,stroke:ink2}));svg.appendChild(el('text',{x:ekaX(v),y:ly+18,'text-anchor':'middle','font-size':'10',fill:ink2},String(v)));}
  T.forEach(([e],k)=>{const x=ekaX(e[1]);svg.appendChild(el('circle',{cx:x,cy:ly,r:4,fill:nv}));svg.appendChild(el('text',{x:x,y:k%2?ly+32:ly-10,'text-anchor':'middle','font-size':'11',fill:nv},e[0]));});
  const xe=ekaX(EK.est[g]);svg.appendChild(el('path',{d:'M'+xe+' '+(ly-6)+' l-7 -14 h14 z',fill:gd}));svg.appendChild(el('text',{x:xe,y:ly-24,'text-anchor':'middle','font-size':'11','font-weight':'700',fill:gd},'tahmin'));
  const vA=(q.up[1]+q.dn[1])/2,hA=(q.lf[1]+q.rt[1])/2;
  if(EK.hv[g]){const x=ekaX(vA);svg.appendChild(el('line',{x1:x,y1:ly-40,x2:x,y2:ly,stroke:nv,'stroke-dasharray':'3 3'}));svg.appendChild(el('text',{x:x+3,y:ly-42,'font-size':'10',fill:nv},'üst-alt'));}
  if(EK.hh[g]){const x=ekaX(hA);svg.appendChild(el('line',{x1:x,y1:ly-40,x2:x,y2:ly,stroke:nv,'stroke-dasharray':'3 3'}));svg.appendChild(el('text',{x:x-3,y:ly-42,'text-anchor':'end','font-size':'10',fill:nv},'sol-sağ'));}
  if(EK.chk[g]){const x=ekaX(q.meas);svg.appendChild(el('line',{x1:x,y1:ly,x2:x,y2:ly+40,stroke:ok,'stroke-width':3}));svg.appendChild(el('text',{x:x+4,y:ly+44,'font-size':'11','font-weight':'700',fill:ok},'ölçülen ('+q.el+')'));}
  let m='<b>'+q.ad+'</b>: '+q.up[0]+' ile '+q.dn[0]+' arasında (aynı sütun), '+q.lf[0]+' ile '+q.rt[0]+' arasında (aynı satır).';
  if(EK.hv[g])m+='<br>Üst-alt ortalaması: ('+tr(q.up[1],2)+' + '+tr(q.dn[1],2)+') / 2 = <b>'+tr(vA,1)+'</b>';
  if(EK.hh[g])m+='<br>Sol-sağ ortalaması: ('+tr(q.lf[1],2)+' + '+tr(q.rt[1],2)+') / 2 = <b>'+tr(hA,1)+'</b>';
  if(EK.chk[g]){const err=Math.abs(EK.est[g]-q.meas)/q.meas*100,four=(vA+hA)/2;
    m+='<br>Tahminin '+tr(EK.est[g],1)+' · ölçülen ('+q.elad+') '+tr(q.meas,2)+' · bağıl fark <b>%'+tr(err,1)+'</b>'+(err<=1?': Mendeleyev\'den bile iyi!':err<=3?': Mendeleyev kadar iyi (onun öngörüsü '+q.mend+', fark %'+tr(Math.abs(q.mend-q.meas)/q.meas*100,1)+').':'. Komşuların ortalamasına yaklaştırmayı dene.');
    m+='<br>Dört komşunun ortalaması '+tr(four,2)+' olurdu (fark %'+tr(Math.abs(four-q.meas)/q.meas*100,1)+').';}
  m+='<span id="ekaRes" data-g="'+g+'" data-chk="'+(EK.chk[g]?1:0)+'" data-ox="'+EK.ox[g]+'"></span>';
  $('#ekaOut').innerHTML=m;
  /* oksit sorusu */
  const oq=$('#ekaOxQ');
  if(EK.chk[g]){const gp=g===0?'Al₂O₃':'SiO₂';oq.innerHTML='<div class="q"><div class="stem">Son adım: grup arkadaşının oksidi '+gp+'. Boşluktaki elementin (E) oksit formülü hangisi olmalı?</div><div class="ctrl">'+OXP[g].map(j=>'<button class="btn alt" data-ox="'+j+'">'+q.ox[j]+'</button>').join('')+'</div><div id="ekaOxFb"></div></div>';
    oq.querySelectorAll('[data-ox]').forEach(b=>b.onclick=()=>{EK.ox[g]=+b.dataset.ox;drawEKA();});
    if(EK.ox[g]>=0){const okx=EK.ox[g]===q.oxa;oq.querySelector('.q').classList.add(okx?'right':'wrong');$('#ekaOxFb').innerHTML=(okx?'✔ Doğru. ':'✘ Doğrusu '+q.ox[q.oxa]+'. ')+q.oxwhy;}}
  else oq.innerHTML='';
  /* öngörü-ölçüm tablosu */
  $('#ekaTbl').innerHTML=EK.chk[g]?'<table><tr><th>Özellik</th><th>'+q.ad+' (Mendeleyev\'in öngörüsü, 1871)</th><th>'+q.elad[0].toUpperCase()+q.elad.slice(1)+' (ölçülen)</th></tr>'+q.tbl.map(r=>'<tr><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+r[2]+'</td></tr>').join('')+'</table>':'';}
$('#ekaM').addEventListener('input',e=>{EK.est[EK.g]=+e.target.value;drawEKA();});
[['#ekaMm',-0.5],['#ekaMp',0.5]].forEach(([s,d])=>{$(s).onclick=()=>{EK.est[EK.g]=Math.min(130,Math.max(20,EK.est[EK.g]+d));drawEKA();};});
$('#ekaV').onclick=()=>{EK.hv[EK.g]=true;drawEKA();};$('#ekaH').onclick=()=>{EK.hh[EK.g]=true;drawEKA();};
$('#ekaChk').onclick=()=>{EK.chk[EK.g]=true;drawEKAbtns();drawEKA();};
function initEKA(){drawEKAbtns();drawEKA();}
/* --- Metal mi, ametal mi, yarımetal mi? --- */
const MAMC=__MAMC__,MAMD=__MAMD__,MPOS=__MPOS__;
const MCOL={m:'#3b82f6',a:'#16a34a',y:'#d97706',s:'#a855f7'};
const MNAME={m:'metal',a:'ametal',y:'yarımetal',s:'soy gaz'};
let MM={pick:'m',paint:Array(37).fill(''),stair:false};
const mamXY=z=>({x:26+(MPOS[z][1]-1)*33,y:24+(MPOS[z][0]-1)*38});
function drawMAMpal(){const pal=$('#mamPal');pal.innerHTML='';[['m','Metal'],['a','Ametal'],['y','Yarımetal'],['s','Soy gaz'],['','Silgi']].forEach(([k,t])=>{const b=document.createElement('button');b.className=MM.pick===k?'':'alt';b.textContent=t;b.dataset.mam=k;if(k)b.style.borderLeft='6px solid '+MCOL[k];b.onclick=()=>{MM.pick=k;drawMAMpal();};pal.appendChild(b);});}
function drawMAM(){const svg=$('#mamSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),ln=css('--line'),pp=css('--paper'),gd=css('--gold');
  for(let g=1;g<=18;g++){const x=26+(g-1)*33;const h=el('rect',{x:x+1,y:2,width:31,height:20,rx:4,fill:css('--sky'),stroke:ln,style:'cursor:pointer'});h.addEventListener('click',()=>{for(let z=1;z<=36;z++)if(MPOS[z][1]===g)MM.paint[z]=MM.pick;drawMAM();$('#mamInfo').innerHTML=g+'. sütundaki bütün hücreler '+(MM.pick?'<b>'+MNAME[MM.pick]+'</b> olarak boyandı':'silindi')+'. Gerekirse tek tek hücrelere dokunarak düzelt.';});svg.appendChild(h);
    svg.appendChild(el('text',{x:x+16.5,y:16,'text-anchor':'middle','font-size':'11','font-weight':'700',fill:ink,'pointer-events':'none'},String(g)));}
  for(let p=1;p<=4;p++)svg.appendChild(el('text',{x:14,y:24+(p-1)*38+23,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink2},String(p)));
  for(let z=1;z<=36;z++){const {x,y}=mamXY(z);const v=MM.paint[z];
    const r=el('rect',{x:x+1,y:y+1,width:31,height:36,rx:4,fill:v?MCOL[v]:pp,'fill-opacity':v?.6:1,stroke:ln,'stroke-width':1,style:'cursor:pointer'});
    r.addEventListener('click',()=>{MM.paint[z]=MM.pick;drawMAM();$('#mamInfo').innerHTML='<b>'+sub(z)+SYM[z]+' '+ADI[z]+'</b>: '+MAMD[z]+(MM.pick?' · senin seçimin: <b>'+MNAME[MM.pick]+'</b>':' · silindi');});svg.appendChild(r);
    svg.appendChild(el('text',{x:x+16.5,y:y+18,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ink,'pointer-events':'none'},SYM[z]));
    svg.appendChild(el('text',{x:x+16.5,y:y+31,'text-anchor':'middle','font-size':'9',fill:ink2,'pointer-events':'none'},String(z)));}
  if(MM.stair){const X=c=>26+(c-1)*33,Yr=r=>24+(r-1)*38;svg.appendChild(el('polyline',{points:[X(13)+','+Yr(2),X(13)+','+Yr(3),X(14)+','+Yr(3),X(14)+','+Yr(5)].join(' '),fill:'none',stroke:gd,'stroke-width':4}));
    svg.appendChild(el('text',{x:X(13)-4,y:Yr(5)+14,'text-anchor':'end','font-size':'11',fill:gd},'merdiven çizgisi (devamı: 5. periyotta Sb, 6.\'da Po yönünde)'));}
  let lx=26;const ly=200;['m','a','y','s'].forEach(k=>{svg.appendChild(el('rect',{x:lx,y:ly-11,width:14,height:14,rx:3,fill:MCOL[k],'fill-opacity':.6}));svg.appendChild(el('text',{x:lx+19,y:ly,'font-size':'12',fill:ink2},MNAME[k]));lx+=100;});}
const okMAM=z=>MM.paint[z]===MAMC[z]||(z===34&&MM.paint[z]==='y');
function mamWhy(z){const v=MM.paint[z],c=MAMC[z];
  if(z===1)return 'Hidrojen 1. sütunda durur ama renksiz bir gazdır, elektriği iletmez: <b>ametal</b>.';
  if(z===13)return 'Alüminyum merdivenin hemen solundadır ama parlak, folyo yapılabilen, elektriği çok iyi ileten bir <b>metal</b>dir.';
  if(z===6)return 'Karbon (grafit) elektriği iletse de bir <b>ametal</b>dir: bu, ametallerin bilinen istisnasıdır.';
  if(z===31)return 'Galyum merdivenin solunda, parlak ve iletken bir <b>metal</b>dir (29,8 °C\'de erir).';
  if(c==='y')return SYM[z]+' metal gibi parlak ama kırılgandır, elektriği metallerden az iletir: <b>yarımetal</b>.';
  if(c==='s')return SYM[z]+' 18. sütunda, renksiz ve tek atomlu bir gazdır: <b>soy gaz</b>. Bu derste soy gazlar ayrı bir sınıftır.';
  if(c==='a')return SYM[z]+' merdivenin sağ üstündedir; '+MAMD[z]+': <b>ametal</b>.';
  return SYM[z]+' merdivenin solundadır; parlak ve iletkendir: <b>metal</b>.';}
function mamCheck(){let ok=0,empty=0,first=0;for(let z=1;z<=36;z++){if(!MM.paint[z]){empty++;continue;}if(okMAM(z))ok++;else if(!first)first=z;}
  let m='Doğru: <b>'+ok+' / 36</b> · boş: '+empty+' · hatalı: '+(36-ok-empty)+'.';
  if(ok===36)m='✔ <b>Tamam!</b> 36 elementin hepsi doğru: 18 metal, 10 ametal, 4 yarımetal (B, Si, Ge, As), 4 soy gaz. (Se bazı kaynaklarda yarımetal sayılır; iki cevap da kabul edildi.)';
  else if(first)m+='<br>✘ İlk hata: '+sub(first)+SYM[first]+'. '+mamWhy(first);
  else if(empty)m+='<br>Boyanmamış hücreler var.';
  m+='<span id="mamRes" data-ok="'+ok+'"></span>';$('#mamOut').innerHTML=m;}
$('#mamChk').onclick=mamCheck;
$('#mamStair').onclick=()=>{MM.stair=!MM.stair;drawMAM();};
$('#mamShow').onclick=()=>{for(let z=1;z<=36;z++)MM.paint[z]=MAMC[z];MM.stair=true;drawMAM();$('#mamOut').innerHTML='Çözüm gösterildi. Dikkat: H (1. sütun) ametal, Al ve Ga metal, B-Si-Ge-As yarımetal; soy gazlar 18. sütunda.';};
$('#mamClr').onclick=()=>{MM.paint=Array(37).fill('');MM.stair=false;drawMAM();$('#mamOut').textContent='';$('#mamInfo').textContent='Temizlendi. Bir sınıf seç ve bir hücreye dokun.';};
""".replace('__SYM__',J(SYM[:37])).replace('__ADI__',J(ADI)).replace('__MASS__',J(MASS[:37])).replace('__KMOS__',repr(K_MOS)).replace('__FAMS__',J(FAMS)).replace('__EKA__',J(EKA)).replace('__MAMC__',J(MAMC)).replace('__MAMD__',J(MAMD)).replace('__MPOS__',J(MPOS))
assert '__' not in SIM.replace('__proto__','')

build({'TITLE':'Kimya 9 · Hafta 6 · Periyodik Tablonun Gelişimi ve Düzeni','CRUMB':'Kimya · Ünite 1 Etkileşim · Atomdan Periyodik Tabloya · Hafta 6','SUBTITLE':'Mendeleyev\'in boşlukları, Moseley ve atom numarası; metal, ametal, yarımetal; alkali, toprak alkali, halojen, soy gaz','PALETTE':PALETTES['kim'],'FOOT':'Fen Lisesi 9 · Kimya · Ünite 1 · Hafta 6','KEY':'ah9-kim-h06','PACKAGE':'Kimya 9 · Ünite 1 · Hafta 6 · Periyodik tablonun gelişimi ve düzeni','PAKET':'kim-h06','HAFTA':'6','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawSRT();drawFamBtns();drawFam();initEKA();drawMAMpal();drawMAM();'},'kim-h06.html')
import sys
if len(sys.argv)>1:open(sys.argv[1],'w').write(J({'mamc':MAMC}))   # isteğe bağlı: QA için sınıf tablosunu dışa aktar
print('doğru seçenek en uzun:',_longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'),'· ters kütle çiftleri:',INV)
