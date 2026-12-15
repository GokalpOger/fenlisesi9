import json, os, re
from fractions import Fraction as Fr
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---------------- Test içi statik grafik (SVG) ----------------
def fmt(v):
    v=Fr(v).limit_denominator(1000)
    s=str(int(v)) if v.denominator==1 else ('%g'%float(v))
    return s.replace('.',',').replace('-','−')
def qsvg(segs,xr,yr,sx,sy,xl,yl,pts=(),label='Grafik'):
    W,H,L,R,T,B=300,214,38,12,20,30
    X=lambda x:L+(Fr(x)-xr[0])/(xr[1]-xr[0])*(W-L-R)
    Y=lambda y:H-B-(Fr(y)-yr[0])/(yr[1]-yr[0])*(H-T-B)
    f=lambda v:'%.1f'%float(v)
    o=['<svg viewBox="0 0 %d %d" width="%d" style="max-width:100%%;height:auto;display:block;margin:8px 0" role="img" aria-label="%s">'%(W,H,W,label)]
    x=xr[0]
    while x<=xr[1]:
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--line);stroke-width:1"/>'%(f(X(x)),f(Y(yr[0])),f(X(x)),f(Y(yr[1]))))
        o.append('<text x="%s" y="%s" text-anchor="middle" style="fill:var(--ink2);font-size:11px">%s</text>'%(f(X(x)),f(H-B+15),fmt(x)))
        x+=sx
    y=yr[0]
    while y<=yr[1]:
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--line);stroke-width:1"/>'%(f(X(xr[0])),f(Y(y)),f(X(xr[1])),f(Y(y))))
        o.append('<text x="%s" y="%s" text-anchor="end" style="fill:var(--ink2);font-size:11px">%s</text>'%(f(L-5),f(Y(y)+4),fmt(y)))
        y+=sy
    if yr[0]<=0<=yr[1]: o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--ink);stroke-width:1.6"/>'%(f(X(xr[0])),f(Y(0)),f(X(xr[1])),f(Y(0))))
    if xr[0]<=0<=xr[1]: o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--ink);stroke-width:1.6"/>'%(f(X(0)),f(Y(yr[0])),f(X(0)),f(Y(yr[1]))))
    o.append('<text x="%d" y="%d" text-anchor="end" style="fill:var(--ink);font-size:12px;font-weight:700">%s</text>'%(W-R,H-3,xl))
    o.append('<text x="4" y="13" style="fill:var(--ink);font-size:12px;font-weight:700">%s</text>'%yl)
    for (x0,y0,x1,y1) in segs:
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--navy2);stroke-width:3.5;stroke-linecap:round"/>'%(f(X(x0)),f(Y(y0)),f(X(x1)),f(Y(y1))))
    for (x,y) in pts:
        o.append('<circle cx="%s" cy="%s" r="5" style="fill:var(--gold);stroke:#fff;stroke-width:2"/>'%(f(X(x)),f(Y(y))))
    o.append('</svg>')
    return ''.join(o)

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Mutlak değer: uzaklığın fonksiyonu</h1>
  <p class="lead">Geçen hafta doğruların davranışını ve iki doğrunun buluşmasını inceledin. Bu hafta iki yarım doğrunun bir köşede birleştiği yeni bir fonksiyonla tanışıyoruz: mutlak değer. |x|, bir sayının sıfıra <b>uzaklığıdır</b>; uzaklık hiçbir zaman negatif olmaz. Grafiği bir "V" çizer: bir noktaya kadar azalır, o noktadan sonra artar. Sahil yolunda bir istasyona uzaklığın, fırının hedef sıcaklıktan sapması, toplanma alanına yürüme süren... Hepsi bu V'nin farklı görünümleri.</p>
  <div class="card">
    <p>Günlük hayatta çoğu zaman "ne kadar uzak?", "ne kadar saptı?" diye sorarız. Bu sorularda yön değil <b>büyüklük</b> önemlidir: istasyonun 2 km gerisinde de olsan 2 km ilerisinde de olsan uzaklığın 2 km'dir. Mutlak değer, bu "işaretsiz büyüklüğü" yazmanın matematik dilidir. Bu hafta onu üç gözle göreceğiz: sayı doğrusunda bir <b>uzaklık</b>, iki kurallı (parçalı) bir <b>tanım</b> ve grafiği V olan bir <b>fonksiyon</b>. Sonunda |a · b| = |a| · |b| ve |a + b| ≤ |a| + |b| gibi özelliklerin neden doğru olduğunu da uzaklıkla açıklayacağız.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>İzmit sahilinde düz bir bisiklet yolu var; yolun başından itibaren 3. km'de bir bisiklet istasyonu bulunuyor. Sen yolun x. km'sindesin. 1. km'deyken istasyona uzaklığın 2 km, 7. km'deyken 4 km. Bu uzaklığı x'in fonksiyonu olarak <em>tek bir formülle</em> yazabilir misin? İstasyona uzaklığı tam 2 km olan kaç nokta var? Bu fonksiyonun grafiği neden tek bir doğru değil de bir "V"? 3. sekmeyi bitirdiğinde kendin bulacaksın; tam çözüm 4. sekmede.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Nicelikler ve Değişimler)</div>Bir sayının mutlak değerini sayı doğrusunda sıfıra uzaklık olarak yorumlamak; |a − b| ifadesini iki sayı arasındaki uzaklık olarak kullanmak · mutlak değeri parçalı (iki kurallı) olarak tanımlamak ve |x − h| gibi ifadeleri parçalı yazmak · f(x) = a|x − h| + k fonksiyonunun grafiğini çizmek; tepe noktasını, simetri eksenini, en küçük ya da en büyük değeri ve eksen kesişimlerini bulmak; a, h ve k'nin grafiğe etkisini açıklamak · |x| ≥ 0, |−x| = |x|, |a · b| = |a| · |b| özelliklerini kullanmak; |a + b| ≤ |a| + |b| (üçgen eşitsizliği) ilişkisini sayı doğrusunda yürüyüşle yorumlamak · |x − 3| = 2 gibi basit ifadeleri sayı doğrusunda uzaklıkla okumak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan (H6): iki doğrunun kesişimi</b><p>İki doğru, f(x) = g(x) eşitliğini sağlayan noktada kesişir; kesişimin sağında eğimi büyük olan doğru üstte kalır. y = x ile y = −x orijinde kesişir ve eğimlerinin çarpımı 1 · (−1) = −1 olduğu için birbirine diktir. x &gt; 0'da y = x, x &lt; 0'da y = −x üstte. Her x için üstte kalanı seçersen bu haftanın ilk grafiğini, |x|'i çizmiş olursun.</p></div>
    <div class="card"><b>2 hafta önce (H5): eğim = birim değişim</b><p>f(x) = ax + b'de x 1 artınca f(x) a kadar değişir: Δy = a · Δx. Bu hafta V grafiğinin her kolu bir doğru parçası olacak: f(x) = a|x − h| + k'de sağ kolun eğimi a, sol kolun eğimi −a. Kolları ayrı ayrı doğrusal fonksiyon gibi okuyacağız.</p></div>
    <div class="card"><b>4 hafta önce (H3): gerçek sayılar ve sıralama</b><p>Mutlak değer her gerçek sayı için tanımlıdır; irrasyonel sayılar da dahil. |1 − √2| ifadesini sadeleştirmek için önce 1 − √2'nin işaretini bilmek gerekir: √2 ≈ 1,41 &gt; 1 olduğu için 1 − √2 negatiftir ve |1 − √2| = √2 − 1 olur. Sayıyı sayı doğrusuna doğru yerleştirmek bu haftanın ilk adımı.</p></div>
    <div class="card"><b>Dersler arası köprü: Fizik H7 konum, yer değiştirme, sürat</b><p>Fizikte bu hafta konum ve yer değiştirmeyi görüyorsun. Yer değiştirme Δx = x<sub>son</sub> − x<sub>ilk</sub> işaretlidir: yön bilgisi taşır. Büyüklüğü |Δx|'tir. Önce 5 m ileri, sonra 3 m geri giden bir bisikletlinin yer değiştirmesinin büyüklüğü |5 + (−3)| = 2 m, aldığı yol |5| + |−3| = 8 m'dir. "Yol, yer değiştirmenin büyüklüğünden küçük olamaz" cümlesi, bu haftanın üçgen eşitsizliğidir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Mutlak değer = sıfıra uzaklık</h3>
  <p>Sayı doğrusunda −4 ile 4'ü düşün. Sıfırın iki yanındalar ama sıfıra <b>eşit uzaklıktalar</b>: ikisi de 4 birim uzakta. Bir sayının sıfıra olan uzaklığına o sayının <b>mutlak değeri</b> denir ve sayı iki dikey çizgi arasına yazılarak gösterilir.</p>
  <div class="box def"><div class="t">Tanım</div>|x|, x sayısının sayı doğrusunda 0'a olan uzaklığıdır.<br>|4| = 4 &nbsp;·&nbsp; |−4| = 4 &nbsp;·&nbsp; |0| = 0 &nbsp;·&nbsp; |−2,5| = 2,5 &nbsp;·&nbsp; |−<span class="rad"><i>2</i></span>| = <span class="rad"><i>2</i></span> &nbsp;·&nbsp; |<span class="frac"><span>3</span><span>4</span></span>| = <span class="frac"><span>3</span><span>4</span></span></div>
  <div class="formula"><div class="m">|x| ≥ 0 &nbsp;·&nbsp; |x| = 0 ⇔ x = 0 &nbsp;·&nbsp; |−x| = |x|</div><div class="why">Uzaklık negatif olamaz. Sıfıra uzaklığı 0 olan tek nokta sıfırın kendisidir. x ile −x sıfırın iki yanında, aynada birbirinin görüntüsü gibi aynı uzaklıktadır.</div></div>
  <p><b>Kökle bağlantı (H1).</b> 1. haftada <span class="rad"><i>x<sup>2</sup></i></span> = |x| olduğunu görmüştün: <span class="rad"><i>(−3)<sup>2</sup></i></span> = <span class="rad"><i>9</i></span> = 3 = |−3|. Karekök hiçbir zaman negatif sonuç vermez; mutlak değer de vermez. İkisi aynı "işaretsiz büyüklüğü" yakalar.</p>
  <div class="box warn"><div class="t">Tuzak: "mutlak değer eksiyi siler"</div>Bu cümle yalnız tek bir sayı için doğrudur: |−7| = 7. İçinde işlem ya da değişken varsa yanlıştır: |3 − 8|, "eksiyi silip" 3 + 8 = 11 olmaz; önce içeriyi hesapla: |3 − 8| = |−5| = 5. |x − 5| de x + 5 değildir. Benzer şekilde |−a| = a ancak a ≥ 0 iken doğrudur: a = −2 ise |−a| = |2| = 2 = −a. Kural: <b>önce içerideki sayının işaretini bul, sonra karar ver.</b></div>

  <h3>3.2 Parçalı tanım: iki kurallı bir fonksiyon</h3>
  <p>Uzaklık tanımını işlemle yazmak için iki durumu ayırırız. Sayı sıfır ya da pozitifse sıfıra uzaklığı kendisidir. Negatifse uzaklığı, işaretini değiştirdiğimiz sayıdır: |−5| = −(−5) = 5.</p>
  <div class="box def"><div class="t">Parçalı tanım</div><div class="pw"><span>|x| =</span><span class="br">{</span><span class="cs"><span>x, &nbsp;&nbsp; x ≥ 0 ise</span><span>−x, &nbsp; x &lt; 0 ise</span></span></div></div>
  <div class="box warn"><div class="t">"−x" negatif demek değildir</div>−x, "x'in ters işaretlisi" demektir. x negatifken −x <b>pozitiftir</b>: x = −5 için −x = 5. Bu yüzden parçalı tanımın ikinci satırı hep pozitif bir sonuç verir. Tanımı okurken "x &lt; 0 ise |x| negatiftir" sanmak, bu konunun en sık hatası.</div>
  <p><b>İçeride bir ifade varsa</b> aynı mantık işler; tek fark, durumları ayıran nokta artık 0 değil, <b>içerinin sıfır olduğu x</b>'tir. Bu noktaya <b>kritik nokta</b> (kırılma noktası) diyeceğiz.</p>
  <div class="formula"><div class="m"><span class="pw"><span>|x − 3| =</span><span class="br">{</span><span class="cs"><span>x − 3, &nbsp; x ≥ 3 ise</span><span>3 − x, &nbsp; x &lt; 3 ise</span></span></span></div><div class="why">İçeri x − 3, x = 3'te sıfır olur. x ≥ 3'te içeri pozitif: olduğu gibi çıkar. x &lt; 3'te negatif: −(x − 3) = 3 − x olarak çıkar. Kontrol: x = 1 için 3 − 1 = 2 = |1 − 3| ✓.</div></div>
  <ol class="steps">
    <li><b>Sayılarla:</b> |<span class="rad"><i>10</i></span> − 3| = <span class="rad"><i>10</i></span> − 3.<div class="why"><span class="rad"><i>10</i></span> ≈ 3,16 &gt; 3: içeri pozitif, olduğu gibi çıkar.</div></li>
    <li>|1 − <span class="rad"><i>2</i></span>| = <span class="rad"><i>2</i></span> − 1 ve |π − 4| = 4 − π.<div class="why">1 &lt; <span class="rad"><i>2</i></span> ≈ 1,41 ve π ≈ 3,14 &lt; 4: içeriler negatif; işaret değiştirilerek çıkar. Sonuçların pozitif olduğunu kontrol et.</div></li>
    <li>|2x − 6| = |2(x − 3)| = 2|x − 3|.<div class="why">İçerideki ortak çarpanı dışarı alabilirsin çünkü |a · b| = |a| · |b| (3.6). Kritik nokta yine x = 3.</div></li>
  </ol>

  <h3>3.3 İki sayı arasındaki uzaklık</h3>
  <p>Mutlak değerin asıl gücü burada: sıfıra uzaklıktan <b>herhangi iki nokta arasındaki uzaklığa</b> geçmek. Sayı doğrusunda A noktası a'da, B noktası b'de olsun. Aralarındaki uzaklık, büyükten küçüğü çıkararak bulunur; hangisinin büyük olduğunu bilmiyorsak mutlak değer bu işi bizim için yapar.</p>
  <div class="formula"><div class="m">AB = |a − b| = |b − a|</div><div class="why">−2 ile 5 arası: |5 − (−2)| = |7| = 7 ve |−2 − 5| = |−7| = 7. Çıkarma sırası değişince yalnız işaret değişir; mutlak değer onu siler.</div></div>
  <div class="grid2">
    <div class="card"><b>|x − 3|</b><p>x'in <b>3'e</b> uzaklığı. x = 3'te 0, x = 1 ve x = 5'te 2.</p></div>
    <div class="card"><b>|x + 2| = |x − (−2)|</b><p>x'in <b>−2'ye</b> uzaklığı; 2'ye değil! Artı işaretini "eksi eksi" olarak okumayı unutma.</p></div>
    <div class="card"><b>|x − 3| = |3 − x|</b><p>3 − x = −(x − 3) ve |−u| = |u|. x'in 3'e uzaklığı ile 3'ün x'e uzaklığı aynı şeydir.</p></div>
    <div class="card"><b>|x|</b><p>x'in 0'a uzaklığı: |x − 0|. Her uzaklık formülü bunun kaydırılmış hâlidir.</p></div>
  </div>
  <p><b>Uzaklıkla okuma.</b> |x − 3| = 2 ifadesini "3'e uzaklığı 2 olan sayılar" diye oku. Sayı doğrusunda 3'ten 2 birim sağa gidersen 5'e, 2 birim sola gidersen 1'e varırsın: <b>x = 1 ya da x = 5</b>. Bir merkezden eşit uzaklıkta her zaman iki nokta vardır; yalnız uzaklık 0 ise tek nokta kalır (|x + 1| = 0 → x = −1). Uzaklık negatif verilmişse (|x − 4| = −2) hiçbir sayı bu koşulu sağlamaz. Daha karmaşık mutlak değerli denklem ve eşitsizlikleri (örneğin |2x − 1| = 7 ya da |x − 3| ile kurulan eşitsizlikler) sistemli olarak 9. haftada çözeceğiz; bu hafta yalnız uzaklıkla doğrudan okuyabildiklerimizle yetiniyoruz.</p>
  <div class="sim">
    <h3>Uzaklık modeli: sayı doğrusunda iki nokta</h3>
    <div class="hint">"İki nokta" kipinde a ve b kaydırıcılarıyla A ve B noktalarını taşı: üstteki köprü aralarındaki uzaklığı, alttaki köprüler her birinin 0'a uzaklığını (mutlak değerini) gösterir. a ile b'nin yerini değiştir: uzaklık değişiyor mu? "Merkez ve uzaklık" kipinde c merkezini ve d uzaklığını seç: |x − c| = d koşulunu sağlayan noktalar yeşil yanar. c'yi negatif yap ve ifadenin nasıl yazıldığına bak.</div>
    <div class="ctrl"><label>Kip <select id="uzMode" style="font:inherit;padding:6px;border-radius:8px"><option value="i">İki nokta arası uzaklık</option><option value="d">Merkez ve uzaklık: |x − c| = d</option></select></label><label><input type="checkbox" id="uzZero" checked> 0'a uzaklıkları göster</label></div>
    <div class="ctrl" id="uzI">
      <label>a <input type="range" id="uzA" min="-7" max="7" step="0.5" value="-2"><output id="uzAo">−2</output></label>
      <label>b <input type="range" id="uzB" min="-7" max="7" step="0.5" value="5"><output id="uzBo">5</output></label>
      <button id="uzSwap" class="alt">a ↔ b</button>
    </div>
    <div class="ctrl" id="uzD" style="display:none">
      <label>c <input type="range" id="uzC" min="-5" max="5" step="0.5" value="3"><output id="uzCo">3</output></label>
      <label>d <input type="range" id="uzDd" min="-2" max="5" step="0.5" value="2"><output id="uzDdo">2</output></label>
    </div>
    <div class="svgwrap"><svg id="uzSvg" viewBox="0 0 400 200" role="img" aria-label="Sayı doğrusunda uzaklıklar"></svg></div>
    <div class="readout" id="uzOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Mutlak değerin bir uzaklık olduğunu: |a − b| köprüsü A ile B'nin sırasından bağımsızdır; "a ↔ b" ile yer değiştirdiğinde a − b'nin işareti döner ama köprünün uzunluğu aynı kalır. Bu, |x − 3| = |3 − x| eşitliğinin görsel kanıtıdır. Alttaki köprüler |a| ve |b|'yi gösterir: hiçbiri negatif olamaz. Merkez kipinde, bir merkezden aynı uzaklıktaki noktaların iki tane (d &gt; 0), bir tane (d = 0) ya da hiç (d &lt; 0) olabildiğini görürsün. c = −2 seçince ifade |x + 2| olarak yazılır: artı işareti merkezin negatif olduğunu söyler.</div>

  <h3>3.4 f(x) = |x| fonksiyonu ve grafiği</h3>
  <p>Her x'e sıfıra uzaklığını karşılık getiren kural bir fonksiyondur: her girdiye tek bir çıktı düşer. Birkaç değer hesaplayalım:</p>
  <table>
    <tr><th>x</th><td>−3</td><td>−2</td><td>−1</td><td>0</td><td>1</td><td>2</td><td>3</td></tr>
    <tr><th>|x|</th><td>3</td><td>2</td><td>1</td><td>0</td><td>1</td><td>2</td><td>3</td></tr>
  </table>
  <p>Noktaları işaretleyince bir <b>V</b> çıkar. x ≥ 0 bölgesinde grafik y = x doğrusunun parçasıdır (eğim 1, artan); x &lt; 0 bölgesinde y = −x doğrusunun parçasıdır (eğim −1, azalan). Geçen haftanın diliyle: y = x ve y = −x doğruları orijinde kesişir ve |x|, her x için bu ikisinden <b>üstte kalanı</b> seçer.</p>
  <div class="grid2">
    <div class="card"><b>Tepe noktası (0, 0)</b><p>Kolların birleştiği köşe. Fonksiyonun en küçük değeri burada: |x| ≥ 0 ve |0| = 0. Grafik burada sivri bir köşe yapar; yuvarlak bir dip değildir.</p></div>
    <div class="card"><b>Simetri ekseni: y-ekseni</b><p>|−x| = |x| olduğu için x ve −x'teki değerler aynı: grafik y-eksenine göre simetriktir. Sol kol, sağ kolun aynadaki görüntüsüdür.</p></div>
    <div class="card"><b>Azalan ve artan bölgeler</b><p>x &lt; 0'da azalan, x &gt; 0'da artan. Fonksiyon bütün gerçek sayılarda ne artan ne azalandır: davranış tepe noktasında değişir.</p></div>
    <div class="card"><b>Görüntü kümesi [0, ∞)</b><p>Tanım kümesi bütün gerçek sayılar, çıktılar ise 0 ve pozitif sayılar (H2'deki aralık gösterimi). Kolların arası 90°: eğimlerin çarpımı 1 · (−1) = −1.</p></div>
  </div>
  <div class="box warn"><div class="t">|x| doğrusal bir fonksiyon değildir</div>Tabloda x 1 artarken |x|'in değişimi −1'den +1'e geçiyor: birim değişim sabit değil. Doğrusal fonksiyonun grafiği tek bir doğrudur; |x|'in grafiği iki ayrı doğrunun parçalarından oluşur. Bu yüzden ona <b>parçalı doğrusal</b> bir fonksiyon diyebiliriz: her parça doğrusal, bütün değil.</div>

  <h3>3.5 f(x) = a|x − h| + k: V'yi taşımak, germek, ters çevirmek</h3>
  <p>|x|'in grafiğini üç sayıyla değiştirebiliriz. Her birinin etkisi ayrı ayrı okunur:</p>
  <table>
    <tr><th>Değişiklik</th><th>Örnek</th><th>Grafiğe etkisi</th></tr>
    <tr><td>|x − h|</td><td>|x − 2| · |x + 2|</td><td>h kadar <b>yatay kayma</b>: |x − 2| 2 birim sağa, |x + 2| 2 birim sola</td></tr>
    <tr><td>|x| + k</td><td>|x| + 3 · |x| − 1</td><td>k kadar <b>dikey kayma</b>: + yukarı, − aşağı</td></tr>
    <tr><td>a|x|, a &gt; 0</td><td>2|x| · 0,5|x|</td><td>|a| &gt; 1 kolları <b>dikleştirir</b> (dar V), 0 &lt; |a| &lt; 1 <b>yayvanlaştırır</b></td></tr>
    <tr><td>a|x|, a &lt; 0</td><td>−|x| · −2|x|</td><td>V <b>ters döner</b> (∧): tepe en yüksek nokta olur</td></tr>
  </table>
  <div class="formula"><div class="m">f(x) = a|x − h| + k &nbsp;→&nbsp; tepe noktası T(h, k), simetri ekseni x = h</div><div class="why">a &gt; 0: en küçük değer k, görüntü kümesi [k, ∞). a &lt; 0: en büyük değer k, görüntü kümesi (−∞, k]. Sağ kolun eğimi a, sol kolun eğimi −a.</div></div>
  <div class="box warn"><div class="t">Tuzak: "eksi görünce sola"</div>|x − 2|'nin grafiği 2 birim <b>sağa</b> kayar. Neden? V'nin ucu, içerinin sıfır olduğu yerdedir: x − 2 = 0 → x = 2. f(x) = |x − 2| + 1'in tepe noktası (2, 1)'dir; (−2, 1) değil. Tepe noktasını ezberle değil, "içeri nerede sıfır?" sorusuyla bul. h'nin işareti ile k'nin işareti de farklı okunur: |x + 4| − 1'in tepesi (−4, −1).</div>
  <p><b>Parçalı yazım.</b> İçeriyi kritik noktada ikiye ayır: x ≥ h'de |x − h| = x − h, x &lt; h'de |x − h| = −(x − h). Örnek f(x) = 2|x − 1| − 4:</p>
  <div class="formula"><div class="m"><span class="pw"><span>f(x) =</span><span class="br">{</span><span class="cs"><span>2(x − 1) − 4 = 2x − 6, &nbsp; x ≥ 1</span><span>−2(x − 1) − 4 = −2x − 2, &nbsp; x &lt; 1</span></span></span></div><div class="why">İki parça kritik noktada aynı değeri vermeli: x = 1'de 2 − 6 = −4 ve −2 − 2 = −4 ✓. Bu, tepe noktasının (1, −4) olduğunun kontrolüdür. Sağ kolun eğimi 2, sol kolun −2.</div></div>
  <p><b>Eksen kesişimleri.</b> y-ekseni: f(0) = 2|0 − 1| − 4 = 2 − 4 = −2 → (0, −2). x-ekseni: 2|x − 1| − 4 = 0 → |x − 1| = 2. Bunu uzaklıkla oku: "1'e uzaklığı 2 olan sayılar" → <b>x = −1 ve x = 3</b>. İki kesişim noktası, simetri ekseni x = 1'e eşit uzaklıktadır (1 − 2 ve 1 + 2). Genel olarak a &gt; 0 için tepe x-ekseninin altındaysa (k &lt; 0) iki, üzerindeyse (k = 0) bir, üstündeyse (k &gt; 0) hiç x-kesişimi yoktur; a &lt; 0'da tersi.</p>
  <p><b>Simetri kullanmak.</b> x = h'den aynı uzaklıktaki iki noktada değerler eşittir: f(h − t) = f(h + t). f(x) = 2|x − 1| − 4 için f(0) = f(2) = −2, f(−1) = f(3) = 0. Bir kolu çizdiysen öbürünü aynada yansıtarak çizebilirsin.</p>
  <p><b>Grafikten formüle.</b> Tepe noktası ve bir nokta yeter. Tepe (−2, 1), grafik (0, 5)'ten geçiyor: f(x) = a|x + 2| + 1 ve 5 = a · |0 + 2| + 1 → 2a = 4 → a = 2. Formül: f(x) = 2|x + 2| + 1. Kontrol için simetrik nokta (−4, 5) de grafikte olmalı: 2 · 2 + 1 = 5 ✓.</p>
  <div class="sim">
    <h3>Kırılma noktası kaydırıcı: a, h, k</h3>
    <div class="hint">a, h ve k kaydırıcılarıyla f(x) = a|x − h| + k grafiğini değiştir. Soluk kesikli V, karşılaştırma için y = |x|'tir. Sağ kol mavi, sol kol sarı; kesikli dikey çizgi simetri eksenidir. "Gezdir" düğmesi grafik üzerinde bir noktayı soldan sağa yürütür: nerede alçalıyor, nerede yükseliyor? Görev menüsünden bir görev seç ve kaydırıcılarla grafiği istenen duruma getir.</div>
    <div class="ctrl">
      <label>a <input type="range" id="knA" min="-3" max="3" step="0.5" value="1"><output id="knAo">1</output></label>
      <label>h <input type="range" id="knH" min="-5" max="5" step="0.5" value="2"><output id="knHo">2</output></label>
      <label>k <input type="range" id="knK" min="-5" max="5" step="0.5" value="-3"><output id="knKo">−3</output></label>
    </div>
    <div class="ctrl"><label><input type="checkbox" id="knBase" checked> y = |x|</label><label><input type="checkbox" id="knSym" checked> Simetri ekseni</label><label><input type="checkbox" id="knInt" checked> Eksen kesişimleri</label><button id="knRun">Gezdir</button></div>
    <div class="ctrl"><label>Görev <select id="knTask" style="font:inherit;padding:6px;border-radius:8px;max-width:300px"><option value="0">Serbest keşif</option><option value="1">Tepe noktası (−3, 2) olsun</option><option value="2">Ters V, en büyük değer 4 olsun</option><option value="3">x-eksenini −1 ve 5'te kessin</option><option value="4">Tepe x = 2'de, y-eksenini (0, 5)'te kessin</option><option value="5">x-eksenini hiç kesmesin, tepe eksenin altında olsun</option><option value="6">(1, 1), (3, −1) ve (5, 1)'den geçsin</option></select></label></div>
    <div class="svgwrap"><svg id="knSvg" viewBox="0 0 400 380" role="img" aria-label="Mutlak değer fonksiyonunun grafiği"></svg></div>
    <div class="readout" id="knOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Üç sayının üç ayrı işi olduğunu: h yalnız yatay, k yalnız dikey kaydırır; tepe noktası hep (h, k)'de kalır ve simetri ekseni x = h'den ayrılmaz. a kolların dikliğini belirler ve işareti V'yi ters çevirir: a &lt; 0 olunca en küçük değer kaybolur, k en büyük değer olur. a = 0 seçince V tamamen kaybolur ve geriye sabit fonksiyon kalır. Gezdirme, fonksiyonun tepe noktasında davranış değiştirdiğini gösterir: a &gt; 0'da önce azalan sonra artan, a &lt; 0'da önce artan sonra azalan. x-kesişimlerinin sayısının (0, 1 ya da 2) tepenin eksene göre konumuna ve V'nin yönüne bağlı olduğunu da görürsün.</div>

  <h3>3.6 Özellikler ve üçgen eşitsizliği</h3>
  <table>
    <tr><th>Özellik</th><th>Örnek</th><th>Neden?</th></tr>
    <tr><td>|a · b| = |a| · |b|</td><td>|(−3) · 4| = 12 = 3 · 4</td><td>Çarpımın işareti çarpanların işaretlerinden gelir; büyüklüğü büyüklüklerin çarpımıdır.</td></tr>
    <tr><td>|<span class="frac"><span>a</span><span>b</span></span>| = <span class="frac"><span>|a|</span><span>|b|</span></span> (b ≠ 0)</td><td>|<span class="frac"><span>−6</span><span>2</span></span>| = 3 = <span class="frac"><span>6</span><span>2</span></span></td><td>Bölme de çarpma gibi işaret ve büyüklüğü ayrı ayrı belirler.</td></tr>
    <tr><td>|a|² = a²</td><td>|−5|² = 25 = (−5)²</td><td>Kare alma işareti zaten siler.</td></tr>
    <tr><td>|a + b| ≤ |a| + |b|</td><td>|3 + (−5)| = 2 ≤ 8 &nbsp;·&nbsp; |3 + 5| = 8 = 8</td><td>Üçgen eşitsizliği: aşağıda.</td></tr>
  </table>
  <div class="box warn"><div class="t">Toplama ve çıkarmada dağılmaz</div>|a + b| her zaman |a| + |b| değildir: |3 + (−5)| = 2 ama |3| + |−5| = 8. |a − b| de |a| − |b| değildir: |2 − 5| = 3 ama |2| − |5| = −3 (mutlak değer negatif çıkamaz, bu bir uyarı işaretidir). Mutlak değer yalnız <b>çarpma ve bölmeye</b> dağılır.</div>
  <p><b>Üçgen eşitsizliği: yürüyüşle sezgi.</b> Sayı doğrusunda 0'dan başla, önce a kadar, sonra b kadar yürü (pozitifse sağa, negatifse sola). Toplam yürüdüğün yol |a| + |b|'dir. Vardığın nokta a + b'dir; başlangıca uzaklığın |a + b|. İki adım <b>aynı yönde</b> ise hiç geri dönmezsin: uzaklık yola eşittir. <b>Ters yönde</b> ise bir kısım yolu geri yürürsün ve uzaklık yoldan küçük kalır. Her durumda:</p>
  <div class="formula"><div class="m">|a + b| ≤ |a| + |b| &nbsp;&nbsp;(eşitlik ⇔ a ile b aynı işaretli ya da biri 0)</div><div class="why">Fizik diliyle: yer değiştirmenin büyüklüğü alınan yoldan büyük olamaz. Ters yönde fark tam olarak geri yürünen yolun iki katıdır: 8 − 2 = 6 = 2 · 3.</div></div>
  <p><b>Adı neden "üçgen"?</b> Düzlemde bir üçgenin bir kenarı, öbür iki kenarın toplamından uzun olamaz: A'dan C'ye doğrudan gitmek, B'ye uğrayarak gitmekten kısa ya da en fazla eşittir. B, A ile C'yi birleştiren doğru parçasının üzerindeyse eşitlik olur: üçgen "yassılaşır". Sayı doğrusundaki her yürüyüş böyle yassı bir üçgendir.</p>
  <div class="box def"><div class="t">Fen lisesi: alt sınır da var</div>Ters yönde yürürsen geri dönüşün bile seni başlangıçtan en az ||a| − |b|| kadar uzakta bırakır: <b>||a| − |b|| ≤ |a + b| ≤ |a| + |b|</b>. Örnek: |a| = 3 ve |b| = 5 ise a = ±3, b = ±5 olabilir; a + b ∈ {8, 2, −2, −8} ve |a + b| yalnız <b>2 ya da 8</b> olabilir: alt ve üst sınırlar. Oysa |a · b| her durumda 15'tir: çarpımda büyüklük işarete bağlı değildir.</div>

  <h3>3.7 Fen lisesi: uzaklıklar toplamı ve V ile doğru</h3>
  <p><b>İki noktaya uzaklıklar toplamı.</b> f(x) = |x − 1| + |x − 5| fonksiyonu x'in 1'e ve 5'e uzaklıklarının toplamıdır. İki kritik nokta (1 ve 5) sayı doğrusunu üç bölgeye ayırır:</p>
  <table>
    <tr><th>Bölge</th><th>|x − 1|</th><th>|x − 5|</th><th>f(x)</th></tr>
    <tr><td>x &lt; 1</td><td>1 − x</td><td>5 − x</td><td>6 − 2x (azalan)</td></tr>
    <tr><td>1 ≤ x ≤ 5</td><td>x − 1</td><td>5 − x</td><td>4 (sabit)</td></tr>
    <tr><td>x &gt; 5</td><td>x − 1</td><td>x − 5</td><td>2x − 6 (artan)</td></tr>
  </table>
  <p>Grafik sivri bir V değil, <b>düz tabanlı bir çanaktır</b>. En küçük değer 4'tür ve 1 ile 5 arasındaki <em>her</em> x'te alınır: bu aralıktaki bir nokta iki uca uzaklıklarının toplamı olarak tam aradaki uzaklığı (5 − 1 = 4) verir. Aralığın dışına çıkınca bir kısım yolu iki kez saymaya başlarsın. Uzaklık yorumu, üç bölgeli hesabı yapmadan sonucu söyler.</p>
  <p><b>V ile yatay doğru arasındaki bölge.</b> y = |x − 2| ile y = 3 doğrusu, |x − 2| = 3 olan noktalarda kesişir: 2'ye uzaklığı 3 olan x = −1 ve x = 5. Aralarında kalan bölge, tabanı 5 − (−1) = 6 ve yüksekliği 3 − 0 = 3 (tepe (2, 0)'dan doğruya kadar) olan bir üçgendir: alan 6 · 3 / 2 = <b>9 birim kare</b>. Tepe noktası aşağı ya da yukarı kayarsa yükseklik değişir; taban da onunla birlikte değişir.</p>

  <h3>3.8 Sık karışan noktalar</h3>
  <div class="grid2">
    <div class="card"><b>|x + 2|, x'in 2'ye uzaklığı mı?</b><p>Hayır. |x + 2| = |x − (−2)|: x'in −2'ye uzaklığı.</p></div>
    <div class="card"><b>|x − 3| ile |3 − x| farklı mı?</b><p>Hayır, her x için eşit: uzaklık yön bilmez.</p></div>
    <div class="card"><b>|x − 4| + 1'in tepesi (−4, 1) mi?</b><p>Hayır, (4, 1). Tepe, içerinin sıfır olduğu yerdedir: x − 4 = 0.</p></div>
    <div class="card"><b>|a + b| = |a| + |b| mi?</b><p>Yalnız a ile b aynı işaretliyse ya da biri 0 ise. Genelde |a + b| ≤ |a| + |b|.</p></div>
  </div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Bisiklet: sahil yolundaki istasyon (merak sorusu)</h3>
    <p><b>Durum:</b> İzmit sahilindeki 10 km'lik düz bisiklet yolunda, yolun başından itibaren 3. km'de bir bisiklet istasyonu var. Yol üzerindeki konum x (km, 0 ≤ x ≤ 10) olsun.</p>
    <p><b>Kavramla bağ:</b> İstasyona uzaklık, x ile 3 arasındaki uzaklıktır: d(x) = |x − 3|. Bu, a = 1, h = 3, k = 0 olan mutlak değer fonksiyonu; tepe noktası (3, 0), yani istasyonun kendisi.</p>
    <p><b>Hesap:</b> d(1) = |1 − 3| = 2, d(7) = |7 − 3| = 4, d(3) = 0. Parçalı: x ≥ 3'te d(x) = x − 3, x &lt; 3'te d(x) = 3 − x. Uzaklığı 2 km olan noktalar: 3'ten 2 km geride ve 2 km ileride → <b>1. km ve 5. km</b>. Yolun uçlarında d(0) = 3 ve d(10) = 7 km.</p>
    <p><b>Sonuç:</b> Tek formül d(x) = |x − 3|. Grafik bir V'dir, çünkü istasyona yaklaşırken uzaklık azalır (eğim −1), istasyonu geçince artar (eğim 1). 1. km'den 9. km'ye giden bir bisikletlinin istasyona uzaklığı önce 2 km'den 0'a iner, sonra 6 km'ye çıkar. Konum hep artarken uzaklığın önce azalıp sonra artması, konum ile uzaklığın farklı nicelikler olduğunu gösterir.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfak: fırın termometresinin sapması</h3>
    <p><b>Durum:</b> Bir fırın 180 °C'ye ayarlanıyor. Fırının içine konan bir termometre dört farklı anda 172, 186, 179 ve 183 °C gösteriyor. Fırının ne kadar "tutarlı" olduğunu tek bir sayıyla anlatmak istiyoruz.</p>
    <p><b>Kavramla bağ:</b> Hedeften fark T − 180 işaretlidir (+ fazla, − eksik). Sapmanın büyüklüğü ise s(T) = |T − 180|'dir: tepe noktası (180, 0) olan bir V.</p>
    <p><b>Hesap:</b> İşaretli farklar: −8, +6, −1, +3; toplamları 0, ortalamaları 0. Mutlak sapmalar: 8, 6, 1, 3; toplam 18, ortalama 18 / 4 = <b>4,5 °C</b>. Hedefe en yakın ölçüm 179 °C (sapma 1), en uzak 172 °C (sapma 8).</p>
    <p><b>Sonuç:</b> İşaretli farkların ortalaması 0 çıktı ve "fırın kusursuz" izlenimi verdi; oysa fırın ortalama 4,5 °C sapıyor. Artı ve eksi sapmalar birbirini götürür, mutlak değerler götürmez. Ölçüm hatalarında, sapmalarda ve toleranslarda mutlak değerin kullanılmasının nedeni budur.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deprem tatbikatı: toplanma alanına yürüme süresi</h3>
    <p><b>Durum:</b> Kocaeli'de bir mahallede deprem tatbikatı yapılıyor. Düz bir cadde üzerinde toplanma alanı caddenin başından 400 m uzakta. Herkes dakikada 80 m hızla yürüyor; toplanma alanına varınca kayıt için 2 dakika daha gerekiyor.</p>
    <p><b>Kavramla bağ:</b> Caddenin başından x m uzaktaki bir evin toplanma alanına uzaklığı |x − 400| m'dir. Yürüme süresi |x − 400| / 80 dakika; kayıtla toplam süre t(x) = <span class="frac"><span>1</span><span>80</span></span>|x − 400| + 2. Bu, a = 1/80, h = 400, k = 2 olan bir mutlak değer fonksiyonu.</p>
    <p><b>Hesap:</b> 160 m'deki ev: |160 − 400| = 240 m → 3 dk yürüme, toplam 5 dk. 700 m'deki ev: 300 m → 3,75 dk, toplam 5,75 dk. Toplam 5 dk'da işi biten evler: yürüme 3 dk → |x − 400| = 240 → 400'e uzaklığı 240 m olan konumlar: <b>160 m ve 640 m</b>.</p>
    <p><b>Sonuç:</b> Grafiğin tepe noktası (400, 2): toplanma alanının hemen yanındaki ev için bile en az 2 dk gerekir (k). Kolların eğimi ±1/80 dk/m: yürüyüşün ne kadar sürdüğünü belirler (a). Toplanma alanını caddenin başka bir noktasına taşımak grafiği yatay kaydırır (h). Aynı süredeki iki ev toplanma alanına göre simetriktir.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Telefon: harita uygulamasında buluşma noktası</h3>
    <p><b>Durum:</b> İki arkadaş düz bir sahil yolu üzerindeki duraklarda oturuyor: biri 1. km'de, öbürü 5. km'de. Telefonlarındaki harita uygulamasında, yol üzerinde bir buluşma noktası arıyorlar ve ikisinin <em>toplam</em> yürüyeceği yolun en az olmasını istiyorlar.</p>
    <p><b>Kavramla bağ:</b> Buluşma noktası x ise toplam yürüme T(x) = |x − 1| + |x − 5|: iki uzaklığın toplamı (3.7).</p>
    <p><b>Hesap:</b> T(3) = 2 + 2 = 4, T(2) = 1 + 3 = 4, T(5) = 4 + 0 = 4, T(0) = 1 + 5 = 6, T(7) = 6 + 2 = 8 km. 1 ≤ x ≤ 5 için T(x) = (x − 1) + (5 − x) = 4.</p>
    <p><b>Sonuç:</b> 1 ile 5 arasındaki her nokta toplamda 4 km'lik yürüme ister; bu, iki durak arasındaki uzaklıktır. Aralığın dışında bir yer seçmek toplamı artırır. Ama iki arkadaşın <em>ayrı ayrı</em> eşit yürümesi isteniyorsa |x − 1| = |x − 5| olmalı: iki noktaya eşit uzaklıktaki tek nokta orta nokta, 3. km. "En az toplam" ile "adil paylaşım" farklı sorular; ikisini de uzaklık diliyle cevaplayabiliyoruz.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Parçalı tanım kurucu</h3>
    <div class="hint">Ekrandaki mutlak değer fonksiyonunu iki doğrusal parça olarak yaz. Önce kritik noktayı (içerinin sıfır olduğu x) bul; sonra her parçanın eğimini ve sabit terimini kutulara gir (ondalık için virgül kullanabilirsin). "Kontrol et" her parçayı ayrı değerlendirir ve senin doğrularını grafiğin üstüne kesikli çizer. Takılırsan "Tabloyu göster" kritik noktanın çevresindeki değerleri verir: x 1 artınca f(x) ne kadar değişiyor?</div>
    <div id="ptBox"></div>
    <div class="ctrl"><button id="ptCheck">Kontrol et</button><button id="ptTable" class="alt">Tabloyu göster</button><button id="ptShow" class="alt">Çözümü göster</button><button id="ptNext" class="alt">Sonraki fonksiyon →</button></div>
    <div class="svgwrap"><svg id="ptSvg" viewBox="0 0 400 300" role="img" aria-label="Parçalı fonksiyon grafiği"></svg></div>
    <div id="ptOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Her mutlak değer fonksiyonunun, kritik noktada birleşen iki doğrusal fonksiyon olduğunu. Sağ parçanın eğimi a, sol parçanınki −a'dır; iki parça kritik noktada aynı değeri (tepe yüksekliği k'yi) vermek zorundadır, yoksa grafik kopar. |2x − 6| ve |4 − x| gibi ifadelerde önce içeriyi düzenlemek gerekir: |2x − 6| = 2|x − 3|, |4 − x| = |x − 4|. Kesikli çizdiğin doğru gerçek grafiğin üstüne oturuyorsa parçan doğrudur; oturmuyorsa eğimi mi, sabit terimi mi kaçırdığını grafikten görebilirsin.</div>
  <div class="sim">
    <h3>Üçgen eşitsizliği laboratuvarı: yol ve uzaklık</h3>
    <div class="hint">a ve b kaydırıcıları iki adımı belirler: 0'dan başlayıp önce a kadar (mavi ok), sonra b kadar (sarı ok) yürürsün. Kırmızı ok başlangıçtan varış noktasına olan yer değiştirmedir: uzunluğu |a + b|. Toplam yürünen yol |a| + |b|. Hangi a, b seçimlerinde ikisi eşit oluyor? "Rastgele çift" düğmesiyle çok sayıda deneme yap; sayaç eşitlik durumlarını sayar. |a · b| ve |a − b| satırlarını da aç.</div>
    <div class="ctrl">
      <label>a <input type="range" id="ueA" min="-6" max="6" step="0.5" value="3"><output id="ueAo">3</output></label>
      <label>b <input type="range" id="ueB" min="-6" max="6" step="0.5" value="-5"><output id="ueBo">−5</output></label>
    </div>
    <div class="ctrl"><button id="ueRnd">Rastgele çift</button><button id="ueZero" class="alt">Sayacı sıfırla</button><label><input type="checkbox" id="ueMore"> |a · b| ve |a − b| satırları</label></div>
    <div class="svgwrap"><svg id="ueSvg" viewBox="0 0 400 220" role="img" aria-label="Sayı doğrusunda iki adım ve bileşke"></svg></div>
    <div class="readout" id="ueOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>|a + b| ≤ |a| + |b| eşitsizliğinin bir "yol ≥ uzaklık" gerçeği olduğunu. a ile b aynı işaretliyse iki ok aynı yönü gösterir ve kırmızı ok iki okun toplam uzunluğuna eşittir. Ters işaretliyse ikinci ok geri döner; geri dönülen kısım "boşa giden yol"dur ve fark tam 2 · min(|a|, |b|) olur. Rastgele denemelerde eşitsizliğin hiç bozulmadığını, eşitliğin yalnız aynı işaret ya da sıfır durumunda çıktığını görürsün. |a · b| satırı çarpmada böyle bir kayıp olmadığını (|a · b| = |a| · |b| her zaman), |a − b| satırı ise a ile b noktaları arasındaki uzaklığı gösterir.</div>
  <div class="sim">
    <h3>V grafiği okuma görevleri</h3>
    <div class="hint">Her görevde bir mutlak değer grafiği var: kimi saf matematik, kimi gerçek bir durum (bisiklet yolu, fırın, deprem tatbikatı, buluşma noktası). Önce grafiğe bak: tepe noktası nerede, V yukarı mı aşağı mı açılıyor, simetri ekseni hangisi, eksenleri nerede kesiyor? Sonra soruyu cevapla. Cevaptan sonra grafikte ilgili nokta işaretlenir ve açıklama gelir.</div>
    <div id="grBox"></div>
    <div class="ctrl"><button id="grReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Tepe noktasının bağlama göre farklı anlamlar taşıdığını: bisiklet yolunda istasyonun kendisi, fırında hedef sıcaklık, tatbikatta en kısa süre. Grafikten formüle geçişte tepe noktası ve bir nokta yeter; eksen kesişimleri ise uzaklık okumasıyla bulunur. Görevler en sık yapılan iki hatayı yakalar: |x − h|'deki h'nin işaretini ters okumak ve |x − 3| ile |x| − 3'ü aynı sanmak. Uzaklıklar toplamı görevi, sivri V yerine düz tabanlı bir grafiğin de mutlak değerden doğabileceğini gösterir.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Kırılma noktası kaydırıcıda a'yı 1'de tut, k'yi −3 yap ve h'yi değiştir. x-kesişimleri arasındaki uzaklık değişiyor mu? Neden? Sonra a'yı 0,5'e indir: aradaki uzaklık ne oldu? &nbsp; 2) Üçgen eşitsizliği laboratuvarında a = 4 seç. b'nin hangi değerleri için |a + b| = 1 olur? Bu b'ler için |a| + |b| kaç? &nbsp; 3) Parçalı tanım kurucuda |4 − x| + 1 fonksiyonu çıktığında, |x − 4| + 1 ile aynı parçaları yazdığına dikkat et. Uzaklık diliyle neden aynı olduklarını bir cümleyle açıkla.</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · |−7| + |3 − 8| − |(−2) · 4| işleminin sonucu ve |2 − √5| ifadesinin eşiti</h3>
    <ol class="steps"><li>|−7| = <b>7</b>.<div class="why">−7'nin sıfıra uzaklığı 7'dir.</div></li><li>|3 − 8| = |−5| = <b>5</b>.<div class="why">Önce içeriyi hesapla. Sık hata: |3| − |8| = −5 yazmak (mutlak değer çıkarmaya dağılmaz) ya da "eksiyi silip" 3 + 8 = 11 bulmak.</div></li><li>|(−2) · 4| = |−8| = <b>8</b> = |−2| · |4|.<div class="why">Mutlak değer çarpmaya dağılır: iki yol da 8 verir.</div></li><li>Sonuç: 7 + 5 − 8 = <b>4</b>.<div class="why">Mutlak değerler hesaplandıktan sonra kalan, sıradan bir toplama-çıkarmadır; sonucun negatif olması yasak değil, yalnız her |…| kendi başına negatif olamaz.</div></li><li>|2 − <span class="rad"><i>5</i></span>| = <b><span class="rad"><i>5</i></span> − 2</b>.<div class="why"><span class="rad"><i>5</i></span> ≈ 2,24 &gt; 2 olduğu için 2 − <span class="rad"><i>5</i></span> negatiftir; işaret değiştirilerek çıkar. Sonuç ≈ 0,24 &gt; 0 ✓.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · f(x) = |x − 2| − 3 fonksiyonunun grafiğini incele</h3>
    <ol class="steps"><li>Tablo: x = −1, 0, 1, 2, 3, 4, 5 için f(x) = 0, −1, −2, −3, −2, −1, 0.<div class="why">Kritik noktanın (x = 2) iki yanından eşit sayıda değer seç: simetri hemen görünür.</div></li><li>Tepe noktası <b>(2, −3)</b>, simetri ekseni <b>x = 2</b>.<div class="why">İçeri x − 2, x = 2'de sıfır; o anda f = −3. a = 1 &gt; 0: V yukarı açılıyor, en küçük değer −3, görüntü kümesi [−3, ∞).</div></li><li>y-ekseni: f(0) = |−2| − 3 = <b>−1</b> → (0, −1).<div class="why">x = 0 koymak yeter; |0 − 2| = 2.</div></li><li>x-ekseni: |x − 2| − 3 = 0 → |x − 2| = 3 → 2'ye uzaklığı 3 olanlar: <b>x = −1 ve x = 5</b>.<div class="why">Uzaklıkla oku: 2 − 3 = −1, 2 + 3 = 5. Tablodaki iki sıfır da bunu doğruluyor. Sık hata: (−5, 0) ve (1, 0) yazmak (h'nin işaretini ters almak).</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · f(x) = −2|x + 1| + 4: tepe, parçalar, kesişimler, alan</h3>
    <ol class="steps"><li>Tepe noktası <b>(−1, 4)</b>; a = −2 &lt; 0 → ters V, <b>en büyük değer 4</b>.<div class="why">x + 1 = 0 → x = −1. a negatif olduğu için tepe en yüksek noktadır; görüntü kümesi (−∞, 4].</div></li><li>Parçalar: x ≥ −1 için f(x) = −2(x + 1) + 4 = <b>−2x + 2</b>; x &lt; −1 için f(x) = 2(x + 1) + 4 = <b>2x + 6</b>.<div class="why">Sağ kolun eğimi a = −2 (azalan), sol kolun −a = 2 (artan). Kontrol x = −1: 2 + 2 = 4 ve −2 + 6 = 4 ✓.</div></li><li>x-ekseni: −2|x + 1| + 4 = 0 → |x + 1| = 2 → −1'e uzaklığı 2 olanlar: <b>x = −3 ve x = 1</b>. y-ekseni: f(0) = −2 + 4 = <b>2</b>.<div class="why">|x + 1| = |x − (−1)|: merkez −1. Tepe eksenin üstünde ve V ters olduğu için iki kesişim var.</div></li><li>Grafik ile x-ekseni arasındaki üçgen: taban 1 − (−3) = 4, yükseklik 4 → alan <b>8 birim kare</b>.<div class="why">Tepe noktası üçgenin üst köşesi, x-kesişimleri taban köşeleri. Alan = taban · yükseklik / 2 = 16 / 2.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Grafikten formül: tepe (3, −2), grafik (5, 2)'den geçiyor</h3>
    <ol class="steps"><li>f(x) = a|x − 3| − 2 biçiminde.<div class="why">Tepe (h, k) = (3, −2) iki sayıyı hemen verir; yalnız a bilinmiyor.</div></li><li>(5, 2): 2 = a · |5 − 3| − 2 → 2a = 4 → <b>a = 2</b>.<div class="why">Bilinen noktayı yerine koy. a &gt; 0 bekleniyordu: nokta tepenin üstünde.</div></li><li>Formül: <b>f(x) = 2|x − 3| − 2</b>. Simetrik nokta: (1, 2) de grafikte; 2 · 2 − 2 = 2 ✓.<div class="why">x = 3'e eşit uzaklıktaki x = 1 ve x = 5'te değerler eşit olmalı.</div></li><li>Kesişimler: f(0) = 6 − 2 = 4 → (0, 4); |x − 3| = 1 → x = 2 ve x = 4.<div class="why">2|x − 3| − 2 = 0 → |x − 3| = 1: 3'e uzaklığı 1 olanlar.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Buluşma noktası: T(x) = |x − 1| + |x − 5|</h3>
    <p>Günlük yaşam 4'teki iki arkadaş. Toplam yürüme fonksiyonunu parçalı yaz, en küçük değerini ve nerede alındığını bul.</p>
    <ol class="steps"><li>Kritik noktalar 1 ve 5: üç bölge.<div class="why">Her mutlak değerin içi kendi kritik noktasında işaret değiştirir.</div></li><li>x &lt; 1: (1 − x) + (5 − x) = <b>6 − 2x</b>; 1 ≤ x ≤ 5: (x − 1) + (5 − x) = <b>4</b>; x &gt; 5: (x − 1) + (x − 5) = <b>2x − 6</b>.<div class="why">Ortadaki bölgede x'ler sadeleşir: sabit fonksiyon. Uçlarda eğimler −2 ve 2.</div></li><li>En küçük değer <b>4</b>, <b>1 ≤ x ≤ 5</b> olan her x'te.<div class="why">Soldaki parça azalan, sağdaki artan; ortası düz. Uzaklık yorumu: aralıktaki bir nokta için iki uzaklığın toplamı tam iki durak arasındaki uzaklıktır. T(0) = 6, T(7) = 8 aralığın dışında daha büyük.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · |a| = 3 ve |b| = 5 ise |a + b|, |a − b| ve |a · b| hangi değerleri alabilir?</h3>
    <ol class="steps"><li>a ∈ {−3, 3}, b ∈ {−5, 5}: dört durum.<div class="why">|a| = 3, "a'nın sıfıra uzaklığı 3" demek: iki aday.</div></li><li>a + b ∈ {8, −2, 2, −8} → <b>|a + b| ∈ {2, 8}</b>.<div class="why">Aynı işaret: 3 + 5 = 8 (üçgen eşitsizliğinde eşitlik). Ters işaret: |3 − 5| = 2 = ||a| − |b|| (alt sınır).</div></li><li>a − b ∈ {−2, 8, −8, 2} → <b>|a − b| ∈ {2, 8}</b>.<div class="why">|a − b|, a ile b arasındaki uzaklık: ikisi sıfırın aynı tarafındaysa 2, farklı taraflarındaysa 8.</div></li><li><b>|a · b| = 15</b> her durumda.<div class="why">|a · b| = |a| · |b| = 3 · 5: çarpmada büyüklük işaretten bağımsızdır. Ayrıca her durumda |a + b| + |a − b| = 10 = 2 · 5 çıkar: biri 8 ise öbürü 2'dir.</div></li></ol></div>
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
    <div class="card"><b>Uzaklık ve tanım</b>|x| = 0'a uzaklık ≥ 0; |a − b| = |b − a| = a ile b arasındaki uzaklık. Parçalı: x ≥ 0'da x, x &lt; 0'da −x (pozitif!). İçeride ifade varsa kritik nokta içerinin sıfır olduğu x.</div>
    <div class="card"><b>Grafik a|x − h| + k</b>Tepe (h, k), simetri ekseni x = h. a &gt; 0: V, en küçük değer k; a &lt; 0: ∧, en büyük değer k. |a| dikliği belirler; sağ kol eğimi a, sol kol −a. |x − 2| sağa, |x + 2| sola kayar.</div>
    <div class="card"><b>Kesişimler ve okuma</b>y-ekseni: f(0) = a|h| + k. x-ekseni: |x − h| = −k/a'yı uzaklıkla oku: h'nin iki yanında, simetrik iki nokta (ya da bir ya da hiç). |x − 3| = 2 → x = 1 ya da 5.</div>
    <div class="card"><b>Özellikler</b>|a · b| = |a| · |b|, |a/b| = |a|/|b|, |−x| = |x|, |x|² = x². Üçgen eşitsizliği |a + b| ≤ |a| + |b|: yol ≥ uzaklık; eşitlik yalnız aynı işaret ya da sıfır. |a + b| ≠ |a| + |b|, |a − b| ≠ |a| − |b| genelde.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>"Mutlak değer eksiyi siler" deyip içeriyi hesaplamamak: |3 − 8| = 5'tir; 11 ya da −5 değil. |x − 5| ≠ x + 5.</li>
    <li>Parçalı tanımda "x &lt; 0 ise |x| = −x negatiftir" sanmak: x negatifken −x pozitiftir.</li>
    <li>Tepe noktasını işaret hatasıyla okumak: |x + 4| − 1'in tepesi (−4, −1)'dir; (4, −1) değil. |x + 2| x'in −2'ye uzaklığıdır.</li>
    <li>Mutlak değeri toplamaya ve çıkarmaya dağıtmak: |3 + (−5)| = 2 ≠ 8. Yalnız çarpma ve bölmeye dağılır.</li>
    <li>|x − 3| = 2 gibi okumalarda tek çözüm yazmak (yalnız 5) ya da |x − 3| ile |x| − 3'ü aynı sanmak: biri sağa, öbürü aşağı kaymış V'dir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta |x − 3| = 2 gibi ifadeleri uzaklıkla okudun ve V grafiğinin eksenleri nerede kestiğini buldun. Gelecek hafta (<b>H8 · Doğrusal denklem ve eşitsizlikler</b>) denklem çözmeyi bir terazi gibi sistemli hâle getireceğiz ve eşitsizliklere geçeceğiz: bir eşitsizliği negatif bir sayıyla çarpınca yönü neden değişir, çözüm kümesi nasıl aralık olarak yazılır (H2'ye dönüş), bir eşitsizlik "her x için" ya da "hiçbir x için" ne zaman sağlanır? Hazırlık: 2 &lt; 5 doğru bir eşitsizlik. İki tarafı −1 ile çarp: −2 ile −5'i sayı doğrusuna yerleştir. Hangisi büyük? Mutlak değerli denklem ve eşitsizliklerin sistemli çözümü ise 9. haftada, bu iki haftanın birleşimi olarak gelecek.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# ---------------- Aralıklı tekrar ----------------
MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> y = 2x − 4 ve y = −x + 5 doğrularının kesişim noktası hangisidir?","o":["(3, 2)","(2, 3)","(9, 14)","(2, 0)"],"a":0,"e":"2x − 4 = −x + 5 → 3x = 9 → x = 3, y = 2 · 3 − 4 = 2; kontrol: −3 + 5 = 2 ✓. (2, 3) koordinatların yerini değiştirmektir (yalnız ikinci doğrunun üzerinde); (9, 14), 3x = 9'dan x = 9 almaktır; (2, 0) ise birinci doğrunun x-kesişimidir: iki doğrunun kesişimini eksen kesişimiyle karıştırmak. Bu hafta: V grafiğinin iki kolu tepe noktasında böyle buluşur."},
 {"s":"<span class='tag'>2 hafta önce</span> f(x) = 4 − 0,5x fonksiyonunda x 6 artarsa f(x) nasıl değişir?","o":["3 azalır","3 artar","0,5 azalır","1 azalır"],"a":0,"e":"Δf = a · Δx = (−0,5) · 6 = −3: f(x) 3 azalır. \"3 artar\" eğimin işaretini kaçırmaktır; 0,5, birim değişimi (x 1 artınca) toplam değişim sanmaktır; 1 ise f(6) = 4 − 3 = 1 değerini değişim sanmaktır. Bu hafta: V'nin her kolu böyle bir doğru parçası; sağ kolun eğimi a, sol kolun −a."},
 {"s":"<span class='tag'>4 hafta önce</span> Aşağıdaki işlemlerden hangisinin sonucu rasyonel bir sayıdır?","o":["√12 · √3","√12 + √3","√12 − √3","3 + √3"],"a":0,"e":"√12 · √3 = √36 = 6: rasyonel. √12 = 2√3 olduğundan √12 + √3 = 3√3 ve √12 − √3 = √3: ikisi de irrasyonel. 3 + √3, rasyonel ile irrasyonelin toplamı: daima irrasyonel. Bu hafta: |√3 − 2| gibi ifadeleri sadeleştirmek için sayının işaretini (√3 ≈ 1,73 &lt; 2) bilmek gerekecek: |√3 − 2| = 2 − √3."}]

# ---------------- Test ----------------
Q5SVG=qsvg([(-1,2,2,-1),(2,-1,5,2)],(-1,5),(-2,3),1,1,'x','y',pts=[(0,1),(2,-1),(4,1)],label='V biçiminde mutlak değer grafiği')
QUIZ_L=[
 {"s":"|−6| − |2 − 5| işleminin sonucu kaçtır?","o":["3","9","−9","−3"],"a":0,"e":"|−6| = 6, |2 − 5| = |−3| = 3; 6 − 3 = 3. 9, |2 − 5|'i −3 alıp 6 − (−3) yapmaktır (içeriyi hesaplayıp mutlak değeri almamak); −9 ve −3, |−6|'yı −6 almaktır: mutlak değer hiçbir zaman negatif değildir."},
 {"s":"f(x) = |x + 4| − 1 fonksiyonunun grafiğinin tepe noktası hangisidir?","o":["(−4, −1)","(4, −1)","(−1, −4)","(4, 1)"],"a":0,"e":"Tepe, içerinin sıfır olduğu yerdedir: x + 4 = 0 → x = −4; o anda f = −1. (4, −1) \"artı görünce sağa\" hatasıdır; (−1, −4) koordinatların yerini değiştirmektir; (4, 1) iki işareti birden ters okumaktır."},
 {"tag":'bağlam',"s":"Bir fırın 180 °C'ye ayarlıdır. Dört termometre ölçümünün hedeften işaretli farkları (T − 180) toplanınca 0 çıkıyor. Buna göre hangisi doğrudur?","o":['Ölçümler sapıyor olabilir; artı ve eksi farklar birbirini götürür',"Fırın hiç sapmıyor; dört ölçümün her biri tam olarak 180 °C'ye eşittir",'Ortalama sapma |T − 180| ile hesaplanınca da kesinlikle 0 çıkar',"Ölçümlerden en az ikisinin 180 °C'nin üstünde olması gerekir"],"a":0,"e":'İşaretli farklarda artılar ve eksiler birbirini götürür: −5, +2, +3, 0 farklarının toplamı 0\'dır ama fırın sapmaktadır. Sapmanın büyüklüğü |T − 180| ile ölçülür; bu örnekte ortalama sapma (5 + 2 + 3 + 0)/4 = 2,5 °C\'dir. "Her biri 180 °C" ve "ortalama sapma da 0" işaretli farkı mutlak değerle karıştırmaktır; −3, +3, 0, 0 farklarında hedefin üstünde yalnız bir ölçüm vardır.'},
 {"s":"Sayı doğrusunda 3'e uzaklığı 2 birim olan sayılar hangileridir?","o":["1 ve 5","Yalnız 5","−5 ve −1","−2 ve 2"],"a":0,"e":"|x − 3| = 2: 3'ten 2 sağa 5, 2 sola 1. \"Yalnız 5\" sol yandaki noktayı unutmaktır; −5 ve −1, −3'e uzaklığı 2 olan sayılardır (|x + 3| = 2); −2 ve 2 ise 0'a uzaklığı 2 olanlardır (|x| = 2): merkezi unutmak."},
 {"s":"Grafiği aşağıda verilen fonksiyon hangisidir? (Grafik (0, 1), (2, −1) ve (4, 1) noktalarından geçiyor; (2, −1) noktası kolların birleştiği köşedir.)"+Q5SVG,"o":["f(x) = |x − 2| − 1","f(x) = |x + 2| − 1","f(x) = |x − 2| + 1","f(x) = |x − 1| − 2"],"a":0,"e":"Tepe (2, −1): f(x) = a|x − 2| − 1. (4, 1): 1 = 2a − 1 → a = 1. |x + 2| − 1'in tepesi (−2, −1): h'nin işaretini ters okumak. |x − 2| + 1'in tepesi (2, 1): k'nin işaretini ters okumak. |x − 1| − 2 ise h ile k'nin yerini değiştirmektir."},
 {"s":"f(x) = −2|x − 1| + 3 fonksiyonu için aşağıdakilerden hangisi doğrudur?","o":["En büyük değeri 3'tür","En küçük değeri 3'tür","Tepe noktası (−1, 3)'tür","Grafiği x-eksenini kesmez"],"a":0,"e":"a = −2 &lt; 0: grafik ters V, tepe (1, 3) en yüksek nokta; en büyük değer 3, en küçük değer yok. Tepe (−1, 3) değil, (1, 3). Tepe eksenin üstünde ve V aşağı açıldığı için x-eksenini iki noktada keser: |x − 1| = 1,5 → x = −0,5 ve x = 2,5."},
 {"tag":"bağlam","s":"Kocaeli'de düz bir bisiklet yolunda, yolun başından itibaren 4. km'de bir istasyon vardır. Bir bisikletli yolun 1. km'sinden 9. km'sine sabit hızla gidiyor. Yolculuk boyunca istasyona uzaklığı nasıl değişir?","o":["Önce 3 km'den 0'a azalır, sonra 5 km'ye çıkar","Sürekli artar: 1 km'den 9 km'ye çıkar","Önce 3 km'den 0'a azalır, sonra 0'da kalır","Önce −3 km'den 0'a, sonra 5 km'ye artar"],"a":0,"e":"d(x) = |x − 4|: d(1) = 3, d(4) = 0, d(9) = 5. İstasyona yaklaşırken uzaklık azalır, geçince artar (V). \"1'den 9'a artar\" konum ile uzaklığı karıştırmaktır. \"0'da kalır\" istasyonu geçince uzaklığın büyüdüğünü unutmaktır. −3 km, işaretli farkı (1 − 4) uzaklık sanmaktır: uzaklık negatif olamaz."},
 {"s":"a = −3 ve b = 5 için aşağıdakilerden hangisi doğrudur?","o":["|a + b| = 2 ve |a| + |b| = 8","|a + b| = 8 ve |a| + |b| = 8","|a + b| = 2 ve |a| + |b| = 2","|a + b| = −2 ve |a| + |b| = 8"],"a":0,"e":"a + b = 2 → |a + b| = 2; |a| + |b| = 3 + 5 = 8. 2 &lt; 8: a ile b ters işaretli olduğu için üçgen eşitsizliği kesin (eşitsiz) sağlanır. \"İkisi de 8\" mutlak değeri toplamaya dağıtmaktır; \"ikisi de 2\" tersini yapmaktır; −2 ise mutlak değerin negatif olabileceğini sanmaktır."},
 {"tag":"bağlam","s":"Bir deprem tatbikatında düz bir cadde üzerindeki toplanma alanı caddenin başından 300 m uzaktadır. Caddenin başından x m uzaktaki bir evden toplanma alanına yürüme süresi t(x) = |x − 300| / 60 dakikadır. Yürüme süresi tam 4 dakika olan evler caddenin başından kaç m uzaktadır?","o":["60 m ve 540 m","Yalnız 540 m","−240 m ve 240 m","240 m ve 540 m"],"a":0,"e":"|x − 300| / 60 = 4 → |x − 300| = 240: 300'e uzaklığı 240 m olan konumlar 300 − 240 = 60 m ve 300 + 240 = 540 m. \"Yalnız 540\" toplanma alanının öbür yanını unutmaktır; ±240, merkezi (300) unutup |x| = 240 okumaktır; 240 m ise 240'ı konum sanmaktır (oradan süre 1 dk)."},
 {"tag":"bağlam","s":"İki arkadaş düz bir yol üzerinde 1. km ve 7. km'deki evlerde oturuyor. Telefonlarındaki harita uygulamasıyla yol üzerinde bir buluşma noktası x seçecekler; toplam yürüme T(x) = |x − 1| + |x − 7| km'dir. T(x)'in en küçük değeri ve bu değerin alındığı x'ler için hangisi doğrudur?","o":["6 km; 1 ≤ x ≤ 7 olan her x için","6 km; yalnız x = 4 için","0 km; x = 1 ve x = 7 için","8 km; yalnız x = 4 için"],"a":0,"e":"1 ≤ x ≤ 7 için T(x) = (x − 1) + (7 − x) = 6: aralıktaki her nokta iki eve uzaklıklar toplamı olarak tam aradaki uzaklığı verir. Dışarıda daha büyük: T(0) = 8, T(9) = 10. \"Yalnız x = 4\" orta noktayı tek çözüm sanmaktır; \"0 km\" her bir mutlak değerin ayrı ayrı sıfır olduğu yerleri toplamın sıfırı sanmaktır (T(1) = 6); 8 = 1 + 7 ise kritik noktaları toplamaktır."},
 {"s":"y = |x − 2| + 1 fonksiyonunun grafiği ile y = 4 doğrusu arasında kalan kapalı bölgenin alanı kaç birim karedir?","o":["9","18","12","6"],"a":0,"e":"|x − 2| + 1 = 4 → |x − 2| = 3 → x = −1 ve x = 5: taban 6. Tepe (2, 1), doğru y = 4: yükseklik 4 − 1 = 3. Alan 6 · 3 / 2 = 9. 18, 2'ye bölmeyi unutmaktır; 12, yüksekliği tepe yerine x-ekseninden (4) ölçmektir; 6 ise tabanı alan sanmaktır."},
 {"s":"a ve b gerçek sayılar, |a| = 4 ve |b| = 7'dir. |a + b| + |a − b| toplamı kaçtır?","o":["14","22","6","11"],"a":0,"e":"a ile b aynı işaretliyse |a + b| = 11, |a − b| = 3; ters işaretliyse |a + b| = 3, |a − b| = 11. Her durumda 11 + 3 = 14 (= 2 · 7). 22, iki terimi de 11 sanmaktır (mutlak değeri toplamaya ve çıkarmaya dağıtmak); 6, ikisini de 3 sanmaktır; 11 ise yalnız |a| + |b|'yi yazmaktır."},
 {"open":True,"s":"f(x) = |x + 1| − 2 fonksiyonu veriliyor. a) f'yi parçalı (iki kurallı) yaz. b) Tepe noktasını, simetri eksenini ve en küçük değerini bul. c) Grafiğin eksenleri kestiği noktaları bul; x-kesişimlerini uzaklıkla açıkla. d) Bu grafik y = |x| grafiğinden hangi kaydırmalarla elde edilir?","ans":"a) x ≥ −1 için f(x) = x + 1 − 2 = x − 1; x &lt; −1 için f(x) = −(x + 1) − 2 = −x − 3. b) Tepe (−1, −2), simetri ekseni x = −1, en küçük değer −2 (görüntü kümesi [−2, ∞)). c) y-ekseni: f(0) = 1 − 2 = −1 → (0, −1). x-ekseni: |x + 1| = 2 → −1'e uzaklığı 2 olan sayılar: x = −3 ve x = 1 → (−3, 0), (1, 0). d) 1 birim sola, 2 birim aşağı.","e":"İki parça + x = −1'de süreklilik kontrolü (−2) + tepe/simetri/en küçük değer + y- ve x-kesişimleri (uzaklık okuması, −1 ± 2) + sola/aşağı kaydırma beklenir."},
 {"open":True,"s":"Bir öğrenci \"Her a ve b gerçek sayısı için |a + b| = |a| + |b|'dir\" diyor. a) İddiayı çürüten bir örnek ver. b) Eşitlik hangi durumlarda sağlanır? c) Sayı doğrusunda 0'dan başlayıp önce a, sonra b kadar yürüyen biri düşünerek |a + b| ile |a| + |b| arasındaki genel ilişkiyi açıkla.","ans":"a) a = 3, b = −5: |a + b| = 2, |a| + |b| = 8; 2 ≠ 8. b) a ile b aynı işaretliyse (ikisi de pozitif ya da ikisi de negatif) ya da biri 0 ise. c) |a| + |b| yürünen toplam yoldur; |a + b| varılan noktanın başlangıca uzaklığıdır. Aynı yönde yürünürse geri dönüş olmaz, ikisi eşittir; ters yönde yürünürse bir kısım yol geri yürünür ve uzaklık yoldan küçük kalır. Bu yüzden her zaman |a + b| ≤ |a| + |b| (üçgen eşitsizliği).","e":"Karşı örnek (ters işaretli sayılar) + eşitlik koşulu (aynı işaret ya da sıfır) + yol/uzaklık yorumu ve ≤ sonucu beklenir."}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# ---------------- Simülasyon verileri ----------------
def absdisp(m,p,q,k):
    """m|px + q| + k ifadesini yazar."""
    m,p,q,k=Fr(m),Fr(p),Fr(q),Fr(k)
    if p==1: inner='x'+('' if q==0 else (' + ' if q>0 else ' − ')+fmt(abs(q)))
    elif p==-1: inner=fmt(q)+' − x'
    else: inner=fmt(p)+'x'+('' if q==0 else (' + ' if q>0 else ' − ')+fmt(abs(q)))
    s=('' if m==1 else '−' if m==-1 else fmt(m))+'|'+inner+'|'
    if k: s+=(' + ' if k>0 else ' − ')+fmt(abs(k))
    return 'f(x) = '+s
PCD=[(1,1,-4,0),(1,1,3,-2),(2,1,-1,3),(-1,1,-2,5),(1,2,-6,0),(-3,1,1,6),(1,-1,4,1),(Fr(1,2),1,4,-2),(-1,2,2,4)]
PC=[]
for (m,p,q,k) in PCD:
    m,p,q,k=Fr(m),Fr(p),Fr(q),Fr(k)
    a=m*abs(p); h=-q/p
    r=(a,k-a*h); l=(-a,k+a*h)
    fx=lambda x:m*abs(p*x+q)+k
    for x in [h+Fr(t,2) for t in range(-8,9)]:
        assert fx(x)==(r[0]*x+r[1] if x>=h else l[0]*x+l[1])
    assert r[0]*h+r[1]==l[0]*h+l[1]==k
    PC.append({"f":absdisp(m,p,q,k),"a":float(a),"h":float(h),"k":float(k),"r":[float(r[0]),float(r[1])],"l":[float(l[0]),float(l[1])]})
assert [p["f"] for p in PC]==["f(x) = |x − 4|","f(x) = |x + 3| − 2","f(x) = 2|x − 1| + 3","f(x) = −|x − 2| + 5","f(x) = |2x − 6|","f(x) = −3|x + 1| + 6","f(x) = |4 − x| + 1","f(x) = 0,5|x + 4| − 2","f(x) = −|2x + 2| + 4"]
assert PC[4]["r"]==[2,-6] and PC[4]["l"]==[-2,6] and PC[6]["r"]==[1,-3] and PC[6]["l"]==[-1,5] and PC[8]["r"]==[-2,2] and PC[8]["l"]==[2,6] and PC[7]["r"]==[0.5,0] and PC[7]["l"]==[-0.5,-4]

# V grafiği okuma görevleri: s = [[(x,y),...], renk, etiket, kesikli]
def Vp(a,h,k,x0,x1):
    f=lambda x:Fr(a)*abs(Fr(x)-Fr(h))+Fr(k)
    xs=[Fr(x0)]+([Fr(h)] if x0<h<x1 else [])+[Fr(x1)]
    return [[float(x),float(f(x))] for x in xs]
def Sp(h1,h2,x0,x1):
    f=lambda x:abs(Fr(x)-h1)+abs(Fr(x)-h2)
    return [[float(x),float(f(x))] for x in [Fr(x0),Fr(h1),Fr(h2),Fr(x1)]]
def Hp(c,x0,x1): return [[x0,c],[x1,c]]
GR=[
 {"c":"Grafikte bir mutlak değer fonksiyonu görülüyor. Kolların birleştiği köşe (−1, 2)'de; grafik (1, 4) ve (−3, 4) noktalarından da geçiyor.","q":"Grafikteki fonksiyon hangisidir?","o":["f(x) = |x + 1| + 2","f(x) = |x − 1| + 2","f(x) = |x + 2| + 1","f(x) = |x + 1| − 2"],"a":0,"e":"Tepe (h, k) = (−1, 2): içeri x = −1'de sıfır olmalı → |x + 1|; k = 2. (1, 4): |2| + 2 = 4 ✓ → a = 1. |x − 1| + 2'nin tepesi (1, 2); |x + 2| + 1'de h ile k yer değiştirmiş; |x + 1| − 2'nin tepesi (−1, −2).","g":{"x0":-5,"x1":3,"xl":"x","yl":"y","s":[[Vp(1,-1,2,-5,3),0,"f",0]],"k":[-1,2]}},
 {"c":"f(x) = −2|x − 3| + 4 fonksiyonunun grafiği.","q":"Fonksiyonun en büyük değeri ve bu değeri aldığı x hangisidir?","o":["4; x = 3'te","3; x = 4'te","4; x = 1 ve x = 5'te","En büyük değeri yoktur"],"a":0,"e":"a = −2 &lt; 0: ters V, tepe (3, 4) en yüksek nokta. \"3; x = 4\" koordinatları karıştırmaktır. x = 1 ve x = 5 grafiğin x-eksenini kestiği yerlerdir (|x − 3| = 2): orada değer 0. En büyük değeri olmayan, a &gt; 0 olan V'dir.","g":{"x0":0,"x1":6,"xl":"x","yl":"y","s":[[Vp(-2,3,4,0,6),0,"f",0]],"k":[3,4]}},
 {"c":"Körfez kıyısındaki düz bir yürüyüş yolunda, yolun başından 6. km'de bir çeşme var. Grafik, yol üzerindeki konuma (x, km) göre çeşmeye uzaklığı (d, km) gösteriyor; kesikli çizgi d = 2.","q":"Çeşmeye uzaklığı 2 km olan noktalar hangileridir?","o":["4. km ve 8. km","Yalnız 8. km","−4. km ve 4. km","2. km ve 6. km"],"a":0,"e":"d(x) = |x − 6| = 2 → 6'dan 2 geri ve 2 ileri: 4. ve 8. km. Grafikte kesikli doğrunun V'yi kestiği iki nokta. \"Yalnız 8\" geri yöndeki noktayı unutmaktır; −4 ve 4, merkezi 0 sanmaktır; 2 ve 6, uzaklığı konum sanmaktır.","g":{"x0":0,"x1":10,"xl":"x (km)","yl":"d (km)","s":[[Vp(1,6,0,0,10),0,"d",0],[Hp(2,0,10),2,"d = 2",1]],"k":[8,2]}},
 {"c":"Mutfakta bir fırın 180 °C'ye ayarlı. Grafik, fırının iç sıcaklığına (T) göre hedeften sapmayı s(T) = |T − 180| gösteriyor.","q":"Grafiğin kırıldığı ve sapmanın 0 olduğu nokta neyi anlatır?","o":["Fırın tam hedef sıcaklıkta, 180 °C'de","Fırın kapalı, sıcaklık 0 °C","Sapma bu noktada en büyüktür","Fırın 180 °C'den sonra soğumaya başlar"],"a":0,"e":"Tepe (180, 0): T = 180'de sapma sıfır, fırın tam hedefte. Yatay eksen sıcaklık, dikey eksen sapma: 0 °C sıcaklık başka bir nokta. Bu V'de tepe en küçük değerdir. Grafik sıcaklığın zamanla değişimini değil, sapmanın sıcaklığa bağlılığını gösterir: \"soğuma\" okunamaz.","g":{"x0":160,"x1":200,"xl":"T (°C)","yl":"s (°C)","s":[[Vp(1,180,0,160,200),0,"s",0]],"k":[180,0]}},
 {"c":"f(x) = |x − 2| − 3 fonksiyonunun grafiği.","q":"Grafik x-eksenini hangi noktalarda keser?","o":["(−1, 0) ve (5, 0)","(−5, 0) ve (1, 0)","(2, −3)","(0, −1)"],"a":0,"e":"|x − 2| = 3 → 2'ye uzaklığı 3 olanlar: −1 ve 5. (−5, 0) ve (1, 0), h'nin işaretini ters almaktır (merkez −2). (2, −3) tepe noktası; (0, −1) y-ekseniyle kesişimdir.","g":{"x0":-3,"x1":7,"xl":"x","yl":"y","s":[[Vp(1,2,-3,-3,7),0,"f",0]],"k":[5,0]}},
 {"c":"f(x) = 0,5|x + 2| − 1 fonksiyonunun grafiği.","q":"Grafiğin simetri ekseni hangisidir?","o":["x = −2","x = 2","y = −1","x = 0"],"a":0,"e":"Simetri ekseni tepe noktasından geçen dikey doğrudur: tepe (−2, −1) → x = −2. x = 2 işaret hatasıdır; y = −1 tepeden geçen yatay doğrudur, simetri ekseni değil; x = 0 (y-ekseni) yalnız |x|'in simetri eksenidir. a = 0,5 kolları yayvanlaştırır ama ekseni değiştirmez.","g":{"x0":-8,"x1":4,"xl":"x","yl":"y","s":[[Vp(0.5,-2,-1,-8,4),0,"f",0]],"k":[-2,-1]}},
 {"c":"Kocaeli'de bir deprem tatbikatında toplanma alanı caddenin başından 400 m uzakta. Grafik, evin konumuna (x, m) göre toplam süreyi gösteriyor: t(x) = |x − 400| / 80 + 2 (dakika; yürüme + kayıt).","q":"Formüldeki 2 sayısı grafikte neyi gösterir?","o":["En kısa süreyi: tepe noktasının yüksekliği","Yürüme hızını: dakikada 2 m","Toplanma alanının yerini: 2. metre","Grafiğin 2 birim sağa kaydığını"],"a":0,"e":"k = 2 dikey kaymadır: tepe (400, 2). Toplanma alanının hemen yanındaki ev için bile 2 dk gerekir; en kısa süre budur. Yürüme hızı kolların eğiminden okunur (1/80 dk/m → 80 m/dk); toplanma alanının yeri h = 400; sağa kayma h'den gelir, k'den değil.","g":{"x0":0,"x1":800,"xl":"x (m)","yl":"t (dk)","s":[[Vp(Fr(1,80),400,2,0,800),0,"t",0]],"k":[400,2]}},
 {"c":"y = |x| grafiği ve y = 2 doğrusu (kesikli).","q":"İki grafiğin kesişim noktaları ve aralarında kalan üçgenin alanı hangisidir?","o":["(−2, 2) ve (2, 2); 4 birim kare","(−2, 2) ve (2, 2); 8 birim kare","Yalnız (2, 2); 2 birim kare","(0, 0) ve (2, 2); 4 birim kare"],"a":0,"e":"|x| = 2 → x = −2 ve 2: iki kesişim. Üçgenin tabanı 4, yüksekliği (tepe (0, 0)'dan doğruya) 2: alan 4 · 2 / 2 = 4. 8, 2'ye bölmeyi unutmaktır; \"yalnız (2, 2)\" sol kolu unutmaktır; (0, 0) tepe noktasıdır, doğrunun üzerinde değil.","g":{"x0":-4,"x1":4,"xl":"x","yl":"y","s":[[Vp(1,0,0,-4,4),0,"|x|",0],[Hp(2,-4,4),2,"y = 2",1]],"k":[2,2]}},
 {"c":"Düz bir yol üzerinde 1. km ve 5. km'de iki durak var. Grafik, yol üzerindeki bir buluşma noktasına (x, km) iki duraktan toplam yürüme mesafesini gösteriyor: T(x) = |x − 1| + |x − 5|.","q":"En kısa toplam yürüme kaç km'dir ve nerede alınır?","o":["4 km; 1 ile 5 arasındaki her noktada","4 km; yalnız 3. km'de","0 km; 1. ve 5. km'de","6 km; yalnız 3. km'de"],"a":0,"e":"Grafiğin tabanı düz: 1 ≤ x ≤ 5'te T(x) = 4, iki durak arasındaki uzaklık. Orta nokta (3) bu aralıktaki noktalardan yalnız biridir. Duraklarda T = 4, sıfır değil: orada yalnız bir terim sıfırdır. 6 = 1 + 5, kritik noktaları toplamaktır (T(3) = 4).","g":{"x0":-1,"x1":7,"xl":"x (km)","yl":"T (km)","s":[[Sp(1,5,-1,7),0,"T",0]],"k":[3,4]}},
 {"c":"Mavi: y = |x − 3|. Sarı (kesikli): y = |x| − 3.","q":"Bu iki grafik için hangisi doğrudur?","o":["Biri |x|'in 3 birim sağa, öbürü 3 birim aşağı kaymışıdır","İki grafik her x için çakışır","|x − 3| grafiği |x|'in 3 birim sola kaymışıdır","|x| − 3 grafiği |x|'in 3 birim sağa kaymışıdır"],"a":0,"e":"|x − 3|: tepe (3, 0), yatay kayma. |x| − 3: tepe (0, −3), dikey kayma. Grafikler x ≥ 3'te üst üste biner (ikisi de x − 3) ama x &lt; 3'te ayrılır: örneğin x = 0'da 3 ve −3. Mutlak değer çıkarmaya dağılmaz: |x − 3| ≠ |x| − 3.","g":{"x0":-5,"x1":7,"xl":"x","yl":"y","s":[[Vp(1,3,0,-5,7),0,"|x − 3|",0],[Vp(1,0,-3,-5,7),1,"|x| − 3",1]],"k":[3,0]}}]
for q in GR:
    assert 0<=q["a"]<4 and len(set(q["o"]))==4
    kx,ky=q["g"]["k"]; ok=False
    for s in q["g"]["s"]:
        pts=s[0]
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            if x0<=kx<=x1 and abs(y0+(y1-y0)*(kx-x0)/(x1-x0)-ky)<1e-9: ok=True
    assert ok,q["c"]

SIM=r"""
/* --- yardımcılar --- */
document.head.insertAdjacentHTML('beforeend','<style>.svgwrap svg text{paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}.pw{display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap}.pw .br{font-size:2.4em;line-height:1;font-weight:200}.pw .cs{display:inline-flex;flex-direction:column;gap:2px}.ptRow input{width:84px}</style>');
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b];}return a||1;}
function fmtN(v){if(v==null||!isFinite(v))return 'tanımsız';let r=Math.round(v*1000)/1000;if(Object.is(r,-0))r=0;return String(r).replace('.',',').replace('-','−');}
function fracS(n,d){if(d<0){n=-n;d=-d;}const g=gcd(n,d);n/=g;d/=g;return d===1?fmtN(n):(n<0?'−':'')+Math.abs(n)+'/'+d;}
function linS(aV,aAbs,bV,bAbs,nm){let s='';if(Math.abs(aV)>1e-12)s=(aV<0?'−':'')+(aAbs==='1'?'':aAbs)+'x';
  if(Math.abs(bV)>1e-12||!s)s=s?s+(bV<0?' − ':' + ')+bAbs:(bV<0?'−':'')+bAbs;return (nm||'f')+'(x) = '+s;}
const linD=(a,b,nm)=>linS(a,fmtN(Math.abs(a)),b,fmtN(Math.abs(b)),nm);
const linE=(a,b)=>linD(a,b).slice(7);
const num=v=>{const s=String(v).trim().replace(/−/g,'-').replace(',','.');return s===''?NaN:+s;};
function nice(r,n){const c=[1,2,2.5,5];let p=Math.pow(10,Math.floor(Math.log10(r/n)));for(let k=0;k<30;k++){for(const m of c){if(r/(m*p)<=n+1e-9)return m*p;}p*=10;}return p;}
function rng(vals,n){let lo=Math.min(...vals),hi=Math.max(...vals);if(hi-lo<1e-9){lo-=1;hi+=1;}const s=nice(hi-lo,n||8);
  let L=Math.floor(lo/s+1e-9)*s,H=Math.ceil(hi/s-1e-9)*s;if(H-hi<0.2*s)H+=s;if(lo!==0&&lo-L<0.2*s)L-=s;return {lo:L,hi:H,s};}
function plot(svg,o){svg.innerHTML='';const W=o.W||400,H=o.H||330,L=44,R=12,B=34;
  const T=o.yl?26:12;const X=x=>L+(x-o.x0)/(o.x1-o.x0)*(W-L-R),Y=y=>H-B-(y-o.y0)/(o.y1-o.y0)*(H-T-B);
  const ln=css('--line'),ink2=css('--ink2'),ink=css('--ink');
  const cid=svg.id+'Cp',defs=el('defs',{}),cp=el('clipPath',{id:cid});cp.appendChild(el('rect',{x:L,y:T,width:W-L-R,height:H-T-B}));defs.appendChild(cp);svg.appendChild(defs);
  const nx=Math.round((o.x1-o.x0)/o.sx),ny=Math.round((o.y1-o.y0)/o.sy);
  for(let i=0;i<=nx;i++){const x=o.x0+i*o.sx;svg.appendChild(el('line',{x1:X(x),y1:Y(o.y0),x2:X(x),y2:Y(o.y1),stroke:ln,'stroke-width':1}));if(!o.lx||i%o.lx===0)svg.appendChild(el('text',{x:X(x),y:H-B+15,'text-anchor':'middle','font-size':'11',fill:ink2},fmtN(x)));}
  for(let i=0;i<=ny;i++){const y=o.y0+i*o.sy;svg.appendChild(el('line',{x1:X(o.x0),y1:Y(y),x2:X(o.x1),y2:Y(y),stroke:ln,'stroke-width':1}));if(!o.ly||i%o.ly===0)svg.appendChild(el('text',{x:L-5,y:Y(y)+4,'text-anchor':'end','font-size':'11',fill:ink2},fmtN(y)));}
  if(o.y0<=0&&o.y1>=0)svg.appendChild(el('line',{x1:X(o.x0),y1:Y(0),x2:X(o.x1),y2:Y(0),stroke:ink,'stroke-width':1.6}));
  if(o.x0<=0&&o.x1>=0)svg.appendChild(el('line',{x1:X(0),y1:Y(o.y0),x2:X(0),y2:Y(o.y1),stroke:ink,'stroke-width':1.6}));
  if(o.xl)svg.appendChild(el('text',{x:W-R,y:H-3,'text-anchor':'end','font-size':'12','font-weight':'700',fill:ink},o.xl));
  if(o.yl)svg.appendChild(el('text',{x:4,y:4,'font-size':'12','font-weight':'700',fill:ink,'dominant-baseline':'hanging'},o.yl));
  const g=el('g',{'clip-path':'url(#'+cid+')'});svg.appendChild(g);
  return {X,Y,g,svg,o,inX:x=>x>=o.x0-1e-9&&x<=o.x1+1e-9,inY:y=>y>=o.y0-1e-9&&y<=o.y1+1e-9};}
function dot(P,x,y,col,r,lab,dx,dy){if(!P.inX(x)||!P.inY(y))return;P.svg.appendChild(el('circle',{cx:P.X(x),cy:P.Y(y),r:r||6,fill:col,stroke:'#fff','stroke-width':2}));
  if(lab)P.svg.appendChild(el('text',{x:P.X(x)+(dx==null?9:dx),y:P.Y(y)+(dy==null?-8:dy),'text-anchor':dx<0?'end':'start','font-size':'13','font-weight':'700',fill:col,stroke:css('--bg'),'stroke-width':3,'paint-order':'stroke'},lab));}
function vLine(P,x,at){const o=P.o;P.g.appendChild(el('line',Object.assign({x1:P.X(x),y1:P.Y(o.y0),x2:P.X(x),y2:P.Y(o.y1)},at)));}
function path(P,pts,at){P.g.appendChild(el('path',Object.assign({d:pts.map((q,i)=>(i?'L':'M')+P.X(q[0]).toFixed(1)+' '+P.Y(q[1]).toFixed(1)).join(' '),fill:'none'},at)));}
/* kesirler (tam sayı pay/payda) */
function R(n,d){d=d==null?1:d;if(d<0){n=-n;d=-d;}const g=gcd(n,d);return {n:n/g,d:d/g};}
const Rv=r=>r.n/r.d,Rs=r=>fracS(r.n,r.d);
const Radd=(p,q)=>R(p.n*q.d+q.n*p.d,p.d*q.d),Rsub=(p,q)=>R(p.n*q.d-q.n*p.d,p.d*q.d);
const ptS=(x,y)=>{const s=[x,y].map(fmtN);return '('+s[0]+(s.some(t=>t.indexOf(',')>=0)?'; ':', ')+s[1]+')';};
/* a|x − h| + k yazımı */
function absS(a,h,k){if(Math.abs(a)<1e-12)return 'f(x) = '+fmtN(k);const A=Math.abs(a);
  let s=(a<0?'−':'')+(Math.abs(A-1)<1e-12?'':fmtN(A))+'|x'+(Math.abs(h)<1e-12?'':(h>0?' − ':' + ')+fmtN(Math.abs(h)))+'|';
  if(Math.abs(k)>1e-12)s+=(k<0?' − ':' + ')+fmtN(Math.abs(k));return 'f(x) = '+s;}
/* Türkçe yönelme eki (sayıdan sonra) */
function datS(t){const m=t.match(/(\d)(\d?)$/);if(!m)return t;const half=t.endsWith(',5');const last=half?'5':(m[2]||m[1]);const two=m[2]?m[1]+m[2]:'';
  const tens={'10':'a','20':'ye','30':'a','40':'a','50':'ye','60':'a','70':'e','80':'e','90':'a','00':'e'};const one={'0':'a','1':'e','2':'ye','3':'e','4':'e','5':'e','6':'ya','7':'ye','8':'e','9':'a'};
  return t+'\''+(!half&&last==='0'&&two?(tens[two]||'a'):one[last]);}
const cExpr=c=>Math.abs(c)<1e-12?'|x|':'|x '+(c>0?'− ':'+ ')+fmtN(Math.abs(c))+'|';
/* sayı doğrusu */
function nline(svg,x0,x1,y,step,lab){const W=400,L=18,Rr=18,X=x=>L+(x-x0)/(x1-x0)*(W-L-Rr);const ink=css('--ink'),ink2=css('--ink2');
  svg.appendChild(el('line',{x1:X(x0)-6,y1:y,x2:X(x1)+6,y2:y,stroke:ink,'stroke-width':1.8}));
  for(let x=x0;x<=x1+1e-9;x+=step){const big=Math.abs(x%lab)<1e-9;svg.appendChild(el('line',{x1:X(x),y1:y-(big?7:4),x2:X(x),y2:y+(big?7:4),stroke:ink,'stroke-width':big?1.6:1}));
    if(big)svg.appendChild(el('text',{x:X(x),y:y+22,'text-anchor':'middle','font-size':'12',fill:x===0?ink:ink2,'font-weight':x===0?'700':'400'},fmtN(x)));}
  return X;}
function bridge(svg,xa,xb,y,h,col,lab,up){if(Math.abs(xa-xb)<0.5){return;}const d=up?-h:h;
  svg.appendChild(el('path',{d:'M'+xa+' '+(y)+' L'+xa+' '+(y+d)+' L'+xb+' '+(y+d)+' L'+xb+' '+y,fill:'none',stroke:col,'stroke-width':2.5}));
  if(lab)svg.appendChild(el('text',{x:(xa+xb)/2,y:y+d+(up?-6:16),'text-anchor':'middle','font-size':'13','font-weight':'700',fill:col},lab));}
function pin(svg,x,y,col,lab,above){svg.appendChild(el('circle',{cx:x,cy:y,r:7,fill:col,stroke:'#fff','stroke-width':2}));
  if(lab)svg.appendChild(el('text',{x:x,y:above?y-14:y+40,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:col},lab));}

/* --- Uzaklık modeli --- */
function uzDraw(){const m=$('#uzMode').value,svg=$('#uzSvg');svg.innerHTML='';
  $('#uzI').style.display=m==='i'?'':'none';$('#uzD').style.display=m==='d'?'':'none';
  const a=+$('#uzA').value,b=+$('#uzB').value,c=+$('#uzC').value,d=+$('#uzDd').value,z=$('#uzZero').checked;
  $('#uzAo').value=fmtN(a);$('#uzBo').value=fmtN(b);$('#uzCo').value=fmtN(c);$('#uzDdo').value=fmtN(d);
  const X=nline(svg,-8,8,110,1,2),nv=css('--navy2'),bad=css('--bad'),gd=css('--gold'),ok=css('--ok'),ink2=css('--ink2');
  let h='';
  if(m==='i'){
    bridge(svg,X(Math.min(a,b)),X(Math.max(a,b)),96,40,gd,'|a − b| = '+fmtN(Math.abs(a-b)),true);
    if(z){bridge(svg,X(0),X(a),124,30,nv,'|a| = '+fmtN(Math.abs(a)),false);bridge(svg,X(0),X(b),124,58,bad,'|b| = '+fmtN(Math.abs(b)),false);}
    pin(svg,X(a),110,nv,'',true);pin(svg,X(b),110,bad,'',true);
    svg.appendChild(el('text',{x:X(a),y:44,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:nv},'A'));
    svg.appendChild(el('text',{x:X(b),y:44,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:bad},'B'));
    h='A = '+fmtN(a)+', B = '+fmtN(b)+'<br>a − b = '+fmtN(a-b)+' &nbsp;·&nbsp; b − a = '+fmtN(b-a)+' &nbsp;→&nbsp; AB = |a − b| = |b − a| = <b>'+fmtN(Math.abs(a-b))+'</b>';
    if(z)h+='<br>0\'a uzaklıklar: |a| = '+fmtN(Math.abs(a))+', |b| = '+fmtN(Math.abs(b))+(a*b<0?' · A ile B sıfırın farklı yanlarında: AB = |a| + |b|':a*b>0?' · A ile B sıfırın aynı yanında: AB = ||a| − |b||':'');
    if(Math.abs(a-b)<1e-9)h+='<br>A ile B çakışık: uzaklık 0.';}
  else{const e=cExpr(c);pin(svg,X(c),110,gd,'c = '+fmtN(c),false);
    if(d>0){[c-d,c+d].forEach((x,i)=>{if(x>=-8&&x<=8){bridge(svg,X(c),X(x),96,40,ok,'d = '+fmtN(d),true);pin(svg,X(x),110,ok,'x = '+fmtN(x),true);}});}
    else if(d===0)pin(svg,X(c),110,ok,'x = '+fmtN(c),true);
    if(z)bridge(svg,X(0),X(c),124,58,ink2,'|c| = '+fmtN(Math.abs(c)),false);
    h='<b>'+e+' = '+fmtN(d)+'</b>: "'+datS(fmtN(c))+' uzaklığı '+fmtN(d)+' olan sayılar"'+(c<0?'<br>'+e+' = |x − ('+fmtN(c)+')|: artı işareti merkezin negatif olduğunu söyler.':'')+'<br>';
    if(d>0)h+='Merkezden '+fmtN(d)+' sola ve '+fmtN(d)+' sağa: x = '+fmtN(c-d)+' ya da x = '+fmtN(c+d)+' (iki nokta, c\'ye göre simetrik)'+((c-d<-8||c+d>8)?' · bir nokta pencerenin dışında':'');
    else if(d===0)h+='Uzaklık 0: yalnız merkezin kendisi, x = '+fmtN(c)+' (tek nokta).';
    else h+='Uzaklık negatif olamaz: bu koşulu sağlayan <b>hiçbir sayı yok</b>.';}
  $('#uzOut').innerHTML=h;}
['#uzA','#uzB','#uzC','#uzDd'].forEach(s=>$(s).addEventListener('input',uzDraw));['#uzMode','#uzZero'].forEach(s=>$(s).addEventListener('change',uzDraw));
$('#uzSwap').onclick=()=>{const a=$('#uzA').value;$('#uzA').value=$('#uzB').value;$('#uzB').value=a;uzDraw();};

/* --- Kırılma noktası kaydırıcı --- */
let KN={raf:null,px:null};
const KNT=[null,(a,h,k)=>a!==0&&h===-3&&k===2,(a,h,k)=>a<0&&k===4,(a,h,k)=>a!==0&&h===2&&Math.abs(-k/a-3)<1e-9,(a,h,k)=>a!==0&&h===2&&Math.abs(2*a+k-5)<1e-9,(a,h,k)=>a<0&&k<0,(a,h,k)=>a===1&&h===3&&k===-1];
const KNH=['','İpucu: tepe noktası (h, k)\'dir. h\'yi −3\'e, k\'yi 2\'ye getir; a sıfır olmasın.','İpucu: a negatif olunca V ters döner ve tepe en yüksek nokta olur. En büyük değer k\'dir.','İpucu: iki kesişimin ortası simetri ekseni: (−1 + 5)/2 = 2 → h = 2. Kesişimler tepeden 3 birim uzakta: |x − 2| = 3 olmalı, yani −k/a = 3. Örneğin a = 1, k = −3.','İpucu: h = 2 seç. f(0) = a · |0 − 2| + k = 2a + k = 5 olmalı. Örneğin a = 1, k = 3 ya da a = 2, k = 1.','İpucu: tepe eksenin altındaysa (k &lt; 0) ve V yukarı açılıyorsa grafik ekseni mutlaka keser. V\'yi ters çevir: a &lt; 0.','İpucu: (1, 1) ile (5, 1) simetrik noktalar: simetri ekseni x = 3. Tepe (3, −1). (5, 1) için 1 = a · 2 − 1 → a = 1.'];
function knDraw(){const a=+$('#knA').value,h=+$('#knH').value,k=+$('#knK').value;
  $('#knAo').value=fmtN(a);$('#knHo').value=fmtN(h);$('#knKo').value=fmtN(k);
  const P=plot($('#knSvg'),{H:380,x0:-8,x1:8,y0:-8,y1:8,sx:1,sy:1,lx:2,ly:2,xl:'x',yl:'y'});
  const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),ink2=css('--ink2'),ink=css('--ink');
  const f=x=>a*Math.abs(x-h)+k;
  if($('#knBase').checked)path(P,[[-8,8],[0,0],[8,8]],{stroke:ink2,'stroke-width':2,'stroke-dasharray':'6 5','stroke-opacity':.7});
  if($('#knSym').checked&&a!==0)vLine(P,h,{stroke:ink2,'stroke-width':1.5,'stroke-dasharray':'3 4'});
  if(a===0)path(P,[[-8,k],[8,k]],{stroke:nv,'stroke-width':3.5});
  else{path(P,[[h,k],[8,f(8)]],{stroke:nv,'stroke-width':3.5,'stroke-linecap':'round'});path(P,[[-8,f(-8)],[h,k]],{stroke:gd,'stroke-width':3.5,'stroke-linecap':'round'});}
  if(KN.px!==null){const pts=[];for(let x=-8;x<=KN.px+1e-9;x+=0.25)pts.push([x,f(x)]);pts.push([KN.px,f(KN.px)]);path(P,pts,{stroke:ok,'stroke-width':7,'stroke-opacity':.45,'stroke-linecap':'round'});}
  let xs=[];const K2=Math.round(k*2),A2=Math.round(a*2),H2=Math.round(h*2);
  if(a!==0){const d=R(-K2,A2);if(d.n>0){const hR=R(H2,2);xs=[Rsub(hR,d),Radd(hR,d)];}else if(d.n===0)xs=[R(H2,2)];}
  const y0=f(0);
  if($('#knInt').checked){dot(P,0,y0,css('--navy'),6,'',0,0);xs.forEach(r=>dot(P,Rv(r),0,bad,6,'',0,0));}
  if(a!==0)dot(P,h,k,ink,7,'T'+ptS(h,k),h>4?-9:9,k>5?20:-10);
  if(KN.px!==null)dot(P,KN.px,f(KN.px),ok,8,'',0,0);
  let s='<b>'+absS(a,h,k)+'</b><br>';
  if(a===0)s+='a = 0: kollar yatay, V kayboldu. Geriye sabit fonksiyon f(x) = '+fmtN(k)+' kaldı.';
  else{s+='Tepe noktası <b>T'+ptS(h,k)+'</b> · simetri ekseni <b>x = '+fmtN(h)+'</b> · '+(a>0?'V yukarı açık: <b>en küçük değer '+fmtN(k)+'</b>, görüntü kümesi ['+fmtN(k)+', ∞)':'V ters: <b>en büyük değer '+fmtN(k)+'</b>, görüntü kümesi (−∞, '+fmtN(k)+']')+'<br>';
    s+='Parçalar: x ≥ '+fmtN(h)+' için f(x) = '+linE(a,k-a*h)+' (sağ kol, eğim '+fmtN(a)+') · x &lt; '+fmtN(h)+' için f(x) = '+linE(-a,k+a*h)+' (sol kol, eğim '+fmtN(-a)+')<br>';
    s+='y-ekseni: f(0) = '+fmtN(a)+' · |'+fmtN(-h)+'| '+(k<0?'− '+fmtN(-k):'+ '+fmtN(k))+' = <b>'+fmtN(y0)+'</b> · x-ekseni: |x '+(h>=0?'− '+fmtN(h):'+ '+fmtN(-h))+'| = '+fracS(-K2,A2)+' → ';
    s+=xs.length===2?'<b>x = '+Rs(xs[0])+' ve x = '+Rs(xs[1])+'</b> (simetri ekseninin iki yanında, eksene '+fracS(-K2,A2)+' birim uzaklıkta)':xs.length===1?'<b>yalnız x = '+fmtN(h)+'</b> (tepe eksenin üzerinde)':'<b>kesişim yok</b> (uzaklık negatif olamaz)';
    if(Math.abs(a)!==1)s+='<br>|a| = '+fmtN(Math.abs(a))+(Math.abs(a)>1?' &gt; 1: kollar y = |x|\'ten dik.':' &lt; 1: kollar y = |x|\'ten yayvan.');}
  if(KN.px!==null&&a!==0){const x=KN.px;s+='<br><b>Gezgin nokta</b> x = '+fmtN(Math.round(x*100)/100)+': '+(Math.abs(x-h)<0.13?'tepe noktasında, davranış burada değişiyor':(x<h)===(a>0)?'grafik alçalıyor (azalan bölge)':'grafik yükseliyor (artan bölge)')+'.';}
  const ti=+$('#knTask').value;
  if(ti){const okT=KNT[ti](a,h,k);s+='<div style="margin-top:8px;padding:6px 8px;border-radius:6px;background:var('+(okT?'--ok2':'--gold2')+')">'+(okT?'<b style="color:var(--ok)">✔ Görev tamamlandı!</b> Başka bir görev seç.':KNH[ti])+'</div>';}
  $('#knOut').innerHTML=s;}
function knRun(){if(KN.raf){cancelAnimationFrame(KN.raf);KN.raf=null;}
  if(!motionOn()){KN.px=8;knDraw();return;}
  const t0=performance.now();const step=now=>{const q=Math.min(1,(now-t0)/3500);KN.px=-8+16*q;knDraw();if(q<1)KN.raf=requestAnimationFrame(step);else KN.raf=null;};KN.raf=requestAnimationFrame(step);}
['#knA','#knH','#knK'].forEach(s=>$(s).addEventListener('input',knDraw));['#knBase','#knSym','#knInt','#knTask'].forEach(s=>$(s).addEventListener('change',knDraw));$('#knRun').onclick=knRun;

/* --- Parçalı tanım kurucu --- */
const PC=__PC__;
let PT={i:0,s:0,done:{},checked:false,table:false};
function ptLoad(){const q=PC[PT.i];PT.checked=false;PT.table=false;
  $('#ptBox').innerHTML='<div class="readout" style="display:block">'+(PT.i+1)+' / '+PC.length+' · Doğru kurulan: '+PT.s+'<br><b style="font-size:20px">'+q.f+'</b></div>'+
   '<p style="margin:8px 0">Kritik nokta: x = <input type="text" id="ptH" inputmode="decimal" style="width:70px" aria-label="Kritik nokta"></p>'+
   '<div class="ctrl ptRow"><b style="color:var(--navy2)">Sağ parça</b> <span>x ≥ h için f(x) =</span><input type="text" id="ptM1" inputmode="decimal" aria-label="Sağ parça eğim"><span>x +</span><input type="text" id="ptN1" inputmode="decimal" aria-label="Sağ parça sabit terim"></div>'+
   '<div class="ctrl ptRow"><b style="color:var(--gold)">Sol parça</b> <span>x &lt; h için f(x) =</span><input type="text" id="ptM2" inputmode="decimal" aria-label="Sol parça eğim"><span>x +</span><input type="text" id="ptN2" inputmode="decimal" aria-label="Sol parça sabit terim"></div>';
  $('#ptOut').innerHTML='';ptDraw();}
function ptVals(){return ['#ptH','#ptM1','#ptN1','#ptM2','#ptN2'].map(s=>num($(s).value));}
function ptDraw(){const q=PC[PT.i],h=q.h,f=x=>q.a*Math.abs(x-h)+q.k,x0=h-5,x1=h+5;
  const RY=rng([f(x0),f(x1),q.k,0],6),P=plot($('#ptSvg'),{H:300,x0,x1,y0:RY.lo,y1:RY.hi,sx:1,sy:RY.s,lx:2,xl:'x',yl:'y'});
  const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad');
  path(P,[[x0,f(x0)],[h,q.k],[x1,f(x1)]],{stroke:css('--ink2'),'stroke-width':4,'stroke-opacity':.55,'stroke-linejoin':'round'});
  dot(P,h,q.k,css('--ink'),6,ptS(h,q.k),8,q.a<0?20:-10);
  if(PT.table){for(let x=h-2;x<=h+2;x++)dot(P,x,f(x),css('--navy'),4,'',0,0);}
  if(PT.checked){const v=ptVals();
    if(isFinite(v[1])&&isFinite(v[2]))path(P,[[h,v[1]*h+v[2]],[x1,v[1]*x1+v[2]]],{stroke:PT.okR?ok:nv,'stroke-width':3,'stroke-dasharray':'8 5'});
    if(isFinite(v[3])&&isFinite(v[4]))path(P,[[x0,v[3]*x0+v[4]],[h,v[3]*h+v[4]]],{stroke:PT.okL?ok:gd,'stroke-width':3,'stroke-dasharray':'8 5'});}}
function ptJudge(m,n,M,N,side,h,k){if(!isFinite(m)||!isFinite(n))return '<span style="color:var(--bad)">Eğimi ve sabit terimi sayı olarak yaz (örneğin −2 ve 6).</span>';
  const okM=Math.abs(m-M)<1e-6,okN=Math.abs(n-N)<1e-6;if(okM&&okN)return '<b style="color:var(--ok)">✔ Doğru.</b>';
  if(okM)return '<span style="color:var(--bad)">Eğim doğru, sabit terim yanlış.</span> İpucu: kritik noktada (x = '+fmtN(h)+') bu parçanın değeri tepe yüksekliğine (k = '+fmtN(k)+') eşit olmalı: '+fmtN(m)+' · '+fmtN(h)+' + sabit = '+fmtN(k)+'.';
  if(Math.abs(m+M)<1e-6&&M!==0)return '<span style="color:var(--bad)">Eğimin işareti ters.</span> '+(side==='r'?'Sağ kol (x ≥ h) içeriyi olduğu gibi çıkarır: eğim a.':'Sol kol (x &lt; h) içeriyi ters işaretle çıkarır: eğim −a.');
  return '<span style="color:var(--bad)">Eğim yanlış.</span> İpucu: tabloda x 1 artınca f(x) ne kadar değişiyor? |2x − 6| gibi ifadelerde içerideki 2 de eğime girer.';}
function ptCheck(){const q=PC[PT.i],v=ptVals();PT.checked=true;
  PT.okR=Math.abs(v[1]-q.r[0])<1e-6&&Math.abs(v[2]-q.r[1])<1e-6;PT.okL=Math.abs(v[3]-q.l[0])<1e-6&&Math.abs(v[4]-q.l[1])<1e-6;const okH=Math.abs(v[0]-q.h)<1e-6;
  if(PT.okR&&PT.okL&&okH&&!PT.done[PT.i]){PT.done[PT.i]=1;PT.s++;}
  let s='<div class="readout" style="display:block">Kritik nokta: '+(okH?'<b style="color:var(--ok)">✔ x = '+fmtN(q.h)+'</b>':isFinite(v[0])?'<span style="color:var(--bad)">x = '+fmtN(v[0])+' değil.</span> İçerinin sıfır olduğu x\'i bul.':'boş: içerinin sıfır olduğu x\'i yaz.')+
   '<br>Sağ parça: '+ptJudge(v[1],v[2],q.r[0],q.r[1],'r',q.h,q.k)+'<br>Sol parça: '+ptJudge(v[3],v[4],q.l[0],q.l[1],'l',q.h,q.k);
  if(isFinite(v[1])&&isFinite(v[2])&&isFinite(v[3])&&isFinite(v[4])){const yr=v[1]*q.h+v[2],yl=v[3]*q.h+v[4];s+='<br>Kritik noktada parçaların değerleri: '+fmtN(yr)+' ve '+fmtN(yl)+(Math.abs(yr-yl)<1e-6?' (eşit: grafik kopmuyor)':' (farklı: grafik kopardı, bir parça yanlış)');}
  if(PT.okR&&PT.okL&&okH)s+='<br><b style="color:var(--ok)">Tam doğru!</b> "Sonraki fonksiyon" ile devam et.';
  $('#ptOut').innerHTML=s+'</div>';ptDraw();}
function ptTable(){const q=PC[PT.i],f=x=>q.a*Math.abs(x-q.h)+q.k;PT.table=true;let t='<div style="overflow-x:auto"><table><tr><th>x</th>';
  for(let x=q.h-2;x<=q.h+2;x++)t+='<td>'+fmtN(x)+'</td>';t+='</tr><tr><th>f(x)</th>';for(let x=q.h-2;x<=q.h+2;x++)t+='<td>'+fmtN(f(x))+'</td>';
  $('#ptOut').innerHTML=t+'</tr></table></div><p style="font-size:15px">Kritik noktanın sağında ve solunda x 1 artınca f(x) kaç değişiyor? Bu sayılar parçaların eğimleri.</p>';ptDraw();}
function ptShow(){const q=PC[PT.i];$('#ptH').value=fmtN(q.h);$('#ptM1').value=fmtN(q.r[0]);$('#ptN1').value=fmtN(q.r[1]);$('#ptM2').value=fmtN(q.l[0]);$('#ptN2').value=fmtN(q.l[1]);
  PT.done[PT.i]=PT.done[PT.i]||2;ptCheck();$('#ptOut').insertAdjacentHTML('beforeend','<p style="font-size:15px">Çözüm: x ≥ '+fmtN(q.h)+' için '+linE(q.r[0],q.r[1])+', x &lt; '+fmtN(q.h)+' için '+linE(q.l[0],q.l[1])+'. Tepe ('+fmtN(q.h)+', '+fmtN(q.k)+'); sağ kol eğimi a = '+fmtN(q.a)+', sol kol −a = '+fmtN(-q.a)+'. (Çözümü gördüğün fonksiyon puana sayılmaz.)</p>');}
$('#ptCheck').onclick=ptCheck;$('#ptTable').onclick=ptTable;$('#ptShow').onclick=ptShow;$('#ptNext').onclick=()=>{PT.i=(PT.i+1)%PC.length;ptLoad();};

/* --- Üçgen eşitsizliği laboratuvarı --- */
let UE={n:0,eq:0};
function arrow(svg,xa,xb,y,col,w){if(Math.abs(xb-xa)<1){svg.appendChild(el('circle',{cx:xa,cy:y,r:4,fill:col}));return;}const s=Math.sign(xb-xa);
  svg.appendChild(el('line',{x1:xa,y1:y,x2:xb-s*9,y2:y,stroke:col,'stroke-width':w||5,'stroke-linecap':'round'}));
  svg.appendChild(el('polygon',{points:xb+','+y+' '+(xb-s*13)+','+(y-8)+' '+(xb-s*13)+','+(y+8),fill:col}));}
function ueDraw(){const a=+$('#ueA').value,b=+$('#ueB').value,svg=$('#ueSvg');svg.innerHTML='';$('#ueAo').value=fmtN(a);$('#ueBo').value=fmtN(b);
  const X=nline(svg,-12,12,140,1,4),nv=css('--navy2'),gd=css('--gold'),bad=css('--bad'),ink2=css('--ink2');
  [[0,40],[a,40],[a+b,95]].forEach(([x,yy])=>svg.appendChild(el('line',{x1:X(x),y1:yy,x2:X(x),y2:185,stroke:ink2,'stroke-width':1,'stroke-dasharray':'3 4'})));
  arrow(svg,X(0),X(a),50,nv);arrow(svg,X(a),X(a+b),88,gd);arrow(svg,X(0),X(a+b),185,bad);
  svg.appendChild(el('text',{x:(X(0)+X(a))/2,y:38,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:nv},'a = '+fmtN(a)));
  svg.appendChild(el('text',{x:(X(a)+X(a+b))/2,y:76,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:gd},'b = '+fmtN(b)));
  svg.appendChild(el('text',{x:(X(0)+X(a+b))/2,y:207,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:bad},'a + b = '+fmtN(a+b)));
  const s=Math.abs(a+b),t=Math.abs(a)+Math.abs(b),eq=Math.abs(s-t)<1e-9;
  let h='Yürünen yol |a| + |b| = '+fmtN(Math.abs(a))+' + '+fmtN(Math.abs(b))+' = <b>'+fmtN(t)+'</b> &nbsp;·&nbsp; başlangıca uzaklık |a + b| = <b>'+fmtN(s)+'</b><br>';
  h+=eq?'<b style="color:var(--ok)">Eşitlik:</b> '+(a===0||b===0?'adımlardan biri 0':'a ile b aynı işaretli: iki adım aynı yönde')+', hiç geri dönülmedi.':'<b style="color:var(--bad)">|a + b| &lt; |a| + |b|</b>: a ile b ters işaretli; ikinci adım geri döndü. Boşa giden yol '+fmtN(t)+' − '+fmtN(s)+' = '+fmtN(t-s)+' = 2 · min(|a|, |b|).';
  h+='<br>Alt sınır: ||a| − |b|| = '+fmtN(Math.abs(Math.abs(a)-Math.abs(b)))+' ≤ |a + b| = '+fmtN(s)+' ≤ '+fmtN(t);
  if($('#ueMore').checked)h+='<br>|a · b| = |'+fmtN(a*b)+'| = '+fmtN(Math.abs(a*b))+' = |a| · |b| = '+fmtN(Math.abs(a))+' · '+fmtN(Math.abs(b))+' (çarpmada her zaman eşitlik)<br>|a − b| = |'+fmtN(a)+' − ('+fmtN(b)+')| = '+fmtN(Math.abs(a-b))+': sayı doğrusunda a ile b noktaları arasındaki uzaklık';
  h+='<br><span style="font-size:15px">Rastgele denemeler: '+UE.n+' · eşitlik çıkan: '+UE.eq+' · eşitsizliği bozan: 0</span>';
  $('#ueOut').innerHTML=h;}
['#ueA','#ueB'].forEach(s=>$(s).addEventListener('input',ueDraw));$('#ueMore').addEventListener('change',ueDraw);
$('#ueRnd').onclick=()=>{const r=()=>Math.floor(Math.random()*13)-6;const a=r(),b=r();$('#ueA').value=a;$('#ueB').value=b;UE.n++;if(Math.abs(Math.abs(a+b)-Math.abs(a)-Math.abs(b))<1e-9)UE.eq++;ueDraw();};
$('#ueZero').onclick=()=>{UE={n:0,eq:0};ueDraw();};

/* --- V grafiği okuma görevleri --- */
const GR=__GR__;
let GS={i:0,s:0};
function grPlot(g,show){const vals=[0];g.s.forEach(q=>q[0].forEach(p=>vals.push(p[1])));const RY=rng(vals,6),RX=rng([g.x0,g.x1],8);
  const P=plot($('#grSvg'),{W:400,H:270,x0:RX.lo,x1:RX.hi,y0:RY.lo,y1:RY.hi,sx:RX.s,sy:RY.s,xl:g.xl,yl:g.yl});
  const cols=[css('--navy2'),css('--gold'),css('--ink2')];
  g.s.forEach(q=>{path(P,q[0],{stroke:cols[q[1]],'stroke-width':q[3]?2.5:3.5,'stroke-dasharray':q[3]?'7 5':'none','stroke-linejoin':'round'});const e=q[0][q[0].length-1];
    if(q[2])P.svg.appendChild(el('text',{x:P.X(e[0])-4,y:P.Y(e[1])+(q[3]?16:-8),'text-anchor':'end','font-size':'13','font-weight':'700',fill:cols[q[1]],stroke:css('--bg'),'stroke-width':3,'paint-order':'stroke'},q[2]));});
  if(show){const [kx,ky]=g.k;P.g.appendChild(el('line',{x1:P.X(kx),y1:P.Y(RY.lo),x2:P.X(kx),y2:P.Y(ky),stroke:css('--bad'),'stroke-width':1.5,'stroke-dasharray':'4 4'}));
    P.g.appendChild(el('line',{x1:P.X(RX.lo),y1:P.Y(ky),x2:P.X(kx),y2:P.Y(ky),stroke:css('--bad'),'stroke-width':1.5,'stroke-dasharray':'4 4'}));
    dot(P,kx,ky,css('--bad'),7,ptS(kx,ky),kx>(RX.lo+RX.hi)/2?-9:9,ky>(RY.lo+RY.hi)/2?20:-10);}}
function grDraw(){const box=$('#grBox');if(GS.i>=GR.length){box.innerHTML='<div class="readout">Puan: '+GS.s+' / '+GR.length+'</div><p>Okuma listesi: tepe (h, k) = içerinin sıfır olduğu x ve o andaki değer · simetri ekseni x = h · a &gt; 0 V (en küçük değer), a &lt; 0 ters V (en büyük değer) · x-kesişimleri tepeye göre simetrik · |x − 3| sağa kayma, |x| − 3 aşağı kayma · uzaklıklar toplamı düz tabanlı.</p>';return;}
  const q=GR[GS.i];box.innerHTML='<div class="readout">'+(GS.i+1)+' / '+GR.length+' · Puan '+GS.s+'</div><div class="q"><div class="stem">'+q.c+'</div><div class="svgwrap"><svg id="grSvg" viewBox="0 0 400 270" role="img" aria-label="Görev grafiği"></svg></div><div class="stem">'+q.q+'</div><div class="opts">'+q.o.map((o,j)=>'<label><input type="radio" name="gr" value="'+j+'"> <span>'+o+'</span></label>').join('')+'</div><div class="ctrl"><button class="btn" id="grGo">Kontrol et</button></div><div class="fb" id="grFb"></div></div>';
  grPlot(q.g,false);
  $('#grGo').onclick=()=>{const v=box.querySelector('input:checked');if(!v)return;const ok=+v.value===q.a;if(ok)GS.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');$('#grGo').disabled=true;box.querySelectorAll('input').forEach(i=>i.disabled=true);
    grPlot(q.g,true);$('#grFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğrusu: <b>'+q.o[q.a]+'</b>. ')+q.e+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="grNext">Sonraki →</button>';$('#grNext').onclick=()=>{GS.i++;grDraw();};};}
$('#grReset').onclick=()=>{GS={i:0,s:0};grDraw();};
function stopAll(){if(KN.raf){cancelAnimationFrame(KN.raf);KN.raf=null;KN.px=8;knDraw();}}
""".replace('__PC__',J(PC)).replace('__GR__',J(GR))

# ---------------- Sayısal doğrulamalar ----------------
A=lambda a,h,k:(lambda x:Fr(a)*abs(Fr(x)-Fr(h))+Fr(k))
# 3.1-3.3
assert abs(-4)==4 and abs(Fr(-5,2))==Fr(5,2) and abs(3-8)==5 and 3+8==11
for x in range(-6,7):
    assert abs(x-3)==abs(3-x)==(x-3 if x>=3 else 3-x) and abs(2*x-6)==2*abs(x-3) and abs(x)==abs(-x)
    import math; assert math.isqrt(x*x)==abs(x)
assert abs(5-(-2))==7==abs(-2-5)
assert 10**0.5>3 and 2**0.5>1 and 3.14159<4 and 5**0.5>2 and abs(2-5**0.5)-(5**0.5-2)<1e-12
assert [x for x in range(-10,11) if abs(x-3)==2]==[1,5] and [x for x in range(-10,11) if abs(x+1)==0]==[-1]
# 3.4
assert [abs(x) for x in range(-3,4)]==[3,2,1,0,1,2,3] and 1*(-1)==-1
# 3.5
f=A(2,1,-4)
assert all(f(x)==(2*x-6 if x>=1 else -2*x-2) for x in range(-5,6)) and f(1)==-4 and f(0)==-2 and f(-1)==0 and f(3)==0 and f(2)==-2
assert A(1,2,1)(2)==1 and A(1,-4,-1)(-4)==-1
assert Fr(5-1,2)==2 and A(2,-2,1)(0)==5 and A(2,-2,1)(-4)==5
# 3.6
assert abs(-3*4)==12==abs(-3)*abs(4) and abs(Fr(-6,2))==3 and abs(-5)**2==25==(-5)**2
assert abs(3+(-5))==2 and abs(3)+abs(-5)==8 and abs(3+5)==8 and abs(2-5)==3 and abs(2)-abs(5)==-3 and 8-2==6==2*3
assert sorted({abs(a+b) for a in (-3,3) for b in (-5,5)})==[2,8] and {abs(a*b) for a in (-3,3) for b in (-5,5)}=={15}
assert sorted({abs(a-b) for a in (-3,3) for b in (-5,5)})==[2,8] and {abs(a+b)+abs(a-b) for a in (-3,3) for b in (-5,5)}=={10}
for a in range(-6,7):
    for b in range(-6,7):
        assert abs(abs(a)-abs(b))<=abs(a+b)<=abs(a)+abs(b)
        assert (abs(a+b)==abs(a)+abs(b))==(a*b>=0)
        if a*b<0: assert abs(a)+abs(b)-abs(a+b)==2*min(abs(a),abs(b))
# 3.7
T=lambda x:abs(Fr(x)-1)+abs(Fr(x)-5)
assert all(T(x)==(6-2*x if x<1 else 4 if x<=5 else 2*x-6) for x in [Fr(t,2) for t in range(-6,17)])
assert T(3)==T(2)==T(5)==4 and T(0)==6 and T(7)==8
assert [x for x in range(-10,11) if abs(x-2)==3]==[-1,5] and Fr(6*3,2)==9
# Günlük yaşam
d=A(1,3,0); assert d(1)==2 and d(7)==4 and d(3)==0 and d(0)==3 and d(10)==7 and d(9)==6 and [x for x in range(0,11) if d(x)==2]==[1,5]
ol=[172,186,179,183]; assert sum(t-180 for t in ol)==0 and sum(abs(t-180) for t in ol)==18 and Fr(18,4)==Fr(9,2) and min(ol,key=lambda t:abs(t-180))==179 and max(ol,key=lambda t:abs(t-180))==172
t=A(Fr(1,80),400,2); assert t(160)==5 and t(700)==Fr(23,4) and Fr(240,80)==3 and [x for x in range(0,801,10) if t(x)==5]==[160,640]
# Çözümlü
assert abs(-7)+abs(3-8)-abs(-2*4)==4 and abs(-2)*abs(4)==8
f=A(1,2,-3); assert [f(x) for x in range(-1,6)]==[0,-1,-2,-3,-2,-1,0]
f=A(-2,-1,4); assert f(-1)==4 and all(f(x)==(-2*x+2 if x>=-1 else 2*x+6) for x in range(-6,5)) and f(-3)==0 and f(1)==0 and f(0)==2 and Fr(4*4,2)==8
f=A(2,3,-2); assert f(5)==2 and f(1)==2 and f(0)==4 and f(2)==0 and f(4)==0
# Mini
assert 2*3-4==2==-3+5 and -2+5==3 and 2*2-4==0 and 2*9-4==14
assert Fr(-1,2)*6==-3 and 4-3==1
assert (12**0.5)*(3**0.5)-6<1e-9 and abs(12**0.5-2*3**0.5)<1e-12 and 3**0.5<2
# Test
assert abs(-6)-abs(2-5)==3 and 6-(-3)==9 and -6-3==-9 and -6-(-3)==-3
assert A(1,-4,-1)(-4)==-1
dev={T_:abs(T_-180) for T_ in (176,187,182)}; assert dev=={176:4,187:7,182:2} and min(dev,key=dev.get)==182 and min((T_-180,T_) for T_ in (176,187,182))[1]==176
assert [x for x in range(-10,11) if abs(x-3)==2]==[1,5] and [x for x in range(-10,11) if abs(x+3)==2]==[-5,-1] and [x for x in range(-10,11) if abs(x)==2]==[-2,2]
f=A(1,2,-1); assert f(0)==1 and f(2)==-1 and f(4)==1 and A(1,-2,-1)(2)!=-1 and A(1,2,1)(2)==1
f=A(-2,1,3); assert f(1)==3 and all(f(x)<=3 for x in range(-5,6)) and f(Fr(-1,2))==0 and f(Fr(5,2))==0
d=A(1,4,0); assert d(1)==3 and d(4)==0 and d(9)==5
assert abs(-3+5)==2 and abs(-3)+abs(5)==8
assert [x for x in range(0,601) if Fr(abs(x-300),60)==4]==[60,540] and Fr(abs(240-300),60)==1
Tq=lambda x:abs(Fr(x)-1)+abs(Fr(x)-7); assert all(Tq(x)==6 for x in [Fr(t,2) for t in range(2,15)]) and Tq(0)==8 and Tq(9)==10 and Tq(1)==6 and Tq(4)==6
assert [x for x in range(-10,11) if abs(x-2)+1==4]==[-1,5] and Fr(6*3,2)==9 and 6*3==18 and Fr(6*4,2)==12
assert {abs(a+b)+abs(a-b) for a in (-4,4) for b in (-7,7)}=={14} and 2*11==22 and 2*3==6
# Açık uçlu
f=A(1,-1,-2); assert all(f(x)==(x-1 if x>=-1 else -x-3) for x in range(-6,6)) and f(-1)==-2 and f(0)==-1 and f(-3)==0 and f(1)==0
assert abs(3+(-5))==2 and abs(3)+abs(-5)==8
# Grafik okuma görevleri
assert A(1,-1,2)(1)==4==A(1,-1,2)(-3) and A(-2,3,4)(1)==0==A(-2,3,4)(5)
assert [x for x in range(0,11) if abs(x-6)==2]==[4,8] and [x for x in range(-3,8) if A(1,2,-3)(x)==0]==[-1,5] and A(Fr(1,2),-2,-1)(-2)==-1
assert A(Fr(1,80),400,2)(400)==2 and [x for x in range(-4,5) if abs(x)==2]==[-2,2] and Fr(4*2,2)==4
assert all(abs(x-3)==abs(x)-3 for x in range(3,8)) and abs(0-3)==3 and abs(0)-3==-3
# Simülasyon başlangıçları: kırılma kaydırıcı a=1,h=2,k=−3 → x = −1, 5; f(0) = −1
assert A(1,2,-3)(0)==-1 and [x for x in range(-8,9) if A(1,2,-3)(x)==0]==[-1,5]
# Görev çözümleri
assert A(1,2,-3)(-1)==A(1,2,-3)(5)==0 and A(1,2,3)(0)==5 and A(2,2,1)(0)==5 and A(1,3,-1)(1)==A(1,3,-1)(5)==1 and A(1,3,-1)(3)==-1
# Uzaklık modeli başlangıcı a=−2, b=5 → 7; c=3, d=2 → 1, 5
assert abs(-2-5)==7 and (3-2,3+2)==(1,5)
# Yapı denetimleri
mc=[q for q in QUIZ_L if not q.get("open")]
assert len(QUIZ_L)==14 and len(mc)==12 and sum(1 for q in QUIZ_L if q.get("open"))==2
assert sum(1 for q in QUIZ_L if q.get("tag")=="bağlam")>=3
assert all(q["a"]==0 and len(q["o"])==4 and len(set(q["o"]))==4 for q in mc+MINI_L) and len(MINI_L)==3
plain=lambda s:re.sub(r'<[^>]+>','',s)
longest=sum(1 for q in mc if all(len(plain(q["o"][0]))>len(plain(o)) for o in q["o"][1:]))
assert longest<=4, longest
print('Doğru seçeneğin en uzun olduğu soru sayısı:',longest)
for bad in ['Ali Han','{{']: assert bad not in SEC+MINI+QUIZ+SIM
low=(QUIZ+MINI).lower()
for h8 in ['eşitsizliğini','eşitsizliğin çözüm','denklemini çöz','çözüm kümesi']: assert h8 not in low, h8
assert SEC.count('class="sim"')==5 and SEC.count('Bu simülasyon neyi gösteriyor?')==5 and SEC.count('class="hint"')==5
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4

OUT='mat-h07.html'
build({'TITLE':'Matematik 9 · Hafta 7 · Mutlak Değer Fonksiyonu','CRUMB':'Matematik · Ünite 2 Nicelikler ve Değişimler · Hafta 7','SUBTITLE':'Uzaklık olarak mutlak değer, parçalı tanım, a|x − h| + k grafiği ve üçgen eşitsizliği','PALETTE':PALETTES['mat'],'FOOT':'Fen Lisesi 9 · Matematik · Ünite 2 · Hafta 7','KEY':'ah9-mat-h07','PACKAGE':'Matematik 9 · Ünite 2 · Hafta 7 · Mutlak değer fonksiyonu','PAKET':'mat-h07','HAFTA':'7','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'uzDraw();knDraw();ptLoad();ueDraw();grDraw();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
