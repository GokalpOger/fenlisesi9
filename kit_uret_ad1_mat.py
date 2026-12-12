import json, math
from fractions import Fraction as Fr
from kit_build import build_ad, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# --- biçim yardımcıları ---
def R(x): return '<span class="rad"><i>'+x+'</i></span>'
def F(a,b): return '<span class="frac"><span>'+a+'</span><span>'+b+'</span></span>'
BILGI=lambda t:'<br><b>Bilgi:</b> '+t

# --- S2: iki sayı doğrusu (SVG, statik) ---
def sayi_dogrusu():
    X=lambda v:30+(v+4)*33
    def line(y,ad,a,ak,b,bk):
        s='<text x="8" y="%d" style="fill:var(--ink);font-size:17px;font-weight:700">%s</text>'%(y+6,ad)
        s+='<line x1="22" y1="%d" x2="342" y2="%d" style="stroke:var(--ink2);stroke-width:1.5"/>'%(y,y)
        s+='<polygon points="342,%d 334,%d 334,%d" style="fill:var(--ink2)"/>'%(y,y-5,y+5)
        for v in range(-4,6):
            s+='<line x1="%g" y1="%d" x2="%g" y2="%d" style="stroke:var(--ink2)"/>'%(X(v),y-5,X(v),y+5)
            s+='<text x="%g" y="%d" text-anchor="middle" style="fill:var(--ink);font-size:13px">%s</text>'%(X(v),y+22,str(v).replace('-','−'))
        s+='<line x1="%g" y1="%d" x2="%g" y2="%d" style="stroke:var(--navy2);stroke-width:6;stroke-linecap:butt"/>'%(X(a),y,X(b),y)
        for v,k in ((a,ak),(b,bk)):
            s+='<circle cx="%g" cy="%d" r="6.5" style="fill:%s;stroke:var(--navy);stroke-width:2.5"/>'%(X(v),y,'var(--navy)' if k else 'var(--paper)')
        return s
    return ('<div class="svgwrap"><svg viewBox="0 0 350 150" role="img" aria-label="A ve B aralıklarının sayı doğrusu gösterimi">'
            +line(40,'A',-3,True,1,False)+line(108,'B',-1,False,4,True)+'</svg></div>')

# --- S9: iç içe sayı kümeleri şeması (SVG, statik) ---
def kume_semasi():
    def rect(x,y,w,h,ad,fill):
        return ('<rect x="%d" y="%d" width="%d" height="%d" rx="8" style="fill:%s;stroke:var(--navy);stroke-width:1.6"/>'%(x,y,w,h,fill)
                +'<text x="%d" y="%d" style="fill:var(--navy);font-size:15px;font-weight:700">%s</text>'%(x+7,y+18,ad))
    def no(x,y,n):
        return ('<circle cx="%d" cy="%d" r="13" style="fill:var(--gold2);stroke:var(--gold);stroke-width:2"/>'%(x,y)
                +'<text x="%d" y="%d" text-anchor="middle" style="fill:var(--ink);font-size:15px;font-weight:700">%d</text>'%(x,y+5,n))
    s='<div class="svgwrap"><svg viewBox="0 0 360 214" role="img" aria-label="İç içe sayı kümeleri: 1 doğal, 2 tam ama doğal değil, 3 rasyonel ama tam değil, 4 irrasyonel">'
    s+=rect(4,4,352,206,'ℝ','var(--paper)')
    s+=rect(14,30,222,172,'ℚ','var(--bg)')
    s+=rect(24,60,148,134,'ℤ','var(--sky)')
    s+=rect(34,90,78,96,'ℕ','var(--paper)')
    s+=rect(246,30,100,172,'ℚ′','var(--bg)')
    s+=no(73,145,1)+no(142,145,2)+no(204,145,3)+no(296,120,4)
    return s+'</svg></div>'

TD='style="text-align:center"'
def tablo(baslik,satirlar):
    h='<table><tr>'+''.join('<th>'+b+'</th>' for b in baslik)+'</tr>'
    for r in satirlar: h+='<tr>'+''.join('<td '+TD+'>'+c+'</td>' for c in r)+'</tr>'
    return h+'</table>'

S4_TABLO=tablo(['x','1','2','3','4','5'],[['A(x)','4','1','0','1','4']])
S17_TABLO=tablo(['Küme','+','−','×','÷'],[
    ['ℤ','Evet','Evet','Evet','Hayır'],
    ['Tek tam sayılar','Hayır','Hayır','Evet','Hayır'],
    ['ℚ⁺','Evet','Evet','Evet','Evet'],
    ['ℚ′','Hayır','Hayır','Hayır','Hayır']])+'<p style="font-weight:400;font-size:14px;margin:0 0 8px">ℚ⁺: pozitif rasyonel sayılar · ℚ′: irrasyonel sayılar · ÷ sütununda bölen 0 değildir.</p>'

