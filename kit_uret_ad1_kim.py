import json
from kit_build import build_ad, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# =====================================================================
# 1) Doğrulama araçları: elektron dizilimi (Z ≤ 36), iyonlar, kutular
# =====================================================================
ORDER=[(1,0),(2,0),(2,1),(3,0),(3,1),(4,0),(3,2),(4,1)]   # Madelung sırası 1s…4p
CAP={0:2,1:6,2:10}; ORB={0:1,1:3,2:5}; L='spd'
def conf(z):
    c={};left=z
    for nl in ORDER:
        k=min(left,CAP[nl[1]]);
        if k: c[nl]=k
        left-=k
    assert left==0
    if z==24: c[(4,0)]=1;c[(3,2)]=5          # Cr istisnası
    if z==29: c[(4,0)]=1;c[(3,2)]=10         # Cu istisnası
    return c
def ion(z,q):
    c=dict(conf(z))
    if q>0:                                  # katyon: en büyük n'den (aynı n'de büyük l'den) çıkar
        for _ in range(q):
            k=max(c,key=lambda nl:(nl[0],nl[1])); c[k]-=1
            if c[k]==0: del c[k]
    elif q<0:                                # anyon: Aufbau ile ekle (ana grup)
        return conf_n(z-q)
    return c
def conf_n(e):                               # e elektronlu Aufbau dizilimi (istisnasız)
    c={};left=e
    for nl in ORDER:
        k=min(left,CAP[nl[1]])
        if k: c[nl]=k
        left-=k
    return c
def fmt(c):
    return ' '.join(f'{n}{L[l]}{c[(n,l)]}' for (n,l) in sorted(c,key=lambda t:ORDER.index(t)))
def unp(c): return sum(e if e<=ORB[l] else 2*ORB[l]-e for (n,l),e in c.items())
def nshell(c,n): return sum(e for (m,l),e in c.items() if m==n)
def boxes(l,e):                              # Hund'a uygun temel hâl kutuları
    o=ORB[l];b=['']*o
    for i in range(e):
        b[i%o]+='↑' if i<o else '↓'
    return b
# öz-sınama: soy gazlar ve bilinen dizilimler
assert fmt(conf(18))=='1s2 2s2 2p6 3s2 3p6' and fmt(conf(36)).endswith('4s2 3d10 4p6')
assert fmt(conf(24))=='1s2 2s2 2p6 3s2 3p6 4s1 3d5' and fmt(conf(29)).endswith('4s1 3d10')
assert fmt(ion(26,3)).endswith('3p6 3d5') and fmt(ion(29,1)).endswith('3p6 3d10')
for z in range(1,37): assert sum(conf(z).values())==z

# =====================================================================
# 2) Sayısal kontroller (her soru için ikinci hesap)
# =====================================================================
# S2: ¹²⁷I⁻ ve ¹³¹I (Z = 53)
pI1=(53,127-53,53+1); pI2=(53,131-53,53)
assert pI1==(53,74,54) and pI2==(53,78,53)
assert pI1[0]==pI2[0] and pI1[1]!=pI2[1] and pI1[2]!=pI2[2]           # doğru seçenek
# çeldiriciler yanlış mı: (b) p ve e aynı yalnız n farklı  (c) n aynı  (d) p farklı
assert not (pI1[2]==pI2[2]) and not (pI1[1]==pI2[1]) and not (pI1[0]!=pI2[0])
# S8: Y³⁻ ile ⁴⁰Ca²⁺ izoelektronik, n = p + 1
eCa=20-2; zY=eCa-3; nY=zY+1; AY=zY+nY
assert (eCa,zY,nY,AY)==(18,15,16,31)
dist8={'ters yük':(eCa+3)+(eCa+3+1),'e=p':eCa+(eCa+1),'A=e+n':eCa+nY}
assert dist8=={'ters yük':43,'e=p':37,'A=e+n':34} and AY not in dist8.values() and len(set(dist8.values()))==3
# S9: ₁₆S
cS=conf(16); assert fmt(cS)=='1s2 2s2 2p6 3s2 3p4' and boxes(1,4)==['↑↓','↑','↑'] and unp({(3,1):4})==2
assert nshell(cS,3)==6 and cS[(3,1)]==4                       # değerlik 6; "4" hatası son alt kabuk
assert fmt(ion(16,-2))=='1s2 2s2 2p6 3s2 3p6'                    # S²⁻
# S10: varsayımsal atom
E={1:-10.0,2:-5.0,3:-2.0,4:-1.0}; foton=8.0
up=[(i,j) for i in E for j in E if j>i and abs(E[j]-E[i]-foton)<1e-9]
assert up==[(1,3)] and foton not in [abs(v) for v in E.values()]
yay=sorted({round(E[j]-E[i],1) for i in E for j in E if i<j<=3},reverse=True)
assert yay==[8.0,5.0,3.0]
tum=sorted({round(E[j]-E[i],1) for i in E for j in E if i<j})
assert tum==[1.0,3.0,4.0,5.0,8.0,9.0]
# S11: kutu diyagramları (gösterilen hâl → temel hâl mi?)
S11=[('I','₂₂Ti',22,0,['↑↓'],['↑','↑','','','']),
     ('II','₂₇Co²⁺',27,2,[''],['↑↓','↑↓','↑','↑','↑']),
     ('III','₂₄Cr',24,0,['↑↓'],['↑','↑','↑','↑','']),
     ('IV','₂₈Ni',28,0,['↑↓'],['↑↓','↑↓','↑↓','↑↓',''])]
