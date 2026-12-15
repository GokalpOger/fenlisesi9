import json,re,sys,html as _html
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
fmt1=lambda v:f'{v:.1f}'.replace('.',',')

# =====================================================================
# 1) Kimya motoru: dizilim, iyon dizilimi, Hund kutuları; metindeki BÜTÜN dizilimler buradan üretilir
#    Program sınırı: ilk 20 element. Fe ve Zn yalnız "Fen lisesi derinliği (program dışı)" kutusunda.
#    Elektron ilgisi ve metalik özellik programda yok: pakette kullanılmaz (betikte assert).
#    İyon yarıçapı, İE ve elektronegatiflik değerleri Hafta 7-8 paketleriyle aynı (yaklaşık).
# =====================================================================
SUP=str.maketrans('0123456789+-','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')
SUBS=str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉')
SYM=['','H','He','Li','Be','B','C','N','O','F','Ne','Na','Mg','Al','Si','P','S','Cl','Ar','K','Ca']
EXTRA={'Fe':26,'Zn':30}
def Z(s): return SYM.index(s) if s in SYM else EXTRA[s]
ADI={'H':'Hidrojen','He':'Helyum','Li':'Lityum','Be':'Berilyum','B':'Bor','C':'Karbon','N':'Azot','O':'Oksijen','F':'Flor','Ne':'Neon',
     'Na':'Sodyum','Mg':'Magnezyum','Al':'Alüminyum','Si':'Silisyum','P':'Fosfor','S':'Kükürt','Cl':'Klor','Ar':'Argon','K':'Potasyum','Ca':'Kalsiyum'}
ORB=[('1s',1,0),('2s',2,0),('2p',2,1),('3s',3,0),('3p',3,1),('4s',4,0),('3d',3,2),('4p',4,1)]   # Aufbau sırası
CAP={0:2,1:6,2:10}
NL={o:(n,l) for o,n,l in ORB}
NOB={2:'He',10:'Ne',18:'Ar'}
def aufbau(ne):
    c={};left=ne
    for o,n,l in ORB:
        if left<=0:break
        k=min(CAP[l],left);c[o]=k;left-=k
    assert left==0
    return c
def rem_seq(z,q):
    """Katyon: q elektron, her adımda en büyük n'li (aynı n'de en büyük l'li) dolu orbitalden ayrılır."""
    c=dict(aufbau(z));seq=[]
    for _ in range(q):
        o=max((o for o in c if c[o]>0),key=lambda o:NL[o]);c[o]-=1;seq.append(o)
    return {o:k for o,k in c.items() if k>0},seq
def ion_cfg(z,q):
    if q<=0: return aufbau(z-q)          # anyon: eklenen elektronlar Aufbau sırasıyla kaldığı yerden
    return rem_seq(z,q)[0]
def fmt(c): return ' '.join(o+str(k).translate(SUP) for o,k in c.items()) if c else 'elektron yok'
def short(c):
    for N in (18,10,2):
        core=aufbau(N)
        if all(c.get(o)==core[o] for o in core) and len(c)>len(core):
            return f'[{NOB[N]}] '+fmt({o:k for o,k in c.items() if o not in core})
    return fmt(c)
def shells(c):
    m={}
    for o,k in c.items(): m[NL[o][0]]=m.get(NL[o][0],0)+k
    return [m[n] for n in sorted(m)]
def boxes(o,k):
    m=2*NL[o][1]+1
    return [(1 if k>i else 0)+(1 if k>m+i else 0) for i in range(m)]        # Hund + Pauli
def unp(c): return sum(1 for o,k in c.items() for b in boxes(o,k) if b==1)
def val(z):
    c=aufbau(z);n=max(NL[o][0] for o in c);return sum(k for o,k in c.items() if NL[o][0]==n)
def per(z): return max(NL[o][0] for o in aufbau(z))
def lab(s,q):
    if q==0:return s
    return s+((str(abs(q)) if abs(q)>1 else '')+('+' if q>0 else '-')).translate(SUP)
def zs(s): return str(Z(s)).translate(SUBS)+s
GA=lambda s:('8A' if s in ('He','Ne','Ar') else f'{val(Z(s))}A')
CLS={'H':'ametal','He':'soy','Li':'metal','Be':'metal','B':'yarı','C':'ametal','N':'ametal','O':'ametal','F':'ametal','Ne':'soy',
     'Na':'metal','Mg':'metal','Al':'metal','Si':'yarı','P':'ametal','S':'ametal','Cl':'ametal','Ar':'soy','K':'metal','Ca':'metal'}
GAD={'1A':'alkali metaller','2A':'toprak alkali metaller','3A':'toprak metalleri','7A':'halojenler','8A':'soy gazlar'}
def exp_q(s):
    """Grup kuralına göre beklenen iyon yükü (ilk 20 element). None: iyon oluşturma eğilimi yok / elektron paylaşır."""
    v=val(Z(s))
    if s in ('He','Ne','Ar','H'): return None
    if CLS[s]=='metal': return v
    if CLS[s]=='ametal' and v>=5: return -(8-v)
    return None
EXP={s:exp_q(s) for s in SYM[1:] if exp_q(s) is not None}

# --- temel doğrulamalar ---
assert fmt(aufbau(11))=='1s² 2s² 2p⁶ 3s¹' and fmt(aufbau(20))=='1s² 2s² 2p⁶ 3s² 3p⁶ 4s²' and short(aufbau(26))=='[Ar] 4s² 3d⁶'
assert [val(z) for z in range(1,21)]==[1,2,1,2,3,4,5,6,7,8,1,2,3,4,5,6,7,8,1,2]
assert [per(z) for z in (1,2,3,10,11,18,19,20)]==[1,1,2,2,3,3,4,4]
assert EXP=={'Li':1,'Be':2,'N':-3,'O':-2,'F':-1,'Na':1,'Mg':2,'Al':3,'P':-3,'S':-2,'Cl':-1,'K':1,'Ca':2}
assert all(s not in EXP for s in ('B','C','Si','He','Ne','Ar','H'))
for s,q in EXP.items():
    z=Z(s);e=z-q;c=ion_cfg(z,q)
    assert e in NOB and c==aufbau(e),(s,q)                                    # her beklenen iyon soy gaz dizilimine ulaşır
    prev=max(n for n in (0,2,10,18) if n<z);nxt=min([n for n in (2,10,18) if n>=z] or [None])
    if q>0: assert e==prev and q==val(z) and len(shells(c))==len(shells(aufbau(z)))-1          # katyon: önceki soy gaz, bir katman eksik
    else:   assert e==nxt and -q==8-val(z) and len(shells(c))==len(shells(aufbau(z)))           # anyon: aynı periyodun soy gazı, katman sayısı aynı
    assert unp(c)==0
# ilk 20 elementte katyon için "en dış katmandan ayrılır" = Aufbau'nun tersi → her tanecik için dizilim = aufbau(e)
for z in range(1,21):
    for q in range(1,min(z,4)+1): assert ion_cfg(z,q)==aufbau(z-q),(z,q)
assert rem_seq(13,3)[1]==['3p','3s','3s'] and rem_seq(11,1)[1]==['3s'] and rem_seq(19,1)[1]==['4s'] and rem_seq(20,2)[1]==['4s','4s']
# Fen lisesi derinliği: Fe, Zn (Z > 20); 4s önce boşalır, "son giren ilk çıkar" bozulur
assert short(ion_cfg(26,2))=='[Ar] 3d⁶' and short(ion_cfg(26,3))=='[Ar] 3d⁵' and short(ion_cfg(30,2))=='[Ar] 3d¹⁰'
assert ion_cfg(26,2)!=aufbau(24) and rem_seq(26,2)[1]==['4s','4s']
# Hund: eşleşmemiş elektron sayıları
UNP={s:unp(aufbau(Z(s))) for s in SYM[1:]}
assert [UNP[s] for s in ('N','O','F','P','S','Cl','Al','Na','Mg','C')]==[3,2,1,3,2,1,1,1,0,2]
assert boxes('2p',3)==[1,1,1] and boxes('2p',4)==[2,1,1] and boxes('3p',6)==[2,2,2] and boxes('3d',6)==[2,1,1,1,1]
# izoelektronik seriler
def ecount(s,q): return Z(s)-q
SER={2:[('H',-1),('He',0),('Li',1),('Be',2)],10:[('N',-3),('O',-2),('F',-1),('Ne',0),('Na',1),('Mg',2),('Al',3)],18:[('P',-3),('S',-2),('Cl',-1),('Ar',0),('K',1),('Ca',2)]}
for e,L in SER.items():
    assert all(ecount(s,q)==e for s,q in L) and len({Z(s) for s,q in L})==len(L)
    assert [Z(s) for s,q in L]==sorted(Z(s) for s,q in L)
# Na⁻ ile Mg izoelektroniktir ama soy gaz dizilimi değildir (açık uçlu soru 2)
assert ion_cfg(11,-1)==aufbau(12)=={'1s':2,'2s':2,'2p':6,'3s':2} and 12 not in NOB
# iyon yarıçapları (pm, Hafta 7 ile aynı): izoelektronik dizide Z arttıkça küçülür (yalnız kısa değinme, KİM.9.1.8 → Hafta 10)
IR={'O²⁻':140,'F⁻':133,'Na⁺':102,'Mg²⁺':72,'Al³⁺':54,'S²⁻':184,'Cl⁻':181,'K⁺':138,'Ca²⁺':100}
_s10=['O²⁻','F⁻','Na⁺','Mg²⁺','Al³⁺'];_s18=['S²⁻','Cl⁻','K⁺','Ca²⁺']
assert [IR[x] for x in _s10]==sorted([IR[x] for x in _s10],reverse=True) and [IR[x] for x in _s18]==sorted([IR[x] for x in _s18],reverse=True)
# ardışık İE (kJ/mol, Hafta 7 ile aynı)
SUCC={'Na':[496,4562,6910,9543],'Mg':[738,1451,7733,10543],'Al':[578,1817,2745,11577]}
def jump(v): r=[b/a for a,b in zip(v,v[1:])];return r.index(max(r))+1
assert all(jump(SUCC[s])==EXP[s] for s in SUCC)
assert fmt1(4562/496)=='9,2' and fmt1(7733/1451)=='5,3' and fmt1(11577/2745)=='4,2'
EN={'O':3.5,'F':4.0,'Na':0.9,'Cl':3.0,'K':0.8,'Mg':1.2}     # Pauling (Hafta 8)
assert max(['O','F','Na','Cl'],key=EN.get)=='F' and min(EN,key=EN.get)=='K'

# --- metin belirteçleri: [[c:Na]] dizilim, [[c:Na:1]] iyon dizilimi, [[k:..]] soy gaz çekirdekli, [[s:..]] katman, [[e:..]] e⁻ sayısı,
#     [[l:..]] iyon gösterimi, [[z:Na]] ₁₁Na, [[v:Na]] değerlik e⁻, [[u:..]] eşleşmemiş e⁻ ---
TOK=re.compile(r'\[\[([ckselzvu]):([A-Z][a-z]?)(?::([+-]?\d+))?\]\]')
def _tok(m):
    t,s,q=m.group(1),m.group(2),int(m.group(3) or 0);z=Z(s);c=ion_cfg(z,q)
    return {'c':lambda:fmt(c),'k':lambda:short(c),'s':lambda:'-'.join(map(str,shells(c))),'e':lambda:str(z-q),'l':lambda:lab(s,q),
            'z':lambda:zs(s),'v':lambda:str(val(z)),'u':lambda:str(unp(c))}[t]()
X=lambda t:TOK.sub(_tok,t)
assert X('[[z:Na]] [[c:Na]] → [[l:Na:1]] [[c:Na:1]] ([[s:Na:1]], [[e:Na:1]] e⁻) [[k:Fe:3]] [[u:N]]')=='₁₁Na 1s² 2s² 2p⁶ 3s¹ → Na⁺ 1s² 2s² 2p⁶ (2-8, 10 e⁻) [Ar] 3d⁵ 3'

# =====================================================================
# 2) Tablolar (motorla üretilir)
# =====================================================================
DATA12=['Li','N','O','F','Na','Mg','Al','P','S','Cl','K','Ca']
def change(s):
    z=Z(s);q=EXP[s]
    if q>0:
        seq=rem_seq(z,q)[1];parts=[]
        for o in dict.fromkeys(seq): parts.append(f"{o}'den {seq.count(o)}")
        return ', '.join(parts)+' e⁻ verdi'
    a,b=aufbau(z),aufbau(z-q);d=[(o,b[o]-a.get(o,0)) for o in b if b[o]!=a.get(o,0)]
    assert len(d)==1
    return f"{d[0][0]}'ye {d[0][1]} e⁻ aldı"
assert change('Al')=="3p'den 1, 3s'den 2 e⁻ verdi" and change('N')=="2p'ye 3 e⁻ aldı" and change('Cl')=="3p'ye 1 e⁻ aldı" and change('K')=="4s'den 1 e⁻ verdi"
PT=[{'s':s,'z':Z(s),'zs':zs(s),'c':fmt(aufbau(Z(s))),'v':val(Z(s)),'g':GA(s),'q':EXP[s],'il':lab(s,EXP[s]),'ic':fmt(ion_cfg(Z(s),EXP[s])),
     'ch':change(s),'nob':NOB[Z(s)-EXP[s]],'sh':'-'.join(map(str,shells(aufbau(Z(s))))),'ish':'-'.join(map(str,shells(ion_cfg(Z(s),EXP[s]))))} for s in DATA12]

GRP_ROWS=[]
for g,ex,did in [('1A',['Li','Na','K'],'1 e⁻ verir'),('2A',['Mg','Ca'],'2 e⁻ verir'),('3A',['Al'],'Al 3 e⁻ verir'),('4A',[],'C ve Si genellikle elektron paylaşır'),
                 ('5A',['N','P'],'3 e⁻ alır'),('6A',['O','S'],'2 e⁻ alır'),('7A',['F','Cl'],'1 e⁻ alır'),('8A',[],'iyon oluşturmaz')]:
    v=int(g[0]) if g!='8A' else 8
    qs={EXP[s] for s in ex}
    assert all(GA(s)==g for s in ex) and len(qs)<=1
    if ex:
        q=qs.pop();assert (q==v if q>0 else q==-(8-v))
        nob=', '.join(dict.fromkeys(NOB[Z(s)-EXP[s]] for s in ex));ions=', '.join(lab(s,EXP[s]) for s in ex)
        qtxt=('+' if q>0 else '−')+str(abs(q))
        where='bir önceki soy gaz' if q>0 else 'aynı periyodun soy gazı'
    else:
        qtxt='—';ions='He, Ne, Ar' if g=='8A' else 'C, Si';nob='zaten soy gaz' if g=='8A' else '—';where=''
    ad=GAD.get(g,'')
    if g=='1A':ad+=' (H hariç)'
    if g=='3A':ad+=' (B yarımetal)'
    if g=='8A':v='8 (He: 2)'
    GRP_ROWS.append(f'<tr><td><b>{g}</b>{" · "+ad if ad else ""}</td><td>{v}</td><td>{did}</td><td>{qtxt}</td><td>{ions}</td><td>{nob}{" ("+where+")" if where else ""}</td></tr>')