QUIZ_L=[
# ---------------- TEMEL (4) ----------------
 {'s':'Bir öğrenci −5<sup>2</sup> + 2<sup>−1</sup> · 4 + 5<sup>0</sup> işlemini şöyle yapmıştır:<br>1. adım: −5<sup>2</sup> = 25<br>2. adım: 2<sup>−1</sup> · 4 = '+F('1','2')+' · 4 = 2<br>3. adım: 5<sup>0</sup> = 1<br>4. adım: 25 + 2 + 1 = 28<br>Bu çözüm için hangisi doğrudur?',
  'o':['1. adımda hata var: −5<sup>2</sup> = −25 olmalı; doğru sonuç −22',
       '2. adımda hata var: 2<sup>−1</sup> = −2 olmalı; doğru sonuç 18',
       '3. adımda hata var: 5<sup>0</sup> = 0 olmalı; doğru sonuç 27',
       'Çözümde hata yok; sonuç 28'],'a':0,
  'e':'Üs yalnız hemen solundaki sayıya aittir: −5² = −(5²) = −25; (−5)² olsaydı 25 olurdu. Doğru sonuç −25 + 2 + 1 = −22. Çeldiriciler: "2⁻¹ = −2" negatif üssü negatif sayı sanma hatası (H1); "5⁰ = 0" sıfırıncı kuvvet hatası; "hata yok" −5² ile (−5)²\'yi karıştırmak (H1 sık hata 1).',
  'h':1,'lvl':'temel','tip':'hata bulma'},
 {'s':'A ve B aralıkları aşağıdaki sayı doğrularında gösterilmiştir (dolu nokta: dahil, boş nokta: hariç).'+sayi_dogrusu()+'A ∪ B kümesi hangisidir?',
  'o':['[−3, 4]','(−1, 1)','[−3, 4)','(−3, 4]'],'a':0,
  'e':'A = [−3, 1), B = (−1, 4]; aralıklar örtüştüğü için birleşim kesintisizdir: −3 A\'da dahil, 4 B\'de dahil → [−3, 4]. (−1, 1) kesişimdir (birleşim/kesişim karışıklığı). [−3, 4) ve (−3, 4] uç ayracını yanlış kümeden almaktan gelir: birleşimde bir uç, kümelerden <em>birinde</em> dahilse dahildir.',
  'h':2,'lvl':'temel','tip':'yorumlama'},
 {'tag':'bağlam','s':'Bir telefondaki hesap uygulamasının "tam sayı modu" yalnız tam sayı girişi kabul ediyor; bir işlemin sonucu tam sayı değilse ekranda "HATA" yazıyor. İki tam sayı girildiğinde aşağıdaki işlemlerden hangisi <b>hiçbir zaman</b> "HATA" vermez?',
  'o':['Birinci sayıdan ikincisini çıkarmak','Birinci sayıyı ikinci sayıya bölmek (ikinci sayı 0 değil)','İki sayının ortalamasını almak','Birinci sayının, ikinci sayı kadar kuvvetini almak (a<sup>b</sup>, a ≠ 0)'],'a':0,
  'e':'ℤ çıkarmaya kapalıdır: iki tam sayının farkı daima tam sayıdır. Bölme: 6 ÷ 3 = 2 gibi örnekler kapalılığı kanıtlamaz; 7 ÷ 2 = 3,5 tek karşı örnek yeter (H3 sık hata). Ortalama: (3 + 4)/2 = 3,5. Kuvvet: 2<sup>−1</sup> = 1/2; negatif üs ters çevirir (H1).',
  'h':3,'lvl':'temel','tip':'transfer'},
 {'s':'Bir öğrenci, bir A(x) ifadesinin bazı x değerlerindeki sonuçlarını tabloya yazmıştır.'+S4_TABLO+'A(x) aşağıdakilerden hangisi olabilir?',
  'o':['(x − 3)<sup>2</sup>','x<sup>2</sup> − 9','(x + 3)<sup>2</sup>','9 − x<sup>2</sup>'],'a':0,
  'e':'(x − 3)² için x = 1, 2, 3, 4, 5 → 4, 1, 0, 1, 4: tablonun tamamı uyuyor. x² − 9 ve 9 − x² yalnız x = 3\'te 0 verir; "farkın karesi = kareler farkı" yanılgısından gelir ve tek değere bakmanın yetmediğini gösterir. (x + 3)² işaret hatasıdır: x = 1 için 16.',
  'h':4,'lvl':'temel','tip':'yorumlama'},
# ---------------- ORTA (8) ----------------
 {'tag':'bağlam','s':'İzmit Körfezi\'ne bir günde 12 mm yağmur yağıyor.'+BILGI('Körfez\'in yüzey alanını yaklaşık 3,1 × 10<sup>8</sup> m² kabul edin. "12 mm yağış", yağmurun düz bir yüzeyde 12 mm yüksekliğinde su birikintisi oluşturacağı anlamına gelir. 1 mm = 10<sup>−3</sup> m.')+'<br>Körfez yüzeyine düşen yağmur suyunun hacmi bilimsel gösterimle yaklaşık kaç m³\'tür?',
  'o':['3,72 × 10<sup>6</sup>','3,72 × 10<sup>5</sup>','3,72 × 10<sup>7</sup>','3,72 × 10<sup>12</sup>'],'a':0,
  'e':'Hacim = taban alanı × yükseklik = 3,1 × 10⁸ · 12 × 10⁻³ = 37,2 × 10⁵ = 3,72 × 10⁶ m³ (yaklaşık 3,7 milyar litre). 3,72 × 10⁵: 37,2\'yi 3,72 yaparken üssü 1 artırmamak (normalleştirme hatası). 3,72 × 10⁷: 12 mm\'yi 12 × 10⁻² m almak (mm/cm karışıklığı). 3,72 × 10¹²: 10⁻³\'ün işaretini atmak.',
  'h':1,'lvl':'orta','tip':'transfer'},
 {'s':'('+R('20')+', 3'+R('10')+') aralığında kaç tam sayı vardır?',
  'o':['5','4','6','Sonsuz'],'a':0,
  'e':'16 < 20 < 25 → 4 < √20 < 5; 3√10 = √90 ve 81 < 90 < 100 → 9 < √90 < 10. Aralıktaki tam sayılar 5, 6, 7, 8, 9 → 5 tane. 4: √10 ≈ 3 alıp 3√10 ≈ 9 sanmak (9 dışarıda kalır). 6: uçları en yakın tam sayıya yuvarlayıp 4 ile 9\'u dahil saymak. Sonsuz: aralıkta sonsuz <em>gerçek</em> sayı vardır ama tam sayı sayısı sonludur (H2).',
  'h':1,'lvl':'orta','tip':'çok adım'},
 {'s':'Bir öğrenci −2 &lt; 3 − x ≤ 5 eşitsizliğinin çözüm kümesini şöyle bulmuştur:<br>1. adım: Her taraftan 3 çıkarırsam −5 &lt; −x ≤ 2.<br>2. adım: Her tarafı −1 ile çarpıp yönleri çevirirsem 5 &gt; x ≥ −2.<br>3. adım: Çözüm kümesi (−2, 5].<br>Bu çözüm için hangisi doğrudur?',
  'o':['Yalnız 3. adım hatalı; doğru çözüm kümesi [−2, 5)','Yalnız 3. adım hatalı; doğru çözüm kümesi [−2, 5]','2. adım hatalı: yönler korunmalıydı; doğru çözüm kümesi (−5, 2]','Çözümde hata yok'],'a':0,
  'e':'2. adım doğrudur: negatif sayıyla çarpınca eşitsizlik yön değiştirir; 5 > x ≥ −2, yani −2 ≤ x < 5. "x ≥ −2" → −2 dahil (köşeli), "x < 5" → 5 hariç (yuvarlak): [−2, 5). Öğrenci ayraçları ters yazmış (H2 uç tuzağı). Kontrol: x = −2 → 3 − (−2) = 5 ≤ 5 ✓; x = 5 → 3 − 5 = −2, "−2 < −2" sağlanmaz. [−2, 5]: iki ucu da kapalı sanmak. (−5, 2]: −x için yazılanı x için okumak.',
  'h':2,'lvl':'orta','tip':'hata bulma'},
 {'tag':'bağlam','s':'Kocaeli\'deki bir fabrikada üretilen vidaların çapı iki kez kontrol ediliyor. 1. kontrolde çapı [7,95; 8,05] mm aralığında olan vidalar geçiyor. Bu vidaları alan müşteri, çapı 7,98 mm\'den küçük ya da 8,03 mm\'den büyük olan vidaları reddediyor. 1. kontrolden geçtiği hâlde müşterinin reddettiği vidaların çap kümesi hangisidir? (Ondalık virgülle karışmasın diye aralık uçları ";" ile ayrılmıştır.)',
  'o':['[7,95; 7,98) ∪ (8,03; 8,05]','[7,95; 7,98] ∪ [8,03; 8,05]','(7,95; 7,98) ∪ (8,03; 8,05)','[7,98; 8,03]'],'a':0,
  'e':'Müşterinin kabul ettiği aralık [7,98; 8,03] (7,98 ve 8,03 reddedilmez). İstenen: [7,95; 8,05] − [7,98; 8,03] = [7,95; 7,98) ∪ (8,03; 8,05]. Fark alınırken çıkarılan kümede dahil olan uç sonuçta hariç olur; 7,95 ve 8,05 ise 1. kontrolde dahildir. [7,98; 8,03]: kesişimi (iki kontrolden de geçenleri) yazmak. Diğer iki seçenek uç ayracı hatalarıdır (H2).',
  'h':2,'lvl':'orta','tip':'transfer'},
 {'s':'Aşağıdaki şemada 1: doğal sayılar, 2: tam sayı olup doğal sayı olmayanlar, 3: rasyonel olup tam sayı olmayanlar, 4: irrasyonel sayılar bölgesidir.'+kume_semasi()+'−'+R('9')+', '+R('2,25')+' ve 0,999… (0,(9)) sayılarının yerleştirileceği bölgeler sırasıyla hangisidir?',
  'o':['2, 3, 1','4, 3, 3','2, 4, 3','2, 3, 3'],'a':0,
  'e':'−√9 = −3 → tam sayı, doğal değil: 2. √2,25 = 1,5 = 3/2 → rasyonel, tam değil: 3. 0,(9) = 9/9 = 1 → doğal sayı: 1. "4, 3, 3" ve "2, 4, 3": kök işaretini görünce irrasyonel demek (H3 sık hata 1). "2, 3, 3": 0,999…\'un 1\'e eşit olduğunu gözden kaçırmak (devirli ondalık tuzağı).',
  'h':3,'lvl':'orta','tip':'yorumlama'},
 {'s':'Bir öğrenci 0,4555… = 0,4(5) sayısını kesre şöyle çevirmiştir: "Devreden basamak 5; virgülden sonraki iki basamağı alırım: 0,4(5) = '+F('45','99')+' = '+F('5','11')+'." Bu çözüm için hangisi doğrudur?',
  'o':['Devretmeyen 4 basamağı hesaba katılmamış; doğrusu '+F('41','90'),'Devirli ondalıklar 100\'e bölünür; doğrusu '+F('45','100')+' = '+F('9','20'),'Payda 90 olmalı, pay değişmez; doğrusu '+F('45','90')+' = '+F('1','2'),'Çözümde hata yok; '+F('5','11')+' doğrudur'],'a':0,
  'e':'45/99 = 0,454545… olur; burada 4 de devreder. Doğrusu: x = 0,4(5) → 100x = 45,(5), 10x = 4,(5) → 90x = 41 → x = 41/90 (kısayol: (45 − 4)/90). 9/20 = 0,45 sonludur (H3 sık hata: devirliyi 100\'e bölmek). 1/2 = 0,5: paydayı düzeltip payı düzeltmemek. "Hata yok": 5/11 = 0,(45) ile 0,4(5)\'i karıştırmak.',
  'h':3,'lvl':'orta','tip':'hata bulma'},
 {'s':'x = '+R('5')+' + 2 olduğuna göre x<sup>2</sup> − '+F('1','x<sup>2</sup>')+' ifadesinin değeri kaçtır?',
  'o':['8'+R('5'),'0','4'+R('5'),'18'],'a':0,
  'e':'1/x = 1/(√5 + 2) = √5 − 2 (eşlenikle çarp: (√5 + 2)(√5 − 2) = 5 − 4 = 1). x + 1/x = 2√5, x − 1/x = 4. İki kare farkı: x² − 1/x² = (x − 1/x)(x + 1/x) = 4 · 2√5 = 8√5. Sağlama: x² = 9 + 4√5, 1/x² = 9 − 4√5. 0: (√5 ± 2)² = 5 + 4 yazmak, yani (a + b)² = a² + b² hatası (H4). 4√5: orta terimi 2ab yerine ab almak. 18: x² + 1/x² hesaplamak.',
  'h':4,'lvl':'orta','tip':'çok adım'},
 {'tag':'bağlam','s':'Bir afet tatbikatında, kare biçimli bir alana 25 sıra × 25 sütun düzeninde, eşit aralıklı 625 çadır kuruluyor. En dış halkadaki çadırlar (alanın kenarlarına bitişik olanlar) giriş-çıkış için ayrılacak. Bir öğrenci bu sayıyı "tüm çadırlar − iç karedeki çadırlar" = 25<sup>2</sup> − 23<sup>2</sup> diye kuruyor. En dış halkada kaç çadır vardır?',
  'o':['96','100','92','4'],'a':0,
  'e':'25² − 23² = (25 − 23)(25 + 23) = 2 · 48 = 96 (genel olarak n² − (n − 2)² = 4n − 4). 100: 4 kenar × 25 sayıp köşe çadırlarını iki kez saymak. 92: köşeleri hiç saymamak (4 · 23). 4: (n − 2)² = n² − 4 yazıp 25² − (25² − 4) = 4 bulmak; farkın karesini iki kare farkı sanma hatası (H4).',
  'h':4,'lvl':'orta','tip':'transfer'},
# ---------------- FEN LİSESİ (6) ----------------
 {'s':'('+R('3')+' − '+R('2')+')<sup>20</sup> · ('+R('3')+' + '+R('2')+')<sup>21</sup> işleminin sonucu kaçtır?',
  'o':[R('3')+' + '+R('2'),'1',R('3')+' − '+R('2'),'(2'+R('3')+')<sup>21</sup>'],'a':0,
  'e':'(√3 + √2)²¹ = (√3 + √2)²⁰ · (√3 + √2). Üsleri eşit çarpanlar birleşir: [(√3 − √2)(√3 + √2)]²⁰ = (3 − 2)²⁰ = 1. Sonuç 1 · (√3 + √2) = √3 + √2. "1": aᵐ · bⁿ = (ab)ᵐ⁺ⁿ diye tabanları çarpıp üsleri toplamak (H1: taban/üs kuralı karışıklığı). "√3 − √2": artan çarpanı yanlış tabandan almak. "(2√3)²¹": tabanları toplamak.',
  'h':1,'lvl':'fen','tip':'çok adım'},
 {'s':'x &lt; 2 olmak üzere bir öğrenci '+R('x<sup>2</sup> − 4x + 4')+' + x ifadesini şöyle sadeleştirmiştir:<br>1. adım: x<sup>2</sup> − 4x + 4 = (x − 2)<sup>2</sup><br>2. adım: '+R('(x − 2)<sup>2</sup>')+' = x − 2<br>3. adım: (x − 2) + x = 2x − 2<br>Bu çözüm için hangisi doğrudur?',
  'o':['2. adım hatalı: '+R('(x − 2)<sup>2</sup>')+' = |x − 2| = 2 − x olmalı; ifade 2\'ye eşittir','1. adım hatalı: x<sup>2</sup> − 4x + 4 = (x + 2)<sup>2</sup> olmalı; ifade 2x + 2\'ye eşittir','2. adım hatalı: kök terimlere dağıtılmalı, '+R('x<sup>2</sup>')+' − '+R('4x')+' + '+R('4')+' yazılmalı','Çözümde hata yok; ifade her x &lt; 2 için 2x − 2\'ye eşittir'],'a':0,
  'e':'√(k²) = |k|. x < 2 ise x − 2 < 0, |x − 2| = 2 − x; ifade (2 − x) + x = 2 (sabit!). Sağlama: x = 0 → √4 + 0 = 2, oysa 2x − 2 = −2. "Hata yok": √(x²) = x yanılgısı (H1 sık hata 5). (x + 2)²: farkın karesinde işaret hatası (H4); x² + 4x + 4 olur. "Kök dağıtılır": √(a + b) = √a + √b yanılgısı (H1 sık hata 4).',
  'h':1,'lvl':'fen','tip':'hata bulma'},
 {'s':'A = [8<sup>−1/3</sup>, ('+R('3')+')<sup>4</sup>) ve B = (2<sup>−1</sup>, 16<sup>3/4</sup>] aralıkları veriliyor. A − B kümesi hangisidir?',
  'o':['{'+F('1','2')+'} ∪ (8, 9)','(8, 9)','{'+F('1','2')+'} ∪ [8, 9)','[−2, '+F('1','2')+'] ∪ (8, 9)'],'a':0,
  'e':'8<sup>−1/3</sup> = 1/∛8 = 1/2; (√3)⁴ = 3² = 9; 2⁻¹ = 1/2; 16<sup>3/4</sup> = (∜16)³ = 2³ = 8. A = [1/2, 9), B = (1/2, 8]. A − B: 1/2 A\'da var, B\'de yok → kalır; (8, 9) kalır; 8 B\'de dahil → çıkar. Sonuç {1/2} ∪ (8, 9). "(8, 9)": tek elemanlı ucu unutmak. "[8, 9)": çıkarılan kümede dahil olan ucu farkta dahil saymak. "[−2, 1/2]": negatif üssü negatif sayı sanmak (8<sup>−1/3</sup> = −2; H1 sık hata 2).',
  'h':2,'lvl':'fen','tip':'çok adım'},
 {'s':'Bir öğrenci '+R('2')+' + '+R('3')+' sayısının irrasyonel olduğunu göstermek istiyor. Aşağıdaki akıl yürütmelerden hangisi <b>geçerlidir</b>? ('+R('6')+'\'nın irrasyonel olduğu biliniyor.)',
  'o':['r = '+R('2')+' + '+R('3')+' rasyonel olsaydı r<sup>2</sup> = 5 + 2'+R('6')+' de rasyonel olurdu; o zaman '+R('6')+' = '+F('r<sup>2</sup> − 5','2')+' rasyonel olurdu. Bu çelişkidir.',
       'İki irrasyonel sayının toplamı her zaman irrasyoneldir; '+R('2')+' ve '+R('3')+' irrasyonel olduğundan toplamları da irrasyoneldir.',
       R('2')+' + '+R('3')+' = '+R('5')+' ve 5 tam kare olmadığından toplam irrasyoneldir.',
       'Hesap makinesi 3,1462643699… gösteriyor; ekrandaki basamaklarda tekrar eden bir blok yok, öyleyse sayı irrasyoneldir.'],'a':0,
  'e':'Geçerli yol çelişkiyle ispattır: (√2 + √3)² = 2 + 2√6 + 3 = 5 + 2√6 (H4: tam kare); ℚ çarpma, çıkarma ve sıfırdan farklı sayıyla bölmeye kapalı olduğundan r rasyonelse (r² − 5)/2 de rasyoneldir (H3). İkinci seçenek yanlış genelleme: √2 + (−√2) = 0 (H3 sık hata 2). Üçüncü: √a + √b ≠ √(a + b) (H1 sık hata 4); √2 + √3 ≈ 3,146 iken √5 ≈ 2,236. Dördüncü: sonlu sayıda basamağa bakmak ispat değildir; devir çok uzun olabilir.',
  'h':3,'lvl':'fen','tip':'çok adım'},
 {'s':'Bir öğrenci dört kümenin dört işleme kapalı olup olmadığını aşağıdaki tabloya yazmıştır ("Evet": kapalı). Tablodaki hücrelerden yalnız biri yanlıştır.'+S17_TABLO+'Yanlış doldurulmuş hücre hangisidir?',
  'o':['ℚ⁺ satırı, − sütunu','Tek tam sayılar satırı, × sütunu','ℚ′ satırı, × sütunu','ℤ satırı, ÷ sütunu'],'a':0,
  'e':'ℚ⁺ çıkarmaya kapalı değildir: 1 − 2 = −1 ∉ ℚ⁺; "Hayır" olmalı. Diğer hücreler doğrudur: tek × tek = (2m + 1)(2n + 1) = 2(2mn + m + n) + 1, yine tek (Evet doğru). ℚ′ × ℚ′: √2 · √2 = 2 ∉ ℚ′ (Hayır doğru; "irrasyonel × irrasyonel irrasyoneldir" yanılgısı, H3). ℤ ÷: 6 ÷ 3 = 2 tutsa da 1 ÷ 2 ∉ ℤ (Hayır doğru; tek örnekle kapalılık sanmak, H3).',
  'h':3,'lvl':'fen','tip':'yorumlama'},
 {'tag':'bağlam','s':'Kocaeli\'de bir parkta, kenarı x metre olan kare bir çim alanın içine kenarı y metre olan kare bir süs havuzu yapılacak. x ve y pozitif tam sayılar, y &lt; x ve havuz dışında kalan çim alan tam 45 m² olacak. Kaç farklı (x, y) tasarımı mümkündür?',
  'o':['3','6','1','2'],'a':0,
  'e':'x² − y² = 45 → (x − y)(x + y) = 45. 45 = 1 · 45 = 3 · 15 = 5 · 9 (küçük çarpan x − y). x − y = 1, x + y = 45 → (23, 22); 3 ve 15 → (9, 6); 5 ve 9 → (7, 2). Üç tasarım. 6: 45\'in bölen sayısını çözüm sayısı sanmak (x − y < x + y koşulu çiftleri yarıya indirir). 1: yalnız tanıdık kareleri denemek (49 − 4). 2: x − y = 1 durumunu ("kenarlar arasında 1 m fark") gözden kaçırmak.',
  'h':4,'lvl':'fen','tip':'transfer'},
# ---------------- AÇIK UÇLU (2, fen lisesi) ----------------
 {'open':True,'s':'Bir öğrenci "x<sup>2</sup> = y<sup>2</sup> ise x = y\'dir" diyor.<br>a) Bu iddiayı bir karşı örnekle çürüt.<br>b) x<sup>2</sup> − y<sup>2</sup> = 0 eşitliğini iki kare farkı özdeşliğiyle çarpanlarına ayırarak x<sup>2</sup> = y<sup>2</sup> eşitliğinin tam olarak hangi durumlarda sağlandığını gerekçelendir.<br>c) A = [−3, 2) aralığındaki her x için x<sup>2</sup> değerlerinden oluşan küme hangi aralıktır? Uçların neden dahil ya da hariç olduğunu açıkla.',
  'ans':'Puanlama (5 p). a) 1 p: geçerli karşı örnek, örn. x = 3, y = −3 (9 = 9 ama 3 ≠ −3). b) 2 p: x² − y² = (x − y)(x + y) = 0 (1 p); çarpım sıfırsa çarpanlardan en az biri sıfırdır → x = y veya x = −y, yani |x| = |y| (1 p). c) 2 p: [0, 9] (1 p) + uç gerekçesi (1 p): x ∈ [−3, 0] için x² ∈ [0, 9], x ∈ [0, 2) için x² ∈ [0, 4); birleşim [0, 9]. 9 dahil çünkü −3 ∈ A ve (−3)² = 9; 0 dahil çünkü 0 ∈ A; 4 de dahil (x = −2), 2\'nin hariç olması sonucu etkilemez. Sık hatalar: uçların karesini alıp [9, 4) ya da [4, 9) yazmak; 0\'ı atlamak; (−3)² = −9 yazmak.',
  'h':4,'lvl':'fen','tip':'çok adım'},
 {'open':True,'s':'a) 0,999… = 0,(9) sayısının 1\'e eşit olduğunu <b>iki farklı yolla</b> gerekçelendir.<br>b) Bir öğrenci "[0, 1) aralığının en büyük elemanı 0,999…\'dur" diyor. (a)\'daki sonucu kullanarak bu iddiayı değerlendir; [0, 1) aralığının en büyük elemanı var mıdır? Gerekçelendir.<br>c) 0,(9) sayısı ℕ, ℤ, ℚ, ℚ′ ve ℝ kümelerinden hangilerinin elemanıdır?',
  'ans':'Puanlama (5 p). a) 2 p (her geçerli yol 1 p): (i) x = 0,(9) → 10x = 9,(9) → 9x = 9 → x = 1; (ii) 1/3 = 0,(3), iki taraf 3 ile çarpılınca 1 = 0,(9); (iii) devirli → kesir kuralı: 9/9 = 1; (iv) 1 − 0,(9) farkı her pozitif sayıdan küçüktür, öyleyse 0\'dır. b) 2 p: 0,(9) = 1 ve 1 ∉ [0, 1), iddia yanlış (1 p); en büyük eleman yoktur: aralıktan hangi a seçilirse seçilsin (a + 1)/2 sayısı da aralıktadır ve a\'dan büyüktür (1 p). c) 1 p: ℕ, ℤ, ℚ, ℝ (0,(9) = 1); ℚ′ değil. Sık hatalar: "0,999… 1\'e çok yakın ama eşit değil" demek; "en büyük eleman 0,99…9 (sonlu)" demek; 0,(9)\'u yalnız ℚ\'ya koymak.',
  'h':3,'lvl':'fen','tip':'çok adım'},
]

