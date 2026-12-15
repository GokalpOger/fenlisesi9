import json
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>5 N + 3 N = ? Cevap: "açıya bağlı"</h1>
  <p class="lead">Geçen hafta vektörleri yalnız aynı doğru üzerinde topladık: işaret sistemi seçtik, işaretli sayılar gibi topladık. Ama dünya tek bir doğrudan ibaret değil. Rüzgâr kuzeyden eserken bisiklet doğuya gider, tekne karşı kıyıya yönelirken akıntı onu yana sürükler, iki zincir bir askılığı farklı açılardan çeker. Bu hafta vektörleri <em>her doğrultuda</em> toplamayı, çıkarmayı ve parçalarına ayırmayı öğreniyoruz.</p>
  <div class="card">
    <p>Geçen haftanın köprü sorusu şuydu: 5 N ve 3 N'luk iki kuvvetin bileşkesi neden 9 N olamaz, neden 1 N olamaz? Cevap bu haftanın merkezinde: iki kuvvet aynı yöndeyse bileşke 8 N, zıt yöndeyse 2 N'dur; aradaki her açı için 2 N ile 8 N arasında bir değer çıkar. Bunu görmek için iki çizim yöntemi (uç uca ekleme ve paralelkenar) ve bir hesap yöntemi (bileşenlere ayırma) öğreneceğiz. Trigonometri kullanmayacağız; dik üçgenin Pisagor bağıntısı ve birkaç özel üçgen (3-4-5, 45-45-90, 30-60-90) yetecek.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>İzmit sahil yolunda bir bisikletli doğuya doğru 6 m/s hızla gidiyor. Rüzgâr tam kuzeyden esiyor. Bisikletli ise rüzgârı yüzünün sol önünden, yani kuzeydoğudan geliyormuş gibi hissediyor ve rüzgâr ona olduğundan daha sert geliyor. Rüzgâr yön mü değiştirdi? Hayır: bisikletlinin hissettiği şey iki vektörün <em>farkı</em>. Hesabı 4. sekmede yapacağız.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Kuvvet ve Hareket)</div>Vektörleri uç uca ekleme (çokgen) ve paralelkenar yöntemiyle toplamak · iki yöntemin aynı bileşkeyi verdiğini göstermek · bir vektörü çıkarmayı zıttını eklemek olarak yorumlamak (hız değişimi, göreli hız) · iki vektörün bileşkesinin alabileceği en küçük ve en büyük değeri bulmak, aradaki açı değiştikçe bileşkenin nasıl değiştiği hakkında çıkarım yapmak · bir vektörü dik bileşenlerine ayırmak, bileşenlerin işaretini yorumlamak · 3-4-5, 45-45-90 ve 30-60-90 özel durumlarında bileşen ve bileşke hesaplamak · çok sayıda vektörü bileşenleriyle toplamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: aynı doğrultuda bileşke</b><p>Bir işaret sistemi seç (doğu +, batı −), vektörleri işaretli sayılar gibi topla: 12 N doğu + 7 N batı = 5 N doğu. Büyüklük asla negatif değildir; eksi işareti yalnız yönü söyler. Bu hafta aynı fikri <em>iki eksende</em> (doğu-batı ve kuzey-güney) ayrı ayrı uygulayacağız.</p></div>
    <div class="card"><b>2 hafta önce: birimler ve birim çevirme</b><p>Toplanan vektörlerin birimi aynı olmalı: 3 N ile 4 m/s toplanmaz. Bileşenler de vektörle aynı birimi taşır: 10 N'luk kuvvetin bileşenleri de newton cinsindendir.</p></div>
    <div class="card"><b>3 hafta önce: fizik ölçerek ve modelleyerek konuşur</b><p>Ok çizimi bir modeldir: gerçek kuvveti göremeyiz ama ölçekli bir okla temsil ederiz. Ölçek (1 kare = 1 N) seçilince çizimden ölçerek sonuç okunabilir; hesap ise aynı sonucu kesin verir.</p></div>
    <div class="card"><b>Dersler arası köprü: Matematik H3-H4</b><p>Matematik H3: kenarı 1 olan karenin köşegeni √2'dir (Pisagor). Bu hafta dik iki vektörün bileşkesi tam olarak bu köşegendir. Matematik H4: (a + b)² = a² + 2ab + b². Aynı yönlü iki vektörün bileşkesinin karesi bu özdeşliğe uyar; dik vektörlerde ise ortadaki 2ab terimi kaybolur ve geriye a² + b² (Pisagor) kalır. Açı değiştikçe "ortadaki terim" değişir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Neden yeni bir toplama yöntemi?</h3>
  <p>Bir öğrenci 3 km doğuya, ardından 4 km kuzeye yürüsün. Alınan yol 3 + 4 = 7 km'dir; ama başlangıçtan bitişe çizilen ok 5 km'dir (geçen haftanın fen lisesi örneği). Demek ki doğrultuları farklı vektörlerin büyüklükleri <b>doğrudan toplanmaz</b>. Toplamanın kuralı okların geometrisidir: önce çizim yöntemleri, sonra hesap yöntemi.</p>

  <h3>3.2 Uç uca ekleme (çokgen) yöntemi</h3>
  <p>Vektörler kendilerine paralel taşınabildiği için (H3: başlangıç noktası vektörün kimliğinin parçası değildir) toplanacak vektörleri bir zincir gibi dizebiliriz:</p>
  <ol class="steps">
    <li>Birinci vektörü çiz.</li>
    <li>İkinci vektörün <b>başlangıcını</b>, birincinin <b>ucuna</b> taşı (büyüklüğünü, doğrultusunu ve yönünü bozmadan).</li>
    <li>Varsa üçüncüyü ikincinin ucuna ekle; böyle devam et.</li>
    <li><b>Bileşke</b> R⃗: ilk vektörün başlangıcından son vektörün ucuna çizilen oktur.</li>
  </ol>
  <div class="formula"><div class="m">R⃗ = a⃗ + b⃗ + c⃗ + … &nbsp;(ilk başlangıç → son uç)</div><div class="why">Ara noktalar önemsizdir; bileşke yalnız "nereden başladım, nerede bittim" sorusunun cevabıdır. Yer değiştirmeyle aynı mantık.</div></div>
  <div class="box def"><div class="t">Üç önemli sonuç</div><b>Değişme:</b> a⃗ + b⃗ = b⃗ + a⃗. Sıra değişince zincirin yolu değişir, varılan uç değişmez. <b>Birleşme:</b> (a⃗ + b⃗) + c⃗ = a⃗ + (b⃗ + c⃗). <b>Kapalı çokgen:</b> son vektörün ucu ilk vektörün başlangıcına dönüyorsa bileşke sıfır vektörüdür; kuvvetler için bu, dengedir.</div>

  <h3>3.3 Paralelkenar yöntemi</h3>
  <p>İki vektör <b>aynı noktadan</b> başlatılır. Birinin ucundan ötekine paralel, ötekinin ucundan birincisine paralel çizgiler çekilerek paralelkenar tamamlanır. Bileşke, ortak başlangıç noktasından çıkan <b>köşegendir</b>. Öteki köşegen (iki ucu birleştiren) bileşke değildir: o, farkın büyüklüğünü verir (3.4).</p>
  <p>İki yöntem aynı sonucu verir: paralelkenarın üst kenarı b⃗'nin taşınmış hâlidir, yani paralelkenarın yarısı tam olarak uç uca ekleme çizimidir. Uç uca yöntem çok sayıda vektörde, paralelkenar yöntemi aynı noktaya etki eden iki kuvvette pratiktir.</p>
  <div class="sim">
    <h3>Toplama ve çıkarma laboratuvarı</h3>
    <div class="hint">a⃗ (turuncu) ve b⃗ (mavi) vektörlerinin bileşenlerini kaydır (1 kare = 1 birim). Yöntemi değiştir: a⃗ + b⃗ ile b⃗ + a⃗'nın aynı uca vardığını, paralelkenarın aynı köşegeni verdiğini, a⃗ − b⃗'nin ise farklı bir vektör olduğunu gör. Hazır ayarlarla "dik", "aynı yön", "zıt yön" durumlarında bileşkenin sınırlara nasıl oturduğuna bak.</div>
    <div class="ctrl">
      <label>Yöntem <select id="tlMode" style="font:inherit;padding:6px;border-radius:8px"><option value="ab">Uç uca: a⃗ + b⃗</option><option value="ba">Uç uca: b⃗ + a⃗</option><option value="pk">Paralelkenar</option><option value="sub">Çıkarma: a⃗ − b⃗</option></select></label>
    </div>
    <div class="ctrl">
      <label>a<sub>x</sub> <input type="range" id="tlax" min="-6" max="6" value="4"><output id="tlaxo">4</output></label>
      <label>a<sub>y</sub> <input type="range" id="tlay" min="-4" max="4" value="0"><output id="tlayo">0</output></label>
      <label>b<sub>x</sub> <input type="range" id="tlbx" min="-6" max="6" value="0"><output id="tlbxo">0</output></label>
      <label>b<sub>y</sub> <input type="range" id="tlby" min="-4" max="4" value="3"><output id="tlbyo">3</output></label>
    </div>
    <div class="ctrl"><button class="alt" data-tl="4,0,0,3">Dik (3-4-5)</button><button class="alt" data-tl="3,0,5,0">Aynı yön</button><button class="alt" data-tl="5,0,-3,0">Zıt yön</button><button class="alt" data-tl="4,0,0,4">Eşit ve dik</button><button class="alt" data-tl="3,2,-3,-2">Zıt vektörler</button></div>
    <div class="svgwrap"><svg id="tlSvg" viewBox="0 0 720 400" role="img" aria-label="Vektör toplama ve çıkarma"></svg></div>
    <div class="readout" id="tlOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Uç uca eklemede sıranın sonucu değiştirmediğini (değişme), paralelkenar köşegeninin uç uca bileşkeyle aynı olduğunu ve bileşkenin daima |a⃗| − |b⃗| ile |a⃗| + |b⃗| arasında kaldığını. "Aynı yön" ayarında bileşke üst sınıra, "zıt yön" ayarında alt sınıra oturur; "zıt vektörler" ayarında bileşke sıfır olur (a⃗ + (−a⃗) = 0⃗).</div>

  <h3>3.4 Vektör çıkarma: zıttını ekle</h3>
  <p>Çıkarma ayrı bir işlem değildir: <b>a⃗ − b⃗ = a⃗ + (−b⃗)</b>. b⃗ ters çevrilir (H3: zıt vektör) ve a⃗'ya uç uca eklenir. Geometrik kısayol: a⃗ ve b⃗ aynı noktadan çizilirse a⃗ − b⃗, <b>b⃗'nin ucundan a⃗'nın ucuna</b> giden oktur (paralelkenarın öteki köşegeni).</p>
  <div class="formula"><div class="m">a⃗ − b⃗ = a⃗ + (−b⃗) &nbsp;·&nbsp; b⃗ − a⃗ = −(a⃗ − b⃗)</div><div class="why">Çıkarmada sıra önemlidir: a⃗ − b⃗ ile b⃗ − a⃗ aynı büyüklükte ama zıt yöndedir. Toplamada değişme vardır, çıkarmada yoktur.</div></div>
  <p>Fizikte çıkarmanın iki önemli kullanımı vardır:</p>
  <ul>
    <li><b>Değişim:</b> Hız değişimi Δv⃗ = v⃗<sub>son</sub> − v⃗<sub>ilk</sub>. Duvara 6 m/s doğuya çarpıp 6 m/s batıya geri dönen topun sürati değişmedi ama hızı değişti: Δv⃗ = (−6) − (+6) = −12 → 12 m/s batıya. Δv⃗ sıfır değildir!</li>
    <li><b>Göreli hız:</b> Bir gözlemciye göre hız, nesnenin hızından gözlemcinin hızı çıkarılarak bulunur: v⃗<sub>rüzgâr, bisikletliye göre</sub> = v⃗<sub>rüzgâr</sub> − v⃗<sub>bisiklet</sub>. Hareket eden kişi, kendi hızının zıttını "ek rüzgâr" olarak hisseder.</li>
  </ul>
  <div class="box warn"><div class="t">Tuzak: "Sürat aynı kaldıysa hız değişmemiştir"</div>Hız vektördür; yönü değişen cismin hızı değişmiştir. 4 m/s doğuya giden bir bisiklet köşeyi dönüp 3 m/s kuzeye giderse Δv⃗ = (−4, 3): 5 m/s, kuzeybatı tarafına. Sayılardan "4 − 3 = 1" çıkarmak yanlıştır.</div>

  <h3>3.5 Bileşkenin sınırları ve açının etkisi</h3>
  <p>a⃗ ile b⃗ arasındaki açıyı θ ile gösterelim (iki vektör aynı noktadan başlatılınca aralarındaki açı). θ = 0°'de vektörler aynı yöndedir, büyüklükler toplanır; θ = 180°'de zıt yöndedir, büyüklükler çıkarılır. Aradaki her açıda bileşke bu iki değer arasındadır ve <b>açı büyüdükçe bileşke küçülür</b>.</p>
  <div class="formula"><div class="m">|a − b| &nbsp;≤&nbsp; |R⃗| &nbsp;≤&nbsp; a + b</div><div class="why">Üçgen eşitsizliği: uç uca çizimde a⃗, b⃗ ve R⃗ bir üçgenin kenarlarıdır; bir kenar, öbür ikisinin toplamından büyük, farkından küçük olamaz.</div></div>
  <table>
    <tr><th>Açı θ</th><th>Genel durum (a, b)</th><th>Eşit büyüklükler (a = b = F)</th><th>Neden?</th></tr>
    <tr><td>0°</td><td>R = a + b (en büyük)</td><td>2F</td><td>Aynı yön: büyüklükler toplanır.</td></tr>
    <tr><td>60°</td><td>a ile b arasında hesap (bileşenlerle)</td><td>F√3 ≈ 1,73F</td><td>Eşkenar dörtgen; köşegen iki 30-60-90 üçgeninden oluşur.</td></tr>
    <tr><td>90°</td><td>R = √(a² + b²)</td><td>F√2 ≈ 1,41F</td><td>Dik üçgen: Pisagor. Kare köşegeni.</td></tr>
    <tr><td>120°</td><td>a ile b arasında hesap</td><td>F</td><td>Paralelkenar iki eşkenar üçgene ayrılır; köşegen kenara eşit.</td></tr>
    <tr><td>180°</td><td>R = |a − b| (en küçük)</td><td>0</td><td>Zıt yön: büyüklükler çıkarılır.</td></tr>
  </table>
  <div class="box def"><div class="t">Matematik H4 köprüsü: ortadaki terim açıyı taşır</div>Aynı yönde R = a + b olduğundan R² = a² + 2ab + b². Dik durumda R² = a² + b²: ortadaki 2ab terimi yok. Zıt yönde R² = (a − b)² = a² − 2ab + b². Demek ki açı 0°'den 180°'ye giderken ortadaki terim +2ab'den −2ab'ye düzgün biçimde azalır; bileşke de onunla birlikte küçülür. Bu terimin tam formülü ileride trigonometriyle gelecek; şimdilik özel açılar yeter.</div>
  <div class="box warn"><div class="t">Fen lisesi: üç ve daha fazla vektörde en küçük bileşke</div>En büyük bileşke her zaman büyüklüklerin toplamıdır (hepsi aynı yönde). En küçük bileşke için en büyük vektörü öbürlerinin toplamıyla karşılaştır: en büyük, öbürlerinin toplamından küçük ya da ona eşitse vektörler kapalı bir çokgen oluşturabilir, bileşke <b>sıfır</b> olabilir; büyükse en küçük bileşke "en büyük − öbürlerinin toplamı"dır. 6 N, 8 N, 12 N → en küçük 0 (12 ≤ 14). 6 N, 8 N, 15 N → en küçük 15 − 14 = 1 N.</div>

  <h3>3.6 Bileşenlere ayırma: bir vektörü iki dik parçaya bölmek</h3>
  <p>Toplamanın tersini de yapabiliriz: her vektör, biri yatay (x, doğu-batı) biri düşey (y, kuzey-güney) iki dik vektörün toplamı olarak yazılabilir. Bunlara vektörün <b>dik bileşenleri</b> denir. Vektörün ucundan eksenlere dik çizgiler indirilir; eksenler üzerinde kalan parçalar bileşenlerdir.</p>
  <div class="formula"><div class="m">F⃗ = (F<sub>x</sub>, F<sub>y</sub>) &nbsp;·&nbsp; |F⃗| = √(F<sub>x</sub>² + F<sub>y</sub>²)</div><div class="why">Bileşenler ile vektör bir dik üçgen oluşturur: bileşenler dik kenarlar, vektör hipotenüs.</div></div>
  <p><b>Bileşenin işareti</b> yönü söyler (H3'teki işaret sisteminin iki eksenli hâli): doğu ve kuzey +, batı ve güney −. Böylece dört bölge oluşur:</p>
  <table>
    <tr><th>Bölge</th><th>F<sub>x</sub></th><th>F<sub>y</sub></th><th>Yönelim</th></tr>
    <tr><td>I</td><td>+</td><td>+</td><td>kuzeydoğu tarafı</td></tr>
    <tr><td>II</td><td>−</td><td>+</td><td>kuzeybatı tarafı</td></tr>
    <tr><td>III</td><td>−</td><td>−</td><td>güneybatı tarafı</td></tr>
    <tr><td>IV</td><td>+</td><td>−</td><td>güneydoğu tarafı</td></tr>
  </table>
  <p><b>Trigonometrisiz özel durumlar.</b> Açı verildiğinde bileşenleri bulmak için üç özel dik üçgen yeterlidir:</p>
  <ul>
    <li><b>3-4-5 ve katları</b> (6-8-10, 9-12-15, 12-16-20): bileşenler 3k ve 4k ise büyüklük 5k.</li>
    <li><b>45-45-90:</b> kenarlar 1 : 1 : √2. Doğuyla 45° yapan vektörün iki bileşeni eşittir; büyüklük bir bileşenin √2 katıdır (karenin köşegeni, Mat H3).</li>
    <li><b>30-60-90:</b> kenarlar 1 : √3 : 2. Gerekçe: kenarı 2 olan bir eşkenar üçgeni ortadan ikiye böl; 30°'nin karşısındaki kenar 1 (hipotenüsün yarısı), öbür dik kenar Pisagor'la √(2² − 1²) = √3 olur.</li>
  </ul>
  <div class="formula"><div class="m">F yatayla 30°: F<sub>x</sub> = F√3/2, F<sub>y</sub> = F/2 &nbsp;·&nbsp; F yatayla 60°: F<sub>x</sub> = F/2, F<sub>y</sub> = F√3/2</div><div class="why">Ezber yerine kural: <b>açının karşısındaki</b> bileşen, 30°'de hipotenüsün yarısıdır. Vektör hangi eksene daha yakınsa o eksendeki bileşen büyüktür.</div></div>
  <div class="sim">
    <h3>Bileşenlere ayırma ızgarası</h3>
    <div class="hint">F⃗ vektörünün ucunu ızgarada sürükle (1 kare = 1 N). Mavi oklar bileşenlerdir; işaretlerini ve hangi bölgede olduğunu izle. Hazır düğmeler özel üçgenleri gösterir: 30° ile 60° arasında bileşenlerin nasıl yer değiştirdiğine, 45°'de neden eşit olduklarına dikkat et.</div>
    <div class="ctrl"><button class="alt" data-bz="0">3-4-5</button><button class="alt" data-bz="1">6-8-10 (batı-kuzey)</button><button class="alt" data-bz="2">30° · 8 N</button><button class="alt" data-bz="3">60° · 8 N</button><button class="alt" data-bz="4">45°</button><button class="alt" data-bz="5">Tek eksen</button></div>
    <div class="svgwrap"><svg id="bzSvg" viewBox="0 0 720 400" role="img" aria-label="Bileşenlere ayırma ızgarası" style="touch-action:none;cursor:crosshair"></svg></div>
    <div class="readout" id="bzOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir vektörün, işaretli iki dik bileşenle tamamen belirlendiğini: bileşenler biliniyorsa büyüklük Pisagor'la, yön işaretlerle bulunur. Ucu bir bölgeden ötekine taşıyınca büyüklük aynı kalabilir ama işaretler, yani yön değişir. Özel açılarda bileşenler tam değer alır: 30°'de küçük bileşen hipotenüsün yarısıdır.</div>

  <h3>3.7 Bileşenlerle toplama: çizimsiz, kesin yöntem</h3>
  <p>Çok sayıda vektör toplanacaksa her birini bileşenlerine ayır, x bileşenlerini kendi aralarında, y bileşenlerini kendi aralarında işaretleriyle topla. Böylece iki boyutlu problem iki tane tek boyutlu (H3 türü) probleme dönüşür.</p>
  <ol class="steps">
    <li>Her vektörü (x, y) olarak yaz: 9 N doğu = (9, 0); 12 N kuzey = (0, 12); 3 N batı = (−3, 0); 4 N güney = (0, −4).</li>
    <li>R<sub>x</sub> = 9 + 0 − 3 + 0 = 6 N; &nbsp;R<sub>y</sub> = 0 + 12 + 0 − 4 = 8 N.</li>
    <li>|R⃗| = √(6² + 8²) = √100 = 10 N; R<sub>x</sub> ve R<sub>y</sub> pozitif → kuzeydoğu tarafı (6 doğu, 8 kuzey).<div class="why">Dört kuvvetin büyüklükleri toplamı 28 N'dur; bileşke yalnız 10 N. Ters yönlü bileşenler birbirini kısmen götürür, dik bileşenler Pisagor'la birleşir.</div></li>
  </ol>
  <div class="box warn"><div class="t">Tuzaklar</div>1) Bileşen bir "parça"dır ama büyüklükler gibi toplanmaz: |F⃗| ≠ F<sub>x</sub> + F<sub>y</sub> (3 + 4 ≠ 5). &nbsp; 2) Bileşen negatif olabilir, büyüklük olamaz. &nbsp; 3) 30°'yi yanlış kenarla eşleştirmek: vektör yatayla 30° yapıyorsa <em>yatay</em> bileşen büyüktür (F√3/2), düşey bileşen yarıdır (F/2).</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · İzmit sahil yolunda bisiklet: hissedilen rüzgâr</h3>
    <p><b>Durum:</b> Bir bisikletli sahil yolunda doğuya 6 m/s hızla gidiyor. Rüzgâr kuzeyden esiyor (havanın yere göre hızı 8 m/s güneye). Bisikletli rüzgârı daha sert ve kuzeydoğudan geliyormuş gibi hissediyor.</p>
    <p><b>Kavramla bağ:</b> Hissedilen rüzgâr, havanın bisikletliye göre hızıdır: göreli hız = v⃗<sub>rüzgâr</sub> − v⃗<sub>bisiklet</sub> = v⃗<sub>rüzgâr</sub> + (−v⃗<sub>bisiklet</sub>). Bisikletli kendi hızının zıttını (6 m/s batıya) ek bir rüzgâr gibi algılar.</p>
    <p><b>Hesap:</b> Doğu ve kuzey + olsun. v⃗<sub>rüzgâr</sub> = (0, −8), v⃗<sub>bisiklet</sub> = (6, 0). Fark = (0 − 6, −8 − 0) = (−6, −8). Büyüklük √(36 + 64) = √100 = 10 m/s (6-8-10 üçgeni). Bileşenlerin ikisi de negatif: hava güneybatıya doğru akıyor, yani bisikletliye <em>kuzeydoğudan</em> geliyor.</p>
    <p><b>Sonuç:</b> Rüzgâr değişmedi; bisikletlinin hareketi hissedilen rüzgârı 8 m/s'den 10 m/s'ye çıkardı ve yönünü çevirdi. Bayraklar ve rüzgâr gülleri sabit durduğu için gerçek rüzgârı, bisikletlinin yüzü ise göreli rüzgârı gösterir.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfakta tavana asılı tencere askılığı: açı büyüdükçe zincir zorlanır</h3>
    <p><b>Durum:</b> 60 N ağırlığındaki bir tencere askılığı, tavandaki iki kancaya simetrik iki zincirle asılı. Zincirler arasındaki açı kancaların aralığına göre değişiyor.</p>
    <p><b>Kavramla bağ:</b> Askılık durduğuna göre iki zincir kuvvetinin bileşkesi yukarı doğru 60 N olmalı, ağırlığı dengelemeli (H3: bileşke sıfır = denge). Eşit büyüklükte iki kuvvetin bileşkesi aradaki açı büyüdükçe küçülür; aynı 60 N'u sağlamak için her zincir daha çok çekmek zorunda kalır.</p>
    <p><b>Hesap:</b> Açı 0° (zincirler paralel): 2F = 60 → F = 30 N. Açı 90°: F√2 = 60 → F = 30√2 ≈ 42,4 N. Açı 120°: eşit iki kuvvetin bileşkesi kendine eşit → F = 60 N, yani her zincir askılığın tüm ağırlığı kadar çeker.</p>
    <p><b>Sonuç:</b> Kancaları birbirinden uzaklaştırmak zincirleri rahatlatmaz, zorlar. Açı 120°'yi geçince her zincirdeki kuvvet ağırlıktan bile büyük olur; çamaşır ipinin tam gerilemez olmasının nedeni de budur.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Telefon ekranı neden döner? İvmeölçer ve 30-60-90 üçgeni</h3>
    <p><b>Durum:</b> Bir telefon, yatayla 30° açı yapan bir masa standına dayalı. İçindeki ivmeölçer yer çekimi ivmesini (9,8 m/s², düşey aşağı) telefonun kendi eksenlerine göre ölçüyor: ekran düzlemi boyunca (uzun kenar yönünde) ve ekrana dik.</p>
    <p><b>Kavramla bağ:</b> İvmeölçer tek bir vektörü, telefonun eksenlerine göre iki dik bileşene ayırır. Telefon yatayla 30° eğik olduğunda ekranın diki de düşeyle 30° açı yapar; g⃗ hipotenüs, iki bileşen dik kenarlardır.</p>
    <p><b>Hesap:</b> 30°'nin karşısındaki kenar ekran boyunca olan bileşendir: hipotenüsün yarısı, 9,8/2 = 4,9 m/s². Ekrana dik bileşen yarısının √3 katı: 4,9·√3 ≈ 8,5 m/s². Kontrol: 4,9² + 8,5² ≈ 24 + 72 = 96 ≈ 9,8².</p>
    <p><b>Sonuç:</b> Telefon dik tutulunca "uzun kenar" bileşeni büyür, yan çevrilince "kısa kenar" bileşeni büyür; yazılım hangi bileşenin büyük olduğuna bakıp ekranı döndürür. Adım sayar ve su terazisi uygulamaları da aynı bileşenleri okur.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Deprem istasyonu: iki küçük bileşen, büyük bir bileşke</h3>
    <p><b>Durum:</b> Kocaeli'de bir deprem istasyonundaki ivmeölçer, yer hareketini doğu-batı, kuzey-güney ve düşey olmak üzere üç dik bileşende kaydeder. Güçlü bir sarsıntıda bir anda yatay bileşenler 3,0 m/s² (doğu) ve 4,0 m/s² (kuzey) okunuyor (örnek değerler).</p>
    <p><b>Kavramla bağ:</b> Binaya o anda etkiyen yatay ivme, iki yatay bileşenin bileşkesidir; dik bileşenler Pisagor'la birleşir.</p>
    <p><b>Hesap:</b> √(3,0² + 4,0²) = √25 = 5,0 m/s² (3-4-5). Yer çekimi ivmesiyle karşılaştırınca 5,0/9,8 ≈ 0,51, yani g'nin yaklaşık yarısı. Yalnız kuzey-güney kaydına bakan biri 4,0 m/s² der ve gerçek değeri %20 eksik tahmin eder.</p>
    <p><b>Sonuç:</b> Mühendisler binaları tek bir bileşene göre değil, bileşkenin en büyük değerine göre tasarlar. Bileşenler sarsıntı boyunca işaret değiştirir (ileri-geri); her an bileşke yeniden hesaplanır. Deprem bölgesinde yaşayan herkes için ders: her bileşen ayrı ayrı "küçük" görünse de bina için belirleyici olan bileşkedir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Bileşke aralığı keşfi: açıyı değiştir</h3>
    <div class="hint">a ve b büyüklüklerini seç, aradaki θ açısını 0° ile 180° arasında kaydır. Üstte paralelkenar, altta bileşkenin [|a − b|, a + b] aralığındaki yeri ve bileşke–açı grafiği var. Görev seçersen, verilen bileşkeyi sağlayan açıyı bulmaya çalış.</div>
    <div class="ctrl">
      <label>Görev <select id="arTask" style="font:inherit;padding:6px;border-radius:8px"><option value="0">Serbest keşif</option><option value="1">5 N ve 3 N: R = 7 N</option><option value="2">6 N ve 6 N: R = 6 N</option><option value="3">6 N ve 8 N: R = 10 N</option><option value="4">4 N ve 4 N: R = 4√3 N</option></select></label>
    </div>
    <div class="ctrl">
      <label>a <input type="range" id="arA" min="1" max="10" value="5"><output id="arAo">5</output> N</label>
      <label>b <input type="range" id="arB" min="1" max="10" value="3"><output id="arBo">3</output> N</label>
      <label>θ <input type="range" id="arT" min="0" max="180" step="15" value="90"><output id="arTo">90</output>°</label>
    </div>
    <div class="svgwrap"><svg id="arSvg" viewBox="0 0 720 290" role="img" aria-label="İki vektörün bileşkesi ve açı"></svg></div>
    <div class="svgwrap" style="margin-top:6px"><svg id="arSvg2" viewBox="0 0 720 250" role="img" aria-label="Bileşke aralığı ve bileşke-açı grafiği"></svg></div>
    <div class="readout" id="arOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bileşkenin açıyla <em>sürekli</em> ve tek yönde değiştiğini: θ = 0°'de en büyük (a + b), θ = 180°'de en küçük (|a − b|), arada hiçbir zaman bu sınırların dışına çıkmaz. Grafikteki eğri hep azalır; "açı büyüdü, bileşke büyüdü" diye bir durum yoktur. Eşit büyüklüklerde 60°, 90°, 120° özel değerleri (F√3, F√2, F) çizimde de okunabilir.</div>
  <div class="sim">
    <h3>Bileşen avcısı</h3>
    <div class="hint">10 tur: bileşen okuma, işaret, özel üçgenler, bileşenlerle toplama ve çıkarma. Bazı turlarda ızgara çizimi var (1 kare = 1 N). Her cevaptan sonra gerekçe görünür.</div>
    <div id="baGame"></div>
    <div class="ctrl"><button id="baReset" class="alt">Oyunu sıfırla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bileşenlerin vektörün "kimlik kartı" olduğunu: işaretleri yönü, kareleri toplamının karekökü büyüklüğü verir. Toplama ve çıkarma bileşen bileşen yapılır; özel üçgenler açı bilgisini trigonometri olmadan bileşene çevirir.</div>
  <div class="sim">
    <h3>Dengeyi kur: kapalı çokgen</h3>
    <div class="hint">F⃗₁ (mavi) ve F⃗₂ (turuncu) bir halkaya etki ediyor. Üçüncü kuvvet F⃗₃'ün ucunu ızgarada sürükle (ya da bileşenlerini yaz) ve bileşkeyi sıfırla. Başardığında oklar kapalı bir üçgen oluşturur. Kırmızı kesikli ok o anki bileşkedir.</div>
    <div class="ctrl">
      <label>F₃ x <input type="number" id="dnx" value="0" min="-9" max="9" style="width:70px"></label>
      <label>F₃ y <input type="number" id="dny" value="0" min="-8" max="8" style="width:70px"></label>
      <button id="dnNext">Sonraki tur →</button><button id="dnReset" class="alt">F⃗₃'ü sıfırla</button>
    </div>
    <div class="svgwrap"><svg id="dnSvg" viewBox="0 0 720 360" role="img" aria-label="Üç kuvvetle denge" style="touch-action:none;cursor:crosshair"></svg></div>
    <div class="readout" id="dnOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Dengedeki kuvvetlerin uç uca eklendiğinde kapalı bir çokgen oluşturduğunu ve dengeleyici kuvvetin, öbürlerinin bileşkesinin tam zıttı olduğunu: F⃗₃ = −(F⃗₁ + F⃗₂). Gelecek haftaların "net kuvvet sıfır" fikrinin geometrik hâli.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Aralık keşfinde a = 7, b = 2 seç: bileşke hangi aralıkta kalıyor? 1 N ya da 10 N yapabilir misin? &nbsp; 2) Eşit büyüklükte iki vektörde bileşkenin vektörlerden birine eşit olduğu açı hangisi; çizimde hangi şekil görünüyor? &nbsp; 3) Dengeyi kur oyununda F⃗₃'ün büyüklüğü ile F⃗₁ + F⃗₂'nin büyüklüğü arasında ne ilişki var?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · a⃗ = 4 birim doğu, b⃗ = 3 birim kuzey. a⃗ + b⃗ ve b⃗ + a⃗'yı uç uca ekleme ile bul</h3>
    <ol class="steps"><li>a⃗'yı başlangıç noktasından doğuya 4 kare çiz. b⃗'nin başlangıcını a⃗'nın ucuna taşı, kuzeye 3 kare çiz.<div class="why">Vektörü paralel taşımak onu değiştirmez; zincir kurmanın izni budur.</div></li><li>Bileşke: ilk başlangıçtan son uca. Dik kenarları 4 ve 3 olan üçgenin hipotenüsü: √(16 + 9) = 5 birim, kuzeydoğu tarafına (4 doğu, 3 kuzey).</li><li>b⃗ + a⃗: önce 3 kuzey, sonra 4 doğu. Varılan nokta yine (4, 3) → aynı bileşke.<div class="why">İki zincir birlikte bir dikdörtgen (paralelkenar) çizer; ortak köşegen bileşkedir. Toplamada sıra önemsizdir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Başlangıcı orijinde, ucu (−6, 8) noktasında olan F⃗ vektörünün bileşenleri, büyüklüğü ve yönü (1 birim = 1 N)</h3>
    <ol class="steps"><li>Uçtan eksenlere dik in: F<sub>x</sub> = −6 N, F<sub>y</sub> = +8 N.<div class="why">x negatif → batı; y pozitif → kuzey. İşaret, bileşenin hangi yöne baktığını söyler, büyüklüğünü değil.</div></li><li>|F⃗| = √((−6)² + 8²) = √(36 + 64) = √100 = 10 N.<div class="why">Kare alma işareti siler (Mat H1: √(x²) = |x|); büyüklük negatif olamaz. 6-8-10, 3-4-5'in iki katıdır.</div></li><li>Yön: II. bölge, kuzeybatı tarafı (6 batı, 8 kuzey). Kuzey bileşeni daha büyük olduğu için vektör kuzeye daha yakındır.</li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir bisiklet 4 m/s doğuya giderken köşeyi dönüp 3 m/s kuzeye gidiyor. Hız değişimi Δv⃗ nedir?</h3>
    <ol class="steps"><li>Δv⃗ = v⃗<sub>son</sub> − v⃗<sub>ilk</sub> = (0, 3) − (4, 0).<div class="why">Değişim daima "son − ilk"tir; sıra ters alınırsa sonuç zıt yönde çıkar.</div></li><li>Bileşen bileşen: (0 − 4, 3 − 0) = (−4, 3).</li><li>|Δv⃗| = √(16 + 9) = 5 m/s; yön: 4 batı, 3 kuzey → kuzeybatı tarafı.<div class="why">Sürat 4'ten 3'e düştü ama hız değişiminin büyüklüğü 1 değil 5 m/s: hem büyüklük hem yön değişti. "4 − 3 = 1" büyüklükleri çıkarmaktır, vektörleri değil.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · 20 N'luk bir kuvvet doğuyla 30° açı yapacak şekilde kuzeydoğuya etki ediyor. Bileşenleri nedir? Aynı noktaya 10 N güneye bir kuvvet daha eklenirse bileşke ne olur?</h3>
    <ol class="steps"><li>30-60-90 üçgeni: hipotenüs 20 N. 30°'nin karşısındaki kenar (düşey, y) yarısı: F<sub>y</sub> = 10 N.<div class="why">Açı yatayla ölçüldü; karşı kenar düşeydir. Eşkenar üçgenin yarısı kuralı: 30°'nin karşısı hipotenüsün yarısı.</div></li><li>Öbür dik kenar (yatay, x): yarısının √3 katı → F<sub>x</sub> = 10√3 ≈ 17,3 N. Kontrol: (10√3)² + 10² = 300 + 100 = 400 = 20².</li><li>10 N güney = (0, −10) ekle: R⃗ = (10√3, 10 − 10) = (10√3, 0) → yaklaşık 17,3 N doğuya.<div class="why">Güneye çeken kuvvet, eğik kuvvetin kuzey bileşenini tam olarak götürdü; geriye yalnız doğu bileşeni kaldı. Bileşenlerle toplamanın gücü: hiç açı ölçmeden sonuç.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Büyüklükleri 10 N olan iki kuvvet arasındaki açı 60°, 90° ve 120° iken bileşkeler nedir?</h3>
    <ol class="steps"><li>Eşit büyüklüklerde paralelkenar bir <b>eşkenar dörtgendir</b>; köşegenleri birbirine diktir ve birbirini ortalar; bileşke köşegeni aradaki açıyı iki eşit parçaya böler.<div class="why">Bu geometrik gerçek sayesinde trigonometriye gerek kalmaz: köşegenler dik üçgenler oluşturur.</div></li><li><b>60°:</b> bileşke köşegeni 30°'lik açılar oluşturur. Kenarı 10 N olan dik üçgende 30°'nin karşısı (kısa köşegenin yarısı) 5 N, komşu kenar (bileşkenin yarısı) 5√3 N. R = 10√3 ≈ 17,3 N.</li><li><b>90°:</b> kare; R = 10√2 ≈ 14,1 N (Pisagor). <b>120°:</b> kısa köşegen eşkenar dörtgeni iki eşkenar üçgene böler; bileşke köşegeni bir kenara eşit: R = 10 N.<div class="why">Sıralama 17,3 &gt; 14,1 &gt; 10: açı büyüdükçe bileşke küçülüyor. 120°'de "iki kuvvet tek kuvvet kadar" etkiler.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · 6 N, 8 N ve 15 N'luk üç kuvvetin bileşkesi en az ve en çok kaç N olabilir? 15 N yerine 12 N olsaydı?</h3>
    <ol class="steps"><li>En büyük: üçü aynı yönde → 6 + 8 + 15 = 29 N.</li><li>En küçük: en büyük kuvveti (15 N) öbürlerinin toplamı (6 + 8 = 14 N) ile karşılaştır. 15 &gt; 14 olduğundan 6 N ve 8 N aynı yönde 15 N'a zıt dursa bile 1 N fark kalır → en küçük 1 N.<div class="why">Kapalı üçgen kurulamaz: bir kenar (15) öbür ikisinin toplamından (14) uzun. Üçgen eşitsizliği.</div></li><li>12 N ile: 12 ≤ 14 olduğundan 6, 8 ve 12 kenarlı bir üçgen kurulabilir; kuvvetler uç uca kapalı üçgen oluşturacak açılarda dururlarsa bileşke <b>0</b> olur. En büyük 26 N.<div class="why">Üç kuvvet dengede olabiliyorsa en küçük bileşke sıfırdır. Bu, gelecek haftaların "denge koşulu"nun ilk biçimi.</div></li></ol></div>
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
    <div class="card"><b>Uç uca ve paralelkenar</b>Uç uca: her vektörün başlangıcı öncekinin ucuna; bileşke ilk başlangıçtan son uca. Paralelkenar: aynı noktadan başlat, ortak başlangıçtan çıkan köşegen bileşke. İki yöntem aynı sonuç; a⃗ + b⃗ = b⃗ + a⃗; kapalı çokgen → bileşke 0.</div>
    <div class="card"><b>Çıkarma</b>a⃗ − b⃗ = a⃗ + (−b⃗); aynı noktadan çizilince b⃗'nin ucundan a⃗'nın ucuna. Sıra önemli: b⃗ − a⃗ = −(a⃗ − b⃗). Δv⃗ = v⃗<sub>son</sub> − v⃗<sub>ilk</sub>; göreli hız = nesnenin hızı − gözlemcinin hızı.</div>
    <div class="card"><b>Sınırlar ve açı</b>|a − b| ≤ R ≤ a + b. Açı büyüdükçe bileşke küçülür. Dik: R = √(a² + b²). Eşit büyüklükler: 60° → F√3, 90° → F√2, 120° → F. Üç vektör: en büyük ≤ öbürlerinin toplamı ise en küçük bileşke 0.</div>
    <div class="card"><b>Bileşenler</b>F⃗ = (F<sub>x</sub>, F<sub>y</sub>), |F⃗| = √(F<sub>x</sub>² + F<sub>y</sub>²). Doğu/kuzey +, batı/güney −. 3-4-5 (ve katları), 1 : 1 : √2 (45°), 1 : √3 : 2 (30°'nin karşısı yarı). Toplama: x'leri ve y'leri ayrı ayrı topla.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Farklı doğrultudaki vektörlerin büyüklüklerini doğrudan toplamak: 3 N doğu + 4 N kuzey = 5 N, 7 N değil. 7 N yalnız aynı yönde mümkündür.</li>
    <li>Paralelkenarda yanlış köşegeni almak: bileşke ortak başlangıç noktasından çıkan köşegendir; iki ucu birleştiren köşegen farkı (a⃗ − b⃗) verir.</li>
    <li>Yönü değişen cisimde "hız değişmedi" demek ya da büyüklükleri çıkarmak: geri sekip aynı süratle dönen topta Δv⃗ = 2v, sıfır değil.</li>
    <li>Bileşen işaretini unutmak: batı ve güney bileşenleri negatiftir; toplamada işaretsiz toplanırsa bileşke yanlış çıkar.</li>
    <li>30-60-90 üçgeninde kenarları karıştırmak: yatayla 30° yapan kuvvetin <em>düşey</em> bileşeni yarıdır (F/2), yatay bileşeni F√3/2'dir. Açının karşısındaki kenarı bul.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta ile Ünite 2'nin vektör dili tamamlandı. Sıradaki durak <b>Ara Değerlendirme 1</b> (Hafta 1-4: fiziğin doğası, ölçme ve birimler, skaler-vektörel nicelikler, vektörlerde işlemler); paket sorularından farklı, birden çok kavramı birleştiren sorular gelecek; bu haftanın özet kartları ve sık hatalar listesi iyi bir tekrar planıdır. Ardından Hafta 5: <b>kuvvet ve doğadaki temel kuvvetler</b>; kuvvetin ölçülmesi (dinamometre), temas ve alan kuvvetleri, net kuvvet ve denge. Hazırlık: bir masaya 6 N doğuya, 8 N kuzeye ve bir de bilinmeyen kuvvet etki ediyor ve masa kımıldamıyor. Bilinmeyen kuvvet kaç N ve hangi yönde olmalı? (İpucu: kapalı üçgen.)</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Doğuyu + seçtiğimiz bir doğrultuda bir cismin yer değiştirmesi −7 m olarak veriliyor. Bu ne anlama gelir?',"o":['Cisim 7 m batıya yer değiştirmiştir','Yer değiştirmenin büyüklüğü −7 m\'dir','Cisim 7 m doğuya yer değiştirmiştir','Cisim 7 m yol almıştır, yönü belirsizdir'],"a":0,"e":'Eksi işareti yalnız yönü söyler: seçilen pozitif yönün (doğu) tersi, batı. Büyüklük 7 m\'dir; büyüklük asla negatif olmaz. Bu hafta aynı işaret kuralını iki eksende (x ve y) kullanacağız.'},
 {"s":'<span class="tag">2 hafta önce</span> 5 cm² kaç m²\'dir?',"o":['5×10<sup>−4</sup> m²','5×10<sup>−2</sup> m²','5×10<sup>−6</sup> m²','5×10<sup>2</sup> m²'],"a":0,"e":'1 cm = 10<sup>−2</sup> m olduğundan 1 cm² = (10<sup>−2</sup> m)² = 10<sup>−4</sup> m². 5×10<sup>−2</sup> cevabı karenin unutulmasıdır: birim karesi alınınca çevirme çarpanının da karesi alınır.'},
 {"s":'<span class="tag">Matematik H3 köprüsü</span> Aynı noktaya 5 N doğuya ve 5 N kuzeye iki kuvvet etki ediyor. Bileşkenin büyüklüğü kaç N\'dur?',"o":['5√2 ≈ 7,1 N','10 N','0','25 N'],"a":0,"e":'Kuvvetler dik; uç uca eklenince kenarı 5 olan bir karenin köşegeni oluşur: √(5² + 5²) = √50 = 5√2 ≈ 7,1 N. 10 N yalnız iki kuvvet aynı yönde olsaydı doğru olurdu.'}]
