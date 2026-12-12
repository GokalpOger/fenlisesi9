import json
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
fmt0=lambda v:f'{v:.0f}'
fmt1=lambda v:f'{v:.1f}'.replace('.',',')
fmt2=lambda v:f'{v:.2f}'.replace('.',',')

# =====================================================================
# 1) Veri ve programatik doğrulama
#    Atom yarıçapları (pm): yaygın ders kitabı değerleri (metallerde metalik,
#    ametallerde kovalent yarıçap); soy gazlar bu ölçekte karşılaştırılmaz.
#    İyon yarıçapları (pm): Shannon, 6 koordinasyon (Al³⁺ 53,5 → 54).
#    1. ve ardışık iyonlaşma enerjileri (kJ/mol): NIST/CRC değerleri, tam sayıya yuvarlatılmış.
#    Bütün değerler sayfada "yaklaşık" olarak verilir.
# =====================================================================
SYM=['']+'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba'.split()
assert len(SYM)==57 and SYM[11]=='Na' and SYM[19]=='K' and SYM[31]=='Ga' and SYM[53]=='I' and SYM[55]=='Cs'
Z=lambda s:SYM.index(s)
NOBLE=[0,2,10,18,36,54,86]
def pos(z):
    P=next(p for p in range(1,7) if z<=NOBLE[p]);i=z-NOBLE[P-1];L=NOBLE[P]-NOBLE[P-1]
    if P==1:return P,(1 if i==1 else 18)
    if i<=2:return P,i
    if L==8:return P,i+10
    if L==18:return P,i
    return P,i-14
assert pos(1)==(1,1) and pos(2)==(1,18) and pos(13)==(3,13) and pos(31)==(4,13) and pos(35)==(4,17) and pos(53)==(5,17) and pos(56)==(6,2)
VAL=lambda g:2 if g==18 else (g if g<=2 else g-10)          # A grubunda değerlik elektronu
ADI={'H':'Hidrojen','He':'Helyum','Li':'Lityum','Be':'Berilyum','B':'Bor','C':'Karbon','N':'Azot','O':'Oksijen','F':'Flor','Ne':'Neon',
     'Na':'Sodyum','Mg':'Magnezyum','Al':'Alüminyum','Si':'Silisyum','P':'Fosfor','S':'Kükürt','Cl':'Klor','Ar':'Argon','K':'Potasyum','Ca':'Kalsiyum',
     'Ga':'Galyum','Ge':'Germanyum','As':'Arsenik','Se':'Selenyum','Br':'Brom','Kr':'Kripton','Rb':'Rubidyum','Sr':'Stronsiyum','I':'İyot','Xe':'Ksenon','Cs':'Sezyum','Ba':'Baryum'}
R={'Li':152,'Be':112,'B':85,'C':77,'N':75,'O':73,'F':72,'Na':186,'Mg':160,'Al':143,'Si':118,'P':110,'S':103,'Cl':99,
   'K':227,'Ca':197,'Ga':135,'Ge':122,'As':120,'Se':117,'Br':114,'Rb':248,'Sr':215,'I':133,'Cs':265,'Ba':222}
IE1={'H':1312,'He':2372,'Li':520,'Be':899,'B':801,'C':1086,'N':1402,'O':1314,'F':1681,'Ne':2081,
     'Na':496,'Mg':738,'Al':578,'Si':787,'P':1012,'S':1000,'Cl':1251,'Ar':1521,'K':419,'Ca':590,
     'Ga':579,'Ge':762,'As':947,'Se':941,'Br':1140,'Kr':1351,'Rb':403,'Sr':550,'I':1008,'Xe':1170,'Cs':376,'Ba':503}
IR={'Li⁺':76,'Na⁺':102,'K⁺':138,'Mg²⁺':72,'Ca²⁺':100,'Al³⁺':54,'O²⁻':140,'S²⁻':184,'F⁻':133,'Cl⁻':181,'Br⁻':196}
SUCC={'Li':[520,7298,11815],'Be':[899,1757,14849,21007],'B':[801,2427,3660,25026],'C':[1086,2353,4621,6223,37831],
      'Na':[496,4562,6910,9543],'Mg':[738,1451,7733,10543],'Al':[578,1817,2745,11577],'Si':[787,1577,3232,4356,16091],
      'K':[419,3052,4420],'Ca':[590,1145,4912,6491]}
assert all(SUCC[s][0]==IE1[s] for s in SUCC)
assert all(all(a<b for a,b in zip(v,v[1:])) for v in SUCC.values())     # İE₁ < İE₂ < İE₃ < …
# --- yarıçap eğilimleri (soy gazlar hariç) ---
ROWS={2:['Li','Be','B','C','N','O','F'],3:['Na','Mg','Al','Si','P','S','Cl'],4:['K','Ca','Ga','Ge','As','Se','Br']}
for p,row in ROWS.items():
    assert all(pos(Z(s))[0]==p for s in row)
    assert all(R[a]>R[b] for a,b in zip(row,row[1:])),('periyot',p)         # periyotta sağa küçülür
COLS={1:['Li','Na','K','Rb','Cs'],2:['Be','Mg','Ca','Sr','Ba'],13:['B','Al','Ga'],14:['C','Si','Ge'],15:['N','P','As'],16:['O','S','Se'],17:['F','Cl','Br','I']}
R_EXC=[(a,b) for g,col in COLS.items() for a,b in zip(col,col[1:]) if not R[a]<R[b]]
assert R_EXC==[('Al','Ga')],R_EXC                                            # grupta aşağı büyür; tek istisna Al→Ga (3d¹⁰)
# --- iyonlaşma enerjisi eğilimleri ---
COLS_IE=dict(COLS);COLS_IE[18]=['He','Ne','Ar','Kr','Xe']
IE_EXC_G=[(a,b) for g,col in COLS_IE.items() for a,b in zip(col,col[1:]) if not IE1[a]>IE1[b]]
assert IE_EXC_G==[('Al','Ga')],IE_EXC_G                                      # grupta aşağı azalır; tek istisna Al→Ga (+1)
ROWS_IE={p:row+[{2:'Ne',3:'Ar',4:'Kr'}[p]] for p,row in ROWS.items()}
IE_EXC_P=[(a,b) for row in ROWS_IE.values() for a,b in zip(row,row[1:]) if not IE1[a]<IE1[b]]
assert IE_EXC_P==[('Be','B'),('N','O'),('Mg','Al'),('P','S'),('Ca','Ga'),('As','Se')],IE_EXC_P   # yalnız 2A→3A ve 5A→6A
assert all(pos(Z(a))[1]==2 and pos(Z(b))[1]==13 or pos(Z(a))[1]==15 and pos(Z(b))[1]==16 for a,b in IE_EXC_P)
# 2. periyot İE₁ sıralaması (çözümlü örnek): Li < B < Be < C < O < N < F < Ne
P2=['Li','Be','B','C','N','O','F','Ne'];P2S=sorted(P2,key=lambda s:IE1[s])
assert P2S==['Li','B','Be','C','O','N','F','Ne'],P2S
P3=['Na','Mg','Al','Si','P','S','Cl','Ar'];P3S=sorted(P3,key=lambda s:IE1[s])
assert P3S==['Na','Al','Mg','Si','S','P','Cl','Ar'],P3S
# Her periyotta en büyük İE₁ soy gazda, en küçük 1A'da
for row in [['H','He'],P2,P3,ROWS_IE[4]]:
    assert max(row,key=lambda s:IE1[s])==row[-1] and min(row,key=lambda s:IE1[s])==row[0]
assert max(IE1,key=IE1.get)=='He' and min(IE1,key=IE1.get)=='Cs'
# --- iyon yarıçapları ---
ATOM_OF={'Li⁺':'Li','Na⁺':'Na','K⁺':'K','Mg²⁺':'Mg','Ca²⁺':'Ca','Al³⁺':'Al','O²⁻':'O','S²⁻':'S','F⁻':'F','Cl⁻':'Cl','Br⁻':'Br'}
assert all((IR[i]<R[a]) if '⁺' in i else (IR[i]>R[a]) for i,a in ATOM_OF.items())   # katyon küçük, anyon büyük
ISO=['O²⁻','F⁻','Na⁺','Mg²⁺','Al³⁺'];ISOP=[8,9,11,12,13]
assert all(IR[a]>IR[b] for a,b in zip(ISO,ISO[1:]))                           # izoelektronik dizide p arttıkça küçülür
assert IR['Cl⁻']>IR['Na⁺']>IR['Mg²⁺']                                          # test O4
assert IR['K⁺']>IR['Na⁺'] and round(IR['K⁺']/IR['Na⁺'],2)==1.35               # günlük 1
# Kovalent yarıçap tanımı: Cl₂'de çekirdekler arası ≈ 198 pm → 99 pm
assert 198/2==R['Cl']
# Sofra tuzu: Na⁺ + Cl⁻ ≈ 283 pm; NaCl kristalinde ölçülen ≈ 564 / 2 = 282 pm
assert IR['Na⁺']+IR['Cl⁻']==283 and 564/2==282
assert round((R['Na']-IR['Na⁺'])/R['Na']*100)==45 and round((IR['Cl⁻']-R['Cl'])/R['Cl']*100)==83
# Bisiklet bataryası: Li⁺ / Na⁺ hacim oranı ve molar kütle oranı
assert round((IR['Na⁺']/IR['Li⁺'])**3,1)==2.4 and round(22.99/6.94,1)==3.3
# Kaynak arkı: He / Ar İE₁ oranı
assert round(IE1['He']/IE1['Ar'],2)==1.56 and IE1['He']-IE1['Ar']==851
# Bir atom başına enerji ve foton dalga boyu (Na)
NA=6.022e23;HC=1.986e-25
E_NA=IE1['Na']*1000/NA
assert round(E_NA*1e19,2)==8.24
LAM=HC/E_NA*1e9
assert round(LAM)==241 and LAM<589                                             # morötesi; sarı ışık (589 nm) iyonlaştıramaz
assert round(HC/(IE1['Na']/NA)*1e9/1e5,2)==2.41 and round(HC/(IE1['Na']*1000)*1e9*1e22,1)==4.0   # çeldiriciler
E_K=IE1['K']*1000/NA
assert round(E_K*1e19,2)==6.96
# Mg²⁺ ve Al³⁺ için toplam enerji
assert sum(SUCC['Mg'][:2])==2189 and sum(SUCC['Al'][:3])==5140
# --- ardışık İE → grup (büyük sıçrama). Oran ve fark aynı basamağı göstermeli. ---
def jump(v):
    rat=[b/a for a,b in zip(v,v[1:])];dif=[b-a for a,b in zip(v,v[1:])]
    k1=max(range(len(rat)),key=lambda i:rat[i])+1;k2=max(range(len(dif)),key=lambda i:dif[i])+1
    assert k1==k2,(v,k1,k2)
    return k1
for s,v in SUCC.items():
    assert jump(v)==VAL(pos(Z(s))[1]),s
assert [round(b/a,2) for a,b in zip(SUCC['Al'],SUCC['Al'][1:])]==[3.14,1.51,4.22]
assert [b-a for a,b in zip(SUCC['Al'],SUCC['Al'][1:])]==[1239,928,8832]
assert [round(b/a,2) for a,b in zip(SUCC['Si'],SUCC['Si'][1:])]==[2.0,2.05,1.35,3.69]
assert round(SUCC['Na'][1]/SUCC['Na'][0],1)==9.2 and round(SUCC['Mg'][2]/SUCC['Mg'][1],1)==5.3
# Fen lisesi çözümlü: 5 değerli tablo → 4A; İE₁ (787) < C'nin (1086) → C'nin altında, Z ≤ 20 → Si (14)
assert round(11735/1655,2)==7.09 and [b-a for a,b in zip(SUCC['Si'],SUCC['Si'][1:])]==[790,1655,1124,11735] and jump(SUCC['Si'])==4 and SUCC['Si'][0]<IE1['C'] and [s for s in SUCC if s!='Si' and VAL(pos(Z(s))[1])==4]==['C']
# Na ve Mg 2. iyonlaşma enerjileri (test F2)
assert SUCC['Na'][1]>SUCC['Mg'][1] and round(SUCC['Na'][1]/SUCC['Mg'][1],1)==3.1

ELS={}
for s in IE1:
    z=Z(s);p,g=pos(z)
    ELS[s]={'z':z,'p':p,'g':g,'v':VAL(g) if s!='H' else 1,'r':R.get(s),'ie':IE1[s],'ad':ADI[s]}
def shells(z):
    out=[];left=z
    for cap in [2,8,8,2]:
        t=min(cap,left);out.append(t);left-=t
        if not left:break
    return out
PERD=['Li','Be','B','C','N','O','F','Na','Mg','Al','Si','P','S','Cl','K','Ca']
for s in PERD:
    ELS[s]['sh']=shells(ELS[s]['z'])
    assert ELS[s]['sh'][-1]==ELS[s]['v'] and sum(ELS[s]['sh'])==ELS[s]['z'] and len(ELS[s]['sh'])==ELS[s]['p']
assert ELS['K']['sh']==[2,8,8,1] and ELS['Cl']['sh']==[2,8,7]
# Basit model: Z_etkin ≈ Z − iç elektron = değerlik elektronu sayısı (A grubu)
assert [ELS[s]['z']-sum(ELS[s]['sh'][:-1]) for s in ROWS[3]]==[1,2,3,4,5,6,7]

