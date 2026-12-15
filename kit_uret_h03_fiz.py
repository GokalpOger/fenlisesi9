import json
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>"Ne kadar?" yetmez; "hangi yöne?"</h1>
  <p class="lead">Geçen hafta her büyüklüğü sayı × birim olarak yazdık: 25 m/s, 14,3 cm, 70 kg. Bu hafta bir ayrım daha ekliyoruz: bazı büyüklükler için sayı yeter (kütle, zaman, sıcaklık), bazıları için sayı tek başına <em>eksik</em> bilgidir (kuvvet, hız, yer değiştirme). "25 m/s" diyen bir navigasyon seni eve götüremez; "25 m/s kuzeye" götürür. İşte fiziğin iki dili: skalerler ve vektörler.</p>
  <div class="card">
    <p><b>Skaler</b> nicelik yalnız büyüklükle (sayı ve birimle) tam olarak belirtilir. <b>Vektörel</b> nicelik için büyüklüğün yanında <b>doğrultu</b> ve <b>yön</b> de gerekir; ok ile gösterilir. Bu hafta okların dilini öğreneceğiz: bir vektörün ögeleri, eşit ve zıt vektörler, bir vektörü sayıyla çarpmak ve aynı doğrultudaki vektörleri toplamak. Ünite 2 "Kuvvet ve Hareket"in bütün hesapları bu dile dayanır: kuvvet, hız, ivme hep vektördür.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Bir bisikletli sabah İzmit'ten Sapanca'ya 45 km pedal çeviriyor, öğleden sonra aynı yoldan dönüyor. Akşam telefonundaki uygulama "90 km" yazıyor; GPS'in başlangıç ve bitiş noktası ise aynı: "yer değiştirme 0". Hangisi haklı? İkisi de, çünkü biri skaler, öbürü vektörel bir şeyi ölçüyor. Ayrıntı 4. sekmede.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Kuvvet ve Hareket)</div>Skaler ve vektörel nicelikleri özellikleriyle karşılaştırmak, benzerlik ve farklarını listelemek · bir vektörü büyüklük, doğrultu ve yön ile göstermek · eşit ve zıt vektörleri ayırt etmek · bir vektörün sayıyla çarpımını yorumlamak · aynı doğrultudaki vektörlerin yön ve büyüklükleri hakkında çıkarım yapmak (bileşke) · uzaklık–yer değiştirme ve sürat–hız çiftlerini ayırt etmek.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: ölçüm = sayı × birim</b><p>Her büyüklük bir birimle karşılaştırılarak ölçülür: 25 m/s, 3,5 N, 2 sa. Bu hafta o sayının "yeterli" mi "eksik" mi olduğunu soracağız.</p></div>
    <div class="card"><b>2 hafta önce: fizik ölçerek konuşur</b><p>"Hızlı", "ağır", "güçlü" fizikte cevap değildir; sayı ve birim ister. Bu haftadan sonra bazı sorular bir şey daha isteyecek: yön.</p></div>
    <div class="card"><b>Ortaokuldan kuvvet oku</b><p>Kuvveti bir okla çizdin: okun uzunluğu büyüklüğü, ucu yönü gösterir; birim newton (N). Dengelenmiş kuvvetlerde net kuvvet sıfırdır. Bu hafta o okun kurallarını netleştiriyoruz.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Matematik H1: √(x²) = |x|. Bu hafta aynı fikir: bir vektörün <em>büyüklüğü</em> mutlak değer gibidir, asla negatif olmaz; eksi işareti yalnız <em>yönü</em> söyler. −5 m yer değiştirmenin büyüklüğü 5 m'dir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Skaler ve vektörel nicelikler: "yön" sorusu eksik mi, saçma mı?</h3>
  <p>Bir niceliğin skaler mi vektörel mi olduğunu anlamak için basit bir test var: değerin sonuna bir yön ekle. <em>"Kütle 5 kg kuzeye"</em>: saçma; kütle skalerdir. <em>"Kuvvet 10 N"</em>: eksik, hangi yöne? Kuvvet vektöreldir. Skalerde yön anlamsız, vektörde yön zorunludur.</p>
  <table>
    <tr><th>Skaler (yalnız büyüklük)</th><th>Vektörel (büyüklük + doğrultu + yön)</th></tr>
    <tr><td>kütle (70 kg)</td><td>kuvvet (20 N doğuya)</td></tr>
    <tr><td>zaman (45 s)</td><td>yer değiştirme (3 km batıya)</td></tr>
    <tr><td>sıcaklık (−5 °C)</td><td>hız (25 m/s kuzeye)</td></tr>
    <tr><td>sürat (25 m/s)</td><td>ivme (2 m/s² güneye)</td></tr>
    <tr><td>alınan yol / uzaklık (90 km)</td><td>ağırlık (yerin merkezine doğru)</td></tr>
    <tr><td>enerji, iş, güç, hacim, yoğunluk, basınç, elektrik yükü</td><td>momentum, elektrik alan (ileride)</td></tr>
  </table>
  <div class="box def"><div class="t">Benzerlikler ve farklar</div><b>Benzer:</b> ikisinin de büyüklüğü (sayı × birim) vardır; ikisi de ölçülür. <b>Fark:</b> vektörün ayrıca doğrultusu ve yönü vardır; skalerler sıradan sayılar gibi toplanır (5 kg + 3 kg = 8 kg), vektörler yönleri hesaba katılarak toplanır (5 N + 3 N, yönlere göre 8 N de 2 N de olabilir).</div>
  <div class="box warn"><div class="t">Tuzak: eksi işareti = vektör değildir</div>−5 °C sıcaklık, −200 J enerji, −2 C elektrik yükü: hepsi skaler. Buradaki eksi, yön değil; bir ölçekteki sıfıra göre konumu ya da bir türü (yükün cinsini) gösterir. Buna karşılık sayı doğrusu üzerindeki −5 m yer değiştirme <em>vektördür</em>; eksi burada "batıya" demektir. İşaretin anlamı niceliğe göre değişir.</div>

  <h3>3.2 Vektörün ögeleri ve gösterimi</h3>
  <p>Vektör bir okla temsil edilir. Okun başladığı nokta <b>uygulama noktası</b>, üzerinde bulunduğu doğru <b>doğrultu</b> (yatay, düşey, kuzey-güney…), ok ucunun gösterdiği taraf <b>yön</b> (doğu, batı, yukarı…), okun uzunluğu ise ölçekle birlikte <b>büyüklük</b>tür. Vektör a⃗ ya da koyu harfle (<b>a</b>) yazılır; büyüklüğü |a⃗| ile gösterilir ve daima sıfır ya da pozitiftir.</p>
  <div class="formula"><div class="m">a⃗ : &nbsp;büyüklük |a⃗| = 5 N &nbsp;·&nbsp; doğrultu: yatay &nbsp;·&nbsp; yön: doğu</div><div class="why">Bir doğrultunun iki yönü vardır: yatay doğrultuda doğu ve batı. "Doğrultu" ile "yön" aynı şey değildir.</div></div>
  <div class="sim">
    <h3>Vektör çizici</h3>
    <div class="hint">Izgarada ok ucunu sürükle (ya da bileşenleri yaz); simülasyon büyüklüğü, doğrultuyu ve yönü okusun. 1 kare = 1 birim. Ucu yatay ya da düşey eksene getirince doğrultu adının nasıl değiştiğine, (3, 4) gibi noktalarda büyüklüğün nasıl tam sayı çıktığına dikkat et.</div>
    <div class="ctrl">
      <label>Doğu bileşeni <input type="number" id="vcx" value="3" min="-8" max="8" style="width:70px"></label>
      <label>Kuzey bileşeni <input type="number" id="vcy" value="4" min="-4" max="4" style="width:70px"></label>
      <button id="vcReset" class="alt">Sıfırla</button>
    </div>
    <div class="svgwrap"><svg id="vcSvg" viewBox="0 0 720 380" role="img" aria-label="Vektör çizici" style="touch-action:none;cursor:crosshair"></svg></div>
    <div class="readout" id="vcOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aynı okun üç ögesini ayrı ayrı okumayı: uzunluk büyüklük, doğru doğrultu, uç yön. Bileşen işaretlerini değiştirince büyüklük değişmez ama yön değişir; bu, "büyüklük asla negatif olmaz" kuralının görsel hâli. Dik bileşenlerden büyüklük bulmak (3-4-5) gelecek haftanın "bileşenlere ayırma" konusunun ilk adımıdır.</div>

  <h3>3.3 Eşit ve zıt vektörler</h3>
  <p>Bir vektörü kendisine paralel olarak taşımak onu değiştirmez: <b>başlangıç noktası vektörün kimliğinin parçası değildir</b>. İki vektör büyüklük, doğrultu ve yön bakımından aynıysa <b>eşittir</b> (a⃗ = b⃗). Büyüklük ve doğrultuları aynı, yönleri ters ise <b>zıt</b>tır (b⃗ = −a⃗). Bir ögesi bile farklıysa ne eşit ne zıttır.</p>
  <div class="sim">
    <h3>Eşit mi, zıt mı? Dedektör</h3>
    <div class="hint">A vektörü sabit. B'nin başlangıç noktasını ve bileşenlerini ayarlayarak görevi tamamla: önce B'yi A'ya eşit yap, sonra zıttı. Dedektör üç ögeyi ayrı ayrı kontrol eder; başlangıç noktasının hiçbir ögeyi etkilemediğini gör.</div>
    <div class="ctrl">
      <label>Görev <select id="ezTask" style="font:inherit;padding:6px;border-radius:8px"><option value="eq">B'yi A'ya eşit yap</option><option value="op">B'yi A'nın zıttı yap</option><option value="free">Serbest</option></select></label>
      <label>B başlangıç x <input type="range" id="ezsx" min="-8" max="8" value="1"><output id="ezsxo">1</output></label>
      <label>B başlangıç y <input type="range" id="ezsy" min="-4" max="4" value="-3"><output id="ezsyo">−3</output></label>
      <label>B doğu bileşeni <input type="range" id="ezbx" min="-6" max="6" value="3"><output id="ezbxo">3</output></label>
      <label>B kuzey bileşeni <input type="range" id="ezby" min="-4" max="4" value="-2"><output id="ezbyo">−2</output></label>
    </div>
    <div class="svgwrap"><svg id="ezSvg" viewBox="0 0 720 380" role="img" aria-label="Eşit ve zıt vektörler"></svg></div>
    <div class="readout" id="ezOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Eşitlik ve zıtlığın "resme benziyor mu" sorusu değil, üç ögenin tek tek karşılaştırılması olduğunu. Aynı doğrultu için bileşen oranı aynı olmalı (3:2 ile 6:4 aynı doğrultudur), aynı büyüklük için uzunluk aynı, aynı yön için işaretler aynı. Başlangıç noktası ne kadar uzağa taşınırsa taşınsın hüküm değişmez.</div>

  <h3>3.4 Bir vektörü sayıyla çarpmak</h3>
  <p>k bir gerçek sayı (skaler) olsun. k·a⃗ vektörünün büyüklüğü |k|·|a⃗| olur; doğrultusu a⃗ ile aynıdır; yönü k pozitifse a⃗ ile aynı, negatifse terstir. k = −1 için −a⃗ (zıt vektör); k = 0 için <b>sıfır vektörü</b>: büyüklüğü 0, yönü tanımsız.</p>
  <div class="formula"><div class="m">|k·a⃗| = |k|·|a⃗| &nbsp;·&nbsp; k &gt; 0: aynı yön &nbsp;·&nbsp; k &lt; 0: zıt yön</div><div class="why">Skaler × vektör = vektör. Fizikte en ünlü örnek: kuvvet = kütle × ivme (F⃗ = m·a⃗). Kütle skaler, ivme vektör, kuvvet ivme yönünde bir vektör.</div></div>
  <div class="sim">
    <h3>Vektörü sayıyla çarp</h3>
    <div class="hint">k'yi −3 ile 3 arasında kaydır; k·a⃗ vektörünün uzunluğu ve yönü nasıl değişiyor? k = 0'da ne kaldığına, k = −1'de neye dönüştüğüne bak.</div>
    <div class="ctrl"><label>k <input type="range" id="kk" min="-3" max="3" step="0.5" value="2"><output id="kko">2</output></label></div>
    <div class="svgwrap"><svg id="kSvg" viewBox="0 0 720 200" role="img" aria-label="Vektörün sayıyla çarpımı"></svg></div>
    <div class="readout" id="kOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Sayıyla çarpma vektörü aynı doğru üzerinde tutar: yalnız uzunluk ve yön değişir, doğrultu asla. Bu yüzden k·a⃗ ile a⃗ daima "aynı doğrultuda"dır (bir sonraki bölümün konusu).</div>

  <h3>3.5 Aynı doğrultudaki vektörler: sayı doğrusu gibi</h3>
  <p>Aynı doğru üzerindeki vektörler için bir <b>işaret sistemi</b> seçilir: örneğin doğu +, batı −. O andan itibaren vektörler işaretli sayılar gibi toplanır. Aynı yönlü vektörlerde büyüklükler toplanır; zıt yönlülerde farkı alınır ve sonuç büyük olanın yönündedir. Bir vektörle zıttının toplamı sıfır vektörüdür: a⃗ + (−a⃗) = 0⃗. Sonuç vektöre <b>bileşke</b> denir.</p>
  <div class="formula"><div class="m">12 N (doğu) + 7 N (batı) + 3 N (doğu) &nbsp;⇒&nbsp; +12 − 7 + 3 = +8 &nbsp;⇒&nbsp; 8 N doğuya</div><div class="why">Büyüklüklerin toplamı 22 N'dir ama bileşke 8 N: vektör toplamı yönleri hesaba katar.</div></div>
  <div class="sim">
    <h3>Aynı doğrultuda bileşke</h3>
    <div class="hint">Üç kuvvet aynı doğru üzerinde bir kutuya etki ediyor (doğu +, batı −). Kaydırıcıları değiştir; oklar uç uca dizilsin ve bileşke altta çizilsin. Bileşkeyi sıfır yapmayı dene: kaç farklı yolla olur?</div>
    <div class="ctrl">
      <label>F₁ <input type="range" id="f1" min="-15" max="15" value="12" step="1"><output id="f1o">12</output> N</label>
      <label>F₂ <input type="range" id="f2" min="-15" max="15" value="-7" step="1"><output id="f2o">−7</output> N</label>
      <label>F₃ <input type="range" id="f3" min="-15" max="15" value="3" step="1"><output id="f3o">3</output> N</label>
    </div>
    <div class="svgwrap"><svg id="blSvg" viewBox="0 0 720 240" role="img" aria-label="Aynı doğrultuda bileşke"></svg></div>
    <div class="readout" id="blOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aynı doğrultuda vektör toplamının işaretli sayı toplamına indirgendiğini ve "büyüklükler toplamı ≠ bileşke" gerçeğini. Bileşke sıfırken kutu dengededir; bu, gelecek haftaların "net kuvvet" ve "denge" kavramlarının çekirdeğidir.</div>

  <h3>3.6 Uzaklık–yer değiştirme, sürat–hız</h3>
  <table>
    <tr><th>Skaler</th><th>Vektörel</th></tr>
    <tr><td><b>Alınan yol (uzaklık):</b> izlenen yolun toplam uzunluğu; hep ≥ 0; parçalar toplanır.</td><td><b>Yer değiştirme:</b> ilk konumdan son konuma çizilen ok; yolun şekline bakmaz; büyüklüğü ≤ alınan yol.</td></tr>
    <tr><td><b>Ortalama sürat</b> = toplam yol / toplam süre</td><td><b>Ortalama hız</b> = yer değiştirme / toplam süre (yönü yer değiştirme yönünde)</td></tr>
    <tr><td>Anlık sürat: hız vektörünün büyüklüğü</td><td>Anlık hız: o andaki sürat + yön</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: "sürat = hızın büyüklüğü" her zaman geçerli mi?</div>Anlık değerler için evet. Ortalamalar için hayır: gidip dönen bisikletlinin ortalama sürati 18 km/sa iken ortalama hızı 0'dır; çünkü yol 90 km, yer değiştirme 0. Yol ile yer değiştirme farklıysa ortalamalar da farklıdır.</div>
  <div class="box warn"><div class="t">Tuzak: kütle ve ağırlık</div>Kütle skalerdir (kg), ağırlık kütleye etki eden yer çekimi kuvvetidir: vektör (N), yönü yerin merkezine doğru. Ay'da kütlen aynı kalır, ağırlığın altıda birine düşer. F⃗ = m·g⃗: skaler × vektör = vektör.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Bisiklet uygulaması 90 km diyor, GPS 0 m: kim haklı?</h3>
    <p><b>Durum:</b> İzmit → Sapanca 45 km, aynı yoldan dönüş 45 km. Gidiş 3 saat (yokuş), dönüş 2 saat.</p>
    <p><b>Kavramla bağ:</b> Uygulama tekerleğin döndüğü mesafeyi toplar: alınan yol, skaler, 90 km. GPS başlangıç ile bitişi karşılaştırır: yer değiştirme, vektör, 0.</p>
    <p><b>Hesap:</b> Ortalama sürat = 90 km / 5 sa = 18 km/sa. Ortalama hız = 0 / 5 sa = 0. Gidişteki ortalama sürat 15 km/sa, dönüşte 22,5 km/sa. Ortalama sürat, bu ikisinin aritmetik ortalaması olan 18,75 <em>değil</em>, 18 km/sa'dir; çünkü yavaş bölümde daha uzun süre geçti.</p>
    <p><b>Sonuç:</b> İki cihaz iki farklı niceliği ölçüyor; antrenman için yol ve sürat, konum için yer değiştirme ve hız anlamlıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · 1999 depremi: "büyüklük" kelimesinin iki anlamı</h3>
    <p><b>Durum:</b> 17 Ağustos 1999'da Kuzey Anadolu Fayı'nın iki tarafı birbirine göre yaklaşık 4 m kaydı; depremin büyüklüğü 7,4 olarak ölçüldü.</p>
    <p><b>Kavramla bağ:</b> Fay boyunca kayma bir <em>yer değiştirme</em>dir: doğrultusu fay hattı (yaklaşık doğu-batı), yönü belirli (sağ yanal atım: karşı taraf sağa kayar), büyüklüğü 4 m: tam bir vektör. "Büyüklük 7,4" ise açığa çıkan enerjiyle ilgili yönsüz bir ölçek değeri: skaler.</p>
    <p><b>Analiz:</b> Aynı kelime ("büyüklük") bir vektörün uzunluğunu da, bir skalerin değerini de adlandırabilir. Fizikte kavramı kelime değil, "yön sorusu" belirler: 4 m'nin yönü vardır, 7,4'ün yoktur.</p>
    <p><b>Sonuç:</b> Deprem haritalarındaki oklar kayma vektörleridir; renk ölçekleri ise skaler büyüklük ve şiddet değerleridir.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Telefonun içindeki skalerler ve vektörler</h3>
    <p><b>Durum:</b> Telefon günde 12 000 adım saydı; harita uygulaması "evden 1,2 km kuzeydoğudasın" dedi; pusula kuzeyi gösterdi.</p>
    <p><b>Kavramla bağ:</b> Adım sayısı ve yürünen mesafe skalerdir (sayaç yön bilmez). Konum, referans noktasına (ev) göre bir yer değiştirme vektörüdür: büyüklük 1,2 km, yön kuzeydoğu. Pusula ise bir doğrultu-yön göstergesidir.</p>
    <p><b>Analiz:</b> Telefondaki ivmeölçer üç doğrultudaki ivmeyi ayrı ayrı ölçer; ekran döndürme, adım sayma ve deprem uyarı uygulamaları bu vektörün bileşenlerini okur. Akşam eve dönünce adım sayacı 12 000'de kalır ama konum vektörü sıfırlanır.</p>
    <p><b>Sonuç:</b> Aynı cihazda iki tür nicelik yan yana çalışır; hangisinin işe yaradığı soruya bağlıdır: "ne kadar yürüdüm" skaler, "neredeyim" vektör.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · İzmit Körfezi'nde kano ve akıntı: aynı doğrultuda toplama</h3>
    <p><b>Durum:</b> Durgun suda 3 m/s süratle kürek çekebilen bir kano, 1 m/s hızla akan bir akıntıda 400 m'lik sahil şeridini gidip dönüyor.</p>
    <p><b>Kavramla bağ:</b> Kanonun suya göre hızı ile akıntının hızı aynı doğrultudadır; kıyıya göre hız, bu iki vektörün bileşkesidir: aynı yönde 3 + 1 = 4 m/s, zıt yönde 3 − 1 = 2 m/s.</p>
    <p><b>Hesap:</b> Gidiş 400/4 = 100 s, dönüş 400/2 = 200 s; toplam 300 s. Durgun suda aynı tur 800/3 ≈ 267 s sürerdi: akıntı "gidişte kazandırdığını dönüşte fazlasıyla geri alır", çünkü yavaş bölümde daha uzun kalınır.</p>
    <p><b>Sonuç:</b> Aynı doğrultudaki vektörler işaretli sayılar gibi toplanır; ama süre hesabında bu toplamın <em>tersi</em> devreye girdiği için etki simetrik değildir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Skaler mi, vektörel mi?</h3>
    <div class="hint">14 nicelik; her biri için karar ver. Eksi işaretli skalerler ve "büyüklük" kelimesi tuzak olarak gelir. Gerekçe her cevaptan sonra görünür.</div>
    <div id="game"></div>
    <div class="ctrl"><button id="gmReset" class="alt">Oyunu sıfırla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>"Yön sorusu" testinin her nicelikte işlediğini: yön eklemek saçma oluyorsa skaler, eksikliği gideriyorsa vektörel. İşaret, birim ya da sayının büyüklüğü bu karara etki etmez.</div>
  <div class="sim">
    <h3>Yol ve yer değiştirme kaydedici</h3>
    <div class="hint">Doğu-batı doğrultusunda yürü (her metre 1 saniye sürsün). Sayaç alınan yolu, ok ise yer değiştirmeyi kaydeder. Başlangıca dönünce ne olduğuna, ortalama sürat ile ortalama hızın nasıl ayrıştığına bak.</div>
    <div class="ctrl"><button data-d="2">2 m doğu →</button><button data-d="-2">← 2 m batı</button><button data-d="5">5 m doğu →</button><button data-d="-5">← 5 m batı</button><button id="ykReset" class="alt">Sıfırla</button></div>
    <div class="svgwrap"><svg id="ykSvg" viewBox="0 0 720 200" role="img" aria-label="Yol ve yer değiştirme"></svg></div>
    <div class="readout" id="ykOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Yol her adımda büyür, yer değiştirme küçülebilir ya da sıfırlanabilir. Ortalama sürat hep 1 m/s kalırken ortalama hız yer değiştirmeye bağlı olarak değişir: iki nicelik aynı yürüyüşten farklı şeyler öğrenir.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Oyunda hangi tuzağa düştün: eksi işaretli skaler mi, "büyüklük" kelimesi mi? &nbsp; 2) Kaydedicide yer değiştirmeyi sıfır yapmanın kaç yolu var; yol bu sırada ne oldu? &nbsp; 3) Vektör çizicide (3, 4) ve (−3, −4) için dedektör ne der; (6, 8) için ne der? Gerekçesini üç ögeyle yaz.</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · 5 kg, 20 N doğuya, −10 °C, 12 m/s kuzeye, 3 s ve 40 km/sa niceliklerini sınıflandır</h3>
    <ol class="steps"><li>Yön testi uygula: "5 kg kuzeye" saçma → skaler. "20 N doğuya" yön var ve gerekli → vektörel. "−10 °C": eksi yön değil, ölçek → skaler.</li><li>"12 m/s kuzeye": hız → vektörel. "3 s" → skaler. "40 km/sa": yön verilmemiş, sürat → skaler.<div class="why">Aynı sayı × birim (m/s) yönle birlikte hız, yönsüz sürat olur: skaler/vektörel ayrımı birime değil, yön bilgisine bağlıdır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · a⃗ büyüklüğü 4 birim, doğuya. 2a⃗, −a⃗ ve −½a⃗ vektörlerini tanımla</h3>
    <ol class="steps"><li>2a⃗: büyüklük 2·4 = 8 birim, yön doğu (k &gt; 0).</li><li>−a⃗: büyüklük 4 birim, yön batı (zıt vektör).</li><li>−½a⃗: büyüklük 0,5·4 = 2 birim, yön batı.<div class="why">Üçünün de doğrultusu aynı (yatay); yalnız uzunluk ve yön değişti.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir öğrenci 8 m doğuya, 3 m batıya, sonra 2 m doğuya yürüyor; toplam 10 s sürüyor. Yol, yer değiştirme, ortalama sürat ve ortalama hız?</h3>
    <ol class="steps"><li>Yol = 8 + 3 + 2 = 13 m (skaler; işaretsiz toplanır).</li><li>Yer değiştirme: doğu + al: +8 − 3 + 2 = +7 → 7 m doğuya.</li><li>Ortalama sürat = 13/10 = 1,3 m/s. Ortalama hız = 7/10 = 0,7 m/s doğuya.<div class="why">Hız cevabında yön yazılmadıysa cevap eksiktir; sürat cevabına yön yazmak ise anlamsızdır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Halat çekme: aynı doğrultuda 120 N doğu, 80 N doğu, 150 N batı. Bileşke? Dengelemek için hangi kuvvet eklenmeli?</h3>
    <ol class="steps"><li>Doğu +: +120 + 80 − 150 = +50 → bileşke 50 N doğuya.</li><li>Denge için bileşke sıfır olmalı: 50 N batıya bir kuvvet eklenir (bileşkenin zıttı).<div class="why">Büyüklükler toplamı 350 N olsa da halat 50 N ile çekiliyor; ip yönü kazanan tarafı, sayı ise farkı söyler.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · 3 km doğuya, sonra 4 km kuzeye yürüyen birinin yolu ve yer değiştirmesi</h3>
    <ol class="steps"><li>Yol = 3 + 4 = 7 km.</li><li>Yer değiştirme başlangıçtan bitişe çizilen ok: dik kenarları 3 ve 4 olan dik üçgenin hipotenüsü. Pisagor: √(3² + 4²) = √25 = 5 km. Yön: kuzeydoğu tarafı (doğuya 3, kuzeye 4).</li><li>Karşılaştır: 5 &lt; 7. Yer değiştirmenin büyüklüğü yolu ancak düz çizgide yürüyünce yakalar.<div class="why">Aynı doğrultuda olmayan vektörlerde büyüklükler doğrudan toplanmaz; gelecek hafta bunun genel yöntemini (uç uca ekleme, paralelkenar) öğreneceksin. Burada dik açı sayesinde Pisagor yetti.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Gidiş 3 saat, dönüş 2 saat, tek yön 45 km: ortalama sürat neden 18,75 değil?</h3>
    <ol class="steps"><li>Gidiş sürati 45/3 = 15 km/sa; dönüş 45/2 = 22,5 km/sa. Aritmetik ortalama 18,75 km/sa: <em>yanlış</em> yol.</li><li>Tanım: ortalama sürat = toplam yol / toplam süre = 90/5 = 18 km/sa.</li><li>Neden farklı? Yavaş bölüm (15 km/sa) 3 saat, hızlı bölüm 2 saat sürdü; süreler eşit olmadığından süratlerin ortalaması ağırlıksız kalır. Ortalama hız ise 0/5 = 0: yer değiştirme sıfır.<div class="why">Süratlerin ortalaması yalnızca <em>eşit sürelerde</em> ortalama sürate eşittir; eşit yollarda değil.</div></li></ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi. Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Skaler / vektörel</b>Skaler: yalnız büyüklük (kütle, zaman, sıcaklık, sürat, yol, enerji, basınç). Vektörel: büyüklük + doğrultu + yön (kuvvet, hız, ivme, yer değiştirme, ağırlık). Test: yön ekle; saçma mı, eksik mi?</div>
    <div class="card"><b>Vektörün ögeleri</b>Ok: uzunluk = büyüklük (|a⃗| ≥ 0), doğru = doğrultu, uç = yön. Bir doğrultunun iki yönü vardır. Paralel taşıma vektörü değiştirmez.</div>
    <div class="card"><b>Eşit, zıt, k·a⃗</b>Eşit: üç öge aynı. Zıt: büyüklük ve doğrultu aynı, yön ters (−a⃗). k·a⃗: büyüklük |k|·|a⃗|; k &lt; 0 yönü çevirir; k = 0 sıfır vektörü.</div>
    <div class="card"><b>Aynı doğrultuda toplama</b>İşaret sistemi seç (doğu +), işaretli topla. Aynı yön: büyüklükler toplanır; zıt yön: fark, büyük olanın yönünde. a⃗ + (−a⃗) = 0⃗. Ort. sürat = yol/süre; ort. hız = yer değiştirme/süre.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Eksi işaretli her niceliği vektör sanmak: −5 °C, −200 J skalerdir; işaret ölçek ya da türdür.</li>
    <li>Doğrultu ile yönü karıştırmak: yatay bir doğrultu, doğu ve batı olmak üzere iki yön içerir.</li>
    <li>Aynı doğrultuda büyüklükleri düşünmeden toplamak: 30 N doğu + 20 N batı = 10 N doğu, 50 N değil.</li>
    <li>Gidip dönen için "yer değiştirme = 90 km" demek: yer değiştirme başlangıç-bitiş vektörüdür, sıfır.</li>
    <li>Süratlerin aritmetik ortalamasını ortalama sürat sanmak: doğrusu toplam yol / toplam süre.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta yalnız aynı doğru üzerindeki vektörleri topladık. Peki 3 km doğu + 4 km kuzey nasıl 5 km oldu? Gelecek hafta: <b>vektörlerde işlemler</b> (uç uca ekleme, paralelkenar yöntemi, bileşenlere ayırma ve bileşkenin alabileceği en küçük/en büyük değer). Hazırlık: 5 N ve 3 N iki kuvvetin bileşkesi 2 N ile 8 N arasında olmalı. Neden 9 N olamaz, neden 1 N olamaz?</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> 90 km/sa kaç m/s\'dir?',"o":['25 m/s','90 m/s','324 m/s','9 m/s'],"a":0,"e":'km/sa → m/s için 3,6\'ya böl: 90/3,6 = 25. Bu hafta 25 m/s\'nin yalnız "ne kadar hızlı" dediğini, "hangi yöne" demediğini göreceğiz.'},
 {"s":'<span class="tag">2 hafta önce</span> Fizik açısından "bu araba hızlı" ifadesi neden yetersizdir?',"o":['Ölçülmüş bir sayı ve birim içermez','Araba fiziğin konusu değildir','Hız skaler olduğu için','Cümle çok kısa olduğu için'],"a":0,"e":'Fizik ölçerek konuşur: "hızlı" yerine "25 m/s" (ve bu haftadan sonra "25 m/s kuzeye").'},
 {"s":'<span class="tag">Matematik H1 köprüsü</span> √((−5)²) işleminin sonucu kaçtır?',"o":['5','−5','±5','25'],"a":0,"e":'√(x²) = |x|: kare kök işareti siler, sonuç 5. Bu hafta aynı fikir: eksi işareti yönü, mutlak değer büyüklüğü söyler; −5 m yer değiştirmenin büyüklüğü 5 m\'dir.'}]
