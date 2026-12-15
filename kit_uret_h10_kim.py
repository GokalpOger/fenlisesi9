import json, re, html as _html
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
c1=lambda v:f'{v:.1f}'.replace('.',',')
c2=lambda v:f'{v:.2f}'.replace('.',',')

# =====================================================================
# 1) Veri ve programatik doğrulama  (KİM.9.1.8, KİM.9.1.4)
#    Kovalent yarıçap (pm): Cordero ve ark., "Covalent radii revisited", Dalton Trans. 2008.
#      Tek tür veri: bütün elementlerde kovalent yarıçap (C için sp³). Soy gazlar karşılaştırmaya katılmaz.
#    1. ve ardışık iyonlaşma enerjileri (kJ/mol): NIST/CRC, tam sayıya yuvarlatılmış (H7 ile aynı).
#    Elektronegatiflik: Pauling ölçeği, güncel iki ondalıklı değerler (Allred 1961 güncellemesi).
#      Soy gazlara değer verilmez (tanımsız).
#    İyon yarıçapı (pm): Shannon, 6 koordinasyon (H7 ile aynı; Al³⁺ 53,5 → 54).
#    Program dışı: elektron ilgisi, metalik özellik (yalnız t2'de tek cümleyle anılır).
# =====================================================================
SYM20='H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca'.split()
Z=lambda s:SYM20.index(s)+1
ADI={'H':'Hidrojen','He':'Helyum','Li':'Lityum','Be':'Berilyum','B':'Bor','C':'Karbon','N':'Azot','O':'Oksijen','F':'Flor','Ne':'Neon',
     'Na':'Sodyum','Mg':'Magnezyum','Al':'Alüminyum','Si':'Silisyum','P':'Fosfor','S':'Kükürt','Cl':'Klor','Ar':'Argon','K':'Potasyum','Ca':'Kalsiyum'}
NOBLE=[0,2,10,18,36]
def pos(z):
    P=next(p for p in range(1,5) if z<=NOBLE[p]);i=z-NOBLE[P-1]
    if P==1:return P,(1 if i==1 else 18)
    if i<=2:return P,i
    return P,i+10
assert pos(1)==(1,1) and pos(2)==(1,18) and pos(5)==(2,13) and pos(10)==(2,18) and pos(13)==(3,13) and pos(17)==(3,17) and pos(19)==(4,1) and pos(20)==(4,2)
VAL=lambda g:g if g<=2 else g-10
NOBLES=[s for s in SYM20 if pos(Z(s))[1]==18]
assert NOBLES==['He','Ne','Ar']
RCOV={'H':31,'Li':128,'Be':96,'B':84,'C':76,'N':71,'O':66,'F':57,'Na':166,'Mg':141,'Al':121,'Si':111,'P':107,'S':105,'Cl':102,'K':203,'Ca':176}
IE1={'H':1312,'He':2372,'Li':520,'Be':899,'B':801,'C':1086,'N':1402,'O':1314,'F':1681,'Ne':2081,
     'Na':496,'Mg':738,'Al':578,'Si':787,'P':1012,'S':1000,'Cl':1251,'Ar':1521,'K':419,'Ca':590}
EN={'H':2.20,'Li':0.98,'Be':1.57,'B':2.04,'C':2.55,'N':3.04,'O':3.44,'F':3.98,'Na':0.93,'Mg':1.31,'Al':1.61,'Si':1.90,'P':2.19,'S':2.58,'Cl':3.16,'K':0.82,'Ca':1.00}
IR={'Li⁺':76,'Na⁺':102,'K⁺':138,'Mg²⁺':72,'Ca²⁺':100,'Al³⁺':54,'O²⁻':140,'S²⁻':184,'F⁻':133,'Cl⁻':181}
SUCC={'Li':[520,7298,11815],'Be':[899,1757,14849,21007],'B':[801,2427,3660,25026],'C':[1086,2353,4621,6223,37831],
      'Na':[496,4562,6910,9543],'Mg':[738,1451,7733,10543],'Al':[578,1817,2745,11577],'Si':[787,1577,3232,4356,16091],
      'K':[419,3052,4420],'Ca':[590,1145,4912,6491]}
R7={'Na':186}                                   # H7'de kullanılan metalik yarıçap (yalnız "aynı tür veri" notunda)
EN8={'F':4.0,'O':3.5,'N':3.0,'Cl':3.0}          # H8'deki yuvarlatılmış değerler (yalnız t2 notunda)
MM={'Li':6.94,'Na':22.99,'K':39.10}
assert set(IE1)==set(SYM20) and set(RCOV)==set(SYM20)-set(NOBLES) and set(EN)==set(SYM20)-set(NOBLES)
assert all(SUCC[s][0]==IE1[s] for s in SUCC) and all(all(a<b for a,b in zip(v,v[1:])) for v in SUCC.values())
assert all(round(EN8[s])==round(EN[s]) or abs(EN8[s]-EN[s])<0.2 for s in EN8)
# --- elektron dizilimi (Z ≤ 20) ve küresel simetri ---
ORB=[('1s',2),('2s',2),('2p',6),('3s',2),('3p',6),('4s',2)]
SUPD=str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')
def cfg(z):
    out=[];r=z
    for o,c in ORB:
        if r<=0:break
        k=min(c,r);out.append((o,k));r-=k
    return out
cstr=lambda z:' '.join(o+str(k).translate(SUPD) for o,k in cfg(z))
def ksym(z):
    o,k=cfg(z)[-1];return (o[-1]=='s' and k in (1,2)) or (o[-1]=='p' and k in (3,6))
assert cstr(5)=='1s² 2s² 2p¹' and cstr(20)=='1s² 2s² 2p⁶ 3s² 3p⁶ 4s²' and ksym(4) and not ksym(5) and ksym(7) and not ksym(8) and ksym(10)
PER={p:[s for s in SYM20 if pos(Z(s))[0]==p] for p in range(1,5)}
GRP={}
for s in SYM20: GRP.setdefault(pos(Z(s))[1],[]).append(s)
# --- yarıçap: periyotta sağa küçülür, grupta aşağı büyür (istisnasız, soy gazlar hariç) ---
for p,row in PER.items():
    r=[s for s in row if s in RCOV];assert all(RCOV[a]>RCOV[b] for a,b in zip(r,r[1:])),p
for g,col in GRP.items():
    c=[s for s in col if s in RCOV];assert all(RCOV[a]<RCOV[b] for a,b in zip(c,c[1:])),g
assert max(RCOV,key=RCOV.get)=='K' and min(RCOV,key=RCOV.get)=='H' and min((s for s in RCOV if s!='H'),key=RCOV.get)=='F'
# --- elektronegatiflik: periyotta sağa artar, grupta aşağı azalır (istisnasız) ---
for p,row in PER.items():
    r=[s for s in row if s in EN];assert all(EN[a]<EN[b] for a,b in zip(r,r[1:])),p
for g,col in GRP.items():
    c=[s for s in col if s in EN];assert all(EN[a]>EN[b] for a,b in zip(c,c[1:])),g
assert max(EN,key=EN.get)=='F' and min(EN,key=EN.get)=='K' and EN['O']>EN['Cl']>EN['N']>EN['S']>EN['C'] and EN['H']>EN['P']
assert abs(EN['C']-EN['S'])<0.05 and abs(EN['H']-EN['P'])<0.05 and EN8['N']==EN8['Cl'] and EN['Cl']>EN['N']
# --- iyonlaşma enerjisi: grupta aşağı azalır; periyotta tek düzensizlikler 2A>3A, 5A>6A ---
for g,col in GRP.items(): assert all(IE1[a]>IE1[b] for a,b in zip(col,col[1:])),g
EXC=set()
for p,row in PER.items():
    for i,a in enumerate(row):
        for b in row[i+1:]:
            if not IE1[a]<IE1[b]: EXC.add((a,b))
assert EXC=={('Be','B'),('N','O'),('Mg','Al'),('P','S')},EXC
assert all(pos(Z(a))[1]==2 and pos(Z(b))[1]==13 or pos(Z(a))[1]==15 and pos(Z(b))[1]==16 for a,b in EXC)
assert all(ksym(Z(a)) and not ksym(Z(b)) for a,b in EXC)
assert max(IE1,key=IE1.get)=='He' and min(IE1,key=IE1.get)=='K'
# --- ters ilişki: aynı periyot/grupta yarıçap küçüldükçe EN büyür ---
for row in list(PER.values())+list(GRP.values()):
    r=[s for s in row if s in RCOV]
    for a in r:
        for b in r:
            if RCOV[a]<RCOV[b]: assert EN[a]>EN[b]
# --- ardışık İE: en büyük oran değerlik elektronunda ---
JUMP={}
for s,v in SUCC.items():
    rat=[b/a for a,b in zip(v,v[1:])];j=rat.index(max(rat))+1;JUMP[s]=j
    assert j==VAL(pos(Z(s))[1]),(s,j)
ION={'Li':'Li⁺','Na':'Na⁺','K':'K⁺','Be':'Be²⁺','Mg':'Mg²⁺','Ca':'Ca²⁺','B':'B³⁺','Al':'Al³⁺','C':None,'Si':None}
# --- izoelektronik diziler ---
ISO10=[('O²⁻',8),('F⁻',9),('Na⁺',11),('Mg²⁺',12),('Al³⁺',13)]
ISO18=[('S²⁻',16),('Cl⁻',17),('K⁺',19),('Ca²⁺',20)]
qch=lambda n:{'⁺':1,'²⁺':2,'³⁺':3,'⁻':-1,'²⁻':-2}[re.sub(r'^[A-Z][a-z]?','',n)]
for ser,ne in ((ISO10,10),(ISO18,18)):
    assert all(p-qch(n)==ne for n,p in ser)
    assert all(IR[a]>IR[b] for (a,_),(b,_) in zip(ser,ser[1:]))                   # proton arttıkça küçülür
MIX=['Cl⁻','K⁺','F⁻','Na⁺'];assert sorted(MIX,key=lambda n:-IR[n])==['Cl⁻','K⁺','F⁻','Na⁺']
assert IR['O²⁻']/IR['Al³⁺']>2.5 and IR['F⁻']>IR['Na⁺'] and IR['Li⁺']<IR['K⁺']

# --- metinde kullanılan hesaplanmış değerler ---
DENv=lambda a,b:round(abs(EN[a]-EN[b]),2)
assert DENv('O','H')==1.24 and DENv('C','H')==0.35 and DENv('Cl','H')==0.96 and DENv('Cl','Na')==2.23
V={'li_g':f'{1/MM["Li"]:.3f}'.replace('.',','),'na_g':f'{1/MM["Na"]:.4f}'.replace('.',','),'k_g':f'{1/MM["K"]:.4f}'.replace('.',','),
   'li_na':c1(MM['Na']/MM['Li']),'li_k':c1(MM['K']/MM['Li']),
   'oh_ch':c1(DENv('O','H')/DENv('C','H')),'cl_na':c1(IE1['Cl']/IE1['Na']),'o_al':c1(IR['O²⁻']/IR['Al³⁺']),
   'mg2':str(sum(SUCC['Mg'][:2])),'al3':str(sum(SUCC['Al'][:3])),
   'bebd':str(IE1['Be']-IE1['B']),'mgal':str(IE1['Mg']-IE1['Al']),'nod':str(IE1['N']-IE1['O']),'psd':str(IE1['P']-IE1['S'])}
assert V=={'li_g':'0,144','na_g':'0,0435','k_g':'0,0256','li_na':'3,3','li_k':'5,6','oh_ch':'3,5','cl_na':'2,5','o_al':'2,6',
           'mg2':'2189','al3':'5140','bebd':'98','mgal':'160','nod':'88','psd':'12'},V
assert IE1['Li']*2<IE1['C'] and IE1['F']>1500 and IE1['Ne']>1500

def tok(m):
    a=m.group(1).split(':');k=a[0]
    if k=='EN':return c2(EN[a[1]])
    if k=='EN8':return c1(EN8[a[1]])
    if k=='IE':return str(IE1[a[1]])
    if k=='R':return str(RCOV[a[1]])
    if k=='R7':return str(R7[a[1]])
    if k=='IR':return str(IR[a[1]])
    if k=='S':return str(SUCC[a[1]][int(a[2])-1])
    if k=='RAT':n=int(a[2]);return c1(SUCC[a[1]][n]/SUCC[a[1]][n-1])      # İE(n+1) / İE(n)
    if k=='DEN':return c2(DENv(a[1],a[2]))
    if k=='MM':return c2(MM[a[1]])
    if k=='V':return V[a[1]]
    raise KeyError(k)
TK=lambda s:re.sub(r'«([^»]+)»',tok,s)
def TKall(x):
    if isinstance(x,str):return TK(x)
    if isinstance(x,list):return [TKall(i) for i in x]
    if isinstance(x,dict):return {k:TKall(v) for k,v in x.items()}
    return x
assert TK('«RAT:Mg:2»')=='5,3' and TK('«RAT:Al:3»')=='4,2' and TK('«RAT:Na:1»')=='9,2' and TK('«RAT:Mg:1»')=='2,0' and TK('«RAT:Al:1»')=='3,1' and TK('«RAT:Al:2»')=='1,5'
assert TK('«RAT:Ca:2»')=='4,3' and TK('«RAT:Li:1»')=='14,0'

# --- tablolar (veriden üretilir) ---
GN=['1A','2A','3A','4A','5A','6A','7A','8A'];GCOL=[1,2,13,14,15,16,17,18]
def grid(src,f,title):
    h='<table>\n    <tr><th>'+title+'</th>'+''.join(f'<th>{g}</th>' for g in GN)+'</tr>\n'
    for p in range(1,5):
        h+=f'    <tr><td>{p}. periyot</td>'
        for g in GCOL:
            s=next((t for t in PER[p] if pos(Z(t))[1]==g),None)
            h+='<td></td>' if s is None else f'<td>{s} {f(src[s]) if s in src else "—"}</td>'
        h+='</tr>\n'
    return h+'  </table>'
TBL_R=grid(RCOV,str,'Kovalent yarıçap (pm)')
TBL_IE=grid(IE1,str,'İE₁ (kJ/mol)')
TBL_EN=grid(EN,c2,'Elektronegatiflik')
def isorow(ser,ne):
    return f'    <tr><td>{ne} elektronlu</td>'+''.join(f'<td>{n}<br>{p} p⁺ · ≈ {IR[n]} pm</td>' for n,p in ser)+('<td></td>' if len(ser)<5 else '')+'</tr>\n'
TBL_ISO='<table>\n    <tr><th>Dizi</th><th colspan="5">Tanecik · proton sayısı · iyon yarıçapı (büyükten küçüğe)</th></tr>\n'+isorow(ISO10,10)+isorow(ISO18,18)+'  </table>'
def succrow(s):
    v=SUCC[s];j=JUMP[s];n=4
    cells=''.join(f'<td>{v[i]}</td>' if i<len(v) and i<=j else '<td></td>' for i in range(n))
    return f'    <tr><td>{s}</td>{cells}<td>İE{str(j).translate(str.maketrans("0123456789","₀₁₂₃₄₅₆₇₈₉"))} → İE{str(j+1).translate(str.maketrans("0123456789","₀₁₂₃₄₅₆₇₈₉"))}: ×{c1(v[j]/v[j-1])}</td><td>{j}</td><td>{GN[j-1]}</td><td>{ION[s]}</td></tr>\n'
TBL_SUCC='<table>\n    <tr><th>Element</th><th>İE₁</th><th>İE₂</th><th>İE₃</th><th>İE₄</th><th>Büyük sıçrama</th><th>Değerlik e⁻</th><th>Grup</th><th>Kararlı iyon</th></tr>\n'+''.join(succrow(s) for s in ['Na','Mg','Al'])+'  </table>'
assert '×9,2' in TBL_SUCC and '×5,3' in TBL_SUCC and '×4,2' in TBL_SUCC and '11577' in TBL_SUCC and '9543' not in TBL_SUCC

