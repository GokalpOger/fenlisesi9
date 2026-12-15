import json
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Özdeşlikler: hesabın kısayolları, cebirin şekli</h1>
  <p class="lead">99 × 99 kaç eder? Kâğıtta uzun çarpma ister; ama "100'den 1 eksiğin karesi" diye düşünürsen üç saniyede 9801 bulunur. Bu hafta o kısayolun neden her sayıda işe yaradığını göreceğiz: bir karenin parçalarına bakarak, bir dikdörtgeni kesip yeniden dizerek.</p>
  <div class="card">
    <p>Geçen hafta dağılma özelliğini cebirsel olarak yazdık: a(b + c) = ab + ac. Bu hafta onu iki kez üst üste uygulayıp her yerde karşımıza çıkacak üç eşitlik elde edeceğiz: <b>(a + b)² = a² + 2ab + b²</b>, <b>(a − b)² = a² − 2ab + b²</b> ve <b>a² − b² = (a − b)(a + b)</b>. Bunlar denklem değil, <em>özdeşlik</em>: a ve b yerine hangi sayıyı koyarsan koy doğrudurlar. Bu yüzden hem zihinden hesap yapmaya hem bir ifadeyi çarpanlarına ayırmaya hem de geçen haftalarda gördüğün köklü paydaları temizlemeye yararlar.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Mutfakta kenarı 30 cm olan kare bir tepsi var; bir boy büyüğü 32 cm. Kenar yalnızca 2 cm uzadı; alan kaç cm² arttı? Akla ilk gelen "2² = 4 cm²" cevabı yanlış, hem de çok yanlış: artış 124 cm². Aradaki 120 cm² nereden geliyor? 3. sekmedeki alan modeli bunu bir bakışta gösterecek; 4. sekmede de hesaplayacağız.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 1 · Sayılar)</div>Özdeşlik ile denklemi ayırt etmek · tam kare ((a ± b)²) ve iki kare farkı (a² − b²) özdeşliklerini dağılma özelliğiyle ve alan modeliyle gerekçelendirmek · (a + b)³ açılımını küp modeliyle sezmek · ifadeleri ortak çarpan, gruplama, iki kare farkı ve tam kare yoluyla çarpanlarına ayırmak · özdeşlikleri hızlı hesapta (99², 51 · 49) kullanmak · köklü ifadelerde eşlenikle çarparak paydayı rasyonel yapmak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: dağılma özelliği</b><p>a · (b + c) = a·b + a·c. İki parantezin çarpımında her terim diğer parantezin her terimiyle çarpılır: (a + b)(c + d) = ac + ad + bc + bd. Bu hafta tüm özdeşlikler bu tek kuraldan çıkacak.</p></div>
    <div class="card"><b>Üs kuralları (H1)</b><p>(a·b)² = a²·b², örneğin (3x)² = 9x². (−a)² = a² ama −a² = −(a²): (−3)² = 9, −3² = −9. Üs, yalnızca hemen solundaki sayıya ya da paranteze aittir.</p></div>
    <div class="card"><b>Paydayı rasyonel yapma (H1)</b><p>1/√2 = √2/2. Payda iki terimliyse eşleniğiyle çarparız: (√3 − 1)(√3 + 1) = 3 − 1 = 2. O gün "kökler siliniyor" dedik; bu hafta <em>neden</em> silindiğini göreceğiz: iki kare farkı.</p></div>
    <div class="card"><b>Geçen haftanın son cümlesi</b><p>(√2 + 1)(√2 − 1) = 1 çıkmıştı: iki irrasyonelin çarpımı rasyonel. Bunu sağlayan şey sayıların kendisi değil, ifadenin <em>biçimi</em>: (a + b)(a − b). Biçim aynı kaldıkça a ve b ne olursa olsun sonuç a² − b²'dir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Özdeşlik mi, denklem mi?</h3>
  <p>İki eşitliği karşılaştır: <b>2(x + 3) = 2x + 6</b> ve <b>2x + 3 = 7</b>. Birincisinde x yerine ne koyarsan koy iki taraf eşit çıkar; ikincisi yalnızca x = 2 için doğrudur. Değişkenin <em>her</em> değeri için doğru olan eşitliğe <b>özdeşlik</b>, yalnız bazı değerleri için doğru olana <b>denklem</b> denir. Denklem "x kaç?" diye sorar; özdeşlik "bu iki ifade aynı şeydir" der.</p>
  <div class="box def"><div class="t">Bir özdeşlik nasıl sınanır, nasıl ispatlanır?</div>Geçen haftaki kapalılık kuralı burada da geçerli: <b>tek karşı örnek çürütür, örnekler ispatlamaz.</b> (a + b)² = a² + b² iddiasını a = 1, b = 1 çürütür: 4 ≠ 2. Ama (a + b)² = a² + 2ab + b²'yi on örnekle denemek ispat değildir; ispat, dağılma özelliğiyle cebirsel olarak yapılır (aşağıda) ya da alan modeliyle görülür.</div>

  <h3>3.2 Toplamın karesi: (a + b)² = a² + 2ab + b²</h3>
  <p><b>Cebirsel yol:</b> kare, kendisiyle çarpmadır. Dağılma özelliğini iki kez uygula:</p>
  <div class="formula"><div class="m">(a + b)² = (a + b)(a + b) = a² + ab + ba + b² = a² + 2ab + b²</div><div class="why">Her terim diğer parantezin her terimiyle çarpılır: 2 × 2 = 4 çarpım. ab ile ba aynıdır (çarpmanın değişme özelliği), birleşip 2ab olur.</div></div>
  <p><b>Geometrik yol (alan modeli):</b> kenarı a + b olan bir kare çiz. Kenarları a ve b uzunluğunda iki parçaya böl; kare dört parçaya ayrılır: a × a'lık bir kare, b × b'lik bir kare ve a × b'lik <em>iki</em> dikdörtgen. Toplam alan değişmez: (a + b)² = a² + ab + ab + b².</p>
  <div class="box warn"><div class="t">Tuzak: (a + b)² = a² + b²</div>Bu, matematikte en sık yapılan hatalardan biridir. (3 + 4)² = 7² = 49, ama 3² + 4² = 9 + 16 = 25. Aradaki 24, unutulan iki dikdörtgendir: 2 · 3 · 4 = 24. Üs toplamaya dağılmaz; çarpmaya dağılır: (ab)² = a²b² doğru, (a + b)² = a² + b² yanlış.</div>
  <div class="sim">
    <h3>Alan modeli: kareyi parçala</h3>
    <div class="hint">Önce bir özdeşlik seç, a ve b'yi kaydırıcılarla ayarla, sonra "Parçala" düğmesine bas: kare parçalarına ayrılır ve her parçanın alanı yazılır. "İki kare farkı" modunda, köşesi kesilmiş kareden bir parça dönerek yanına geçer ve bir dikdörtgen oluşur. Fark modlarında b, a'dan küçük tutulur.</div>
    <div class="ctrl">
      <label>Özdeşlik <select id="amMode" style="font:inherit;padding:6px;border-radius:8px"><option value="sum">(a + b)²: toplamın karesi</option><option value="diff">(a − b)²: farkın karesi</option><option value="dos">a² − b²: iki kare farkı</option></select></label>
    </div>
    <div class="ctrl">
      <label>a <input type="range" id="amA" min="2" max="10" value="6"><output id="amAo">6</output></label>
      <label>b <input type="range" id="amB" min="1" max="6" value="3"><output id="amBo">3</output></label>
      <button id="amGo">Parçala</button>
    </div>
    <div class="svgwrap"><svg id="amSvg" viewBox="0 0 400 350" role="img" aria-label="Alan modeli"></svg></div>
    <div class="readout" id="amOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Özdeşliklerin ezber kuralı değil, aynı alanın iki farklı biçimde sayılması olduğunu. (a + b)²'de 2ab terimi gözle görülür iki dikdörtgendir; a ve b'yi ne yaparsan yap, onlar hep oradadır. (a − b)²'de büyük kareden iki şerit çıkarınca köşedeki küçük kare <em>iki kez</em> çıkarılmış olur; bu yüzden + b² ile geri eklenir. İki kare farkında ise hiçbir alan kaybolmadan bir L şekli (a + b) × (a − b) dikdörtgenine dönüşür.</div>

  <h3>3.3 Farkın karesi: (a − b)² = a² − 2ab + b²</h3>
  <p>b yerine −b yazmak yeter: (a + (−b))² = a² + 2a(−b) + (−b)² = a² − 2ab + b². Orta terimin işareti değişti, son terimin işareti <em>değişmedi</em>; çünkü (−b)² = b². Alan modeli de aynı şeyi söyler: a × a karesinden a × b'lik iki şerit çıkarılır, ama iki şeridin kesiştiği b × b köşe iki kez çıkarılmış olduğu için bir kez geri eklenir.</p>
  <div class="formula"><div class="m">(2x − 5)² = (2x)² − 2 · 2x · 5 + 5² = 4x² − 20x + 25</div><div class="why">Önce "birinci terim" 2x'tir, x değil: karesi 4x². Orta terim 2 · (birinci) · (ikinci).</div></div>
  <div class="box warn"><div class="t">İşaret tuzakları</div>
    <ul>
      <li><b>(a − b)² = (b − a)²</b> doğrudur: b − a = −(a − b) ve bir sayının karesiyle negatifinin karesi eşittir. (5 − 2)² = (2 − 5)² = 9.</li>
      <li><b>(−a − b)² = (a + b)²</b> doğrudur: −a − b = −(a + b).</li>
      <li><b>−(a − b)²</b> ile <b>(b − a)²</b> aynı şey <em>değildir</em>: eksi işareti karenin dışında kaldığında sonuç hiçbir zaman pozitif olmaz. −(5 − 2)² = −9.</li>
      <li><b>(a − b)² ≠ a² − b²</b>: (5 − 2)² = 9 ama 25 − 4 = 21.</li>
    </ul></div>

  <h3>3.4 İki kare farkı: a² − b² = (a − b)(a + b)</h3>
  <p>Sağ tarafı dağıt: (a − b)(a + b) = a² + ab − ba − b² = a² − b². Orta terimler bu kez birbirini götürür; geriye yalnız iki kare kalır. Alan modelinde: kenarı a olan kareden kenarı b olan köşe kesilir; kalan L şekli iki dikdörtgene bölünür ve biri döndürülüp öbürünün yanına konunca eni a + b, boyu a − b olan bir dikdörtgen çıkar.</p>
  <div class="formula"><div class="m">x² − 49 = (x − 7)(x + 7) &nbsp;·&nbsp; 9x² − 4y² = (3x − 2y)(3x + 2y)</div><div class="why">Her iki terimin "neyin karesi" olduğunu bul: 9x² = (3x)², 4y² = (2y)². Sonra (fark)(toplam) yaz.</div></div>
  <div class="box def"><div class="t">Neden "kökleri siliyor"?</div>(√a + √b)(√a − √b) = (√a)² − (√b)² = a − b. Çarpımda karekökler yalnızca <em>karesi alınmış</em> olarak kalır; karesi alınmış karekök de kökü yok eder. H1'deki paydayı rasyonel yapma tekniğinin arkasında bu özdeşlik var (3.8).</div>

  <h3>3.5 Hızlı hesap: özdeşlikler zihinde</h3>
  <p>Bir sayıyı "yuvarlak sayıya yakın" diye yazmak, özdeşliği hesap makinesine çevirir.</p>
  <table>
    <tr><th>İşlem</th><th>Yazılış</th><th>Kullanılan özdeşlik</th><th>Sonuç</th></tr>
    <tr><td>99²</td><td>(100 − 1)² = 10000 − 200 + 1</td><td>farkın karesi</td><td>9801</td></tr>
    <tr><td>103²</td><td>(100 + 3)² = 10000 + 600 + 9</td><td>toplamın karesi</td><td>10609</td></tr>
    <tr><td>51 · 49</td><td>(50 + 1)(50 − 1) = 2500 − 1</td><td>iki kare farkı</td><td>2499</td></tr>
    <tr><td>998 · 1002</td><td>(1000 − 2)(1000 + 2) = 1000000 − 4</td><td>iki kare farkı</td><td>999996</td></tr>
    <tr><td>35²</td><td>(30 + 5)² = 900 + 300 + 25</td><td>toplamın karesi</td><td>1225</td></tr>
    <tr><td>101² − 99²</td><td>(101 − 99)(101 + 99) = 2 · 200</td><td>iki kare farkı</td><td>400</td></tr>
  </table>
  <div class="box def"><div class="t">5 ile biten sayıların karesi</div>(10n + 5)² = 100n² + 100n + 25 = 100 · n(n + 1) + 25. Yani 35² için 3 · 4 = 12 yaz, sonuna 25 ekle: 1225. 65² → 6 · 7 = 42 → 4225. Bir "hile" değil, toplamın karesinin sonucu.</div>

  <h3>3.6 (a + b)³ sezgisi: küpü parçala</h3>
  <p>(a + b)³ = (a + b)²(a + b) = (a² + 2ab + b²)(a + b). Dağıtınca a³ + 2a²b + ab² + a²b + 2ab² + b³ = <b>a³ + 3a²b + 3ab² + b³</b>. Geometrik olarak: kenarı a + b olan bir küpün her kenarını a ve b diye bölersen küp <b>8 parçaya</b> ayrılır: bir a × a × a küpü, bir b × b × b küpü, <b>üç</b> tane a × a × b plaka ve <b>üç</b> tane a × b × b çubuk.</p>
  <div class="formula"><div class="m">(a + b)³ = a³ + 3a²b + 3ab² + b³ &nbsp;·&nbsp; 11³ = (10 + 1)³ = 1000 + 300 + 30 + 1 = 1331</div><div class="why">Katsayılar 1, 3, 3, 1. Karede 1, 2, 1 idi. Bu sayılar Pascal üçgeninin satırlarıdır.</div></div>
  <div class="box warn"><div class="t">Tuzak: (a + b)³ = a³ + b³</div>(1 + 2)³ = 27 ama 1 + 8 = 9. Eksik parça 3a²b + 3ab² = 3ab(a + b) = 3 · 1 · 2 · 3 = 18. Fen lisesi notu: b yerine −b koyunca (a − b)³ = a³ − 3a²b + 3ab² − b³ (işaretler +, −, +, − diye dönüşümlü); ve (a − b)³ = −(b − a)³ olduğundan, karedeki "işaret önemsiz" kuralı küpte geçerli değildir.</div>

  <h3>3.7 Çarpanlara ayırma: özdeşliği tersten okumak</h3>
  <p>Özdeşliği soldan sağa okumak <em>açmak</em>, sağdan sola okumak <em>çarpanlarına ayırmaktır</em>. x² + 6x + 9'u görüp (x + 3)² demek, 9801'i görüp 99² demek gibidir. Çarpanlara ayırma ileride denklem çözmenin, kesir sadeleştirmenin ve fonksiyon incelemenin temel aracı olacak.</p>
  <ol class="steps">
    <li><b>Önce ortak çarpan:</b> her terimde ortak olan sayı ve değişkeni paranteze al. 6x² − 9x = 3x(2x − 3).<div class="why">Kontrol için geri dağıt: 3x · 2x = 6x², 3x · (−3) = −9x ✓. Ortak çarpanı tam almazsan (3(2x² − 3x)) ifade eşit kalır ama <em>tamamen</em> ayrılmış olmaz.</div></li>
    <li><b>Terim sayısına bak:</b> 2 terim ve ikisi de kare, araları eksi → iki kare farkı. 3 terim ve baştaki ile sondaki kare → tam kare olabilir. 4 terim → gruplama dene.</li>
    <li><b>Tam kare sınaması:</b> x² + 6x + 9'da √(x²) = x, √9 = 3; orta terim 2 · x · 3 = 6x mi? Evet → (x + 3)². 4x² − 12x + 9: 2 · 2x · 3 = 12x, işaret eksi → (2x − 3)².<div class="why">Orta terim tutmazsa (x² + 5x + 9 gibi) ifade tam kare değildir; o ifadelerle ileriki yıllarda başka yollarla uğraşacaksın.</div></li>
    <li><b>Gruplama:</b> ax + ay + bx + by = a(x + y) + b(x + y) = (x + y)(a + b).<div class="why">Gruplamadan sonra ortaya çıkan ortak parantez (x + y), ikinci kez ortak çarpan olarak dışarı alınır.</div></li>
    <li><b>Bitti mi?</b> Her çarpanı yeniden sına. x⁴ − 16 = (x² − 4)(x² + 4) = (x − 2)(x + 2)(x² + 4).<div class="why">x² + 4 gerçek sayılarda çarpanlarına ayrılmaz: iki kare <em>toplamı</em> için özdeşlik yoktur.</div></li>
  </ol>
  <div class="box warn"><div class="t">Ortak paranteze alırken işaret</div>−2x − 6 = −2(x + 3), −2(x − 3) değil: −2 · 3 = −6 olmalı. Negatif bir çarpanı dışarı alırken parantezin içindeki <em>her</em> işaret değişir. Kontrol yolu hep aynı: geri dağıt. Ayrıca 3x − 3 = 3(x − 1); parantezin içinde 1 kalır, "hiçbir şey" kalmaz.</div>

  <h3>3.8 Köklü ifadelerde eşlenik</h3>
  <p>√a + √b ifadesinin <b>eşleniği</b> √a − √b'dir (ve tersi). İkisinin çarpımı iki kare farkı olduğundan rasyoneldir: a − b. Paydada iki terimli bir köklü ifade varsa, pay ve paydayı eşlenikle çarparız; kesrin değeri değişmez (1 ile çarpmış oluruz), payda rasyonel olur.</p>
  <div class="formula"><div class="m"><span class="frac"><span>1</span><span>√3 − √2</span></span> = <span class="frac"><span>√3 + √2</span><span>(√3 − √2)(√3 + √2)</span></span> = <span class="frac"><span>√3 + √2</span><span>3 − 2</span></span> = √3 + √2</div><div class="why">Payda 1 çıktı. Ondalık kontrol: 1 ÷ 0,3178 ≈ 3,146 ve 1,732 + 1,414 = 3,146 ✓.</div></div>
  <div class="formula"><div class="m">(√5 + √3)² = 5 + 2√15 + 3 = 8 + 2√15</div><div class="why">Tam kare özdeşliği köklerle de çalışır: orta terim 2 · √5 · √3 = 2√15.</div></div>
  <p><b>Fen lisesi:</b> son satırı tersten oku. √(7 + 2√10) gibi bir iç içe kök görürsen, "toplamı 7, çarpımı 10 olan iki sayı" ara: 5 ve 2. O zaman 7 + 2√10 = (√5 + √2)² ve √(7 + 2√10) = √5 + √2. Benzer biçimde, x &gt; y &gt; 0 için √(x + y − 2√(xy)) = √x − √y (büyükten küçüğü çıkar; karekök negatif olamaz).</p>
  <div class="sim">
    <h3>Eşlenik makinesi</h3>
    <div class="hint">Paydası √p ± √q olan bir kesir kur. Makine eşleniği seçer, paydayı iki kare farkıyla rasyonel yapar, kökleri sadeleştirir ve sonucu ondalık olarak sınar. p ya da q tam kare olursa ne değişiyor? p = q iken eksi işareti ne yapıyor?</div>
    <div class="ctrl">
      <label>Pay k <input type="number" id="ejK" value="2" min="1" max="99" style="width:70px"></label>
      <label>p <input type="number" id="ejP" value="5" min="1" max="200" style="width:70px"></label>
      <label>işaret <select id="ejS" style="font:inherit;padding:6px;border-radius:8px"><option value="-">−</option><option value="+">+</option></select></label>
      <label>q <input type="number" id="ejQ" value="3" min="1" max="200" style="width:70px"></label>
      <button id="ejGo">Rasyonel yap</button>
    </div>
    <div class="readout" id="ejOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Eşlenikle çarpmanın bir hile değil, iki kare farkının doğrudan uygulaması olduğunu: payda (√p)² − (√q)² = p − q olur ve kökler kaybolur. Pay ve payda aynı ifadeyle çarpıldığı için kesrin değeri değişmez; ondalık kontrol bunu sayıyla da gösterir. p = q iken √p − √q = 0 olur: sıfıra bölme tanımsızdır, eşlenik de kurtaramaz.</div>

  <h3>3.9 Sık karışan noktalar</h3>
  <div class="grid2">
    <div class="card"><b>Üs dağılır mı?</b><p>Çarpıma dağılır: (3x)² = 9x². Toplama ve çıkarmaya dağılmaz: (x + 3)² ≠ x² + 9. Aradaki fark hep orta terimdir.</p></div>
    <div class="card"><b>−x² ve (−x)²</b><p>x = 3 için −x² = −9, (−x)² = 9. Bir ifadeye negatif sayı koyarken onu mutlaka parantez içinde yaz.</p></div>
    <div class="card"><b>Özdeşlik ≠ denklem</b><p>(x + 1)² = x² + 2x + 1 her x için doğrudur; çözülecek bir şey yoktur. (x + 1)² = x² + 1 ise yalnız x = 0 için doğrudur: bu bir denklemdir.</p></div>
    <div class="card"><b>x² + 9 çarpanlarına ayrılır mı?</b><p>Gerçek sayılarda hayır. x² − 9 = (x − 3)(x + 3) ama x² + 9 için böyle bir yazım yoktur; (x + 3)² = x² + 6x + 9'dur.</p></div>
  </div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Mutfak: tepsi 2 cm büyüyünce alan neden 124 cm² artıyor?</h3>
    <p><b>Durum:</b> Kenarı 30 cm olan kare bir fırın tepsisinin yerine kenarı 32 cm olan tepsi alınıyor. Tarifteki hamur, tepsinin tabanını aynı kalınlıkta kaplayacak; ne kadar fazla hamur gerekir?</p>
    <p><b>Kavramla bağ:</b> Yeni alan (30 + 2)²'dir. Tuzak, bunu 30² + 2² sanmaktır. Alan modelinde 2 cm'lik artış, karenin iki kenarı boyunca uzanan 30 × 2'lik <em>iki</em> şerit ve köşede 2 × 2'lik küçük bir kare ekler.</p>
    <p><b>Hesap:</b> (30 + 2)² = 900 + 2 · 30 · 2 + 4 = 900 + 120 + 4 = 1024 cm². Artış 124 cm²; oran 124/900 ≈ %13,8. Kenar yalnızca %6,7 (2/30) uzadı ama alan yaklaşık iki katı oranında büyüdü.</p>
    <p><b>Sonuç:</b> Hamuru yaklaşık %14 artırmak gerekir. "2 cm büyüdü, biraz fazla yaparım" demek kek yerine ince bir krep verir. Asıl katkıyı 2ab (120 cm²) yapıyor; b² (4 cm²) neredeyse önemsiz.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · İzmit kıyısında bir park: yürüyüş yolunun alanı</h3>
    <p><b>Durum:</b> İzmit'te kıyıdaki bir parkta kenarı 40 m olan kare bir çim alanın çevresine, her yerde 2 m genişliğinde bir yürüyüş yolu yapılacak. Yolu kaplamak için kaç m² taş gerekir?</p>
    <p><b>Kavramla bağ:</b> Yol, iki karenin arasında kalan çerçevedir. Dış karenin kenarı 40 + 2 + 2 = 44 m. Çerçevenin alanı iki kare farkıdır: 44² − 40².</p>
    <p><b>Hesap:</b> 44² − 40² = (44 − 40)(44 + 40) = 4 · 84 = 336 m². Kontrol: 1936 − 1600 = 336 ✓. Sık hata: dört kenar × 40 × 2 = 320 m² demek; köşelerdeki dört tane 2 × 2'lik kare (16 m²) unutulur. Diğer sık hata: 4 × 44 × 2 = 352 m²; bu kez köşeler iki kez sayılır.</p>
    <p><b>Sonuç:</b> 336 m² taş gerekir; fireyle birlikte sipariş biraz fazla verilir. İki kare farkı, köşe hesabını kendiliğinden doğru yapar.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deprem güçlendirmesi: kolon mantolama</h3>
    <p><b>Durum:</b> 1999 depreminden sonra Kocaeli'de birçok eski binanın kolonları güçlendirildi. Yöntemlerden biri <em>mantolama</em>: kare kesitli kolonun her yüzüne yeni donatı ve beton eklenir. 40 cm × 40 cm kesitli bir kolona her yüzden 10 cm beton eklensin.</p>
    <p><b>Kavramla bağ:</b> Yeni kesitin kenarı 40 + 10 + 10 = 60 cm. Eklenen beton kesiti, iki karenin farkıdır: 60² − 40².</p>
    <p><b>Hesap:</b> 60² − 40² = (60 − 40)(60 + 40) = 20 · 100 = 2000 cm². Kesit alanı 1600 cm²'den 3600 cm²'ye çıkar: 3600/1600 = 2,25 kat. Kolon boyu 3 m (300 cm) ise eklenen beton hacmi 2000 · 300 = 600 000 cm³ = 0,6 m³.</p>
    <p><b>Sonuç:</b> Kenar 1,5 katına çıkınca kesit 1,5² = 2,25 katına çıkar. Kolonun taşıyabileceği yük kabaca kesit alanıyla arttığı için mantolama küçük görünen bir kalınlık artışıyla büyük kazanç sağlar. (Gerçek projelerde donatı ve beton sınıfı da hesaba girer; burada yalnızca alan hesabını yaptık.)</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Bisiklet: hız %10 artınca hava direnci neden %21 artar?</h3>
    <p><b>Durum:</b> Düz yolda bisiklet sürerken karşılaştığın hava direnci, yaklaşık olarak hızın karesiyle orantılıdır. Bir bisikletli 20 km/sa'ten 22 km/sa'e çıkıyor.</p>
    <p><b>Kavramla bağ:</b> Direnç v² ile orantılıysa yeni direnç / eski direnç = (22/20)² = (1 + 0,1)². Toplamın karesi: (1 + x)² = 1 + 2x + x².</p>
    <p><b>Hesap:</b> (1 + 0,1)² = 1 + 0,2 + 0,01 = 1,21. Kontrol: 22² = 484, 20² = 400, 484/400 = 1,21 ✓. Direnç %21 artar: %10 değil (en sık hata), %20 de değil (x² unutulmuş).</p>
    <p><b>Sonuç:</b> Küçük x için x² çok küçüktür, bu yüzden (1 + x)² ≈ 1 + 2x yaklaşımı iş görür: "%3 daha hızlı → yaklaşık %6 daha fazla direnç". Bisikletliler hızı biraz artırmanın neden bu kadar yorduğunu bu özdeşlikle açıklar. (Pedal gücü ise v³ ile artar; (1,1)³ = 1,331, yani %33.)</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Özdeşlik makinesi</h3>
    <div class="hint">Listeden bir eşitlik seç: bazıları gerçek özdeşlik, bazıları sık yapılan hataların "sahte özdeşlikleri". a ve b'yi kaydır (negatif değerleri de dene). Üst çubuk sol tarafın değerini, alt çubuk sağ taraftaki terimleri tek tek gösterir; terimler sayı doğrusunda yerine oturur. Negatif terim geri yürür. İki çubuğun ucu her değerde aynı yerde bitiyorsa eşitlik özdeşlik adayıdır; bir kez bile ayrılırsa sahte.</div>
    <div class="ctrl"><label>Eşitlik <select id="imSel" style="font:inherit;padding:6px;border-radius:8px;max-width:300px"></select></label></div>
    <div class="ctrl">
      <label>a <input type="range" id="ima" min="-6" max="6" value="3"><output id="imao">3</output></label>
      <label>b <input type="range" id="imb" min="-6" max="6" value="2"><output id="imbo">2</output></label>
    </div>
    <div class="svgwrap"><svg id="imSvg" viewBox="0 0 480 200" role="img" aria-label="Terimlerin sayı doğrusunda toplanması"></svg></div>
    <div class="readout" id="imOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Sahte özdeşliklerin nerede "kaçak verdiğini". (a + b)² = a² + b²'de alt çubuk hep 2ab kadar kısa ya da uzun kalır; yalnız a ya da b sıfırken uçlar buluşur. Negatif a veya b ile oynayınca orta terimin işaretinin nasıl değiştiğini, ama karelerin hep pozitif kaldığını görürsün. −(a − b)² = (b − a)² gibi işaret hatalarında iki çubuk sıfırın iki ayrı yanına düşer.</div>
  <div class="sim">
    <h3>Hızlı hesap yarışı</h3>
    <div class="hint">10 işlem, süre tutuluyor. Hesap makinesi yok: her sayıyı yuvarlak bir sayıya yakın yaz ve uygun özdeşliği kullan. Cevabı yaz, Enter'a bas; bir kez daha Enter sonraki soruya geçirir. Her sorudan sonra kısayol gösterilir; sonunda toplam süreni ve hangi özdeşliği kaç kez kullandığını görürsün.</div>
    <div id="hh"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Özdeşliğin bir hesap stratejisi olduğunu. 51 · 49'u uzun çarpmayla yapmak dört çarpım ve bir toplama ister; iki kare farkıyla bir kare ve bir çıkarma yeter. İlk turda yavaş olman normal; ikinci turda süren kısalıyorsa özdeşliği "görmeye" başlamışsın demektir.</div>
  <div class="sim">
    <h3>Çarpanlara ayırma avcısı</h3>
    <div class="hint">Her ifade için <em>tamamen</em> çarpanlarına ayrılmış biçimi seç. Çeldiriciler gerçek hatalardan: işareti unutulmuş ortak çarpan, eksik bırakılmış ayırma, tam kare ile iki kare farkının karıştırılması. Emin değilsen seçeneği geri dağıtarak sına.</div>
    <div id="cagame"></div>
    <div class="ctrl"><button id="caReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Çarpanlara ayırmanın iki ayrı denetimi olduğunu: <b>eşitlik</b> (geri dağıtınca aynı ifade çıkıyor mu?) ve <b>tamlık</b> (çarpanlardan biri hâlâ ayrılabiliyor mu?). 4x(x − 2) ile 4(x² − 2x) eşittir ama yalnız ilki tamamen ayrılmıştır; x⁴ − 16'da ilk adımdan sonra durmak da aynı türden eksikliktir.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Özdeşlik makinesinde (a − b)² = a² − b² eşitliğinin doğru çıktığı a, b değerlerini bul. Bu değerlerin ortak özelliği ne? &nbsp; 2) Hızlı hesap yarışında en çok zaman alan soru hangisiydi, hangi özdeşlikle daha hızlı yapılabilirdi? &nbsp; 3) Avcıda yanıldığın ifadeyi geri dağıtarak hatanın tam olarak hangi terimde olduğunu yaz.</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · (2x − 3)² ifadesini aç</h3>
    <ol class="steps"><li>Birinci terim 2x, ikinci terim 3; farkın karesi: (birinci)² − 2 · (birinci) · (ikinci) + (ikinci)².<div class="why">Formülü "a ve b" değil "birinci ve ikinci terim" diye okumak, 2x gibi katsayılı terimlerde hatayı önler.</div></li><li>(2x)² = 4x²; 2 · 2x · 3 = 12x; 3² = 9.<div class="why">(2x)² = 2² · x² = 4x²: üs çarpıma dağılır. 2x² yazmak sık yapılan hatadır.</div></li><li>Sonuç: <b>4x² − 12x + 9</b>.<div class="why">Kontrol: x = 1 için sol (2 − 3)² = 1, sağ 4 − 12 + 9 = 1 ✓. (Tek değer ispat değildir ama hatayı yakalar.)</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · 103² ve 47 · 53 işlemlerini zihinden yap</h3>
    <ol class="steps"><li>103 = 100 + 3 → 103² = 100² + 2 · 100 · 3 + 3² = 10000 + 600 + 9 = <b>10609</b>.<div class="why">Yuvarlak sayının karesi ve 2ab kolay; b² küçük.</div></li><li>47 ve 53, 50'nin iki yanında eşit uzaklıkta: 47 · 53 = (50 − 3)(50 + 3) = 50² − 3² = 2500 − 9 = <b>2491</b>.<div class="why">İki sayının ortalaması yuvarlak bir sayıysa iki kare farkı ara: ortalama² − (yarı fark)².</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Tamamen çarpanlarına ayır: a) 12x² − 27 &nbsp; b) x³ − 6x² + 9x</h3>
    <ol class="steps"><li>a) Önce ortak çarpan: 12 ve 27'nin ortak böleni 3 → 3(4x² − 9).<div class="why">Ortak çarpanı almadan 12x² − 27'ye iki kare farkı uygulanamaz: 12 ve 27 tam kare değil.</div></li><li>4x² − 9 = (2x)² − 3² → <b>3(2x − 3)(2x + 3)</b>.</li><li>b) Ortak çarpan x: x(x² − 6x + 9). Parantez tam kare mi? √(x²) = x, √9 = 3, 2 · x · 3 = 6x ✓, işaret eksi → <b>x(x − 3)²</b>.<div class="why">Kontrol: x = 1 için sol 1 − 6 + 9 = 4, sağ 1 · (−2)² = 4 ✓.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · a + b = 7 ve a · b = 10 ise a² + b² ve (a − b)² kaçtır?</h3>
    <ol class="steps"><li>(a + b)² = a² + 2ab + b² → 49 = a² + b² + 20 → <b>a² + b² = 29</b>.<div class="why">a ve b'yi tek tek bulmaya gerek yok; özdeşlik toplam ile çarpımı kareler toplamına bağlar.</div></li><li>(a − b)² = a² − 2ab + b² = 29 − 20 = <b>9</b>.<div class="why">Aynı a² + b², bu kez 2ab çıkarılarak kullanıldı. Kontrol: a = 5, b = 2 → 25 + 4 = 29, (5 − 2)² = 9 ✓.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · <span class="frac"><span>1</span><span>√5 − √3</span></span> + <span class="frac"><span>1</span><span>√5 + √3</span></span> toplamını bul</h3>
    <ol class="steps"><li>Ortak payda: (√5 − √3)(√5 + √3) = 5 − 3 = 2.<div class="why">İki payda birbirinin eşleniği; çarpımları iki kare farkı, kökler kaybolur.</div></li><li>Paylar: (√5 + √3) + (√5 − √3) = 2√5.<div class="why">Birinci kesrin payı ikinci paydayla, ikincininki birinci paydayla genişletildi. √3'ler zıt işaretli olduğu için birbirini götürür.</div></li><li>Toplam: 2√5 / 2 = <b>√5</b>.<div class="why">Ondalık kontrol: 1/0,5040 + 1/3,9681 ≈ 1,9841 + 0,2520 = 2,2361 ≈ √5 ✓.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · x + <span class="frac"><span>1</span><span>x</span></span> = 3 ise x² + <span class="frac"><span>1</span><span>x²</span></span> ve x³ + <span class="frac"><span>1</span><span>x³</span></span> kaçtır?</h3>
    <ol class="steps"><li>Toplamın karesi: (x + 1/x)² = x² + 2 · x · (1/x) + 1/x² = x² + 2 + 1/x². Öyleyse 9 = x² + 1/x² + 2 → <b>x² + 1/x² = 7</b>.<div class="why">Orta terim 2 · x · (1/x) = 2 sabittir; bu sorulardaki "sihir" budur.</div></li><li>Toplamın küpü: (x + 1/x)³ = x³ + 3x²(1/x) + 3x(1/x²) + 1/x³ = x³ + 1/x³ + 3(x + 1/x).<div class="why">3x²·(1/x) = 3x ve 3x·(1/x²) = 3/x; ikisi birlikte 3(x + 1/x).</div></li><li>27 = x³ + 1/x³ + 3 · 3 → <b>x³ + 1/x³ = 18</b>.<div class="why">Kontrol: x = (3 + √5)/2 ≈ 2,618 için x³ ≈ 17,944 ve 1/x³ ≈ 0,056; toplam 18 ✓. Aynı yol a + b ve ab bilinirken a³ + b³ = (a + b)³ − 3ab(a + b) formülünü verir.</div></li></ol></div>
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
    <div class="card"><b>Tam kare</b>(a + b)² = a² + 2ab + b²; (a − b)² = a² − 2ab + b². Alan modeli: dört parça, iki tanesi ab. (a − b)² = (b − a)². Küp: (a + b)³ = a³ + 3a²b + 3ab² + b³.</div>
    <div class="card"><b>İki kare farkı</b>a² − b² = (a − b)(a + b). L şekli dikdörtgene döner. Hızlı hesap: 51 · 49 = 50² − 1; 101² − 99² = 2 · 200. İki kare <em>toplamı</em> ayrılmaz.</div>
    <div class="card"><b>Çarpanlara ayırma sırası</b>1) Ortak çarpan (işarete dikkat) 2) 2 terim → iki kare farkı; 3 terim → tam kare (orta terim = 2 · √ilk · √son); 4 terim → gruplama 3) Her çarpanı yeniden sına; geri dağıtarak kontrol et.</div>
    <div class="card"><b>Eşlenik ve hızlı hesap</b>(√a + √b)(√a − √b) = a − b: paydayı eşlenikle çarp. 99² = (100 − 1)²; 35² = 3 · 4 | 25. x + 1/x verilirse karesini al: orta terim 2.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>(a + b)² = a² + b² yazmak: (3 + 4)² = 49, 9 + 16 = 25. Unutulan 2ab = 24.</li>
    <li>Farkın karesinde son terimin işaretini eksi yapmak: (x − 5)² = x² − 10x <b>+</b> 25, "− 25" değil.</li>
    <li>Katsayılı terimin karesini eksik almak: (3x)² = 9x², 3x² değil; (2x − 1)²'de ilk terim 4x².</li>
    <li>Negatif ortak çarpanı dışarı alırken içerideki işaretleri değiştirmemek: −4x − 8 = −4(x + 2), −4(x − 2) değil.</li>
    <li>Çarpanlara ayırmayı yarıda bırakmak: 2x³ − 18x = 2x(x² − 9) "bitti" sanmak; doğrusu 2x(x − 3)(x + 3).</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta Ünite 1'in (Sayılar) son konusunu bitirdin. Sırada <b>Ara Değerlendirme 1</b> var: üslü ve köklü ifadeler (H1), gerçek sayı aralıkları (H2), sayı kümeleri ve işlem özellikleri (H3) ve özdeşlikler (H4) birlikte, daha çok adımlı sorularla. Hazırlık için her haftanın "Sık yapılan 5 hata" listesine dön; örneğin 1/(√3 − 1) ifadesini (H1 + H4) ya da "(√2 + 1)² rasyonel midir?" sorusunu (H3 + H4) kendin çöz. Ara değerlendirmeden sonra Ünite 2'ye geçiyoruz: <b>doğrusal fonksiyonlar</b>, f(x) = ax + b. Orada "her x için doğru" (özdeşlik) ile "bazı x için doğru" (denklem) ayrımı yeniden karşına çıkacak: iki fonksiyonun eşitliği bir özdeşliktir, grafiklerinin kesiştiği nokta ise bir denklemin çözümüdür.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> 0,363636… devirli ondalık sayısının kesir olarak en sade biçimi hangisidir?","o":["4/11","36/100","9/25","36/90"],"a":0,"e":"x = 0,(36) → 100x − x = 36 → x = 36/99 = 4/11. 36/100 = 9/25 = 0,36 sonludur; 36/90 = 0,4'tür. Devirli için payda 99."},
 {"s":"<span class='tag'>2 hafta önce</span> A = (−1, 4] ve B = [2, 7) ise A ∖ B (A fark B) hangisidir?","o":["(−1, 2)","(−1, 2]","(4, 7)","[2, 4]"],"a":0,"e":"A'dan B'nin elemanlarını çıkar: 2 dahil olmak üzere 2'den büyükler gider. Geriye −1'den büyük, 2'den küçük sayılar kalır: (−1, 2). 2, B'de olduğu için farkta yer almaz. [2, 4] kesişimdir."},
 {"s":"<span class='tag'>H1 köprüsü</span> 1/(√5 − 2) ifadesinin paydası rasyonel yapılmış biçimi hangisidir?","o":["√5 + 2","√5 − 2","(√5 + 2)/3","(√5 + 2)/9"],"a":0,"e":"Pay ve paydayı eşlenik √5 + 2 ile çarp: payda (√5)² − 2² = 5 − 4 = 1. Sonuç √5 + 2. Paydayı 5 + 4 = 9 ya da 5 − 2 = 3 sanmak, iki kare farkını yanlış uygulamaktır; bu hafta bunun nedenini göreceğiz."}]