def dogrula():
    import itertools
    q=QUIZ_L
    # S1
    assert -5**2+Fr(1,2)*4+5**0==-22 and 25+(-2)*4+1==18 and 25+2+0==27 and 25+2+1==28
    # S2: A=[-3,1), B=(-1,4]
    inA=lambda x:-3<=x<1; inB=lambda x:-1<x<=4
    pts=[i/4 for i in range(-24,24)]
    U=[x for x in pts if inA(x) or inB(x)]; assert min(U)==-3 and max(U)==4 and all(-3<=x<=4 for x in U) and len(U)==len([x for x in pts if -3<=x<=4])
    # S3: fark kapalı, diğerleri karşı örnekli
    assert all(isinstance(a-b,int) for a in range(-5,6) for b in range(-5,6))
    assert 7/2!=int(7/2) and (3+4)/2!=int((3+4)/2) and 2**-1==0.5
    # S4
    tab=[4,1,0,1,4]
    assert [(x-3)**2 for x in range(1,6)]==tab
    for f in (lambda x:x*x-9,lambda x:(x+3)**2,lambda x:9-x*x): assert [f(x) for x in range(1,6)]!=tab
    # S5
    V=3.1e8*12e-3; assert abs(V-3.72e6)<1
    assert abs(3.1e8*12e-2-3.72e7)<1 and abs(3.1e8*12e3-3.72e12)<1e3
    # S6
    lo,hi=math.sqrt(20),3*math.sqrt(10); n=len([k for k in range(0,20) if lo<k<hi]); assert n==5
    assert len([k for k in range(0,20) if lo<k<9])==4 and len(range(4,10))==6
    # S7: -2 < 3-x <= 5
    for x in [i/10 for i in range(-80,80)]:
        assert (-2<3-x<=5)==(-2<=x<5)
    # S8
    acc1=lambda d:Fr('7.95')<=d<=Fr('8.05'); acc2=lambda d:Fr('7.98')<=d<=Fr('8.03')
    for d in [Fr(i,1000) for i in range(7900,8100)]:
        exp=acc1(d) and not acc2(d)
        cor=(Fr('7.95')<=d<Fr('7.98')) or (Fr('8.03')<d<=Fr('8.05'))
        assert exp==cor
    # S9
    assert -math.sqrt(9)==-3 and math.sqrt(2.25)==1.5 and Fr(9,9)==1
    # S10: 0,4(5)
    x=Fr(4,10)+Fr(5,90); assert x==Fr(41,90) and Fr(45,99)!=x and Fr(9,20)!=x and Fr(1,2)!=x
    # S11
    xv=math.sqrt(5)+2; val=xv**2-1/xv**2; assert abs(val-8*math.sqrt(5))<1e-9
    for d in (0,4*math.sqrt(5),18): assert abs(val-d)>0.05
    assert abs(xv**2+1/xv**2-18)<1e-9
    # S12
    assert 25**2-23**2==96==4*25-4 and len([(i,j) for i in range(25) for j in range(25) if i in(0,24) or j in(0,24)])==96
    # S13
    s3,s2=math.sqrt(3),math.sqrt(2); v=(s3-s2)**20*(s3+s2)**21
    assert abs(v-(s3+s2))<1e-6
    for d in (1,s3-s2,(2*s3)**21): assert abs(v-d)>0.1
    # S14
    for xx in [-5,-1,0,1,1.9]: assert abs(math.sqrt(xx*xx-4*xx+4)+xx-2)<1e-9
    assert abs(math.sqrt(0-0+4)+0-(2*0-2))>0
    # S15
    a,b=8**(-1/3),math.sqrt(3)**4; c,d=2**-1,16**0.75
    assert abs(a-0.5)<1e-12 and abs(b-9)<1e-9 and c==0.5 and abs(d-8)<1e-9
    A=lambda t:Fr(1,2)<=t<9; B=lambda t:Fr(1,2)<t<=8
    for t in [Fr(i,8) for i in range(-40,90)]:
        assert (A(t) and not B(t))==(t==Fr(1,2) or 8<t<9)
    # S16
    assert abs((s2+s3)**2-(5+2*math.sqrt(6)))<1e-9 and abs(s2+s3-math.sqrt(5))>0.5
    # S17: doğru kapalılık tablosu (küçük örneklemle sınama)
    ints=range(-6,7); odd=[k for k in ints if k%2]; qp=[Fr(p,r) for p in range(1,6) for r in range(1,4)]
    assert all(a*b%2 for a in odd for b in odd) and any((a+b)%2==0 for a in odd for b in odd)
    assert any(a-b<=0 for a in qp for b in qp) and all(a/b>0 for a in qp for b in qp)
    # S18
    sols=[(X,Y) for X in range(1,100) for Y in range(1,X) if X*X-Y*Y==45]
    assert sols==[(7,2),(9,6),(23,22)] or sorted(sols)==[(7,2),(9,6),(23,22)]
    assert len([k for k in range(1,46) if 45%k==0])==6
    # S19 c: x in [-3,2) -> x^2 in [0,9]
    sq=[(i/100)**2 for i in range(-300,200)]; assert min(sq)==0 and max(sq)==9
    # biçim denetimleri
    mc=[z for z in q if not z.get('open')]; op=[z for z in q if z.get('open')]
    assert len(q)==20 and len(mc)==18 and len(op)==2
    from collections import Counter
    assert Counter(z['lvl'] for z in mc)=={'temel':4,'orta':8,'fen':6}
    assert all(z['lvl']=='fen' for z in op) and q[-2:]==op
    tips=Counter(z['tip'] for z in mc); assert all(tips[t]>=3 for t in ('transfer','çok adım','yorumlama','hata bulma')),tips
    assert sum(1 for z in mc if z.get('tag')=='bağlam')>=3
    hw=Counter(z['h'] for z in mc); assert set(hw)=={1,2,3,4} and max(hw.values())-min(hw.values())<=1,hw
    for z in mc: assert z['a']==0 and len(z['o'])==4 and len(set(z['o']))==4
    order={'temel':0,'orta':1,'fen':2}; lv=[order[z['lvl']] for z in mc]; assert lv==sorted(lv)
    print('doğrulama tamam:',dict(hw),dict(tips))

