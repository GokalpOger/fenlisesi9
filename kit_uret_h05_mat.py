import json, os, re
from fractions import Fraction as Fr
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Doğrusal fonksiyon: sabit hızla değişen dünyanın dili</h1>
  <p class="lead">Taksimetre her kilometrede aynı tutarı ekler, ocaktaki su her dakika aşağı yukarı aynı derece ısınır, bisikletli sabit hızla giderken her dakika aynı yolu alır. Bu durumların hepsi tek bir kalıba uyar: <b>başlangıç değeri + her adımda sabit değişim</b>. Matematikte bu kalıbın adı <em>doğrusal fonksiyon</em>, kısa yazılışı f(x) = ax + b.</p>
  <div class="card">
    <p>Ünite 1'de sayıların kendisiyle uğraştık: üsler, kökler, aralıklar, kümeler, özdeşlikler. Ünite 2'de (Nicelikler ve Değişimler) sayılar artık <em>birbirine bağlı</em>: biri değişince öbürü de değişiyor. Bu bağı kuran şeyin adı <b>fonksiyon</b>. Bu hafta önce "fonksiyon nedir, ne değildir" sorusunu netleştireceğiz; sonra en sade ve en çok kullanılan fonksiyon türünü, doğrusal fonksiyonu, dört farklı dilde (sözel, tablo, grafik, cebir) okumayı ve bir dilden öbürüne çevirmeyi öğreneceğiz.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>İzmit'te bir taksiye biniyorsun. Taksimetre 8 km sonunda 280 TL, 12 km sonunda 400 TL gösteriyor. Peki taksiye bindiğin anda, daha hiç yol gitmeden ekranda ne yazıyordu? Hesap makinesine gerek yok: iki ölçüm arasındaki <em>değişim</em> her şeyi söylüyor. Cevap 4. sekmede; ama 3. sekmeyi bitirdiğinde kendin bulabileceksin.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Nicelikler ve Değişimler)</div>Bir ilişkinin fonksiyon olup olmadığına karar vermek (her girdiye tek çıktı; dikey doğru testi) · fonksiyonu kural ve tanım kümesiyle birlikte düşünmek · bir fonksiyonu sözel, tablo, grafik ve cebirsel temsillerle ifade etmek ve bunlar arasında geçiş yapmak · f(x) = ax + b'de a'yı birim değişim (değişim oranı), b'yi başlangıç değeri olarak bağlam içinde yorumlamak · iki noktası ya da tablosu bilinen doğrusal fonksiyonu yazmak · doğrusal olan ve olmayan ilişkileri tablodan, grafikten ve cebirsel biçimden ayırt etmek.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Ortaokuldan: koordinat düzlemi ve doğru orantı</b><p>Bir nokta sıralı ikiliyle yazılır: (x, y), önce yatay sonra dikey. y = kx biçimindeki doğru orantıda y/x oranı sabittir ve grafik başlangıç noktasından (0, 0) geçen bir doğrudur. 8. sınıfta eğimi "dikey değişim / yatay değişim" diye gördün. Bu hafta hepsi tek çatı altında toplanıyor.</p></div>
    <div class="card"><b>Aralık gösterimi (H2)</b><p>[0, 10] kapalı aralık, 0 ≤ x &lt; 10 ise [0, 10). Bu hafta bir fonksiyonun <em>tanım kümesini</em> yazarken aralıkları yeniden kullanacağız: "su 10,25 dakikada kaynıyor, model [0; 10,25] aralığında geçerli" gibi.</p></div>
    <div class="card"><b>Geçen haftadan: özdeşlik ve denklem</b><p>(x + 1)² = x² + 2x + 1 her x için doğrudur (özdeşlik); 2x + 3 = 7 yalnız x = 2 için (denklem). Fonksiyonlarda da aynı ayrım var: "f(x) = 3x + 2" bir kuraldır; "f(x) = 14" ise x'i soran bir denklemdir.</p></div>
    <div class="card"><b>Dersler arası köprü: Fizik H5 dinamometre</b><p>Bu hafta fizikte kuvveti dinamometreyle ölçüyorsun. Esneklik sınırı içinde yayın uzaması asılan kuvvetle doğru orantılıdır: kuvvet–uzama grafiği (0, 0)'dan geçen bir doğru, yani b = 0 olan doğrusal fonksiyon. Dinamometrenin sıfır ayarı kaymışsa grafik yukarı ya da aşağı kayar: b ≠ 0 olur.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 İlişki ve fonksiyon: her girdiye tek çıktı</h3>
  <p>Bir fonksiyonu bir <b>makine</b> gibi düşün: içine bir sayı (girdi) atarsın, makine bir kurala göre işler ve tek bir sayı (çıktı) verir. "Sayıyı 3'le çarp, 2 ekle" makinesine 4 atarsan 14 çıkar; ne zaman atarsan at hep 14 çıkar. Makine bazen 14, bazen 15 verseydi ona güvenemezdik: fonksiyon olmazdı.</p>
  <div class="box def"><div class="t">Tanım: fonksiyon</div>A ve B boş olmayan iki küme olsun. A'nın <b>her</b> elemanını B'nin <b>yalnız bir</b> elemanıyla eşleyen kurala A'dan B'ye bir <b>fonksiyon</b> denir ve f: A → B diye yazılır. A'ya <b>tanım kümesi</b>, B'ye <b>değer kümesi</b> denir. x'in eşlendiği eleman f(x) ile gösterilir ("f x" ya da "x'in f altındaki görüntüsü" diye okunur). Gerçekten kullanılan çıktıların kümesine <b>görüntü kümesi</b> denir; f(A) ile gösterilir ve B'nin alt kümesidir.</div>
  <p>Tanımdaki iki şartı ayrı ayrı oku. <b>1)</b> A'da eşlenmeden kalan eleman olmamalı. <b>2)</b> A'daki bir eleman iki farklı elemana gitmemeli. Buna karşılık B'de hiç eşlenmeyen eleman kalabilir; B'deki bir elemana birden çok eleman da gidebilir.</p>
  <table>
    <tr><th>İlişki</th><th>Fonksiyon mu?</th><th>Neden</th></tr>
    <tr><td>Sınıftaki her öğrenci → doğduğu ay</td><td>Evet</td><td>Her öğrencinin tek doğum ayı var. Aynı ayda doğan iki öğrenci olması sorun değil.</td></tr>
    <tr><td>Ay → o ayda doğan öğrenci</td><td>Hayır</td><td>Bir ayda iki öğrenci doğmuş olabilir (bir girdi, iki çıktı); hiç doğmamış da olabilir (eşlenmeyen girdi).</td></tr>
    <tr><td>{(1, 3), (2, 3), (3, 3)}</td><td>Evet</td><td>Her x tek y'ye gidiyor; hepsinin aynı y'ye gitmesi serbest (sabit fonksiyon).</td></tr>
    <tr><td>{(1, 3), (2, 5), (2, 7)}</td><td>Hayır</td><td>2 hem 5'e hem 7'ye gidiyor.</td></tr>
  </table>
  <p><b>Grafikte nasıl anlarız?</b> Bir grafiğin bir fonksiyona ait olması için her x'e en çok bir nokta düşmeli. Grafiği dikey bir çizgiyle soldan sağa tara: çizgi grafiği hiçbir yerde iki (ya da daha çok) noktada kesmiyorsa grafik bir fonksiyonundur. Buna <b>dikey doğru testi</b> denir.</p>
  <div class="sim">
    <h3>Dikey doğru testi: fonksiyon mu?</h3>
    <div class="hint">Listeden bir ilişki seç. x kaydırıcısıyla kesikli dikey çizgiyi gezdir: çizginin grafiği kestiği noktalar o x'e karşılık gelen y değerleridir. Tek nokta yeşil, iki ya da daha çok nokta kırmızı görünür. "Tara" düğmesi çizgiyi −6'dan 6'ya kendisi gezdirir ve sonucu yazar. Çemberde x = 4 ve x = 5'te ne oluyor? Dikey doğruda x = 2'de?</div>
    <div class="ctrl"><label>İlişki <select id="vtSel" style="font:inherit;padding:6px;border-radius:8px;max-width:300px"><option value="0">y = 0,5x + 1 (doğru)</option><option value="1">y = 0,25x² − 3 (parabol)</option><option value="2">y = 3 (yatay doğru)</option><option value="3">x² + y² = 16 (çember)</option><option value="4">x = 0,5y² − 3 (yan yatmış parabol)</option><option value="5">x = 2 (dikey doğru)</option></select></label></div>
    <div class="ctrl">
      <label>x <input type="range" id="vtX" min="-6" max="6" step="0.5" value="1"><output id="vtXo">1</output></label>
      <button id="vtScan">Tara</button>
    </div>
    <div class="svgwrap"><svg id="vtSvg" viewBox="0 0 400 330" role="img" aria-label="Dikey doğru testi grafiği"></svg></div>
    <div class="readout" id="vtOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>"Her girdiye tek çıktı" şartının grafikteki karşılığını. Çember ve yan yatmış parabolde aynı x'e iki y düşüyor: bunlar birer ilişki ama fonksiyon değil. Dikey doğruda tek bir x'e sonsuz çok y düşüyor: bir <em>doğru</em> olduğu hâlde fonksiyon değil. Yatay doğru ise (her x'e aynı y) gayet iyi bir fonksiyon. Çemberde |x| &gt; 4 için hiç nokta yok: o x'ler tanım kümesinin dışında kalır; bu, fonksiyonluğu bozmaz ama tanım kümesini daraltmamızı gerektirir.</div>

  <h3>3.2 Fonksiyon = kural + tanım kümesi</h3>
  <p>"f(x) = 2x + 1" yazmak bir fonksiyonun yalnızca yarısıdır; kuralın <em>hangi sayılara</em> uygulanacağını da söylemek gerekir. Aynı kural farklı tanım kümeleriyle farklı fonksiyonlar verir:</p>
  <table>
    <tr><th>Tanım kümesi</th><th>Görüntü kümesi</th><th>Grafik</th></tr>
    <tr><td>{0, 1, 2, 3}</td><td>{1, 3, 5, 7}</td><td>Dört ayrık nokta</td></tr>
    <tr><td>ℕ (doğal sayılar)</td><td>{1, 3, 5, 7, …} (tek doğal sayılar)</td><td>Bir doğru üzerinde, aralarında boşluk olan sonsuz nokta</td></tr>
    <tr><td>[0, 3] aralığı</td><td>[1, 7] aralığı</td><td>Uçları dolu bir doğru parçası</td></tr>
    <tr><td>ℝ (gerçek sayılar)</td><td>ℝ</td><td>İki yönde sonsuza uzanan bir doğru</td></tr>
  </table>
  <div class="box warn"><div class="t">Bağlam tanım kümesini belirler</div>Bir sinema salonunda n bilet satılınca hasılat H(n) = 150n TL olsun. n = 2,5 bilet ya da n = −3 bilet anlamsızdır: tanım kümesi doğal sayılardır (salonun kapasitesiyle de sınırlı). Grafik bu yüzden bir doğru değil, bir doğru <em>üzerinde dizilmiş noktalar</em> olur. Buna karşılık zaman, uzunluk, sıcaklık gibi sürekli büyüklüklerde tanım kümesi bir aralık olur ve grafik kesintisiz çizilir.</div>
  <div class="formula"><div class="m">f(x) = 3x − 2 için &nbsp; f(4) = 3 · 4 − 2 = 10 &nbsp;·&nbsp; f(−1) = −5 &nbsp;·&nbsp; f(a + 1) = 3a + 1</div><div class="why">f(…) yazınca parantezin içindeki <em>her şey</em> x'in yerine geçer. f(a + 1) = 3(a + 1) − 2: parantezi unutup 3a + 1 − 2 yazmak sık yapılan hatadır.</div></div>

  <h3>3.3 Aynı fonksiyonun dört dili</h3>
  <p>Bir su deposunda başlangıçta 5 L su var; açılan musluk depoya her dakika 3 L su ekliyor. Bu tek durumu dört ayrı biçimde anlatabiliriz:</p>
  <table>
    <tr><th>Temsil</th><th>Görünüşü</th><th>En kolay okunan bilgi</th></tr>
    <tr><td><b>Sözel</b></td><td>"Başta 5 L, her dakika 3 L daha."</td><td>Durumun anlamı, birimler</td></tr>
    <tr><td><b>Tablo</b></td><td>t (dk): 0, 1, 2, 3, 4 → V (L): 5, 8, 11, 14, 17</td><td>Belirli anlardaki değerler, değişimin düzeni</td></tr>
    <tr><td><b>Grafik</b></td><td>(0, 5)'ten başlayıp her 1 dk sağa gidişte 3 L yukarı çıkan doğru</td><td>Genel davranış, karşılaştırma</td></tr>
    <tr><td><b>Cebir</b></td><td>V(t) = 3t + 5</td><td>Her an için kesin hesap (ör. V(20) = 65)</td></tr>
  </table>
  <ol class="steps">
    <li><b>Tablodan cebire:</b> x'in eşit adımlarla arttığı bir tabloda y'nin farklarına bak. Farklar sabitse fonksiyon doğrusaldır; sabit fark (x adımı 1 ise) a'yı, x = 0'daki değer b'yi verir.<div class="why">x 0'dan 1'e, 1'den 2'ye… her adımda y aynı miktarda değişiyorsa, y = (başlangıç) + (adım sayısı) × (adımdaki değişim) yazılabilir: tam olarak b + a·x.</div></li>
    <li><b>Grafikten cebire:</b> grafiğin y-eksenini kestiği yerden b'yi oku; sonra x 1 birim artınca y'nin ne kadar değiştiğine bak: o a'dır. Grafik y-eksenini okunaklı bir yerde kesmiyorsa iki nokta yeter (3.5).</li>
    <li><b>Sözelden cebire:</b> "başlangıçta", "sabit", "giriş ücreti" gibi sözcükler b'yi; "her … başına", "dakikada", "kilometre başına" gibi sözcükler a'yı işaret eder.</li>
  </ol>
  <div class="sim">
    <h3>Temsil dönüştürücü: formül ↔ tablo ↔ grafik</h3>
    <div class="hint">Hangi temsille başlayacağını seç. <b>Formül:</b> a ve b'yi yaz; tablo, grafik ve sözel anlatım kendiliğinden kurulur. <b>Tablo:</b> x = 0, 1, 2, 3, 4 için y değerlerini yaz; farklar sabitse formül çıkar, değilse "doğrusal değil" uyarısı gelir. <b>Grafik:</b> P ve Q noktalarını sürükle ya da ızgarada bir yere dokun (önce hangi noktayı taşıyacağını seç); iki noktadan geçen fonksiyonun formülü ve tablosu yazılır. P ile Q'yu aynı dikey çizgiye getirince ne oluyor?</div>
    <div class="ctrl"><label>Başlangıç temsili <select id="tdMode" style="font:inherit;padding:6px;border-radius:8px"><option value="f">Formül (cebir)</option><option value="t">Tablo</option><option value="g">Grafik (iki nokta)</option></select></label></div>
    <div class="ctrl" id="tdF"><label>a <input type="number" id="tdA" value="2" step="0.5" style="width:80px"></label><label>b <input type="number" id="tdB" value="1" step="0.5" style="width:80px"></label></div>
    <div class="ctrl" id="tdT" style="display:none"><span style="font-size:14px">y değerleri (x = 0…4):</span><input type="number" class="tdY" value="3" style="width:62px"><input type="number" class="tdY" value="5" style="width:62px"><input type="number" class="tdY" value="7" style="width:62px"><input type="number" class="tdY" value="9" style="width:62px"><input type="number" class="tdY" value="12" style="width:62px"></div>
    <div class="ctrl" id="tdG" style="display:none"><button id="tdP">P'yi taşı</button><button id="tdQ" class="alt">Q'yu taşı</button><span style="font-size:14px;color:var(--ink2)">Noktalar tam sayılı ızgara noktalarına oturur.</span></div>
    <div class="svgwrap"><svg id="tdSvg" viewBox="0 0 400 330" role="img" aria-label="Fonksiyon grafiği"></svg></div>
    <div id="tdOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Dört temsilin aynı bilgiyi taşıdığını: tablodaki sabit fark, grafikteki yeşil basamağın yüksekliği ve formüldeki a aynı sayıdır; tablodaki x = 0 değeri, grafiğin y-eksenini kestiği nokta ve formüldeki b de aynı sayıdır. Tablo modunda son değeri 12 yerine 11 yapınca "doğrusal değil" uyarısının kalktığını görürsün: tek bir bozuk fark bile doğrusallığı bozar. Grafik modunda iki nokta aynı dikey çizgide olursa formül yazılamaz: o doğru bir fonksiyonun grafiği değildir.</div>

  <h3>3.4 Doğrusal fonksiyon: f(x) = ax + b</h3>
  <p>a ve b gerçek sayılar olmak üzere f(x) = ax + b biçimindeki fonksiyonlara <b>doğrusal fonksiyon</b> denir. Tanım kümesi ℝ (ya da bir aralık) olduğunda grafiği bir doğrudur; adı da buradan gelir.</p>
  <div class="grid2">
    <div class="card"><b>a: birim değişim (değişim oranı)</b><p>x 1 artınca f(x) tam a kadar değişir: f(x + 1) − f(x) = a(x + 1) + b − (ax + b) = a. Daha genel olarak, iki farklı x için<br><b>a = (f(x₂) − f(x₁)) / (x₂ − x₁)</b>.<br>Grafikte bu oran doğrunun <b>eğimidir</b>. a'nın birimi "y'nin birimi / x'in birimi"dir: TL/km, °C/dk, L/dk, km/sa…</p></div>
    <div class="card"><b>b: başlangıç değeri</b><p>f(0) = a · 0 + b = b. Yani b, x = 0 iken fonksiyonun değeridir: taksimetrenin açılış ücreti, deponun ilk su miktarı, suyun ilk sıcaklığı. Grafikte doğru y-eksenini <b>(0, b)</b> noktasında keser. b'nin birimi y'nin birimiyle aynıdır.</p></div>
  </div>
  <div class="formula"><div class="m">f(x) = 3x + 5 &nbsp;→&nbsp; a = 3, b = 5 &nbsp;·&nbsp; g(x) = 7 − 2x &nbsp;→&nbsp; a = −2, b = 7 &nbsp;·&nbsp; h(x) = <span class="frac"><span>x</span><span>4</span></span> &nbsp;→&nbsp; a = <span class="frac"><span>1</span><span>4</span></span>, b = 0</div><div class="why">Terimlerin sırası önemli değil: a, x'in katsayısıdır (işaretiyle birlikte), b sabit terimdir. g'de a = −2: x 1 artınca g(x) 2 azalır.</div></div>
  <div class="box def"><div class="t">İki özel durum</div><b>b = 0:</b> f(x) = ax. Bu, ortaokuldaki <b>doğru orantıdır</b>: f(x)/x oranı sabit (a) ve grafik (0, 0)'dan geçer. Yani doğru orantı, doğrusal fonksiyonun özel bir hâlidir; ama her doğrusal fonksiyon doğru orantı değildir. f(x) = 3x + 5'te f(2) = 11, f(4) = 17: x iki katına çıktı, f(x) iki katına çıkmadı.<br><b>a = 0:</b> f(x) = b. x ne olursa olsun çıktı aynıdır: <b>sabit fonksiyon</b>. Grafiği yatay bir doğrudur ve o da doğrusal fonksiyonlar ailesindendir.</div>
  <div class="box warn"><div class="t">Tuzak: oranı ters kurmak</div>a = Δy / Δx'tir, Δx / Δy değil. (1, 4) ve (4, 13) noktalarında Δy = 9, Δx = 3 → a = 3. 3/9 = 1/3 yazmak oranı ters kurmaktır; 9 yazmak ise x'in 3 birim arttığını unutmaktır. Birim kontrolü yanılmaz: a'nın birimi TL/km ise "TL bölü km" demektir; payda x'in birimidir.</div>

  <h3>3.5 İki noktası bilinen doğrusal fonksiyon</h3>
  <p>Bir doğruyu iki noktası belirler; bir doğrusal fonksiyonu da iki değeri belirler. f(2) = 5 ve f(6) = 17 ise:</p>
  <ol class="steps">
    <li><b>a'yı bul:</b> a = (17 − 5) / (6 − 2) = 12 / 4 = 3.<div class="why">x 4 birim artınca y 12 birim artmış; birim başına 3. Doğrusal fonksiyonda bu oran nereden ölçülürse ölçülsün aynıdır.</div></li>
    <li><b>b'yi bul:</b> f(2) = 3 · 2 + b = 5 → b = −1.<div class="why">Bilinen herhangi bir noktayı f(x) = 3x + b'ye koymak yeter. Kontrol için öbürünü kullan: f(6) = 18 − 1 = 17 ✓.</div></li>
    <li><b>Yaz ve yorumla:</b> f(x) = 3x − 1; başlangıç değeri f(0) = −1.</li>
  </ol>
  <p><b>Merak sorusunun cevabı da böyle bulunur:</b> taksimetre 8 km'de 280 TL, 12 km'de 400 TL ise a = 120 / 4 = 30 TL/km ve 280 = 30 · 8 + b → b = 40 TL. Taksiye binince ekranda 40 TL yazıyordu.</p>

  <h3>3.6 Doğrusal olanı ayırt etmek</h3>
  <div class="grid2">
    <div class="card"><b>Tabloda</b><p>x eşit adımlarla artıyorsa: y'nin farkları sabit mi? x adımları eşit değilse farklara değil <b>Δy/Δx oranlarına</b> bak. Oranlar hep aynıysa doğrusal.</p></div>
    <div class="card"><b>Grafikte</b><p>Noktalar tek bir doğru üzerinde mi? Eğri, kırık ya da basamaklı grafikler doğrusal değildir. Dikey doğru ise fonksiyon bile değildir.</p></div>
    <div class="card"><b>Cebirde</b><p>Sadeleştirince ax + b biçimine geliyor mu? x²'li, x'i paydada (2/x), kökte (√x) ya da üste (2ˣ) taşıyan ifadeler doğrusal değildir. Ama x/2 + 3, (6x − 4)/2, 4 − 3x doğrusaldır.</p></div>
    <div class="card"><b>Sözel olarak</b><p>"Her adımda sabit <em>miktar</em> eklenir" → doğrusal. "Her adımda sabit <em>oranda</em> artar (ikiye katlanır, %10 büyür)" → doğrusal değil, üstel (H1'deki bakteri bölünmesi).</p></div>
  </div>
  <table>
    <tr><th>x</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>Farklar</th><th>Karar</th></tr>
    <tr><td>3x + 2</td><td>2</td><td>5</td><td>8</td><td>11</td><td>14</td><td>3, 3, 3, 3</td><td>Doğrusal</td></tr>
    <tr><td>x²</td><td>0</td><td>1</td><td>4</td><td>9</td><td>16</td><td>1, 3, 5, 7</td><td>Değil (farklar büyüyor)</td></tr>
    <tr><td>2ˣ</td><td>1</td><td>2</td><td>4</td><td>8</td><td>16</td><td>1, 2, 4, 8</td><td>Değil (oran sabit, fark değil)</td></tr>
    <tr><td>(x + 1)² − x²</td><td>1</td><td>3</td><td>5</td><td>7</td><td>9</td><td>2, 2, 2, 2</td><td>Doğrusal! (H4: = 2x + 1)</td></tr>
  </table>
  <div class="box warn"><div class="t">Görünüş aldatabilir</div>(x + 1)² − x² ilk bakışta "kareli" görünür ama sadeleşince 2x + 1 olur: doğrusaldır. Tersine, (x² − 4)/(x − 2) çoğu x için x + 2'ye eşittir ama x = 2'de tanımsızdır: grafiği bir noktası eksik bir doğrudur. Karar vermeden önce sadeleştir; tanım kümesini de unutma.</div>

  <h3>3.7 Fen lisesi: kuralı kurmak ve çözmek</h3>
  <p><b>Katsayı koşulu.</b> f(x) = (m − 2)x² + (n + 1)x + m bir doğrusal fonksiyonsa x² teriminin katsayısı sıfır olmak zorundadır: m = 2. Geriye f(x) = (n + 1)x + 2 kalır; n ne olursa olsun bu doğrusaldır (n = −1 ise sabit fonksiyon).</p>
  <p><b>İçi dolu parantez.</b> f(2x + 1) = 6x + 5 veriliyorsa, parantezin içine yeni bir ad ver: u = 2x + 1 → x = (u − 1)/2. Yerine koy: f(u) = 6 · (u − 1)/2 + 5 = 3u + 2. Değişkenin adı önemli değil: f(x) = 3x + 2. Yalnızca tek bir değer gerekiyorsa daha kısa yol var: f(4) için 2x + 1 = 4 → x = 1,5 → f(4) = 6 · 1,5 + 5 = 14.</p>
  <div class="formula"><div class="m">f doğrusal ⇔ f(x + 1) − f(x) her x için aynı sayı (= a)</div><div class="why">Bu "sabit fark" özelliği tablodaki testin cebirsel hâlidir. f(x) = x² için f(x + 1) − f(x) = 2x + 1: x'e bağlı, sabit değil.</div></div>

  <h3>3.8 Sık karışan noktalar</h3>
  <div class="grid2">
    <div class="card"><b>"Bir doğru = bir fonksiyon" mu?</b><p>Hayır. Dikey doğru (x = 2) dikey doğru testini geçemez. Yatay doğru (y = 3) ise sabit fonksiyondur.</p></div>
    <div class="card"><b>f(2x) = 2f(x) mi?</b><p>Yalnız b = 0 iken. f(x) = 3x + 2 için f(4) = 14 ama 2f(2) = 16: b iki kez sayılmış.</p></div>
    <div class="card"><b>b her zaman "ilk tablodaki değer" mi?</b><p>Hayır, b = f(0)'dır. Tablo x = 1'den başlıyorsa f(1) = a + b'dir; b'yi bulmak için bir adım geri git.</p></div>
    <div class="card"><b>a negatifse?</b><p>x 1 artınca y |a| kadar azalır: V(t) = 370 − 6t'de depo her dakika 6 L kaybeder. a'nın işareti değişimin yönünü, büyüklüğü hızını anlatır.</p></div>
  </div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · İzmit'te taksimetre: açılış ücreti ve kilometre ücreti</h3>
    <p><b>Durum:</b> Bir taksi için örnek tarife: binince 40 TL açılış, sonra kilometre başına 30 TL. (Merak sorusundaki 8 km → 280 TL ve 12 km → 400 TL ölçümleri bu tarifeden.) Bir yolcu 8 km, bir başkası 15 km gidecek; bir öğrencinin cebinde 500 TL var.</p>
    <p><b>Kavramla bağ:</b> Ücret, yolun doğrusal fonksiyonudur: U(x) = 30x + 40. a = 30 TL/km birim değişim, b = 40 TL başlangıç değeri (x = 0). Tanım kümesi x ≥ 0, yani [0, ∞).</p>
    <p><b>Hesap:</b> U(8) = 240 + 40 = 280 TL; U(15) = 450 + 40 = 490 TL. 500 TL ile en çok: 30x + 40 = 500 → x = 460/30 ≈ 15,3 km. Tablo: x = 0, 1, 2, 3, 4 km → 40, 70, 100, 130, 160 TL; farklar hep 30.</p>
    <p><b>Sonuç:</b> 15 km'lik yolculuk 8 km'liğin iki katı kadar tutmaz: 490 &lt; 2 · 280 = 560. Çünkü 40 TL açılış ücreti bir kez ödenir; b ≠ 0 olduğu için ücret yolla doğru orantılı değildir. (Gerçek taksimetreler ücreti her 100 m gibi küçük basamaklarla artırır; grafik aslında ince bir merdivendir ve doğrusal model onun iyi bir yaklaşığıdır.)</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfak: ocaktaki su ne zaman kaynar?</h3>
    <p><b>Durum:</b> Bir tencerede 18 °C'lik su ocağa konuyor. Ocak sabit güçte; ölçümlere göre su her dakika yaklaşık 8 °C ısınıyor. Deniz seviyesinde su 100 °C'de kaynar.</p>
    <p><b>Kavramla bağ:</b> Kaynamaya kadar sıcaklık T(t) = 8t + 18 (°C, t dakika). b = 18 °C ilk sıcaklık, a = 8 °C/dk ısınma hızı.</p>
    <p><b>Hesap:</b> 8t + 18 = 100 → 8t = 82 → t = 10,25 dk (10 dk 15 s). 5. dakikada T(5) = 58 °C. Model 15. dakika için T(15) = 138 °C der; oysa kaynayan suyun sıcaklığı 100 °C'de kalır.</p>
    <p><b>Sonuç:</b> Bu model yalnızca [0; 10,25] aralığında geçerli: <b>tanım kümesi</b> bağlamdan gelir. Tüm süreç tek bir doğrusal fonksiyon değildir; önce eğik, sonra yatay iki parçadan oluşur. Bir formülün nerede geçerli olduğunu söylemek, formülün kendisi kadar önemlidir.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deprem: istasyon merkez üssüne ne kadar uzak?</h3>
    <p><b>Durum:</b> Bir depremde iki tür dalga yayılır: hızlı P dalgası ve daha yavaş S dalgası. Kocaeli'deki bir istasyonun sismografı önce P'yi, Δt saniye sonra S'yi kaydediyor. Örnek değerler: P dalgası saniyede 6 km, S dalgası 3,5 km yol alıyor.</p>
    <p><b>Kavramla bağ:</b> Uzaklık d ise S'nin yolculuğu P'ninkinden Δt kadar uzun sürer: d/3,5 − d/6 = Δt. Sol taraf d · (1/3,5 − 1/6) = d · (2/7 − 1/6) = d · 5/42. Öyleyse d = (42/5) · Δt = 8,4 · Δt.</p>
    <p><b>Hesap:</b> d(Δt) = 8,4Δt (km). Δt = 5 s → d = 42 km; Δt = 1, 2, 3, 4 s → 8,4; 16,8; 25,2; 33,6 km: farklar hep 8,4. Her saniyelik fark yaklaşık 8,4 km uzaklık demek.</p>
    <p><b>Sonuç:</b> b = 0: Δt = 0 iken uzaklık 0'dır (istasyon merkez üssünün üstünde). Bu bir doğru orantı, yani b = 0 olan doğrusal fonksiyon. Tek istasyon yalnızca uzaklığı verir, yönü vermez; en az üç istasyonun uzaklık çemberleri kesiştirilerek merkez üssü bulunur. (Gerçek dalga hızları kayaç türüne ve derinliğe göre değişir.)</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Bisiklet: sahil yolunda konum ve mola</h3>
    <p><b>Durum:</b> Kocaeli sahil yolunda bir bisikletli, başlangıç noktasından 3 km ileride bulunan bir parktan yola çıkıp aynı yönde 20 km/sa sabit hızla ilerliyor. 1,5 saat sonra 15 dakika mola veriyor.</p>
    <p><b>Kavramla bağ:</b> Moladan önce başlangıç noktasına uzaklık d(t) = 20t + 3 (km, t saat): a = 20 km/sa hız, b = 3 km başlangıç konumu. Ölçümler düzensiz aralıklarla alınsa bile (t = 0; 0,5; 2 sa → 3, 13, 43 km) Δd/Δt hep 20'dir.</p>
    <p><b>Hesap:</b> d(1,5) = 30 + 3 = 33 km. Mola süresince konum 33 km'de sabit kalır (yatay parça). Moladan sonra aynı hızla devam ederse t ≥ 1,75 için d(t) = 33 + 20(t − 1,75) = 20t − 2. Kontrol: d(2) = 38 km.</p>
    <p><b>Sonuç:</b> Tüm gezi tek bir doğrusal fonksiyon değil, üç doğrusal parçadan oluşuyor; mola sonrası parçanın formülünde b = −2 çıkıyor. Bu −2'nin "başlangıç konumu" olarak bir anlamı yok: formül yalnız t ≥ 1,75 için geçerli, b ise t = 0'daki değerdir. b'yi yorumlamadan önce x = 0'ın tanım kümesinde olup olmadığına bak.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Parametre kaydırıcı: hedef doğruyu yakala</h3>
    <div class="hint">a ve b kaydırıcılarıyla mavi doğruyu yönet. Önce yalnız b'yi değiştir, sonra yalnız a'yı: doğru nasıl hareket ediyor? Yeşil basamak, x 0'dan 1'e giderken y'nin ne kadar değiştiğini (a'yı) gösterir; sarı nokta (0, b)'dir. Üstteki hedef başka bir temsille verilmiş (tablo, iki nokta, sözel); onu formüle çevirip kaydırıcılarla yakala. Takılırsan "Hedefi grafikte göster" düğmesine bas. "İz bırak" açıkken önceki denemelerin silik izleri kalır.</div>
    <div class="readout" id="pkGoal" style="display:block"></div>
    <div class="ctrl">
      <label>a <input type="range" id="pkA" min="-4" max="4" step="0.5" value="1"><output id="pkAo">1</output></label>
      <label>b <input type="range" id="pkB" min="-6" max="6" step="0.5" value="0"><output id="pkBo">0</output></label>
    </div>
    <div class="ctrl"><label><input type="checkbox" id="pkTrail"> İz bırak</label><button id="pkShow" class="alt">Hedefi grafikte göster</button><button id="pkNew">Yeni hedef</button></div>
    <div class="svgwrap"><svg id="pkSvg" viewBox="0 0 400 330" role="img" aria-label="f(x) = ax + b grafiği"></svg></div>
    <div class="readout" id="pkOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>a ile b'nin grafikte birbirinden bağımsız iki iş yaptığını. b'yi değiştirmek doğruyu dikliğini bozmadan yukarı-aşağı kaydırır; y-eksenini kestiği yer (0, b) olur. a'yı değiştirmek doğruyu (0, b) noktası çevresinde döndürür: a büyüdükçe dikleşir, a = 0 iken yatay olur, a negatifken soldan sağa inen bir doğru çizer. Hedefleri yakalarken her temsili önce "a = ?, b = ?" sorusuna çevirdin: temsiller arası geçişin özü budur.</div>
  <div class="sim">
    <h3>Doğrusal mı? Gerçek veri sınıflandırıcı</h3>
    <div class="hint">Her ekranda gerçek bir durumdan alınmış ölçümler var: tablo ve noktalar. Karar ver: bu veri doğrusal bir fonksiyona mı uyuyor? Cevabından sonra tabloya Δx, Δy ve Δy/Δx satırları eklenir, doğrusal olanlarda doğru ve formülü çizilir. Dikkat: bazı tablolarda x adımları eşit değil.</div>
    <div id="dmBox"></div>
    <div class="ctrl"><button id="dmReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>"Doğrusal mı?" sorusunun tek güvenilir testinin <b>değişim oranının sabitliği</b> olduğunu. Gözle bakmak yanıltabilir: serbest düşmede ilk iki nokta neredeyse bir doğruya uyar, bisiklet verisinde ise farklar eşit görünmediği hâlde (adımlar eşit olmadığı için) veri tam doğrusaldır. Bakteri verisinde sabit olan fark değil <em>oran</em> (her adımda ×2): bu üstel büyümedir. Şarj verisi başta doğrusala yakın, sonra yavaşlıyor: gerçek hayatta doğrusal modeller çoğu zaman yalnızca bir aralıkta geçerlidir.</div>
  <div class="sim">
    <h3>Bağlam çözücü: a ve b ne anlatıyor?</h3>
    <div class="hint">Her soruda gerçek bir durumdan doğrusal bir model var. a'nın, b'nin ya da bir fonksiyon değerinin bağlamdaki anlamını seç. Cevaptan sonra modelin grafiği birimleriyle çizilir; b noktası ve 1 birimlik değişim basamağı işaretlenir. Emin değilsen birimlere bak: a'nın birimi "y birimi / x birimi", b'nin birimi y'nin birimidir.</div>
    <div id="bcBox"></div>
    <div class="ctrl"><button id="bcReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Formüldeki her sayının bir hikâyesi olduğunu. Aynı f(x) = ax + b kalıbında a bazen TL/km, bazen L/dk, bazen km/dk olur; b bazen açılış ücreti, bazen deponun ilk hacmi, bazen sabit giderdir. Sayıyı birimiyle birlikte okumak, "30 mu 40 mı?" karışıklığını bitirir. Tanım kümesi sorusu da bir hatırlatma: parça sayısı gibi sayılarla ölçülen büyüklüklerde grafik doğru değil, noktalardır.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Parametre kaydırıcıda b'yi sabit tutup a'yı −4'ten 4'e götür. Doğrunun hiç değişmeyen noktası hangisi, neden? &nbsp; 2) Sınıflandırıcıda yanıldığın veri hangisiydi? Δy/Δx satırının hangi sütununda oran bozuluyor? &nbsp; 3) Bağlam çözücüdeki depo modelinde a negatif. Grafikte bu neye karşılık geliyor; aynı şeyi sözel olarak nasıl söylersin?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · f(x) = 3x − 2 için f(4), f(−1), f(0) değerlerini bul; f(x) = 13 ise x kaçtır?</h3>
    <ol class="steps"><li>f(4) = 3 · 4 − 2 = <b>10</b>; f(−1) = 3 · (−1) − 2 = <b>−5</b>; f(0) = <b>−2</b>.<div class="why">Negatif sayıyı parantezle koy: 3 · (−1) = −3. f(0) her zaman b'yi verir; hesap yapmadan okunur.</div></li><li>f(x) = 13 → 3x − 2 = 13 → 3x = 15 → <b>x = 5</b>.<div class="why">"f(4) kaç?" girdiden çıktıya gider; "f(x) = 13 ise x kaç?" çıktıdan girdiye gider ve bir denklem çözmeyi gerektirir. Kontrol: f(5) = 15 − 2 = 13 ✓.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Tablodan formüle: x = 0, 1, 2, 3 için y = 7, 10, 13, 16</h3>
    <ol class="steps"><li>Farklar: 10 − 7 = 3, 13 − 10 = 3, 16 − 13 = 3. Sabit → doğrusal, <b>a = 3</b>.<div class="why">x adımları 1 olduğu için fark doğrudan a'dır. Adım 2 olsaydı a = fark / 2 olurdu.</div></li><li>x = 0'daki değer: <b>b = 7</b>. Formül: <b>f(x) = 3x + 7</b>.<div class="why">b'yi tablodaki "ilk sayı" diye değil, x = 0'daki değer diye oku; burada ikisi aynı.</div></li><li>Tabloda olmayan bir değer: f(10) = 30 + 7 = <b>37</b>.<div class="why">Tabloyu 10'a kadar uzatmak yerine formülü kullan: cebirsel temsilin gücü budur.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · f doğrusal, f(2) = 5 ve f(6) = 17. f(x)'i ve f(10)'u bul</h3>
    <ol class="steps"><li>a = (17 − 5) / (6 − 2) = 12 / 4 = <b>3</b>.<div class="why">Pay y'lerin farkı, payda x'lerin farkı; iki fark aynı sırayla alınır (önce 6'nınki, sonra 2'ninki).</div></li><li>f(2) = 3 · 2 + b = 5 → <b>b = −1</b>. f(x) = <b>3x − 1</b>.<div class="why">Kontrol: f(6) = 18 − 1 = 17 ✓. Sık hata: b'yi 5 sanmak (f(2)'yi başlangıç değeri gibi okumak).</div></li><li>f(10) = 30 − 1 = <b>29</b>.<div class="why">Formülsüz yol: x, 6'dan 10'a 4 artıyor → y 4 · 3 = 12 artar: 17 + 12 = 29 ✓.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Körfez'de bir depo: 5. dakikada 340 L, 20. dakikada 250 L su var</h3>
    <p>Depo sabit hızla boşaltılıyor. Su miktarını zamanın fonksiyonu olarak yaz, a ve b'yi yorumla. Pompa depoda 100 L kalınca duruyor; ne zaman durur?</p>
    <ol class="steps"><li>a = (250 − 340) / (20 − 5) = −90 / 15 = <b>−6 L/dk</b>.<div class="why">a negatif: depo her dakika 6 L su kaybediyor. Birim "L bölü dk".</div></li><li>340 = −6 · 5 + b → b = 370. <b>V(t) = 370 − 6t</b>.<div class="why">b = V(0) = 370 L: boşaltma başladığında depodaki su. Kontrol: V(20) = 370 − 120 = 250 ✓.</div></li><li>370 − 6t = 100 → 6t = 270 → <b>t = 45 dk</b>.<div class="why">Modelin tanım kümesi [0, 45] olur: pompa durduktan sonra su miktarı 100 L'de sabit kalır, formül artık geçerli değildir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · f doğrusal ve f(2x + 1) = 6x + 5 ise f(x)'i ve f(4)'ü bul</h3>
    <ol class="steps"><li>u = 2x + 1 de: x = (u − 1)/2.<div class="why">Parantezin içindekine yeni bir ad vermek, "f neye uygulanıyor?" sorusunu açık hâle getirir.</div></li><li>f(u) = 6 · (u − 1)/2 + 5 = 3(u − 1) + 5 = 3u + 2. Yani <b>f(x) = 3x + 2</b>.<div class="why">Değişkenin adı (u ya da x) fonksiyonu değiştirmez. Sık hata: 6x + 5'te yalnız 6'yı 2'ye bölüp f(x) = 3x + 5 yazmak.</div></li><li>f(4) = 12 + 2 = <b>14</b>.<div class="why">Kısa yol kontrolü: 2x + 1 = 4 → x = 1,5 → 6 · 1,5 + 5 = 14 ✓. Doğrudan x = 4 koymak (6 · 4 + 5 = 29) f(9)'u verir, f(4)'ü değil.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · f(x) = (m − 2)x² + (n + 1)x + m doğrusal ve f(1) = 8 ise f(−1) kaçtır?</h3>
    <ol class="steps"><li>Doğrusal olması için x²'nin katsayısı 0: m − 2 = 0 → <b>m = 2</b>.<div class="why">ax + b biçiminde x² terimi yoktur; olsaydı tablodaki farklar sabit kalmazdı.</div></li><li>f(x) = (n + 1)x + 2. f(1) = n + 1 + 2 = 8 → <b>n = 5</b>, f(x) = 6x + 2.<div class="why">Sabit terim m'den geliyor: m = 2 bulunduğu için b = 2.</div></li><li>f(−1) = −6 + 2 = <b>−4</b>.<div class="why">Kontrol: f(1) = 6 + 2 = 8 ✓. f(1) − f(−1) = 12 = 2a: x 2 birim değişti, y 2a değişti.</div></li></ol></div>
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
    <div class="card"><b>Fonksiyon</b>Tanım kümesindeki her elemanı tek bir elemanla eşleyen kural: f: A → B. Grafikte dikey doğru testi. Fonksiyon = kural + tanım kümesi; aynı kural farklı tanım kümesinde farklı grafik (noktalar, parça, doğru) verir.</div>
    <div class="card"><b>Dört temsil</b>Sözel ("başta b, her birimde a") · tablo (sabit fark) · grafik (y-eksenini (0, b)'de kesen doğru) · cebir (f(x) = ax + b). Tablo → cebir: fark a, x = 0'daki değer b.</div>
    <div class="card"><b>a ve b'nin anlamı</b>a = Δy/Δx birim değişim, eğim; birimi y/x (TL/km, L/dk). b = f(0) başlangıç değeri; birimi y'nin birimi. b = 0 → doğru orantı; a = 0 → sabit fonksiyon.</div>
    <div class="card"><b>Doğrusal mı?</b>Eşit adımlarda eşit fark ya da her yerde aynı Δy/Δx. Önce sadeleştir: (x + 1)² − x² doğrusal. x², 1/x, √x, 2ˣ değil. Gerçek veride model çoğu zaman yalnızca bir aralıkta geçerli.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Eğimi ters kurmak ya da x farkına bölmeyi unutmak: (1, 4) ve (4, 13) için a = 9/3 = 3; "1/3" ya da "9" değil.</li>
    <li>b'yi tablodaki ilk değer sanmak: x = 1'de 7, x = 2'de 10 ise b = 7 değil, 7 − 3 = 4'tür (b = f(0)).</li>
    <li>Doğrusal fonksiyonu doğru orantı gibi kullanmak: f(x) = 3x + 2 için f(4) ≠ 2f(2); 15 km'lik taksi 8 km'liğin iki katı tutmaz.</li>
    <li>Aynı x'in iki farklı y ile eşlendiği ilişkiyi fonksiyon saymak; ya da tersine, farklı x'lerin aynı y'ye gittiği ilişkiyi (sabit fonksiyon gibi) fonksiyon saymamak.</li>
    <li>x adımları eşit olmayan tabloda yalnız y farklarına bakıp karar vermek: doğru test Δy/Δx oranıdır.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta doğrusal fonksiyonu tanıdın ve a ile b'yi okumayı öğrendin. Gelecek hafta (<b>H6 · Doğrusal fonksiyonların nitel özellikleri</b>) grafiğin "davranışını" inceleyeceğiz: a'nın işaretine göre fonksiyonun nasıl davrandığı, grafiğin eksenleri kestiği noktalar, iki doğrunun kesiştiği nokta ve bunun ne anlama geldiği ("hangi taksi tarifesi kaç km'den sonra daha ucuz?"), birbirine paralel ve dik doğrular. Hazırlık için: Parametre kaydırıcıda iki farklı hedef doğruyu aynı anda düşün; aynı x için ikisinin değerini karşılaştırmak, gelecek haftanın tarife karşılaştırıcısının ilk adımı.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# ---------------- Aralıklı tekrar ----------------
MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> (x − 4)(x + 4) − (x − 4)² ifadesinin en sade biçimi hangisidir?","o":["8x − 32","0","8x","−32"],"a":0,"e":"(x − 4)(x + 4) = x² − 16 ve (x − 4)² = x² − 8x + 16. Fark: x² − 16 − x² + 8x − 16 = 8x − 32. 0 sonucu (x − 4)²'yi x² − 16 sanmaktır; 8x, son terimi −16 almaktır; −32 orta terimi unutup (x − 4)² = x² + 16 yazmaktır. Sonuç ax + b biçiminde: a = 8, b = −32. Bu haftanın konusu!"},
 {"s":"<span class='tag'>2 hafta önce</span> Gerçek sayılarda −2/3 sayısının çarpma işlemine göre tersi hangisidir?","o":["−3/2","2/3","3/2","1"],"a":0,"e":"Çarpmaya göre ters, çarpınca etkisiz eleman 1'i veren sayıdır: (−2/3) · (−3/2) = 1. 2/3 toplamaya göre terstir (−2/3 + 2/3 = 0); 3/2 işareti unutmaktır ((−2/3) · (3/2) = −1); 1 ise etkisiz elemanın kendisidir, ters değil."},
 {"s":"<span class='tag'>4 hafta önce</span> 2<sup>−3</sup> · 4<sup>2</sup> işleminin sonucu kaçtır?","o":["2","−128","128","1/2"],"a":0,"e":"2⁻³ = 1/2³ = 1/8 ve 4² = 16; çarpım 16/8 = 2. Ya da 4² = 2⁴ → 2⁻³ · 2⁴ = 2¹ = 2. −128, negatif üssü negatif sayı sanmaktır (−8 · 16); 128, eksiyi yok saymaktır (8 · 16); 1/2 ise 4²'yi 2² sanmaktır (2⁻³ · 2² = 2⁻¹)."}]