# =====================================================================
# 2) Sekmeler
# =====================================================================
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Potasyum elektronunu neden sodyumdan daha kolay verir?</h1>
  <p class="lead">Geçen hafta alkali metallerin suyla tepkimesinin lityumdan sodyuma, sodyumdan potasyuma doğru şiddetlendiğini gördük. Üçünün de dış katmanında tek bir elektron var ve üçü de bu elektronu vererek +1 yüklü iyon oluşturuyor. Fark nereden geliyor? Bu elektronu koparmak için gereken enerji ölçülebilir: lityumda yaklaşık <b>520</b>, sodyumda <b>496</b>, potasyumda <b>419</b> kJ/mol. Aşağı indikçe proton sayısı artıyor; buna rağmen elektron neden daha kolay kopuyor?</p>
  <div class="card">
    <p><b>Bu haftanın yolculuğu:</b> Önce bir atomun "büyüklüğünün" nasıl ölçüldüğünü ve <b>atom yarıçapının</b> periyot ve grup boyunca nasıl değiştiğini göreceğiz. Bu değişimin iki nedenini, yani <b>çekirdek yükünü</b> ve iç elektronların <b>perdeleme</b> etkisini bir simülasyonla inceleyeceğiz. Sonra atomlar iyon olunca boyutlarının nasıl değiştiğine bakacağız. Ardından bir atomdan elektron koparmanın bedelini, yani <b>iyonlaşma enerjisini</b>, eğilimlerini ve iki ünlü istisnasını öğreneceğiz. Son olarak ardışık iyonlaşma enerjilerindeki <b>büyük sıçramadan</b> bir elementin grubunu bulacağız.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Bazı telefon ekranlarının camı, üretimin son aşamasında erimiş bir potasyum tuzu banyosunda bekletilir. Bu sırada camın yüzeyindeki sodyum iyonlarının (Na⁺) yerini potasyum iyonları (K⁺) alır ve cam çizilmeye, çatlamaya karşı belirgin biçimde dayanıklı hâle gelir. İki iyon da +1 yüklü; tek farkları boyutları. Bir iyonun "biraz daha büyük" olması bir camı neden sağlamlaştırsın? Cevap 4. sekmede; ama önce iyonların neden farklı boyutta olduğunu anlamamız gerekiyor.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 1 · Etkileşim → Atomdan Periyodik Tabloya)</div>Atom yarıçapının nasıl tanımlandığını açıklamak · atom yarıçapının bir periyotta soldan sağa ve bir grupta yukarıdan aşağıya nasıl değiştiğini çekirdek yükü, katman sayısı ve perdeleme ile açıklamak · bir atomun katyon ve anyon olduğundaki boyut değişimini açıklamak, aynı elektron sayılı (izoelektronik) iyonları sıralamak · iyonlaşma enerjisini tanımlamak ve periyodik eğilimini açıklamak · 2A-3A ve 5A-6A istisnalarını elektron dizilimiyle açıklamak · fen lisesi derinliği: 1., 2., 3. … iyonlaşma enerjilerinin neden giderek arttığını açıklamak ve ardışık iyonlaşma enerjilerindeki büyük sıçramadan elementin grubunu bulmak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: aileler ve değerlik katmanı</b><p>1A alkali metaller ns¹ deseniyle bir elektron verir (X⁺); 7A halojenler ns² np⁵ deseniyle bir elektron alır (X⁻). Geçen haftanın hazırlık görevi: değerlik katmanları Li → n = 2, Na → n = 3, K → n = 4; F → n = 2, Cl → n = 3, Br → n = 4. Bu hafta bu n değerinin atomun boyutunu nasıl belirlediğini göreceğiz.</p></div>
    <div class="card"><b>2 hafta önceden: tablodaki adres</b><p>Periyot = en büyük n (değerlik katmanı); A gruplarında grup numarası = değerlik elektronu sayısı. Aynı periyottaki elementlerin değerlik elektronları aynı katmandadır; aynı gruptakilerin değerlik elektron sayısı aynıdır. Bu iki cümle, bu haftanın bütün eğilimlerinin anahtarıdır.</p></div>
    <div class="card"><b>4 hafta önceden: iyon ve Bohr modeli</b><p>İyonun yükü = proton sayısı − elektron sayısı; Na⁺: 11 p, 10 e⁻; Cl⁻: 17 p, 18 e⁻. Bohr modelinde elektron uyarılınca daha yüksek bir enerji düzeyine çıkar; yeterli enerji alırsa atomdan tamamen ayrılır. Bu ayrılma için gereken en küçük enerji, bu haftanın <b>iyonlaşma enerjisi</b>dir.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Fizik H5 temel kuvvetler: çekirdek ile elektron arasındaki çekim <b>elektromanyetik</b> kuvvettir; yükler arttıkça güçlenir, uzaklık arttıkça hızla zayıflar. Bu hafta her eğilimi bu iki etkene bağlayacağız. Matematik H1 bilimsel gösterim: 1 pm = 10⁻¹² m, yani sodyum atomunun yarıçapı ≈ 1,86×10⁻¹⁰ m; 496 kJ/mol ise tek bir sodyum atomu için 496 000 / (6,022×10²³) ≈ 8,24×10⁻¹⁹ J demektir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Bir atomun büyüklüğü nasıl ölçülür?</h3>
  <p>Modern atom modelinde (H3) elektronlar keskin sınırlı yörüngelerde değil, bir olasılık bulutunda bulunur. Bulutun dışa doğru giderek seyreldiği belirli bir "kenarı" yoktur; bu yüzden tek bir atomun yarıçapını cetvelle ölçmek mümkün değildir. Kimyacılar yarıçapı, <b>birbirine bağlı iki özdeş atomun çekirdekleri arasındaki uzaklığın yarısı</b> olarak tanımlar:</p>
  <ul>
    <li><b>Kovalent yarıçap:</b> Elektron ortaklaşarak bağlanmış iki özdeş atomda ölçülür. Cl₂ molekülünde iki çekirdek arası yaklaşık 198 pm'dir; klorun kovalent yarıçapı ≈ 198 / 2 = <b>99 pm</b>.</li>
    <li><b>Metalik yarıçap:</b> Bir metal kristalinde birbirine değen komşu iki atomun çekirdekleri arası uzaklığın yarısıdır. Sodyumun metalik yarıçapı ≈ <b>186 pm</b>.</li>
  </ul>
  <p>Birim olarak pikometre kullanılır: 1 pm = 10⁻¹² m. Atom yarıçapları birkaç on pikometre ile yaklaşık 270 pm arasındadır. Bu pakette verilen yarıçaplar <b>yaklaşık</b> değerlerdir; farklı kaynaklar ölçüm yöntemine göre birkaç pm farklı değer verebilir, ama sıralamalar ve eğilimler değişmez. Soy gazlar bağ yapmadığından yarıçapları başka bir yöntemle ölçülür; bu yüzden diğer elementlerle aynı ölçekte karşılaştırılmaz ve tablolarımızda yer almaz.</p>

  <h3>3.2 Yarıçap periyotta ve grupta nasıl değişir?</h3>
  <p>Bir atomun dış elektronlarının çekirdekten ne kadar uzakta durduğunu iki etken belirler:</p>
  <ol class="steps">
    <li><b>Katman sayısı (en büyük n):</b> Her yeni katman bir öncekinden daha dışta yer alır. Katman sayısı arttıkça atom büyür.<div class="why">Periyot numarası en büyük n'dir (H5): grupta aşağı inildikçe her adımda bir katman eklenir.</div></li>
    <li><b>Dış elektronları çeken net yük:</b> Çekirdekteki protonlar (+Z) dış elektronları çeker; ama aradaki <b>iç elektronlar</b> bu çekimin bir kısmını "perdeler", çünkü dış elektronu kendileri iter. Dış elektronun hissettiği net yüke <b>etkin çekirdek yükü (Z<sub>etkin</sub>)</b> denir.<div class="why">Çekim, yük arttıkça güçlenir ve uzaklık arttıkça zayıflar (Fizik H5: elektromanyetik kuvvet).</div></li>
  </ol>
  <div class="formula"><div class="m">Basit model: Z<sub>etkin</sub> ≈ Z − (iç katmanlardaki elektron sayısı)</div><div class="why">İç elektronların tamamen perdelediği varsayılır. A gruplarında bu model Z<sub>etkin</sub> ≈ değerlik elektronu sayısı verir. Gerçek değerler biraz farklıdır, ama eğilim aynıdır.</div></div>
  <table>
    <tr><th>3. periyot</th><th>Na</th><th>Mg</th><th>Al</th><th>Si</th><th>P</th><th>S</th><th>Cl</th></tr>
    <tr><td>Z (proton)</td><td>11</td><td>12</td><td>13</td><td>14</td><td>15</td><td>16</td><td>17</td></tr>
    <tr><td>İç elektron (1. ve 2. katman)</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td></tr>
    <tr><td>Z<sub>etkin</sub> (basit model)</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr>
    <tr><td>Atom yarıçapı (pm, yaklaşık)</td><td>186</td><td>160</td><td>143</td><td>118</td><td>110</td><td>103</td><td>99</td></tr>
  </table>
  <p><b>Periyotta soldan sağa:</b> Değerlik elektronları hep aynı katmana (n = 3) eklenir, iç elektron sayısı sabit kalır (10), proton sayısı ise birer birer artar. Z<sub>etkin</sub> büyür, dış elektronlar çekirdeğe daha çok çekilir: <b>yarıçap küçülür</b>. Elektron sayısının artması atomu büyütmez; çünkü eklenen elektron aynı katmandadır ve aynı katmandaki elektronlar birbirini çok az perdeler.</p>
  <table>
    <tr><th>1A grubu</th><th>Li</th><th>Na</th><th>K</th><th>Rb</th><th>Cs</th></tr>
    <tr><td>Katman sayısı (n)</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td></tr>
    <tr><td>Z<sub>etkin</sub> (basit model)</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td></tr>
    <tr><td>Atom yarıçapı (pm, yaklaşık)</td><td>152</td><td>186</td><td>227</td><td>248</td><td>265</td></tr>
  </table>
  <p><b>Grupta yukarıdan aşağıya:</b> Proton sayısı artar ama eklenen protonların etkisini yeni eklenen iç elektronlar perdeler; Z<sub>etkin</sub> hemen hemen aynı kalır. Buna karşılık her adımda yeni bir katman eklenir: <b>yarıçap büyür</b>.</p>
  <div class="formula"><div class="m">Periyotta sağa → yarıçap küçülür · Grupta aşağı → yarıçap büyür</div><div class="why">En büyük atomlar tablonun sol altında (Cs), en küçükler sağ üstünde (F) bulunur.</div></div>
  <div class="box warn"><div class="t">Tuzak: "Proton ya da elektron sayısı arttıkça atom büyür"</div>Bu ifade yalnız grupta doğru sonuç verir, o da katman eklendiği için. Periyotta proton ve elektron sayısı artarken atom <b>küçülür</b>: ₁₁Na (186 pm) ₁₇Cl'den (99 pm) neredeyse iki kat büyüktür. Yarıçapı belirleyen, parçacık sayısı değil, <b>katman sayısı ve Z<sub>etkin</sub></b>dir.</div>
  <div class="sim">
    <h3>Perdeleme etkisi</h3>
    <div class="hint">Kaydırıcıyla Li'den Ca'ya kadar 16 elementi sırayla seç (soy gazlar atlanır). Atom çizimi gerçek yarıçaplarla aynı ölçektedir. Turuncu noktalar değerlik elektronları, gri noktalar iç elektronlardır; açık sarı halka iç elektronların "perdesi"dir. Sağdaki çubuklar çekirdek yükünü, perdeleyen iç elektronları ve dış elektronun hissettiği Z<sub>etkin</sub>'i gösterir. "Oynat" ile elementler kendiliğinden ilerler. Bir periyotta ilerlerken ve yeni periyoda geçerken (F → Na, Cl → K) neler değişiyor?</div>
    <div class="ctrl"><label>Element <input type="range" id="pdI" min="1" max="16" value="8"><output id="pdIo">Na</output></label></div>
    <div class="ctrl"><button id="pdPlay">Oynat (Li → Ca)</button><button class="alt" id="pdSh">Perdelemeyi gizle</button></div>
    <div class="svgwrap"><svg id="pdSvg" viewBox="0 0 640 300" role="img" aria-label="Seçilen atomun katmanları, perdeleme ve yarıçap grafiği"></svg></div>
    <div class="readout" id="pdOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Periyot boyunca iç elektron sayısı (perde) sabit kalırken proton sayısının arttığını; bu yüzden Z<sub>etkin</sub>'in 1'den 7'ye çıktığını ve atomun küçüldüğünü. Yeni bir periyoda geçildiğinde (F → Na) bir önceki periyodun bütün elektronları iç elektron olur, Z<sub>etkin</sub> 1'e düşer ve yeni katman yüzünden atom aniden büyür. Alttaki grafikteki "testere dişi" deseni bu iki etkinin periyodik tekrarıdır.</div>

  <h3>3.3 İyon yarıçapı</h3>
  <p>Bir atom elektron verince ya da alınca boyutu belirgin biçimde değişir. Aşağıdaki değerler yaklaşıktır (iyon yarıçapları kristallerdeki iyonlar arası uzaklıklardan bulunur).</p>
  <table>
    <tr><th>Atom → iyon</th><th>Proton</th><th>Elektron</th><th>Yarıçap (pm)</th><th>Ne oldu?</th></tr>
    <tr><td>Na → Na⁺</td><td>11 → 11</td><td>11 → 10</td><td>186 → 102</td><td>dış katman (n = 3) tamamen boşaldı</td></tr>
    <tr><td>Mg → Mg²⁺</td><td>12 → 12</td><td>12 → 10</td><td>160 → 72</td><td>dış katman boşaldı; 12 proton 10 elektronu çeker</td></tr>
    <tr><td>Cl → Cl⁻</td><td>17 → 17</td><td>17 → 18</td><td>99 → 181</td><td>aynı katmana bir elektron eklendi</td></tr>
    <tr><td>O → O²⁻</td><td>8 → 8</td><td>8 → 10</td><td>73 → 140</td><td>aynı katmana iki elektron eklendi</td></tr>
  </table>
  <ol class="steps">
    <li><b>Katyon, atomundan küçüktür.</b> A grubu metalleri değerlik elektronlarının hepsini verince en dış katman tamamen boşalır (Na: 2-8-1 → Na⁺: 2-8). Üstelik aynı sayıda proton artık daha az elektronu çeker.<div class="why">Bir katman kaybetmek yarıçapı en çok etkileyen değişikliktir: Na⁺ atomundan yaklaşık %45 küçüktür.</div></li>
    <li><b>Anyon, atomundan büyüktür.</b> Eklenen elektron aynı katmana girer; elektronlar arasındaki itme artar, ama proton sayısı değişmez. Elektron bulutu genişler.<div class="why">Cl⁻ (181 pm) Cl atomundan (99 pm) yaklaşık %83 büyüktür.</div></li>
    <li><b>İzoelektronik iyonlarda proton sayısı büyük olan küçüktür.</b> O²⁻, F⁻, Na⁺, Mg²⁺ ve Al³⁺ iyonlarının hepsinde 10 elektron vardır ([Ne] dizilimi). Aynı 10 elektronu 8, 9, 11, 12 ve 13 proton çeker: O²⁻ (140) &gt; F⁻ (133) &gt; Na⁺ (102) &gt; Mg²⁺ (72) &gt; Al³⁺ (54).<div class="why">Elektron sayısı ve dizilim aynı olduğunda tek fark çekirdek yüküdür.</div></li>
  </ol>
  <div class="box warn"><div class="t">Tuzak: "Yükü büyük olan iyon büyüktür"</div>Yükün <b>işareti ve büyüklüğü</b> ters yönde etki eder: pozitif yük arttıkça iyon küçülür (Na⁺ &gt; Mg²⁺ &gt; Al³⁺), negatif yük arttıkça büyür (F⁻ &lt; O²⁻). Bir başka tuzak: atom yarıçapı sırası iyonlara taşınmaz. Na atomu Cl atomundan büyüktür; ama Na⁺ iyonu (102 pm) Cl⁻ iyonundan (181 pm) küçüktür.</div>
  <div class="sim">
    <h3>Atom mu, iyon mu? Boyut karşılaştırıcı</h3>
    <div class="hint">Bir element seç: solda nötr atom, sağda kararlı iyonu aynı ölçekte çizilir; kesikli çember iyonun yanında atomun boyutunu gösterir. Proton ve elektron sayısına, katman sayısına bak. Sonra "İzoelektronik dizi" düğmesiyle 10 elektronlu beş iyonu yan yana gör: hepsinde elektron sayısı aynıyken boyutu ne değiştiriyor?</div>
    <div class="ctrl" id="ionBtns"></div>
    <div class="ctrl"><button class="alt" id="ionIso">İzoelektronik dizi (10 e⁻)</button></div>
    <div class="svgwrap"><svg id="ionSvg" viewBox="0 0 640 250" role="img" aria-label="Atom ve iyon boyutlarının karşılaştırması"></svg></div>
    <div class="readout" id="ionOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Metal atomları katyon olunca dış katmanlarını kaybettikleri için çok küçüldüğünü (K 227 → K⁺ 138 pm), ametal atomları anyon olunca aynı katmana elektron eklendiği için büyüdüğünü (Br 114 → Br⁻ 196 pm). İzoelektronik dizide elektron sayısı sabitken proton sayısı 8'den 13'e çıktıkça iyonun 140 pm'den 54 pm'ye küçüldüğünü: boyutu belirleyen, elektronları çeken çekirdek yüküdür.</div>

  <h3>3.4 İyonlaşma enerjisi</h3>
  <p><b>İyonlaşma enerjisi (İE):</b> Gaz hâlindeki nötr bir atomdan en gevşek bağlı (en dıştaki) elektronu koparmak için gereken en küçük enerjidir. Atomların birbirinden etkilenmemesi için gaz hâli şart koşulur. Genellikle 1 mol atom için kJ/mol birimiyle verilir.</p>
  <div class="formula"><div class="m">X(g) + İE₁ → X⁺(g) + e⁻</div><div class="why">Elektronu çekirdekten uzaklaştırmak için her zaman enerji <b>verilmesi</b> gerekir; iyonlaşma enerjisi her zaman pozitiftir. Bohr modeliyle: elektron "n = ∞" düzeyine çıkarılır (H3).</div></div>
  <table>
    <tr><th>2. periyot</th><th>Li</th><th>Be</th><th>B</th><th>C</th><th>N</th><th>O</th><th>F</th><th>Ne</th></tr>
    <tr><td>İE₁ (kJ/mol, yaklaşık)</td><td>520</td><td>899</td><td>801</td><td>1086</td><td>1402</td><td>1314</td><td>1681</td><td>2081</td></tr>
    <tr><th>3. periyot</th><th>Na</th><th>Mg</th><th>Al</th><th>Si</th><th>P</th><th>S</th><th>Cl</th><th>Ar</th></tr>
    <tr><td>İE₁ (kJ/mol, yaklaşık)</td><td>496</td><td>738</td><td>578</td><td>787</td><td>1012</td><td>1000</td><td>1251</td><td>1521</td></tr>
  </table>
  <p>İyonlaşma enerjisinin eğilimleri yarıçapınkinin tersidir; nedenleri ise aynıdır:</p>
  <ol class="steps">
    <li><b>Grupta yukarıdan aşağıya İE azalır.</b> 1A: Li 520 &gt; Na 496 &gt; K 419 kJ/mol. Değerlik elektronu her adımda bir dış katmanda, çekirdekten daha uzaktadır; Z<sub>etkin</sub> hemen hemen aynı olduğundan çekim zayıflar.<div class="why">Giriş sorusunun cevabı: potasyumun 4s elektronu sodyumun 3s elektronundan daha uzakta ve daha zayıf tutulur. Geçen hafta gözlediğimiz "aşağı doğru artan etkinliğin" nedeni budur.</div></li>
    <li><b>Periyotta soldan sağa İE genel olarak artar.</b> Z<sub>etkin</sub> büyür, yarıçap küçülür; elektron daha sıkı tutulur. Her periyotta en küçük İE₁ 1A elementinde, en büyüğü soy gazdadır.<div class="why">Soy gazların tepkime eğiliminin çok düşük olması (H6), elektronlarını çok güçlü tutmalarıyla uyumludur. Bütün elementler içinde en büyük İE₁ helyumundur (≈ 2372 kJ/mol): elektronları çekirdeğe en yakın katmandadır ve perdelenmez.</div></li>
  </ol>
  <div class="formula"><div class="m">Yarıçap küçük → elektron sıkı tutulur → İE büyük</div><div class="why">Tablonun sağ üstü (He, Ne, F) büyük İE, sol altı (Cs, Rb, K) küçük İE.</div></div>

  <h3>3.5 İki istisna: 2A-3A ve 5A-6A</h3>
  <p>Tablodaki 2. ve 3. periyot satırlarına dikkatle bakınca İE₁'in iki yerde <b>düştüğünü</b> görürsün: Be (899) &gt; B (801), Mg (738) &gt; Al (578) ve N (1402) &gt; O (1314), P (1012) &gt; S (1000). Nedenleri elektron diziliminde (H4) saklıdır.</p>
  <table>
    <tr><th>Çift</th><th>Dizilimler</th><th>Koparılan elektron</th><th>Neden daha kolay?</th></tr>
    <tr><td>Be → B<br>Mg → Al</td><td>Be 2s² · B 2s² 2p¹<br>Mg 3s² · Al 3s² 3p¹</td><td>2A'da dolu s orbitalinden; 3A'da p orbitalindeki tek elektron</td><td>p elektronu s elektronundan daha yüksek enerjilidir ve aynı katmandaki ns² elektronlarınca kısmen perdelenir.</td></tr>
    <tr><td>N → O<br>P → S</td><td>N 2p³ (↑ ↑ ↑) · O 2p⁴ (↑↓ ↑ ↑)<br>P 3p³ · S 3p⁴</td><td>5A'da yarı dolu p'den; 6A'da aynı orbitali paylaşan iki elektrondan biri</td><td>Aynı orbitaldeki iki elektron birbirini iter; bu itme eşleşmiş elektronun koparılmasını kolaylaştırır. Yarı dolu p³ dizilimi ise görece kararlıdır.</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: istisnayı yarıçapla açıklamak</div>B'nin yarıçapı (85 pm) Be'ninkinden (112 pm) <b>küçüktür</b>; yalnız yarıçapa bakan biri B'nin İE'sinin daha büyük olmasını bekler. İstisnaların nedeni yarıçap değil, <b>koparılan elektronun hangi orbitalde olduğu</b>dur. Ayrıca istisnalar yalnız komşu çiftlerdedir: Al'nin İE₁'i Mg'ninkinden küçüktür ama Si (787) yine Mg'den (738) büyüktür; genel artış eğilimi sürer.</div>

  <h3>3.6 Fen lisesi: ardışık iyonlaşma enerjileri ve büyük sıçrama</h3>
  <p>Bir atomdan elektronlar tek tek koparılabilir: ikinci elektronu koparmak için gereken enerji <b>2. iyonlaşma enerjisi (İE₂)</b>, üçüncüsü için <b>İE₃</b> diye adlandırılır.</p>
  <div class="formula"><div class="m">X⁺(g) + İE₂ → X²⁺(g) + e⁻ · · · X²⁺(g) + İE₃ → X³⁺(g) + e⁻</div><div class="why">Her zaman İE₁ &lt; İE₂ &lt; İE₃ &lt; … : her elektron koparıldıkça aynı proton sayısı daha az elektronu çeker, iyon küçülür ve kalan elektronlar daha sıkı tutulur.</div></div>
  <table>
    <tr><th>Element</th><th>İE₁</th><th>İE₂</th><th>İE₃</th><th>İE₄</th><th>Büyük sıçrama</th></tr>
    <tr><td>₁₁Na (2-8-1)</td><td>496</td><td><b>4562</b></td><td>6910</td><td>9543</td><td>İE₁ → İE₂ (×9,2)</td></tr>
    <tr><td>₁₂Mg (2-8-2)</td><td>738</td><td>1451</td><td><b>7733</b></td><td>10543</td><td>İE₂ → İE₃ (×5,3)</td></tr>
    <tr><td>₁₃Al (2-8-3)</td><td>578</td><td>1817</td><td>2745</td><td><b>11577</b></td><td>İE₃ → İE₄ (×4,2)</td></tr>
  </table>
  <p style="font-size:15px;color:var(--ink2)">Değerler kJ/mol, yaklaşık. Kalın değer, ilk kez iç katmandan koparılan elektronundur.</p>
  <p>Artış her basamakta vardır, ama bir basamakta <b>çok büyük</b> olur: o noktada değerlik elektronları bitmiş, sıradaki elektron soy gaz dizilimli, çekirdeğe çok daha yakın ve az perdelenmiş bir iç katmandan koparılmaktadır. Na⁺ ve Mg²⁺ iyonlarının [Ne] dizilimine ulaştıktan sonra elektron vermemesinin nedeni budur.</p>
  <ol class="steps">
    <li>Ardışık değerler arasındaki oranları (ya da farkları) hesapla ve <b>en büyük artışı</b> bul.<div class="why">Değerlik katmanı içindeki artışlar görece küçüktür; iç katmana geçişte artış hem oran hem fark olarak belirgin biçimde daha büyüktür. Oranlar birbirine yakınsa farklara da bak.</div></li>
    <li>Sıçramadan <b>önceki</b> değerlerin sayısı = değerlik elektronu sayısı = A grubu numarası.<div class="why">Mg: 738 ve 1451'den sonra sıçrama → 2 değerlik elektronu → 2A.</div></li>
    <li>Gerekirse periyodu, İE₁'i aynı gruptaki bilinen bir elementle karşılaştırarak bul: İE₁ daha küçükse element daha aşağıdadır.<div class="why">Grupta aşağı inildikçe İE₁ azalır (3.4).</div></li>
  </ol>
  <div class="box warn"><div class="t">Tuzak: veri sayısını ya da sıçramanın yerini grup sanmak</div>Tabloda 4 değer verilmesi elementin 4A'da olduğu anlamına gelmez; sıçrama da "İE₃ değeri büyük" diye 3A demek değildir. Sıçrama İE₂ → İE₃ arasındaysa önce gelen <b>2</b> değer vardır: grup 2A'dır. Yöntem yalnız A grupları için güvenilirdir; tabloda hiç sıçrama yoksa, verilen değer sayısı kadar ya da daha fazla değerlik elektronu vardır.</div>
  <div class="box def"><div class="t">Fen lisesi: Mg²⁺ oluşturmak için ne kadar enerji gerekir?</div>Mg → Mg²⁺ için iki elektron koparılır: İE₁ + İE₂ = 738 + 1451 = <b>2189 kJ/mol</b>. Al → Al³⁺ için 578 + 1817 + 2745 = <b>5140 kJ/mol</b>. Bu enerjiler büyük olsa da metaller bileşiklerinde bu iyonlar hâlinde bulunur: aradaki enerji, iyonların bileşik oluştururken birbirini çekmesiyle karşılanır (Ünite 2, iyonik bağ). Üçüncü elektronu Mg'den koparmak ise 7733 kJ/mol daha ister; bu yüzden Mg³⁺ iyonu bileşiklerde görülmez.</div>
  <p style="font-size:15px;color:var(--ink2)">Not: Halojenlerde aşağı doğru azalan etkinliğin (H6) nedeni elektron almayla ilgilidir; bunu elektron ilgisi ve elektronegatiflik kavramlarıyla gelecek hafta inceleyeceğiz.</p>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Telefon ekranının camı: büyük iyon, sağlam yüzey</h3>
    <p><b>Durum:</b> Bazı telefon ekranlarının camı, üretimin sonunda yaklaşık 400 °C'deki erimiş potasyum nitrat banyosunda bekletilir. Camın yüzeyindeki Na⁺ iyonları banyoya geçer, yerlerine banyodaki K⁺ iyonları girer.</p>
    <p><b>Kavramla bağ:</b> Na⁺ [Ne] dizilimlidir (2 katman), K⁺ [Ar] dizilimlidir (3 katman). Yükleri aynıdır (+1); ama K⁺ bir katman fazla olduğu için daha büyüktür. Büyük iyonlar, küçük iyonlardan kalan boşluklara "sıkışarak" girer.</p>
    <p><b>Hesap:</b> Yarıçaplar yaklaşık Na⁺ 102 pm, K⁺ 138 pm: 138 / 102 ≈ 1,35. Yerine giren iyon yaklaşık %35 daha büyüktür. Sıkışan iyonlar yüzeyde camı içe doğru bastıran bir gerilim (basma gerilimi) oluşturur.</p>
    <p><b>Sonuç:</b> Bir çatlağın büyümesi için önce bu basmanın yenilmesi gerekir; cam bu yüzden çizilmeye ve kırılmaya karşı daha dayanıklıdır. İyon yarıçapındaki birkaç on pikometrelik fark, cebimizdeki ekranın sağlamlığını belirler.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfaktaki sofra tuzu: küçük katyon, büyük anyon</h3>
    <p><b>Durum:</b> Sofra tuzu (NaCl) kristallerinde Na⁺ ve Cl⁻ iyonları küp biçiminde düzenli dizilir. Kristaldeki komşu Na⁺ ile Cl⁻ çekirdekleri arasındaki uzaklık X-ışınlarıyla ölçülebilir: yaklaşık 282 pm (kristalin birim küpünün kenarı ≈ 564 pm, bunun yarısı).</p>
    <p><b>Kavramla bağ:</b> Na atomu (186 pm) Cl atomundan (99 pm) büyüktür; ama iyonlarda durum tersine döner: Na⁺ dış katmanını kaybettiği için küçülür (102 pm), Cl⁻ aynı katmana bir elektron eklendiği için büyür (181 pm).</p>
    <p><b>Hesap:</b> İki iyon yarıçapının toplamı 102 + 181 = 283 pm; ölçülen uzaklık ≈ 282 pm. Uyum 1 pm içindedir. Na'nın küçülme oranı (186 − 102) / 186 ≈ %45, Cl'nin büyüme oranı (181 − 99) / 99 ≈ %83.</p>
    <p><b>Sonuç:</b> Tuz kristalinin hacminin büyük bölümünü klorür iyonları kaplar; küçük sodyum iyonları onların arasındaki boşluklara yerleşir. "Na büyük, Cl küçük" atomlar için doğrudur, iyonlar için yanlıştır.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Kocaeli'nin kaynak atölyeleri: argonla ark daha kolay başlar</h3>
    <p><b>Durum:</b> Kocaeli'deki metal işleme atölyelerinde kullanılan bazı kaynak yöntemlerinde elektrik arkı argon ya da helyum gazı içinde oluşturulur. Arkın başlaması ve sürmesi için gaz atomlarının bir kısmının iyonlaşıp elektriği ileten bir gaz (plazma) oluşturması gerekir. Kaynakçılar argonla arkın daha kolay başladığını, helyumla ise daha yüksek gerilim gerektiğini ve arkın daha sıcak olduğunu bilir.</p>
    <p><b>Kavramla bağ:</b> İkisi de soy gazdır (8A); He'nin elektronları 1. katmanda, Ar'nin değerlik elektronları 3. katmandadır. Grupta aşağı inildikçe iyonlaşma enerjisi azalır.</p>
    <p><b>Hesap:</b> İE₁: He ≈ 2372 kJ/mol, Ar ≈ 1521 kJ/mol. 2372 / 1521 ≈ 1,56: bir mol helyum atomunu iyonlaştırmak, argona göre yaklaşık 1,56 kat (851 kJ daha fazla) enerji ister.</p>
    <p><b>Sonuç:</b> Elektronunu daha kolay bırakan argon arkı kolay başlatır; helyum ise daha fazla enerji isteyen ama daha sıcak bir ark verir. Gaz seçimi, kaynak yapılacak metalin kalınlığına ve türüne göre yapılır; temelde yatan fark bir periyodik eğilimdir.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Elektrikli bisikletin bataryası: lityum mu, sodyum mu?</h3>
    <p><b>Durum:</b> Elektrikli bisikletler lityum iyon bataryalarla çalışır. Lityum pahalı ve sınırlı bir kaynak olduğu için sodyum iyon bataryalar da geliştirilmektedir. Bisiklet için önemli olan, aynı yükü taşıyan bataryanın hafif ve küçük olmasıdır.</p>
    <p><b>Kavramla bağ:</b> İki metal de 1A'dadır: tek değerlik elektronlarını kolayca verir (İE₁: Li ≈ 520, Na ≈ 496 kJ/mol) ve +1 yüklü iyon olur. Bataryada enerji bu iyonların elektrotlar arasında taşınmasıyla depolanır. Ama Na bir katman aşağıdadır: iyonu daha büyük, atomu daha ağırdır.</p>
    <p><b>Hesap:</b> İyon yarıçapları Li⁺ ≈ 76 pm, Na⁺ ≈ 102 pm. Hacim yarıçapın küpüyle orantılıdır: (102 / 76)³ ≈ 2,4; Na⁺ yaklaşık 2,4 kat daha fazla yer kaplar. Molar kütleler 6,94 ve 22,99 g/mol: aynı sayıda iyon için sodyum 22,99 / 6,94 ≈ 3,3 kat daha ağırdır.</p>
    <p><b>Sonuç:</b> Sodyum ucuz ve bol olduğu için sabit enerji depolamada umut vericidir; ama hafiflik ve küçüklük isteyen bisiklet ve telefon bataryalarında lityumun küçük iyonu öne çıkar. Grupta bir basamak aşağı inmek, bir mühendislik kararını değiştirir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Yarıçap ve iyonlaşma enerjisi ısı haritası</h3>
    <div class="hint">Tablonun A grupları gösterilmiştir (d bloğu atlandı). Üstteki düğmelerle haritayı <b>atom yarıçapına</b> ya da <b>1. iyonlaşma enerjisine</b> göre boya: koyu renk büyük değer demektir. Bir hücreye dokun, sonra ikinci bir hücreye dokun: iki element karşılaştırılır ve farkın nedeni yazılır. "Eğilim okları" genel yönleri çizer. "Görev" düğmesi sana üç element verir: istenen elementi haritada seç. Be-B, N-O ve Al-Ga çiftlerine özellikle bak.</div>
    <div class="ctrl"><button id="hmR">Atom yarıçapı</button><button class="alt" id="hmE">1. iyonlaşma enerjisi</button><button class="alt" id="hmArr">Eğilim okları</button></div>
    <div class="svgwrap"><svg id="hmSvg" viewBox="0 0 640 340" role="img" aria-label="A gruplarında atom yarıçapı ya da iyonlaşma enerjisi ısı haritası"></svg></div>
    <div class="ctrl"><button id="hmTask">Görev başlat</button><button class="alt" id="hmClr">Seçimi temizle</button></div>
    <div class="readout" id="hmOut" style="display:block">Bir hücreye dokun.</div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Atom yarıçapının sol alta doğru büyüdüğünü, iyonlaşma enerjisinin ise sağ üste doğru büyüdüğünü: iki harita birbirinin neredeyse aynadaki görüntüsüdür, çünkü küçük atom elektronunu sıkı tutar. Eğilimden sapmalar da görünür: periyotta 2A → 3A ve 5A → 6A geçişlerinde İE düşer; 13. grupta Ga, araya giren 3d¹⁰ elektronları çekirdek yükünü iyi perdelemediği için beklenenden küçüktür (bu tabloda Al'den bile biraz küçük) ve İE₁'i Al'ninkine çok yakındır.</div>
  <div class="sim">
    <h3>İyonlaşma enerjisi merdiveni: sıçramayı bul</h3>
    <div class="hint">Atom numarası 20'den küçük ya da 20'ye eşit gizemli bir elementin ardışık iyonlaşma enerjileri merdiven basamakları gibi çizilir. Dikey eksen <b>logaritmiktir</b> (her çizgi 10 kat: 100, 1000, 10 000 …); bu sayede küçük ve büyük değerler aynı grafikte okunur. Önce büyük sıçramanın hangi iki basamak arasında olduğunu seç, sonra grubu seç. Cevaptan sonra oranlar ve elementin kimliği açılır. "Yeni gizemli element" ile 10 farklı element dene.</div>
    <div class="ctrl"><button id="ldNext">Yeni gizemli element</button></div>
    <div class="svgwrap"><svg id="ldSvg" viewBox="0 0 640 290" role="img" aria-label="Ardışık iyonlaşma enerjileri merdiveni, logaritmik eksen"></svg></div>
    <div class="ctrl" id="ldSteps"></div>
    <div class="ctrl" id="ldGrp"></div>
    <div class="readout" id="ldOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Ardışık iyonlaşma enerjilerinin her basamakta arttığını, ama değerlik elektronları bittiğinde iç katmana geçişte çok büyük bir sıçrama yaptığını. Sıçramadan önceki basamak sayısı değerlik elektronu sayısını, dolayısıyla A grubunu verir. Logaritmik eksende bile sıçrama belirgin bir "duvar" gibi görünür; gerçek sayılarda artış Li'de 14 kata, Na'da 9 kata kadar çıkar.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) "Perdeleme etkisi" simülasyonunda Na'dan Cl'ye giderken iç elektron sayısı kaç kez değişiyor? Z<sub>etkin</sub> ve yarıçap nasıl değişiyor? &nbsp; 2) Isı haritasında yarıçap modunda en koyu ve en açık hücre hangisi? İE modunda aynı hücreler ne renk? &nbsp; 3) Isı haritasında Mg ile Al'yi, sonra P ile S'yi karşılaştır: İE neden beklenenin tersine? &nbsp; 4) Merdivende Be, Mg ve Ca için sıçrama aynı basamakta mı? İE₁ değerlerini karşılaştırarak üçünü yukarıdan aşağıya sırala.</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · ₃Li, ₁₁Na, ₁₉K ve ₁₁Na, ₁₂Mg, ₁₇Cl atomlarını yarıçapa göre sırala</h3>
    <ol class="steps">
      <li>Li, Na, K aynı gruptadır (1A); değerlik katmanları n = 2, 3, 4. Katman sayısı arttıkça yarıçap büyür: <b>K &gt; Na &gt; Li</b> (≈ 227 &gt; 186 &gt; 152 pm).<div class="why">Grupta Z<sub>etkin</sub> hemen hemen sabittir (basit modelde 1); belirleyici etken katman sayısıdır.</div></li>
      <li>Na, Mg, Cl aynı periyottadır (3. periyot); üçünün de değerlik elektronları n = 3 katmanındadır. Z<sub>etkin</sub> (basit model): Na 1, Mg 2, Cl 7.<div class="why">Aynı katmanda, çekirdek yükü büyük olan dış elektronları daha çok çeker.</div></li>
      <li>Z<sub>etkin</sub> arttıkça yarıçap küçülür: <b>Na &gt; Mg &gt; Cl</b> (≈ 186 &gt; 160 &gt; 99 pm).<div class="why">Proton ve elektron sayısının artması atomu büyütmez; eklenen elektronlar aynı katmana girer.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Na ile Na⁺ ve Cl ile Cl⁻ boyutlarını karşılaştır</h3>
    <ol class="steps">
      <li>Na: 11 p, 11 e⁻, katmanlar 2-8-1. Na⁺: 11 p, 10 e⁻, katmanlar 2-8. Dış katman tamamen boşaldı: <b>Na⁺ &lt; Na</b> (≈ 102 &lt; 186 pm).<div class="why">Katyon olurken bir katman kaybedilir; ayrıca 11 proton artık 10 elektronu çeker.</div></li>
      <li>Cl: 17 p, 17 e⁻, katmanlar 2-8-7. Cl⁻: 17 p, 18 e⁻, katmanlar 2-8-8. Aynı katmana bir elektron eklendi: <b>Cl⁻ &gt; Cl</b> (≈ 181 &gt; 99 pm).<div class="why">Elektronlar arası itme artar, proton sayısı aynı kalır; elektron bulutu genişler.</div></li>
      <li>Sonuç: atomlarda Na &gt; Cl iken iyonlarda Cl⁻ &gt; Na⁺. Cl⁻ iyonunda 3 katman, Na⁺ iyonunda 2 katman vardır.<div class="why">İyon sıralaması atom sıralamasından çıkarılamaz; iyonun kendi katman sayısına ve proton/elektron dengesine bakılır.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · 2. periyot elementlerini 1. iyonlaşma enerjisine göre sırala</h3>
    <ol class="steps">
      <li>Genel eğilim: soldan sağa Z<sub>etkin</sub> artar, yarıçap küçülür, İE₁ artar. İlk tahmin: Li &lt; Be &lt; B &lt; C &lt; N &lt; O &lt; F &lt; Ne.<div class="why">Eğilim bir başlangıç noktasıdır; istisnalar dizilimden kontrol edilir.</div></li>
      <li>2A-3A: B'nin koparılan elektronu 2p¹'dedir, Be'ninki dolu 2s²'den gelir → B &lt; Be. 5A-6A: O'nun 2p⁴ diziliminde eşleşmiş elektron vardır, N'nin 2p³'ü yarı doludur → O &lt; N.<div class="why">p elektronu s elektronundan daha yüksek enerjilidir; eşleşmiş elektronlar birbirini iter.</div></li>
      <li>Doğru sıra: <b>Li &lt; B &lt; Be &lt; C &lt; O &lt; N &lt; F &lt; Ne</b> (520 &lt; 801 &lt; 899 &lt; 1086 &lt; 1314 &lt; 1402 &lt; 1681 &lt; 2081 kJ/mol).<div class="why">İki istisna yalnız komşu çiftlerin yerini değiştirir: B ile Be, O ile N.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · O²⁻, F⁻, Na⁺, Mg²⁺ ve Al³⁺ iyonlarını yarıçapa göre sırala</h3>
    <ol class="steps">
      <li>Elektron sayıları: O²⁻ 8 + 2 = 10, F⁻ 9 + 1 = 10, Na⁺ 11 − 1 = 10, Mg²⁺ 12 − 2 = 10, Al³⁺ 13 − 3 = 10. Hepsi 10 elektronlu, [Ne] dizilimli: <b>izoelektronik</b>.<div class="why">e = Z − yük (H3). Elektron sayısı ve dizilim aynıysa tek fark proton sayısıdır.</div></li>
      <li>Proton sayıları 8, 9, 11, 12, 13. Aynı 10 elektronu çeken yük arttıkça bulut daralır.<div class="why">Proton/elektron oranı: O²⁻ 0,8 → Al³⁺ 1,3.</div></li>
      <li>Sıra: <b>O²⁻ &gt; F⁻ &gt; Na⁺ &gt; Mg²⁺ &gt; Al³⁺</b> (≈ 140 &gt; 133 &gt; 102 &gt; 72 &gt; 54 pm).<div class="why">İzoelektronik dizide proton sayısı en küçük olan en büyüktür.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Ardışık iyonlaşma enerjilerinden grup bul: 578 · 1817 · 2745 · 11577 kJ/mol</h3>
    <ol class="steps">
      <li>Oranlar: 1817 / 578 ≈ 3,14; 2745 / 1817 ≈ 1,51; 11577 / 2745 ≈ 4,22. Farklar: 1239, 928, <b>8832</b>.<div class="why">Hem oran hem fark aynı basamağı gösterir: en büyük artış İE₃ → İE₄ arasındadır.</div></li>
      <li>Sıçramadan önce 3 değer var → 3 değerlik elektronu → <b>3A</b>. Z ≤ 20 ise bu element ₁₃Al'dir (2-8-3).<div class="why">4. elektron, [Ne] dizilimli iç katmandan koparılır. İlk oranın da büyük (3,14) olmasının nedeni: 1. elektron 3p'den, 2. elektron 3s'ten gelir.</div></li>
      <li>Al³⁺ oluşturmak için gereken toplam enerji: 578 + 1817 + 2745 = <b>5140 kJ/mol</b>.<div class="why">Her basamağın enerjisi toplanır; Al⁴⁺ için 11577 kJ/mol daha gerekirdi, bu yüzden Al bileşiklerinde +3 yüklüdür.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Gizemli element: 787 · 1577 · 3232 · 4356 · 16091 kJ/mol (Z ≤ 20)</h3>
    <ol class="steps">
      <li>Oranlar: ≈ 2,00; 2,05; 1,35; <b>3,69</b>. Farklar: 790, 1655, 1124, <b>11735</b>. Sıçrama İE₄ → İE₅ arasında → 4 değerlik elektronu → <b>4A</b>.<div class="why">Değerlik katmanı içindeki oranlar 1,3 ile 2,1 arasında kalmış; iç katmana geçişteki fark, diğer farkların en büyüğünün 7 katını aşıyor.</div></li>
      <li>Z ≤ 20 olan 4A elementleri C (2. periyot) ve Si (3. periyot). C'nin İE₁'i ≈ 1086 kJ/mol; gizemli elementinki 787 kJ/mol, yani daha küçük.<div class="why">Grupta aşağı inildikçe İE₁ azalır; daha küçük İE₁, daha aşağıdaki element demektir.</div></li>
      <li>Element C'nin altındaki <b>₁₄Si</b>'dir: 3. periyot, 4A, katmanlar 2-8-4. Kontrol: Si'nin yarıçapı (≈ 118 pm) C'ninkinden (≈ 77 pm) büyüktür; İE₁'in küçük olmasıyla uyumlu.<div class="why">Grup sıçramadan, periyot aynı gruptaki bir elementle karşılaştırmadan bulunur.</div></li>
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
    <div class="card"><b>Atom yarıçapı</b>Bağlı iki özdeş atomun çekirdekleri arası uzaklığın yarısı (kovalent, metalik; pm). Periyotta sağa: Z<sub>etkin</sub> ↑, aynı katman → küçülür. Grupta aşağı: katman ↑ → büyür. En büyük sol altta, en küçük sağ üstte.</div>
    <div class="card"><b>İyon yarıçapı</b>Katyon &lt; atomu (dış katman boşalır: Na 186 → Na⁺ 102 pm). Anyon &gt; atomu (aynı katmana e⁻ eklenir: Cl 99 → Cl⁻ 181 pm). İzoelektronik dizi: O²⁻ &gt; F⁻ &gt; Na⁺ &gt; Mg²⁺ &gt; Al³⁺.</div>
    <div class="card"><b>İyonlaşma enerjisi</b>X(g) + İE → X⁺(g) + e⁻; her zaman pozitif, kJ/mol. Grupta aşağı azalır, periyotta sağa genel olarak artar. En büyük He, her periyotta en büyük soy gaz, en küçük 1A. İstisnalar: 2A &gt; 3A (Be &gt; B, Mg &gt; Al), 5A &gt; 6A (N &gt; O, P &gt; S).</div>
    <div class="card"><b>Ardışık İE ve büyük sıçrama</b>İE₁ &lt; İE₂ &lt; İE₃ &lt; … Değerlik elektronları bitince iç katmana geçişte büyük sıçrama. Sıçramadan önceki değer sayısı = değerlik e⁻ = A grubu (Na 1A, Mg 2A, Al 3A). Periyot: İE₁'i grup arkadaşıyla karşılaştır.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Periyotta proton ve elektron sayısı arttığı için atomun büyüdüğünü sanmak: aynı katmanda Z<sub>etkin</sub> arttığından atom küçülür (Na 186 → Cl 99 pm).</li>
    <li>İyonları atomlar gibi sıralamak ya da "yükü büyük olan büyüktür" demek: katyon atomundan küçük, anyon büyük; Cl⁻ &gt; Na⁺; izoelektronik dizide proton sayısı büyük olan küçük.</li>
    <li>İE istisnalarını unutmak (Be &gt; B, Mg &gt; Al, N &gt; O, P &gt; S) ya da onları yarıçapla açıklamaya çalışmak: neden, koparılan elektronun orbitalidir (np¹ ve eşleşmiş np⁴ elektronu).</li>
    <li>Ardışık İE tablosunda veri sayısını ya da sıçramanın geldiği İE numarasını grup sanmak: grup = sıçramadan <b>önceki</b> değer sayısı (İE₂ → İE₃ sıçraması → 2A).</li>
    <li>İE ile yarıçapın ilişkisini ters kurmak ("büyük atomun İE'si büyüktür") ya da iyonlaşmada enerji açığa çıktığını sanmak: büyük atom elektronunu gevşek tutar, İE küçüktür; iyonlaşma her zaman enerji ister.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Hafta 8: <b>periyodik özellikler II — elektron ilgisi, elektronegatiflik, metalik özellik</b>. Bu hafta atomların elektron <b>vermesini</b> inceledik. Gelecek hafta öbür yüzü soracağız: bir atom elektron <b>alırken</b> ne olur, bir bağdaki ortak elektronları hangi atom kendine daha çok çeker ve bunlar periyodik tabloda nasıl değişir? Halojenlerin aşağı doğru azalan etkinliği de orada açıklanacak; ardından bütün periyodik eğilimleri tek bir haritada toplayacağız. Hazırlık: Isı haritasında İE modunu aç ve F, Cl, Br, I'nın İE₁ değerlerini yaz; sonra "Bu atomlar elektron vermek yerine neden elektron alır?" sorusuna kısa bir tahmin yaz.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# =====================================================================
# 3) Hatırlatma ve test
# =====================================================================
MINI_L=[
 {"s":"<span class=\"tag\">Geçen hafta</span> ₁₉K hangi aileye aittir ve kararlı hâlde hangi iyonu oluşturur?","o":["Alkali metal; K⁺ iyonu","Toprak alkali metal; K²⁺ iyonu","Halojen; K⁻ iyonu","Soy gaz; iyon oluşturmaz"],"a":0,
  "e":"K [Ar] 4s¹ → 1A, alkali metal; tek değerlik elektronunu vererek K⁺ olur ve [Ar] dizilimine ulaşır. Toprak alkali 2A (ns²), halojen 7A (ns² np⁵), soy gaz 8A'dır. Bu hafta: potasyumun bu elektronu neden bu kadar kolay verdiğini (İE₁ ≈ 419 kJ/mol) açıklayacağız."},
 {"s":"<span class=\"tag\">2 hafta önce</span> 3. periyot 2A grubundaki elementin atom numarası kaçtır?","o":["12","4","20","2"],"a":0,
  "e":"3. periyot [Ne] ile başlar; 2A → 3s² → [Ne] 3s² → Z = 10 + 2 = 12 (Mg). 4 Be'dir (2. periyot), 20 Ca'dır (4. periyot); 2 grup numarasının kendisidir. Bu hafta: Mg'nin ardışık iyonlaşma enerjilerinde büyük sıçramanın 2. elektrondan sonra geldiğini göreceğiz."},
 {"s":"<span class=\"tag\">4 hafta önce</span> ₁₃Al³⁺ iyonunda kaç elektron vardır?","o":["10","13","16","3"],"a":0,
  "e":"e = Z − yük = 13 − 3 = 10. 13 nötr atomun elektron sayısıdır; 16 yükü eklemektir (anyondaki gibi); 3 yükün kendisidir. Al³⁺ 10 elektronuyla Ne, Na⁺ ve F⁻ ile izoelektroniktir. Bu hafta: Al³⁺ iyonunun (≈ 54 pm) Al atomundan (≈ 143 pm) neden çok küçük olduğunu göreceğiz."}]

QUIZ_L=[
 # --- temel (4) ---
 {"s":"Periyodik tabloda bir grupta yukarıdan aşağıya inildikçe atom yarıçapı artar. Bunun temel nedeni hangisidir?","o":["Elektron katmanı sayısının artması","Çekirdekteki proton sayısının azalması","Değerlik elektronu sayısının artması","Çekirdeğin dış elektronları daha güçlü çekmesi"],"a":0,
  "e":"Grupta her adımda yeni bir katman eklenir (Li n = 2, Na n = 3, K n = 4); dış elektronlar çekirdekten uzaklaşır. Proton sayısı azalmaz, artar; aynı gruptaki elementlerin değerlik elektronu sayısı aynıdır; çekim güçlenseydi atom küçülürdü."},
 {"s":"Aşağıdaki karşılaştırmalardan hangisi doğrudur?","o":["Cl⁻ iyonu Cl atomundan büyüktür","Na⁺ iyonu Na atomundan büyüktür","Mg²⁺ iyonu Mg atomundan büyüktür","F⁻ iyonu F atomundan küçüktür"],"a":0,
  "e":"Anyon atomundan büyüktür: Cl⁻ (≈ 181 pm) aynı katmana bir elektron almıştır, Cl ≈ 99 pm. Katyonlar dış katmanlarını kaybettiği için atomlarından küçüktür (Na⁺ 102 &lt; Na 186; Mg²⁺ 72 &lt; Mg 160). F⁻ de bir anyondur, F atomundan büyüktür (133 &gt; 72)."},
 {"s":"İyonlaşma enerjisi için aşağıdakilerden hangisi doğrudur?","o":["Gaz hâlindeki nötr bir atomdan en gevşek bağlı elektronu koparmak için gereken enerjidir","Bir atomdan elektron koparılırken dışarıya verilen enerjidir","Bir atomun bütün elektronlarını koparmak için gereken toplam enerjidir","Katı hâldeki bir metalden tek bir elektron koparmak için gereken en küçük enerjidir"],"a":0,
  "e":"Tanımda iki koşul vardır: atom gaz hâlinde olmalı ve en dıştaki (en gevşek bağlı) elektron koparılmalıdır. Elektron koparmak her zaman enerji ister, enerji açığa çıkmaz. Bütün elektronlar değil, bir elektron söz konusudur; katı metal değil, tek tek gaz atomları kullanılır."},
 {"s":"₁₁Na, ₁₂Mg ve ₁₇Cl atomlarının yarıçaplarının büyükten küçüğe sıralanışı hangisidir?","o":["Na > Mg > Cl","Cl > Mg > Na","Mg > Na > Cl","Cl > Na > Mg"],"a":0,
  "e":"Üçü de 3. periyottadır; soldan sağa Z<sub>etkin</sub> artar, yarıçap küçülür: Na (≈ 186) &gt; Mg (≈ 160) &gt; Cl (≈ 99 pm). Cl &gt; Mg &gt; Na, proton sayısı arttıkça atomun büyüdüğünü sanmaktır."},
 # --- orta (5) ---
 {"s":"<b>Bilgi:</b> 1. iyonlaşma enerjileri: ₄Be ≈ 899 kJ/mol, ₅B ≈ 801 kJ/mol.<br>Periyotta soldan sağa genel eğilim artış yönünde olduğu hâlde B'nin 1. iyonlaşma enerjisinin Be'ninkinden küçük olmasının nedeni hangisidir?","o":["B'den koparılan elektronun 2p'de olması ve 2s elektronlarınca perdelenmesi","B'nin proton sayısının Be'ninkinden küçük olması","B'nin değerlik elektronlarının 3. katmanda bulunması","B'nin 2p orbitalinin yarı dolu ve kararsız olması"],"a":0,
  "e":"Be 1s² 2s², B 1s² 2s² 2p¹. Be'den dolu 2s orbitalindeki elektron, B'den ise tek 2p elektronu koparılır; 2p elektronu daha yüksek enerjilidir ve 2s² elektronlarınca kısmen perdelenir. B'nin proton sayısı (5) Be'ninkinden (4) büyüktür; değerlik elektronları 2. katmandadır; 2p¹ yarı dolu değildir (yarı dolu p³'tür)."},
 {"s":"X elementinin ardışık iyonlaşma enerjileri (kJ/mol): İE₁ = 738, İE₂ = 1451, İE₃ = 7733, İE₄ = 10543.<br>X hangi gruptadır?","o":["2A","1A","3A","4A"],"a":0,
  "e":"Oranlar: 1451 / 738 ≈ 2,0; 7733 / 1451 ≈ 5,3; 10543 / 7733 ≈ 1,4. Büyük sıçrama İE₂ → İE₃ arasında; sıçramadan önce 2 değer var → 2 değerlik elektronu → 2A (bu değerler Mg'nindir). 3A, sıçramanın geldiği İE₃'ün numarasını almaktır; 4A, veri sayısını grup saymaktır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bazı telefon ekranlarının camı erimiş bir potasyum tuzu banyosunda bekletilir: camın yüzeyindeki Na⁺ iyonlarının yerine K⁺ iyonları girer. Yerine giren iyonlar sıkışarak yüzeyde camı çatlamaya karşı dayanıklı kılan bir gerilim oluşturur.<br>K⁺ iyonlarının Na⁺ iyonlarından kalan yerlere sıkışarak girmesinin nedeni hangisidir?","o":["K⁺ iyonunun bir elektron katmanı fazla olduğu için Na⁺ iyonundan büyük olması","K⁺ iyonunun yükünün Na⁺ iyonunun yükünden büyük olması","K⁺ iyonunun proton sayısı az olduğu için Na⁺ iyonundan büyük olması","K⁺ iyonunun Na⁺ iyonundan küçük olup boşluğa gevşek oturması"],"a":0,
  "e":"K⁺ [Ar] dizilimlidir (2-8-8, üç katman), Na⁺ [Ne] dizilimlidir (2-8, iki katman). Bir katman fazla olduğu için K⁺ (≈ 138 pm) Na⁺ iyonundan (≈ 102 pm) büyüktür ve yerine girdiği boşluğa sıkışır. İkisinin yükü de +1'dir; K'nin proton sayısı (19) Na'nınkinden (11) büyüktür; K⁺ daha küçük olsaydı gerilim oluşmazdı."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> İzmit Körfezi'nin suyunda da, bütün deniz sularında olduğu gibi, en bol çözünmüş iyonlar arasında Na⁺, Mg²⁺ ve Cl⁻ bulunur.<br>Bu üç iyonun yarıçaplarının büyükten küçüğe sıralanışı hangisidir?","o":["Cl⁻ > Na⁺ > Mg²⁺","Mg²⁺ > Na⁺ > Cl⁻","Na⁺ > Mg²⁺ > Cl⁻","Cl⁻ > Mg²⁺ > Na⁺"],"a":0,
  "e":"Cl⁻ üç katmanlıdır (2-8-8, ≈ 181 pm). Na⁺ ve Mg²⁺ ikisi de 10 elektronlu ve iki katmanlıdır (izoelektronik); proton sayısı büyük olan Mg²⁺ (12 p) daha küçüktür: Na⁺ ≈ 102, Mg²⁺ ≈ 72 pm. Na⁺ &gt; Mg²⁺ &gt; Cl⁻, atom sırasını (Na &gt; Mg &gt; Cl) iyonlara taşımaktır; Mg²⁺ &gt; Na⁺, yükü büyük olanı büyük sanmaktır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Kocaeli'deki metal atölyelerinde kullanılan bazı kaynak yöntemlerinde elektrik arkı argon ya da helyum gazı içinde oluşturulur. Arkın başlaması için gaz atomlarının bir kısmının iyonlaşması gerekir. 1. iyonlaşma enerjileri: Ar ≈ 1521 kJ/mol, He ≈ 2372 kJ/mol.<br>Aşağıdakilerden hangisi doğrudur?","o":["He atomlarını iyonlaştırmak daha zordur, çünkü He'nin elektronları çekirdeğe en yakın katmandadır","Ar atomlarını iyonlaştırmak daha zordur, çünkü Ar'nin proton sayısı He'ninkinden büyüktür","İkisi de soy gaz olduğu için iyonlaşma enerjileri eşittir ve ark iki gazda aynı kolaylıkla başlar","He atomlarını iyonlaştırmak daha zordur, çünkü He'nin elektron katmanı sayısı Ar'ninkinden fazladır"],"a":0,
  "e":"He'nin iki elektronu 1. katmandadır, çekirdeğe çok yakındır ve perdelenmez; Ar'nin değerlik elektronları 3. katmandadır. Grupta aşağı inildikçe İE azalır: 2372 &gt; 1521 kJ/mol (≈ 1,56 kat). Bu yüzden ark argonla daha kolay başlar. Ar'nin proton sayısı büyük ama değerlik elektronları daha uzakta ve perdelenmiş; aynı grupta olmak İE'lerin eşit olması demek değildir; He'nin tek katmanı vardır."},
 # --- fen lisesi (3) ---
 {"s":"Aynı periyottaki X ve Y elementlerinin ardışık iyonlaşma enerjileri (kJ/mol):<br>X: 520 · 7298 · 11815<br>Y: 801 · 2427 · 3660 · 25026<br>Buna göre aşağıdakilerden hangisi doğrudur?","o":["X 1A, Y 3A grubundadır; X'in atom yarıçapı Y'ninkinden büyüktür","X 1A, Y 3A grubundadır; Y'nin atom yarıçapı X'inkinden büyüktür","X 3A, Y 4A grubundadır; X'in atom yarıçapı Y'ninkinden büyüktür","X 2A, Y 3A grubundadır; Y'nin atom yarıçapı X'inkinden büyüktür"],"a":0,
  "e":"X: sıçrama İE₁ → İE₂ (×14) → 1A. Y: sıçrama İE₃ → İE₄ (×6,8) → 3A. Aynı periyotta 1A, 3A'nın solundadır; soldan sağa yarıçap küçüldüğü için X'in yarıçapı büyüktür (bu değerler Li ve B'nindir: ≈ 152 ve 85 pm). 3A ile 4A veri sayısını grup saymaktır; 2A, sıçramanın geldiği İE₂'nin numarasını almaktır."},
 {"s":"<b>Bilgi:</b> 2. iyonlaşma enerjileri: ₁₁Na ≈ 4562 kJ/mol, ₁₂Mg ≈ 1451 kJ/mol.<br>Mg'nin proton sayısı daha büyük olduğu hâlde 2. iyonlaşma enerjisinin Na'nınkinden çok küçük olmasının nedeni hangisidir?","o":["Na'nın 2. elektronunun dolu 2p katmanından, Mg'ninkinin ise 3s'ten koparılması","Mg⁺ iyonunun daha fazla elektron taşıdığı için Na⁺ iyonundan küçük olması","Na⁺ iyonunun yarıçapının Mg⁺ iyonunun yarıçapından büyük olması","Mg'nin 2. elektronunun 3p orbitalinden koparılması"],"a":0,
  "e":"Na⁺ [Ne] dizilimlidir: 2. elektron iç katmandan (2p) koparılır, bu yüzden büyük sıçrama Na'da İE₂'dedir. Mg⁺ ise [Ne] 3s¹ dizilimlidir: 2. elektron hâlâ değerlik katmanından (3s) gelir. Mg⁺ iyonunun 3. katmanda elektronu olduğu için bu iyon Na⁺ iyonundan büyüktür, küçük değil; Mg'nin 3p elektronu yoktur."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bazı yol ve köprü aydınlatmalarında kullanılan sodyum buharlı lambaların sarı ışığı (589 nm), uyarılmış sodyum atomlarında elektronun alt enerji düzeyine dönerken yaydığı ışıktır (H3). Sodyumun 1. iyonlaşma enerjisi ≈ 496 kJ/mol; Avogadro sayısı 6,022×10²³ mol⁻¹; bir fotonun enerjisi E = h·c / λ, h·c ≈ 1,986×10⁻²⁵ J·m.<br>Gaz hâlindeki tek bir sodyum atomunu iyonlaştırabilecek bir fotonun dalga boyu en çok yaklaşık kaç nm olabilir?","o":["241","589","2,41×10⁵","4,0×10⁻²²"],"a":0,
  "e":"Bir atom için enerji: 496 000 J/mol / 6,022×10²³ mol⁻¹ ≈ 8,24×10⁻¹⁹ J. λ = h·c / E = 1,986×10⁻²⁵ / 8,24×10⁻¹⁹ ≈ 2,41×10⁻⁷ m ≈ 241 nm (morötesi). Dalga boyu bundan uzun olan foton daha az enerji taşır ve atomu iyonlaştıramaz. 589 nm uyarılma ile iyonlaşmayı karıştırmaktır (sarı ışık iyonlaştırmaz); 2,41×10⁵ nm kJ'yi J'ye çevirmemektir; 4,0×10⁻²² nm Avogadro sayısına bölmeyi unutmaktır."},
 # --- açık uçlu (2) ---
 {"open":True,"s":"3. periyot elementlerinin 1. iyonlaşma enerjileri (kJ/mol, yaklaşık): Na 496, Mg 738, Al 578, Si 787, P 1012, S 1000, Cl 1251, Ar 1521. Periyot boyunca genel eğilimi Z<sub>etkin</sub> ve yarıçapla açıkla. Eğilimin bozulduğu iki yeri bul ve her birini elektron dizilimleriyle (orbital düzeyinde) açıkla.","ans":"Genel eğilim: soldan sağa değerlik elektronları aynı katmana (n = 3) eklenir, iç elektron sayısı (10) sabit kalırken proton sayısı artar; Z<sub>etkin</sub> büyür, yarıçap küçülür, elektron daha sıkı tutulur → İE₁ artar (Na 496 → Ar 1521). Birinci istisna Mg (738) &gt; Al (578): Mg [Ne] 3s², Al [Ne] 3s² 3p¹; Al'den koparılan 3p elektronu daha yüksek enerjilidir ve 3s² elektronlarınca kısmen perdelenir. İkinci istisna P (1012) &gt; S (1000): P [Ne] 3s² 3p³ (yarı dolu, her p orbitalinde bir elektron), S [Ne] 3s² 3p⁴; S'de bir p orbitalinde iki elektron eşleşmiştir ve birbirini iter, bu elektronu koparmak daha kolaydır.","e":"Z<sub>etkin</sub> ↑ ve yarıçap ↓ ile genel artış + Mg &gt; Al (3p¹ elektronu, yüksek enerji, 3s perdelemesi) + P &gt; S (3p⁴'te eşleşmiş elektronların itmesi, p³ yarı dolu) beklenir."},
 {"open":True,"s":"Atom numarası 20'den küçük ya da 20'ye eşit olan X elementinin ardışık iyonlaşma enerjileri (kJ/mol): 590 · 1145 · 4912 · 6491. Magnezyumun 1. iyonlaşma enerjisi ≈ 738 kJ/mol'dür. X'in grubunu gerekçesiyle bul; X'in hangi element olduğunu ve periyodunu belirle. X atomu ile Mg atomunun yarıçaplarını ve X atomu ile X²⁺ iyonunun yarıçaplarını karşılaştır.","ans":"Oranlar ≈ 1,94; 4,29; 1,32 (farklar 555, 3767, 1579): büyük sıçrama İE₂ → İE₃ arasında; sıçramadan önce 2 değer var → 2 değerlik elektronu → 2A. Z ≤ 20 olan 2A elementleri Be, Mg, Ca'dır. X'in İE₁'i (590) Mg'ninkinden (738) küçüktür; grupta aşağı inildikçe İE azaldığından X, Mg'nin altındadır: X = ₂₀Ca, 4. periyot (katmanlar 2-8-8-2). Ca bir katman fazla olduğu için Mg'den büyüktür (≈ 197 &gt; 160 pm). Ca²⁺ dış katmanını (4. katman) kaybettiği için Ca atomundan çok küçüktür (≈ 100 &lt; 197 pm).","e":"Sıçrama İE₂ → İE₃ → 2A + İE₁ 590 &lt; 738 → Mg'nin altında → Ca, 4. periyot + Ca &gt; Mg (katman) + Ca²⁺ &lt; Ca (dış katman boşalır) beklenir."}]
assert len(QUIZ_L)==14 and sum(1 for q in QUIZ_L if not q.get('open'))==12 and sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 for q in QUIZ_L+MINI_L if not q.get('open')) and all(len(q['o'])==4 and len(set(q['o']))==4 for q in QUIZ_L+MINI_L if not q.get('open'))
_longest=sum(1 for q in QUIZ_L if not q.get('open') and all(len(q['o'][0])>len(x) for x in q['o'][1:]))
assert _longest<=4,('doğru seçenek en uzun',_longest)
# --- sayısal / olgusal cevapların yeniden hesaplanması ---
assert pos(19)==(4,1) and MINI_L[0]['o'][0].startswith('Alkali')
assert NOBLE[2]+2==12 and pos(12)==(3,2) and MINI_L[1]['o'][0]=='12' and pos(4)==(2,2) and pos(20)==(4,2)
assert 13-3==10 and MINI_L[2]['o'][0]=='10'
_rk=lambda ss:' > '.join(sorted(ss,key=lambda s:-R[s]))
assert QUIZ_L[3]['o'][0]==_rk(['Na','Mg','Cl'])
assert IE1['Be']>IE1['B'] and '899' in QUIZ_L[4]['s'] and '801' in QUIZ_L[4]['s']
_q6=[738,1451,7733,10543];assert _q6==SUCC['Mg'] and f'{jump(_q6)}A'==QUIZ_L[5]['o'][0] and len(_q6)==4 and QUIZ_L[5]['o'][3]=='4A' and QUIZ_L[5]['o'][2]=='3A'
assert IR['K⁺']>IR['Na⁺'] and pos(19)[0]==pos(11)[0]+1
_ik=lambda ss:' > '.join(sorted(ss,key=lambda s:-IR[s]))
assert QUIZ_L[7]['o'][0]==_ik(['Na⁺','Mg²⁺','Cl⁻'])
assert IE1['He']>IE1['Ar'] and str(IE1['Ar']) in QUIZ_L[8]['s'] and str(IE1['He']) in QUIZ_L[8]['s']
_X,_Y=SUCC['Li'],SUCC['B']
assert '520 · 7298 · 11815' in QUIZ_L[9]['s'] and '801 · 2427 · 3660 · 25026' in QUIZ_L[9]['s']
assert jump(_X)==1 and jump(_Y)==3 and pos(3)[0]==pos(5)[0] and R['Li']>R['B'] and QUIZ_L[9]['o'][0].startswith('X 1A, Y 3A') and "X'in atom yarıçapı" in QUIZ_L[9]['o'][0]
assert round(_X[1]/_X[0])==14 and round(_Y[3]/_Y[2],1)==6.8
assert SUCC['Na'][1]==4562 and SUCC['Mg'][1]==1451 and jump(SUCC['Na'])==1
assert QUIZ_L[11]['o'][0]==str(round(LAM)) and QUIZ_L[11]['o'][2]==fmt2(HC/(IE1['Na']/NA)*1e9/1e5)+'×10⁵' and QUIZ_L[11]['o'][3]=='4,0×10⁻²²'
_oe=[590,1145,4912,6491];assert _oe==SUCC['Ca'] and jump(_oe)==2 and _oe[0]<IE1['Mg'] and R['Ca']>R['Mg'] and IR['Ca²⁺']<R['Ca']
assert [round(b/a,2) for a,b in zip(_oe,_oe[1:])]==[1.94,4.29,1.32] and [b-a for a,b in zip(_oe,_oe[1:])]==[555,3767,1579]
assert [round(b/a,1) for a,b in zip(_q6,_q6[1:])]==[2.0,5.3,1.4]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# =====================================================================
# 4) Simülasyon verileri
# =====================================================================
IONS=[['Li','Li⁺',1],['Na','Na⁺',1],['K','K⁺',1],['Mg','Mg²⁺',2],['Ca','Ca²⁺',2],['Al','Al³⁺',3],['O','O²⁻',-2],['S','S²⁻',-2],['F','F⁻',-1],['Cl','Cl⁻',-1],['Br','Br⁻',-1]]
IONS=[{'s':s,'ion':i,'q':q,'r':R[s],'ir':IR[i],'z':Z(s)} for s,i,q in IONS]
assert {d['ion'] for d in IONS}==set(IR) and all(ATOM_OF[d['ion']]==d['s'] for d in IONS)
ISOD=[{'ion':i,'p':p,'ir':IR[i]} for i,p in zip(ISO,ISOP)]
assert all(p-10==int({'O²⁻':-2,'F⁻':-1,'Na⁺':1,'Mg²⁺':2,'Al³⁺':3}[i]) for i,p in zip(ISO,ISOP))
MAPS=['H','He','Li','Be','B','C','N','O','F','Ne','Na','Mg','Al','Si','P','S','Cl','Ar','K','Ca','Ga','Ge','As','Se','Br','Kr','Rb','Sr','I','Xe','Cs','Ba']
assert set(MAPS)==set(IE1)
TASKS=[(['Na','Mg','Cl'],'r','max'),(['Li','Na','K'],'ie','max'),(['Be','B','C'],'ie','min'),(['N','O','F'],'ie','min'),
       (['F','Cl','Br'],'r','min'),(['Mg','Al','Si'],'ie','min'),(['K','Ca','Br'],'r','max'),(['Ne','Ar','Na'],'ie','min')]
