import json, os, re, math, html as _html
from fractions import Fraction as Fr
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---------------- Statik sayı doğrusu (SVG) ----------------
def fmt(v):
    v=Fr(v).limit_denominator(1000)
    s=str(int(v)) if v.denominator==1 else ('%g'%float(v))
    return s.replace('.',',').replace('-','−')
def nlsvg(ivs,x0,x1,label,mark=None):
    """ivs: [(lo, lo_kapalı, hi, hi_kapalı)], None = sonsuz. mark: merkez işareti (x)."""
    W,H,L,Rr,y=320,62,20,20,26
    X=lambda x:L+(Fr(x)-x0)/(x1-x0)*(W-L-Rr)
    f=lambda v:'%.1f'%float(v)
    o=['<svg viewBox="0 0 %d %d" width="%d" style="max-width:100%%;height:auto;display:block;margin:8px 0" role="img" aria-label="%s">'%(W,H,W,label)]
    o.append('<line x1="%s" y1="%d" x2="%s" y2="%d" style="stroke:var(--ink);stroke-width:1.8"/>'%(f(X(x0)-12),y,f(X(x1)+12),y))
    for x in range(x0,x1+1):
        o.append('<line x1="%s" y1="%d" x2="%s" y2="%d" style="stroke:var(--ink);stroke-width:1.2"/>'%(f(X(x)),y-5,f(X(x)),y+5))
        o.append('<text x="%s" y="%d" text-anchor="middle" style="fill:var(--ink2);font-size:11px">%s</text>'%(f(X(x)),y+22,fmt(x)))
    for (lo,lc,hi,hc) in ivs:
        a=X(lo) if lo is not None else X(x0)-12; b=X(hi) if hi is not None else X(x1)+12
        o.append('<line x1="%s" y1="%d" x2="%s" y2="%d" style="stroke:var(--navy2);stroke-width:6;stroke-opacity:.8"/>'%(f(a),y,f(b),y))
        if lo is None: o.append('<polygon points="%s,%d %s,%d %s,%d" style="fill:var(--navy2)"/>'%(f(a-6),y,f(a+6),y-7,f(a+6),y+7))
        if hi is None: o.append('<polygon points="%s,%d %s,%d %s,%d" style="fill:var(--navy2)"/>'%(f(b+6),y,f(b-6),y-7,f(b-6),y+7))
        for (v,c) in ((lo,lc),(hi,hc)):
            if v is not None:
                o.append('<circle cx="%s" cy="%d" r="6" style="fill:%s;stroke:var(--navy2);stroke-width:2.5"/>'%(f(X(v)),y,'var(--navy2)' if c else 'var(--paper)'))
    if mark is not None:
        o.append('<polygon points="%s,%d %s,%d %s,%d" style="fill:var(--gold)"/>'%(f(X(mark)),y-9,f(X(mark)-6),y-19,f(X(mark)+6),y-19))
    o.append('</svg>')
    return ''.join(o)

# ---------------- Statik Venn şeması (SVG) ----------------
VCA,VCB,VR=(145,150),(255,150),100
def vennsvg(sel,uid,w,label):
    """sel: taralı bölgeler kümesi; 0 dışarı, 1 yalnız A, 2 ortak, 3 yalnız B."""
    hz='url(#%sp)'%uid
    F=lambda r:hz if r in sel else 'var(--paper)'
    o=['<svg viewBox="0 0 400 300" width="%d" style="max-width:100%%;height:auto;display:block;margin:6px 0" role="img" aria-label="%s">'%(w,label)]
    o.append('<defs><clipPath id="%sc"><circle cx="%d" cy="%d" r="%d"/></clipPath><pattern id="%sp" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" style="fill:var(--paper)"/><line x1="0" y1="0" x2="0" y2="10" style="stroke:var(--navy2);stroke-width:4"/></pattern></defs>'%(uid,VCA[0],VCA[1],VR,uid))
    o.append('<rect x="8" y="8" width="384" height="284" rx="6" style="fill:%s;stroke:var(--ink);stroke-width:2.5"/>'%F(0))
    o.append('<circle cx="%d" cy="%d" r="%d" style="fill:%s"/>'%(VCA[0],VCA[1],VR,F(1)))
    o.append('<circle cx="%d" cy="%d" r="%d" style="fill:%s"/>'%(VCB[0],VCB[1],VR,F(3)))
    o.append('<circle cx="%d" cy="%d" r="%d" clip-path="url(#%sc)" style="fill:%s"/>'%(VCB[0],VCB[1],VR,uid,F(2)))
    for c in (VCA,VCB): o.append('<circle cx="%d" cy="%d" r="%d" style="fill:none;stroke:var(--ink);stroke-width:2.5"/>'%(c[0],c[1],VR))
    for (t,x,y) in (('E',24,36),('A',62,60),('B',338,60)):
        o.append('<text x="%d" y="%d" text-anchor="middle" style="fill:var(--ink);font-size:26px;font-weight:700;paint-order:stroke;stroke:var(--paper);stroke-width:4px">%s</text>'%(x,y,t))
    o.append('</svg>')
    return ''.join(o)
def vfig(sel,uid,cap):
    return '<figure style="margin:0;width:172px">'+vennsvg(sel,uid,172,'Venn şeması: '+cap)+'<figcaption style="text-align:center;font-weight:700;font-size:15px">'+cap+'</figcaption></figure>'
VFIGS='<div style="display:flex;flex-wrap:wrap;gap:10px;margin:10px 0">'+vfig({1,2,3},'vf1','A ∪ B')+vfig({2},'vf2','A ∩ B')+vfig({1},'vf3','A \\ B')+vfig({0,3},'vf4','A′')+'</div>'

