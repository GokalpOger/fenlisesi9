import json, os, re, html as _html
from fractions import Fraction as Fr
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
INF=None

# ---------------- Çözücü (Fraction): |a x + b| rel (m x + c) ----------------
def absolve(a,b,m,c,rel):
    """Çözüm kümesi: [(lo, lo_kapalı, hi, hi_kapalı)], lo/hi None = sonsuz. Tek nokta: lo == hi."""
    a,b,m,c=map(Fr,(a,b,m,c))
    h=lambda x:abs(a*x+b)-(m*x+c)
    ok={'=':lambda v:v==0,'<':lambda v:v<0,'≤':lambda v:v<=0,'>':lambda v:v>0,'≥':lambda v:v>=0}[rel]
    cr=set()
    for p,q in ((a-m,b-c),(a+m,b+c),(a,b)):
        if p!=0: cr.add(-q/p)
    xs=sorted(cr); pc=[]
    if not xs: pc.append(('iv',INF,INF,ok(h(Fr(0)))))
    else:
        pc.append(('iv',INF,xs[0],ok(h(xs[0]-1))))
        for i,x in enumerate(xs):
            pc.append(('pt',x,x,ok(h(x))))
            nx=xs[i+1] if i<len(xs)-1 else INF
            pc.append(('iv',x,nx,ok(h((x+nx)/2 if nx is not INF else x+1))))
    out=[];cur=None
    for t,lo,hi,inn in pc:
        if inn:
            if cur is None: cur=[lo,True,hi,True] if t=='pt' else [lo,False,hi,False]
            else: cur[2],cur[3]=hi,(t=='pt')
        elif cur is not None: out.append(tuple(cur));cur=None
    if cur is not None: out.append(tuple(cur))
    # örnekleyerek denetle
    for k in range(-400,401):
        x=Fr(k,20)
        inside=any((lo is INF or x>lo or (x==lo and lc)) and (hi is INF or x<hi or (x==hi and hc)) for lo,lc,hi,hc in out)
        assert inside==ok(h(x)),(a,b,m,c,rel,x)
    return out
def ivs(out):
    """Kümeyi metin olarak yaz (sayfadaki gösterimle aynı)."""
    if not out: return '∅'
    if all(lo is not INF and lo==hi for lo,lc,hi,hc in out): return '{'+', '.join(nf(lo) for lo,_,_,_ in out)+'}'
    S=[]
    for lo,lc,hi,hc in out:
        if lo is INF and hi is INF: S.append('ℝ');continue
        S.append(('(' if not lc else '[')+('−∞' if lo is INF else nf(lo))+', '+('∞' if hi is INF else nf(hi))+(']' if hc else ')'))
    return ' ∪ '.join(S)
def nf(v):
    v=Fr(v)
    if v.denominator==1: s=str(v.numerator)
    elif v.denominator in (2,4,5,10,20): s=('%g'%float(v))
    else: s=('-' if v<0 else '')+'%d/%d'%(abs(v.numerator),v.denominator)
    return s.replace('.',',').replace('-','−')
S=lambda a,b,m,c,rel:ivs(absolve(a,b,m,c,rel))

# ---------------- Statik grafik (test sorusu 8) ----------------
def vsvg(polys,xr,yr,pts=(),label='Grafik',W=320,H=250):
    L,R,T,B=30,10,12,26
    X=lambda x:L+(Fr(x)-xr[0])/(xr[1]-xr[0])*(W-L-R)
    Y=lambda y:H-B-(Fr(y)-yr[0])/(yr[1]-yr[0])*(H-T-B)
    f=lambda v:'%.1f'%float(v)
    o=['<svg viewBox="0 0 %d %d" width="%d" class="k11fig" role="img" aria-label="%s">'%(W,H,W,label)]
    for x in range(xr[0],xr[1]+1):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" class="k11grid"/>'%(f(X(x)),f(Y(yr[0])),f(X(x)),f(Y(yr[1]))))
        if x%2==0: o.append('<text x="%s" y="%s" text-anchor="middle" class="k11tk">%s</text>'%(f(X(x)),f(H-B+15),nf(x)))
    for y in range(yr[0],yr[1]+1):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" class="k11grid"/>'%(f(X(xr[0])),f(Y(y)),f(X(xr[1])),f(Y(y))))
        if y%2==0 and y!=0: o.append('<text x="%s" y="%s" text-anchor="end" class="k11tk">%s</text>'%(f(L-4),f(Y(y)+4),nf(y)))
    o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" class="k11ax"/>'%(f(X(xr[0])),f(Y(0)),f(X(xr[1])),f(Y(0))))
    o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" class="k11ax"/>'%(f(X(0)),f(Y(yr[0])),f(X(0)),f(Y(yr[1]))))
    for pl,cls,lab,lx,ly in polys:
        o.append('<polyline points="%s" class="%s"/>'%(' '.join(f(X(x))+','+f(Y(y)) for x,y in pl),cls))
        if lab: o.append('<text x="%s" y="%s" class="k11lb">%s</text>'%(f(X(lx)),f(Y(ly)),lab))
    for (x,y,lab) in pts:
        o.append('<circle cx="%s" cy="%s" r="4.5" class="k11pt"/>'%(f(X(x)),f(Y(y))))
        o.append('<text x="%s" y="%s" class="k11lb">%s</text>'%(f(X(x)+6),f(Y(y)-8),lab))
    o.append('</svg>')
    return ''.join(o)