QUIZ_L=[
 {"s":"x² + kx + 49 ifadesi bir tam karedir ve k &gt; 0'dır. k kaçtır?","o":['14','7','49','98'],"a":0,"e":"(x + 7)² = x² + 2 · x · 7 + 7² = x² + 14x + 49, yani k = 14 (k &gt; 0 olduğu için −14 alınmaz). 7, orta terimi 2ab yerine ab sanmaktır; 49 orta terimin katsayısını son terimle karıştırmaktır; 98 ise 2 · 49'dur."},
 {"s":"(3a − 2)² ifadesinin açılımı hangisidir?","o":["9a² − 12a + 4","9a² − 4","9a² − 12a − 4","3a² − 12a + 4"],"a":0,"e":"(3a)² − 2 · 3a · 2 + 2² = 9a² − 12a + 4. Son terim (−2)² = +4'tür; −4 işaret hatası. 3a² ise (3a)²'yi eksik almaktır. 9a² − 4 orta terimi unutup iki kare farkı sanmaktır."},
 {"s":"x² − 49 ifadesinin çarpanlarına ayrılmış biçimi hangisidir?","o":["(x − 7)(x + 7)","(x − 7)²","(x + 7)²","(x − 49)(x + 1)"],"a":0,"e":"İki kare farkı: x² − 7² = (x − 7)(x + 7). (x − 7)² = x² − 14x + 49 ve (x + 7)² = x² + 14x + 49 üç terimlidir; (x − 49)(x + 1) = x² − 48x − 49."},
 {"s":"6x² − 15x ifadesinin <b>tamamen</b> çarpanlarına ayrılmış biçimi hangisidir?","o":["3x(2x − 5)","3(2x² − 5x)","3x(2x + 5)","3x(2x − 15)"],"a":0,"e":"Ortak çarpan 3x: 6x² = 3x · 2x, −15x = 3x · (−5). 3(2x² − 5x) eşittir ama x ortak çarpanı içeride kalmış, tamamen ayrılmamış. 3x(2x + 5) işaret hatası; 3x(2x − 15) ise −15x'i 3x'e bölmeyi unutmaktır (geri dağıtınca −45x)."},
 {"s":"51 · 49 çarpımını zihinden hesaplamanın en kısa yolu ve sonucu hangisidir?","o":["50² − 1² = 2499","50² + 1² = 2501","50² − 2 · 50 + 1 = 2401","51² − 49² = 200"],"a":0,"e":"51 · 49 = (50 + 1)(50 − 1) = 50² − 1² = 2500 − 1 = 2499. 2501 işaret hatası; 2401 = 49² (farkın karesiyle karıştırma); 51² − 49² ise farklı bir işlemdir (= 2 · 100 = 200)."},
 {"tag":'bağlam',"s":"Kocaeli'de bir okul bahçesindeki kenarı 25 m olan kare oyun alanının çevresine her yerde aynı genişlikte kauçuk zemin dökülecektir. Genişlik 1 m yerine 2 m seçilirse kauçuk zeminin alanı için hangisi doğrudur?","o":['İki katından biraz fazla olur (104 m² → 216 m²)','Tam iki katına çıkar (104 m² → 208 m²)','Dört katına çıkar (104 m² → 416 m²)','Değişmez; dış kenar büyüse de iç alan aynı kalır'],"a":0,"e":'1 m: 27² − 25² = 2 · 52 = 104 m². 2 m: 29² − 25² = 4 · 54 = 216 m². Genel olarak (25 + 2g)² − 25² = 100g + 4g²: kenar şeritleri (100g) genişlikle doğru orantılı artar, köşelerdeki 4g² ise dört katına çıkar. Bu yüzden alan tam iki katından 8 m² fazladır. Dört kat demek alanın tamamını genişliğin karesiyle orantılı sanmaktır.'},
 {"s":"a − b = 4 ve a · b = 5 ise a² + b² kaçtır?","o":["26","6","21","16"],"a":0,"e":"(a − b)² = a² − 2ab + b² → 16 = a² + b² − 10 → a² + b² = 26. 6 sonucu 16 − 10 (işaret hatası), 21 sonucu 16 + 5 (2 katsayısı unutulmuş), 16 ise (a − b)² = a² + b² sanmaktır. Kontrol: a = 5, b = 1 → 25 + 1 = 26."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Düz yolda bir bisikletliye etki eden hava direnci, yaklaşık olarak hızın karesiyle doğru orantılıdır.<br>Bir bisikletli hızını %10 artırırsa hava direnci yaklaşık yüzde kaç artar?","o":["%21","%10","%20","%100"],"a":0,"e":"Yeni/eski = (1,1)² = (1 + 0,1)² = 1 + 0,2 + 0,01 = 1,21 → %21 artış. %10 kareyi hiç hesaba katmamak; %20 ise x² = 0,01 terimini unutmaktır (yaklaşım 1 + 2x)."},
 {"s":"(a + b)² = a² + b² eşitliği aşağıdaki durumlardan hangisinde <b>kesinlikle</b> doğrudur?","o":["a · b = 0 ise","a = b ise","a ve b pozitif ise","a + b = 1 ise"],"a":0,"e":"(a + b)² − (a² + b²) = 2ab. Eşitlik için 2ab = 0, yani a = 0 ya da b = 0 olmalı. a = b = 1 için 4 ≠ 2; pozitiflik ya da a + b = 1 de 2ab'yi sıfır yapmaz. Bu eşitlik bir özdeşlik değil, bir denklemdir."},
 {"s":"<span class='frac'><span>1</span><span>√7 − √5</span></span> − <span class='frac'><span>1</span><span>√7 + √5</span></span> işleminin sonucu kaçtır?","o":["√5","√7","2√5","√7 − √5"],"a":0,"e":"Ortak payda (√7 − √5)(√7 + √5) = 7 − 5 = 2. Pay: (√7 + √5) − (√7 − √5) = 2√5. Sonuç 2√5/2 = √5. √7 sonucu payda √7'lerin birbirini götürdüğünü gözden kaçırmaktır; 2√5 paydayı 1 sanmaktır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Deprem güçlendirmesinde kullanılan mantolama yönteminde, kare kesitli bir kolonun dört yüzünün her birine eşit kalınlıkta beton eklenir.<br>Kenarı x cm olan kare kesitli bir kolonun her yüzüne 10 cm beton eklenince kesit alanı 2400 cm² artıyor. x kaçtır?","o":["50","60","70","115"],"a":0,"e":"Yeni kenar x + 20. (x + 20)² − x² = 40x + 400 = 2400 → 40x = 2000 → x = 50. 60 sonucu 400'ü (köşelerdeki b² parçalarını) unutmaktır; 70 sonucu +400 yerine −400 yazmaktır; 115 ise kenarı x + 10 alıp (20x + 100 = 2400) her yüzden ekleneni bir kez saymaktır."},
 {"s":"a + b = 4 ve a · b = 3 ise a³ + b³ kaçtır?","o":["28","64","52","100"],"a":0,"e":"(a + b)³ = a³ + b³ + 3ab(a + b) → 64 = a³ + b³ + 3 · 3 · 4 = a³ + b³ + 36 → a³ + b³ = 28. Kontrol: a = 1, b = 3 → 1 + 27 = 28. 64, (a + b)³ = a³ + b³ tuzağı; 52, 3ab'yi (a + b) ile çarpmayı unutmak (64 − 12); 100 işaret hatası (64 + 36)."},
 {"open":True,"s":"Bir öğrenci \"(x − 3)² = x² − 9\" yazmıştır. a) Bu eşitliğin özdeşlik olmadığını bir karşı örnekle göster. b) Hatanın kaynağını açıkla ve doğru açılımı yaz. c) Eşitlik hangi x değeri için doğrudur?","ans":"a) x = 0: sol (−3)² = 9, sağ −9; eşit değil. b) Üs çıkarmaya dağılmaz; (x − 3)² = (x − 3)(x − 3) = x² − 6x + 9. Öğrenci −6x orta terimini unutmuş ve (−3)² = +9'u −9 yazmış (iki kare farkıyla karıştırmış). c) x² − 6x + 9 = x² − 9 → −6x = −18 → x = 3: yalnız bu değerde doğru, yani bu bir denklemdir.","e":"Karşı örnek + hatanın iki kaynağı (orta terim, işaret) + x = 3 beklenir."},
 {"open":True,"s":"n tek bir doğal sayı ise n² − 1 sayısının 8'e tam bölündüğünü iki kare farkı özdeşliğini kullanarak gerekçelendir. (İpucu: n² − 1 = (n − 1)(n + 1) ve n tek ise n − 1 ile n + 1 ardışık iki çift sayıdır.)","ans":"n² − 1 = (n − 1)(n + 1). n tek → n − 1 ve n + 1 ardışık iki çift sayı. Ardışık iki çift sayıdan biri 4'ün katıdır (2k ve 2k + 2'den biri 4'e bölünür), öteki en az 2'nin katıdır. Çarpım 4 · 2 = 8'in katıdır. Örnek: n = 7 → 6 · 8 = 48 = 8 · 6.","e":"Çarpanlara ayırma + iki ardışık çiftten birinin 4'ün katı olduğu gerekçesi beklenir; örnek tek başına yetmez."}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- yardımcılar --- */
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b];}return a;}
function fmtN(v){if(v==null||!isFinite(v))return 'tanımsız';if(Number.isInteger(v))return String(v).replace('-','−');return (Math.round(v*10000)/10000).toString().replace('.',',').replace('-','−');}
const pn=v=>v<0?'('+fmtN(v)+')':fmtN(v);
/* --- Alan modeli --- */
let AM={t:0,target:0,raf:null};
function amVals(){const mode=$('#amMode').value;let a=+$('#amA').value,b=+$('#amB').value;if(mode!=='sum'&&b>=a){b=a-1;$('#amB').value=b;}$('#amAo').value=a;$('#amBo').value=b;return {mode,a,b};}
function amDraw(){const {mode,a,b}=amVals();const t=AM.t;const svg=$('#amSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),okc=css('--ok'),bad=css('--bad');
  const ext=mode==='diff'?a:a+b,u=250/ext,X0=60,Y0=50,G=26*t;
  const R=(x,y,w,h,fill,lab,dx,dy,op)=>{const g=el('g',{transform:'translate('+(dx||0)+','+(dy||0)+')'});g.appendChild(el('rect',{x:X0+x*u,y:Y0+y*u,width:w*u,height:h*u,fill,'fill-opacity':op||.85,stroke:ink,'stroke-width':1.5}));if(lab&&w*u>30&&h*u>18)g.appendChild(el('text',{x:X0+(x+w/2)*u,y:Y0+(y+h/2)*u+5,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:'#fff'},lab));svg.appendChild(g);return g;};
  const T=(x,y,s,col)=>svg.appendChild(el('text',{x,y,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:col||ink2},s));
  const sq=n=>n*n;let h='';
  if(mode==='sum'){
    R(0,0,a,a,nv,'a²',-G,-G);R(a,0,b,a,gd,'ab',G,-G);R(0,a,a,b,gd,'ab',-G,G);R(a,a,b,b,okc,'b²',G,G);
    T(X0+a*u/2-G,Y0-10-G,'a = '+a);T(X0+(a+b/2)*u+G,Y0-10-G,'b = '+b);T(X0-28-G,Y0+a*u/2-G,'a');T(X0-28-G,Y0+(a+b/2)*u+G,'b');
    h='<b>(a + b)² = a² + 2ab + b²</b><br>('+a+' + '+b+')² = '+sq(a+b)+' &nbsp;=&nbsp; <span style="color:var(--navy2)">'+sq(a)+'</span> + <span style="color:var(--gold)">2 · '+(a*b)+'</span> + <span style="color:var(--ok)">'+sq(b)+'</span> = '+(sq(a)+2*a*b+sq(b))+'<br><span style="color:var(--ink2)">İki sarı dikdörtgeni unutursan a² + b² = '+(sq(a)+sq(b))+' bulursun: '+(2*a*b)+' eksik.</span>';
  }else if(mode==='diff'){
    svg.appendChild(el('rect',{x:X0,y:Y0,width:a*u,height:a*u,fill:'none',stroke:ink,'stroke-width':2,'stroke-dasharray':'6 4'}));
    R(0,0,a-b,a-b,nv,'(a−b)²');
    R(a-b,0,b,a,bad,'ab',G,0,.45);R(0,a-b,a,b,bad,'ab',0,G,.45);
    if(t>.5){const g=R(a-b,a-b,b,b,okc,'+b²',G*1.6,G*1.6,.9);g.setAttribute('opacity',(t-.5)*2);}
    T(X0-30,Y0+a*u/2+5,'a = '+a);T(X0+(a-b/2)*u+G,Y0-12,'b = '+b);
    h='<b>(a − b)² = a² − 2ab + b²</b><br>('+a+' − '+b+')² = '+sq(a-b)+' &nbsp;=&nbsp; '+sq(a)+' − <span style="color:var(--bad)">2 · '+(a*b)+'</span> + <span style="color:var(--ok)">'+sq(b)+'</span> = '+(sq(a)-2*a*b+sq(b))+'<br><span style="color:var(--ink2)">Büyük kareden iki kırmızı şerit (a · b) çıkarılınca köşedeki b² iki kez çıkarılmış olur (koyu bölge); bir kez geri eklenir. "Parçala" ile şeritleri ayır.</span>';
  }else{
    svg.appendChild(el('rect',{x:X0,y:Y0,width:a*u,height:a*u,fill:'none',stroke:ink2,'stroke-width':1.5,'stroke-dasharray':'6 4'}));
    svg.appendChild(el('rect',{x:X0+(a-b)*u,y:Y0+(a-b)*u,width:b*u,height:b*u,fill:css('--bg'),stroke:bad,'stroke-width':1.5,'stroke-dasharray':'4 3'}));
    if(b*u>40&&t<.95)T(X0+(a-b/2)*u,Y0+(a-b/2)*u+5,'−b²',bad);
    R(0,0,a,a-b,nv,'a · (a − b)');
    const w=a-b,hh=b,cx0=X0+(w/2)*u,cy0=Y0+(a-b+hh/2)*u,cx1=X0+(a+hh/2)*u,cy1=Y0+(w/2)*u;
    const cx=cx0+(cx1-cx0)*t,cy=cy0+(cy1-cy0)*t;
    const g=el('g',{transform:'translate('+cx+','+cy+') rotate('+(90*t)+') translate('+(-w*u/2)+','+(-hh*u/2)+')'});
    g.appendChild(el('rect',{x:0,y:0,width:w*u,height:hh*u,fill:gd,'fill-opacity':.85,stroke:ink,'stroke-width':1.5}));
    if(w*u>40&&hh*u>18)g.appendChild(el('text',{x:w*u/2,y:hh*u/2+5,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:'#fff'},'b · (a − b)'));svg.appendChild(g);
    if(t>.95){T(X0+(a+b)*u/2,Y0-12,'a + b = '+(a+b),nv);T(X0-30,Y0+(a-b)*u/2+5,'a − b',nv);}else{T(X0+a*u/2,Y0-12,'a = '+a);T(X0-30,Y0+(a-b/2)*u+5,'b = '+b);}
    h='<b>a² − b² = (a − b)(a + b)</b><br>'+a+'² − '+b+'² = '+sq(a)+' − '+sq(b)+' = '+(sq(a)-sq(b))+' &nbsp;=&nbsp; ('+a+' − '+b+')('+a+' + '+b+') = '+(a-b)+' · '+(a+b)+' = '+((a-b)*(a+b))+'<br><span style="color:var(--ink2)">Köşesi kesilmiş kareyi iki dikdörtgene ayır; sarı parçayı döndürüp mavinin yanına koy: eni a + b, boyu a − b olan dikdörtgen. Hiçbir alan kaybolmadı.</span>';
  }
  $('#amOut').innerHTML=h;}
function amAnim(){AM.target=AM.target?0:1;$('#amGo').textContent=AM.target?'Birleştir':'Parçala';if(AM.raf){cancelAnimationFrame(AM.raf);AM.raf=null;}
  if(!motionOn()){AM.t=AM.target;amDraw();return;}
  const t0=performance.now(),from=AM.t,to=AM.target;const step=now=>{const k=Math.min(1,(now-t0)/900),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;AM.t=from+(to-from)*e;amDraw();if(k<1)AM.raf=requestAnimationFrame(step);else AM.raf=null;};AM.raf=requestAnimationFrame(step);}
$('#amGo').onclick=amAnim;['#amMode','#amA','#amB'].forEach(s=>$(s).addEventListener('input',amDraw));
/* --- Eşlenik makinesi --- */
function sqf(n){let m=1,r=n;for(let k=2;k*k<=r;k++){while(r%(k*k)===0){r/=k*k;m*=k;}}return [m,r];}
function rs(n){const [m,r]=sqf(n);return r===1?String(m):(m>1?m:'')+'√'+r;}
const FR=(p,q)=>'<span class="frac"><span>'+p+'</span><span>'+q+'</span></span>';
function ejRun(){const out=$('#ejOut');const k=Math.max(1,Math.floor(+$('#ejK').value||1)),p=Math.max(1,Math.floor(+$('#ejP').value||1)),q=Math.max(1,Math.floor(+$('#ejQ').value||1)),s=$('#ejS').value,c=s==='-'?'+':'−',sg=s==='-'?'−':'+';
  const den0=s==='-'?Math.sqrt(p)-Math.sqrt(q):Math.sqrt(p)+Math.sqrt(q);
  let h='<b>'+FR(k,'√'+p+' '+sg+' √'+q)+'</b><br>';
  const [m1,r1]=sqf(p),[m2,r2]=sqf(q);
  const fracOut=(n,r,dn)=>{const g=gcd(n,dn);n/=g;dn/=g;if(dn<0){n=-n;dn=-dn;}const ns=r===1?fmtN(n):(n===1?'':n===-1?'−':fmtN(n))+'√'+r;return n===0?'0':(dn===1?ns:FR(ns,dn));};
  if(p===q){if(s==='-'){out.innerHTML=h+'p = q olduğundan payda √'+p+' − √'+q+' = 0. Sıfıra bölme tanımsızdır; eşlenikle çarpmak da 0 · (…) = 0 verir, kurtarmaz.';return;}
    out.innerHTML=h+'p = q: payda √'+p+' + √'+p+' = 2√'+p+'. Eşleniği √'+p+' − √'+p+' = 0 olurdu; kesri 0/0 yapacağı için <b>eşlenik kullanılamaz</b>. Tek terimli paydada olduğu gibi √'+p+' ile genişlet: '+FR(k+'√'+p,'2 · '+p)+' = <b>'+fracOut(k*m1,r1,2*p)+'</b>';return;}
  h+='1) Eşlenik: √'+p+' '+c+' √'+q+'. Pay ve paydayı bununla çarp (kesri 1 ile çarpmış oluruz).<br>';
  const d=p-q;
  h+='2) Payda: (√'+p+')² − (√'+q+')² = '+p+' − '+q+' = <b>'+fmtN(d)+'</b> &nbsp;<span style="color:var(--ink2)">(iki kare farkı: kökler silindi)</span><br>';
  const A=rs(p),B=rs(q);let res;
  if(r1===r2){const co=c==='+'?m1+m2:m1-m2;res=fracOut(k*co,r1,d);}
  else{const g=gcd(k,Math.abs(d));let kk=k/g,dd=d/g,inner=A+' '+c+' '+B,neg=dd<0;if(neg){dd=-dd;if(c==='−'){inner=B+' − '+A;neg=false;}}
    let num=kk===1?inner:kk+'('+inner+')';if(neg)num='−'+(kk===1?'('+inner+')':num);res=dd===1?num:FR(num,dd);}
  h+='3) Sonuç: '+FR((k===1?'':k)+'(√'+p+' '+c+' √'+q+')',fmtN(d))+' = <b>'+res+'</b>';
  const ch=[];if(A!=='√'+p)ch.push('√'+p+' = '+A);if(B!=='√'+q)ch.push('√'+q+' = '+B);
  if(ch.length)h+=' &nbsp;<span style="color:var(--ink2)">(kökler sadeleşti: '+ch.join(', ')+(r1===r2&&r1>1?'; benzer kökler birleşti':'')+')</span>';
  if(r1===1&&r2===1)h+='<br><span style="color:var(--gold)">p ve q ikisi de tam kare: payda baştan rasyoneldi; eşlenik gereksizdi ama zararsız.</span>';
  const v1=k/den0,v2=k*(s==='-'?Math.sqrt(p)+Math.sqrt(q):Math.sqrt(p)-Math.sqrt(q))/d;
  h+='<br><span style="color:var(--ink2)">Ondalık kontrol: önce '+fmtN(v1)+', sonra '+fmtN(v2)+' → '+(Math.abs(v1-v2)<1e-9?'aynı sayı ✓':'farklı?')+'</span>';
  out.innerHTML=h;}
$('#ejGo').onclick=ejRun;['#ejK','#ejP','#ejQ'].forEach(s=>$(s).addEventListener('keydown',e=>{if(e.key==='Enter')ejRun();}));$('#ejS').addEventListener('change',ejRun);
/* --- Özdeşlik makinesi --- */
const IM=[
 ['(a + b)² = a² + 2ab + b²',(a,b)=>(a+b)**2,[['a²',(a,b)=>a*a],['2ab',(a,b)=>2*a*b],['b²',(a,b)=>b*b]],true,'Tam kare özdeşliği: alan modelindeki dört parça.'],
 ['(a + b)² = a² + b²',(a,b)=>(a+b)**2,[['a²',(a,b)=>a*a],['b²',(a,b)=>b*b]],false,'Eksik parça 2ab. Yalnız a = 0 ya da b = 0 iken tutar.'],
 ['(a − b)² = a² − 2ab + b²',(a,b)=>(a-b)**2,[['a²',(a,b)=>a*a],['−2ab',(a,b)=>-2*a*b],['b²',(a,b)=>b*b]],true,'Farkın karesi: orta terim eksi, son terim artı.'],
 ['(a − b)² = a² − b²',(a,b)=>(a-b)**2,[['a²',(a,b)=>a*a],['−b²',(a,b)=>-b*b]],false,'Fark 2b² − 2ab = 2b(b − a): yalnız b = 0 ya da a = b iken tutar. a² − b²\'nin doğru karşılığı (a − b)(a + b).'],
 ['a² − b² = (a − b)(a + b)',(a,b)=>a*a-b*b,[['(a − b)(a + b)',(a,b)=>(a-b)*(a+b)]],true,'İki kare farkı: orta terimler +ab ve −ab birbirini götürür.'],
 ['(a − b)² = (b − a)²',(a,b)=>(a-b)**2,[['(b − a)²',(a,b)=>(b-a)**2]],true,'b − a = −(a − b) ve (−x)² = x²: karede işaret önemsiz.'],
 ['−(a − b)² = (b − a)²',(a,b)=>-((a-b)**2),[['(b − a)²',(a,b)=>(b-a)**2]],false,'Sol taraf hiçbir zaman pozitif, sağ taraf hiçbir zaman negatif olamaz; yalnız a = b iken ikisi de 0. Eksi, karenin dışında!'],
 ['(−a − b)² = (a + b)²',(a,b)=>(-a-b)**2,[['(a + b)²',(a,b)=>(a+b)**2]],true,'−a − b = −(a + b); kare işareti siler.'],
 ['(a + b)³ = a³ + 3a²b + 3ab² + b³',(a,b)=>(a+b)**3,[['a³',(a,b)=>a**3],['3a²b',(a,b)=>3*a*a*b],['3ab²',(a,b)=>3*a*b*b],['b³',(a,b)=>b**3]],true,'Küp modeli: 8 parça (1 + 3 + 3 + 1).'],
 ['(a + b)³ = a³ + b³',(a,b)=>(a+b)**3,[['a³',(a,b)=>a**3],['b³',(a,b)=>b**3]],false,'Eksik parça 3a²b + 3ab² = 3ab(a + b). a = 0, b = 0 ya da a = −b iken tutar.'],
 ['(a − b)³ = a³ − 3a²b + 3ab² − b³',(a,b)=>(a-b)**3,[['a³',(a,b)=>a**3],['−3a²b',(a,b)=>-3*a*a*b],['3ab²',(a,b)=>3*a*b*b],['−b³',(a,b)=>-(b**3)]],true,'b yerine −b koy: işaretler +, −, +, − diye dönüşümlü.'],
 ['(a − b)³ = (b − a)³',(a,b)=>(a-b)**3,[['(b − a)³',(a,b)=>(b-a)**3]],false,'Küpte işaret kalır: (b − a)³ = −(a − b)³. Yalnız a = b iken tutar.']];
IM.forEach((o,i)=>{const op=document.createElement('option');op.value=i;op.textContent=o[0];$('#imSel').appendChild(op);});
const IMC=['--navy2','--gold','--ok','--bad'];
function imDraw(anim){const a=+$('#ima').value,b=+$('#imb').value;$('#imao').value=a;$('#imbo').value=b;const o=IM[+$('#imSel').value];const L=o[1](a,b);const terms=o[2].map(([l,f])=>[l,f(a,b)]);const Rv=terms.reduce((s,x)=>s+x[1],0);
  let cur=0,lo=Math.min(0,L),hi=Math.max(0,L);terms.forEach(x=>{cur+=x[1];lo=Math.min(lo,cur);hi=Math.max(hi,cur);});if(hi-lo<1){hi=lo+1;}
  const X=v=>24+(v-lo)/(hi-lo)*420;const svg=$('#imSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2');
  svg.appendChild(el('line',{x1:X(0),y1:16,x2:X(0),y2:176,stroke:ink2,'stroke-width':1.5,'stroke-dasharray':'3 3'}));svg.appendChild(el('text',{x:X(0),y:192,'text-anchor':'middle','font-size':'12',fill:ink2},'0'));
  svg.appendChild(el('text',{x:24,y:30,'font-size':'13','font-weight':'700',fill:ink},'Sol taraf'));
  svg.appendChild(el('rect',{x:Math.min(X(0),X(L)),y:36,width:Math.max(2,Math.abs(X(L)-X(0))),height:34,rx:4,fill:css('--ink2'),'fill-opacity':.7}));
  svg.appendChild(el('text',{x:X(L)+(L<0?-6:6),y:58,'text-anchor':L<0?'end':'start','font-size':'14','font-weight':'700',fill:ink},fmtN(L)));
  svg.appendChild(el('text',{x:24,y:100,'font-size':'13','font-weight':'700',fill:ink},'Sağ taraf (terim terim)'));
  cur=0;const nodes=[];terms.forEach(([l,v],i)=>{const x0=X(cur),x1=X(cur+v);cur+=v;const g=el('g',{});const col=css(IMC[i%4]);
    g.appendChild(el('rect',{x:Math.min(x0,x1),y:106,width:Math.max(2,Math.abs(x1-x0)),height:34,rx:4,fill:col,'fill-opacity':v<0?.45:.85,stroke:col,'stroke-width':1.5,'stroke-dasharray':v<0?'5 3':'none'}));
    if(Math.abs(x1-x0)>36)g.appendChild(el('text',{x:(x0+x1)/2,y:128,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:v<0?ink:'#fff'},l));
    if(anim&&motionOn()){g.style.transition='transform .35s ease, opacity .35s';g.style.transform='translateY(-40px)';g.style.opacity='0';nodes.push(g);}
    svg.appendChild(g);});
  svg.appendChild(el('text',{x:X(Rv)+(Rv<0?-6:6),y:160,'text-anchor':Rv<0?'end':'start','font-size':'14','font-weight':'700',fill:ink},fmtN(Rv)));
  nodes.forEach((g,i)=>setTimeout(()=>{g.style.transform='none';g.style.opacity='1';},60+i*160));
  const eq=Math.abs(L-Rv)<1e-9;
  let h='<b>'+o[0]+'</b> &nbsp;· a = '+fmtN(a)+', b = '+fmtN(b)+'<br>Sol = <b>'+fmtN(L)+'</b>; sağ = '+terms.map(([l,v])=>'<span style="white-space:nowrap">'+l+' → '+pn(v)+'</span>').join(' + ')+' = <b>'+fmtN(Rv)+'</b> → '+(eq?'eşit':'<span style="color:var(--bad)">eşit değil (fark '+fmtN(L-Rv)+')</span>')+'.<br>';
  h+=o[3]?'<span style="color:var(--ok)">Özdeşlik: '+o[4]+' Her a, b için dengede kalır; ispatı dağılma özelliğinden gelir.</span>':(eq?'<span style="color:var(--gold)">Bu değerlerde şans eseri eşit çıktı; ama bu bir özdeşlik değil. '+o[4]+' Kaydırıcıları değiştir.</span>':'<span style="color:var(--bad)">Sahte özdeşlik yakalandı. '+o[4]+'</span>');
  $('#imOut').innerHTML=h;}
$('#imSel').addEventListener('input',()=>imDraw(true));['#ima','#imb'].forEach(s=>$(s).addEventListener('input',()=>imDraw(false)));
/* --- Hızlı hesap yarışı --- */
const HH=[['99²',9801,'(100 − 1)² = 10000 − 200 + 1','fark²'],['51 · 49',2499,'(50 + 1)(50 − 1) = 2500 − 1','iki kare farkı'],['102²',10404,'(100 + 2)² = 10000 + 400 + 4','toplam²'],['47 · 53',2491,'(50 − 3)(50 + 3) = 2500 − 9','iki kare farkı'],['35²',1225,'3 · 4 = 12, sonuna 25: (30 + 5)² = 900 + 300 + 25','toplam²'],['998 · 1002',999996,'(1000 − 2)(1000 + 2) = 1000000 − 4','iki kare farkı'],['199²',39601,'(200 − 1)² = 40000 − 400 + 1','fark²'],['63 · 57',3591,'(60 + 3)(60 − 3) = 3600 − 9','iki kare farkı'],['101² − 99²',400,'(101 − 99)(101 + 99) = 2 · 200','iki kare farkı'],['75² − 25²',5000,'(75 − 25)(75 + 25) = 50 · 100','iki kare farkı']];
let HS={i:-1,s:0,t0:0,qt:0,log:[],timer:null};
function hhClock(){const c=$('#hhClock');if(c&&HS.i>=0&&HS.i<HH.length)c.textContent=((performance.now()-HS.t0)/1000).toFixed(1).replace('.',',')+' s';}
function hhInit(){clearInterval(HS.timer);HS={i:-1,s:0,t0:0,qt:0,log:[],timer:null};$('#hh').innerHTML='<p>Hazır olduğunda başlat; süre ilk sorunun görünmesiyle başlar.</p><div class="ctrl"><button class="btn" id="hhStart">Yarışı başlat</button></div>';$('#hhStart').onclick=()=>{HS.i=0;HS.t0=performance.now();HS.timer=setInterval(hhClock,200);hhShow();};}
function hhShow(){const box=$('#hh');if(HS.i>=HH.length){clearInterval(HS.timer);const tot=(performance.now()-HS.t0)/1000;const cnt={};HS.log.forEach(l=>cnt[l.k]=(cnt[l.k]||0)+1);
    box.innerHTML='<div class="readout">Puan: '+HS.s+' / '+HH.length+' · Toplam süre: '+tot.toFixed(1).replace('.',',')+' s</div><table><tr><th>İşlem</th><th>Senin cevabın</th><th>Süre</th><th>Kısayol</th></tr>'+HS.log.map(l=>'<tr><td>'+l.q+'</td><td style="color:var('+(l.ok?'--ok':'--bad')+')">'+(l.v===''?'—':l.v)+(l.ok?' ✔':' ✘ ('+l.d+')')+'</td><td>'+l.t+' s</td><td>'+l.y+'</td></tr>').join('')+'</table><p>Kullanılan özdeşlikler: '+Object.entries(cnt).map(([k,v])=>k+' × '+v).join(' · ')+'</p><div class="ctrl"><button class="btn" id="hhAgain">Yeniden yarış</button></div>';$('#hhAgain').onclick=hhInit;return;}
  const q=HH[HS.i];HS.qt=performance.now();
  box.innerHTML='<div class="readout">'+(HS.i+1)+' / '+HH.length+' · Puan '+HS.s+' · <span id="hhClock">0,0 s</span></div><div class="q"><div class="stem" style="font-size:24px">'+q[0]+' = ?</div><div class="ctrl"><input type="text" inputmode="numeric" id="hhIn" autocomplete="off" style="width:150px"><button class="btn" id="hhGo">Kontrol</button></div><div class="fb" id="hhFb"></div></div>';hhClock();
  const inp=$('#hhIn');inp.focus({preventScroll:true});
  const check=()=>{if($('#hhGo').disabled)return;const raw=inp.value.trim(),v=raw.replace(/[\s.]/g,'');if(!v)return;const ok=+v===q[1];if(ok)HS.s++;const dt=((performance.now()-HS.qt)/1000).toFixed(1).replace('.',',');
    HS.log.push({q:q[0],v:raw,ok,d:q[1],t:dt,y:q[2],k:q[3]});box.querySelector('.q').classList.add(ok?'right':'wrong');$('#hhGo').disabled=true;inp.disabled=true;
    $('#hhFb').innerHTML=(ok?'✔ Doğru ('+dt+' s). ':'✘ Doğrusu '+q[1]+'. ')+'Kısayol: '+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="hhNext">Sonraki →</button>';$('#hhNext').onclick=()=>{HS.i++;hhShow();};setTimeout(()=>{const n=$('#hhNext');if(n)n.focus({preventScroll:true});},150);};
  $('#hhGo').onclick=check;inp.addEventListener('keydown',e=>{if(e.key==='Enter')check();});}
/* --- Çarpanlara ayırma avcısı --- */
const CA=[['4x² − 8x',['4(x² − 2x)','4x(x − 2)','4x(x + 2)','4x(x − 8)'],1,'Ortak çarpan 4x: 4x · x = 4x², 4x · (−2) = −8x. 4(x² − 2x) eşittir ama içeride x ortak çarpanı kalmış; tamamen ayrılmamış.'],
 ['−3x − 12',['−3(x − 4)','3(x + 4)','−3(x + 4)','−3x(1 + 4)'],2,'−3 dışarı alınınca içerideki her işaret değişir: −3 · x = −3x, −3 · 4 = −12 → −3(x + 4). −3(x − 4) geri dağıtınca +12 verir.'],
 ['x² − 81',['(x − 9)(x + 9)','(x − 9)²','(x + 9)²','(x − 81)(x + 1)'],0,'İki kare farkı: x² − 9². (x − 9)² üç terimlidir: x² − 18x + 81.'],
 ['x² + 10x + 25',['(x + 5)(x − 5)','(x − 5)²','(x + 10)²','(x + 5)²'],3,'Tam kare: √(x²) = x, √25 = 5, orta terim 2 · x · 5 = 10x ✓ ve işaret artı.'],
 ['9x² − 12x + 4',['(3x + 2)²','(3x − 2)²','(3x − 4)²','(3x − 2)(3x + 2)'],1,'√(9x²) = 3x, √4 = 2, 2 · 3x · 2 = 12x ✓; orta terim eksi → (3x − 2)². (3x − 2)(3x + 2) = 9x² − 4 orta terimsizdir.'],
 ['x² + 16',['(x + 4)²','(x − 4)(x + 4)','Gerçek sayılarda çarpanlarına ayrılmaz','(x + 8)(x + 2)'],2,'İki kare TOPLAMI için özdeşlik yoktur. (x + 4)² = x² + 8x + 16, (x − 4)(x + 4) = x² − 16, (x + 8)(x + 2) = x² + 10x + 16.'],
 ['ax + ay − bx − by',['(x + y)(a − b)','(x − y)(a + b)','(x + y)(a + b)','(a − b)(x − y)'],0,'Gruplama: a(x + y) − b(x + y) = (x + y)(a − b). İkinci grupta −b dışarı alınınca −bx − by → −b(x + y).'],
 ['2x³ − 18x',['2x(x² − 9)','2(x³ − 9x)','2x(x − 3)²','2x(x − 3)(x + 3)'],3,'Önce ortak çarpan 2x: 2x(x² − 9). Ama x² − 9 hâlâ iki kare farkı: 2x(x − 3)(x + 3). İlk adımda durmak eksik bırakmaktır.'],
 ['x⁴ − 16',['(x² − 4)(x² + 4)','(x − 2)(x + 2)(x² + 4)','(x − 2)⁴','(x − 2)²(x + 2)²'],1,'x⁴ − 16 = (x²)² − 4² = (x² − 4)(x² + 4); x² − 4 yine ayrılır: (x − 2)(x + 2)(x² + 4). x² + 4 ayrılmaz. (x − 2)²(x + 2)² = (x² − 4)² = x⁴ − 8x² + 16.']];
let CG={i:0,s:0};
function caDraw(){const box=$('#cagame');if(CG.i>=CA.length){box.innerHTML='<div class="readout">Puan: '+CG.s+' / '+CA.length+'</div><p>Kontrol kuralı: geri dağıt (eşitlik) + her çarpanı yeniden sına (tamlık). Sıra: ortak çarpan → iki kare farkı / tam kare / gruplama.</p>';return;}
  const q=CA[CG.i];box.innerHTML='<div class="readout">'+(CG.i+1)+' / '+CA.length+' · Puan '+CG.s+'</div><div class="q"><div class="stem" style="font-size:20px">'+q[0]+' &nbsp;<span style="font-weight:400;font-size:15px;color:var(--ink2)">tamamen çarpanlarına ayrılmış biçimi?</span></div><div class="opts">'+q[1].map((o,j)=>'<label><input type="radio" name="ca" value="'+j+'"> <span>'+o+'</span></label>').join('')+'</div><div class="ctrl"><button class="btn" id="caGo">Kontrol et</button></div><div class="fb" id="caFb"></div></div>';
  $('#caGo').onclick=()=>{const v=box.querySelector('input:checked');if(!v)return;const ok=+v.value===q[2];if(ok)CG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');$('#caGo').disabled=true;box.querySelectorAll('input').forEach(i=>i.disabled=true);$('#caFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğrusu: <b>'+q[1][q[2]]+'</b>. ')+q[3]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="caNext">Sonraki →</button>';$('#caNext').onclick=()=>{CG.i++;caDraw();};};}
$('#caReset').onclick=()=>{CG={i:0,s:0};caDraw();};
function stopAll(){if(AM.raf){cancelAnimationFrame(AM.raf);AM.raf=null;AM.t=AM.target;amDraw();}}
"""
build({'TITLE':'Matematik 9 · Hafta 4 · Özdeşlikler: İki Kare Farkı ve Tam Kare','CRUMB':'Matematik · Ünite 1 Sayılar · Hafta 4','SUBTITLE':'Tam kare, iki kare farkı, çarpanlara ayırma ve eşlenik','PALETTE':PALETTES['mat'],'FOOT':'Fen Lisesi 9 · Matematik · Ünite 1 · Hafta 4','KEY':'ah9-mat-h04','PACKAGE':'Matematik 9 · Ünite 1 · Hafta 4 · Özdeşlikler: iki kare farkı ve tam kare','PAKET':'mat-h04','HAFTA':'4','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'amDraw();ejRun();imDraw(false);hhInit();caDraw();'},'mat-h04.html')