GRP_TABLE='<table><tr><th>Grup</th><th>Değerlik e⁻</th><th>İyon oluşurken</th><th>Yük</th><th>Örnek tanecikler</th><th>Ulaşılan dizilim</th></tr>'+''.join(GRP_ROWS)+'</table>'

ISO_ROWS=''.join(f'<tr><td><b>{e} e⁻</b></td><td style="white-space:nowrap">{fmt(aufbau(e))}</td><td>{", ".join(lab(s,q) for s,q in L)}</td><td>{" &lt; ".join(str(Z(s)) for s,q in L)}</td></tr>' for e,L in SER.items())
ISO_TABLE='<table><tr><th>Elektron</th><th>Ortak dizilim</th><th>İzoelektronik tanecikler</th><th>Proton sayıları</th></tr>'+ISO_ROWS+'</table>'

# =====================================================================
# 3) Sekmeler
# =====================================================================
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Sodyum neden hep Na⁺, klor neden hep Cl⁻?</h1>
  <p class="lead">Bir sporcu içeceğinin etiketinde "sodyum, potasyum, magnezyum, klorür" yazar. Oysa sodyum ve potasyum metalleri suyla şiddetli tepkime verir (Hafta 6). Şişede bir tehlike yok, çünkü içindekiler atom değil <b>iyon</b>: Na⁺, K⁺, Mg²⁺, Cl⁻. Peki bir atom kaç elektron verir ya da alır? Bu elektronlar hangi orbitalden çıkar, hangi orbitale girer? Ve sodyum neden bileşiklerinde Na²⁺ olarak bulunmaz da hep Na⁺ olarak bulunur?</p>
  <div class="card"><b>Program çıktıları (Tema 1 · Etkileşim → Atomdan Periyodik Tabloya)</b>
    <p><b>KİM.9.1.7</b> İyon oluşumuna ilişkin tümevarımsal akıl yürütebilme · a) Atomların elektron dizilimiyle iyonların elektron dizilimi arasında örüntü bulur. b) İyon oluşumuna ilişkin genelleme yapar. Anahtar kavramlar: <b>izoelektronik</b>, <b>valans (değerlik) elektron</b>.</p>
    <p><b>KİM.9.1.5</b> Elektronların atom orbitallerine yerleşimine ilişkin tümevarımsal akıl yürütebilme · Bu hafta Aufbau ilkesi, Pauli dışlama ilkesi, Hund kuralı ve küresel simetri iyonların dizilimlerinde uygulanıyor.</p>
  </div>
  <div class="card">
    <p><b>Bu haftanın yolculuğu:</b> Bu hafta bir dedektif gibi çalışacağız. Önce 12 atomun ve iyonlarının dizilimlerinden oluşan bir <b>veri setine</b> bakıp örüntüyü sen bulacaksın: hangi atom kaç elektron veriyor, hangisi alıyor, elektronlar hangi orbitalden çıkıyor? Sonra örüntüyü bir <b>genellemeye</b> dönüştüreceğiz (tümevarım: tek tek örneklerden genel kurala). Genellemeyi yeni örneklerde sınayacak, aynı elektron dizilimine sahip <b>izoelektronik</b> tanecikleri gruplayacağız. Hafta 6'daki grup adlarını (alkali metaller, toprak alkali metaller, halojenler, soy gazlar) iyon yükleriyle birlikte kısaca tekrar edecek, 3A grubunun adını (toprak metalleri) da ekleyeceğiz.</p>
    <p style="font-size:15px;color:var(--ink2)">Tahmini çalışma süresi: yaklaşık 80 dakika.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Telefonunun bataryası bir lityum iyon pildir. Pil çalışırken lityum, Li⁺ iyonu olarak bir elektrottan ötekine gider. Li⁺ iyonunun elektron dizilimi hangi soy gazınkiyle aynıdır? Lityum atomu bu iyona dönüşürken kaç katmanını kaybeder? Cevap 4. sekmede.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri</div>Hazır bir veri setinde atom dizilimleriyle iyon dizilimleri arasındaki örüntüyü bulmak · metallerin değerlik elektronlarını vererek, ametallerin elektron alarak en yakın soy gaz dizilimine ulaştığını genellemek · iyon yükünü değerlik elektronu sayısından tahmin etmek · katyonda elektronun en dış katmandan (en büyük n) ayrıldığını, anyonda elektronun aynı katmanın yarı dolu ya da boş orbitallerine yerleştiğini açıklamak · iyon dizilimlerini Aufbau, Pauli ve Hund kurallarıyla yazmak, orbital kutularında göstermek · izoelektronik tanecikleri tanımak ve gruplamak · 1A, 2A, 3A, 7A ve 8A gruplarının özel adlarını ve tipik iyon yüklerini eşleştirmek.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan (H8): elektronegatiflik</b><p>Elektronegatiflik, bir bağdaki atomun ortak elektronları kendine çekme yeteneğidir; periyotta sağa artar, grupta aşağı azalır (Pauling: F 4,0 en büyük). Bu hafta: elektronegatifliği büyük ametaller (O 3,5; F 4,0; Cl 3,0) iyon oluştururken elektron <b>alır</b>; elektronegatifliği küçük metaller (Na 0,9; K 0,8) elektron <b>verir</b>.</p></div>
    <div class="card"><b>2 hafta önceden (H7): iyon yarıçapı ve iyonlaşma enerjisi</b><p>Katyon atomundan küçük, anyon atomundan büyüktür (Na 186 → Na⁺ 102 pm; Cl 99 → Cl⁻ 181 pm). Sodyumun İE₁'i ≈ 496 kJ/mol iken İE₂'si ≈ 4562 kJ/mol: ikinci elektronu koparmak çok daha zordur. Bu hafta bu farkın dizilimdeki nedenini göreceğiz.</p></div>
    <div class="card"><b>3 hafta önceden (H6): grup adları</b><p>H6'da alkali metalleri (1A, H hariç), toprak alkali metalleri (2A), halojenleri (7A) ve soy gazları (8A) tanıdık. 3A grubunun da bir adı var: <b>toprak metalleri</b> (grubun ilk elementi B bir yarımetaldir). Aynı gruptaki elementlerin değerlik elektronu sayısı aynıdır; bu hafta göreceğimiz gibi benzer iyonlar oluştururlar.</p></div>
    <div class="card"><b>4-5 hafta önceden (H4-H5): yerleşim kuralları</b><p><b>Aufbau:</b> 1s → 2s → 2p → 3s → 3p → 4s → 3d. <b>Pauli:</b> bir orbitalde en çok iki elektron, zıt spinli. <b>Hund:</b> eş enerjili orbitallere elektronlar önce tek tek, aynı spinle girer. <b>Değerlik (valans) elektronu:</b> en dış katmandaki (en büyük n) elektronlar; A gruplarında grup numarasına eşittir. <b>Küresel simetri:</b> son alt kabuk tam dolu ya da yarı dolu (s¹, s², p³, p⁶).</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Veri setinden başla: atomlar ve iyonları</h3>
  <p><b>Bilgi:</b> Bir atom elektron verir ya da alırsa <b>iyon</b> oluşur. Elektron veren atom pozitif yüklü <b>katyon</b>, elektron alan atom negatif yüklü <b>anyon</b> olur. İyon oluşurken çekirdek değişmez: <b>proton sayısı aynı kalır</b>, yalnız elektron sayısı değişir.</p>
  <div class="formula"><div class="m">elektron sayısı = proton sayısı − iyon yükü</div><div class="why">[[l:Na:1]]: 11 − (+1) = 10 e⁻. [[l:O:-2]]: 8 − (−2) = 10 e⁻. Eksi yük, elektron fazlası demektir.</div></div>
  <p>Aşağıdaki veri seti ilk 20 elementten seçilmiş 12 atomu içeriyor. İyon sütunları kapalı. Her atom için önce iyonun yükünü <b>tahmin et</b>, sonra <b>göster</b>. Bir kural vermiyoruz: kuralı verilerden sen çıkaracaksın.</p>
  <div class="sim">
    <h3>Örüntü avcısı: tahmin et, sonra göster</h3>
    <div class="hint">Bir atom seç (₃Li … ₂₀Ca). Tablodaki satırında atomun dizilimi ve değerlik elektronu sayısı görünür. "Tahminin" satırından bir yük seç (+3 … −3) ve "Göster"e bas: iyonun dizilimi, hangi orbitalden kaç elektron çıktığı ya da girdiği ve ulaşılan soy gaz açılır. Tahminlerin puanlanır; "Göster"den sonra sıradaki atom kendiliğinden seçilir. Altı satırı açınca örüntü ipucu, on iki satırın hepsini açınca genelleme soruları belirir. Önce metallerle (Li, Na, K, Mg, Ca, Al), sonra ametallerle (N, O, F, P, S, Cl) dene.</div>
    <div class="ctrl" id="ptEls"></div>
    <div class="ctrl" id="ptGuess"></div>
    <div class="ctrl"><button id="ptShow">Göster</button><button class="alt" id="ptAll">Hepsini göster</button><button class="alt" id="ptReset">Sıfırla</button></div>
    <div id="ptTab"></div>
    <div class="readout" id="ptOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Tümevarımsal akıl yürütmenin ilk adımını: tek tek örneklerden bir örüntü çıkarmayı. Tablonun her satırında aynı şey olur: metal atomları (Li, Na, K, Mg, Ca, Al) değerlik elektronlarının <b>hepsini</b> vererek bir önceki soy gazın dizilimine, ametal atomları (N, O, F, P, S, Cl) 8'e tamamlayacak kadar elektron <b>alarak</b> aynı periyodun sonundaki soy gazın dizilimine ulaşır. İyonların hiçbirinin dizilimi rastgele değildir: hepsi He, Ne ya da Ar dizilimindedir.</div>

  <h3>3.2 Örüntüden genellemeye</h3>
  <p><b>Bilgi:</b> Veri setindeki örüntü iki genellemeye dönüşür:</p>
  <ol class="steps">
    <li><b>Metaller (1A, 2A ve Al) değerlik elektronlarının hepsini verir; iyon yükü = + değerlik elektronu sayısı.</b> [[z:Mg]]: [[c:Mg]] → [[l:Mg:2]]: [[c:Mg:2]]. Ulaşılan dizilim bir önceki soy gazınkidir (Ne).<div class="why">Değerlik elektronları verilince en dış katman tamamen boşalır; geride tam dolu alt kabuklar kalır. A gruplarında değerlik elektronu sayısı grup numarasına eşit olduğundan yük de grup numarasıdır: 1A → +1, 2A → +2, 3A (Al) → +3.</div></li>
    <li><b>Ametaller (5A, 6A, 7A) değerlik elektronlarını 8'e tamamlayacak kadar elektron alır; iyon yükü = −(8 − değerlik elektronu sayısı).</b> [[z:N]]: [[c:N]] → [[l:N:-3]]: [[c:N:-3]]. Ulaşılan dizilim aynı periyodun sonundaki soy gazınkidir (Ne).<div class="why">5A → −3, 6A → −2, 7A → −1. Ametal atomu, en dış katmanını ns² np⁶ biçiminde tamamlamak için gereken elektronu alır; bu, vermesi gereken elektron sayısından (5, 6, 7) çok daha azdır.</div></li>
    <li><b>Her iki durumda da ulaşılan dizilim bir soy gazın dizilimidir.</b> Soy gaz dizilimi (ns² np⁶; He için 1s²) tam dolu alt kabuklardan oluşur ve küresel simetriktir.<div class="why">Soy gazlar (8A) kendi başlarına iyon oluşturmaz; tepkimeye girme eğilimleri çok azdır. Bir atomun en az elektron alışverişiyle soy gaz dizilimine ulaştığı iyon, o elementin tipik iyonudur.</div></li>
  </ol>
  <div class="formula"><div class="m">Metal: yük = + değerlik e⁻ · Ametal: yük = −(8 − değerlik e⁻)</div><div class="why">Genelleme ilk 20 elementin A grupları içindir. He'nin değerlik elektronu 2, dizilimi 1s²'dir.</div></div>
  __GRP_TABLE__
  <div class="box warn"><div class="t">Genellemenin sınırları</div><b>H:</b> 1A'da yer alır ama bir ametaldir. Tek elektronunu verip H⁺ (elektronu olmayan bir proton) ya da bir elektron alıp H⁻ (dizilimi 1s², He ile aynı) oluşturabilir. <b>B, C, Si:</b> B (3A), C ve Si (4A) bileşiklerinde genellikle elektron paylaşır; basit iyonlar hâlinde bulunmazlar (Tema 2). Bu, grup kuralının her elemente uygulanamayacağını gösterir. <b>Soy gazlar</b> iyon oluşturmaz. Bir genelleme, ancak veri setindeki örneklerin kapsadığı yerde güvenilirdir: yeni örneklerde sınanmalıdır.</div>

  <h3>3.3 Elektron hangi orbitalden çıkar, hangi orbitale girer?</h3>
  <p><b>Bilgi (katyon):</b> Elektronlar <b>en dış katmandan</b> (en büyük n) ayrılır; aynı katmanda önce p, sonra s elektronları ayrılır. Katyon en dış katmanını tamamen kaybeder; katman sayısı bir azalır.</p>
  <ul>
    <li>[[z:Na]]: [[c:Na]] ([[s:Na]]) → [[l:Na:1]]: [[c:Na:1]] ([[s:Na:1]]): 3s'deki tek elektron ayrıldı.</li>
    <li>[[z:Al]]: [[c:Al]] ([[s:Al]]) → [[l:Al:3]]: [[c:Al:3]] ([[s:Al:3]]): önce 3p'deki 1 elektron, sonra 3s'deki 2 elektron ayrıldı.</li>
    <li>[[z:K]]: [[c:K]] ([[s:K]]) → [[l:K:1]]: [[c:K:1]] ([[s:K:1]]): 4s'deki tek elektron ayrıldı; n = 4 katmanı boşaldı.</li>
  </ul>
  <p><b>Bilgi (anyon):</b> Alınan elektronlar Aufbau sırasıyla kaldığı yerden, <b>aynı katmanın</b> yarı dolu ya da boş orbitallerine girer; Pauli ve Hund kurallarına uyar. Katman sayısı değişmez; yeni bir katman açılmaz.</p>
  <ul>
    <li>[[z:O]]: [[c:O]] → [[l:O:-2]]: [[c:O:-2]]: 2p'deki iki yarı dolu orbitale birer elektron, zıt spinle girdi.</li>
    <li>[[z:Cl]]: [[c:Cl]] → [[l:Cl:-1]]: [[c:Cl:-1]]: 3p'deki tek yarı dolu orbital doldu. Elektron 4s'ye gitmez: 3p dolmadan 4s'ye geçilmez.</li>
  </ul>
  <div class="box def"><div class="t">Orbital kutularında Hund ve Pauli</div>[[z:N]] 2p³: [↑][↑][↑] (Hund: üç eşleşmemiş elektron; yarı dolu, küresel simetrik). [[l:N:-3]] 2p⁶: [↑↓][↑↓][↑↓]. Gelen üç elektronun her biri bir p orbitaline, oradaki elektronla <b>zıt spinle</b> girer (Pauli). Eşleşmemiş elektron sayısı 3'ten 0'a iner. Yarı dolu p³ de küresel simetriktir ama soy gaz dizilimi değildir; anyon, tam dolu ns² np⁶ dizilimine ulaşır.</div>
  <div class="sim">
    <h3>Orbital kutuları: elektron nereden çıkıyor, nereye giriyor?</h3>
    <div class="hint">Bir iyon seç. Kutular enerji sırasıyla dizilmiştir: aşağıda 1s, yukarıda 4s. "Bir adım" her basışta bir elektron çıkarır ya da ekler; değişen kutu turuncu çerçeveyle işaretlenir, ok elektronun gittiği ya da geldiği yönü gösterir. "Oynat" adımları sırayla canlandırır, "Başa dön" nötr atoma döndürür. Önce Al³⁺ (üç adım, iki farklı orbital), sonra N³⁻ (Hund: zıt spinli eşleşme) ve K⁺ (4s) dene.</div>
    <div class="ctrl" id="oaBtns"></div>
    <div class="ctrl"><button id="oaStep">Bir adım ▶</button><button class="alt" id="oaPlay">Oynat</button><button class="alt" id="oaBack">Başa dön</button></div>
    <div class="svgwrap"><svg id="oaSvg" viewBox="0 0 640 320" role="img" aria-label="Enerji sırasına dizilmiş orbital kutuları; iyon oluşurken elektronun çıktığı ya da girdiği orbital"></svg></div>
    <div class="readout" id="oaOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Katyon oluşurken elektronların hep en yukarıdaki, yani en dış katmandaki dolu orbitalden ayrıldığını (Al'de önce 3p, sonra 3s) ve en dış katman boşalınca katman sayısının bir azaldığını. Anyon oluşurken elektronların aynı katmandaki yarı dolu orbitallere zıt spinle girdiğini (Pauli), N³⁻ ve P³⁻'te üç eşleşmemiş elektronun üçünün de eşleştiğini (Hund). Her iyonun son durumunda bütün kutular ya tam dolu ya da boştur: soy gaz dizilimi.</div>

  <h3>3.4 İzoelektronik tanecikler</h3>
  <p><b>Bilgi:</b> Elektron sayıları ve elektron dizilimleri aynı olan taneciklere (atom ya da iyon) <b>izoelektronik</b> tanecikler denir. İlk 20 elementte aynı elektron sayısı aynı dizilim demektir. İzoelektronik tanecikler aynı element değildir: <b>proton sayıları farklıdır</b>.</p>
  __ISO_TABLE__
  <div class="box warn"><div class="t">Tuzak: "İzoelektronikse kararlıdır"</div>[[z:Na]] bir elektron alsaydı Na⁻ olurdu: [[e:Na:-1]] elektron, dizilimi [[c:Na:-1]]. Bu, [[z:Mg]] atomunun dizilimiyle aynıdır; yani Na⁻ ile Mg izoelektroniktir. Ama Mg'nin dizilimi soy gaz dizilimi değildir: Mg de değerlik elektronlarını vererek Mg²⁺ olur. İzoelektronik olmak tek başına kararlılık göstermez; tipik iyonların ortak özelliği <b>soy gaz dizilimine</b> ulaşmalarıdır. Sodyum bileşiklerinde Na⁺ olarak bulunur.</div>
  <div class="box def"><div class="t">Kısa değinme: izoelektronik iyonların boyutu (Hafta 10, KİM.9.1.8)</div>Aynı sayıdaki elektronu daha çok proton daha güçlü çeker; izoelektronik dizide proton sayısı arttıkça iyon küçülür: O²⁻ (140) &gt; F⁻ (133) &gt; Na⁺ (102) &gt; Mg²⁺ (72) &gt; Al³⁺ (54) pm (Hafta 7 değerleri, yaklaşık). Ayrıntısını gelecek hafta periyodik özelliklerle birlikte işleyeceğiz.</div>

  <h3>3.5 Grup adları ve iyon yükleri (Hafta 6'dan kısa tekrar)</h3>
  <p><b>Bilgi:</b> Aynı gruptaki elementlerin değerlik elektronu sayısı aynı olduğu için tipik iyon yükleri de aynıdır.</p>
  <table>
    <tr><th>Grup</th><th>Özel adı</th><th>Değerlik dizilimi</th><th>Tipik iyon (ilk 20 element)</th></tr>
    <tr><td>1A</td><td>Alkali metaller (H hariç)</td><td>ns¹</td><td>Li⁺, Na⁺, K⁺ (+1)</td></tr>
    <tr><td>2A</td><td>Toprak alkali metaller</td><td>ns²</td><td>Be²⁺, Mg²⁺, Ca²⁺ (+2)</td></tr>
    <tr><td>3A</td><td>Toprak metalleri (B yarımetal)</td><td>ns² np¹</td><td>Al³⁺ (+3)</td></tr>
    <tr><td>7A</td><td>Halojenler</td><td>ns² np⁵</td><td>F⁻, Cl⁻ (−1)</td></tr>
    <tr><td>8A</td><td>Soy gazlar</td><td>ns² np⁶ (He: 1s²)</td><td>iyon oluşturmaz</td></tr>
  </table>
  <p style="font-size:15px;color:var(--ink2)">3A grubunun adı ders kitaplarında "toprak metalleri" olarak geçer; bazı kaynaklar "bor grubu" der. 4A, 5A ve 6A gruplarının bu hafta özel adlarını kullanmıyoruz.</p>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>Program ilk 20 elementle sınırlıdır. Daha ağır elementlerde "son giren ilk çıkar" görüntüsü bozulur. ₂₆Fe atomunun dizilimi [[k:Fe]]: Aufbau sırasıyla önce 4s, sonra 3d dolar. Ama iyon oluşurken önce en dış katmandaki (n = 4) 4s elektronları ayrılır: Fe²⁺ [[k:Fe:2]], Fe³⁺ [[k:Fe:3]]. Benzer biçimde ₃₀Zn → Zn²⁺ [[k:Zn:2]]. Bu iyonlar soy gaz dizilimine ulaşmaz. Ayrıntı Hafta 4 paketinin 3.7 bölümündedir; bu kutudan soru gelmez.</div>
  <div class="box life"><div class="t">Tema 2'ye köprü</div>Zıt yüklü iyonların birbirini çekmesiyle oluşan iyonik bağı ve iyonik bileşiklerin formüllerini Tema 2'de (Hafta 13-14), Lewis yapılarını Hafta 16'da işleyeceğiz. Bu haftanın iyon yükleri o konuların temelidir.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Mutfakta sofra tuzu: Na⁺ ve Cl⁻</h3>
    <p><b>Durum:</b> Sofra tuzu sodyum klorürdür. Tuzun içinde ne suyla şiddetli tepkime veren parlak sodyum metali ne de zehirli klor gazı vardır; tuz Na⁺ ve Cl⁻ iyonlarından oluşur.</p>
    <p><b>Kavramla bağ:</b> [[z:Na]] [[c:Na]] ([[s:Na]]) tek değerlik elektronunu 3s'den verir: [[l:Na:1]] [[c:Na:1]]. [[z:Cl]] [[c:Cl]] ([[s:Cl]]) 3p'deki tek yarı dolu orbitalini bir elektronla doldurur: [[l:Cl:-1]] [[c:Cl:-1]].</p>
    <p><b>Hesap:</b> Na⁺: 11 proton, [[e:Na:1]] elektron → yük +1, Ne ile izoelektronik. Cl⁻: 17 proton, [[e:Cl:-1]] elektron → yük −1, Ar ile izoelektronik. Bir Na'nın verdiği elektron sayısı (1) bir Cl'nin aldığı elektron sayısına (1) eşittir.</p>
    <p><b>Sonuç:</b> Tuzdaki iki tanecik de soy gaz dizilimindedir ve özellikleri, kendilerini oluşturan metal ve gazdan tamamen farklıdır. Bu iyonların bir arada nasıl tutulduğunu Tema 2'de göreceğiz.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · İzmit sahil yolunda bisiklet: terle kaybedilen iyonlar</h3>
    <p><b>Durum:</b> Sıcak bir günde İzmit sahil yolunda uzun süre bisiklet süren biri, terle birlikte su ve iyon kaybeder. Sporcu içeceklerinin etiketinde sodyum, potasyum, magnezyum, kalsiyum ve klorür yazar.</p>
    <p><b>Kavramla bağ:</b> Bu elementler içecekte Na⁺, K⁺, Mg²⁺, Ca²⁺ ve Cl⁻ iyonları olarak bulunur. Metal atomları değerlik elektronlarının hepsini vermiş (1A: +1, 2A: +2), klor bir elektron almıştır (7A: −1).</p>
    <p><b>Analiz:</b> Elektron sayıları: Na⁺ [[e:Na:1]], Mg²⁺ [[e:Mg:2]] → Ne ile izoelektronik. K⁺ [[e:K:1]], Ca²⁺ [[e:Ca:2]], Cl⁻ [[e:Cl:-1]] → Ar ile izoelektronik; üçünün dizilimi de [[c:Ar]]. Proton sayıları ise 19, 20 ve 17'dir.</p>
    <p><b>Sonuç:</b> Etiketteki "sodyum" metal sodyum değil Na⁺ iyonudur. Beş iyon iki izoelektronik gruba ayrılır; aynı dizilime sahip olmaları (K⁺, Ca²⁺, Cl⁻) aynı tanecik oldukları anlamına gelmez, çünkü proton sayıları farklıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Telefonun lityum iyon pili</h3>
    <p><b>Durum:</b> Telefonların pilleri lityum iyon pildir. Pil şarj olurken ve boşalırken lityum, Li⁺ iyonu olarak iki elektrot arasında gidip gelir; elektronlar ise dış devreden akar.</p>
    <p><b>Kavramla bağ:</b> [[z:Li]] [[c:Li]]: değerlik elektronu 2s¹. Lityum bir alkali metaldir; bu tek elektronu verince [[l:Li:1]] [[c:Li:1]] olur.</p>
    <p><b>Hesap:</b> Li⁺: 3 proton, [[e:Li:1]] elektron → yük +1. Katman dağılımı [[s:Li]] → [[s:Li:1]]: iki katmandan bire iner. Dizilim 1s²: helyumla izoelektronik.</p>
    <p><b>Sonuç:</b> Merak sorusunun cevabı: Li⁺ iyonu helyumun dizilimine sahiptir ve lityum atomu bu iyona dönüşürken dış katmanını (n = 2) tamamen kaybeder. Pilin çalışması, lityumun 2s'deki tek elektronunu verip He dizilimli Li⁺ iyonuna dönüşmesine dayanır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Banyoda florürlü diş macunu</h3>
    <p><b>Durum:</b> Diş macunlarının çoğunda florür bulunur; örneğin sodyum florür (NaF) olarak. Florür, diş minesini asitlere karşı güçlendirir.</p>
    <p><b>Kavramla bağ:</b> [[z:F]] [[c:F]] bir halojendir; 2p'de bir yarı dolu orbitali vardır. Bu orbitale zıt spinle bir elektron girer: [[l:F:-1]] [[c:F:-1]]. Katman sayısı değişmez (2).</p>
    <p><b>Analiz:</b> F⁻: 9 proton, [[e:F:-1]] elektron. Na⁺ iyonu da 11 proton ve [[e:Na:1]] elektron içerir: NaF'deki iki iyon izoelektroniktir, ikisinin dizilimi de [[c:Ne]]. Eşleşmemiş elektron: F atomunda [[u:F]], F⁻ iyonunda [[u:F:-1]].</p>
    <p><b>Sonuç:</b> Macundaki florür, çok zehirli ve aşındırıcı flor gazı (F₂) değil F⁻ iyonudur. Tek bir elektronun farkı, maddenin davranışını tamamen değiştirir; bu yüzden etiketlerde element adı değil iyon adı (florür, klorür) kullanılır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>İyon kurucu</h3>
    <div class="hint">Kaydırıcıyla bir element seç (Z = 1-20). "Elektron ver" ve "Elektron al" düğmeleriyle elektron sayısını değiştir (nötr atomdan en çok 4 elektron fark). Solda katmanlar (çekirdekteki proton sayısı hiç değişmez), sağda orbital kutuları ve dizilim görünür; turuncu noktalar alınan, kesikli halkalar verilen elektronlardır. Altta yük, "Soy gaz dizilimine ulaştı mı?" ve izoelektronik tanecikler yazılır. "Kurala göre iyon" düğmesi grup kuralının öngördüğü iyonu kurar. Mg'den iki, Al'den üç elektron ver; S'ye iki elektron ekle; sonra Na'ya bir elektron ekleyip ne olduğuna bak.</div>
    <div class="ctrl"><label>Element (Z) <input type="range" id="ikZ" min="1" max="20" value="11"><output id="ikZo">₁₁Na</output></label></div>
    <div class="ctrl"><button id="ikMinus">Elektron ver (−e⁻)</button><button id="ikPlus">Elektron al (+e⁻)</button><button class="alt" id="ikNeu">Nötr atom</button><button class="alt" id="ikExp">Kurala göre iyon</button></div>
    <div class="svgwrap"><svg id="ikSvg" viewBox="0 0 640 300" role="img" aria-label="Seçilen tanecik için katman modeli, orbital kutuları ve elektron dizilimi"></svg></div>
    <div class="readout" id="ikOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>İyon oluşumunda yalnız elektron sayısının değiştiğini; proton sayısı, yani elementin kimliği aynı kalır. Metal atomundan değerlik elektronlarının hepsi verilince (Mg → Mg²⁺) ve ametal atomuna eksik elektronlar eklenince (S → S²⁻) dizilimin bir soy gazınkiyle aynı olduğunu. Kuraldan sapan bir değişikliğin (Na⁻, Mg⁺, O⁺) soy gaz dizilimine götürmediğini; Na⁻'nin Mg ile izoelektronik olduğu hâlde soy gaz diziliminde olmadığını.</div>
  <div class="sim">
    <h3>İzoelektronik grupları bul</h3>
    <div class="hint">Her turda bir tanecik kümesi var. Aynı elektron sayısına sahip olduğunu düşündüğün taneciklere dokunarak seç, sonra "Grubu kontrol et"e bas. Bir grup, o turdaki aynı elektron sayılı taneciklerin <b>hepsini</b> içermelidir. Doğru gruplar kilitlenir ve ortak dizilim yazılır; yanlışta seçtiğin taneciklerin elektron sayıları gösterilir. Tuzaklara dikkat: aynı elementin atomu ve iyonu aynı grupta olmaz. Üç turun sonuncusunda üç grup var.</div>
    <div class="ctrl" id="izCards"></div>
    <div class="ctrl"><button id="izCheck">Grubu kontrol et</button><button class="alt" id="izClear">Seçimi temizle</button><button class="alt" id="izNext">Sonraki tur</button></div>
    <div class="readout" id="izOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>İzoelektronik olmanın ölçütünün elektron sayısı ve dizilim olduğunu, element ya da yük olmadığını: 10 elektronlu dizide eksi yüklü (N³⁻, O²⁻, F⁻), yüksüz (Ne) ve artı yüklü (Na⁺, Mg²⁺, Al³⁺) tanecikler bir aradadır. Bir atom ile kendi iyonunun (Na ile Na⁺) elektron sayısı farklı olduğu için aynı gruba girmediğini. Elektron sayısını bulmanın tek kuralının "proton sayısı − yük" olduğunu.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) İyon kurucuda Ca'yı seç ve iki elektron ver: katman sayısı nasıl değişti? Sonra Cl'yi seçip bir elektron al: katman sayısı değişti mi? Neden? &nbsp; 2) İyon kurucuda O, F, Na, Mg, Al için "Kurala göre iyon"a bas. Beşinin ortak dizilimi ne? Hangilerinin proton sayısı 10'dan küçük, hangilerininki büyük; bunun yükün işaretiyle ilişkisi ne? &nbsp; 3) Al'den yalnız bir elektron verince (Al⁺) hangi orbital boşaldı? Bu tanecik soy gaz diziliminde mi? &nbsp; 4) İzoelektronik turlarında, gruptaki taneciklerin proton sayıları ile yükleri arasında hangi düzeni görüyorsun?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · ₁₉K ve ₉F atomlarının iyonlarını, dizilimlerini ve izoelektronik oldukları soy gazları bul</h3>
    <ol class="steps">
      <li>[[z:K]]: [[c:K]] ([[s:K]]). En dış katman n = 4, orada yalnız 4s¹ var → değerlik elektronu [[v:K]].<div class="why">K 1A grubundadır (alkali metal); değerlik elektronu sayısı grup numarasına eşittir.</div></li>
      <li>K → [[l:K:1]]: 4s'deki elektron ayrılır → [[c:K:1]] ([[s:K:1]]); 19 proton, [[e:K:1]] elektron → Ar ile izoelektronik. Katman sayısı 4'ten 3'e iner.<div class="why">Katyonda elektron en büyük n'li katmandan ayrılır; tek değerlik elektronu gidince en dış katman tamamen boşalır.</div></li>
      <li>[[z:F]]: [[c:F]], değerlik elektronu [[v:F]] → 8 − 7 = 1 elektron alır: [[l:F:-1]] [[c:F:-1]]; 9 proton, [[e:F:-1]] elektron → Ne ile izoelektronik. Katman sayısı 2 kalır.<div class="why">Anyonda gelen elektron aynı katmanın yarı dolu 2p orbitaline girer; yeni katman açılmaz.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · O²⁻, Ne, Mg²⁺, S²⁻, Ar ve Ca²⁺ taneciklerini izoelektronik gruplara ayır (₈O, ₁₀Ne, ₁₂Mg, ₁₆S, ₁₈Ar, ₂₀Ca)</h3>
    <ol class="steps">
      <li>Elektron sayıları: O²⁻ 8 + 2 = [[e:O:-2]] · Ne [[e:Ne]] · Mg²⁺ 12 − 2 = [[e:Mg:2]] · S²⁻ 16 + 2 = [[e:S:-2]] · Ar [[e:Ar]] · Ca²⁺ 20 − 2 = [[e:Ca:2]].<div class="why">Elektron sayısı = proton sayısı − yük. Eksi yük elektron fazlasıdır, artı yük elektron eksiğidir.</div></li>
      <li>İki grup: {O²⁻, Ne, Mg²⁺} 10 elektron, dizilim [[c:Ne]]; {S²⁻, Ar, Ca²⁺} 18 elektron, dizilim [[c:Ar]].<div class="why">İlk 20 elementte aynı elektron sayısı aynı dizilim demektir; ikisi birlikte izoelektronikliğin ölçütüdür.</div></li>
      <li>Grup içindeki tanecikler farklı elementlerdir: O²⁻ 8, Ne 10, Mg²⁺ 12 proton içerir.<div class="why">İzoelektronik olmak aynı tanecik olmak değildir; elementin kimliğini proton sayısı belirler.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · ₁₃Al → Al³⁺: elektronlar hangi orbitallerden, hangi sırayla ayrılır?</h3>
    <ol class="steps">
      <li>[[z:Al]]: [[c:Al]] ([[s:Al]]). En dış katman n = 3: 3s² 3p¹ → [[v:Al]] değerlik elektronu.<div class="why">Al 3A grubundadır (toprak metalleri); değerlik elektronu sayısı 3, beklenen yük +3.</div></li>
      <li>Önce 3p'deki 1 elektron, sonra 3s'deki 2 elektron ayrılır. Eşleşmemiş elektron sayısı [[u:Al]]'den [[u:Al:3]]'a iner.<div class="why">Elektronlar en dış katmandan ayrılır; aynı katmanda önce daha yüksek enerjili p, sonra s elektronları gider.</div></li>
      <li>[[l:Al:3]]: [[c:Al:3]] ([[s:Al:3]]); 13 proton, [[e:Al:3]] elektron → Ne ile izoelektronik. n = 3 katmanı tamamen boşaldı.<div class="why">Ulaşılan dizilim bir önceki soy gazın dizilimidir; bütün alt kabuklar tam doludur (küresel simetrik).</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · ₁₅P → P³⁻: Hund ve Pauli kurallarıyla 3p'ye giren elektronlar</h3>
    <ol class="steps">
      <li>[[z:P]]: [[c:P]]. 3p³ orbital kutularında [↑][↑][↑]: [[u:P]] eşleşmemiş elektron.<div class="why">Hund kuralı: eş enerjili orbitallere elektronlar önce tek tek ve aynı spinle girer. Yarı dolu p³ küresel simetriktir.</div></li>
      <li>Değerlik elektronu [[v:P]] → 8 − 5 = 3 elektron alır. Her biri bir 3p orbitaline, oradaki elektronla zıt spinle girer: [↑↓][↑↓][↑↓].<div class="why">Pauli dışlama ilkesi: bir orbitalde en çok iki elektron bulunur ve spinleri zıttır. 3p dolmadan 4s'ye elektron girmez (Aufbau).</div></li>
      <li>[[l:P:-3]]: [[c:P:-3]]; 15 proton, [[e:P:-3]] elektron → Ar ile izoelektronik. Eşleşmemiş elektron [[u:P:-3]], katman sayısı 3 kalır.<div class="why">Yarı dolu p³ küresel simetrik olsa da soy gaz dizilimi değildir; anyon tam dolu 3s² 3p⁶ dizilimine ulaşır.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Sodyum neden Na²⁺, magnezyum neden Mg³⁺ iyonu oluşturmaz? (Hafta 7 verileriyle)</h3>
    <ol class="steps">
      <li>Na: İE₁ ≈ 496, İE₂ ≈ 4562 kJ/mol; İE₂ / İE₁ ≈ 9,2. İkinci elektron Na⁺ iyonunun [[c:Na:1]] dizilimindeki dolu 2p alt kabuğundan koparılmak zorundadır.<div class="why">İkinci elektron daha iç bir katmandadır (n = 2): çekirdeğe daha yakın, daha sıkı tutulur. Soy gaz dizilimini bozmak çok enerji ister.</div></li>
      <li>Mg: İE₁ ≈ 738, İE₂ ≈ 1451, İE₃ ≈ 7733 kJ/mol. Büyük sıçrama İE₂ → İE₃ arasında (≈ 5,3 kat).<div class="why">İlk iki elektron 3s'den ayrılır; üçüncü elektron Ne dizilimli Mg²⁺ iyonunun 2p alt kabuğundan gelir.</div></li>
      <li>Genelleme: A grubu metalleri değerlik elektronlarının hepsini verir ama iç katmandan elektron vermez; yük = değerlik elektronu sayısı. Al için de büyük sıçrama İE₃ → İE₄ arasındadır (2745 → 11577 kJ/mol, ≈ 4,2 kat).<div class="why">Dizilimden çıkardığımız genelleme, bağımsız bir veri türüyle (ardışık iyonlaşma enerjileri) doğrulanıyor. Bu ilişkiyi Hafta 10'da ayrıntılı işleyeceğiz.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · X³⁻, Y²⁺ ve T taneciklerinin üçü de 18 elektronludur; T bir soy gaz atomudur. X, Y ve T'yi bul</h3>
    <ol class="steps">
      <li>T nötr bir atomdur: 18 elektron → 18 proton → T = ₁₈Ar.<div class="why">Nötr atomda elektron sayısı proton sayısına eşittir.</div></li>
      <li>X³⁻: proton − (−3) = 18 → proton = 15 → X = ₁₅P. Y²⁺: proton − 2 = 18 → proton = 20 → Y = ₂₀Ca.<div class="why">Elektron sayısı = proton sayısı − yük; denklemi proton sayısı için çöz.</div></li>
      <li>X: [[c:P]] (5A, 3. periyot). Y: [[c:Ca]] (2A, toprak alkali metal, 4. periyot). Atom numarası sırası Y &gt; T &gt; X; üç taneciğin ortak dizilimi [[c:Ar]].<div class="why">İzoelektronik tanecikler aynı periyottan gelmek zorunda değildir: Ca atomu 4 katmanlıdır ama Ca²⁺ iyonu 3 katmanlıdır.</div></li>
    </ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir. Sorular ilk 20 elementle sınırlıdır.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Katyon oluşumu</b>Metaller (1A, 2A, Al) değerlik elektronlarının hepsini verir: yük = + değerlik e⁻. Elektronlar en dış katmandan (en büyük n) ayrılır; aynı katmanda önce p, sonra s. Katman sayısı bir azalır; dizilim bir önceki soy gazınkidir: [[l:Na:1]], [[l:Mg:2]], [[l:Al:3]] → Ne; [[l:K:1]], [[l:Ca:2]] → Ar.</div>
    <div class="card"><b>Anyon oluşumu</b>Ametaller (5A, 6A, 7A) 8 − değerlik e⁻ kadar elektron alır: N³⁻, O²⁻, F⁻ → Ne; P³⁻, S²⁻, Cl⁻ → Ar. Elektronlar aynı katmanın yarı dolu ya da boş orbitallerine Aufbau, Pauli ve Hund kurallarıyla girer; katman sayısı değişmez, eşleşmemiş elektron kalmaz.</div>
    <div class="card"><b>İzoelektronik tanecikler</b>Elektron sayısı ve dizilimi aynı, proton sayısı farklı tanecikler. Elektron sayısı = proton sayısı − yük. 2 e⁻: H⁻, He, Li⁺, Be²⁺ · 10 e⁻: N³⁻, O²⁻, F⁻, Ne, Na⁺, Mg²⁺, Al³⁺ · 18 e⁻: P³⁻, S²⁻, Cl⁻, Ar, K⁺, Ca²⁺. İzoelektronik olmak kararlılık demek değildir (Na⁻ ve Mg).</div>
    <div class="card"><b>Grup adları ve iyon yükleri</b>1A alkali metaller (H hariç) +1 · 2A toprak alkali metaller +2 · 3A toprak metalleri (Al +3) · 7A halojenler −1 · 8A soy gazlar iyon oluşturmaz. 5A −3, 6A −2. B, C ve Si genellikle elektron paylaşır. İyon oluşurken proton sayısı hiç değişmez.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>İyon oluşurken proton sayısının da değiştiğini sanmak ("Na⁺'nın 10 protonu var"). Değişen yalnız elektron sayısıdır: Na⁺ 11 proton, 10 elektron.</li>
    <li>Elektron sayısını yanlış hesaplamak: Cl⁻ için 17 − 1 = 16 demek. Doğrusu elektron = proton − yük = 17 − (−1) = 18.</li>
    <li>Değerlik elektronu sayısını iyon yükü sanmak: O için O⁶⁺ ya da O⁶⁻, N için N⁵⁻ yazmak. Ametal 8 − değerlik kadar elektron alır: O²⁻, N³⁻.</li>
    <li>Anyonda alınan elektronu yeni bir katmana (Cl⁻ için 4s'ye) koymak ya da katyonda katman sayısının azaldığını unutmak. Anyonda katman sayısı aynı kalır; katyonda en dış katman boşalır.</li>
    <li>İzoelektronik tanecikleri aynı tanecik ya da aynı element sanmak, ya da bir atomla kendi iyonunu (Na ile Na⁺) izoelektronik saymak. İzoelektronik = aynı elektron sayısı ve dizilimi; proton sayıları farklıdır.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div><b>Hafta 10: Periyodik özellikler (KİM.9.1.8, KİM.9.1.4).</b> Atom yarıçapı, iyonlaşma enerjisi ve elektronegatifliği bir arada yorumlayacağız; iyonlaşma enerjisindeki düzensizlikleri küresel simetriyle açıklayacak, ardışık iyonlaşma enerjilerinden kararlı iyonu bulacağız. Bu hafta "Na⁺ olur ama Na²⁺ olmaz" sorusuna dizilimle cevap verdik; gelecek hafta aynı soruya enerji verileriyle bakacağız. Hazırlık: 10 elektronlu O²⁻, F⁻, Na⁺, Mg²⁺ ve Al³⁺ iyonlarını proton sayısına göre sırala ve hangisinin en küçük olacağını tahmin et.<br><br><b>AD-2 (Ara Değerlendirme 2)</b> Hafta 12'den sonra yapılacak ve Hafta 5-12'yi kapsayacak.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
SEC=X(SEC.replace('__GRP_TABLE__',GRP_TABLE).replace('__ISO_TABLE__',ISO_TABLE))

# =====================================================================
# 4) Hatırlatma ve test
# =====================================================================
MINI_L=[
 {"s":"<span class=\"tag\">Geçen hafta</span> ₈O, ₉F, ₁₁Na ve ₁₇Cl atomlarından elektronegatifliği en büyük olan hangisidir?","o":["F","O","Cl","Na"],"a":0,
  "e":"Pauling ölçeğinde F 4,0 &gt; O 3,5 &gt; Cl 3,0 &gt; Na 0,9. Elektronegatiflik periyotta sağa artar, grupta aşağı azalır; F tablonun sağ üstündedir (soy gazlar hariç). Bu hafta: elektronegatifliği büyük F, O ve Cl iyon oluştururken elektron alır (F⁻, O²⁻, Cl⁻); Na elektron verir (Na⁺)."},
 {"s":"<span class=\"tag\">2 hafta önce</span> Na⁺ ve Mg²⁺ iyonlarının ikisinde de 10 elektron vardır (₁₁Na, ₁₂Mg). Bu iki iyon için aşağıdakilerden hangisi doğrudur?","o":["Mg²⁺ daha küçüktür; aynı sayıdaki elektronu daha çok proton çeker","Na⁺ daha küçüktür; çünkü yükü daha küçüktür","Elektron sayıları aynı olduğu için yarıçapları eşittir","Mg²⁺ daha büyüktür; çünkü proton sayısı daha büyüktür"],"a":0,
  "e":"Na⁺ ≈ 102 pm, Mg²⁺ ≈ 72 pm (H7). İki iyon izoelektroniktir; 10 elektronu Na⁺'da 11, Mg²⁺'da 12 proton çeker. Proton sayısı büyük olan daha küçüktür. Elektron sayısının aynı olması yarıçapın aynı olması demek değildir. Bu hafta: izoelektronik taneciklerin tanımı ve grupları."},
 {"s":"<span class=\"tag\">5 hafta önce</span> ₁₆S atomunun değerlik (valans) elektronu sayısı kaçtır?","o":["6","4","16","2"],"a":0,
  "e":"[[z:S]]: [[c:S]]. En dış katman n = 3: 3s² 3p⁴ → 6 değerlik elektronu (6A). 4 yalnız 3p'yi, 2 yalnız 3s'yi saymak; 16 toplam elektron sayısıdır. Bu hafta: S, 8 − 6 = 2 elektron alır → [[l:S:-2]] [[c:S:-2]] (Ar ile izoelektronik)."}]

QUIZ_L=[
 # --- temel (4) ---
 {"s":"₁₂Mg atomu Mg²⁺ iyonuna dönüşürken elektronlar hangi orbitalden ayrılır?","o":["3s orbitalinden","2p orbitalinden","3p orbitalinden","1s orbitalinden"],"a":0,
  "e":"[[z:Mg]]: [[c:Mg]]. En dış katman n = 3 ve orada yalnız 3s² vardır; iki elektron 3s'den ayrılır → [[l:Mg:2]] [[c:Mg:2]]. 2p iç katmandadır ve dolu kalır; Mg'nin 3p orbitalinde elektronu yoktur; 1s en iç orbitaldir."},
 {"s":"Aşağıdaki taneciklerden hangisinin elektron dizilimi [[c:Ne]] <b>değildir</b>? (₈O, ₁₁Na, ₁₂Mg, ₁₇Cl)","o":["Cl⁻","O²⁻","Na⁺","Mg²⁺"],"a":0,
  "e":"Elektron sayıları: Cl⁻ 17 + 1 = [[e:Cl:-1]] → [[c:Cl:-1]]; O²⁻ [[e:O:-2]], Na⁺ [[e:Na:1]], Mg²⁺ [[e:Mg:2]]. 10 elektronlu üç tanecik Ne ile izoelektroniktir; Cl⁻ ise Ar ile izoelektroniktir."},
 {"s":"₁₇Cl⁻ iyonu için aşağıdakilerden hangisi doğrudur?","o":["17 proton ve 18 elektron içerir; Ar ile izoelektroniktir","18 proton ve 17 elektron içerir; Ar ile izoelektroniktir","17 proton ve 16 elektron içerir; S ile izoelektroniktir","17 proton ve 18 elektron içerir; Ne ile izoelektroniktir"],"a":0,
  "e":"Proton sayısı iyon oluşurken değişmez: 17. Elektron = 17 − (−1) = [[e:Cl:-1]]. Dizilim [[c:Cl:-1]] = Ar'ın dizilimi. 18 proton Ar atomunun kendisidir; 16 elektron yükü −1 yerine +1 sanmaktır; Ne 10 elektronludur."},
 {"s":"Halojenler (7A grubu) iyon oluştururken genellikle aşağıdakilerden hangisini yapar?","o":["1 elektron alarak −1 yüklü iyon oluşturur","1 elektron vererek +1 yüklü iyon oluşturur","7 elektron vererek +7 yüklü iyon oluşturur","2 elektron alarak −2 yüklü iyon oluşturur"],"a":0,
  "e":"Halojenlerin değerlik dizilimi ns² np⁵'tir (7 değerlik elektronu). 8 − 7 = 1 elektron alarak soy gaz dizilimine ulaşırlar: F⁻, Cl⁻. +1 yük 1A'nın (alkali metaller), −2 yük 6A'nın tipik yüküdür; 7 elektron vermek değerlik elektronu sayısını yük sanmaktır."},
 # --- orta (5) ---
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bir sporcu içeceğinin etiketinde sodyum, potasyum, magnezyum, kalsiyum ve klorür yazar; bunlar içecekte Na⁺, K⁺, Mg²⁺, Ca²⁺ ve Cl⁻ iyonları olarak bulunur (₁₁Na, ₁₂Mg, ₁₇Cl, ₁₉K, ₂₀Ca).<br>Aşağıdaki iyon çiftlerinden hangisi izoelektroniktir?","o":["K⁺ ve Cl⁻","Na⁺ ve K⁺","Mg²⁺ ve Ca²⁺","Na⁺ ve Cl⁻"],"a":0,
  "e":"Elektron sayıları: Na⁺ 10, Mg²⁺ 10, K⁺ 18, Ca²⁺ 18, Cl⁻ 18. K⁺ ve Cl⁻'nin ikisi de 18 elektronlu, dizilimleri [[c:Ar]]. Na⁺ ile K⁺ aynı gruptandır ama elektron sayıları farklıdır (10 ve 18); Mg²⁺ ile Ca²⁺ de öyle; Na⁺ 10, Cl⁻ 18 elektronludur. Aynı grup ya da aynı yük izoelektronik olmak demek değildir."},
 {"s":"Elektron dizilimi [[c:S]] olan X atomu tipik iyonunu oluşturduğunda aşağıdakilerden hangisi gerçekleşir?","o":["2 elektron alır; oluşan X²⁻ iyonu Ar ile izoelektroniktir","2 elektron verir; oluşan X²⁺ iyonu Ne ile izoelektroniktir","6 elektron verir; oluşan X⁶⁺ iyonu Ne ile izoelektroniktir","4 elektron alır; oluşan X⁴⁻ iyonu Ar ile izoelektroniktir"],"a":0,
  "e":"En dış katman 3s² 3p⁴ → 6 değerlik elektronu (6A, ametal). 8 − 6 = 2 elektron alır: X²⁻ [[c:S:-2]] = Ar dizilimi. 2 elektron vermek X²⁺'yı 3s² 3p² dizilimine götürür (soy gaz değil); 6 elektron vermek ametal için çok fazladır; 4 elektron alan iyon 20 elektronlu olur ve 4s'ye elektron girer."},
 {"s":"₁₃Al atomu Al³⁺ iyonuna dönüşürken aşağıdakilerden hangisi gerçekleşir?","o":["Önce 3p'deki 1, sonra 3s'deki 2 elektron ayrılır; iyonda 2 katman kalır","Önce 3s'deki 2, sonra 3p'deki 1 elektron ayrılır; iyonda 3 katman kalır","2p orbitalinden 3 elektron ayrılır; iyonda 3 katman kalır","3p orbitallerine 3 elektron girer; iyonda 3 katman kalır"],"a":0,
  "e":"[[z:Al]]: [[c:Al]] ([[s:Al]]). Elektronlar en dış katmandan, aynı katmanda önce p sonra s olarak ayrılır: 3p¹, sonra 3s². [[l:Al:3]]: [[c:Al:3]] ([[s:Al:3]]): n = 3 katmanı boşalır, 2 katman kalır. 2p iç katmandadır; Al bir metaldir, elektron almaz; Al³⁺'da 3 katman kalmaz."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Diş macunlarının çoğunda florür iyonu (F⁻) bulunur; örneğin sodyum florür (NaF) olarak (₉F, ₁₁Na).<br>F atomundan F⁻ iyonu oluşumu ile ilgili aşağıdakilerden hangisi doğrudur?","o":["Elektron 2p orbitaline girer; F⁻ ile Na⁺ aynı dizilime sahiptir","Elektron 3s orbitaline girer; F⁻ iyonunun katman sayısı 3 olur","F⁻ iyonu 9 elektron içerir; dizilimi F atomununkiyle aynıdır","Elektron alınca proton sayısı da 1 artar; F⁻ iyonu Ne atomuna dönüşür"],"a":0,
  "e":"[[z:F]]: [[c:F]]. Gelen elektron 2p'deki yarı dolu orbitale girer: F⁻ [[c:F:-1]], 10 elektron. Na⁺ da 10 elektronludur ve dizilimi aynıdır: NaF'deki iki iyon izoelektroniktir. 2p dolmadan 3s'ye elektron girmez; F⁻'de 9 değil 10 elektron vardır; proton sayısı değişmez, F⁻ flor olarak kalır."},
 {"s":"₇N atomu N³⁻ iyonuna dönüşüyor. N atomundaki ve N³⁻ iyonundaki eşleşmemiş elektron sayıları sırasıyla hangisidir?","o":["3 ve 0","5 ve 0","3 ve 3","1 ve 0"],"a":0,
  "e":"N: [[c:N]]; Hund kuralına göre 2p³ = [↑][↑][↑] → [[u:N]] eşleşmemiş elektron. N³⁻: [[c:N:-3]]; gelen üç elektron zıt spinle eşleşir → [↑↓][↑↓][↑↓], [[u:N:-3]]. 5 değerlik elektronu sayısıdır (2s² eşleşmiştir); \"3 ve 3\" gelen elektronların yeni orbitallere tek tek girdiğini sanmaktır; \"1 ve 0\" Hund kuralını unutup 2p³'ü [↑↓][↑][ ] yazmaktır."},
 # --- fen lisesi (3) ---
 {"s":"X²⁻, Y⁺ ve T³⁺ iyonlarının üçü de Ne ile izoelektroniktir. X, Y ve T'nin atom numaraları için aşağıdakilerden hangisi doğrudur?","o":["T &gt; Y &gt; X","X &gt; Y &gt; T","Y &gt; T &gt; X","X = Y = T"],"a":0,
  "e":"Üç iyon da 10 elektronludur. Proton = elektron + yük: X = 10 + (−2) = 8 (O), Y = 10 + 1 = 11 (Na), T = 10 + 3 = 13 (Al). Sıra T &gt; Y &gt; X. \"X &gt; Y &gt; T\" yükün işaretini ters kullanmaktır; elektron sayılarının eşit olması proton sayılarının eşit olması demek değildir."},
 {"s":"Elektron dizilimi [[c:Ar]] olan bir tanecik için yalnız bu bilgiyle aşağıdakilerden hangisi kesinlikle söylenebilir?","o":["18 elektronludur; proton sayısı bilinmeden hangi element olduğu söylenemez","Tanecik kesinlikle bir Ar atomudur","Tanecik kesinlikle eksi yüklü bir iyondur","Tanecik kesinlikle 3. periyottaki bir elementin iyonu ya da atomudur"],"a":0,
  "e":"Dizilim yalnız elektron sayısını (18) verir. Bu dizilim Ar atomuna, P³⁻, S²⁻, Cl⁻ anyonlarına ve K⁺, Ca²⁺ katyonlarına aittir. Katyon da olabileceği için \"kesinlikle eksi yüklü\" yanlıştır; K ve Ca 4. periyot elementleridir. Kimliği belirleyen proton sayısıdır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Süt ve peynirdeki kalsiyum, kemiklerde ve dişlerde Ca²⁺ iyonu olarak bulunur. ₂₀Ca atomunun katman dağılımı [[s:Ca]], ₁₇Cl.<br>Ca atomundan Ca²⁺ iyonu oluşumu ile ilgili verilen ifadelerden hangileri doğrudur?<br>I. Katman sayısı 4'ten 3'e iner.<br>II. Ca²⁺ ile Cl⁻ izoelektroniktir.<br>III. Elektronlar 3p orbitalinden ayrılır.","o":["I ve II","Yalnız II","II ve III","I, II ve III"],"a":0,
  "e":"Ca: [[c:Ca]]. İki değerlik elektronu en dış katmandaki 4s'den ayrılır (III yanlış); n = 4 katmanı boşalır: [[l:Ca:2]] [[c:Ca:2]] ([[s:Ca:2]]), 3 katman (I doğru). Ca²⁺ [[e:Ca:2]], Cl⁻ [[e:Cl:-1]] elektronludur; dizilimleri aynıdır (II doğru)."},
 # --- açık uçlu (2) ---
 {"open":True,"s":"<b>Veri seti</b> (atom → iyon): [[z:Li]] [[c:Li]] → [[l:Li:1]] [[c:Li:1]] · [[z:O]] [[c:O]] → [[l:O:-2]] [[c:O:-2]] · [[z:Mg]] [[c:Mg]] → [[l:Mg:2]] [[c:Mg:2]] · [[z:Cl]] [[c:Cl]] → [[l:Cl:-1]] [[c:Cl:-1]] · [[z:K]] [[c:K]] → [[l:K:1]] [[c:K:1]].<br>(a) Metal atomlarında elektronların hangi katmandan ayrıldığına, ametal atomlarında hangi orbitallere girdiğine ilişkin örüntüyü yaz. (b) İyon yükü ile değerlik elektronu sayısı arasındaki ilişkiyi bir genelleme olarak ifade et. (c) Genellemeni kullanarak ₂₀Ca ve ₁₅P'nin iyonlarını, dizilimlerini ve izoelektronik oldukları soy gazı tahmin et.",
  "ans":"(a) Metallerde (Li, Mg, K) elektronlar en dış katmandan (en büyük n: 2s, 3s, 4s) ayrılır ve bu katman tamamen boşalır; katman sayısı bir azalır. Ametallerde (O, Cl) elektronlar aynı katmanın yarı dolu p orbitallerine (2p, 3p) girer; katman sayısı değişmez. Her iyonun dizilimi bir soy gazınkiyle aynıdır (He, Ne, Ar). (b) Metal iyonunun yükü = + değerlik elektronu sayısı (bütün değerlik elektronlarını verir); ametal iyonunun yükü = −(8 − değerlik elektronu sayısı). Böylece her iki tür de en yakın soy gaz dizilimine ulaşır. (c) [[z:Ca]] [[c:Ca]]: 2 değerlik elektronu → [[l:Ca:2]] [[c:Ca:2]], Ar ile izoelektronik. [[z:P]] [[c:P]]: 5 değerlik elektronu → 8 − 5 = 3 elektron alır → [[l:P:-3]] [[c:P:-3]], Ar ile izoelektronik.",
  "e":"Örüntü (en dış katmandan çıkış / aynı katmana giriş, soy gaz dizilimi) + genelleme (metal: +değerlik; ametal: −(8 − değerlik)) + doğru tahminler (Ca²⁺ ve P³⁻, ikisi de Ar dizilimi) beklenir."},
 {"open":True,"s":"Bir öğrenci şöyle düşünüyor: \"Na atomu bir elektron alırsa Na⁻ olur; dizilimi 1s² 2s² 2p⁶ 3s² olur ve Mg atomuyla izoelektronik olur. İzoelektronik tanecikler aynı dizilimde olduğuna göre sodyumun tipik iyonu Na⁻ olabilir.\" (₁₁Na, ₁₂Mg) (a) Na⁻ ile Mg gerçekten izoelektronik midir? Elektron sayılarıyla göster. (b) Öğrencinin akıl yürütmesindeki hata nedir? Sodyumun bileşiklerinde neden Na⁺ olarak bulunduğunu soy gaz dizilimi kavramıyla açıkla. (c) Buradan iyon oluşumuna ilişkin hangi genellemeye ulaşırsın?",
  "ans":"(a) Evet. Na⁻: 11 − (−1) = 12 elektron; Mg: 12 elektron. İkisinin dizilimi de [[c:Na:-1]]. (b) İzoelektronik olmak kararlılık göstermez; Mg'nin dizilimi bir soy gaz dizilimi değildir (Mg de 3s² elektronlarını vererek Mg²⁺ olur). 3s² küresel simetrik olsa da tam dolu ns² np⁶ değildir. Na'nın en dış katmanında tek elektron (3s¹) vardır; bu elektronu verince [[l:Na:1]] [[c:Na:1]] olur: Ne dizilimi, bütün alt kabuklar tam dolu. Elektron alarak soy gaz dizilimine (Ar) ulaşmak için Na'nın 7 elektron alması gerekirdi; Na⁻'den sonra bile 6 elektron eksik kalır. (c) A grubu elementleri en yakın soy gaz dizilimine en az elektron alışverişiyle ulaştıran iyonu oluşturur: metaller değerlik elektronlarını verir, ametaller 8 − değerlik kadar elektron alır. Bir taneciğin kararlı olup olmadığına izoelektronik olduğu taneciğe göre değil, soy gaz diziliminde olup olmadığına göre karar verilir.",
  "e":"Na⁻ ve Mg için 12 elektron ve aynı dizilim + hata: izoelektronik olmak kararlılık değildir, Mg soy gaz değildir + Na⁺ = Ne dizilimi (3s¹ elektronu verilir) + genelleme: en yakın soy gaz dizilimi, en az elektron alışverişi beklenir."}]
for q in MINI_L+QUIZ_L:
    for k in ('s','e','ans'):
        if k in q:q[k]=X(q[k])
    if 'o' in q:q['o']=[X(o) for o in q['o']]

# --- test standardı ---
mc=[q for q in QUIZ_L if not q.get('open')]
assert len(QUIZ_L)==14 and len(mc)==12 and sum(1 for q in QUIZ_L if q.get('open'))==2 and len(MINI_L)==3
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc+MINI_L)
assert all(q.get('e') for q in QUIZ_L+MINI_L) and all(q.get('ans') for q in QUIZ_L if q.get('open'))
plain=lambda s:_html.unescape(re.sub(r'<[^>]+>','',s))
_longest=sum(1 for q in mc if all(len(plain(q['o'][0]))>len(plain(o)) for o in q['o'][1:]))
assert _longest<=4,('doğru seçenek en uzun',_longest)