FR=lambda a,b:'<span class="frac"><span>%s</span><span>%s</span></span>'%(a,b)
FIG_AC=nlsvg([(None,False,-1,False),(3,True,None,False)],-3,6,'Sayı doğrusunda [−1, 3) aralığının tümleyeni')
FIG_ABS=nlsvg([(2,False,4,False)],-1,7,'Sayı doğrusunda 3 merkezli, 1 yarıçaplı açık aralık',mark=3)

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Kümeler ve önermeler: matematiğin dilbilgisi</h1>
  <p class="lead">Sekiz haftadır sayılarla, aralıklarla, doğrularla ve eşitsizliklerle çalışıyorsun. Bu hafta bunları anlatırken kullandığımız dile bakacağız: "x, [−1, 3) aralığındadır", "her gerçek sayının karesi negatif değildir", "a · b = 0 ise a = 0 veya b = 0". Bu cümlelerdeki ∈, ∩, ∪ sembolleri ve "ve", "veya", "ise", "her", "bazı" sözcükleri matematiğin dilbilgisidir. Bir cümlede "ve" yerine "veya" yazmak bir aralığın yarısını kaybetmek, "her" ile "bazı"yı karıştırmak yanlış bir iddiayı doğru sanmak demektir.</p>
  <div class="card">
    <p>Bu hafta Tema 1'in (Sayılar) yarım kalan iki parçasını tamamlıyoruz. Birincisi <b>küme dili</b>: bir kümeyi listeleyerek ya da ortak özelliğiyle yazmak, eleman sayısı, alt küme, boş küme, evrensel küme ve birleşim, kesişim, fark, tümleme işlemleri. 2. haftadaki aralıklar ve 8. haftadaki "ve/veya" sistemleri bu dilin özel hâlleriydi; şimdi adlarını koyuyoruz. Bir aralığı mutlak değerle, yani "bir sayıya uzaklık" diye yazmayı da öğreneceksin: |x − 3| &lt; 1, "3'e uzaklığı 1'den küçük sayılar", yani (2, 4).</p>
    <p>İkincisi <b>önermeler</b>: doğru ya da yanlış olduğu kesin olan cümleler, onları birleştiren bağlaçlar (değil, ve, veya, ya da, ise, ancak ve ancak) ve niceleyiciler (her, bazı). Bu dille 3. ve 4. haftadaki işlem özelliklerini ve özdeşlikleri yeniden okuyacak, bir iddiayı tek bir aksine örnekle nasıl çürüteceğini, bir "her" cümlesinin değilini nasıl yazacağını göreceksin.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Şu iddiayı test edelim: "Her n doğal sayısı için n² + n + 41 bir asal sayıdır." n = 0 için 41, n = 1 için 43, n = 2 için 47, n = 3 için 53: hepsi asal. n = 10 için 151, n = 20 için 461: yine asal. 18. yüzyılda Leonhard Euler'in de dikkat çektiği bu ifade, n = 0'dan n = 39'a kadar kırk değerin <b>hepsinde</b> asal sayı verir. Peki iddia doğru mu? Kaç örnek bir "her" iddiasını ispatlar, kaç örnek çürütür? "Her ... asaldır" iddiasının değili "Hiçbiri asal değildir" mi? 5. sekmedeki niceleyici avcısıyla kendin tarayacaksın; cevap 3.10'da.</div>
  <div class="card"><b>Program çıktıları (Tema 1 · Sayılar)</b>
    <p><b>MAT.9.1.4</b> Gerçek sayıların işlem özelliklerini cebirsel olarak ifade etmede analojik akıl yürütebilme. Bu haftaki kısmı: önerme kavramı, sözel ↔ sembolik dil, bağlaçlar (ve, veya, ya da, ise, ancak ve ancak), niceleyiciler (her, bazı), önermenin değili; işlem özellikleri, özdeşlikler ve a · b = 0 çıkarımı üzerine önermeler.</p>
    <p><b>MAT.9.1.2</b> Gerçek sayı aralıklarının gösteriminde ve aralıklarla ilgili işlemlerde küme sembol ve işlemlerinden yararlanabilme. Bu haftaki kısmı: küme temelleri (eleman olma, eleman sayısı, listeleme ve ortak özellik yöntemi, alt küme, boş küme, birleşim, kesişim, fark, tümleme), evrensel küme ℝ, aralığın mutlak değerle gösterimi.</p>
    <p style="font-size:15px;color:var(--ink2)">Sınırlar: küme konusu formel tanımlara girmeden, kullanacağımız kadar işlenir. Aralığın mutlak değerle gösterimini yalnız okuyup yazacağız; mutlak değerli denklem ve eşitsizlik <b>çözmek</b> 11. haftanın konusu. "Fen lisesi derinliği (program dışı)" etiketli kutular programın dışındadır ve testte sorulmaz.</p></div>
  <div class="box def"><div class="t">Bu haftanın hedefleri</div>Bir kümeyi listeleme ve ortak özellik yöntemiyle yazmak, ∈ / ∉ ve s(A) kullanmak · alt küme, boş küme, evrensel küme kavramlarını ayırt etmek · birleşim, kesişim, fark ve tümleme işlemlerini Venn şemasında ve aralıklarda yapmak · bir aralığı |x − a| &lt; r biçiminde "a'ya uzaklık" olarak okumak ve yazmak · önermeyi tanımak, sözel ve sembolik dil arasında çeviri yapmak · değil, ve, veya, ya da, ise, ancak ve ancak bağlaçlarıyla kurulan önermelerin doğruluk değerini bulmak · her ve bazı niceleyicilerini kullanmak, aksine örnekle çürütmek · "ve", "veya", "her", "bazı" içeren önermelerin değilini yazmak · sayı kümeleri ve işlem özellikleri üzerine kurulan önermeleri değerlendirmek, analojiyle yeni özellikler önermek ve sınamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan (H8): "ve" kesişim, "veya" birleşim</b><p>"x &gt; 2 ve x ≤ 6" sisteminin çözüm kümesi (2, ∞) ∩ (−∞, 6] = (2, 6]; "x &lt; −1 veya x ≥ 3" sisteminin çözüm kümesi (−∞, −1) ∪ [3, ∞). Bu hafta bu eşleşmenin bir rastlantı olmadığını göreceğiz: "ve" bağlacı kesişime, "veya" birleşime, "değil" de tümlemeye karşılık gelir.</p></div>
    <div class="card"><b>2 hafta önce (H7): mutlak değer bir uzaklıktır</b><p>|x − a|, sayı doğrusunda x ile a arasındaki uzaklıktır: |5 − 2| = 3 ve |−1 − 2| = 3. Yani 2'ye uzaklığı 3 olan iki sayı var: −1 ve 5. Bu hafta "2'ye uzaklığı 3'ten <b>küçük</b> sayıları" toplayacağız: bu bir aralıktır, (−1, 5).</p></div>
    <div class="card"><b>6 hafta önce (H3): sayı kümeleri ve karşı örnek</b><p>ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ; irrasyonel sayılar ℚ′ = ℝ − ℚ. ℕ çıkarmaya göre kapalı değildir: 2 − 5 = −3 ∉ ℕ. Tek bir karşı örnek bir genellemeyi çürütür. Bu hafta ⊂, ∈ ve ′ sembollerini adlandırıyoruz; "karşı örnek" ile "aksine örnek" aynı şeydir.</p></div>
    <div class="card"><b>5 hafta önce (H4): özdeşlik "her", denklem "bazı"</b><p>(a + b)² = a² + 2ab + b² her a, b için doğrudur: bir özdeşlik. (a + b)² = a² + b² ise a = b = 1 için 4 ≠ 2 olduğundan özdeşlik değildir; yalnız bazı değerlerde (a = 0 ya da b = 0) doğrudur. Bu hafta bu farkı "her" (∀) ve "bazı" (∃) niceleyicileriyle yazacağız.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Küme, eleman ve eleman sayısı</h3>
  <p>Belirli nesnelerden oluşan bir topluluğa <b>küme</b>, bu nesnelerin her birine kümenin <b>elemanı</b> denir. "Belirli" sözcüğü önemlidir: bir nesnenin kümeye ait olup olmadığı kesin söylenebilmelidir. "10'dan küçük asal sayılar" bir kümedir; "güzel sayılar" bir küme değildir, çünkü kimin hangi sayıya güzel diyeceği belli değildir. Kümeler genellikle büyük harfle gösterilir.</p>
  <div class="box def"><b>Bilgi:</b> a, A kümesinin elemanıysa <b>a ∈ A</b> ("a, A'nın elemanıdır"), değilse <b>a ∉ A</b> yazılır. Sonlu bir A kümesinin eleman sayısı <b>s(A)</b> ile gösterilir. Hiç elemanı olmayan kümeye <b>boş küme</b> denir: ∅ ya da { }; s(∅) = 0.</div>
  <table>
    <tr><th>Yöntem</th><th>Örnek</th><th>Not</th></tr>
    <tr><td>Listeleme</td><td>A = {2, 3, 5, 7}</td><td>Elemanlar virgülle ayrılır. Sıra ve tekrar önemsizdir: {2, 3} = {3, 2}.</td></tr>
    <tr><td>Ortak özellik</td><td>A = {x : x asal sayı ve x &lt; 10}</td><td>"x öyle ki ..." diye okunur. İki nokta yerine dik çizgi de kullanılır.</td></tr>
    <tr><td>Venn şeması</td><td>kapalı bir eğrinin içinde noktalar</td><td>İşlemleri görmek için (3.3).</td></tr>
  </table>
  <ul>
    <li>A = {x : x ∈ ℕ ve x &lt; 5} = {0, 1, 2, 3, 4}, s(A) = 5. (ℕ'de 0 vardır, H3.)</li>
    <li>B = {x : x ∈ ℤ ve x² = 4} = {−2, 2}, s(B) = 2. 2 ∈ B, 4 ∉ B.</li>
    <li>C = {x : x ∈ ℕ ve x + 3 = 1} = ∅: bu özelliği sağlayan doğal sayı yok, s(C) = 0.</li>
    <li>[−1, 3) = {x : x ∈ ℝ ve −1 ≤ x &lt; 3}: sonsuz çok elemanı var, s yazılmaz. Ama içindeki tam sayılar {−1, 0, 1, 2}: dört tane.</li>
  </ul>
  <div class="box warn"><div class="t">Tuzak: ∅, {0} ve {∅} aynı değil</div>∅ hiç elemanı olmayan kümedir, s(∅) = 0. {0} kümesinin bir elemanı vardır, o da 0 sayısıdır: s({0}) = 1. {∅} kümesinin de bir elemanı vardır: boş kümenin kendisi. Boş bir kutu ile içinde boş bir kutu bulunan kutu aynı şey değildir.</div>

  <h3>3.2 Alt küme ve eşit kümeler</h3>
  <div class="box def"><b>Bilgi:</b> A'nın her elemanı B'nin de elemanıysa A, B'nin <b>alt kümesidir</b>: <b>A ⊂ B</b>. Değilse A ⊄ B yazılır. A ⊂ B ve B ⊂ A ise iki küme <b>eşittir</b>: A = B. Her küme kendisinin alt kümesidir (A ⊂ A); boş küme her kümenin alt kümesidir (∅ ⊂ A).</div>
  <ul>
    <li>{2, 4} ⊂ {1, 2, 3, 4}; ama {2, 5} ⊄ {1, 2, 3, 4}, çünkü 5 ∉ {1, 2, 3, 4}.</li>
    <li>ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ (H3). ℚ ⊄ ℤ: 1/2 ∈ ℚ ama 1/2 ∉ ℤ.</li>
    <li>[0, 2] ⊂ [−1, 3) ve (−1, 3) ⊂ [−1, 3]. Ama [−1, 3] ⊄ (−1, 3): −1 soldakinde var, sağdakinde yok.</li>
  </ul>
  <p>Boş kümenin her kümenin alt kümesi olması garip görünebilir. ∅ ⊄ A demek için ∅'de olup A'da olmayan bir eleman göstermek gerekirdi; ∅'nin hiç elemanı yok, böyle bir eleman bulunamaz.</p>
  <div class="box warn"><div class="t">Tuzak: ∈ ile ⊂ karışması</div>∈ bir elemanı kümeye, ⊂ bir kümeyi kümeye bağlar. 2 ∈ {1, 2, 3} doğru; {2} ⊂ {1, 2, 3} doğru. Ama "2 ⊂ {1, 2, 3}" anlamsızdır (2 bir küme değil) ve {2} ∈ {1, 2, 3} yanlıştır ({1, 2, 3}'ün elemanları sayılardır, kümeler değil).</div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>{a, b, c} kümesinin alt kümelerini sayalım: ∅, {a}, {b}, {c}, {a, b}, {a, c}, {b, c}, {a, b, c}. Sekiz tane. Bir alt küme kurarken her eleman için iki seçenek var: "al" ya da "alma". Üç eleman için 2 · 2 · 2 = 8 seçenek. Genel olarak n elemanlı bir kümenin 2<sup>n</sup> alt kümesi vardır. Bu formül 9. sınıf programında yer almıyor; testte sorulmaz.</div>

  <h3>3.3 Evrensel küme ve küme işlemleri</h3>
  <div class="box def"><b>Bilgi:</b> Bir problemde söz konusu olan bütün elemanları içeren kümeye <b>evrensel küme</b> denir ve E ile gösterilir. Sayı doğrusunda çalışırken evrensel küme gerçek sayılar kümesi <b>ℝ</b>'dir.</div>
  <table>
    <tr><th>İşlem</th><th>Sembol</th><th>Elemanları</th><th>Bağlaç</th></tr>
    <tr><td>Birleşim</td><td>A ∪ B</td><td>A'da veya B'de olanlar (ikisinde birden olanlar dahil)</td><td>veya</td></tr>
    <tr><td>Kesişim</td><td>A ∩ B</td><td>hem A'da hem B'de olanlar</td><td>ve</td></tr>
    <tr><td>Fark</td><td>A \ B</td><td>A'da olup B'de olmayanlar</td><td>ve ... değil</td></tr>
    <tr><td>Tümleme</td><td>A′</td><td>E'de olup A'da olmayanlar: A′ = E \ A</td><td>değil</td></tr>
  </table>
  <p>Fark için A − B yazımı da kullanılır; 2. haftada böyle yazdık. 3. haftadaki ℚ′ = ℝ − ℚ, aslında ℚ'nun ℝ'ye göre tümleyeniydi. Bu hafta aralıklarda eksi işaretiyle karışmasın diye A \ B yazacağız.</p>
  '''+VFIGS+r'''
  <p><b>Örnek.</b> E = {1, 2, …, 10}, A = {x : x çift} = {2, 4, 6, 8, 10}, B = {x : x, 3'ün katı} = {3, 6, 9}.</p>
  <ul>
    <li>A ∪ B = {2, 3, 4, 6, 8, 9, 10} · A ∩ B = {6}</li>
    <li>A \ B = {2, 4, 8, 10} · B \ A = {3, 9}</li>
    <li>A′ = {1, 3, 5, 7, 9} · (A ∪ B)′ = {1, 5, 7}</li>
  </ul>
  <div class="formula"><div class="m">s(A ∪ B) = s(A) + s(B) − s(A ∩ B) = 5 + 3 − 1 = 7</div><div class="why">6 hem A'da hem B'de olduğu için s(A) + s(B) toplamında iki kez sayıldı; bir kez çıkarılır. A ∩ B = ∅ ise (kümeler <b>ayrık</b> ise) s(A ∪ B) = s(A) + s(B) olur.</div></div>
  <div class="box warn"><div class="t">Tuzak: fark ve tümleme</div>Fark değişmeli değildir: A \ B = {2, 4, 8, 10} ama B \ A = {3, 9}. Tümleme evrensel kümeye bağlıdır: E = {1, …, 10} iken A′ = {1, 3, 5, 7, 9}; E = ℕ olsaydı A′, 0 ile bütün tek doğal sayılardan oluşan sonsuz bir küme olurdu.</div>
  <div class="sim">
    <h3>Venn şeması: bölgeleri seç, kümeyi adlandır</h3>
    <div class="hint">E = {1, 2, …, 20}. Menülerden A ve B kümelerini seç; sayılar ait oldukları bölgeye yerleşir. Bir işlem seçince ilgili bölgeler taranır; bir bölgeye dokunarak (ya da alttaki bölge düğmeleriyle) kendin de seçebilirsin. Okuma kutusu seçtiğin bölgedeki elemanları, eleman sayısını ve bu bölgenin hangi ifadelerle yazılabildiğini gösterir. Sonra "Görev ver" düğmesine bas: istenen kümeyi bölgeleri seçerek kur.</div>
    <div class="ctrl"><label>A <select id="vnA"></select></label><label>B <select id="vnB"></select></label></div>
    <div class="ctrl"><label>İşlem <select id="vnOp"></select></label><button id="vnTask">Görev ver</button></div>
    <div class="ctrl"><button id="vnR1" class="alt">yalnız A</button><button id="vnR2" class="alt">ortak</button><button id="vnR3" class="alt">yalnız B</button><button id="vnR0" class="alt">dışarısı</button></div>
    <div class="svgwrap"><svg id="vnSvg" viewBox="0 0 400 300" role="img" aria-label="E içinde A ve B kümelerinin Venn şeması"></svg></div>
    <div class="readout" id="vnOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Her küme işleminin Venn şemasında bir bölge seçimi olduğunu. İki küme evrensel kümeyi dört bölgeye ayırır (yalnız A, ortak, yalnız B, dışarısı); bu bölgelerden seçilerek 16 farklı küme kurulabilir. Aynı bölgeyi farklı ifadeler verebilir: (A ∪ B)′ ile A′ ∩ B′ aynı bölgedir, (A ∩ B)′ ile A′ ∪ B′ de. A ∪ B seçildiğinde s(A ∪ B) = s(A) + s(B) − s(A ∩ B) eşitliği her A, B seçimi için yeniden sınanır. Modelin sınırı: Venn şeması sonlu bir evrensel kümede elemanları tek tek gösterebilir; evrensel küme ℝ olduğunda aynı işlemleri sayı doğrusunda yaparız (3.4).</div>

  <h3>3.4 Aralıklar birer kümedir</h3>
  <div class="box def"><b>Bilgi:</b> Aralıklar, evrensel kümesi ℝ olan kümelerdir: [a, b] = {x ∈ ℝ : a ≤ x ≤ b}, (a, ∞) = {x ∈ ℝ : x &gt; a}. Bu yüzden aralıklarla bütün küme işlemleri yapılabilir; tümleme ℝ'ye göre alınır.</div>
  <p>A = [−1, 3) ve B = (1, 5] olsun.</p>
  <ol class="steps">
    <li>A ∩ B = <b>(1, 3)</b>.<div class="why">Hem A'da hem B'de olanlar: 1 B'de yok, 3 A'da yok; iki uç da açık.</div></li>
    <li>A ∪ B = <b>[−1, 5]</b>.<div class="why">İki aralık üst üste bindiği için birleşim tek parça: en sol uç −1 (A'da var), en sağ uç 5 (B'de var).</div></li>
    <li>A \ B = <b>[−1, 1]</b> ve B \ A = <b>[3, 5]</b>.<div class="why">1 B'de olmadığı için A'dan çıkarılmaz: B'de açık olan uç farkta kapalı olur. Aynı nedenle 3, B \ A'da kalır.</div></li>
    <li>A′ = <b>(−∞, −1) ∪ [3, ∞)</b>.<div class="why">ℝ'de olup A'da olmayanlar iki parçadır. −1 A'daydı, tümleyende yok; 3 A'da yoktu, tümleyende var. ∞'un yanında her zaman yuvarlak ayraç.</div></li>
  </ol>
  '''+FIG_AC+r'''
  <table>
    <tr><th>Küme dili</th><th>Eşdeğer cümle</th></tr>
    <tr><td>x ∈ A ∩ B</td><td>x ∈ A <b>ve</b> x ∈ B</td></tr>
    <tr><td>x ∈ A ∪ B</td><td>x ∈ A <b>veya</b> x ∈ B</td></tr>
    <tr><td>x ∈ A′</td><td>x ∉ A (x ∈ A <b>değil</b>)</td></tr>
    <tr><td>x ∈ A \ B</td><td>x ∈ A <b>ve</b> x ∉ B</td></tr>
    <tr><td>A ⊂ B</td><td>her x için: x ∈ A <b>ise</b> x ∈ B</td></tr>
  </table>
  <p>Aralıkların içindeki tam sayılar da bir kümedir: A ∩ ℤ = [−1, 3) ∩ ℤ = {−1, 0, 1, 2}, s(A ∩ ℤ) = 4.</p>
  <div class="box warn"><div class="t">Tuzak: tümlemede ve farkta uçlar</div>Tümleme ve farkta, çıkarılan kümenin uçları ters döner: kapalı uç açılır, açık uç kapanır. [−1, 3)′ = (−∞, −1) ∪ [3, ∞) yazılır; (−∞, −1] ∪ (3, ∞) yazmak hem −1'i iki kez saymak hem 3'ü kaybetmektir. Kontrol: uç noktaların her biri ya A'da ya A′'de olmalı, ikisinde birden ya da hiçbirinde değil.</div>

  <h3>3.5 Aralığın mutlak değerle gösterimi</h3>
  <div class="box def"><b>Bilgi:</b> |x − a|, sayı doğrusunda x ile a arasındaki uzaklıktır (H7). Bu yüzden r &gt; 0 için "a'ya uzaklığı r'den küçük sayılar" a'yı merkez alan, uzunluğu 2r olan bir aralıktır: <b>{x ∈ ℝ : |x − a| &lt; r} = (a − r, a + r)</b>.</div>
  <table>
    <tr><th>Mutlak değerle</th><th>Sözel</th><th>Aralıkla</th></tr>
    <tr><td>|x − a| &lt; r</td><td>a'ya uzaklığı r'den küçük</td><td>(a − r, a + r)</td></tr>
    <tr><td>|x − a| ≤ r</td><td>a'ya uzaklığı en çok r</td><td>[a − r, a + r]</td></tr>
    <tr><td>|x − a| &gt; r</td><td>a'ya uzaklığı r'den büyük</td><td>(−∞, a − r) ∪ (a + r, ∞)</td></tr>
    <tr><td>|x − a| ≥ r</td><td>a'ya uzaklığı en az r</td><td>(−∞, a − r] ∪ [a + r, ∞)</td></tr>
  </table>
  <p><b>Örnek 1.</b> {x ∈ ℝ : |x − 3| &lt; 1}: 3'e uzaklığı 1'den küçük sayılar. 3'ten 1 birim sola 2'ye, 1 birim sağa 4'e gideriz; 2'nin ve 4'ün uzaklığı tam 1 olduğu için uçlar dahil değil: <b>(2, 4)</b>. Kontrol: 3,5'in uzaklığı 0,5 &lt; 1, kümede; 4,2'nin uzaklığı 1,2, kümede değil.</p>
  '''+FIG_ABS+r'''
  <p><b>Örnek 2.</b> {x ∈ ℝ : |x + 2| ≤ 3}: x + 2 = x − (−2) olduğundan bu, −2'ye uzaklığı en çok 3 olan sayılardır: <b>[−5, 1]</b>.</p>
  <p><b>Tersine.</b> Bir aralığın merkezi uçlarının ortası, "yarıçapı" uzunluğunun yarısıdır.</p>
  <div class="formula"><div class="m">[−1, 7] → merkez '''+FR('−1 + 7','2')+r''' = 3, yarıçap '''+FR('7 − (−1)','2')+r''' = 4 → |x − 3| ≤ 4</div><div class="why">Her iki uç da 3'e tam 4 birim uzaklıkta; köşeli parantez uçları kapsadığı için ≤ kullanılır. Aynı merkez ve yarıçapla (−1, 7) açık aralığı |x − 3| &lt; 4 olurdu.</div></div>
  <p>|x − a| &gt; r kümesi, |x − a| ≤ r kümesinin tümleyenidir: a'dan uzak sayılar iki yandadır. Örneğin {x : |x − 3| &gt; 1} = (−∞, 2) ∪ (4, ∞) = [2, 4]′.</p>
  <div class="box warn"><div class="t">Bu hafta çözmüyoruz, okuyoruz</div>|x − 3| &lt; 1 gibi ifadeleri yalnız "uzaklık" diye okuyup aralığa çeviriyoruz (ya da bir aralığı bu biçimde yazıyoruz). İçinde 2x − 5 gibi daha karmaşık ifadeler bulunan mutlak değerli denklem ve eşitsizlikleri cebirle çözmek 11. haftanın konusu. İki sık hata: |x + 2|'de merkezi +2 almak (merkez −2'dir) ve |x − a| &gt; r'yi tek bir aralık sanmak.</div>
  <div class="sim">
    <h3>Uzaklıkla aralık: merkez, yarıçap ve sınama noktası</h3>
    <div class="hint">a kaydırıcısı merkezi (sarı üçgen), r kaydırıcısı yarıçapı belirler; ilişkiyi menüden seç. Sayı doğrusunda kümenin tamamı gölgelenir ve aralık gösterimi okuma kutusunda yazılır. x kaydırıcısıyla bir sınama noktası gezdir: noktanın merkeze uzaklığı üstte görünür, nokta kümedeyse yeşil, değilse kırmızı olur. Sonra görev menüsünden bir aralık seç ve a, r ve ilişkiyi ayarlayarak o aralığı mutlak değerle yaz.</div>
    <div class="ctrl"><label>a <input type="range" id="udA" min="-6" max="6" step="0.5" value="3"><output id="udAo">3</output></label><label>r <input type="range" id="udR" min="0.5" max="5" step="0.5" value="1"><output id="udRo">1</output></label><label>ilişki <select id="udRel"><option value="&lt;" selected>&lt;</option><option value="≤">≤</option><option value="&gt;">&gt;</option><option value="≥">≥</option></select></label></div>
    <div class="ctrl"><label>sınama noktası x <input type="range" id="udX" min="-10" max="10" step="0.5" value="3.5"><output id="udXo">3,5</output></label></div>
    <div class="ctrl"><label>Görev <select id="udTask"><option value="0">Serbest keşif</option><option value="1">(−3, 7)</option><option value="2">[−5, 1]</option><option value="3">(−∞, 0) ∪ (4, ∞)</option><option value="4">(−∞, −4] ∪ [2, ∞)</option><option value="5">(0,5; 2,5)</option></select></label></div>
    <div class="svgwrap"><svg id="udSvg" viewBox="0 0 400 160" role="img" aria-label="Sayı doğrusunda merkez, yarıçap ve küme"></svg></div>
    <div class="readout" id="udOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>|x − a| ifadesinin bir uzaklık olduğunu ve "a'ya uzaklığı r'den küçük" koşulunun a merkezli, 2r uzunluğunda bir aralık verdiğini. &lt; ile ≤ arasındaki fark yalnız iki uç noktadadır (uzaklığı tam r olan noktalar). &gt; ve ≥ seçildiğinde küme iki parçaya ayrılır: bu, orta aralığın ℝ'ye göre tümleyenidir. Görevlerde ters yönü çalışırsın: verilen bir aralığın merkezi uçların ortası, yarıçapı uzunluğun yarısıdır. Sınama noktası, bir sayının kümede olup olmadığına "uzaklığını ölç ve r ile karşılaştır" diye karar verebileceğini gösterir.</div>

  <h3>3.6 Önerme</h3>
  <div class="box def"><b>Bilgi:</b> Doğru ya da yanlış olduğu kesin olarak söylenebilen ifadeye <b>önerme</b> denir. Önermeler p, q, r gibi küçük harflerle gösterilir. Bir önerme doğruysa doğruluk değeri <b>D</b> (1), yanlışsa <b>Y</b> (0) yazılır.</div>
  <table>
    <tr><th>İfade</th><th>Önerme mi?</th><th>Doğruluk değeri</th></tr>
    <tr><td>7 bir asal sayıdır.</td><td>evet</td><td>D</td></tr>
    <tr><td>√2 ∈ ℚ</td><td>evet</td><td>Y (√2 irrasyoneldir, H3)</td></tr>
    <tr><td>[0, 1] ⊂ (−1, 2)</td><td>evet</td><td>D</td></tr>
    <tr><td>2 + 3 = 6</td><td>evet</td><td>Y (yanlış olması önerme olmasına engel değil)</td></tr>
    <tr><td>x + 3 = 5</td><td>x bilinmedikçe hayır</td><td>x = 2 için D, x = 4 için Y</td></tr>
    <tr><td>Bu soru zor mu?</td><td>hayır (soru)</td><td>—</td></tr>
    <tr><td>Matematik en güzel derstir.</td><td>hayır (kişiye göre değişir)</td><td>—</td></tr>
    <tr><td>Bisikletini kilitle.</td><td>hayır (emir)</td><td>—</td></tr>
  </table>
  <p>x + 3 = 5 gibi değişken içeren ifadeler, x'e bir değer verildiğinde önerme olur (bazı kitaplarda bunlara açık önerme denir). 3.9'daki niceleyiciler de böyle ifadeleri önermeye çevirir. <b>Sözel ↔ sembolik:</b> "x, 2'den büyük bir gerçek sayıdır" ↔ "x ∈ ℝ ve x &gt; 2" ↔ "x ∈ (2, ∞)".</p>

  <h3>3.7 Değil</h3>
  <div class="box def"><b>Bilgi:</b> p önermesinin <b>değili</b> p′ ile gösterilir (¬p yazımı da kullanılır). p doğruysa p′ yanlış, p yanlışsa p′ doğrudur.</div>
  <ul>
    <li>p: "5 &gt; 3" (D) → p′: "5 ≤ 3" (Y).</li>
    <li>q: "√2 ∈ ℚ" (Y) → q′: "√2 ∉ ℚ" (D).</li>
    <li>r: "x ∈ [−1, 3)" → r′: "x ∉ [−1, 3)", yani "x ∈ (−∞, −1) ∪ [3, ∞)". Değil, tümlemeye karşılık gelir.</li>
  </ul>
  <div class="box warn"><div class="t">Tuzak: "&gt;"nin değili "&lt;" değildir</div>"x &gt; 5"in değili "x ≤ 5"tir. "x &lt; 5" yazarsan x = 5 durumu iki önermede de yanlış olur; oysa bir önerme ile değilinin doğruluk değerleri her x için zıt olmalıdır. Aynı şekilde "x ≥ 5"in değili "x &lt; 5"tir.</div>

  <h3>3.8 Bağlaçlar: ve, veya, ya da, ise, ancak ve ancak</h3>
  <table>
    <tr><th>Bağlaç</th><th>Sembol</th><th>Ne zaman doğru?</th><th>Küme karşılığı</th></tr>
    <tr><td>p ve q</td><td>p ∧ q</td><td>ikisi de doğruysa</td><td>kesişim (∩)</td></tr>
    <tr><td>p veya q</td><td>p ∨ q</td><td>en az biri doğruysa (ikisi birden de olabilir)</td><td>birleşim (∪)</td></tr>
    <tr><td>p ya da q</td><td>p ⊻ q</td><td>biri ve yalnız biri doğruysa</td><td>(A \ B) ∪ (B \ A)</td></tr>
    <tr><td>p ise q</td><td>p ⇒ q</td><td>p doğru, q yanlış olduğu tek durum dışında hep</td><td>A ⊂ B (her x için)</td></tr>
    <tr><td>p ancak ve ancak q</td><td>p ⇔ q</td><td>ikisinin doğruluk değeri aynıysa</td><td>A = B (her x için)</td></tr>
  </table>
  <table>
    <tr><th>p</th><th>q</th><th>p ∧ q</th><th>p ∨ q</th><th>p ⊻ q</th><th>p ⇒ q</th><th>p ⇔ q</th></tr>
    <tr><td>D</td><td>D</td><td>D</td><td>D</td><td>Y</td><td>D</td><td>D</td></tr>
    <tr><td>D</td><td>Y</td><td>Y</td><td>D</td><td>D</td><td>Y</td><td>Y</td></tr>
    <tr><td>Y</td><td>D</td><td>Y</td><td>D</td><td>D</td><td>D</td><td>Y</td></tr>
    <tr><td>Y</td><td>Y</td><td>Y</td><td>Y</td><td>Y</td><td>D</td><td>D</td></tr>
  </table>
  <p><b>"ise" bir sözdür.</b> "Yağmur yağarsa tur iptal edilir" sözü yalnız yağmur yağıp tur yapılırsa bozulur. Yağmur yağmazsa söz bir şey vaat etmemiştir: tur yapılsa da iptal edilse de söz tutulmuş sayılır. Sayılarla: "x &gt; 3 ise x &gt; 1" her x için doğrudur. x = 5'te D ⇒ D, x = 2'de Y ⇒ D, x = 0'da Y ⇒ Y; D ⇒ Y durumu hiç oluşmaz, çünkü (3, ∞) ⊂ (1, ∞). Yönü çevirince durum değişir: "x &gt; 1 ise x &gt; 3" yanlıştır, x = 2 için D ⇒ Y.</p>
  <p><b>"ancak ve ancak" iki yönlü bir sözdür.</b> "x² = 9 ⇔ x = 3" yanlıştır: x = −3 için sol taraf D, sağ taraf Y. "x² = 9 ⇔ (x = 3 veya x = −3)" doğrudur. "Bir tam sayı çifttir ⇔ son basamağı 0, 2, 4, 6 ya da 8'dir" de doğrudur.</p>
  <p><b>"veya" ile "ya da".</b> "Bir tam sayı ya tektir ya da çifttir": biri ve yalnız biri. "x ≤ 2 veya x ≥ 2" her x için doğrudur; x = 2'de iki parça birden doğrudur. Aynı cümle "ya da" ile kurulsaydı x = 2'de yanlış olurdu.</p>
  <div class="box warn"><div class="t">Tuzak: günlük dildeki "veya"</div>Günlük dilde "veya" çoğu zaman "ya da" anlamında kullanılır: "Çay veya kahve?" sorusuna "ikisi de" denmez. Matematikte "veya" kapsayıcıdır: iki parça birden doğruysa bileşik önerme de doğrudur. Biri ve yalnız biri kastediliyorsa "ya da" kullanılır.</div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>p ⇒ q önermesinden üç yeni önerme türetilir: q ⇒ p (karşıtı), p′ ⇒ q′ (tersi), q′ ⇒ p′ (karşıt tersi). Dört satırlık doğruluk tablosu çizilirse p ⇒ q ile q′ ⇒ p′ sütunlarının her satırda aynı olduğu, karşıt ve tersin ise farklı olabildiği görülür; ayrıca p ⇒ q ≡ p′ ∨ q. Örnek: "x &gt; 3 ise x &gt; 1" doğru; karşıt tersi "x ≤ 1 ise x ≤ 3" de doğru; karşıtı "x &gt; 1 ise x &gt; 3" yanlış. Bu adlar ve denklikler 9. sınıf programında geçmiyor; testte sorulmaz.</div>
  <div class="sim">
    <h3>Önerme değerlendirici: x'i seç, doğruluk değerlerini gör</h3>
    <div class="hint">p ve q için birer açık önerme seç; x kaydırıcısıyla bir tam sayı seç. Okuma kutusunda p, q ve onlarla kurulan bütün bileşik önermelerin doğruluk değerleri D/Y olarak görünür. Alttaki şerit, seçtiğin bileşik önermeyi x = −5'ten 12'ye kadar her tam sayıda değerlendirir; bir hücreye dokunarak x'i değiştirebilirsin. p ⇒ q'nun yanlış olduğu hücreleri bul: o hücrelerde p ve q ne?</div>
    <div class="ctrl"><label>p <select id="odP"></select></label><label>q <select id="odQ"></select></label></div>
    <div class="ctrl"><label>x <input type="range" id="odX" min="-5" max="12" step="1" value="3"><output id="odXo">3</output></label><label>şerit <select id="odC"></select></label></div>
    <div class="readout" id="odOut" style="display:block"></div>
    <div class="svgwrap"><svg id="odSvg" viewBox="0 0 400 82" role="img" aria-label="Bileşik önermenin −5 ile 12 arasındaki tam sayılarda doğruluk değerleri"></svg></div>
    <div class="readout" id="odOut2" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bileşik bir önermenin doğruluk değerinin yalnız parçalarının doğruluk değerlerine bağlı olduğunu: aynı (p, q) değer çifti hangi x'ten gelirse gelsin p ∧ q, p ∨ q, p ⇒ q aynı sonucu verir. Şerit bir önermenin <b>doğruluk kümesini</b> gösterir ve küme işlemleriyle bağı kurar: p ∧ q'nun doğruluk kümesi P ∩ Q, p ∨ q'nunki P ∪ Q, p′'nünki P′'dür. (p ∧ q)′ ile p′ ∨ q′ şeritlerini karşılaştır: her hücrede aynıdır. Şerit aynı zamanda niceleyicilere hazırlıktır: bir hücre bile Y ise "her x için doğru" iddiası çöker; bir hücre bile D ise "bazı x için doğru" iddiası doğrulanır.</div>

  <h3>3.9 Niceleyiciler: her ve bazı</h3>
  <div class="box def"><b>Bilgi:</b> "Her" (bütün, tüm) niceleyicisi <b>∀</b>, "bazı" (en az bir, vardır) niceleyicisi <b>∃</b> ile gösterilir. ∀x ∈ A, p(x): "A'daki her x için p(x) doğrudur." ∃x ∈ A, p(x): "A'da p(x)'i doğru yapan en az bir x vardır."</div>
  <table>
    <tr><th>Sözel</th><th>Sembolik</th><th>Doğruluk değeri</th></tr>
    <tr><td>Her gerçek sayının karesi negatif değildir.</td><td>∀x ∈ ℝ, x² ≥ 0</td><td>D</td></tr>
    <tr><td>Bazı tam sayılar doğal sayı değildir.</td><td>∃x ∈ ℤ, x ∉ ℕ</td><td>D (örnek: −1)</td></tr>
    <tr><td>Her doğal sayı pozitiftir.</td><td>∀n ∈ ℕ, n &gt; 0</td><td>Y (aksine örnek: 0)</td></tr>
    <tr><td>Karesi 2 olan bir rasyonel sayı vardır.</td><td>∃x ∈ ℚ, x² = 2</td><td>Y (√2 ve −√2 irrasyonel)</td></tr>
    <tr><td>[1, 4]'teki her sayı [0, 5)'tedir.</td><td>∀x ∈ [1, 4], x ∈ [0, 5)</td><td>D ([1, 4] ⊂ [0, 5))</td></tr>
  </table>
  <table>
    <tr><th></th><th>Doğru olduğunu göstermek için</th><th>Yanlış olduğunu göstermek için</th></tr>
    <tr><td><b>Her</b></td><td>genel bir gerekçe (ispat) gerekir; örnekler yetmez</td><td>tek bir aksine örnek yeter</td></tr>
    <tr><td><b>Bazı</b></td><td>tek bir örnek yeter</td><td>her eleman için yanlış olduğu gösterilmelidir</td></tr>
  </table>
  <p><b>İspat örneği.</b> "Her n ∈ ℕ için n(n + 1) çifttir." Ardışık iki doğal sayıdan biri çifttir; çift bir sayıyla çarpım da çifttir. Bu kısa gerekçe, bin tane örnek denemekten daha güçlüdür: bütün n'leri bir anda kapsar.</p>

  <h3>3.10 Önermenin değili: ve, veya, her, bazı</h3>
  <table>
    <tr><th>Önerme</th><th>Değili</th></tr>
    <tr><td>p ∧ q</td><td>p′ ∨ q′ ("ve"nin değili: değillerin "veya"sı)</td></tr>
    <tr><td>p ∨ q</td><td>p′ ∧ q′ ("veya"nın değili: değillerin "ve"si)</td></tr>
    <tr><td>∀x, p(x)</td><td>∃x, p(x)′ ("her"in değili: "bazıları için değil")</td></tr>
    <tr><td>∃x, p(x)</td><td>∀x, p(x)′ ("bazı"nın değili: "hiçbiri için değil")</td></tr>
  </table>
  <ul>
    <li>"x ≥ −1 ve x &lt; 3" → değili "x &lt; −1 veya x ≥ 3". Kümelerle: [−1, 3)′ = (−∞, −1) ∪ [3, ∞) (3.4).</li>
    <li>"Her asal sayı tektir." (Y) → "Tek olmayan bir asal sayı vardır." (D: 2)</li>
    <li>"Bazı gerçek sayıların karesi negatiftir." (Y) → "Hiçbir gerçek sayının karesi negatif değildir." (D)</li>
  </ul>
  <div class="box life"><div class="t">Merak sorusunun cevabı</div>n = 40 için 40² + 40 + 41 = 1600 + 40 + 41 = 1681 = 41 · 41: asal değil. Kırk örnek "her" iddiasını ispatlamamıştı; tek bir aksine örnek onu çürüttü. İddianın değili "Hiçbir n için asal değildir" değil, "<b>Bazı</b> n doğal sayıları için n² + n + 41 asal değildir"dir ve doğrudur. (n = 41 de aksine örnektir: 41² + 41 + 41 = 41 · 43.)</div>
  <div class="box warn"><div class="t">Tuzak: "her"in değili "hiçbir" değildir</div>"Her asal sayı tektir" yanlıştır; ama bu "hiçbir asal sayı tek değildir" demek değildir (3, 5, 7 tek). Doğru değil: "Tek olmayan <b>en az bir</b> asal sayı vardır." Kontrol yöntemi: bir önerme ile değilinin doğruluk değerleri her zaman zıttır. Sen bir değil yazdığında ikisi de doğru ya da ikisi de yanlış çıkıyorsa değili yanlış kurmuşsundur.</div>

  <h3>3.11 Sayı kümeleri ve işlem özellikleri üzerine önermeler</h3>
  <p>3. ve 4. haftada gördüğün özellikler artık birer önermedir. Her birinin doğruluk değeri ya genel bir gerekçeyle ya da bir aksine örnekle belirlenir.</p>
  <table>
    <tr><th>Önerme</th><th>Okunuşu</th><th>Değer</th><th>Gerekçe</th></tr>
    <tr><td>∀a, b ∈ ℝ, a + b = b + a</td><td>toplamada değişme</td><td>D</td><td>H3</td></tr>
    <tr><td>∀a, b ∈ ℝ, a − b = b − a</td><td>çıkarmada değişme</td><td>Y</td><td>a = 5, b = 3: 2 ≠ −2</td></tr>
    <tr><td>∀a, b ∈ ℕ, a − b ∈ ℕ</td><td>ℕ çıkarmaya göre kapalı</td><td>Y</td><td>2 − 5 = −3 ∉ ℕ</td></tr>
    <tr><td>∀a, b ∈ ℤ, a · b ∈ ℤ</td><td>ℤ çarpmaya göre kapalı</td><td>D</td><td>H3</td></tr>
    <tr><td>∀a, b ∈ ℚ′, a · b ∈ ℚ′</td><td>irrasyonellerin çarpımı irrasyonel</td><td>Y</td><td>√2 · √2 = 2</td></tr>
    <tr><td>∀a, b ∈ ℝ, (a + b)² = a² + b²</td><td>—</td><td>Y</td><td>a = b = 1: 4 ≠ 2</td></tr>
    <tr><td>∀a, b ∈ ℝ, a² − b² = (a − b)(a + b)</td><td>iki kare farkı (H4)</td><td>D</td><td>dağılma özelliği</td></tr>
    <tr><td>∀a, b ∈ ℝ, a · b = 0 ⇒ (a = 0 veya b = 0)</td><td>sıfır çarpım</td><td>D</td><td>a ≠ 0 ise iki tarafı a'ya böl: b = 0</td></tr>
    <tr><td>∀a, b ∈ ℝ, a · b = 0 ⇒ (a = 0 ve b = 0)</td><td>—</td><td>Y</td><td>a = 0, b = 7</td></tr>
    <tr><td>∃a ∈ ℝ, a² = a</td><td>karesi kendine eşit bir sayı var</td><td>D</td><td>a = 0 veya a = 1</td></tr>
  </table>
  <p><b>Analojiyle akıl yürütme.</b> Çarpma toplama üzerine dağılır: a(b + c) = ab + ac. Aynı kalıpla "toplama da çarpma üzerine dağılır" diyebilir miyiz: a + b · c = (a + b)(a + c)? a = 1, b = 2, c = 3 için sol taraf 7, sağ taraf 12: analoji burada bozuluyor (ayrıntı Çözümlü örnekler, Fen lisesi 1). Kümelerde ise iki yön de çalışır: A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) ve A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C). Kesişimi çarpmaya, birleşimi toplamaya benzetirsek: ikisinde de değişme ve birleşme özelliği var; ∅ birleşimin etkisiz elemanıdır (A ∪ ∅ = A, a + 0 = a gibi), E kesişiminkidir (A ∩ E = A, a · 1 = a gibi) ve A ∩ ∅ = ∅ (a · 0 = 0 gibi). Ama A ∪ A = A iken a + a = a yalnız a = 0 için doğrudur. Analoji yeni özellikler <b>önerir</b>; her öneri ayrıca sınanmalıdır.</p>

  <h3>3.12 Sık karışan noktalar</h3>
  <div class="grid2">
    <div class="card"><b>2 ⊂ {1, 2, 3} mü?</b><p>Hayır: 2 bir elemandır, 2 ∈ {1, 2, 3}. Alt küme olan {2}'dir: {2} ⊂ {1, 2, 3}.</p></div>
    <div class="card"><b>"x &gt; 5"in değili "x &lt; 5" mi?</b><p>Hayır: x ≤ 5. 5 sayısı da değilin içindedir.</p></div>
    <div class="card"><b>"Her"in değili "hiçbir" mi?</b><p>Hayır: "en az biri için değil". "Her asal tektir"in değili "tek olmayan bir asal vardır".</p></div>
    <div class="card"><b>|x + 2| &lt; 3'te merkez 2 mi?</b><p>Hayır: x + 2 = x − (−2), merkez −2. Küme (−5, 1).</p></div>
    <div class="card"><b>p yanlışsa p ⇒ q yanlış mı?</b><p>Hayır: p yanlışken p ⇒ q her zaman doğrudur. "ise" yalnız D ⇒ Y durumunda yanlıştır.</p></div>
    <div class="card"><b>[−1, 3)′ = (−∞, −1] ∪ (3, ∞) mu?</b><p>Hayır: (−∞, −1) ∪ [3, ∞). Tümlemede uçlar ters döner.</p></div>
  </div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Deprem hazırlığı: apartman anketi</h3>
    <p><b>Durum:</b> Kocaeli'de bir apartmanın yönetimi 40 haneye deprem hazırlığını soruyor. 25 hanede hazır bir deprem çantası, 18 hanede bidonlarda saklanan içme suyu var; 10 hanede ikisi birden var.</p>
    <p><b>Kavramla bağ:</b> E = 40 hane, Ç = çantası olanlar, S = suyu olanlar. "Çantası veya suyu olan" Ç ∪ S, "ikisi de olan" Ç ∩ S, "hiçbiri olmayan" (Ç ∪ S)′, "yalnız biri olan" ise "ya da" ile kurulan küme: (Ç \ S) ∪ (S \ Ç).</p>
    <p><b>Hesap:</b> s(Ç ∪ S) = 25 + 18 − 10 = <b>33</b>; hiçbiri olmayan 40 − 33 = <b>7</b> hane. Yalnız çantası olan 25 − 10 = 15, yalnız suyu olan 18 − 10 = 8; ya çantası ya suyu olan (yalnız biri) 15 + 8 = <b>23</b> hane. Kontrol: 15 + 10 + 8 + 7 = 40 ✓.</p>
    <p><b>Sonuç:</b> Yönetimin önce ulaşması gereken 7 hane var: (Ç ∪ S)′ = Ç′ ∩ S′, yani "çantası yok <b>ve</b> suyu yok". "Çantası veya suyu olan" 33 hane ile "çantası ya da suyu olan" 23 hane arasındaki 10 hane, ikisine birden sahip olanlardır: "veya" onları sayar, "ya da" saymaz.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Telefon: şifre kuralı ve hata mesajı</h3>
    <p><b>Durum:</b> Bir uygulama "Şifre en az 8 karakterden oluşmalı ve en az bir rakam içermeli" diyor. Denenen şifreler: bisiklet, izmit41, korfez2026, kedi.</p>
    <p><b>Kavramla bağ:</b> p: "en az 8 karakter var", q: "en az bir rakam var". Şifrenin kabul koşulu p ∧ q. Reddetme koşulu bunun değilidir: (p ∧ q)′ = p′ ∨ q′, yani "8'den az karakter var <b>veya</b> hiç rakam yok".</p>
    <p><b>Hesap:</b> bisiklet: 8 karakter (p: D), rakam yok (q: Y) → p ∧ q: Y, reddedilir; neden q′. izmit41: 7 karakter (p: Y), rakam var (q: D) → Y, reddedilir; neden p′. korfez2026: 10 karakter, rakam var → D, kabul edilir. kedi: 4 karakter, rakam yok → p′ ve q′ birlikte doğru; iki neden birden.</p>
    <p><b>Sonuç:</b> Tek bir koşulun bozulması şifreyi reddetmeye yeter; bu yüzden hata mesajı "veya" ile yazılmalıdır. "Şifre 8 karakterden kısa ve rakamsız" diye bir hata mesajı yanlış olurdu: izmit41 rakamlıdır ama yine reddedilmiştir. "ve"nin değili, değillerin "veya"sıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Bisiklet parçası: üretim toleransı</h3>
    <p><b>Durum:</b> Kocaeli'deki bir fabrikada üretilen bir bisiklet göbek milinin çapı 10 mm olmalı; bu değerden en fazla 0,05 mm sapmaya izin veriliyor. Kontrolde beş milin çapı ölçülüyor: 9,97; 10,04; 10,06; 9,95; 9,94 mm.</p>
    <p><b>Kavramla bağ:</b> Kabul koşulu "10'a uzaklık en çok 0,05": |d − 10| ≤ 0,05, yani d ∈ [9,95; 10,05]. Ret koşulu bunun tümleyenidir: |d − 10| &gt; 0,05, yani d ∈ (−∞; 9,95) ∪ (10,05; ∞).</p>
    <p><b>Hesap:</b> Uzaklıklar: 9,97 → 0,03 ✓; 10,04 → 0,04 ✓; 10,06 → 0,06 ✗; 9,95 → 0,05 ✓ (sınırda; ≤ olduğu için kabul); 9,94 → 0,06 ✗.</p>
    <p><b>Sonuç:</b> Üç mil kabul, iki mil ret. Teknik çizimlerdeki "10 ± 0,05 mm" yazımı bu aralığın kısa yoludur: merkez 10, yarıçap 0,05. Kalite kontrolde mutlak değer, "hedeften ne kadar saptı?" sorusunun cevabıdır; sapmanın hangi yönde olduğu (kalın ya da ince) kabul kararını değiştirmez.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Bisiklet turu: "ise" ile "ancak ve ancak"</h3>
    <p><b>Durum:</b> İzmit'te bir bisiklet kulübü duyuruyor: "Pazar sabahı yağmur yağarsa sahil turu iptal edilir." Dört farklı pazar: (1) yağmur yağdı, tur iptal edildi; (2) yağmur yağdı, tur yapıldı; (3) yağmur yağmadı, tur yapıldı; (4) yağmur yağmadı, tur fırtına uyarısı nedeniyle iptal edildi.</p>
    <p><b>Kavramla bağ:</b> p: "yağmur yağar", q: "tur iptal edilir". Duyuru bir "ise" önermesidir: p ⇒ q.</p>
    <p><b>Hesap:</b> (1) D ⇒ D: D. (2) D ⇒ Y: <b>Y</b>, duyuru çiğnendi. (3) Y ⇒ Y: D. (4) Y ⇒ D: D; duyuru yağmursuz günler için bir şey vaat etmiyordu.</p>
    <p><b>Sonuç:</b> Duyuru yalnız (2)'de çiğnenir. "Tur iptal edildiyse yağmur yağmıştır" (q ⇒ p) çıkarımı yanlıştır: (4) bunun aksine örneğidir. Kulüp "Tur ancak ve ancak yağmur yağarsa iptal edilir" (p ⇔ q) deseydi, (4) de kuralı bozardı. Günlük dilde "ise" ile "ancak ve ancak" sık karıştırılır; matematikte aralarındaki fark tam olarak bu dördüncü pazardır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Aralık işlemleri ve "değil" dili</h3>
    <div class="hint">A ve B aralıklarının uçlarını kaydırıcılarla, ayraç türlerini menüyle seç; kaydırıcının en solu −∞, en sağı ∞ demektir. Sonra bir işlem seç: üçüncü sayı doğrusunda sonuç gölgelenir. Okuma kutusu her kümeyi hem aralıkla hem eşitsizlik diliyle yazar; tümleme ve fark seçildiğinde uç noktaların nasıl ters döndüğünü izle. (A ∪ B)′ ile A′ ∩ B′'yu, (A ∩ B)′ ile A′ ∪ B′'yu farklı aralıklarla karşılaştır.</div>
    <div class="ctrl"><b style="color:var(--navy2)">A</b><label>sol uç <input type="range" id="aiAl" min="-9" max="9" step="1" value="-1"><output id="aiAlo">−1</output></label><label>sağ uç <input type="range" id="aiAh" min="-9" max="9" step="1" value="3"><output id="aiAho">3</output></label><label><select id="aiAt"><option value="cc">[ ]</option><option value="co" selected>[ )</option><option value="oc">( ]</option><option value="oo">( )</option></select></label></div>
    <div class="ctrl"><b style="color:var(--gold)">B</b><label>sol uç <input type="range" id="aiBl" min="-9" max="9" step="1" value="1"><output id="aiBlo">1</output></label><label>sağ uç <input type="range" id="aiBh" min="-9" max="9" step="1" value="5"><output id="aiBho">5</output></label><label><select id="aiBt"><option value="cc">[ ]</option><option value="co">[ )</option><option value="oc" selected>( ]</option><option value="oo">( )</option></select></label></div>
    <div class="ctrl"><label>İşlem <select id="aiOp"></select></label></div>
    <div class="svgwrap"><svg id="aiSvg" viewBox="0 0 400 250" role="img" aria-label="Üç sayı doğrusunda A, B ve işlemin sonucu"></svg></div>
    <div class="readout" id="aiOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aralıkların, evrensel kümesi ℝ olan kümeler olduğunu ve küme işlemlerinin eşitsizlik bağlaçlarıyla birebir eşleştiğini: kesişim "ve", birleşim "veya", tümleme "değil". Tümleme ve farkta uçlar ters döner (kapalı uç açılır, açık uç kapanır); bir uç ya kümede ya tümleyende olur, ikisinde birden asla. (A ∪ B)′ = A′ ∩ B′ ve (A ∩ B)′ = A′ ∪ B′ eşitlikleri, hangi aralıkları seçersen seç sağlanır: bu, "veya"nın ve "ve"nin değilinin küme diliyle yazılışıdır.</div>
  <div class="sim">
    <h3>Niceleyici avcısı: "her" ve "bazı" önermelerini tara</h3>
    <div class="hint">Bir niceleyici (her / bazı), bir açık önerme ve bir evren seç. "Tara" düğmesi evrenin elemanlarını sırayla dener: "her" önermesinde ilk aksine örnekte, "bazı" önermesinde ilk örnekte durur. "Tümünü göster" bütün elemanları boyar ve doğruluk kümesini yazar. Okuma kutusunda önermenin sembolik yazılışı, sonucu ve değili de var. Merak sorusundaki n² + n + 41 ile başla.</div>
    <div class="ctrl"><label>Niceleyici <select id="nqQ"><option value="her">her (∀)</option><option value="bazi">bazı (∃)</option></select></label><label>Evren <select id="nqE"></select></label></div>
    <div class="ctrl"><label>Önerme <select id="nqP" style="max-width:300px"></select></label></div>
    <div class="ctrl"><button id="nqRun">Tara</button><button id="nqAll" class="alt">Tümünü göster</button><button id="nqClr" class="alt">Temizle</button></div>
    <div class="svgwrap"><svg id="nqSvg" viewBox="0 0 400 128" role="img" aria-label="Evrenin elemanları ve doğruluk değerleri"></svg></div>
    <div class="readout" id="nqOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>"Her" ve "bazı" önermelerinin nasıl doğrulandığını ve çürütüldüğünü: "her" için tek bir aksine örnek yeter, "bazı" için tek bir örnek yeter. Sonlu bir evrende bütün elemanları tek tek denemek bir ispattır; ama "her n ∈ ℕ" gibi sonsuz bir evrende örnekler ne kadar çok olursa olsun ispat yerine geçmez: n² + n + 41 kırk kez asal çıkar, kırk birincide bozulur. Önermenin değili her zaman zıt doğruluk değerini alır ve niceleyiciyi değiştirir: "her"in değili "bazı ... değil", "bazı"nın değili "her ... değil". Evrenin önemli olduğunu da görürsün: "bazı n için n² + 1 tam karedir" önermesi {1, …, 20}'de yanlış, {0, …, 50}'de doğrudur (n = 0).</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Aralık işlemlerinde A = [−1, 3) ve B = (1, 5] iken A \ B'yi bul. Sonra B'nin ayracını [ ] yap: A \ B'nin sağ ucu nasıl değişti? Neden? &nbsp; 2) Niceleyici avcısında "n asal ise n tektir" önermesini {1, …, 20}'de "her" ile tara. Hangi n'de durdu? Bu n'de "n asal" ve "n tek" parçalarının doğruluk değerleri ne? &nbsp; 3) "n(n + 1) çifttir" önermesi üç evrende de aksine örnek vermiyor. Bu, bütün tam sayılar için doğru olduğunu ispatlar mı? 3.9'daki gerekçeyle karşılaştır.</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · E = {1, 2, …, 12}, A = {x : x, 12'nin böleni}, B = {x : x tek} için küme işlemleri</h3>
    <ol class="steps"><li>Listele: A = {1, 2, 3, 4, 6, 12}, s(A) = 6; B = {1, 3, 5, 7, 9, 11}, s(B) = 6.<div class="why">12'yi kalansız bölen sayılar; 1 ve 12 de bölendir. B, E'deki tek sayılardır.</div></li><li>A ∩ B = <b>{1, 3}</b>; A ∪ B = <b>{1, 2, 3, 4, 5, 6, 7, 9, 11, 12}</b>.<div class="why">Kesişim iki listedeki ortak elemanlardır. Birleşimde ortak elemanlar bir kez yazılır: s(A ∪ B) = 6 + 6 − 2 = 10 ✓.</div></li><li>A \ B = <b>{2, 4, 6, 12}</b>; B \ A = <b>{5, 7, 9, 11}</b>.<div class="why">A \ B, A'nın tek olmayan (çift) bölenleridir. İki fark farklıdır: fark işlemi değişmeli değil.</div></li><li>A′ = <b>{5, 7, 8, 9, 10, 11}</b>; (A ∪ B)′ = <b>{8, 10}</b>.<div class="why">Tümleme E'ye göre alınır. Kontrol: s(A) + s(A′) = 6 + 6 = 12 = s(E) ve s(A ∪ B) + s((A ∪ B)′) = 10 + 2 = 12.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · p: "√16 ∈ ℕ", q: "−3 ∈ ℕ", r: "[1, 2] ⊂ (0, 3)" önermeleriyle bileşik önermeler</h3>
    <ol class="steps"><li>p: √16 = 4 ∈ ℕ → <b>D</b>. q: −3 ∉ ℕ → <b>Y</b>. r: [1, 2]'nin her elemanı 0 ile 3 arasında → <b>D</b>.<div class="why">Önce her basit önermenin doğruluk değeri bulunur; bileşik önermenin değeri yalnız bunlara bağlıdır.</div></li><li>p ∧ q: D ve Y → <b>Y</b>; p ∨ q: D veya Y → <b>D</b>.<div class="why">"ve" iki parçanın da doğru olmasını, "veya" en az birinin doğru olmasını ister.</div></li><li>p ⇒ q: D ⇒ Y → <b>Y</b>; q ⇒ r: Y ⇒ D → <b>D</b>.<div class="why">"ise" yalnız D ⇒ Y durumunda yanlıştır. q ⇒ r'de öncül (q) yanlış olduğu için önerme doğrudur.</div></li><li>p ⇔ r: D ⇔ D → <b>D</b>; (p ∧ q)′ → <b>D</b>; p′ ∨ q′: Y ∨ D → <b>D</b>.<div class="why">(p ∧ q)′ ile p′ ∨ q′ aynı değeri verdi: "ve"nin değili, değillerin "veya"sıdır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · A = {x ∈ ℝ : |x − 1| ≤ 3} ve B = (2, 6) için küme işlemleri</h3>
    <ol class="steps"><li>A: 1'e uzaklığı en çok 3 olan sayılar → <b>A = [−2, 4]</b>.<div class="why">Merkez 1, yarıçap 3: 1 − 3 = −2 ve 1 + 3 = 4. ≤ olduğu için uzaklığı tam 3 olan uçlar dahil.</div></li><li>A ∩ B = <b>(2, 4]</b>; A ∪ B = <b>[−2, 6)</b>.<div class="why">Ortak kısım 2'den (B'de yok, açık) 4'e (A'da var, kapalı) kadar. Aralıklar üst üste bindiği için birleşim tek parça.</div></li><li>A \ B = <b>[−2, 2]</b>; B \ A = <b>(4, 6)</b>.<div class="why">2 B'de olmadığı için A'dan çıkarılmaz: B'de açık olan uç farkta kapanır. 4 A'da olduğu için B \ A'dan çıkar: A'da kapalı olan uç farkta açılır.</div></li><li>A′ = <b>(−∞, −2) ∪ (4, ∞)</b> = {x : |x − 1| &gt; 3}; A ∩ ℤ = {−2, −1, 0, 1, 2, 3, 4}, <b>7 eleman</b>.<div class="why">Tümleyen, 1'e uzaklığı 3'ten büyük olan sayılardır: "en çok"un değili "-den büyük". Kapalı aralıkta iki uç da sayılır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · "Her x gerçek sayısı için x² &gt; x" önermesini incele</h3>
    <ol class="steps"><li>Sembolik: <b>∀x ∈ ℝ, x² &gt; x</b>.<div class="why">"Her ... için" ∀ ile yazılır; evren ℝ.</div></li><li>Dene: x = 2 için 4 &gt; 2 doğru; x = 1/2 için 1/4 &gt; 1/2 <b>yanlış</b>. Önerme <b>Y</b>.<div class="why">Tek bir aksine örnek "her" önermesini çürütür. x = 0 ve x = 1 de aksine örnektir (0 &gt; 0 ve 1 &gt; 1 yanlış).</div></li><li>Değili: <b>∃x ∈ ℝ, x² ≤ x</b>; doğruluk değeri <b>D</b> (örnek x = 1/2).<div class="why">"Her"in değili "bazı ... değil"; "&gt;"nin değili "≤". Önerme yanlış olduğu için değili doğru çıkmalıydı ✓.</div></li><li>Evreni daraltınca: ∀x ∈ (1, ∞), x² &gt; x → <b>D</b>.<div class="why">x &gt; 1 eşitsizliğinin iki tarafını pozitif x ile çarp: x · x &gt; 1 · x (H8: pozitif sayıyla çarpmak yönü korur). Bu bir genel gerekçedir; örnek denemek değildir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Analoji: "toplama, çarpma üzerine dağılır mı?"</h3>
    <ol class="steps"><li>Sembolik: ∀a, b, c ∈ ℝ, <b>a + b · c = (a + b)(a + c)</b>.<div class="why">a(b + c) = ab + ac kalıbında + ile · yer değiştirildi: bu bir analojidir, henüz kanıt değil.</div></li><li>Dene: a = 1, b = 2, c = 3: sol 1 + 6 = 7, sağ 3 · 4 = 12. Önerme <b>Y</b>.<div class="why">Bir aksine örnek "her" önermesini çürütür.</div></li><li>Ne zaman eşit? (a + b)(a + c) = a² + ab + ac + bc; eşitlik a² + ab + ac − a = 0, yani <b>a(a + b + c − 1) = 0</b> olur → <b>a = 0 veya a + b + c = 1</b>.<div class="why">bc iki taraftan sadeleşti; kalan ifade a parantezine alındı (çarpanlara ayırma). a · b = 0 çıkarımı: çarpım sıfırsa çarpanlardan en az biri sıfırdır.</div></li><li>Sonuç: "∃a, b, c ∈ ℝ, a + bc = (a + b)(a + c)" <b>D</b> (ör. a = 2, b = −1, c = 0: 2 + 0 = 2 = 1 · 2); "her" ile <b>Y</b>. Kümelerde aynı kalıp her zaman doğru: A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C).<div class="why">Soldaki bir x ya A'dadır (o zaman iki parantezde de vardır) ya da hem B'de hem C'dedir (yine iki parantezde de vardır). Sağdaki bir x A'da değilse hem B'de hem C'de olmak zorundadır. Analoji sayılarda bozuldu, kümelerde çalıştı: her sistemde ayrıca sınanmalı.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · "x ∈ [−1, 5) ise |x − 2| ≤ 3" önermesi ve yönünün çevrilmesi</h3>
    <ol class="steps"><li>|x − 2| ≤ 3: 2'ye uzaklığı en çok 3 → <b>[−1, 5]</b>. p(x): x ∈ [−1, 5), q(x): x ∈ [−1, 5].<div class="why">Mutlak değerli ifade bir aralık olarak okunur; böylece iki önerme iki aralığa dönüşür.</div></li><li>∀x ∈ ℝ, p(x) ⇒ q(x): <b>D</b>.<div class="why">[−1, 5) ⊂ [−1, 5]: A ⊂ B, "her x için x ∈ A ise x ∈ B" demektir. D ⇒ Y durumu, yani A'da olup B'de olmayan bir x, yoktur.</div></li><li>∀x ∈ ℝ, q(x) ⇒ p(x): <b>Y</b>, aksine örnek x = 5.<div class="why">q(5): |5 − 2| = 3 ≤ 3, D. p(5): 5 ∉ [−1, 5), Y. D ⇒ Y. İki küme yalnız 5 noktasında ayrılıyor.</div></li><li>p(x)′: x ∉ [−1, 5) ⇔ <b>x &lt; −1 veya x ≥ 5</b>. "∃x, q(x) ve p(x)′" <b>D</b> (x = 5); bu yüzden "∀x, p(x) ⇔ q(x)" <b>Y</b>.<div class="why">"ve"nin (−1 ≤ x ve x &lt; 5) değili "veya"dır. q ∧ p′'nün doğruluk kümesi [−1, 5] \ [−1, 5) = {5}; boş olmadığı için iki yönlü önerme yanlıştır.</div></li></ol></div>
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
    <div class="card"><b>Küme dili</b>a ∈ A, a ∉ A; s(A) sonlu kümenin eleman sayısı; ∅ boş küme, s(∅) = 0. Listeleme {2, 3, 5, 7} ya da ortak özellik {x : x asal ve x &lt; 10}. A ⊂ B: A'nın her elemanı B'de; ∅ ⊂ A, A ⊂ A.</div>
    <div class="card"><b>İşlemler ↔ bağlaçlar</b>A ∪ B "veya", A ∩ B "ve", A \ B "ve değil", A′ "değil" (E'ye göre). s(A ∪ B) = s(A) + s(B) − s(A ∩ B). (A ∪ B)′ = A′ ∩ B′, (A ∩ B)′ = A′ ∪ B′.</div>
    <div class="card"><b>Aralık = küme</b>Evrensel küme ℝ. Tümlemede ve farkta uçlar ters döner. |x − a| &lt; r ⇔ (a − r, a + r): a'ya uzaklığı r'den küçük. ≤ uçları kapsar; &gt; iki parça verir. Merkez = uçların ortası, yarıçap = uzunluğun yarısı.</div>
    <div class="card"><b>Önerme, bağlaç, niceleyici</b>Önerme: kesin D ya da Y. ∧ ikisi D; ∨ en az biri D; ⊻ yalnız biri D; ⇒ yalnız D ⇒ Y yanlış; ⇔ aynı değer. ∀ için tek aksine örnek çürütür; ∃ için tek örnek doğrular. Değil: ∧ ↔ ∨, ∀ ↔ ∃, &gt; ↔ ≤.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>∈ ile ⊂'yi karıştırmak (2 ∈ A ama {2} ⊂ A); ∅ ile {0}'ı aynı sanmak (s({0}) = 1).</li>
    <li>Tümlemede ve farkta uçları yanlış yazmak: [−1, 3)′ = (−∞, −1) ∪ [3, ∞); B'de açık olan uç A \ B'de kapanır.</li>
    <li>|x + 2| &lt; 3'te merkezi +2 almak (merkez −2); |x − a| &gt; r kümesini tek bir aralık sanmak (iki parçadır).</li>
    <li>"veya"yı "ya da" gibi okumak; p yanlışken p ⇒ q'yu yanlış saymak; p ⇒ q doğru diye q ⇒ p'yi de doğru sanmak.</li>
    <li>Değil yazarken "&gt;"nin değiline "&lt;", "her"in değiline "hiçbir", "ve"nin değiline yine "ve" demek: doğrusu ≤, "bazı ... değil" ve "veya".</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div><b>Hafta 10 · Doğrusal referans fonksiyon ve dönüşümler:</b> f(x) = x referans fonksiyonundan g(x) = a · f(x ± r) ± k dönüşümleriyle bütün doğrusal fonksiyonları elde edeceğiz; bire birlik, işaret tablosu ve bir aralıkta (açık ya da kapalı) en büyük ve en küçük değer sorularını inceleyeceğiz. "Her a &gt; 0 için g artandır" gibi önermeler bu haftanın diliyle yazılır: ∀x₁, x₂ ∈ ℝ, x₁ &lt; x₂ ⇒ g(x₁) &lt; g(x₂); ispatları da "her", "ise" ve 8. haftanın yön kuralına dayanır. Hazırlık: "∀x₁, x₂ ∈ ℝ, x₁ &lt; x₂ ⇒ 2x₁ + 1 &lt; 2x₂ + 1" önermesinin neden doğru olduğunu açıkla; 2 yerine −2 yazınca ne olur? Mutlak değerli denklem ve eşitsizlikleri çözmek 11. haftada. Ara Değerlendirme 2 (AD-2), Tema 2 tamamlanınca H12'den sonra gelecek ve H5–H12'yi kapsayacak.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# ---------------- Aralıklı tekrar ----------------
MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> x ≥ −2 ve x &lt; 3 sisteminin çözüm kümesi hangisidir?","o":["[−2, 3)","(−2, 3]","ℝ","[−2, 3]"],"a":0,"e":"x ≥ −2 → [−2, ∞), x &lt; 3 → (−∞, 3); \"ve\" kesişim alır: [−2, 3). −2 dahil (≥, köşeli), 3 dahil değil (&lt;, yuvarlak). (−2, 3] ayraçları ters yazmaktır; ℝ \"veya\" ile birleşim almaktır; [−2, 3] kesin eşitsizliğin ucunu dahil etmektir. Bu hafta: \"ve\" ile kesişim aynı şeyin iki adıdır."},
 {"s":"<span class='tag'>2 hafta önce</span> Sayı doğrusunda 2'ye uzaklığı 3 birim olan sayılar hangileridir?","o":["−1 ve 5","Yalnız 5","−5 ve 1","−3 ve 3"],"a":0,"e":"2'den 3 birim sağa 5, 3 birim sola −1: |5 − 2| = 3 ve |−1 − 2| = 3. \"Yalnız 5\" sol yöndeki sayıyı unutmaktır; −5 ve 1 merkezi −2 almaktır; −3 ve 3 merkezi 0 almaktır. Bu hafta: 2'ye uzaklığı 3'ten küçük sayılar bu iki sayının arasındadır, (−1, 5)."},
 {"s":"<span class='tag'>Köprü · H3</span> \"İki irrasyonel sayının çarpımı her zaman irrasyoneldir.\" iddiası için aşağıdakilerden hangisi bir karşı (aksine) örnektir?","o":["√2 · √8 = 4","√2 · √3 = √6","π · π = π²","2 · √3 = 2√3"],"a":0,"e":"√2 ve √8 irrasyoneldir ama √2 · √8 = √16 = 4 rasyoneldir: iddia çürür. √6 ve π² irrasyonel olduğu için iddiaya uyar, aksine örnek olamaz. 2 irrasyonel değildir, bu yüzden 2 · √3 iddianın kapsamında bile değil. Bu hafta: \"her\" önermesini tek bir aksine örnek çürütür."}]