QUIZ_L=[
 {"s":'Aynı noktaya etki eden 3 N ve 4 N büyüklüğündeki iki kuvvetin bileşkesi aşağıdakilerden hangisi <b>olamaz</b>?',"o":['8 N','1 N','5 N','7 N'],"a":0,"e":'Bileşke |4 − 3| = 1 N ile 4 + 3 = 7 N arasında (sınırlar dahil) olmalıdır. 1 N zıt yönde, 7 N aynı yönde, 5 N dik durumda elde edilir; 8 N üst sınırı aşar.'},
 {"s":'Uç uca ekleme yönteminde bileşke vektör nasıl çizilir?',"o":['İlk vektörün başlangıcından son vektörün ucuna','Son vektörün başlangıcından ilk vektörün ucuna','En uzun vektörün üzerine','İlk vektörün ucundan son vektörün başlangıcına'],"a":0,"e":'Vektörler zincir gibi dizildikten sonra bileşke, "nereden başladım" noktasından "nerede bittim" noktasına giden oktur. Ters yönde çizilen ok bileşkenin zıttıdır.'},
 {"s":'Güneybatı tarafına yönelmiş bir vektörün dik bileşenlerinin işaretleri nedir? (Doğu ve kuzey pozitif.)',"o":['x negatif, y negatif','x pozitif, y negatif','x negatif, y pozitif','x pozitif, y pozitif'],"a":0,"e":'Batı → x negatif, güney → y negatif: III. bölge. x pozitif, y negatif güneydoğu; x negatif, y pozitif kuzeybatıdır.'},
 {"s":'a⃗ − b⃗ işlemi aşağıdakilerden hangisine eşittir?',"o":['a⃗ + (−b⃗)','b⃗ − a⃗','a⃗ + b⃗','−a⃗ − b⃗'],"a":0,"e":'Çıkarma, zıttını eklemektir: b⃗ ters çevrilip a⃗\'ya uç uca eklenir. b⃗ − a⃗ aynı büyüklükte ama zıt yönde bir vektördür; çıkarmada sıra önemlidir.'},
 {"tag":'bağlam',"s":'İzmit Körfezi\'nin 1200 m genişliğindeki bir bölümünü geçen bir tekne, burnunu tam karşı kıyıya (kuzeye) çevirerek suya göre 4 m/s hızla ilerliyor. Su, doğuya doğru 3 m/s hızla akıyor. Karşıya geçiş süresi ve teknenin varış noktasının doğuya kayma miktarı nedir?',"o":['300 s ve 900 m','240 s ve 720 m','300 s ve 0 m','400 s ve 1600 m'],"a":0,"e":'Bileşenler birbirinden bağımsızdır. Kuzey bileşeni 4 m/s: 1200/4 = 300 s. Bu sürede doğu bileşeni 3 m/s: 3 · 300 = 900 m kayma. Yere göre hız 5 m/s\'dir ama karşıya geçiş süresini yalnız kuzey bileşeni belirler; 240 s bu karışıklıktan doğar.'},
 {"s":'Büyüklükleri 5 N olan iki kuvvet arasındaki açı 0°\'den 180°\'ye kadar yavaş yavaş artırılıyor. Bileşkenin büyüklüğü için hangisi doğrudur?',"o":['10 N\'dan sıfıra kadar sürekli azalır','Sıfırdan 10 N\'a kadar sürekli artar','Önce artar, sonra azalır','Hep 5 N\'da kalır'],"a":0,"e":'0°\'de aynı yön: 10 N (en büyük); 180°\'de zıt yön: 0 (en küçük). Açı büyüdükçe bileşke küçülür; örneğin 90°\'de 5√2 ≈ 7,1 N, 120°\'de 5 N.'},
 {"s":'Bir noktaya 7 N doğuya ve 3 N kuzeye iki kuvvet etki ediyor. Üçüncü bir kuvvet eklenince bileşke tam kuzeye yöneliyor ve büyüklüğü 3 N oluyor. Üçüncü kuvvet hangisidir?',"o":['7 N batıya','3 N güneye','7 N doğuya','≈ 7,6 N güneybatıya'],"a":0,"e":"Bileşkenin x bileşeni 0 olmalı: 7 + F<sub>x</sub> = 0 → F<sub>x</sub> = −7 N. y bileşeni 3 N kalmalı: 3 + F<sub>y</sub> = 3 → F<sub>y</sub> = 0. Üçüncü kuvvet 7 N batıya. 3 N güneye y'yi sıfırlar, bileşke 7 N doğuya olur; 7 N doğuya x bileşenini 14 N yapar; ≈ 7,6 N güneybatıya (√(7² + 3²) = √58) iki kuvveti tamamen dengeler, bileşke sıfır olur."},
 {"tag":'bağlam',"s":'Mutfakta 60 N ağırlığındaki bir tencere askılığı, tavana simetrik iki zincirle asılı ve hareketsiz. Zincirler arasındaki açı 120° ise her bir zincirin uyguladığı kuvvet kaç N\'dur?',"o":['60 N','30 N','120 N','≈ 34,6 N'],"a":0,"e":'Zincir kuvvetlerinin bileşkesi 60 N olmalı. Eşit büyüklükte iki kuvvet arasında 120° varsa paralelkenar iki eşkenar üçgene ayrılır ve bileşke her bir kuvvete eşittir: F = 60 N. 30 N yalnız zincirler paralel (0°) olsaydı, ≈ 34,6 N ise açı 60° olsaydı doğru olurdu.'},
 {"s":'Bir top 6 m/s hızla doğuya giderken duvara çarpıyor ve 6 m/s hızla batıya geri dönüyor. Topun hız değişimi nedir?',"o":['12 m/s batıya','Sıfır','12 m/s doğuya','6 m/s batıya'],"a":0,"e":'Doğu +: Δv = v<sub>son</sub> − v<sub>ilk</sub> = (−6) − (+6) = −12 → 12 m/s batıya. Sürat değişmedi ama hız değişti. "Sıfır" büyüklükleri çıkarmaktır; "doğuya" ise ilk − son sırasının ters alınmasıdır.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Telefonlardaki ivmeölçer, yer çekimi ivmesini (g = 9,8 m/s², düşey aşağı) telefonun kendi eksenleri boyunca bileşenlerine ayırarak ölçer.<br>Bir telefon, ekranı yukarı bakacak şekilde, yatayla 30° açı yapan bir standa dayalı duruyor. İvmeölçerin ölçtüğü bileşenler ekran düzlemi boyunca (uzun kenar yönünde) ve ekrana dik doğrultuda sırasıyla yaklaşık kaçtır?',"o":['4,9 m/s² ve 8,5 m/s²','8,5 m/s² ve 4,9 m/s²','9,8 m/s² ve 0','4,9 m/s² ve 4,9 m/s²'],"a":0,"e":'Ekran yatayla 30° eğik olduğundan ekranın diki de düşeyle 30° yapar. g⃗ hipotenüs; 30°\'nin karşısındaki kenar ekran boyunca olan bileşendir: 9,8/2 = 4,9 m/s². Ekrana dik bileşen 4,9·√3 ≈ 8,5 m/s². Sırayı ters çeviren seçenek, 30°\'nin karşısındaki kenarı yanlış eşleştirmekten doğar.'},
 {"s":'Aynı noktaya etki eden 4 N, 7 N ve F büyüklüğündeki üç kuvvetin bileşkesi uygun açılarda sıfır olabiliyor. F aşağıdakilerden hangisi <b>olamaz</b>?',"o":['12 N','3 N','8 N','11 N'],"a":0,"e":'Bileşkenin sıfır olması kapalı üçgen demektir: F, 4 ve 7\'nin farkı ile toplamı arasında olmalı → 3 ≤ F ≤ 11. 3 N ve 11 N sınır durumlardır (kuvvetler aynı doğrultuda); 12 N için 4 + 7 = 11 < 12 olduğundan en küçük bileşke 1 N\'dur.'},
 {"tag":'bağlam',"s":"<b>Bilgi:</b> Hareket eden bir kişinin hissettiği rüzgâr, rüzgârın yere göre hızından kişinin yere göre hızı çıkarılarak bulunur.<br>Kocaeli'de sahil yolunda doğuya 5 m/s hızla giden bir bisikletli, rüzgârı tam kuzeyden geliyormuş gibi ve 12 m/s büyüklüğünde hissediyor. Rüzgârın yere göre hızının büyüklüğü ve geldiği yön nedir?","o":['13 m/s; kuzeybatı tarafından eser','13 m/s; kuzeydoğu tarafından eser','7 m/s; kuzeyden eser','17 m/s; kuzeybatı tarafından eser'],"a":0,"e":'Doğu ve kuzey + olsun. Hissedilen rüzgâr kuzeyden geliyor, yani güneye doğru: (0, −12). v⃗<sub>rüzgâr</sub> = hissedilen + v⃗<sub>bisiklet</sub> = (0, −12) + (5, 0) = (5, −12); büyüklük √(25 + 144) = √169 = 13 m/s. Hava güneydoğuya doğru akar, yani kuzeybatıdan eser. Kuzeydoğu cevabı bisikletlinin hızını toplamak yerine çıkarmaktan (−5, −12); 7 ve 17 m/s ise dik vektörleri aynı doğrultudaymış gibi işlemekten doğar.'},
 {"open":True,"s":'Bir öğrenci "İki kuvvetin bileşkesi her zaman büyük olan kuvvetten daha büyüktür" diyor. 5 N ve 3 N\'luk kuvvetlerle bu iddiayı çürüt; bileşkenin alabileceği değer aralığını yaz.',"ans":'Bileşke 2 N ≤ R ≤ 8 N aralığındadır. Kuvvetler zıt yönde ise R = 5 − 3 = 2 N, büyük kuvvetten (5 N) küçüktür; açı büyükse (ör. 120°, 150°) bileşke yine 5 N\'un altına düşer. Yalnız açı yeterince küçükse 5 N\'dan büyük olur; en büyük değer aynı yönde 8 N\'dur.',"e":'Karşı örnek (zıt yönde 2 N) ve aralık 2 ≤ R ≤ 8 beklenir; açıya göre değişim yorumu artı puan.'},
 {"open":True,"s":'İzmit\'te bir drone önce 300 m doğuya, sonra 400 m kuzeye, en son 600 m batıya uçuyor. Bileşenleri kullanarak toplam yer değiştirmesinin büyüklüğünü ve yönünü bul; aldığı yolla karşılaştır.',"ans":'Doğu ve kuzey +: R<sub>x</sub> = 300 − 600 = −300 m, R<sub>y</sub> = 400 m. |R| = √(300² + 400²) = 500 m; x negatif, y pozitif → kuzeybatı tarafı (300 m batı, 400 m kuzey). Alınan yol 300 + 400 + 600 = 1300 m; yer değiştirme yoldan küçüktür.',"e":'Bileşenleri işaretle toplama, 3-4-5 (×100) ile 500 m ve yön (kuzeybatı) beklenir.'}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- yardımcılar --- */
function fmtN(v){if(Number.isInteger(v))return String(v).replace('-','−');const r=Math.round(v*100)/100;if(Number.isInteger(r))return String(r).replace('-','−');return r.toString().replace('.',',').replace('-','−');}
function sgn(v){return (v>0?'+':'')+fmtN(v);}
function arrow(svg,x1,y1,x2,y2,col,w,dash){const L=Math.hypot(x2-x1,y2-y1);if(L<1){svg.appendChild(el('circle',{cx:x1,cy:y1,r:5,fill:col}));return;}const ux=(x2-x1)/L,uy=(y2-y1)/L,hl=Math.min(14,L*0.5);const bx=x2-ux*hl,by=y2-uy*hl;svg.appendChild(el('line',{x1,y1,x2:bx,y2:by,stroke:col,'stroke-width':w||4,'stroke-linecap':'round','stroke-dasharray':dash||'none'}));svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(bx-uy*hl*0.5)+' '+(by+ux*hl*0.5)+' L'+(bx+uy*hl*0.5)+' '+(by-ux*hl*0.5)+' Z',fill:col}));}
function grid(svg,cx,cy,step,w,h){const ln=css('--line'),ink=css('--ink');for(let x=cx%step;x<=w;x+=step)svg.appendChild(el('line',{x1:x,y1:0,x2:x,y2:h,stroke:ln}));for(let y=cy%step;y<=h;y+=step)svg.appendChild(el('line',{x1:0,y1:y,x2:w,y2:y,stroke:ln}));svg.appendChild(el('line',{x1:0,y1:cy,x2:w,y2:cy,stroke:ink,'stroke-width':1.5}));svg.appendChild(el('line',{x1:cx,y1:0,x2:cx,y2:h,stroke:ink,'stroke-width':1.5}));svg.appendChild(el('text',{x:w-6,y:cy-8,'font-size':'16','text-anchor':'end',fill:ink},'doğu →'));svg.appendChild(el('text',{x:cx+6,y:18,'font-size':'16',fill:ink},'↑ kuzey'));}
function magTxt(x,y){const m2=x*x+y*y,m=Math.sqrt(m2);if(Math.abs(m-Math.round(m))<1e-9)return String(Math.round(m));if(Math.abs(m2-Math.round(m2))<1e-9)return '√'+Math.round(m2)+' ≈ '+fmtN(m);return '≈ '+fmtN(m);}
function mid(p,q){return [(p[0]+q[0])/2,(p[1]+q[1])/2];}
function tx(svg,p,t,c,opt){const o=Object.assign({x:Math.max(6,Math.min(p[0],690)),y:Math.max(16,Math.min(p[1],(opt&&opt.H||400)-6)),'font-size':'19','font-weight':'700',fill:c},opt&&opt.a?{'text-anchor':opt.a}:{});svg.appendChild(el('text',o,t));}
function side(x,y){if(!x&&!y)return 'yön tanımsız (sıfır vektörü)';const ew=x>0?'doğu':x<0?'batı':'',ns=y>0?'kuzey':y<0?'güney':'';if(!ns)return ew;if(!ew)return ns;return ns+ew+' tarafı';}
function region(x,y){const e=1e-9;if(Math.abs(x)<e&&Math.abs(y)<e)return 'başlangıç noktası (sıfır vektörü)';if(Math.abs(y)<e)return x>0?'+x ekseni üzerinde: yalnız doğu bileşeni var':'−x ekseni üzerinde: yalnız batı bileşeni var';if(Math.abs(x)<e)return y>0?'+y ekseni üzerinde: yalnız kuzey bileşeni var':'−y ekseni üzerinde: yalnız güney bileşeni var';if(x>0&&y>0)return 'I. bölge: x +, y + (kuzeydoğu tarafı)';if(x<0&&y>0)return 'II. bölge: x −, y + (kuzeybatı tarafı)';if(x<0&&y<0)return 'III. bölge: x −, y − (güneybatı tarafı)';return 'IV. bölge: x +, y − (güneydoğu tarafı)';}
/* --- Toplama ve çıkarma laboratuvarı --- */
const TL={W:720,H:400,X:360,Y:200,S:24};
const tlP=(x,y)=>[TL.X+x*TL.S,TL.Y-y*TL.S];
function drawTL(){const v=id=>+$('#'+id).value;const ax=v('tlax'),ay=v('tlay'),bx=v('tlbx'),by=v('tlby'),mode=$('#tlMode').value;
  ['tlax','tlay','tlbx','tlby'].forEach(id=>$('#'+id+'o').value=fmtN(v(id)));
  const svg=$('#tlSvg');svg.innerHTML='';grid(svg,TL.X,TL.Y,TL.S,TL.W,TL.H);
  const cA=css('--navy2'),cB=css('--gold'),cR=css('--ok'),fa=css('--ink2');
  const O=tlP(0,0),PA=tlP(ax,ay),PB=tlP(bx,by);let rx,ry,name,note;
  if(mode==='ab'||mode==='ba'){rx=ax+bx;ry=ay+by;const PS=tlP(rx,ry);
    if(mode==='ab'){arrow(svg,O[0],O[1],PB[0],PB[1],fa,2,'4 4');arrow(svg,PB[0],PB[1],PS[0],PS[1],fa,2,'4 4');arrow(svg,O[0],O[1],PA[0],PA[1],cA,4);arrow(svg,PA[0],PA[1],PS[0],PS[1],cB,4);tx(svg,mid(O,PA),'a⃗',cA);tx(svg,mid(PA,PS),'b⃗',cB);}
    else{arrow(svg,O[0],O[1],PA[0],PA[1],fa,2,'4 4');arrow(svg,PA[0],PA[1],PS[0],PS[1],fa,2,'4 4');arrow(svg,O[0],O[1],PB[0],PB[1],cB,4);arrow(svg,PB[0],PB[1],PS[0],PS[1],cA,4);tx(svg,mid(O,PB),'b⃗',cB);tx(svg,mid(PB,PS),'a⃗',cA);}
    name=mode==='ab'?'a⃗ + b⃗':'b⃗ + a⃗';note='Kesikli gri zincir öbür sırayı gösteriyor: aynı uca varıyor (değişme özelliği). İki zincir birlikte bir paralelkenar çizer.';}
  else if(mode==='pk'){rx=ax+bx;ry=ay+by;const PS=tlP(rx,ry);
    arrow(svg,PA[0],PA[1],PS[0],PS[1],cB,2,'6 4');arrow(svg,PB[0],PB[1],PS[0],PS[1],cA,2,'6 4');arrow(svg,O[0],O[1],PA[0],PA[1],cA,4);arrow(svg,O[0],O[1],PB[0],PB[1],cB,4);tx(svg,mid(O,PA),'a⃗',cA);tx(svg,mid(O,PB),'b⃗',cB);
    if((ax||ay)&&(bx||by))svg.appendChild(el('line',{x1:PA[0],y1:PA[1],x2:PB[0],y2:PB[1],stroke:fa,'stroke-width':1.5,'stroke-dasharray':'2 4'}));
    name='a⃗ + b⃗ (paralelkenar)';note='İki vektör aynı noktadan başlıyor; kesikli kenarlar paralelkenarı tamamlıyor. Bileşke, ortak başlangıçtan çıkan köşegen. Noktalı öteki köşegen bileşke değil, farkın (a⃗ − b⃗) uzunluğudur.';}
  else{rx=ax-bx;ry=ay-by;const PS=tlP(rx,ry);
    arrow(svg,O[0],O[1],PB[0],PB[1],fa,2,'4 4');tx(svg,mid(O,PB),'b⃗',fa);
    if((ax-bx)||(ay-by))arrow(svg,PB[0],PB[1],PA[0],PA[1],cR,2,'3 3');
    arrow(svg,O[0],O[1],PA[0],PA[1],cA,4);tx(svg,mid(O,PA),'a⃗',cA);arrow(svg,PA[0],PA[1],PS[0],PS[1],cB,4,'8 4');tx(svg,mid(PA,PS),'−b⃗',cB);
    name='a⃗ − b⃗';note='a⃗ − b⃗ = a⃗ + (−b⃗): b⃗ ters çevrilip a⃗\'nın ucuna eklendi (kesikli turuncu). Aynı vektör, b⃗\'nin ucundan a⃗\'nın ucuna giden ince yeşil oka eşittir (paralel taşınmış hâli).';}
  if(rx||ry){const PS=tlP(rx,ry);arrow(svg,O[0],O[1],PS[0],PS[1],cR,5);tx(svg,[PS[0]+8,PS[1]+(ry>=0?-8:22)],'R⃗',cR);}else{svg.appendChild(el('circle',{cx:O[0],cy:O[1],r:7,fill:cR}));tx(svg,[O[0]+10,O[1]+22],'R⃗ = 0⃗',cR);}
  const ma=Math.hypot(ax,ay),mb=Math.hypot(bx,by),mr=Math.hypot(rx,ry),cross=ax*by-ay*bx,dot=ax*bx+ay*by;let rel='';
  if(ma&&mb){if(cross===0){const same=dot>0;if(mode==='sub')rel=same?'a⃗ ve b⃗ aynı yönde: fark en küçük değerinde.':'a⃗ ve b⃗ zıt yönde: fark en büyük değerinde.';else rel=same?'a⃗ ve b⃗ aynı yönde: bileşke üst sınırda (a + b).':'a⃗ ve b⃗ zıt yönde: bileşke alt sınırda (|a − b|).';}else if(dot===0)rel='a⃗ ⊥ b⃗ (dik): |R⃗|² = |a⃗|² + |b⃗|² (Pisagor).';}
  $('#tlOut').innerHTML='a⃗ = ('+fmtN(ax)+', '+fmtN(ay)+'), |a⃗| = '+magTxt(ax,ay)+' &nbsp;·&nbsp; b⃗ = ('+fmtN(bx)+', '+fmtN(by)+'), |b⃗| = '+magTxt(bx,by)+'<br><b>'+name+' = ('+fmtN(rx)+', '+fmtN(ry)+')</b>, büyüklük <b>'+magTxt(rx,ry)+'</b> birim, '+side(rx,ry)+'<br>Sınırlar: |a − b| = '+fmtN(Math.abs(ma-mb))+' ≤ '+fmtN(mr)+' ≤ '+fmtN(ma+mb)+' = a + b &nbsp;✔'+'<br><span style="color:var(--ink2);font-size:15px">'+note+(rel?' <b>'+rel+'</b>':'')+'</span>';}