# =====================================================================
# 2) Sekmeler
# =====================================================================
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Aynı 10 elektron, beş farklı boyut: periyodik özellikleri ne belirler?</h1>
  <p class="lead">O²⁻, F⁻, Na⁺, Mg²⁺ ve Al³⁺ taneciklerinin hepsinde tam 10 elektron var; hepsi neonla izoelektronik. Ama O²⁻ iyonunun yarıçapı (≈ «IR:O²⁻» pm) Al³⁺ iyonununkinin (≈ «IR:Al³⁺» pm) yaklaşık «V:o_al» katı. Elektron sayısı aynıysa boyutu ne değiştiriyor? Aynı soru periyodik tablonun her yerinde karşımıza çıkar: Flor bağdaki elektronları neden bu kadar güçlü çeker? Potasyum elektronunu neden bu kadar kolay verir? Berilyumun iyonlaşma enerjisi neden sağındaki borunkinden büyüktür?</p>
  <div class="card">
    <p><b>Bu haftanın yolculuğu:</b> Son haftalarda periyodik özellikleri tek tek tanıdık. Bu hafta programın üç periyodik özelliğini, yani <b>atom yarıçapını</b>, <b>iyonlaşma enerjisini</b> ve <b>elektronegatifliği</b> yan yana koyacağız ve üçünün arkasındaki ortak etmenleri bulacağız. Ayrıca bir bilim insanı gibi veriyle akıl yürüteceğiz: Bir orbital enerji diyagramından ya da bir ölçüm tablosundan hangi önerme gerçekten çıkar, hangisi çıkmaz?</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Telefonundaki pilin adı lityum iyon pil. Pil çalışırken lityum atomları değerlik elektronlarını verip Li⁺ iyonuna dönüşür. Oysa potasyum elektronunu lityumdan daha kolay verir: İE₁ potasyumda ≈ «IE:K», lityumda ≈ «IE:Li» kJ/mol. Öyleyse pillerde neden potasyum değil de lityum kullanılıyor? Cevabın bir kısmı atom yarıçapında ve atomun kütlesinde saklı. Cevap 4. sekmede.</div>
  <div class="card"><b>Program çıktıları</b>
    <ul>
      <li><b>KİM.9.1.8</b> Elementlerin periyodik özelliklerinin periyodik tablodaki değişimini çözümleyebilme · a) periyodik özellikleri etkileyen etmenleri belirler; b) bu etmenler ile periyodik tablodaki değişimler arasındaki ilişkiyi belirler. İçerik çerçevesi: atom yarıçapı, iyonlaşma enerjisi ve elektronegatiflik; anahtar kavramlar: küresel simetri, izoelektronik.</li>
      <li><b>KİM.9.1.4</b> Atom orbitallerinin bağıl enerjilerine ilişkin bilimsel veriye dayalı tahminde bulunabilme · a) verilere dayalı önermeler oluşturur; b) veriye dayalı olan ve olmayan önermeleri karşılaştırır; c) bağıl enerji diyagramlarından elde ettiği verilerle geçersiz çıkarımları ayıklar; ç) geçerli tahminler temelinde yargıya varır.</li>
    </ul>
  </div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (Tema 1 Etkileşim · Atomdan Periyodik Tabloya)</div>Periyodik özellikleri etkileyen etmenleri (katman sayısı, çekirdekteki proton sayısı, elektronlar arası itme ve küresel simetri) belirlemek · atom yarıçapının, iyonlaşma enerjisinin ve elektronegatifliğin periyotta ve grupta değişimini bu etmenlerle açıklamak · izoelektronik taneciklerin yarıçaplarını proton sayısıyla karşılaştırmak · iyonlaşma enerjisindeki 2A &gt; 3A ve 5A &gt; 6A düzensizliklerini küresel simetriyle açıklamak · ardışık iyonlaşma enerjilerindeki büyük sıçramadan değerlik elektronu sayısını, grubu ve kararlı iyonu bulmak · ilk 20 elementin Pauling elektronegatifliklerini yorumlamak · orbital bağıl enerji verilerinden önerme oluşturmak, veriye dayalı olan ve olmayan önermeleri ayırmak, geçersiz çıkarımları ayıklamak ve geçerli tahminlerle yargıya varmak.</div>
  <div class="card"><b>Önerilen akış (2 ders saati, 80 dk)</b><p>1. ders (40 dk): hatırlatma 8 dk · etmenler ve atom yarıçapı 12 dk · iyonlaşma enerjisi ve küresel simetri simülasyonu 20 dk.<br>2. ders (40 dk): ardışık iyonlaşma enerjisi ve elektronegatiflik 12 dk · etkileşim sekmesi (önerme ayıklayıcı dahil) 18 dk · kendini sına 10 dk. Çözümlü örnekler ve günlük yaşam evde.</p></div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen hafta: iyonlar ve izoelektronik tanecikler</b><p>Atomlar elektron vererek ya da alarak iyon oluşturur; ilk 20 elementte iyonlar çoğunlukla en yakın soy gazın dizilimine ulaşır: ₁₁Na → Na⁺ (10 e⁻, [Ne]), ₈O → O²⁻ (10 e⁻, [Ne]), ₁₇Cl → Cl⁻ (18 e⁻, [Ar]). Elektron sayıları (ve dizilimleri) aynı olan taneciklere <b>izoelektronik</b> denir. Bu hafta izoelektronik taneciklerin <b>boyutlarını</b> karşılaştıracağız.</p></div>
    <div class="card"><b>2 hafta önceden: elektronegatiflik</b><p>Elektronegatiflik, bağdaki bir atomun ortak elektron çiftini kendine çekme yeteneğidir; birimsizdir ve soy gazlara değer verilmez. Hafta 8'de ders kitaplarında yaygın olan tek ondalıklı değerleri kullandık (F «EN8:F», O «EN8:O», N ve Cl «EN8:N»). Bu hafta Pauling ölçeğinin güncel iki ondalıklı değerleriyle çalışıyoruz (F «EN:F», O «EN:O», Cl «EN:Cl», N «EN:N»): sıralamalar değişmez, yalnız tek ondalıkta eşit görünen N ile Cl arasındaki küçük fark görünür hâle gelir. Hafta 8'deki elektron ilgisi ve metalik özellik kavramları 9. sınıf programında yer almıyor; bu hafta programın üç periyodik özelliğiyle çalışıyoruz.</p></div>
    <div class="card"><b>3 hafta önceden: yarıçap ve iyonlaşma enerjisi</b><p>Atom yarıçapı periyotta sağa küçülür, grupta aşağı büyür; iyonlaşma enerjisi bunun tersi yönde değişir. Ardışık iyonlaşma enerjilerinde büyük sıçrama iç katmana geçildiğini gösterir. Hafta 7'de metallerin yarıçapı için metalik yarıçap (Na ≈ «R7:Na» pm), ametaller için kovalent yarıçap kullanılmıştı. Bu hafta karşılaştırmalar adil olsun diye bütün elementlerde tek tür veri kullanıyoruz: <b>kovalent yarıçap</b> (Na ≈ «R:Na» pm).</p></div>
    <div class="card"><b>6 hafta önceden: orbitallerin bağıl enerjileri</b><p>Çok elektronlu atomlarda alt kabukların enerji sırası n + l kuralıyla bulunur: 1s &lt; 2s &lt; 2p &lt; 3s &lt; 3p &lt; 4s &lt; 3d. Aynı alt kabuktaki orbitaller eşit enerjilidir. Son alt kabuğu s¹, s², p³ ya da p⁶ ile biten dizilimler <b>küresel simetriktir</b> ve görece kararlıdır. Bu hafta bu iki bilgiyi iyonlaşma enerjisi verileriyle sınayacağız.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Fizik: zıt yüklü iki tanecik arasındaki çekim, yükler büyüdükçe artar, aralarındaki uzaklık arttıkça azalır. Periyodik özelliklerin bütün mantığı bu iki cümlededir: çekirdeğin yükü ve değerlik elektronunun çekirdeğe uzaklığı. Biyoloji H13: suyun polarlığı, O–H bağındaki elektronegatiflik farkından (≈ «DEN:O:H») gelir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Periyodik özellikleri etkileyen etmenler</h3>
  <p><b>Bilgi:</b> Bir atomun değerlik elektronları çekirdek tarafından çekilir, diğer elektronlar tarafından itilir. Atom yarıçapı, iyonlaşma enerjisi ve elektronegatiflik aynı sorunun üç farklı cevabıdır: <b>Değerlik elektronları çekirdeğe ne kadar yakın ve ne kadar güçlü çekiliyor?</b></p>
  <ol class="steps">
    <li><b>Katman sayısı (enerji düzeyi).</b> Değerlik elektronlarının bulunduğu en yüksek enerji düzeyi periyot numarasına eşittir. Grupta aşağı inildikçe her adımda bir katman eklenir ve değerlik elektronları çekirdekten uzaklaşır.<div class="why">Uzaklık arttıkça çekim zayıflar. İç katmanlardaki elektronlar da çekirdek ile değerlik elektronlarının arasında kalır ve çekirdeğin çekimini kısmen perdeler.</div></li>
    <li><b>Çekirdek yükü (proton sayısı).</b> Periyotta soldan sağa her adımda çekirdeğe bir proton eklenir; katman sayısı değişmez. Değerlik elektronları aynı katmanda kalırken giderek daha büyük bir yükle çekilir.<div class="why">Aynı katmana eklenen elektronlar birbirini çok az perdeler; bu yüzden proton sayısındaki artış değerlik elektronlarına etkiyen net çekimi artırır. Bazı kaynaklar bu net çekime "etkin çekirdek yükü" der; biz bu kavramı yalnız nitel olarak kullanıyoruz.</div></li>
    <li><b>Elektronlar arası itme ve küresel simetri.</b> Aynı orbitaldeki iki elektron birbirini iter; tam dolu ya da yarı dolu alt kabuklar (küresel simetrik dizilimler) görece kararlıdır.<div class="why">Bu etmen genel eğilimi değiştirmez ama komşu elementler arasındaki küçük düzensizlikleri açıklar. İyonlaşma enerjisindeki 2A &gt; 3A ve 5A &gt; 6A düzensizlikleri bu etmenden gelir.</div></li>
  </ol>
  <div class="formula"><div class="m">Katman sayısı ↑ → değerlik e⁻ uzak → çekim zayıf<br>Proton sayısı ↑ (aynı katman) → çekim güçlü</div><div class="why">Grupta aşağı inerken birinci etmen, periyotta sağa giderken ikinci etmen baskındır. Üç özelliğin değişimi bu iki cümleden çıkar.</div></div>

  <h3>3.2 Atom yarıçapı</h3>
  <p><b>Bilgi:</b> Bir atomun keskin bir sınırı yoktur; yarıçapı, bağ yapmış atomların çekirdekleri arasındaki uzaklıktan bulunur. <b>Kovalent yarıçap</b>, aynı türden iki atom tekli kovalent bağ yaptığında çekirdekler arası uzaklığın yarısıdır. Bu paketteki bütün atom yarıçapları tek bir veri türündendir: çok sayıda bileşikteki bağ uzunluklarından derlenmiş kovalent yarıçaplar (Cordero ve ark., 2008).</p>
  @@TBL_R@@
  <p style="font-size:15px;color:var(--ink2)">Değerler pm cinsinden ve yaklaşıktır (1 pm = 10⁻¹² m). He, Ne ve Ar kararlı bileşik oluşturmadığı için kovalent yarıçap karşılaştırmasına katılmaz (—).</p>
  <div class="box warn"><div class="t">Veriyi karşılaştırırken: aynı tür veriyi kullan</div>Hafta 7'de metaller için metalik yarıçap kullanılmıştı (Na ≈ «R7:Na» pm). Bu haftaki tabloda Na'nın kovalent yarıçapı ≈ «R:Na» pm. İkisi de geçerli ölçümlerdir ama farklı yöntemlerle bulunmuştur; farklı türden yarıçaplar birbiriyle karşılaştırılmaz. Eğilimler iki veri türünde de aynıdır.</div>
  <ol class="steps">
    <li><b>Periyotta soldan sağa yarıçap küçülür.</b> 2. periyot: Li «R:Li» → F «R:F» pm; 3. periyot: Na «R:Na» → Cl «R:Cl» pm.<div class="why">Katman sayısı aynı kalır, proton sayısı artar (Li'de 3, F'de 9): değerlik elektronları çekirdeğe daha çok yaklaşır. Elektron sayısı da artar ama aynı katmandaki elektronlar birbirini az perdelediği için çekim baskın gelir.</div></li>
    <li><b>Grupta yukarıdan aşağıya yarıçap büyür.</b> 1A: H «R:H» → Li «R:Li» → Na «R:Na» → K «R:K» pm.<div class="why">Her adımda bir katman eklenir. Proton sayısı da artar ama yeni katman, değerlik elektronlarını çekirdekten belirgin biçimde uzaklaştırır; katman etkisi baskındır.</div></li>
  </ol>
  <div class="formula"><div class="m">En küçük: H («R:H» pm) · ilk 20'de en büyük: K («R:K» pm)</div><div class="why">Yarıçap tablonun sol altına doğru büyür, sağ üstüne doğru küçülür. 2. periyodun en küçüğü F («R:F» pm).</div></div>
  <h3>İzoelektronik taneciklerde yarıçap</h3>
  <p><b>Bilgi:</b> İzoelektronik taneciklerde elektron sayısı ve dizilim aynıdır; fark yalnız çekirdekteki proton sayısındadır. Proton sayısı arttıkça aynı elektron bulutu daha güçlü çekilir ve tanecik küçülür.</p>
  @@TBL_ISO@@
  <p style="font-size:15px;color:var(--ink2)">İyon yarıçapları pm cinsinden, yaklaşık (Shannon, 6 koordinasyon; Hafta 7 ile aynı veri). İyon yarıçapları kovalent yarıçaplarla aynı türden veri olmadığı için iki tablo birbiriyle sayı sayı karşılaştırılmaz.</p>
  <div class="formula"><div class="m">Aynı elektron sayısında: proton sayısı ↑ → yarıçap ↓</div><div class="why">O²⁻ &gt; F⁻ &gt; Na⁺ &gt; Mg²⁺ &gt; Al³⁺ ve S²⁻ &gt; Cl⁻ &gt; K⁺ &gt; Ca²⁺. Anyonda proton sayısı elektron sayısından az, katyonda fazladır.</div></div>
  <div class="box warn"><div class="t">Tuzak: "Na atomu F atomundan büyük, öyleyse Na⁺ da F⁻'den büyüktür"</div>Hayır. Na⁺ iyonu 10 elektronludur ve iki katmanı vardır; F⁻ ile aynı elektron dizilimine sahiptir. Na⁺ bu 10 elektronu 11 protonla, F⁻ ise 9 protonla tutar. İzoelektronik taneciklerde atomun boyutuna değil proton sayısına bakılır: F⁻ (≈ «IR:F⁻» pm) &gt; Na⁺ (≈ «IR:Na⁺» pm).</div>

  <h3>3.3 İyonlaşma enerjisi</h3>
  <p><b>Bilgi:</b> <b>İyonlaşma enerjisi (İE)</b>, gaz hâlindeki bir atomdan en gevşek bağlı elektronu koparmak için gereken enerjidir; 1 mol atom için kJ/mol birimiyle verilir. Birinci iyonlaşma: X(g) + İE₁ → X⁺(g) + e⁻.</p>
  @@TBL_IE@@
  <ol class="steps">
    <li><b>Grupta yukarıdan aşağıya İE₁ azalır.</b> 1A: H «IE:H» → Li «IE:Li» → Na «IE:Na» → K «IE:K»; 8A: He «IE:He» → Ne «IE:Ne» → Ar «IE:Ar» kJ/mol.<div class="why">Katman eklendikçe değerlik elektronu çekirdekten uzaklaşır, daha zayıf çekilir; koparmak kolaylaşır.</div></li>
    <li><b>Periyotta soldan sağa İE₁ genel olarak artar.</b> Her periyotta en küçük değer 1A'da, en büyük değer soy gazdadır. İlk 20 elementte en büyük He («IE:He»), en küçük K («IE:K» kJ/mol).<div class="why">Proton sayısı artar, aynı katmandaki elektron daha güçlü çekilir. Yarıçapın küçülmesiyle iyonlaşma enerjisinin artması aynı nedenin iki sonucudur.</div></li>
    <li><b>Genel artışı bozan iki düzensizlik vardır:</b> 2A &gt; 3A (Be &gt; B, Mg &gt; Al) ve 5A &gt; 6A (N &gt; O, P &gt; S).<div class="why">Bu düzensizlikleri programın anahtar kavramı olan küresel simetri açıklar (aşağıda).</div></li>
  </ol>
  <h3>Küresel simetri ve iyonlaşma enerjisindeki düzensizlik</h3>
  <p><b>Bilgi:</b> Hafta 4'te gördüğün gibi son alt kabuğu s¹, s², p³ ya da p⁶ ile biten dizilimler küresel simetriktir; tam dolu ve yarı dolu alt kabuklar görece kararlıdır. Küresel simetrik dizilimli bir atomun İE₁'i, sağındaki küresel simetrik olmayan komşusununkinden büyüktür:</p>
  <ul>
    <li><b>₄Be</b> 1s² 2s² (2s tam dolu, küresel simetrik) ve <b>₅B</b> 1s² 2s² 2p¹ (küresel simetrik değil): B'den koparılan elektron 2p'de tek başınadır ve 2p orbitalleri 2s'den yüksek enerjilidir; bu elektron daha kolay kopar. Be «IE:Be» &gt; B «IE:B» kJ/mol. Aynı durum 3. periyotta: Mg «IE:Mg» &gt; Al «IE:Al».</li>
    <li><b>₇N</b> 1s² 2s² 2p³ (2p yarı dolu, küresel simetrik) ve <b>₈O</b> 1s² 2s² 2p⁴: O'da bir 2p orbitalinde iki elektron eşleşmiştir; birbirini iten bu elektronlardan biri daha kolay kopar. N «IE:N» &gt; O «IE:O» kJ/mol. Aynı durum 3. periyotta: P «IE:P» &gt; S «IE:S».</li>
  </ul>
  <div class="box def"><div class="t">Veriden orbitale (KİM.9.1.4 ile bağ)</div>B'nin İE₁'inin Be'ninkinden küçük olması, "çok elektronlu atomlarda 2p orbitalleri 2s'den yüksek enerjilidir" önermesini destekleyen bir <b>ölçüm verisidir</b>. Bilim insanları orbitallerin bağıl enerji diyagramlarını bu tür ölçümlerle kurar ve sınar. 5. sekmedeki önerme ayıklayıcıda veri ile önerme arasındaki ilişkiyi sen sınayacaksın.</div>
  <div class="sim">
    <h3>İE₁ grafiği ve küresel simetri</h3>
    <div class="hint">Kaydırıcıyla ₁H'den ₂₀Ca'ya kadar bir element seç ya da grafikteki bir noktaya dokun. Üstte ilk 20 elementin İE₁ değerleri, altta seçilen atomun değerlik katmanındaki orbital kutuları görünür; kutular enerjiye göre dizilmiştir (np, ns'nin üstünde). Kırmızı ok ilk koparılacak elektrondur. "Düşüşleri göster" ile grafikteki bütün düşüşleri renklendir: hangileri yeni katmandan, hangileri küresel simetriden kaynaklanıyor? Be ile B'yi, N ile O'yu karşılaştır.</div>
    <div class="ctrl"><label>Atom numarası <input type="range" id="ksZ" min="1" max="20" value="5"><output id="ksZo">₅B</output></label><button class="alt" id="ksKink">Düşüşleri göster</button></div>
    <div class="svgwrap"><svg id="ksSvg" viewBox="0 0 640 340" role="img" aria-label="İlk 20 elementin birinci iyonlaşma enerjisi grafiği ve seçilen atomun değerlik orbital kutuları"></svg></div>
    <div class="readout" id="ksOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>İE₁'in periyotta genel olarak arttığını, yeni bir periyoda geçerken (He → Li, Ne → Na, Ar → K) yeni katman yüzünden büyük düşüş olduğunu ve periyot içindeki iki küçük düşüşün (Be → B, N → O, Mg → Al, P → S) küresel simetrik bir dizilimden küresel simetrik olmayana geçerken görüldüğünü. Kutu diyagramı nedenini gösterir: B'de koparılan elektron daha yüksek enerjili 2p'de tek başınadır; O'da ise eşleşmiş iki elektrondan biridir. Küresel simetri yalnız komşu elementleri karşılaştırırken belirleyicidir: Li de 2s¹ ile küresel simetriktir ama katman sayısı ve proton sayısı daha baskın etmenlerdir.</div>
  <h3>Ardışık iyonlaşma enerjileri ve kararlı iyon</h3>
  <p><b>Bilgi:</b> Bir atomdan elektronlar birer birer koparılabilir: İE₁, İE₂, İE₃ … Her elektron, yükü giderek artan bir iyondan koparıldığı için ardışık değerler hep büyür (İE₁ &lt; İE₂ &lt; İE₃ …). Değerlik elektronları bitip soy gaz dizilimindeki dolu iç katmandan elektron koparılmaya başlanınca <b>büyük bir sıçrama</b> görülür.</p>
  @@TBL_SUCC@@
  <p style="font-size:15px;color:var(--ink2)">Değerler kJ/mol, yaklaşık. Sıçramadan sonraki değerler (iç katman) tabloda sıçramayı gösterecek kadar verildi.</p>
  <div class="formula"><div class="m">Büyük sıçrama İE<sub>n</sub> → İE<sub>n+1</sub> arasındaysa: n değerlik elektronu → nA grubu → Xⁿ⁺</div><div class="why">Sıçramayı bulmak için ardışık değerlerin oranına bak; oranın en büyük olduğu yerde iç katmana geçilmiştir. Na⁺, Mg²⁺ ve Al³⁺ iyonlarının üçü de neonla izoelektroniktir.</div></div>
  <div class="box warn"><div class="t">Tuzak: "En büyük değerden önceki elektron sayısı değerlik elektronudur"</div>Ardışık değerler hep artar; listedeki son değer her zaman en büyüktür. Önemli olan en büyük değer değil, en büyük <b>sıçramadır</b>. Al için İE₁ → İE₂ artışı ×«RAT:Al:1» kat; ama bu iç katmana geçiş değildir. Asıl sıçrama İE₃ → İE₄ arasında, ×«RAT:Al:3» kat: dördüncü elektron 2p'den, yani iç katmandan koparılır.</div>

  <h3>3.4 Elektronegatiflik</h3>
  <p><b>Bilgi:</b> <b>Elektronegatiflik</b>, bir bağdaki atomun bağı oluşturan ortak elektron çiftini kendine çekme yeteneğinin ölçüsüdür. Ölçülen bir enerji değil, atomları karşılaştıran <b>birimsiz</b> bir ölçektir. En yaygın ölçek Linus Pauling'in ölçeğidir; en elektronegatif element flordur.</p>
  @@TBL_EN@@
  <p style="font-size:15px;color:var(--ink2)">Pauling ölçeği, güncel iki ondalıklı değerler, birimsiz. He, Ne ve Ar bileşik oluşturmadığı için değer verilmez (—); bu, değerin sıfır olduğu anlamına gelmez, tanımsızdır.</p>
  <ol class="steps">
    <li><b>Periyotta soldan sağa elektronegatiflik artar.</b> Li «EN:Li» → F «EN:F»; Na «EN:Na» → Cl «EN:Cl».<div class="why">Proton sayısı artar, atom küçülür; bağdaki ortak elektronlar çekirdeğe daha yakında ve daha güçlü çekilir. İE₁'deki 2A-3A ve 5A-6A düzensizlikleri elektronegatiflikte görülmez.</div></li>
    <li><b>Grupta yukarıdan aşağıya elektronegatiflik azalır.</b> F «EN:F» → Cl «EN:Cl»; H «EN:H» → Li «EN:Li» → Na «EN:Na» → K «EN:K».<div class="why">Katman eklendikçe bağdaki elektronlar çekirdekten uzaklaşır ve daha zayıf çekilir.</div></li>
    <li><b>Çapraz konumda karar veriyi verir.</b> N («EN:N») ile Cl («EN:Cl»): Cl biraz büyük. C («EN:C») ile S («EN:S»), H («EN:H») ile P («EN:P») ise neredeyse eşittir.<div class="why">Biri daha sağda, öbürü daha aşağıda olan iki elementte iki etmen birbirine ters etki eder. Bu durumda eğilim karar veremez; ölçülmüş değerlere bakılır.</div></li>
  </ol>
  <div class="formula"><div class="m">F («EN:F») &gt; O («EN:O») &gt; Cl («EN:Cl») &gt; N («EN:N») · ilk 20'de en küçük: K («EN:K»)</div><div class="why">Elektronegatiflik tablonun sağ üstüne doğru artar (soy gazlar hariç), yani atom yarıçapının tersi yönünde.</div></div>
  <div class="box def"><div class="t">Tema 2'ye köprü: ortak elektronlar nereye kayar?</div>İki farklı atom bağ yaptığında ortak elektron çifti elektronegatifliği büyük olan atoma kayar. H–Cl bağında fark «EN:Cl» − «EN:H» = «DEN:Cl:H», O–H bağında «DEN:O:H», H–H bağında 0'dır. Bu kayma, Tema 2'de işleyeceğimiz polar ve apolar bağların temelidir.</div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>Pauling elektronegatiflik ölçeğini 1932'de bağ enerjilerinden türetti: İki farklı atom arasındaki bir bağ, aynı atomlar arasındaki bağlardan beklenenden daha sağlamsa bu fazlalığı iki atomun elektronegatiflik farkına bağladı. Bugün kullanılan iki ondalıklı değerler, A. L. Allred'in 1961'de daha fazla veriyle yaptığı güncellemeden gelir. Mulliken ve Allen ölçekleri gibi başka ölçekler de vardır; değerler biraz farklıdır ama genel sıralama benzerdir.</div>

  <h3>3.5 Üç özellik bir arada</h3>
  <table>
    <tr><th>Özellik</th><th>Periyotta soldan sağa</th><th>Grupta yukarıdan aşağıya</th><th>Baskın etmen</th><th>Dikkat</th></tr>
    <tr><td>Atom yarıçapı</td><td>küçülür</td><td>büyür</td><td>periyotta proton sayısı, grupta katman sayısı</td><td>aynı tür veri karşılaştırılır; izoelektroniklerde proton sayısı belirler</td></tr>
    <tr><td>1. iyonlaşma enerjisi</td><td>genel olarak artar</td><td>azalır</td><td>aynı iki etmen</td><td>2A &gt; 3A ve 5A &gt; 6A (küresel simetri); ardışık İE'de büyük sıçrama</td></tr>
    <tr><td>Elektronegatiflik</td><td>artar</td><td>azalır</td><td>aynı iki etmen</td><td>birimsiz; soy gazlara değer verilmez; çaprazda veriye bak</td></tr>
  </table>
  <p>Üç özellik aynı hikâyenin parçasıdır. Değerlik elektronları çekirdeğe yakın ve güçlü çekiliyorsa atom <b>küçüktür</b>, elektron koparmak <b>zordur</b> (İE büyük) ve atom bağdaki elektronları <b>güçlü çeker</b> (elektronegatiflik büyük). Bu yüzden aynı periyotta ya da aynı grupta yarıçap küçüldükçe İE₁ ve elektronegatiflik büyür. İlk 20 elementte bu ilişki elektronegatiflikte istisnasızdır; İE₁'de yalnız küresel simetriden gelen dört küçük düzensizlik vardır.</p>
  <div class="sim">
    <h3>Üç özellik haritası ve ilişki grafiği</h3>
    <div class="hint">İlk 20 element periyodik tablodaki yerlerinde gösterilir. Üstteki düğmelerle haritayı kovalent yarıçapa, İE₁'e ya da elektronegatifliğe göre boya: koyu renk büyük değer demektir. Bir hücreye dokun, sonra ikinci bir hücreye dokun: iki element karşılaştırılır ve farkı hangi etmenin yarattığı yazılır. "Eğilim okları" seçili özelliğin genel yönünü çizer. "İlişki grafiği" yatay eksende yarıçapı, dikey eksende İE₁'i ya da elektronegatifliği gösterir: noktalar hangi yöne diziliyor? Be-B, N-O, N-Cl ve Li-Na çiftlerini dene.</div>
    <div class="ctrl"><button id="pmR">Kovalent yarıçap</button><button class="alt" id="pmIE">İE₁</button><button class="alt" id="pmEN">Elektronegatiflik</button></div>
    <div class="ctrl"><button class="alt" id="pmArr">Eğilim okları</button><button class="alt" id="pmRel">İlişki grafiği</button><button class="alt" id="pmClr">Seçimi temizle</button></div>
    <div class="svgwrap"><svg id="pmSvg" viewBox="0 0 640 340" role="img" aria-label="İlk 20 elementin yarıçap, iyonlaşma enerjisi ve elektronegatiflik haritası"></svg></div>
    <div class="readout" id="pmOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Üç haritanın aynı iki etmenin farklı yüzleri olduğunu: yarıçap sol alta doğru, İE₁ ve elektronegatiflik sağ üste doğru büyür. İlişki grafiğinde her periyodun noktaları sağdan sola doğru yükselen bir çizgi oluşturur: atom küçüldükçe İE₁ ve elektronegatiflik artar. İE₁ grafiğinde bu çizgiyi bozan iki küçük kırılma (Be-B, N-O ve Mg-Al, P-S) küresel simetriden gelir; elektronegatiflik grafiğinde kırılma yoktur. Soy gazlar yarıçap ve elektronegatiflik karşılaştırmasına katılmaz.</div>

  <h3>3.6 Veriye dayalı akıl yürütme: önerme, çıkarım, tahmin</h3>
  <p><b>Bilgi:</b> Bir veriye bakarak kurulan bir önerme üç durumdan birindedir. <b>Geçerli</b> (veriye dayalı): veri önermeyi destekler. <b>Geçersiz</b>: önerme veriyle çelişir. <b>Dayanaksız</b>: veri bu konuda bilgi vermez; önerme gerçekte doğru da olabilir, yanlış da, ama bu veriden çıkmaz. <b>Geçerli tahmin</b>, geçerli bir önermeye dayanarak henüz bakılmamış bir durum için yapılan ve sonra veriyle sınanan öngörüdür.</p>
  <p><b>Veri:</b> Çok elektronlu atomlarda orbitallerin bağıl enerji diyagramı (ölçeksiz): 1s &lt; 2s &lt; 2p &lt; 3s &lt; 3p &lt; 4s &lt; 3d; aynı alt kabuktaki orbitaller eşit enerjilidir. Bu diyagram yalnız <b>sırayı</b> verir.</p>
  <table>
    <tr><th>Önerme</th><th>Karar</th><th>Gerekçe</th></tr>
    <tr><td>"4s orbitali 3d'den düşük enerjilidir; önce 4s dolar."</td><td>Geçerli</td><td>Sıra doğrudan diyagramda.</td></tr>
    <tr><td>"Üç 2p orbitalinin enerjileri farklıdır."</td><td>Geçersiz</td><td>Diyagramda aynı alt kabuktaki orbitaller eşit enerjili.</td></tr>
    <tr><td>"3d orbitali çekirdeğe 4s'den daha yakındır."</td><td>Dayanaksız</td><td>Diyagram uzaklık bilgisi vermez.</td></tr>
    <tr><td>"2s ile 2p arasındaki fark, 3s ile 3p arasındaki farka eşittir."</td><td>Dayanaksız</td><td>Ölçeksiz diyagramdan fark büyüklüğü okunmaz.</td></tr>
  </table>
  <p><b>Geçerli tahmin ve yargı:</b> "2p, 2s'den yüksek enerjilidir" önermesi geçerliyse, ₅B'nin 2p'deki elektronu ₄Be'nin 2s'deki elektronundan daha kolay kopmalıdır: İE₁(B) &lt; İE₁(Be) beklenir. Ölçüm: B «IE:B» &lt; Be «IE:Be» kJ/mol. Tahmin doğrulandı; önerme bir ölçümle daha desteklendi. Aynı mantık 3. periyotta da sınanabilir (6. sekmedeki Fen lisesi örneği).</p>
  <div class="box warn"><div class="t">Dikkat: geçersiz çıkarım tuzakları</div>Bir diyagramdan okunmayan bilgiyi okumak (uzaklık, fark büyüklüğü) · tek elektronlu hidrojen atomunun verisini çok elektronlu atomlara genellemek · farklı türden verileri (metalik ve kovalent yarıçap gibi) karşılaştırmak. 5. sekmedeki önerme ayıklayıcı bu üç tuzağı sınar.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Telefonun pili: neden lityum?</h3>
    <p><b>Durum:</b> Telefonlarda, dizüstü bilgisayarlarda ve elektrikli bisikletlerde lityum iyon piller kullanılır. Pil çalışırken lityum atomları değerlik elektronlarını verir ve Li⁺ iyonları pilin içinde bir elektrottan ötekine geçer.</p>
    <p><b>Kavramla bağ:</b> 1A grubunda aşağı inildikçe atom büyür (kovalent yarıçap Li «R:Li», Na «R:Na», K «R:K» pm), değerlik elektronu daha kolay kopar (İE₁ Li «IE:Li», Na «IE:Na», K «IE:K» kJ/mol) ve elektronegatiflik azalır (Li «EN:Li», Na «EN:Na», K «EN:K»). Potasyum elektronunu en kolay verir; ama lityumun atomu en hafif, iyonu en küçüktür: Li⁺ ≈ «IR:Li⁺» pm, K⁺ ≈ «IR:K⁺» pm.</p>
    <p><b>Hesap:</b> Her atom bir elektron verir. 1 g Li ≈ 1 / «MM:Li» ≈ «V:li_g» mol atom, yani ≈ «V:li_g» mol elektron verir. 1 g Na ≈ «V:na_g» mol, 1 g K ≈ «V:k_g» mol elektron verir. Gram başına lityum, sodyumun ≈ «V:li_na», potasyumun ≈ «V:li_k» katı elektron sağlar.</p>
    <p><b>Sonuç:</b> Lityum elektronunu yeterince kolay verir, atomu çok hafif, iyonu da küçüktür; bu yüzden hafif ve güçlü pillere uygundur. Pil seçiminde başka etkenler de vardır, ama bu üç periyodik özellik seçimin önemli bir parçasını açıklar.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfakta salata sosu: su ve yağ neden ayrılır?</h3>
    <p><b>Durum:</b> Zeytinyağı ile limon suyu (büyük kısmı su) bir kavanozda çalkalanınca karışmış gibi görünür, ama birkaç dakika içinde yağ üstte, su altta iki katmana ayrılır.</p>
    <p><b>Kavramla bağ:</b> Su moleküllerinde O–H bağları, yağ moleküllerinde ise çoğunlukla C–H bağları vardır. Ortak elektron çifti elektronegatifliği büyük olan atoma kayar. Pauling değerleri: H «EN:H», C «EN:C», O «EN:O».</p>
    <p><b>Hesap:</b> O–H bağında fark «EN:O» − «EN:H» = «DEN:O:H»; C–H bağında «EN:C» − «EN:H» = «DEN:C:H». O–H bağındaki fark yaklaşık «V:oh_ch» kat büyüktür.</p>
    <p><b>Sonuç:</b> Suyun O–H bağlarında elektronlar belirgin biçimde oksijene kayar; yağın C–H bağlarında kayma çok azdır. Bu fark su ile yağın davranışlarının neden bu kadar farklı olduğunun anahtarıdır; polar ve apolar maddeleri ve karışıp karışmamalarını Tema 2'de bu farktan yola çıkarak inceleyeceğiz.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Bisikletin alüminyum kadrosu: neden hep Al³⁺?</h3>
    <p><b>Durum:</b> Alüminyum bisiklet kadroları ve jantları havayla temas edince yüzeyleri çok ince, koruyucu bir alüminyum oksit tabakasıyla kaplanır. Bu bileşikte alüminyum her zaman Al³⁺ iyonu hâlindedir; Al⁺, Al²⁺ ya da Al⁴⁺ görülmez.</p>
    <p><b>Kavramla bağ:</b> Ardışık iyonlaşma enerjilerinde büyük sıçrama, iç katmana geçildiğini gösterir. ₁₃Al: 1s² 2s² 2p⁶ 3s² 3p¹; üç değerlik elektronu vardır. Üç elektron verince neonla izoelektronik Al³⁺ oluşur.</p>
    <p><b>Hesap:</b> İE₁ «S:Al:1», İE₂ «S:Al:2», İE₃ «S:Al:3», İE₄ «S:Al:4» kJ/mol. Üç elektron için toplam «S:Al:1» + «S:Al:2» + «S:Al:3» = «V:al3» kJ/mol. İE₃ → İE₄ oranı ≈ «RAT:Al:3»: dördüncü elektron iç katmandan (2p) koparılacağı için çok daha fazla enerji ister.</p>
    <p><b>Sonuç:</b> Alüminyum bileşiklerinde üç elektron verir, dördüncüyü vermez. Kadronun yüzeyindeki oksit tabakası Al³⁺ iyonlarından oluşur ve alttaki metali korur.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Deprem çantası ve su arıtma tableti: klor neden elektron çeker?</h3>
    <p><b>Durum:</b> Kocaeli gibi deprem kuşağındaki bölgelerde afet hazırlığının bir parçası da içme suyunu güvenli hâle getirme yollarını bilmektir; depremden sonra şebeke suyu bir süre güvenilir olmayabilir. Su arıtma tabletlerinin birçoğu klor bileşikleri içerir.</p>
    <p><b>Kavramla bağ:</b> Klor 3. periyotta soy gazdan hemen önceki elementtir: 17 protonu vardır, atomu küçüktür (kovalent yarıçap ≈ «R:Cl» pm; aynı periyottaki Na ≈ «R:Na» pm). Değerlik elektronları güçlü çekilir: İE₁ ≈ «IE:Cl» kJ/mol ve elektronegatiflik ≈ «EN:Cl», 3. periyodun en büyüğü. Klor elektron vermek yerine elektron çeker; bir elektron alınca argonla izoelektronik Cl⁻ olur.</p>
    <p><b>Hesap:</b> Klorun İE₁'i sodyumunkinin «IE:Cl» / «IE:Na» ≈ «V:cl_na» katıdır. Elektronegatiflik farkı «EN:Cl» − «EN:Na» = «DEN:Cl:Na».</p>
    <p><b>Sonuç:</b> Klor bileşikleri, mikroorganizmaların yapısındaki bazı maddelerden elektron çekerek onları bozar; su içilebilir hâle gelir. Tabletler mutlaka paketteki talimata uygun miktarda kullanılmalıdır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Ardışık iyonlaşma: sıçramayı bul, iyonu söyle</h3>
    <div class="hint">Bir element seç ya da "Gizemli element" ile adı gizli bir element getir. Çubuklar ardışık iyonlaşma enerjileridir; dikey eksen logaritmiktir (her çizgi 10 kat). Çubukların arasındaki "×" sayıları ardışık iki değerin oranıdır. En büyük oranın nerede olduğunu bul ve alttaki düğmelerden değerlik elektronu sayısını seç. Geri bildirim grubu ve kararlı iyonu söyler. Al'de İE₁ → İE₂ oranına da dikkat et: büyük görünüyor ama en büyüğü değil.</div>
    <div class="ctrl" id="aiEls"></div>
    <div class="svgwrap"><svg id="aiSvg" viewBox="0 0 640 320" role="img" aria-label="Seçilen elementin ardışık iyonlaşma enerjileri çubuk grafiği"></svg></div>
    <div class="ctrl"><span style="font-size:14px">Değerlik elektronu:</span><button class="alt" id="aiA1">1</button><button class="alt" id="aiA2">2</button><button class="alt" id="aiA3">3</button><button class="alt" id="aiA4">4</button></div>
    <div class="readout" id="aiOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Ardışık iyonlaşma enerjilerinin hep arttığını ama bir yerde çok büyük bir sıçrama yaptığını: sıçramadan önceki elektronlar değerlik elektronlarıdır, sonrası iç katmandandır. Değerlik elektronu sayısı A grubunun numarasını ve kararlı iyonun yükünü verir (Na⁺, Mg²⁺, Al³⁺, K⁺, Ca²⁺). 4A elementleri (C, Si) dört elektronunu vererek kararlı iyon oluşturmaz; bağ yaparak elektron paylaşırlar (Tema 2).</div>
  <div class="sim">
    <h3>Veriye dayalı mı? Önerme ayıklayıcı</h3>
    <div class="hint">Üç veri setinden birini seç: çok elektronlu bir atomun bağıl orbital enerji diyagramı, hidrojen atomunun diyagramı ya da 2. periyodun İE₁ verisi. Her veri setinin altında altı önerme var. Her önerme için bir karar ver; kararından hemen sonra doğrusunu görürsün, puan ilk kararına göre sayılır. <b>Geçerli:</b> veri bu önermeyi destekliyor. <b>Geçersiz:</b> önerme veriyle çelişiyor. <b>Dayanaksız:</b> veri bu konuda bilgi vermiyor; önerme gerçekte doğru da olabilir, yanlış da, ama bu veriden çıkmaz. Diyagramlar ölçeksizdir: yalnız sırayı gösterir.</div>
    <div class="ctrl"><button id="vdR0">Veri 1: çok elektronlu atom</button><button class="alt" id="vdR1">Veri 2: hidrojen atomu</button><button class="alt" id="vdR2">Veri 3: İE₁ ölçümleri</button></div>
    <div class="svgwrap"><svg id="vdSvg" viewBox="0 0 640 330" role="img" aria-label="Seçilen veri seti: bağıl orbital enerji diyagramı ya da iyonlaşma enerjisi verisi"></svg></div>
    <div id="vdList"></div>
    <div class="readout" id="vdOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir verinin her söylenene kanıt olmadığını: bağıl enerji diyagramı yalnız enerji <b>sırasını</b> verir; orbitalin çekirdeğe uzaklığını ya da iki enerji farkının büyüklüğünü vermez. Hidrojen gibi tek elektronlu bir atomun verisi çok elektronlu atomlara genellenemez. Ölçüm verileri (İE₁) ise orbitallerin bağıl enerjileri hakkındaki önermeleri destekleyebilir ya da çürütebilir. Bu, KİM.9.1.4'ün istediği beceridir: veriye dayalı önerme kurmak, dayanaksız ve geçersiz olanları ayıklamak.</div>
  <div class="sim">
    <h3>İzoelektronik sıralayıcı</h3>
    <div class="hint">Bir dizi seç. Taneciklerin proton ve elektron sayıları verilmiştir. Taneciklere <b>en büyükten en küçüğe</b> doğru sırayla dokun. Hepsini seçince sıran kontrol edilir ve tanecikler gerçek iyon yarıçaplarıyla aynı ölçekte çizilir. "Karma dizi" izoelektronik değildir: önce katman sayısına, sonra proton sayısına bak.</div>
    <div class="ctrl"><button id="izS0">10 elektronlu dizi</button><button class="alt" id="izS1">18 elektronlu dizi</button><button class="alt" id="izS2">Karma dizi</button></div>
    <div class="ctrl" id="izBtns"></div>
    <div class="ctrl"><button class="alt" id="izReset">Sıfırla</button><button class="alt" id="izShow">Cevabı göster</button></div>
    <div class="svgwrap"><svg id="izSvg" viewBox="0 0 640 260" role="img" aria-label="İzoelektronik taneciklerin iyon yarıçaplarına göre ölçekli çizimi"></svg></div>
    <div class="readout" id="izOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>İzoelektronik bir dizide elektron sayısı ve dizilim aynı kaldığı hâlde proton sayısı arttıkça taneciğin küçüldüğünü: 10 elektronlu dizide O²⁻ (8 proton) en büyük, Al³⁺ (13 proton) en küçüktür. Elektron sayısı farklı taneciklerde ise önce katman sayısı belirleyicidir: 3 katmanlı Cl⁻ ve K⁺, 2 katmanlı F⁻ ve Na⁺'dan büyüktür.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Ardışık iyonlaşma simülasyonunda Be ve Ca için en büyük oran hangi iki değer arasında? İki elementin grubu ve iyonu hakkında ne söylüyor? &nbsp; 2) Önerme ayıklayıcıda "dayanaksız" işaretlediğin önermelerden biri gerçekte doğru muydu? Gerçekte doğru bir önerme neden yine de "bu veriden çıkmaz" olabilir? &nbsp; 3) 18 elektronlu dizide S²⁻ ile Cl⁻ arasındaki fark, K⁺ ile Ca²⁺ arasındaki farktan neden daha küçük? &nbsp; 4) Konu anlatımındaki ilişki grafiğinde elektronegatiflik modunda bir periyodun noktaları hiç geri dönüyor mu? İE₁ modunda?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · ₃Li, ₉F, ₁₁Na ve ₁₇Cl atomlarını kovalent yarıçapa göre büyükten küçüğe sırala</h3>
    <ol class="steps">
      <li>Li ile F aynı periyotta (2.): <b>Li &gt; F</b>. Na ile Cl aynı periyotta (3.): <b>Na &gt; Cl</b>.<div class="why">Periyotta sağa katman sayısı aynı kalır, proton sayısı artar; değerlik elektronları çekirdeğe yaklaşır.</div></li>
      <li>Li ile Na aynı grupta (1A): <b>Na &gt; Li</b>. F ile Cl aynı grupta (7A): <b>Cl &gt; F</b>.<div class="why">Grupta aşağı her adımda bir katman eklenir; katman etkisi proton artışından baskındır.</div></li>
      <li>Li ile Cl ne aynı periyotta ne aynı grupta; veriye bakılır: Li «R:Li» &gt; Cl «R:Cl» pm. Sıra: <b>Na &gt; Li &gt; Cl &gt; F</b> («R:Na» &gt; «R:Li» &gt; «R:Cl» &gt; «R:F» pm).<div class="why">Çapraz konumda iki etmen ters yönde etki eder (Cl'de bir katman fazla ama 14 proton fazla); hangisinin baskın olduğunu ölçüm söyler.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · ₇N, ₈O, ₁₅P ve ₁₇Cl atomlarını elektronegatifliğe göre büyükten küçüğe sırala</h3>
    <ol class="steps">
      <li>N ile O aynı periyotta: <b>O &gt; N</b>. P ile Cl aynı periyotta: <b>Cl &gt; P</b>.<div class="why">Periyotta sağa proton sayısı artar, atom küçülür; bağdaki elektronlar daha güçlü çekilir.</div></li>
      <li>N ile P aynı grupta (5A): <b>N &gt; P</b>.<div class="why">Grupta aşağı katman sayısı artar; bağdaki elektronlar çekirdekten uzaklaşır.</div></li>
      <li>O ile Cl ve N ile Cl çapraz konumda; değerlere bakılır: O «EN:O» &gt; Cl «EN:Cl» &gt; N «EN:N» &gt; P «EN:P». Sıra: <b>O &gt; Cl &gt; N &gt; P</b>.<div class="why">Hafta 8'deki tek ondalıklı değerlerde N ile Cl eşit görünüyordu («EN8:N»). İki ondalıklı veride Cl'nin biraz büyük olduğu görülür: daha ayrıntılı veri, daha kesin yargı sağlar.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · ₃Li, ₄Be, ₅B, ₆C, ₇N ve ₈O atomlarını İE₁'e göre küçükten büyüğe sırala</h3>
    <ol class="steps">
      <li>Genel eğilime göre ilk tahmin: Li &lt; Be &lt; B &lt; C &lt; N &lt; O.<div class="why">Aynı periyotta sağa proton sayısı artar, değerlik elektronu daha güçlü çekilir.</div></li>
      <li>Küresel simetriyle düzelt: Be (2s², küresel simetrik) &gt; B (2p¹); N (2p³, küresel simetrik) &gt; O (2p⁴). Yeni sıra: Li &lt; B &lt; Be &lt; C &lt; O &lt; N.<div class="why">B'nin elektronu daha yüksek enerjili 2p orbitalinden kopar; O'da eşleşmiş iki 2p elektronu birbirini iter.</div></li>
      <li>Veriyle sına: «IE:Li» &lt; «IE:B» &lt; «IE:Be» &lt; «IE:C» &lt; «IE:O» &lt; «IE:N» kJ/mol. Tahmin doğrulandı.<div class="why">Önce etmenlerle tahmin, sonra ölçümle sınama: KİM.9.1.4'ün "geçerli tahmin temelinde yargıya varma" basamağı.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · ₁₁Na⁺, ₉F⁻, ₁₃Al³⁺, ₈O²⁻ ve ₁₂Mg²⁺ taneciklerini yarıçapa göre büyükten küçüğe sırala</h3>
    <ol class="steps">
      <li>Elektron sayıları: Na⁺ 11 − 1 = 10; F⁻ 9 + 1 = 10; Al³⁺ 13 − 3 = 10; O²⁻ 8 + 2 = 10; Mg²⁺ 12 − 2 = 10. Hepsi izoelektroniktir (Ne).<div class="why">Katyonda elektron sayısı = proton sayısı − yük; anyonda proton sayısı + yük.</div></li>
      <li>Proton sayıları 8 (O), 9 (F), 11 (Na), 12 (Mg), 13 (Al). Sıra: <b>O²⁻ &gt; F⁻ &gt; Na⁺ &gt; Mg²⁺ &gt; Al³⁺</b>.<div class="why">Aynı 10 elektron, artan proton sayısıyla daha güçlü çekilir; tanecik küçülür.</div></li>
      <li>Veri: «IR:O²⁻» &gt; «IR:F⁻» &gt; «IR:Na⁺» &gt; «IR:Mg²⁺» &gt; «IR:Al³⁺» pm. O²⁻ yaklaşık «V:o_al» kat Al³⁺ kadardır.<div class="why">5 protonluk fark, aynı elektron bulutunu yarıçapça iki buçuk katından fazla küçültür.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Gizemli X ve Y (ikisi de 3. periyotta): X: «S:Mg:1», «S:Mg:2», «S:Mg:3», «S:Mg:4» · Y: «S:Al:1», «S:Al:2», «S:Al:3», «S:Al:4» kJ/mol</h3>
    <ol class="steps">
      <li>Oranlar: X için ×«RAT:Mg:1», ×«RAT:Mg:2», ×«RAT:Mg:3» → en büyük sıçrama İE₂ → İE₃: 2 değerlik elektronu, <b>X 2A (Mg)</b>. Y için ×«RAT:Al:1», ×«RAT:Al:2», ×«RAT:Al:3» → en büyük İE₃ → İE₄: <b>Y 3A (Al)</b>.<div class="why">En büyük oran iç katmana geçilen yerdir; mutlak farka değil orana bakılır.</div></li>
      <li>Y, X'in sağında olduğu hâlde İE₁(X) = «S:Mg:1» &gt; İE₁(Y) = «S:Al:1». Kural çiğnenmedi: X'in 3s² dizilimi küresel simetrik; Y'nin koparılan elektronu tek başına, daha yüksek enerjili 3p'de.<div class="why">Genel eğilim ile küresel simetri birlikte kullanılır; düzensizlik açıklanabiliyorsa veri eğilimi çürütmez.</div></li>
      <li>Kararlı iyonlar X²⁺ ve Y³⁺; ikisi de 10 elektronlu. Y³⁺ (13 proton) daha küçük: «IR:Mg²⁺» &gt; «IR:Al³⁺» pm. Oluşum enerjileri: X²⁺ için «S:Mg:1» + «S:Mg:2» = «V:mg2», Y³⁺ için «V:al3» kJ/mol.<div class="why">Daha çok elektron koparmak daha çok enerji ister; izoelektronik iyonlarda proton sayısı büyük olan küçüktür.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · 2. periyot verisinden 3. periyot için tahmin: önerme kur, ayıkla, sına</h3>
    <ol class="steps">
      <li>Veri: Be «IE:Be» &gt; B «IE:B»; N «IE:N» &gt; O «IE:O». Önerme A: "2p orbitalleri 2s'den yüksek enerjilidir; küresel simetrik dizilimler görece kararlıdır." Önerme B: "B ve O atomları Be ve N'den büyük olduğu için elektronlarını kolay verir." Kovalent yarıçaplar: B «R:B» &lt; Be «R:Be», O «R:O» &lt; N «R:N» pm. Önerme B veriyle çelişir, <b>geçersizdir</b>; A geçerlidir.<div class="why">Bir önermeyi kabul etmeden önce eldeki bütün verilerle çelişip çelişmediğine bakılır.</div></li>
      <li>Tahmin: 3. periyotta aynı dizilim desenleri tekrarlanır (3s², 3p¹, 3p³, 3p⁴). Önerme A'ya göre <b>Mg &gt; Al</b> ve <b>P &gt; S</b> beklenir.<div class="why">Geçerli bir tahmin geçerli bir önermeye dayanır; tahmin sınanmadan yargı kesinleşmez.</div></li>
      <li>Sınama: Mg «IE:Mg» &gt; Al «IE:Al»; P «IE:P» &gt; S «IE:S». Tahmin doğrulandı. Ama farklar eşit değil: Be − B = «V:bebd», Mg − Al = «V:mgal», N − O = «V:nod», P − S = «V:psd» kJ/mol. "Fark her yerde aynı büyüklüktedir" demek veriye dayanmayan bir ek iddia olurdu.<div class="why">Yargı yalnız verinin desteklediği kadar ileri gider: düzensizliğin <b>yönü</b> doğrulandı, <b>büyüklüğü</b> için ayrı veri gerekir.</div></li>
    </ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir. Yarıçaplar kovalent yarıçap, elektronegatiflikler Pauling değeridir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Etmenler</b>Katman sayısı (grupta aşağı artar), çekirdekteki proton sayısı (periyotta sağa artar), elektronlar arası itme ve küresel simetri. Soru hep aynı: değerlik elektronları çekirdeğe ne kadar yakın, ne kadar güçlü çekiliyor?</div>
    <div class="card"><b>Atom yarıçapı ve izoelektronik</b>Periyotta sağa küçülür, grupta aşağı büyür (H «R:H» … K «R:K» pm, kovalent). Aynı tür veri karşılaştırılır. İzoelektronik taneciklerde proton sayısı arttıkça küçülür: O²⁻ &gt; F⁻ &gt; Na⁺ &gt; Mg²⁺ &gt; Al³⁺.</div>
    <div class="card"><b>İyonlaşma enerjisi</b>Grupta aşağı azalır, periyotta sağa genel olarak artar; 2A &gt; 3A ve 5A &gt; 6A düzensizlikleri küresel simetriden gelir. Ardışık İE'de en büyük oran (sıçrama) değerlik elektronu sayısını, grubu ve kararlı iyonu verir.</div>
    <div class="card"><b>Elektronegatiflik ve veriyle akıl yürütme</b>Birimsiz Pauling ölçeği; sağ üste artar (F «EN:F»), sol alta azalır (K «EN:K»); soy gazlara değer verilmez. Çaprazda veri karar verir. Bir önerme veriyle desteklenebilir, çelişebilir ya da veriden hiç çıkmayabilir (dayanaksız).</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Periyotta soldan sağa elektron eklendiği için atomun büyüdüğünü sanmak. Katman sayısı aynı kalır, proton sayısı artar; atom küçülür.</li>
    <li>İzoelektronik taneciklerde atomların boyutuna bakmak (Na⁺ &gt; F⁻ sanmak). Aynı elektron sayısında proton sayısı büyük olan küçüktür: F⁻ &gt; Na⁺.</li>
    <li>İE₁'in periyotta her adımda arttığını sanmak. Be &gt; B, N &gt; O, Mg &gt; Al ve P &gt; S düzensizlikleri küresel simetriyle açıklanır.</li>
    <li>Ardışık iyonlaşma enerjilerinde en büyük değere ya da ilk büyük artışa bakmak. Değerlik elektronunu en büyük <b>oran</b> (sıçrama) gösterir.</li>
    <li>Veriden çıkmayan bir önermeyi veriye dayalı sanmak: bağıl enerji diyagramından uzaklık ya da fark büyüklüğü okumak, hidrojen verisini çok elektronlu atomlara genellemek, farklı türden yarıçapları karşılaştırmak.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Hafta 11: <b>Kimya Hayattır II</b>. Evde, laboratuvarda, sanayide ve tarımda kimyasal madde kullanımından doğan problemleri çözmeyi çalışacak ve Tema 1'i bütünleştireceğiz. Bu haftaki klor örneği iyi bir başlangıç: bir maddenin özelliklerini bilmek, onu güvenli kullanmanın ilk adımıdır. Hazırlık: evinde etiketinde tehlike işareti olan iki ürün bul ve içindeki etken maddeyi not et. <b>AD-2 (Ara Değerlendirme 2)</b> Hafta 12'den sonra yapılacak ve Hafta 5–12'yi kapsayacak; bu haftanın "Üç özellik bir arada" tablosu ve "Sık yapılan 5 hata" listesi iyi bir tekrar kaynağıdır.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
SEC=SEC.replace('@@TBL_R@@',TBL_R).replace('@@TBL_IE@@',TBL_IE).replace('@@TBL_EN@@',TBL_EN).replace('@@TBL_ISO@@',TBL_ISO).replace('@@TBL_SUCC@@',TBL_SUCC)
assert '@@' not in SEC
SEC=TK(SEC)

# =====================================================================
# 3) Hatırlatma ve test
# =====================================================================
MINI_L=[
 {"s":"<span class=\"tag\">Geçen hafta</span> Aşağıdaki taneciklerden hangisi ₁₀Ne atomu ile izoelektroniktir?","o":["₁₂Mg²⁺","₁₇Cl⁻","₁₉K⁺","₁₁Na"],"a":0,
  "e":"Mg²⁺: 12 − 2 = 10 elektron, neonla aynı (1s² 2s² 2p⁶). Cl⁻ (17 + 1) ve K⁺ (19 − 1) 18 elektronludur, argonla izoelektroniktir; nötr Na atomunda 11 elektron vardır. Bu hafta: izoelektronik taneciklerde proton sayısı arttıkça yarıçap küçülür."},
 {"s":"<span class=\"tag\">2 hafta önce</span> Aşağıdaki elementlerden hangisinin elektronegatifliği en büyüktür?","o":["F","Cl","O","Ne"],"a":0,
  "e":"Elektronegatiflik sağ üste doğru artar; en büyük değer flordadır (Pauling «EN:F»). Cl («EN:Cl») F'nin altında, O («EN:O») F'nin solundadır. Ne soy gazdır, bileşik oluşturmadığı için elektronegatiflik değeri verilmez."},
 {"s":"<span class=\"tag\">6 hafta önce</span> Çok elektronlu atomlarda n + l kuralına göre aşağıdaki orbitallerden hangisi 3d orbitallerinden <b>önce</b> dolar?","o":["4s","4p","4d","5s"],"a":0,
  "e":"n + l: 4s = 4 + 0 = 4, 3d = 3 + 2 = 5 → 4s önce dolar. 4p (4 + 1 = 5) ve 5s (5 + 0 = 5) 3d ile eşit toplamlıdır; eşitlikte n'si küçük olan (3d) önce dolar. 4d (4 + 2 = 6) daha sonradır. Bu hafta: bu bağıl enerji sırası iyonlaşma enerjisi verileriyle sınanır."}]

QUIZ_L=[
 # --- temel (4) ---
 {"s":"Periyodik özellikleri etkileyen etmenlerle ilgili aşağıdakilerden hangisi doğrudur?","o":["Grupta aşağı inildikçe katman sayısı artar; değerlik elektronları çekirdekten uzaklaşır","Periyotta soldan sağa katman sayısı artar; bu yüzden atom yarıçapı küçülür","Periyotta soldan sağa proton sayısı azalır; elektronlar giderek daha zayıf çekilir","Grupta aşağı inildikçe proton sayısı azaldığı için iyonlaşma enerjisi azalır"],"a":0,
  "e":"Grupta aşağı her adımda bir katman eklenir; değerlik elektronları çekirdekten uzaklaşır, yarıçap büyür, İE ve elektronegatiflik azalır. Periyotta sağa katman sayısı değişmez, proton sayısı artar (azalmaz). Grupta aşağı proton sayısı artar; İE'nin azalmasının nedeni katman sayısının artmasıdır."},
 {"s":"<b>Bilgi:</b> Pauling elektronegatiflikleri: Na «EN:Na» · Mg «EN:Mg» · Cl «EN:Cl» · F «EN:F».<br>Bu bilgilere göre aşağıdakilerden hangisi doğrudur?","o":["Elektronegatiflik sırası F &gt; Cl &gt; Mg &gt; Na'dır","Elektronegatiflik grupta aşağı arttığı için Cl'ninki F'ninkinden büyüktür","Elektronegatifliğin birimi kJ/mol'dür","Ar, Cl'nin sağında olduğu için 3. periyodun en elektronegatif elementidir"],"a":0,
  "e":"Verilen değerlere göre F («EN:F») &gt; Cl («EN:Cl») &gt; Mg («EN:Mg») &gt; Na («EN:Na»). Elektronegatiflik grupta aşağı azalır; birimsizdir; Ar soy gazdır ve bileşik oluşturmadığı için değer verilmez. 3. periyodun en elektronegatif elementi Cl'dir."},
 {"s":'Aşağıdaki çiftlerin hangisinde birinci taneciğin yarıçapı ikincininkinden büyüktür? (₁₁Na, ₁₂Mg, ₁₇Cl, ₁₉K)',"o":['K⁺ ile Na⁺','Na⁺ ile Na','Mg²⁺ ile Na⁺','Cl ile Cl⁻'],"a":0,"e":"K⁺ (18 e⁻, 3 katman) Na⁺'dan (10 e⁻, 2 katman) büyüktür: ≈ «IR:K⁺» &gt; «IR:Na⁺» pm. Katyon, elektron kaybettiği atomdan küçüktür (Na⁺ &lt; Na); anyon, atomundan büyüktür (Cl &lt; Cl⁻). İzoelektronik Mg²⁺ ile Na⁺'dan proton sayısı büyük olan Mg²⁺ küçüktür: «IR:Mg²⁺» &lt; «IR:Na⁺» pm."},
 {"s":"X elementinin ardışık iyonlaşma enerjileri (kJ/mol): «S:Ca:1» · «S:Ca:2» · «S:Ca:3» · «S:Ca:4».<br>X ile ilgili aşağıdakilerden hangisi doğrudur?","o":["2 değerlik elektronu vardır; kararlı iyonu X²⁺'dır","4 değerlik elektronu vardır; kararlı iyonu X⁴⁺'dır","1 değerlik elektronu vardır; kararlı iyonu X⁺'dır","3 değerlik elektronu vardır; kararlı iyonu X³⁺'tür"],"a":0,
  "e":"Oranlar: «S:Ca:2»/«S:Ca:1» ≈ «RAT:Ca:1», «S:Ca:3»/«S:Ca:2» ≈ «RAT:Ca:2», «S:Ca:4»/«S:Ca:3» ≈ «RAT:Ca:3». En büyük sıçrama İE₂ → İE₃ arasında: üçüncü elektron iç katmandan koparılır. X'in 2 değerlik elektronu vardır, 2A grubundadır, kararlı iyonu X²⁺'dır (değerler Ca'nınkilerdir). Dört değer verilmesi dört değerlik elektronu demek değildir."},
 # --- orta (5) ---
 {"s":'<b>Önerme:</b> "Aynı katmanda np orbitalleri ns orbitalinden yüksek enerjilidir." Bu önerme ₄Be ve ₅B ölçümleriyle desteklenmiştir.<br>Bu önermeye dayanarak 3. periyot için yapılabilecek <b>geçerli tahmin</b> hangisidir?',"o":["₁₃Al'nin İE₁'i, ₁₂Mg'ninkinden küçük olmalıdır","₁₃Al'nin İE₁'i, periyotta sağda olduğu için ₁₂Mg'ninkinden büyük olmalıdır","₁₁Na'nın İE₁'i, ₁₂Mg'ninkinden büyük olmalıdır",'Mg ile Al arasındaki İE₁ farkı, Be ile B arasındaki farka eşit olmalıdır'],"a":0,"e":"Mg: [Ne] 3s² (koparılan elektron 3s'te); Al: [Ne] 3s² 3p¹ (koparılan elektron 3p'de). Önerme 3p'nin 3s'ten yüksek enerjili olduğunu söylediğine göre Al'nin elektronu daha kolay kopmalıdır. Ölçüm: Al «IE:Al» &lt; Mg «IE:Mg» kJ/mol; tahmin doğrulandı. Genel eğilim bu düzensizliği açıklamaz. Na ile Mg'de elektron aynı alt kabuktan (3s) kopar; önerme bu çift için bir şey söylemez (ölçüm: Na «IE:Na» &lt; Mg). Önerme farkların büyüklüğü hakkında da bir şey söylemez; eşitlik iddiası dayanaksızdır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Telefonlardaki lityum iyon pillerde lityum atomları değerlik elektronunu vererek Li⁺ iyonuna dönüşür. 1A grubundaki üç element için kovalent yarıçap, İE₁ ve elektronegatiflik:<br>Li: «R:Li» pm · «IE:Li» kJ/mol · «EN:Li»<br>Na: «R:Na» pm · «IE:Na» kJ/mol · «EN:Na»<br>K: «R:K» pm · «IE:K» kJ/mol · «EN:K»<br>Bu verilerden aşağıdaki sonuçlardan hangisi çıkarılabilir?","o":["Grupta aşağı atom büyüdükçe İE₁ ve elektronegatiflik azalır","Li en küçük atom olduğu için değerlik elektronunu en kolay verir","K atomu en büyük olduğu için elektronegatifliği en büyüktür","İE₁ değerleri farklı olduğu için değerlik elektron sayıları da farklıdır"],"a":0,
  "e":"Yarıçap Li → Na → K büyürken İE₁ ve elektronegatiflik azalır: değerlik elektronu çekirdekten uzaklaştıkça zayıf çekilir. Elektronunu en kolay veren K'dir (İE₁ en küçük); K'nin elektronegatifliği en küçüktür; üçü de 1A'dadır ve birer değerlik elektronu vardır."},
 {"s":"Aynı periyottaki X, Y ve Z elementlerinin kovalent yarıçapları sırasıyla «R:Na», «R:Si» ve «R:Cl» pm'dir.<br>Bu elementlerle ilgili aşağıdakilerden hangisi doğrudur?","o":["Elektronegatifliği en büyük olan Z, İE₁'i en küçük olan X'tir","Proton sayısı en büyük olan X, elektronegatifliği en küçük olan Z'dir","İE₁'i en büyük olan X, atomu en büyük olan ise Z'dir","Katman sayıları aynı olduğu için üçünün elektronegatifliği eşittir"],"a":0,
  "e":"Aynı periyotta yarıçap sağa küçülür: X en solda, Z en sağdadır. Z'nin proton sayısı en büyüktür, değerlik elektronları en güçlü çekilir: elektronegatifliği ve İE₁'i en büyüktür. X'in İE₁'i en küçüktür (değerler Na, Si ve Cl'ninkilerdir: İE₁ «IE:Na», «IE:Si», «IE:Cl» kJ/mol). Aynı katman sayısı eşit elektronegatiflik anlamına gelmez."},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Muzda ve sporcu içeceklerinde potasyum, K⁺ iyonu hâlinde bulunur. ₁₉K: 1s² 2s² 2p⁶ 3s² 3p⁶ 4s¹.<br>Yalnız bu dizilime bakarak potasyumun ardışık iyonlaşma enerjilerinde en büyük sıçramanın nerede olması beklenir?',"o":['İE₁ ile İE₂ arasında; ikinci elektron iç katmandan (3p) koparılır','İE₂ ile İE₃ arasında; potasyum iki elektron vererek kararlı olur','İE₄ ile İE₅ arasında; potasyum atomunda dört katman vardır','Hiçbir yerde; ardışık değerler eşit aralıklarla artar'],"a":0,"e":"K'nin tek değerlik elektronu 4s¹'dedir; ikinci elektron argonla aynı dizilime ulaşmış iç katmandan (3p⁶) koparılır. Veri tahmini doğrular: «S:K:1» · «S:K:2» · «S:K:3» kJ/mol; İE₂/İE₁ ≈ «RAT:K:1», İE₃/İE₂ ≈ «RAT:K:2». Sıçramanın yeri katman sayısını değil değerlik elektronu sayısını gösterir. Ardışık iyonlaşma enerjileri hep artar ama eşit aralıklarla artmaz."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Suyun moleküllerinde O–H bağları, yemeklik yağların moleküllerinde ise çoğunlukla C–H bağları bulunur. Pauling elektronegatiflikleri: H «EN:H» · C «EN:C» · O «EN:O».<br>Bu bağlarla ilgili aşağıdakilerden hangisi doğrudur?","o":["O–H bağında ortak elektronlar belirgin biçimde O'ya kayar; C–H bağında kayma çok azdır","C–H bağında ortak elektron çifti H atomuna daha yakındır","O–H bağında ortak elektronlar H'ye kayar; çünkü H atomu daha küçüktür","İki bağda da elektronegatiflik farkı aynı olduğu için kayma aynıdır"],"a":0,
  "e":"Ortak elektron çifti elektronegatifliği büyük olan atoma kayar. O–H: «EN:O» − «EN:H» = «DEN:O:H», çift O'ya belirgin kayar. C–H: «EN:C» − «EN:H» = «DEN:C:H», C biraz daha elektronegatiftir, kayma çok azdır ve C'ye doğrudur. Atomun küçük olması tek başına karar vermez; karar elektronegatiflik değerlerindedir."},
 # --- fen lisesi (3) ---
 {"s":"Aynı periyottaki X, Y ve Z elementlerinin ardışık iyonlaşma enerjileri (kJ/mol):<br>X: «S:Na:1» · «S:Na:2»<br>Y: «S:Mg:1» · «S:Mg:2» · «S:Mg:3»<br>Z: «S:Al:1» · «S:Al:2» · «S:Al:3» · «S:Al:4»<br>Buna göre aşağıdakilerden hangisi doğrudur?","o":["Kararlı iyonları X⁺, Y²⁺ ve Z³⁺ olup bunların en büyüğü X⁺'dır","İE₁'i en küçük olan X'in atom yarıçapı üçü arasında en küçüktür","Y'nin İE₁'i Z'ninkinden büyük olduğu için Y, Z'nin sağındadır","Z³⁺ iyonu, kendisiyle aynı elektron sayısına sahip X⁺'dan büyüktür"],"a":0,
  "e":"En büyük oranlar: X'te İE₁ → İE₂ (×«RAT:Na:1»), Y'de İE₂ → İE₃ (×«RAT:Mg:2»), Z'de İE₃ → İE₄ (×«RAT:Al:3»): X 1A, Y 2A, Z 3A; iyonlar X⁺, Y²⁺, Z³⁺. Üçü de 10 elektronludur; proton sayısı en küçük olan X⁺ en büyüktür (değerler Na⁺ «IR:Na⁺», Mg²⁺ «IR:Mg²⁺», Al³⁺ «IR:Al³⁺» pm). X en solda olduğu için atomu en büyüktür. Y'nin İE₁'inin büyük olması küresel simetriden (3s²) gelir; Y, Z'nin solundadır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Vücudumuzda sinir iletiminde K⁺, kas kasılmasında Ca²⁺ iyonları görev alır; mide özsuyundaki asit ise Cl⁻ iyonu içerir. ₁₆S²⁻, ₁₇Cl⁻, ₁₉K⁺ ve ₂₀Ca²⁺ iyonlarının hepsinde 18 elektron vardır.<br>Bu iyonların yarıçaplarının büyükten küçüğe sıralanışı hangisidir?","o":["S²⁻ &gt; Cl⁻ &gt; K⁺ &gt; Ca²⁺","Ca²⁺ &gt; K⁺ &gt; Cl⁻ &gt; S²⁻","K⁺ &gt; Ca²⁺ &gt; S²⁻ &gt; Cl⁻","Cl⁻ &gt; S²⁻ &gt; Ca²⁺ &gt; K⁺"],"a":0,
  "e":"Dört iyon da argonla izoelektroniktir; proton sayısı 16 → 20 arttıkça aynı 18 elektron daha güçlü çekilir. Yarıçaplar ≈ «IR:S²⁻», «IR:Cl⁻», «IR:K⁺», «IR:Ca²⁺» pm. K ve Ca atomlarının 4 katmanlı olması iyonlarına geçmez: K⁺ ve Ca²⁺ 4s elektronlarını vermiştir, 3 katmanlıdır."},
 {"s":"<b>Bilgi:</b> Çok elektronlu atomlarda orbitallerin bağıl enerji sırası: 1s &lt; 2s &lt; 2p &lt; 3s &lt; 3p &lt; 4s &lt; 3d. Aynı alt kabuktaki orbitallerin enerjileri eşittir. Bu bilgi yalnız sırayı verir; enerji değerlerini vermez.<br>Aşağıdaki çıkarımlardan hangisi bu bağıl enerji verisine <b>dayanılarak yapılamaz</b> (veriden çıkmaz)?","o":["3s ile 3p arasındaki enerji farkı, 1s ile 2s arasındaki farka eşittir","₂₀Ca atomunun son iki elektronu 3d yerine 4s orbitaline yerleşir","Aynı katmandaki 3s ve 3p orbitallerinin enerjileri birbirinden farklıdır","2s orbitalindeki bir elektronun enerjisi 3s'dekinden düşüktür"],"a":0,
  "e":"Veri yalnız enerji sırasını verir; iki farkın büyüklüğünü karşılaştırmak için sayısal değer gerekir. Bu çıkarım <b>dayanaksızdır</b>: veri bu konuda bilgi vermez (gerçekte de 1s-2s farkı çok daha büyüktür). Diğer üçü sıradan doğrudan çıkar: 4s, 3d'den düşüktür (Ca: [Ar] 4s²); 3s &lt; 3p; 2s &lt; 3s."},
 # --- açık uçlu (2) ---
 {"open":True,"s":"<b>Veri:</b> İE₁ (kJ/mol) · 2. periyot: Li «IE:Li», Be «IE:Be», B «IE:B», C «IE:C», N «IE:N», O «IE:O», F «IE:F», Ne «IE:Ne» · 3. periyot: Na «IE:Na», Mg «IE:Mg», Al «IE:Al», Si «IE:Si», P «IE:P», S «IE:S», Cl «IE:Cl», Ar «IE:Ar».<br>(a) İki periyotta da genel artışı bozan düşüşleri yaz. (b) Bu düşüşleri küresel simetri kavramıyla açıkla. (c) Bu veriler orbitallerin bağıl enerjileri hakkında hangi önermeyi destekler? Bu verilerden <b>çıkmayan</b> (dayanaksız) bir önerme örneği de yaz.",
  "ans":"(a) Be → B («IE:Be» → «IE:B»), N → O («IE:N» → «IE:O»), Mg → Al («IE:Mg» → «IE:Al»), P → S («IE:P» → «IE:S»). (b) Be ve Mg'nin son alt kabuğu ns² (tam dolu), N ve P'nin np³ (yarı dolu): küresel simetrik ve görece kararlı. B ve Al'de koparılan elektron tek başına np'dedir; O ve S'de np⁴'teki eşleşmiş iki elektron birbirini iter; bu elektronlar daha kolay kopar. (c) Destekler: aynı katmanda np orbitalleri ns'den yüksek enerjilidir (B'nin İE₁'i Be'ninkinden küçük). Dayanaksız örnek: 'P ile S arasındaki fark Be ile B arasındaki farka eşittir' (veri tersini gösterir: «V:psd» ve «V:bebd» kJ/mol) ya da 'orbitallerin çekirdeğe uzaklıkları şöyledir' gibi uzaklık iddiaları; veri yalnız koparma enerjisini verir."},
 {"open":True,"s":"<b>Veri:</b> Na: kovalent yarıçap «R:Na» pm, İE₁ «IE:Na» kJ/mol, elektronegatiflik «EN:Na» · Mg: «R:Mg» pm, «IE:Mg» kJ/mol, «EN:Mg» · Cl: «R:Cl» pm, «IE:Cl» kJ/mol, «EN:Cl».<br>(a) Yarıçap ile İE₁ ve elektronegatiflik arasındaki ilişkiyi yaz. (b) Bu ilişkinin nedenini etmenlerle (katman sayısı, proton sayısı) açıkla. (c) Na⁺ ve Cl⁻ iyonları hangi soy gazlarla izoelektroniktir? Na⁺ ile Mg²⁺ iyonlarından hangisi daha büyüktür, neden?",
  "ans":"(a) Aynı periyotta yarıçap küçüldükçe (Na → Mg → Cl) İE₁ ve elektronegatiflik büyür: ters ilişki. (b) Üçü de 3 katmanlıdır; proton sayısı 11 → 12 → 17 artar ve değerlik elektronları aynı katmanda giderek daha güçlü çekilir: atom küçülür, elektron koparmak zorlaşır, bağdaki elektronlar daha güçlü çekilir. (c) Na⁺ (10 e⁻) neonla, Cl⁻ (18 e⁻) argonla izoelektroniktir. Na⁺ ile Mg²⁺ izoelektroniktir (10 e⁻); Mg²⁺'nın proton sayısı (12) büyük olduğu için daha küçüktür: Na⁺ ≈ «IR:Na⁺» &gt; Mg²⁺ ≈ «IR:Mg²⁺» pm."}]
MINI_L=TKall(MINI_L);QUIZ_L=TKall(QUIZ_L)

# --- yapı denetimi ---
mc=[q for q in QUIZ_L if not q.get('open')]
assert len(QUIZ_L)==14 and len(mc)==12 and sum(1 for q in QUIZ_L if q.get('open'))==2 and len(MINI_L)==3
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc+MINI_L) and all(q.get('e') for q in mc+MINI_L)
assert all(q.get('ans') for q in QUIZ_L if q.get('open'))
plain_=lambda s:_html.unescape(re.sub(r'<[^>]+>','',s))
_longest=sum(1 for q in mc if all(len(plain_(q['o'][0]))>len(plain_(o)) for o in q['o'][1:]))
assert _longest<=4,('doğru seçenek en uzun',_longest)
# --- sayısal / olgusal cevapların yeniden hesaplanması ---
assert Z('Mg')-2==10 and Z('Cl')+1==18 and Z('K')-1==18 and Z('Na')==11                                      # MINI 0
assert max(EN,key=EN.get)=='F' and 'Ne' not in EN                                                              # MINI 1
nl=lambda o:(int(o[0])+{'s':0,'p':1,'d':2}[o[1]],int(o[0]))
assert nl('4s')<nl('3d')<nl('4p') and nl('3d')<nl('5s') and nl('3d')<nl('4d')                                  # MINI 2
assert sorted(['Na','Mg','Cl','F'],key=lambda s:-EN[s])==['F','Cl','Mg','Na']                                   # Q1
assert IR['K⁺']>IR['Na⁺'] and IR['Mg²⁺']<IR['Na⁺']                                                       # Q2
assert JUMP['Ca']==2                                                                                            # Q3
assert IE1['Be']>IE1['B'] and Z('B')>Z('Be') and RCOV['B']<RCOV['Be'] and ksym(4) and not ksym(5)             # Q4
assert RCOV['Li']<RCOV['Na']<RCOV['K'] and IE1['Li']>IE1['Na']>IE1['K'] and EN['Li']>EN['Na']>EN['K']          # Q5
_x={'X':'Na','Y':'Si','Z':'Cl'};assert all(pos(Z(s))[0]==3 for s in _x.values())                              # Q6
assert max(_x,key=lambda k:EN[_x[k]])=='Z' and min(_x,key=lambda k:IE1[_x[k]])=='X' and max(_x,key=lambda k:Z(_x[k]))=='Z'
assert JUMP['Mg']==2 and round(SUCC['Mg'][2]/SUCC['Mg'][1])==5                                                 # Q7
assert EN['O']>EN['H'] and EN['C']>EN['H'] and DENv('O','H')>3*DENv('C','H')                                  # Q8
assert [JUMP[s] for s in ['Na','Mg','Al']]==[1,2,3] and IR['Na⁺']>IR['Mg²⁺']>IR['Al³⁺'] and RCOV['Na']>RCOV['Mg']>RCOV['Al']  # Q9
assert [n for n,_ in sorted(ISO18,key=lambda t:-IR[t[0]])]==['S²⁻','Cl⁻','K⁺','Ca²⁺']                         # Q10
assert nl('4s')<nl('3d') and nl('3s')<nl('3p') and nl('2s')<nl('3s')                                           # Q11
# --- program sınırı: elektron ilgisi ve metalik özellik yalnız t2'deki tek cümlede ---
ALLQ=J(QUIZ_L)+J(MINI_L)
assert SEC.lower().count('elektron ilgi')==1 and SEC.lower().count('metalik özellik')==1
assert 'elektron ilgi' not in ALLQ.lower() and 'metalik özellik' not in ALLQ.lower() and 'metalik' not in ALLQ.lower()
# --- Fen lisesi derinliği kutusuna özgü terimler test/mini sorularında yok ---
assert SEC.count('Fen lisesi derinliği (program dışı)')==1
for w in ['1932','Allred','Mulliken','Allen','bağ enerji']: assert w not in ALLQ,w
# --- H11 konusu testte yok ---
assert not any(w in ALLQ for w in ['GHS','piktogram','KBRN'])
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# =====================================================================
# 4) Simülasyon verileri
# =====================================================================
E10={}
for s in SYM20:
    z=Z(s);p,g=pos(z)
    val=[[o,k] for o,k in cfg(z) if int(o[0])==p]
    if p in (2,3) and len(val)==1: val.append([f'{p}p',0])
    E10[s]={'z':z,'p':p,'g':g,'ad':ADI[s],'r':RCOV.get(s),'ie':IE1[s],'en':EN.get(s),'conf':cstr(z),'val':val,'ks':ksym(z)}