# y = |x − 1| ve y = 0,5x + 1 (kesişimler (0, 1) ve (4, 3)); formüller soruda verilmez
FIG_Q8=vsvg([([(-3,4),(1,0),(7,6)],'k11v','y = |f(x)|',Fr(-3,1),Fr(9,2)),([(-3,Fr(-1,2)),(7,Fr(9,2))],'k11g','y = g(x)',Fr(9,2),Fr(5,2))],(-3,7),(-1,7),pts=[(0,1,'(0, 1)'),(4,3,'(4, 3)')],label='V biçimli y = |f(x)| grafiği ile y = g(x) doğrusu (0, 1) ve (4, 3) noktalarında kesişiyor')

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Mutlak değerli denklem ve eşitsizlikler: V ile doğru buluşunca</h1>
  <p class="lead">7. haftada |x|'in V biçimli grafiğini, 8. haftada doğrusal denklem ve eşitsizlikleri, geçen hafta da işaret tablosunu gördün. Bu hafta üçünü birleştiriyoruz: |2x − 4| = 6, |2x − 4| &lt; 6, |2x − 4| ≤ x + 1 gibi soruları cebirle ve grafikle çözüp cevabı aralık gösterimiyle yazacağız.</p>
  <div class="card"><p>Mutlak değer bir <b>uzaklıktır</b>. |f(x)| &lt; k, "f(x) sıfıra k'den yakın" demektir ve çözüm tek bir aralık olur. |f(x)| &gt; k ise "k'den uzak" demektir; çözüm iki parçaya ayrılır. Sağ taraf sabit değil de g(x) olunca yeni bir durum doğar: g(x) negatifse mutlak değer ona eşit olamaz. Bu yüzden bulduğun adayları kontrol edeceksin.</p></div>
  <div class="box life"><div class="t">Merak sorusu</div>Ucuz bir mutfak tartısının hatası, tartılan gerçek kütlenin %10'unu geçmiyor. Tartı 198 g gösteriyor. Gerçek kütle hangi aralıkta? Bu aralık 198'in iki yanına eşit mi uzanır? Soru bir mutlak değer eşitsizliğidir: |198 − x| ≤ 0,1x. 3. sekmeden sonra kendin çözebileceksin; tam çözüm 4. sekmede.</div>
  <div class="box def"><div class="t">Program çıktıları</div><b>MAT.9.2.3</b> Doğrusal fonksiyonlarla ifade edilebilen denklem ve eşitsizlikler içeren problem çözebilme<br><b>MAT.9.2.2</b> Gerçek sayılarda m(x) = ± |ax ± b| ± c (a, b, c ∈ ℝ, a ≠ 0) şeklinde tanımlı mutlak değer fonksiyonlarının nitel özelliklerini incelemek için doğrusal fonksiyonlara bağlı analojik akıl yürütebilme<p class="k11s">Öne çıkan adımlar: bileşenleri (grafik, cebirsel temsil, işaret) belirleme · temsiller arası dönüşüm · strateji oluşturup çözme · çözümü doğrulama · stratejileri karşılaştırma · |h(x)|'in parçalı gösterimi.</p></div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (Tema 2 · Nicelikler ve Değişimler · 6 ders saati)</div>|f(x)| = k, |f(x)| &lt; k, |f(x)| &gt; k biçimlerini çözmek ve k ≤ 0 durumlarını açıklamak · |f(x)| = g(x)'te g(x) ≥ 0 koşuluyla adayları elemek · |f(x)| ≤ g(x)'i çift taraflı, parçalı ve grafikle çözüp yolları karşılaştırmak · çözüm kümesini aralıkla yazmak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan (H10): işaret tablosu</b><p>2x − 4'ün sıfırı 2'dir; a = 2 &gt; 0 olduğundan x &lt; 2 iken negatif, x &gt; 2 iken pozitif. Bu yüzden |2x − 4|, x ≥ 2 iken 2x − 4, x &lt; 2 iken −2x + 4'tür: V'nin iki kolu.</p></div>
    <div class="card"><b>2 hafta önce (H9): aralığın mutlak değerle gösterimi</b><p>|x − a| &lt; r ⇔ a − r &lt; x &lt; a + r: a'ya uzaklığı r'den küçük sayılar. Bu hafta içerideki x − a yerine 2x − 4 gibi bir doğrusal ifade gelecek.</p></div>
    <div class="card"><b>3 hafta önce (H8): yön ve bağlaç</b><p>Negatif sayıyla çarpınca ya da bölünce eşitsizlik yön değiştirir. "Ve" kesişim, "veya" birleşim verir. Bu hafta "arada" çözümler "ve", "dışarıda" çözümler "veya" ile yazılacak.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 |f(x)| = k: iki denklem</h3>
  <p>|f(x)|, f(x) sayısının sıfıra uzaklığıdır. Sıfıra uzaklığı k olan iki sayı vardır: k ve −k. Bu yüzden k &gt; 0 için:</p>
  <div class="formula"><div class="m">|f(x)| = k ⇔ f(x) = k veya f(x) = −k</div><div class="why">İki doğrusal denklem çözülür; çözüm kümesi ikisinin birleşimidir.</div></div>
  <p>Örnek: |2x − 4| = 6. 2x − 4 = 6 ise x = 5; 2x − 4 = −6 ise x = −1. Çözüm kümesi {−1, 5}. Kontrol: |6| = |−6| = 6 ✓.</p>
  <div class="sim">
    <h3>V ile yatay doğru: |ax + b| ve k</h3>
    <div class="hint">Mavi V, y = |ax + b|; kesikli doğru içerideki y = ax + b. Sarı doğru y = k: kaydırıcıyla ya da sağdaki sarı tutamağı sürükleyerek taşı. Bağıntıyı seç; x ekseninde yeşil kalın parça çözüm kümesidir. "Oynat" k'yi −3'ten 8'e tarar: çözüm sayısı nerede değişiyor?</div>
    <div class="ctrl">
      <label>a <input type="range" id="saA" min="-3" max="3" step="0.5" value="2"><output id="saAo">2</output></label>
      <label>b <input type="range" id="saB" min="-6" max="6" step="1" value="-4"><output id="saBo">−4</output></label>
      <label>k <input type="range" id="saK" min="-3" max="8" step="0.5" value="6"><output id="saKo">6</output></label>
    </div>
    <div class="ctrl"><span class="k11seg" id="saRel"></span><button type="button" id="saRun">▶ Oynat: k'yi tara</button></div>
    <div class="svgwrap"><svg id="saSvg" viewBox="0 0 400 330" role="img" aria-label="y = |ax + b| grafiği ve y = k doğrusu"><g id="saG"></g><circle id="saH" r="13" class="k11h"/></svg></div>
    <div class="readout k11ro" id="saOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Denklemin çözümlerinin V ile yatay doğrunun kesişimlerinin apsisleri olduğunu. k &gt; 0'da iki, k = 0'da tek (tepe), k &lt; 0'da hiç kesişim yoktur. &lt; seçince çözüm, V'nin doğrunun altında kaldığı tek bir aralıktır; &gt; seçince üstte kalan iki parçadır.</div>
  <p>Grafikte V'nin iki kolu, geçen haftanın işaret tablosundan gelir: x ≥ 2 iken y = 2x − 4, x &lt; 2 iken y = −2x + 4. Tepe (2, 0), iki çözümün tam ortasındadır: (−1 + 5) / 2 = 2.</p>
  <div class="box def"><div class="t">k'nin işareti</div>k &gt; 0: iki çözüm · k = 0: tek denklem f(x) = 0, tek çözüm (|2x − 4| = 0 → x = 2) · k &lt; 0: çözüm yok (∅), çünkü uzaklık negatif olamaz.</div>

  <h3>3.2 |f(x)| &lt; k: arada</h3>
  <p>|f(x)| &lt; k (k &gt; 0), f(x)'in sıfıra uzaklığının k'den küçük olduğunu söyler: f(x), −k ile k'nin <b>arasındadır</b>.</p>
  <div class="formula"><div class="m">|f(x)| &lt; k ⇔ −k &lt; f(x) &lt; k &nbsp;·&nbsp; |f(x)| ≤ k ⇔ −k ≤ f(x) ≤ k</div><div class="why">Çift taraflı eşitsizlikte (H8) üç tarafa aynı işlem yapılır; negatif sayıya bölünce iki yön birden döner.</div></div>
  <p>|2x − 4| &lt; 6 → −6 &lt; 2x − 4 &lt; 6 → (4 ekle) −2 &lt; 2x &lt; 10 → (2'ye böl) −1 &lt; x &lt; 5. Çözüm kümesi <b>(−1, 5)</b>; ≤ olsaydı [−1, 5]. Uçlar, 3.1'deki denklemin çözümleridir.</p>
  <div class="box def"><div class="t">Uzaklık okuması (H9)</div>|2x − 4| = 2|x − 2| olduğundan |2x − 4| &lt; 6 ⇔ |x − 2| &lt; 3: 2'ye uzaklığı 3'ten küçük sayılar. Merkez 2, yarıçap 3: (2 − 3, 2 + 3) = (−1, 5).</div>

  <h3>3.3 |f(x)| &gt; k: dışarıda</h3>
  <p>|f(x)| &gt; k, f(x)'in sıfıra k'den uzak olduğunu söyler: f(x) ya k'den büyüktür ya da −k'den küçüktür. Bu iki bölge ayrıdır ve "veya" ile birleşir.</p>
  <div class="formula"><div class="m">|f(x)| &gt; k ⇔ f(x) &lt; −k veya f(x) &gt; k</div><div class="why">"Ve" yazmak hatadır: hiçbir sayı aynı anda −6'dan küçük ve 6'dan büyük olamaz.</div></div>
  <p>|2x − 4| &gt; 6 → 2x − 4 &lt; −6 veya 2x − 4 &gt; 6 → x &lt; −1 veya x &gt; 5. Çözüm kümesi <b>(−∞, −1) ∪ (5, ∞)</b>; ≥ olsaydı (−∞, −1] ∪ [5, ∞). Bu küme, [−1, 5] kümesinin tümleyenidir: her x, |2x − 4| ≤ 6 ile |2x − 4| &gt; 6'dan tam birini sağlar.</p>
  <table>
    <tr><th>Sağ taraf k ≤ 0 iken</th><th>Çözüm kümesi</th><th>Neden?</th></tr>
    <tr><td>|2x − 4| &lt; −2 ya da |2x − 4| &lt; 0</td><td>∅</td><td>Uzaklık negatif bir sayıdan ya da 0'dan küçük olamaz.</td></tr>
    <tr><td>|2x − 4| ≤ 0</td><td>{2}</td><td>Yalnız 2x − 4 = 0 iken sağlanır.</td></tr>
    <tr><td>|2x − 4| &gt; 0</td><td>(−∞, 2) ∪ (2, ∞)</td><td>Tepe noktası dışında her x.</td></tr>
    <tr><td>|2x − 4| &gt; −2 ya da |2x − 4| ≥ 0</td><td>ℝ</td><td>Her uzaklık 0 ya da pozitiftir.</td></tr>
  </table>

  <h3>3.4 |f(x)| = g(x): koşul ve kontrol</h3>
  <p>Sağ taraf bir fonksiyon olunca aynı iki durumu yazarız. Ama mutlak değer negatif olamaz; önce <b>koşul</b> gelir: g(x) ≥ 0.</p>
  <div class="formula"><div class="m">|f(x)| = g(x) ⇔ g(x) ≥ 0 ve (f(x) = g(x) veya f(x) = −g(x))</div><div class="why">İki durumdan gelen her aday koşulla ya da yerine koyarak kontrol edilir.</div></div>
  <ol class="steps">
    <li>|2x − 4| = 3x − 1 için koşul: 3x − 1 ≥ 0 → <b>x ≥ 1/3</b>.<div class="why">Bu aralığın dışındaki bir aday, eşitliğin sağında negatif sayı verir.</div></li>
    <li>Durum 1: 2x − 4 = 3x − 1 → x = −3. −3 &lt; 1/3: <b>elenir</b>.<div class="why">Kontrol: |2 · (−3) − 4| = 10, ama 3 · (−3) − 1 = −10.</div></li>
    <li>Durum 2: 2x − 4 = −(3x − 1) → 5x = 5 → x = 1 ≥ 1/3 ✓.<div class="why">|2 − 4| = 2 ve 3 · 1 − 1 = 2.</div></li>
    <li>Çözüm kümesi <b>{1}</b>.<div class="why">Grafikte doğru V'yi tek noktada keser. Eğimi (3) V'nin kollarınınkinden (±2) dik olan bir doğru V'yi en çok bir kez kesebilir.</div></li>
  </ol>

  <h3>3.5 |f(x)| ≤ g(x): üç yol</h3>
  <p>|f(x)| ≤ g(x), 3.2'deki "arada" fikridir; yalnız sınırlar artık sabit değildir:</p>
  <div class="formula"><div class="m">|f(x)| ≤ g(x) ⇔ −g(x) ≤ f(x) ≤ g(x)</div><div class="why">İki eşitsizlik "ve" ile bağlıdır: ayrı ayrı çözülür, kesişim alınır. g(x) &lt; 0 olan x'ler kendiliğinden düşer.</div></div>
  <p>Örnek: |2x − 4| ≤ x + 1.</p>
  <div class="grid2">
    <div class="card"><b>1. yol: çift taraflı</b><p>−(x + 1) ≤ 2x − 4 → 3 ≤ 3x → x ≥ 1. 2x − 4 ≤ x + 1 → x ≤ 5. Kesişim: <b>[1, 5]</b>.</p></div>
    <div class="card"><b>2. yol: parçalı (işaret tablosu)</b><p>x ≥ 2: 2x − 4 ≤ x + 1 → x ≤ 5 → [2, 5]. x &lt; 2: −2x + 4 ≤ x + 1 → x ≥ 1 → [1, 2). Birleşim: [1, 5].</p></div>
  </div>
  <p><b>3. yol, grafik:</b> V'nin doğrunun altında kaldığı x'ler. Kesişimler (1, 2) ve (5, 6), yani |2x − 4| = x + 1'in kökleri, uç noktalardır. |2x − 4| &gt; x + 1 ise V doğrunun üstündedir: (−∞, 1) ∪ (5, ∞).</p>
  <div class="box warn"><div class="t">Hangi yol?</div>Sabit k varken çift taraflı yazım en kısasıdır. g(x) varken de çalışır. Parçalı yol her zaman güvenlidir ama iki alt soru çözdürür. Grafik sonucu doğrular. Hangisini seçersen seç, uç noktaları yerine koyarak kontrol et.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 class="k11h3">1 · Telefon: önerilen kullanım sıcaklığı</h3>
    <p><b>Durum:</b> Bir telefonun kılavuzu, 0 °C ile 35 °C arasındaki ortamlarda kullanılmasını öneriyor. İzmit'te bir kış sabahı hava −3 °C.</p>
    <p><b>Kavramla bağ:</b> Kapalı aralık, ortasına uzaklıkla yazılır: orta (0 + 35) / 2 = 17,5, yarıçap 17,5. Koşul |T − 17,5| ≤ 17,5.</p>
    <p><b>Analiz:</b> T = −3 için |−3 − 17,5| = 20,5 &gt; 17,5. Koşul sağlanmaz.</p>
    <p><b>Sonuç:</b> −3 °C önerilen aralığın dışında. Tek bir mutlak değer eşitsizliği iki sınırı birden taşır.</p></div>
  <div class="card"><h3 class="k11h3">2 · Bisiklet: telsizle haberleşme</h3>
    <p><b>Durum:</b> Sahil yolunda bir bisikletli 0. km'den saatte 20 km, ikincisi aynı anda 6. km'den saatte 12 km hızla aynı yöne gidiyor. Telsizleri en çok 2 km uzaktan haberleşiyor.</p>
    <p><b>Kavramla bağ:</b> Konumlar 20t ve 6 + 12t (t saat). Aradaki uzaklık d(t) = |20t − (6 + 12t)| = |8t − 6|. Haberleşme koşulu |8t − 6| ≤ 2.</p>
    <p><b>Analiz:</b> −2 ≤ 8t − 6 ≤ 2 → 4 ≤ 8t ≤ 8 → 0,5 ≤ t ≤ 1.</p>
    <p><b>Sonuç:</b> Telsizler 30. dakikada bağlanır, 60. dakikada kopar. Arada, 45. dakikada (8t − 6 = 0) arkadaki bisikletli öndekine yetişir.</p></div>
  <div class="card"><h3 class="k11h3">3 · Mutfak: hatalı tartı (merak sorusu)</h3>
    <p><b>Durum:</b> Tartının hatası gerçek kütle x'in %10'unu geçmiyor; tartı 198 g gösteriyor.</p>
    <p><b>Kavramla bağ:</b> Hata |198 − x|, sınır 0,1x: |f(x)| ≤ g(x) biçimi.</p>
    <p><b>Analiz:</b> −0,1x ≤ 198 − x ≤ 0,1x. Sağ: 198 ≤ 1,1x → x ≥ 180. Sol: 0,9x ≤ 198 → x ≤ 220. Kontrol: |198 − 180| = 18 = 0,1 · 180 ✓, |198 − 220| = 22 = 0,1 · 220 ✓.</p>
    <p><b>Sonuç:</b> Gerçek kütle [180, 220] g aralığında. Aralık 198'e göre simetrik değil (18 g aşağı, 22 g yukarı), çünkü sınır sabit değil, x ile büyüyor.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Aday kök denetleyici: |f(x)| ve g(x)</h3>
    <div class="hint">a, b ile f(x) = ax + b'yi; m, c ile g(x) = mx + c'yi kur. Mavi V, y = |f(x)|; sarı doğru g. Kesikli doğrular y = f(x) ve y = −f(x): adaylar bunların g ile kesişimlerinden çıkar. Yeşil ✓ geçerli, kırmızı ✗ elenen aday. Bağıntıyı değiştir: yeşil parça çözüm kümesi.</div>
    <div class="ctrl">
      <label>a <input type="range" id="sbA" min="-3" max="3" step="0.5" value="2"><output id="sbAo">2</output></label>
      <label>b <input type="range" id="sbB" min="-6" max="6" step="1" value="-4"><output id="sbBo">−4</output></label>
      <label>m <input type="range" id="sbM" min="-3" max="3" step="0.5" value="1"><output id="sbMo">1</output></label>
      <label>c <input type="range" id="sbC" min="-6" max="8" step="1" value="1"><output id="sbCo">1</output></label>
    </div>
    <div class="ctrl"><span class="k11seg" id="sbRel"></span></div>
    <div class="svgwrap"><svg id="sbSvg" viewBox="0 0 400 340" role="img" aria-label="y = |f(x)|, y = g(x) ve aday kökler"><g id="sbG"></g></svg></div>
    <div class="readout k11ro" id="sbOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>|f(x)| = g(x)'in iki durumunun, V'nin kollarını <b>uzatan</b> iki doğruyu g ile kesiştirdiğini. Kesişim x ekseninin altındaysa (g &lt; 0) aday V'nin üstünde değildir ve elenir. Eşitsizliklerde çözüm, V'nin doğrunun altında ya da üstünde kaldığı x'lerdir; uçlar geçerli adaylardır.</div>
  <div class="sim">
    <h3>Aralık kurucu: çözüm kümesini sayı doğrusunda kur</h3>
    <div class="hint">Her görevde bir eşitsizlik var. Önce biçimi seç: arada, dışarıda, ∅ ya da ℝ. Arada ve dışarıda için p ve q kaydırıcılarıyla uçları, sonra uçların dahil olup olmadığını seç. Sayı doğrusu seçtiğin kümeyi gösterir. "Denetle"ye bas; ilk yanlışta ipucu, ikincide doğru cevap gelir.</div>
    <div class="ctrl"><b id="scTask"></b></div>
    <div class="ctrl"><span class="sub">Biçim:</span><span class="k11seg" id="scTip"></span></div>
    <div class="ctrl">
      <label>p <input type="range" id="scP" min="-8" max="8" step="0.5" value="-2"><output id="scPo">−2</output></label>
      <label>q <input type="range" id="scQ" min="-8" max="8" step="0.5" value="2"><output id="scQo">2</output></label>
    </div>
    <div class="ctrl"><span class="sub">Uçlar:</span><span class="k11seg" id="scUc"></span></div>
    <div class="ctrl"><button type="button" id="scChk">Denetle</button><button type="button" class="alt" id="scNext">Sonraki →</button><button type="button" class="alt" id="scRst">↺ Sıfırla</button></div>
    <div class="svgwrap"><svg id="scSvg" viewBox="0 0 400 110" role="img" aria-label="Sayı doğrusunda seçilen küme"></svg></div>
    <div class="readout k11ro" id="scOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Mutlak değer eşitsizliklerinin dört tür çözüm kümesi verdiğini: "&lt; k" ve "≤ k" tek aralık (arada), "&gt; k" ve "≥ k" iki parça (dışarıda); sağ taraf negatifse ∅ ya da ℝ. Uçlar eşitliğin çözümleridir ve yalnız ≤, ≥ iken dahildir.</div>
  <div class="box life"><div class="t">Fen lisesi uygulaması (*): elektronik tablo</div>Programın Tema 2 için fen liselerinde zorunlu tuttuğu elektronik tablo etkinliği. A2'ye −3, A3'e <kbd>=A2+0,5</kbd> yaz ve A22'ye kadar kopyala. B2'ye <kbd>=MUTLAK(2*A2-4)</kbd>, C2'ye <kbd>=A2+1</kbd>, D2'ye <kbd>=EĞER(B2&lt;=C2;1;0)</kbd> yaz ve aşağı kopyala (İngilizce ayarlı tablolarda ABS, IF ve virgül). 1) D sütununda 1 olan satırlar hangi x'ler? 3.5'teki [1, 5] ile karşılaştır. 2) C2'yi <kbd>=6</kbd> yapıp kopyala: 1'ler hangi eşitsizliğin çözümü? 3) Tablo neden çözüm kümesini kanıtlamaz?</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Aday kök denetleyicide f(x) = 2x − 4 kalsın, g(x) = −x + 5 yap (m = −1, c = 5). Kaç aday var, kaçı geçerli? &nbsp; 2) Aynı f ile m = 2, c = 0 seç. Neden tek aday çıktı? &nbsp; 3) Aralık kurucuda |0,5x − 1| ≥ 1 görevinde uçlar neden dahil?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 class="k11h3">Temel · |3x + 6| = 9 denklemini çöz</h3>
    <ol class="steps"><li>İki durum: 3x + 6 = 9 <b>veya</b> 3x + 6 = −9.<div class="why">Sıfıra uzaklığı 9 olan sayılar 9 ve −9'dur; 9 &gt; 0 olduğu için iki durum var.</div></li><li>3x = 3 → <b>x = 1</b>; 3x = −15 → <b>x = −5</b>.<div class="why">Her durum sıradan bir doğrusal denklemdir.</div></li><li>Kontrol: |9| = 9 ✓, |−9| = 9 ✓. Çözüm kümesi <b>{−5, 1}</b>.<div class="why">Tepe x = −2'dir; çözümlerin ortası (−5 + 1) / 2 = −2. V simetriktir.</div></li></ol></div>
  <div class="card"><h3 class="k11h3">Temel · |5 − 2x| &lt; 7 eşitsizliğini çöz</h3>
    <ol class="steps"><li>Arada: <b>−7 &lt; 5 − 2x &lt; 7</b>.<div class="why">"&lt; k" sıfıra k'den yakın demektir.</div></li><li>5 çıkar: −12 &lt; −2x &lt; 2.<div class="why">Üç tarafa aynı işlem.</div></li><li>−2'ye böl, <b>iki yön de döner</b>: 6 &gt; x &gt; −1.<div class="why">Negatif sayıya bölmek sıralamayı ters çevirir (H8).</div></li><li>Çözüm kümesi <b>(−1, 6)</b>.<div class="why">Kontrol: x = 0 için 5 &lt; 7 ✓; x = 6 için |−7| = 7 &lt; 7 sağlanmaz, uç dahil değil.</div></li></ol></div>
  <div class="card"><h3 class="k11h3">Orta · |x − 4| = 0,5x + 1 denklemini çöz</h3>
    <ol class="steps"><li>Koşul: 0,5x + 1 ≥ 0 → <b>x ≥ −2</b>.<div class="why">Mutlak değer negatif bir sayıya eşit olamaz.</div></li><li>Durum 1: x − 4 = 0,5x + 1 → 0,5x = 5 → <b>x = 10</b> ✓.<div class="why">10 ≥ −2. Kontrol: |6| = 6 = 0,5 · 10 + 1.</div></li><li>Durum 2: x − 4 = −0,5x − 1 → 1,5x = 3 → <b>x = 2</b> ✓.<div class="why">Kontrol: |−2| = 2 = 0,5 · 2 + 1.</div></li><li>Çözüm kümesi <b>{2, 10}</b>.<div class="why">Doğrunun eğimi (0,5), V'nin kollarınınkinden (±1) yatık; doğru V'yi iki kez kesebilir.</div></li></ol></div>
  <div class="card"><h3 class="k11h3">Orta · |x − 3| &lt; 2x − 3 eşitsizliğini iki yolla çöz</h3>
    <ol class="steps"><li>1. yol: −(2x − 3) &lt; x − 3 &lt; 2x − 3.<div class="why">"Arada" fikri; sınırlar fonksiyon.</div></li><li>Sol: −2x + 3 &lt; x − 3 → x &gt; 2. Sağ: x − 3 &lt; 2x − 3 → x &gt; 0. Kesişim <b>(2, ∞)</b>.<div class="why">"Ve" ile bağlı iki koşulun ikisi de sağlanmalı.</div></li><li>2. yol: x ≥ 3 için x − 3 &lt; 2x − 3 → x &gt; 0 → [3, ∞); x &lt; 3 için 3 − x &lt; 2x − 3 → x &gt; 2 → (2, 3).<div class="why">x − 3'ün işareti x = 3'te değişir; her parçada mutlak değer kalkar.</div></li><li>Birleşim yine <b>(2, ∞)</b>.<div class="why">İki yol aynı sonucu verdi. Kontrol: x = 2 için 1 &lt; 1 sağlanmaz; x = 3 için 0 &lt; 3 ✓.</div></li></ol></div>
  <div class="card"><h3 class="k11h3">Fen lisesi · |2x − 6| &gt; x eşitsizliğini çöz ve grafikle yorumla</h3>
    <ol class="steps"><li>Dışarıda: 2x − 6 &gt; x <b>veya</b> 2x − 6 &lt; −x.<div class="why">"&gt; g(x)" için iki ayrı bölge, "veya" ile.</div></li><li>x &gt; 6 veya 3x &lt; 6 → x &lt; 2.<div class="why">Her parça ayrı çözülür.</div></li><li>Çözüm kümesi <b>(−∞, 2) ∪ (6, ∞)</b>.<div class="why">x &lt; 0 iken sağ taraf negatiftir ve |…| ≥ 0 olduğundan eşitsizlik kendiliğinden sağlanır; bu x'ler zaten kümede.</div></li><li>Grafik: y = x doğrusu V'yi (2, 2) ve (6, 6)'da keser; V bu iki noktanın dışında doğrunun üstündedir.<div class="why">Kontrol: x = 4 için |2| = 2 &gt; 4 sağlanmaz ✓.</div></li></ol></div>
  <div class="card"><h3 class="k11h3">Fen lisesi · |2x − m| ≤ n eşitsizliğinin çözüm kümesi [−3, 7] ise m ve n kaçtır?</h3>
    <ol class="steps"><li>Arada: m − n ≤ 2x ≤ m + n → <b>(m − n) / 2 ≤ x ≤ (m + n) / 2</b>.<div class="why">−n ≤ 2x − m ≤ n; m ekle, 2'ye böl.</div></li><li>Uçları eşitle: m − n = −6 ve m + n = 14.<div class="why">(m − n) / 2 = −3 ve (m + n) / 2 = 7.</div></li><li>Toplayınca 2m = 8 → <b>m = 4</b>, <b>n = 10</b>.<div class="why">Kontrol: |2x − 4| ≤ 10 → −10 ≤ 2x − 4 ≤ 10 → −3 ≤ x ≤ 7 ✓.</div></li><li>Yorum: m / 2 = 2 aralığın ortası, n / 2 = 5 yarı uzunluğu.<div class="why">|2x − 4| ≤ 10 ⇔ |x − 2| ≤ 5: uzaklık okuması (H9).</div></li></ol></div>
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
    <div class="card"><b>Sabit k ile</b>k &gt; 0: |f(x)| = k ⇔ f(x) = ±k; |f(x)| &lt; k ⇔ −k &lt; f(x) &lt; k (arada, tek aralık); |f(x)| &gt; k ⇔ f(x) &lt; −k veya f(x) &gt; k (dışarıda, iki parça). Uçlar yalnız ≤ ve ≥ iken dahil.</div>
    <div class="card"><b>k ≤ 0 iken</b>|f(x)| = k: k &lt; 0 ise ∅, k = 0 ise f(x) = 0. |f(x)| &lt; k ∅; |f(x)| &gt; k ℝ (k = 0'da f'nin sıfırı hariç).</div>
    <div class="card"><b>Sağ tarafta g(x)</b>|f(x)| = g(x): koşul g(x) ≥ 0, iki durum, adayları kontrol et. |f(x)| ≤ g(x) ⇔ −g(x) ≤ f(x) ≤ g(x); |f(x)| ≥ g(x) ⇔ f(x) ≤ −g(x) veya f(x) ≥ g(x).</div>
    <div class="card"><b>Grafik ve strateji</b>Çözüm kümesi, V'nin doğrunun altında (≤) ya da üstünde (≥) kaldığı x'lerdir; uçlar kesişimlerin apsisleri. Çift taraflı yazım kısa, parçalı yol güvenli, grafik doğrulayıcıdır.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>|f(x)| = k'de yalnız f(x) = k'yi çözüp f(x) = −k durumunu unutmak.</li>
    <li>|f(x)| &gt; k çözümünü "ve" ile ya da −k &lt; f(x) &lt; k diye yazmak; doğrusu "veya", iki parça.</li>
    <li>Çift taraflı eşitsizlikte negatif sayıya bölünce yalnız bir yönü çevirmek.</li>
    <li>|f(x)| = g(x)'te adayları g(x) ≥ 0 koşuluyla kontrol etmemek.</li>
    <li>Grafikten okurken kesişimlerin y değerlerini uç almak; çözüm kümesi x'lerden oluşur.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div><b>Hafta 12 · Doğrusal modelleme ve problem çözme:</b> parçalı gösterimli fonksiyonlar (ısıtılan buz verisi, tarifeler), arz-talep denge fiyatı, grafik kesişimi ile çözüm kümesi, çözüm stratejilerinin karşılaştırılması ve elektronik tablo. Bu haftanın "V'nin altı, doğrunun üstü" okuması orada iki tarifeyi karşılaştırırken iş başında. Tema 2'nin ara değerlendirmesi AD-2, 12. haftadan sonra gelecek ve 5–12. haftaları kapsayacak.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# ---------------- Aralıklı tekrar ----------------
MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> x &lt; 3 için |3x − 9| ifadesi hangisine eşittir?","o":["9 − 3x","3x − 9","3x + 9","−3x − 9"],"a":0,"e":"3x − 9'un sıfırı 3; a = 3 &gt; 0 olduğundan x &lt; 3 iken 3x − 9 negatiftir ve mutlak değer işaretini değiştirir: −(3x − 9) = 9 − 3x. 3x − 9, x ≥ 3 için geçerli koldur; 3x + 9 ve −3x − 9 parantezi açarken işaret hatasıdır. Bu hafta: işaret tablosu V'nin iki kolunu verir."},
 {"s":"<span class='tag'>2 hafta önce</span> {x ∈ ℝ : |x + 2| ≤ 5} kümesi hangisidir?","o":["[−7, 3]","[−3, 7]","(−7, 3)","(−∞, −7] ∪ [3, ∞)"],"a":0,"e":"|x + 2| = |x − (−2)|: −2'ye uzaklığı en çok 5 olan sayılar, −2 − 5 = −7 ile −2 + 5 = 3 arası, uçlar dahil. [−3, 7] merkezi 2 almaktır; açık aralık ≤'yi &lt; okumaktır; son seçenek \"dışarısı\"dır. Bu hafta içerideki x + 2 yerine 2x − 4 gibi ifadeler gelecek."},
 {"s":"<span class='tag'>Köprü · H7</span> f(x) = 2|x − 1| − 4 fonksiyonunun grafiği x eksenini hangi noktalarda keser?","o":["x = −1 ve x = 3","x = 1 ve x = 3","x = −3 ve x = 1","Yalnız x = 3"],"a":0,"e":"2|x − 1| − 4 = 0 → |x − 1| = 2 → x − 1 = 2 veya x − 1 = −2 → x = 3 veya x = −1. Tepe (1, −4) x ekseninin altında, kollar yukarı: iki kesişim. \"Yalnız 3\" negatif durumu unutmaktır; diğerleri işaret ya da tepe karışıklığıdır. Bu hafta bu iki durumlu çözüm |f(x)| = k'nin kalbi."}]

