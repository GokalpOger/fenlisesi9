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
  <h1>Doğruların davranışı: ne zaman artar, nerede keser, ne zaman buluşur?</h1>
  <p class="lead">Geçen hafta f(x) = ax + b kuralını kurmayı ve a ile b'yi okumayı öğrendin. Bu hafta grafiğe bütün olarak bakıyoruz: doğru soldan sağa yükseliyor mu, alçalıyor mu? Eksenleri nerede kesiyor? İki doğru nerede buluşuyor, hangi durumda hiç buluşmuyor? Bu soruların her birinin günlük hayatta bir karşılığı var: hangi paket daha ucuz, depo ne zaman biter, arkadan gelen bisikletli ne zaman yetişir?</p>
  <div class="card">
    <p>"Nitel özellik", bir fonksiyonun tek tek değerlerinden çok <b>davranışını</b> anlatan özelliktir: artıyor mu, azalıyor mu, sıfır nerede, hangi bölgede pozitif, başka bir fonksiyonu nerede yakalıyor? Doğrusal fonksiyonda bu soruların hepsinin cevabı iki sayıda saklı: eğim a ve başlangıç değeri b. Bu hafta bu iki sayıdan davranışı okumayı, iki doğruyu karşılaştırmayı ve bunu gerçek kararlarda kullanmayı öğreneceğiz.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>İzmit sahilinde bisiklet kiralayacaksın. A firması 40 TL açılış ücreti ve saat başına 15 TL istiyor; B firmasında açılış ücreti yok ama saat başına 25 TL ödüyorsun. 2 saatlik bir gezide hangisi ucuz? 6 saatlikte? Kararın değiştiği bir an var mı, varsa kaçıncı saat? Bu sorunun cevabı iki doğrunun <em>kesişim noktasında</em>. 3. sekmeyi bitirdiğinde kendin bulacaksın; tam çözüm 6. sekmede.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Nicelikler ve Değişimler)</div>Doğrusal bir fonksiyonun artan, azalan ya da sabit olduğuna eğimin işaretinden ve grafikten karar vermek · grafiğin eksenleri kestiği noktaları bulmak ve bağlam içinde yorumlamak · iki doğrusal fonksiyonun grafiklerinin kesişim noktasını grafikle ve cebirle bulmak; bunu iki bilinmeyenli bir denklem sisteminin çözümü olarak görmek · kesişmeyen (paralel) ve çakışık doğruları eğimlerinden tanımak; birbirine dik doğruların eğimleri arasındaki ilişkiyi kullanmak · tarife, hız-zaman ve sıcaklık modellerinde "hangi noktadan sonra?" sorularını grafikle ve cebirle yanıtlamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan (H5): a ve b</b><p>f(x) = ax + b'de a = Δy/Δx birim değişimdir (eğim), b = f(0) başlangıç değeridir; grafik y-eksenini (0, b)'de keser. a = 0 ise sabit fonksiyon, b = 0 ise doğru orantı. Bu hafta a'nın <em>işaretine</em> ve iki fonksiyonun a'larını <em>karşılaştırmaya</em> odaklanacağız.</p></div>
    <div class="card"><b>2 hafta önce (H4): sadeleştir, sonra karar ver</b><p>Özdeşliklerle sadeleşince ax + b biçimine dönen ifadeler doğrusaldır. Bu hafta iki fonksiyonun farkı f(x) − g(x) sık sık karşımıza çıkacak: iki doğrusal fonksiyonun farkı da doğrusaldır ve kesişim noktası bu farkın sıfır olduğu yerdir.</p></div>
    <div class="card"><b>4 hafta önce (H2): aralıklar</b><p>"Hangi kullanımlarda A paketi daha ucuz?" sorusunun cevabı bir aralıktır: [0, 4) ya da (4, ∞) gibi. Uç noktada iki paket eşit tutar; "daha ucuz" dendiğinde uç nokta dahil edilmez, "en çok o kadar" dendiğinde edilir.</p></div>
    <div class="card"><b>Dersler arası köprü: Fizik H6 Newton'un ikinci yasası</b><p>Fizikte bu hafta F = m · a ilişkisini görüyorsun. Kütle sabitken kuvvet–ivme grafiği orijinden geçen bir doğrudur ve eğimi kütleyi verir. İki farklı kütlenin grafikleri yalnız orijinde kesişir; daha dik olan doğru daha büyük kütleye aittir. Eğimleri karşılaştırmak, bu haftanın ana becerisi.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Artan, azalan, sabit</h3>
  <p>Bir grafiği soldan sağa (x büyüdükçe) izlediğini düşün. Yükseliyorsan fonksiyon <b>artan</b>, alçalıyorsan <b>azalan</b>, hep aynı yükseklikte kalıyorsan <b>sabit</b>tir. Bunu sayılarla şöyle söyleriz:</p>
  <div class="box def"><div class="t">Tanım</div>Bir aralıktaki her x₁ &lt; x₂ için<br>f(x₁) &lt; f(x₂) oluyorsa f o aralıkta <b>artan</b>,<br>f(x₁) &gt; f(x₂) oluyorsa <b>azalan</b>,<br>f(x₁) = f(x₂) oluyorsa <b>sabit</b> fonksiyondur.</div>
  <p>Doğrusal fonksiyonda karar tek bir sayıya bağlı. f(x) = ax + b ve x₁ &lt; x₂ olsun:</p>
  <div class="formula"><div class="m">f(x₂) − f(x₁) = (ax₂ + b) − (ax₁ + b) = a · (x₂ − x₁)</div><div class="why">x₂ − x₁ pozitif olduğu için farkın işareti a'nın işaretiyle aynıdır. b sadeleşip gider: başlangıç değerinin davranışa hiçbir etkisi yoktur.</div></div>
  <table>
    <tr><th>a'nın işareti</th><th>Davranış</th><th>Grafik</th><th>Örnek</th></tr>
    <tr><td>a &gt; 0</td><td>Artan</td><td>Soldan sağa yükselen doğru</td><td>f(x) = 2x − 5</td></tr>
    <tr><td>a &lt; 0</td><td>Azalan</td><td>Soldan sağa alçalan doğru</td><td>g(x) = 7 − 3x</td></tr>
    <tr><td>a = 0</td><td>Sabit</td><td>Yatay doğru</td><td>h(x) = −4</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: b'ye ya da değerlerin işaretine bakmak</div>f(x) = 2x − 5'in b'si negatif ve f(0) = −5 olsa da f <b>artandır</b>: x 1 artınca değer 2 artar. g(x) = 7 − 3x'in değerleri x = 0, 1, 2'de pozitiftir (7, 4, 1) ama g <b>azalandır</b>. h(x) = −4'ün bütün değerleri negatiftir ama h azalan değil, <b>sabittir</b>. "Azalan" değerlerin küçük ya da negatif olması değil, x büyüdükçe <em>küçülmesi</em> demektir.</div>
  <p><b>Ne kadar hızlı?</b> a'nın işareti yönü, |a| ise hızı söyler. f(x) = 5x, g(x) = 2x'ten daha hızlı artar: grafiği daha diktir. k(x) = −4x, m(x) = −x'ten daha hızlı azalır. Bağlamda bu, "dakikada 5 L dolan depo" ile "dakikada 2 L dolan depo" arasındaki farktır.</p>

  <h3>3.2 Eksenleri kestiği noktalar</h3>
  <div class="grid2">
    <div class="card"><b>y-ekseni: x = 0</b><p>y-ekseni üzerindeki her noktanın apsisi 0'dır. f(0) = b olduğu için doğru y-eksenini <b>(0, b)</b> noktasında keser. Her doğrusal fonksiyon y-eksenini tam bir kez keser.</p></div>
    <div class="card"><b>x-ekseni: y = 0</b><p>x-ekseni üzerindeki her noktanın ordinatı 0'dır. f(x) = 0 denklemini çöz: ax + b = 0 → <b>x = −b/a</b> (a ≠ 0). Bu sayıya fonksiyonun <b>sıfırı</b> (kökü) denir; doğru x-eksenini (−b/a, 0)'da keser.</p></div>
  </div>
  <div class="formula"><div class="m">f(x) = −2x + 6 &nbsp;→&nbsp; y-ekseni: (0, 6) &nbsp;·&nbsp; x-ekseni: −2x + 6 = 0 → x = 3 → (3, 0)</div><div class="why">İki kesişim noktası doğruyu çizmeye yeter: iki noktadan tek doğru geçer. Kontrol: f(3) = −6 + 6 = 0 ✓.</div></div>
  <p><b>Sabit fonksiyonda</b> durum farklı: f(x) = 3 x-eksenini hiç kesmez (yatay doğru eksene paraleldir); f(x) = 0 ise x-ekseninin kendisidir: her noktası kesişim noktasıdır.</p>
  <p><b>Sıfırın iki yanı.</b> Doğrusal fonksiyon x-eksenini bir kez keser ve kesişimin bir yanında grafik eksenin üstünde (f(x) &gt; 0), öbür yanında altındadır (f(x) &lt; 0). f(x) = −2x + 6 azalan olduğu için x &lt; 3 iken f(x) pozitif, x &gt; 3 iken negatiftir. Artan bir fonksiyonda tersi olur. Bunu şimdilik grafikten okuyoruz; cebirsel çözümü (eşitsizlikler) 8. haftada gelecek.</p>
  <div class="box def"><div class="t">Bağlamda x-kesişimi</div>Kırmızı ışıkta fren yapan bir aracın hızı v(t) = 20 − 5t (v: m/s, t: s) olsun. Grafik v-eksenini (0, 20)'de keser: fren başladığında hız 20 m/s. t-eksenini kestiği yer 20 − 5t = 0 → t = 4: araç <b>4. saniyede durur</b>. Su deposunda x-kesişimi deponun boşaldığı an, telefon şarjında şarjın bittiği andır. Ama her bağlamda anlamlı değildir: bir tarifenin ücreti sıfır olmaz.</div>
  <div class="box def"><div class="t">Fen lisesi: genel biçim ve eksenlerle oluşan üçgen</div>3x + 4y = 12 gibi bir denklem de bir doğrudur. y'yi yalnız bırak: 4y = −3x + 12 → y = −<span class="frac"><span>3</span><span>4</span></span>x + 3. Eksen kesişimleri doğrudan da bulunur: x = 0 → y = 3; y = 0 → x = 4. Her iki tarafı 12'ye bölünce <span class="frac"><span>x</span><span>4</span></span> + <span class="frac"><span>y</span><span>3</span></span> = 1 olur: paydalar eksen kesişimleridir. Doğru eksenlerle dik kenarları 4 ve 3 olan bir dik üçgen sınırlar; alanı 4 · 3 / 2 = 6 birim karedir. Genel olarak f(x) = ax + b için bu alan <span class="frac"><span>|b| · |b/a|</span><span>2</span></span> = <span class="frac"><span>b²</span><span>2|a|</span></span> olur.</div>
  <div class="sim">
    <h3>Davranış gözlemcisi: artan mı, azalan mı, nerede keser?</h3>
    <div class="hint">a ve b kaydırıcılarıyla doğruyu ayarla. x₁ ve x₂ kaydırıcıları doğru üzerinde iki nokta (A ve B) seçer; altta f(x₁) ile f(x₂) karşılaştırılır. "Gezdir" düğmesi bir noktayı soldan sağa yürütür: yükseliyor mu, alçalıyor mu? İşaret şeridi x-ekseni üzerinde grafiğin eksenin üstünde (yeşil) ve altında (kırmızı) kaldığı bölgeleri boyar. Önce yalnız b'yi değiştir: davranış değişiyor mu? Sonra a'yı 0'dan geçir.</div>
    <div class="ctrl">
      <label>a <input type="range" id="dvA" min="-3" max="3" step="0.5" value="-1.5"><output id="dvAo">−1,5</output></label>
      <label>b <input type="range" id="dvB" min="-6" max="6" step="0.5" value="3"><output id="dvBo">3</output></label>
    </div>
    <div class="ctrl">
      <label>x₁ <input type="range" id="dvX1" min="-6" max="6" step="0.5" value="-2"><output id="dvX1o">−2</output></label>
      <label>x₂ <input type="range" id="dvX2" min="-6" max="6" step="0.5" value="4"><output id="dvX2o">4</output></label>
    </div>
    <div class="ctrl"><label><input type="checkbox" id="dvSign" checked> İşaret şeridi</label><label><input type="checkbox" id="dvTri"> Eksenlerle oluşan üçgen</label><button id="dvRun">Gezdir</button></div>
    <div class="svgwrap"><svg id="dvSvg" viewBox="0 0 400 330" role="img" aria-label="Doğrusal fonksiyonun grafiği, eksen kesişimleri ve işaret şeridi"></svg></div>
    <div class="readout" id="dvOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Davranışı yalnızca a'nın belirlediğini: b'yi ne kadar değiştirirsen değiştir, A'dan B'ye giderken değer hep aynı yönde değişir; yalnızca doğru yukarı-aşağı kayar ve x-kesişimi yer değiştirir. a'yı 0'dan geçirdiğin anda artan doğru önce yatay (sabit) olur, sonra azalana döner. f(x₂) − f(x₁) = a · (x₂ − x₁) eşitliği her seçimde ekranda doğrulanır. İşaret şeridi, x-kesişiminin (fonksiyonun sıfırının) grafiği "pozitif bölge" ve "negatif bölge" diye ikiye ayırdığını gösterir; hangi tarafın pozitif olduğunu yine a'nın işareti belirler.</div>

  <h3>3.3 İki doğrunun kesişimi: denklem sistemi</h3>
  <p>İki doğrunun ortak noktası, <b>ikisinin de</b> üzerinde olan noktadır: o noktada aynı x için iki fonksiyon aynı değeri verir. Bu yüzden kesişim noktasını bulmak için fonksiyonları eşitleriz.</p>
  <ol class="steps">
    <li><b>Eşitle:</b> f(x) = 2x + 1 ve g(x) = −x + 7 için 2x + 1 = −x + 7.<div class="why">Kesişim noktasında iki doğrunun yüksekliği (y) aynıdır; aynı x için aynı y.</div></li>
    <li><b>Çöz:</b> 3x = 6 → x = 2.<div class="why">x'li terimleri bir yana, sabitleri öbür yana topla. 3, eğimlerin farkıdır (2 − (−1)); 6 ise sabit terimlerin farkıdır (7 − 1).</div></li>
    <li><b>y'yi bul ve kontrol et:</b> f(2) = 5 ve g(2) = −2 + 7 = 5 ✓. Kesişim noktası <b>(2, 5)</b>.<div class="why">y'yi iki fonksiyondan da hesapla: aynı çıkmıyorsa bir yerde hata var.</div></li>
  </ol>
  <div class="box def"><div class="t">Denklem sistemi sezgisi</div>y = 2x + 1 ve y = −x + 7 denklemlerini birlikte yazınca iki bilinmeyenli bir <b>denklem sistemi</b> elde ederiz. Sistemin çözümü, iki denklemi <em>aynı anda</em> sağlayan (x, y) ikilisidir; grafikte bu, iki doğrunun kesişim noktasıdır. Aynı sistem x + y = 7 ve 2x − y = −1 diye de yazılabilir. Bu biçimde denklemleri taraf tarafa toplamak y'yi yok eder: 3x = 6 → x = 2, sonra 2 + y = 7 → y = 5. Hangi yolu seçersen seç, cevap aynı nokta: (2, 5).</div>
  <table>
    <tr><th>Durum</th><th>Eğimler</th><th>Grafik</th><th>Sistemin çözümü</th></tr>
    <tr><td>y = 2x + 1 ve y = −x + 7</td><td>Farklı (2 ≠ −1)</td><td>Tek noktada kesişir</td><td>Tek çözüm: (2, 5)</td></tr>
    <tr><td>y = 2x + 1 ve y = 2x − 3</td><td>Eşit, b'ler farklı</td><td>Paralel, hiç kesişmez</td><td>Çözüm yok: eşitleyince 1 = −3 çelişkisi</td></tr>
    <tr><td>y = 2x + 1 ve 4x − 2y = −2</td><td>Eşit, b'ler de eşit</td><td>Çakışık (aynı doğru)</td><td>Sonsuz çözüm: eşitleyince 0 = 0</td></tr>
  </table>
  <p><b>"Hangi noktadan sonra?"</b> Kesişim noktası bir sınırdır. f(x) = 2x + 1 ile g(x) = −x + 7'de x = 2'nin sağında eğimi büyük olan f üstte kalır (x = 3'te 7 &gt; 4), solunda g üstte kalır (x = 0'da 1 &lt; 7). Kural: <b>kesişimin sağında eğimi büyük olan doğru yukarıdadır.</b> Merak sorusundaki bisiklet kiralamada A: 40 + 15t, B: 25t; 40 + 15t = 25t → t = 4 saat. 4 saatten kısa gezide eğimi büyük olan B aşağıda (ucuz), 4 saatten uzun gezide eğimi küçük olan A aşağıda (ucuz) kalır. 4 saatte ikisi de 100 TL.</p>
  <div class="formula"><div class="m">f(x) = g(x) &nbsp;⇔&nbsp; (f − g)(x) = 0</div><div class="why">Kesişim, farkın sıfırıdır. 2x + 1 − (−x + 7) = 3x − 6 fonksiyonunun sıfırı x = 2. Fark artan olduğu için x &gt; 2'de f − g pozitif: f üstte.</div></div>

  <h3>3.4 Paralel ve dik doğrular</h3>
  <div class="grid2">
    <div class="card"><b>Paralel: aynı eğim</b><p>y = a₁x + b₁ ve y = a₂x + b₂ doğruları için <b>a₁ = a₂ ve b₁ ≠ b₂</b> ise doğrular paraleldir. Aynı x'te aralarındaki dikey fark hep b₁ − b₂'dir: biri öbürünün yukarı ya da aşağı kaydırılmışıdır, hiç buluşmazlar. a₁ = a₂ ve b₁ = b₂ ise iki denklem aynı doğrudur (çakışık).</p></div>
    <div class="card"><b>Dik: eğimlerin çarpımı −1</b><p>Dikey olmayan iki doğru için <b>a₁ · a₂ = −1</b> ise doğrular birbirine diktir. Yani a₂ = −1/a₁: eğimin hem <em>tersi</em> alınır hem <em>işareti</em> değiştirilir. y = 2x + 1 ile y = −<span class="frac"><span>1</span><span>2</span></span>x + 3 diktir: 2 · (−1/2) = −1.</p></div>
  </div>
  <p><b>Neden −1/a?</b> y = ax doğrusunun eğim basamağını düşün: 1 birim sağa, a birim yukarı. Bu basamağı (üçgeni) 90° döndür: yatay kenar dikey olur, dikey kenar yatay olur ve yönü ters döner. Dönmüş basamak "1 birim yukarı, a birim sola" der: yeni eğim 1/(−a) = −1/a. Dönmüş üçgen, doğruyu da 90° döndürmüştür.</p>
  <div class="box warn"><div class="t">Tuzaklar</div><b>1)</b> Yalnız işareti değiştirmek dik doğru vermez: y = 2x + 3 ile y = −2x + 3'te 2 · (−2) = −4 ≠ −1. Bu iki doğru y-eksenine göre birbirinin simetriğidir, dik değildir. <b>2)</b> Yalnız tersini almak da vermez: 2 ile 1/2'nin çarpımı 1'dir. <b>3)</b> Yatay doğru (a = 0) ile dikey doğru (x = c) diktir ama kural uygulanamaz: dikey doğrunun eğimi tanımsızdır. <b>4)</b> Grafikte dik doğruların dik <em>görünmesi</em> için iki eksende birim uzunluklar eşit olmalı; ölçek farklıysa açı bozuk görünür ama eğimlerin çarpımı yine −1'dir.</div>
  <div class="formula"><div class="m">(1, 2)'den geçen ve y = 3x − 4'e paralel: y = 3x − 1 &nbsp;·&nbsp; dik: y = −<span class="frac"><span>1</span><span>3</span></span>x + <span class="frac"><span>7</span><span>3</span></span></div><div class="why">Önce eğimi belirle (paralelde 3, dikte −1/3), sonra noktayı yerine koyup b'yi bul: 2 = 3 · 1 + b → b = −1; 2 = −1/3 + b → b = 7/3.</div></div>
  <div class="sim">
    <h3>Paralel ve dik doğru kurucu</h3>
    <div class="hint">Mavi doğru d₁: a₁ ve b₁ ile ayarla. Sarı doğru d₂, P noktasından geçiyor; P'yi kaydırıcılarla taşı. İlişki menüsünden "Paralel" ya da "Dik" seçince d₂'nin eğimi kendiliğinden kurulur; "Serbest" seçeneğinde a₂'yi sen ayarlarsın: çarpım −1 olunca ne oluyor? Dik modda yeşil basamak (d₁) ve 90° döndürülmüş turuncu basamak (d₂) birlikte çizilir. "Ölçeği boz" kutusu y-eksenini iki kat sıkıştırır: doğrular hâlâ dik mi?</div>
    <div class="ctrl">
      <label>a₁ <input type="range" id="pdA" min="-3" max="3" step="0.5" value="2"><output id="pdAo">2</output></label>
      <label>b₁ <input type="range" id="pdB" min="-5" max="5" step="1" value="-3"><output id="pdBo">−3</output></label>
    </div>
    <div class="ctrl">
      <label>P'nin x'i <input type="range" id="pdPx" min="-5" max="5" step="1" value="-2"><output id="pdPxo">−2</output></label>
      <label>P'nin y'si <input type="range" id="pdPy" min="-5" max="5" step="1" value="3"><output id="pdPyo">3</output></label>
    </div>
    <div class="ctrl"><label>İlişki <select id="pdMode" style="font:inherit;padding:6px;border-radius:8px"><option value="d">Dik</option><option value="p">Paralel</option><option value="s">Serbest (a₂'yi sen seç)</option></select></label><span id="pdA2w" style="display:none"><label>a₂ <input type="range" id="pdA2" min="-3" max="3" step="0.5" value="1"><output id="pdA2o">1</output></label></span><label><input type="checkbox" id="pdDis"> Ölçeği boz</label></div>
    <div class="svgwrap"><svg id="pdSvg" viewBox="0 0 400 404" role="img" aria-label="Paralel ve dik doğrular"></svg></div>
    <div class="readout" id="pdOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Paralellik ve dikliğin yalnızca eğimlerle belirlendiğini: P'yi nereye taşırsan taşı, paralel modda d₂'nin eğimi a₁'e eşit kalır ve iki doğru arasındaki dikey fark her x'te aynıdır. Dik modda eğim basamağı 90° dönünce "1 sağa, a₁ yukarı" basamağı "1 yukarı, a₁ sola" olur; eğim −1/a₁ çıkar ve çarpım −1 olur. a₁ = 0 seçince d₂ dikey bir doğruya döner: dik ama fonksiyon değil, eğimi tanımsız. Ölçek bozulunca dik açı ekranda dik görünmez ama a₁ · a₂ = −1 değişmez: diklik bir çizim izlenimi değil, eğimler arasındaki bir ilişkidir.</div>

  <h3>3.5 Gerçek yaşam modelleri: grafiğin her parçası bir şey anlatır</h3>
  <table>
    <tr><th>Grafikte</th><th>Tarife (ücret–kullanım)</th><th>Hız-zaman</th><th>Sıcaklık</th></tr>
    <tr><td>Eğim a</td><td>Birim ücret (TL/GB, TL/sa)</td><td>Hızın saniyedeki değişimi (m/s her saniye)</td><td>°F/°C dönüşüm oranı, °C/km soğuma</td></tr>
    <tr><td>Artan / azalan / sabit</td><td>Kullanıma bağlı / yok / sınırsız paket</td><td>Hızlanma / yavaşlama / sabit hız</td><td>Isınma / soğuma / sabit sıcaklık</td></tr>
    <tr><td>y-kesişimi (0, b)</td><td>Sabit ücret</td><td>Başlangıç hızı</td><td>Başlangıç sıcaklığı</td></tr>
    <tr><td>x-kesişimi</td><td>Çoğunlukla anlamsız</td><td>Durma anı</td><td>0 °C'ye ulaşılan an ya da yükseklik</td></tr>
    <tr><td>İki doğrunun kesişimi</td><td>Eşit ücret (başa baş) noktası</td><td>Hızların eşit olduğu an</td><td>İki ölçeğin aynı sayıyı gösterdiği sıcaklık</td></tr>
    <tr><td>Paralel doğrular</td><td>Ücret farkı hep aynı</td><td>Hız farkı hep aynı</td><td>Sıcaklık farkı hep aynı</td></tr>
  </table>
  <div class="grid2">
    <div class="card"><b>Tarife</b><p>Sabit ücreti yüksek ama birim ücreti düşük paket, az kullanımda pahalı, çok kullanımda ucuzdur. Kesişim noktası karar sınırıdır: oradan sonra eğimi küçük olan paket kazandırır. Sınırsız paket sabit fonksiyondur (a = 0).</p></div>
    <div class="card"><b>Hız-zaman</b><p>v(t) = 4 + 2t artan: araç hızlanıyor. v(t) = 20 − 5t azalan: yavaşlıyor; t-kesişimi durma anı. İki aracın hız doğrularının kesiştiği an hızlarının eşit olduğu andır; <b>yan yana geldikleri an değildir</b>: konumu hız-zaman grafiğinin noktası söylemez.</p></div>
    <div class="card"><b>Sıcaklık ölçekleri</b><p>F = 1,8C + 32: artan, eğim 1,8 °F/°C, y-kesişimi 32 °F (suyun donma noktası). İki ölçek nerede aynı sayıyı gösterir? 1,8C + 32 = C → 0,8C = −32 → C = −40. Grafikte bu, F doğrusunun y = x doğrusuyla kesişimidir.</p></div>
    <div class="card"><b>Yükseklik ve sıcaklık</b><p>Havada yükseldikçe sıcaklık ortalama olarak kilometre başına 6,5 °C kadar düşer. Deniz kıyısında 14 °C iken T(h) = 14 − 6,5h (h: km) azalan bir modeldir. Gerçek atmosferde bu oran havaya göre değişir: model bir yaklaşıktır.</p></div>
  </div>

  <h3>3.6 Fen lisesi: parametreli doğrular</h3>
  <p><b>Davranış koşulu.</b> f(x) = (2k − 6)x + k − 1 olsun. f sabitse eğim 0: 2k − 6 = 0 → k = 3 ve f(x) = 2. Grafik orijinden geçiyorsa b = 0: k = 1 ve f(x) = −4x, yani azalan. f artansa 2k − 6 &gt; 0, yani k &gt; 3 olmalıdır.</p>
  <p><b>Üç doğru bir noktada.</b> y = 2x − 1 ile y = −x + 5'in kesişimi (2, 3)'tür. y = kx + 1 doğrusu da aynı noktadan geçsin istiyorsak 3 = 2k + 1 → k = 1.</p>
  <p><b>Paralel ve dik koşulu.</b> y = (m − 1)x + 2m ile y = 2x + 4 paralelse m − 1 = 2 → m = 3 (b'ler 6 ≠ 4, çakışık değil). Dikse (m − 1) · 2 = −1 → m = <span class="frac"><span>1</span><span>2</span></span>.</p>

  <h3>3.7 Sık karışan noktalar</h3>
  <div class="grid2">
    <div class="card"><b>"b negatif, demek ki azalan" mı?</b><p>Hayır. Davranışı yalnız a belirler: f(x) = 2x − 5 artandır.</p></div>
    <div class="card"><b>Kesişim noktası ile x-kesişimi aynı mı?</b><p>Hayır. İki doğrunun kesişimi f(x) = g(x)'ten, x-kesişimi f(x) = 0'dan bulunur. İkisi ancak kesişim x-ekseni üzerindeyse çakışır.</p></div>
    <div class="card"><b>Zıt işaretli eğimler dik mi?</b><p>Hayır. 2 ile −2'nin çarpımı −4. Dik eğim −1/a'dır: 2'ye dik eğim −1/2.</p></div>
    <div class="card"><b>"Kesişimden sonra" hangisi büyük?</b><p>Eğimi büyük olan. Ama "ucuz" soruluyorsa aşağıda kalan, yani eğimi küçük olan seçilir: soruyu dikkatle oku.</p></div>
  </div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Telefon: hangi internet paketi?</h3>
    <p><b>Durum:</b> Bir operatörün üç örnek paketi var. A: aylık 400 TL, sınırsız internet. B: 100 TL + kullanılan her GB için 25 TL. C: 180 TL + her GB için 12,5 TL. Bir öğrenci ayda yaklaşık 10 GB kullanıyor; kardeşi 4 GB, ablası 20 GB.</p>
    <p><b>Kavramla bağ:</b> Fatura, kullanımın (x, GB) doğrusal fonksiyonu: A(x) = 400 sabit (a = 0), B(x) = 25x + 100 ve C(x) = 12,5x + 180 artan. En ucuz paket, o x için grafikte <em>en altta</em> kalan doğrudur; karar sınırları kesişim noktalarıdır.</p>
    <p><b>Hesap:</b> B = C: 25x + 100 = 12,5x + 180 → 12,5x = 80 → x = 6,4 GB (260 TL). C = A: 12,5x + 180 = 400 → x = 17,6 GB. B = A: 25x + 100 = 400 → x = 12 GB. 10 GB için A 400, B 350, C 305 TL; 4 GB için B 200 TL ile en ucuz; 20 GB için A (C 430, B 600 TL).</p>
    <p><b>Sonuç:</b> 6,4 GB'a kadar B, 6,4 ile 17,6 GB arasında C, 17,6 GB'tan sonra A en ucuzdur. B ile A'nın kesişimi (12 GB) hiçbir aralığın sınırı değil: o noktada ikisinden de ucuz olan C var. Üç doğru varken yalnız iki doğrunun kesişimine bakmak yanıltır; bütün tabloyu görmek gerekir. (Etkileşim sekmesindeki tarife karşılaştırıcıda bu paketlerle oynayabilirsin.)</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfak: tarif 350 °F diyor</h3>
    <p><b>Durum:</b> Yabancı bir kek tarifi fırını 350 °F'ye ayarlamayı söylüyor; evdeki fırının düğmesi Celsius gösteriyor. Dönüşüm kuralı F = 1,8C + 32.</p>
    <p><b>Kavramla bağ:</b> F, C'nin artan doğrusal fonksiyonu: eğim 1,8 (1 °C'lik artış 1,8 °F'lik artış), y-kesişimi (0, 32): suyun donma noktası 32 °F. Ters yönde C = (F − 32)/1,8 de doğrusaldır.</p>
    <p><b>Hesap:</b> C = (350 − 32)/1,8 = 318/1,8 ≈ 176,7 °C: fırın 180 °C'ye ayarlanır. Buzdolabı 4 °C → 1,8 · 4 + 32 = 39,2 °F. Grafiğin C-eksenini kestiği nokta: 1,8C + 32 = 0 → C ≈ −17,8. İki ölçeğin aynı sayıyı gösterdiği sıcaklık: 1,8C + 32 = C → C = −40.</p>
    <p><b>Sonuç:</b> "−40 derece" Celsius da Fahrenheit da aynıdır; bu sayı, F doğrusunun y = x doğrusuyla kesişimidir. C-eksenini kestiği −17,8 ise başka bir noktadır: kesişim noktası ile eksen kesişimini karıştırma. Bu karışıklık bu haftanın en sık hatalarından biri.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deprem: toplanma alanında iki su deposu</h3>
    <p><b>Durum:</b> Bir deprem sonrası Kocaeli'deki bir toplanma alanında iki su deposu kullanılıyor. A deposunda 9000 L su var ve günde 600 L harcanıyor; B deposunda 6000 L var ve günde 300 L harcanıyor. Yönetim hangi deponun önce biteceğini ve depoların ne zaman eşit seviyede olacağını bilmek istiyor.</p>
    <p><b>Kavramla bağ:</b> A(t) = 9000 − 600t ve B(t) = 6000 − 300t (L, t: gün): ikisi de azalan. t-kesişimleri depoların boşaldığı günler, iki doğrunun kesişimi su miktarlarının eşit olduğu gündür.</p>
    <p><b>Hesap:</b> A boşalır: 9000 − 600t = 0 → t = 15. gün; B: 6000 − 300t = 0 → t = 20. gün. Eşitlik: 9000 − 600t = 6000 − 300t → 300t = 3000 → t = 10. gün; o gün iki depoda da 3000 L var.</p>
    <p><b>Sonuç:</b> Daha çok suyla başlayan A, daha dik azaldığı için (|−600| &gt; |−300|) 10. günde B'nin altına iner ve 5 gün önce biter. 10. günden önce A'da, sonra B'de daha çok su vardır. İkmal planı "başta kim fazla?" sorusuna değil, eğimlere ve kesişime bakarak yapılmalı.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Bisiklet: sahil yolunda yetişme</h3>
    <p><b>Durum:</b> Kocaeli sahil yolunda bir bisikletli 09.00'da yola çıkıp saatte 18 km hızla gidiyor. Aynı noktadan ikinci bir bisikletli 09.30'da çıkıyor ve saatte 24 km hızla aynı yönde gidiyor.</p>
    <p><b>Kavramla bağ:</b> Başlangıç noktasına uzaklık (km), t ise 09.00'dan beri geçen süre (sa): d₁(t) = 18t ve t ≥ 0,5 için d₂(t) = 24(t − 0,5) = 24t − 12. Bu bir <b>konum-zaman</b> grafiği; burada kesişim gerçekten yan yana gelme anıdır.</p>
    <p><b>Hesap:</b> 18t = 24t − 12 → 6t = 12 → t = 2 sa: saat 11.00'de, başlangıçtan 36 km ileride yetişir. Kontrol: d₂(2) = 48 − 12 = 36 ✓. 10.00'da (t = 1) birincisi 18 km'de, ikincisi 12 km'de: arka bisikletli 6 km geride.</p>
    <p><b>Sonuç:</b> İkinci bisikletli de saatte 18 km gitseydi doğrular paralel olurdu (d₂ = 18t − 9): aradaki 9 km hiç kapanmaz, sistemin çözümü olmazdı. Yetişmenin şartı eğimin (hızın) daha büyük olması. Hız-zaman grafiğinde ise kesişim yalnız "hızların eşit olduğu an"dır; o iki grafiği karıştırma.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Kesişim bulucu: iki doğruyu sürükle</h3>
    <div class="hint">Her doğru iki noktayla belirleniyor: mavi d₁ için P₁ ve Q₁, sarı d₂ için P₂ ve Q₂. Bir noktayı sürükle ya da önce düğmeyle seçip ızgarada bir yere dokun (noktalar tam sayılı ızgara noktalarına oturur). Altta iki doğrunun denklemleri, eşitleme adımları ve kesişim noktası yazılır; kesişimin iki yanında hangi doğrunun üstte olduğu renkle gösterilir. Görev menüsünden bir görev seç ve noktaları ona göre yerleştir.</div>
    <div class="ctrl"><label>Görev <select id="kbTask" style="font:inherit;padding:6px;border-radius:8px;max-width:290px"><option value="0">Serbest keşif</option><option value="1">Kesişim (2, 3) olsun</option><option value="2">İki doğru paralel olsun</option><option value="3">İki doğru çakışık olsun</option><option value="4">İki doğru dik olsun</option><option value="5">Biri artan, biri azalan; kesişim y-ekseninde</option><option value="6">Kesişimin koordinatları tam sayı olmasın</option></select></label></div>
    <div class="ctrl"><button id="kbP1">P₁</button><button id="kbQ1" class="alt">Q₁</button><button id="kbP2" class="alt">P₂</button><button id="kbQ2" class="alt">Q₂</button></div>
    <div class="svgwrap"><svg id="kbSvg" viewBox="0 0 400 404" role="img" aria-label="İki doğru ve kesişim noktası"></svg></div>
    <div id="kbOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Kesişim noktasının, iki denklemi aynı anda sağlayan tek (x, y) ikilisi olduğunu: eşitleme adımı ile grafikteki ortak nokta aynı sonucu verir. Eğimler farklı olduğu sürece doğrular mutlaka bir noktada kesişir (pencerenin dışında olsa bile); eğimler eşitlenince ya hiç kesişmezler (paralel, çözüm yok) ya da tamamen çakışırlar (sonsuz çözüm). Kesişimin sağında eğimi büyük olan doğrunun hep üstte kaldığını da renkli bölgelerden görürsün. Kesişim koordinatları kesirli çıkabilir: grafikten okumak yaklaşık, cebir kesin sonuç verir.</div>
  <div class="sim">
    <h3>Tarife karşılaştırıcı: hangi paket ne zaman kârlı?</h3>
    <div class="hint">Bir durum seç: internet paketi, bisiklet kiralama ya da spor salonu üyeliği. Her paketin sabit ücretini ve birim ücretini değiştirebilirsin. Kullanım kaydırıcısı dikey çizgiyi taşır; o kullanımda her paketin tutarı ve en ucuz paket yazılır. Kalın çizgi, her kullanımda en ucuz paketi gösterir (en alttaki doğru); karar sınırları kesişim noktalarıdır. Bir paketin birim ücretini düşürünce sınırlar nereye kayıyor?</div>
    <div class="ctrl"><label>Durum <select id="tkSc" style="font:inherit;padding:6px;border-radius:8px"><option value="0">Mobil internet (GB)</option><option value="1">Bisiklet kiralama (saat)</option><option value="2">Spor salonu (giriş)</option></select></label></div>
    <div id="tkPk"></div>
    <div class="ctrl"><label>Kullanım <input type="range" id="tkX" min="0" max="25" step="0.1" value="10"><output id="tkXo">10</output></label></div>
    <div class="svgwrap"><svg id="tkSvg" viewBox="0 0 400 300" role="img" aria-label="Tarife karşılaştırma grafiği"></svg></div>
    <div id="tkOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>"Hangi paket daha ucuz?" sorusunun tek bir cevabı olmadığını: cevap kullanıma bağlıdır ve kullanım ekseni kesişim noktalarıyla aralıklara bölünür. Her aralıkta en alttaki doğru kazanır. Sabit ücreti yüksek ama birim ücreti düşük paket, kesişimden sonra öne geçer; sınırsız paket (a = 0) yatay doğrudur ve çok kullanımda her artan doğrunun altında kalır. Üç paket varken iki paketin kesişimi her zaman karar sınırı değildir: o noktada üçüncü paket ikisinden de ucuz olabilir. Spor salonu durumunda giriş sayısı tam sayıdır: grafikte yalnız tam sayılı noktalar anlamlıdır.</div>
  <div class="sim">
    <h3>Grafik okuma görevleri</h3>
    <div class="hint">Her görevde gerçek bir durumdan bir grafik var: hız-zaman, sıcaklık, tarife, su deposu, şarj. Önce grafiğe bak: hangi doğru artan, hangisi azalan, eksenleri nerede kesiyor, doğrular nerede buluşuyor? Sonra soruyu cevapla. Cevaptan sonra grafikte ilgili nokta işaretlenir ve açıklama gelir.</div>
    <div id="grBox"></div>
    <div class="ctrl"><button id="grReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aynı geometrik özelliğin bağlama göre farklı bir anlam taşıdığını: x-kesişimi bir grafikte "araç durdu", başka birinde "depo boşaldı", bir başkasında "sıcaklık 0 °C oldu" demektir. İki doğrunun kesişimi tarifede eşit ücret, hız-zamanda eşit hız, sıcaklık ölçeklerinde aynı sayıdır. Hız-zaman görevleri en sık yapılan yorum hatasını yakalar: hızların eşit olduğu an, araçların yan yana geldiği an değildir. Grafikten formüle geçişte de iki nokta yeter: eğimi oran, b'yi y-kesişimi verir.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Kesişim bulucuda d₁'i sabit tut, d₂'nin bir noktasını yavaşça kaydırarak eğimini d₁'inkine yaklaştır. Kesişim noktası nereye kaçıyor? Eğimler eşitlenince ne oluyor? &nbsp; 2) Tarife karşılaştırıcıda internet durumunda C'nin sabit ücretini 180'den 250'ye çıkar. C hâlâ bir aralıkta en ucuz mu? Hangi kesişim artık karar sınırı? &nbsp; 3) Grafik okuma görevlerinde iki aracın hız-zaman grafiği kesişiyordu. Aynı iki araç için konum-zaman grafiği çizseydin kesişim neyi gösterirdi?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · f(x) = −3x + 6 artan mı, azalan mı? Eksenleri nerede keser?</h3>
    <ol class="steps"><li>a = −3 &lt; 0 → f <b>azalandır</b>.<div class="why">Davranışı yalnız a'nın işareti belirler. Örnekle sına: f(−1) = 9, f(4) = −6; x büyüdü, değer küçüldü ✓.</div></li><li>y-ekseni: f(0) = 6 → <b>(0, 6)</b>.<div class="why">x = 0 koymak b'yi verir; hesap gerekmez.</div></li><li>x-ekseni: −3x + 6 = 0 → x = 2 → <b>(2, 0)</b>.<div class="why">x-ekseninde y = 0'dır; f(x) = 0 denklemini çözeriz. −b/a = −6/(−3) = 2 ile de aynı sonuç. Sık hata: x-kesişimini (6, 0) ya da (−2, 0) sanmak.</div></li><li>İşaret: x &lt; 2 iken grafik x-ekseninin üstünde (f(x) &gt; 0), x &gt; 2 iken altındadır.<div class="why">Azalan doğru, sıfırının solunda pozitif, sağında negatiftir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · y = 2x − 1 ve y = −x + 5 doğrularının kesişim noktasını bul</h3>
    <ol class="steps"><li>Eşitle: 2x − 1 = −x + 5 → 3x = 6 → <b>x = 2</b>.<div class="why">Kesişim noktasında iki doğrunun y'si aynıdır. −x'i sol tarafa geçirince +x olur: 2x + x = 3x.</div></li><li>y = 2 · 2 − 1 = <b>3</b>; kontrol: −2 + 5 = 3 ✓. Kesişim <b>(2, 3)</b>.<div class="why">Bulduğun x'i iki denkleme de koy: aynı y çıkmalı.</div></li><li>x &gt; 2 için y = 2x − 1 üstte, x &lt; 2 için y = −x + 5 üstte.<div class="why">Kesişimin sağında eğimi büyük olan (2 &gt; −1) yukarıda kalır. x = 3'te 5 &gt; 2 ✓.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Merak sorusu: bisiklet kiralamada karar sınırları</h3>
    <p>A: 40 TL açılış + saat başına 15 TL; B: saat başına 25 TL; C: günlük bilet 150 TL (sınırsız). Hangi süre için hangi firma en ucuz?</p>
    <ol class="steps"><li>Modeller: A(t) = 15t + 40, B(t) = 25t, C(t) = 150 (t: saat).<div class="why">C sabit fonksiyondur (a = 0): süre ne olursa olsun 150 TL.</div></li><li>A = B: 15t + 40 = 25t → <b>t = 4</b> (100 TL). A = C: 15t + 40 = 150 → t = 110/15 = <b>22/3 ≈ 7,33</b> sa (7 sa 20 dk). B = C: 25t = 150 → t = 6.<div class="why">Üç paket varsa üç kesişim vardır; hangisinin karar sınırı olduğunu en alttaki doğruya bakarak seçeriz.</div></li><li>0–4 sa: <b>B</b> en ucuz (2 sa: B 50, A 70 TL). 4 sa–7 sa 20 dk: <b>A</b> (6 sa: A 130, B 150, C 150 TL). Daha uzun: <b>C</b>.<div class="why">B = C noktası (t = 6) karar sınırı değildir: o anda A (130 TL) ikisinden de ucuzdur.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · (1, 2) noktasından geçen ve y = 3x − 4'e paralel ve dik doğrular</h3>
    <ol class="steps"><li>Paralel: eğim 3. 2 = 3 · 1 + b → b = −1 → <b>y = 3x − 1</b>.<div class="why">Paralel doğrular aynı eğime sahiptir; b'yi noktadan buluruz. b'ler farklı (−1 ≠ −4): çakışık değil.</div></li><li>Dik: eğim −1/3. 2 = −1/3 + b → b = 7/3 → <b>y = −x/3 + 7/3</b>.<div class="why">3 · (−1/3) = −1 ✓. Sık hata: eğimi −3 ya da 1/3 almak (yalnız işaret ya da yalnız ters).</div></li><li>Dik doğru ile y = 3x − 4'ün kesişimi: 3x − 4 = −x/3 + 7/3 → (3 ile çarp) 9x − 12 = −x + 7 → x = 1,9; y = 1,7.<div class="why">Kesirli denklemde önce paydalardan kurtul. Kontrol: 3 · 1,9 − 4 = 1,7 ve −1,9/3 + 7/3 = 5,1/3 = 1,7 ✓. Bu nokta, (1, 2)'den y = 3x − 4'e inilen dikmenin ayağıdır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Körfez'de bir fabrika: başa baş noktası ve kâr</h3>
    <p>Bir parçanın satış fiyatı 50 TL; üretim maliyeti parça başına 30 TL ve aylık sabit gider 4000 TL. Kaç parçadan sonra kâr edilir? 500 parçada kâr ne olur?</p>
    <ol class="steps"><li>Gelir G(n) = 50n, maliyet M(n) = 30n + 4000.<div class="why">Gelirde sabit terim yok (hiç satış yoksa gelir 0); maliyette sabit gider b'dir.</div></li><li>Kesişim: 50n = 30n + 4000 → <b>n = 200</b> parça (10 000 TL).<div class="why">Başa baş noktası: gelir maliyeti tam karşılıyor. Eğimi büyük olan gelir, bu noktadan sonra üstte kalır.</div></li><li>Kâr K(n) = G(n) − M(n) = 20n − 4000. K artan; sıfırı n = 200. <b>K(500) = 6000 TL</b>.<div class="why">İki doğrunun kesişimi, farklarının sıfırıdır: aynı 200 iki yoldan çıkar. 200'den az parçada K negatif (zarar). 10 000 TL kâr için 20n − 4000 = 10 000 → n = 700.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · d₁: y = (m − 1)x + 2m ve d₂: y = 2x + 4 için m'yi bul</h3>
    <p>a) d₁ ∥ d₂ &nbsp; b) d₁ ile d₂ çakışık olabilir mi? &nbsp; c) d₁ ⊥ d₂ &nbsp; d) Kesişim y-ekseni üzerinde</p>
    <ol class="steps"><li>a) Eğimler eşit: m − 1 = 2 → <b>m = 3</b>. O zaman d₁: y = 2x + 6; b'ler 6 ≠ 4 ✓ paralel.<div class="why">Paralellik için eğimler eşit, b'ler farklı olmalı; ikinci koşulu da kontrol et.</div></li><li>b) Çakışık için hem m − 1 = 2 hem 2m = 4 gerekir: m = 3 ve m = 2 aynı anda olamaz → <b>çakışık olamaz</b>.<div class="why">İki koşul farklı m değerleri veriyorsa ortak çözüm yoktur.</div></li><li>c) (m − 1) · 2 = −1 → m − 1 = −1/2 → <b>m = 1/2</b>.<div class="why">Dik eğimlerin çarpımı −1. d₁'in eğimi −1/2 olur: 2'ye dik eğim ✓.</div></li><li>d) y-ekseninde x = 0: iki doğrunun x = 0'daki değerleri eşit olmalı: 2m = 4 → <b>m = 2</b>; kesişim (0, 4).<div class="why">m = 2'de eğimler 1 ve 2, farklı: doğrular gerçekten tek noktada kesişir. Bu noktada iki doğrunun y-kesişimleri aynıdır.</div></li></ol></div>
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
    <div class="card"><b>Artan · azalan · sabit</b>f(x₂) − f(x₁) = a(x₂ − x₁): a &gt; 0 artan, a &lt; 0 azalan, a = 0 sabit. b davranışı etkilemez. |a| büyüdükçe değişim hızlanır, doğru dikleşir.</div>
    <div class="card"><b>Eksen kesişimleri</b>y-ekseni (0, b). x-ekseni f(x) = 0 → (−b/a, 0): fonksiyonun sıfırı. Sıfırın bir yanında grafik eksenin üstünde, öbür yanında altında. Bağlamda: durma anı, boşalma günü.</div>
    <div class="card"><b>İki doğrunun kesişimi</b>f(x) = g(x) ile bulunur = denklem sisteminin çözümü = (f − g)'nin sıfırı. Eğimler farklı → tek nokta; eşit, b'ler farklı → paralel, çözüm yok; ikisi de eşit → çakışık, sonsuz çözüm. Kesişimin sağında eğimi büyük olan üstte.</div>
    <div class="card"><b>Paralel · dik · modeller</b>Paralel: a₁ = a₂. Dik: a₁ · a₂ = −1 (a₂ = −1/a₁). Tarifede kesişim = eşit ücret; hız-zamanda = eşit hız (yan yana gelme değil); sıcaklıkta F = 1,8C + 32 ile y = x'in kesişimi −40.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Davranışa b'den ya da değerlerin işaretinden karar vermek: f(x) = 2x − 5 artandır; f(x) = −4 azalan değil, sabittir.</li>
    <li>x-kesişimini yanlış bulmak: f(x) = 3x − 12 için (0, −12) y-kesişimidir; x-kesişimi 3x − 12 = 0 → (4, 0)'dır, (−4, 0) değil.</li>
    <li>İki doğrunun kesişimini eksen kesişimiyle karıştırmak: F = 1,8C + 32 ile F = C'nin kesişimi −40'tır; −17,8 F'nin sıfırıdır.</li>
    <li>Dik eğimi yarım kurmak: 2'ye dik eğim −1/2'dir; −2 (yalnız işaret) ya da 1/2 (yalnız ters) değil.</li>
    <li>"Kesişimden sonra" yönünü ters okumak ya da hız-zaman grafiğindeki kesişimi araçların yan yana geldiği an sanmak.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta tek bir doğrunun davranışını ve iki doğrunun buluşmasını inceledin. Gelecek hafta (<b>H7 · Mutlak değer fonksiyonu</b>) iki doğrusal parçayı tek bir fonksiyonda birleştireceğiz: |x|, bir sayının sıfıra uzaklığıdır ve grafiği x &lt; 0'da azalan, x &gt; 0'da artan iki yarım doğrudan oluşan bir "V"dir. Hazırlık için: y = x ile y = −x doğrularını aynı grafikte düşün. Bu iki doğru nerede kesişiyor, birbirine dik mi (eğimlerin çarpımı?), x &lt; 0 ve x &gt; 0 bölgelerinde hangisi üstte? Her x için üstte kalanı seçersen gelecek haftanın grafiğini çizmiş olursun.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# ---------------- Aralıklı tekrar ----------------
MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> Doğrusal bir f fonksiyonu için f(1) = 7 ve f(3) = 1'dir. f(0) kaçtır?","o":["10","4","7","22/3"],"a":0,"e":"a = (1 − 7)/(3 − 1) = −6/2 = −3. f(1) = −3 + b = 7 → b = 10 = f(0). 4, eğimin işaretini kaçırıp a = 3 almaktır; 7, b'yi f(1) sanmaktır; 22/3 ise oranı ters kurmaktır (a = −1/3). Bu hafta: a = −3 &lt; 0 olduğu için f azalandır."},
 {"s":"<span class='tag'>2 hafta önce</span> (x + 3)² − (x − 3)² ifadesinin en sade biçimi hangisidir?","o":["12x","0","6x","2x² + 18"],"a":0,"e":"(x + 3)² = x² + 6x + 9, (x − 3)² = x² − 6x + 9; fark 12x. 0, iki kareyi de x² + 9 sanmaktır (orta terimi unutmak); 6x, 2ab'deki 2'yi unutmaktır; 2x² + 18 ise çıkarmak yerine toplamaktır. Sonuç doğrusal: 12x artan ve grafiği orijinden geçiyor (b = 0)."},
 {"s":"<span class='tag'>4 hafta önce</span> (−3, 4] aralığındaki tam sayıların toplamı kaçtır?","o":["7","4","3","0"],"a":0,"e":"−3 hariç, 4 dahil: −2, −1, 0, 1, 2, 3, 4 → toplam 7. 4, −3'ü de saymaktır; 3, 4'ü dışarıda bırakmaktır; 0 ise iki uç noktayı da ters yorumlamaktır (−3 dahil, 4 hariç). Bu hafta \"hangi kullanımda daha ucuz?\" sorularının cevabı da böyle bir aralık olacak."}]