# ---------------- Test ----------------
Q9SVG=vennsvg({0,1},'q9',220,'Venn şeması: A ve B kümeleri, taralı bölge')
QUIZ_L=[
 {"s":"E = {1, 2, …, 10}, A = {x : x asal sayı}, B = {x : x tek sayı} olduğuna göre A ∩ B kümesi hangisidir?","o":["{3, 5, 7}","{1, 3, 5, 7}","{2, 3, 5, 7}","{1, 2, 3, 5, 7, 9}"],"a":0,"e":"A = {2, 3, 5, 7}, B = {1, 3, 5, 7, 9}; ikisinde ortak olanlar 3, 5, 7. {1, 3, 5, 7} 1'i asal saymaktır (1 asal değildir); {2, 3, 5, 7} A'nın kendisidir, 2 tek değil; {1, 2, 3, 5, 7, 9} birleşimdir, kesişim değil."},
 {"s":"Aşağıdakilerden hangisi bir önermedir?","o":["√2 bir rasyonel sayıdır.","Matematik en zevkli derstir.","x + 3 = 5","Bu kesri sadeleştirir misin?"],"a":0,"e":"\"√2 bir rasyonel sayıdır\" yanlış bir önermedir: doğruluk değeri kesin olarak Y'dir. Yanlış olması önerme olmasına engel değil. \"En zevkli ders\" kişiye göre değişir; x + 3 = 5 x bilinmeden doğru ya da yanlış değildir; soru cümlesi bir hüküm bildirmez."},
 {"s":"{x ∈ ℝ : |x − 3| &lt; 1} kümesi aşağıdakilerden hangisidir?","o":["(2, 4)","[2, 4]","(−4, −2)","(−∞, 2) ∪ (4, ∞)"],"a":0,"e":"|x − 3|, x'in 3'e uzaklığıdır. 3'e uzaklığı 1'den küçük sayılar 3 − 1 = 2 ile 3 + 1 = 4 arasındadır; uzaklığı tam 1 olan 2 ve 4 dahil değil: (2, 4). [2, 4] ≤ için olurdu; (−4, −2) merkezi −3 almaktır; (−∞, 2) ∪ (4, ∞) uzaklığı 1'den büyük olanlardır."},
 {"tag":'bağlam',"s":"İzmit'teki bir spor kulübünün 30 üyesinden 18'i yüzme, 12'si bisiklet grubuna katılıyor; 5 üye iki gruba da katılıyor. Yalnız bir gruba katılan kaç üye vardır?","o":['20','25','13','5'],"a":0,"e":'Y = yüzme, B = bisiklet: yalnız yüzme s(Y \\ B) = 18 − 5 = 13, yalnız bisiklet s(B \\ Y) = 12 − 5 = 7; yalnız bir gruba katılan 13 + 7 = 20. 25, en az bir gruba katılanlardır (18 + 12 − 5); 13 yalnız yüzme grubudur; 5 iki gruba birden katılanlardır.'},
 {"s":"E = ℝ, A = [−2, 5) ve B = (1, 7] olduğuna göre A \\ B kümesi hangisidir?","o":["[−2, 1]","[−2, 1)","(1, 5)","(5, 7]"],"a":0,"e":"A \\ B, A'da olup B'de olmayanlardır. 1 B'de olmadığı için A'dan çıkarılmaz; A'nın 1 ve solundaki kısmı kalır: [−2, 1]. [−2, 1) B'de açık olan ucun farkta kapandığını kaçırmaktır; (1, 5) A ∩ B'dir; (5, 7] ise B \\ A'dır (5 A'da olmadığı için B \\ A'da kalır, ama sorulan A \\ B)."},
 {"s":"\"Her asal sayı tektir.\" önermesinin değili aşağıdakilerden hangisidir?","o":["Tek olmayan bir asal sayı vardır.","Hiçbir asal sayı tek sayı değildir.","Bütün asal sayılar çift sayıdır.","Bazı asal sayılar tektir."],"a":0,"e":"\"Her\"in değili \"bazı ... değil\"dir: tek olmayan en az bir asal sayı vardır (2). Önerme yanlış, değili doğru: değerler zıt ✓. \"Hiçbir asal tek değildir\" ve \"bütün asallar çifttir\" çok güçlüdür ve yanlıştır (3 tek ve asal); \"bazı asallar tektir\" önermeyle birlikte doğru olabilir, değil olamaz."},
 {"s":"p: \"√9 ∈ ℤ\" ve q: \"π ∈ ℚ\" önermeleri veriliyor. Aşağıdakilerden hangisi doğrudur?","o":["p ∨ q","p ∧ q","p ⇒ q","p ⇔ q"],"a":0,"e":"p: √9 = 3 ∈ ℤ, D. q: π irrasyoneldir, π ∉ ℚ, Y. p ∨ q: en az biri doğru → D. p ∧ q: Y. p ⇒ q: D ⇒ Y, \"ise\"nin yanlış olduğu tek durum → Y. p ⇔ q: değerler farklı → Y."},
 {"tag":"bağlam","s":"Kocaeli'deki bir fabrikada bir bisiklet parçasının kalınlığı 2,4 mm olacak biçimde üretiliyor; kalınlığın bu değerden en fazla 0,1 mm sapmasına izin veriliyor. Kabul edilen d kalınlıkları (mm) hangi koşulla yazılır?","o":["|d − 2,4| ≤ 0,1","|d − 0,1| ≤ 2,4","|d + 2,4| ≤ 0,1","|d − 2,4| ≥ 0,1"],"a":0,"e":"\"2,4'e uzaklık en çok 0,1\" → |d − 2,4| ≤ 0,1, yani d ∈ [2,3; 2,5]. |d − 0,1| ≤ 2,4 merkez ile yarıçapı karıştırmaktır; |d + 2,4| merkezi −2,4 yapar; ≥ ise sapması en az 0,1 olanları, yani istenmeyen parçaları (sınırlar dahil) verir."},
 {"s":"Aşağıdaki Venn şemasında taralı bölge hangi kümeyi gösterir?"+Q9SVG,"o":["B′","A \\ B","(A ∪ B)′","A′"],"a":0,"e":"Taralı kısım A'nın B dışındaki parçası ile iki kümenin dışıdır; bunlar B'de olmayan bütün elemanlardır: B′. A \\ B yalnız A'daki parçadır, dışarıyı almaz; (A ∪ B)′ yalnız dışarıdır; A′ ise B'nin A dışındaki parçasını içerir, A'nın parçasını içermez."},
 {"s":"Aşağıdaki önermelerden hangisi doğrudur?","o":["∀a, b ∈ ℝ, a · b = 0 ⇒ (a = 0 veya b = 0)","∀a, b ∈ ℝ, a · b = 0 ⇒ (a = 0 ve b = 0)","∀a, b ∈ ℚ′, a · b ∈ ℚ′","∀a ∈ ℝ, a² = 9 ⇔ a = 3"],"a":0,"e":"a · b = 0 ve a ≠ 0 ise iki taraf a'ya bölünür, b = 0 olur; yani çarpanlardan en az biri sıfırdır: D. \"ve\" ile yazılan önermeyi a = 0, b = 7 çürütür (0 · 7 = 0 ama b ≠ 0). İrrasyonellerin çarpımını √2 · √2 = 2 çürütür. a = −3 için a² = 9 doğru, a = 3 yanlış: D ⇔ Y, önerme yanlış."},
 {"s":"A = {x ∈ ℝ : |x − 2| ≤ 3} kümesi için aşağıdaki önermelerden hangisi doğrudur?","o":["∀x ∈ A, x² ≤ 25","∀x ∈ A, x ≥ 0","∃x ∈ A, x² &gt; 25","∀x ∈ A, x² ≥ 1"],"a":0,"e":"A: 2'ye uzaklığı en çok 3 → [−1, 5]. A'daki sayıların 0'a uzaklığı en çok 5'tir (x = 5'te 5, x = −1'de 1); bu yüzden her x ∈ A için x² ≤ 25: D. x ≥ 0 önermesini −1 çürütür; karesi 25'ten büyük eleman olmadığı için \"bazı\" önermesi yanlış; x² ≥ 1 önermesini 0 ∈ A çürütür."},
 {"tag":"bağlam","s":"İzmit'teki bir bisiklet kulübünün kuralı: \"Sıcaklık 0 °C'nin altındaysa tur iptal edilir.\" Bir pazar günü tur iptal edildi. Bu bilgiyle aşağıdakilerden hangisi kesinlikle söylenebilir?","o":["Sıcaklık için kesin bir yargı yok.","Sıcaklık 0 °C'nin altındaydı.","Sıcaklık 0 °C veya daha yüksekti.","Kulüp o gün kendi kuralını çiğnemiştir."],"a":0,"e":"p: \"sıcaklık 0 °C'nin altında\", q: \"tur iptal\". Kural p ⇒ q. q doğruyken p D da olsa Y da olsa p ⇒ q doğrudur: kural çiğnenmemiştir ve sıcaklık bilinemez (tur başka bir nedenle de iptal edilmiş olabilir). \"Altındaydı\" demek q ⇒ p çıkarımıdır, yanlıştır; \"0 °C veya daha yüksekti\" de kesin değildir; kural ancak sıcaklık 0 °C'nin altındayken tur yapılsaydı çiğnenmiş olurdu."},
 {"open":True,"s":"E = ℝ, A = {x : |x + 1| &lt; 4} ve B = [0, 6] veriliyor. a) A'yı \"uzaklık\" cümlesiyle açıkla ve aralıkla yaz. b) A ∩ B, A ∪ B, A \\ B ve B′ kümelerini aralıkla yaz. c) A ∩ B kümesindeki tam sayıları listele ve sayısını yaz. d) B'yi |x − a| ≤ r biçiminde yaz.","ans":"a) x + 1 = x − (−1): A, −1'e uzaklığı 4'ten küçük sayılardır → A = (−5, 3). b) A ∩ B = [0, 3); A ∪ B = (−5, 6]; A \\ B = (−5, 0); B′ = (−∞, 0) ∪ (6, ∞). c) {0, 1, 2}: 3 tane (3 dahil değil). d) Merkez (0 + 6)/2 = 3, yarıçap (6 − 0)/2 = 3 → B = {x : |x − 3| ≤ 3}.","e":"Merkezin −1 olduğunu görmek + açık uçlar + farkta 0'ın (B'de kapalı) açılması + tümleyende uçların ters dönmesi + merkez ve yarıçapla ters yön beklenir."},
 {"open":True,"s":"p: \"Her n doğal sayısı için n² + n çift sayıdır.\" ve q: \"Her n doğal sayısı için n² + 1 tek sayıdır.\" önermeleri veriliyor. a) p ve q'yu sembolle yaz. b) Hangisi doğru, hangisi yanlış? Doğru olanı genel bir gerekçeyle açıkla, yanlış olana bir aksine örnek ver. c) Yanlış olan önermenin değilini sözel ve sembolik olarak yaz. d) p ∧ q, p ∨ q ve q ⇒ p önermelerinin doğruluk değerlerini bul.","ans":"a) p: ∀n ∈ ℕ, n² + n çifttir. q: ∀n ∈ ℕ, n² + 1 tektir. b) p doğru: n² + n = n(n + 1) ardışık iki doğal sayının çarpımıdır, biri çift olduğu için çarpım çifttir. q yanlış: n = 1 için 1² + 1 = 2 çifttir (her tek n aksine örnektir). c) q′: \"n² + 1'in çift olduğu (en az bir) n doğal sayısı vardır.\" ∃n ∈ ℕ, n² + 1 çifttir. d) p ∧ q: D ∧ Y = Y; p ∨ q: D; q ⇒ p: Y ⇒ D = D.","e":"Sembolik yazım (∀) + çarpanlara ayırma ile genel gerekçe + tek aksine örnek + \"her\"in değilinde ∃ + bağlaçların doğruluk değerleri beklenir."}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

SIM=r"""
/* --- yardımcılar --- */
document.head.insertAdjacentHTML('beforeend','<style>.svgwrap svg text{paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}.sim select{font:inherit;padding:6px;border-radius:8px;max-width:100%}.chip{display:inline-block;min-width:28px;text-align:center;padding:0 6px;border-radius:6px;font-weight:700;font-size:15px;margin:1px 2px}.chip.d{background:var(--ok2);color:var(--ok);border:1.5px solid var(--ok)}.chip.y{background:var(--bad2);color:var(--bad);border:1.5px solid var(--bad)}.ctrl button.alt.on{background:var(--gold);color:#fff;border-color:var(--gold)}.tvi{white-space:nowrap;display:inline-block;margin:2px 10px 2px 0}</style>');
function fmtN(v){if(v===Infinity)return '∞';if(v===-Infinity)return '−∞';if(v==null||!isFinite(v))return '?';let r=Math.round(v*1000)/1000;if(Object.is(r,-0))r=0;return String(r).replace('.',',').replace('-','−');}
const relH=r=>r==='<'?'&lt;':r==='>'?'&gt;':r;
function relT(l,r,rel){return rel==='<'?l<r-1e-12:rel==='>'?l>r+1e-12:rel==='≤'?l<=r+1e-12:rel==='≥'?l>=r-1e-12:Math.abs(l-r)<1e-12;}
const eqN=(u,v)=>u===v||Math.abs(u-v)<1e-12;
function isPrime(n){if(n<2||n!==Math.floor(n))return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true;}
const isSq=m=>m>=0&&Math.round(Math.sqrt(m))**2===m;
function hx(c){c=(c||'').trim();if(/^#[0-9a-f]{3}$/i.test(c))c='#'+c[1]+c[1]+c[2]+c[2]+c[3]+c[3];const m=/^#([0-9a-f]{6})$/i.exec(c);if(!m)return null;const n=parseInt(m[1],16);return [n>>16&255,n>>8&255,n&255];}
function mixC(a,b,t){const p=hx(a),q=hx(b);if(!p||!q)return b;return 'rgb('+p.map((v,i)=>Math.round(v*(1-t)+q[i]*t)).join(',')+')';}
/* sayı doğrusu: X fonksiyonu döner */
function nl(svg,x0,x1,y,tick,lab){const W=400,L=20,Rr=20,X=x=>L+(x-x0)/(x1-x0)*(W-L-Rr);const ink=css('--ink'),ink2=css('--ink2');
  svg.appendChild(el('line',{x1:X(x0)-10,y1:y,x2:X(x1)+10,y2:y,stroke:ink,'stroke-width':1.8}));
  for(let x=x0;x<=x1+1e-9;x+=tick){const big=Math.abs(Math.round(x/lab)*lab-x)<1e-9;svg.appendChild(el('line',{x1:X(x),y1:y-(big?7:4),x2:X(x),y2:y+(big?7:4),stroke:ink,'stroke-width':big?1.6:1}));
    if(big)svg.appendChild(el('text',{x:X(x),y:y+21,'text-anchor':'middle','font-size':'11',fill:Math.abs(x)<1e-9?ink:ink2,'font-weight':Math.abs(x)<1e-9?'700':'400'},fmtN(x)));}
  return X;}
/* aralıklar: {lo,hi,lc,hc} */
function ivEmpty(v){return v.lo>v.hi+1e-12||(eqN(v.lo,v.hi)&&!(v.lc&&v.hc));}
function interI(p,q){const lo=Math.max(p.lo,q.lo),hi=Math.min(p.hi,q.hi);
  const lc=(eqN(p.lo,lo)?p.lc:true)&&(eqN(q.lo,lo)?q.lc:true),hc=(eqN(p.hi,hi)?p.hc:true)&&(eqN(q.hi,hi)?q.hc:true);
  const r={lo,hi,lc:isFinite(lo)&&lc,hc:isFinite(hi)&&hc};return ivEmpty(r)?null:r;}
function normS(S){const s=S.filter(v=>!ivEmpty(v)).map(v=>Object.assign({},v)).sort((p,q)=>p.lo===q.lo?(q.lc-p.lc):(p.lo<q.lo?-1:1));const o=[];
  s.forEach(v=>{const L=o[o.length-1];
    if(L&&(v.lo<L.hi-1e-12||(eqN(v.lo,L.hi)&&(v.lc||L.hc)))){if(eqN(v.lo,L.lo))L.lc=L.lc||v.lc;
      if(v.hi>L.hi+1e-12){L.hi=v.hi;L.hc=v.hc;}else if(eqN(v.hi,L.hi))L.hc=L.hc||v.hc;}
    else o.push(v);});return o;}
function interS(A,B){const o=[];A.forEach(p=>B.forEach(q=>{const r=interI(p,q);if(r)o.push(r);}));return normS(o);}
const unionS=(A,B)=>normS(A.concat(B));
function complS(S){S=normS(S);const o=[];let lo=-Infinity,lc=false;
  S.forEach(v=>{o.push({lo,lc,hi:v.lo,hc:!v.lc});lo=v.hi;lc=!v.hc;});o.push({lo,lc,hi:Infinity,hc:false});
  return normS(o.map(v=>({lo:v.lo,hi:v.hi,lc:isFinite(v.lo)&&v.lc,hc:isFinite(v.hi)&&v.hc})));}
const isR=S=>S.length===1&&S[0].lo===-Infinity&&S[0].hi===Infinity;
function setStr(S){if(!S.length)return '∅';if(isR(S))return 'ℝ';
  return S.map(v=>{if(eqN(v.lo,v.hi))return '{'+fmtN(v.lo)+'}';const a=fmtN(v.lo),b=fmtN(v.hi);
    return (v.lc?'[':'(')+a+((a+b).indexOf(',')>=0?'; ':', ')+b+(v.hc?']':')');}).join(' ∪ ');}
function condStr(v){if(v.lo===-Infinity&&v.hi===Infinity)return 'her x';if(eqN(v.lo,v.hi))return 'x = '+fmtN(v.lo);
  if(v.lo===-Infinity)return 'x '+(v.hc?'≤':'&lt;')+' '+fmtN(v.hi);
  if(v.hi===Infinity)return 'x '+(v.lc?'≥':'&gt;')+' '+fmtN(v.lo);
  return fmtN(v.lo)+' '+(v.lc?'≤':'&lt;')+' x '+(v.hc?'≤':'&lt;')+' '+fmtN(v.hi);}
const condS=S=>S.length?S.map(condStr).join(' veya '):'hiçbir x';
function intList(S){let out=[];for(const v of S){if(!isFinite(v.lo)||!isFinite(v.hi))return null;
  const a=v.lc?Math.ceil(v.lo-1e-9):Math.floor(v.lo+1e-9)+1,b=v.hc?Math.floor(v.hi+1e-9):Math.ceil(v.hi-1e-9)-1;for(let k=a;k<=b;k++)out.push(k);}return out;}
function drawSet(svg,X,y,S,col,x0,x1){const bg=css('--paper');
  S.forEach(v=>{const a=isFinite(v.lo)?X(v.lo):X(x0)-10,b=isFinite(v.hi)?X(v.hi):X(x1)+10;
    if(b-a>0.5)svg.appendChild(el('line',{x1:a,y1:y,x2:b,y2:y,stroke:col,'stroke-width':7,'stroke-opacity':.85,'stroke-linecap':'butt'}));
    if(!isFinite(v.lo))svg.appendChild(el('polygon',{points:(a-7)+','+y+' '+(a+5)+','+(y-8)+' '+(a+5)+','+(y+8),fill:col}));
    if(!isFinite(v.hi))svg.appendChild(el('polygon',{points:(b+7)+','+y+' '+(b-5)+','+(y-8)+' '+(b-5)+','+(y+8),fill:col}));
    [[v.lo,v.lc],[v.hi,v.hc]].forEach(([p,cl])=>{if(isFinite(p))svg.appendChild(el('circle',{cx:X(p),cy:y,r:6.5,fill:cl?col:bg,stroke:col,'stroke-width':2.5}));});});}

/* --- Venn şeması --- */
const VCA=__VCA__,VCB=__VCB__,VR=__VR__;
const VP=[['çift sayılar',n=>n%2===0],['tek sayılar',n=>n%2===1],["3'ün katları",n=>n%3===0],['asal sayılar',isPrime],['tam kare sayılar',n=>isSq(n)],["10'dan küçük sayılar",n=>n<10],["5'in katları",n=>n%5===0],["12'nin bölenleri",n=>12%n===0]];
const VOPS=__VOPS__;
const VRN=['dışarısı','yalnız A','ortak','yalnız B'],VRE=['(A ∪ B)′','A \\ B','A ∩ B','B \\ A'];
const vReg=(ia,ib)=>ia&&ib?2:ia?1:ib?3:0;
const VSL=(()=>{const s={0:[],1:[],2:[],3:[]},labs=[[24,30],[62,54],[338,54]];
  for(let y=22;y<=280;y+=20)for(let x=22;x<=380;x+=20){if(labs.some(([a,b])=>Math.hypot(x-a,y-b)<20))continue;
    const da=Math.hypot(x-VCA[0],y-VCA[1]),db=Math.hypot(x-VCB[0],y-VCB[1]);if(Math.abs(da-VR)<10||Math.abs(db-VR)<10)continue;s[vReg(da<VR,db<VR)].push([x,y]);}
  const cen={1:[95,150],2:[200,150],3:[305,150]},dO=p=>Math.min(Math.hypot(p[0]-VCA[0],p[1]-VCA[1]),Math.hypot(p[0]-VCB[0],p[1]-VCB[1]))-VR;
  [1,2,3].forEach(k=>s[k].sort((p,q)=>Math.hypot(p[0]-cen[k][0],p[1]-cen[k][1])-Math.hypot(q[0]-cen[k][0],q[1]-cen[k][1])));
  s[0].sort((p,q)=>dO(q)-dO(p));return s;})();
let VN={sel:[1,2,3],task:-1,score:0,solved:false,n:0};
const sameR=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
function vnInit(){const o=VP.map((p,i)=>'<option value="'+i+'">'+p[0]+'</option>').join('');$('#vnA').innerHTML=o;$('#vnB').innerHTML=o;$('#vnA').value=0;$('#vnB').value=2;
  $('#vnOp').innerHTML='<option value="-1">— bölgeleri elle seç —</option>'+VOPS.map((p,i)=>'<option value="'+i+'">'+p[0]+'</option>').join('');$('#vnOp').value=0;VN.sel=VOPS[0][1].slice();vnDraw();}
function vnToggle(r){const i=VN.sel.indexOf(r);if(i>=0)VN.sel.splice(i,1);else VN.sel.push(r);VN.sel.sort();$('#vnOp').value=-1;vnDraw();}
function vnDraw(){const fa=VP[+$('#vnA').value][1],fb=VP[+$('#vnB').value][1];
  const reg={0:[],1:[],2:[],3:[]};for(let n=1;n<=20;n++)reg[vReg(fa(n),fb(n))].push(n);
  const svg=$('#vnSvg');svg.innerHTML='';const pap=css('--paper'),ink=css('--ink'),hl=mixC(pap,css('--navy2'),0.3),S=r=>VN.sel.indexOf(r)>=0;
  const defs=el('defs',{}),cp=el('clipPath',{id:'vnClip'});cp.appendChild(el('circle',{cx:VCA[0],cy:VCA[1],r:VR}));defs.appendChild(cp);svg.appendChild(defs);
  svg.appendChild(el('rect',{x:8,y:8,width:384,height:284,rx:6,fill:S(0)?hl:pap,stroke:ink,'stroke-width':2}));
  svg.appendChild(el('circle',{cx:VCA[0],cy:VCA[1],r:VR,fill:S(1)?hl:pap}));
  svg.appendChild(el('circle',{cx:VCB[0],cy:VCB[1],r:VR,fill:S(3)?hl:pap}));
  svg.appendChild(el('circle',{cx:VCB[0],cy:VCB[1],r:VR,fill:S(2)?hl:pap,'clip-path':'url(#vnClip)'}));
  [VCA,VCB].forEach(c=>svg.appendChild(el('circle',{cx:c[0],cy:c[1],r:VR,fill:'none',stroke:ink,'stroke-width':2.2})));
  [['E',24,34],['A',62,58],['B',338,58]].forEach(([t,x,y])=>svg.appendChild(el('text',{x:x,y:y,'font-size':'20','font-weight':'700',fill:ink,'text-anchor':'middle'},t)));
  [0,1,2,3].forEach(r=>{const L=reg[r],sl=VSL[r].slice(0,L.length).sort((p,q)=>p[1]-q[1]||p[0]-q[0]);
    L.forEach((n,k)=>{const p=sl[k];if(p)svg.appendChild(el('text',{x:p[0],y:p[1]+5,'text-anchor':'middle','font-size':'14','font-weight':S(r)?'700':'400',fill:ink,style:'pointer-events:none'},String(n)));});});
  [0,1,2,3].forEach(r=>$('#vnR'+r).classList.toggle('on',S(r)));
  const lst=a=>a.length?'{'+a.join(', ')+'}':'∅',A=reg[1].concat(reg[2]).sort((p,q)=>p-q),B=reg[2].concat(reg[3]).sort((p,q)=>p-q);
  const sel=VN.sel.slice().sort(),X=[].concat(...sel.map(r=>reg[r])).sort((p,q)=>p-q);
  let h='A = '+lst(A)+', s(A) = '+A.length+'<br>B = '+lst(B)+', s(B) = '+B.length+'<br>';
  h+='Seçili bölgeler: '+(sel.length?sel.map(r=>VRN[r]).join(', '):'yok')+'<br>Küme: <b>'+lst(X)+'</b>, s = '+X.length+'<br>';
  const names=VOPS.filter(o=>sameR(o[1],sel)).map(o=>o[0]);
  h+='Yazılışı: <b>'+(names.length?names.join('</b> = <b>'):sel.map(r=>VRE[r]).join(' ∪ '))+'</b>';
  if(names.length>1)h+=' <span style="font-size:15px">(farklı yazılışlar, aynı bölge)</span>';
  if(sameR(sel,[1,2,3])){const c=reg[2].length;h+='<br>s(A ∪ B) = s(A) + s(B) − s(A ∩ B) = '+A.length+' + '+B.length+' − '+c+' = '+(A.length+B.length-c)+' ✓';}
  if(VN.task>=0){const t=VOPS[VN.task],ok=sameR(t[1],sel);if(ok&&!VN.solved){VN.solved=true;VN.score++;$('#vnOp').disabled=false;}
    h+='<div style="margin-top:8px;padding:6px 8px;border-radius:6px;background:var('+(ok?'--ok2':'--gold2')+')">Görev '+VN.n+': <b>'+t[0]+'</b> kümesini bölgeleri seçerek kur. '+(ok?'<b style="color:var(--ok)">✔ Doğru!</b> ':'(İşlem menüsü görev bitene kadar kapalı.) ')+'Puan: '+VN.score+' / '+VN.n+'</div>';}
  $('#vnOut').innerHTML=h;}
function vnTask(){let k;do{k=Math.floor(Math.random()*11);}while(k===VN.task);VN.task=k;VN.n++;VN.solved=false;VN.sel=[];$('#vnOp').value=-1;$('#vnOp').disabled=true;vnDraw();}
$('#vnA').addEventListener('change',vnDraw);$('#vnB').addEventListener('change',vnDraw);
$('#vnOp').addEventListener('change',()=>{const v=+$('#vnOp').value;if(v>=0)VN.sel=VOPS[v][1].slice();vnDraw();});
[0,1,2,3].forEach(r=>$('#vnR'+r).onclick=()=>vnToggle(r));$('#vnTask').onclick=vnTask;
$('#vnSvg').addEventListener('click',e=>{const b=$('#vnSvg').getBoundingClientRect();if(!b.width)return;const x=(e.clientX-b.left)/b.width*400,y=(e.clientY-b.top)/b.height*300;if(x<8||x>392||y<8||y>292)return;
  vnToggle(vReg(Math.hypot(x-VCA[0],y-VCA[1])<VR,Math.hypot(x-VCB[0],y-VCB[1])<VR));});

/* --- Uzaklıkla aralık --- */
const UDT=['','(−3, 7)','[−5, 1]','(−∞, 0) ∪ (4, ∞)','(−∞, −4] ∪ [2, ∞)','(0,5; 2,5)'];
function udSet(a,r,rel){const lo=a-r,hi=a+r;return rel==='<'?[{lo,hi,lc:false,hc:false}]:rel==='≤'?[{lo,hi,lc:true,hc:true}]:rel==='>'?complS([{lo,hi,lc:true,hc:true}]):complS([{lo,hi,lc:false,hc:false}]);}
const absS=(a,v)=>a===0?'|'+v+'|':'|'+v+(a>0?' − ':' + ')+fmtN(Math.abs(a))+'|';
const UDW={'<':'birimden küçük','≤':'birimden küçük ya da eşit (en çok)','>':'birimden büyük','≥':'birimden büyük ya da eşit (en az)'};
function udDraw(){const a=+$('#udA').value,r=+$('#udR').value,rel=$('#udRel').value,x=+$('#udX').value;
  $('#udAo').value=fmtN(a);$('#udRo').value=fmtN(r);$('#udXo').value=fmtN(x);
  const S=udSet(a,r,rel),svg=$('#udSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad');
  const X=nl(svg,-10,10,120,1,2);drawSet(svg,X,120,S,nv,-10,10);
  [a-r,a+r].forEach(e=>{svg.appendChild(el('line',{x1:X(a),y1:72,x2:X(e),y2:72,stroke:gd,'stroke-width':2.2}));svg.appendChild(el('line',{x1:X(e),y1:65,x2:X(e),y2:79,stroke:gd,'stroke-width':2.2}));});
  svg.appendChild(el('text',{x:(X(a)+X(a+r))/2,y:66,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:gd},'r'));
  svg.appendChild(el('text',{x:(X(a)+X(a-r))/2,y:66,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:gd},'r'));
  svg.appendChild(el('path',{d:'M'+X(a)+' 110 l-6 -11 h12 z',fill:gd}));
  svg.appendChild(el('text',{x:X(a),y:95,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:gd},'a'));
  const d=Math.abs(x-a),inn=relT(d,r,rel),col=inn?ok:bad;
  svg.appendChild(el('line',{x1:X(a),y1:34,x2:X(x),y2:34,stroke:col,'stroke-width':2,'stroke-dasharray':'5 4'}));
  svg.appendChild(el('line',{x1:X(x),y1:34,x2:X(x),y2:112,stroke:col,'stroke-width':1.2}));
  svg.appendChild(el('line',{x1:X(a),y1:30,x2:X(a),y2:38,stroke:col,'stroke-width':1.5}));
  svg.appendChild(el('circle',{cx:X(x),cy:120,r:7,fill:col,stroke:'#fff','stroke-width':2}));
  svg.appendChild(el('text',{x:Math.max(60,Math.min(340,(X(a)+X(x))/2)),y:24,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:col},'uzaklık = '+fmtN(d)));
  let h='Küme: <b>{x ∈ ℝ : '+absS(a,'x')+' '+relH(rel)+' '+fmtN(r)+'}</b><br>Sözel: '+fmtN(a)+' noktasına uzaklığı '+fmtN(r)+' '+UDW[rel]+' olan sayılar<br>';
  h+='Aralıkla: <b style="font-size:20px">'+setStr(S)+'</b><br>';
  h+=(rel==='<'||rel==='≤')?'Uç noktalar: a − r = '+fmtN(a-r)+' ve a + r = '+fmtN(a+r)+(rel==='<'?' (uzaklıkları tam r, dahil değil)':' (uzaklıkları tam r, dahil)'):'Bu küme, '+setStr(udSet(a,r,rel==='>'?'≤':'<'))+' aralığının ℝ\'ye göre tümleyenidir: a\'dan uzak sayılar iki yandadır.';
  h+='<br>Sınama: x = '+fmtN(x)+' için '+absS(a,fmtN(x))+' = '+fmtN(d)+' → '+fmtN(d)+' '+relH(rel)+' '+fmtN(r)+(inn?' <b style="color:var(--ok)">doğru: x kümede</b>':' <b style="color:var(--bad)">yanlış: x kümede değil</b>');
  const ti=+$('#udTask').value;if(ti){const okT=setStr(S)===UDT[ti];h+='<div style="margin-top:8px;padding:6px 8px;border-radius:6px;background:var('+(okT?'--ok2':'--gold2')+')">'+(okT?'<b style="color:var(--ok)">✔ Görev tamamlandı:</b> '+UDT[ti]+' = {x : '+absS(a,'x')+' '+relH(rel)+' '+fmtN(r)+'}':'Hedef: <b>'+UDT[ti]+'</b>. İpucu: merkez uçların ortası, yarıçap uzunluğun yarısı; iki parçalı kümelerde merkez ve yarıçap aradaki boşluktan okunur.')+'</div>';}
  $('#udOut').innerHTML=h;}
['#udA','#udR','#udX'].forEach(s=>$(s).addEventListener('input',udDraw));['#udRel','#udTask'].forEach(s=>$(s).addEventListener('change',udDraw));

/* --- Önerme değerlendirici --- */
const OP=[['x &gt; 2',x=>x>2],['x &lt; 5',x=>x<5],['x çifttir',x=>x%2===0],['x asaldır',isPrime],['x² &gt; 10',x=>x*x>10],['x ∈ [−1, 3)',x=>x>=-1&&x<3],["x, 3'ün katıdır",x=>x%3===0],['x ≥ 0',x=>x>=0],['|x − 4| ≤ 2',x=>Math.abs(x-4)<=2]];
const OC=[['p',(p,q)=>p,'P'],['q',(p,q)=>q,'Q'],['p′',(p,q)=>!p,'P′'],['q′',(p,q)=>!q,'Q′'],['p ∧ q',(p,q)=>p&&q,'P ∩ Q'],['p ∨ q',(p,q)=>p||q,'P ∪ Q'],['p ⊻ q',(p,q)=>p!==q,'(P \\ Q) ∪ (Q \\ P)'],['p ⇒ q',(p,q)=>!p||q,''],['q ⇒ p',(p,q)=>!q||p,''],['p ⇔ q',(p,q)=>p===q,''],['(p ∧ q)′',(p,q)=>!(p&&q),'(P ∩ Q)′'],['p′ ∨ q′',(p,q)=>!p||!q,'P′ ∪ Q′']];
const chip=b=>'<span class="chip '+(b?'d':'y')+'">'+(b?'D':'Y')+'</span>';
function odInit(){const o=OP.map((p,i)=>'<option value="'+i+'">'+p[0]+'</option>').join('');$('#odP').innerHTML=o;$('#odQ').innerHTML=o;$('#odP').value=0;$('#odQ').value=1;
  $('#odC').innerHTML=OC.map((c,i)=>'<option value="'+i+'">'+c[0]+'</option>').join('');$('#odC').value=4;odDraw();}
function odDraw(){const P=OP[+$('#odP').value],Q=OP[+$('#odQ').value],C=OC[+$('#odC').value],x=+$('#odX').value;$('#odXo').value=fmtN(x);
  const p=P[1](x),q=Q[1](x);
  let h='x = '+fmtN(x)+' için: &nbsp;<span class="tvi">p: '+P[0]+' '+chip(p)+'</span><span class="tvi">q: '+Q[0]+' '+chip(q)+'</span><br>';
  h+=OC.slice(2).map(c=>'<span class="tvi">'+c[0]+' '+chip(c[1](p,q))+'</span>').join('');
  $('#odOut').innerHTML=h;
  const svg=$('#odSvg');svg.innerHTML='';const xs=[];for(let k=-5;k<=12;k++)xs.push(k);const f=k=>C[1](P[1](k),Q[1](k));
  svg.appendChild(el('text',{x:4,y:16,'font-size':'13','font-weight':'700',fill:css('--ink')},C[0]+' · x = −5, …, 12'));
  xs.forEach((k,i)=>{const v=f(k),cx=22+i*20.6;
    svg.appendChild(el('rect',{x:cx-9,y:26,width:18,height:24,rx:3,fill:v?css('--ok2'):css('--bad2'),stroke:k===x?css('--gold'):(v?css('--ok'):css('--bad')),'stroke-width':k===x?3.5:1.2,'data-k':k,style:'cursor:pointer'}));
    svg.appendChild(el('text',{x:cx,y:43,'text-anchor':'middle','font-size':'11','font-weight':'700',fill:v?css('--ok'):css('--bad'),style:'pointer-events:none'},v?'D':'Y'));
    svg.appendChild(el('text',{x:cx,y:68,'text-anchor':'middle','font-size':'10',fill:css('--ink2'),style:'pointer-events:none'},fmtN(k)));});
  const T=xs.filter(f),fx=xs.find(k=>!f(k)),tx=xs.find(f);
  let g=C[0]+' önermesinin doğruluk kümesi: <b>'+(T.length?'{'+T.map(fmtN).join(', ')+'}':'∅')+'</b>'+(C[2]?' = '+C[2]+' <span style="font-size:15px">(P, Q: p ve q\'nun doğruluk kümeleri)</span>':'')+'<br>';
  g+='Her x için doğru mu? '+(fx===undefined?'<b style="color:var(--ok)">Evet</b>, bu evrende aksine örnek yok':'<b style="color:var(--bad)">Hayır</b>, aksine örnek x = '+fmtN(fx))+'<br>Bazı x için doğru mu? '+(tx===undefined?'<b style="color:var(--bad)">Hayır</b>, hiçbir x için doğru değil':'<b style="color:var(--ok)">Evet</b>, örnek x = '+fmtN(tx));
  $('#odOut2').innerHTML=g;}
['#odP','#odQ','#odC'].forEach(s=>$(s).addEventListener('change',odDraw));$('#odX').addEventListener('input',odDraw);
$('#odSvg').addEventListener('click',e=>{const k=e.target.getAttribute&&e.target.getAttribute('data-k');if(k!==null&&k!==undefined&&k!==''){$('#odX').value=k;odDraw();}});

/* --- Aralık işlemleri --- */
const AOPS=[['A ∩ B',(A,B)=>interS(A,B)],['A ∪ B',(A,B)=>unionS(A,B)],['A \\ B',(A,B)=>interS(A,complS(B))],['B \\ A',(A,B)=>interS(B,complS(A))],['A′',(A,B)=>complS(A)],['B′',(A,B)=>complS(B)],['(A ∪ B)′',(A,B)=>complS(unionS(A,B))],['A′ ∩ B′',(A,B)=>interS(complS(A),complS(B))],['(A ∩ B)′',(A,B)=>complS(interS(A,B))],['A′ ∪ B′',(A,B)=>unionS(complS(A),complS(B))]];
const APAIR={6:7,7:6,8:9,9:8};
function aiMk(l,h,t){const lo=l<=-9?-Infinity:l,hi=h>=9?Infinity:h;return normS([{lo,hi,lc:isFinite(lo)&&t[0]==='c',hc:isFinite(hi)&&t[1]==='c'}]);}
function aiDraw(){const g=s=>+$(s).value;[['#aiAl'],['#aiAh'],['#aiBl'],['#aiBh']].forEach(([s])=>{const v=g(s);$(s+'o').value=v<=-9?'−∞':v>=9?'∞':fmtN(v);});
  if(!$('#aiOp').options.length){$('#aiOp').innerHTML=AOPS.map((o,i)=>'<option value="'+i+'">'+o[0]+'</option>').join('');$('#aiOp').value=4;}
  const A=aiMk(g('#aiAl'),g('#aiAh'),$('#aiAt').value),B=aiMk(g('#aiBl'),g('#aiBh'),$('#aiBt').value),oi=+$('#aiOp').value,R=AOPS[oi][1](A,B);
  const svg=$('#aiSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok');
  [[42,A,nv,'A = '+setStr(A)],[122,B,gd,'B = '+setStr(B)],[208,R,ok,AOPS[oi][0]+' = '+setStr(R)]].forEach(([y,S,col,t])=>{const X=nl(svg,-10,10,y,1,2);drawSet(svg,X,y,S,col,-10,10);svg.appendChild(el('text',{x:6,y:y-16,'font-size':'13','font-weight':'700',fill:col},t));});
  svg.appendChild(el('line',{x1:10,y1:164,x2:390,y2:164,stroke:css('--line'),'stroke-width':1.5,'stroke-dasharray':'4 4'}));
  let h='A = <b>'+setStr(A)+'</b> ⇔ '+condS(A)+'<br>B = <b>'+setStr(B)+'</b> ⇔ '+condS(B)+'<br>';
  if(!A.length||!B.length)h+='<span style="font-size:15px">(Sol uç sağ uçtan büyükse ya da uçlar eşit ama kapalı değilse aralık boş kümedir.)</span><br>';
  h+=AOPS[oi][0]+' = <b style="font-size:20px">'+setStr(R)+'</b><br>Eşitsizlik diliyle: '+condS(R);
  if(oi===4||oi===5){const S=oi===4?A:B,nm=oi===4?'A':'B';h+='<br>x ∈ '+nm+'′ ⇔ x ∉ '+nm+' ⇔ ('+condS(S)+') değil';}
  if(APAIR[oi]!==undefined){const j=APAIR[oi],R2=AOPS[j][1](A,B),same=setStr(R2)===setStr(R);h+='<br>'+(same?'✔ ':'')+AOPS[oi][0]+' = '+AOPS[j][0]+' = '+setStr(R2)+' <span style="font-size:15px">('+(oi<8?'"veya"nın değili "ve"':'"ve"nin değili "veya"')+')</span>';}
  const L=intList(R);if(R.length)h+='<br>Tam sayı elemanları: '+(L===null?'sonsuz çok':L.length===0?'yok':L.length<=14?'{'+L.map(fmtN).join(', ')+'}, '+L.length+' tane':L.length+' tane');
  $('#aiOut').innerHTML=h;}
['#aiAl','#aiAh','#aiBl','#aiBh'].forEach(s=>$(s).addEventListener('input',aiDraw));['#aiAt','#aiBt','#aiOp'].forEach(s=>$(s).addEventListener('change',aiDraw));

/* --- Niceleyici avcısı --- */
const par=n=>n<0?'('+fmtN(n)+')':fmtN(n);
function fac(v){for(let d=2;d*d<=v;d++)if(v%d===0)return d+' · '+v/d;return String(v);}
const NP=[
 {t:'n² + n + 41 asaldır',f:n=>isPrime(n*n+n+41),ng:'n² + n + 41 asal değildir',d:n=>{const v=n*n+n+41;return par(n)+'² + '+par(n)+' + 41 = '+fmtN(v)+(isPrime(v)?' (asal)':' = '+fac(v));}},
 {t:'n asal ise n tektir',f:n=>!isPrime(n)||n%2!==0,ng:'n asaldır ve n tek değildir',d:n=>'n = '+fmtN(n)+': '+(isPrime(n)?'asal':'asal değil')+', '+(n%2!==0?'tek':'çift')},
 {t:'n² ≥ n',f:n=>n*n>=n,ng:'n² &lt; n',d:n=>par(n)+'² = '+fmtN(n*n)+(n*n>=n?' ≥ ':' &lt; ')+fmtN(n)},
 {t:'2<sup>n</sup> &gt; n²',f:n=>Math.pow(2,n)>n*n,ng:'2<sup>n</sup> ≤ n²',d:n=>'2<sup>'+fmtN(n)+'</sup> = '+(n>=0?fmtN(Math.pow(2,n)):'1/'+Math.pow(2,-n))+', '+par(n)+'² = '+fmtN(n*n)},
 {t:'n(n + 1) çifttir',f:n=>(n*(n+1))%2===0,ng:'n(n + 1) tektir',d:n=>fmtN(n)+' · '+par(n+1)+' = '+fmtN(n*(n+1))},
 {t:'n² + 1 bir tam kare sayıdır',f:n=>isSq(n*n+1),ng:'n² + 1 tam kare değildir',d:n=>par(n)+'² + 1 = '+fmtN(n*n+1)},
 {t:'(n + 1)² = n² + 1',f:n=>(n+1)*(n+1)===n*n+1,ng:'(n + 1)² ≠ n² + 1',d:n=>'('+fmtN(n)+' + 1)² = '+fmtN((n+1)*(n+1))+', '+par(n)+'² + 1 = '+fmtN(n*n+1)},
 {t:'n² − 1 = (n − 1)(n + 1)',f:n=>n*n-1===(n-1)*(n+1),ng:'n² − 1 ≠ (n − 1)(n + 1)',d:n=>par(n)+'² − 1 = '+fmtN(n*n-1)+' ve '+par(n-1)+' · '+par(n+1)+' = '+fmtN((n-1)*(n+1))},
 {t:"n, 3'e bölünüyorsa 6'ya da bölünür",f:n=>n%3!==0||n%6===0,ng:"n, 3'e bölünür ama 6'ya bölünmez",d:n=>'n = '+fmtN(n)+": 3'e "+(n%3===0?'bölünür':'bölünmez')+", 6'ya "+(n%6===0?'bölünür':'bölünmez')},
 {t:'n² &lt; 50',f:n=>n*n<50,ng:'n² ≥ 50',d:n=>par(n)+'² = '+fmtN(n*n)}];
const NE=[['{1, 2, …, 20}',1,20],['{0, 1, …, 50}',0,50],['{−10, …, 10}',-10,10]];
let NQ={k:-1,stop:-1,done:false,all:false,timer:null};
function nqInit(){$('#nqP').innerHTML=NP.map((p,i)=>'<option value="'+i+'">'+p.t+'</option>').join('');$('#nqE').innerHTML=NE.map((e,i)=>'<option value="'+i+'">'+e[0]+'</option>').join('');$('#nqE').value=1;nqClr();}
function nqCtx(){const P=NP[+$('#nqP').value],E=NE[+$('#nqE').value],her=$('#nqQ').value==='her',ns=[];for(let n=E[1];n<=E[2];n++)ns.push(n);return {P,E,her,ns,vals:ns.map(P.f)};}
function nqClr(){if(NQ.timer){clearTimeout(NQ.timer);NQ.timer=null;}NQ={k:-1,stop:-1,done:false,all:false,timer:null};nqDraw();}
function nqStep(){const c=nqCtx();NQ.k++;const v=c.vals[NQ.k];
  if((c.her&&!v)||(!c.her&&v)){NQ.stop=NQ.k;NQ.done=true;}else if(NQ.k>=c.ns.length-1)NQ.done=true;
  nqDraw();if(!NQ.done)NQ.timer=setTimeout(nqStep,motionOn()?90:0);else NQ.timer=null;}
function nqFinish(){if(NQ.timer){clearTimeout(NQ.timer);NQ.timer=null;}const c=nqCtx();const i=c.vals.findIndex(v=>c.her?!v:v);NQ.stop=i;NQ.k=i>=0?i:c.ns.length-1;NQ.done=true;}
function nqRun(){nqClr();if(!motionOn()){nqFinish();nqDraw();return;}nqStep();}
function nqAll(){nqFinish();NQ.all=true;nqDraw();}
function nqDraw(){const c=nqCtx(),N=c.ns.length,per=13,rows=Math.ceil(N/per),svg=$('#nqSvg');svg.setAttribute('viewBox','0 0 400 '+(rows*30+8));svg.innerHTML='';
  c.ns.forEach((n,i)=>{const x=6+(i%per)*30,y=4+Math.floor(i/per)*30,sc=NQ.all||i<=NQ.k,v=c.vals[i];
    svg.appendChild(el('rect',{x:x,y:y,width:27,height:26,rx:4,fill:sc?(v?css('--ok2'):css('--bad2')):css('--paper'),stroke:i===NQ.stop?css('--gold'):sc?(v?css('--ok'):css('--bad')):css('--line'),'stroke-width':i===NQ.stop?3.5:1.2}));
    svg.appendChild(el('text',{x:x+13.5,y:y+17.5,'text-anchor':'middle','font-size':'12','font-weight':sc?'700':'400',fill:sc?(v?css('--ok'):css('--bad')):css('--ink2')},fmtN(n)));});
  const Q=c.her?'Her':'Bazı',sym=c.her?'∀':'∃',truth=c.her?c.vals.every(v=>v):c.vals.some(v=>v);
  let h='Önerme: <b>'+Q+' n ∈ '+c.E[0]+' için '+c.P.t+'.</b><br>Sembolik: '+sym+'n ∈ '+c.E[0]+', '+c.P.t+'<br>';
  if(NQ.k<0&&!NQ.done)h+='"Tara" düğmesine bas: evrenin elemanları sırayla denenecek.';
  else if(!NQ.done){const n=c.ns[NQ.k];h+='Deneniyor: '+c.P.d(n)+' → '+chip(c.vals[NQ.k]);}
  else{if(NQ.stop>=0){const n=c.ns[NQ.stop];h+=(c.her?'<b style="color:var(--bad)">✘ Aksine örnek: n = '+fmtN(n)+'.</b> ':'<b style="color:var(--ok)">✔ Örnek: n = '+fmtN(n)+'.</b> ')+c.P.d(n)+'. Önerme <b>'+(c.her?'yanlış':'doğru')+'</b>; '+(NQ.stop+1)+' deneme yetti.';}
    else h+=c.her?'<b style="color:var(--ok)">✔ Evrenin '+N+' elemanının hepsi tarandı, aksine örnek yok: önerme bu evrende doğru.</b> Evren sonlu olduğu için tek tek denemek burada bir ispattır; ama ℕ ya da ℤ gibi sonsuz bir evren için genel bir gerekçe gerekir.':'<b style="color:var(--bad)">✘ Hiçbir elemanda doğru değil: önerme yanlış.</b>';
    h+='<br>Değili: <b>'+(c.her?'Bazı':'Her')+' n ∈ '+c.E[0]+' için '+c.P.ng+'.</b> → '+(truth?'yanlış':'doğru')+' (önermenin değeri '+(truth?'D':'Y')+', değilininki '+(truth?'Y':'D')+')';}
  if(NQ.all){const T=c.ns.filter((n,i)=>c.vals[i]);h+='<br>Doğru olduğu eleman sayısı: '+T.length+' / '+N+(T.length&&T.length<=22?' → doğruluk kümesi {'+T.map(fmtN).join(', ')+'}':T.length?'':' → doğruluk kümesi ∅');}
  $('#nqOut').innerHTML=h;}
['#nqQ','#nqP','#nqE'].forEach(s=>$(s).addEventListener('change',nqClr));$('#nqRun').onclick=nqRun;$('#nqAll').onclick=nqAll;$('#nqClr').onclick=nqClr;
function stopAll(){if(NQ.timer){nqFinish();nqDraw();}}
"""

# Venn işlemleri ve bölgeleri (0 dışarı, 1 yalnız A, 2 ortak, 3 yalnız B)
VOPS=[["A ∪ B",[1,2,3]],["A ∩ B",[2]],["A \\ B",[1]],["B \\ A",[3]],["A′",[0,3]],["B′",[0,1]],["(A ∪ B)′",[0]],["A′ ∩ B′",[0]],["(A ∩ B)′",[0,1,3]],["A′ ∪ B′",[0,1,3]],["(A \\ B) ∪ (B \\ A)",[1,3]],["A",[1,2]],["B",[2,3]],["E",[0,1,2,3]],["∅",[]]]
SIM=SIM.replace('__VCA__',J(list(VCA))).replace('__VCB__',J(list(VCB))).replace('__VR__',str(VR)).replace('__VOPS__',J(VOPS))

# ---------------- Sayısal ve mantıksal doğrulamalar ----------------
def isprime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def inset(x,ivs):
    return any((lo is None or x>lo or (x==lo and lc)) and (hi is None or x<hi or (x==hi and hc)) for (lo,lc,hi,hc) in ivs)
GRID=[Fr(k,8) for k in range(-120,121)]
def same(f,ivs,grid=GRID):
    for x in grid: assert f(x)==inset(x,ivs),(x,ivs)
    return True
IMP=lambda p,q:(not p) or q
# Venn işlem tablosu: her A, B özelliği çifti için bölge seçimi = küme işlemi
E20=set(range(1,21))
VPY=[lambda n:n%2==0,lambda n:n%2==1,lambda n:n%3==0,isprime,lambda n:int(math.isqrt(n))**2==n,lambda n:n<10,lambda n:n%5==0,lambda n:12%n==0]
OPF={"A ∪ B":lambda A,B:A|B,"A ∩ B":lambda A,B:A&B,"A \\ B":lambda A,B:A-B,"B \\ A":lambda A,B:B-A,"A′":lambda A,B:E20-A,"B′":lambda A,B:E20-B,"(A ∪ B)′":lambda A,B:E20-(A|B),"A′ ∩ B′":lambda A,B:(E20-A)&(E20-B),"(A ∩ B)′":lambda A,B:E20-(A&B),"A′ ∪ B′":lambda A,B:(E20-A)|(E20-B),"(A \\ B) ∪ (B \\ A)":lambda A,B:(A-B)|(B-A),"A":lambda A,B:A,"B":lambda A,B:B,"E":lambda A,B:E20,"∅":lambda A,B:set()}
def regof(n,A,B): return 2 if (n in A and n in B) else 1 if n in A else 3 if n in B else 0
# Venn yerleşimi (JS ile aynı ızgara): her bölgede yeterli yer var mı?
def slots():
    s={0:0,1:0,2:0,3:0}; labs=[(24,30),(62,54),(338,54)]
    for y in range(22,281,20):
        for x in range(22,381,20):
            if any(math.hypot(x-a,y-b)<20 for (a,b) in labs): continue
            da=math.hypot(x-VCA[0],y-VCA[1]); db=math.hypot(x-VCB[0],y-VCB[1])
            if abs(da-VR)<10 or abs(db-VR)<10: continue
            s[2 if (da<VR and db<VR) else 1 if da<VR else 3 if db<VR else 0]+=1
    return s
SL=slots()
for fa in VPY:
    for fb in VPY:
        A={n for n in E20 if fa(n)}; B={n for n in E20 if fb(n)}
        for name,regs in VOPS: assert OPF[name](A,B)=={n for n in E20 if regof(n,A,B) in regs},name
        for r in range(4): assert sum(1 for n in E20 if regof(n,A,B)==r)<=SL[r],(r,SL)
assert [x for x in range(1,21) if VPY[4](x)]==[1,4,9,16] and [x for x in range(1,21) if VPY[7](x)]==[1,2,3,4,6,12]
# 3.1-3.2
assert [x for x in range(0,10) if x<5]==[0,1,2,3,4] and [x for x in range(-10,11) if x*x==4]==[-2,2] and [x for x in range(0,10) if x+3==1]==[]
assert [k for k in range(-5,6) if -1<=k<3]==[-1,0,1,2]
import itertools
assert len([c for r in range(4) for c in itertools.combinations('abc',r)])==8==2**3
# 3.3 örnek
E10=set(range(1,11)); A={x for x in E10 if x%2==0}; B={x for x in E10 if x%3==0}
assert A=={2,4,6,8,10} and B=={3,6,9} and A|B=={2,3,4,6,8,9,10} and A&B=={6} and A-B=={2,4,8,10} and B-A=={3,9}
assert E10-A=={1,3,5,7,9} and E10-(A|B)=={1,5,7} and len(A|B)==len(A)+len(B)-len(A&B)==7
# 3.4 aralıklar: A = [−1, 3), B = (1, 5]
fA=lambda x:-1<=x<3; fB=lambda x:1<x<=5
same(lambda x:fA(x) and fB(x),[(1,False,3,False)]); same(lambda x:fA(x) or fB(x),[(-1,True,5,True)])
same(lambda x:fA(x) and not fB(x),[(-1,True,1,True)]); same(lambda x:fB(x) and not fA(x),[(3,True,5,True)])
same(lambda x:not fA(x),[(None,False,-1,False),(3,True,None,False)])
same(lambda x:not(-1<=x and x<3),[(None,False,-1,False),(3,True,None,False)])
# 3.5 mutlak değer gösterimi
same(lambda x:abs(x-3)<1,[(2,False,4,False)]); same(lambda x:abs(x+2)<=3,[(-5,True,1,True)])
same(lambda x:abs(x-3)<=4,[(-1,True,7,True)]); same(lambda x:abs(x-3)<4,[(-1,False,7,False)]); assert Fr(-1+7,2)==3 and Fr(7-(-1),2)==4
same(lambda x:abs(x-3)>1,[(None,False,2,False),(4,False,None,False)]); assert abs(Fr(7,2)-3)<1 and not abs(Fr(21,5)-3)<1
assert abs(5-2)==3==abs(-1-2)
# Genel tablo (a, r örnekleri)
for a in [Fr(k,2) for k in range(-6,7)]:
    for r in [Fr(1,2),1,Fr(5,2),3]:
        same(lambda x:abs(x-a)<r,[(a-r,False,a+r,False)]); same(lambda x:abs(x-a)<=r,[(a-r,True,a+r,True)])
        same(lambda x:abs(x-a)>r,[(None,False,a-r,False),(a+r,False,None,False)]); same(lambda x:abs(x-a)>=r,[(None,False,a-r,True),(a+r,True,None,False)])
# Uzaklık simülasyonu görevleri (a, r, ilişki) -> hedef aralık
same(lambda x:abs(x-2)<5,[(-3,False,7,False)]); same(lambda x:abs(x+2)<=3,[(-5,True,1,True)])
same(lambda x:abs(x-2)>2,[(None,False,0,False),(4,False,None,False)]); same(lambda x:abs(x+1)>=3,[(None,False,-4,True),(2,True,None,False)])
same(lambda x:abs(x-Fr(3,2))<1,[(Fr(1,2),False,Fr(5,2),False)])
for (a,r) in [(2,5),(-2,3),(2,2),(-1,3),(Fr(3,2),1)]: assert -6<=a<=6 and Fr(1,2)<=r<=5 and (2*a).denominator==1 and (2*r).denominator==1
# 3.6-3.8 önermeler
assert isprime(7) and 2+3!=6 and 0<1 and 2<3   # [0, 1] ⊂ (−1, 2)
for x in range(-20,21): assert (x>5)!=(x<=5) and IMP(x>3,x>1)
assert not IMP(2>1,2>3)
assert [x for x in range(-10,11) if x*x==9]==[-3,3]
TT=[(p,q) for p in (True,False) for q in (True,False)]
assert [p and q for p,q in TT]==[True,False,False,False] and [p or q for p,q in TT]==[True,True,True,False]
assert [p!=q for p,q in TT]==[False,True,True,False] and [IMP(p,q) for p,q in TT]==[True,False,True,True] and [p==q for p,q in TT]==[True,False,False,True]
for p,q in TT: assert (not(p and q))==((not p) or (not q)) and (not(p or q))==((not p) and (not q)) and IMP(p,q)==IMP(not q,not p)
assert IMP(not 1>3, not 1>1) is True and IMP(1>3,1>1)   # örnek değerler
assert not all(IMP(x>1,x>3) for x in range(-5,6)) and all(IMP(not x>1,not x>3) for x in range(-5,6))
# 3.9-3.10 niceleyiciler
assert all(isprime(n*n+n+41) for n in range(0,40)) and 40*40+40+41==1681==41*41 and not isprime(1681) and 41*41+41+41==41*43
assert [n*n+n+41 for n in (0,1,2,3,10,20)]==[41,43,47,53,151,461] and all(isprime(v) for v in [41,43,47,53,151,461])
assert all((n*(n+1))%2==0 for n in range(-100,101))
assert any(isprime(p) and p%2==0 for p in range(1,30)) and [p for p in range(1,30) if isprime(p) and p%2==0]==[2]
assert all(x*x>=0 for x in GRID) and 0 not in [n for n in range(0,5) if n>0]
# 3.11 işlem özellikleri
assert 5-3!=3-5 and 2-5==-3 and (1+1)**2!=1**2+1**2
for a in range(-6,7):
    for b in range(-6,7):
        assert a*a-b*b==(a-b)*(a+b) and IMP(a*b==0,a==0 or b==0)
assert 0*7==0 and not (0==0 and 7==0) and [a for a in range(-5,6) if a*a==a]==[0,1]
assert 1+2*3==7 and (1+2)*(1+3)==12
# Günlük yaşam
assert 25+18-10==33 and 40-33==7 and 25-10==15 and 18-10==8 and 15+8==23 and 15+10+8+7==40 and 33-23==10
pw={'bisiklet':(True,False),'izmit41':(False,True),'korfez2026':(True,True),'kedi':(False,False)}
for w,(p,q) in pw.items(): assert (len(w)>=8)==p and any(ch.isdigit() for ch in w)==q
assert len('bisiklet')==8 and len('izmit41')==7 and len('korfez2026')==10 and len('kedi')==4
D=[Fr(997,100),Fr(1004,100),Fr(1006,100),Fr(995,100),Fr(994,100)]
assert [abs(d-10) for d in D]==[Fr(3,100),Fr(4,100),Fr(6,100),Fr(5,100),Fr(6,100)]
assert [abs(d-10)<=Fr(5,100) for d in D]==[True,True,False,True,False]
assert [IMP(p,q) for p,q in [(True,True),(True,False),(False,False),(False,True)]]==[True,False,True,True]
assert (False==True) is False   # (4) p ⇔ q: Y ⇔ D yanlış
# Çözümlü örnekler
E12=set(range(1,13)); A={x for x in E12 if 12%x==0}; B={x for x in E12 if x%2==1}
assert A=={1,2,3,4,6,12} and B=={1,3,5,7,9,11} and A&B=={1,3} and A|B=={1,2,3,4,5,6,7,9,11,12} and len(A|B)==10==6+6-2
assert A-B=={2,4,6,12} and B-A=={5,7,9,11} and E12-A=={5,7,8,9,10,11} and E12-(A|B)=={8,10} and len(A)+len(E12-A)==12
p=math.isqrt(16)**2==16 and 4>=0; q=-3>=0; r=(0<1 and 2<3)
assert p and not q and r and not(p and q) and (p or q) and not IMP(p,q) and IMP(q,r) and (p==r) and (not(p and q)) and ((not p) or (not q))
fA=lambda x:abs(x-1)<=3; fB=lambda x:2<x<6
same(fA,[(-2,True,4,True)]); same(lambda x:fA(x) and fB(x),[(2,False,4,True)]); same(lambda x:fA(x) or fB(x),[(-2,True,6,False)])
same(lambda x:fA(x) and not fB(x),[(-2,True,2,True)]); same(lambda x:fB(x) and not fA(x),[(4,False,6,False)])
same(lambda x:not fA(x),[(None,False,-2,False),(4,False,None,False)]); same(lambda x:abs(x-1)>3,[(None,False,-2,False),(4,False,None,False)])
assert [k for k in range(-10,11) if fA(k)]==[-2,-1,0,1,2,3,4]
assert Fr(1,2)**2<=Fr(1,2) and not Fr(1,2)**2>Fr(1,2) and not 0*0>0 and not 1*1>1 and 2*2>2
assert all(x*x>x for x in GRID if x>1) and not all(x*x>x for x in GRID)
for a in range(-4,5):
    for b in range(-4,5):
        for c in range(-4,5):
            assert (a+b*c==(a+b)*(a+c))==(a==0 or a+b+c==1)
            assert (a+b)*(a+c)-(a+b*c)==a*(a+b+c-1)
assert 2+(-1)*0==2==(2-1)*(2+0)
U=set(range(0,12))
for (A_,B_,C_) in [({1,2,3},{2,4,6},{3,6,9}),({0,5},{5,7},{1,5,7,11}),(set(),{1},{2})]:
    assert A_|(B_&C_)==(A_|B_)&(A_|C_) and A_&(B_|C_)==(A_&B_)|(A_&C_)
fP=lambda x:-1<=x<5; fQ=lambda x:abs(x-2)<=3
same(fQ,[(-1,True,5,True)]); assert all(IMP(fP(x),fQ(x)) for x in GRID) and not IMP(fQ(5),fP(5)) and fQ(5) and not fP(5)
same(lambda x:not fP(x),[(None,False,-1,False),(5,True,None,False)]); assert [x for x in GRID if fQ(x) and not fP(x)]==[5]
# Aralıklı tekrar
same(lambda x:x>=-2 and x<3,[(-2,True,3,False)]); same(lambda x:x>=-2 or x<3,[(None,False,None,False)])
assert [x for x in range(-10,11) if abs(x-2)==3]==[-1,5]
assert math.isqrt(2*8)**2==16 and 4==math.isqrt(16)
# Test
E10=set(range(1,11)); A={x for x in E10 if isprime(x)}; B={x for x in E10 if x%2==1}
assert A=={2,3,5,7} and B=={1,3,5,7,9} and A&B=={3,5,7} and A|B=={1,2,3,5,7,9}
same(lambda x:abs(x-3)<1,[(2,False,4,False)]); same(lambda x:abs(x+3)<1,[(-4,False,-2,False)])
assert 18+12-5==25 and 30-25==5 and 30-18-12==0 and 30-(18+12-2*5)==10
same(lambda x:(-2<=x<5) and not (1<x<=7),[(-2,True,1,True)]); same(lambda x:(-2<=x<5) and (1<x<=7),[(1,False,5,False)]); same(lambda x:(1<x<=7) and not(-2<=x<5),[(5,True,7,True)])
assert isprime(2) and 2%2==0 and isprime(3) and 3%2==1
p=math.isqrt(9)**2==9; q=False   # π ∉ ℚ
assert (p or q) and not (p and q) and not IMP(p,q) and not (p==q)
same(lambda x:abs(x-Fr(24,10))<=Fr(1,10),[(Fr(23,10),True,Fr(25,10),True)])
# Q9: taralı bölge {0, 1} = B′
for fa in VPY:
    for fb in VPY:
        A={n for n in E20 if fa(n)}; B={n for n in E20 if fb(n)}
        assert {n for n in E20 if regof(n,A,B) in (0,1)}==E20-B
assert sorted(dict(VOPS)["B′"])==[0,1] and sorted(dict(VOPS)["A \\ B"])==[1] and sorted(dict(VOPS)["(A ∪ B)′"])==[0] and sorted(dict(VOPS)["A′"])==[0,3]
assert not IMP(0*7==0,(0==0 and 7==0)) and not IMP((-3)**2==9,-3==3)
fA=lambda x:abs(x-2)<=3; same(fA,[(-1,True,5,True)])
AG=[x for x in GRID if fA(x)]
assert all(x*x<=25 for x in AG) and not all(x>=0 for x in AG) and not any(x*x>25 for x in AG) and not all(x*x>=1 for x in AG)
for p in (True,False): assert IMP(p,True)   # Q12: q doğruyken kural her durumda sağlanır
# Açık uçlu 13
fA=lambda x:abs(x+1)<4; fB=lambda x:0<=x<=6
same(fA,[(-5,False,3,False)]); same(lambda x:fA(x) and fB(x),[(0,True,3,False)]); same(lambda x:fA(x) or fB(x),[(-5,False,6,True)])
same(lambda x:fA(x) and not fB(x),[(-5,False,0,False)]); same(lambda x:not fB(x),[(None,False,0,False),(6,False,None,False)])
assert [k for k in range(-10,11) if fA(k) and fB(k)]==[0,1,2]; same(lambda x:abs(x-3)<=3,[(0,True,6,True)])
# Açık uçlu 14
assert all((n*n+n)%2==0 for n in range(0,200)) and (1*1+1)%2==0 and all((n*n+1)%2==0 for n in range(1,200,2))
P_,Q_=True,False; assert not(P_ and Q_) and (P_ or Q_) and IMP(Q_,P_)
# Niceleyici avcısı: metinde anılan sonuçlar
assert [n for n in range(0,51) if not isprime(n*n+n+41)][0]==40
assert [n for n in range(1,21) if isprime(n) and n%2==0]==[2] and [n for n in range(1,21) if n%3==0 and n%6!=0][0]==3
assert [n for n in range(1,21) if math.isqrt(n*n+1)**2==n*n+1]==[] and [n for n in range(0,51) if math.isqrt(n*n+1)**2==n*n+1]==[0]
assert [n for n in range(1,21) if not 2**n>n*n][0]==2

# ---------------- Yapı denetimleri ----------------
mc=[q for q in QUIZ_L if not q.get("open")]
assert len(QUIZ_L)==14 and len(mc)==12 and sum(1 for q in QUIZ_L if q.get("open"))==2
assert all(q.get("ans") and q.get("e") for q in QUIZ_L if q.get("open"))
assert sum(1 for q in QUIZ_L if q.get("tag")=="bağlam")>=3
assert all(q["a"]==0 and len(q["o"])==4 and len(set(q["o"]))==4 and q["e"] for q in mc+MINI_L) and len(MINI_L)==3
plain=lambda s:_html.unescape(re.sub(r'<[^>]+>','',s))
longest=sum(1 for q in mc if all(len(plain(q["o"][0]))>len(plain(o)) for o in q["o"][1:]))
assert longest<=4, longest
print('Doğru seçeneğin en uzun olduğu soru sayısı:',longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get("tag")=="bağlam"))
for bad in ['Ali Han','{{']: assert bad not in SEC+MINI+QUIZ+SIM
# Program sınırı: mutlak değer testte yalnız aralık ↔ uzaklık okuma/yazma (3, 8, 11 ve açık uçlu 13); "çöz" yok
ABSQ=[i for i,q in enumerate(QUIZ_L) if '|' in json.dumps(q,ensure_ascii=False)]
assert ABSQ==[2,7,10,12], ABSQ
assert all('çöz' not in QUIZ_L[i]["s"] for i in ABSQ)
# Fen lisesi derinliği (2ⁿ alt küme, karşıt/ters, ≡) test, mini ve hatırlatma sorularına girmez
for term in ['2<sup>n</sup>','2ⁿ','alt küme sayısı','karşıt','≡','doğruluk tablosu']:
    assert term not in MINI+QUIZ, term