assert E10['Be']['val']==[['2s',2],['2p',0]] and E10['O']['val']==[['2s',2],['2p',4]] and E10['K']['val']==[['4s',1]] and E10['He']['val']==[['1s',2]]
# İE₁ grafiği: her Z için önceki elemente göre değişimin nedeni (veriden üretilir)
KSD=[]
for i,s in enumerate(SYM20):
    if i==0: KSD.append({'drop':False,'why':'','txt':'İlk element: bir proton, bir elektron. İE₁ ≈ '+str(IE1[s])+' kJ/mol.'});continue
    a=SYM20[i-1];pa,ga=pos(Z(a));ps,gs=pos(Z(s));d=IE1[s]-IE1[a]
    if d>0:
        assert ps==pa
        t=f'{a} → {s}: artış ({IE1[a]} → {IE1[s]}). Aynı katman, proton sayısı {Z(a)} → {Z(s)}: değerlik elektronu daha güçlü çekiliyor.'
        KSD.append({'drop':False,'why':'','txt':t})
    elif ps>pa:
        t=f'{a} → {s}: büyük düşüş ({IE1[a]} → {IE1[s]}). Yeni katman: {s} atomunun değerlik elektronu {ps}. katmanda, çekirdekten çok daha uzakta.'
        KSD.append({'drop':True,'why':'yeni','txt':t})
    else:
        assert (a,s) in EXC and ksym(Z(a)) and not ksym(Z(s))
        if ga==2: t=f'{a} → {s}: düşüş ({IE1[a]} → {IE1[s]}). {a} atomunun ns² dizilimi küresel simetrik; {s} atomundan koparılan elektron tek başına, daha yüksek enerjili np orbitalinde.'
        else: t=f'{a} → {s}: düşüş ({IE1[a]} → {IE1[s]}). {a} atomunun np³ dizilimi yarı dolu, küresel simetrik; {s} atomunda bir np orbitalindeki eşleşmiş iki elektron birbirini itiyor, biri daha kolay kopuyor.'
        KSD.append({'drop':True,'why':'ks','txt':t})