['#tlax','#tlay','#tlbx','#tlby','#tlMode'].forEach(s=>$(s).addEventListener('input',drawTL));
$$('[data-tl]').forEach(b=>b.onclick=()=>{const p=b.dataset.tl.split(',');['tlax','tlay','tlbx','tlby'].forEach((id,i)=>$('#'+id).value=p[i]);drawTL();});
/* --- Bileşenlere ayırma ızgarası --- */
const BZC={W:720,H:400,X:360,Y:200,S:26};
const S3=Math.sqrt(3);
const BZP=[[4,3,null,null,'5','3-4-5 üçgeni: 3² + 4² = 9 + 16 = 25 = 5². Dik kenarlar 4 ve 3 ise vektör 5 N.'],
 [-8,6,null,null,'10','6-8-10: 3-4-5 üçgeninin 2 katı. x negatif (batı), y pozitif (kuzey): II. bölge. İşaretler büyüklüğü değiştirmez.'],
 [4*S3,4,'+4√3 ≈ +6,93','+4','8','8 N, doğuyla 30° (kuzeye doğru). 30-60-90 üçgeninde kenarlar 1 : √3 : 2 oranındadır. 30°\'nin karşısındaki kenar (y) hipotenüsün yarısı: 4 N. Öbür dik kenar (x) bunun √3 katı: 4√3 N. Vektör yataya yakın, yatay bileşen büyük.'],
 [4,4*S3,'+4','+4√3 ≈ +6,93','8','8 N, doğuyla 60°. Şimdi 30°\'lik açı vektörle düşey eksen arasında; onun karşısındaki kenar x: 4 N, y: 4√3 N. 30°\'den 60°\'ye geçince bileşenler yer değiştirdi.'],
 [5,5,null,null,'5√2 ≈ 7,07','45°: bileşenler eşit (ikizkenar dik üçgen), kenar oranı 1 : 1 : √2. Kenarı 5 olan karenin köşegeni (Mat H3).'],
 [0,-5,null,null,'5','Tek eksen: x bileşeni sıfır, y = −5 (güney). Vektör bir eksen üzerindeyse öbür bileşen sıfırdır; H3\'teki aynı doğrultu durumu.']];