# --- cevapların motorla yeniden hesaplanması ---
def tan(t):      # 'Na⁺' → ('Na',1)
    m=re.fullmatch(r'([A-Z][a-z]?)([¹²³⁴]?)([⁺⁻]?)',t);s,n,sg=m.groups()
    n={'':1,'¹':1,'²':2,'³':3,'⁴':4}[n];return s,(0 if not sg else (n if sg=='⁺' else -n))
assert tan('Mg²⁺')==('Mg',2) and tan('N³⁻')==('N',-3) and tan('Ne')==('Ne',0) and tan('Cl⁻')==('Cl',-1)
EL=lambda t:ecount(*tan(t))
assert rem_seq(12,2)[1]==['3s','3s'] and QUIZ_L[0]['o'][0].startswith('3s') and '3p' not in aufbau(12)                               # Q0
_q1=QUIZ_L[1]['o'];assert [EL(t)==10 for t in _q1]==[False,True,True,True]                                                           # Q1
assert ecount('Cl',-1)==18 and ion_cfg(17,-1)==aufbau(18) and QUIZ_L[2]['o'][0].startswith('17 proton ve 18')                       # Q2
assert all(EXP[s]==-1 for s in ('F','Cl')) and QUIZ_L[3]['o'][0].startswith('1 elektron alarak −1')                                   # Q3
_q4=[o.split(' ve ') for o in QUIZ_L[4]['o']];assert [EL(a)==EL(b) for a,b in _q4]==[True,False,False,False]                         # Q4
assert EXP['S']==-2 and ion_cfg(16,-2)==aufbau(18) and ion_cfg(16,2)!=aufbau(10) and ion_cfg(16,-4)==aufbau(20) and '4s' in aufbau(20) # Q5
assert rem_seq(13,3)[1]==['3p','3s','3s'] and len(shells(ion_cfg(13,3)))==2                                                          # Q6
assert ion_cfg(9,-1)==aufbau(10)==ion_cfg(11,1) and len(shells(ion_cfg(9,-1)))==2                                                    # Q7
assert (unp(aufbau(7)),unp(ion_cfg(7,-3)))==(3,0) and val(7)==5 and QUIZ_L[8]['o'][0]=='3 ve 0'                                     # Q8
_x={'X':10+(-2),'Y':10+1,'T':10+3}
assert (_x['X'],_x['Y'],_x['T'])==(8,11,13) and sorted(_x,key=_x.get,reverse=True)==['T','Y','X'] and plain(QUIZ_L[9]['o'][0])=='T > Y > X'  # Q9
_18=[lab(s,q) for s,q in SER[18]];assert set(_18)=={'P³⁻','S²⁻','Cl⁻','Ar','K⁺','Ca²⁺'} and per(19)==per(20)==4 and any(q>0 for s,q in SER[18])  # Q10
assert len(shells(aufbau(20)))==4 and len(shells(ion_cfg(20,2)))==3 and EL('Ca²⁺')==EL('Cl⁻') and rem_seq(20,2)[1]==['4s','4s'] and QUIZ_L[11]['o'][0]=='I ve II'  # Q11
assert EL('Na⁻')==EL('Mg')==12 and ion_cfg(11,-1)==aufbau(12) and 18-ecount('Na',0)==7 and 18-ecount('Na',-1)==6   # açık uçlu 2
assert ion_cfg(16,2)==aufbau(14) and fmt(aufbau(14)).endswith('3s² 3p²')                                              # Q5 açıklaması
assert [EN[s] for s in ('F','O','Cl','Na')]==[4.0,3.5,3.0,0.9] and MINI_L[0]['o'][0]=='F'                                           # MINI 0
assert IR['Mg²⁺']<IR['Na⁺'] and EL('Na⁺')==EL('Mg²⁺')                                                                               # MINI 1
assert val(16)==6 and MINI_L[2]['o'][0]=='6' and sum(aufbau(16)[o] for o in ('3p',))==4                                              # MINI 2