ok11=[]
for r,lab,z,q,s4,d3 in S11:
    c=ion(z,q)
    if boxes(0,c.get((4,0),0))==[x or '' for x in s4] and boxes(2,c.get((3,2),0))==d3: ok11.append(r)
assert ok11==['I','II'], ok11
# III çeldiricisi: Aufbau beklentisi (istisnasız) gösterilmiş; IV: elektron sayısı doğru, Hund ihlali
assert conf_n(24)[(3,2)]==4 and conf_n(24)[(4,0)]==2 and conf(28)[(3,2)]==8 and boxes(2,8)==['↑↓','↑↓','↑↓','↑','↑']
# II'yi yanlış sayan "son giren ilk çıkar" öğrencisi 4s² 3d⁵ bekler
assert fmt(ion(27,2)).endswith('3p6 3d7')
# S12: Ti³⁺, Ti⁴⁺
assert fmt(conf(22)).endswith('4s2 3d2') and fmt(ion(22,3)).endswith('3p6 3d1') and fmt(ion(22,4))==fmt(conf(18))
assert unp(ion(22,3))==1 and unp(ion(22,4))==0
# S13: orbitalde en çok 3 elektron
cap3=lambda l:3*ORB[l]
assert cap3(0)+cap3(0)+cap3(1)==15 and 2+2+6==10 and 3+9==12 and 3+3+3==9
# A2: Z ≤ 36, 4. katmanda tek elektron
a2=[z for z in range(1,37) if nshell(conf(z),4)==1]
assert a2==[19,24,29] and [unp(conf(z)) for z in a2]==[1,6,1]

# =====================================================================
# 3) Statik SVG'ler (renkler CSS değişkeni: koyu temada da okunur)
# =====================================================================
def svg_katot():
    o=['<svg viewBox="0 0 360 180" role="img" aria-label="Katot ışını tüpü: ışın P levhasına doğru sapıyor" style="max-width:420px;margin:8px 0">']
    o.append('<rect x="8" y="40" width="344" height="100" rx="46" fill="none" stroke="var(--ink2)" stroke-width="2"/>')
    o.append('<rect x="30" y="68" width="10" height="44" fill="var(--ink2)"/><text x="35" y="160" text-anchor="middle" font-size="12" fill="var(--ink)">Katot (−)</text>')
    o.append('<rect x="92" y="60" width="8" height="24" fill="var(--ink2)"/><rect x="92" y="96" width="8" height="24" fill="var(--ink2)"/><text x="96" y="160" text-anchor="middle" font-size="12" fill="var(--ink)">Anot (+)</text>')
    o.append('<rect x="160" y="52" width="90" height="7" fill="var(--navy2)"/><text x="205" y="44" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">P</text>')
    o.append('<rect x="160" y="121" width="90" height="7" fill="var(--navy2)"/><text x="205" y="146" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">R</text>')
    o.append('<rect x="326" y="58" width="6" height="64" fill="var(--ink2)"/><text x="300" y="20" text-anchor="middle" font-size="12" fill="var(--ink)">Floresan ekran</text><line x1="312" y1="24" x2="327" y2="56" stroke="var(--ink2)"/>')
    o.append('<path d="M40 90 L160 90 Q215 90 250 74 L326 66" fill="none" stroke="var(--gold)" stroke-width="3" stroke-dasharray="7 4"/>')
    o.append('<circle cx="326" cy="66" r="5" fill="var(--gold)"/>')
    o.append('<text x="130" y="84" text-anchor="middle" font-size="11" fill="var(--ink2)">ışın</text>')
    o.append('</svg>')
    return ''.join(o)

def svg_enerji():
    Y=lambda e:34+(-1.0-e)*(160/9.0)          # −1 eV → 34, −10 eV → 194
    o=['<svg viewBox="0 0 360 215" role="img" aria-label="Varsayımsal X atomunun enerji seviyeleri" style="max-width:420px;margin:8px 0">']
    for n,e in E.items():
        y=Y(e)
        o.append(f'<line x1="120" y1="{y:.1f}" x2="300" y2="{y:.1f}" stroke="var(--ink)" stroke-width="2.5"/>')
        o.append(f'<text x="112" y="{y+5:.1f}" text-anchor="end" font-size="14" fill="var(--ink)">n = {n}  ·  {str(e).replace(".",",").replace("-","−")} eV</text>')
    yt=Y(-2)+3
    o.append(f'<line x1="200" y1="{Y(-10)-3:.1f}" x2="200" y2="{yt+10:.1f}" stroke="var(--gold)" stroke-width="3"/>')
    o.append(f'<path d="M193 {yt+12:.1f} L200 {yt:.1f} L207 {yt+12:.1f} z" fill="var(--gold)"/>')
    o.append(f'<text x="210" y="{(Y(-10)+Y(-2))/2+5:.1f}" font-size="13" fill="var(--ink)">8,0 eV foton soğruluyor</text>')
    o.append('<text x="300" y="16" text-anchor="end" font-size="12" fill="var(--ink2)">enerji ↑</text>')
    o.append('</svg>')
    return ''.join(o)