assert [SYM20[i] for i,d in enumerate(KSD) if d['why']=='yeni']==['Li','Na','K'] and [SYM20[i] for i,d in enumerate(KSD) if d['why']=='ks']==['B','O','Al','S']
# Ardışık İE simülasyonu
AIORD=['Li','Be','B','C','Na','Mg','Al','Si','K','Ca']
AIMYS=['Al','Ca','B','Na','Si','Be','K','Mg','C','Li']
assert sorted(AIORD)==sorted(AIMYS)==sorted(SUCC)
AID={s:{'v':SUCC[s],'j':JUMP[s],'ion':ION[s],'grp':GN[JUMP[s]-1]} for s in AIORD}
# Önerme ayıklayıcı (KİM.9.1.4)
VDR=[
 {'title':'Veri 1 · Çok elektronlu bir atomda (ör. ₁₉K) orbitallerin bağıl enerjileri (ölçeksiz)','kind':'multi','st':[
   {'t':'2p orbitallerinin enerjisi 2s orbitalininkinden yüksektir.','k':'g','why':'Diyagramda 2p, 2s\'nin üstündedir.'},
   {'t':'₁₉K atomunun 19. elektronu 3d yerine 4s orbitaline yerleşir.','k':'g','why':'Diyagramda 4s, 3d\'nin altındadır; elektronlar önce düşük enerjili orbitale yerleşir (Aufbau). K: [Ar] 4s¹.'},
   {'t':'Üç 2p orbitalinin enerjileri birbirinden farklıdır.','k':'x','why':'Üç 2p kutusu diyagramda aynı yüksekliktedir: aynı alt kabuktaki orbitaller eşit enerjilidir.'},
   {'t':'Bu atomda bir orbitalin enerjisi yalnız katman numarasına (n) bağlıdır.','k':'x','why':'Aynı n\'deki 3s, 3p ve 3d farklı yüksekliktedir; üstelik 4s, 3d\'nin altındadır. Veri bu önermeyle çelişir.'},
   {'t':'3d orbitalindeki bir elektron çekirdeğe 4s\'deki bir elektrondan daha uzaktır.','k':'d','why':'Diyagram enerji sırasını verir, uzaklığı vermez. (Gerçekte 3d elektronları ortalamada 4s\'dekilerden çekirdeğe daha yakındır; yani önerme yanlıştır da.)'},
   {'t':'3p ile 4s arasındaki enerji farkı, 2s ile 2p arasındakinin iki katıdır.','k':'d','why':'Diyagram ölçeksizdir; yalnız sırayı gösterir. Farkların büyüklüğü için sayısal veri gerekir.'}]},
 {'title':'Veri 2 · Hidrojen atomunda (tek elektron) orbitallerin bağıl enerjileri (ölçeksiz)','kind':'h','st':[
   {'t':'Hidrojen atomunda 2s ve 2p orbitalleri aynı enerjidedir.','k':'g','why':'Diyagramda 2s ve 2p aynı yüksekliktedir.'},
   {'t':'Hidrojen atomunda 3d orbitali 3s orbitalinden yüksek enerjilidir.','k':'x','why':'Hidrojende 3s, 3p ve 3d aynı yüksekliktedir; enerji yalnız n\'ye bağlıdır.'},
   {'t':'Temel hâldeki hidrojen atomunun elektronu 1s orbitalindedir; çünkü en düşük enerjili orbital 1s\'dir.','k':'g','why':'Diyagramda 1s en alttadır; tek elektron en düşük enerjili orbitali seçer.'},
   {'t':'Hidrojende 2s ile 2p eşit enerjili olduğuna göre çok elektronlu atomlarda da 2s ile 2p eşit enerjilidir.','k':'d','why':'Veri yalnız tek elektronlu hidrojen atomuna aittir; çok elektronlu atomlara genellenemez. (Veri 1 bunun tersini gösterir: elektronlar arası itme 2s ile 2p\'yi ayırır.)'},
   {'t':'Hidrojen atomunda 2p orbitali 2s orbitalinden daha düşük enerjilidir.','k':'x','why':'Diyagramda ikisi aynı yüksekliktedir; 2p daha düşük değildir.'},
   {'t':'Hidrojenin 1s elektronunu koparmak, helyumunkini koparmaktan daha az enerji ister.','k':'d','why':'Bu veri yalnız hidrojen atomunu gösterir; helyum hakkında bilgi vermez. (Önerme gerçekte doğrudur: İE₁ H «IE:H», He «IE:He» kJ/mol. Ama bu veriden çıkmaz.)'}]},
 {'title':'Veri 3 · 2. periyot İE₁ ölçümleri (kJ/mol) ve dizilimler','kind':'ie','els':['Li','Be','B','C','N','O'],'st':[
   {'t':'B\'nin İE₁\'inin Be\'ninkinden küçük olması, 2p orbitallerinin 2s\'den yüksek enerjili olduğu önermesini destekler.','k':'g','why':'B\'den koparılan elektron 2p\'de, Be\'den koparılan 2s\'dedir; 2p elektronu daha az enerjiyle kopuyor: «IE:B» &lt; «IE:Be».'},
   {'t':'N\'nin İE₁\'inin O\'nunkinden büyük olması, yarı dolu (küresel simetrik) 2p³ dizilimiyle uyumludur.','k':'g','why':'«IE:N» &gt; «IE:O»: yarı dolu 2p³ görece kararlıdır; O\'daki eşleşmiş 2p elektronlarından biri kolay kopar.'},
   {'t':'B\'nin İE₁\'i Be\'ninkinden küçük olduğuna göre B\'nin proton sayısı Be\'ninkinden azdır.','k':'x','why':'Dizilimlerden B\'nin 5, Be\'nin 4 elektronu (nötr atomda proton sayısı kadar) olduğu görülür: B\'nin proton sayısı daha büyüktür.'},
   {'t':'Bu periyotta İE₁ soldan sağa her adımda artar.','k':'x','why':'Be → B ve N → O adımlarında İE₁ azalır; veri önermeyle çelişir.'},
   {'t':'Tablodaki elementler arasında değerlik elektronunu en kolay veren Li\'dir.','k':'g','why':'İE₁ en küçük olan Li\'dir («IE:Li» kJ/mol).'},
   {'t':'Bu veriler, F ve Ne\'nin İE₁ değerlerinin 1500 kJ/mol\'den küçük olduğunu gösterir.','k':'d','why':'Tabloda F ve Ne yok; veri bu konuda bilgi vermez. (Gerçekte F «IE:F», Ne «IE:Ne» kJ/mol: önerme yanlıştır da.)'}]}]