# --- program sınırı ve yasaklar ---
ALLTXT=SEC+J(MINI_L)+J(QUIZ_L)
for bad in ['elektron ilgi','Elektron ilgi','metalik özellik','Metalik özellik','ametalik','perdeleme','Perdeleme','etkin çekirdek','Z<sub>etkin','Ali Han','{{','[[','Ünite']:
    assert bad not in ALLTXT,bad
QM=J(MINI_L)+J(QUIZ_L)
assert not re.search(r'3d|\bFe\b|Fe²|Fe³|Zn|geçiş metal|4p',QM)                       # "Fen lisesi derinliği" kutusundan soru yok
assert not any(w in QM.lower() for w in ['iyonik bağ','lewis','kovalent','formül'])      # Tema 2 konuları testte yok
assert SEC.count('Lewis')==1
_fl=SEC.split('Fen lisesi derinliği (program dışı)');assert len(_fl)==2
assert all(s in SEC.split('id="t3"')[1].split('id="t4"')[0] for s in ['Fe²⁺','Zn²⁺']) and SEC.count('Fe²⁺')==1
# yapı
assert SEC.count('class="sim"')==4 and SEC.count('Bu simülasyon neyi gösteriyor?')==4 and SEC.count('class="hint"')==4
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2 and t3.count('<b>Bilgi')>=4
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]
assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and 'Hafta 12' in t8 and 'Hafta 5-12' in t8 and 'Gelecek haftaya köprü' in t8
t1=SEC.split('id="t1"')[1].split('id="t2"')[0]
CODES=['KİM.9.1.7','KİM.9.1.5']; CRUMB='Kimya · Tema 1 Etkileşim · Hafta 9 · '+', '.join(CODES)
assert all(c in CRUMB and c in t1 for c in CODES) and 'Program çıktıları' in t1
for blk in [SEC]+[q['s'] for q in QUIZ_L+MINI_L]+[o for q in mc+MINI_L for o in q['o']]+[q['e'] for q in QUIZ_L+MINI_L]+[q['ans'] for q in QUIZ_L if q.get('open')]:
    assert not re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]