TASK_WHY={'Na':'Aynı periyotta (3.) en solda: Z<sub>etkin</sub> en küçük, yarıçap en büyük.',
 'Li':'Aynı grupta (1A) en üstte: değerlik elektronu çekirdeğe en yakın, İE₁ en büyük.',
 'B':'2A-3A istisnası: B\'nin 2p¹ elektronu Be\'nin 2s elektronundan kolay kopar; C ise B\'den büyük.',
 'O':'5A-6A istisnası: O\'nun 2p⁴\'teki eşleşmiş elektronu itme yüzünden kolay kopar.',
 'F':'Aynı grupta (7A) en üstte: en az katman, en küçük yarıçap.',
 'Al':'2A-3A istisnası: Al\'nin 3p¹ elektronu kolay kopar; Si ise Mg\'den büyük.',
 'K':'4. periyodun en solunda: Z<sub>etkin</sub> en küçük, yarıçap en büyük.',
 'Na2':'Soy gazlar (Ne, Ar) elektronlarını çok sıkı tutar; 1A metali Na\'nın İE₁\'i en küçüktür.'}
TASKD=[]
for st,k,w in TASKS:
    vals={s:(R[s] if k=='r' else IE1[s]) for s in st}
    a=(max if w=='max' else min)(st,key=lambda s:vals[s])
    assert list(vals.values()).count(vals[a])==1
    TASKD.append({'set':st,'k':k,'w':w,'a':a,'why':TASK_WHY['Na2' if (a=='Na' and k=='ie') else a]})