def svg_kutu():
    o=['<svg viewBox="0 0 340 222" role="img" aria-label="Dört taneciğin 4s ve 3d kutu diyagramı" style="max-width:420px;margin:8px 0">']
    o.append('<text x="104" y="16" text-anchor="middle" font-size="13" fill="var(--ink2)">4s</text><text x="232" y="16" text-anchor="middle" font-size="13" fill="var(--ink2)">3d</text>')
    for i,(r,lab,z,q,s4,d3) in enumerate(S11):
        y=28+i*46
        o.append(f'<text x="4" y="{y+22}" font-size="15" font-weight="700" fill="var(--ink)">{r}.</text><text x="34" y="{y+22}" font-size="15" fill="var(--ink)">{lab}</text>')
        for j,v in enumerate(s4+d3):
            x=88 if j==0 else 150+(j-1)*33
            o.append(f'<rect x="{x}" y="{y}" width="32" height="32" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.5"/>')
            if v: o.append(f'<text x="{x+16}" y="{y+23}" text-anchor="middle" font-size="17" font-weight="700" fill="var(--navy2)">{v}</text>')
    o.append('<text x="4" y="218" font-size="11.5" fill="var(--ink2)">Her satırda 4s ve 3d kutuları; [Ar] iç kısmı çizilmedi.</text>')
    o.append('</svg>')
    return ''.join(o)

def wl_rgb(w):                                # dalga boyu → yaklaşık renk
    if w<440: r,g,b=(440-w)/40,0,1
    elif w<490: r,g,b=0,(w-440)/50,1
    elif w<510: r,g,b=0,1,(510-w)/20
    elif w<580: r,g,b=(w-510)/70,1,0
    elif w<645: r,g,b=1,(645-w)/65,0
    else: r,g,b=1,0,0
    return '#%02x%02x%02x'%(int(255*r),int(255*g),int(255*b))
SPEK={'A':[450,590],'B':[420,520,650],'C':[480,610,690]}
NUMUNE=sorted(SPEK['A']+SPEK['C'])
assert not set(SPEK['B'])&set(NUMUNE) and len(set(SPEK['A']+SPEK['B']+SPEK['C']))==8
def svg_spektrum():
    X=lambda w:60+(w-400)*(280/300)
    o=['<svg viewBox="0 0 360 212" role="img" aria-label="A, B, C elementlerinin ve numunenin çizgi spektrumları" style="max-width:440px;margin:8px 0">']
    rows=[('A',SPEK['A']),('B',SPEK['B']),('C',SPEK['C']),('Numune',NUMUNE)]
    for i,(ad,ws) in enumerate(rows):
        y=12+i*40
        o.append(f'<text x="54" y="{y+19}" text-anchor="end" font-size="13" font-weight="700" fill="var(--ink)">{ad}</text>')
        o.append(f'<rect x="60" y="{y}" width="280" height="28" fill="#0b0b12" stroke="var(--line)"/>')
        for w in ws: o.append(f'<line x1="{X(w):.1f}" y1="{y+2}" x2="{X(w):.1f}" y2="{y+26}" stroke="{wl_rgb(w)}" stroke-width="3.5"/>')
    for w in (400,500,600,700):
        o.append(f'<line x1="{X(w):.1f}" y1="172" x2="{X(w):.1f}" y2="177" stroke="var(--ink2)"/><text x="{X(w):.1f}" y="191" text-anchor="middle" font-size="12" fill="var(--ink2)">{w}</text>')
    o.append('<text x="200" y="207" text-anchor="middle" font-size="11" fill="var(--ink2)">dalga boyu (nm)</text>')
    o.append('</svg>')
    return ''.join(o)

TBL1=('<table style="font-weight:400;font-size:15px"><tr><th>Ürün</th><th>Etiketteki piktogram</th><th>Etiketteki uyarı</th></tr>'
 '<tr><td>A · Kolonya</td><td>Alev</td><td>Isı, kıvılcım ve açık alevden uzak tutunuz.</td></tr>'
 '<tr><td>B · Lavabo açıcı</td><td>Aşındırıcı (dökülen sıvının yaktığı el ve metal)</td><td>Ciltte ciddi yanıklara ve göz hasarına yol açar.</td></tr>'
 '<tr><td>C · Piknik tüpü</td><td>Basınçlı gaz (gaz silindiri)</td><td>Isınırsa patlayabilir.</td></tr>'
 '<tr><td>D · Fare zehri</td><td>Ünlem işareti</td><td>Yutulması hâlinde öldürücüdür.</td></tr></table>')