QUIZ_L=[
 {"s":'Aşağıdaki niceliklerden hangisi skalerdir?',"o":['Sıcaklık','Hız','Kuvvet','Yer değiştirme'],"a":0,"e":'Sıcaklığın büyüklüğü vardır, yönü yoktur; "20 °C kuzeye" anlamsızdır. Diğer üçü yön gerektirir.'},
 {"s":'Bir vektörü eksiksiz tanımlamak için gerekli olanlar hangisidir?',"o":['Büyüklük, doğrultu ve yön','Yalnız büyüklük ve birim','Yalnız yön','Büyüklük ve zaman'],"a":0,"e":'Ok modeli: uzunluk büyüklüğü, üzerinde bulunduğu doğru doğrultuyu, ok ucu yönü verir. Biri eksikse vektör belirsiz kalır.'},
 {"s":'Aynı büyüklük, aynı doğrultu ve aynı yöne sahip; fakat farklı noktalardan başlayan iki vektör için hangisi doğrudur?',"o":['Eşittir; başlangıç noktası vektörü değiştirmez','Farklıdır; başlangıç noktaları farklı olduğundan','Zıt vektörlerdir','Karşılaştırılamaz'],"a":0,"e":'Vektör kendisine paralel taşınabilir; üç öge aynıysa vektörler eşittir.'},
 {"s":'−a⃗ vektörü için hangisi doğrudur?',"o":['a⃗ ile aynı büyüklük ve doğrultuda, zıt yöndedir','a⃗\'dan daha küçük büyüklüktedir','a⃗ ile aynı yöndedir','Büyüklüğü negatiftir'],"a":0,"e":'Eksi işareti yalnız yönü ters çevirir; büyüklük daima sıfır ya da pozitiftir.'},
 {"tag":'bağlam',"s":'Bir bisikletli sabah İzmit\'ten Sapanca\'ya 45 km pedal çeviriyor, öğleden sonra aynı yoldan geri dönüyor. Gün sonunda aldığı yol ve yer değiştirmesi sırasıyla nedir?',"o":['90 km ve 0','0 ve 90 km','90 km ve 90 km','45 km ve 45 km'],"a":0,"e":'Yol skalerdir, parçalar toplanır: 90 km. Yer değiştirme ilk konumdan son konuma çizilen vektördür; başlangıca dönüldüğü için sıfırdır.'},
 {"s":'Aynı doğrultuda etki eden 30 N doğuya, 20 N batıya ve 10 N batıya kuvvetlerinin bileşkesi nedir?',"o":['Sıfır','60 N doğuya','20 N doğuya','40 N batıya'],"a":0,"e":'Doğuyu + al: 30 − 20 − 10 = 0. Bileşke sıfır: kuvvetler dengede. 60 N büyüklüklerin toplamıdır, vektörlerin değil.'},
 {"s":'−5 °C sıcaklık değeri için hangisi doğrudur?',"o":['Skalerdir; eksi işareti yön değil, ölçekteki konumu gösterir','Vektöreldir; eksi işareti yön belirtir','Skalerdir; ama pozitif olduğunda vektörel olur','Vektöreldir; çünkü birimi vardır'],"a":0,"e":'"−5 °C batıya" anlamsızdır. İşaret, seçilen ölçeğin sıfırına göredir; kelvin cinsinden aynı sıcaklık 268 K\'dir, işaret bile kalmaz.'},
 {"tag":'bağlam',"s":"İzmit Körfezi'nde bir kano, akıntı yönünde 600 m'lik yolu 100 s'de, aynı yolu akıntıya karşı 300 s'de alıyor. Kanonun durgun sudaki sürati ve akıntının hızı sırasıyla kaç m/s'dir?","o":['4 m/s ve 2 m/s','6 m/s ve 2 m/s','2 m/s ve 4 m/s','8 m/s ve 4 m/s'],"a":0,"e":"Akıntı yönünde v + u = 600/100 = 6 m/s; akıntıya karşı v − u = 600/300 = 2 m/s. Taraf tarafa toplayınca 2v = 8 → v = 4 m/s; çıkarınca 2u = 4 → u = 2 m/s. 6 m/s akıntı yönündeki bileşke hızdır, kanonun kendi sürati değildir; 2 ve 4'ü yer değiştirmek kano ile akıntıyı karıştırmaktır; 8 ve 4 toplamları ikiye bölmeyi unutmaktır."},
 {"s":'Büyüklüğü 6 N olan, doğuya yönelmiş a⃗ vektörü için −½·a⃗ vektörü nedir?',"o":['3 N batıya','3 N doğuya','12 N batıya','6 N batıya'],"a":0,"e":'Sayıyla çarpma: büyüklük |k|·|a⃗| = 0,5 · 6 = 3 N; k negatif olduğundan yön tersine döner: batıya.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> 17 Ağustos 1999 depreminde Kuzey Anadolu Fayı boyunca yer kabuğunun iki tarafı birbirine göre yaklaşık 4 m kaydı; depremin büyüklüğü 7,4 olarak ölçüldü; sarsıntı yaklaşık 45 saniye sürdü.<br>Bu bilgilerdeki niceliklerden hangisi vektöreldir?',"o":['Fay boyunca kayma (yer değiştirme)','Deprem büyüklüğü 7,4','Sarsıntı süresi','Depremde açığa çıkan enerji'],"a":0,"e":'Kayma, belirli bir doğrultu ve yönde bir yer değiştirmedir. "Büyüklük" sözcüğüne rağmen 7,4 yönsüz bir ölçek değeridir; süre ve enerji de skalerdir.'},
 {"s":'Bir sürücü düz bir yolda 1 saatte 45 km doğuya, ardından 1 saatte 15 km batıya gidiyor. Tüm yolculuk için ortalama sürati ve ortalama hızı sırasıyla nedir?',"o":['30 km/sa ve 15 km/sa doğuya','30 km/sa ve 30 km/sa doğuya','15 km/sa ve 30 km/sa doğuya','30 km/sa ve 0'],"a":0,"e":'Ortalama sürat = toplam yol / toplam süre = (45 + 15)/2 = 30 km/sa. Yer değiştirme 45 − 15 = 30 km doğuya; ortalama hız = 30/2 = 15 km/sa doğuya. "30 km/sa doğuya", yer değiştirmeyi süreye bölmeyi unutmaktır; üçüncü seçenek iki niceliği yer değiştirmektir; sürücü başlangıca dönmediği için ortalama hız sıfır değildir.'},
 {"s":'Bir öğrenci 3 km doğuya, sonra 4 km kuzeye yürüyor. Aldığı yol ve yer değiştirmesinin büyüklüğü sırasıyla kaç km\'dir?',"o":['7 ve 5','5 ve 7','7 ve 7','5 ve 5'],"a":0,"e":'Yol = 3 + 4 = 7 km. Yer değiştirme başlangıçtan bitişe çizilen vektördür; dik bileşenlerden Pisagor ile √(3² + 4²) = 5 km. Vektörler aynı doğrultuda olmadığından büyüklükler toplanmaz.'},
 {"open":True,"s":'Kütle skaler, ağırlık vektörel bir niceliktir. F⃗ = m·g⃗ ilişkisini kullanarak bunun nedenini açıkla; Ay\'da kütle ve ağırlık ne olur?',"ans":'Kütle madde miktarıdır, yönü yoktur. Ağırlık, kütleye etki eden yer çekimi kuvvetidir: skaler m ile vektör g⃗ çarpılınca g⃗ yönünde (yerin merkezine doğru) bir vektör çıkar. Ay\'da kütle aynı kalır; g küçük olduğundan ağırlık yaklaşık altıda birine düşer, yönü Ay\'ın merkezine doğrudur.',"e":'Skaler × vektör = vektör (g⃗ yönünde) gerekçesi ve Ay karşılaştırması beklenir.'},
 {"open":True,"s":'"Sürat, hızın büyüklüğüdür; öyleyse ortalama sürat de ortalama hızın büyüklüğüne eşittir." Bu iddiayı sayısal bir örnekle çürüt.',"ans":'Anlık değerler için doğru, ortalamalar için yanlış. Gidiş-dönüş örneği: 45 km gidip dönen bisikletli 5 saatte 90 km yol alır → ortalama sürat 18 km/sa; yer değiştirme sıfır → ortalama hız 0. Yol ile yer değiştirme farklı olduğunda ortalamalar ayrışır.',"e":'Yol / yer değiştirme farkına dayanan sayısal örnek beklenir.'}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- yardımcılar --- */
function fmtN(v){if(Number.isInteger(v))return String(v).replace('-','−');return (Math.round(v*100)/100).toString().replace('.',',').replace('-','−');}
function arrow(svg,x1,y1,x2,y2,col,w,dash){const L=Math.hypot(x2-x1,y2-y1);if(L<1){svg.appendChild(el('circle',{cx:x1,cy:y1,r:5,fill:col}));return;}const ux=(x2-x1)/L,uy=(y2-y1)/L,hl=Math.min(14,L*0.5);const bx=x2-ux*hl,by=y2-uy*hl;svg.appendChild(el('line',{x1,y1,x2:bx,y2:by,stroke:col,'stroke-width':w||4,'stroke-linecap':'round','stroke-dasharray':dash||'none'}));svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(bx-uy*hl*0.5)+' '+(by+ux*hl*0.5)+' L'+(bx+uy*hl*0.5)+' '+(by-ux*hl*0.5)+' Z',fill:col}));}
function grid(svg,cx,cy,step,w,h){const ln=css('--line'),ink=css('--ink');for(let x=cx%step;x<=w;x+=step)svg.appendChild(el('line',{x1:x,y1:0,x2:x,y2:h,stroke:ln}));for(let y=cy%step;y<=h;y+=step)svg.appendChild(el('line',{x1:0,y1:y,x2:w,y2:y,stroke:ln}));svg.appendChild(el('line',{x1:0,y1:cy,x2:w,y2:cy,stroke:ink,'stroke-width':1.5}));svg.appendChild(el('line',{x1:cx,y1:0,x2:cx,y2:h,stroke:ink,'stroke-width':1.5}));svg.appendChild(el('text',{x:w-40,y:cy-6,'font-size':'12',fill:ink},'doğu →'));svg.appendChild(el('text',{x:cx+6,y:14,'font-size':'12',fill:ink},'↑ kuzey'));}
function dirWords(x,y){if(!x&&!y)return 'sıfır vektörü (yön tanımsız)';const ew=x>0?'doğu':x<0?'batı':'',ns=y>0?'kuzey':y<0?'güney':'';if(!ns)return ew;if(!ew)return ns;return ns+ew+' tarafı ('+Math.abs(x)+' '+ew+', '+Math.abs(y)+' '+ns+')';}
function dirLine(x,y){if(!x&&!y)return '—';if(!y)return 'yatay (doğu-batı)';if(!x)return 'düşey (kuzey-güney)';return 'eğik (yatayla açı yapan doğru)';}
function magTxt(x,y){const m2=x*x+y*y,m=Math.sqrt(m2);return Number.isInteger(m)?String(m):'√'+m2+' ≈ '+fmtN(m);}
/* --- Vektör çizici --- */
const VC={x:3,y:4};const VCW=720,VCH=380,VCS=40,VCX=360,VCY=200;
function drawVC(){const svg=$('#vcSvg');svg.innerHTML='';grid(svg,VCX,VCY,VCS,VCW,VCH);const nv=css('--navy2'),gd=css('--gold'),ink=css('--ink');const x2=VCX+VC.x*VCS,y2=VCY-VC.y*VCS;
  if(VC.x)svg.appendChild(el('line',{x1:VCX,y1:VCY,x2,y2:VCY,stroke:gd,'stroke-width':2,'stroke-dasharray':'5 4'}));if(VC.y)svg.appendChild(el('line',{x1:x2,y1:VCY,x2,y2,stroke:gd,'stroke-width':2,'stroke-dasharray':'5 4'}));
  arrow(svg,VCX,VCY,x2,y2,nv,5);svg.appendChild(el('circle',{cx:x2,cy:y2,r:9,fill:nv,opacity:.25}));svg.appendChild(el('text',{x:Math.min(x2+10,600),y:Math.max(y2-8,16),'font-size':'16','font-weight':'700',fill:nv},'a⃗ = ('+fmtN(VC.x)+', '+fmtN(VC.y)+')'));
  $('#vcx').value=VC.x;$('#vcy').value=VC.y;
  $('#vcOut').innerHTML='<b>Büyüklük</b> |a⃗| = '+magTxt(VC.x,VC.y)+' birim &nbsp;·&nbsp; <b>Doğrultu:</b> '+dirLine(VC.x,VC.y)+' &nbsp;·&nbsp; <b>Yön:</b> '+dirWords(VC.x,VC.y)+(!VC.x&&!VC.y?'':'<br><span style="color:var(--ink2)">Büyüklük asla negatif değil; işaretler yalnız yönü değiştirir. Aynı doğru üzerindeki iki yönden birini seçtin.</span>');}