let BZ={x:4,y:3,xs:null,ys:null,ms:'5',note:BZP[0][5]};
function drawBZ(){const svg=$('#bzSvg');svg.innerHTML='';grid(svg,BZC.X,BZC.Y,BZC.S,BZC.W,BZC.H);const nv=css('--navy2'),gd=css('--gold'),sk=css('--sky');
  const O=[BZC.X,BZC.Y],P=[BZC.X+BZ.x*BZC.S,BZC.Y-BZ.y*BZC.S],Q=[P[0],BZC.Y];
  if(BZ.x&&BZ.y)svg.appendChild(el('path',{d:'M'+O[0]+' '+O[1]+' L'+Q[0]+' '+Q[1]+' L'+P[0]+' '+P[1]+' Z',fill:sk,opacity:.8}));
  if(BZ.x){arrow(svg,O[0],O[1],Q[0],Q[1],gd,4);tx(svg,[Q[0]/2+O[0]/2,O[1]+(BZ.y>0?20:-8)],'Fx = '+(BZ.xs||sgn(BZ.x)),gd,{a:'middle',H:400});}
  if(BZ.y){arrow(svg,Q[0],Q[1],P[0],P[1],gd,4);tx(svg,[Q[0]+(BZ.x>=0?8:-8),(Q[1]+P[1])/2+5],'Fy = '+(BZ.ys||sgn(BZ.y)),gd,{a:BZ.x>=0?'start':'end',H:400});}
  arrow(svg,O[0],O[1],P[0],P[1],nv,5);svg.appendChild(el('circle',{cx:P[0],cy:P[1],r:10,fill:nv,opacity:.25}));
  tx(svg,[P[0]+(BZ.x>=0?-14:14),P[1]+(BZ.y>=0?-10:24)],'F⃗',nv,{a:BZ.x>=0?'end':'start',H:400});
  const xs=BZ.xs||sgn(BZ.x),ys=BZ.ys||sgn(BZ.y),ms=BZ.ms||magTxt(BZ.x,BZ.y);
  const dx=BZ.x>0?'doğuya':BZ.x<0?'batıya':'',dy=BZ.y>0?'kuzeye':BZ.y<0?'güneye':'';
  $('#bzOut').innerHTML='<b>F<sub>x</sub></b> = '+xs+' N'+(dx?' ('+dx+')':'')+' &nbsp;·&nbsp; <b>F<sub>y</sub></b> = '+ys+' N'+(dy?' ('+dy+')':'')+' &nbsp;·&nbsp; <b>|F⃗|</b> = '+ms+' N<br>'+region(BZ.x,BZ.y)+(BZ.note?'<br><span style="color:var(--ink2);font-size:15px">'+BZ.note+'</span>':'');}