# ---------------- Test ----------------
Q6SVG=qsvg([(0,8,4,0),(4,0,6,0)],(0,6),(0,10),1,2,'t (s)','v (m/s)',label='Bisikletlinin hız-zaman grafiği')
Q7SVG=qsvg([(-1,8,4,-2)],(-1,4),(-2,8),1,2,'x','y',pts=[(0,6),(3,0)],label='İki noktası işaretli doğru grafiği')
QUIZ_L=[
 {"s":"Aşağıdaki fonksiyonlardan hangisi azalandır?","o":["f(x) = 5 − 2x","f(x) = 2x − 5","f(x) = −5","f(x) = 0,5x − 3"],"a":0,"e":"5 − 2x = −2x + 5: a = −2 &lt; 0, azalan. 2x − 5'te b negatif ama a = 2 &gt; 0: artan. f(x) = −5'in değerleri negatif ama a = 0: sabit, azalan değil. 0,5x − 3'te a = 0,5 &gt; 0: artan."},
 {"s":"f(x) = 3x − 12 fonksiyonunun grafiği x-eksenini hangi noktada keser?","o":["(4, 0)","(0, −12)","(−4, 0)","(0, 4)"],"a":0,"e":"x-ekseninde y = 0: 3x − 12 = 0 → x = 4 → (4, 0). (0, −12) y-ekseniyle kesişimdir; (−4, 0) işaret hatasıdır (−b/a = 12/3 = 4); (0, 4) ise koordinatların sırasını karıştırmaktır."},
 {"s":"Aşağıdaki doğrulardan hangisi y = 2x + 3 doğrusuna paraleldir?","o":["y = 2x − 7","y = −2x + 3","y = 3x + 2","y = −x/2 + 3"],"a":0,"e":"Paralel doğruların eğimleri eşittir: 2. b'nin farklı olması (−7 ≠ 3) doğruların çakışık değil paralel olduğunu gösterir. −2x + 3 yalnız işareti değiştirmektir; 3x + 2, a ile b'yi karıştırmaktır; −x/2 + 3 ise bu doğruya diktir."},
 {"s":"y = x + 1 ve y = −x + 5 doğrularının kesişim noktası hangisidir?","o":["(2, 3)","(3, 2)","(4, 5)","(−2, −1)"],"a":0,"e":"x + 1 = −x + 5 → 2x = 4 → x = 2, y = 3. (3, 2) x ile y'yi karıştırmaktır (yalnız ikinci doğrunun üzerinde); (4, 5) 2x = 4'ten x = 4 almaktır; (−2, −1) ise 2x = −4 diye işaret hatası yapmaktır. Bu iki nokta yalnız ilk doğrunun üzerindedir."},
 {"tag":"bağlam","s":"Bir telefon hattı için iki örnek tarife var. A: aylık 120 TL + konuşulan her dakika için 0,8 TL. B: aylık 200 TL + her dakika için 0,4 TL. Aylık konuşma süresi kaç dakikayı aşarsa B daha ucuz olur?","o":["200","100","≈ 67","500"],"a":0,"e":"120 + 0,8m = 200 + 0,4m → 0,4m = 80 → m = 200. 200 dakikadan sonra birim ücreti küçük olan B aşağıda kalır. 100, 80'i A'nın birim ücretine bölmektir; ≈ 67, eğimleri toplamaktır (80/1,2); 500 ise B'nin sabit ücretini B'nin birim ücretine bölmektir."},
 {"tag":"bağlam","s":"Bir bisikletli fren yapıyor. Hızının zamana bağlı grafiği aşağıdadır."+Q6SVG+"Grafiğin t-eksenini kestiği nokta ne anlatır?","o":["Bisikletli 4. saniyede durur.","Bisikletli 8 m yol alıp durur.","Bisikletlinin başlangıç hızı 4 m/s'dir.","Bisikletli her saniye 4 m/s yavaşlar."],"a":0,"e":"Grafik t-eksenini (4, 0)'da kesiyor: t = 4 s'de hız 0, bisikletli durur; sonra hız 0'da kalır. Başlangıç hızı y-kesişiminden 8 m/s; yavaşlama eğimden: (0 − 8)/4 = −2, yani saniyede 2 m/s. 8, bir yol değil başlangıç hızıdır: hız-zaman grafiğinde noktalar konumu göstermez."},
 {"s":"Aşağıdaki grafikteki doğrunun denklemi hangisidir?"+Q7SVG,"o":["y = −2x + 6","y = 2x + 6","y = −0,5x + 6","y = −2x + 3"],"a":0,"e":"Doğru (0, 6) ve (3, 0)'dan geçiyor: b = 6, a = (0 − 6)/(3 − 0) = −2. Grafik soldan sağa alçalıyor: a negatif olmalı, 2x + 6 olamaz. −0,5x + 6, oranı ters kurmaktır (Δx/Δy); −2x + 3 ise b'yi x-kesişiminden okumaktır."},
 {"s":"y = 2x + 1 doğrusuna dik olan ve (0, 4) noktasından geçen doğrunun denklemi hangisidir?","o":["y = −x/2 + 4","y = −2x + 4","y = x/2 + 4","y = 2x + 4"],"a":0,"e":"Dik eğim −1/2: 2 · (−1/2) = −1. (0, 4)'ten geçtiği için b = 4. −2x + 4 yalnız işareti değiştirmektir (çarpım −4); x/2 + 4 yalnız tersini almaktır (çarpım 1); 2x + 4 ise paraleldir."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Fahrenheit (F) ve Celsius (C) sıcaklık ölçekleri arasında F = 1,8C + 32 bağıntısı vardır.<br>İki ölçeğin aynı sayıyı gösterdiği sıcaklık kaçtır?","o":["−40","40","0","≈ −17,8"],"a":0,"e":"F = C: 1,8C + 32 = C → 0,8C = −32 → C = −40 (ve F = −40). 40, işaret hatasıdır (40 °C = 104 °F); 0 °C = 32 °F, aynı değil; ≈ −17,8 ise F'nin 0 olduğu sıcaklıktır: x-kesişimini iki doğrunun kesişimiyle karıştırmak."},
 {"s":"3x + (m − 1)y = 6 doğrusu y = x/2 + 1 doğrusuna dik ise m kaçtır?","o":["5/2","−5","−1/2","7"],"a":0,"e":"y'yi yalnız bırak: y = −3x/(m − 1) + 6/(m − 1); eğim −3/(m − 1). Diklik: −3/(m − 1) · 1/2 = −1 → m − 1 = 3/2 → m = 5/2 (doğru y = −2x + 4 olur). −5 paralellik koşuludur (eğim 1/2); −1/2, eğimi işaretsiz +3/(m − 1) almaktır; 7 ise eğimi ters kurup −(m − 1)/3 yazmaktır."},
 {"tag":'bağlam',"s":"Bir deprem sonrası toplanma alanında iki su deposu var. A'da 9000 L, B'de 6000 L su var ve iki depodan da günde 600'er L su harcanıyor. Depolardaki su miktarını zamana bağlı veren doğrular için hangisi doğrudur?","o":['Paraleldir; su miktarları hiç eşitlenmez','Kesişir; 5. günde su miktarları eşitlenir','Diktir; ikisinin de eğimi negatiftir','Çakışıktır; günlük harcamalar eşittir'],"a":0,"e":'A(t) = 9000 − 600t, B(t) = 6000 − 600t: eğimler eşit (−600), başlangıç değerleri farklı, yani doğrular paraleldir. Her gün aradaki fark 9000 − 6000 = 3000 L kalır; su miktarları eşitlenmez (B 10. günde, A 15. günde biter). "5. gün" farkın her gün 600 L kapandığını sanmaktır (3000/600); dik olmaları için eğimlerin çarpımı −1 olmalıydı; çakışık olmaları için başlangıç değerleri de eşit olmalıydı.'},
 {"s":"f(x) = ax + 6 azalan bir fonksiyondur ve grafiği koordinat eksenleriyle alanı 18 birim kare olan bir üçgen oluşturur. a kaçtır?","o":["−1","1","−2","−1/2"],"a":0,"e":"Kesişimler (0, 6) ve (−6/a, 0). Alan = 6 · |6/a| / 2 = 18/|a| = 18 → |a| = 1; azalan olduğu için a = −1 (x-kesişimi (6, 0)). a = 1 alanı sağlar ama artandır; −2 alan formülündeki 2'ye bölmeyi unutmaktır (36/|a| = 18); −1/2 ise oranı ters kurmaktır (alan 36 olur)."},
 {"open":True,"s":"İki internet paketi: A aylık 250 TL (sınırsız); B 90 TL + her GB için 16 TL. a) Her paketin ücretini kullanımın (x, GB) fonksiyonu olarak yaz; hangisi sabit, hangisi artan? b) İki paket kaç GB'ta eşit tutar? c) Ayda 6 GB ve 14 GB kullanan iki kişiye hangi paketi önerirsin? Gerekçelendir. d) B'nin GB ücreti 20 TL'ye çıkarsa (b)'deki sınır nasıl değişir?","ans":"a) A(x) = 250 sabit (a = 0); B(x) = 16x + 90 artan (a = 16 TL/GB). b) 16x + 90 = 250 → x = 10 GB (250 TL). c) 6 GB: B = 186 TL &lt; 250 → B; 14 GB: B = 314 TL &gt; 250 → A. 10 GB'tan az kullanana B, fazla kullanana A. d) 20x + 90 = 250 → x = 8 GB: B'nin doğrusu dikleşir, kesişim sola kayar; B daha kısa bir aralıkta (0–8 GB) avantajlı olur.","e":"İki model + sabit/artan ayrımı + eşitleme + kesişimin iki yanında karşılaştırma + eğim değişince sınırın kayması beklenir."},
 {"open":True,"s":"Bir öğrenci \"y = 2x + 3 ile y = −2x + 3 doğruları diktir, çünkü eğimleri zıt işaretli\" diyor. a) İddiayı eğimlerin çarpımıyla sına. b) Bu iki doğrunun ortak noktası nedir ve birbirleriyle nasıl bir ilişkileri vardır? c) y = 2x + 3'e dik olan ve aynı noktadan geçen doğrunun denklemini yaz.","ans":"a) 2 · (−2) = −4 ≠ −1: dik değiller. b) İkisi de y-eksenini (0, 3)'te keser; tek ortak noktaları (0, 3). Biri artan, biri azalan; y-eksenine göre birbirinin simetriğidir (x yerine −x). c) Dik eğim −1/2; (0, 3)'ten geçtiği için y = −x/2 + 3.","e":"Çarpım testi + ortak nokta (0, 3) + simetri/artan-azalan yorumu + −1/a ile doğru dik denklem beklenir."}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# ---------------- Simülasyon verileri ----------------
# Tarife karşılaştırıcı
TK=[
 {"t":"Mobil internet","u":"GB","xl":"Kullanım (GB)","yl":"Fatura (TL)","xmax":25,"x":10,"disc":False,"p":[{"n":"A","lab":"Sınırsız","b":400,"a":0},{"n":"B","lab":"Ekonomik","b":100,"a":25},{"n":"C","lab":"Orta","b":180,"a":12.5}]},
 {"t":"Bisiklet kiralama","u":"sa","xl":"Süre (sa)","yl":"Ücret (TL)","xmax":12,"x":3,"disc":False,"p":[{"n":"A","lab":"Açılış + saatlik","b":40,"a":15},{"n":"B","lab":"Yalnız saatlik","b":0,"a":25},{"n":"C","lab":"Günlük bilet","b":150,"a":0}]},
 {"t":"Spor salonu","u":"giriş","xl":"Aylık giriş sayısı","yl":"Ödeme (TL)","xmax":20,"x":6,"disc":True,"p":[{"n":"A","lab":"Giriş başına","b":0,"a":150},{"n":"B","lab":"Üyelik + indirimli giriş","b":800,"a":50},{"n":"C","lab":"Sınırsız","b":1500,"a":0}]}]
def env(p,xmax):
    br={Fr(0),Fr(xmax)}
    for i in range(3):
        for j in range(i+1,3):
            da=Fr(p[i]["a"])-Fr(p[j]["a"])
            if da:
                x=(Fr(p[j]["b"])-Fr(p[i]["b"]))/da
                if 0<x<xmax: br.add(x)
    br=sorted(br); segs=[]
    for u,v in zip(br,br[1:]):
        m=(u+v)/2; best=min(range(3),key=lambda i:Fr(p[i]["a"])*m+Fr(p[i]["b"]))
        if segs and segs[-1][2]==best: segs[-1][1]=v
        else: segs.append([u,v,best])
    return [(s[0],s[1],"ABC"[s[2]]) for s in segs]
assert env(TK[0]["p"],25)==[(0,Fr("6.4"),"B"),(Fr("6.4"),Fr("17.6"),"C"),(Fr("17.6"),25,"A")]
assert env(TK[1]["p"],12)==[(0,4,"B"),(4,Fr(22,3),"A"),(Fr(22,3),12,"C")]
assert env(TK[2]["p"],20)==[(0,8,"A"),(8,14,"B"),(14,20,"C")]

# Grafik okuma görevleri: s = [a, b, x0, x1, renk, etiket, kesikli]
GR=[
 {"c":"Körfez'deki otoyolda iki aracın hız-zaman grafiği: A: v = 10 + 2t, B: v = 30 − 2t (v: m/s, t: s).","q":"İki aracın hızları hangi anda eşittir?","o":["t = 5 s","t = 20 s","t = 10 s","Hiçbir anda"],"a":0,"e":"10 + 2t = 30 − 2t → t = 5 s; o anda ikisi de 20 m/s. 20, kesişimin dikey koordinatıdır (hız), zaman değil. A artan (hızlanıyor), B azalan (yavaşlıyor).","g":{"x0":0,"x1":10,"xl":"t (s)","yl":"v (m/s)","s":[[2,10,0,10,0,"A",0],[-2,30,0,10,1,"B",0]],"k":[5,20]}},
 {"c":"Aynı iki araç: A: v = 10 + 2t, B: v = 30 − 2t (v: m/s, t: s).","q":"t = 5 s anı için hangisi kesin olarak söylenebilir?","o":["İki araç bu anda yan yana gelir","Hızları eşittir; konumları bu grafikten okunamaz","A aracı bu anda durur","B aracı bu andan sonra geri gitmeye başlar"],"a":1,"e":"Hız-zaman grafiğinde kesişim, hızların eşit olduğu andır. Araçların nereden başladığı bilinmeden yan yana gelip gelmedikleri söylenemez. B'nin hızı 5 s'de 20 m/s'dir: durmuyor, geri de gitmiyor.","g":{"x0":0,"x1":10,"xl":"t (s)","yl":"v (m/s)","s":[[2,10,0,10,0,"A",0],[-2,30,0,10,1,"B",0]],"k":[5,20]}},
 {"c":"Bir otomobil kırmızı ışığı görünce fren yapıyor; hızı v(t) = 24 − 3t (v: m/s, t: s), durduktan sonra 0.","q":"Grafiğin t-eksenini kestiği nokta neyi gösterir?","o":["Aracın 8. saniyede durduğunu","Aracın 8 m/s sabit hızla gittiğini","Aracın fren boyunca 8 m yol aldığını","Aracın her saniye 8 m/s yavaşladığını"],"a":0,"e":"24 − 3t = 0 → t = 8 s: hız sıfır, araç durdu. Yavaşlama eğimden okunur: saniyede 3 m/s. Hız-zaman grafiğindeki bir nokta yolu göstermez.","g":{"x0":0,"x1":10,"xl":"t (s)","yl":"v (m/s)","s":[[-3,24,0,8,0,"v",0],[0,0,8,10,0,"",0]],"k":[8,0]}},
 {"c":"Kocaeli'de bir kış sabahı, saat 06.00'dan sonra sıcaklık T(t) = 1,5t − 2 (T: °C, t: 06.00'dan beri geçen saat).","q":"Sıcaklık saat kaçta 0 °C olur?","o":["07.20","06.45","08.00","09.00"],"a":0,"e":"1,5t − 2 = 0 → t = 4/3 sa = 1 sa 20 dk → 07.20. 06.45, 1,5'i 2'ye bölmektir; 08.00, eğimi 1 sanmaktır; 09.00 ise 2 ile 1,5'i çarpmaktır. Bu noktadan sonra sıcaklık sıfırın üstünde: artan doğrunun sıfırının sağı pozitif.","g":{"x0":0,"x1":8,"xl":"t (sa)","yl":"T (°C)","s":[[1.5,-2,0,8,0,"T",0]],"k":[1.3333333,0]}},
 {"c":"Celsius–Fahrenheit dönüşümü F = 1,8C + 32 (mavi) ve y = x doğrusu (kesikli).","q":"İki çizginin kesişim noktası hangisidir?","o":["(−40, −40)","(0, 32)","(−17,8; 0)","(100, 212)"],"a":0,"e":"1,8C + 32 = C → C = −40: iki ölçek aynı sayıyı gösterir. (0, 32) F doğrusunun y-kesişimi, (−17,8; 0) x-kesişimi, (100, 212) suyun kaynama noktası: hepsi F doğrusu üzerinde ama y = x üzerinde değil.","g":{"x0":-60,"x1":40,"xl":"C (°C)","yl":"F (°F)","s":[[1.8,32,-60,40,0,"F",0],[1,0,-60,40,2,"y = x",1]],"k":[-40,-40]}},
 {"c":"İki internet paketi: A aylık 300 TL sınırsız, B 120 TL + her GB için 15 TL.","q":"Ayda 15 GB kullanan biri için hangisi doğrudur?","o":["A paketi daha ucuzdur","B paketi daha ucuzdur","İki paket aynı tutar","Paketler hiçbir kullanımda eşit tutmaz"],"a":0,"e":"Kesişim: 120 + 15x = 300 → x = 12 GB. 15 GB, kesişimin sağında: eğimi büyük olan B üstte (B(15) = 345 TL), sabit A (300 TL) altta. 12 GB'tan az kullanana B, fazlasına A uygun.","g":{"x0":0,"x1":20,"xl":"GB","yl":"TL","s":[[0,300,0,20,0,"A",0],[15,120,0,20,1,"B",0]],"k":[12,300]}},
 {"c":"Deprem sonrası bir toplanma alanında iki su deposu: A(t) = 8000 − 500t, B(t) = 5000 − 250t (L, t: gün).","q":"Hangi depo önce biter?","o":["A, 16. günde","B, 20. günde","B, çünkü daha az suyla başlıyor","İkisi aynı gün biter"],"a":0,"e":"t-kesişimleri: A 8000/500 = 16. gün, B 5000/250 = 20. gün. A daha çok suyla başlasa da daha hızlı azalıyor; 12. günde iki depo eşitleniyor (2000 L) ve sonra A altta kalıyor.","g":{"x0":0,"x1":20,"xl":"gün","yl":"L","s":[[-500,8000,0,16,0,"A",0],[-250,5000,0,20,1,"B",0]],"k":[16,0]}},
 {"c":"Kartepe yamacında bir gün için yükseklik ile sıcaklık modeli: T(h) = 14 − 6,5h (T: °C, h: deniz seviyesinden yükseklik, km).","q":"Eğimin −6,5 olması ne anlatır?","o":["Her 1 km yükselişte sıcaklık 6,5 °C düşer","Dağın zirvesinde sıcaklık −6,5 °C'dir","Sıcaklık 6,5 km yükseklikte 0 °C olur","Her 6,5 km yükselişte sıcaklık 1 °C düşer"],"a":0,"e":"Eğim = ΔT/Δh: birimi °C/km. Negatif işaret azalmayı anlatır. 0 °C'ye ulaşılan yükseklik x-kesişimidir: 14/6,5 ≈ 2,15 km. Sıcaklık 6,5 km'de −28,25 °C olurdu.","g":{"x0":0,"x1":2.5,"xl":"h (km)","yl":"T (°C)","s":[[-6.5,14,0,2.5,0,"T",0]],"k":[2.1538461,0]}},
 {"c":"İzmit'te iki taksinin örnek tarifesi: U₁ = 30x + 40 ve U₂ = 30x + 55 (TL, x: km).","q":"Yol uzadıkça iki taksinin ücret farkı nasıl değişir?","o":["Hep 15 TL kalır","Her km'de biraz artar","Azalır ve bir noktada sıfır olur","Her km'de 30 TL artar"],"a":0,"e":"Eğimler eşit (30 TL/km): doğrular paraleldir. Aynı x'te fark hep 55 − 40 = 15 TL; doğrular hiç kesişmez, ücretler hiçbir yolda eşitlenmez.","g":{"x0":0,"x1":20,"xl":"km","yl":"TL","s":[[30,40,0,20,0,"U₁",0],[30,55,0,20,1,"U₂",0]],"k":[10,340]}},
 {"c":"Bir telefonun şarjı kullanımda doğrusal azalıyor: grafik (0, 80) ve (5, 30) noktalarından geçiyor (t: saat, Ş: %).","q":"Şarjı veren fonksiyon hangisidir?","o":["Ş(t) = 80 − 10t","Ş(t) = 80 − 5t","Ş(t) = 30 + 10t","Ş(t) = 10t + 80"],"a":0,"e":"b = Ş(0) = 80; a = (30 − 80)/(5 − 0) = −10. Azalan doğru: eğim negatif olmalı. 80 − 5t, eğimi bölmeden almaktır; 30 + 10t, başlangıcı ve işareti karıştırmaktır. t-kesişimi 8 sa: şarj 8 saatte biter.","g":{"x0":0,"x1":8,"xl":"t (sa)","yl":"Ş (%)","s":[[-10,80,0,8,0,"Ş",0]],"k":[5,30]}}]
for q in GR:
    assert 0<=q["a"]<4 and len(set(q["o"]))==4
    kx,ky=q["g"]["k"]; assert any(abs(s[0]*kx+s[1]-ky)<1e-5 and s[2]<=kx<=s[3] for s in q["g"]["s"]),q["c"]

SIM=r"""
/* --- yardımcılar --- */
document.head.insertAdjacentHTML('beforeend','<style>.svgwrap svg text{paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}</style>');
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b];}return a||1;}
function fmtN(v){if(v==null||!isFinite(v))return 'tanımsız';let r=Math.round(v*1000)/1000;if(Object.is(r,-0))r=0;return String(r).replace('.',',').replace('-','−');}
function fracS(n,d){if(d<0){n=-n;d=-d;}const g=gcd(n,d);n/=g;d/=g;return d===1?fmtN(n):(n<0?'−':'')+Math.abs(n)+'/'+d;}
function linS(aV,aAbs,bV,bAbs,nm){let s='';if(Math.abs(aV)>1e-12)s=(aV<0?'−':'')+(aAbs==='1'?'':(aAbs.indexOf('/')>=0?'('+aAbs+')':aAbs))+'x';
  if(Math.abs(bV)>1e-12||!s)s=s?s+(bV<0?' − ':' + ')+bAbs:(bV<0?'−':'')+bAbs;return (nm||'f')+'(x) = '+s;}
const linD=(a,b,nm)=>linS(a,fmtN(Math.abs(a)),b,fmtN(Math.abs(b)),nm);
const num=v=>parseFloat(String(v).replace(',','.'));
function nice(r,n){const c=[1,2,2.5,5];let p=Math.pow(10,Math.floor(Math.log10(r/n)));for(let k=0;k<30;k++){for(const m of c){if(r/(m*p)<=n+1e-9)return m*p;}p*=10;}return p;}
function rng(vals,n){let lo=Math.min(...vals),hi=Math.max(...vals);if(hi-lo<1e-9){lo-=1;hi+=1;}const s=nice(hi-lo,n||8);
  let L=Math.floor(lo/s+1e-9)*s,H=Math.ceil(hi/s-1e-9)*s;if(H-hi<0.2*s)H+=s;if(lo!==0&&lo-L<0.2*s)L-=s;return {lo:L,hi:H,s};}
function plot(svg,o){svg.innerHTML='';const W=o.W||400,H=o.H||330,L=44,R=12,B=34;
  const T=o.yl?26:12;const X=x=>L+(x-o.x0)/(o.x1-o.x0)*(W-L-R),Y=y=>H-B-(y-o.y0)/(o.y1-o.y0)*(H-T-B);
  const IX=px=>o.x0+(px-L)/(W-L-R)*(o.x1-o.x0),IY=py=>o.y0+(H-B-py)/(H-T-B)*(o.y1-o.y0);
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
  return {X,Y,IX,IY,g,svg,o,inX:x=>x>=o.x0-1e-9&&x<=o.x1+1e-9,inY:y=>y>=o.y0-1e-9&&y<=o.y1+1e-9};}
function dot(P,x,y,col,r,lab,dx,dy){if(!P.inX(x)||!P.inY(y))return;P.svg.appendChild(el('circle',{cx:P.X(x),cy:P.Y(y),r:r||6,fill:col,stroke:'#fff','stroke-width':2}));
  if(lab)P.svg.appendChild(el('text',{x:P.X(x)+(dx==null?9:dx),y:P.Y(y)+(dy==null?-8:dy),'text-anchor':dx<0?'end':'start','font-size':'13','font-weight':'700',fill:col,stroke:css('--bg'),'stroke-width':3,'paint-order':'stroke'},lab));}
function lineAB(P,a,b,at){const o=P.o;P.g.appendChild(el('line',Object.assign({x1:P.X(o.x0),y1:P.Y(a*o.x0+b),x2:P.X(o.x1),y2:P.Y(a*o.x1+b)},at)));}
function vLine(P,x,at){const o=P.o;P.g.appendChild(el('line',Object.assign({x1:P.X(x),y1:P.Y(o.y0),x2:P.X(x),y2:P.Y(o.y1)},at)));}
function path(P,pts,at){P.g.appendChild(el('path',Object.assign({d:pts.map((q,i)=>(i?'L':'M')+P.X(q[0]).toFixed(1)+' '+P.Y(q[1]).toFixed(1)).join(' '),fill:'none'},at)));}
/* kesirler (tam sayı pay/payda) */
function R(n,d){d=d==null?1:d;if(d<0){n=-n;d=-d;}const g=gcd(n,d);return {n:n/g,d:d/g};}
const Rv=r=>r.n/r.d,Rs=r=>fracS(r.n,r.d),Rabs=r=>R(Math.abs(r.n),r.d);
const Radd=(p,q)=>R(p.n*q.d+q.n*p.d,p.d*q.d),Rsub=(p,q)=>R(p.n*q.d-q.n*p.d,p.d*q.d),Rmul=(p,q)=>R(p.n*q.n,p.d*q.d),Rdiv=(p,q)=>R(p.n*q.d,p.d*q.n);
const Rh=v=>R(Math.round(v*2),2);
const lineR=(a,b)=>linS(Rv(a),Rs(Rabs(a)),Rv(b),Rs(Rabs(b)),'y').replace('y(x)','y');
const rhsR=(a,b)=>lineR(a,b).slice(4);
const ptS=(x,y)=>{const s=[x,y].map(Rs);return '('+s[0]+(s.some(t=>t.indexOf(',')>=0)?'; ':', ')+s[1]+')';};

/* --- Davranış gözlemcisi --- */
let DV={raf:null,px:null};
function dvDraw(){const a=+$('#dvA').value,b=+$('#dvB').value,x1=+$('#dvX1').value,x2=+$('#dvX2').value;
  $('#dvAo').value=fmtN(a);$('#dvBo').value=fmtN(b);$('#dvX1o').value=fmtN(x1);$('#dvX2o').value=fmtN(x2);
  const P=plot($('#dvSvg'),{x0:-6,x1:6,y0:-8,y1:8,sx:1,sy:1,lx:2,ly:2,xl:'x',yl:'y'});
  const ok=css('--ok'),bad=css('--bad'),nv=css('--navy2'),gd=css('--gold'),ink2=css('--ink2');
  const A2=Math.round(a*2),B2=Math.round(b*2),hasR=A2!==0,xr=hasR?-b/a:null;
  if($('#dvSign').checked){const segs=[];
    if(!hasR)segs.push([-6,6,Math.sign(b)]);
    else{const c=Math.max(-6,Math.min(6,xr));if(c>-6)segs.push([-6,c,Math.sign(a*((c-6)/2)+b)]);if(c<6)segs.push([c,6,Math.sign(a*((c+6)/2)+b)]);}
    segs.forEach(([u,v,s])=>{if(s!==0)P.g.appendChild(el('line',{x1:P.X(u),y1:P.Y(0),x2:P.X(v),y2:P.Y(0),stroke:s>0?ok:bad,'stroke-width':8,'stroke-opacity':.55}));});}
  if($('#dvTri').checked&&hasR&&B2!==0)P.g.appendChild(el('polygon',{points:[[0,0],[xr,0],[0,b]].map(q=>P.X(q[0])+','+P.Y(q[1])).join(' '),fill:gd,'fill-opacity':.25,stroke:gd,'stroke-width':1.5}));
  lineAB(P,a,b,{stroke:nv,'stroke-width':3.5});
  if(DV.px!==null){const pts=[];for(let x=-6;x<=DV.px+1e-9;x+=0.25)pts.push([x,a*x+b]);pts.push([DV.px,a*DV.px+b]);path(P,pts,{stroke:a>0?ok:a<0?bad:gd,'stroke-width':7,'stroke-opacity':.6,'stroke-linecap':'round'});}
  [[x1,'A',css('--navy')],[x2,'B',bad]].forEach(([x,n,c])=>{const y=a*x+b;P.g.appendChild(el('line',{x1:P.X(x),y1:P.Y(0),x2:P.X(x),y2:P.Y(y),stroke:ink2,'stroke-dasharray':'4 4','stroke-width':1.5}));dot(P,x,y,c,6,n,8,y>=0?-8:16);});
  dot(P,0,b,gd,7,'(0, '+fmtN(b)+')',8,b>=0?18:-10);
  if(hasR)dot(P,xr,0,ok,7,'('+fracS(-B2,A2)+', 0)',-8,-10);
  if(DV.px!==null)dot(P,DV.px,a*DV.px+b,css('--ink'),8,'',0,0);
  const cls=a>0?'<b style="color:var(--ok)">artan</b>':a<0?'<b style="color:var(--bad)">azalan</b>':'<b style="color:var(--gold)">sabit</b>';
  const f1=a*x1+b,f2=a*x2+b;
  let h='<b>'+linD(a,b)+'</b> → a = '+fmtN(a)+(a>0?' &gt; 0':a<0?' &lt; 0':' = 0')+': fonksiyon '+cls+'.<br>';
  if(x1===x2)h+='x₁ ile x₂ eşit: karşılaştırma için farklı iki x seç.<br>';
  else{const [p,q,fp,fq,np,nq]=x1<x2?[x1,x2,f1,f2,'x₁','x₂']:[x2,x1,f2,f1,'x₂','x₁'];
    h+=np+' = '+fmtN(p)+' &lt; '+nq+' = '+fmtN(q)+' ve f('+np+') = '+fmtN(fp)+(fp<fq?' &lt; ':fp>fq?' &gt; ':' = ')+'f('+nq+') = '+fmtN(fq)+'<br>Fark: f('+nq+') − f('+np+') = a · ('+nq+' − '+np+') = '+fmtN(a)+' · '+fmtN(q-p)+' = <b>'+fmtN(fq-fp)+'</b><br>';}
  h+='y-ekseni: <b>(0, '+fmtN(b)+')</b> &nbsp;·&nbsp; x-ekseni: ';
  if(hasR){h+='ax + b = 0 → x = −b/a = <b>'+fracS(-B2,A2)+'</b>';
    const left=a>0?'negatif':'pozitif',right=a>0?'pozitif':'negatif';h+='<br>İşaret: x &lt; '+fracS(-B2,A2)+' iken f(x) '+left+', x &gt; '+fracS(-B2,A2)+' iken '+right+'.';
    if($('#dvTri').checked&&B2!==0)h+='<br>Eksenlerle oluşan üçgen: dik kenarlar '+fmtN(Math.abs(b))+' ve '+fracS(Math.abs(B2),Math.abs(A2))+', alan b²/(2|a|) = <b>'+fracS(B2*B2,4*Math.abs(A2))+'</b> birim kare.';
    else if($('#dvTri').checked)h+='<br>Doğru orijinden geçiyor: eksenlerle üçgen oluşmuyor.';}
  else h+=B2===0?'doğru x-ekseninin kendisi: her nokta kesişim.':'kesmez (yatay doğru x-eksenine paralel).';
  if(DV.px!==null)h+='<br><b>Gezgin nokta</b> x = '+fmtN(DV.px)+': soldan sağa giderken '+(a>0?'hep yükseliyor':a<0?'hep alçalıyor':'hiç yükselip alçalmıyor')+'.';
  $('#dvOut').innerHTML=h;}
function dvRun(){if(DV.raf){cancelAnimationFrame(DV.raf);DV.raf=null;}
  if(!motionOn()){DV.px=6;dvDraw();return;}
  const t0=performance.now();const step=now=>{const k=Math.min(1,(now-t0)/3000);DV.px=-6+12*k;dvDraw();if(k<1)DV.raf=requestAnimationFrame(step);else DV.raf=null;};DV.raf=requestAnimationFrame(step);}
['#dvA','#dvB','#dvX1','#dvX2'].forEach(s=>$(s).addEventListener('input',dvDraw));['#dvSign','#dvTri'].forEach(s=>$(s).addEventListener('change',dvDraw));$('#dvRun').onclick=dvRun;

/* --- Paralel ve dik doğru kurucu --- */
function pdDraw(){const a1=+$('#pdA').value,b1=+$('#pdB').value,px=+$('#pdPx').value,py=+$('#pdPy').value,m=$('#pdMode').value,dis=$('#pdDis').checked;
  $('#pdAo').value=fmtN(a1);$('#pdBo').value=fmtN(b1);$('#pdPxo').value=fmtN(px);$('#pdPyo').value=fmtN(py);$('#pdA2o').value=fmtN(+$('#pdA2').value);
  $('#pdA2w').style.display=m==='s'?'':'none';
  const A1=Rh(a1),B1=R(b1),PX=R(px),PY=R(py);let A2=null,vert=false;
  if(m==='p')A2=A1;else if(m==='d'){if(A1.n===0)vert=true;else A2=Rdiv(R(-1),A1);}else A2=Rh(+$('#pdA2').value);
  const B2=vert?null:Rsub(PY,Rmul(A2,PX));
  const ys=dis?12:6,P=plot($('#pdSvg'),{H:404,x0:-6,x1:6,y0:-ys,y1:ys,sx:1,sy:dis?2:1,lx:2,ly:2,xl:'x',yl:'y'});
  const c1=css('--navy2'),c2=css('--gold'),ok=css('--ok'),or=css('--bad');
  lineAB(P,Rv(A1),Rv(B1),{stroke:c1,'stroke-width':3.5});
  if(vert)vLine(P,px,{stroke:c2,'stroke-width':3.5});else lineAB(P,Rv(A2),Rv(B2),{stroke:c2,'stroke-width':3.5});
  let I=null,rel;
  if(vert){I={x:PX,y:Radd(Rmul(A1,PX),B1)};rel='dik';}
  else if(A1.n===A2.n&&A1.d===A2.d){rel=(B1.n===B2.n&&B1.d===B2.d)?'cak':'par';}
  else{const x=Rdiv(Rsub(B2,B1),Rsub(A1,A2));I={x,y:Radd(Rmul(A1,x),B1)};const pr=Rmul(A1,A2);rel=(pr.n===-1&&pr.d===1)?'dik':'kes';}
  const a=Rv(A1);
  if(rel==='dik'&&I){const ix=Rv(I.x),iy=Rv(I.y);
    path(P,[[ix,iy],[ix+1,iy],[ix+1,iy+a]],{stroke:ok,'stroke-width':3});
    path(P,[[ix,iy],[ix,iy+1],[ix-a,iy+1]],{stroke:or,'stroke-width':3,'stroke-dasharray':'6 3'});
    P.g.appendChild(el('text',{x:P.X(ix+0.5),y:P.Y(iy)+(a>=0?15:-6),'text-anchor':'middle','font-size':'12','font-weight':'700',fill:ok},'1'));
    if(Math.abs(a)>1e-9)P.g.appendChild(el('text',{x:P.X(ix+1)+5,y:P.Y(iy+a/2)+4,'font-size':'12','font-weight':'700',fill:ok},'a₁ = '+fmtN(a)));
    P.g.appendChild(el('text',{x:P.X(ix)+(a>0?6:-6),y:P.Y(iy+0.5)+4,'text-anchor':a>0?'start':'end','font-size':'12','font-weight':'700',fill:or},'1'));
    if(Math.abs(a)>1e-9)P.g.appendChild(el('text',{x:P.X(ix-a/2),y:P.Y(iy+1)-6,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:or},'yatay '+fmtN(-a)));
    if(!vert){const n=Math.hypot(1,a),u=[0.55/n,0.55*a/n],v=[-0.55*a/n,0.55/n];
      P.g.appendChild(el('polygon',{points:[[ix,iy],[ix+u[0],iy+u[1]],[ix+u[0]+v[0],iy+u[1]+v[1]],[ix+v[0],iy+v[1]]].map(q=>P.X(q[0])+','+P.Y(q[1])).join(' '),fill:'none',stroke:css('--ink'),'stroke-width':1.5}));}}
  if(rel==='par'){const d=Rv(B2)-Rv(B1);[-3,3].forEach(x=>{P.g.appendChild(el('line',{x1:P.X(x),y1:P.Y(a*x+Rv(B1)),x2:P.X(x),y2:P.Y(a*x+Rv(B2)),stroke:ok,'stroke-width':2.5,'stroke-dasharray':'5 3'}));
      P.g.appendChild(el('text',{x:P.X(x)+5,y:P.Y(a*x+(Rv(B1)+Rv(B2))/2)+4,'font-size':'12','font-weight':'700',fill:ok},'fark '+fmtN(Math.abs(d))));});}
  dot(P,px,py,c2,7,'P',9,-9);if(I)dot(P,Rv(I.x),Rv(I.y),css('--ink'),5,'',0,0);
  let h='<b style="color:var(--navy2)">d₁:</b> '+lineR(A1,B1)+'<br><b style="color:var(--gold)">d₂:</b> '+(vert?'x = '+fmtN(px)+' (dikey doğru: fonksiyon değil, eğimi tanımsız)':lineR(A2,B2))+'<br>';
  if(vert)h+='a₁ = 0: d₁ yatay. Yataya dik olan doğru dikeydir; a₁ · a₂ kuralı burada kullanılamaz.';
  else{h+='a₁ · a₂ = '+Rs(A1)+' · '+(A2.d===1&&A2.n>=0?Rs(A2):'('+Rs(A2)+')')+' = <b>'+Rs(Rmul(A1,A2))+'</b> → ';
    h+=rel==='dik'?'<b style="color:var(--ok)">dik</b>':rel==='par'?'eğimler eşit, b\'ler farklı: <b>paralel</b>, hiç kesişmezler (dikey fark hep '+fmtN(Math.abs(Rv(B2)-Rv(B1)))+')':rel==='cak'?'eğimler ve b\'ler eşit: <b>çakışık</b> (P, d₁ üzerinde)':'ne paralel ne dik: tek noktada kesişen doğrular';}
  if(I)h+='<br>Kesişim: <b>'+ptS(I.x,I.y)+'</b>';
  if(m==='d'&&!vert)h+='<br>Basamak: d₁ için "1 sağa, '+fmtN(a)+' yukarı"; 90° dönünce "1 yukarı, '+fmtN(a)+' sola" → eğim 1/(−a₁) = '+Rs(A2)+'.';
  if(dis)h+='<br><span style="color:var(--bad)">Ölçek bozuk:</span> y-ekseninde birim yarıya indi; dik doğrular dik görünmüyor ama çarpım değişmedi.';
  $('#pdOut').innerHTML=h;}
['#pdA','#pdB','#pdPx','#pdPy','#pdA2'].forEach(s=>$(s).addEventListener('input',pdDraw));['#pdMode','#pdDis'].forEach(s=>$(s).addEventListener('change',pdDraw));

/* --- Kesişim bulucu --- */
let KB={p:{P1:[-3,-4],Q1:[4,3],P2:[0,5],Q2:[4,-3]},act:'P1',drag:false,plot:null};
const KBN=['P1','Q1','P2','Q2'],KBL={P1:'P₁',Q1:'Q₁',P2:'P₂',Q2:'Q₂'};
const KBT=[null,
 k=>k.kind==='tek'&&k.I.x.n===2&&k.I.x.d===1&&k.I.y.n===3&&k.I.y.d===1,
 k=>k.kind==='par',
 k=>k.kind==='cak',
 k=>k.L1.A*k.L2.A+k.L1.B*k.L2.B===0,
 k=>k.kind==='tek'&&k.I.x.n===0&&k.L1.B!==0&&k.L2.B!==0&&(k.L1.A/k.L1.B)*(k.L2.A/k.L2.B)<0,
 k=>k.kind==='tek'&&(k.I.x.d!==1||k.I.y.d!==1)];
const KBH=['','İpucu: (2, 3) iki doğrunun da üzerinde olmalı. Önce her doğrunun bir noktasını (2, 3)\'e koy, sonra öbür noktaları farklı yönlere çek.','İpucu: iki doğrunun Δy/Δx oranı aynı olmalı ama doğrular üst üste binmemeli. P₂\'yi P₁\'in 1 birim yukarısına, Q₂\'yi Q₁\'in 1 birim yukarısına koy.','İpucu: dört nokta da aynı doğru üzerinde olmalı; P₂ ve Q₂\'yi mavi doğrunun geçtiği ızgara noktalarına koy.','İpucu: eğimlerin çarpımı −1 olmalı. Mavi doğru "1 sağa 2 yukarı" ise sarı "2 sağa 1 aşağı" gitmeli. Yatay + dikey de olur.','İpucu: iki doğrunun x = 0\'daki değerleri eşit olmalı: P₁ ile P₂\'yi y-ekseninde aynı noktaya koy; eğimlerden biri pozitif, öbürü negatif olsun.','İpucu: eğimleri birbirine yakın seç; örneğin biri 1, öbürü 1/2 ya da 2/3 olsun.'];
function kbBtns(){KBN.forEach(n=>{$('#kb'+n).className=KB.act===n?'':'alt';});}
function kbLine(p,q){const A=q[1]-p[1],B=p[0]-q[0];return {A,B,C:A*p[0]+B*p[1]};}
const kbSl=L=>R(-L.A,L.B),kbIc=L=>R(L.C,L.B);
function kbEq(L){return L.B===0?'x = '+fracS(L.C,L.A):lineR(kbSl(L),kbIc(L));}
function kbDraw(){const P=plot($('#kbSvg'),{H:404,x0:-6,x1:6,y0:-6,y1:6,sx:1,sy:1,lx:2,ly:2,xl:'x',yl:'y'});KB.plot=P;
  const p=KB.p,L1=kbLine(p.P1,p.Q1),L2=kbLine(p.P2,p.Q2),c1=css('--navy2'),c2=css('--gold'),out=$('#kbOut');
  const deg1=L1.A===0&&L1.B===0,deg2=L2.A===0&&L2.B===0;let k=null;
  if(!deg1&&!deg2){const det=L1.A*L2.B-L2.A*L1.B;
    if(det!==0)k={kind:'tek',I:{x:R(L1.C*L2.B-L2.C*L1.B,det),y:R(L1.A*L2.C-L2.A*L1.C,det)}};
    else k={kind:(L1.A*L2.C-L2.A*L1.C===0&&L1.B*L2.C-L2.B*L1.C===0)?'cak':'par'};
    k.L1=L1;k.L2=L2;
    if(k.kind==='tek'&&L1.B!==0&&L2.B!==0){const a1=Rv(kbSl(L1)),b1=Rv(kbIc(L1)),a2=Rv(kbSl(L2)),b2=Rv(kbIc(L2)),x0=Rv(k.I.x),y0=Rv(k.I.y);
      [[6,a1>a2?c1:c2],[-6,a1>a2?c2:c1]].forEach(([xe,col])=>P.g.appendChild(el('polygon',{points:[[x0,y0],[xe,a1*xe+b1],[xe,a2*xe+b2]].map(q=>P.X(q[0])+','+P.Y(q[1])).join(' '),fill:col,'fill-opacity':.14})));}}
  const drawL=(L,col)=>{if(L.B===0)vLine(P,L.C/L.A,{stroke:col,'stroke-width':3.5});else lineAB(P,-L.A/L.B,L.C/L.B,{stroke:col,'stroke-width':3.5});};
  if(!deg1)drawL(L1,c1);if(!deg2)drawL(L2,c2);
  if(k&&k.kind==='tek')dot(P,Rv(k.I.x),Rv(k.I.y),css('--bad'),7,'K'+ptS(k.I.x,k.I.y),-9,-10);
  KBN.forEach(n=>dot(P,p[n][0],p[n][1],n[1]==='1'?c1:c2,KB.act===n?9:7,KBL[n],9,n[0]==='P'?16:-8));
  const ti=+$('#kbTask').value;let h='<div class="readout" style="display:block">';
  if(deg1||deg2){h+='Bir doğrunun iki noktası aynı yerde: tek noktadan sonsuz çok doğru geçer. Noktalardan birini taşı.</div>';out.innerHTML=h;return;}
  h+='<b style="color:var(--navy2)">d₁:</b> '+kbEq(L1)+(L1.B===0?' (dikey)':'')+'<br><b style="color:var(--gold)">d₂:</b> '+kbEq(L2)+(L2.B===0?' (dikey)':'')+'<br>';
  if(k.kind==='tek'){
    if(L1.B!==0&&L2.B!==0){const a1=kbSl(L1),b1=kbIc(L1),a2=kbSl(L2),b2=kbIc(L2);
      h+='<b>Eşitle:</b> '+rhsR(a1,b1)+' = '+rhsR(a2,b2)+' → '+(()=>{const c=Rsub(a1,a2);return c.d===1?(c.n===1?'':c.n===-1?'−':Rs(c)):'('+Rs(c)+')';})()+'x = '+Rs(Rsub(b2,b1))+' → x = '+Rs(k.I.x)+', y = '+Rs(k.I.y)+'<br>';
      const up=Rv(a1)>Rv(a2)?'d₁':'d₂',dn=up==='d₁'?'d₂':'d₁';h+='x &gt; '+Rs(k.I.x)+' için <b>'+up+'</b> üstte (eğimi büyük), x &lt; '+Rs(k.I.x)+' için <b>'+dn+'</b> üstte.<br>';}
    else h+='Dikey doğrunun x\'ini öbür denklemde yerine koy: y = '+Rs(k.I.y)+'.<br>';
    h+='<b>Tek çözüm:</b> kesişim noktası <b>'+ptS(k.I.x,k.I.y)+'</b>'+(Math.abs(Rv(k.I.x))>6||Math.abs(Rv(k.I.y))>6?' (pencerenin dışında)':'')+'.';}
  else if(k.kind==='par')h+='<b>Paralel:</b> eğimler eşit, doğrular hiç kesişmiyor. Eşitlersen x\'ler yok olur ve yanlış bir eşitlik (çelişki) kalır: sistemin <b>çözümü yok</b>.';
  else h+='<b>Çakışık:</b> iki denklem aynı doğruyu anlatıyor. Eşitlersen 0 = 0 kalır: <b>sonsuz çok çözüm</b>.';
  h+='</div>';
  if(ti){const ok=KBT[ti](k);h+='<div class="readout" style="display:block;background:var('+(ok?'--ok2':'--gold2')+')">'+(ok?'<b style="color:var(--ok)">✔ Görev tamamlandı!</b> Başka bir görev seç.':KBH[ti])+'</div>';}
  out.innerHTML=h;}
function kbPick(e,start){if(!KB.plot)return;const svg=$('#kbSvg'),pt=svg.createSVGPoint();pt.x=e.clientX;pt.y=e.clientY;const M=svg.getScreenCTM();if(!M)return;const q=pt.matrixTransform(M.inverse());
  const gx=Math.max(-6,Math.min(6,Math.round(KB.plot.IX(q.x)))),gy=Math.max(-6,Math.min(6,Math.round(KB.plot.IY(q.y))));
  if(start){let best=null,bd=1.6;KBN.forEach(n=>{const d=Math.hypot(gx-KB.p[n][0],gy-KB.p[n][1]);if(d<bd){bd=d;best=n;}});if(best)KB.act=best;}
  const cur=KB.p[KB.act];if(cur[0]===gx&&cur[1]===gy){kbBtns();return;}KB.p[KB.act]=[gx,gy];kbBtns();kbDraw();}
$('#kbSvg').style.touchAction='none';
$('#kbSvg').addEventListener('pointerdown',e=>{KB.drag=true;try{$('#kbSvg').setPointerCapture(e.pointerId);}catch(_){}kbPick(e,true);e.preventDefault();});
$('#kbSvg').addEventListener('pointermove',e=>{if(KB.drag)kbPick(e,false);});
['pointerup','pointercancel'].forEach(ev=>$('#kbSvg').addEventListener(ev,()=>{KB.drag=false;}));
KBN.forEach(n=>{$('#kb'+n).onclick=()=>{KB.act=n;kbBtns();kbDraw();};});
$('#kbTask').addEventListener('change',kbDraw);
function kbInit(){kbBtns();kbDraw();}

/* --- Tarife karşılaştırıcı --- */
const TK=__TK__;
const TKV=['--navy2','--gold','--bad'];
let TKS={p:null};
function tkLoad(){const s=TK[+$('#tkSc').value];TKS.p=s.p.map(q=>Object.assign({},q));
  $('#tkPk').innerHTML=s.p.map((q,i)=>'<div class="ctrl" style="margin:6px 0"><b style="color:var('+TKV[i]+');min-width:1.2em">'+q.n+'</b><span style="font-size:14px;min-width:9em">'+q.lab+'</span><label>sabit <input type="number" class="tkIn" data-i="'+i+'" data-k="b" value="'+q.b+'" min="0" step="10" style="width:86px"></label><label>+ <input type="number" class="tkIn" data-i="'+i+'" data-k="a" value="'+q.a+'" min="0" step="'+(s.disc?10:0.5)+'" style="width:76px"> TL/'+s.u+'</label></div>').join('');
  $$('.tkIn').forEach(inp=>inp.addEventListener('input',()=>{const v=num(inp.value);if(!isFinite(v)||v<0)return;TKS.p[+inp.dataset.i][inp.dataset.k]=v;tkDraw();}));
  const x=$('#tkX');x.max=s.xmax;x.step=s.disc?1:0.1;x.value=s.x;tkDraw();}
function tkEnv(p,xmax){const br=[0,xmax];for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){const da=p[i].a-p[j].a;if(Math.abs(da)>1e-12){const x=(p[j].b-p[i].b)/da;if(x>1e-9&&x<xmax-1e-9)br.push(x);}}
  br.sort((u,v)=>u-v);const segs=[];for(let k=0;k+1<br.length;k++){const u=br[k],v=br[k+1];if(v-u<1e-9)continue;const m=(u+v)/2;let best=0;p.forEach((q,i)=>{if(q.a*m+q.b<p[best].a*m+p[best].b-1e-9)best=i;});
    if(segs.length&&segs[segs.length-1].i===best)segs[segs.length-1].v=v;else segs.push({u,v,i:best});}return segs;}
function tkDraw(){const s=TK[+$('#tkSc').value],p=TKS.p,x=+$('#tkX').value,X1=s.xmax;$('#tkXo').value=fmtN(x)+' '+s.u;
  const vals=[0];p.forEach(q=>vals.push(q.b,q.a*X1+q.b));const RY=rng(vals,6),RX=rng([0,X1],6);
  const P=plot($('#tkSvg'),{H:300,x0:0,x1:RX.hi,y0:0,y1:RY.hi,sx:RX.s,sy:RY.s,xl:s.xl,yl:s.yl});
  const cols=TKV.map(css);
  p.forEach((q,i)=>P.g.appendChild(el('line',{x1:P.X(0),y1:P.Y(q.b),x2:P.X(X1),y2:P.Y(q.a*X1+q.b),stroke:cols[i],'stroke-width':2,'stroke-opacity':.75,'stroke-dasharray':s.disc?'5 4':'none'})));
  const segs=tkEnv(p,X1);
  segs.forEach(g=>{const q=p[g.i];P.g.appendChild(el('line',{x1:P.X(g.u),y1:P.Y(q.a*g.u+q.b),x2:P.X(g.v),y2:P.Y(q.a*g.v+q.b),stroke:cols[g.i],'stroke-width':7,'stroke-opacity':.45,'stroke-linecap':'round'}));
    if(s.disc)for(let n=Math.ceil(g.u);n<=Math.floor(g.v);n++)P.svg.appendChild(el('circle',{cx:P.X(n),cy:P.Y(q.a*n+q.b),r:3,fill:cols[g.i]}));});
  p.forEach((q,i)=>P.svg.appendChild(el('text',{x:P.X(X1)-4,y:P.Y(q.a*X1+q.b)+(i===1?14:-6),'text-anchor':'end','font-size':'13','font-weight':'700',fill:cols[i],stroke:css('--bg'),'stroke-width':3,'paint-order':'stroke'},q.n)));
  segs.slice(1).forEach(g=>{const q=p[g.i];dot(P,g.u,q.a*g.u+q.b,css('--ink'),5,fmtN(g.u),6,18);});
  P.g.appendChild(el('line',{x1:P.X(x),y1:P.Y(0),x2:P.X(x),y2:P.Y(RY.hi),stroke:css('--ink2'),'stroke-width':1.5,'stroke-dasharray':'4 4'}));
  const c=p.map(q=>q.a*x+q.b),mn=Math.min(...c);p.forEach((q,i)=>dot(P,x,c[i],cols[i],5,'',0,0));
  let h='<div class="readout" style="display:block"><b>'+fmtN(x)+' '+s.u+' için:</b> '+p.map((q,i)=>'<span style="color:var('+TKV[i]+')">'+q.n+'</span> '+fmtN(c[i])+' TL').join(' · ')+'<br>En ucuz: <b>'+p.filter((q,i)=>Math.abs(c[i]-mn)<1e-9).map(q=>q.n).join(' = ')+'</b>';
  h+='<br><b>Karar aralıkları:</b> '+segs.map((g,k)=>(segs.length>1&&k===segs.length-1?fmtN(g.u)+' '+s.u+' ve sonrası':fmtN(g.u)+'–'+fmtN(g.v)+' '+s.u)+': <b style="color:var('+TKV[g.i]+')">'+p[g.i].n+'</b>').join(' · ');
  if(s.disc)h+='<br><span style="font-size:15px">Giriş sayısı tam sayı: sınırda (örneğin '+fmtN(segs.length>1?segs[1].u:0)+' girişte) iki paket eşit tutabilir.</span>';
  h+='</div><div style="overflow-x:auto"><table><tr><th>Eşitlik</th><th>Denklem</th><th>Kesişim</th></tr>';
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){const A=p[i],B=p[j],da=A.a-B.a,eq=linD(A.a,A.b).slice(7)+' = '+linD(B.a,B.b).slice(7);
    let r;if(Math.abs(da)<1e-12)r=Math.abs(A.b-B.b)<1e-9?'çakışık':'paralel: hiç eşit değil';else{const xx=(B.b-A.b)/da;r=xx<0?'x = '+fmtN(xx)+' (anlamsız, x ≥ 0)':'x = '+fmtN(xx)+' → '+fmtN(A.a*xx+A.b)+' TL';}
    h+='<tr><td>'+A.n+' = '+B.n+'</td><td>'+eq+'</td><td>'+r+'</td></tr>';}
  $('#tkOut').innerHTML=h+'</table></div>';}
$('#tkSc').addEventListener('change',tkLoad);$('#tkX').addEventListener('input',tkDraw);

/* --- Grafik okuma görevleri --- */
const GR=__GR__;
let GS={i:0,s:0};
function grPlot(g,show){const vals=[0];g.s.forEach(q=>vals.push(q[0]*q[2]+q[1],q[0]*q[3]+q[1]));const RY=rng(vals,6),RX=rng([g.x0,g.x1],6);
  const P=plot($('#grSvg'),{W:400,H:270,x0:RX.lo,x1:RX.hi,y0:RY.lo,y1:RY.hi,sx:RX.s,sy:RY.s,xl:g.xl,yl:g.yl});
  const cols=[css('--navy2'),css('--gold'),css('--ink2')];
  g.s.forEach(q=>{P.g.appendChild(el('line',{x1:P.X(q[2]),y1:P.Y(q[0]*q[2]+q[1]),x2:P.X(q[3]),y2:P.Y(q[0]*q[3]+q[1]),stroke:cols[q[4]],'stroke-width':q[6]?2:3.5,'stroke-dasharray':q[6]?'7 5':'none'}));
    if(q[5])P.svg.appendChild(el('text',{x:P.X(q[3])-4,y:P.Y(q[0]*q[3]+q[1])-8,'text-anchor':'end','font-size':'13','font-weight':'700',fill:cols[q[4]],stroke:css('--bg'),'stroke-width':3,'paint-order':'stroke'},q[5]));});
  if(show){const [kx,ky]=g.k;P.g.appendChild(el('line',{x1:P.X(kx),y1:P.Y(RY.lo),x2:P.X(kx),y2:P.Y(ky),stroke:css('--bad'),'stroke-width':1.5,'stroke-dasharray':'4 4'}));
    P.g.appendChild(el('line',{x1:P.X(RX.lo),y1:P.Y(ky),x2:P.X(kx),y2:P.Y(ky),stroke:css('--bad'),'stroke-width':1.5,'stroke-dasharray':'4 4'}));
    dot(P,kx,ky,css('--bad'),7,'('+fmtN(Math.round(kx*100)/100)+'; '+fmtN(Math.round(ky*100)/100)+')',kx>(RX.lo+RX.hi)/2?-9:9,ky>(RY.lo+RY.hi)/2?20:-10);}}
function grDraw(){const box=$('#grBox');if(GS.i>=GR.length){box.innerHTML='<div class="readout">Puan: '+GS.s+' / '+GR.length+'</div><p>Okuma listesi: eğim = birim değişim (işareti yönü verir) · y-kesişimi = başlangıç · x-kesişimi = sıfıra ulaşma (durma, boşalma) · iki doğrunun kesişimi = iki niceliğin eşitliği · paralel = fark hep aynı.</p>';return;}
  const q=GR[GS.i];box.innerHTML='<div class="readout">'+(GS.i+1)+' / '+GR.length+' · Puan '+GS.s+'</div><div class="q"><div class="stem">'+q.c+'</div><div class="svgwrap"><svg id="grSvg" viewBox="0 0 400 270" role="img" aria-label="Görev grafiği"></svg></div><div class="stem">'+q.q+'</div><div class="opts">'+q.o.map((o,j)=>'<label><input type="radio" name="gr" value="'+j+'"> <span>'+o+'</span></label>').join('')+'</div><div class="ctrl"><button class="btn" id="grGo">Kontrol et</button></div><div class="fb" id="grFb"></div></div>';
  grPlot(q.g,false);
  $('#grGo').onclick=()=>{const v=box.querySelector('input:checked');if(!v)return;const ok=+v.value===q.a;if(ok)GS.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');$('#grGo').disabled=true;box.querySelectorAll('input').forEach(i=>i.disabled=true);
    grPlot(q.g,true);$('#grFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğrusu: <b>'+q.o[q.a]+'</b>. ')+q.e+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="grNext">Sonraki →</button>';$('#grNext').onclick=()=>{GS.i++;grDraw();};};}
$('#grReset').onclick=()=>{GS={i:0,s:0};grDraw();};
function stopAll(){if(DV.raf){cancelAnimationFrame(DV.raf);DV.raf=null;DV.px=6;dvDraw();}}
""".replace('__TK__',J(TK)).replace('__GR__',J(GR))

# ---------------- Sayısal doğrulamalar ----------------
f=lambda a,b:(lambda x:Fr(a)*x+Fr(b))
# Neden + merak sorusu (bisiklet kiralama)
A,B,C=f(15,40),f(25,0),f(0,150)
assert (Fr(40)/(25-15))==4 and A(4)==B(4)==100 and B(2)<A(2) and A(6)<B(6)
assert A(2)==70 and B(2)==50 and A(6)==130 and B(6)==150 and C(6)==150 and Fr(110,15)==Fr(22,3) and B(6)==C(6)
# 3.1
assert [f(-3,7)(x) for x in range(3)]==[7,4,1] and f(2,-5)(0)==-5
for a in (-3,0,2):
    for x1 in range(-3,3):
        for x2 in range(x1+1,4): assert f(a,5)(x2)-f(a,5)(x1)==a*(x2-x1)
# 3.2
g=f(-2,6); assert g(0)==6 and g(3)==0
assert [Fr(12-3*x,4) for x in (0,4)]==[3,0] and Fr(4*3,2)==6
v=f(-5,20); assert v(0)==20 and v(4)==0
for a,b in [(-2,6),(Fr(-3,4),3),(-1,6),(Fr(3,2),-3)]: assert abs(b)*abs(b/a)/2==Fr(b*b)/(2*abs(Fr(a)))
# 3.3
assert f(2,1)(2)==f(-1,7)(2)==5 and 2+5==7 and 2*2-5==-1 and f(2,1)(3)==7 and f(-1,7)(3)==4
assert all(2*x+1==Fr(4*x+2,2) for x in range(-3,4))
# 3.4
assert 2*Fr(-1,2)==-1 and 2*(-2)==-4 and 2*Fr(1,2)==1
assert 2-3*1==-1 and 2+Fr(1,3)==Fr(7,3) and 3*Fr(-1,3)==-1
# 3.5
F=lambda c:Fr(18,10)*c+32
assert F(-40)==-40 and F(0)==32 and abs(float(-32/Fr(18,10))+17.78)<0.01 and abs(float((350-32)/Fr(18,10))-176.67)<0.01 and F(4)==Fr("39.2") and F(100)==212
assert f(2,4)(0)==4 and f(2,4)(3)==10
# 3.6
k=3; assert 2*k-6==0 and k-1==2
k=1; assert k-1==0 and 2*k-6==-4
assert f(2,-1)(2)==f(-1,5)(2)==3 and (3-1)/Fr(2)==1
m=3; assert m-1==2 and 2*m==6
assert (Fr(1,2)-1)*2==-1
# Günlük yaşam 1
Ai,Bi,Ci=f(0,400),f(25,100),f(Fr(25,2),180)
assert Fr(80)/Fr(25,2)==Fr("6.4") and Bi(Fr("6.4"))==Ci(Fr("6.4"))==260 and (Fr(220)/Fr(25,2))==Fr("17.6") and Bi(12)==400
assert (Ai(10),Bi(10),Ci(10))==(400,350,305) and Bi(4)==200 and Bi(4)<Ci(4) and (Ci(20),Bi(20))==(430,600)
# 2 (mutfak) yukarıda
# 3 deprem
Ad,Bd=f(-600,9000),f(-300,6000)
assert Ad(15)==0 and Bd(20)==0 and Ad(10)==Bd(10)==3000 and Ad(9)>Bd(9) and Ad(11)<Bd(11)
# 4 bisiklet
d1,d2=f(18,0),f(24,-12)
assert d1(2)==d2(2)==36 and d2(Fr(1,2))==0 and d1(1)==18 and d2(1)==12 and 18*Fr(1,2)==9
# Çözümlü
g=f(-3,6); assert g(-1)==9 and g(4)==-6 and g(0)==6 and g(2)==0
assert f(2,-1)(2)==3==f(-1,5)(2) and f(2,-1)(3)==5 and f(-1,5)(3)==2
x=Fr(19,10); assert 3*x-4==Fr(17,10) and -x/3+Fr(7,3)==Fr(17,10) and Fr(51,10)/3==Fr(17,10) and 9*x-12==-x+7
G,M=f(50,0),f(30,4000); assert G(200)==M(200)==10000 and G(500)-M(500)==6000 and 20*700-4000==10000
assert (Fr(1,2)-1)*2==-1 and 2*2==4 and 2-1!=2
# Mini
a=Fr(1-7,3-1); assert a==-3 and 7-a==10 and 7-3==4 and 7+Fr(1,3)==Fr(22,3)
for x in range(-4,5): assert (x+3)**2-(x-3)**2==12*x
assert sum(range(-2,5))==7 and sum(range(-3,5))==4 and sum(range(-2,4))==3 and sum(range(-3,4))==0
# Test
assert 3*4-12==0
assert 4/2==2 and 2+1==3 and -2+5==3 and 4+1==5 and -2+1==-1
m=Fr(80)/Fr("0.4"); assert m==200 and 120+Fr("0.8")*m==200+Fr("0.4")*m and Fr(80)/Fr("0.8")==100 and round(80/1.2)==67 and Fr(200)/Fr("0.4")==500
vb=f(-2,8); assert vb(4)==0 and vb(0)==8 and Fr(0-8,4)==-2
assert Fr(0-6,3-0)==-2
assert 2*Fr(-1,2)==-1 and 2*(-2)==-4 and 2*Fr(1,2)==1
assert F(-40)==-40 and F(40)==104 and F(0)==32 and abs(float(-32/Fr(18,10))+17.78)<0.01
for mm,rel in [(Fr(5,2),'dik'),(-5,'par'),(Fr(-1,2),None),(7,None)]:
    sl=Fr(-3)/(mm-1)
    if rel=='dik': assert sl*Fr(1,2)==-1 and sl==-2 and Fr(6)/(mm-1)==4
    elif rel=='par': assert sl==Fr(1,2)
    else: assert sl*Fr(1,2)!=-1 and sl!=Fr(1,2)
assert Fr(-3,-(Fr(-1,2)-1))*Fr(1,2)==-1 and -(Fr(7)-1)/3*Fr(1,2)==-1
assert Ad(10)==3000 and Fr(3000,900)<4 and abs(float(Ad(Fr(10,3)))-7000)<1e-6
area=lambda a:Fr(6)*abs(Fr(6)/a)/2
assert area(-1)==18 and area(1)==18 and area(-2)==9 and area(Fr(-1,2))==36 and Fr(36)/2==18
# Açık uçlu
Bo=f(16,90); assert Bo(10)==250 and Bo(6)==186 and Bo(14)==314 and f(20,90)(8)==250
assert 2*(-2)==-4 and f(2,3)(0)==f(-2,3)(0)==3 and 2*Fr(-1,2)==-1
# Grafik okuma görevleri
assert f(2,10)(5)==f(-2,30)(5)==20 and f(-3,24)(8)==0 and f(Fr(3,2),-2)(Fr(4,3))==0 and Fr(4,3)*60==80
assert f(0,300)(12)==f(15,120)(12) and f(15,120)(15)==345 and f(-500,8000)(16)==0 and f(-250,5000)(20)==0 and f(-500,8000)(12)==f(-250,5000)(12)==2000
assert abs(14/6.5-2.1538461)<1e-6 and 14-Fr("6.5")*Fr("6.5")==Fr("-28.25") and f(-10,80)(5)==30 and f(-10,80)(8)==0
# Paralel/dik kurucu başlangıcı: d₁ y = 2x − 3, P(−2, 3), dik d₂ y = −x/2 + 2 → (2, 1)
assert 2*2-3==1 and Fr(-1,2)*2+2==1 and Fr(-1,2)*(-2)+2==3
# Simülasyon başlangıç değerleri (kesişim bulucu: d₁ y = x − 1, d₂ y = −2x + 5 → (2, 1))
assert (3-(-4))/(4-(-3))==1 and (-3-5)/(4-0)==-2 and 2-1==1 and -2*2+5==1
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
assert 'mutlak' not in (QUIZ+MINI).lower()
assert SEC.count('class="sim"')==5 and SEC.count('Bu simülasyon neyi gösteriyor?')==5 and SEC.count('class="hint"')==5
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4

OUT='mat-h06.html'
build({'TITLE':'Matematik 9 · Hafta 6 · Doğrusal Fonksiyonların Nitel Özellikleri','CRUMB':'Matematik · Ünite 2 Nicelikler ve Değişimler · Hafta 6','SUBTITLE':'Artan-azalan, eksen kesişimleri, iki doğrunun kesişimi, paralel ve dik doğrular','PALETTE':PALETTES['mat'],'FOOT':'Fen Lisesi 9 · Matematik · Ünite 2 · Hafta 6','KEY':'ah9-mat-h06','PACKAGE':'Matematik 9 · Ünite 2 · Hafta 6 · Doğrusal fonksiyonların nitel özellikleri','PAKET':'mat-h06','HAFTA':'6','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'dvDraw();pdDraw();kbInit();tkLoad();grDraw();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