function vcFromEvent(e){const r=$('#vcSvg').getBoundingClientRect();const sx=(e.clientX-r.left)*VCW/r.width,sy=(e.clientY-r.top)*VCH/r.height;VC.x=Math.max(-8,Math.min(8,Math.round((sx-VCX)/VCS)));VC.y=Math.max(-4,Math.min(4,Math.round((VCY-sy)/VCS)));drawVC();}
let vcDrag=false;$('#vcSvg').addEventListener('pointerdown',e=>{vcDrag=true;vcFromEvent(e);});$('#vcSvg').addEventListener('pointermove',e=>{if(vcDrag)vcFromEvent(e);});window.addEventListener('pointerup',()=>vcDrag=false);
['#vcx','#vcy'].forEach(s=>$(s).addEventListener('input',()=>{VC.x=Math.max(-8,Math.min(8,Math.round(+$('#vcx').value||0)));VC.y=Math.max(-4,Math.min(4,Math.round(+$('#vcy').value||0)));drawVC();}));
$('#vcReset').onclick=()=>{VC.x=3;VC.y=4;drawVC();};
/* --- Eşit / zıt dedektörü --- */
const EZA={sx:-6,sy:-1,x:3,y:2};
function drawEZ(){const sx=+$('#ezsx').value,sy=+$('#ezsy').value,bx=+$('#ezbx').value,by=+$('#ezby').value,task=$('#ezTask').value;$('#ezsxo').value=fmtN(sx);$('#ezsyo').value=fmtN(sy);$('#ezbxo').value=fmtN(bx);$('#ezbyo').value=fmtN(by);
  const svg=$('#ezSvg');svg.innerHTML='';grid(svg,360,200,40,720,380);const nv=css('--navy2'),gd=css('--gold');const P=(x,y)=>[360+x*40,200-y*40];
  let a=P(EZA.sx,EZA.sy),a2=P(EZA.sx+EZA.x,EZA.sy+EZA.y);arrow(svg,a[0],a[1],a2[0],a2[1],nv,5);svg.appendChild(el('text',{x:a2[0]+8,y:a2[1]-6,'font-size':'16','font-weight':'700',fill:nv},'A⃗ = (3, 2)'));
  let b=P(sx,sy),b2=P(sx+bx,sy+by);arrow(svg,b[0],b[1],b2[0],b2[1],gd,5);svg.appendChild(el('text',{x:Math.min(b2[0]+8,600),y:Math.max(b2[1]-6,16),'font-size':'16','font-weight':'700',fill:gd},'B⃗ = ('+fmtN(bx)+', '+fmtN(by)+')'));
  const magA=Math.hypot(EZA.x,EZA.y),magB=Math.hypot(bx,by);const sameMag=Math.abs(magA-magB)<1e-9;const parallel=(EZA.x*by-EZA.y*bx)===0&&(bx||by);const dot=EZA.x*bx+EZA.y*by;const sameDir=parallel&&dot>0,oppDir=parallel&&dot<0;
  const chk=(ok,t)=>'<span style="color:'+(ok?'var(--ok)':'var(--bad)')+'">'+(ok?'✔':'✘')+' '+t+'</span>';
  let h=chk(sameMag,'büyüklük: |A⃗| = '+magTxt(EZA.x,EZA.y)+', |B⃗| = '+magTxt(bx,by))+' &nbsp; '+chk(!!parallel,'doğrultu: '+(parallel?'aynı doğru üzerinde/paralel':'farklı'))+' &nbsp; '+(parallel?chk(true,'yön: '+(sameDir?'aynı':'ters')):chk(false,'yön: karşılaştırılamaz (doğrultu farklı)'))+'<br>';
  const isEq=sameMag&&sameDir,isOp=sameMag&&oppDir;
  h+='<b>Hüküm:</b> '+(isEq?'B⃗ = A⃗ (eşit vektörler)':isOp?'B⃗ = −A⃗ (zıt vektörler)':'ne eşit ne zıt')+'. ';
  if(task==='eq')h+=isEq?'<span style="color:var(--ok)">Görev tamam. Başlangıç noktasını kaydır: hüküm değişmez.</span>':'<span style="color:var(--gold)">Görev: eşit yap → bileşenler (3, 2) olmalı; başlangıç serbest.</span>';
  else if(task==='op')h+=isOp?'<span style="color:var(--ok)">Görev tamam: B⃗ = −A⃗. Başlangıç noktası yine önemsiz.</span>':'<span style="color:var(--gold)">Görev: zıt yap → bileşenler (−3, −2) olmalı.</span>';
  else h+='<span style="color:var(--ink2)">(6, 4) dene: doğrultu ve yön aynı ama büyüklük iki katı: eşit değil, B⃗ = 2A⃗.</span>';
  $('#ezOut').innerHTML=h;}