function bzAuto(){const ax=Math.abs(BZ.x),ay=Math.abs(BZ.y),m=Math.hypot(ax,ay);if(ax&&ay&&Number.isInteger(m))return ax+'-'+ay+'-'+m+': tam sayı büyüklük, bir Pisagor üçlüsü ('+ax+'² + '+ay+'² = '+m+'²).';if(ax&&ax===ay)return '45° özel durumu: bileşenler eşit, büyüklük '+ax+'√2.';if(!ax||!ay)return 'Bir bileşen sıfır: vektör eksen üzerinde.';return 'Büyüklük = √('+ax+'² + '+ay+'²) = √'+(ax*ax+ay*ay)+'. İşaretleri değiştir: büyüklük aynı kalır, bölge değişir.';}
function bzFromEvent(e){const r=$('#bzSvg').getBoundingClientRect();const sx=(e.clientX-r.left)*BZC.W/r.width,sy=(e.clientY-r.top)*BZC.H/r.height;
  const x=Math.max(-12,Math.min(12,Math.round((sx-BZC.X)/BZC.S))),y=Math.max(-7,Math.min(7,Math.round((BZC.Y-sy)/BZC.S)));BZ={x,y,xs:null,ys:null,ms:null,note:''};BZ.note=bzAuto();drawBZ();}