# metindeki her tam dizilim yazımı iyi biçimli bir Aufbau dizilimi olmalı (yazım hatası denetimi)
_ok={fmt(aufbau(n)) for n in range(1,31)}
for m in re.finditer(r'1s[¹²](?: [2-4][spd][⁰¹²³⁴⁵⁶⁷⁸⁹]+)*',ALLTXT):
    assert m.group(0) in _ok,m.group(0)
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# =====================================================================
# 5) Simülasyon verileri
# =====================================================================
ELJS=[None]+[{'z':z,'s':SYM[z],'ad':ADI[SYM[z]],'p':per(z),'g':GA(SYM[z]),'v':val(z),'c':CLS[SYM[z]],'gad':GAD.get(GA(SYM[z]),''),
       'q':EXP.get(SYM[z])} for z in range(1,21)]
CF={}
for z in range(1,21):
    for e in range(max(0,z-4),min(20,z+4)+1):
        c=ion_cfg(z,z-e);assert c==aufbau(e)
        CF[f'{z}_{e}']=[[o,k] for o,k in c.items()]
assert CF['13_10']==[['1s',2],['2s',2],['2p',6]] and CF['1_0']==[] and CF['16_18'][-1]==['3p',6]
# izoelektronik listesi: nötr atomlar (Z ≤ 20) + kurala göre iyonlar + H⁺/H⁻
PARTS=[(SYM[z],0) for z in range(1,21)]+list(EXP.items())+[('H',1),('H',-1)]
ISO={e:[lab(s,q) for s,q in sorted(PARTS,key=lambda t:(Z(t[0]))) if ecount(s,q)==e] for e in range(0,21)}
assert ISO[10]==['N³⁻','O²⁻','F⁻','Ne','Na⁺','Mg²⁺','Al³⁺'] and ISO[18]==['P³⁻','S²⁻','Cl⁻','Ar','K⁺','Ca²⁺'] and ISO[12]==['Mg'] and ISO[2]==['H⁻','He','Li⁺','Be²⁺']
# orbital kutusu animasyonu
ANIMS=['Li⁺','Na⁺','Mg²⁺','Al³⁺','K⁺','Ca²⁺','N³⁻','O²⁻','F⁻','P³⁻','S²⁻','Cl⁻']
OAD={}
for t in ANIMS:
    s,q=tan(t);z=Z(s);fr=[aufbau(z)];steps=[]
    if q>0:
        c=dict(aufbau(z))
        for o in rem_seq(z,q)[1]:
            c[o]-=1;fr.append({k:v for k,v in c.items() if v>0});steps.append([o,'out'])
    else:
        for i in range(1,-q+1):
            a,b=aufbau(z+i-1),aufbau(z+i);o=[k for k in b if b[k]!=a.get(k,0)];assert len(o)==1;fr.append(b);steps.append([o[0],'in'])
    assert fr[-1]==aufbau(z-q) and len(steps)==abs(q) and unp(fr[-1])==0
    OAD[t]={'s':s,'z':z,'q':q,'zs':zs(s),'fr':[[[o,k] for o,k in f.items()] for f in fr],'st':steps,'u':[unp(f) for f in fr],
            'sh':['-'.join(map(str,shells(f))) for f in fr],'nob':NOB[z-q]}