# ---------------- Test ----------------
QUIZ_L=[
 {"s":"f(x) = 2x − 5 fonksiyonu için f(3) kaçtır?","o":["1","11","−1","6"],"a":0,"e":"f(3) = 2 · 3 − 5 = 6 − 5 = 1. 11, −5'i +5 almaktır; −1, çıkarmayı ters yapmaktır (5 − 6); 6 ise b'yi unutup yalnız 2 · 3 hesaplamaktır."},
 {"s":"Aşağıdakilerden hangisi doğrusal bir fonksiyondur?","o":["f(x) = 4 − 3x","f(x) = 3x² + 1","f(x) = 3/x + 1","f(x) = 3<sup>x</sup> + 1"],"a":0,"e":"4 − 3x = −3x + 4: a = −3, b = 4. Terimlerin sırası ve a'nın negatif olması doğrusallığı bozmaz. x² (kare), 3/x (x paydada) ve 3ˣ (x üste) içeren ifadeler ax + b biçimine getirilemez."},
 {"s":"Doğrusal bir f fonksiyonu için x = 0, 1, 2, 3 iken f(x) = 5, 8, 11, 14'tür. f(x) hangisidir?","o":["f(x) = 3x + 5","f(x) = 5x + 3","f(x) = x + 5","f(x) = 3x + 8"],"a":0,"e":"Farklar 3, 3, 3 → a = 3; x = 0 iken f(0) = 5 → b = 5. 5x + 3, a ile b'yi karıştırmaktır; x + 5, x'in adımını (1) a sanmaktır; 3x + 8 ise b'yi x = 1'deki değerden okumaktır (b = f(0) olmalı)."},
 {"s":"Aşağıdaki ilişkilerden hangisi x'ten y'ye bir fonksiyon <b>değildir</b>?","o":["{(1, 3), (2, 5), (2, 7)}","{(1, 3), (2, 3), (3, 3)}","{(0, 1), (1, 2), (2, 3)}","{(−1, 4), (1, 4), (3, 0)}"],"a":0,"e":"İlkinde x = 2 hem 5 hem 7 ile eşlenmiş: bir girdiye iki çıktı. İkincisinde tüm x'ler aynı y'ye gidiyor (sabit fonksiyon) ve dördüncüsünde −1 ile 1 aynı y'ye gidiyor: farklı girdilerin aynı çıktıyı vermesi serbesttir."},
 {"s":"f(x) = 3x − 1 kuralı A = {−1, 0, 1, 2} kümesinde tanımlanıyor. f'nin görüntü kümesi hangisidir?","o":['{−4, −1, 2, 5}','[−4, 5]','{−1, 0, 1, 2}','{−4, 5}'],"a":0,"e":'f(−1) = −4, f(0) = −1, f(1) = 2, f(2) = 5: görüntü kümesi {−4, −1, 2, 5}; grafik dört ayrık noktadır. [−4, 5] tanım kümesini [−1, 2] aralığı sanmaktır; {−1, 0, 1, 2} tanım kümesinin kendisidir; {−4, 5} yalnız uçlardaki görüntülerdir.'},
 {"tag":"bağlam","s":"İzmit'te bir taksi için örnek tarife U(x) = 28x + 45 ile veriliyor (U: ücret, TL; x: yol, km). Bu modelde 45 sayısı neyi gösterir?","o":["Yol gidilmeden ödenen açılış ücretini","Kilometre başına ödenen ücreti","45 km'lik bir yolculukta ödenen toplam ücreti","Bir yolculukta ödenebilecek en düşük km ücretini"],"a":0,"e":"45 = U(0): x = 0 km iken ödenen tutar, yani açılış ücreti (b). Kilometre başına ücret a = 28 TL/km'dir. 45 km'lik yolculuğun ücreti U(45) = 28 · 45 + 45 = 1305 TL olurdu; 45 bir uzaklık değil, TL cinsinden bir tutardır."},
 {"tag":"bağlam","s":"Şarjı %15 olan bir telefon hızlı şarjda her dakika %1,4 doluyor (bu aralıkta doluşu doğrusal kabul et). Telefonun şarjı kaç dakikada %85'e ulaşır?","o":["50","≈ 61","≈ 71","98"],"a":0,"e":"Ş(t) = 1,4t + 15 = 85 → 1,4t = 70 → t = 50 dk. ≈ 61, başlangıçtaki %15'i unutmaktır (85/1,4); ≈ 71, %100'e göre hesaplamaktır (100/1,4); 98 ise bölmek yerine çarpmaktır (70 · 1,4)."},
 {"s":"Aşağıdaki tablolardan hangisi doğrusal bir fonksiyona aittir?","o":["x: 0, 1, 2, 3 → y: 2, 5, 8, 11","x: 0, 1, 2, 3 → y: 1, 2, 4, 8","x: 0, 1, 2, 3 → y: 0, 1, 4, 9","x: 0, 1, 3, 4 → y: 1, 3, 5, 7"],"a":0,"e":"İlkinde her adımda y 3 artıyor: y = 3x + 2. İkincide farklar 1, 2, 4 (oran sabit: üstel); üçüncüde 1, 3, 5 (kare). Sonuncuda y farkları hep 2 ama x adımları 1, 2, 1: Δy/Δx = 2, 1, 2 sabit değil. Eşit olmayan adımlarda farklara değil orana bakılır."},
 {"s":"Doğrusal bir f fonksiyonu için f(0) = −3 ve f(2) = 5'tir. f(5) kaçtır?","o":["17","12,5","20","23"],"a":0,"e":"b = f(0) = −3; a = (5 − (−3))/2 = 4 → f(x) = 4x − 3, f(5) = 17. 12,5, f'yi doğru orantı sanıp 5 · (5/2) hesaplamaktır; 20, b'yi unutmaktır (4 · 5); 23 ise b'nin işaretini yanlış almaktır (4 · 5 + 3)."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bir depremde P dalgaları saniyede yaklaşık 6 km, S dalgaları 4 km yol alıyor (örnek değerler). Bir istasyon P dalgasını S dalgasından Δt saniye önce kaydeder.<br>Δt = 6 s ise istasyon merkez üssünden kaç km uzaktadır?","o":["72 km","12 km","36 km","24 km"],"a":0,"e":"d/4 − d/6 = Δt → d · (3 − 2)/12 = Δt → d = 12Δt: b = 0 olan doğrusal fonksiyon (doğru orantı). Δt = 6 → d = 72 km. 12 km, hız farkını (6 − 4 = 2 km/s) Δt ile çarpmaktır; 36 km yalnız P hızını, 24 km yalnız S hızını kullanmaktır."},
 {"s":"f doğrusal ve f(3x − 1) = 6x + 7 ise f(5) kaçtır?","o":["19","37","15","17"],"a":0,"e":"3x − 1 = 5 → x = 2 → f(5) = 6 · 2 + 7 = 19. (Ya da u = 3x − 1 → f(u) = 2u + 9.) 37, x = 5'i doğrudan 6x + 7'ye koymaktır; 15, 3x − 1 = 5'ten x = 4/3 bulmaktır (1'i çıkarmak); 17 ise f(x) = 2x + 7 sanmaktır (yalnız x'in katsayısını 3'e bölmek)."},
 {"tag":"bağlam","s":"Körfez'deki bir fabrikada toplam üretim maliyeti, üretilen parça sayısının doğrusal bir fonksiyonudur: 200 parça 9000 TL'ye, 500 parça 18 000 TL'ye mal oluyor. 400 parça üretilirse <b>parça başına ortalama</b> maliyet kaç TL olur?","o":["37,5","30","45","36"],"a":0,"e":"a = (18 000 − 9000)/(500 − 200) = 30 TL/parça; b = 9000 − 30 · 200 = 3000 TL (sabit gider). M(400) = 12 000 + 3000 = 15 000 TL; ortalama 15 000/400 = 37,5 TL. 30, yalnız a'yı (bir ek parçanın maliyeti) almaktır; sabit gider dağıtılmamış. 45 ve 36, 200 ve 500 parçadaki ortalamalardır."},
 {"open":True,"s":"Bir öğrenci \"f(x) = 3x + 2 ise f(4) = 2 · f(2) olur, çünkü 4 = 2 · 2\" diyor. a) İddiayı f(4) ve 2 · f(2)'yi hesaplayarak sına. b) Hatanın kaynağını açıkla. c) Hangi doğrusal fonksiyonlarda her x için f(2x) = 2f(x) doğrudur? Gerekçelendir.","ans":"a) f(4) = 14, 2 · f(2) = 2 · 8 = 16; eşit değil. b) Öğrenci fonksiyonu doğru orantı gibi kullanmış; 2f(2) hesabında başlangıç değeri b = 2 iki kez sayılır. c) f(2x) = 2ax + b ve 2f(x) = 2ax + 2b; her x için eşit olması için b = 2b → b = 0. Yalnız f(x) = ax biçimindeki (doğru orantı) fonksiyonlarda doğrudur.","e":"Sayısal sınama + b'nin iki kez sayılması + b = 0 koşulunun cebirsel gerekçesi beklenir."},
 {"open":True,"s":"Bir telefonun şarj ölçümleri: t = 0, 10, 20, 30, 40 dk iken şarj %20, %38, %56, %70, %80. a) Verinin hangi zaman aralığında doğrusal olduğunu farklarla göster. b) O aralık için şarjı t'nin fonksiyonu olarak yaz, a ve b'yi yorumla. c) Bu formülü t = 60 dk için kullanmak neden yanlış sonuç verir?","ans":"a) Farklar 18, 18, 14, 10: yalnız [0, 20] aralığında sabit (18 / 10 dk). b) Ş(t) = 1,8t + 20 (0 ≤ t ≤ 20): b = %20 başlangıç şarjı, a = 1,8 %/dk (dakikada %1,8 dolum). c) Ş(60) = 128 % çıkar; şarj %100'ü geçemez. Ayrıca 20. dakikadan sonra farklar küçülüyor (dolum yavaşlıyor): model tanım kümesi dışında kullanılmış.","e":"Fark tablosu + doğru aralık + birimli a, b yorumu + tanım kümesi gerekçesi beklenir."}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# ---------------- Simülasyon verileri ----------------
# Parametre kaydırıcı hedefleri: a, b ve tanımdaki noktalar (assert ile sınanır)
PK=[
 {"a":2,"b":-3,"d":"f(0) = −3 ve x her 1 arttığında f(x) 2 artıyor.","p":[[0,-3],[1,-1]]},
 {"a":-1,"b":4,"d":"Tablo: x = 0, 1, 2 için y = 4, 3, 2.","p":[[0,4],[1,3],[2,2]]},
 {"a":0.5,"b":1,"d":"(−2, 0) ve (2, 2) noktalarından geçen doğru.","p":[[-2,0],[2,2]]},
 {"a":-2.5,"b":-1,"d":"f(0) = −1 ve f(2) = −6.","p":[[0,-1],[2,-6]]},
 {"a":3,"b":0,"d":"Doğru orantı: x = 1 iken y = 3 ve x = 0 iken y = 0.","p":[[0,0],[1,3]]},
 {"a":0,"b":-4,"d":"Her x için f(x) = −4.","p":[[-3,-4],[5,-4]]},
 {"a":1.5,"b":2,"d":"f(2) = 5 ve f(4) = 8.","p":[[2,5],[4,8]]},
 {"a":-0.5,"b":3.5,"d":"Bir mum başta 3,5 cm boyunda; her saat 0,5 cm kısalıyor (x: saat, y: cm).","p":[[0,3.5],[1,3]]}]
for t in PK:
    for x,y in t["p"]: assert Fr(t["a"])*x+Fr(t["b"])==Fr(y), t
    assert -4<=t["a"]<=4 and -6<=t["b"]<=6 and (2*t["a"])%1==0 and (2*t["b"])%1==0
    del t["p"]

# Doğrusal mı? veri setleri
DM=[
 {"t":"İzmit'te bir taksinin örnek tarifesi","xl":"Yol (km)","yl":"Ücret (TL)","x":[1,2,3,4,5],"y":[70,100,130,160,190],"n":"Her km 30 TL ekliyor. x = 0'a bir adım geri gidince açılış ücreti 40 TL çıkar."},
 {"t":"Ocakta ısınan su (kaynamadan önce)","xl":"Süre (dk)","yl":"Sıcaklık (°C)","x":[0,2,4,6,8],"y":[18,34,50,66,82],"n":"Her 2 dakikada 16 °C: dakikada 8 °C. 100 °C'ye varınca model biter; su kaynarken sıcaklık sabit kalır."},
 {"t":"Bir bakteri kolonisi (H1 köprüsü)","xl":"Süre (sa)","yl":"Bakteri (bin)","x":[0,1,2,3,4],"y":[1,2,4,8,16],"n":"Farklar 1, 2, 4, 8: her adımda değişim ikiye katlanıyor. Sabit olan fark değil oran (×2): üstel büyüme."},
 {"t":"Serbest düşen bir taş","xl":"Süre (s)","yl":"Düşülen yol (m)","x":[0,1,2,3,4],"y":[0,4.9,19.6,44.1,78.4],"n":"Farklar 4,9; 14,7; 24,5; 34,3: her adımda 9,8 m daha fazla. Yol sürenin karesiyle orantılı (y = 4,9x²)."},
 {"t":"Kare tepsinin kenarı ve çevresi","xl":"Kenar (cm)","yl":"Çevre (cm)","x":[20,25,30,35,40],"y":[80,100,120,140,160],"n":"Her 5 cm'de çevre 20 cm artıyor: oran 4. b = 0: doğru orantı."},
 {"t":"Kare tepsinin kenarı ve alanı (H4 köprüsü)","xl":"Kenar (cm)","yl":"Alan (cm²)","x":[20,25,30,35,40],"y":[400,625,900,1225,1600],"n":"Farklar 225, 275, 325, 375. (x + 5)² − x² = 10x + 25: fark x'e bağlı, sabit değil."},
 {"t":"Sahil yolunda bir bisikletli (ölçümler düzensiz aralıklarla)","xl":"Süre (dk)","yl":"Uzaklık (km)","x":[0,5,15,20,30],"y":[2,3.5,6.5,8,11],"n":"y farkları 1,5; 3; 1,5; 3 eşit değil, ama x adımları da eşit değil (5, 10, 5, 10 dk). Δy/Δx her yerde 0,3 km/dk (18 km/sa): doğrusal!"},
 {"t":"Bir telefonun hızlı şarjı","xl":"Süre (dk)","yl":"Şarj (%)","x":[0,15,30,45,60],"y":[10,40,64,79,86],"n":"Farklar 30, 24, 15, 7: dolum giderek yavaşlıyor (pili korumak için). Başı doğrusala yakın, bütünü değil."}]
DM_LIN=[True,True,False,False,True,False,True,False]
def is_lin(xs,ys):
    xs=[Fr(str(v)) for v in xs]; ys=[Fr(str(v)) for v in ys]
    r=[(ys[i+1]-ys[i])/(xs[i+1]-xs[i]) for i in range(len(xs)-1)]
    return all(v==r[0] for v in r), r
for d,exp in zip(DM,DM_LIN):
    ok,r=is_lin(d["x"],d["y"]); assert ok==exp,(d["t"],r); d["lin"]=ok
assert is_lin(DM[6]["x"],DM[6]["y"])[1][0]==Fr(3,10) and Fr(3,10)*60==18
assert all(Fr(str(y))==Fr(49,10)*x*x for x,y in zip(DM[3]["x"],DM[3]["y"]))
assert all(y==8*x+18 for x,y in zip(DM[1]["x"],DM[1]["y"])) and all(y==30*x+40 for x,y in zip(DM[0]["x"],DM[0]["y"]))

# Bağlam çözücü
BC=[
 {"c":"İzmit'te bir taksinin örnek tarifesi: U(x) = 30x + 40 (U: TL, x: km).","q":"40 sayısı neyi gösterir?","o":["Kilometre başına ödenen ücreti","Taksiye binince, hiç yol gitmeden yazan açılış ücretini","40 km gidildiğinde ödenen ücreti","Bir yolculuğun en yüksek ücretini"],"a":1,"e":"40 = U(0): x = 0 iken ücret. b her zaman başlangıç değeridir; birimi y'nin birimi (TL).","g":{"a":30,"b":40,"x0":0,"x1":10,"xl":"km","yl":"TL"}},
 {"c":"Aynı tarife: U(x) = 30x + 40.","q":"30 sayısının birimi ve anlamı hangisidir?","o":["TL; toplam ücret","km; gidilen yol","TL/km; her ek kilometrenin getirdiği ücret","km/TL; 1 TL ile gidilen yol"],"a":2,"e":"a = ΔU/Δx: TL bölü km. x 1 km artınca ücret 30 TL artar.","g":{"a":30,"b":40,"x0":0,"x1":10,"xl":"km","yl":"TL"}},
 {"c":"Ocaktaki suyun sıcaklığı T(t) = 8t + 18 (T: °C, t: dakika, kaynamaya kadar).","q":"T(5) = 58 eşitliği ne anlatır?","o":["5. dakikada suyun sıcaklığı 58 °C'dir","58. dakikada suyun sıcaklığı 5 °C'dir","Su her dakika 58 °C ısınır","Su 5 dakikada 58 °C ısınmıştır"],"a":0,"e":"Parantezin içi girdi (zaman), sonuç çıktı (sıcaklık). 5 dakikadaki ısınma 58 − 18 = 40 °C'dir; 58 o andaki sıcaklık.","g":{"a":8,"b":18,"x0":0,"x1":10,"xl":"dk","yl":"°C"}},
 {"c":"Körfez'de bir su deposu boşaltılıyor: V(t) = 1200 − 15t (V: L, t: dakika).","q":"−15 neyi gösterir?","o":["Depoda kalan suyu","Deponun her dakika 15 L boşaldığını","Deponun 15 dakikada boşaldığını","Deponun başlangıçta 15 L su içerdiğini"],"a":1,"e":"a = −15 L/dk: işaret azalmayı, 15 hızı anlatır. Başlangıçtaki su b = 1200 L; 15 dakika sonra kalan V(15) = 975 L.","g":{"a":-15,"b":1200,"x0":0,"x1":60,"xl":"dk","yl":"L"}},
 {"c":"Bir bisikletlinin başlangıç noktasına uzaklığı d(t) = 0,3t + 2 (d: km, t: dakika).","q":"Bisikletlinin hızı kaç km/sa'tir?","o":["0,3","2","18","0,5"],"a":2,"e":"a = 0,3 km/dk; bir saatte 60 · 0,3 = 18 km → 18 km/sa. 2 km başlangıç konumu (b), hız değil.","g":{"a":0.3,"b":2,"x0":0,"x1":30,"xl":"dk","yl":"km"}},
 {"c":"Bir fabrikada maliyet M(n) = 25n + 4000 (M: TL, n: üretilen parça sayısı).","q":"Bu fonksiyonun tanım kümesi için en uygun seçenek hangisidir?","o":["Tüm gerçek sayılar","Doğal sayılar (0, 1, 2, …)","Negatif olmayan gerçek sayılar","Yalnız 4000'den büyük sayılar"],"a":1,"e":"2,5 parça ya da −3 parça üretilemez: n bir sayma sayısı. Grafik bu yüzden bir doğru değil, bir doğru üzerinde dizili noktalardır.","g":{"a":25,"b":4000,"x0":0,"x1":20,"xl":"parça","yl":"TL","disc":True}},
 {"c":"Paketsiz bir telefon hattında aylık fatura F(m) = 0,5m + 150 (F: TL, m: konuşma dakikası).","q":"Konuşma süresi 20 dakika artarsa fatura nasıl değişir?","o":["20 TL artar","10 TL artar","160 TL olur","Değişmez"],"a":1,"e":"Her dakika 0,5 TL → 20 dakika 20 · 0,5 = 10 TL. 160 TL, F(20)'dir: 20 dakika konuşulduğunda faturanın tamamı.","g":{"a":0.5,"b":150,"x0":0,"x1":100,"xl":"dk","yl":"TL"}},
 {"c":"Deprem istasyonu: S−P süre farkı Δt (s) ile merkez üssüne uzaklık d = 8,4Δt (km).","q":"Bu modelde b = 0 olması ne anlama gelir?","o":["Deprem hiç olmamıştır","Fark 0 s ise istasyon merkez üssündedir","Dalgaların hızı sıfırdır","Uzaklık zamanla azalır"],"a":1,"e":"b = d(0): Δt = 0 iken uzaklık 0. İki dalga aynı anda geliyorsa yol hiç yok demektir. b = 0 → doğru orantı.","g":{"a":8.4,"b":0,"x0":0,"x1":10,"xl":"s","yl":"km"}}]
assert 8*5+18==58 and 1200-15*15==975 and Fr("0.3")*60==18 and Fr("0.5")*20==10 and Fr("0.5")*20+150==160
assert Fr(1,Fr("3.5"))-Fr(1,6)==Fr(5,42) and Fr(42,5)==Fr("8.4")
for q in BC: assert 0<=q["a"]<4 and len(set(q["o"]))==4

SIM=r"""
/* --- yardımcılar --- */
document.head.insertAdjacentHTML('beforeend','<style>.svgwrap svg text{paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}</style>');
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b];}return a||1;}
function fmtN(v){if(v==null||!isFinite(v))return 'tanımsız';let r=Math.round(v*1000)/1000;if(Object.is(r,-0))r=0;return String(r).replace('.',',').replace('-','−');}
function fracS(n,d){if(d<0){n=-n;d=-d;}const g=gcd(n,d);n/=g;d/=g;return d===1?fmtN(n):(n<0?'−':'')+Math.abs(n)+'/'+d;}
function linS(aV,aAbs,bV,bAbs,nm){let s='';if(Math.abs(aV)>1e-12)s=(aV<0?'−':'')+(aAbs==='1'?'':(aAbs.indexOf('/')>=0?'('+aAbs+')':aAbs))+'x';
  if(Math.abs(bV)>1e-12||!s)s=s?s+(bV<0?' − ':' + ')+bAbs:(bV<0?'−':'')+bAbs;return (nm||'f')+'(x) = '+s;}
const linD=(a,b,nm)=>linS(a,fmtN(Math.abs(a)),b,fmtN(Math.abs(b)),nm);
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
function stepTri(P,x,a,b,lab){const col=css('--ok');P.g.appendChild(el('path',{d:'M'+P.X(x)+' '+P.Y(a*x+b)+' H'+P.X(x+1)+' V'+P.Y(a*(x+1)+b),fill:'none',stroke:col,'stroke-width':3}));
  P.g.appendChild(el('text',{x:(P.X(x)+P.X(x+1))/2,y:P.Y(a*x+b)+(a>=0?15:-6),'text-anchor':'middle','font-size':'12','font-weight':'700',fill:col},'1'));
  if(Math.abs(a)>1e-9)P.g.appendChild(el('text',{x:P.X(x+1)+5,y:(P.Y(a*x+b)+P.Y(a*(x+1)+b))/2+4,'font-size':'12','font-weight':'700',fill:col},lab||('a = '+fmtN(a))));}

/* --- Dikey doğru testi --- */
const sq2=(r)=>r<-1e-9?[]:r<1e-9?[0]:[Math.sqrt(r),-Math.sqrt(r)];
const VT=[
 {f:x=>[0.5*x+1],p:t=>[-6+12*t,0.5*(-6+12*t)+1],fn:true,lin:true},
 {f:x=>[0.25*x*x-3],p:t=>{const x=-6+12*t;return [x,0.25*x*x-3];},fn:true,lin:false},
 {f:x=>[3],p:t=>[-6+12*t,3],fn:true,lin:true},
 {f:x=>sq2(16-x*x),p:t=>[4*Math.cos(2*Math.PI*t),4*Math.sin(2*Math.PI*t)],fn:false},
 {f:x=>sq2(2*(x+3)),p:t=>{const y=-6+12*t;return [0.5*y*y-3,y];},fn:false},
 {f:x=>Math.abs(x-2)<1e-9?null:[],p:t=>[2,-6+12*t],fn:false}];
let VS={raf:null,done:false};
function vtDraw(){const i=+$('#vtSel').value,o=VT[i],x=+$('#vtX').value;$('#vtXo').value=fmtN(x);
  const P=plot($('#vtSvg'),{x0:-6,x1:6,y0:-6,y1:6,sx:1,sy:1,lx:2,ly:2,xl:'x',yl:'y'});
  const pts=[];for(let k=0;k<=240;k++){const q=o.p(k/240);pts.push(P.X(q[0]).toFixed(1)+','+P.Y(q[1]).toFixed(1));}
  P.g.appendChild(el('polyline',{points:pts.join(' '),fill:'none',stroke:css('--navy2'),'stroke-width':3,'stroke-linejoin':'round'}));
  const ys=o.f(x),inf=ys===null,n=inf?Infinity:ys.length;const col=n===1?css('--ok'):n===0?css('--ink2'):css('--bad');
  P.g.appendChild(el('line',{x1:P.X(x),y1:P.Y(-6),x2:P.X(x),y2:P.Y(6),stroke:col,'stroke-width':inf?6:2.5,'stroke-dasharray':'7 5','stroke-opacity':.85}));
  if(!inf)ys.forEach(y=>dot(P,x,y,col,7,'y = '+fmtN(y),10,18));
  const nm=$('#vtSel').options[i].textContent;
  let h='<b>'+nm+'</b><br>x = '+fmtN(x)+' için ';
  if(inf)h+='dikey çizgi grafiğin tamamıyla çakışıyor: bu x\'e <b>sonsuz çok</b> y karşılık geliyor. <span style="color:var(--bad)">Fonksiyon değil.</span>';
  else if(n===0)h+='hiç y yok: bu x, ilişkinin tanım kümesinde değil. (Tek başına fonksiyonluğu bozmaz; tanım kümesini daraltırız.)';
  else if(n===1)h+='tek y var. <span style="color:var(--ok)">Bu x için kural tek çıktı veriyor.</span>';
  else h+='iki y var. <span style="color:var(--bad)">Bir girdiye iki çıktı: fonksiyon değil.</span>';
  if(VS.done)h+='<br><b>Tarama sonucu:</b> '+(o.fn?'dikey çizgi hiçbir yerde grafiği birden çok noktada kesmedi → <span style="color:var(--ok)">fonksiyon</span>'+(o.lin?'; grafiği bir doğru: <b>doğrusal fonksiyon</b>.':'; ama grafiği eğri: <b>doğrusal değil</b>.'):'en az bir x\'te birden çok kesişim var → <span style="color:var(--bad)">fonksiyon değil</span>.');
  $('#vtOut').innerHTML=h;}
function vtScan(){if(VS.raf){cancelAnimationFrame(VS.raf);VS.raf=null;}VS.done=false;const fin=()=>{VS.raf=null;VS.done=true;vtDraw();};
  if(!motionOn()){$('#vtX').value=6;fin();return;}
  const t0=performance.now();const step=now=>{const k=Math.min(1,(now-t0)/3000);$('#vtX').value=-6+Math.round(k*24)/2;vtDraw();if(k<1)VS.raf=requestAnimationFrame(step);else fin();};VS.raf=requestAnimationFrame(step);}
$('#vtScan').onclick=vtScan;$('#vtSel').addEventListener('input',()=>{VS.done=false;vtDraw();});$('#vtX').addEventListener('input',vtDraw);

/* --- Temsil dönüştürücü --- */
let TD={P:[-1,-3],Q:[2,3],act:'P',drag:false,plot:null};
const num=v=>parseFloat(String(v).replace(',','.'));
function tdBtns(){$('#tdP').className=TD.act==='P'?'':'alt';$('#tdQ').className=TD.act==='Q'?'':'alt';}
function tdModeSet(){const m=$('#tdMode').value;$('#tdF').style.display=m==='f'?'':'none';$('#tdT').style.display=m==='t'?'':'none';$('#tdG').style.display=m==='g'?'':'none';$('#tdSvg').style.touchAction=m==='g'?'none':'auto';tdRender();}
function tdTable(xs,ys,ds,lin){return '<div style="overflow-x:auto"><table><tr><th>x</th>'+xs.map(x=>'<td>'+fmtN(x)+'</td>').join('')+'</tr><tr><th>f(x)</th>'+ys.map(y=>'<td>'+y+'</td>').join('')+'</tr><tr><th>Fark</th><td>—</td>'+ds.map(d=>'<td style="color:var('+(lin?'--ok':'--bad')+')">'+d+'</td>').join('')+'</tr></table></div>';}
function sozel(aV,aAbs,bT){return 'Başlangıç değeri (x = 0 iken) <b>'+bT+'</b>; x her 1 arttığında y '+(aV>0?'<b>'+aAbs+'</b> artar':aV<0?'<b>'+aAbs+'</b> azalır':'değişmez')+'.';}
function tdRender(){const m=$('#tdMode').value,svg=$('#tdSvg'),out=$('#tdOut');const nv=css('--navy2'),gd=css('--gold'),bad=css('--bad'),ink2=css('--ink2');const xs=[0,1,2,3,4];
  if(m==='g'){const P=plot(svg,{x0:-6,x1:6,y0:-6,y1:6,sx:1,sy:1,lx:2,ly:2,xl:'x',yl:'y'});TD.plot=P;
    const [x1,y1]=TD.P,[x2,y2]=TD.Q,dx=x2-x1,dy=y2-y1;
    if(dx===0){if(dy!==0)P.g.appendChild(el('line',{x1:P.X(x1),y1:P.Y(-6),x2:P.X(x1),y2:P.Y(6),stroke:bad,'stroke-width':3}));
      dot(P,x1,y1,nv,8,'P',10,-8);dot(P,x2,y2,gd,8,'Q',10,14);
      out.innerHTML='<div class="readout" style="display:block">'+(dy===0?'P ile Q aynı noktada: tek noktadan sonsuz çok doğru geçer, fonksiyon belirlenemez. Q\'yu başka yere taşı.':'P ve Q aynı dikey çizgide (x = '+fmtN(x1)+'): bu doğru x = '+fmtN(x1)+' doğrusu. Bir x\'e sonsuz çok y düşüyor; <b style="color:var(--bad)">fonksiyon değil</b>, eğimi de tanımsız (Δx = 0 ile bölünemez).')+'</div>';return;}
    const a=dy/dx,bn=y1*dx-dy*x1,b=bn/dx,aAbs=fracS(Math.abs(dy),Math.abs(dx)),bAbs=fracS(Math.abs(bn),Math.abs(dx));
    lineAB(P,a,b,{stroke:nv,'stroke-width':3.5});
    const xl=Math.min(x1,x2),xr=Math.max(x1,x2),yl=xl===x1?y1:y2,yr=xl===x1?y2:y1;
    P.g.appendChild(el('path',{d:'M'+P.X(xl)+' '+P.Y(yl)+' H'+P.X(xr)+' V'+P.Y(yr),fill:'none',stroke:css('--ok'),'stroke-width':3,'stroke-dasharray':'6 4'}));
    P.g.appendChild(el('text',{x:(P.X(xl)+P.X(xr))/2,y:P.Y(yl)+(yr>=yl?16:-7),'text-anchor':'middle','font-size':'12','font-weight':'700',fill:css('--ok')},'Δx = '+(xr-xl)));
    P.g.appendChild(el('text',{x:P.X(xr)+5,y:(P.Y(yl)+P.Y(yr))/2+4,'font-size':'12','font-weight':'700',fill:css('--ok')},'Δy = '+fmtN(yr-yl)));
    if(P.inY(b))dot(P,0,b,gd,5,'',0,0);
    dot(P,x1,y1,nv,8,'P',10,-8);dot(P,x2,y2,css('--bad'),8,'Q',10,-8);
    const ys=xs.map(x=>fracS(dy*x+bn,dx)),ds=xs.slice(1).map(()=>fracS(dy,dx));
    out.innerHTML='<div class="readout" style="display:block"><b>İki nokta:</b> P('+fmtN(x1)+', '+fmtN(y1)+'), Q('+fmtN(x2)+', '+fmtN(y2)+')<br><b>Eğim:</b> a = Δy/Δx = '+fmtN(dy)+'/'+(dx<0?'('+fmtN(dx)+')':fmtN(dx))+' = <b>'+fracS(dy,dx)+'</b> &nbsp;·&nbsp; <b>b</b> = y₁ − a·x₁ = <b>'+fracS(bn,dx)+'</b><br><b>Cebir:</b> '+linS(a,aAbs,b,bAbs)+'<br><b>Sözel:</b> '+sozel(a,aAbs,fracS(bn,dx))+'</div>'+tdTable(xs,ys,ds,true);return;}
  let ys,lin=true,a,b;
  if(m==='f'){a=num($('#tdA').value);b=num($('#tdB').value);if(!isFinite(a)||!isFinite(b)){svg.innerHTML='';out.innerHTML='<div class="readout">a ve b için sayı gir.</div>';return;}ys=xs.map(x=>a*x+b);}
  else{ys=$$('.tdY').map(i=>num(i.value));if(ys.some(v=>!isFinite(v))){svg.innerHTML='';out.innerHTML='<div class="readout">Beş y değerinin hepsini gir.</div>';return;}
    const d=ys.slice(1).map((v,i)=>v-ys[i]);lin=d.every(v=>Math.abs(v-d[0])<1e-9);if(lin){a=d[0];b=ys[0];}}
  const ext=lin?[a*-1+b,a*5+b]:[];const R=rng(ys.concat(ext,[0]),8);
  const P=plot(svg,{x0:-1,x1:5,y0:R.lo,y1:R.hi,sx:1,sy:R.s,xl:'x',yl:'y'});
  const ds=ys.slice(1).map((v,i)=>v-ys[i]);
  if(lin){lineAB(P,a,b,{stroke:nv,'stroke-width':3.5});stepTri(P,0,a,b);if(P.inY(b))dot(P,0,b,gd,6,'b = '+fmtN(b),-8,-10);}
  else{P.g.appendChild(el('polyline',{points:xs.map((x,i)=>P.X(x)+','+P.Y(ys[i])).join(' '),fill:'none',stroke:bad,'stroke-width':2.5,'stroke-dasharray':'6 4'}));
    ds.forEach((d,i)=>P.g.appendChild(el('text',{x:(P.X(i)+P.X(i+1))/2,y:Math.min(P.Y(ys[i]),P.Y(ys[i+1]))-8,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:bad},(d>=0?'+':'')+fmtN(d))));}
  xs.forEach((x,i)=>dot(P,x,ys[i],lin?nv:bad,5));
  let h='<div class="readout" style="display:block">';
  if(lin){const aAbs=fmtN(Math.abs(a));h+='<b>Cebir:</b> '+linD(a,b)+' &nbsp;(a = '+fmtN(a)+', b = '+fmtN(b)+')<br><b>Sözel:</b> '+sozel(a,aAbs,fmtN(b))+'<br><b>Grafik:</b> y-eksenini (0, '+fmtN(b)+') noktasında kesen, her 1 birim sağa gidişte '+(a===0?'yatay kalan':aAbs+' birim '+(a>0?'yükselen':'alçalan'))+' doğru (yeşil basamak).';}
  else h+='<b style="color:var(--bad)">Doğrusal değil.</b> Farklar '+ds.map(fmtN).join(', ')+': eşit adımlarda eşit değişim yok, tek bir a yazılamaz. Bu tablo yine de bir fonksiyon olabilir (her x\'e tek y), ama ax + b biçiminde değil.';
  out.innerHTML=h+'</div>'+tdTable(xs,ys.map(fmtN),ds.map(d=>(d>=0?'+':'')+fmtN(d)),lin);}
function tdPick(e,start){if($('#tdMode').value!=='g'||!TD.plot)return;const svg=$('#tdSvg'),p=svg.createSVGPoint();p.x=e.clientX;p.y=e.clientY;const M=svg.getScreenCTM();if(!M)return;const q=p.matrixTransform(M.inverse());
  const gx=Math.max(-6,Math.min(6,Math.round(TD.plot.IX(q.x)))),gy=Math.max(-6,Math.min(6,Math.round(TD.plot.IY(q.y))));
  if(start){const dP=Math.hypot(gx-TD.P[0],gy-TD.P[1]),dQ=Math.hypot(gx-TD.Q[0],gy-TD.Q[1]);if(Math.min(dP,dQ)<=1.5)TD.act=dP<=dQ?'P':'Q';}
  const cur=TD[TD.act];if(cur[0]===gx&&cur[1]===gy)return;TD[TD.act]=[gx,gy];tdBtns();tdRender();}
$('#tdSvg').addEventListener('pointerdown',e=>{if($('#tdMode').value!=='g')return;TD.drag=true;try{$('#tdSvg').setPointerCapture(e.pointerId);}catch(_){}tdPick(e,true);e.preventDefault();});
$('#tdSvg').addEventListener('pointermove',e=>{if(TD.drag)tdPick(e,false);});
['pointerup','pointercancel'].forEach(ev=>$('#tdSvg').addEventListener(ev,()=>{TD.drag=false;}));
$('#tdP').onclick=()=>{TD.act='P';tdBtns();};$('#tdQ').onclick=()=>{TD.act='Q';tdBtns();};
$('#tdMode').addEventListener('input',tdModeSet);['#tdA','#tdB'].forEach(s=>$(s).addEventListener('input',tdRender));$$('.tdY').forEach(i=>i.addEventListener('input',tdRender));
function tdInit(){tdBtns();tdModeSet();}

/* --- Parametre kaydırıcı --- */
const PK=__PK__;
let PS={i:0,show:false,trail:[],won:false};
function pkDraw(){const a=+$('#pkA').value,b=+$('#pkB').value;$('#pkAo').value=fmtN(a);$('#pkBo').value=fmtN(b);const T=PK[PS.i];
  const P=plot($('#pkSvg'),{x0:-6,x1:6,y0:-8,y1:8,sx:1,sy:1,lx:2,ly:2,xl:'x',yl:'y'});
  if($('#pkTrail').checked)PS.trail.forEach(([ta,tb])=>lineAB(P,ta,tb,{stroke:css('--ink2'),'stroke-width':1.5,'stroke-opacity':.35}));
  if(PS.show)lineAB(P,T.a,T.b,{stroke:css('--gold'),'stroke-width':5,'stroke-dasharray':'10 7','stroke-opacity':.85});
  lineAB(P,a,b,{stroke:css('--navy2'),'stroke-width':3.5});stepTri(P,0,a,b);dot(P,0,b,css('--gold'),7,'(0, '+fmtN(b)+')',-10,-12);
  const won=a===T.a&&b===T.b;if(won)PS.won=true;
  $('#pkGoal').innerHTML='<b>Hedef '+(PS.i+1)+' / '+PK.length+':</b> '+T.d;
  let h='<b>'+linD(a,b)+'</b> &nbsp;· f(0) = '+fmtN(b)+', f(1) − f(0) = '+fmtN(a)+'<br>x 1 artınca y '+(a>0?fmtN(a)+' artar':a<0?fmtN(-a)+' azalır':'değişmez (sabit fonksiyon)')+(b===0?'; b = 0: doğru orantı.':'.')+'<br>';
  if(won)h+='<span style="color:var(--ok)"><b>Yakaladın!</b> Hedefteki bilgi '+linD(T.a,T.b)+' fonksiyonunu anlatıyordu. "Yeni hedef" ile devam et.</span>';
  else if(b===T.b)h+='<span style="color:var(--gold)">b tamam: doğru y-eksenini doğru yerde kesiyor. Şimdi a ile dikliği ayarla.</span>';
  else if(a===T.a)h+='<span style="color:var(--gold)">a tamam: diklik doğru. Şimdi b ile doğruyu yukarı-aşağı kaydır.</span>';
  else h+='<span style="color:var(--ink2)">İpucu: önce hedefteki bilgiden b = f(0)\'ı bul, sonra a = Δy/Δx\'i.</span>';
  $('#pkOut').innerHTML=h;$('#pkShow').textContent=PS.show?'Hedefi gizle':'Hedefi grafikte göster';}
['#pkA','#pkB'].forEach(s=>{$(s).addEventListener('input',pkDraw);$(s).addEventListener('change',()=>{PS.trail.push([+$('#pkA').value,+$('#pkB').value]);PS.trail=PS.trail.slice(-8);pkDraw();});});
$('#pkTrail').addEventListener('change',pkDraw);$('#pkShow').onclick=()=>{PS.show=!PS.show;pkDraw();};
$('#pkNew').onclick=()=>{PS.i=(PS.i+1)%PK.length;PS.show=false;PS.won=false;PS.trail=[];pkDraw();};

/* --- Doğrusal mı? sınıflandırıcı --- */
const DM=__DM__;
let DG={i:0,s:0,log:[]};
function dmPlot(show){const d=DM[DG.i];const R=rng(d.y.concat([0]),6),RX=rng(d.x.concat([0]),6);
  const P=plot($('#dmSvg'),{W:400,H:260,x0:RX.lo,x1:RX.hi,y0:R.lo,y1:R.hi,sx:RX.s,sy:R.s,xl:d.xl,yl:d.yl});
  if(show){if(d.lin){const a=(d.y[1]-d.y[0])/(d.x[1]-d.x[0]),b=d.y[0]-a*d.x[0];lineAB(P,a,b,{stroke:css('--ok'),'stroke-width':3});}
    else P.g.appendChild(el('polyline',{points:d.x.map((x,i)=>P.X(x)+','+P.Y(d.y[i])).join(' '),fill:'none',stroke:css('--bad'),'stroke-width':2.5,'stroke-dasharray':'6 4'}));}
  d.x.forEach((x,i)=>dot(P,x,d.y[i],css('--navy2'),6));}
function dmDraw(){const box=$('#dmBox');
  if(DG.i>=DM.length){box.innerHTML='<div class="readout">Puan: '+DG.s+' / '+DM.length+'</div><table><tr><th>Veri</th><th>Senin kararın</th><th>Doğrusu</th></tr>'+DG.log.map(l=>'<tr><td>'+l.t+'</td><td style="color:var('+(l.ok?'--ok':'--bad')+')">'+(l.v?'Doğrusal':'Değil')+(l.ok?' ✔':' ✘')+'</td><td>'+(l.lin?'Doğrusal':'Değil')+'</td></tr>').join('')+'</table><p>Test: eşit adımlarda eşit fark; adımlar eşit değilse her yerde aynı Δy/Δx.</p>';return;}
  const d=DM[DG.i];
  box.innerHTML='<div class="readout">'+(DG.i+1)+' / '+DM.length+' · Puan '+DG.s+'</div><div class="q"><div class="stem">'+d.t+'</div><div style="overflow-x:auto"><table id="dmTab"><tr><th>'+d.xl+'</th>'+d.x.map(v=>'<td>'+fmtN(v)+'</td>').join('')+'</tr><tr><th>'+d.yl+'</th>'+d.y.map(v=>'<td>'+fmtN(v)+'</td>').join('')+'</tr></table></div><div class="svgwrap"><svg id="dmSvg" viewBox="0 0 400 260" role="img" aria-label="Veri noktaları"></svg></div><div class="ctrl"><button class="btn" id="dmYes">Doğrusal</button><button class="btn alt" id="dmNo">Doğrusal değil</button></div><div class="fb" id="dmFb"></div></div>';
  dmPlot(false);$('#dmYes').onclick=()=>dmAns(true);$('#dmNo').onclick=()=>dmAns(false);}
function dmAns(v){const d=DM[DG.i],ok=v===d.lin;if(ok)DG.s++;DG.log.push({t:d.t,v,ok,lin:d.lin});
  const dx=d.x.slice(1).map((x,i)=>x-d.x[i]),dy=d.y.slice(1).map((y,i)=>y-d.y[i]),r=dy.map((y,i)=>y/dx[i]);
  const cell=(arr,f)=>'<td>—</td>'+arr.map(f).join('');
  $('#dmTab').insertAdjacentHTML('beforeend','<tr><th>Δx</th>'+cell(dx,v=>'<td>'+fmtN(v)+'</td>')+'</tr><tr><th>Δy</th>'+cell(dy,v=>'<td>'+fmtN(v)+'</td>')+'</tr><tr><th>Δy/Δx</th>'+cell(r,v=>'<td style="font-weight:700;color:var('+(d.lin?'--ok':'--bad')+')">'+fmtN(v)+'</td>')+'</tr>');
  dmPlot(true);const q=$('#dmBox .q');q.classList.add(ok?'right':'wrong');$('#dmYes').disabled=true;$('#dmNo').disabled=true;
  let f='';if(d.lin){const a=r[0],b=d.y[0]-a*d.x[0];f=' Model: <b>'+linD(a,b,'y').replace('y(x)','y')+'</b>.';}
  $('#dmFb').innerHTML=(ok?'✔ Doğru. ':'✘ Bu veri '+(d.lin?'doğrusal':'doğrusal değil')+'. ')+d.n+f+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="dmNext">Sonraki →</button>';
  $('#dmNext').onclick=()=>{DG.i++;dmDraw();};}
$('#dmReset').onclick=()=>{DG={i:0,s:0,log:[]};dmDraw();};

/* --- Bağlam çözücü --- */
const BC=__BC__;
let BG={i:0,s:0};
function bcPlot(g){const P0=[g.a*g.x0+g.b,g.a*g.x1+g.b,0];const R=rng(P0,6),RX=rng([g.x0,g.x1],5);
  const P=plot($('#bcSvg'),{W:400,H:250,x0:RX.lo,x1:RX.hi,y0:R.lo,y1:R.hi,sx:RX.s,sy:R.s,xl:g.xl,yl:g.yl});
  if(g.disc){for(let n=g.x0;n<=g.x1;n++)if(P.inX(n))P.svg.appendChild(el('circle',{cx:P.X(n),cy:P.Y(g.a*n+g.b),r:3.5,fill:css('--navy2')}));}
  else P.g.appendChild(el('line',{x1:P.X(g.x0),y1:P.Y(g.a*g.x0+g.b),x2:P.X(g.x1),y2:P.Y(g.a*g.x1+g.b),stroke:css('--navy2'),'stroke-width':3.5}));
  const u=RX.s,xm=g.x0+Math.round((g.x1-g.x0)/2/u)*u;P.g.appendChild(el('path',{d:'M'+P.X(xm)+' '+P.Y(g.a*xm+g.b)+' H'+P.X(xm+u)+' V'+P.Y(g.a*(xm+u)+g.b),fill:'none',stroke:css('--ok'),'stroke-width':3}));
  P.g.appendChild(el('text',{x:(P.X(xm)+P.X(xm+u))/2,y:Math.max(P.Y(g.a*xm+g.b),P.Y(g.a*(xm+u)+g.b))+17,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:css('--ok')},(u===1?'a = ':fmtN(u)+' · a = ')+fmtN(g.a*u)+' '+g.yl));
  dot(P,0,g.b,css('--gold'),6,'b = '+fmtN(g.b)+' '+g.yl,10,-8);}
function bcDraw(){const box=$('#bcBox');if(BG.i>=BC.length){box.innerHTML='<div class="readout">Puan: '+BG.s+' / '+BC.length+'</div><p>Kural: b = f(0), birimi y\'nin birimi; a = Δy/Δx, birimi "y birimi / x birimi". f(sayı) = sayı yazınca parantezin içi girdi, sağ taraf çıktıdır.</p>';return;}
  const q=BC[BG.i];box.innerHTML='<div class="readout">'+(BG.i+1)+' / '+BC.length+' · Puan '+BG.s+'</div><div class="q"><div class="stem">'+q.c+'<br>'+q.q+'</div><div class="opts">'+q.o.map((o,j)=>'<label><input type="radio" name="bc" value="'+j+'"> <span>'+o+'</span></label>').join('')+'</div><div class="ctrl"><button class="btn" id="bcGo">Kontrol et</button></div><div class="fb" id="bcFb"></div><div class="svgwrap" id="bcWrap" style="display:none"><svg id="bcSvg" viewBox="0 0 400 250" role="img" aria-label="Bağlam grafiği"></svg></div></div>';
  $('#bcGo').onclick=()=>{const v=box.querySelector('input:checked');if(!v)return;const ok=+v.value===q.a;if(ok)BG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');$('#bcGo').disabled=true;box.querySelectorAll('input').forEach(i=>i.disabled=true);
    $('#bcFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğrusu: <b>'+q.o[q.a]+'</b>. ')+q.e+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="bcNext">Sonraki →</button>';$('#bcWrap').style.display='';bcPlot(q.g);$('#bcNext').onclick=()=>{BG.i++;bcDraw();};};}
$('#bcReset').onclick=()=>{BG={i:0,s:0};bcDraw();};
function stopAll(){if(VS.raf){cancelAnimationFrame(VS.raf);VS.raf=null;VS.done=true;vtDraw();}}
""".replace('__PK__',J(PK)).replace('__DM__',J(DM)).replace('__BC__',J(BC))

# ---------------- Sayısal doğrulamalar ----------------
f=lambda a,b:(lambda x:Fr(a)*x+Fr(b))
# Merak sorusu ve günlük yaşam
a=(Fr(400)-280)/(12-8); b=280-a*8; assert (a,b)==(30,40)
U=f(30,40); assert U(8)==280 and U(15)==490 and U(15)<2*U(8) and [U(x) for x in range(5)]==[40,70,100,130,160]
assert abs(float((Fr(500)-40)/30)-15.33)<0.01
T=f(8,18); assert (Fr(100)-18)/8==Fr("10.25") and T(5)==58 and T(15)==138
assert [Fr("8.4")*k for k in (1,2,3,4,5)]==[Fr("8.4"),Fr("16.8"),Fr("25.2"),Fr("33.6"),42]
dB=f(20,3); assert [dB(Fr(t)) for t in ("0","0.5","2")]==[3,13,43] and dB(Fr("1.5"))==33
assert 33+20*(Fr(2)-Fr("1.75"))==38 and 33-20*Fr("1.75")==-2
# Konu
assert [f(2,1)(x) for x in range(4)]==[1,3,5,7] and f(3,-2)(4)==10 and f(3,-2)(-1)==-5
assert [f(3,5)(t) for t in range(5)]==[5,8,11,14,17] and f(3,5)(20)==65
assert (Fr(17)-5)/(6-2)==3 and 17-3*6==-1
assert [(x+1)**2-x**2 for x in range(5)]==[1,3,5,7,9]
# Çözümlü
g=f(3,-2); assert g(4)==10 and g(-1)==-5 and g(0)==-2 and (13+2)/3==5
assert [f(3,7)(x) for x in range(4)]==[7,10,13,16] and f(3,7)(10)==37
assert f(3,-1)(2)==5 and f(3,-1)(6)==17 and f(3,-1)(10)==29
a=(Fr(250)-340)/(20-5); b=340-a*5; assert (a,b)==(-6,370) and (b-100)/(-a)==45
u=Fr(4); assert 3*(u-1)+5==3*u+2==14 and 6*Fr("1.5")+5==14 and 6*4+5==29 and 3*9+2==29
m=2; n=8-1-m; assert n==5 and 6*(-1)+2==-4
# Mini
for x in range(-3,4): assert (x-4)*(x+4)-(x-4)**2==8*x-32
assert Fr(-2,3)*Fr(-3,2)==1 and Fr(1,8)*16==2
# Test
assert 2*3-5==1 and [f(3,5)(x) for x in range(4)]==[5,8,11,14]
a=(Fr(13)-4)/(4-1); assert a==3 and 4-a==1 and (Fr(1,3)+Fr(11,3))==4 and 9-5==4
assert 28*45+45==1305 and (Fr(85)-15)/Fr("1.4")==50 and round(85/1.4)==61 and round(100/1.4)==71 and abs(70*1.4-98)<1e-9
assert is_lin([0,1,2,3],[2,5,8,11])[0] and not is_lin([0,1,2,3],[1,2,4,8])[0] and not is_lin([0,1,2,3],[0,1,4,9])[0] and not is_lin([0,1,3,4],[1,3,5,7])[0]
a=(Fr(5)+3)/2; assert a==4 and a*5-3==17 and Fr(5,2)*5==Fr("12.5") and 4*5+3==23
d=6/(Fr(1,4)-Fr(1,6)); assert d==72 and (6-4)*6==12 and 6*6==36 and 4*6==24
x=Fr(6,3); assert 6*x+7==19 and 6*5+7==37 and 6*Fr(4,3)+7==15 and 2*5+7==17 and all(6*t+7==2*(3*t-1)+9 for t in range(5))
a=(Fr(18000)-9000)/(500-200); b=9000-a*200; assert (a,b)==(30,3000) and (a*400+b)/400==Fr("37.5") and Fr(9000,200)==45 and Fr(18000,500)==36
assert f(3,2)(4)==14 and 2*f(3,2)(2)==16
ys=[20,38,56,70,80]; dd=[ys[i+1]-ys[i] for i in range(4)]; assert dd==[18,18,14,10] and Fr(18,10)*60+20==128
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
assert SEC.count('class="sim"')==5 and SEC.count('Bu simülasyon neyi gösteriyor?')==5 and SEC.count('class="hint"')==5
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12

OUT='mat-h05.html'
build({'TITLE':'Matematik 9 · Hafta 5 · Doğrusal Fonksiyon Kavramı','CRUMB':'Matematik · Ünite 2 Nicelikler ve Değişimler · Hafta 5','SUBTITLE':'Fonksiyon, dört temsil ve f(x) = ax + b','PALETTE':PALETTES['mat'],'FOOT':'Fen Lisesi 9 · Matematik · Ünite 2 · Hafta 5','KEY':'ah9-mat-h05','PACKAGE':'Matematik 9 · Ünite 2 · Hafta 5 · Doğrusal fonksiyon kavramı','PAKET':'mat-h05','HAFTA':'5','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'vtDraw();tdInit();pkDraw();dmDraw();bcDraw();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