let bzDrag=false;$('#bzSvg').addEventListener('pointerdown',e=>{bzDrag=true;bzFromEvent(e);});$('#bzSvg').addEventListener('pointermove',e=>{if(bzDrag)bzFromEvent(e);});window.addEventListener('pointerup',()=>bzDrag=false);
$$('[data-bz]').forEach(b=>b.onclick=()=>{const p=BZP[+b.dataset.bz];BZ={x:p[0],y:p[1],xs:p[2],ys:p[3],ms:p[4],note:p[5]};drawBZ();});
/* --- Bileşke aralığı keşfi --- */
const ART=[null,{a:5,b:3,t:60,R:'7 N'},{a:6,b:6,t:120,R:'6 N'},{a:6,b:8,t:90,R:'10 N'},{a:4,b:4,t:60,R:'4√3 ≈ 6,93 N'}];
function arR(a,b,t){return Math.sqrt(Math.max(0,a*a+b*b+2*a*b*Math.cos(t*Math.PI/180)));}
function arExact(a,b,t){if(t===0)return fmtN(a+b);if(t===180)return fmtN(Math.abs(a-b));if(t===90)return magTxt(a,b);if(a===b&&t===60)return a+'√3 ≈ '+fmtN(a*S3);if(a===b&&t===120)return String(a);const r=arR(a,b,t);if(Math.abs(r-Math.round(r))<1e-9)return String(Math.round(r));return '≈ '+fmtN(r);}
function drawAR(){const a=+$('#arA').value,b=+$('#arB').value,t=+$('#arT').value;$('#arAo').value=a;$('#arBo').value=b;$('#arTo').value=t;
  const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),sk=css('--sky');
  const svg=$('#arSvg');svg.innerHTML='';const ox=240,oy=262,s=Math.min(40,460/(a+b),220/b),rad=t*Math.PI/180;
  svg.appendChild(el('line',{x1:10,y1:oy,x2:710,y2:oy,stroke:ln}));
  const A=[ox+a*s,oy],B=[ox+b*s*Math.cos(rad),oy-b*s*Math.sin(rad)],Rp=[A[0]+B[0]-ox,A[1]+B[1]-oy];
  svg.appendChild(el('path',{d:'M'+ox+' '+oy+' L'+A[0]+' '+A[1]+' L'+Rp[0]+' '+Rp[1]+' L'+B[0]+' '+B[1]+' Z',fill:sk,opacity:.7}));
  arrow(svg,A[0],A[1],Rp[0],Rp[1],gd,2,'6 4');arrow(svg,B[0],B[1],Rp[0],Rp[1],nv,2,'6 4');
  arrow(svg,ox,oy,A[0],A[1],nv,4);arrow(svg,ox,oy,B[0],B[1],gd,4);
  const R=arR(a,b,t);if(R>1e-6)arrow(svg,ox,oy,Rp[0],Rp[1],ok,5);else svg.appendChild(el('circle',{cx:ox,cy:oy,r:7,fill:ok}));
  if(t>0&&t<180){const r0=30;svg.appendChild(el('path',{d:'M'+(ox+r0)+' '+oy+' A'+r0+' '+r0+' 0 0 0 '+(ox+r0*Math.cos(rad))+' '+(oy-r0*Math.sin(rad)),fill:'none',stroke:ink,'stroke-width':1.5}));}
  svg.appendChild(el('text',{x:ox+(t>150?-8:34),y:oy-(t>150?40:8),'font-size':'18',fill:ink,'text-anchor':t>150?'end':'start'},'θ = '+t+'°'));
  tx(svg,[A[0]-4,oy+20],'a = '+a+' N',nv,{a:'end',H:290});tx(svg,[B[0]+(t>90?-8:8),B[1]-8],'b = '+b+' N',gd,{a:t>90?'end':'start',H:290});
  if(R>1e-6)tx(svg,[Rp[0]+6,Rp[1]-8],'R⃗',ok,{H:290});
  /* aralık çubuğu ve grafik */
  const g=$('#arSvg2');g.innerHTML='';const x0=40,pxN=32,X=v=>x0+v*pxN;const lo=Math.abs(a-b),hi=a+b;
  g.appendChild(el('line',{x1:x0,y1:40,x2:X(20),y2:40,stroke:ink,'stroke-width':1.5}));
  for(let v=0;v<=20;v+=2){g.appendChild(el('line',{x1:X(v),y1:35,x2:X(v),y2:45,stroke:ink}));g.appendChild(el('text',{x:X(v),y:64,'text-anchor':'middle','font-size':'15',fill:i2},v));}
  g.appendChild(el('rect',{x:X(lo),y:30,width:Math.max(2,(hi-lo)*pxN),height:20,rx:4,fill:sk,stroke:nv,'stroke-width':1.5,opacity:.85}));
  g.appendChild(el('text',{x:Math.max(X(lo),130),y:22,'text-anchor':'end','font-size':'16','font-weight':'700',fill:nv},'en küçük '+lo));g.appendChild(el('text',{x:Math.min(X(hi),560),y:22,'text-anchor':'start','font-size':'16','font-weight':'700',fill:nv},'en büyük '+hi));
  g.appendChild(el('circle',{cx:X(R),cy:40,r:7,fill:ok}));
  const gy0=228,gy1=95,pyN=(gy0-gy1)/20,GX=th=>x0+th*(640/180),GY=v=>gy0-v*pyN;
  g.appendChild(el('line',{x1:x0,y1:gy0,x2:680,y2:gy0,stroke:ink}));g.appendChild(el('line',{x1:x0,y1:gy0,x2:x0,y2:gy1-5,stroke:ink}));
  [0,60,90,120,180].forEach(th=>{g.appendChild(el('line',{x1:GX(th),y1:gy0,x2:GX(th),y2:gy1,stroke:ln,'stroke-dasharray':'3 3'}));g.appendChild(el('text',{x:GX(th),y:gy0+15,'text-anchor':'middle','font-size':'15',fill:i2},th+'°'));});
  g.appendChild(el('text',{x:x0+6,y:gy1-6,'font-size':'15',fill:i2},'bileşke R (N) ↑ · açı θ →'));
  let d='';for(let th=0;th<=180;th+=3)d+=(th?' L':'M')+GX(th).toFixed(1)+' '+GY(arR(a,b,th)).toFixed(1);g.appendChild(el('path',{d,fill:'none',stroke:ok,'stroke-width':2.5}));
  g.appendChild(el('circle',{cx:GX(t),cy:GY(R),r:6,fill:ok,stroke:css('--paper'),'stroke-width':2}));
  /* okuma */
  let sp='';if(t===0)sp='θ = 0°: aynı yön, bileşke en büyük (a + b).';else if(t===180)sp='θ = 180°: zıt yön, bileşke en küçük (|a − b|).';else if(t===90)sp='θ = 90°: dik, Pisagor: R = √(a² + b²).';else if(a===b&&t===60)sp='Eşit büyüklük ve 60°: eşkenar dörtgen; R = F√3.';else if(a===b&&t===120)sp='Eşit büyüklük ve 120°: iki eşkenar üçgen; R = F.';
  let task='';const k=+$('#arTask').value;if(k){const T=ART[k];if(a!==T.a||b!==T.b)task='<span style="color:var(--gold)">Görev için a = '+T.a+' N ve b = '+T.b+' N olmalı.</span>';else if(t===T.t)task='<span style="color:var(--ok)">✔ Görev tamam: θ = '+t+'° için R = '+T.R+'.</span>';else{const Rt=arR(T.a,T.b,T.t);task='<span style="color:var(--gold)">Hedef R = '+T.R+'. Şu anki bileşke '+(R>Rt?'büyük → açıyı artır.':'küçük → açıyı azalt.')+'</span>';}}
  $('#arOut').innerHTML='|R⃗| = <b>'+arExact(a,b,t)+' N</b> &nbsp;·&nbsp; aralık: '+lo+' N ≤ R ≤ '+hi+' N'+(sp?'<br><span style="color:var(--ink2);font-size:15px">'+sp+'</span>':'')+(task?'<br>'+task:'');}