assert OAD['Al³⁺']['st']==[['3p','out'],['3s','out'],['3s','out']] and OAD['N³⁻']['u']==[3,2,1,0] and OAD['O²⁻']['u']==[2,1,0] and OAD['Al³⁺']['u']==[1,0,1,0]
# izoelektronik grup oyunu
ROUNDS=[('Ne ile aynı dizilime sahip taneciklerin hepsini bul.',['F⁻','Na','Ne','O²⁻','Mg²⁺','F','Cl⁻','Al³⁺','Na⁺','O']),
        ('Ar ile aynı dizilime sahip taneciklerin hepsini bul.',['S²⁻','K','Ar','Ca²⁺','Cl','P³⁻','Ca','K⁺','S','Cl⁻']),
        ('Bu turda üç izoelektronik grup var. Hepsini bul.',['He','Ne','Li⁺','F⁻','Ar','Na⁺','Ca²⁺','H⁻','Cl⁻','Mg','Li'])]
IZD=[]
for task,cards in ROUNDS:
    es=[EL(t) for t in cards];grp={e for e in es if es.count(e)>=2}
    assert all(es.count(e)==1 for e in set(es)-grp)            # çeldiriciler tek başına
    IZD.append({'t':task,'c':[{'l':t,'e':EL(t),'p':Z(tan(t)[0])} for t in cards],'g':sorted(grp)})
