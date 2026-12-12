import json
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
fmt1=lambda v:f'{v:.1f}'.replace('.',',')
fmt2=lambda v:f'{v:.2f}'.replace('.',',')

# =====================================================================
# 1) Veri ve programatik doğrulama
#    Elektronegatiflik: Pauling ölçeği, ders kitaplarında yaygın tek ondalıklı değerler
#    (F 4,0 · O 3,5 · N 3,0 · Cl 3,0 · C 2,5 · H 2,1 · Na 0,9 · K 0,8 ...). Soy gazlara değer verilmez.
#    Elektron ilgisi (kJ/mol): yalnız iyi bilinen değerler, tam sayıya yuvarlatılmış.
#    İŞARET KURALI (paket boyunca tek kural): elektron ilgisi = gaz hâlindeki nötr atom bir elektron
#    alırken AÇIĞA ÇIKAN enerjinin büyüklüğü, POZİTİF sayı. Enerji açığa çıkmıyorsa "yok".
#    Atom yarıçapı ve İE₁: Hafta 7 paketindeki değerlerle aynı. Bütün değerler sayfada "yaklaşık".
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
VAL=lambda g:2 if g==18 else (g if g<=2 else g-10)
ADI={'H':'Hidrojen','He':'Helyum','Li':'Lityum','Be':'Berilyum','B':'Bor','C':'Karbon','N':'Azot','O':'Oksijen','F':'Flor','Ne':'Neon',
     'Na':'Sodyum','Mg':'Magnezyum','Al':'Alüminyum','Si':'Silisyum','P':'Fosfor','S':'Kükürt','Cl':'Klor','Ar':'Argon','K':'Potasyum','Ca':'Kalsiyum',
     'Ga':'Galyum','Ge':'Germanyum','As':'Arsenik','Se':'Selenyum','Br':'Brom','Kr':'Kripton','Rb':'Rubidyum','Sr':'Stronsiyum','I':'İyot','Xe':'Ksenon','Cs':'Sezyum','Ba':'Baryum'}
MAPS=list(ADI)
R={'Li':152,'Be':112,'B':85,'C':77,'N':75,'O':73,'F':72,'Na':186,'Mg':160,'Al':143,'Si':118,'P':110,'S':103,'Cl':99,
   'K':227,'Ca':197,'Ga':135,'Ge':122,'As':120,'Se':117,'Br':114,'Rb':248,'Sr':215,'I':133,'Cs':265,'Ba':222}
IE1={'H':1312,'He':2372,'Li':520,'Be':899,'B':801,'C':1086,'N':1402,'O':1314,'F':1681,'Ne':2081,
     'Na':496,'Mg':738,'Al':578,'Si':787,'P':1012,'S':1000,'Cl':1251,'Ar':1521,'K':419,'Ca':590,
     'Ga':579,'Ge':762,'As':947,'Se':941,'Br':1140,'Kr':1351,'Rb':403,'Sr':550,'I':1008,'Xe':1170,'Cs':376,'Ba':503}
EN={'H':2.1,'Li':1.0,'Be':1.5,'B':2.0,'C':2.5,'N':3.0,'O':3.5,'F':4.0,'Na':0.9,'Mg':1.2,'Al':1.5,'Si':1.8,'P':2.1,'S':2.5,'Cl':3.0,
    'K':0.8,'Ca':1.0,'Ga':1.6,'Ge':1.8,'As':2.0,'Se':2.4,'Br':2.8,'Rb':0.8,'Sr':1.0,'I':2.5,'Cs':0.7,'Ba':0.9}
EA={'H':73,'Li':60,'B':27,'C':122,'O':141,'F':328,'Na':53,'Al':42,'Si':134,'P':72,'S':200,'Cl':349,'K':48,'Br':325,'I':295}
NOEA={'He','Be','N','Ne','Mg','Ar','Kr','Xe'}          # kararlı X⁻ yok: elektron eklenince enerji açığa çıkmaz
CLS={'H':'ametal','He':'soy','Li':'metal','Be':'metal','B':'yarı','C':'ametal','N':'ametal','O':'ametal','F':'ametal','Ne':'soy',
     'Na':'metal','Mg':'metal','Al':'metal','Si':'yarı','P':'ametal','S':'ametal','Cl':'ametal','Ar':'soy',
     'K':'metal','Ca':'metal','Ga':'metal','Ge':'yarı','As':'yarı','Se':'ametal','Br':'ametal','Kr':'soy',
     'Rb':'metal','Sr':'metal','I':'ametal','Xe':'soy','Cs':'metal','Ba':'metal'}
HR=37   # H kovalent yarıçapı (H₂: 74 pm / 2) — yalnız çizimde
assert set(IE1)==set(MAPS)==set(CLS) and set(R)<=set(MAPS) and set(EN)<=set(MAPS) and set(EA)<=set(MAPS) and not (set(EA)&NOEA)
NOBLES=[s for s in MAPS if pos(Z(s))[1]==18]
assert NOBLES==['He','Ne','Ar','Kr','Xe'] and not set(NOBLES)&set(EN) and set(NOBLES)<=NOEA and all(CLS[s]=='soy' for s in NOBLES)
# --- elektronegatiflik eğilimleri ---
ROWS={2:['Li','Be','B','C','N','O','F'],3:['Na','Mg','Al','Si','P','S','Cl'],4:['K','Ca','Ga','Ge','As','Se','Br']}
for p,row in ROWS.items():
    assert all(pos(Z(s))[0]==p for s in row)
    assert all(EN[a]<EN[b] for a,b in zip(row,row[1:])),('EN periyot',p)            # periyotta sağa artar
COLS={1:['Li','Na','K','Rb','Cs'],2:['Be','Mg','Ca','Sr','Ba'],13:['B','Al','Ga'],14:['C','Si','Ge'],15:['N','P','As'],16:['O','S','Se'],17:['F','Cl','Br','I']}
EN_EXC=[(a,b) for col in COLS.values() for a,b in zip(col,col[1:]) if EN[a]<EN[b]]
assert EN_EXC==[('Al','Ga')],EN_EXC                                                 # grupta aşağı azalır/aynı kalır; tek artış Al→Ga
assert max(EN,key=EN.get)=='F' and min(EN,key=EN.get)=='Cs'
assert [EN[s] for s in COLS[17]]==[4.0,3.0,2.8,2.5] and EN['N']==EN['Cl']==3.0 and EN['C']==EN['S']==EN['I']==2.5
# --- elektron ilgisi eğilimleri ---
P2=['Li','Be','B','C','N','O','F','Ne'];P3=['Na','Mg','Al','Si','P','S','Cl','Ar']
EAV=lambda s:EA.get(s,0)                    # "yok" = açığa çıkan enerji yok → karşılaştırmada 0
for row in (P2,P3):
    assert all(s in EA or s in NOEA for s in row)
    assert max(row,key=EAV)==row[6]                                               # her periyotta en büyük: halojen
    assert [s for s in row if s in NOEA]==[row[1],row[4],row[7]] if row is P2 else [s for s in row if s in NOEA]==[row[1],row[7]]
assert max(EA,key=EA.get)=='Cl' and EA['Cl']>EA['F'] and EA['S']>EA['O']         # 2. periyot istisnaları
assert EA['Li']>EA['Na']>EA['K'] and EA['Cl']>EA['Br']>EA['I']                   # grupta genel azalma
assert EA['Si']>EA['P'] and EA['C']>EAV('N')                                        # 5A düşüşü (yarı dolu np³)
assert EA['F']>EA['O']>EA['C'] and EA['Cl']>EA['S']>EA['Si']
# --- metalik özellik: periyotta sola, grupta aşağı artar (sınıf sırası) ---
CI={'metal':0,'yarı':1,'ametal':2,'soy':3}
for row in (['Li','Be','B','C','N','O','F','Ne'],P3,['K','Ca','Ga','Ge','As','Se','Br','Kr'],['Rb','Sr','I','Xe'],['Cs','Ba']):
    assert all(CI[CLS[a]]<=CI[CLS[b]] for a,b in zip(row,row[1:])),row
for col in COLS.values():
    assert all(CI[CLS[a]]>=CI[CLS[b]] for a,b in zip(col,col[1:])),col
assert [CLS[s] for s in ['C','Si','Ge']]==['ametal','yarı','yarı'] and [CLS[s] for s in P3]==['metal']*3+['yarı']+['ametal']*3+['soy']
# İE₁ ve elektronegatiflik grupta aşağı azalır → metalik özellik artar (1A ve 14. grup)
assert IE1['Li']>IE1['Na']>IE1['K']>IE1['Rb']>IE1['Cs'] and IE1['C']>IE1['Si']>IE1['Ge']
assert IE1['Al']<IE1['Mg'] and CI[CLS['Mg']]==CI[CLS['Al']]==0                  # İE istisnası metalik sırayı değiştirmez (Na > Mg > Al)
def metrank(s):        # aynı periyot ya da aynı grup içinde karşılaştırma için: büyük = daha metalik
    p,g=pos(Z(s));return (p*100-g)
def metmax(st):
    ps={pos(Z(s))[0] for s in st};gs={pos(Z(s))[1] for s in st}
    assert len(ps)==1 or len(gs)==1,st
    return max(st,key=metrank)
assert metmax(['Na','Mg','Al'])=='Na' and metmax(['N','P','As'])=='As' and metmax(['Li','Na','K'])=='K'

# --- sayısal sonuçlar ---
NA=6.022e23
assert round(EA['Cl']*1000/NA*1e19,2)==5.80                     # hatırlatma köprüsü: tek atom için J
assert round(0.2*EA['F'],1)==65.6                                # çözümlü T1
assert IE1['Na']-EA['Cl']==147 and IE1['K']-EA['Cl']==70 and IE1['Cl']-EA['Na']==1198 and round(1198/147,1)==8.1
dEN=lambda a,b:round(abs((EN[a] if a!='H' else 2.1)-(EN[b] if b!='H' else 2.1)),1)
assert [dEN('C','H'),dEN('N','H'),dEN('O','H'),dEN('F','H')]==[0.4,0.9,1.4,1.9]            # çözümlü O2
assert [dEN('H','F'),dEN('H','Cl'),dEN('H','Br'),dEN('H','I')]==[1.9,0.9,0.7,0.4]          # açık uçlu / konu
assert dEN('C','F')==1.5 and dEN('C','Cl')==0.5 and round(1.5/0.4,2)==3.75 and dEN('Al','O')==2.0 and dEN('Na','Cl')==2.1
assert IE1['C']-IE1['Si']==299 and IE1['Si']-IE1['Ge']==25
assert 578+1817+2745==5140

ELS={}
for s in MAPS:
    z=Z(s);p,g=pos(z)
    ELS[s]={'z':z,'p':p,'g':g,'ad':ADI[s],'r':R.get(s),'ie':IE1[s],'en':EN.get(s),'ea':EA.get(s),'noea':s in NOEA,'c':CLS[s]}