['#arA','#arB','#arT'].forEach(s=>$(s).addEventListener('input',drawAR));
$('#arTask').addEventListener('input',()=>{const k=+$('#arTask').value;if(k){$('#arA').value=ART[k].a;$('#arB').value=ART[k].b;$('#arT').value=0;}drawAR();});
/* --- Bileşen avcısı --- */
const BAQ=[
 {v:[[-4,3,'F⃗']],s:'Çizimdeki F⃗ vektörünün bileşenleri (x, y) nedir? (1 kare = 1 N)',o:['(4, 3)','(−4, 3)','(3, −4)','(−4, −3)'],a:1,e:'Ok batıya 4 kare (x = −4), kuzeye 3 kare (y = +3) gidiyor. Batı ve güney bileşenleri negatiftir.'},
 {v:[[-4,3,'F⃗']],s:'Aynı F⃗ vektörünün büyüklüğü kaç N\'dur?',o:['7 N','1 N','5 N','−5 N'],a:2,e:'√(4² + 3²) = √25 = 5 N. 7 N bileşenlerin toplamıdır (büyüklükler dikse toplanmaz); büyüklük asla negatif olmaz.'},
 {s:'Büyüklüğü 10 N olan bir kuvvet doğu yönüyle 30° açı yapıyor (kuzeye doğru). Bileşenleri yaklaşık nedir?',o:['x = 5 N, y ≈ 8,7 N','x ≈ 8,7 N, y = 5 N','x = 5 N, y = 5 N','x = 10 N, y = 0'],a:1,e:'30-60-90: 30°\'nin karşısındaki kenar (y) hipotenüsün yarısı = 5 N; komşu kenar (x) 5√3 ≈ 8,7 N. Vektör yataya yakınsa yatay bileşen büyüktür.'},
 {s:'Bileşenleri (−5, −5) N olan vektörün büyüklüğü ve yönü nedir?',o:['10 N, güneybatı','5√2 ≈ 7,1 N, kuzeydoğu','5√2 ≈ 7,1 N, güneybatı','−10 N, güneybatı'],a:2,e:'Eşit bileşenler: 45° özel durumu, büyüklük 5√2 (karenin köşegeni). İki bileşen de negatif: batı ve güney → güneybatı.'},
 {s:'x bileşeni negatif, y bileşeni pozitif olan bir vektör hangi tarafa yönelir?',o:['Güneydoğu','Kuzeybatı','Kuzeydoğu','Güneybatı'],a:1,e:'x negatif = batı, y pozitif = kuzey: II. bölge, kuzeybatı tarafı.'},
 {v:[[2,3,'a⃗'],[4,-5,'b⃗']],s:'Çizimdeki a⃗ ve b⃗ için a⃗ + b⃗ nedir?',o:['(6, −2)','(6, 8)','(−2, 8)','(2, −2)'],a:0,e:'Bileşenler işaretleriyle toplanır: x: 2 + 4 = 6; y: 3 + (−5) = −2.'},
 {v:[[3,4,'a⃗'],[3,-4,'b⃗']],s:'Çizimdeki a⃗ ve b⃗ için a⃗ − b⃗ nedir?',o:['(6, 0): 6 N doğu','(0, 0): sıfır','(0, 8): 8 N kuzey','(0, −8): 8 N güney'],a:2,e:'a⃗ − b⃗ = (3 − 3, 4 − (−4)) = (0, 8). Büyüklükleri eşit (5 N) ama yönleri farklı olan iki vektörün farkı sıfır değildir.'},
 {s:'6 N ve 8 N\'luk iki kuvvetin bileşkesi 10 N ise aralarındaki açı kaç derecedir?',o:['0°','60°','90°','180°'],a:2,e:'6² + 8² = 100 = 10²: Pisagor sağlanıyor, kuvvetler dik. 0°\'de 14 N, 180°\'de 2 N olurdu; 60°\'de 10 N\'dan büyük olurdu.'},
 {s:'Bir kuvvetin yatay bileşeni, kuvvetin büyüklüğünün tam yarısı ise kuvvet yatayla kaç derece açı yapar?',o:['30°','45°','60°','90°'],a:2,e:'30-60-90 üçgeninde yarı kenar 30°\'nin karşısındadır. Yatay bileşen yarıysa 30° düşeyle yapılan açıdır; yatayla açı 60°.'},
 {s:'Eşit büyüklükte iki kuvvetin bileşkesi de aynı büyüklükte ise aralarındaki açı kaçtır?',o:['60°','90°','120°','180°'],a:2,e:'120°\'de paralelkenar iki eşkenar üçgene ayrılır; bileşke köşegeni kenara eşittir: R = F.'}];