['#ezsx','#ezsy','#ezbx','#ezby','#ezTask'].forEach(s=>$(s).addEventListener('input',drawEZ));
/* --- k·a --- */
function drawK(){const k=+$('#kk').value;$('#kko').value=fmtN(k);const svg=$('#kSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ink=css('--ink'),ln=css('--line');const ox=360,oy=110,ax=80;
  svg.appendChild(el('line',{x1:20,y1:oy,x2:700,y2:oy,stroke:ln}));for(let i=-4;i<=4;i++){svg.appendChild(el('line',{x1:ox+i*ax,y1:oy-5,x2:ox+i*ax,y2:oy+5,stroke:ink}));svg.appendChild(el('text',{x:ox+i*ax,y:oy+22,'text-anchor':'middle','font-size':'11',fill:css('--ink2')},i));}
  arrow(svg,ox,oy-40,ox+ax,oy-40,ink,3);svg.appendChild(el('text',{x:ox+ax+8,y:oy-36,'font-size':'14',fill:ink},'a⃗ (1 birim, doğu)'));
  arrow(svg,ox,oy+45,ox+k*ax,oy+45,k<0?gd:nv,5);svg.appendChild(el('text',{x:ox+(k*ax)+(k>=0?10:-10),y:oy+50,'text-anchor':k>=0?'start':'end','font-size':'14','font-weight':'700',fill:k<0?gd:nv},k+'·a⃗'));
  $('#kOut').innerHTML='k = '+fmtN(k)+' → |k·a⃗| = |'+fmtN(k)+'|·1 = <b>'+fmtN(Math.abs(k))+' birim</b>, yön: <b>'+(k>0?'doğu (a⃗ ile aynı)':k<0?'batı (a⃗ ile zıt)':'tanımsız (sıfır vektörü)')+'</b>'+(k===-1?'. Bu tam olarak −a⃗, zıt vektör.':'')+(k===1?', a⃗\'nın kendisi.':'')+'<br><span style="color:var(--ink2)">Doğrultu hiç değişmedi: yatay. Değişen yalnız uzunluk ve yön.</span>';}
$('#kk').addEventListener('input',drawK);
/* --- Aynı doğrultuda bileşke --- */
function drawBL(){const f=[+$('#f1').value,+$('#f2').value,+$('#f3').value];$('#f1o').value=fmtN(f[0]);$('#f2o').value=fmtN(f[1]);$('#f3o').value=fmtN(f[2]);const svg=$('#blSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),ink=css('--ink'),ln=css('--line');const ox=360,pk=[0,f[0],f[0]+f[1],f[0]+f[1]+f[2]].map(Math.abs),sc=Math.min(14,330/Math.max(10,...pk));
  svg.appendChild(el('line',{x1:20,y1:130,x2:700,y2:130,stroke:ink,'stroke-width':1.5}));svg.appendChild(el('rect',{x:ox-22,y:108,width:44,height:44,rx:6,fill:css('--sky'),stroke:nv}));svg.appendChild(el('text',{x:ox,y:170,'text-anchor':'middle','font-size':'11',fill:css('--ink2')},'kutu'));svg.appendChild(el('text',{x:690,y:120,'text-anchor':'end','font-size':'12',fill:ink},'doğu +'));
  let cur=0;const cols=[nv,gd,'#7a4d00'];f.forEach((v,i)=>{const y=40+i*26;if(v){arrow(svg,ox+cur*sc,y,ox+(cur+v)*sc,y,cols[i],4);svg.appendChild(el('text',{x:ox+(cur+v/2)*sc,y:y-8,'text-anchor':'middle','font-size':'12',fill:cols[i]},'F'+(i+1)+' = '+fmtN(v)));}else svg.appendChild(el('text',{x:ox+cur*sc,y:y+4,'font-size':'12',fill:cols[i]},'F'+(i+1)+' = 0'));cur+=v;});
  const R=f[0]+f[1]+f[2];if(R){arrow(svg,ox,205,ox+R*sc,205,ok,6);svg.appendChild(el('text',{x:ox+R*sc/2,y:228,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ok},'bileşke = '+fmtN(R)+' N'));}else{svg.appendChild(el('circle',{cx:ox,cy:205,r:6,fill:ok}));svg.appendChild(el('text',{x:ox,y:228,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ok},'bileşke = 0 (denge)'));}
  const absSum=Math.abs(f[0])+Math.abs(f[1])+Math.abs(f[2]);
  $('#blOut').innerHTML='Bileşke = ('+f.map(fmtN).join(') + (')+') = <b>'+fmtN(R)+' N</b> → '+(R>0?'<b>'+fmtN(R)+' N doğuya</b>':R<0?'<b>'+fmtN(-R)+' N batıya</b>':'<b>sıfır: kuvvetler dengede</b>')+'. Büyüklüklerin toplamı '+absSum+' N'+(absSum!==Math.abs(R)?', bileşkeden farklı, çünkü yönler farklı.':', hepsi aynı yönde olduğundan bileşkeye eşit.');}
['#f1','#f2','#f3'].forEach(s=>$(s).addEventListener('input',drawBL));
/* --- Skaler mi vektörel mi? --- */
const GB=['Skaler','Vektörel'];
const GQ=[['Kütle: 70 kg',0,'"70 kg kuzeye" anlamsız; madde miktarının yönü yoktur.'],['Kuvvet: 20 N',1,'Hangi yöne? Yön eksik: vektörel.'],['Sıcaklık: −5 °C',0,'Eksi işareti yön değil, ölçek konumu. Skaler.'],['Hız: 12 m/s kuzeye',1,'Yön verilmiş ve gerekli: vektörel.'],['Sürat: 12 m/s',0,'Yönsüz "ne kadar hızlı": skaler.'],['Yer değiştirme: 3 km batıya',1,'Başlangıçtan bitişe ok: vektörel.'],['Alınan yol: 90 km',0,'Yolun uzunluğu, yön bilgisi taşımaz.'],['Zaman: 45 s',0,'Zamanın yönü yoktur (fizikte skaler).'],['İvme: 2 m/s² güneye',1,'Hız değişiminin yönü vardır: vektörel.'],['Enerji: −200 J',0,'İşaret referans seçimidir; enerji skaler.'],['Ağırlık',1,'Yerin merkezine doğru bir kuvvet: vektörel.'],['Basınç: 2 atm',0,'Her yöne aynı etkir; skalerdir (Ünite 3).'],['Elektrik yükü: −2 C',0,'Eksi, yükün cinsidir; yük skaler.'],['Deprem büyüklüğü: 7,4',0,'"Büyüklük" kelimesine rağmen yönsüz ölçek değeri: skaler.']];
let GM={i:0,s:0,log:[]};
function drawGame(){const box=$('#game');if(GM.i>=GQ.length){box.innerHTML='<div class="readout">Puan: '+GM.s+' / '+GQ.length+'</div>'+GM.log.map(l=>'<div class="q '+(l.ok?'right':'wrong')+'"><div class="stem">'+l.q+'</div><div class="fb">'+(l.ok?'✔ ':'✘ Doğru: <b>'+l.d+'</b> · ')+l.e+'</div></div>').join('');return;}
  const q=GQ[GM.i];box.innerHTML='<div class="readout">'+(GM.i+1)+' / '+GQ.length+' · Puan '+GM.s+'</div><div class="q"><div class="stem" style="font-size:20px">'+q[0]+'</div><div class="ctrl">'+GB.map((b,j)=>'<button class="btn alt" data-v="'+j+'">'+b+'</button>').join('')+'</div><div class="fb" id="gmFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=+b.dataset.v===q[1];if(ok)GM.s++;GM.log.push({q:q[0],ok,d:GB[q[1]],e:q[2]});box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);$('#gmFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğru: <b>'+GB[q[1]]+'</b>. ')+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="gmNext">Sonraki →</button>';$('#gmNext').onclick=()=>{GM.i++;drawGame();};});}
$('#gmReset').onclick=()=>{GM={i:0,s:0,log:[]};drawGame();};
/* --- Yol ve yer değiştirme kaydedici --- */
let YK={pos:0,yol:0,t:0,steps:[]};
function drawYK(){const svg=$('#ykSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),ink=css('--ink'),ln=css('--line');const ox=360,sc=16;
  svg.appendChild(el('line',{x1:20,y1:150,x2:700,y2:150,stroke:ink,'stroke-width':1.5}));for(let m=-20;m<=20;m+=5){svg.appendChild(el('line',{x1:ox+m*sc,y1:145,x2:ox+m*sc,y2:155,stroke:ink}));svg.appendChild(el('text',{x:ox+m*sc,y:172,'text-anchor':'middle','font-size':'11',fill:css('--ink2')},m+' m'));}
  let p=0;YK.steps.slice(0,-8).forEach(d=>p+=d);YK.steps.slice(-8).forEach((d,i)=>{const y=25+i*12;arrow(svg,ox+p*sc,y,ox+(p+d)*sc,y,d>0?nv:gd,3);p+=d;});
  if(YK.steps.length>8)svg.appendChild(el('text',{x:30,y:20,'font-size':'11',fill:css('--ink2')},'(son 8 adım gösteriliyor)'));
  svg.appendChild(el('circle',{cx:ox,cy:150,r:6,fill:'none',stroke:ok,'stroke-width':2}));svg.appendChild(el('text',{x:ox,y:195,'text-anchor':'middle','font-size':'11',fill:ok},'başlangıç'));
  svg.appendChild(el('circle',{cx:ox+YK.pos*sc,cy:150,r:8,fill:css('--bad')}));
  if(YK.pos)arrow(svg,ox,130,ox+YK.pos*sc,130,ok,5);
  const vs=YK.t?YK.yol/YK.t:0,vh=YK.t?YK.pos/YK.t:0;
  $('#ykOut').innerHTML='<b>Süre:</b> '+YK.t+' s &nbsp;·&nbsp; <b>Alınan yol:</b> '+YK.yol+' m &nbsp;·&nbsp; <b>Yer değiştirme:</b> '+(YK.pos?Math.abs(YK.pos)+' m '+(YK.pos>0?'doğu':'batı'):'0')+'<br><b>Ortalama sürat:</b> '+(YK.t?fmtN(vs)+' m/s':'—')+' &nbsp;·&nbsp; <b>Ortalama hız:</b> '+(YK.t?(YK.pos?fmtN(Math.abs(vh))+' m/s '+(YK.pos>0?'doğu':'batı'):'0'):'—')+(YK.steps.length&&!YK.pos?' &nbsp;<span style="color:var(--gold)">Başlangıçtasın: yol '+YK.yol+' m ama yer değiştirme sıfır.</span>':'');}
$$('[data-d]').forEach(b=>b.onclick=()=>{const d=+b.dataset.d;if(Math.abs(YK.pos+d)>20)return;YK.pos+=d;YK.yol+=Math.abs(d);YK.t+=Math.abs(d);YK.steps.push(d);drawYK();});
$('#ykReset').onclick=()=>{YK={pos:0,yol:0,t:0,steps:[]};drawYK();};
function stopAll(){}
"""
build({'TITLE':'Fizik 9 · Hafta 3 · Skaler ve Vektörel Nicelikler','CRUMB':'Fizik · Ünite 2 Kuvvet ve Hareket · Hafta 3','SUBTITLE':'Skaler ve vektörel nicelikler, vektörün ögeleri, eşit-zıt vektörler, aynı doğrultuda bileşke','PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Ünite 2 · Hafta 3','KEY':'ah9-fiz-h03','PACKAGE':'Fizik 9 · Ünite 2 · Hafta 3 · Skaler ve vektörel nicelikler','PAKET':'fiz-h03','HAFTA':'3','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawVC();drawEZ();drawK();drawBL();drawGame();drawYK();'},'fiz-h03.html')