# =====================================================================
# 4) Sorular — doğru seçenek her zaman o[0], a:0 (şablon karıştırır)
# =====================================================================
QUIZ_L=[
 # ---------- TEMEL (3) ----------
 {"tag":'bağlam',"s":'Bir öğrenci evde, mutfak ve banyo dolaplarındaki dört ürünün etiketini inceleyip aşağıdaki tabloyu hazırlıyor.'+TBL1+'Hangi ürünün etiketinde piktogram ile uyarı birbiriyle <b>uyuşmuyor</b>?',
  "o":['D; "yutulması hâlinde öldürücü" akut zehirliliktir ve kuru kafa piktogramıyla gösterilir','A; kolonya bitkisel kaynaklı olduğu için piktogram taşımaz','B; aşındırıcı piktogramı yalnız metalleri aşındıran ürünlerde kullanılır, cilt yanığı ünlemle gösterilir','C; basınçlı gaz için ayrı bir piktogram yoktur, tüpün üzerinde yalnız alev bulunur'],
  "a":0,"h":1,"lvl":'temel',"tip":'yorumlama',
  "e":'Ünlem işareti tahriş/orta düzey zararı, kuru kafa ise az miktarı bile öldürebilen akut zehirliliği gösterir; D satırında uyarı kuru kafa gerektirir. A çeldiricisi "doğal = güvenli" yanılgısıdır (kolonya alkol içerir, yanıcıdır). B: aşındırıcı piktogramı hem deriyi hem metali yakan maddeler içindir. C: basınçlı gaz (gaz silindiri) ayrı bir GHS piktogramıdır.'},
 {"s":'Bir öğrencinin defterindeki deney → sonuç eşleştirmesi şöyledir:<br>I. Katot ışınları elektrik alanda (+) levhaya doğru sapar → ışını oluşturan tanecikler negatif yüklüdür.<br>II. Altın yapraktan alfa parçacıklarının çoğu sapmadan geçer → atomun merkezinde yoğun bir çekirdek vardır.<br>III. Katot metali değiştirildiğinde e/m oranı aynı kalır → elektron bütün atomların ortak parçasıdır.<br>Hangi eşleştirme hatalıdır ve doğrusu nedir?',
  "o":['II; sapmadan geçiş atomun büyük kısmının boşluk olduğunu gösterir, çekirdek sonucu geri seken parçacıklardan çıkarılır','I; (+) levhaya doğru sapan tanecikler pozitif yüklü olmalıdır','III; e/m oranının değişmemesi kullanılan metallerin aynı element olduğunu gösterir','Hiçbiri; üç eşleştirme de doğrudur'],
  "a":0,"h":2,"lvl":'temel',"tip":'hata bulma',
  "e":'Boşluk sonucu sapmadan geçenlerden, çekirdek sonucu (az sayıdaki) geri sekenlerden çıkar; II bu ikisini karıştırır (H2 sık yapılan hata). I çeldiricisi "aynı yük çeker" yanılgısıdır: zıt yükler çeker. III çeldiricisi e/m\'yi metale özgü sanmaktır; farklı metallerde aynı e/m çıkması tam tersine evrensel bir parçacığı gösterir.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> İyotlu sofra tuzuna iyot, iyodür iyonu (I⁻) içeren bir tuz olarak eklenir; bu iyot <sup>127</sup>I izotopudur. Bazı tiroit tedavilerinde ise radyoaktif <sup>131</sup>I kullanılır. İyotun atom numarası 53\'tür.<br><sup>127</sup><sub>53</sub>I⁻ iyonu ile <sup>131</sup><sub>53</sub>I atomu karşılaştırıldığında hangisi doğrudur?',
  "o":['Proton sayıları aynı; nötron sayıları da elektron sayıları da farklıdır','Proton ve elektron sayıları aynı; yalnız nötron sayıları farklıdır','Nötron sayıları aynı; proton ve elektron sayıları farklıdır','Proton sayıları farklıdır; çünkü I⁻ iyonunda bir proton fazladır'],
  "a":0,"h":3,"lvl":'temel',"tip":'çok adım',
  "e":'¹²⁷I⁻: 53 p, 127 − 53 = 74 n, 53 + 1 = 54 e. ¹³¹I: 53 p, 78 n, 53 e. İkisi aynı elementtir (izotop çekirdekler) ama biri iyon olduğu için elektron sayısı da farklıdır. B çeldiricisi "izotoplarda yalnız nötron farklıdır" ezberini iyon yükünü hesaba katmadan uygulamaktır. C izotop/izoton karışıklığıdır (74 ≠ 78). D yükü protona uygulamaktır: yük yalnız elektron sayısını değiştirir.'},
 # ---------- ORTA (6) ----------
 {"tag":'bağlam',"s":'Bir öğrencinin mutfakta gözlediği beş olay:<br>I. Kireçlenmiş çaydanlığa sirke konunca köpürerek gaz çıkması<br>II. Tavada ısıtılan toz şekerin kahverengi, farklı tatta bir karamele dönüşmesi<br>III. Tuzlu suyun kaynatılıp suyu bitince tencerenin dibinde tuz kalması<br>IV. Mayalanan sütün yoğurda dönüşmesi<br>V. Tereyağının sıcak tavada erimesi<br>Hangilerinde <b>yeni madde oluşmuştur</b>?',
  "o":['I, II ve IV','I, II, III ve IV','Yalnız I ve IV','II, IV ve V'],
  "a":0,"h":1,"lvl":'orta',"tip":'transfer',
  "e":'I: kireç (kalsiyum karbonat) sirkeyle tepkimeye girer, CO₂ gazı çıkar. II: karamelleşmede şeker molekülleri parçalanıp yeni maddeler oluşur (renk, tat, koku değişir; soğuyunca şekere dönmez). IV: bakteriler laktozu laktik aside çevirir. III ve V fizikseldir: tuz suyun içinde zaten vardı (çözünme/buharlaşma geri dönüşlüdür), tereyağı yalnız hâl değiştirir. "I, II, III ve IV" çözünme/buharlaştırmayı kimyasal sanmaktır (H1 sık yapılan hata); "Yalnız I ve IV" karamelleşmeyi erime sanmaktır; "II, IV ve V" erimeyi kimyasal değişim sanmaktır.'},
 {"s":'Bir öğrencinin laboratuvarda sülfürik asidi seyreltme planı:<br>1) Gözlük, önlük ve eldiven takar.<br>2) Bir behere 20 mL derişik sülfürik asit koyar.<br>3) Asidin üzerine 180 mL suyu bir defada döker.<br>4) Isınan karışımı cam bagetle karıştırıp soğumaya bırakır.<br>5) Oluşan buharın kokusunu anlamak için kabın ağzına eğilip derin nefes alır.<br>6) Artan çözeltiyi lavaboya değil atık kabına döker.<br>Plandaki <b>hatalı</b> adımlar hangileridir?',
  "o":['3 ve 5','Yalnız 3','Yalnız 5','3, 5 ve 6'],
  "a":0,"h":1,"lvl":'orta',"tip":'hata bulma',
  "e":'3: seyrelme çok ısı verir; su aside dökülürse az su anında kaynar ve asit sıçrar. Doğrusu önce suyu koymak, asidi yavaşça ve karıştırarak suya eklemektir. 5: buhar doğrudan içe çekilmez; koku, elle yelpazelenerek ve uzaktan alınır. "Yalnız 3" koklama kuralını, "Yalnız 5" sıra kuralını (H1 sık yapılan hata: suyu aside eklemek) gözden kaçırır. 6 doğru bir uygulamadır; atık kabını hata sanmak kuralı tersinden okumaktır.'},
 {"s":'Aşağıdaki katot ışını tüpünde levhalar arasına elektrik alanı uygulanınca ışın P levhasına doğru sapıyor.'+svg_katot()+'Buna göre:<br>I. P levhası (+) yüklüdür.<br>II. Katot metali değiştirilirse ışın R levhasına doğru sapar.<br>III. Levhalar yüksüz bırakılıp tüpün yanına güçlü bir mıknatıs getirilirse ışın yine sapar.<br>yargılarından hangileri doğrudur?',
  "o":['I ve III','Yalnız I','I ve II','Yalnız III'],
  "a":0,"h":2,"lvl":'orta',"tip":'yorumlama',
  "e":'Işın negatif yüklü taneciklerden (elektron) oluşur; zıt yükler çektiği için P (+) yüklüdür (I doğru). Elektron bütün atomlarda aynıdır; metal değişince sapma yönü değişmez (II yanlış; ışını metale özgü sanmak). Yüklü tanecikler manyetik alanda da sapar (III doğru; Thomson iki alanı birlikte kullandı). "Yalnız I" manyetik alanın etkisini, "Yalnız III" zıt yük çekimini ("aynı yük çeker" yanılgısıyla P\'yi negatif sanmak) kaçırır.'},
 {"s":'Karanlık bir depoda göremediğin bir düzeneğin yapısını anlamak için depoya doğru, aynı hızla 1000 küçük çelik bilye fırlatıyorsun. Sayaçlar şunu gösteriyor: 996 bilye doğrultusunu değiştirmeden geçiyor, 3 bilye biraz sapıyor, 1 bilye geldiği yöne geri dönüyor.<br>Bu sonucu en iyi açıklayan düzenek hangisidir?',
  "o":['Geniş boş bir alanda seyrek dağılmış, çok küçük ama ağır ve sert birkaç engel','Depoyu baştan başa dolduran, bilyeleri hafifçe yavaşlatan ince bir köpük','Deponun ortasında, girişin büyük kısmını kapatan büyük bir engel','Havada asılı, bilyelerden binlerce kat hafif çok sayıda toz zerresi'],
  "a":0,"h":2,"lvl":'orta',"tip":'transfer',
  "e":'Bu, Rutherford\'un akıl yürütmesidir: geçenlerin çokluğu → çoğunlukla boşluk; geri dönüşün varlığı → küçük, ağır, sert bir merkez; azlığı → merkez çok küçük. Köpük, Thomson modelinin karşılığıdır (yayılmış zayıf engel geri döndüremez). Büyük engel "çekirdek büyüktür" yanılgısıdır; o zaman bilyelerin çoğu geri dönerdi (H2 sık yapılan hata). Hafif toz zerreleri elektronların karşılığıdır; hafif tanecik ağır bir bilyeyi geri döndüremez.'},
 {"s":'Y³⁻ iyonunun elektron sayısı <sup>40</sup><sub>20</sub>Ca²⁺ iyonunun elektron sayısına eşittir. Y atomunun çekirdeğinde nötron sayısı proton sayısından 1 fazladır.<br>Y\'nin kütle numarası kaçtır?',
  "o":['31','43','37','34'],
  "a":0,"h":3,"lvl":'orta',"tip":'çok adım',
  "e":'Ca²⁺: 20 − 2 = 18 elektron. Y³⁻ 3 elektron almış: Z = 18 − 3 = 15. n = 15 + 1 = 16 → A = 15 + 16 = 31. 43: yükü ters yönde uygulamak (Z = 18 + 3 = 21, n = 22). 37: elektron sayısını proton sayısı sanmak (Z = 18, n = 19). 34: kütle numarasını elektron + nötron diye toplamak (18 + 16). Ca\'nın kütle numarası (40) yalnız çeldiricidir; elektron sayısı için gerekmez.'},
 {"s":'Bir öğrencinin ₁₆S atomu ve S²⁻ iyonu için çözümü:<br>1) ₁₆S: 1s² 2s² 2p⁶ 3s² 3p⁴<br>2) 3p kutuları: [↑↓] [↑] [↑] → 2 eşleşmemiş elektron<br>3) Değerlik elektronu sayısı = son alt kabuktaki elektronlar = 4<br>4) S²⁻ oluşurken iki elektron 3p\'den ayrılır: 1s² 2s² 2p⁶ 3s² 3p²<br>Hangi adımlar hatalıdır?',
  "o":['3 ve 4','Yalnız 4','2 ve 4','Yalnız 3'],
  "a":0,"h":4,"lvl":'orta',"tip":'hata bulma',
  "e":'1 doğru (2 + 2 + 6 + 2 + 4 = 16). 2 doğru: Hund\'a göre dört elektron üç kutuya önce tek tek, sonra bir kutuda eşleşir → 2 eşleşmemiş. 3 yanlış: değerlik, en dış katmandaki (n = 3) tüm elektronlardır: 3s² + 3p⁴ = 6 (H4 sık yapılan hata). 4 yanlış: "2−" iki elektron <b>aldı</b> demektir; S²⁻ 18 elektronludur: 1s² 2s² 2p⁶ 3s² 3p⁶ (Ar ile izoelektronik). "2 ve 4" Hund kuralını yanlış uygulamaktır; "Yalnız 4" değerliği son alt kabukla karıştırır; "Yalnız 3" anyonda elektron çıkarılır sanmaktır.'},
 # ---------- FEN LİSESİ (4) ----------
 {"s":'Varsayımsal bir X atomunun enerji seviyeleri aşağıda verilmiştir. Temel hâldeki (n = 1) X atomlarından oluşan bir gaz yalnız 8,0 eV enerjili fotonlarla aydınlatılıyor.'+svg_enerji()+'Aydınlatma sırasında ve sonrasında bu gazın <b>yayımlayabileceği</b> fotonların enerjileri hangileridir?',
  "o":['8,0 eV, 5,0 eV ve 3,0 eV','Yalnız 8,0 eV','1,0 eV, 3,0 eV, 4,0 eV, 5,0 eV, 8,0 eV ve 9,0 eV','Hiç foton yayımlanmaz; 8,0 eV hiçbir seviyenin enerjisine eşit olmadığı için soğrulamaz'],
  "a":0,"h":3,"lvl":'fen',"tip":'yorumlama',
  "e":'Soğurulan foton enerjisi iki seviye arasındaki farka eşit olmalıdır: −2,0 − (−10,0) = 8,0 eV → yalnız n = 1 → 3 uyarılması olur (n = 4 için 9,0 eV gerekirdi). n = 3\'teki elektron doğrudan 1\'e (8,0 eV) ya da basamaklı 3 → 2 (3,0 eV) ve 2 → 1 (5,0 eV) inebilir. "Yalnız 8,0 eV" basamaklı dönüşü unutur. Altı enerjilik seçenek uyarılmamış n = 4 seviyesini de sayar. Son seçenek seviye enerjisini seviye farkıyla karıştırır (H3 sık yapılan hata: soğurma/yayımlama ve enerji farkı).'},
 {"s":'Aşağıda dört taneciğin 4s ve 3d kutu diyagramları verilmiştir.'+svg_kutu()+'Hangileri taneciğin <b>temel hâl</b> dizilimini doğru gösterir?',
  "o":['I ve II','I, II ve III','I, II ve IV','I ve III'],
  "a":0,"h":4,"lvl":'fen',"tip":'yorumlama',
  "e":'I. Ti: [Ar] 4s² 3d²; iki 3d elektronu ayrı kutularda, aynı yönde ✓. II. Co: [Ar] 4s² 3d⁷ → Co²⁺: elektronlar önce en dış katmandan (4s) ayrılır → [Ar] 3d⁷: [↑↓][↑↓][↑][↑][↑] ✓. III. Cr bir istisnadır: [Ar] 4s¹ 3d⁵ (iki alt kabuk da yarı dolu); çizilen 4s² 3d⁴ Aufbau beklentisidir ✗. IV. Ni: [Ar] 4s² 3d⁸ sayısı doğru ama boş kutu varken eşleşme yapılmış; doğrusu [↑↓][↑↓][↑↓][↑][↑] (Hund) ✗. "I, II ve III" Cr istisnasını, "I, II ve IV" Hund ihlalini kaçırır; "I ve III" katyonda elektronu 3d\'den çıkarıp Co²⁺ için 4s² 3d⁵ bekleyen "son giren ilk çıkar" hatasıdır.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Boya sanayisinde beyaz pigment olarak kullanılan titanyum dioksitte (TiO₂) titanyum Ti⁴⁺ iyonu hâlindedir ve toz beyazdır. Ti³⁺ iyonu içeren sulu çözeltiler ise mor renklidir. d alt kabuğu kısmen dolu olan iyonlar genellikle görünür ışığın bir kısmını soğurur ve renkli görünür; d alt kabuğu boş ya da tam dolu olan iyonların bileşikleri genellikle beyaz ya da renksizdir.<br>₂₂Ti için bu gözlemleri dizilimlerle en iyi açıklayan ifade hangisidir?',
  "o":['Ti³⁺: [Ar] 3d¹; 3d kısmen dolu olduğu için renkli. Ti⁴⁺: [Ar]; 3d boş olduğu için beyaz','Ti³⁺: [Ar] 4s¹; elektronlar önce 3d\'den ayrıldığı için 3d boştur, renk 4s elektronundan gelir','Ti³⁺ ile Ti⁴⁺\'nın proton sayıları farklı olduğu için çekirdekleri farklı renkte ışık yayar','Ti³⁺: [Ar] 3d¹; 3d yarı dolu ve küresel simetrik olduğu için renkli. Ti⁴⁺ küresel simetrik olmadığı için beyaz'],
  "a":0,"h":4,"lvl":'fen',"tip":'çok adım',
  "e":'Ti: [Ar] 4s² 3d². Katyonda elektronlar önce 4s\'den ayrılır: Ti²⁺ [Ar] 3d², Ti³⁺ [Ar] 3d¹ (1 eşleşmemiş, kısmen dolu → renkli), Ti⁴⁺ [Ar] (Ar ile izoelektronik, d elektronu yok → beyaz). B çeldiricisi "son giren ilk çıkar" hatasıdır (H4). C yükü protona uygulamaktır (H3): iyonlaşma proton sayısını değiştirmez. D yarı dolu tanımını karıştırır: 3d¹ yarı dolu değildir (yarı dolu 3d⁵); [Ar] dizilimi ise tüm alt kabukları dolu olduğu için küresel simetriktir.'},
 {"s":'Başka bir evrende Pauli ilkesinin "bir orbitalde en çok <b>üç</b> elektron bulunabilir" biçiminde olduğunu düşün. Alt kabuklardaki orbital sayıları (s: 1, p: 3, d: 5) ve Aufbau doldurma sırası bizim evrenimizdekiyle aynıdır.<br>Bu evrende 1. ve 2. katmanları tamamen dolu, 3. katmanı boş olan atomun atom numarası kaç olurdu?',
  "o":['15','10','12','9'],
  "a":0,"h":4,"lvl":'fen',"tip":'transfer',
  "e":'Kapasite = orbital sayısı × 3: 1s³ (3) + 2s³ (3) + 2p⁹ (9) = 15. 10, kuralı değiştirmeden bizim evrenimizdeki neonu yazmaktır. 12, yalnız 2. katmanın kapasitesini (3 + 9) alıp 1. katmanı unutmaktır. 9, p alt kabuğunun orbital sayısını (3) elektron kapasitesi sanmaktır (3 + 3 + 3; H4 testindeki "3p kaç elektron alır" yanılgısının uzantısı).'},
 # ---------- AÇIK UÇLU (2, fen) ----------
 {"open":True,"tag":'bağlam',"s":'Kocaeli\'de bir fabrikanın bacasından alınan gaz numunesi alevde ısıtılıyor ve yaydığı ışık bir spektroskopla inceleniyor. Aşağıda A, B ve C elementlerinin çizgi spektrumları ile numunenin spektrumu verilmiştir.'+svg_spektrum()+'a) Numunede hangi elementler vardır, hangisi yoktur? Gerekçesini spektrumdan göster.<br>b) Her elementin kendine özgü, kesikli çizgiler vermesini Bohr modeliyle açıkla.<br>c) Rutherford modeli bu gözlemi neden açıklayamaz?',
  "ans":'Puanlama (4 puan): a) [1] A ve C var (A: 450, 590 nm; C: 480, 610, 690 nm çizgilerinin hepsi numunede), B yok (420, 520, 650 nm çizgilerinin hiçbiri yok). Bir elementin varlığı için çizgilerinin TÜMÜ bulunmalı; tek çizgi eşleşmesi yetmez. b) [2] Elektron yalnız belirli enerji seviyelerinde bulunur; ısıyla üst seviyeye çıkan (soğurma) elektron alt seviyeye inerken seviye farkına eşit enerjili foton yayar (yayımlama). Seviyeler kesikli olduğu için yalnız belirli enerjiler/dalga boyları çıkar; her elementin seviye dizisi farklı olduğu için çizgi takımı elemente özgüdür ("parmak izi"). Karışımın spektrumu bileşenlerin çizgilerinin toplamıdır. (Yalnız "elektron enerji alınca ışık yayar" yazan 1 puan alır.) c) [1] Rutherford modelinde elektronun enerjisi için bir sınır/seviye yoktur; dolanan elektron sürekli ışıyıp çekirdeğe düşmeli, sürekli (her renkte) ışık yaymalıdır; belirli çizgileri ve atomun kararlılığını açıklayamaz.',
  "h":3,"lvl":'fen',"tip":'yorumlama'},
 {"open":True,"s":'Bir öğrenci şöyle diyor: "Atom numarası 1-36 arasındaki elementlerden 4. katmanında yalnız bir elektron bulunan tek element potasyumdur (₁₉K); çünkü Aufbau ilkesine göre 4s dolmadan 3d\'ye elektron girmez, 4s dolduktan sonra da 4. katmanda en az iki elektron olur."<br>İddiayı değerlendir. Koşulu sağlayan tüm elementlerin temel hâl dizilimlerini yaz ve her birinin eşleşmemiş elektron sayısını gerekçesiyle belirt.',
  "ans":'Puanlama (4 puan): [1] İddia yanlış: krom ve bakır Aufbau beklentisinden sapar. [1] ₁₉K: [Ar] 4s¹ → 1 eşleşmemiş. [1] ₂₄Cr: [Ar] 4s¹ 3d⁵ (beklenen 4s² 3d⁴ değil); 4s ve 3d ikisi de yarı dolu, küresel simetrik ve daha düşük enerjili → 4s\'de 1 + 3d\'de 5 = 6 eşleşmemiş. [1] ₂₉Cu: [Ar] 4s¹ 3d¹⁰ (beklenen 4s² 3d⁹ değil); 3d tam dolu, 4s yarı dolu → 1 eşleşmemiş. Öğrencinin "4s dolduktan sonra en az iki elektron" önermesi Cr ve Cu\'da geçersizdir; Z = 20-36 arasındaki diğer elementlerde (Ca, Sc-V, Mn-Ni, Zn-Kr) 4. katmanda en az 2 elektron vardır. Eşleşmemiş sayıları Hund kuralıyla (kutu diyagramıyla) gerekçelendirilmelidir.',
  "h":4,"lvl":'fen',"tip":'hata bulma'},
]