# ---------------- Test ----------------
QUIZ_L=[
 {"s":"|4x − 2| = 10 denkleminin çözüm kümesi hangisidir?","o":["{−2, 3}","{3}","{−3, 2}","{−2, 2}"],"a":0,"e":"4x − 2 = 10 → x = 3; 4x − 2 = −10 → 4x = −8 → x = −2. Kontrol: |10| = |−10| = 10. {3} negatif durumu unutmaktır; {−3, 2} içerideki −2'yi +2 almaktır; {−2, 2} yalnız 4x = ±8 yazıp ilk durumu yanlış çözmektir."},
 {"s":"|3x − 3| ≤ 6 eşitsizliğinin çözüm kümesi hangisidir?","o":["[−1, 3]","(−1, 3)","[−3, 1]","(−∞, −1] ∪ [3, ∞)"],"a":0,"e":"−6 ≤ 3x − 3 ≤ 6 → −3 ≤ 3x ≤ 9 → −1 ≤ x ≤ 3. ≤ olduğu için uçlar dahil. Açık aralık uçları atmaktır; [−3, 1] 3 eklemek yerine çıkarmaktır; son seçenek \"&gt;\" eşitsizliğinin kümesidir."},
 {"s":"|2x + 3| ≥ 7 eşitsizliğinin çözüm kümesi hangisidir?","o":["(−∞, −5] ∪ [2, ∞)","[−5, 2]","(−∞, −5) ∪ (2, ∞)","(−∞, −2] ∪ [5, ∞)"],"a":0,"e":"2x + 3 ≤ −7 veya 2x + 3 ≥ 7 → x ≤ −5 veya x ≥ 2. [−5, 2] \"arada\" yazmaktır (≤ için doğru olurdu); açık uçlar ≥'deki eşitliği atmaktır; son seçenek 3'ü çıkarmak yerine eklemektir."},
 {"tag":"bağlam","s":"Bir kek tarifi, fırın sıcaklığının |T − 175| ≤ 15 koşulunu sağlamasını istiyor (T: °C). Aşağıdaki sıcaklıklardan hangisi bu koşulu <b>sağlamaz</b>?","o":["195 °C","160 °C","175 °C","190 °C"],"a":0,"e":"|T − 175| ≤ 15 ⇔ 160 ≤ T ≤ 190. |195 − 175| = 20 &gt; 15: sağlamaz. 160 ve 190 uçlardır ve ≤ olduğu için dahildir (|−15| = |15| = 15); 175 merkezdir."},
 {"s":"|3x − 6| = x + 2 denkleminin köklerinin toplamı kaçtır?","o":["5","4","6","3"],"a":0,"e":"Koşul x + 2 ≥ 0. 3x − 6 = x + 2 → x = 4; 3x − 6 = −(x + 2) → 4x = 4 → x = 1. İki aday da koşulu sağlar: |6| = 6, |−3| = 3. Toplam 5. 4 yalnız ilk durumu almaktır; 6, −(x + 2)'yi −x + 2 yazıp x = 2 bulmaktır; 3, ikinci durumda x = −1 gibi işaret hatasıdır."},
 {"s":"Bir öğrenci |2x − 1| = x − 2 denklemini şöyle çözüyor: 2x − 1 = x − 2 → x = −1; 2x − 1 = −(x − 2) → x = 1; \"Çözüm kümesi {−1, 1}.\" Bu çözüm için hangisi doğrudur?","o":["İki aday da x − 2 ≥ 0 koşulunu sağlamaz; çözüm kümesi ∅","Çözüm doğrudur; çözüm kümesi {−1, 1}","Yalnız x = 1 çözümdür, çünkü pozitiftir","Yalnız x = −1 çözümdür, çünkü ilk durumdan gelir"],"a":0,"e":"Koşul x ≥ 2. x = −1: |−3| = 3 ama x − 2 = −3; x = 1: |1| = 1 ama x − 2 = −1. İki aday da elenir: ∅. Adayın kendisinin pozitif olması yetmez; sağ tarafın (g(x)) negatif olmaması gerekir."},
 {"tag":"bağlam","s":"Kocaeli'de bir apartmanın su deposunda pompa arızalanınca su yüksekliği h(t) = 80 − 5t cm oluyor (t saat). Deponun sensörü, yüksekliğin 50 cm'ye uzaklığı en çok 10 cm iken, yani |h(t) − 50| ≤ 10 iken \"normal\" gösteriyor. Sensör hangi zaman aralığında \"normal\" gösterir?","o":["4 ≤ t ≤ 8","t ≤ 4 veya t ≥ 8","−8 ≤ t ≤ −4","14 ≤ t ≤ 18"],"a":0,"e":"|30 − 5t| ≤ 10 → −10 ≤ 30 − 5t ≤ 10 → −40 ≤ −5t ≤ −20 → (−5'e böl, yön döner) 8 ≥ t ≥ 4. Kontrol: h(4) = 60, h(8) = 40. \"Veya\" dışarısıdır; negatif değerler bölmede yönü çevirmemektir; 14–18, 50'yi çıkarmadan |80 − 5t| ≤ 10 çözmektir."},
 {"s":"Grafikte y = |f(x)| (V) ile y = g(x) (doğru) çizilmiştir; kesişim noktaları (0, 1) ve (4, 3)'tür."+FIG_Q8+"|f(x)| &gt; g(x) eşitsizliğinin çözüm kümesi hangisidir?","o":["(−∞, 0) ∪ (4, ∞)","(0, 4)","[0, 4]","(−∞, 1) ∪ (3, ∞)"],"a":0,"e":"|f(x)| &gt; g(x): V'nin doğrunun üstünde kaldığı x'ler, iki kesişimin dışı. Kesişimlerde eşitlik var, &gt; olduğu için uçlar dahil değil. (0, 4) ve [0, 4] V'nin altta kaldığı yerdir; son seçenek kesişimlerin y değerlerini uç almaktır."},
 {"s":"|2x − 7| &lt; 5 eşitsizliğini sağlayan kaç tam sayı vardır?","o":["4","6","5","9"],"a":0,"e":"−5 &lt; 2x − 7 &lt; 5 → 2 &lt; 2x &lt; 12 → 1 &lt; x &lt; 6: 2, 3, 4, 5, yani 4 tam sayı. 6, uçları (1 ve 6) da saymaktır; 5 bir ucu saymaktır; 9, 2'ye bölmeden 2x'in arasındaki tam sayıları (3, …, 11) saymaktır."},
 {"s":"|x + 1| &lt; 5 − x eşitsizliğinin çözüm kümesi hangisidir?","o":["(−∞, 2)","(−6, 2)","(−3, 2)","∅"],"a":0,"e":"−(5 − x) &lt; x + 1 &lt; 5 − x. Sol: x − 5 &lt; x + 1, yani −5 &lt; 1: her x için doğru. Sağ: 2x &lt; 4 → x &lt; 2. Kesişim (−∞, 2). Kontrol: x = −10 için 9 &lt; 15 ✓. (−6, 2), −(5 − x) yerine −5 yazmaktır; (−3, 2), −(5 − x)'i −5 − x açmaktır; ∅, sol tarafın x'siz çıkmasını \"çözüm yok\" sanmaktır."},
 {"tag":"bağlam","s":"Sahil yolunda bir bisikletli 0. km'den saatte 15 km, bir koşucu aynı anda 9. km'den saatte 6 km hızla aynı yöne gidiyor. t saat sonra konumları 15t ve 9 + 6t km'dir. Aralarındaki uzaklığın, koşucunun o ana kadar koştuğu yola (6t km) eşit olduğu anlar hangileridir?","o":["0,6 saat ve 3 saat sonra","Yalnız 3 saat sonra","Yalnız 0,6 saat sonra","Yalnız 1 saat sonra"],"a":0,"e":"Uzaklık |15t − (9 + 6t)| = |9t − 9|. |9t − 9| = 6t, koşul 6t ≥ 0. 9t − 9 = 6t → t = 3; 9t − 9 = −6t → t = 0,6. Kontrol: t = 0,6'da |−3,6| = 3,6 = 6 · 0,6; t = 3'te 18 = 18. \"Yalnız\" seçenekleri bir durumu unutmaktır; 1 saat, uzaklığın 0 olduğu (yetişme) andır."},
 {"s":"|ax − 6| &gt; 12 eşitsizliğinin çözüm kümesi (−∞, −2) ∪ (6, ∞) ise a kaçtır?","o":["3","−3","2","6"],"a":0,"e":"ax − 6 &gt; 12 veya ax − 6 &lt; −12 → ax &gt; 18 veya ax &lt; −6. a &gt; 0 ise x &gt; 18/a ve x &lt; −6/a: 18/a = 6 ve −6/a = −2, ikisinden de a = 3. a &lt; 0 ise eşitlikler a = −9 ve a = −1 verir; çelişir. Kontrol: |3x − 6| &gt; 12 → x &gt; 6 veya x &lt; −2 ✓. a = −3 küme (−∞, −6) ∪ (2, ∞) verir."},
 {"open":True,"s":"|2x − 5| ≤ x + 2 eşitsizliği veriliyor. a) x + 2 &lt; 0 olan x'lerin neden çözüm olamayacağını açıkla. b) Eşitsizliği −g(x) ≤ f(x) ≤ g(x) yazarak çöz ve aralıkla yaz. c) Aynı eşitsizliği 2x − 5'in işaretine göre iki parçada çözerek sonucu doğrula. d) |2x − 5| = x + 2 denkleminin köklerini bul; grafikte ne anlama geldiklerini söyle. e) |2x − 5| &gt; x + 2'nin çözüm kümesini yaz.","ans":"a) |2x − 5| ≥ 0 &gt; x + 2 olur; ≤ sağlanamaz. b) −(x + 2) ≤ 2x − 5 → 3 ≤ 3x → x ≥ 1; 2x − 5 ≤ x + 2 → x ≤ 7; çözüm kümesi [1, 7]. c) x ≥ 2,5: 2x − 5 ≤ x + 2 → x ≤ 7 → [2,5; 7]; x &lt; 2,5: 5 − 2x ≤ x + 2 → x ≥ 1 → [1; 2,5). Birleşim [1, 7] ✓. d) 2x − 5 = x + 2 → x = 7; 2x − 5 = −(x + 2) → x = 1; ikisi de x + 2 ≥ 0'ı sağlar. Grafikte V ile doğrunun kesiştiği (1, 3) ve (7, 9) noktalarının apsisleri, yani çözüm aralığının uçları. e) Tümleyen: (−∞, 1) ∪ (7, ∞).","e":"Mutlak değerin negatif olamayacağı gerekçesi + çift taraflı çözüm ve kesişim + işarete göre parçalı çözüm ve aynı sonuç + denklemin köklerinin aralığın uçları olduğu + tümleyen küme beklenir."},
 {"open":True,"s":"Bir laboratuvar buzdolabının kapısı açık kalınca iç sıcaklık T(t) = 2 + 0,5t °C oluyor (t dakika, 0 ≤ t ≤ 20). İçindeki örnekler |T − 5| ≤ 3 iken güvende. a) |T − 5| ≤ 3 koşulunu T için aralıkla yaz. b) T(t)'yi yerine koyarak koşulu t cinsinden yaz ve çöz; tanım kümesini dikkate al. c) Kapı en geç kaçıncı dakikada kapatılmalı? d) |T(t) − 5| = 1 olan anları bul. e) Örneklerin güvende olmadığı zaman aralığını yaz.","ans":"a) −3 ≤ T − 5 ≤ 3 → 2 ≤ T ≤ 8: [2, 8] °C. b) |0,5t − 3| ≤ 3 → −3 ≤ 0,5t − 3 ≤ 3 → 0 ≤ 0,5t ≤ 6 → 0 ≤ t ≤ 12; tanım kümesi [0, 20] ile kesişim [0, 12]. c) 12. dakikada (T(12) = 8 °C). d) 0,5t − 3 = 1 → t = 8 veya 0,5t − 3 = −1 → t = 4; T(4) = 4 ve T(8) = 6 °C. e) (12, 20]: |0,5t − 3| &gt; 3 ve 0 ≤ t ≤ 20.","e":"Aralık ↔ mutlak değer dönüşümü + yerine koyup çift taraflı çözüm ve tanım kümesiyle kesişim + bağlamda yorum + iki durumlu denklem + tümleyenin tanım kümesi içinde yazılması beklenir."}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# ---------------- Aralık kurucu görevleri ----------------
AK=[{"s":"|x + 3| ≤ 2","t":0,"p":-5,"q":-1,"c":0,"ip":"≤ k: arada. −2 ≤ x + 3 ≤ 2'den 3 çıkar."},
    {"s":"|2x − 1| &gt; 5","t":1,"p":-2,"q":3,"c":1,"ip":"&gt; k: dışarıda. 2x − 1 &lt; −5 veya 2x − 1 &gt; 5."},
    {"s":"|3 − x| &lt; 4","t":0,"p":-1,"q":7,"c":1,"ip":"−4 &lt; 3 − x &lt; 4; −1 ile çarpınca iki yön de döner."},
    {"s":"|x − 1| ≥ −3","t":3,"ip":"Mutlak değer hiçbir zaman negatif değildir; negatif bir sayıyla karşılaştır."},
    {"s":"|2x + 6| &lt; −1","t":2,"ip":"Bir uzaklık negatif bir sayıdan küçük olabilir mi?"},
    {"s":"|0,5x − 1| ≥ 1","t":1,"p":0,"q":4,"c":0,"ip":"0,5x − 1 ≤ −1 veya 0,5x − 1 ≥ 1; ≥ olduğu için uçlar dahil."}]

SIM=r"""
/* --- yardımcılar --- */
document.head.insertAdjacentHTML('beforeend','<style>.svgwrap svg text{paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}.k11seg{display:inline-flex;flex-wrap:wrap;gap:6px;align-items:center}.k11seg button{min-width:46px}.k11ro{display:block}.k11b{font-size:19px}.k11s{margin:6px 0 0;font-size:15px}.k11fb{margin-top:6px;padding:6px 8px;border-radius:6px;background:var(--gold2)}.k11fb.ok{background:var(--ok2)}.k11y{color:var(--ok);font-weight:700}.k11n{color:var(--bad);font-weight:700}.k11h{fill:var(--gold);stroke:var(--paper);stroke-width:3;cursor:grab}.k11h3{margin-top:0}.k11fig{max-width:100%;height:auto;display:block;margin:8px 0}.k11grid{stroke:var(--line);stroke-width:1}.k11ax{stroke:var(--ink);stroke-width:1.6}.k11tk{fill:var(--ink2);font-size:12px}.k11v{fill:none;stroke:var(--navy2);stroke-width:3.5;stroke-linejoin:round}.k11g{fill:none;stroke:var(--gold);stroke-width:3}.k11pt{fill:var(--ink);stroke:var(--paper);stroke-width:1.5}.k11lb{fill:var(--ink);font-size:12px;font-weight:700;paint-order:stroke;stroke:var(--bg);stroke-width:3px}</style>');
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b];}return a;}
function fmtN(v){if(v==null||!isFinite(v))return 'tanımsız';let r=Math.round(v*1000)/1000;if(Object.is(r,-0))r=0;return String(r).replace('.',',').replace('-','−');}
function fracS(n,d){if(d<0){n=-n;d=-d;}const g=gcd(n,d)||1;n/=g;d/=g;return d===1?fmtN(n):(n<0?'−':'')+Math.abs(n)+'/'+d;}
function toFr(v){if(!isFinite(v))return fmtN(v);for(let d=1;d<=64;d++){const n=Math.round(v*d);if(Math.abs(n/d-v)<1e-9)return fracS(n,d);}return fmtN(v);}
function numS(v){return Math.abs(v*20-Math.round(v*20))<1e-9?fmtN(v):toFr(v);}
function lin(a,b,v){v=v||'x';let s='';
  if(Math.abs(a)>1e-12){const A=numS(Math.abs(a));s=(a<0?'−':'')+(A==='1'?'':A.indexOf('/')>=0?'('+A+')':A)+v;}
  if(Math.abs(b)>1e-12||!s){const B=numS(Math.abs(b));s=s?s+(b<0?' − ':' + ')+B:(b<0?'−':'')+B;}
  return s;}
const eqN=(u,v)=>u===v||Math.abs(u-v)<1e-9;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const RELS=['=','<','≤','>','≥'],RELH={'=':'=','<':'&lt;','≤':'≤','>':'&gt;','≥':'≥'};
/* |a x + b| rel (m x + c): aralık listesi {lo,lc,hi,hc}; tek nokta lo === hi */
function absSolve(a,b,m,c,rel){const h=x=>Math.abs(a*x+b)-(m*x+c);
  const ok=v=>rel==='='?Math.abs(v)<1e-9:rel==='<'?v<-1e-9:rel==='≤'?v<=1e-9:rel==='>'?v>1e-9:v>=-1e-9;
  const cr=[];[[a-m,b-c],[a+m,b+c],[a,b]].forEach(([p,q])=>{if(Math.abs(p)>1e-12)cr.push(Math.round(-q/p*1e9)/1e9);});
  const xs=[...new Set(cr)].sort((u,v)=>u-v),pc=[];
  if(!xs.length)pc.push({lo:-Infinity,hi:Infinity,in:ok(h(0))});
  else{pc.push({lo:-Infinity,hi:xs[0],in:ok(h(xs[0]-1))});
    xs.forEach((x,i)=>{const nx=i<xs.length-1?xs[i+1]:Infinity;pc.push({pt:x,in:ok(h(x))});pc.push({lo:x,hi:nx,in:ok(h(nx===Infinity?x+1:(x+nx)/2))});});}
  const out=[];let cur=null;
  pc.forEach(p=>{const isP=p.pt!==undefined;if(p.in){if(!cur)cur=isP?{lo:p.pt,lc:true,hi:p.pt,hc:true}:{lo:p.lo,lc:false,hi:p.hi,hc:false};else{cur.hi=isP?p.pt:p.hi;cur.hc=isP;}}else if(cur){out.push(cur);cur=null;}});
  if(cur)out.push(cur);return out;}
function ivS(iv){if(!iv.length)return '∅';if(iv.every(v=>v.lo===v.hi))return '{'+iv.map(v=>numS(v.lo)).join(', ')+'}';
  return iv.map(v=>v.lo===-Infinity&&v.hi===Infinity?'ℝ':v.lo===v.hi?'{'+numS(v.lo)+'}':(v.lc?'[':'(')+(v.lo===-Infinity?'−∞':numS(v.lo))+', '+(v.hi===Infinity?'∞':numS(v.hi))+(v.hc?']':')')).join(' ∪ ');}
function plot(svg,o){const R=o.root||svg;R.innerHTML='';const W=o.W||400,H=o.H||330,L=40,Rm=12,B=30,T=12;
  const X=x=>L+(x-o.x0)/(o.x1-o.x0)*(W-L-Rm),Y=y=>H-B-(y-o.y0)/(o.y1-o.y0)*(H-T-B),iY=v=>o.y0+(H-B-v)/(H-T-B)*(o.y1-o.y0);
  const ln=css('--line'),ink2=css('--ink2'),ink=css('--ink');
  const cid=svg.id+'Cp',defs=el('defs',{}),cp=el('clipPath',{id:cid});cp.appendChild(el('rect',{x:L,y:T,width:W-L-Rm,height:H-T-B}));defs.appendChild(cp);R.appendChild(defs);
  const nx=Math.round((o.x1-o.x0)/o.sx),ny=Math.round((o.y1-o.y0)/o.sy);
  for(let i=0;i<=nx;i++){const x=o.x0+i*o.sx;R.appendChild(el('line',{x1:X(x),y1:Y(o.y0),x2:X(x),y2:Y(o.y1),stroke:ln,'stroke-width':1}));if(!o.lx||i%o.lx===0)R.appendChild(el('text',{x:X(x),y:H-B+16,'text-anchor':'middle','font-size':'12',fill:ink2},fmtN(x)));}
  for(let i=0;i<=ny;i++){const y=o.y0+i*o.sy;R.appendChild(el('line',{x1:X(o.x0),y1:Y(y),x2:X(o.x1),y2:Y(y),stroke:ln,'stroke-width':1}));if(o.ly!==-1&&(!o.ly||i%o.ly===0))R.appendChild(el('text',{x:L-5,y:Y(y)+4,'text-anchor':'end','font-size':'12',fill:ink2},fmtN(y)));}
  if(o.y0<=0&&o.y1>=0)R.appendChild(el('line',{x1:X(o.x0),y1:Y(0),x2:X(o.x1),y2:Y(0),stroke:ink,'stroke-width':1.6}));
  if(o.x0<=0&&o.x1>=0)R.appendChild(el('line',{x1:X(0),y1:Y(o.y0),x2:X(0),y2:Y(o.y1),stroke:ink,'stroke-width':1.6}));
  const g=el('g',{'clip-path':'url(#'+cid+')'});R.appendChild(g);
  return {X,Y,iY,g,svg:R,o,inX:x=>x>=o.x0-1e-9&&x<=o.x1+1e-9,inY:y=>y>=o.y0-1e-9&&y<=o.y1+1e-9};}
function dot(P,x,y,col,r,lab,dx,dy,open){if(!P.inX(x)||!P.inY(y))return;P.svg.appendChild(el('circle',{cx:P.X(x),cy:P.Y(y),r:r||6,fill:open?css('--paper'):col,stroke:open?col:css('--paper'),'stroke-width':open?2.5:2}));
  if(lab)P.svg.appendChild(el('text',{x:P.X(x)+(dx==null?9:dx),y:P.Y(y)+(dy==null?-8:dy),'text-anchor':dx<0?'end':'start','font-size':'13','font-weight':'700',fill:col},lab));}
function path(P,pts,at){P.g.appendChild(el('path',Object.assign({d:pts.map((q,i)=>(i?'L':'M')+P.X(q[0]).toFixed(1)+' '+P.Y(q[1]).toFixed(1)).join(' '),fill:'none'},at)));}
function vPts(a,b,x0,x1){const p=[[x0,Math.abs(a*x0+b)]];if(Math.abs(a)>1e-12){const v=-b/a;if(v>x0&&v<x1)p.push([v,0]);}p.push([x1,Math.abs(a*x1+b)]);return p;}
/* çözüm kümesini x ekseninde göster */
function drawSet(P,iv,col){const x0=P.o.x0,x1=P.o.x1;iv.forEach(v=>{if(v.lo===v.hi){dot(P,v.lo,0,col,6.5,'',0,0);return;}
  const u=Math.max(v.lo,x0),w=Math.min(v.hi,x1);if(w>u)P.g.appendChild(el('line',{x1:P.X(u),y1:P.Y(0),x2:P.X(w),y2:P.Y(0),stroke:col,'stroke-width':7,'stroke-opacity':.85}));
  if(isFinite(v.lo))dot(P,v.lo,0,col,6,'',0,0,!v.lc);if(isFinite(v.hi))dot(P,v.hi,0,col,6,'',0,0,!v.hc);});}

/* --- V ile yatay doğru --- */
const SA={raf:null,rel:0,P:null};
function saDraw(){const a=+$('#saA').value,b=+$('#saB').value,k=+$('#saK').value,rel=RELS[SA.rel];
  $('#saAo').value=fmtN(a);$('#saBo').value=fmtN(b);$('#saKo').value=fmtN(k);
  const P=plot($('#saSvg'),{root:$('#saG'),H:330,x0:-8,x1:8,y0:-4,y1:12,sx:1,sy:2,lx:2,ly:1});SA.P=P;
  const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),ink2=css('--ink2');
  path(P,[[-8,a*-8+b],[8,a*8+b]],{stroke:ink2,'stroke-width':1.6,'stroke-dasharray':'5 5'});
  path(P,vPts(a,b,-8,8),{stroke:nv,'stroke-width':4,'stroke-linejoin':'round'});
  path(P,[[-8,k],[8,k]],{stroke:gd,'stroke-width':3});
  const iv=absSolve(a,b,0,k,rel);drawSet(P,iv,ok);
  absSolve(a,b,0,k,'=').forEach(v=>{if(v.lo===v.hi)dot(P,v.lo,k,gd,5.5,'',0,0);});
  const hd=$('#saH');hd.setAttribute('cx',P.X(7.3));hd.setAttribute('cy',P.Y(clamp(k,-4,12)));
  const F='|'+lin(a,b)+'|',ks=numS(k),fs=lin(a,b);
  P.svg.appendChild(el('text',{x:48,y:30,'font-size':'14','font-weight':'700',fill:nv},'y = '+F));
  let h='<b class="k11b">'+F+' '+RELH[rel]+' '+ks+'</b><br>';
  if(eqN(a,0))h+='a = 0: '+F+' sabit bir sayı. Bu hafta a ≠ 0 alıyoruz.<br>';
  else if(k<0)h+='k &lt; 0: '+F+' ≥ 0 &gt; '+ks+'. '+(rel==='>'||rel==='≥'?'Her x sağlar.':'Hiçbir x sağlamaz.')+'<br>';
  else if(eqN(k,0))h+='k = 0: '+(rel==='<'?'uzaklık 0\'dan küçük olamaz.':rel==='≥'?'her uzaklık ≥ 0.':rel==='>'?'yalnız '+fs+' = 0 olan x hariç.':'yalnız '+fs+' = 0.')+'<br>';
  else h+=(rel==='='?fs+' = '+ks+' veya '+fs+' = −'+ks:rel==='<'||rel==='≤'?'Arada: −'+ks+' '+RELH[rel]+' '+fs+' '+RELH[rel]+' '+ks:'Dışarıda: '+fs+' '+RELH[rel==='>'?'<':'≤']+' −'+ks+' veya '+fs+' '+RELH[rel]+' '+ks)+'<br>';
  h+='Çözüm kümesi: <b>'+ivS(iv)+'</b>';
  $('#saOut').innerHTML=h;}
function saStop(){if(SA.raf){cancelAnimationFrame(SA.raf);SA.raf=null;}$('#saRun').textContent="▶ Oynat: k'yi tara";}
function saRun(){if(SA.raf){saStop();return;}if(!motionOn()){$('#saK').value=8;saDraw();return;}
  $('#saRun').textContent='⏸ Durdur';let t0=null;const k0=-3,k1=8,dur=6000;
  const st=ts=>{if(t0==null)t0=ts;const f=Math.min(1,Math.max(0,(ts-t0)/dur)),k=Math.round((k0+(k1-k0)*f)*2)/2;if(+$('#saK').value!==k){$('#saK').value=k;saDraw();}
    if(f<1)SA.raf=requestAnimationFrame(st);else{SA.raf=null;saStop();}};SA.raf=requestAnimationFrame(st);}
k5seg($('#saRel'),RELS.map(r=>RELH[r]),0,i=>{SA.rel=i;saDraw();});
['#saA','#saB'].forEach(s=>$(s).addEventListener('input',saDraw));$('#saK').addEventListener('input',()=>{saStop();saDraw();});$('#saRun').onclick=saRun;
k5drag($('#saSvg'),$('#saH'),p=>{if(!SA.P)return;saStop();$('#saK').value=clamp(Math.round(SA.P.iY(p.y)*2)/2,-3,8);saDraw();});

/* --- Aday kök denetleyici --- */
const SB={rel:0};
function sbCase(n,a,b,m,c){/* n=1: f = g, n=2: f = −g */const p=n===1?a-m:a+m,q=n===1?c-b:-c-b,rhs=n===1?lin(m,c):'−('+lin(m,c)+')';
  let h='Durum '+n+': '+lin(a,b)+' = '+rhs+' → ';
  if(Math.abs(p)<1e-12)return {h:h+(Math.abs(q)<1e-12?'her x için doğru (doğrular çakışık).':'çözüm yok (doğrular paralel).'),x:null};
  const x=q/p,gx=m*x+c,ok=gx>=-1e-9;return {x,ok,h:h+'x = '+numS(x)+' · g('+numS(x)+') = '+numS(gx)+(ok?' ≥ 0 <span class="k11y">✓ geçerli</span>':' &lt; 0 <span class="k11n">✗ elenir</span>')};}
function sbDraw(){const a=+$('#sbA').value,b=+$('#sbB').value,m=+$('#sbM').value,c=+$('#sbC').value,rel=RELS[SB.rel];
  $('#sbAo').value=fmtN(a);$('#sbBo').value=fmtN(b);$('#sbMo').value=fmtN(m);$('#sbCo').value=fmtN(c);
  const C1=sbCase(1,a,b,m,c),C2=sbCase(2,a,b,m,c);
  const ys=[C1,C2].filter(C=>C.x!==null&&C.x>=-6&&C.x<=8).map(C=>m*C.x+c);
  const y0=Math.min(-8,4*Math.floor((Math.min(0,...ys)-2)/4)),y1=Math.max(12,4*Math.ceil((Math.max(0,...ys)+2)/4)),sy=(y1-y0)>48?8:(y1-y0)>24?4:2;
  const P=plot($('#sbSvg'),{root:$('#sbG'),H:340,x0:-6,x1:8,y0:y0,y1:y1,sx:1,sy:sy,lx:2,ly:sy>2?1:2});
  const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),ink2=css('--ink2');
  path(P,[[-6,a*-6+b],[8,a*8+b]],{stroke:ink2,'stroke-width':1.5,'stroke-dasharray':'5 5'});
  path(P,[[-6,-(a*-6+b)],[8,-(a*8+b)]],{stroke:ink2,'stroke-width':1.5,'stroke-dasharray':'2 4'});
  path(P,vPts(a,b,-6,8),{stroke:nv,'stroke-width':4,'stroke-linejoin':'round'});
  path(P,[[-6,m*-6+c],[8,m*8+c]],{stroke:gd,'stroke-width':3});
  const iv=absSolve(a,b,m,c,rel);if(rel!=='=')drawSet(P,iv,ok);
  [C1,C2].forEach(C=>{if(C.x===null)return;const y=m*C.x+c;dot(P,C.x,y,C.ok?ok:bad,7,C.ok?'✓':'✗',8,-8);});
  P.svg.appendChild(el('rect',{x:44,y:15,width:172,height:40,rx:6,fill:css('--paper'),'fill-opacity':.88}));
  P.svg.appendChild(el('text',{x:48,y:30,'font-size':'14','font-weight':'700',fill:nv},'y = |'+lin(a,b)+'|'));
  P.svg.appendChild(el('text',{x:48,y:48,'font-size':'14','font-weight':'700',fill:gd},'g(x) = '+lin(m,c)));
  const G=lin(m,c),F='|'+lin(a,b)+'|';
  let h='<b class="k11b">'+F+' '+RELH[rel]+' '+G+'</b><br>';
  h+='Koşul g(x) ≥ 0: '+(eqN(m,0)?(c>=0?'her x':'hiçbir x'):'x '+(m>0?'≥':'≤')+' '+numS(-c/m))+'<br>'+C1.h+'<br>'+C2.h+'<br>';
  h+=F+' = '+G+' çözüm kümesi: <b>'+ivS(absSolve(a,b,m,c,'='))+'</b>';
  if(rel!=='=')h+='<br>'+F+' '+RELH[rel]+' '+G+' çözüm kümesi: <b>'+ivS(iv)+'</b> (V doğrunun '+(rel==='<'||rel==='≤'?'altında':'üstünde')+')';
  $('#sbOut').innerHTML=h;}
k5seg($('#sbRel'),RELS.map(r=>RELH[r]),0,i=>{SB.rel=i;sbDraw();});
['#sbA','#sbB','#sbM','#sbC'].forEach(s=>$(s).addEventListener('input',sbDraw));

/* --- Aralık kurucu --- */
const AK=__AK__,TIPS=['arada','dışarıda','∅','ℝ'],UCS=['dahil','dahil değil'];
const SC={i:0,tip:0,uc:0,score:0,done:{},tries:0,shown:false};
function scSet(){const t=AK[SC.i],p=+$('#scP').value,q=+$('#scQ').value,cl=SC.uc===0;
  if(SC.tip===2)return [];if(SC.tip===3)return [{lo:-Infinity,lc:false,hi:Infinity,hc:false}];
  if(SC.tip===0)return p<q?[{lo:p,lc:cl,hi:q,hc:cl}]:[];
  return [{lo:-Infinity,lc:false,hi:p,hc:cl},{lo:q,lc:cl,hi:Infinity,hc:false}];}
function scRight(){const t=AK[SC.i];if(SC.tip!==t.t)return false;if(t.t>1)return true;return eqN(+$('#scP').value,t.p)&&eqN(+$('#scQ').value,t.q)&&SC.uc===t.c;}
function scAns(t){return t.t===2?'∅':t.t===3?'ℝ':t.t===0?(t.c?'(':'[')+numS(t.p)+', '+numS(t.q)+(t.c?')':']'):'(−∞, '+numS(t.p)+(t.c?')':']')+' ∪ '+(t.c?'(':'[')+numS(t.q)+', ∞)';}
function scDraw(){const t=AK[SC.i];$('#scPo').value=fmtN(+$('#scP').value);$('#scQo').value=fmtN(+$('#scQ').value);
  $('#scTask').innerHTML='Görev '+(SC.i+1)+'/'+AK.length+': '+t.s+' &nbsp;·&nbsp; Puan '+SC.score+'/'+AK.length;
  const P=plot($('#scSvg'),{W:400,H:110,x0:-8,x1:8,y0:-1,y1:1,sx:1,sy:2,lx:2,ly:-1});
  const nv=css('--navy2'),ok=css('--ok');const S=scSet();drawSet(P,S,nv);
  let h='Seçtiğin küme: <b>'+ivS(S)+'</b>'+(SC.tip===0&&+$('#scP').value>=+$('#scQ').value?' (arada için p &lt; q olmalı)':'');
  $('#scOut').innerHTML=h+(SC.fb||'');}
function scChk(){const t=AK[SC.i],r=scRight();const first=!(SC.i in SC.done);
  if(first&&(r||SC.tries>=1)){SC.done[SC.i]=r&&SC.tries===0;if(SC.done[SC.i])SC.score++;}
  if(r)SC.fb='<div class="k11fb ok"><b>✔ Doğru.</b> '+t.s+' → '+scAns(t)+'</div>';
  else if(SC.tries===0){SC.tries=1;SC.fb='<div class="k11fb"><b>Henüz değil.</b> İpucu: '+t.ip+'</div>';}
  else SC.fb='<div class="k11fb"><b>Doğru cevap:</b> '+scAns(t)+'. '+t.ip+'</div>';
  scDraw();}
function scLoad(i){SC.i=i;SC.tries=0;SC.fb='';SC.tip=0;SC.uc=0;$('#scP').value=-2;$('#scQ').value=2;
  k5seg($('#scTip'),TIPS,0,j=>{SC.tip=j;scDraw();});k5seg($('#scUc'),UCS,0,j=>{SC.uc=j;scDraw();});scDraw();}
function akLoad(){SC.score=0;SC.done={};scLoad(0);}
['#scP','#scQ'].forEach(s=>$(s).addEventListener('input',scDraw));
$('#scChk').onclick=scChk;$('#scNext').onclick=()=>scLoad((SC.i+1)%AK.length);$('#scRst').onclick=akLoad;
function stopAll(){saStop();}
""".replace('__AK__',J(AK))

# ---------------- Sayısal doğrulamalar ----------------
# 3.1
assert S(2,-4,0,6,'=')=='{−1, 5}' and S(2,-4,0,0,'=')=='{2}' and S(2,-4,0,-3,'=')=='∅' and (Fr(-1)+5)/2==2
# 3.2
assert S(2,-4,0,6,'<')=='(−1, 5)' and S(2,-4,0,6,'≤')=='[−1, 5]' and S(1,-2,0,3,'<')=='(−1, 5)'
assert all(abs(2*x-4)==2*abs(x-2) for x in [Fr(k,3) for k in range(-30,31)])
# 3.3
assert S(2,-4,0,6,'>')=='(−∞, −1) ∪ (5, ∞)' and S(2,-4,0,6,'≥')=='(−∞, −1] ∪ [5, ∞)'
assert S(2,-4,0,-2,'<')=='∅' and S(2,-4,0,0,'<')=='∅' and S(2,-4,0,0,'≤')=='{2}' and S(2,-4,0,0,'>')=='(−∞, 2) ∪ (2, ∞)'
assert S(2,-4,0,-2,'>')=='ℝ' and S(2,-4,0,0,'≥')=='ℝ'
# 3.4
assert S(2,-4,3,-1,'=')=='{1}' and 2*(-3)-4==3*(-3)-1 and abs(2*(-3)-4)==10 and 3*(-3)-1==-10 and Fr(1,3)>-3
assert 2*1-4==-(3*1-1) and abs(2-4)==2==3*1-1
# eğim kuralı: |m| > |a| iken en çok bir kesişim; |m| < |a| iken iki olabilir
for a_ in (1,2,3):
    for m_ in [Fr(k,2) for k in range(-8,9)]:
        for b_ in range(-4,5):
            for c_ in range(-4,5):
                n=len(absolve(a_,b_,m_,c_,'='))
                if abs(m_)>a_: assert n<=1
# 3.5
assert S(2,-4,1,1,'≤')=='[1, 5]' and S(2,-4,1,1,'>')=='(−∞, 1) ∪ (5, ∞)' and S(2,-4,1,1,'=')=='{1, 5}'
assert abs(2*1-4)==2 and abs(2*5-4)==6 and 1+1==2 and 5+1==6
assert [x for x in [Fr(k,2) for k in range(4,11)] if 2*x-4<=x+1]==[Fr(k,2) for k in range(4,11)]   # x ≥ 2 parçası [2, 5]
assert [x for x in [Fr(k,4) for k in range(0,8)] if -2*x+4<=x+1]==[Fr(k,4) for k in range(4,8)]   # x < 2 parçası [1, 2)
# Günlük yaşam
assert Fr(0+35,2)==Fr(35,2) and S(1,Fr(-35,2),0,Fr(35,2),'≤')=='[0, 35]' and abs(Fr(-3)-Fr(35,2))==Fr(41,2)>Fr(35,2)
assert all(20*t-(6+12*t)==8*t-6 for t in range(5)) and S(8,-6,0,2,'≤')=='[0,5, 1]' and Fr(6,8)*60==45 and Fr(1,2)*60==30
assert S(-1,198,Fr(1,10),0,'≤')=='[180, 220]' and abs(198-180)==Fr(1,10)*180 and abs(198-220)==Fr(1,10)*220
# Çözümlü
assert S(3,6,0,9,'=')=='{−5, 1}' and Fr(-5+1,2)==-2
assert S(-2,5,0,7,'<')=='(−1, 6)' and S(1,Fr(-5,2),0,Fr(7,2),'<')=='(−1, 6)' and abs(5-2*6)==7
assert S(1,-4,Fr(1,2),1,'=')=='{2, 10}' and abs(10-4)==Fr(1,2)*10+1 and abs(2-4)==Fr(1,2)*2+1
assert S(1,-3,2,-3,'<')=='(2, ∞)' and not abs(2-3)<2*2-3 and abs(3-3)<2*3-3
assert S(2,-6,1,0,'>')=='(−∞, 2) ∪ (6, ∞)' and S(2,-6,1,0,'=')=='{2, 6}' and not abs(2*4-6)>4
sol=[(m,n) for m in range(-20,21) for n in range(0,21) if S(2,-m,0,n,'≤')=='[−3, 7]']; assert sol==[(4,10)]
# Mini
assert all(abs(3*x-9)==9-3*x for x in [Fr(k,2) for k in range(-10,6)]) and S(1,2,0,5,'≤')=='[−7, 3]' and S(1,-1,0,2,'=')=='{−1, 3}'
# Test
assert S(4,-2,0,10,'=')=='{−2, 3}' and S(4,2,0,10,'=')=='{−3, 2}'
assert S(3,-3,0,6,'≤')=='[−1, 3]' and S(3,-3,0,6,'>')=='(−∞, −1) ∪ (3, ∞)'
assert S(2,3,0,7,'≥')=='(−∞, −5] ∪ [2, ∞)' and S(2,-3,0,7,'≥')=='(−∞, −2] ∪ [5, ∞)'
assert S(1,-175,0,15,'≤')=='[160, 190]' and abs(195-175)>15 and all(abs(T-175)<=15 for T in (160,175,190))
r5=absolve(3,-6,1,2,'='); assert ivs(r5)=='{1, 4}' and sum(x[0] for x in r5)==5
assert ivs(absolve(3,-6,-1,2,'='))!='{1, 4}' and Fr(8,4)+4==6
assert S(2,-1,1,-2,'=')=='∅' and 2*(-1)-1==-1-2 and 2*1-1==-(1-2)
assert all(80-5*t-50==30-5*t for t in range(10)) and S(-5,30,0,10,'≤')=='[4, 8]' and S(-5,80,0,10,'≤')=='[14, 18]' and 80-5*4==60 and 80-5*8==40
assert S(1,-1,Fr(1,2),1,'>')=='(−∞, 0) ∪ (4, ∞)' and S(1,-1,Fr(1,2),1,'=')=='{0, 4}' and abs(0-1)==1 and abs(4-1)==3==Fr(1,2)*4+1
ints=[x for x in range(-20,21) if abs(2*x-7)<5]; assert ints==[2,3,4,5] and len([y for y in range(-20,30) if 2<y<12])==9
assert S(1,1,-1,5,'<')=='(−∞, 2)' and all(x-5<x+1 for x in range(-50,50)) and abs(-10+1)<5+10
assert [x for x in [Fr(k,2) for k in range(-30,31)] if -5<x+1<5-x]==[x for x in [Fr(k,2) for k in range(-30,31)] if -6<x<2]   # (−6, 2) çeldiricisi
assert [x for x in [Fr(k,2) for k in range(-30,31)] if -5-x<x+1<5-x]==[x for x in [Fr(k,2) for k in range(-30,31)] if -3<x<2]  # (−3, 2) çeldiricisi
assert all(15*t-(9+6*t)==9*t-9 for t in range(5)) and S(9,-9,6,0,'=')=='{0,6, 3}' and abs(9*Fr(3,5)-9)==6*Fr(3,5) and S(9,-9,0,0,'=')=='{1}'
cands=[a for a in [Fr(k,2) for k in range(-20,21)] if a!=0 and S(a,-6,0,12,'>')=='(−∞, −2) ∪ (6, ∞)']; assert cands==[3]
assert S(-3,-6,0,12,'>')=='(−∞, −6) ∪ (2, ∞)'
# Açık uçlu
assert S(2,-5,1,2,'≤')=='[1, 7]' and S(2,-5,1,2,'=')=='{1, 7}' and S(2,-5,1,2,'>')=='(−∞, 1) ∪ (7, ∞)' and 1+2==3 and 7+2==9
assert [x for x in [Fr(k,4) for k in range(0,40)] if x>=Fr(5,2) and 2*x-5<=x+2]==[x for x in [Fr(k,4) for k in range(0,40)] if Fr(5,2)<=x<=7]
assert S(1,-5,0,3,'≤')=='[2, 8]' and S(Fr(1,2),-3,0,3,'≤')=='[0, 12]' and 2+Fr(1,2)*12==8 and S(Fr(1,2),-3,0,1,'=')=='{4, 8}' and 2+Fr(1,2)*4==4 and 2+Fr(1,2)*8==6
assert S(Fr(1,2),-3,0,3,'>')=='(−∞, 0) ∪ (12, ∞)'   # tanım kümesi [0, 20] ile kesişim (12, 20]
# Kontrol (Dur ve dene) ve tahmin
assert S(-1,5,0,2,'=')=='{3, 7}' and S(2,2,0,8,'<')=='(−5, 3)' and S(1,-7,0,-1,'>')=='ℝ' and S(1,-1,2,4,'=')=='{−1}' and 2*(-5)+4==-6
assert all(not abs(1*x-0)<=-1 for x in range(-5,5))
assert S(2,-4,0,0,'=')=='{2}' and S(2,-4,3,-1,'=')=='{1}' and S(2,-4,1,1,'=')=='{1, 5}'
# Gözlem
assert S(2,-4,-1,5,'=')=='{−1, 3}' and S(2,-4,2,0,'=')=='{1}' and S(Fr(1,2),-1,0,1,'≥')=='(−∞, 0] ∪ [4, ∞)'
# Aralık kurucu görevleri
for t,(a_,b_,k_,rel) in zip(AK,[(1,3,2,'≤'),(2,-1,5,'>'),(-1,3,4,'<'),(1,-1,-3,'≥'),(2,6,-1,'<'),(Fr(1,2),-1,1,'≥')]):
    want=S(a_,b_,0,k_,rel)
    got={2:'∅',3:'ℝ'}.get(t["t"]) or (('[' if t["c"]==0 else '(')+nf(t["p"])+', '+nf(t["q"])+(']' if t["c"]==0 else ')') if t["t"]==0 else '(−∞, '+nf(t["p"])+(']' if t["c"]==0 else ')')+' ∪ '+('[' if t["c"]==0 else '(')+nf(t["q"])+', ∞)')
    assert want==got,(t,want,got)
    if t["t"]<2: assert -8<=t["p"]<t["q"]<=8 and (t["p"]*2)%1==0
# Simülasyon varsayılanları: V ile yatay doğru (2, −4, 6), aday kök (2, −4, 1, 1)
assert S(2,-4,0,6,'=')=='{−1, 5}' and S(2,-4,1,1,'=')=='{1, 5}'

# ---------------- Yapı denetimleri ----------------
mc=[q for q in QUIZ_L if not q.get("open")]
assert len(QUIZ_L)==14 and len(mc)==12 and sum(1 for q in QUIZ_L if q.get("open"))==2
assert sum(1 for q in QUIZ_L if q.get("tag")=="bağlam")>=3
assert all(q["a"]==0 and len(q["o"])==4 and len(set(q["o"]))==4 for q in mc+MINI_L) and len(MINI_L)==3
assert all(q.get("e") for q in QUIZ_L+MINI_L) and all(q.get("ans") for q in QUIZ_L if q.get("open"))
plain=lambda s:_html.unescape(re.sub(r'<[^>]+>','',re.sub(r'<svg.*?</svg>','',s)))
longest=sum(1 for q in mc if all(len(plain(q["o"][0]))>len(plain(o)) for o in q["o"][1:]))
assert longest<=4, longest
print('Doğru seçeneğin en uzun olduğu soru sayısı:',longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get("tag")=="bağlam"))
ALL=SEC+MINI+QUIZ+SIM
for bad in ['Ali Han','{{','—']: assert bad not in ALL, bad
# Program dışı derinlik kutusu yok; üst sınıf kavramları yok
for bad in ['Fen lisesi derinliği','örten','bileşke','ters fonksiyon','türev','|x − 1| + |']: assert bad not in ALL, bad
assert SEC.count('class="sim"')==3 and SEC.count('Bu simülasyon neyi gösteriyor?')==3 and SEC.count('class="hint"')==3
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==3 and t4.count('<b>Sonuç:</b>')==3 and t4.count('<b>Analiz:</b>')==3
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and 'Hafta 12' in t8 and '5–12' in t8 and 'arz-talep' in t8
t1=SEC.split('id="t1"')[1].split('id="t2"')[0]
CODES=['MAT.9.2.3','MAT.9.2.2']
CRUMB='Matematik · Tema 2 Nicelikler ve Değişimler · Hafta 11 · '+', '.join(CODES)
assert all(c in CRUMB and c in t1 for c in CODES) and 'Program çıktıları' in t1 and 'Fen lisesi uygulaması (*)' in t5
for blk in [SEC]+[q["s"] for q in QUIZ_L+MINI_L]+[o for q in mc+MINI_L for o in q["o"]]+[q["e"] for q in QUIZ_L+MINI_L]+[q.get("ans","") for q in QUIZ_L]+[t["s"]+t["ip"] for t in AK]:
    assert not re.search(r'<(?![a-zA-Z/!])',plain_b:=re.sub(r'<svg.*?</svg>','',blk)), blk[:80]