VDR=TKall(VDR)
for R_ in VDR: assert len(R_['st'])==6 and {q['k'] for q in R_['st']}=={'g','x','d'}
assert [sum(1 for q in R_['st'] if q['k']==k) for R_ in VDR for k in 'gxd']==[2,2,2,2,2,2,3,2,1]
assert IE1['B']<IE1['Be'] and IE1['N']>IE1['O'] and Z('B')==5 and min(VDR[2]['els'],key=IE1.get)=='Li' and IE1['H']<IE1['He']
assert any(IE1[a]>IE1[b] for a,b in zip(VDR[2]['els'],VDR[2]['els'][1:]))
VDR[2]['ie']={s:IE1[s] for s in VDR[2]['els']};VDR[2]['conf']={s:cstr(Z(s)) for s in VDR[2]['els']}
# İzoelektronik sıralayıcı
IZS=[{'t':'10 elektronlu dizi (Ne ile izoelektronik)','items':[{'n':n,'p':p,'e':10,'r':IR[n]} for n,p in [('Na⁺',11),('O²⁻',8),('Al³⁺',13),('F⁻',9),('Mg²⁺',12)]],
      'note':'Hepsinde 10 elektron (2 katman) var; proton sayısı 8 → 13 arttıkça aynı elektron bulutu daha güçlü çekilir, tanecik küçülür.'},
     {'t':'18 elektronlu dizi (Ar ile izoelektronik)','items':[{'n':n,'p':p,'e':18,'r':IR[n]} for n,p in [('K⁺',19),('S²⁻',16),('Ca²⁺',20),('Cl⁻',17)]],
      'note':'Hepsinde 18 elektron (3 katman) var; proton sayısı 16 → 20 arttıkça tanecik küçülür. K⁺ ve Ca²⁺ 4s elektronlarını verdiği için 3 katmanlıdır.'},
     {'t':'Karma dizi (izoelektronik değil)','items':[{'n':n,'p':p,'e':e,'r':IR[n]} for n,p,e in [('Na⁺',11,10),('Cl⁻',17,18),('F⁻',9,10),('K⁺',19,18)]],
      'note':'Cl⁻ ve K⁺ 18 elektronlu (3 katman), F⁻ ve Na⁺ 10 elektronlu (2 katman). Önce katman sayısı: 3 katmanlılar büyük. Sonra aynı elektron sayılılar arasında proton sayısı: Cl⁻ &gt; K⁺, F⁻ &gt; Na⁺.'}]