assert [r['g'] for r in IZD]==[[10],[18],[2,10,18]]
NCFG={e:fmt(aufbau(e)) for e in range(1,21)}

# =====================================================================
# 6) Simülasyon kodu
# =====================================================================
SIM=r"""
/* --- yardımcılar --- */
let TIMERS=[];function later(fn,ms){const t=setTimeout(fn,ms);TIMERS.push(t);return t;}
function stopAll(){TIMERS.forEach(clearTimeout);TIMERS=[];if(typeof OA!=='undefined'&&OA.play){OA.play=false;oaDraw();}}
const SUPM={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','+':'⁺','-':'⁻'};
const sup=s=>String(s).split('').map(c=>SUPM[c]||c).join('');
const SUBM={'0':'₀','1':'₁','2':'₂','3':'₃','4':'₄','5':'₅','6':'₆','7':'₇','8':'₈','9':'₉'};
const sub=s=>String(s).split('').map(c=>SUBM[c]||c).join('');
const ELJ=__ELJS__,CF=__CF__,ISO=__ISO__,NCFG=__NCFG__;
const NOBG={2:'He',10:'Ne',18:'Ar'};
const ORBS=['1s','2s','2p','3s','3p','4s'];
const ionLab=(s,q)=>s+(q===0?'':sup((Math.abs(q)>1?Math.abs(q):'')+(q>0?'+':'-')));
const cfgStr=c=>c.length?c.map(([o,k])=>o+sup(k)).join(' '):'elektron yok';
const cmap=c=>{const m={};c.forEach(([o,k])=>m[o]=k);return m;};
function shellArr(c){const m={};c.forEach(([o,k])=>{const n=+o[0];m[n]=(m[n]||0)+k;});return Object.keys(m).sort().map(n=>m[n]);}
function boxv(o,k){if(o[1]==='s')return [k];return [0,1,2].map(i=>(k>i?1:0)+(k>3+i?1:0));}
function unpaired(c){let u=0;c.forEach(([o,k])=>boxv(o,k).forEach(b=>{if(b===1)u++;}));return u;}
const qtxt=q=>q===0?'0 (nötr)':(q>0?'+'+q:'−'+(-q));
function drawBox(svg,x,y,w,v,hl,col){
  svg.appendChild(el('rect',{x,y,width:w,height:w,rx:3,fill:css('--paper'),stroke:hl?'#ea580c':css('--ink2'),'stroke-width':hl?3:1.3}));
  if(v>=1)svg.appendChild(el('text',{x:x+w*(v===2?0.32:0.5),y:y+w*0.72,'text-anchor':'middle','font-size':String(Math.round(w*0.62)),'font-weight':'700',fill:col||css('--navy2')},'↑'));
  if(v===2)svg.appendChild(el('text',{x:x+w*0.68,y:y+w*0.72,'text-anchor':'middle','font-size':String(Math.round(w*0.62)),'font-weight':'700',fill:col||css('--navy2')},'↓'));}

/* --- Örüntü avcısı --- */
const PT=__PT__;
let PTq={i:4,g:null,rev:{},ok:0,n:0,msg:''};
function ptDraw(){const r=PT[PTq.i];
  const eb=$('#ptEls');eb.innerHTML='<span style="font-size:14px">Atom:</span>';
  PT.forEach((d,j)=>{const b=document.createElement('button');b.className=j===PTq.i?'':'alt';b.textContent=(PTq.rev[d.s]?'✔ ':'')+d.zs;b.dataset.s=d.s;b.onclick=()=>{PTq.i=j;PTq.g=null;PTq.msg='';ptDraw();};eb.appendChild(b);});
  const gb=$('#ptGuess');gb.innerHTML='<span style="font-size:14px">Tahminin:</span>';
  [3,2,1,-1,-2,-3].forEach(q=>{const b=document.createElement('button');b.className=PTq.g===q?'':'alt';b.textContent=qtxt(q);b.dataset.q=q;b.disabled=!!PTq.rev[r.s];b.onclick=()=>{PTq.g=q;PTq.msg='Tahminin: <b>'+ionLab(r.s,q)+'</b>. Şimdi "Göster"e bas.';ptDraw();};gb.appendChild(b);});
  let t='<table><tr><th>Atom</th><th>Atomun dizilimi</th><th>Değerlik e⁻</th><th>İyon</th><th>İyonun dizilimi</th><th>Ne oldu?</th><th>Soy gaz</th></tr>';
  PT.forEach((d,j)=>{const rv=PTq.rev[d.s];const st=j===PTq.i?' style="background:var(--gold2)"':'';
    t+='<tr'+st+'><td><b>'+d.zs+'</b> ('+d.g+')</td><td style="white-space:nowrap">'+d.c+'</td><td>'+d.v+'</td>'+(rv?'<td><b>'+d.il+'</b>'+(rv.g==null?'':(rv.g===d.q?' ✔':' ✘'))+'</td><td style="white-space:nowrap">'+d.ic+'</td><td>'+d.ch+'</td><td>'+d.nob+'</td>':'<td>?</td><td>?</td><td>?</td><td>?</td>')+'</tr>';});
  $('#ptTab').innerHTML=t+'</table>';
  const nr=Object.keys(PTq.rev).length;
  let m='<b>'+r.zs+' '+'</b>'+r.c+' · katmanlar '+r.sh+' · değerlik elektronu <b>'+r.v+'</b> ('+r.g+').';
  if(PTq.msg)m+='<br>'+PTq.msg;
  m+='<br>Açılan satır: '+nr+'/12 · doğru tahmin: '+PTq.ok+'/'+PTq.n+'.';
  if(nr>=6&&nr<12)m+='<br><b>Örüntü ipucu:</b> Açılan satırlarda iyonların dizilimlerine bak: kaç farklı dizilim var? Metal atomlarında yük ile değerlik elektronu sayısı arasında, ametallerde ise "8 − değerlik" ile yük arasında ne görüyorsun?';
  if(nr===12)m+='<br><b>Genelleme zamanı:</b> 1) Metaller kaç elektron veriyor ve elektronlar hangi katmandan çıkıyor? 2) Ametaller kaç elektron alıyor ve elektronlar hangi orbitale giriyor? 3) On iki iyonun dizilimi yalnız üç soy gazdan birine (He, Ne, Ar) benziyor mu? Cevapların 3.2\'deki genellemeyle uyuşuyor mu?';
  m+='<span id="ptRes" data-s="'+r.s+'" data-rev="'+nr+'" data-ok="'+PTq.ok+'"></span>';
  $('#ptOut').innerHTML=m;}
$('#ptShow').onclick=()=>{const r=PT[PTq.i];if(PTq.rev[r.s]){PTq.msg='Bu satır zaten açık. Başka bir atom seç.';ptDraw();return;}
  if(PTq.g==null){PTq.msg='Önce bir tahmin seç (ya da "Hepsini göster"e bas).';ptDraw();return;}
  const ok=PTq.g===r.q;PTq.n++;if(ok)PTq.ok++;PTq.rev[r.s]={g:PTq.g};
  PTq.msg=(ok?'✔ <b>Doğru.</b> ':'✘ Tahminin '+ionLab(r.s,PTq.g)+'; doğrusu <b>'+r.il+'</b>. ')+r.s+' '+(r.q>0?r.ch+': ':r.ch+': ')+r.ic+' → '+r.nob+' ile izoelektronik. Katmanlar '+r.sh+' → '+r.ish+'.';PTq.g=null;const ORD=['Li','Na','K','Mg','Ca','Al','N','O','F','P','S','Cl'].map(s=>PT.findIndex(d=>d.s===s)).filter(j=>j>=0),k0=ORD.indexOf(PTq.i);const nj=ORD.slice(k0+1).concat(ORD.slice(0,k0+1)).find(j=>!PTq.rev[PT[j].s]);if(nj!==undefined){PTq.i=nj;PTq.msg+='<br>Sıradaki atom seçildi: <b>'+PT[nj].zs+'</b>. Yükünü tahmin et ve "Göster"e bas.';}ptDraw();};
$('#ptAll').onclick=()=>{PT.forEach(d=>{if(!PTq.rev[d.s])PTq.rev[d.s]={g:null};});PTq.msg='Bütün satırlar açıldı (tahminsiz satırlar puanlanmadı).';ptDraw();};
$('#ptReset').onclick=()=>{PTq={i:4,g:null,rev:{},ok:0,n:0,msg:''};ptDraw();};

/* --- Orbital kutuları animasyonu --- */
const OAD=__OAD__,OAK=Object.keys(OAD);
const OPOS={'1s':[70,272],'2s':[70,218],'2p':[150,196],'3s':[70,140],'3p':[150,118],'4s':[70,62]};
let OA={k:'Al³⁺',i:0,play:false};
function oaBtns(){const box=$('#oaBtns');box.innerHTML='';OAK.forEach(k=>{const b=document.createElement('button');b.className=k===OA.k?'':'alt';b.textContent=k;b.dataset.k=k;
  b.onclick=()=>{stopAll();OA={k,i:0,play:false};oaBtns();oaDraw();};box.appendChild(b);});}
function oaDraw(){const d=OAD[OA.k],svg=$('#oaSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad');
  const fr=d.fr[OA.i],m=cmap(fr),st=OA.i>0?d.st[OA.i-1]:null,w=30;
  $('#oaPlay').textContent=OA.play?'Durdur':'Oynat';
  svg.appendChild(el('line',{x1:28,y1:300,x2:28,y2:40,stroke:ink2}));svg.appendChild(el('polygon',{points:'22,46 34,46 28,34',fill:ink2}));
  svg.appendChild(el('text',{x:18,y:170,'font-size':'11',fill:ink2,transform:'rotate(-90 18 170)','text-anchor':'middle'},'enerji'));
  ORBS.forEach(o=>{const [x,y]=OPOS[o],k=m[o]||0,bv=boxv(o,k),hl=st&&st[0]===o;
    svg.appendChild(el('text',{x:x-8,y:y+w*0.68,'text-anchor':'end','font-size':'13','font-weight':'700',fill:ink},o));
    bv.forEach((v,j)=>drawBox(svg,x+j*(w+4),y,w,v,hl));
    if(hl){const xe=x+bv.length*(w+4)+8,ye=y+w/2;
      if(st[1]==='out'){svg.appendChild(el('line',{x1:xe,y1:ye,x2:xe+58,y2:ye,stroke:bad,'stroke-width':3}));svg.appendChild(el('polygon',{points:(xe+64)+','+ye+' '+(xe+54)+','+(ye-6)+' '+(xe+54)+','+(ye+6),fill:bad}));
        svg.appendChild(el('text',{x:xe+70,y:ye+5,'font-size':'13','font-weight':'700',fill:bad},'e⁻ ayrıldı'));}
      else{svg.appendChild(el('line',{x1:xe+64,y1:ye,x2:xe+6,y2:ye,stroke:ok,'stroke-width':3}));svg.appendChild(el('polygon',{points:xe+','+ye+' '+(xe+10)+','+(ye-6)+' '+(xe+10)+','+(ye+6),fill:ok}));
        svg.appendChild(el('text',{x:xe+70,y:ye+5,'font-size':'13','font-weight':'700',fill:ok},'e⁻ girdi'));}}});
  const e=d.z-(OA.i===0?0:(d.q>0?OA.i:-OA.i)),q=d.z-e,lb=ionLab(d.s,q);
  const X0=400;svg.appendChild(el('text',{x:X0,y:40,'font-size':'22','font-weight':'700',fill:ink},lb));
  svg.appendChild(el('text',{x:X0,y:64,'font-size':'13',fill:ink2},d.zs+' → '+OA.k+' · adım '+OA.i+'/'+d.st.length));
  [['proton',d.z],['elektron',e],['yük',qtxt(q)],['katmanlar',d.sh[OA.i]],['eşleşmemiş e⁻',d.u[OA.i]]].forEach(([a,b],j)=>{
    svg.appendChild(el('text',{x:X0,y:96+j*24,'font-size':'14',fill:ink2},a+':'));svg.appendChild(el('text',{x:X0+120,y:96+j*24,'font-size':'14','font-weight':'700',fill:ink},String(b)));});
  const done=OA.i===d.st.length;
  svg.appendChild(el('rect',{x:X0-6,y:222,width:230,height:34,rx:8,fill:done?css('--ok2'):css('--bg'),stroke:done?ok:css('--line')}));
  svg.appendChild(el('text',{x:X0+109,y:244,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:done?ok:ink2},done?'Soy gaz dizilimi: '+d.nob+' ✔':'Henüz soy gaz dizilimi değil'));
  let msg='<b>'+lb+'</b>: '+cfgStr(fr)+'.';
  if(st)msg+=' '+(st[1]==='out'?'<b>'+st[0]+'</b> orbitalinden bir elektron <b>ayrıldı</b>: '+(st[0]==='3p'?'aynı katmanda önce p elektronu gider.':'en dış katmandaki elektron.'):'<b>'+st[0]+'</b> orbitaline bir elektron <b>girdi</b>: '+(d.u[OA.i]<d.u[OA.i-1]?'yarı dolu orbitaldeki elektronla zıt spinle eşleşti (Pauli).':'boş orbitale girdi.'));
  else msg+=' Nötr atom. "Bir adım"a bas.';
  if(done)msg+='<br>Sonuç: '+d.zs+' → <b>'+OA.k+'</b>, '+d.nob+' ile izoelektronik; bütün kutular ya tam dolu ya boş, eşleşmemiş elektron yok.';
  msg+='<span id="oaRes" data-k="'+OA.k+'" data-i="'+OA.i+'" data-e="'+e+'"></span>';
  $('#oaOut').innerHTML=msg;}
function oaStep(){const d=OAD[OA.k];if(OA.i<d.st.length){OA.i++;}oaDraw();
  if(OA.play){if(OA.i<d.st.length)later(oaStep,900);else{OA.play=false;oaDraw();}}}
$('#oaStep').onclick=()=>{if(OA.play){stopAll();}const d=OAD[OA.k];if(OA.i>=d.st.length)OA.i=0;else OA.i++;oaDraw();};
$('#oaPlay').onclick=()=>{if(OA.play){stopAll();return;}const d=OAD[OA.k];if(OA.i>=d.st.length)OA.i=0;
  if(motionOn()){OA.play=true;oaDraw();later(oaStep,600);}else{OA.i=d.st.length;oaDraw();}};
$('#oaBack').onclick=()=>{stopAll();OA.i=0;oaDraw();};

/* --- İyon kurucu --- */
let IK={z:11,e:11};
const ikLim=z=>[Math.max(0,z-4),Math.min(20,z+4)];
function ikDraw(){const d=ELJ[IK.z],z=IK.z,e=IK.e,q=z-e,svg=$('#ikSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),ok=css('--ok'),bad=css('--bad'),ln=css('--line');
  const c=CF[z+'_'+e],c0=CF[z+'_'+z],sh=shellArr(c),sh0=shellArr(c0),lb=ionLab(d.s,q);
  $('#ikZ').value=z;$('#ikZo').value=sub(z)+d.s;const [lo,hi]=ikLim(z);$('#ikMinus').disabled=e<=lo;$('#ikPlus').disabled=e>=hi;
  /* katman modeli */
  const cx=150,cy=150,RR=[34,62,90,118];
  svg.appendChild(el('circle',{cx,cy,r:22,fill:bad,'fill-opacity':.18,stroke:bad}));
  svg.appendChild(el('text',{x:cx,y:cy+5,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ink},z+' p⁺'));
  const nsh=Math.max(sh.length,sh0.length);
  for(let n=0;n<nsh;n++){const r=RR[n],cur=sh[n]||0,neu=sh0[n]||0;
    svg.appendChild(el('circle',{cx,cy,r,fill:'none',stroke:ln,'stroke-width':1.5,'stroke-dasharray':cur?'':'4 4'}));
    const tot=Math.max(cur,neu);
    for(let k=0;k<tot;k++){const a=-Math.PI/2+2*Math.PI*k/tot,x=cx+r*Math.cos(a),y=cy+r*Math.sin(a);
      if(k<cur){const added=k>=neu;svg.appendChild(el('circle',{cx:x,cy:y,r:5.5,fill:added?'#ea580c':nv,stroke:'#fff','stroke-width':1}));}
      else svg.appendChild(el('circle',{cx:x,cy:y,r:5.5,fill:'none',stroke:bad,'stroke-width':1.5,'stroke-dasharray':'2 2'}));}}
  svg.appendChild(el('text',{x:cx,y:292,'text-anchor':'middle','font-size':'12',fill:ink2},'katmanlar: '+(sh.length?sh.join('-'):'—')+(q!==0?' (atom: '+sh0.join('-')+')':'')));
  /* orbital kutuları */
  const m=cmap(c),m0=cmap(c0),w=24;let x=300;
  ORBS.forEach(o=>{const bv=boxv(o,m[o]||0),hl=(m[o]||0)!==(m0[o]||0);
    svg.appendChild(el('text',{x:x+bv.length*(w+2)/2,y:54,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:hl?'#ea580c':ink2},o));
    bv.forEach((v,j)=>drawBox(svg,x+j*(w+2),60,w,v,hl));x+=bv.length*(w+2)+10;});
  svg.appendChild(el('text',{x:300,y:30,'font-size':'24','font-weight':'700',fill:ink},lb));
  svg.appendChild(el('text',{x:300+Math.max(60,lb.length*14),y:30,'font-size':'13',fill:ink2},d.ad+' · '+d.g+(d.gad?' · '+d.gad:'')));
  svg.appendChild(el('text',{x:300,y:116,'font-size':'14',fill:ink},cfgStr(c)));
  svg.appendChild(el('text',{x:300,y:142,'font-size':'14',fill:ink2},'proton '+z+' · elektron '+e+' · yük '+qtxt(q)));
  const nob=NOBG[e]&&cfgStr(c)===NCFG[e];
  svg.appendChild(el('rect',{x:296,y:158,width:320,height:34,rx:8,fill:nob?css('--ok2'):css('--bad2'),stroke:nob?ok:bad}));
  svg.appendChild(el('text',{x:456,y:180,'text-anchor':'middle','font-size':'13.5','font-weight':'700',fill:nob?ok:bad},nob?'Soy gaz dizilimine ulaştı: '+NOBG[e]+' ✔':'Soy gaz dizilimi değil'));
  const iso=(ISO[e]||[]).filter(t=>t!==lb);
  svg.appendChild(el('text',{x:300,y:218,'font-size':'13',fill:ink2},'İzoelektronik: '+(e===0?'— (elektron yok)':(iso.length?iso.slice(0,7).join(', '):'bu listede yok'))));
  svg.appendChild(el('text',{x:300,y:240,'font-size':'12',fill:ink2},'Turuncu: alınan e⁻ · kesikli halka: verilen e⁻'));
  /* açıklama */
  let msg='<b>'+lb+'</b>: '+e+' elektron, dizilim '+cfgStr(c)+'. Proton sayısı '+z+' (değişmez).';
  if(q>0){const diff=ORBS.filter(o=>(m[o]||0)!==(m0[o]||0));msg+=' Verilen '+q+' elektron '+diff.slice().reverse().join(' ve ')+' orbitalinden ayrıldı (en dış katmandan).';}
  if(q<0){const diff=ORBS.filter(o=>(m[o]||0)!==(m0[o]||0));msg+=' Alınan '+(-q)+' elektron '+diff.join(' ve ')+' orbitaline girdi'+(diff.some(o=>+o[0]>sh0.length)?': yeni bir katman açıldı!':' (aynı katman).');}
  if(nob)msg+='<br>✔ '+NOBG[e]+' dizilimi: bütün alt kabuklar tam dolu.';
  else if(e>0)msg+='<br>Soy gaz dizilimi değil'+(iso.length?'; aynı dizilime sahip '+iso.join(', ')+' ile izoelektronik, ama bu kararlılık demek değildir.':'.');
  if(d.s==='H')msg+='<br><b>H:</b> 1A\'da yer alır ama bir ametaldir: H⁺ (elektronu olmayan bir proton) ya da H⁻ (1s², He dizilimi) oluşturabilir.';
  else if(d.q!=null)msg+='<br>Grup kuralı ('+d.g+(d.gad?', '+d.gad:'')+'): '+(d.q>0?d.q+' değerlik elektronunu verir':(-d.q)+' elektron alır (8 − '+d.v+')')+' → <b>'+ionLab(d.s,d.q)+'</b>.'+(q===d.q?' ✔ Şu an bu iyondasın.':'');
  else if(d.c==='soy')msg+='<br>'+d.s+' bir soy gazdır: dizilimi zaten tam dolu, iyon oluşturmaz.';
  else msg+='<br>'+d.s+' ('+d.g+'): bileşiklerinde genellikle elektron paylaşır; basit iyon hâlinde bulunmaz (Tema 2). Grup kuralı bu element için iyon öngörmez.';
  msg+='<span id="ikRes" data-z="'+z+'" data-e="'+e+'" data-nob="'+(nob?1:0)+'"></span>';
  $('#ikOut').innerHTML=msg;}
$('#ikZ').addEventListener('input',ev=>{IK.z=+ev.target.value;IK.e=IK.z;ikDraw();});
$('#ikMinus').onclick=()=>{if(IK.e>ikLim(IK.z)[0])IK.e--;ikDraw();};
$('#ikPlus').onclick=()=>{if(IK.e<ikLim(IK.z)[1])IK.e++;ikDraw();};
$('#ikNeu').onclick=()=>{IK.e=IK.z;ikDraw();};
$('#ikExp').onclick=()=>{const d=ELJ[IK.z];if(d.q!=null)IK.e=IK.z-d.q;else if(d.s==='H')IK.e=2;else IK.e=IK.z;ikDraw();};

/* --- İzoelektronik grupları bul --- */
const IZD=__IZD__;
let IZ={r:0,sel:[],found:[],miss:0,msg:''};
function izDraw(){const R=IZD[IZ.r],box=$('#izCards');box.innerHTML='';
  R.c.forEach((cd,j)=>{const b=document.createElement('button');const f=IZ.found.includes(cd.e)&&R.g.includes(cd.e);
    b.className=IZ.sel.includes(j)?'':'alt';b.textContent=f?'✔ '+cd.l+' · '+cd.e+' e⁻':cd.l;b.disabled=f;b.dataset.j=j;
    b.onclick=()=>{IZ.sel=IZ.sel.includes(j)?IZ.sel.filter(x=>x!==j):IZ.sel.concat([j]);IZ.msg='';izDraw();};box.appendChild(b);});
  let m='<b>Tur '+(IZ.r+1)+'/'+IZD.length+':</b> '+R.t+' · bulunan grup: '+IZ.found.length+'/'+R.g.length+' · yanlış deneme: '+IZ.miss;
  if(IZ.sel.length)m+='<br>Seçili: '+IZ.sel.map(j=>R.c[j].l).join(', ');
  if(IZ.msg)m+='<br>'+IZ.msg;
  if(IZ.found.length===R.g.length)m+='<br>🎉 <b>Tur tamamlandı.</b> '+(IZ.r<IZD.length-1?'"Sonraki tur" ile devam et.':'Üç turu da bitirdin.');
  m+='<span id="izRes" data-r="'+IZ.r+'" data-found="'+IZ.found.length+'" data-miss="'+IZ.miss+'"></span>';
  $('#izOut').innerHTML=m;}
$('#izCheck').onclick=()=>{const R=IZD[IZ.r];
  if(IZ.sel.length<2){IZ.msg='En az iki tanecik seç.';izDraw();return;}
  const cs=IZ.sel.map(j=>R.c[j]),es=[...new Set(cs.map(c=>c.e))];
  if(es.length>1){IZ.miss++;IZ.msg='✘ Elektron sayıları farklı: '+cs.map(c=>c.l+' → '+c.p+' − ('+qtxtS(c)+') = '+c.e).join(' · ')+'.';izDraw();return;}
  const e=es[0],all=R.c.map((c,j)=>c.e===e?j:-1).filter(j=>j>=0);
  if(all.length!==IZ.sel.length){IZ.msg='Hepsinin elektron sayısı '+e+', doğru! Ama bu turda '+e+' elektronlu '+(all.length-IZ.sel.length)+' tanecik daha var; '+(all.length-IZ.sel.length>1?'onları':'onu')+' da seç.';izDraw();return;}
  IZ.found.push(e);IZ.sel=[];IZ.msg='✔ <b>'+e+' elektronlu grup</b>: ortak dizilim '+NCFG[e]+' ('+NOBG[e]+' ile aynı).';izDraw();};
function qtxtS(c){const s=c.l.replace(/[⁰¹²³⁴⁺⁻]/g,''),q=c.p-c.e;return q===0?'0':(q>0?'+'+q:'−'+(-q));}
$('#izClear').onclick=()=>{IZ.sel=[];IZ.msg='';izDraw();};
$('#izNext').onclick=()=>{IZ={r:(IZ.r+1)%IZD.length,sel:[],found:[],miss:0,msg:''};izDraw();};
"""
SIM=(SIM.replace('__ELJS__',J(ELJS)).replace('__CF__',J(CF)).replace('__ISO__',J(ISO)).replace('__NCFG__',J(NCFG)).replace('__PT__',J(PT))
     .replace('__OAD__',J(OAD)).replace('__IZD__',J(IZD)))