# yapısal denetimler (biçim kuralları)
MCQ=[q for q in QUIZ_L if not q.get('open')]; OPQ=[q for q in QUIZ_L if q.get('open')]
assert len(QUIZ_L)==15 and len(MCQ)==13 and len(OPQ)==2
from collections import Counter
assert Counter(q['lvl'] for q in MCQ)=={'temel':3,'orta':6,'fen':4} and all(q['lvl']=='fen' for q in OPQ)
assert Counter(q['h'] for q in MCQ)=={1:3,2:3,3:3,4:4}
tc=Counter(q['tip'] for q in MCQ); assert all(tc[t]>=3 for t in ['transfer','çok adım','yorumlama','hata bulma']) and sum(tc.values())==13, tc
assert sum(1 for q in MCQ if q.get('tag')=='bağlam')>=3
for q in MCQ: assert q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 and q['e']
rank={'temel':0,'orta':1,'fen':2}; lv=[rank[q['lvl']] for q in MCQ]; assert lv==sorted(lv)
assert QUIZ_L[-2:]==OPQ
import re
for q in QUIZ_L: assert not re.search(r'grup|periyot',q['s']+' '.join(q.get('o',[]))+q.get('ans','')+q.get('e',''),re.I)

KAPSAM=[{'h':1,'konu':'Kimya hayattır · güvenlik','dosya':'kim-h01.html','key':'ah9-kim-h01'},
        {'h':2,'konu':'Atom teorileri I','dosya':'kim-h02.html','key':'ah9-kim-h02'},
        {'h':3,'konu':'Atom teorileri II, atom altı parçacıklar','dosya':'kim-h03.html','key':'ah9-kim-h03'},
        {'h':4,'konu':'Orbitaller ve elektron dizilimi','dosya':'kim-h04.html','key':'ah9-kim-h04'}]