for S_ in IZS:
    for it in S_['items']: assert it['p']-qch(it['n'])==it['e']
    srt=sorted(S_['items'],key=lambda t:-t['r']);assert [t['n'] for t in srt]!=[t['n'] for t in S_['items']]   # düğme sırası cevap sırası değil
    assert len({t['r'] for t in S_['items']})==len(S_['items'])
assert [t['n'] for t in sorted(IZS[2]['items'],key=lambda t:-t['r'])]==MIX

# =====================================================================
# 5) Simülasyon kodu
# =====================================================================
SIM=r"""
/* --- yardımcılar --- */
const SUBD={'0':'₀','1':'₁','2':'₂','3':'₃','4':'₄','5':'₅','6':'₆','7':'₇','8':'₈','9':'₉'};
const subz=s=>String(s).split('').map(c=>SUBD[c]||c).join('');
const tr1=v=>v.toFixed(1).replace('.',',');
const tr2=v=>v.toFixed(2).replace('.',',');
const E10=__E10__,SYM20=__SYM__;
const GAD=g=>g<=2?g+'A':(g-10)+'A';
function stopAll(){}
function arrowTo(svg,x1,y1,x2,y2,col){svg.appendChild(el('line',{x1,y1,x2,y2,stroke:col,'stroke-width':4,'stroke-opacity':.85}));const a=Math.atan2(y2-y1,x2-x1),c=Math.cos(a),sn=Math.sin(a);
  svg.appendChild(el('polygon',{points:[x2+','+y2,(x2-14*c+7*sn)+','+(y2-14*sn-7*c),(x2-14*c-7*sn)+','+(y2-14*sn+7*c)].join(' '),fill:col}));}
/* --- Üç özellik haritası ve ilişki grafiği --- */
const PMCOL={1:0,2:1,13:2,14:3,15:4,16:5,17:6,18:7};
const PMN={r:'Kovalent yarıçap',ie:'İE₁',en:'Elektronegatiflik'},PMU={r:' pm',ie:' kJ/mol',en:''};
const PMB={r:'#pmR',ie:'#pmIE',en:'#pmEN'};
let PM={mode:'r',sel:[],arr:false,rel:false};
function pmV(s,k){const e=E10[s];k=k||PM.mode;return k==='r'?e.r:(k==='ie'?e.ie:e.en);}
function pmF(v,k){k=k||PM.mode;return v==null?'—':(k==='en'?tr2(v):String(v));}
function pmClick(s){if(PM.sel.length>=2)PM.sel=[];if(!PM.sel.includes(s))PM.sel.push(s);pmDraw();}
function pmDraw(){const svg=$('#pmSvg');svg.innerHTML='';
  for(const k in PMB)$(PMB[k]).className=PM.mode===k?'':'alt';
  $('#pmArr').className=PM.arr?'':'alt';$('#pmRel').className=PM.rel?'':'alt';$('#pmRel').textContent=PM.rel?'Haritaya dön':'İlişki grafiği';
  if(PM.rel)pmRelDraw(svg);else pmMapDraw(svg);pmText();}
function pmMapDraw(svg){const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),bad=css('--bad');
  const base=PM.mode==='r'?gd:nv;const vals=SYM20.map(s=>pmV(s)).filter(v=>v!=null);const lo=Math.min(...vals),hi=Math.max(...vals);
  ['1A','2A','3A','4A','5A','6A','7A','8A'].forEach((t,k)=>svg.appendChild(el('text',{x:40+k*70+33,y:20,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink2},t)));
  for(let p=1;p<=4;p++)svg.appendChild(el('text',{x:20,y:28+(p-1)*62+34,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink2},String(p)));
  SYM20.forEach(s=>{const e=E10[s],v=pmV(s),x=40+PMCOL[e.g]*70,y=28+(e.p-1)*62;const t=v==null?0:(v-lo)/(hi-lo);const sel=PM.sel.includes(s);
    const r=el('rect',{x:x,y:y,width:66,height:58,rx:6,fill:v==null?ln:base,'fill-opacity':v==null?.35:(.12+.8*t),stroke:sel?ink:ln,'stroke-width':sel?3:1,style:'cursor:pointer','data-s':s});
    r.addEventListener('click',()=>pmClick(s));svg.appendChild(r);const dark=v!=null&&t>.55;
    svg.appendChild(el('text',{x:x+33,y:y+14,'text-anchor':'middle','font-size':'10',fill:dark?'#fff':ink2,'pointer-events':'none'},subz(e.z)));
    svg.appendChild(el('text',{x:x+33,y:y+33,'text-anchor':'middle','font-size':'16','font-weight':'700',fill:dark?'#fff':ink,'pointer-events':'none'},s));
    svg.appendChild(el('text',{x:x+33,y:y+50,'text-anchor':'middle','font-size':'11',fill:dark?'#fff':ink2,'pointer-events':'none'},pmF(v)));});
  if(PM.arr){const up=PM.mode!=='r';
    if(up){arrowTo(svg,60,302,560,302,bad);arrowTo(svg,618,262,618,40,bad);}else{arrowTo(svg,560,302,60,302,bad);arrowTo(svg,618,40,618,262,bad);}
    svg.appendChild(el('text',{x:310,y:295,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:bad},up?'periyotta sağa: artar →':'← periyotta sola: büyür'));
    svg.appendChild(el('text',{x:0,y:0,transform:'translate(634,150) rotate(-90)','text-anchor':'middle','font-size':'11','font-weight':'700',fill:bad},up?'grupta yukarı: artar':'grupta aşağı: büyür'));}
  const leg={r:'Kovalent yarıçap, pm · soy gazlar karşılaştırmaya katılmaz',ie:'1. iyonlaşma enerjisi, kJ/mol',en:'Elektronegatiflik (Pauling, birimsiz) · soy gazlara değer verilmez'}[PM.mode];
  svg.appendChild(el('text',{x:40,y:330,'font-size':'11',fill:ink2},leg+' · koyu = büyük değer'));}
function pmRelDraw(svg){const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),bad=css('--bad');
  const yk=PM.mode==='en'?'en':'ie';const ymax=yk==='en'?4.4:1800;
  const X=r=>60+r/220*550,Y=v=>285-v/ymax*255;
  svg.appendChild(el('line',{x1:60,y1:285,x2:615,y2:285,stroke:ink2}));svg.appendChild(el('line',{x1:60,y1:285,x2:60,y2:25,stroke:ink2}));
  for(let r=0;r<=200;r+=50)svg.appendChild(el('text',{x:X(r),y:300,'text-anchor':'middle','font-size':'10',fill:ink2},String(r)));
  const st=yk==='en'?1:500;for(let v=st;v<ymax;v+=st){svg.appendChild(el('line',{x1:60,y1:Y(v),x2:615,y2:Y(v),stroke:ln,'stroke-dasharray':'2 4'}));svg.appendChild(el('text',{x:55,y:Y(v)+4,'text-anchor':'end','font-size':'10',fill:ink2},String(v)));}
  svg.appendChild(el('text',{x:612,y:318,'text-anchor':'end','font-size':'11',fill:ink2},'kovalent yarıçap (pm) →'));
  svg.appendChild(el('text',{x:64,y:16,'font-size':'11',fill:ink2},(yk==='en'?'↑ elektronegatiflik':'↑ İE₁ (kJ/mol)')+(PM.mode==='r'?' · yarıçap modunda dikey eksen İE₁':'')));
  const PC={1:ink2,2:nv,3:gd,4:bad};
  [1,2,3,4].forEach(p=>{const pts=SYM20.filter(s=>E10[s].p===p&&E10[s].r!=null);if(pts.length>1)svg.appendChild(el('polyline',{points:pts.map(s=>X(E10[s].r)+','+Y(E10[s][yk])).join(' '),fill:'none',stroke:PC[p],'stroke-width':1.5,'stroke-opacity':.6}));});
  SYM20.filter(s=>E10[s].r!=null).forEach(s=>{const e=E10[s],x=X(e.r),y=Y(e[yk]),sel=PM.sel.includes(s);
    const c=el('circle',{cx:x,cy:y,r:sel?9:6,fill:PC[e.p],stroke:sel?ink:'#fff','stroke-width':sel?2.5:1,style:'cursor:pointer','data-s':s});c.addEventListener('click',()=>pmClick(s));svg.appendChild(c);
    svg.appendChild(el('text',{x:x+8,y:y-7,'font-size':'11','font-weight':sel?'700':'400',fill:ink,'pointer-events':'none'},s));});
  [1,2,3,4].forEach((p,k)=>{svg.appendChild(el('circle',{cx:420+k*50,cy:34,r:5,fill:PC[p]}));svg.appendChild(el('text',{x:428+k*50,y:38,'font-size':'10',fill:ink2},p+'. per.'));});}
function pmWhy(a,b){const A=E10[a],B=E10[b],k=PM.mode;
  if(k!=='ie'&&(pmV(a)==null||pmV(b)==null))return 'Soy gazlar (He, Ne, Ar) kararlı bileşik oluşturmadığı için kovalent yarıçap ve elektronegatiflik karşılaştırmasına katılmaz. İE₁ modunda karşılaştırabilirsin.';
  const va=pmV(a),vb=pmV(b);let m=PMN[k]+': '+a+' '+pmF(va)+PMU[k]+' · '+b+' '+pmF(vb)+PMU[k]+' → ';
  if(va===vb)return m+'<b>eşit</b>.';
  const big=va>vb?a:b;m+='<b>'+big+'</b> daha büyük. ';
  const up=k!=='r';
  if(A.g===B.g){const top=A.p<B.p?a:b,bot=top===a?b:a;
    m+='Aynı grup: '+bot+' atomunda '+E10[bot].p+', '+top+' atomunda '+E10[top].p+' katman var. '+(k==='r'?'Katman eklendikçe değerlik elektronları çekirdekten uzaklaşır, atom büyür.':'Değerlik elektronları çekirdekten uzaklaştıkça daha zayıf çekilir; '+(k==='ie'?'koparmak kolaylaşır.':'bağdaki elektronları çekme yeteneği azalır.'));}
  else if(A.p===B.p){const rt=A.z>B.z?a:b,lf=rt===a?b:a;const normal=up?big===rt:big===lf;
    if(normal)m+='Aynı periyot, aynı katman sayısı: '+rt+' çekirdeğinde '+E10[rt].z+', '+lf+' çekirdeğinde '+E10[lf].z+' proton var. Proton sayısı arttıkça değerlik elektronları daha güçlü çekilir'+(k==='r'?', atom küçülür.':(k==='ie'?', koparmak zorlaşır.':', bağdaki elektronlar daha güçlü çekilir.'));
    else{const g=E10[lf].g;
      if(g===2)m+='<span style="color:var(--bad)">Beklenenin tersi (2A &gt; 3A):</span> '+lf+' atomunun ns² dizilimi küresel simetrik; '+rt+' atomunun elektronu daha yüksek enerjili np orbitalinden, tek başına kopar.';
      else m+='<span style="color:var(--bad)">Beklenenin tersi (5A &gt; 6A):</span> '+lf+' atomunun np³ dizilimi yarı dolu, küresel simetrik; '+rt+' atomunda eşleşmiş iki np elektronu birbirini iter.';}}
  else m+='Ne aynı grup ne aynı periyot: katman sayısı ile proton sayısı ters yönde etki edebilir; kesin karşılaştırma için ölçülmüş değerlere bakılır.';
  return m;}
function pmText(){let m;const s0=PM.sel;
  if(!s0.length)m='Bir hücreye (ilişki grafiğinde bir noktaya) dokun; ikinci dokunuşla iki elementi karşılaştır.';
  else if(s0.length===1){const s=s0[0],e=E10[s];m='<b>'+subz(e.z)+s+' '+e.ad+'</b> · '+e.p+'. periyot, '+GAD(e.g)+' · '+e.conf+'<br>katman sayısı '+e.p+' · proton sayısı '+e.z+' · kovalent yarıçap '+(e.r?'≈ '+e.r+' pm':'— (soy gaz)')+' · İE₁ ≈ '+e.ie+' kJ/mol · elektronegatiflik '+(e.en!=null?'≈ '+tr2(e.en):'verilmez')+'<br>Karşılaştırmak için ikinci bir elemente dokun.';}
  else m=pmWhy(s0[0],s0[1]);
  m+='<span id="pmRes" data-mode="'+PM.mode+'" data-sel="'+s0.join(',')+'" data-rel="'+(PM.rel?1:0)+'"></span>';
  $('#pmOut').innerHTML=m;}
for(const k in PMB)$(PMB[k]).onclick=()=>{PM.mode=k;pmDraw();};
$('#pmArr').onclick=()=>{PM.arr=!PM.arr;pmDraw();};
$('#pmRel').onclick=()=>{PM.rel=!PM.rel;pmDraw();};
$('#pmClr').onclick=()=>{PM.sel=[];pmDraw();};
/* --- İE₁ grafiği ve küresel simetri --- */
const KSD=__KSD__;
let KS={z:5,kink:false};
function ksDraw(){const z=KS.z,s=SYM20[z-1],e=E10[s];const svg=$('#ksSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),bad=css('--bad');
  $('#ksZ').value=z;$('#ksZo').value=subz(z)+s;$('#ksKink').className=KS.kink?'':'alt';
  const X=k=>40+(k-1)*30,Y=v=>170-v/2500*150;
  for(let v=500;v<=2500;v+=500){svg.appendChild(el('line',{x1:34,y1:Y(v),x2:616,y2:Y(v),stroke:ln,'stroke-dasharray':'2 4'}));svg.appendChild(el('text',{x:30,y:Y(v)+4,'text-anchor':'end','font-size':'9',fill:ink2},String(v)));}
  svg.appendChild(el('text',{x:36,y:12,'font-size':'10',fill:ink2},'İE₁ (kJ/mol)'));
  svg.appendChild(el('polyline',{points:SYM20.map((t,k)=>X(k+1)+','+Y(E10[t].ie)).join(' '),fill:'none',stroke:nv,'stroke-width':2}));
  if(KS.kink){SYM20.forEach((t,k)=>{const d=KSD[k];if(!d.drop)return;const a=E10[SYM20[k-1]];const c=d.why==='yeni'?bad:gd;
      svg.appendChild(el('line',{x1:X(k),y1:Y(a.ie),x2:X(k+1),y2:Y(E10[t].ie),stroke:c,'stroke-width':5,'stroke-opacity':.9}));});
    svg.appendChild(el('rect',{x:300,y:4,width:12,height:5,fill:bad}));svg.appendChild(el('text',{x:316,y:10,'font-size':'10',fill:ink2},'yeni katman'));
    svg.appendChild(el('rect',{x:390,y:4,width:12,height:5,fill:gd}));svg.appendChild(el('text',{x:406,y:10,'font-size':'10',fill:ink2},'küresel simetri düşüşü'));}
  SYM20.forEach((t,k)=>{const sel=k+1===z;const c=el('circle',{cx:X(k+1),cy:Y(E10[t].ie),r:sel?7:4,fill:sel?gd:nv,stroke:'#fff','stroke-width':1,style:'cursor:pointer'});c.addEventListener('click',()=>{KS.z=k+1;ksDraw();});svg.appendChild(c);
    svg.appendChild(el('text',{x:X(k+1),y:186,'text-anchor':'middle','font-size':'10','font-weight':sel?'700':'400',fill:sel?gd:ink2},t));});
  /* kutu diyagramı */
  svg.appendChild(el('line',{x1:30,y1:200,x2:610,y2:200,stroke:ln}));
  svg.appendChild(el('line',{x1:60,y1:325,x2:60,y2:220,stroke:ink2}));
  svg.appendChild(el('text',{x:0,y:0,transform:'translate(50,272) rotate(-90)','text-anchor':'middle','font-size':'10',fill:ink2},'enerji →'));
  const core={1:'',2:'[He]',3:'[Ne]',4:'[Ar]'}[e.p];
  svg.appendChild(el('text',{x:70,y:216,'font-size':'12','font-weight':'700',fill:ink},subz(z)+s+'  '+(core?core+' + ':'')+'değerlik katmanı (n = '+e.p+')'));
  const lastIdx=e.val.reduce((a,v,i)=>v[1]>0?i:a,0);
  e.val.forEach((v,i)=>{const o=v[0],k=v[1],isP=o[1]==='p',n=isP?3:1,y=isP?240:290,x0=120;
    svg.appendChild(el('text',{x:x0-12,y:y+20,'text-anchor':'end','font-size':'13','font-weight':'700',fill:ink},o+(k?String(k).split('').map(c=>'⁰¹²³⁴⁵⁶'[+c]).join(''):'⁰')));
    let rem=-1,remDown=false;
    if(i===lastIdx){if(isP){if(k<=3)rem=k-1;else{rem=k-4;remDown=true;}}else{rem=0;remDown=k===2;}}
    for(let b=0;b<n;b++){const bx=x0+b*40;svg.appendChild(el('rect',{x:bx,y:y,width:34,height:30,rx:3,fill:'none',stroke:k?ink:ln,'stroke-width':1.5,'stroke-dasharray':k?'':'4 3'}));
      const upA=isP?(b<k):(k>=1),dnA=isP?(b+3<k):(k===2);
      if(upA)svg.appendChild(el('text',{x:bx+(dnA?10:17),y:y+23,'text-anchor':'middle','font-size':'20','font-weight':'700',fill:(b===rem&&!remDown)?bad:nv},'↑'));
      if(dnA)svg.appendChild(el('text',{x:bx+24,y:y+23,'text-anchor':'middle','font-size':'20','font-weight':'700',fill:(b===rem&&remDown)?bad:nv},'↓'));}});
  if(e.p===4)svg.appendChild(el('text',{x:120,y:262,'font-size':'11',fill:ink2},'(3d ve 4p boş; çizilmedi)'));
  if(e.p===1&&false)return;
  const lv=e.val[lastIdx];
  svg.appendChild(el('text',{x:300,y:250,'font-size':'13',fill:ink},'son alt kabuk: '+lv[0]+String(lv[1]).split('').map(c=>'⁰¹²³⁴⁵⁶'[+c]).join('')));
  svg.appendChild(el('text',{x:300,y:272,'font-size':'13','font-weight':'700',fill:e.ks?css('--ok'):bad},e.ks?'küresel simetrik ✓':'küresel simetrik değil'));
  svg.appendChild(el('text',{x:300,y:294,'font-size':'12',fill:bad},'kırmızı ok: ilk koparılacak elektron'));
  svg.appendChild(el('text',{x:300,y:316,'font-size':'12',fill:ink2},'İE₁ ≈ '+e.ie+' kJ/mol'));
  let m='<b>'+subz(z)+s+' '+e.ad+'</b> · '+e.conf+' · İE₁ ≈ <b>'+e.ie+' kJ/mol</b> · '+(e.ks?'küresel simetrik':'küresel simetrik değil')+'<br>'+KSD[z-1].txt;
  m+='<span id="ksRes" data-z="'+z+'" data-ie="'+e.ie+'" data-kink="'+(KS.kink?1:0)+'"></span>';
  $('#ksOut').innerHTML=m;}
$('#ksZ').addEventListener('input',ev=>{KS.z=+ev.target.value;ksDraw();});
$('#ksKink').onclick=()=>{KS.kink=!KS.kink;ksDraw();};
/* --- Ardışık iyonlaşma: sıçramayı bul --- */
const AID=__AID__,AIORD=__AIORD__,AIMYS=__AIMYS__;
let AI={s:'Mg',mys:-1,ans:0};
function aiBtns(){const box=$('#aiEls');box.innerHTML='';AIORD.forEach(s=>{const b=document.createElement('button');b.className=(AI.mys<0&&AI.s===s)?'':'alt';b.textContent=s;b.dataset.s=s;
    b.onclick=()=>{AI.s=s;AI.mys=-1;AI.ans=0;aiBtns();aiDraw();};box.appendChild(b);});
  const b=document.createElement('button');b.className=AI.mys>=0?'':'alt';b.id='aiMys';b.textContent=AI.mys>=0?'Sonraki gizemli element':'Gizemli element';
  b.onclick=()=>{AI.mys=(AI.mys+1)%AIMYS.length;AI.s=AIMYS[AI.mys];AI.ans=0;aiBtns();aiDraw();};box.appendChild(b);}
function aiDraw(){const s=AI.s,d=AID[s],v=d.v,n=v.length,e=E10[s];const svg=$('#aiSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),bad=css('--bad'),ok=css('--ok');
  const show=AI.ans>0;const rat=v.slice(1).map((x,i)=>x/v[i]);
  const lg=x=>Math.log10(x),Y=x=>250-(lg(x)-2)/(lg(60000)-2)*215;
  [100,1000,10000].forEach(t=>{svg.appendChild(el('line',{x1:56,y1:Y(t),x2:620,y2:Y(t),stroke:ln,'stroke-dasharray':'2 4'}));svg.appendChild(el('text',{x:52,y:Y(t)+4,'text-anchor':'end','font-size':'10',fill:ink2},t===10000?'10 000':String(t)));});
  svg.appendChild(el('text',{x:60,y:16,'font-size':'13','font-weight':'700',fill:ink},(AI.mys>=0&&!show)?'Gizemli element':(subz(e.z)+s+' '+e.ad)));
  svg.appendChild(el('text',{x:620,y:16,'text-anchor':'end','font-size':'10',fill:ink2},'kJ/mol · logaritmik eksen'));
  const W=560/n,bw=Math.min(64,W*0.58);
  v.forEach((x,i)=>{const cx=60+W*(i+0.5);const inner=show&&i>=d.j;
    svg.appendChild(el('rect',{x:cx-bw/2,y:Y(x),width:bw,height:250-Y(x),rx:3,fill:inner?bad:nv,'fill-opacity':.75}));
    svg.appendChild(el('text',{x:cx,y:Y(x)-5,'text-anchor':'middle','font-size':'11','font-weight':'700',fill:ink},String(x)));
    svg.appendChild(el('text',{x:cx,y:266,'text-anchor':'middle','font-size':'12',fill:ink2},'İE'+subz(i+1)));});
  rat.forEach((r,i)=>{const cx=60+W*(i+1);const big=show&&i===d.j-1;
    svg.appendChild(el('text',{x:cx,y:292,'text-anchor':'middle','font-size':big?'15':'12','font-weight':big?'700':'400',fill:big?bad:ink2},'×'+tr1(r)));});
  svg.appendChild(el('text',{x:60,y:312,'font-size':'10.5',fill:ink2},'Alt satır: ardışık iki değerin oranı (İE'+subz('n+1').replace('n','ₙ').replace('+','₊')+' / İEₙ)'));
  for(let k=1;k<=4;k++){const b=$('#aiA'+k);b.className=AI.ans===k?'':'alt';}
  let m;
  if(!show)m='Oranlara bak: en büyük sıçrama hangi iki elektron arasında? Değerlik elektronu sayısını seç.';
  else{const okk=AI.ans===d.j;m=(okk?'✔ <b>Doğru.</b> ':'✘ Seçtiğin '+AI.ans+'; doğrusu <b>'+d.j+'</b>. ');
    m+='En büyük oran İE'+subz(d.j)+' → İE'+subz(d.j+1)+': ×'+tr1(rat[d.j-1])+'. '+(d.j+1)+'. elektron iç katmandan koparılır. → <b>'+d.j+' değerlik elektronu</b> → <b>'+d.grp+'</b> grubu → ';
    m+=d.ion?'kararlı iyon <b>'+d.ion+'</b>.':'4A elementleri dört elektron vererek kararlı iyon oluşturmaz; bağ yaparak elektron paylaşır (Tema 2).';
    if(AI.mys>=0)m+='<br>Gizemli element: <b>'+subz(e.z)+s+' '+e.ad+'</b> ('+e.conf+').';}
  m+='<span id="aiRes" data-s="'+s+'" data-ans="'+AI.ans+'" data-j="'+d.j+'"></span>';
  $('#aiOut').innerHTML=m;}
for(let k=1;k<=4;k++)$('#aiA'+k).onclick=()=>{AI.ans=k;aiDraw();};
/* --- Veriye dayalı mı? Önerme ayıklayıcı --- */
const VDR=__VDR__;
const VDK={g:'Geçerli',x:'Geçersiz',d:'Dayanaksız'};
let VD={r:0,ans:{},first:{}};
function vdLevels(svg,lv,ink,ink2,nv,ln){
  svg.appendChild(el('line',{x1:60,y1:315,x2:60,y2:40,stroke:ink2}));
  svg.appendChild(el('polygon',{points:'60,32 54,44 66,44',fill:ink2}));
  svg.appendChild(el('text',{x:0,y:0,transform:'translate(46,180) rotate(-90)','text-anchor':'middle','font-size':'11',fill:ink2},'enerji (ölçeksiz) →'));
  const ys={};lv.forEach(l=>{ys[l[2]]=(ys[l[2]]||0)+1;});
  Object.keys(ys).forEach(y=>{if(ys[y]>1)svg.appendChild(el('line',{x1:70,y1:+y+8,x2:620,y2:+y+8,stroke:ln,'stroke-dasharray':'4 4'}));});
  lv.forEach(l=>{const [o,n,y,x]=l;svg.appendChild(el('text',{x:x-8,y:y+14,'text-anchor':'end','font-size':'13','font-weight':'700',fill:ink},o));
    for(let b=0;b<n;b++)svg.appendChild(el('rect',{x:x+b*24,y:y,width:20,height:18,rx:2,fill:nv,'fill-opacity':.15,stroke:nv,'stroke-width':1.5}));});}
function vdDraw(){const R=VDR[VD.r];[0,1,2].forEach(i=>$('#vdR'+i).className=VD.r===i?'':'alt');
  const svg=$('#vdSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),bad=css('--bad');
  svg.appendChild(el('text',{x:10,y:18,'font-size':'12.5','font-weight':'700',fill:ink},R.title));
  if(R.kind==='multi')vdLevels(svg,[['1s',1,290,110],['2s',1,240,110],['2p',3,214,110],['3s',1,170,110],['3p',3,146,110],['4s',1,104,110],['3d',5,82,260]],ink,ink2,nv,ln);
  else if(R.kind==='h')vdLevels(svg,[['1s',1,290,110],['2s',1,190,110],['2p',3,190,200],['3s',1,90,110],['3p',3,90,200],['3d',5,90,330]],ink,ink2,nv,ln);
  else{const els=R.els,X=i=>90+i*90,Y=v=>280-v/1600*230;
    svg.appendChild(el('line',{x1:50,y1:280,x2:620,y2:280,stroke:ink2}));
    [500,1000,1500].forEach(t=>{svg.appendChild(el('line',{x1:50,y1:Y(t),x2:620,y2:Y(t),stroke:ln,'stroke-dasharray':'2 4'}));svg.appendChild(el('text',{x:46,y:Y(t)+4,'text-anchor':'end','font-size':'10',fill:ink2},String(t)));});
    els.forEach((s,i)=>{const v=R.ie[s];svg.appendChild(el('rect',{x:X(i)-26,y:Y(v),width:52,height:280-Y(v),rx:3,fill:nv,'fill-opacity':.7}));
      svg.appendChild(el('text',{x:X(i),y:Y(v)-5,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ink},String(v)));
      svg.appendChild(el('text',{x:X(i),y:298,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ink},subz(E10[s].z)+s));
      svg.appendChild(el('text',{x:X(i),y:316,'text-anchor':'middle','font-size':'9.5',fill:ink2},R.conf[s].replace('1s² ','')));});
    svg.appendChild(el('text',{x:620,y:36,'text-anchor':'end','font-size':'10',fill:ink2},'İE₁, kJ/mol · dizilimlerde 1s² yazılmadı'));}
  const box=$('#vdList');box.innerHTML='';let done=0,good=0;
  R.st.forEach((q,i)=>{const a=VD.ans[VD.r+'-'+i],f=VD.first[VD.r+'-'+i];if(a){done++;if(f===q.k)good++;}
    const d=document.createElement('div');d.className='card';d.style.margin='8px 0';d.style.padding='10px 12px';
    let h='<div style="font-size:15px"><b>'+(i+1)+')</b> '+q.t+'</div><div class="ctrl" style="margin:6px 0 0">';
    ['g','x','d'].forEach(k=>{h+='<button class="'+(a===k?'':'alt')+'" data-i="'+i+'" data-k="'+k+'">'+VDK[k]+'</button>';});h+='</div>';
    if(a)h+='<div style="font-size:14px;margin-top:6px">'+(a===q.k?'✔ <b>Doğru.</b> ':'✘ Doğrusu: <b>'+VDK[q.k]+'</b>. ')+q.why+(f!==q.k?' <i>(İlk kararın '+VDK[f]+' idi; puan ilk karara göre sayılır.)</i>':'')+'</div>';
    d.innerHTML=h;d.querySelectorAll('button').forEach(b=>b.onclick=()=>{const key=VD.r+'-'+b.dataset.i;VD.ans[key]=b.dataset.k;if(!VD.first[key])VD.first[key]=b.dataset.k;vdDraw();});box.appendChild(d);});
  let m='<b>'+['Veri 1','Veri 2','Veri 3'][VD.r]+'</b> · karar verilen: '+done+'/6 · ilk kararda doğru: '+good;
  if(done===6)m+=good===6?' · 🎉 Hepsi ilk kararda doğru! Başka bir veri setine geç.':' · Yanlışların açıklamasını oku; kararını değiştirebilirsin ama puan ilk karara göre sayılır.';
  m+='<span id="vdRes" data-r="'+VD.r+'" data-done="'+done+'" data-good="'+good+'"></span>';
  $('#vdOut').innerHTML=m;}
[0,1,2].forEach(i=>$('#vdR'+i).onclick=()=>{VD.r=i;vdDraw();});
/* --- İzoelektronik sıralayıcı --- */
const IZS=__IZS__;
let IZ={s:0,pick:[],rev:false};
function izDraw(){const S_=IZS[IZ.s];[0,1,2].forEach(i=>$('#izS'+i).className=IZ.s===i?'':'alt');
  const ok_=S_.items.slice().sort((a,b)=>b.r-a.r).map(t=>t.n);const full=IZ.pick.length===S_.items.length;const show=full||IZ.rev;
  const box=$('#izBtns');box.innerHTML='<span style="font-size:14px">Büyükten küçüğe dokun:</span>';
  S_.items.forEach(t=>{const b=document.createElement('button');const k=IZ.pick.indexOf(t.n);b.className=k>=0?'':'alt';b.textContent=(k>=0?(k+1)+'. ':'')+t.n;b.disabled=k>=0||full;b.dataset.n=t.n;
    b.onclick=()=>{IZ.pick.push(t.n);izDraw();};box.appendChild(b);});
  const svg=$('#izSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ln=css('--line'),bad=css('--bad');
  const arr=show?S_.items.slice().sort((a,b)=>b.r-a.r):S_.items;const n=arr.length,W=640/n;
  arr.forEach((t,i)=>{const cx=W*(i+0.5),cy=105,an=t.n.includes('⁻');const rr=show?t.r*0.3:30;
    svg.appendChild(el('circle',{cx,cy,r:rr,fill:an?gd:nv,'fill-opacity':show?.3:.12,stroke:an?gd:nv,'stroke-width':2,'stroke-dasharray':show?'':'5 4'}));
    svg.appendChild(el('text',{x:cx,y:cy+6,'text-anchor':'middle','font-size':'17','font-weight':'700',fill:ink},t.n));
    svg.appendChild(el('text',{x:cx,y:188,'text-anchor':'middle','font-size':'11.5',fill:ink2},t.p+' p⁺ · '+t.e+' e⁻'));
    svg.appendChild(el('text',{x:cx,y:206,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:show?ink:ink2},show?'≈ '+t.r+' pm':'? pm'));});
  svg.appendChild(el('text',{x:320,y:240,'text-anchor':'middle','font-size':'11',fill:ink2},show?'Çizim ölçekli: iyon yarıçapları (Shannon), soldan sağa büyükten küçüğe':'Sıralamayı tamamlayınca tanecikler gerçek boyutlarıyla çizilir'));
  let m='<b>'+S_.t+'</b>';
  if(IZ.pick.length)m+='<br>Sıran: '+IZ.pick.join(' &gt; ');
  if(full){const okk=IZ.pick.join()===ok_.join();m+=okk?' · ✔ <b>Doğru!</b>':' · ✘ Doğrusu: <b>'+ok_.join(' &gt; ')+'</b>';m+='<br>'+S_.note;}
  else if(IZ.rev)m+='<br>Doğru sıra: <b>'+ok_.join(' &gt; ')+'</b><br>'+S_.note;
  m+='<span id="izRes" data-s="'+IZ.s+'" data-pick="'+IZ.pick.join(',')+'" data-full="'+(full?1:0)+'"></span>';
  $('#izOut').innerHTML=m;}
[0,1,2].forEach(i=>$('#izS'+i).onclick=()=>{IZ={s:i,pick:[],rev:false};izDraw();});
$('#izReset').onclick=()=>{IZ.pick=[];IZ.rev=false;izDraw();};
$('#izShow').onclick=()=>{IZ.rev=true;izDraw();};
"""
SIM=(SIM.replace('__E10__',J(E10)).replace('__SYM__',J(SYM20)).replace('__KSD__',J(KSD)).replace('__AID__',J(AID)).replace('__AIORD__',J(AIORD))
     .replace('__AIMYS__',J(AIMYS)).replace('__VDR__',J(VDR)).replace('__IZS__',J(IZS)))