assert SEC.count('<div class="t">Fen lisesi derinliği (program dışı)</div>')==2
SIMS=SEC.count('class="sim"')
assert SIMS==5 and SEC.count('Bu simülasyon neyi gösteriyor?')==SIMS and SEC.count('class="hint"')==SIMS
t1=SEC.split('id="t1"')[1].split('id="t2"')[0]; t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2 and t3.count('<b>Bilgi:</b>')>=5
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and 'H12' in t8 and 'Hafta 10' in t8
CODES=['MAT.9.1.4','MAT.9.1.2']
CRUMB='Matematik · Tema 1 Sayılar · Hafta 9 · '+', '.join(CODES)
assert all(c in CRUMB and c in t1 for c in CODES) and 'Program çıktıları' in t1 and 'Ünite' not in CRUMB+SEC
# HTML metninde çıplak "<" kalmasın (etiket dışı)
for blk in [SEC]+[q["s"] for q in QUIZ_L+MINI_L]+[o for q in mc+MINI_L for o in q["o"]]+[q["e"] for q in QUIZ_L+MINI_L]+[q["ans"] for q in QUIZ_L if q.get("open")]:
    assert not re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]

OUT='mat-h09.html'
build({'TITLE':'Matematik 9 · Hafta 9 · Kümeler ve Önermeler','CRUMB':CRUMB,'SUBTITLE':'Küme dili, aralığın mutlak değerle gösterimi, bağlaçlar, niceleyiciler ve önermenin değili','PALETTE':PALETTES['mat'],'FOOT':'Fen Lisesi 9 · Matematik · Tema 1 · Hafta 9','KEY':'ah9-mat-h09','PACKAGE':'Matematik 9 · Tema 1 · Hafta 9 · Kümeler ve önermeler','PAKET':'mat-h09','HAFTA':'9','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'vnInit();udDraw();odInit();aiDraw();nqInit();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