assert '__' not in SIM.replace('__proto__','')
assert not re.search(r'^(?:const|let|function)\s+(fmt|plain|el|css|go|tick|save|state|body|bar|h|S|KEY|TABS|grade|report|flush|shuf|makeQ|NS|MINI|QUIZ|curTab|buildReport|setupScreen|lastTick)\b',SIM,re.M)
for bad in ['Ali Han','{{']: assert bad not in SEC+MINI+QUIZ+SIM

OUT='kim-h09.html'
build({'TITLE':'Kimya 9 · Hafta 9 · İyon Oluşumu ve İzoelektronik Tanecikler','CRUMB':CRUMB,
       'SUBTITLE':'Atom dizilimi → iyon dizilimi örüntüsü, elektronun çıktığı ve girdiği orbital, izoelektronik tanecikler; grup adları ve iyon yükleri',
       'PALETTE':PALETTES['kim'],'FOOT':'Fen Lisesi 9 · Kimya · Tema 1 · Hafta 9','KEY':'ah9-kim-h09',
       'PACKAGE':'Kimya 9 · Tema 1 · Hafta 9 · İyon oluşumu ve izoelektronik tanecikler (KİM.9.1.7, KİM.9.1.5)','PAKET':'kim-h09','HAFTA':'9',
       'SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'ptDraw();oaBtns();oaDraw();ikDraw();izDraw();'},OUT)
_h=open(OUT,encoding='utf-8').read()
assert '{{' not in _h and len(_h.encode('utf-8'))<=400*1024 and _h.count('KİM.9.1.7')>=3
if len(sys.argv)>1:open(sys.argv[1],'w').write(J({'pt':PT,'oad':list(OAD),'izd':IZD}))   # isteğe bağlı: QA için veri dışa aktar
print('doğru seçenek en uzun:',_longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'),'· boyut KB:',round(len(_h.encode('utf-8'))/1024,1))