assert '__' not in SIM.replace('__proto__','')
assert not re.search(r'^(?:const|let|function)\s+(fmt|plain|el|css|go|tick|save|state|body|bar|h|S|KEY|TABS|grade|report|flush|shuf|makeQ|NS|MINI|QUIZ|box|curTab|renderMini|renderQuiz|lockQuiz|markDone|syncProgress|buildReport|applyTheme|applyMotion|motionOn)\b',SIM,re.M)

# =====================================================================
# 6) Yapı denetimleri ve üretim
# =====================================================================
for bad in ['Ali Han','{{','«','»']: assert bad not in SEC+MINI+QUIZ+SIM,bad
assert SEC.count('class="sim"')==5 and SEC.count('Bu simülasyon neyi gösteriyor?')==5 and SEC.count('class="hint"')==5
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2 and t3.count('<b>Bilgi:</b>')>=3
t1=SEC.split('id="t1"')[1].split('id="t2"')[0]
CRUMB='Kimya · Tema 1 Etkileşim · Hafta 10 · KİM.9.1.8, KİM.9.1.4'
for code in ['KİM.9.1.8','KİM.9.1.4']: assert code in CRUMB and code in t1 and 'Program çıktıları' in t1
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and 'Hafta 12' in t8 and '5–12' in t8 and 'Kimya Hayattır II' in t8
t2=SEC.split('id="t2"')[1].split('id="t3"')[0]; assert all(q['s'].startswith('<span class="tag">') for q in MINI_L)
assert 'Ünite' not in SEC+MINI+QUIZ
for blk in [SEC]+[q['s'] for q in QUIZ_L+MINI_L]+[o for q in mc+MINI_L for o in q['o']]+[q.get('e','')+q.get('ans','') for q in QUIZ_L+MINI_L]+[q['t']+q['why'] for R_ in VDR for q in R_['st']]+[S_['note'] for S_ in IZS]:
    assert not re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]