# ---------------- Tekrar yok: test ↔ paketin diğer soruları, önceki haftalar ----------------
EK=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kit_ek','mat-h11.json'),encoding='utf-8'))
norm=lambda s:re.sub(r'\s+',' ',plain(s)).strip()
qs=[norm(q["s"]) for q in QUIZ_L]
others=[norm(x["s"]) for x in EK.get("kontrol",[])+EK.get("tahmin",[])+EK.get("hesap",[])]+[norm(x["on"]+' '+x["arka"]) for x in EK.get("tekrar",[])]+[norm(q["s"]) for q in MINI_L]
exprs=lambda s:set(re.findall(r'\|[^|]{2,14}\|\s*(?:=|<|>|≤|≥)\s*[^ ,.?]+',s))
for q in qs:
    for o in others: assert not (exprs(q)&exprs(o)), (q[:60],o[:60])
for o in others:
    for x in re.findall(r'\|[^|]{2,14}\|\s*(?:=|<|>|≤|≥)\s*[^ ,.?]+',t6): pass
t6e=set(re.findall(r'\|[^|]{2,14}\|\s*(?:=|&lt;|&gt;|≤|≥)\s*[^ ,.?<]+',t6))
for q in QUIZ_L: assert not (set(re.findall(r'\|[^|]{2,14}\|\s*(?:=|&lt;|&gt;|≤|≥)\s*[^ ,.?<]+',q["s"]))&t6e), q["s"][:60]
# kart cevapları test sorularının doğru seçeneklerini vermesin
for q in mc:
    ans=norm(q["o"][0])
    if len(ans)>=5:
        for k in EK.get("tekrar",[]): assert ans not in norm(k["arka"]), (ans,k["arka"])