let BA={i:0,s:0,log:[]};
function baSvg(vs){const W=720,H=360,X=360,Y=180,S=32;let h='<div class="svgwrap"><svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="Vektör çizimi"></svg></div>';return {h,draw:svg=>{grid(svg,X,Y,S,W,H);const cols=[css('--navy2'),css('--gold')];vs.forEach((v,i)=>{const P=[X+v[0]*S,Y-v[1]*S];arrow(svg,X,Y,P[0],P[1],cols[i%2],4);tx(svg,[P[0]+(v[0]>=0?8:-8),P[1]+(v[1]>=0?-6:18)],v[2],cols[i%2],{a:v[0]>=0?'start':'end',H:H});});}};}
function drawBA(){const box=$('#baGame');if(BA.i>=BAQ.length){box.innerHTML='<div class="readout">Puan: '+BA.s+' / '+BAQ.length+'</div>'+BA.log.map(l=>'<div class="q '+(l.ok?'right':'wrong')+'"><div class="stem">'+l.q+'</div><div class="fb">'+(l.ok?'✔ ':'✘ Doğru: <b>'+l.d+'</b> · ')+l.e+'</div></div>').join('');return;}
  const q=BAQ[BA.i];const pic=q.v?baSvg(q.v):null;
  box.innerHTML='<div class="readout">'+(BA.i+1)+' / '+BAQ.length+' · Puan '+BA.s+'</div><div class="q"><div class="stem">'+q.s+'</div>'+(pic?pic.h:'')+'<div class="ctrl">'+q.o.map((o,j)=>'<button class="btn alt" data-ba="'+j+'">'+o+'</button>').join('')+'</div><div class="fb" id="baFb"></div></div>';
  if(pic)pic.draw(box.querySelector('svg'));
  box.querySelectorAll('[data-ba]').forEach(b=>b.onclick=()=>{const ok=+b.dataset.ba===q.a;if(ok)BA.s++;BA.log.push({q:q.s,ok,d:q.o[q.a],e:q.e});box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-ba]').forEach(x=>x.disabled=true);$('#baFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğru: <b>'+q.o[q.a]+'</b>. ')+q.e+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="baNext">Sonraki →</button>';$('#baNext').onclick=()=>{BA.i++;drawBA();};});}
$('#baReset').onclick=()=>{BA={i:0,s:0,log:[]};drawBA();};
/* --- Dengeyi kur --- */
const DNR=[[[3,0],[0,4]],[[5,2],[-1,3]],[[4,-3],[4,3]],[[-2,5],[6,-2]],[[6,0],[-3,3]]];
const DNC={W:720,H:360,X:300,Y:190,S:24};
let DN={r:0,x:0,y:0,solved:0};
function drawDN(){const R=DNR[DN.r],F1=R[0],F2=R[1];$('#dnx').value=DN.x;$('#dny').value=DN.y;
  const svg=$('#dnSvg');svg.innerHTML='';grid(svg,DNC.X,DNC.Y,DNC.S,DNC.W,DNC.H);const P=(x,y)=>[DNC.X+x*DNC.S,DNC.Y-y*DNC.S];
  const c1=css('--navy2'),c2=css('--gold'),c3=css('--tip'),bad=css('--bad'),ok=css('--ok');
  const O=P(0,0),A=P(F1[0],F1[1]),B=P(F1[0]+F2[0],F1[1]+F2[1]),sx=F1[0]+F2[0]+DN.x,sy=F1[1]+F2[1]+DN.y,C=P(sx,sy);
  arrow(svg,O[0],O[1],A[0],A[1],c1,4);tx(svg,mid(O,A),'F₁',c1,{H:360});arrow(svg,A[0],A[1],B[0],B[1],c2,4);tx(svg,mid(A,B),'F₂',c2,{H:360});
  if(DN.x||DN.y){arrow(svg,B[0],B[1],C[0],C[1],c3,4);tx(svg,mid(B,C),'F₃',c3,{H:360});}
  svg.appendChild(el('circle',{cx:C[0],cy:C[1],r:11,fill:c3,opacity:.25}));svg.appendChild(el('circle',{cx:O[0],cy:O[1],r:5,fill:css('--ink')}));
  const done=!sx&&!sy;if(!done)arrow(svg,O[0],O[1],C[0],C[1],bad,2.5,'6 4');
  const s1=F1[0]+F2[0],s2=F1[1]+F2[1];
  $('#dnOut').innerHTML='Tur '+(DN.r+1)+' / '+DNR.length+' &nbsp;·&nbsp; F⃗₁ = ('+fmtN(F1[0])+', '+fmtN(F1[1])+'), F⃗₂ = ('+fmtN(F2[0])+', '+fmtN(F2[1])+'), F⃗₃ = ('+fmtN(DN.x)+', '+fmtN(DN.y)+')<br>ΣF⃗ = ('+fmtN(sx)+', '+fmtN(sy)+')'+(done?' &nbsp;<span style="color:var(--ok)"><b>✔ Bileşke sıfır: kapalı üçgen, denge.</b> F⃗₃ = −(F⃗₁ + F⃗₂) = ('+fmtN(-s1)+', '+fmtN(-s2)+'); |F⃗₃| = |F⃗₁ + F⃗₂| = '+magTxt(s1,s2)+' N.</span>':' &nbsp;<span style="color:var(--ink2)">büyüklük '+magTxt(sx,sy)+' N (kırmızı kesikli ok). F⃗₃\'ün ucunu başlangıç noktasına (siyah nokta) getir.</span>');
  if(done&&!DN.solved)DN.solved=1;}
function dnFromEvent(e){const r=$('#dnSvg').getBoundingClientRect();const sx=(e.clientX-r.left)*DNC.W/r.width,sy=(e.clientY-r.top)*DNC.H/r.height;const gx=Math.round((sx-DNC.X)/DNC.S),gy=Math.round((DNC.Y-sy)/DNC.S);const F=DNR[DN.r];
  DN.x=Math.max(-9,Math.min(9,gx-F[0][0]-F[1][0]));DN.y=Math.max(-8,Math.min(8,gy-F[0][1]-F[1][1]));drawDN();}
let dnDrag=false;$('#dnSvg').addEventListener('pointerdown',e=>{dnDrag=true;dnFromEvent(e);});$('#dnSvg').addEventListener('pointermove',e=>{if(dnDrag)dnFromEvent(e);});window.addEventListener('pointerup',()=>dnDrag=false);
['#dnx','#dny'].forEach(s=>$(s).addEventListener('input',()=>{DN.x=Math.max(-9,Math.min(9,Math.round(+$('#dnx').value||0)));DN.y=Math.max(-8,Math.min(8,Math.round(+$('#dny').value||0)));drawDN();}));
$('#dnNext').onclick=()=>{DN={r:(DN.r+1)%DNR.length,x:0,y:0,solved:0};drawDN();};
$('#dnReset').onclick=()=>{DN.x=0;DN.y=0;drawDN();};
function stopAll(){}
"""
build({'TITLE':'Fizik 9 · Hafta 4 · Vektörlerde İşlemler','CRUMB':'Fizik · Ünite 2 Kuvvet ve Hareket · Hafta 4','SUBTITLE':'Uç uca ve paralelkenar yöntemi, vektör çıkarma, bileşke sınırları, dik bileşenler','PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Ünite 2 · Hafta 4','KEY':'ah9-fiz-h04','PACKAGE':'Fizik 9 · Ünite 2 · Hafta 4 · Vektörlerde işlemler','PAKET':'fiz-h04','HAFTA':'4','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawTL();drawBZ();drawAR();drawBA();drawDN();'},'fiz-h04.html')