# metindeki her İE₁ / yarıçap / EN değeri veri sözlüğünden geliyor mu? (veride olmayan 3-4 basamaklı sayı yok)
_nums={str(v) for v in IE1.values()}|{str(v) for v in RCOV.values()}|{str(x) for v in SUCC.values() for x in v}|{str(v) for v in IR.values()}|{V[k] for k in V}|{str(R7['Na'])}
_txt=_html.unescape(re.sub(r'<[^>]+>',' ',SEC+J(QUIZ_L)+J(MINI_L)+J(VDR)))
_stray={n for n in re.findall(r'(?<![\d,.⁰-⁹₀-₉])(\d{3,5})(?![\d,])',_txt) if n not in _nums}
assert _stray<={'1932','1961','2008','1500','2500','1000'},_stray

OUT='kim-h10.html'
build({'TITLE':'Kimya 9 · Hafta 10 · Periyodik Özellikler: Atom Yarıçapı, İyonlaşma Enerjisi ve Elektronegatiflik','CRUMB':CRUMB,
       'SUBTITLE':'Etmenler, izoelektronik tanecikler, küresel simetri, ardışık iyonlaşma enerjisi, Pauling elektronegatifliği ve veriye dayalı tahmin',
       'PALETTE':PALETTES['kim'],'FOOT':'Fen Lisesi 9 · Kimya · Tema 1 · Hafta 10','KEY':'ah9-kim-h10',
       'PACKAGE':'Kimya 9 · Tema 1 · Hafta 10 · Periyodik özellikler: atom yarıçapı, iyonlaşma enerjisi, elektronegatiflik','PAKET':'kim-h10','HAFTA':'10',
       'SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'pmDraw();ksDraw();aiBtns();aiDraw();vdDraw();izDraw();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024 and 'ah9-kim-h10' in html and "PAKET='kim-h10', HAFTA=10" in html
print('doğru seçenek en uzun:',_longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'),'· boyut:',len(html.encode('utf-8')))