assert [t['a'] for t in TASKD]==['Na','Li','B','O','F','Al','K','Na']
LADDER=['Mg','Li','Al','Si','Be','K','B','Ca','Na','C']
LADD=[{'s':s,'z':Z(s),'ie':SUCC[s],'g':VAL(pos(Z(s))[1]),'p':pos(Z(s))[0],'k':jump(SUCC[s])} for s in LADDER]
assert all(d['k']==d['g'] for d in LADD) and all(d['z']<=20 for d in LADD)
assert max(max(d['ie']) for d in LADD)<1e5 and min(min(d['ie']) for d in LADD)>100

# =====================================================================
# 5) Simülasyon kodu
# =====================================================================
SIM=r"""
/* --- yardımcılar --- */
let TIMERS=[];function later(fn,ms){const t=setTimeout(fn,ms);TIMERS.push(t);return t;}
function stopAll(){TIMERS.forEach(clearTimeout);TIMERS=[];if(typeof PD!=='undefined'&&PD.play){PD.play=false;const b=document.getElementById('pdPlay');if(b)b.textContent='Oynat (Li → Ca)';}}
const SUB={'0':'₀','1':'₁','2':'₂','3':'₃','4':'₄','5':'₅','6':'₆','7':'₇','8':'₈','9':'₉'};
const sub=s=>String(s).split('').map(c=>SUB[c]||c).join('');
const tr=(v,d)=>v.toFixed(d).replace('.',',');
const thou=v=>{const s=String(Math.round(v));return s.length>4?s.replace(/\B(?=(\d{3})+(?!\d))/g,' '):s;};
const ELS=__ELS__;
const GA=g=>g<=2?g+'A':(g-10)+'A';
/* --- Perdeleme etkisi --- */
const PERD=__PERD__;
var PD={i:8,shield:true,play:false};
function drawPD(){const s=PERD[PD.i-1],e=ELS[s];const svg=$('#pdSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),ok=css('--ok');
  $('#pdI').value=PD.i;$('#pdIo').value=s;$('#pdSh').textContent=PD.shield?'Perdelemeyi gizle':'Perdelemeyi göster';
  $('#pdPlay').textContent=PD.play?'Durdur':'Oynat (Li → Ca)';
  const cx=130,cy=150,sc=0.55,R=e.r*sc,n=e.sh.length,inner=e.z-e.v;
  const shR=k=>k===n-1?R:R*(k+1)/n*0.92;
  if(PD.shield&&n>1){svg.appendChild(el('circle',{cx,cy,r:shR(n-2)+7,fill:gd,'fill-opacity':.16,stroke:gd,'stroke-opacity':.5,'stroke-dasharray':'4 3'}));
    svg.appendChild(el('text',{x:cx,y:cy+shR(n-2)+20,'text-anchor':'middle','font-size':'10',fill:gd},'perde: '+inner+' iç e⁻'));}
  for(let k=0;k<n;k++){const rr=shR(k);svg.appendChild(el('circle',{cx,cy,r:rr,fill:'none',stroke:k===n-1?gd:ln,'stroke-width':k===n-1?2:1}));
    const cnt=e.sh[k];for(let j=0;j<cnt;j++){const a=-Math.PI/2+2*Math.PI*j/cnt+(k*0.35);
      svg.appendChild(el('circle',{cx:cx+rr*Math.cos(a),cy:cy+rr*Math.sin(a),r:k===n-1?5:3,fill:k===n-1?'#ea580c':'#94a3b8',stroke:k===n-1?'#fff':'none','stroke-width':1}));}}
  svg.appendChild(el('circle',{cx,cy,r:13,fill:nv}));
  svg.appendChild(el('text',{x:cx,y:cy+4,'text-anchor':'middle','font-size':'11','font-weight':'700',fill:'#fff'},'+'+e.z));
  /* çekim oku: bir değerlik elektronundan çekirdeğe */
  const a0=-Math.PI/2+(n-1)*0.35,ax=cx+(R-7)*Math.cos(a0),ay=cy+(R-7)*Math.sin(a0);
  svg.appendChild(el('line',{x1:ax,y1:ay,x2:cx+16*Math.cos(a0),y2:cy+16*Math.sin(a0),stroke:ok,'stroke-width':1+e.v*0.9,'stroke-opacity':.75}));
  svg.appendChild(el('line',{x1:cx-R,y1:cy+R+12,x2:cx+R,y2:cy+R+12,stroke:ink2}));
  svg.appendChild(el('text',{x:cx,y:Math.min(cy+R+24,297),'text-anchor':'middle','font-size':'11',fill:ink2},'çap ≈ '+(2*e.r)+' pm (yarıçap '+e.r+')'));
  svg.appendChild(el('text',{x:8,y:16,'font-size':'15','font-weight':'700',fill:ink},sub(e.z)+s+' '+e.ad));
  /* çubuklar */
  const bx=300,bw=9;const bars=[['Çekirdek yükü (+Z)',e.z,nv],['Perdeleyen iç e⁻',inner,'#94a3b8'],['Z etkin ≈ Z − iç e⁻',e.v,ok]];
  bars.forEach(([t,v,c],k)=>{const y=22+k*34;svg.appendChild(el('text',{x:bx,y:y,'font-size':'11',fill:ink2},t+': '+v));
    svg.appendChild(el('rect',{x:bx,y:y+4,width:Math.max(2,v*bw),height:14,rx:3,fill:c,'fill-opacity':.8}));});
  /* yarıçap grafiği */
  const gx=300,gy=290,gh=150,gw=330/PERD.length;
  svg.appendChild(el('text',{x:gx,y:gy-gh-8,'font-size':'11',fill:ink2},'Atom yarıçapı (pm) · Li → Ca'));
  svg.appendChild(el('line',{x1:gx,y1:gy,x2:gx+330,y2:gy,stroke:ink2}));
  PERD.forEach((t,k)=>{const h=ELS[t].r/240*gh,x=gx+k*gw;const sel=k===PD.i-1;
    svg.appendChild(el('rect',{x:x+2,y:gy-h,width:gw-4,height:h,rx:2,fill:sel?gd:nv,'fill-opacity':sel?.95:.45}));
    svg.appendChild(el('text',{x:x+gw/2,y:gy-h-3,'text-anchor':'middle','font-size':'8.5',fill:sel?gd:ink2},t));});
  [['2. periyot',0,7],['3. periyot',7,14],['4.',14,16]].forEach(([t,a,b])=>{svg.appendChild(el('text',{x:gx+(a+b)/2*gw,y:gy+12,'text-anchor':'middle','font-size':'9',fill:ink2},t));
    if(a)svg.appendChild(el('line',{x1:gx+a*gw,y1:gy,x2:gx+a*gw,y2:gy-gh,stroke:ln,'stroke-dasharray':'2 3'}));});
  let m='<b>'+sub(e.z)+s+'</b> · katmanlar '+e.sh.join('-')+' · Z = '+e.z+' · iç elektron '+inner+' · Z<sub>etkin</sub> ≈ '+e.z+' − '+inner+' = <b>'+e.v+'</b> · değerlik katmanı n = '+e.p+' · yarıçap ≈ <b>'+e.r+' pm</b> · İE₁ ≈ '+e.ie+' kJ/mol';
  if(PD.i>1){const q=ELS[PERD[PD.i-2]],qs=PERD[PD.i-2];
    if(q.p===e.p)m+='<br>'+qs+' → '+s+': aynı katman, perde aynı ('+inner+'), proton +1 → Z<sub>etkin</sub> '+q.v+' → '+e.v+': yarıçap <b>küçüldü</b> ('+q.r+' → '+e.r+' pm), İE₁ '+(e.ie>q.ie?'arttı':'azaldı (istisna)')+' ('+q.ie+' → '+e.ie+').';
    else m+='<br>'+qs+' → '+s+': <b>yeni katman</b> (n = '+e.p+') açıldı; '+qs+' atomunun bütün elektronları artık iç elektron. Z<sub>etkin</sub> '+q.v+' → '+e.v+' düştü, yarıçap <b>büyüdü</b> ('+q.r+' → '+e.r+' pm).';}
  if(!PD.shield)m+='<br><i>Perde gizlendi: perde olmasaydı dış elektron +'+e.z+' yükün tamamını hissederdi; gerçekte yalnız yaklaşık +'+e.v+' hisseder.</i>';
  m+='<span id="pdRes" data-s="'+s+'" data-zeff="'+e.v+'"></span>';
  $('#pdOut').innerHTML=m;}
function pdStep(){if(!PD.play)return;if(!motionOn()){PD.play=false;drawPD();return;}PD.i=PD.i%PERD.length+1;drawPD();later(pdStep,1100);}
$('#pdI').addEventListener('input',e=>{PD.i=+e.target.value;drawPD();});
$('#pdPlay').onclick=()=>{if(PD.play){PD.play=false;stopAll();}else if(motionOn()){PD.play=true;later(pdStep,500);}else{PD.i=PD.i%PERD.length+1;}drawPD();};
$('#pdSh').onclick=()=>{PD.shield=!PD.shield;drawPD();};
/* --- Atom mu, iyon mu? --- */
const IONS=__IONS__,ISOD=__ISOD__;
let IO={i:1,iso:false};
function drawIonBtns(){const box=$('#ionBtns');box.innerHTML='';IONS.forEach((d,j)=>{const b=document.createElement('button');b.className=(!IO.iso&&j===IO.i)?'':'alt';b.textContent=d.s+' → '+d.ion;b.dataset.ion=j;b.onclick=()=>{IO.i=j;IO.iso=false;drawIonBtns();drawIon();};box.appendChild(b);});
  $('#ionIso').className=IO.iso?'':'alt';}
function drawIon(){const svg=$('#ionSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),ok=css('--ok'),bad=css('--bad');
  const sc=0.45;let m='';
  if(IO.iso){let x=40;ISOD.forEach((d,k)=>{const r=d.ir*sc;x+=r;const cy=110;
      svg.appendChild(el('circle',{cx:x,cy,r,fill:d.p<10?bad:nv,'fill-opacity':.25+k*0.1,stroke:d.p<10?bad:nv,'stroke-width':2}));
      svg.appendChild(el('text',{x,y:cy+5,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:ink},d.ion));
      svg.appendChild(el('text',{x,y:200,'text-anchor':'middle','font-size':'12',fill:ink2},d.p+' p · 10 e⁻'));
      svg.appendChild(el('text',{x,y:218,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:gd},'≈ '+d.ir+' pm'));
      svg.appendChild(el('text',{x,y:236,'text-anchor':'middle','font-size':'11',fill:ink2},'p/e = '+tr(d.p/10,1)));x+=r+22;});
    svg.appendChild(el('text',{x:20,y:20,'font-size':'12',fill:ink2},'Hepsi [Ne] dizilimli (2-8): aynı 10 elektron, artan proton sayısı →'));
    m='<b>İzoelektronik dizi</b> (10 e⁻): '+ISOD.map(d=>d.ion+' '+d.ir).join(' &gt; ')+' pm. Proton sayısı 8 → 13 arttıkça aynı 10 elektron daha güçlü çekilir ve iyon küçülür. Yük işaretine dikkat: anyonlar (kırmızı) en büyük, yükü en büyük katyon (Al³⁺) en küçük.';
    m+='<span id="ionRes" data-mode="iso"></span>';$('#ionOut').innerHTML=m;return;}
  const d=IONS[IO.i],e=ELS[d.s];const ra=d.r*sc,ri=d.ir*sc,cy=115;const x1=170,x2=470;
  const ne=e.z-d.q;
  svg.appendChild(el('circle',{cx:x1,cy,r:ra,fill:nv,'fill-opacity':.25,stroke:nv,'stroke-width':2}));
  svg.appendChild(el('circle',{cx:x2,cy,r:ra,fill:'none',stroke:ink2,'stroke-dasharray':'5 4'}));
  svg.appendChild(el('circle',{cx:x2,cy,r:ri,fill:d.q>0?gd:bad,'fill-opacity':.3,stroke:d.q>0?gd:bad,'stroke-width':2}));
  svg.appendChild(el('text',{x:x1,y:cy+6,'text-anchor':'middle','font-size':'18','font-weight':'700',fill:ink},d.s));
  svg.appendChild(el('text',{x:x2,y:cy+6,'text-anchor':'middle','font-size':'18','font-weight':'700',fill:ink},d.ion));
  svg.appendChild(el('text',{x:320,y:cy+6,'text-anchor':'middle','font-size':'22',fill:ink2},d.q>0?'− '+d.q+' e⁻ →':'+ '+(-d.q)+' e⁻ →'));
  const lab=(x,t1,t2,t3)=>{svg.appendChild(el('text',{x,y:222,'text-anchor':'middle','font-size':'12',fill:ink2},t1));svg.appendChild(el('text',{x,y:238,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink},t2+' · '+t3));};
  const shA=e.p,shI=d.q>0?e.p-1:e.p;
  lab(x1,e.z+' p · '+e.z+' e⁻ · '+shA+' katman','atom','≈ '+d.r+' pm');
  lab(x2,e.z+' p · '+ne+' e⁻ · '+shI+' katman','iyon','≈ '+d.ir+' pm');
  const ch=(d.ir-d.r)/d.r*100;
  m='<b>'+sub(e.z)+d.s+' → '+d.ion+'</b>: '+d.r+' pm → '+d.ir+' pm ('+(ch<0?'%'+tr(-ch,0)+' küçüldü':'%'+tr(ch,0)+' büyüdü')+').';
  if(d.q>0)m+='<br>Katyon: '+d.q+' değerlik elektronu verildi, '+e.p+'. katman tamamen boşaldı ('+shA+' → '+shI+' katman). '+e.z+' proton artık '+ne+' elektronu çekiyor.';
  else m+='<br>Anyon: '+(-d.q)+' elektron aynı ('+e.p+'.) katmana eklendi. Proton sayısı ('+e.z+') değişmedi, elektronlar arası itme arttı; bulut genişledi.';
  m+='<span id="ionRes" data-mode="'+d.ion+'" data-ch="'+Math.round(ch)+'"></span>';
  $('#ionOut').innerHTML=m;}
$('#ionIso').onclick=()=>{IO.iso=!IO.iso;drawIonBtns();drawIon();};
/* --- Isı haritası --- */
const MAPS=__MAPS__,TASKD=__TASKD__;
const HCOL={1:0,2:1,13:2,14:3,15:4,16:5,17:6,18:7};
let HM={mode:'r',sel:[],arr:false,task:-1,ans:''};
const hx=s=>56+HCOL[ELS[s].g]*72,hy=s=>34+(ELS[s].p-1)*46;
const hval=s=>HM.mode==='r'?ELS[s].r:ELS[s].ie;
function hmRange(){const v=MAPS.map(hval).filter(x=>x!=null);return [Math.min(...v),Math.max(...v)];}
function drawHM(){const svg=$('#hmSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),pp=css('--paper'),bad=css('--bad');
  $('#hmR').className=HM.mode==='r'?'':'alt';$('#hmE').className=HM.mode==='ie'?'':'alt';$('#hmArr').className=HM.arr?'':'alt';
  $('#hmTask').textContent=HM.task<0?'Görev başlat':'Sonraki görev ('+(HM.task+1)+'/'+TASKD.length+')';
  const base=HM.mode==='r'?gd:nv;const [lo,hi]=hmRange();
  ['1A','2A','3A','4A','5A','6A','7A','8A'].forEach((t,k)=>svg.appendChild(el('text',{x:56+k*72+34,y:24,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink2},t)));
  for(let p=1;p<=6;p++)svg.appendChild(el('text',{x:30,y:34+(p-1)*46+28,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink2},String(p)));
  svg.appendChild(el('line',{x1:56+2*72-4,y1:30,x2:56+2*72-4,y2:310,stroke:ln,'stroke-dasharray':'3 3'}));
  const tk=HM.task>=0?TASKD[HM.task]:null;
  MAPS.forEach(s=>{const v=hval(s),x=hx(s),y=hy(s);const t=v==null?0:(v-lo)/(hi-lo);const sel=HM.sel.includes(s);const inT=tk&&tk.set.includes(s);
    const r=el('rect',{x:x+1,y:y+1,width:68,height:42,rx:5,fill:v==null?ln:base,'fill-opacity':v==null?.35:(.12+.8*t),stroke:sel?ink:(inT?bad:ln),'stroke-width':sel?3:(inT?3:1),style:'cursor:pointer'});
    r.addEventListener('click',()=>hmClick(s));svg.appendChild(r);
    const dark=v!=null&&t>.55;
    svg.appendChild(el('text',{x:x+35,y:y+19,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:dark?'#fff':ink,'pointer-events':'none'},s));
    svg.appendChild(el('text',{x:x+35,y:y+35,'text-anchor':'middle','font-size':'11',fill:dark?'#fff':ink2,'pointer-events':'none'},v==null?'—':String(v)));});
  svg.appendChild(el('text',{x:56+2*72,y:330,'font-size':'10.5',fill:ink2},(HM.mode==='r'?'Atom yarıçapı, pm (soy gazlar ve H bu ölçekte yok)':'1. iyonlaşma enerjisi, kJ/mol')+' · koyu = büyük · değerler yaklaşık'));
  svg.appendChild(el('text',{x:56+2*72-8,y:316,'text-anchor':'end','font-size':'10',fill:ink2},'↔ d bloğu'));
  if(HM.arr){const mk=(x1,y1,x2,y2,t,tx,ty)=>{svg.appendChild(el('line',{x1,y1,x2,y2,stroke:bad,'stroke-width':4,'stroke-opacity':.8}));
      const a=Math.atan2(y2-y1,x2-x1),c=Math.cos(a),sn=Math.sin(a);svg.appendChild(el('polygon',{points:[x2+','+y2,(x2-14*c+7*sn)+','+(y2-14*sn-7*c),(x2-14*c-7*sn)+','+(y2-14*sn+7*c)].join(' '),fill:bad}));
      svg.appendChild(el('text',{x:tx,y:ty,'font-size':'12','font-weight':'700',fill:bad},t));};
    if(HM.mode==='r'){mk(465,298,215,298,'← periyotta sola: yarıçap büyür',220,288);mk(478,228,478,306,'grupta aşağı: büyür ↓',230,250);}
    else{mk(215,298,465,298,'periyotta sağa: İE büyür →',220,288);mk(478,306,478,228,'grupta yukarı: büyür ↑',230,250);}}
  hmText();}
function relWhy(a,b){const A=ELS[a],B=ELS[b];const k=HM.mode;const va=k==='r'?A.r:A.ie,vb=k==='r'?B.r:B.ie;const nm=k==='r'?'yarıçap':'İE₁';const un=k==='r'?' pm':' kJ/mol';
  if(va==null||vb==null)return 'Soy gazların (ve H\'nin) yarıçapı bu ölçekte karşılaştırılmaz; İE moduna geç.';
  const big=va>vb?a:b,small=va>vb?b:a;let m=nm+': '+a+' '+va+un+' · '+b+' '+vb+un+' → <b>'+big+'</b> daha büyük. ';
  const U=ELS[big],L=ELS[small];
  if(A.g===B.g){const up=A.p<B.p?a:b,dn=A.p<B.p?b:a;
    if(k==='r')m+=(big===dn?'Aynı grup: '+dn+' daha aşağıda, katman sayısı fazla → yarıçap büyük.':'Aynı grupta beklenenin tersi: araya giren 3d¹⁰ elektronları çekirdek yükünü iyi perdelemediği için Ga beklenenden küçüktür (bu ölçekte Al\'den bile biraz küçük).');
    else m+=(big===up?'Aynı grup: '+up+' daha yukarıda, değerlik elektronu çekirdeğe daha yakın → İE büyük.':'Aynı grupta beklenenin tersi (fark yalnız 1 kJ/mol): Ga atomundaki 3d¹⁰ elektronları perdelemeyi zayıf yapar.');}
  else if(A.p===B.p){const lf=A.g<B.g?a:b,rt=A.g<B.g?b:a;
    if(k==='r')m+='Aynı periyot: '+rt+' daha sağda, Z<sub>etkin</sub> büyük → yarıçap küçük.';
    else if(big===rt)m+='Aynı periyot: '+rt+' daha sağda, Z<sub>etkin</sub> büyük, yarıçap küçük → İE büyük.';
    else{const gl=ELS[lf].g,gr=ELS[rt].g;
      if(gl===2&&gr===13)m+='<span style="color:var(--bad)">İstisna (2A-3A):</span> '+rt+' atomundan koparılan elektron tek np¹ elektronudur; '+lf+' atomunda ise dolu ns² orbitalinden koparılır. np¹ elektronu daha kolay kopar.';
      else if(gl===15&&gr===16)m+='<span style="color:var(--bad)">İstisna (5A-6A):</span> '+rt+' atomunun np⁴ dizilimindeki eşleşmiş elektron itme yüzünden kolay kopar; '+lf+' atomunun np³ dizilimi yarı doludur.';
      else m+='Aradaki istisna basamakları genel eğilimi tersine çevirmedi; değerleri kontrol et.';}}
  else m+='Ne aynı grup ne aynı periyot: genel eğilime ('+(k==='r'?'sol alta doğru büyür':'sağ üste doğru büyür')+') bak, kesin karşılaştırma için değerleri kullan.';
  return m;}
function hmText(){let m='';const tk=HM.task>=0?TASKD[HM.task]:null;
  if(tk){m='<b>Görev '+(HM.task+1)+':</b> '+tk.set.join(', ')+' arasından '+(tk.k==='r'?'atom yarıçapı':'1. iyonlaşma enerjisi')+' en '+(tk.w==='max'?'büyük':'küçük')+' olanı haritada seç (kırmızı çerçeveli).';
    if(HM.ans){m+='<br>'+(HM.ans===tk.a?'✔ <b>Doğru: '+tk.a+'.</b> ':'✘ Seçtiğin '+HM.ans+'; doğrusu <b>'+tk.a+'</b>. ')+tk.why;}
    if(tk.k!==HM.mode)m+='<br><i>İpucu: haritayı '+(tk.k==='r'?'atom yarıçapı':'iyonlaşma enerjisi')+' moduna alabilirsin.</i>';}
  else if(HM.sel.length===1){const e=ELS[HM.sel[0]],s=HM.sel[0];m='<b>'+sub(e.z)+s+' '+e.ad+'</b> · '+e.p+'. periyot, '+GA(e.g)+' · değerlik katmanı n = '+e.p+' · Z<sub>etkin</sub> (basit) ≈ '+e.v+' · yarıçap '+(e.r?'≈ '+e.r+' pm':'— (bu ölçekte yok)')+' · İE₁ ≈ '+e.ie+' kJ/mol<br>Karşılaştırmak için ikinci bir hücreye dokun.';}
  else if(HM.sel.length===2)m=relWhy(HM.sel[0],HM.sel[1]);
  else m='Bir hücreye dokun.';
  m+='<span id="hmRes" data-mode="'+HM.mode+'" data-sel="'+HM.sel.join(',')+'" data-ans="'+HM.ans+'" data-task="'+HM.task+'"></span>';
  $('#hmOut').innerHTML=m;}
function hmClick(s){const tk=HM.task>=0?TASKD[HM.task]:null;
  if(tk&&tk.set.includes(s)){HM.ans=s;drawHM();return;}
  if(tk){HM.task=-1;HM.ans='';}
  if(HM.sel.length>=2)HM.sel=[];HM.sel.push(s);if(HM.sel.length===2&&HM.sel[0]===HM.sel[1])HM.sel.pop();drawHM();}
$('#hmR').onclick=()=>{HM.mode='r';drawHM();};$('#hmE').onclick=()=>{HM.mode='ie';drawHM();};$('#hmArr').onclick=()=>{HM.arr=!HM.arr;drawHM();};
$('#hmTask').onclick=()=>{HM.task=(HM.task+1)%TASKD.length;HM.ans='';HM.sel=[];drawHM();};
$('#hmClr').onclick=()=>{HM.sel=[];HM.task=-1;HM.ans='';drawHM();};
/* --- İyonlaşma enerjisi merdiveni --- */
const LADD=__LADD__;
let LD={k:0,step:0,grp:0};
const ly=v=>240-(Math.log10(v)-2)/3*210;
function drawLD(){const d=LADD[LD.k];const svg=$('#ldSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),ok=css('--ok'),bad=css('--bad');
  [100,1000,10000,100000].forEach(v=>{svg.appendChild(el('line',{x1:60,y1:ly(v),x2:630,y2:ly(v),stroke:ln,'stroke-dasharray':'2 3'}));svg.appendChild(el('text',{x:54,y:ly(v)+4,'text-anchor':'end','font-size':'10',fill:ink2},thou(v)));});
  svg.appendChild(el('text',{x:4,y:14,'font-size':'11',fill:ink2},'kJ/mol (log)'));
  const n=d.ie.length,bw=Math.min(90,520/n),x0=80;const found=LD.step===d.k;
  d.ie.forEach((v,j)=>{const x=x0+j*(bw+18),y=ly(v);const val=j<d.k;
    svg.appendChild(el('rect',{x,y,width:bw,height:240-y,rx:4,fill:found?(val?gd:nv):nv,'fill-opacity':found?.75:.5}));
    svg.appendChild(el('text',{x:x+bw/2,y:y-5,'text-anchor':'middle','font-size':'11','font-weight':'700',fill:ink},thou(v)));
    svg.appendChild(el('text',{x:x+bw/2,y:256,'text-anchor':'middle','font-size':'12',fill:ink2},'İE'+sub(j+1)));
    if(j<n-1&&(LD.step||LD.grp)){const r=d.ie[j+1]/v;svg.appendChild(el('text',{x:x+bw+9,y:280,'text-anchor':'middle','font-size':'11','font-weight':'700',fill:j+1===d.k?bad:ink2},'×'+tr(r,1)));}});
  if(found){const x=x0+d.k*(bw+18)-9;svg.appendChild(el('line',{x1:x,y1:20,x2:x,y2:240,stroke:bad,'stroke-width':3}));svg.appendChild(el('text',{x:x+4,y:30,'font-size':'11','font-weight':'700',fill:bad},'büyük sıçrama'));}
  /* basamak düğmeleri */
  const sb=$('#ldSteps');sb.innerHTML='<span style="font-size:14px">Sıçrama nerede?</span>';for(let j=1;j<n;j++){const b=document.createElement('button');b.className=LD.step===j?'':'alt';b.textContent='İE'+sub(j)+' → İE'+sub(j+1);b.dataset.step=j;b.onclick=()=>{LD.step=j;drawLD();};sb.appendChild(b);}
  const gb=$('#ldGrp');gb.innerHTML='<span style="font-size:14px">Grup:</span>';for(let g=1;g<=4;g++){const b=document.createElement('button');b.className=LD.grp===g?'':'alt';b.textContent=g+'A';b.dataset.g=g;b.onclick=()=>{LD.grp=g;drawLD();};gb.appendChild(b);}
  let m='<b>Gizemli element '+(LD.k+1)+'/'+LADD.length+'</b> (Z ≤ 20) · '+n+' ardışık iyonlaşma enerjisi verildi.';
  if(LD.step){const r=d.ie[LD.step]/d.ie[LD.step-1];
    if(LD.step===d.k)m+='<br>✔ Büyük sıçrama İE'+sub(d.k)+' → İE'+sub(d.k+1)+' arasında: ×'+tr(r,1)+' (fark +'+thou(d.ie[d.k]-d.ie[d.k-1])+'). İlk '+d.k+' elektron değerlik katmanından, '+(d.k+1)+'. elektron soy gaz dizilimli iç katmandan koparılıyor.';
    else m+='<br>✘ Bu basamakta artış yalnız ×'+tr(r,1)+'. Hâlâ değerlik katmanındasın ya da iç katmana çoktan geçtin; daha büyük bir artış ara.';}
  if(LD.grp){if(LD.grp===d.k&&LD.step===d.k)m+='<br>✔ <b>'+d.g+'A</b>: sıçramadan önce '+d.k+' değer var. Bu element <b>'+sub(d.z)+d.s+' '+ELS[d.s].ad+'</b> ('+d.p+'. periyot, İE₁ ≈ '+d.ie[0]+' kJ/mol).';
    else if(LD.grp===d.k)m+='<br>Grup doğru ('+d.g+'A), ama önce sıçramanın yerini doğru seç: grup sayısı sıçramadan önceki değer sayısıdır.';
    else if(LD.grp===n)m+='<br>✘ '+LD.grp+'A, verilen değer sayısını grup saymaktır. Sıçramadan <b>önceki</b> değerleri say.';
    else if(LD.step&&LD.grp===LD.step+1)m+='<br>✘ '+LD.grp+'A, sıçramanın geldiği İE numarasıdır. Sıçramadan <b>önceki</b> değerleri say.';
    else m+='<br>✘ '+LD.grp+'A değil. Sıçramadan önceki değerleri say.';}
  m+='<span id="ldRes" data-k="'+LD.k+'" data-ok="'+(LD.step===d.k&&LD.grp===d.k?1:0)+'"></span>';
  $('#ldOut').innerHTML=m;}
$('#ldNext').onclick=()=>{LD.k=(LD.k+1)%LADD.length;LD.step=0;LD.grp=0;drawLD();};
"""
SIM=SIM.replace('__ELS__',J(ELS)).replace('__PERD__',J(PERD)).replace('__IONS__',J(IONS)).replace('__ISOD__',J(ISOD)).replace('__MAPS__',J(MAPS)).replace('__TASKD__',J(TASKD)).replace('__LADD__',J(LADD))
assert '__' not in SIM.replace('__proto__','')