# önceki haftaların (H1–H10) test ve hatırlatma soruları ile aynı ifade yok
HERE=os.path.dirname(os.path.abspath(__file__))
for w in range(1,11):
    f=os.path.join(HERE,'mat-h%02d.html'%w)
    if not os.path.exists(f): continue
    h=open(f,encoding='utf-8').read()
    for nm in ('MINI','QUIZ'):
        i=h.find('const '+nm+'=')
        if i<0: continue
        try: old=json.loads(h[i+len(nm)+7:h.find('\n',i)].strip().rstrip(';'))
        except Exception: continue
        olde=set().union(*[exprs(norm(q["s"])) for q in old]) if old else set()
        for q in qs+[norm(q["s"]) for q in MINI_L]: assert not (exprs(q)&olde), ('H%d'%w,q[:60])

OUT='mat-h11.html'
build({'TITLE':'Matematik 9 · Hafta 11 · Mutlak Değerli Denklem ve Eşitsizlikler','CRUMB':CRUMB,'SUBTITLE':'|f(x)| = k, |f(x)| < k, |f(x)| > k, |f(x)| = g(x), |f(x)| ≤ g(x); grafikle ve cebirle çözüm, aralık gösterimi','PALETTE':PALETTES['mat'],'FOOT':'Fen Lisesi 9 · Matematik · Tema 2 · Hafta 11 · MAT.9.2.3, MAT.9.2.2','KEY':'ah9-mat-h11','PACKAGE':'Matematik 9 · Tema 2 · Hafta 11 · Mutlak değerli denklem ve eşitsizlikler','PAKET':'mat-h11','HAFTA':'11','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'saDraw();sbDraw();akLoad();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