build_ad({'TITLE':'Kimya 9 · Ara Değerlendirme 1 (H1–4)','CRUMB':'Kimya · Ara Değerlendirme 1',
 'SUBTITLE':'Ünite 1 Etkileşim: kimya hayattır, atom modelleri, atom altı parçacıklar ve elektron dizilimi',
 'LEAD':'Bu sınav ilk dört haftada öğrendiklerini yeni durumlarda kullanmanı ölçer: güvenlik etiketlerini ve değişimleri yorumlamak, deney sonuçlarından atom modeline akıl yürütmek, iyon ve izotoplarda tanecik sayısı bulmak, elektron dizilimlerini ve kutu diyagramlarını değerlendirmek. Sorular ezber değil gerekçe ister; bir çözümdeki hatayı bulmanı ya da bir grafiği okumanı isteyenler de var.',
 'PALETTE':PALETTES['kim'],'FOOT':'Fen Lisesi 9 · Kimya · Ara Değerlendirme 1','KEY':'ah9-kim-ad1','PAKET':'kim-ad1','HAFTA':'4','SURE':'40','DERS':'Kimya',
 'PACKAGE':'Kimya 9 · Ara Değerlendirme 1 · H1–4','KAPSAM':J(KAPSAM),'QUIZ':'const QUIZ='+J(QUIZ_L)+';','SIMJS':'','INIT':''},'kim-ad1.html')