build({'TITLE':'Kimya 9 · Hafta 7 · Periyodik Özellikler I: Atom Yarıçapı ve İyonlaşma Enerjisi','CRUMB':'Kimya · Ünite 1 Etkileşim · Atomdan Periyodik Tabloya · Hafta 7','SUBTITLE':'Atom ve iyon yarıçapı, çekirdek yükü ve perdeleme; iyonlaşma enerjisi, istisnaları ve büyük sıçramayla grup bulma','PALETTE':PALETTES['kim'],'FOOT':'Fen Lisesi 9 · Kimya · Ünite 1 · Hafta 7','KEY':'ah9-kim-h07','PACKAGE':'Kimya 9 · Ünite 1 · Hafta 7 · Periyodik özellikler I: atom yarıçapı ve iyonlaşma enerjisi','PAKET':'kim-h07','HAFTA':'7','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawPD();drawIonBtns();drawIon();drawHM();drawLD();'},'kim-h07.html')
import sys
if len(sys.argv)>1:open(sys.argv[1],'w').write(J({'tasks':TASKD,'ladd':LADD,'perd':PERD}))   # isteğe bağlı: QA için veri dışa aktar
print('doğru seçenek en uzun:',_longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'),'· İE istisnaları:',IE_EXC_P,'· yarıçap istisnası:',R_EXC)