dogrula()

KAPSAM=[{'h':1,'konu':'Üslü ve köklü gösterimler','dosya':'mat-h01.html','key':'ah9-mat-h01'},
        {'h':2,'konu':'Gerçek sayı aralıkları','dosya':'mat-h02.html','key':'ah9-mat-h02'},
        {'h':3,'konu':'Sayı kümeleri ve işlem özellikleri','dosya':'mat-h03.html','key':'ah9-mat-h03'},
        {'h':4,'konu':'Özdeşlikler: iki kare farkı ve tam kare','dosya':'mat-h04.html','key':'ah9-mat-h04'}]

build_ad({'TITLE':'Matematik 9 · Ara Değerlendirme 1 (H1–4)',
 'CRUMB':'Matematik · Ara Değerlendirme 1',
 'SUBTITLE':'Ünite 1 Sayılar: dört haftanın ara değerlendirmesi',
 'LEAD':'Bu sınav Sayılar ünitesinin dört haftasını birlikte ölçer: üslü ve köklü gösterimler, gerçek sayı aralıkları, sayı kümeleri ve işlem özellikleri, özdeşlikler. Sorular haftalık testlerden farklıdır: yeni bağlamlarda kullanma, iki haftanın kavramını birleştiren çok adımlı çözümler, şekil ve tablo yorumlama ve bir çözümdeki hatayı bulma. Son iki soruda gerekçeli kısa yanıt yazacaksın.',
 'PALETTE':PALETTES['mat'],
 'FOOT':'Fen Lisesi 9 · Matematik · Ara Değerlendirme 1',
 'KEY':'ah9-mat-ad1','PAKET':'mat-ad1','HAFTA':'4','SURE':'60','DERS':'Matematik',
 'PACKAGE':'Matematik 9 · Ara Değerlendirme 1 · H1–4',
 'KAPSAM':J(KAPSAM),
 'QUIZ':'const QUIZ='+J(QUIZ_L)+';',
 'SIMJS':'','INIT':''},'mat-ad1.html')