# =====================================================================
# 2) Sekmeler
# =====================================================================
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Deniz suyunda neden Na⁺ ve Cl⁻ var da Na⁻ ve Cl⁺ yok?</h1>
  <p class="lead">İzmit Körfezi'nin suyunda, bütün deniz sularında olduğu gibi, sodyum ve klor bol miktarda bulunur. Ama hiçbir zaman parlak sodyum metali ya da sarımsı yeşil klor gazı olarak değil, her zaman <b>Na⁺</b> ve <b>Cl⁻</b> iyonları olarak. Geçen hafta sodyumun elektronunu görece kolay verdiğini (İE₁ ≈ 496 kJ/mol) gördük. Klorun elektron koparmaya direnci ise çok daha büyük: İE₁ ≈ 1251 kJ/mol. Peki klor bir elektronu <b>alırken</b> ne olur? Elektron alırken enerji mi harcanır, enerji mi açığa çıkar? Ve neden elektron hep sodyumdan klora geçer, tersi olmaz?</p>
  <div class="card">
    <p><b>Bu haftanın yolculuğu:</b> Geçen hafta atomların elektron <b>vermesini</b> inceledik. Bu hafta madalyonun öbür yüzüne bakacağız. Önce gaz hâlindeki bir atomun elektron alırken açığa çıkardığı enerjiyi, yani <b>elektron ilgisini</b> ve onun ilginç istisnalarını öğreneceğiz. Sonra bir bağdaki ortak elektronları hangi atomun kendine daha çok çektiğini gösteren <b>elektronegatifliği</b> tanıyacağız ve bunun bağları nasıl etkilediğine kısa bir ön bakış yapacağız. Ardından elementlerin elektron verme eğilimini, yani <b>metalik özelliği</b> inceleyeceğiz. Son olarak dört haftadır öğrendiğimiz bütün periyodik eğilimleri tek bir haritada toplayacağız.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Yapışmaz tavalarda yumurta neden tavaya yapışmaz? Bu tavaların kaplaması karbon ve flor atomlarından oluşur; flor, periyodik tablonun "en açgözlü" elementidir. Bir elementin elektronlara bu kadar sıkı sahip çıkması yemeğin tavaya yapışmasını nasıl engelliyor olabilir? Cevap 4. sekmede.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 1 · Etkileşim → Atomdan Periyodik Tabloya)</div>Elektron ilgisini tanımlamak ve bu pakette kullanılan işaret kuralına göre doğru yorumlamak · elektron ilgisinin periyodik tablodaki genel değişimini ve 2A, 5A, 8A grupları ile F-Cl, O-S çiftlerindeki sapmaları açıklamak · elektronegatifliği tanımlamak, elektron ilgisinden farkını açıklamak · elektronegatifliğin periyot ve grupta değişimini çekirdek yükü ve atom yarıçapıyla açıklamak · soy gazlara neden elektronegatiflik değeri verilmediğini açıklamak · elektronegatiflik farkının bir bağdaki ortak elektronların konumunu nasıl etkilediğini nitel olarak yorumlamak (Ünite 2'ye ön bakış) · metalik ve ametalik özelliğin periyodik değişimini açıklamak · atom yarıçapı, iyonlaşma enerjisi, elektron ilgisi, elektronegatiflik ve metalik özellik eğilimlerini bir arada yorumlamak · fen lisesi derinliği: iyonlaşma enerjisi ile elektron ilgisini birlikte kullanarak elektron aktarımının yönünü açıklamak, ikinci elektronun eklenmesinin neden enerji gerektirdiğini açıklamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: elektron vermenin bedeli</b><p>İyonlaşma enerjisi grupta aşağı azalır, periyotta sağa genel olarak artar; atom yarıçapı ise tam tersi yönde değişir. Geçen haftanın hazırlık görevi: halojenlerin İE₁ değerleri F ≈ 1681, Cl ≈ 1251, Br ≈ 1140, I ≈ 1008 kJ/mol. Grupta aşağı azalıyor ama hepsi büyük; 1A metallerinin değerlerinin (Na ≈ 496) iki katından fazla. Halojenler elektron vermeye çok dirençli; bu hafta elektron <b>almaya</b> ne kadar istekli olduklarını göreceğiz.</p></div>
    <div class="card"><b>2 hafta önceden: aileler ve etkinlik</b><p>Alkali metallerde suyla tepkime Li → Na → K şiddetlenir; halojenlerde ise etkinlik F &gt; Cl &gt; Br &gt; I sırasıyla azalır. Klor gazı bromür iyonlarından brom açığa çıkarır (Cl₂ + 2Br⁻ → 2Cl⁻ + Br₂). Metal, ametal, yarımetal ve soy gaz sınıflarını da tanıdık. Bu hafta iki ailedeki ters yönlü eğilimin ortak nedenini göreceğiz.</p></div>
    <div class="card"><b>4 hafta önceden: dizilim ve kararlı iyon</b><p>₉F: 1s² 2s² 2p⁵ → bir elektron alınca F⁻: 1s² 2s² 2p⁶ ([Ne]). ₁₇Cl⁻: [Ne] 3s² 3p⁶ ([Ar]). ₇N: 2p³ (yarı dolu, her p orbitalinde bir elektron); ₄Be: 2s² (dolu s). Geçen hafta bu dizilimler iyonlaşma enerjisindeki istisnaları açıklamıştı; bu hafta elektron ilgisinde de karşımıza çıkacaklar.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Fizik H5: çekirdek ile gelen elektron arasındaki çekim <b>elektromanyetik</b> kuvvettir; yük arttıkça güçlenir, uzaklık arttıkça zayıflar. Biyoloji H9 (gelecek hafta): suyun polar olması O–H bağındaki elektronegatiflik farkından (3,5 − 2,1 = 1,4) gelir. Matematik H1 bilimsel gösterim: 349 kJ/mol, tek bir klor atomu için 349 000 / (6,022×10²³) ≈ 5,80×10⁻¹⁹ J demektir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Elektron ilgisi</h3>
  <p><b>Elektron ilgisi:</b> Gaz hâlindeki nötr bir atomun bir elektron alarak −1 yüklü iyon (anyon) oluşturması sırasında açığa çıkan enerjidir. İyonlaşma enerjisinde olduğu gibi atomların birbirinden etkilenmemesi için gaz hâli şart koşulur ve değer 1 mol atom için kJ/mol birimiyle verilir.</p>
  <div class="formula"><div class="m">X(g) + e⁻ → X⁻(g) + enerji (elektron ilgisi)</div><div class="why">Karşılaştır: X(g) + İE → X⁺(g) + e⁻. İyonlaşmada enerji her zaman <b>verilir</b>; elektron almada çoğu atom enerji <b>açığa çıkarır</b>. Gelen elektron çekirdeğin çekimini hisseder ve daha düşük enerjili, daha kararlı bir duruma geçer.</div></div>
  <div class="box warn"><div class="t">Bu paketteki işaret kuralı (her yerde aynı)</div>Elektron ilgisini <b>açığa çıkan enerjinin büyüklüğü</b> olarak <b>pozitif</b> bir sayıyla veriyoruz: Cl(g) + e⁻ → Cl⁻(g) + 349 kJ/mol yazılır ve "klorun elektron ilgisi ≈ 349 kJ/mol" denir. <b>Büyük değer</b>, atomun elektronu daha istekli aldığını ve oluşan anyonun daha kararlı olduğunu gösterir. Elektron eklenince enerji açığa çıkmıyorsa (kararlı −1 yüklü iyon oluşmuyorsa) tabloda <b>"yok"</b> yazılır. Bazı kaynaklar aynı olayı enerji değişimi olarak eksi işaretle (−349 kJ/mol) gösterir; o gösterimde de anlam aynıdır, yalnız işaret ters yazılır. Bu pakette yalnız "açığa çıkan enerji, pozitif sayı" kuralını kullanıyoruz.</div>
  <table>
    <tr><th>2. periyot</th><th>Li</th><th>Be</th><th>B</th><th>C</th><th>N</th><th>O</th><th>F</th><th>Ne</th></tr>
    <tr><td>Elektron ilgisi (kJ/mol)</td><td>60</td><td>yok</td><td>27</td><td>122</td><td>yok</td><td>141</td><td>328</td><td>yok</td></tr>
    <tr><th>3. periyot</th><th>Na</th><th>Mg</th><th>Al</th><th>Si</th><th>P</th><th>S</th><th>Cl</th><th>Ar</th></tr>
    <tr><td>Elektron ilgisi (kJ/mol)</td><td>53</td><td>yok</td><td>42</td><td>134</td><td>72</td><td>200</td><td>349</td><td>yok</td></tr>
    <tr><th>7A grubu</th><th>F</th><th>Cl</th><th>Br</th><th>I</th><th colspan="4"></th></tr>
    <tr><td>Elektron ilgisi (kJ/mol)</td><td>328</td><td>349</td><td>325</td><td>295</td><td colspan="4"></td></tr>
  </table>
  <p style="font-size:15px;color:var(--ink2)">Değerler yaklaşıktır. "yok": bu atomlar kararlı −1 yüklü iyon oluşturmaz; bir elektron eklemek enerji açığa çıkarmaz.</p>
  <ol class="steps">
    <li><b>Periyotta soldan sağa elektron ilgisi genel olarak artar; her periyotta en büyük değer halojenlerdedir.</b> Z<sub>etkin</sub> büyür, atom küçülür; gelen elektron çekirdeğe daha yakında ve daha güçlü çekilir. Halojen (ns² np⁵) bir elektron alınca soy gaz dizilimine ulaşır.<div class="why">Elektron ilgisini artıran etkenler, geçen hafta iyonlaşma enerjisini artıran etkenlerin aynısıdır: büyük Z<sub>etkin</sub>, küçük yarıçap.</div></li>
    <li><b>Genel eğilimin bozulduğu üç yer vardır.</b> 2A (Be, Mg): s orbitali dolu (ns²), gelen elektron daha yüksek enerjili np orbitaline girmek zorundadır. 5A (N): p orbitalleri yarı dolu (np³), gelen elektron bir orbitaldeki elektronla eşleşmek zorunda kalır ve itilir; N için değer "yok", P'nin değeri (72) Si'ninkinden (134) küçüktür. 8A (Ne, Ar): katman doludur, gelen elektron yeni ve çok daha dıştaki bir katmana girmek zorundadır.<div class="why">Bu dizilimler (ns², np³, ns² np⁶) geçen hafta iyonlaşma enerjisindeki istisnaları da açıklıyordu (H4, H7).</div></li>
    <li><b>Grupta yukarıdan aşağıya elektron ilgisi genel olarak azalır.</b> 1A: Li 60 &gt; Na 53 &gt; K 48; 7A: Cl 349 &gt; Br 325 &gt; I 295 kJ/mol. Atom büyüdükçe gelen elektron çekirdekten uzakta kalır ve daha zayıf çekilir.<div class="why">İstisna en üstteki elementlerdedir: F (328) &lt; Cl (349) ve O (141) &lt; S (200). F ve O atomları çok küçüktür; gelen elektron, küçük 2. katmanda sıkışmış elektronlar tarafından güçlü biçimde itilir.</div></li>
  </ol>
  <div class="formula"><div class="m">En büyük elektron ilgisi: Cl (≈ 349 kJ/mol) · F değil!</div><div class="why">Her periyotta en büyük değer halojende; grupta aşağı genel azalma; ama 2. periyot elementleri (F, O) küçüklükleri yüzünden bir alttakinden düşük.</div></div>
  <div class="box warn"><div class="t">Tuzak: "Soy gazların İE'si en büyük, öyleyse elektron ilgileri de en büyüktür"</div>Tam tersi: soy gazların elektron ilgisi <b>yoktur</b>. Dolu katmanlı bir atoma eklenen elektron yeni ve çok daha dıştaki bir katmana girmek zorundadır; iç elektronlar çekirdeği neredeyse tamamen perdeler. İyonlaşma enerjisi ile elektron ilgisi genel eğilimde aynı yöne gider ama her element için birlikte büyük ya da küçük olmak zorunda değildir: Ne'nin İE₁'i (2081) çok büyük, elektron ilgisi yoktur.</div>
  <div class="sim">
    <h3>Elektron ilgisi enerji basamağı</h3>
    <div class="hint">Bir element seç. Soldaki enerji diyagramında üst basamak "nötr atom + serbest elektron", alt basamak "anyon"dur; aradaki fark açığa çıkan enerjidir (elektron ilgisi). Sağdaki grafik 2. ve 3. periyodun bütün değerlerini gösterir; seçtiğin element vurgulanır. Kaydırıcıyla atom miktarını değiştir ve toplam enerjiyi oku. Be, N, Ne ve Mg'yi de dene: bu atomlarda alt basamak oluşmuyor. O ya da S seçiliyken "İkinci elektron" düğmesine bas.</div>
    <div class="ctrl" id="eaBtns"></div>
    <div class="ctrl"><label>Atom miktarı <input type="range" id="eaN" min="1" max="20" value="10"><output id="eaNo">1,0 mol</output></label><button class="alt" id="eaSec">İkinci elektron (O, S)</button></div>
    <div class="svgwrap"><svg id="eaSvg" viewBox="0 0 640 300" role="img" aria-label="Elektron ilgisi enerji diyagramı ve 2. ve 3. periyot elektron ilgisi grafiği"></svg></div>
    <div class="readout" id="eaOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir elektron alınca çoğu atomun daha düşük enerjili (daha kararlı) bir anyona dönüştüğünü ve aradaki enerjinin açığa çıktığını; açığa çıkan enerjinin en büyük olduğu yerin halojenler (özellikle Cl) olduğunu. Grafikteki "testere" deseni de görünür: 2A ve 8A'da elektron ilgisi yok, 5A'da belirgin düşüş var (N'de yok, P'de Si'den küçük). İkinci elektron eklenirken eksi yüklü iyonun gelen elektronu ittiği ve bu basamağın enerji <b>gerektirdiği</b> de görülür.</div>

  <h3>3.2 Elektronegatiflik</h3>
  <p><b>Elektronegatiflik:</b> Bir bağdaki atomun, bağı oluşturan ortak elektron çiftini kendine çekme yeteneğinin ölçüsüdür. Elektron ilgisinden farklı olarak ölçülen bir enerji değil, atomları birbiriyle <b>karşılaştıran</b> bir ölçektir ve <b>birimi yoktur</b>. En yaygın ölçek Linus Pauling'in ölçeğidir: en elektronegatif element olan flora yaklaşık 4,0 değeri verilir, diğerleri ona göre sıralanır.</p>
  <table>
    <tr><th></th><th>1A</th><th>2A</th><th>3A</th><th>4A</th><th>5A</th><th>6A</th><th>7A</th><th>8A</th></tr>
    <tr><td>1. periyot</td><td>H 2,1</td><td></td><td></td><td></td><td></td><td></td><td></td><td>He —</td></tr>
    <tr><td>2. periyot</td><td>Li 1,0</td><td>Be 1,5</td><td>B 2,0</td><td>C 2,5</td><td>N 3,0</td><td>O 3,5</td><td>F 4,0</td><td>Ne —</td></tr>
    <tr><td>3. periyot</td><td>Na 0,9</td><td>Mg 1,2</td><td>Al 1,5</td><td>Si 1,8</td><td>P 2,1</td><td>S 2,5</td><td>Cl 3,0</td><td>Ar —</td></tr>
    <tr><td>4. periyot</td><td>K 0,8</td><td>Ca 1,0</td><td>Ga 1,6</td><td>Ge 1,8</td><td>As 2,0</td><td>Se 2,4</td><td>Br 2,8</td><td>Kr —</td></tr>
    <tr><td>5. periyot</td><td>Rb 0,8</td><td>Sr 1,0</td><td></td><td></td><td></td><td></td><td>I 2,5</td><td>Xe —</td></tr>
    <tr><td>6. periyot</td><td>Cs 0,7</td><td>Ba 0,9</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
  </table>
  <p style="font-size:15px;color:var(--ink2)">Pauling ölçeği, yaklaşık değerler (birimsiz). d bloğu ve boş bırakılan hücreler bu pakette kullanılmıyor.</p>
  <ol class="steps">
    <li><b>Periyotta soldan sağa elektronegatiflik artar.</b> 2. periyotta Li 1,0'dan F 4,0'a düzenli bir artış vardır. Z<sub>etkin</sub> büyür, atom küçülür; bağdaki ortak elektronlar çekirdeğe daha yakında ve daha güçlü çekilir.<div class="why">Elektronegatiflikte iyonlaşma enerjisindeki 2A-3A ve 5A-6A gibi düşüşler görülmez: değerler A gruplarında periyot boyunca hep artar.</div></li>
    <li><b>Grupta yukarıdan aşağıya elektronegatiflik azalır.</b> 7A: F 4,0 &gt; Cl 3,0 &gt; Br 2,8 &gt; I 2,5. Her adımda bir katman eklenir; ortak elektronlar çekirdekten uzaklaşır.<div class="why">Bazı komşu elementlerin değerleri bu ölçekte eşittir (K ve Rb 0,8; Si ve Ge 1,8). 13. grupta Ga (1,6) Al'den (1,5) biraz büyüktür; nedeni geçen hafta Ga'nın küçük yarıçapında gördüğümüz araya giren 3d¹⁰ elektronlarıdır.</div></li>
  </ol>
  <div class="formula"><div class="m">En elektronegatif: F (4,0) &gt; O (3,5) &gt; N ≈ Cl (3,0) · En az: Cs (0,7)</div><div class="why">Elektronegatiflik tablonun sağ üstüne doğru büyür (soy gazlar hariç), sol altına doğru küçülür.</div></div>
  <div class="box warn"><div class="t">Tuzak 1: Soy gazlar "en elektronegatif" değildir</div>Elektronegatiflik bir <b>bağdaki</b> atomun özelliğidir. He, Ne ve Ar hiçbir bileşik oluşturmadığı için bu atomlara elektronegatiflik değeri <b>verilmez</b>; bu, değerin sıfır olduğu anlamına da gelmez. (Ksenon gibi birkaç ağır soy gazın az sayıdaki bileşiği için bazı kaynaklar değer hesaplar; bu pakette soy gazlar elektronegatiflik karşılaştırmasına katılmaz.) Periyotta artış 7A'da, halojende biter.</div>
  <div class="box warn"><div class="t">Tuzak 2: Elektronegatiflik ile elektron ilgisini karıştırmak</div>Elektron ilgisi, <b>tek başına gaz hâlindeki</b> bir atomun elektron alırken açığa çıkardığı, ölçülen bir <b>enerjidir</b> (kJ/mol). Elektronegatiflik ise <b>bağdaki</b> bir atomun ortak elektronları çekme yeteneğini gösteren <b>birimsiz</b> bir karşılaştırma sayısıdır. Genel eğilimleri benzerdir ama sıralamaları her yerde aynı değildir: en elektronegatif element F'dir, en büyük elektron ilgisi ise Cl'nindir.</div>
  <p><b>Halojen etkinliğinin nedeni:</b> H6'da halojenlerin etkinliğinin F &gt; Cl &gt; Br &gt; I sırasıyla azaldığını ve klorun bromür iyonlarından brom açığa çıkardığını görmüştük. Halojenler tepkimelerde elektron <b>alır</b>. Elektronegatiflik aynı sırayla azalır: daha küçük halojen atomu, gelen elektronu çekirdeğe daha yakında ve daha güçlü tutar. Klor bromdan daha elektronegatif olduğu için bromür iyonunun fazla elektronunu kendine çekebilir; brom ise klorür iyonundan elektron alamaz.</p>

  <h3>3.3 Elektronegatifliğin bağa etkisi (Ünite 2'ye ön bakış)</h3>
  <p>İki atom bir elektron çiftini ortak kullandığında, elektronegatifliği büyük olan atom bu çifti kendine daha çok çeker. İki atomun elektronegatiflik farkı <b>ΔEN</b> ile gösterilir.</p>
  <ul>
    <li><b>ΔEN = 0</b> (H–H, Cl–Cl): ortak elektronlar iki atom arasında <b>eşit</b> paylaşılır.</li>
    <li><b>ΔEN küçük ya da orta</b> (H–Cl: 3,0 − 2,1 = 0,9; O–H: 3,5 − 2,1 = 1,4): ortak elektronlar elektronegatif atoma <b>kayar</b>. O atom kısmi eksi (δ−), diğeri kısmi artı (δ+) yük taşır. Bu tür bağlara polar bağ denir.</li>
    <li><b>ΔEN büyük</b>, genellikle bir metal ile bir ametal arasında (Na–Cl: 3,0 − 0,9 = 2,1): elektron neredeyse tamamen elektronegatif atoma <b>geçer</b>; iyonlar oluşur.</li>
  </ul>
  <div class="box def"><div class="t">Ön bakış, kural değil</div>ΔEN ile bağ türü arasındaki geçiş keskin bir sınırla ayrılmaz; ΔEN arttıkça elektronların kayması giderek artar. Bağ türlerini, iyonik ve kovalent bağı Ünite 2'de (Hafta 9 ve 10) ayrıntılı işleyeceğiz. Bu hafta yalnız şunu bilmen yeterli: <b>ortak elektronlar daha elektronegatif atoma yakındır.</b></div>
  <div class="sim">
    <h3>Elektron çekişmesi: elektronegatiflik farkı</h3>
    <div class="hint">Bir atom çifti seç. Çizimde iki atom ve aralarındaki ortak elektron çifti (iki turuncu nokta) görünür; elektron çifti daha elektronegatif atoma doğru kayar. Alttaki ölçekte ΔEN değeri işaretlenir. "Bütün çiftleri ölçeğe yerleştir" ile çiftleri ΔEN'e göre karşılaştır. H–H'den başlayıp H–I, H–Br, H–Cl, H–F sırasıyla ilerle; sonra Na–Cl, K–F gibi metal-ametal çiftlerine geç.</div>
    <div class="ctrl" id="enBtns"></div>
    <div class="ctrl"><button class="alt" id="enAll">Bütün çiftleri ölçeğe yerleştir</button></div>
    <div class="svgwrap"><svg id="enSvg" viewBox="0 0 640 320" role="img" aria-label="İki atom arasındaki ortak elektron çiftinin elektronegatifliğe göre kayması"></svg></div>
    <div class="readout" id="enOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Ortak elektron çiftinin her zaman daha elektronegatif atoma yakın durduğunu ve ΔEN büyüdükçe bu kaymanın arttığını: H–H'de çift tam ortada, H–F'de belirgin biçimde F'ye yakın, Na–Cl'de ise neredeyse tamamen klordadır. Halojenle hidrojen arasındaki ΔEN, halojenin elektronegatifliği grupta aşağı azaldığı için H–F'den H–I'ya doğru küçülür. Bu bir ön bakıştır; bağ türleri Ünite 2'de ayrıntılı işlenecek.</div>

  <h3>3.4 Metalik ve ametalik özellik</h3>
  <p><b>Metalik özellik:</b> Bir elementin atomlarının elektron verip katyon oluşturma eğilimi ve buna bağlı metal özellikleri (parlaklık, elektrik ve ısı iletkenliği, işlenebilirlik; H6). <b>Ametalik özellik</b> ise elektron alma eğilimi ve ametallere özgü özelliklerdir. Metalik özellik tek bir sayıyla ölçülmez; iyonlaşma enerjisi, elektronegatiflik ve gözlenen özellikler birlikte değerlendirilir.</p>
  <ol class="steps">
    <li><b>Periyotta soldan sağa metalik özellik azalır, ametalik özellik artar.</b> 3. periyot: Na, Mg, Al metal → Si yarımetal → P, S, Cl ametal → Ar soy gaz. Z<sub>etkin</sub> arttıkça elektron vermek zorlaşır, elektron almak kolaylaşır.<div class="why">Geçen haftaki İE istisnası (Al'nin İE₁'i Mg'ninkinden küçük) bu sırayı değiştirmez: 3. periyotta metalik özellik Na &gt; Mg &gt; Al sırasıyla azalır. Tek bir sayıya değil, genel eğilime bakılır.</div></li>
    <li><b>Grupta yukarıdan aşağıya metalik özellik artar, ametalik özellik azalır.</b> 14. grup: C ametal → Si, Ge yarımetal → Sn, Pb metal. Atom büyüdükçe değerlik elektronları daha gevşek tutulur.<div class="why">1A'da İE₁ Li 520 &gt; Na 496 &gt; K 419 kJ/mol: aşağı indikçe elektron vermek kolaylaşır; H6'daki "suyla tepkime Li → K şiddetlenir" gözleminin nedeni budur.</div></li>
  </ol>
  <div class="formula"><div class="m">Metalik özellik: sol alta doğru artar (Cs) · Ametalik özellik: sağ üste doğru artar (F)</div><div class="why">Cs'nin altında yalnız radyoaktif Fr vardır. Metallerin etkinliği grupta aşağı artar (K &gt; Na &gt; Li); ametallerin etkinliği grupta aşağı azalır (F &gt; Cl &gt; Br &gt; I). İki ters eğilimin nedeni aynıdır: aşağı indikçe atom büyür, elektron çekirdekten uzaklaşır. Bu, elektron vermeyi kolaylaştırır, elektron almayı zorlaştırır.</div></div>
  <div class="box warn"><div class="t">Tuzak: "Metalik özellik ve elektronegatiflik aynı yönde artar"</div>Ters yöndedirler. Elektronegatifliği küçük olan element elektronlarını kolay bırakır, metaliktir (Cs 0,7). Elektronegatifliği büyük olan element elektron çeker, ametaliktir (F 4,0). Elektronegatiflik sağ üste, metalik özellik sol alta doğru artar.</div>

  <h3>3.5 Periyodik eğilimler bir arada</h3>
  <table>
    <tr><th>Özellik</th><th>Periyotta soldan sağa</th><th>Grupta yukarıdan aşağıya</th><th>En büyük</th><th>Dikkat</th></tr>
    <tr><td>Atom yarıçapı</td><td>azalır</td><td>artar</td><td>sol alt (Cs)</td><td>katman sayısı ve Z<sub>etkin</sub> (H7)</td></tr>
    <tr><td>1. iyonlaşma enerjisi</td><td>genel olarak artar</td><td>azalır</td><td>He</td><td>2A &gt; 3A, 5A &gt; 6A istisnaları (H7)</td></tr>
    <tr><td>Elektron ilgisi</td><td>genel olarak artar, 7A'da en büyük</td><td>genel olarak azalır</td><td>Cl</td><td>2A, 5A düşük ya da yok; 8A yok; F &lt; Cl, O &lt; S</td></tr>
    <tr><td>Elektronegatiflik</td><td>artar</td><td>azalır</td><td>F (4,0)</td><td>soy gazlara değer verilmez; birimsiz</td></tr>
    <tr><td>Metalik özellik</td><td>azalır</td><td>artar</td><td>sol alt (Cs)</td><td>yarımetaller sınırda</td></tr>
    <tr><td>Ametalik özellik</td><td>artar</td><td>azalır</td><td>F</td><td>soy gazlar ayrı sınıf</td></tr>
  </table>
  <p>Tablonun iki köşesi bütün eğilimleri özetler. <b>Sağ üst (F, O):</b> küçük atom, büyük iyonlaşma enerjisi, büyük elektronegatiflik, büyük elektron ilgisi, ametalik. <b>Sol alt (Cs, Rb, K):</b> büyük atom, küçük iyonlaşma enerjisi, küçük elektronegatiflik, belirgin metalik. Bütün bu eğilimlerin kökü aynıdır: değerlik elektronlarının çekirdeğe uzaklığı (katman sayısı) ve hissettikleri net çekim (Z<sub>etkin</sub>). Soy gazlar ise ayrı durur: İE'leri çok büyük ama elektron ilgileri yok ve elektronegatiflik değerleri verilmez.</p>

  <h3>3.6 Fen lisesi: iki enerjiyi birlikte kullanmak</h3>
  <p><b>Elektron hangi yöne geçer?</b> Gaz hâlindeki bir Na atomundan bir Cl atomuna elektron aktarıldığını düşünelim: Na(g) + Cl(g) → Na⁺(g) + Cl⁻(g). Na'dan elektron koparmak 496 kJ/mol ister; Cl elektronu alırken 349 kJ/mol açığa çıkar. Net olarak 496 − 349 = <b>147 kJ/mol enerji gerekir</b>. Ters yönde, Cl'den Na'ya aktarım (Na⁻ ve Cl⁺ oluşumu) için 1251 − 53 = <b>1198 kJ/mol</b> gerekirdi; yaklaşık 8 kat fazla. Bu yüzden elektron her zaman metalden ametale geçer. Aradaki 147 kJ/mol ise iyonların birbirini çekmesiyle fazlasıyla karşılanır (Ünite 2, iyonik bağ). K ile hesap 419 − 349 = 70 kJ/mol verir: potasyumun daha metalik olması, elektron aktarımını kolaylaştırır.</p>
  <div class="formula"><div class="m">Cl⁻(g) → Cl(g) + e⁻ için gereken enerji = Cl'nin elektron ilgisi ≈ 349 kJ/mol</div><div class="why">Elektron alma olayını tersine çevirmek, anyondan elektron koparmaktır: açığa çıkan enerjinin aynısı geri verilmelidir. Bu, anyonun "iyonlaşma enerjisi"dir.</div></div>
  <p><b>İkinci elektron neden enerji ister?</b> O(g) + e⁻ → O⁻(g) olayında yaklaşık 141 kJ/mol açığa çıkar. Ama O⁻(g) + e⁻ → O²⁻(g) olayında enerji açığa çıkmaz; tersine enerji <b>verilmesi gerekir</b>. Gelen ikinci elektron artık nötr bir atoma değil, eksi yüklü bir iyona yaklaşmaktadır ve bu iyon onu iter. Oksit iyonunun (O²⁻) bileşiklerde yine de bol bulunmasının nedeni, gereken enerjinin iyonların birbirini çekmesiyle karşılanmasıdır (Ünite 2). Kükürt için de aynısı geçerlidir.</p>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Mutfakta yapışmaz tava: elektronlarını bırakmayan flor</h3>
    <p><b>Durum:</b> Yapışmaz tavaların kaplaması (teflon), uzun karbon zincirlerine bağlı flor atomlarından oluşur. Yumurta ya da peynir bu yüzeye yapışmaz; kaplama birçok maddeyle tepkimeye de girmez.</p>
    <p><b>Kavramla bağ:</b> Flor en elektronegatif elementtir (4,0). C–F bağında ortak elektron çifti belirgin biçimde flora kayar; flor atomları kendi elektronlarını da çok sıkı tutar. Yüzeyi kaplayan flor atomlarının sıkı tutulmuş elektron bulutu, yiyecek molekülleriyle ancak çok zayıf etkileşir.</p>
    <p><b>Hesap:</b> ΔEN(C–F) = 4,0 − 2,5 = 1,5; ΔEN(C–H) = 2,5 − 2,1 = 0,4. Kaplamadaki C–F bağlarında elektronegatiflik farkı, sıradan bir yağ molekülündeki C–H bağlarındakinin yaklaşık 1,5 / 0,4 ≈ 3,75 katıdır. C–F bağı organik kimyadaki en sağlam tekli bağlardan biridir.</p>
    <p><b>Sonuç:</b> Elektronlarına sıkı sahip çıkan flor atomları, yüzeye ne yiyeceğin yapışmasına ne de kolay tepkimeye izin verir. Kaplamanın zarar görmemesi için boş tavanın uzun süre yüksek ateşte bırakılmaması önerilir.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · İzmit Körfezi'nin suyu: elektron neden hep sodyumdan klora geçer?</h3>
    <p><b>Durum:</b> Körfez suyunda en bol çözünmüş iyonlar arasında Na⁺ ve Cl⁻ vardır. Sodyum metali suyla şiddetli tepkime verir (H6), klor gazı zehirlidir; ama tuzlu suda ikisi de iyon hâlinde, zararsız biçimde bulunur.</p>
    <p><b>Kavramla bağ:</b> Sodyum belirgin metalik özellikli bir alkali metaldir: İE₁'i küçük (≈ 496 kJ/mol), elektronegatifliği küçüktür (0,9). Klor bir halojendir: elektron ilgisi en büyük element (≈ 349 kJ/mol), elektronegatifliği büyüktür (3,0).</p>
    <p><b>Hesap:</b> Gaz hâlinde Na'dan Cl'ye elektron aktarımı: 496 − 349 = 147 kJ/mol gerekir. Ters yön, Cl'den Na'ya: Cl'nin İE₁'i 1251, Na'nın elektron ilgisi 53 kJ/mol → 1251 − 53 = 1198 kJ/mol. Ters yön 1198 / 147 ≈ 8 kat daha fazla enerji ister.</p>
    <p><b>Sonuç:</b> Elektron, elektron vermeye yatkın metalden elektron almaya yatkın ametale geçer; doğada sodyum Na⁺, klor Cl⁻ olarak bulunur. Gereken 147 kJ/mol, iyonların birbiriyle ve çevrelerindeki su molekülleriyle etkileşmesiyle karşılanır (Ünite 2).</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Telefonun işlemcisi: metalle ametalin sınırındaki silisyum</h3>
    <p><b>Durum:</b> Telefonların işlemci çiplerinin temel malzemesi çok saf silisyumdur. Silisyum ne bakır gibi iyi bir iletkendir ne de kükürt gibi bir yalıtkandır: bir yarı iletkendir (H6). Bu ara durum, çipteki transistörlerin akımı açıp kapatabilmesini sağlar.</p>
    <p><b>Kavramla bağ:</b> Metalik özellik periyotta sağa azalır, grupta aşağı artar. Silisyum 3. periyotta metal Al ile ametal P'nin arasında, 14. grupta ametal C ile metal Sn'nin arasındadır. Tam sınırda olduğu için hem metal hem ametal özelliklerinden bir kısmını gösterir.</p>
    <p><b>Hesap:</b> Elektronegatiflik 3. periyotta Al 1,5 &lt; Si 1,8 &lt; P 2,1; İE₁ Al 578 &lt; Si 787 &lt; P 1012 kJ/mol. 14. grupta İE₁ C 1086 → Si 787 → Ge 762 kJ/mol: C'den Si'ye 299, Si'den Ge'ye 25 kJ/mol azalır. Aşağı indikçe elektron vermek kolaylaşır; grubun en altındaki Sn ve Pb artık metaldir.</p>
    <p><b>Sonuç:</b> Elektroniğin en önemli malzemelerinden ikisi, silisyum ve germanyum, metalik özelliğin değiştiği sınırda yer alır. Elinizdeki telefonun çalışması bir periyodik eğilimin tam ortasında durmaya bağlıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Bisikletin alüminyum kadrosu: metal elektron verir, oksijen alır</h3>
    <p><b>Durum:</b> Alüminyum bisiklet kadrolarının yüzeyi havayla temas edince kendiliğinden birkaç nanometre kalınlığında bir alüminyum oksit tabakasıyla kaplanır. Bu ince tabaka alttaki metali korur; kadro yağmurda kullanılsa da çelik gibi kolay paslanmaz.</p>
    <p><b>Kavramla bağ:</b> Alüminyum bir metaldir (elektronegatifliği 1,5); oksijen ise flordan sonra en elektronegatif elementtir (3,5). Oksijen, alüminyumun değerlik elektronlarını kendine çeker: alüminyum atomları elektron verir, oksijen atomları elektron alır.</p>
    <p><b>Hesap:</b> ΔEN(Al–O) = 3,5 − 1,5 = 2,0: büyük bir fark. Al → Al³⁺ için 578 + 1817 + 2745 = 5140 kJ/mol gerekir (H7); O → O²⁻ için ikinci elektron da enerji ister (3.6). Bu enerjiler, oluşan iyonların birbirini çok güçlü çekmesiyle karşılanır (Ünite 2).</p>
    <p><b>Sonuç:</b> Metalik özelliği belirgin bir element ile elektronegatifliği büyük bir element arasında elektronlar metalden ametale kayar. Alüminyum oksitte bu kayma büyüktür; oluşan sağlam tabaka bisikletinin kadrosunu yıllarca korur.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Eğilim okları haritası</h3>
    <div class="hint">Tablonun A grupları gösterilmiştir (d bloğu atlandı). Üstteki düğmelerle haritayı beş özellikten birine göre boya: koyu renk büyük değer demektir (metalik özellik modunda koyu = metal). Bir hücreye dokun, sonra ikinci bir hücreye dokun: iki element karşılaştırılır ve farkın nedeni yazılır. "Eğilim okları" seçili özelliğin genel yönünü çizer. "Görev" düğmesi sana üç element verir: istenen elementi haritada seç. F-Cl, O-S, Si-P ve Ne-F çiftlerine özellikle bak.</div>
    <div class="ctrl"><button id="tmEN">Elektronegatiflik</button><button class="alt" id="tmEA">Elektron ilgisi</button><button class="alt" id="tmIE">İyonlaşma enerjisi</button><button class="alt" id="tmR">Atom yarıçapı</button><button class="alt" id="tmMet">Metalik özellik</button></div>
    <div class="ctrl"><button class="alt" id="tmArr">Eğilim okları</button><button id="tmTask">Görev başlat</button><button class="alt" id="tmClr">Seçimi temizle</button></div>
    <div class="svgwrap"><svg id="tmSvg" viewBox="0 0 640 340" role="img" aria-label="A gruplarında seçilen periyodik özelliğin ısı haritası ve eğilim okları"></svg></div>
    <div class="readout" id="tmOut" style="display:block">Bir hücreye dokun.</div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Elektronegatiflik, iyonlaşma enerjisi ve (istisnalarıyla) elektron ilgisinin sağ üste doğru, atom yarıçapı ve metalik özelliğin sol alta doğru büyüdüğünü: beş harita aynı iki etkenin (katman sayısı ve Z<sub>etkin</sub>) iki farklı yüzüdür. Haritalar arasındaki farklar da görünür: soy gaz sütunu iyonlaşma enerjisinde en koyu, elektronegatiflik ve elektron ilgisinde ise boştur; elektron ilgisinde en koyu hücre F değil Cl'dir.</div>
  <div class="sim">
    <h3>Özellik eşleştirme oyunu</h3>
    <div class="hint">Her turda dört element ve dört özellik kartı var. Önce bir özellik kartına dokun, sonra o özelliğe uyan elemente dokun. Doğru eşleşmeler kilitlenir; yanlışta neden yanlış olduğu yazılır. Dört eşleşmeyi tamamlayınca "Sonraki tur" ile yeni dört elemente geç. Dört turun hepsinde aynı tuzaklar var: en elektronegatif element ile elektron ilgisi en büyük olan aynı element olmak zorunda değil.</div>
    <div class="ctrl" id="mgProps"></div>
    <div class="ctrl" id="mgEls"></div>
    <div class="ctrl"><button class="alt" id="mgNext">Sonraki tur</button><button class="alt" id="mgReset">Turu yeniden başlat</button></div>
    <div class="readout" id="mgOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aynı dört element içinde farklı özelliklerin en büyük değerlerinin farklı elementlere düşebildiğini: elektronegatiflikte O, elektron ilgisinde S öndedir; elektronegatiflikte P, elektron ilgisinde Si öndedir. Soy gazların elektronegatiflik karşılaştırmasına katılmadığını, 2A metallerinin kararlı −1 yüklü iyon oluşturmadığını ve her turda metalik özelliğin en belirgin olduğu elementin sol alttaki element olduğunu.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Haritada elektronegatiflik modunda bir periyotta soldan sağa ilerle: değerler hiç düşüyor mu? İyonlaşma enerjisi modunda aynı satırda ne görüyorsun? &nbsp; 2) Elektron ilgisi modunda 2. ve 3. periyotta "yok" yazan hücreler hangi gruplarda? Bu grupların dizilimlerinin ortak özelliği ne? &nbsp; 3) Metalik özellik modunda yarımetallerin çizdiği sınırı izle: bu sınır sağa mı sola mı eğik? Neden? &nbsp; 4) Eşleştirme oyununun 4. turunda neden P elektronegatiflikte, Si elektron ilgisinde önde?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Florun elektron ilgisi ≈ 328 kJ/mol. 0,2 mol gaz hâlindeki F atomu birer elektron alırsa ne olur?</h3>
    <ol class="steps">
      <li>Olayın denklemi: F(g) + e⁻ → F⁻(g) + 328 kJ/mol.<div class="why">Bu pakette elektron ilgisi açığa çıkan enerjidir ve pozitif yazılır; enerji ürünler tarafındadır.</div></li>
      <li>1 mol F atomu için 328 kJ açığa çıkarsa 0,2 mol için 0,2 × 328 = <b>65,6 kJ enerji açığa çıkar</b>.<div class="why">kJ/mol birimi "1 mol atom başına" demektir; miktarla orantılı çarpılır.</div></li>
      <li>Ters olay F⁻(g) → F(g) + e⁻ için 0,2 mol F⁻ iyonuna aynı 65,6 kJ'ün <b>verilmesi</b> gerekir.<div class="why">Bir olayın tersinde enerji değişiminin büyüklüğü aynı, yönü terstir.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · ₇N, ₈O, ₉F, ₁₅P ve ₁₆S atomlarını elektronegatifliğe göre sırala</h3>
    <ol class="steps">
      <li>N, O, F aynı periyotta (2.); soldan sağa elektronegatiflik artar: <b>F &gt; O &gt; N</b>. P ve S aynı periyotta (3.): <b>S &gt; P</b>.<div class="why">Periyotta sağa Z<sub>etkin</sub> artar, atom küçülür; ortak elektronlar daha güçlü çekilir.</div></li>
      <li>N ile P, O ile S aynı gruptadır; grupta aşağı elektronegatiflik azalır: N &gt; P, O &gt; S.<div class="why">Aşağıdaki atomda bir katman fazladır; ortak elektronlar çekirdekten uzaktadır.</div></li>
      <li>N ile S ne aynı periyotta ne aynı grupta; eğilim karar veremez, değerlere bakılır: N 3,0 &gt; S 2,5. Sıra: <b>F &gt; O &gt; N &gt; S &gt; P</b> (4,0 &gt; 3,5 &gt; 3,0 &gt; 2,5 &gt; 2,1).<div class="why">Çapraz konumdaki iki elementte eğilimler birbirine ters yönde etki eder; kesin karşılaştırma için sayısal değer gerekir.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · F, Cl, O, S, Si ve P atomlarını elektron ilgisine göre sırala</h3>
    <ol class="steps">
      <li>Genel eğilim: periyotta sağa artar, halojenler en büyük. İlk tahmin: halojenler &gt; 6A &gt; 5A &gt; 4A.<div class="why">Gelen elektron, Z<sub>etkin</sub> büyük ve atomu küçük olan elementte daha güçlü çekilir.</div></li>
      <li>Grupta beklenenin tersi: F (328) &lt; Cl (349), O (141) &lt; S (200). 5A düşüşü: P (72) &lt; Si (134).<div class="why">F ve O çok küçüktür, gelen elektron sıkışık 2. katmandaki elektronlarca itilir. P'nin 3p³ dizilimi yarı doludur; gelen elektron eşleşmek zorunda kalır.</div></li>
      <li>Sıra: <b>Cl &gt; F &gt; S &gt; O &gt; Si &gt; P</b> (349 &gt; 328 &gt; 200 &gt; 141 &gt; 134 &gt; 72 kJ/mol).<div class="why">Elektron ilgisinde sıralama yaparken eğilim bir başlangıçtır; F-Cl, O-S ve 5A istisnaları ayrıca kontrol edilir.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · C–H, N–H, O–H ve F–H bağlarında ortak elektron çifti hangi atoma yakındır? (Ön bakış)</h3>
    <ol class="steps">
      <li>Elektronegatiflikler: H 2,1; C 2,5; N 3,0; O 3,5; F 4,0. Dört bağın hepsinde H'nin bağ arkadaşı daha elektronegatiftir.<div class="why">Ortak elektronlar daha elektronegatif atoma kayar; o atom δ−, H δ+ olur.</div></li>
      <li>ΔEN: C–H 0,4 · N–H 0,9 · O–H 1,4 · F–H 1,9.<div class="why">ΔEN = büyük değer − küçük değer; fark büyüdükçe elektron çiftinin kayması artar.</div></li>
      <li>Kayma C–H &lt; N–H &lt; O–H &lt; F–H sırasıyla artar; dördünde de elektronlar paylaşılır ama eşit paylaşılmaz.<div class="why">Biyoloji H9'da suyun (O–H bağları) neden polar olduğunu bu farkla açıklayacağız; bağ türleri Ünite 2'de.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Gaz hâlinde Na'dan Cl'ye ve K'den Cl'ye elektron aktarımının enerjisi</h3>
    <ol class="steps">
      <li>Na(g) → Na⁺(g) + e⁻: 496 kJ/mol <b>gerekir</b> (İE₁). Cl(g) + e⁻ → Cl⁻(g): 349 kJ/mol <b>açığa çıkar</b> (elektron ilgisi).<div class="why">İki basamak toplanır: gereken enerji artı, açığa çıkan eksi hesaba katılır.</div></li>
      <li>Net: 496 − 349 = <b>147 kJ/mol gerekir</b>. K için: 419 − 349 = <b>70 kJ/mol</b>.<div class="why">K, Na'nın altındadır; İE₁'i daha küçük, metalik özelliği daha belirgindir; aktarım daha az enerji ister.</div></li>
      <li>Ters yön (Cl'den Na'ya): 1251 − 53 = 1198 kJ/mol; yaklaşık 8 kat fazla. Elektron metalden ametale geçer.<div class="why">Ters yönde büyük İE'li Cl'den elektron koparılmalı ve elektron ilgisi küçük Na'ya verilmelidir. Net enerji ihtiyacının iyonların çekimiyle karşılanması Ünite 2'nin konusudur.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Gizemli elementler: X (İE₁ 496, EN 0,9), Y (İE₁ 1251, EN 3,0), Z (İE₁ 738, EN 1,2); üçü de 3. periyotta</h3>
    <ol class="steps">
      <li>Periyotta sağa elektronegatiflik artar: X (0,9) &lt; Z (1,2) &lt; Y (3,0) → soldan sağa sıra <b>X, Z, Y</b>. İE₁ değerleri bununla uyumlu.<div class="why">Elektronegatiflik A gruplarında periyot boyunca istisnasız artar; bu yüzden sıralamada güvenilir bir ölçüttür.</div></li>
      <li>3. periyot değerlerinden: X = ₁₁Na (1A), Z = ₁₂Mg (2A), Y = ₁₇Cl (7A). Metalik özellik <b>X &gt; Z &gt; Y</b>; atom yarıçapı X &gt; Z &gt; Y.<div class="why">Metalik özellik ve yarıçap periyotta sola doğru artar.</div></li>
      <li>Elektron ilgisi: Y (≈ 349) en büyük; X ≈ 53; Z (2A, 3s²) için <b>yok</b>. ΔEN(X–Y) = 3,0 − 0,9 = 2,1: X ile Y arasında elektron X'ten Y'ye geçer.<div class="why">2A'nın dolu ns² dizilimi kararlı −1 yüklü iyonu engeller; büyük ΔEN elektron aktarımına işaret eder (Ünite 2'ye köprü).</div></li>
    </ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir. Elektron ilgisi değerleri bu paketin kuralıyla, açığa çıkan enerji olarak pozitif verilmiştir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Elektron ilgisi</b>X(g) + e⁻ → X⁻(g) + enerji. Bu pakette: açığa çıkan enerji, pozitif sayı (kJ/mol); büyük değer = elektronu istekli alır. Periyotta sağa genel artar, halojenlerde en büyük; en büyük Cl (≈ 349), F değil. 2A, 8A ve N'de yok; P &lt; Si; F &lt; Cl, O &lt; S. İkinci elektron enerji ister.</div>
    <div class="card"><b>Elektronegatiflik</b>Bağdaki atomun ortak elektron çiftini çekme yeteneği; birimsiz (Pauling). Periyotta sağa artar, grupta aşağı azalır. F 4,0 &gt; O 3,5 &gt; N ≈ Cl 3,0 … Cs 0,7. Soy gazlara değer verilmez. Ortak elektronlar elektronegatif atoma kayar (δ−); ΔEN büyüdükçe kayma artar (Ünite 2).</div>
    <div class="card"><b>Metalik ve ametalik özellik</b>Metalik: elektron verme eğilimi; sol alta doğru artar (Cs). Ametalik: elektron alma eğilimi; sağ üste doğru artar (F). Metallerin etkinliği grupta aşağı artar (K &gt; Na &gt; Li), halojenlerinki azalır (F &gt; Cl &gt; Br &gt; I): nedeni aynı, atom büyür.</div>
    <div class="card"><b>Eğilimler bir arada</b>Sağ üste doğru: İE, elektronegatiflik, elektron ilgisi (istisnalarla), ametalik özellik artar. Sol alta doğru: atom yarıçapı ve metalik özellik artar. Kök neden: katman sayısı ve Z<sub>etkin</sub>. Soy gazlar: İE çok büyük, elektron ilgisi yok, elektronegatiflik verilmez.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Eğilim yönlerini karıştırmak: elektronegatiflik ve metalik özelliğin aynı yönde arttığını sanmak. Elektronegatiflik sağ üste, metalik özellik sol alta doğru artar.</li>
    <li>Elektron ilgisinin işaretini karıştırmak: elektron almada her zaman enerji harcandığını sanmak ya da bu paketin kuralında büyük sayının "daha zor" demek olduğunu düşünmek. Kural: elektron ilgisi açığa çıkan enerjidir; büyük değer, elektronu daha istekli alan atom demektir.</li>
    <li>Soy gazların elektronegatifliğini en büyük ya da sıfır saymak: He, Ne, Ar bileşik oluşturmaz; elektronegatiflik değeri verilmez. Elektron ilgileri de yoktur.</li>
    <li>En büyük elektron ilgisini F'ye vermek: F en elektronegatif elementtir ama en büyük elektron ilgisi Cl'nindir (F çok küçük, gelen elektron itilir). Aynı durum O &lt; S için de geçerlidir.</li>
    <li>Elektronegatiflik ile elektron ilgisini aynı kavram sanmak: elektron ilgisi tek gaz atomu için ölçülen bir enerjidir (kJ/mol); elektronegatiflik bağdaki atom için birimsiz bir karşılaştırma ölçüsüdür.</li>
  </ol>
  <div class="box life"><div class="t">Ara değerlendirmeye ve gelecek haftaya köprü</div><b>AD-2 (Ara Değerlendirme 2, Hafta 5-8):</b> Bu hafta periyodik tablo dizisinin son paketiydi. Ara değerlendirme dört haftayı birlikte soracak: dizilimden periyot ve grup bulma (H5), periyodik tablonun gelişimi, metal-ametal-yarımetal ve grup aileleri (H6), atom yarıçapı, iyon yarıçapı ve iyonlaşma enerjisi (H7), elektron ilgisi, elektronegatiflik ve metalik özellik (H8). Hazırlık için "Eğilimler bir arada" tablosunu ve dört haftanın "Sık yapılan 5 hata" listelerini yeniden oku; Eğilim okları haritasında beş modu tek tek açıp her birinin en büyük ve en küçük hücresini söyle.<br><br>Hafta 9: <b>Ünite 2 · Kimyasal türler arası etkileşim ve iyonik bağ</b>. Bu hafta elektronun metalden ametale geçtiğini ve bunun enerji gerektirdiğini gördük. Gelecek hafta bu aktarımın nasıl iyonik bağa dönüştüğünü, gereken enerjinin nereden karşılandığını ve iyonik bileşiklerin özelliklerini öğreneceğiz. Hazırlık: Na, Mg, Al, O, S ve Cl atomlarının hangi kararlı iyonları oluşturduğunu (yükleriyle) yaz ve Na ile Cl, Mg ile O çiftlerinin ΔEN değerlerini hesapla.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# =====================================================================
# 3) Hatırlatma ve test
# =====================================================================
MINI_L=[
 {"s":"<span class=\"tag\">Geçen hafta</span> ₁₉K ve ₂₀Ca atomları için aşağıdakilerden hangisi doğrudur?","o":["K'nin atom yarıçapı daha büyük, 1. iyonlaşma enerjisi daha küçüktür","K'nin atom yarıçapı daha küçük, 1. iyonlaşma enerjisi daha büyüktür","İkisi aynı periyotta olduğu için yarıçapları eşittir","Ca'nın proton sayısı fazla olduğu için atom yarıçapı daha büyüktür"],"a":0,
  "e":"K ve Ca 4. periyottadır; soldan sağa Z<sub>etkin</sub> artar, atom küçülür: K ≈ 227 pm &gt; Ca ≈ 197 pm. Küçük atom elektronunu sıkı tutar: İE₁ K ≈ 419 &lt; Ca ≈ 590 kJ/mol. Aynı periyotta olmak eşit yarıçap demek değildir; proton sayısının artması periyotta atomu küçültür. Bu hafta: K'nin elektronegatifliği (0,8) de Ca'nınkinden (1,0) küçüktür ve K daha metaliktir."},
 {"s":"<span class=\"tag\">2 hafta önce</span> Halojenlerden hangisi oda koşullarında sıvı hâldedir?","o":["Br₂","Cl₂","I₂","F₂"],"a":0,
  "e":"F₂ açık sarı bir gaz, Cl₂ sarımsı yeşil bir gaz, Br₂ kırmızımsı kahverengi bir sıvı, I₂ gri-siyah bir katıdır (H6). Bu hafta: halojenlerin elektronegatifliği F 4,0 &gt; Cl 3,0 &gt; Br 2,8 &gt; I 2,5 sırasıyla azalır; H6'daki etkinlik sırasının nedeni budur."},
 {"s":"<span class=\"tag\">4 hafta önce</span> ₁₇Cl⁻ iyonunun elektron dizilimi hangisidir?","o":["1s² 2s² 2p⁶ 3s² 3p⁶","1s² 2s² 2p⁶ 3s² 3p⁵","1s² 2s² 2p⁶ 3s² 3p⁴","1s² 2s² 2p⁶ 3s² 3p⁶ 4s¹"],"a":0,
  "e":"Cl⁻: 17 + 1 = 18 elektron → [Ne] 3s² 3p⁶, yani argonun dizilimi. 3p⁵ nötr Cl atomunun, 3p⁴ ise 16 elektronlu Cl⁺ iyonunun dizilimidir; 4s¹ ile 19 elektron olur. Bu hafta: Cl bu dizilime ulaşırken açığa çıkan enerji, yani elektron ilgisi (≈ 349 kJ/mol), bütün elementlerin en büyüğüdür."}]

QUIZ_L=[
 # --- temel (4) ---
 {"s":"Elektronegatiflik kavramı için aşağıdakilerden hangisi doğrudur?","o":["Bir bağdaki atomun, ortak elektron çiftini kendine çekme yeteneğinin ölçüsüdür","Gaz hâlindeki nötr bir atomdan en gevşek bağlı elektronu koparmak için gereken enerjidir","Gaz hâlindeki bir atomun elektron alırken açığa çıkardığı, kJ/mol birimli enerjidir","Bir elementin atomlarının elektron verip katyon oluşturma eğilimidir"],"a":0,
  "e":"Elektronegatiflik bağdaki bir atomun ortak elektronları çekme yeteneğidir; birimsiz bir karşılaştırma ölçüsüdür (Pauling: F 4,0). Elektron koparmak için gereken enerji iyonlaşma enerjisi, elektron alırken açığa çıkan enerji elektron ilgisi, elektron verip katyon oluşturma eğilimi ise metalik özelliktir."},
 {"s":"Periyodik tabloda bir periyotta soldan sağa gidildikçe (soy gazlar hariç) aşağıdaki özelliklerden hangisi genel olarak azalır?","o":["Metalik özellik","Elektronegatiflik","1. iyonlaşma enerjisi","Ametalik özellik"],"a":0,
  "e":"Periyotta sağa Z<sub>etkin</sub> artar, atom küçülür: elektron vermek zorlaşır (metalik özellik azalır), elektron çekmek kolaylaşır. Elektronegatiflik, 1. iyonlaşma enerjisi (istisnalarıyla) ve ametalik özellik periyotta sağa artar."},
 {"s":"Soy gazlar ve elektronegatiflik ile ilgili aşağıdakilerden hangisi doğrudur?","o":["Bileşik oluşturmayan He, Ne ve Ar atomlarına elektronegatiflik değeri verilmez","Soy gazlar bulundukları periyodun en elektronegatif elementleridir","Ne'nin İE₁'i daha büyük olduğu için elektronegatifliği F'ninkinden büyüktür","Elektron ilgileri olmadığı için soy gazların elektronegatifliği sıfırdır"],"a":0,
  "e":"Elektronegatiflik bağdaki atomun özelliğidir; bağ yapmayan He, Ne ve Ar için değer verilmez. Bu, değerin sıfır olduğu anlamına gelmez; tanımsızdır. Her periyotta en elektronegatif element halojendir (2. periyotta F, 4,0). Büyük İE₁ büyük elektronegatiflik demek değildir."},
 {"s":"<b>Bilgi:</b> Kükürdün elektron ilgisi ≈ 200 kJ/mol'dür (bu pakette elektron ilgisi, açığa çıkan enerji olarak pozitif verilir). S = 32 g/mol.<br>3,2 g gaz hâlindeki S atomunun her biri birer elektron alarak S⁻(g) iyonuna dönüşürse aşağıdakilerden hangisi gerçekleşir?","o":["20 kJ enerji açığa çıkar","20 kJ enerji harcanır","200 kJ enerji açığa çıkar","640 kJ enerji açığa çıkar"],"a":0,
  "e":"n = 3,2 / 32 = 0,1 mol. S(g) + e⁻ → S⁻(g) + 200 kJ/mol → 0,1 × 200 = 20 kJ açığa çıkar. \"Harcanır\" işaret kuralını ters okumaktır; 200 kJ mol sayısını hesaba katmamaktır; 640 kJ gramı mol yerine kullanmaktır (3,2 × 200)."},
 # --- orta (5) ---
 {"s":"₇N, ₈O, ₁₅P ve ₁₆S elementlerinden elektronegatifliği en büyük olan ile en küçük olan sırasıyla hangileridir?","o":["O ve P","S ve N","P ve O","N ve S"],"a":0,
  "e":"Elektronegatiflik periyotta sağa artar (O &gt; N, S &gt; P), grupta aşağı azalır (O &gt; S, N &gt; P). En sağ üstteki O en büyük (≈ 3,5), en sol alttaki P en küçüktür (≈ 2,1). \"P ve O\" sırayı ters çevirmektir; S ve N, N ve S ise yalnız bir eğilime bakmaktır (N 3,0, S 2,5)."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> İzmit Körfezi'nin suyunda, bütün deniz sularında olduğu gibi, sodyum ve klor bol bulunur; ama Na atomu ya da Cl₂ molekülü olarak değil, Na⁺ ve Cl⁻ iyonları olarak. Na: İE₁ ≈ 496 kJ/mol, elektronegatiflik ≈ 0,9. Cl: elektron ilgisi ≈ 349 kJ/mol, elektronegatiflik ≈ 3,0.<br>Sodyumun katyon, klorun anyon hâlinde bulunmasının en iyi açıklaması hangisidir?","o":["Na elektronunu görece kolay verir; Cl'nin elektron ilgisi ve elektronegatifliği büyüktür","Na'nın elektron ilgisi Cl'ninkinden büyük olduğu için Na elektronunu kendi üzerinde tutar","Cl'nin iyonlaşma enerjisi Na'nınkinden küçük olduğu için elektronu Cl verir","Na ile Cl aynı periyotta olduğu için elektronlarını eşit olarak paylaşır"],"a":0,
  "e":"Na metaliktir: İE₁'i ve elektronegatifliği küçüktür, elektronunu görece kolay verir. Cl'nin elektron ilgisi bütün elementlerin en büyüğüdür ve elektronegatifliği büyüktür; elektronu alır. Na'nın elektron ilgisi küçüktür (≈ 53); Cl'nin İE₁'i (≈ 1251) Na'nınkinden çok büyüktür; aynı periyotta olmak eşit paylaşım demek değildir (ΔEN = 2,1)."},
 {"s":"<b>Bilgi:</b> Elektron ilgileri: F ≈ 328, Cl ≈ 349 kJ/mol. Elektronegatiflikler: F ≈ 4,0, Cl ≈ 3,0.<br>Flor daha elektronegatif olduğu hâlde elektron ilgisinin klorunkinden küçük olmasının en iyi açıklaması hangisidir?","o":["F atomu çok küçük; gelen elektron 2. katmandaki elektronlarca itilir","F'nin proton sayısı büyük olduğu için çekirdeği gelen elektronu çekmek yerine iter","F⁻ iyonu, Cl⁻ iyonunun aksine soy gaz dizilimine ulaşamaz","F'nin değerlik elektronları Cl'ninkilerden daha dış bir katmandadır"],"a":0,
  "e":"F'nin değerlik katmanı (n = 2) çok küçüktür; buraya giren elektron, dar bir bölgede sıkışmış yedi değerlik elektronunca itilir. Cl'de (n = 3) bu itme daha zayıftır. F'nin proton sayısı (9) Cl'ninkinden (17) küçüktür ve çekirdek elektronu çeker, itmez; F⁻ de [Ne] soy gaz dizilimindedir; F'nin değerlik elektronları daha içteki katmandadır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Yapışmaz tava kaplaması (teflon), uzun karbon zincirlerine bağlı flor atomlarından oluşur. Elektronegatiflikler: H ≈ 2,1; C ≈ 2,5; Cl ≈ 3,0; F ≈ 4,0.<br>C–H, C–Cl ve C–F bağları için aşağıdakilerden hangisi doğrudur?","o":["Ortak elektron çifti en çok C–F bağında C'den uzaklaşıp F'ye kayar","C–H bağında ortak elektron çifti H atomuna daha yakındır","Cl atomu F'den büyük olduğu için kayma en çok C–Cl bağındadır","Üçü de tekli bağ olduğu için elektronlar üçünde de eşit paylaşılır"],"a":0,
  "e":"ΔEN: C–F 1,5; C–Cl 0,5; C–H 0,4. Ortak elektron çifti daha elektronegatif atoma kayar ve kayma ΔEN ile artar; en çok C–F'de. C–H'de C (2,5) H'den (2,1) daha elektronegatiftir; çift C'ye yakındır. Atomun büyük olması daha çok çekmesi demek değildir (Cl 3,0 &lt; F 4,0). Bağın tekli olması eşit paylaşım anlamına gelmez."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Telefonların işlemci çiplerinin temel malzemesi çok saf silisyumdur. 14. grupta C ametal; Si ve Ge yarımetal; Sn ve Pb metaldir. 1. iyonlaşma enerjileri: C ≈ 1086, Si ≈ 787, Ge ≈ 762 kJ/mol.<br>Bu bilgilere göre aşağıdakilerden hangisi doğrudur?","o":["Grupta aşağı inildikçe atomların elektron verme eğilimi ve metalik özellik artar","Grupta aşağı inildikçe elektronegatiflik arttığı için Sn ve Pb metaldir","Si'nin metalik özelliği aynı gruptaki Pb'ninkinden daha belirgindir","Grupta aşağı inildikçe İE₁ arttığı için metalik özellik de artar"],"a":0,
  "e":"İE₁ C → Si → Ge azalır: aşağı indikçe elektron vermek kolaylaşır, metalik özellik artar (ametal → yarımetal → metal). Elektronegatiflik grupta aşağı azalır, artmaz. Pb, Si'nin altında olduğu için daha metaliktir. İE₁ grupta aşağı azalır; artsaydı metalik özellik azalırdı."},
 # --- fen lisesi (3) ---
 {"s":"Aynı periyottaki X, Y ve Z elementlerinin 1. iyonlaşma enerjileri (kJ/mol) ve elektronegatiflikleri:<br>X: 496 ve 0,9 · Y: 1251 ve 3,0 · Z: 1012 ve 2,1<br>Buna göre aşağıdakilerden hangisi doğrudur?","o":["Metalik özelliği en belirgin olan X, atom yarıçapı en küçük olan Y'dir","Atom yarıçapı en büyük olan Y, metalik özelliği en az olan X'tir","İE₁'i en küçük olduğu için elektron ilgisi en büyük olan X'tir","Periyottaki soldan sağa sıralanış Y, Z, X biçimindedir"],"a":0,
  "e":"Elektronegatiflik periyotta sağa istisnasız arttığı için soldan sağa sıra X (0,9), Z (2,1), Y (3,0)'dır (değerler Na, P, Cl'ninkilerdir). En solda olan X en metalik, en sağda olan Y en küçük atomdur (≈ 186, 110, 99 pm). Y en sağda olduğu için en küçük, X en metaliktir; İE₁'i küçük olan elementin elektron ilgisi büyük olmaz (Na ≈ 53, Cl ≈ 349)."},
 {"s":"<b>Bilgi:</b> O(g) + e⁻ → O⁻(g) olayında yaklaşık 141 kJ/mol enerji açığa çıkar. O⁻(g) + e⁻ → O²⁻(g) olayında ise enerji açığa çıkmaz; tersine enerji verilmesi gerekir.<br>İkinci elektronun eklenmesinin enerji gerektirmesinin nedeni hangisidir?","o":["Gelen elektronun eksi yüklü O⁻ iyonu tarafından itilmesi","O⁻ iyonunun soy gaz dizilimine zaten ulaşmış olması","O²⁻ iyonunun O⁻ iyonundan daha küçük olması","İkinci elektronun 2p yerine daha dıştaki 3s orbitaline girmek zorunda olması"],"a":0,
  "e":"O⁻ iyonu eksi yüklüdür; yaklaşan ikinci elektronu iter, bu itmeyi yenmek için enerji gerekir. O⁻ 1s² 2s² 2p⁵ dizilimindedir, soy gaz dizilimine ikinci elektronla (O²⁻, [Ne]) ulaşır. O²⁻ iyonu O⁻'den büyüktür (anyon elektron aldıkça büyür). İkinci elektron 2p orbitaline girer, 3s'e değil."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Brom, deniz suyundaki bromür (Br⁻) iyonlarından elde edilebilir: suya klor gazı verilince Cl₂ + 2Br⁻ → 2Cl⁻ + Br₂ tepkimesi gerçekleşir. Brom ile klorür iyonları arasında (Br₂ + 2Cl⁻) böyle bir tepkime olmaz.<br>Bu farkın en iyi açıklaması hangisidir?","o":["Cl daha küçük ve daha elektronegatif olduğundan elektronu Br'den güçlü çeker","Br atomu Cl atomundan küçük olduğu için elektronu daha güçlü çeker","Cl'nin 1. iyonlaşma enerjisi Br'ninkinden küçük olduğu için Cl elektron verir","Br⁻ iyonu Cl⁻ iyonundan küçük olduğu için elektronunu daha sıkı tutar"],"a":0,
  "e":"Cl, Br'nin bir üst periyodundadır: atomu daha küçük, elektronegatifliği daha büyüktür (3,0 &gt; 2,8; elektron ilgisi de 349 &gt; 325). Bu yüzden Br⁻ iyonunun fazla elektronunu kendine çeker; brom klorür iyonundan elektron alamaz. Br atomu (≈ 114 pm) Cl'den (≈ 99 pm) büyüktür; Cl'nin İE₁'i (≈ 1251) Br'ninkinden (≈ 1140) büyüktür ve tepkimede Cl elektron alır, vermez; Br⁻ (≈ 196 pm) Cl⁻'den (≈ 181 pm) büyüktür."},
 # --- açık uçlu (2) ---
 {"open":True,"s":"Elektronegatiflikler: F ≈ 4,0, Cl ≈ 3,0. Elektron ilgileri: F ≈ 328, Cl ≈ 349 kJ/mol; Ne ve Ar için elektron ilgisi yok, elektronegatiflik değeri verilmez. (a) Elektronegatiflik ile elektron ilgisi arasındaki farkı iki yönden açıkla. (b) F'nin neden en elektronegatif element olduğunu, buna rağmen elektron ilgisinin neden Cl'ninkinden küçük olduğunu açıkla. (c) Ne ve Ar için neden elektronegatiflik değeri verilmediğini ve elektron ilgilerinin neden olmadığını açıkla.","ans":"(a) Elektron ilgisi, tek başına gaz hâlindeki nötr bir atomun bir elektron alırken açığa çıkardığı, ölçülen bir enerjidir (kJ/mol); elektronegatiflik ise bağdaki bir atomun ortak elektron çiftini çekme yeteneğini gösteren birimsiz bir karşılaştırma ölçüsüdür. (b) F 2. periyodun en sağındaki (soy gaz hariç) elementtir: Z<sub>etkin</sub> büyük, atomu çok küçüktür; bağdaki ortak elektronları çekirdeğe çok yakında güçlü çeker → en elektronegatif. Ama atomu çok küçük olduğu için tek bir F atomuna eklenen elektron, dar 2. katmandaki yedi değerlik elektronunca güçlü biçimde itilir; Cl'nin 3. katmanı daha geniştir, itme daha zayıftır → elektron ilgisi Cl &gt; F. (c) Ne ve Ar bileşik oluşturmaz; elektronegatiflik bağdaki atom için tanımlandığından değer verilmez. Katmanları doludur; eklenen elektron yeni ve çok daha dıştaki bir katmana girmek zorundadır, iç elektronlarca neredeyse tamamen perdelenir; enerji açığa çıkmaz, kararlı anyon oluşmaz.","e":"İki fark (enerji / birimsiz karşılaştırma; tek atom / bağdaki atom) + F'nin küçüklüğü ve büyük Z<sub>etkin</sub> + küçük katmanda elektronlar arası itme + soy gazlarda bağ olmaması ve dolu katman beklenir."},
 {"open":True,"s":"1A grubu: Li, Na, K için elektronegatiflik ≈ 1,0 / 0,9 / 0,8 ve İE₁ ≈ 520 / 496 / 419 kJ/mol. 7A grubu: F, Cl, Br, I için elektronegatiflik ≈ 4,0 / 3,0 / 2,8 / 2,5. (a) 1A'da metalik özelliği sırala ve bu sıranın alkali metallerin suyla tepkimesinin Li → K şiddetlenmesiyle (H6) ilişkisini açıkla. (b) 7A'da ametalik özelliği ve etkinliği sırala. (c) Metallerin etkinliği grupta aşağı artarken halojenlerin etkinliği neden aşağı azalır? Tek bir nedenle açıkla.","ans":"(a) Metalik özellik K &gt; Na &gt; Li. Aşağı indikçe İE₁ ve elektronegatiflik azalır, değerlik elektronu daha kolay verilir; alkali metaller suyla tepkimede elektron verdiği için tepkime Li → Na → K şiddetlenir. (b) Ametalik özellik ve etkinlik F &gt; Cl &gt; Br &gt; I; elektronegatiflik aynı sırayla azalır. (c) Ortak neden: grupta aşağı inildikçe katman sayısı ve atom yarıçapı artar, değerlik elektronları ve gelen elektron çekirdekten uzaklaşır, çekim zayıflar. Metaller tepkimede elektron verir; zayıf tutulan elektron kolay verilir → etkinlik artar. Halojenler elektron alır; uzaktaki çekirdek elektronu zayıf çeker → etkinlik azalır.","e":"K &gt; Na &gt; Li ve suyla tepkime ilişkisi + F &gt; Cl &gt; Br &gt; I + tek neden: atom yarıçapı/katman sayısı artar, çekim zayıflar; metal elektron verir (kolaylaşır), ametal elektron alır (zorlaşır) beklenir."}]
assert len(QUIZ_L)==14 and sum(1 for q in QUIZ_L if not q.get('open'))==12 and sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 for q in QUIZ_L+MINI_L if not q.get('open')) and all(len(q['o'])==4 and len(set(q['o']))==4 for q in QUIZ_L+MINI_L if not q.get('open'))
_longest=sum(1 for q in QUIZ_L if not q.get('open') and all(len(q['o'][0])>len(x) for x in q['o'][1:]))
assert _longest<=4,('doğru seçenek en uzun',_longest)
# H9 (iyonik bağ oluşumu, adlandırma) testte yok
assert not any(w in J(QUIZ_L).lower() for w in ['iyonik bağ','iyonik bileşi','adlandır','kristal örgü','kovalent bağ'])
# --- sayısal / olgusal cevapların yeniden hesaplanması ---
assert R['K']>R['Ca'] and IE1['K']<IE1['Ca'] and pos(19)[0]==pos(20)[0] and EN['K']<EN['Ca']                    # MINI 0
assert 17+1==18 and MINI_L[2]['o'][0].endswith('3p⁶') and MINI_L[2]['o'][0].count('⁶')==2                     # MINI 2
_S=3.2/32;assert round(_S*EA['S'])==20 and round(3.2*EA['S'])==640 and QUIZ_L[3]['o'][0].startswith('20 kJ') and QUIZ_L[3]['o'][3].startswith('640')
_q4=['N','O','P','S'];assert max(_q4,key=EN.get)=='O' and min(_q4,key=EN.get)=='P' and QUIZ_L[4]['o'][0]=='O ve P'
assert IE1['Na']<IE1['Cl'] and EA['Cl']>EA['Na'] and EN['Cl']>EN['Na'] and dEN('Na','Cl')==2.1 and pos(11)[0]==pos(17)[0]
assert EA['F']<EA['Cl'] and EN['F']>EN['Cl'] and pos(9)[0]==2 and Z('F')<Z('Cl')
_tf={'C–F':dEN('C','F'),'C–Cl':dEN('C','Cl'),'C–H':dEN('C','H')};assert max(_tf,key=_tf.get)=='C–F' and EN['C']>2.1
assert IE1['C']>IE1['Si']>IE1['Ge'] and EN['C']>EN['Si']
_x={'X':('Na',496,0.9),'Y':('Cl',1251,3.0),'Z':('P',1012,2.1)}
assert all(IE1[s]==ie and EN[s]==en for s,ie,en in _x.values()) and sorted(_x,key=lambda k:_x[k][2])==['X','Z','Y']
assert min(_x,key=lambda k:R[_x[k][0]])=='Y' and max(_x,key=lambda k:metrank(_x[k][0]))=='X' and EA['Cl']>EA['Na']
assert EA['O']==141 and '141' in QUIZ_L[10]['s']
assert EN['Cl']>EN['Br'] and EA['Cl']>EA['Br'] and R['Br']>R['Cl'] and IE1['Cl']>IE1['Br'] and 196>181
assert '328' in QUIZ_L[6]['s'] and '349' in QUIZ_L[6]['s'] and '200' in QUIZ_L[3]['s']
assert [EN[s] for s in ['Li','Na','K']]==[1.0,0.9,0.8] and [IE1[s] for s in ['Li','Na','K']]==[520,496,419]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# =====================================================================
# 4) Simülasyon verileri
# =====================================================================
EAS=['F','Cl','Br','I','O','S','C','Si','P','N','H','Li','Na','K','Be','Mg','Ne','Ar']
assert all(s in EA or s in NOEA for s in EAS)
EA_NOTE={'F':'F (328) &lt; Cl (349): F atomu çok küçük; gelen elektron dar 2. katmandaki elektronlarca itilir.',
 'Cl':'Bütün elementler içinde en büyük elektron ilgisi: 3p⁵ + e⁻ → 3p⁶ (argon dizilimi), atom F kadar sıkışık değil.',
 'Br':'Cl\'nin altında: bir katman fazla, gelen elektron çekirdekten daha uzakta → Cl\'den küçük.',
 'I':'Halojenlerde aşağı doğru azalma: Cl 349 &gt; Br 325 &gt; I 295.',
 'O':'O (141) &lt; S (200): küçük 2. katmanda elektronlar arası itme. İkinci elektronu dene.',
 'S':'S, O\'dan büyük olduğu hâlde elektron ilgisi daha büyük (200 &gt; 141). İkinci elektronu dene.',
 'C':'2p² + e⁻ → 2p³: yarı dolu dizilime ulaşır; N\'den büyük.',
 'Si':'Si (134) &gt; P (72): Si 3p² → 3p³ yarı dolu dizilime ulaşır.',
 'P':'5A düşüşü: 3p³ yarı dolu; gelen elektron eşleşmek zorunda, itilir. Si\'den küçük.',
 'N':'5A: 2p³ yarı dolu ve atom çok küçük; gelen elektron eşleşmek zorunda kalır ve tutulamaz. Kararlı N⁻ yok.',
 'H':'1s¹ + e⁻ → 1s² (helyum dizilimi). Hidrojen elektron alarak H⁻ oluşturabilir.',
 'Li':'1A: 2s¹ + e⁻ → 2s². Küçük bir değer: metaller elektron almaya yatkın değildir.',
 'Na':'Na\'nın elektron ilgisi küçük (53); elektron vermek ise 496 kJ/mol ister. Bileşiklerinde elektron verir (Na⁺).',
 'K':'1A\'da aşağı azalma: Li 60 &gt; Na 53 &gt; K 48.',
 'Be':'2A: 2s² dolu; gelen elektron daha yüksek enerjili 2p\'ye girmek zorunda. Kararlı Be⁻ yok.',
 'Mg':'2A: 3s² dolu; gelen elektron 3p\'ye girmek zorunda. Kararlı Mg⁻ yok.',
 'Ne':'8A: katman dolu; gelen elektron yeni, 3. katmana girmek zorunda ve neredeyse tamamen perdelenir. İE₁ çok büyük ama elektron ilgisi yok.',
 'Ar':'8A: katman dolu (3s² 3p⁶); gelen elektron 4. katmana girmek zorunda. Kararlı Ar⁻ yok.'}
assert set(EA_NOTE)==set(EAS)
PAIRS=[('H','H'),('Cl','Cl'),('C','H'),('H','I'),('C','Cl'),('H','Br'),('N','H'),('H','Cl'),('C','O'),('O','H'),('C','F'),('H','F'),('Al','O'),('Na','Cl'),('Mg','O'),('Ca','O'),('Li','F'),('K','F')]
IR={'Li⁺':76,'Na⁺':102,'K⁺':138,'Mg²⁺':72,'Ca²⁺':100,'Al³⁺':54,'O²⁻':140,'F⁻':133,'Cl⁻':181}   # H7 ile aynı (Shannon, 6 koordinasyon)
ION={'Li':'Li⁺','Na':'Na⁺','K':'K⁺','Mg':'Mg²⁺','Ca':'Ca²⁺','Al':'Al³⁺','O':'O²⁻','F':'F⁻','Cl':'Cl⁻'}
PAIRD=[]
for a,b in PAIRS:
    ea_,eb_=EN[a],EN[b]
    lo,hi=(a,b) if ea_<=eb_ else (b,a)
    d=round(abs(ea_-eb_),1);metal=CLS[lo]=='metal'
    assert (d>=2.0)==metal,(a,b,d)                      # bu listede: metal–ametal ↔ ΔEN ≥ 2; iki ametal ↔ ΔEN < 2
    ra_,rb_=(IR[ION[lo]],IR[ION[hi]]) if metal else (R.get(lo,HR),R.get(hi,HR))
    PAIRD.append({'lab':a+'–'+b,'a':lo,'b':hi,'ea':EN[lo],'eb':EN[hi],'d':d,'m':metal,'ra':ra_,'rb':rb_})
assert [p['d'] for p in PAIRD]==sorted(p['d'] for p in PAIRD)        # düğmeler ΔEN sırasında
assert PAIRD[7]['lab']=='H–Cl'
assert {(p['a'],p['b']):p['d'] for p in PAIRD}[('H','F')]==1.9 and {(p['a'],p['b']):p['d'] for p in PAIRD}[('K','F')]==3.2
TASKS=[(['C','N','O'],'en','max'),(['F','Cl','Br'],'ea','max'),(['Li','Na','K'],'met','max'),(['O','F','Ne'],'en','max'),
       (['O','S','Se'],'en','min'),(['Si','P','S'],'ea','min'),(['Na','Mg','Al'],'met','max'),(['N','P','As'],'met','max')]
TASK_WHY={'O':'Aynı periyotta en sağda: Z<sub>etkin</sub> en büyük, atom en küçük → elektronegatiflik en büyük (3,5).',
 'Cl':'Tuzak: en elektronegatif F, ama en büyük elektron ilgisi Cl\'nin (349 &gt; 328). F çok küçük, gelen elektron itilir.',
 'K':'Aynı grupta en altta: değerlik elektronu en uzakta, en kolay verilir → en metalik.',
 'F':'Ne soy gazdır, elektronegatiflik değeri verilmez; karşılaştırmaya katılmaz. F (4,0) en büyük.',
 'Se':'Grupta aşağı elektronegatiflik azalır: O 3,5 &gt; S 2,5 &gt; Se 2,4.',
 'P':'5A düşüşü: P\'nin 3p³ dizilimi yarı dolu; elektron ilgisi (72) Si\'ninkinden (134) de küçük.',
 'Na':'Aynı periyotta en solda → en metalik. Al\'nin İE₁ istisnası bu sırayı değiştirmez.',
 'As':'Grupta aşağı metalik özellik artar: N, P ametal → As yarımetal.'}
TASKD=[]
for st,k,w in TASKS:
    if k=='met':
        assert w=='max';a=metmax(st)
    else:
        src=EN if k=='en' else {s:EAV(s) for s in st if s in EA or s in NOEA}
        vals={s:src[s] for s in st if s in src}
        assert k!='ea' or len(vals)==3
        a=(max if w=='max' else min)(vals,key=vals.get)
        assert list(vals.values()).count(vals[a])==1
    TASKD.append({'set':st,'k':k,'w':w,'a':a,'why':TASK_WHY[a]})
assert [t['a'] for t in TASKD]==['O','Cl','K','F','Se','P','Na','As']
# Eşleştirme oyunu
PROPT={'en':'En büyük elektronegatiflik','ea':'En büyük elektron ilgisi','met':'En belirgin metalik özellik','noen':'Elektronegatiflik değeri verilmez','noea':'Kararlı −1 yüklü iyon oluşturmaz'}
def solve(k,st):
    if k=='en':
        v={s:EN[s] for s in st if s in EN};a=max(v,key=v.get);assert list(v.values()).count(v[a])==1;return a
    if k=='ea':
        assert all(s in EA or s in NOEA for s in st);a=max(st,key=EAV);assert [EAV(s) for s in st].count(EAV(a))==1;return a
    if k=='met':
        ms=[s for s in st if CLS[s]=='metal'];assert ms;return metmax(ms) if len(ms)>1 else ms[0]
    if k=='noen':
        c=[s for s in st if s not in EN];assert len(c)==1;return c[0]
    if k=='noea':
        c=[s for s in st if s in NOEA];assert len(c)==1;return c[0]
ROUNDS=[(['K','F','Cl','Ne'],['en','ea','met','noen']),(['Na','Mg','O','S'],['en','ea','met','noea']),
        (['Li','C','N','Ar'],['en','ea','met','noen']),(['Na','Si','P','Ar'],['en','ea','met','noen'])]
MGD=[]
for st,ks in ROUNDS:
    ans=[solve(k,st) for k in ks]
    assert sorted(ans)==sorted(st),(st,ans)              # her element tam bir karta eşleşir
    MGD.append({'els':st,'props':[{'k':k,'t':PROPT[k],'a':a} for k,a in zip(ks,ans)]})
assert [[p['a'] for p in r['props']] for r in MGD]==[['F','Cl','K','Ne'],['O','S','Na','Mg'],['N','C','Li','Ar'],['P','Si','Na','Ar']]

# =====================================================================
# 5) Simülasyon kodu
# =====================================================================
SIM=r"""
/* --- yardımcılar --- */
const SUB={'0':'₀','1':'₁','2':'₂','3':'₃','4':'₄','5':'₅','6':'₆','7':'₇','8':'₈','9':'₉'};
const sub=s=>String(s).split('').map(c=>SUB[c]||c).join('');
const tr=(v,d)=>v.toFixed(d).replace('.',',');
const ELS=__ELS__;
const GA=g=>g<=2?g+'A':(g-10)+'A';
const CLN={metal:'metal','yarı':'yarımetal',ametal:'ametal',soy:'soy gaz'};
/* --- Elektron ilgisi enerji basamağı --- */
const EAS=__EAS__,EA_NOTE=__EANOTE__;
const EP2=['Li','Be','B','C','N','O','F','Ne'],EP3=['Na','Mg','Al','Si','P','S','Cl','Ar'];
let EAq={s:'Cl',n:10,sec:false};
function eaBtns(){const box=$('#eaBtns');box.innerHTML='';EAS.forEach(s=>{const b=document.createElement('button');b.className=s===EAq.s?'':'alt';b.textContent=s;b.dataset.s=s;
  b.onclick=()=>{EAq.s=s;if(s!=='O'&&s!=='S')EAq.sec=false;eaBtns();drawEA();};box.appendChild(b);});}
function drawEA(){const s=EAq.s,e=ELS[s];const svg=$('#eaSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),ok=css('--ok'),bad=css('--bad');
  const n=EAq.n/10;$('#eaN').value=EAq.n;$('#eaNo').value=tr(n,1)+' mol';$('#eaSec').className=EAq.sec?'':'alt';
  /* enerji diyagramı */
  const y0=70,sc=0.42,x1=30,x2=270;
  svg.appendChild(el('text',{x:8,y:16,'font-size':'15','font-weight':'700',fill:ink},sub(e.z)+s+' '+e.ad));
  svg.appendChild(el('line',{x1:20,y1:28,x2:20,y2:285,stroke:ink2}));
  svg.appendChild(el('text',{x:24,y:40,'font-size':'10',fill:ink2},'enerji ↑'));
  svg.appendChild(el('line',{x1:x1,y1:y0,x2:x1+110,y2:y0,stroke:nv,'stroke-width':4}));
  svg.appendChild(el('text',{x:x1+55,y:y0-8,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink},s+'(g) + e⁻'));
  let m='';
  if(e.ea){const y1=y0+e.ea*sc;
    svg.appendChild(el('line',{x1:x1+130,y1:y1,x2:x2,y2:y1,stroke:gd,'stroke-width':4}));
    svg.appendChild(el('text',{x:(x1+130+x2)/2,y:y1+18,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink},s+'⁻(g)'));
    svg.appendChild(el('line',{x1:x1+120,y1:y0+4,x2:x1+120,y2:y1-10,stroke:ok,'stroke-width':3}));
    svg.appendChild(el('polygon',{points:(x1+113)+','+(y1-12)+' '+(x1+127)+','+(y1-12)+' '+(x1+120)+','+(y1-1),fill:ok}));
    svg.appendChild(el('text',{x:x1+112,y:(y0+y1)/2,'text-anchor':'end','font-size':'11','font-weight':'700',fill:ok},'açığa çıkar'));
    svg.appendChild(el('text',{x:x1+112,y:(y0+y1)/2+14,'text-anchor':'end','font-size':'11',fill:ok},'≈ '+e.ea+' kJ/mol'));
    if(EAq.sec&&(s==='O'||s==='S')){const y2=y1-70;
      svg.appendChild(el('line',{x1:x2-60,y1:y2,x2:x2+40,y2:y2,stroke:bad,'stroke-width':3,'stroke-dasharray':'6 4'}));
      svg.appendChild(el('text',{x:x2-10,y:y2-8,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:bad},s+'²⁻(g)'));
      svg.appendChild(el('line',{x1:x2-20,y1:y1-4,x2:x2-20,y2:y2+10,stroke:bad,'stroke-width':3}));
      svg.appendChild(el('polygon',{points:(x2-27)+','+(y2+12)+' '+(x2-13)+','+(y2+12)+' '+(x2-20)+','+(y2+1),fill:bad}));
      svg.appendChild(el('text',{x:x2-28,y:(y1+y2)/2-4,'text-anchor':'end','font-size':'11','font-weight':'700',fill:bad},'+ e⁻:'));
      svg.appendChild(el('text',{x:x2-28,y:(y1+y2)/2+10,'text-anchor':'end','font-size':'11','font-weight':'700',fill:bad},'enerji gerekir'));}
  }else{const y1=y0-30;
    svg.appendChild(el('line',{x1:x1+130,y1:y1,x2:x2,y2:y1,stroke:bad,'stroke-width':3,'stroke-dasharray':'6 4'}));
    svg.appendChild(el('text',{x:(x1+130+x2)/2,y:y1-8,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:bad},s+'⁻ kararlı değil'));
    svg.appendChild(el('text',{x:x1,y:y0+40,'font-size':'12','font-weight':'700',fill:bad},'Enerji açığa çıkmaz:'));
    svg.appendChild(el('text',{x:x1,y:y0+58,'font-size':'12',fill:bad},'elektron ilgisi yok'));}
  /* 2. ve 3. periyot grafiği */
  const gx=320,bw=36;
  [[EP2,135,'2. periyot'],[EP3,280,'3. periyot']].forEach(([row,base,t])=>{
    svg.appendChild(el('text',{x:gx,y:base-108,'font-size':'11',fill:ink2},t+' · elektron ilgisi (kJ/mol)'));
    svg.appendChild(el('line',{x1:gx,y1:base,x2:gx+8*bw,y2:base,stroke:ink2}));
    row.forEach((t2,k)=>{const d=ELS[t2],x=gx+k*bw,sel=t2===s;
      if(d.ea){const h=d.ea/349*85;svg.appendChild(el('rect',{x:x+4,y:base-h,width:bw-8,height:h,rx:2,fill:sel?gd:nv,'fill-opacity':sel?.95:.45}));
        svg.appendChild(el('text',{x:x+bw/2,y:base-h-3,'text-anchor':'middle','font-size':'9.5',fill:sel?gd:ink2},String(d.ea)));}
      else svg.appendChild(el('text',{x:x+bw/2,y:base-4,'text-anchor':'middle','font-size':'9.5','font-weight':sel?'700':'400',fill:sel?bad:ink2},'yok'));
      svg.appendChild(el('text',{x:x+bw/2,y:base+13,'text-anchor':'middle','font-size':'11','font-weight':sel?'700':'400',fill:sel?gd:ink},t2));});});
  if(e.ea){m='<b>'+s+'(g) + e⁻ → '+s+'⁻(g) + '+e.ea+' kJ/mol</b> · '+tr(n,1)+' mol '+s+' atomu için '+tr(n*e.ea,1)+' kJ <b>açığa çıkar</b>.';}
  else m='<b>'+s+'</b>: kararlı '+s+'⁻ iyonu oluşmaz; bir elektron eklemek enerji açığa çıkarmaz (elektron ilgisi <b>yok</b>). '+tr(n,1)+' mol için de açığa çıkan enerji yok.';
  m+='<br>'+EA_NOTE[s];
  if(e.en!=null)m+='<br>Karşılaştır: İE₁ ≈ '+e.ie+' kJ/mol (elektron vermek için gereken) · elektronegatiflik ≈ '+tr(e.en,1)+'.';
  else m+='<br>Karşılaştır: İE₁ ≈ '+e.ie+' kJ/mol, elektronegatiflik değeri verilmez.';
  if(EAq.sec)m+=(s==='O'||s==='S')?'<br><b>İkinci elektron:</b> '+s+'⁻(g) + e⁻ → '+s+'²⁻(g) enerji <b>gerektirir</b>: eksi yüklü iyon gelen elektronu iter.':'<br><i>İkinci elektron örneği yalnız O ve S için gösterilir.</i>';
  m+='<span id="eaRes" data-s="'+s+'" data-ea="'+(e.ea||0)+'" data-tot="'+(e.ea?tr(n*e.ea,1):'0')+'"></span>';
  $('#eaOut').innerHTML=m;}
$('#eaN').addEventListener('input',ev=>{EAq.n=+ev.target.value;drawEA();});
$('#eaSec').onclick=()=>{EAq.sec=!EAq.sec;drawEA();};
/* --- Elektron çekişmesi --- */
const PAIRD=__PAIRD__;
let ENq={i:7,all:false};
function enBtns(){const box=$('#enBtns');box.innerHTML='';PAIRD.forEach((p,j)=>{const b=document.createElement('button');b.className=j===ENq.i?'':'alt';b.textContent=p.lab;b.dataset.i=j;
  b.onclick=()=>{ENq.i=j;enBtns();drawEN();};box.appendChild(b);});}
function drawEN(){if(!$('#enBtns').children.length)enBtns();const p=PAIRD[ENq.i];const svg=$('#enSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),ok=css('--ok'),bad=css('--bad');
  $('#enAll').className=ENq.all?'':'alt';
  const xa=190,xb=450,cy=105,ra=Math.max(18,p.ra*0.3),rb=Math.max(18,p.rb*0.3);
  const f=Math.min(p.d/2,1),t=0.5+0.42*f;const xp=xa+(xb-xa)*t;
  svg.appendChild(el('ellipse',{cx:xp,cy,rx:70-25*f,ry:30,fill:'#ea580c','fill-opacity':.12+.1*f}));
  svg.appendChild(el('circle',{cx:xa,cy,r:ra,fill:nv,'fill-opacity':.22,stroke:nv,'stroke-width':2}));
  svg.appendChild(el('circle',{cx:xb,cy,r:rb,fill:gd,'fill-opacity':.22,stroke:gd,'stroke-width':2}));
  svg.appendChild(el('line',{x1:xa,y1:cy,x2:xb,y2:cy,stroke:ln,'stroke-dasharray':'3 4'}));
  svg.appendChild(el('line',{x1:(xa+xb)/2,y1:cy-45,x2:(xa+xb)/2,y2:cy+45,stroke:ink2,'stroke-dasharray':'2 3'}));
  svg.appendChild(el('text',{x:(xa+xb)/2,y:cy-50,'text-anchor':'middle','font-size':'10',fill:ink2},'orta nokta'));
  [-7,7].forEach(dy=>svg.appendChild(el('circle',{cx:xp,cy:cy+dy,r:5.5,fill:'#ea580c',stroke:'#fff','stroke-width':1})));
  svg.appendChild(el('text',{x:xa,y:cy+5,'text-anchor':'middle','font-size':'17','font-weight':'700',fill:ink},p.a));
  svg.appendChild(el('text',{x:xb,y:cy+5,'text-anchor':'middle','font-size':'17','font-weight':'700',fill:ink},p.b));
  const qa=p.d===0?'':(p.m?'+':'δ+'),qb=p.d===0?'':(p.m?'−':'δ−');
  svg.appendChild(el('text',{x:xa,y:cy-ra-8,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:nv},qa));
  svg.appendChild(el('text',{x:xb,y:cy-rb-8,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:bad},qb));
  svg.appendChild(el('text',{x:xa,y:cy+Math.max(ra,rb)+22,'text-anchor':'middle','font-size':'12',fill:ink2},'EN ≈ '+tr(p.ea,1)+(p.m?' · iyon boyutu':'')));
  svg.appendChild(el('text',{x:xb,y:cy+Math.max(ra,rb)+22,'text-anchor':'middle','font-size':'12',fill:ink2},'EN ≈ '+tr(p.eb,1)+(p.m?' · iyon boyutu':'')));
  /* ölçek */
  const sx=40,sw=560,sy=262,X=v=>sx+v/3.5*sw;
  svg.appendChild(el('rect',{x:X(0),y:sy,width:X(2)-X(0),height:14,fill:nv,'fill-opacity':.18}));
  svg.appendChild(el('rect',{x:X(2),y:sy,width:X(3.5)-X(2),height:14,fill:gd,'fill-opacity':.25}));
  for(let v=0;v<=3.5;v+=0.5){svg.appendChild(el('line',{x1:X(v),y1:sy+14,x2:X(v),y2:sy+19,stroke:ink2}));svg.appendChild(el('text',{x:X(v),y:sy+31,'text-anchor':'middle','font-size':'10',fill:ink2},tr(v,1)));}
  svg.appendChild(el('text',{x:X(0),y:sy+47,'font-size':'10.5',fill:ink2},'ΔEN → paylaşım giderek eşitsizleşir'));
  svg.appendChild(el('text',{x:X(3.5),y:sy+47,'text-anchor':'end','font-size':'10.5',fill:ink2},'aktarım baskın (metal–ametal)'));
  const rowEnd=[-99,-99,-99,-99];if(ENq.all)PAIRD.forEach((q,k)=>{let rw=rowEnd.findIndex(x=>X(q.d)-x>34);if(rw<0)rw=3;rowEnd[rw]=X(q.d);const yy=sy-16-rw*11;svg.appendChild(el('line',{x1:X(q.d),y1:yy+4,x2:X(q.d),y2:sy,stroke:ink2,'stroke-opacity':.5}));
      svg.appendChild(el('text',{x:X(q.d),y:yy,'text-anchor':'middle','font-size':'8.5',fill:k===ENq.i?bad:ink2},q.lab));});
  svg.appendChild(el('polygon',{points:X(p.d)+','+(sy-1)+' '+(X(p.d)-7)+','+(sy-12)+' '+(X(p.d)+7)+','+(sy-12),fill:bad}));
  let m='<b>'+p.lab+'</b>: ΔEN = |'+tr(p.eb,1)+' − '+tr(p.ea,1)+'| = <b>'+tr(p.d,1)+'</b>. ';
  if(p.d===0)m+='İki atom aynı elektronegatiflikte: ortak elektron çifti tam ortada, <b>eşit paylaşım</b>. Kısmi yük yok.';
  else if(!p.m)m+='Ortak elektron çifti daha elektronegatif olan <b>'+p.b+'</b> atomuna kayar: '+p.b+' δ−, '+p.a+' δ+. Elektronlar paylaşılır ama <b>eşit paylaşılmaz</b>.';
  else m+=p.a+' bir metal, '+p.b+' bir ametal; fark büyük. Elektron neredeyse tamamen <b>'+p.b+'</b> atomuna geçer: '+p.a+' katyon, '+p.b+' anyon olur. (Ayrıntı: Ünite 2.)';
  m+=' <i>Ön bakış: geçişler keskin bir sınırla ayrılmaz.</i>';
  m+='<span id="enRes" data-p="'+p.lab+'" data-d="'+tr(p.d,1)+'"></span>';
  $('#enOut').innerHTML=m;}
$('#enAll').onclick=()=>{ENq.all=!ENq.all;drawEN();};
/* --- Eğilim okları haritası --- */
const MAPS=__MAPS__,TASKD=__TASKD__;
const HCOL={1:0,2:1,13:2,14:3,15:4,16:5,17:6,18:7};
const MODES={en:'Elektronegatiflik',ea:'Elektron ilgisi',ie:'1. iyonlaşma enerjisi',r:'Atom yarıçapı',met:'Metalik özellik'};
const MBTN={en:'#tmEN',ea:'#tmEA',ie:'#tmIE',r:'#tmR',met:'#tmMet'};
const METV={metal:1,'yarı':.5,ametal:.08};
let TM={mode:'en',sel:[],arr:false,task:-1,ans:''};
const hx=s=>56+HCOL[ELS[s].g]*72,hy=s=>34+(ELS[s].p-1)*46;
function tval(s,k){const e=ELS[s];k=k||TM.mode;if(k==='en')return e.en;if(k==='ea')return e.ea!=null?e.ea:(e.noea?0:null);if(k==='ie')return e.ie;if(k==='r')return e.r;return e.c==='soy'?null:METV[e.c];}
function tlabel(s){const e=ELS[s],k=TM.mode;if(k==='en')return e.en!=null?tr(e.en,1):'—';if(k==='ea')return e.ea!=null?String(e.ea):(e.noea?'yok':'—');if(k==='ie')return String(e.ie);if(k==='r')return e.r?String(e.r):'—';return CLN[e.c];}
function tRange(){const v=MAPS.map(s=>tval(s)).filter(x=>x!=null);return [Math.min(...v),Math.max(...v)];}
function drawTM(){const svg=$('#tmSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),bad=css('--bad');
  for(const k in MBTN)$(MBTN[k]).className=TM.mode===k?'':'alt';$('#tmArr').className=TM.arr?'':'alt';
  $('#tmTask').textContent=TM.task<0?'Görev başlat':'Sonraki görev ('+(TM.task+1)+'/'+TASKD.length+')';
  const base=(TM.mode==='r'||TM.mode==='met')?gd:nv;const [lo,hi]=tRange();
  ['1A','2A','3A','4A','5A','6A','7A','8A'].forEach((t,k)=>svg.appendChild(el('text',{x:56+k*72+34,y:24,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink2},t)));
  for(let p=1;p<=6;p++)svg.appendChild(el('text',{x:30,y:34+(p-1)*46+28,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink2},String(p)));
  svg.appendChild(el('line',{x1:56+2*72-4,y1:30,x2:56+2*72-4,y2:310,stroke:ln,'stroke-dasharray':'3 3'}));
  const tk=TM.task>=0?TASKD[TM.task]:null;
  MAPS.forEach(s=>{const v=tval(s),x=hx(s),y=hy(s);const t=v==null?0:(TM.mode==='met'?v:(v-lo)/(hi-lo));const sel=TM.sel.includes(s);const inT=tk&&tk.set.includes(s);
    const r=el('rect',{x:x+1,y:y+1,width:68,height:42,rx:5,fill:v==null?ln:base,'fill-opacity':v==null?.35:(.12+.8*t),stroke:sel?ink:(inT?bad:ln),'stroke-width':sel?3:(inT?3:1),style:'cursor:pointer'});
    r.addEventListener('click',()=>tmClick(s));svg.appendChild(r);
    const dark=v!=null&&t>.55;
    svg.appendChild(el('text',{x:x+35,y:y+19,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:dark?'#fff':ink,'pointer-events':'none'},s));
    svg.appendChild(el('text',{x:x+35,y:y+35,'text-anchor':'middle','font-size':'10.5',fill:dark?'#fff':ink2,'pointer-events':'none'},tlabel(s)));});
  const leg={en:'Elektronegatiflik (Pauling, birimsiz) · soy gazlara değer verilmez',ea:'Elektron ilgisi, kJ/mol (açığa çıkan) · yok: kararlı X⁻ yok · —: verilmedi',ie:'1. iyonlaşma enerjisi, kJ/mol',r:'Atom yarıçapı, pm (soy gazlar ve H bu ölçekte yok)',met:'Koyu: metal · orta: yarımetal · açık: ametal · gri: soy gaz'}[TM.mode];
  svg.appendChild(el('text',{x:56+2*72,y:330,'font-size':'10.5',fill:ink2},leg+' · değerler yaklaşık'));
  svg.appendChild(el('text',{x:56+2*72-8,y:316,'text-anchor':'end','font-size':'10',fill:ink2},'↔ d bloğu'));
  if(TM.arr){const mk=(x1,y1,x2,y2,t,tx,ty)=>{svg.appendChild(el('line',{x1,y1,x2,y2,stroke:bad,'stroke-width':4,'stroke-opacity':.8}));
      const a=Math.atan2(y2-y1,x2-x1),c=Math.cos(a),sn=Math.sin(a);svg.appendChild(el('polygon',{points:[x2+','+y2,(x2-14*c+7*sn)+','+(y2-14*sn-7*c),(x2-14*c-7*sn)+','+(y2-14*sn+7*c)].join(' '),fill:bad}));
      svg.appendChild(el('text',{x:tx,y:ty,'font-size':'12','font-weight':'700',fill:bad},t));};
    const up={en:'artar',ea:'genel artar',ie:'artar'}[TM.mode];
    if(up){mk(215,298,465,298,'periyotta sağa: '+up+' →',220,288);mk(478,306,478,228,'grupta yukarı: '+up+' ↑',230,250);}
    else if(TM.mode==='r'){mk(465,298,215,298,'← periyotta sola: yarıçap büyür',220,288);mk(478,228,478,306,'grupta aşağı: büyür ↓',230,250);}
    else{mk(465,298,215,298,'← periyotta sola: metalik artar',220,288);mk(478,228,478,306,'grupta aşağı: artar ↓',230,250);}}
  tmText();}
function tmWhy(a,b){const A=ELS[a],B=ELS[b],k=TM.mode;
  if(k==='en'&&(A.en==null||B.en==null))return 'Soy gazlara elektronegatiflik değeri verilmez (He, Ne, Ar bileşik oluşturmaz); '+(A.en==null?a:b)+' karşılaştırmaya katılmaz.';
  if(k==='r'&&(A.r==null||B.r==null))return 'Soy gazların (ve H\'nin) yarıçapı bu ölçekte karşılaştırılmaz.';
  if(k==='ea'){const un=[a,b].filter(s=>ELS[s].ea==null&&!ELS[s].noea);if(un.length)return un.join(', ')+' için elektron ilgisi bu pakette verilmedi; başka bir element seç.';
    const no=[a,b].filter(s=>ELS[s].noea);if(no.length){const s=no[0],g=ELS[s].g;return '<b>'+no.join(' ve ')+'</b>: elektron ilgisi yok (kararlı −1 yüklü iyon oluşmaz). '+(g===2?'2A: ns² dolu, gelen elektron np\'ye girmek zorunda.':g===15?'5A: np³ yarı dolu ve atom küçük; gelen elektron eşleşmek zorunda.':'8A: katman dolu, gelen elektron yeni bir katmana girmek zorunda.');}}
  if(k==='met'){const ca=A.c,cb=B.c;let m='Metalik özellik: '+a+' '+CLN[ca]+', '+b+' '+CLN[cb]+'. ';
    if(ca==='soy'||cb==='soy')return m+'Soy gazlar ayrı bir sınıftır.';
    const more=(A.p===B.p)?(A.g<B.g?a:b):(A.g===B.g?(A.p>B.p?a:b):null);
    if(more)return m+'<b>'+more+'</b> daha metaliktir: '+(A.p===B.p?'aynı periyotta daha solda.':'aynı grupta daha aşağıda.');
    return m+'Ne aynı grup ne aynı periyot: genel eğilim sol alta doğru artar; sınıflara bak.';}
  const va=tval(a),vb=tval(b),nm={en:'Elektronegatiflik',ea:'Elektron ilgisi',ie:'İE₁',r:'Yarıçap'}[k],un={en:'',ea:' kJ/mol',ie:' kJ/mol',r:' pm'}[k];
  const f=v=>k==='en'?tr(v,1):String(v);
  let m=nm+': '+a+' '+f(va)+un+' · '+b+' '+f(vb)+un+' → ';
  if(va===vb)return m+'<b>bu ölçekte eşit</b>. '+(A.p!==B.p&&A.g!==B.g?'Çapraz konumda iki eğilim birbirini dengeleyebilir.':'Grupta aşağı azalma her adımda görülmeyebilir.');
  const big=va>vb?a:b,small=va>vb?b:a;m+='<b>'+big+'</b> daha büyük. ';
  const exp={en:true,ea:true,ie:true,r:false}[k];   /* exp: sağa/yukarı artan özellik */
  if(A.g===B.g){const up=A.p<B.p?a:b;const normal=exp?big===up:big!==up;
    if(normal)m+=exp?'Aynı grup: '+up+' daha yukarıda, elektron çekirdeğe daha yakın.':'Aynı grup: aşağıdaki atomda katman sayısı fazla.';
    else if(k==='ea'&&(up==='F'||up==='O'))m+='<span style="color:var(--bad)">İstisna:</span> '+up+' atomu çok küçük; gelen elektron 2. katmandaki elektronlarca itilir.';
    else m+='<span style="color:var(--bad)">Beklenenin tersi:</span> araya giren 3d¹⁰ elektronları çekirdek yükünü iyi perdelemez (Ga).';}
  else if(A.p===B.p){const rt=A.g>B.g?a:b;const normal=exp?big===rt:big!==rt;
    if(normal)m+='Aynı periyot: '+rt+' daha sağda, Z<sub>etkin</sub> büyük, atom küçük.';
    else{const gl=Math.min(A.g,B.g),gr=Math.max(A.g,B.g);
      if(k==='ea'&&gr===15)m+='<span style="color:var(--bad)">İstisna (5A):</span> np³ yarı dolu; gelen elektron eşleşmek zorunda kalır.';
      else if(k==='ie'&&gl===2&&gr===13)m+='<span style="color:var(--bad)">İstisna (2A-3A):</span> np¹ elektronu kolay kopar.';
      else if(k==='ie'&&gl===15&&gr===16)m+='<span style="color:var(--bad)">İstisna (5A-6A):</span> np⁴\'teki eşleşmiş elektron kolay kopar.';
      else m+='Aradaki istisna basamakları genel eğilimi tersine çevirdi; değerlere bak.';}}
  else m+='Ne aynı grup ne aynı periyot: kesin karşılaştırma için değerleri kullan.';
  return m;}
function tmText(){let m='';const tk=TM.task>=0?TASKD[TM.task]:null;
  if(tk){m='<b>Görev '+(TM.task+1)+':</b> '+tk.set.join(', ')+' arasından '+(tk.k==='met'?'metalik özelliği en belirgin':MODES[tk.k].toLowerCase()+'i en '+(tk.w==='max'?'büyük':'küçük'))+' olanı haritada seç (kırmızı çerçeveli).';
    if(TM.ans){m+='<br>'+(TM.ans===tk.a?'✔ <b>Doğru: '+tk.a+'.</b> ':'✘ Seçtiğin '+TM.ans+'; doğrusu <b>'+tk.a+'</b>. ')+tk.why;}
    if(tk.k!==TM.mode)m+='<br><i>İpucu: haritayı '+MODES[tk.k].toLowerCase()+' moduna alabilirsin.</i>';}
  else if(TM.sel.length===1){const s=TM.sel[0],e=ELS[s];m='<b>'+sub(e.z)+s+' '+e.ad+'</b> · '+e.p+'. periyot, '+GA(e.g)+' · '+CLN[e.c]+' · elektronegatiflik '+(e.en!=null?'≈ '+tr(e.en,1):'verilmez')+' · elektron ilgisi '+(e.ea!=null?'≈ '+e.ea+' kJ/mol':(e.noea?'yok':'verilmedi'))+' · İE₁ ≈ '+e.ie+' kJ/mol · yarıçap '+(e.r?'≈ '+e.r+' pm':'—')+'<br>Karşılaştırmak için ikinci bir hücreye dokun.';}
  else if(TM.sel.length===2)m=tmWhy(TM.sel[0],TM.sel[1]);
  else m='Bir hücreye dokun.';
  m+='<span id="tmRes" data-mode="'+TM.mode+'" data-sel="'+TM.sel.join(',')+'" data-ans="'+TM.ans+'" data-task="'+TM.task+'"></span>';
  $('#tmOut').innerHTML=m;}
function tmClick(s){const tk=TM.task>=0?TASKD[TM.task]:null;
  if(tk&&tk.set.includes(s)){TM.ans=s;drawTM();return;}
  if(tk){TM.task=-1;TM.ans='';}
  if(TM.sel.length>=2)TM.sel=[];TM.sel.push(s);if(TM.sel.length===2&&TM.sel[0]===TM.sel[1])TM.sel.pop();drawTM();}
for(const k in MBTN)$(MBTN[k]).onclick=()=>{TM.mode=k;drawTM();};
$('#tmArr').onclick=()=>{TM.arr=!TM.arr;drawTM();};
$('#tmTask').onclick=()=>{TM.task=(TM.task+1)%TASKD.length;TM.ans='';TM.sel=[];drawTM();};
$('#tmClr').onclick=()=>{TM.sel=[];TM.task=-1;TM.ans='';drawTM();};
/* --- Özellik eşleştirme oyunu --- */
const MGD=__MGD__;
let MG={r:0,p:-1,done:[],miss:0,msg:''};
function mgVal(k,s){const e=ELS[s];if(k==='en'||k==='noen')return s+' '+(e.en!=null?tr(e.en,1):'— (verilmez)');if(k==='ea'||k==='noea')return s+' '+(e.ea!=null?e.ea:'yok');return s+' '+CLN[e.c]+' ('+e.p+'. periyot, '+GA(e.g)+')';}
function drawMG(){const R=MGD[MG.r];const pb=$('#mgProps'),eb=$('#mgEls');pb.innerHTML='<span style="font-size:14px">Özellik:</span>';eb.innerHTML='<span style="font-size:14px">Element:</span>';
  R.props.forEach((p,j)=>{const b=document.createElement('button');const ok=MG.done.includes(j);b.className=(j===MG.p)?'':'alt';b.textContent=(ok?'✔ ':'')+p.t+(ok?' → '+p.a:'');b.dataset.p=j;b.disabled=ok;
    b.onclick=()=>{MG.p=j;MG.msg='Kart seçildi: <b>'+p.t+'</b>. Şimdi bir elemente dokun.';drawMG();};pb.appendChild(b);});
  const used=MG.done.map(j=>R.props[j].a);
  R.els.forEach(s=>{const b=document.createElement('button');b.className='alt';b.textContent=sub(ELS[s].z)+s;b.dataset.s=s;b.disabled=used.includes(s);b.onclick=()=>mgPick(s);eb.appendChild(b);});
  let m='<b>Tur '+(MG.r+1)+'/'+MGD.length+'</b> · eşleşen: '+MG.done.length+'/4 · yanlış deneme: '+MG.miss;
  if(MG.msg)m+='<br>'+MG.msg;
  if(MG.done.length===4)m+='<br>🎉 <b>Tur tamamlandı.</b> '+(MG.miss?MG.miss+' yanlış denemeyle.':'Hiç yanlış yapmadan!')+' "Sonraki tur" ile devam et.';
  m+='<span id="mgRes" data-r="'+MG.r+'" data-done="'+MG.done.length+'" data-miss="'+MG.miss+'"></span>';
  $('#mgOut').innerHTML=m;}
function mgPick(s){const R=MGD[MG.r];if(MG.p<0){MG.msg='Önce bir özellik kartı seç.';drawMG();return;}
  const p=R.props[MG.p];
  if(s===p.a){MG.done.push(MG.p);MG.msg='✔ <b>'+p.t+' → '+s+'</b>. Değerler: '+R.els.map(x=>mgVal(p.k,x)).join(' · ')+'.';MG.p=-1;}
  else{MG.miss++;let why='';
    if(p.k==='noen')why=ELS[s].en!=null?s+' bağ yapar; elektronegatifliği ≈ '+tr(ELS[s].en,1)+'. Değeri verilmeyen, bileşik oluşturmayan soy gazdır.':'';
    else if(p.k==='noea')why=s+(ELS[s].ea!=null?' elektron alırken ≈ '+ELS[s].ea+' kJ/mol açığa çıkarır.':' için de elektron ilgisi yok.')+' 2A\'nın dolu ns² dizilimine bak.';
    else if(p.k==='met')why='Metalik özellik sol alta doğru artar. '+R.els.map(x=>mgVal('met',x)).join(' · ')+'.';
    else if(p.k==='ea')why='Elektron ilgileri: '+R.els.map(x=>mgVal('ea',x)).join(' · ')+' kJ/mol. '+(s==='F'||s==='O'?'Tuzak: en elektronegatif olan, en büyük elektron ilgisine sahip olmayabilir.':'');
    else why='Elektronegatiflikler: '+R.els.map(x=>mgVal('en',x)).join(' · ')+'. '+(ELS[s].en==null?'Soy gazlar karşılaştırmaya katılmaz.':'');
    MG.msg='✘ <b>'+s+'</b> "'+p.t+'" kartına uymuyor. '+why;}
  drawMG();}
$('#mgNext').onclick=()=>{MG={r:(MG.r+1)%MGD.length,p:-1,done:[],miss:0,msg:''};drawMG();};
$('#mgReset').onclick=()=>{MG={r:MG.r,p:-1,done:[],miss:0,msg:''};drawMG();};
"""
SIM=(SIM.replace('__ELS__',J(ELS)).replace('__EAS__',J(EAS)).replace('__EANOTE__',J(EA_NOTE)).replace('__PAIRD__',J(PAIRD))
     .replace('__MAPS__',J(MAPS)).replace('__TASKD__',J(TASKD)).replace('__MGD__',J(MGD)))
assert '__' not in SIM.replace('__proto__','')

build({'TITLE':'Kimya 9 · Hafta 8 · Periyodik Özellikler II: Elektron İlgisi, Elektronegatiflik, Metalik Özellik','CRUMB':'Kimya · Ünite 1 Etkileşim · Atomdan Periyodik Tabloya · Hafta 8','SUBTITLE':'Elektron ilgisi ve işaret kuralı, elektronegatiflik ve bağa etkisi (ön bakış), metalik özellik; bütün periyodik eğilimler bir arada','PALETTE':PALETTES['kim'],'FOOT':'Fen Lisesi 9 · Kimya · Ünite 1 · Hafta 8','KEY':'ah9-kim-h08','PACKAGE':'Kimya 9 · Ünite 1 · Hafta 8 · Periyodik özellikler II: elektron ilgisi, elektronegatiflik, metalik özellik','PAKET':'kim-h08','HAFTA':'8','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'eaBtns();drawEA();enBtns();drawEN();drawTM();drawMG();'},'kim-h08.html')
import sys
if len(sys.argv)>1:open(sys.argv[1],'w').write(J({'tasks':TASKD,'mg':MGD,'pairs':PAIRD,'eas':EAS}))   # isteğe bağlı: QA için veri dışa aktar
print('doğru seçenek en uzun:',_longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'),'· EN istisnası:',EN_EXC)
