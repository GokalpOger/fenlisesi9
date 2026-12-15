import json
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Kaynar sudan sivrisineğe: görünmeyen iki dünya</h1>
  <p class="lead">Tuz Gölü'nün kıyısı yazın neden pembeleşir? Bir inek günde yüzlerce litre metanı neden geğirir? Laboratuvarlarda DNA çoğaltan makineler 95 °C'de çalışan enzimleri nereden bulur? Cevapların çoğu tek bir kutuda: <b>arkeler</b>. Aynı hafta ökaryotların en karışık kutusunu da açıyoruz: <b>protistler</b>. Sıtmayı yapan parazit, Körfez'i kaplayan müsilajın kaynağı olan algler, hem bitki hem hayvan gibi davranan öglena hep orada.</p>
  <div class="card">
    <p><b>Plan:</b> Önce arkeler: bakterilerden farkları, hangi aşırı ortamda hangi grubun yaşadığı ve biyoteknolojinin onları neden sevdiği. Sonra protistler: hareket ve beslenme biçimlerine göre altı grup (kamçılılar, silliler, kök ayaklılar, sporlular, algler, cıvık mantarlar), öglenanın ikili doğası ve iki halk sağlığı konusu: <b>sıtma</b> ve <b>amipli dizanteri</b>. Fen lisesi derinliği olarak: arke zarının kimyası, PCR enzimleri, sıtma parazitinin "uyuyan" evresi ve ökaryot hücrenin ortaklıkla doğuşu.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Sıtma etkeni <em>Plasmodium</em> tek hücreli bir canlıdır; ama yaşam döngüsünü tamamlamak için hem bir sivrisineğe hem bir insana muhtaçtır. Neden tek konak yetmez? Ve bu "iki konaklı" yaşam, hastalığa karşı bize hangi iki ayrı cepheyi açar? Cevap 3. ve 5. sekmede.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Tema 2 · Organizasyon → Üç üst âlem: Arke ve Ökarya)</div>Arkeleri bakterilerden ayıran özellikleri (hücre duvarı, histon, zar lipitleri, antibiyotik duyarlılığı, metan üretimi) karşılaştırmak · aşırı ortam koşullarından arke grubunu çıkarmak · arkelerin biyoteknolojik önemini örneklemek · protistleri ökaryot olarak tanıyıp hareket ve beslenme biçimlerine göre gruplamak · öglenanın neden ne bitki ne hayvan sayıldığını açıklamak · sıtma ve amipli dizanteriyi bulaşma yolu ve korunma bakımından değerlendirmek · (fen lisesi) sıtma döngüsünde eşeyli ve eşeysiz evreleri konaklara yerleştirmek.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: üç üst âlem</b><p>Karar sırası: çekirdek var → Ökarya; yok + peptidoglikan var → Bakteri; yok + peptidoglikan yok, histon var → Arke. Bu hafta tablonun "Arke" ve "Ökarya" sütunlarını açıyoruz.</p></div>
    <div class="card"><b>Geçen haftadan: dayanma yapıları</b><p>Endospor bakterinin dayanma yapısıdır, üreme değildir; 100 °C'ye dayanır, 121 °C basınçlı buhar ister. Bu hafta onu protistlerin dayanma yapısı <b>kist</b> ile karşılaştıracağız: kaynatma birini öldürür, diğerini öldürmez.</p></div>
    <div class="card"><b>2 hafta önce: ikili adlandırma</b><p>Cins adı büyük harfle, tür adı küçük harfle, ikisi birlikte italik: <em>Plasmodium falciparum</em>, <em>Entamoeba histolytica</em>. Bu hafta bu adları sık kullanacağız.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Fizik H2 birim çevirme: 1 mm = 1000 μm. Bakteri ≈ 1-5 μm, öglena ≈ 50 μm, paramesyum ≈ 200 μm, amip ≈ 500 μm. Protistlerin bir kısmı çıplak gözle zor da olsa seçilebilir; bakteriler asla.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Arkeler: bakteri gibi görünen, ökaryota akraba olan</h3>
  <p>Geçen hafta Woese'un rRNA karşılaştırmasıyla prokaryotları ikiye böldüğünü gördük. Arkeler mikroskopta bakteriden ayırt edilemez: tek hücreli, çekirdeksiz, genellikle 1-5 μm. Ama moleküler düzeyde başka bir dünyadırlar. Adları "eski" anlamına gelir; ilk bulunan türler sıcak su kaynakları, tuz gölleri ve oksijensiz bataklıklar gibi ilk Dünya'yı andıran ortamlardan izole edildiği için. Bugün biliyoruz ki arkeler okyanuslarda, toprakta ve insan bağırsağında da boldur; "yalnız aşırı ortamda yaşar" düşüncesi bir yanılgıdır.</p>
  <table>
    <tr><th>Özellik</th><th>Bakteriler</th><th>Arkeler</th></tr>
    <tr><td>Hücre tipi, çekirdek</td><td>Prokaryot; çekirdek yok</td><td>Prokaryot; çekirdek yok</td></tr>
    <tr><td>Hücre duvarı</td><td><b>Peptidoglikan</b> var</td><td>Peptidoglikan <b>yok</b> (protein ya da farklı polimerler)</td></tr>
    <tr><td>DNA'ya bağlı histon</td><td>Yok</td><td>Var (ökaryotlarınkine benzer)</td></tr>
    <tr><td>Zar lipitleri (fen lisesi)</td><td>Ester bağlı, düz zincir</td><td><b>Eter</b> bağlı, dallı zincir; bazılarında tek katmanlı zar</td></tr>
    <tr><td>RNA polimeraz, ribozom</td><td>Basit, kendine özgü</td><td>Ökaryotlarınkine benzer, daha karmaşık</td></tr>
    <tr><td>Streptomisin, kloramfenikol</td><td>Duyarlı</td><td>Duyarsız</td></tr>
    <tr><td>Metan üretimi</td><td>Yok</td><td>Yalnız arkeler (metanojenler) yapar</td></tr>
    <tr><td>Klorofille fotosentez</td><td>Var (siyanobakteriler)</td><td>Yok</td></tr>
    <tr><td>Hastalık yapma</td><td>Bazı türler</td><td>İnsanda hastalık yaptığı kesin gösterilmiş arke bilinmiyor</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: "aşırı ortam = arke"</div>Aşırı ortam bir ipucudur, kanıt değil. 70 °C'lik kaynaklarda yaşayan <em>Thermus aquaticus</em> bir <b>bakteridir</b> (peptidoglikanı var). Karar yine hücre duvarı, histon ve zar lipitleriyle verilir.</div>

  <h3>3.2 Aşırı ortamların ustaları</h3>
  <table>
    <tr><th>Grup</th><th>Koşul</th><th>Nerede?</th><th>Hayatta kalma hilesi</th></tr>
    <tr><td><b>Termofil / hipertermofil</b></td><td>45-80 °C / 80 °C'nin üstü (bilinen rekor ≈ 120 °C)</td><td>Sıcak su kaynakları, deniz tabanındaki hidrotermal bacalar</td><td>Isıya dayanıklı enzimler, eter bağlı zar</td></tr>
    <tr><td><b>Aşırı halofil (tuzcul)</b></td><td>%15-30 tuz (deniz suyu ≈ %3,5)</td><td>Tuz gölleri, tuzlalar</td><td>Hücre içinde potasyum biriktirip ozmotik dengeyi korur; kırmızı-pembe pigmentler</td></tr>
    <tr><td><b>Metanojen</b></td><td>Oksijensiz ortam</td><td>Bataklık, çeltik tarlası, inek işkembesi, çöp sahası, insan bağırsağı</td><td>H₂ ve CO₂'den metan (CH₄) üretip enerji kazanır; oksijen onlar için zehirdir</td></tr>
    <tr><td><b>Asidofil</b></td><td>pH 3'ün altı</td><td>Kükürtlü kaynaklar, asidik maden suları</td><td>Hücre içini nötre yakın tutan zar pompaları</td></tr>
  </table>
  <div class="sim">
    <h3>Aşırı ortam haritası</h3>
    <div class="hint">Bir istasyona dokun: koşullar kaydırıcılara yüklenir ve orada yaşayan arke grubu gösterilir. Sonra kaydırıcılarla kendi ortamını kur: sıcaklık, tuz, pH ve oksijen. Alttaki şerit, bilinen canlıların hangi sıcaklığa kadar <em>çoğalabildiğini</em> gösterir (yaklaşık değerler).</div>
    <div class="ctrl" id="aoSt"></div>
    <div class="ctrl">
      <label>Sıcaklık <input type="range" id="aoT" min="0" max="125" step="1" value="37"><output id="aoTo">37</output> °C</label>
      <label>Tuz <input type="range" id="aoS" min="0" max="35" step="0.1" value="1"><output id="aoSo">1</output> %</label>
      <label>pH <input type="range" id="aoP" min="0" max="12" step="0.5" value="7"><output id="aoPo">7</output></label>
      <label>Oksijen <select id="aoO" style="font:inherit;padding:6px;border-radius:8px"><option value="1">Var</option><option value="0">Yok</option></select></label>
    </div>
    <div class="svgwrap"><svg id="aoSvg" viewBox="0 0 420 150" role="img" aria-label="Sıcaklık sınırları şeridi" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="aoOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Arkelerin "aşırı" sayılan koşulların her birinde (sıcak, tuz, asit, oksijensizlik) uzmanlaşmış grupları olduğunu; ama okyanus ve bağırsak istasyonlarının gösterdiği gibi sıradan ortamlarda da yaşadıklarını. Sıcaklık şeridi bir sınıflandırma ipucu verir: 60 °C'nin üstünde ökaryot, yaklaşık 95 °C'nin üstünde bakteri çoğalamaz; oradaki prokaryot büyük olasılıkla arkedir. Metan üretimi ise kesin ipucudur: yalnız arkeler yapar.</div>
  <div class="box def"><div class="t">Fen lisesi derinliği: arke zarı neden dayanıklı?</div>Bakteri ve ökaryot zar lipitlerinde yağ asitleri gliserole <b>ester</b> bağıyla, arkelerde ise dallı zincirler <b>eter</b> bağıyla bağlanır. Eter bağı ısı ve aside karşı daha kararlıdır. Bazı hipertermofil arkelerde lipit iki tabaka yerine zarın iki yüzünü birden geçen tek bir katman oluşturur; yüksek sıcaklıkta "iki tabakanın ayrılması" diye bir sorun kalmaz.</div>

  <h3>3.3 Arkeler ve biyoteknoloji</h3>
  <div class="grid2">
    <div class="card"><b>Isıya dayanıklı enzimler</b><p>DNA'yı laboratuvarda çoğaltan PCR yönteminde karışım her döngüde yaklaşık 95 °C'ye ısıtılır. Ökaryot enzimleri bu sıcaklıkta bozulur. Çözüm, sıcak kaynak canlılarının DNA polimerazları: <em>Pyrococcus furiosus</em> (bir <b>arke</b>) kaynaklı Pfu enzimi ve <em>Thermus aquaticus</em> (bir <b>bakteri</b>) kaynaklı Taq enzimi. Çamaşır deterjanlarındaki sıcağa dayanıklı enzimler de aynı fikrin ürünüdür.</p></div>
    <div class="card"><b>Biyogaz ve atık yönetimi</b><p>Atık su arıtma çamuru, hayvan gübresi ve çöp, oksijensiz tanklarda bakteriler ve metanojen arkeler tarafından birlikte parçalanır. Son ürün metan ağırlıklı biyogazdır: ısı ve elektrik üretiminde yakılır. H3'teki aktif çamur havuzunun (oksijenli, bakteri) oksijensiz kardeşidir.</p></div>
    <div class="card"><b>Diğer kullanımlar</b><p>Tuzcul arkelerin ışıkla çalışan zar pigmenti (bakteriorodopsin) biyoteknoloji araştırmalarında incelenir; asidofil prokaryotlar düşük tenörlü cevherden metal çözmede (biyomadencilik) kullanılır.</p></div>
    <div class="card"><b>Ökaryotun doğuşu (fen lisesi)</b><p>Bugün en güçlü hipoteze göre ilk ökaryot hücre, arke benzeri bir konak hücrenin bir bakteriyi içine alıp onunla ortak yaşamasıyla ortaya çıktı; o bakteri <b>mitokondri</b> oldu (endosimbiyoz). Arkelerin ökaryotlara "yakın akraba" oluşu bu yüzdendir.</p></div>
  </div>

  <h3>3.4 Protistler: ökaryotların "geri kalanı"</h3>
  <p>Protistler âlemi tek bir ortak özellikle değil, bir dışlamayla tanımlanır: <b>ökaryot olup hayvan, bitki ya da mantar olmayan</b> canlılar. Çoğu tek hücreli ve mikroskobiktir; bazıları koloni oluşturur, bazı algler (onlarca metre boyundaki kahverengi algler) çok hücrelidir. Hepsinin zarla çevrili çekirdeği, mitokondrisi (birkaç parazit grup dışında) ve zarlı organelleri vardır. Yaşamları suya bağlıdır: deniz, tatlı su, nemli toprak ya da bir konağın vücut sıvıları.</p>
  <p><b>Beslenme:</b> ototrof (algler; kloroplastla fotosentez), heterotrof (fagositozla avlanma, ölü maddeyi emme, parazitlik) ya da ikisi birden: <b>miksotrof</b> (öglena). <b>Üreme:</b> çoğunlukla eşeysiz (ikiye bölünme, çok parçalı bölünme); birçok grupta eşeyli evreler de vardır. Olumsuz koşulda pek çoğu kalın örtülü, dayanıklı <b>kist</b> oluşturur.</p>
  <h3>Hareket biçimleri</h3>
  <table>
    <tr><th>Hareket yapısı</th><th>Nasıl çalışır?</th><th>Örnek grup</th></tr>
    <tr><td><b>Kamçı</b></td><td>Bir ya da birkaç uzun uzantı; dalga gibi kıvrılarak hücreyi iter ya da çeker</td><td>Kamçılılar (<em>Trypanosoma</em>, <em>Giardia</em>), öglena</td></tr>
    <tr><td><b>Sil</b></td><td>Yüzeyi kaplayan yüzlerce-binlerce kısa uzantı; kürek gibi, dalga hâlinde sırayla çırpar; besini ağız çukuruna da süpürür</td><td>Silliler (<em>Paramecium</em>, <em>Vorticella</em>)</td></tr>
    <tr><td><b>Yalancı ayak</b></td><td>Sitoplazma bir yöne akar, hücre zarı çıkıntı yapar, hücre o yöne "dökülür"; aynı çıkıntılar besini sarıp yutar (fagositoz)</td><td>Kök ayaklılar (<em>Amoeba</em>, <em>Entamoeba</em>), cıvık mantarlar</td></tr>
    <tr><td><b>Hareket organeli yok</b></td><td>Yetişkin evrede kamçı, sil ya da yalancı ayak bulunmaz; konağın sıvılarıyla taşınır</td><td>Sporlular (<em>Plasmodium</em>, <em>Toxoplasma</em>)</td></tr>
  </table>
  <div class="sim">
    <h3>Protist hareket modları</h3>
    <div class="hint">Bir hareket biçimi seç ve canlıyı izle. Kamçının dalgasına, sillerin sırayla çırpılmasına (metakronal dalga) ve yalancı ayağın sitoplazma akışıyla uzamasına bak. Alt satırdaki hızlar yaklaşık değerlerdir; "boy/saniye" canlının kendi boyuna göre hızıdır. Animasyonlar kapalıysa durağan çizim görünür.</div>
    <div class="ctrl"><button id="mvK">Kamçı · öglena</button><button id="mvS" class="alt">Sil · paramesyum</button><button id="mvY" class="alt">Yalancı ayak · amip</button><button id="mvN" class="alt">Organel yok · Plasmodium</button></div>
    <div class="svgwrap"><svg id="mvSvg" viewBox="0 0 420 170" role="img" aria-label="Protist hareket animasyonu" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="mvOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Protistlerin geleneksel gruplarının büyük ölçüde <em>hareket yapısına</em> göre adlandırıldığını: kamçılı, silli, kök (yalancı) ayaklı, sporlu (hareket organelsiz). Hızlar da farklıdır: siller en hızlısı (paramesyum saniyede yaklaşık 1 mm, kendi boyunun birkaç katı), yalancı ayak en yavaşı (saniyede birkaç mikrometre). Yavaş olan amip ise yalancı ayağını aynı zamanda ağız gibi kullanır.</div>
  <div class="box def"><div class="t">Fen lisesi derinliği: kamçı kamçıya benzemez</div>Bakteri kamçısı tabanındaki bir motorla pervane gibi <em>döner</em>; ökaryot kamçısı ve sili ise içindeki mikrotübüllerin (9 + 2 düzeni) birbirine göre kaymasıyla <em>bükülür</em>. Adları aynı, yapıları ve kökenleri farklı: geçen yılki "analog yapı" kavramının hücre düzeyindeki örneği.</div>

  <h3>3.5 Altı grup bir bakışta</h3>
  <table>
    <tr><th>Grup</th><th>Ayırt edici özellik</th><th>Örnekler ve önemi</th></tr>
    <tr><td><b>Kamçılılar</b></td><td>Kamçıyla hareket; çoğu heterotrof, birçoğu parazit</td><td><em>Trypanosoma</em>: Afrika uyku hastalığı (çeçe sineği taşır) · <em>Giardia</em>: kirli suyla ishal · <em>Leishmania</em>: şark çıbanı (tatarcık taşır; Türkiye'nin bazı bölgelerinde görülür)</td></tr>
    <tr><td><b>Silliler</b></td><td>Sil; iki tip çekirdek: büyük çekirdek (makronükleus) günlük metabolizmayı, küçük çekirdek (mikronükleus) kalıtımı ve konjugasyonu yönetir (fen lisesi)</td><td><em>Paramecium</em> (terlik hayvanı): ağız çukuru, besin kofulu, kontraktil koful, savunma iğneleri (trikosist) · <em>Vorticella</em>, <em>Stentor</em></td></tr>
    <tr><td><b>Kök ayaklılar</b></td><td>Yalancı ayak; fagositoz</td><td><em>Amoeba proteus</em> · <em>Entamoeba histolytica</em>: amipli dizanteri · foraminiferler: kalkerli kabukları deniz tabanında kireçtaşı tortusu oluşturur</td></tr>
    <tr><td><b>Sporlular</b></td><td>Yetişkinde hareket organeli yok; hepsi parazit; çok parçalı bölünmeyle çok sayıda yavru hücre</td><td><em>Plasmodium</em>: sıtma · <em>Toxoplasma</em>: kedi dışkısı ve az pişmiş etle bulaşabilir; gebelikte önemli</td></tr>
    <tr><td><b>Algler</b></td><td>Kloroplastlı, fotosentetik; tek hücreli ya da çok hücreli</td><td>Öglena · diatomlar (silis, yani cam kabuklu; fitoplanktonun önemli kısmı) · dinoflagellatlar (bazıları geceleri denizde ışıldar, bazıları zehirli "kırmızı gelgit" yapar) · kırmızı algler (agar: H3'teki bakteri besiyerinin jölesi) · kahverengi algler (aljinat: gıda kıvam verici) · yeşil algler</td></tr>
    <tr><td><b>Cıvık mantarlar</b> (mantarsı protistler)</td><td>Beslenme evresinde amip gibi sürünen, çok çekirdekli dev sitoplazma kütlesi (plazmodyum); kuruyunca spor keseleri</td><td><em>Physarum</em>: çürüyen odunda; ayrıştırıcı. Hücre duvarları ve yaşam döngüleri gerçek mantarlardan farklıdır; ayrıntı H5'te</td></tr>
  </table>
  <p>Deniz fitoplanktonu (algler ve siyanobakteriler birlikte) yeryüzündeki fotosentezin yaklaşık yarısını yapar: soluduğumuz oksijenin önemli bir bölümü ormanlardan değil denizden gelir. Algler deniz besin ağlarının da tabanıdır.</p>
  <div class="box def"><div class="t">Kontraktil koful: tatlı suyun pompası</div>Tatlı sudaki tek hücreli bir protistin sitoplazması çevresindeki sudan daha yoğundur; ozmozla sürekli su girer. Hücre duvarı olmayan bu hücre patlamamak için fazla suyu <b>kontraktil koful</b> ile düzenli aralıklarla dışarı pompalar (enerji harcar). Deniz suyunda yaşayan protistlerde bu koful ya yoktur ya da çok yavaş çalışır; çünkü dışarıdan giren su azdır.</div>
  <div class="box warn"><div class="t">Tuzak: "sporlu = sporla hareket eden"</div>Sporlular adını, yaşam döngüsünde çok sayıda bulaştırıcı hücre (sporozoit) üretmelerinden alır; spor bir hareket yapısı değildir. Yetişkin evrede hareket organelleri yoktur. Benzer biçimde "cıvık mantar" ve "su küfü" adındaki "mantar" bir akrabalık bildirmez.</div>

  <h3>3.6 Öglena: ne bitki ne hayvan</h3>
  <p><em>Euglena</em> tatlı sularda yaşayan, yaklaşık 50 μm boyunda tek hücreli bir canlıdır. Hücresinde hem "bitkisel" hem "hayvansal" saydığımız yapılar bir arada bulunur:</p>
  <div class="grid2">
    <div class="card"><b>Bitkiye benzeyen yanı</b><p>Kloroplastları vardır; ışıkta fotosentez yapar (ototrof). Fazla glikozu nişastaya benzeyen <b>paramilon</b> olarak depolar.</p></div>
    <div class="card"><b>Hayvana benzeyen yanı</b><p>Hücre duvarı yoktur; esnek bir protein örtüsü (pelikula) şeklini değiştirmesine izin verir. Kamçıyla yüzer, <b>göz lekesi</b> ve ışığa duyarlı reseptörle ışığa yönelir. Karanlıkta ortamdaki organik maddeleri hücre zarından emerek heterotrof beslenir. Kontraktil kofulu vardır.</p></div>
  </div>
  <p>Ortama göre beslenme biçimini değiştirebilen bu canlıya <b>miksotrof</b> denir. 19. yüzyılda botanikçiler öglenayı alg, zoologlar hayvan saydı; Ernst Haeckel 1866'da bu tür canlılar için ayrı bir âlem önerdi: Protista. Öglena, iki âlemli sınıflandırmanın neden yetmediğinin canlı kanıtıdır.</p>
  <div class="sim">
    <h3>Öglena ışık deneyi</h3>
    <div class="hint">Işığı ve ortamdaki organik besini aç-kapat, günleri ilerlet. Solda tek bir öglenanın kloroplastlarını, sağda kültürdeki hücre sayısını izle. Soluk eğriler dört tüpün (A-D) hepsini gösterir; kalın eğri senin seçtiğin koşul. Model basitleştirilmiştir, sayılar yaklaşıktır.</div>
    <div class="ctrl">
      <label><input type="checkbox" id="egL" checked> Işık</label>
      <label><input type="checkbox" id="egF"> Organik besin (ör. glikoz)</label>
      <label>Gün <input type="range" id="egD" min="0" max="14" step="1" value="0"><output id="egDo">0</output></label>
    </div>
    <div class="svgwrap"><svg id="egSvg" viewBox="0 0 420 190" role="img" aria-label="Öglena deneyi" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="egOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Öglenanın beslenme biçiminin genetik bir "etiket" değil, ortama verilen bir yanıt olduğunu: ışıkta ototrof, karanlıkta organik besin varsa heterotrof, ikisi birden varsa miksotrof. Karanlıkta kloroplastlar küçülür, ışığa dönünce yeniden gelişir. Dört tüp aynı zamanda bir kontrollü deney tasarımıdır (Biyoloji H1): yalnız bir değişkeni farklı iki tüp karşılaştırılmalıdır.</div>
  <div class="box def"><div class="t">Fen lisesi derinliği: kloroplast nereden geldi?</div>Öglenanın kloroplastı iki değil <b>üç</b> zarla çevrilidir. Açıklama: öglenanın atası bir yeşil algi yutmuş, onu sindirmek yerine içinde yaşatmış (ikincil endosimbiyoz); alg zamanla kloroplasta indirgenmiş. Mitokondrinin bakteri kökeninin (3.3) bir benzeri, bir kat daha iç içe.</div>

  <h3>3.7 Halk sağlığı I: sıtma</h3>
  <p><b>Etken:</b> sporlu bir protist, <em>Plasmodium</em> (insanda en sık <em>P. falciparum</em> ve <em>P. vivax</em>). <b>Taşıyıcı (vektör):</b> <em>Anopheles</em> cinsi sivrisineğin <b>dişisi</b>; yalnız dişiler yumurta gelişimi için kan emer. Sivrisinek hastalığın etkeni değil, aracıdır. Döngü iki konakta tamamlanır:</p>
  <ol class="steps">
    <li><b>Isırık:</b> Enfekte dişi sivrisinek kan emerken tükürüğüyle <b>sporozoitleri</b> kana bırakır.</li>
    <li><b>Karaciğer evresi:</b> Sporozoitler karaciğer hücrelerine girer ve eşeysiz olarak, çok parçalı bölünmeyle çoğalır; binlerce <b>merozoit</b> oluşur. Bu evrede belirti yoktur.<div class="why">Kuluçka dönemi genellikle 1-4 haftadır; kişi hasta olduğunu bilmeden seyahatten dönebilir.</div></li>
    <li><b>Alyuvar evresi:</b> Merozoitler alyuvarlara girer, çoğalır ve alyuvarı patlatır; serbest kalanlar yeni alyuvarlara girer. Patlamalar eş zamanlı olduğunda açığa çıkan maddeler titreme ve yüksek ateş <b>nöbetini</b> başlatır.<div class="why">Nöbetlerin düzenli aralığı alyuvar içi çoğalma süresinden gelir: <em>P. vivax</em>'ta yaklaşık 48 saat. Yıkılan alyuvarlar kansızlığa yol açar.</div></li>
    <li><b>Gametosit:</b> Bazı merozoitler eşey ana hücresine (gametosit) dönüşür; insanda döllenme olmaz.</li>
    <li><b>Sivrisinekte eşeyli üreme:</b> Hastayı ısıran dişi sivrisinek gametositleri alır; midesinde gametler oluşur, döllenme olur (zigot), zigot mide duvarında bir kist içinde binlerce sporozoit üretir; sporozoitler tükürük bezlerine göç eder. Sivrisinek artık bulaştırıcıdır.<div class="why">Eşeyli üreme sivrisinekte, eşeysiz çoğalma insanda olur. Merak sorusunun cevabı: parazitin döllenme evresi sivrisinek midesine, hızlı çoğalma evresi insan kanına uyum sağlamıştır; bu yüzden zincirin iki ayrı halkası, iki ayrı mücadele cephesidir.</div></li>
  </ol>
  <p><b>Korunma ve mücadele:</b> sivrisinekle teması kesmek (cibinlik, kovucu, pencere teli), üreme alanını kurutmak (larvalar durgun suda gelişir: bataklık kurutma, su birikintilerini önleme), hastaları erken tanıyıp tedavi ederek sivrisineğe parazit geçmesini önlemek. Sıtma görülen bir ülkeye gidecekler yolculuktan önce hekime danışmalı, dönüşte ateşlenirlerse seyahatlerini mutlaka söylemelidir. Sıtma Cumhuriyet'in ilk yıllarında Anadolu'nun en büyük sağlık sorunlarından biriydi; 1920'lerde kurulan mücadele örgütü, bataklık kurutma, ilaçlama ve tedavi kampanyalarıyla hastalık büyük ölçüde geriletildi. Güncel durum için Sağlık Bakanlığı kaynakları izlenmelidir.</p>
  <div class="box def"><div class="t">Fen lisesi derinliği: "iyileştim" sandıktan aylar sonra</div><em>P. vivax</em> ve <em>P. ovale</em>'de bazı sporozoitler karaciğerde çoğalmadan uyuyan bir evrede (<b>hipnozoit</b>) bekleyebilir. Yalnız alyuvar evresine etkili ilaçla tedavi edilen kişide bu formlar aylar sonra uyanıp merozoit üretir ve hastalık sivrisinek ısırığı olmadan <b>nüks</b> eder. Bu nedenle tedavide karaciğer evresini hedefleyen ilaçlar da kullanılır. Tarihî ilaç kinin kınakına ağacının kabuğundan, günümüzün temel ilaçlarından artemisinin bir pelin türünden elde edilmiştir.</div>

  <h3>3.8 Halk sağlığı II: amipli dizanteri ve diğerleri</h3>
  <p><b>Etken:</b> kök ayaklı bir protist, <em>Entamoeba histolytica</em>. <b>Bulaşma:</b> dışkı ile kirlenmiş su ve besinlerdeki <b>kistlerin</b> ağız yoluyla alınması (dışkı-ağız yolu). Kistler mide asidine dayanır; bağırsakta açılır, yalancı ayaklı aktif hücreler (trofozoit) bağırsak duvarına girer, yaralar açar: karın ağrısı, kanlı-mukuslu ishal. Ağır olgularda karaciğerde apse gelişebilir. Kistler dışkıyla atılır ve döngü yeni bir kişiye geçer.</p>
  <p><b>Korunma:</b> güvenli içme suyu (şüphede kaynatma), tuvalet sonrası ve yemek öncesi sabunla el yıkama, çiğ yenen sebze-meyveyi temiz suyla yıkama, kanalizasyon ve içme suyu hatlarının ayrı ve sağlam olması. Kaynatma protist kistlerini öldürür; standart klorlama ise kistlere karşı her zaman yeterli değildir.</p>
  <div class="box warn"><div class="t">Karşılaştır: kist ve endospor</div>İkisi de dayanma yapısıdır. Ama bakteri endosporu 100 °C'ye saatlerce dayanır (121 °C gerekir), protist kisti ise kaynatmayla ölür. Kist ayrıca <em>Entamoeba</em>'da bulaşmayı sağlayan evredir.</div>
  <p>Diğer örnekler: <em>Giardia</em> (kamçılı; kamp ve kuyu suyuyla ishal), <em>Toxoplasma</em> (sporlu; kedi dışkısı, az pişmiş et), <em>Leishmania</em> (kamçılı; tatarcık sineği ile; deride iz bırakan şark çıbanı). Ortak ders: protist hastalıklarının çoğu ya bir vektörle ya da kirli su ve besinle bulaşır; ilk savunma hijyen ve çevre düzenlemesidir.</p>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Tuz gölünün pembe kıyısı ve kaplıca suyu</h3>
    <p><b>Durum:</b> Yaz sonunda Tuz Gölü'nün buharlaşan sığ kıyılarında su pembe-kırmızıya döner. Aynı gezide uğranan bir kaplıcanın kaynak ağzında suyun 90 °C'yi aştığı, havuza gelene kadar 40 °C'ye soğutulduğu yazıyor.</p>
    <p><b>Kavramla bağ:</b> Doymuşa yakın tuzlu suda çoğalan <b>aşırı halofil arkeler</b> (ör. <em>Halobacterium</em>) kırmızı-turuncu pigmentler taşır; renge tuza dayanıklı alg <em>Dunaliella</em> da katkı yapar. Kaplıcanın kaynak ağzı ise termofil ve hipertermofil prokaryotların ortamıdır; 40 °C'lik havuz ise "aşırı" değildir.</p>
    <p><b>Analiz:</b> Deniz suyu yaklaşık %3,5, buharlaşan tuz gölü suyu %30'a yakın tuz içerir: yaklaşık 9 kat. Sıradan bir hücre bu suda ozmozla su kaybedip büzülür. Halofil arke ise hücre içine potasyum iyonları biriktirerek iç yoğunluğunu dışarıyla dengeler; enzimleri ancak bu tuzlu iç ortamda çalışır. Tatlı suya konduğunda tersine su alır ve parçalanır. Kaynak ağzındaki 90 °C'de ökaryot yaşamaz (sınır ≈ 60 °C); orada bulunacak prokaryotun arke mi bakteri mi olduğuna ise ancak hücre duvarı ve zar lipitleri karar verir.</p>
    <p><b>Sonuç:</b> Göl kıyısındaki renk, gözle görülen bir arke popülasyonudur. "Aşırı ortam" canlı için değil, bizim için aşırıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · İnek, çöp sahası ve biyogaz: metanojenlerin işi</h3>
    <p><b>Durum:</b> Büyükşehirlerin katı atık depolama sahalarında toprağın altından borularla gaz toplanıp elektrik üretiliyor; benzer tesisler büyükbaş hayvan çiftliklerinde gübreden de gaz elde ediyor. Öte yandan geviş getiren hayvanların sindirim sistemleri önemli bir metan kaynağı olarak anılıyor.</p>
    <p><b>Kavramla bağ:</b> Oksijensiz ortamda (çöp yığınının içi, gübre tankı, işkembe) önce bakteriler (ve işkembede protistler) selüloz ve diğer organik maddeleri parçalar; ortaya çıkan H₂ ve CO₂'yi <b>metanojen arkeler</b> metana (CH₄) çevirir. Metan üretimi yalnız arkelere özgüdür.</p>
    <p><b>Analiz:</b> Metan, 100 yıllık ölçekte CO₂'den yaklaşık 28 kat daha güçlü bir sera gazıdır. Toplanıp yakıldığında CH₄ + 2O₂ → CO₂ + 2H₂O tepkimesiyle enerji verir (Kimya köprüsü). Yanmanın ürünü yine CO₂'dir ama atmosfere salınan metana göre ısınma etkisi çok daha düşüktür; üstelik yerine kullanılan fosil yakıtı da azaltır. H3'teki aktif çamur havuzu (oksijenli, çürükçül bakteriler) atık suyu temizler; oluşan çamurun oksijensiz tanklarda çürütülmesi ise metanojenlerin işidir.</p>
    <p><b>Sonuç:</b> Aynı canlı grubu, salındığında iklim sorunu, toplandığında enerji kaynağıdır; fark mühendislikte.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deniz salyası (müsilaj) ve İzmit Körfezi</h3>
    <p><b>Durum:</b> 2021 baharında Marmara Denizi'nin yüzeyi, İzmit Körfezi dahil, kalın, yapışkan, gri-kahverengi bir tabakayla kaplandı; ağlar tıkandı, dipteki canlılar boğuldu.</p>
    <p><b>Kavramla bağ:</b> Müsilaj, fitoplanktonun (özellikle diatomlar gibi alglerin) aşırı çoğalıp salgıladığı organik maddelerin bakterilerle birlikte oluşturduğu jölemsi kütledir. Algler normalde denizin üreticisi ve oksijen kaynağıdır; sorun, evsel ve sanayi atıklarıyla denize taşınan fazla azot ve fosforun (<b>ötrofikasyon</b>), sıcak ve durgun suyla birleşmesidir.</p>
    <p><b>Analiz:</b> Kalın tabaka ışığı keser, alttaki fotosentez azalır; tabaka çöküp ayrıştırılırken ayrıştırıcılar oksijeni tüketir; dipte oksijensiz bölgeler oluşur. Zincir: fazla besin → aşırı alg çoğalması → salgı → oksijen kaybı → canlı ölümü. Çözüm algleri "öldürmek" değil, besin girdisini kesmektir: ileri arıtma (azot-fosfor giderimi). Benzer bir alg olayı daha masumdur: yaz gecelerinde Marmara'da dalgaların mavi ışıldaması çoğunlukla <em>Noctiluca</em> gibi dinoflagellatların ışık üretiminden kaynaklanır.</p>
    <p><b>Sonuç:</b> Protistler bir denizin hem nefesi hem, dengesi bozulunca, boğucusu olabilir. Hafta 8'de (biyoçeşitliliğin korunması) Körfez'e yeniden döneceğiz.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Depremden sonra: çadır kentte su ve el yıkama</h3>
    <p><b>Durum:</b> Büyük bir depremden sonra şebeke suyu ve kanalizasyon hatları hasar görmüş, binlerce kişi çadır kentte ortak tuvalet ve su tankı kullanıyor. Sağlık ekipleri "suyu kaynatın, ellerinizi sabunla yıkayın, sebzeyi temiz suyla yıkayın" diye uyarıyor.</p>
    <p><b>Kavramla bağ:</b> Kırık bir kanalizasyon borusu içme suyuna karışırsa <em>Entamoeba histolytica</em> kistleri dışkı-ağız yoluyla yayılabilir (amipli dizanteri); aynı yol <em>Giardia</em> ve birçok bakteri için de geçerlidir. Bu bir vektör hastalığı değil, bir <b>sanitasyon</b> hastalığıdır.</p>
    <p><b>Analiz:</b> Kist mide asidine dayanır; tek bir kirli yudum yetebilir. Kaynatma kisti öldürür; standart klor dozu ise kistlere her zaman yetmez. Bir hasta, belirtisi geçse de dışkısıyla kist atmayı sürdürebilir; ortak tuvalette el yıkama zincirin en zayıf halkasıdır. Karşılaştırma: geçen haftanın konserve örneğindeki botulinum endosporu kaynatmaya dayanır; amip kisti dayanmaz. Aynı önlem (kaynatma) bir tehdide yeter, diğerine yetmez.</p>
    <p><b>Sonuç:</b> Deprem gerçeğiyle yaşayan bir şehirde afet planı yalnız çadır ve gıda değil, temiz su, tuvalet ve sabun demektir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Sıtma döngüsü: sivrisinek ve insan</h3>
    <div class="hint">"Sonraki adım" ile döngüyü izle ya da bir numaraya dokunup o evreyi oku. Sonra müdahaleleri aç: hangi halkanın kırıldığı kırmızı çarpıyla gösterilir. "Soru modu"nda istenen evreye dokun (4 soru).</div>
    <div class="ctrl"><button id="smPrev" class="alt">◀ Önceki</button><button id="smNext">Sonraki adım ▶</button><label>Mod <select id="smMode" style="font:inherit;padding:6px;border-radius:8px"><option value="learn">Öğren</option><option value="quiz">Soru modu</option></select></label></div>
    <div class="ctrl">
      <label><input type="checkbox" id="smNet"> Cibinlik ve kovucu</label>
      <label><input type="checkbox" id="smDry"> Durgun suları kurutma</label>
      <label><input type="checkbox" id="smDrug"> Kan evresi ilacı</label>
    </div>
    <div class="svgwrap"><svg id="smSvg" viewBox="0 0 420 260" role="img" aria-label="Sıtma döngüsü" style="max-width:640px;margin:auto;cursor:pointer"></svg></div>
    <div class="readout" id="smOut" style="display:block"></div>
    <div class="readout" id="smInt" style="display:block;background:var(--gold2)"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Sıtmanın iki halkalı bir zincir olduğunu: eşeysiz çoğalma insanda (karaciğer, alyuvar), eşeyli üreme sivrisinekte. Belirtiler yalnız alyuvar evresinde görülür; karaciğer evresi sessizdir. Her müdahale farklı bir halkayı keser: cibinlik iki konak arasındaki geçişi, kurutma sivrisinek popülasyonunu, ilaç insandaki çoğalmayı ve sivrisineğe parazit geçişini. Gerçekte hiçbir önlem kusursuz olmadığından birlikte uygulanırlar.</div>
  <div class="sim">
    <h3>Protist kimlik oyunu</h3>
    <div class="hint">Her kartta bir protistin tanımı var. Hangi gruba ait olduğunu seç. Geri bildirim hareket biçimini ve canlının önemini de söyler. 11 kart; birinde iki cevap da kabul ediliyor, hangisi olduğunu bul.</div>
    <div id="pkgame"></div>
    <div class="ctrl"><button id="pkReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Protist gruplarının iki ipucuyla tanındığını: hareket yapısı (kamçı, sil, yalancı ayak, yok) ve beslenme (kloroplast var mı, parazit mi). Öglena kartı ise bu grupların doğal (akrabalığa dayalı) değil, kısmen yapay (işleve dayalı) olduğunu hatırlatır: H2'deki yapay ve doğal sınıflandırma ayrımı.</div>
  <div class="sim">
    <h3>Arke mi, bakteri mi? Doğru mu, yanlış mı?</h3>
    <div class="hint">10 iddia; her biri için karar ver. Yanlışların çoğu sınavlarda çeldirici olarak karşına çıkacak.</div>
    <div id="abgame"></div>
    <div class="ctrl"><button id="abReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Arke-bakteri ayrımının görünüşe ya da yaşanan ortama değil, moleküler özelliklere (peptidoglikan, histon, eter lipidi, antibiyotik duyarlılığı) dayandığını; "aşırı ortam = arke" ve "arke = yalnız aşırı ortam" yanılgılarının ikisinin de yanlış olduğunu.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Sıtma simülasyonunda yalnız "kan evresi ilacı"nı açtığında sivrisinek halkası neden de etkileniyor? &nbsp; 2) Aşırı ortam haritasında 100 °C, %0 tuz, oksijensiz bir ortam kur. Hangi üst âlem çoğalabilir; metan üretimi beklenir mi? &nbsp; 3) Öglena deneyinde hangi iki tüpü karşılaştırırsan "öglena karanlıkta heterotrof beslenebilir" sonucuna ulaşırsın? Neden A ile D değil?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Gölet suyundan alınan bir tek hücrelinin yüzeyi kısa uzantılarla kaplı, zarla çevrili biri büyük biri küçük iki çekirdeği var. Üst âlemi ve protist grubu?</h3>
    <ol class="steps"><li>Zarla çevrili çekirdek var → ökaryot: <b>Ökarya</b>.<div class="why">Karar sırasının ilk sorusu yeter; prokaryotlarda çekirdek yoktur.</div></li><li>Tek hücreli, hayvan-bitki-mantar değil → protist. Yüzeyde çok sayıda kısa uzantı = sil → <b>silliler</b> (ör. <em>Paramecium</em>).<div class="why">İki tip çekirdek (makro ve mikronükleus) sillilere özgü bir ipucudur; kamçılılarda birkaç uzun kamçı olurdu.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Dört prokaryot dört ortamdan izole edildi: (a) %28 tuzlu göl, (b) 105 °C'lik deniz tabanı bacası, (c) pH 1 maden suyu, (d) oksijensiz bataklık çamurunda metan üreten. Her biri hangi arke grubuna örnektir?</h3>
    <ol class="steps"><li>(a) %15'in üstünde tuz → <b>aşırı halofil</b>. (b) 80 °C'nin üstü → <b>hipertermofil</b>.<div class="why">105 °C'de sıvı su ancak deniz tabanındaki yüksek basınçla mümkündür; bu sıcaklıkta ökaryot ve bilinen bakteriler çoğalamaz.</div></li><li>(c) pH 3'ün altı → <b>asidofil</b>. (d) metan üretimi → <b>metanojen</b>.<div class="why">(d) en kesin olanıdır: metan üretimi yalnız arkelerde görülür. (a)-(c) için ortam bir ipucudur; kesin karar hücre duvarı (peptidoglikan yok) ve histon ile verilir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Sıtmalı bir hastada ateş nöbetleri yaklaşık 48 saatte bir tekrarlıyor. (a) Nöbet neden periyodik? (b) Parazitin eşeyli üremesi hangi konakta olur; bunun mücadeleye anlamı ne?</h3>
    <ol class="steps"><li>(a) Merozoitler alyuvar içinde çoğalıp alyuvarı aynı anda patlatır; patlamayla açığa çıkan parazit ve hücre kalıntıları nöbeti başlatır. Alyuvar içi çoğalma <em>P. vivax</em>'ta yaklaşık 48 saat sürdüğünden nöbetler 48 saatte bir gelir.<div class="why">Periyot, çoğalma döngüsünün süresidir; karaciğer evresi bu sayıya katılmaz, çünkü sessizdir ve bir kez yaşanır.</div></li><li>(b) İnsanda yalnız eşeysiz çoğalma ve gametosit oluşumu olur; döllenme (eşeyli üreme) dişi <em>Anopheles</em>'in midesinde gerçekleşir.<div class="why">Sivrisinek olmadan parazit eşeyli evresini tamamlayıp yeni sporozoit üretemez. Sivrisinekle mücadele (kurutma, cibinlik) bu yüzden hastalığı toplumdan silebilir; ilaç ise hem hastayı iyileştirir hem sivrisineğe geçecek gametositleri azaltır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Tatlı su paramesyumunda kontraktil koful 10 saniyede bir boşalıyor. Hücre deniz suyu ile karıştırılmış bir ortama alınırsa boşalma sıklığı nasıl değişir? Neden?</h3>
    <ol class="steps"><li>Tatlı suda hücre içi dışarıdan yoğundur → ozmozla sürekli su girer → koful sık boşalır.</li><li>Dış ortam tuzlandıkça iç-dış yoğunluk farkı azalır → giren su azalır → koful <b>daha seyrek</b> boşalır (ör. 10 saniyeden daha uzun aralıklarla).<div class="why">Koful suyun girdiği hızda atmak zorundadır. Su girişi azalınca boşaltma ihtiyacı da azalır. "Tuz hücreye girer, koful onu atar" düşüncesi yanlıştır; koful su atar.</div></li><li>Dış ortam hücre içinden yoğun olursa hücre su kaybeder ve büzülür; koful bunu engelleyemez.<div class="why">Bu yüzden deniz protistlerinde kontraktil koful ya yoktur ya da çok yavaştır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · PCR'de iki ısıya dayanıklı enzim: Taq (<em>Thermus aquaticus</em>, hücre duvarında peptidoglikan var) ve Pfu (<em>Pyrococcus furiosus</em>, peptidoglikan yok, eter lipitli zar). Kaynak canlılar hangi üst âlemde? 30 döngülük PCR'de tek bir DNA kaç kopyaya ulaşır?</h3>
    <ol class="steps"><li>Taq'ın kaynağı peptidoglikanlı → <b>bakteri</b>; Pfu'nun kaynağı peptidoglikansız, eter lipitli → <b>arke</b>.<div class="why">İkisi de sıcak sularda yaşar; ısıya dayanıklılık üst âlemi belirlemez. Karar hücre duvarı ve zar kimyasıyla verilir.</div></li><li>Her döngüde DNA miktarı ideal koşulda iki katına çıkar: N = 2³⁰ = (2¹⁰)³ ≈ (10³)³ = <b>10⁹</b> (tam değer 1 073 741 824).<div class="why">Matematik H1 ve Biyoloji H3 bölünme sayacındaki 2ⁿ mantığının aynısı. 95 °C adımında ökaryot enzimleri bozulacağı için her döngüde yeni enzim eklemek gerekirdi; termostabil enzim yöntemi pratik yaptı.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Öglena ile dört tüplük deney: A ışık + glikoz, B ışık, glikoz yok, C karanlık + glikoz, D karanlık, glikoz yok. 10 gün sonra A, B, C'de hücre sayısı artmış, D'de azalmış. Hangi karşılaştırma neyi gösterir?</h3>
    <ol class="steps"><li><b>C-D</b> (ikisi de karanlık, yalnız glikoz farklı): karanlıkta glikoz varsa büyüme var → öglena <b>heterotrof</b> beslenebilir.<div class="why">Bir sonuç için yalnız bir değişkeni farklı iki tüp karşılaştırılır (Biyoloji H1: bağımsız değişken).</div></li><li><b>B-D</b> (ikisinde de glikoz yok, yalnız ışık farklı): ışıkta büyüme var → <b>ototrof</b> beslenebilir (fotosentez).</li><li><b>A-D</b> karşılaştırması bir şey kanıtlamaz: hem ışık hem glikoz farklıdır; büyümenin hangisinden geldiği bilinemez.<div class="why">D, iki besin kaynağının da yokluğunda ne olduğunu gösteren ortak kontroldür. Sonuç: öglena ortama göre ototrof, heterotrof ya da miksotrof; bu yüzden ne bitki ne hayvan âlemine konabilir.</div></li></ol></div>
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
    <div class="card"><b>Arkeler</b>Prokaryot; peptidoglikan yok, histon var, eter bağlı zar lipidi, streptomisine duyarsız; ökaryota bakteriden yakın. Termofil, halofil, metanojen (yalnız arkeler metan üretir), asidofil; ama okyanus, toprak ve bağırsakta da boldur. Biyoteknoloji: termostabil enzimler (Pfu), biyogaz.</div>
    <div class="card"><b>Protistler ve hareket</b>Ökaryot; hayvan, bitki, mantar değil. Kamçılılar (kamçı), silliler (sil; iki tip çekirdek), kök ayaklılar (yalancı ayak, fagositoz), sporlular (organel yok, parazit), algler (kloroplast), cıvık mantarlar (plazmodyum). Kontraktil koful: tatlı suda fazla suyu atar.</div>
    <div class="card"><b>Halk sağlığı</b>Sıtma: etken <em>Plasmodium</em>, vektör dişi <em>Anopheles</em>; insanda eşeysiz (karaciğer → alyuvar, nöbetli ateş), sivrisinekte eşeyli. Amipli dizanteri: <em>Entamoeba histolytica</em>, kist, dışkı-ağız yolu; kaynatma ve el hijyeni.</div>
    <div class="card"><b>Öglena ve algler</b>Öglena: kamçı, göz lekesi, kloroplast, pelikula; ışıkta ototrof, karanlıkta heterotrof → miksotrof. Algler: fotosentezin yaklaşık yarısı (fitoplankton), agar, aljinat; ötrofikasyonla müsilaj.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>"Arkeler yalnız aşırı ortamda yaşar": okyanusta, toprakta, insan bağırsağında da boldurlar.</li>
    <li>"Isıya dayanıklıysa arkedir": Taq enziminin kaynağı <em>Thermus aquaticus</em> bir bakteridir. Karar peptidoglikan, histon ve zar lipidiyle verilir.</li>
    <li>"Sıtmayı sivrisinek yapar" ya da "sıtma bakteriyeldir": etken sporlu protist <em>Plasmodium</em>, sivrisinek (yalnız dişi <em>Anopheles</em>) taşıyıcıdır.</li>
    <li>Sıtma döngüsünde konakları karıştırmak: eşeyli üreme sivrisinekte, eşeysiz çoğalma insanda olur.</li>
    <li>"Sporlular sporla hareket eder", "cıvık mantar bir mantardır": sporlularda hareket organeli yoktur; cıvık mantarlar protisttir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta ile ilk dört hafta tamamlandı: bilimin doğası, sınıflandırma, bakteriler, arkeler ve protistler. Sırada <b>Ara Değerlendirme 1</b> var: paket sorularından farklı, yeni bağlamlarda ve birden çok kavramı birleştiren sorular. Hazırlık için dört haftanın "Sık yapılan 5 hata" listelerini yeniden oku. Ardından Hafta 5'te ökaryotların iki büyük âlemine geçiyoruz: <b>mantarlar ve bitkiler</b>. Cıvık mantarı neden mantar saymadığımızın cevabı orada: gerçek mantarların hifi, miseli ve kitin duvarı.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Antibiyotik direnç geni taşıyan bir bakteri, bu geni yanındaki başka bir bakteriye aktarıyor. Bu aktarım en çok hangi yapı ve olayla gerçekleşir?',"o":['Plazmit; pilus aracılığıyla konjugasyon','Endospor; çimlenme','Nükleoid; ikiye bölünme','Kapsül; biyofilm oluşturma'],"a":0,"e":'Plazmit küçük halkasal DNA\'dır; pilus köprüsüyle konjugasyonda aktarılır. Hücre sayısı artmaz; üreme değil gen alışverişidir. Endospor dayanma, ikiye bölünme üreme yapısıdır.'},
 {"s":'<span class="tag">2 hafta önce</span> Sıtma etkeninin bilimsel adı ikili adlandırma kurallarına göre hangi seçenekte doğru yazılmıştır?',"o":['<i>Plasmodium falciparum</i>','<i>Plasmodium Falciparum</i>','<i>plasmodium falciparum</i>','Plasmodium falciparum (düz yazı, italik değil)'],"a":0,"e":'Cins adı büyük, tür adı küçük harfle başlar; ikisi birlikte italik (elle yazarken altı çizili) yazılır. Bu hafta <i>Entamoeba histolytica</i> ve <i>Thermus aquaticus</i> da aynı kurala uyuyor.'},
 {"s":'<span class="tag">Fizik H2 köprüsü</span> Boyu 0,5 mm olan bir amip, boyu 2 μm olan bir bakteriden kaç kat uzundur? (1 mm = 1000 μm)',"o":['250','4','25','2500'],"a":0,"e":'0,5 mm = 500 μm; 500 / 2 = 250 kat. Birimi çevirmeden 0,5 / 2 yazmak 0,25 gibi anlamsız bir sonuç verir; 25 ve 2500 sıfır kaydırma hatalarıdır.'}]
QUIZ_L=[
 {"s":'Deniz fitoplanktonu için hangisi doğrudur?',"o":['Yeryüzündeki fotosentezin yaklaşık yarısını yapar','Yalnız siyanobakterilerden oluşur; hiçbir üyesi ökaryot değildir','Ürettiği oksijen suda kalır; soluduğumuz havaya katkısı yoktur','Kloroplastsız olduğu için hazır organik besinle beslenir'],"a":0,"e":'Deniz fitoplanktonu (algler ve siyanobakteriler birlikte) yeryüzündeki fotosentezin yaklaşık yarısını yapar ve deniz besin ağlarının tabanıdır. İçinde ökaryot algler (ör. diatomlar) de vardır; soluduğumuz oksijenin önemli bir bölümü denizden gelir; algler kloroplastlı ve fotosentetiktir.'},
 {"s":'Terlik hayvanı (<i>Paramecium</i>) hangi yapıyla hareket eder?',"o":['Sil','Kamçı','Yalancı ayak','Hareket organeli yoktur'],"a":0,"e":'Paramesyum sillilerdendir: yüzeyindeki binlerce kısa sil kürek gibi dalga hâlinde çırpar. Kamçı öglena ve kamçılılarda, yalancı ayak amipte görülür; sporlularda hareket organeli yoktur.'},
 {"s":'Sıtma hastalığının etkeni ve taşıyıcısı hangi seçenekte doğru verilmiştir?',"o":['<i>Plasmodium</i> (sporlu bir protist), dişi <i>Anopheles</i> sivrisineği','<i>Plasmodium</i>, erkek <i>Anopheles</i> sivrisineği','Bir bakteri, dişi <i>Anopheles</i> sivrisineği','Bir virüs, karasinek'],"a":0,"e":'Etken sporlu protist Plasmodium\'dur. Yalnız dişi sivrisinekler yumurta gelişimi için kan emer; erkekler bitki özsuyuyla beslenir. Sivrisinek etken değil vektördür.'},
 {"s":'Öglenanın hem bitki hem hayvan özelliği gösterdiği söylenir. Bu yargıyı en iyi destekleyen hangisidir?',"o":['Kloroplastıyla ışıkta fotosentez yapabilmesi, ışıksız ortamda ise hazır organik besin alabilmesi','Selüloz hücre duvarlı ve çok hücreli olması','Çekirdeğinin zarla çevrili olmaması','Yalancı ayaklarıyla avını yakalaması'],"a":0,"e":'Öglena miksotroftur: ışıkta ototrof, karanlıkta heterotrof. Hücre duvarı yoktur (pelikula), tek hücrelidir, ökaryottur (çekirdek zarlı) ve kamçıyla hareket eder.'},
 {"tag":'bağlam',"s":'Gebe bir kişiye hekimi kedi kum kabını kendisinin temizlememesini ve eti iyice pişirerek yemesini öneriyor. Bu önlemler en çok hangi protistin bulaşmasını önlemeye yöneliktir?',"o":['<i>Toxoplasma</i> (sporlu)','<i>Plasmodium</i> (sporlu)','<i>Giardia</i> (kamçılı)','<i>Entamoeba</i> (kök ayaklı)'],"a":0,"e":'<i>Toxoplasma</i> kedi dışkısı ve az pişmiş etle bulaşabilir; gebelikte önemlidir. <i>Plasmodium</i> sivrisinekle, <i>Giardia</i> ve <i>Entamoeba</i> ise dışkıyla kirlenmiş su ve besinle bulaşır; bunlara karşı önlem kum kabı değil, temiz sudur.'},
 {"s":'<i>Plasmodium</i>\'un yaşam döngüsü için hangisi doğrudur?',"o":['Eşeyli üreme sivrisinekte, eşeysiz çoğalma insanda (karaciğer ve alyuvarda) gerçekleşir','Eşeyli üreme insanın karaciğerinde, eşeysiz çoğalma sivrisinekte gerçekleşir','Parazit insandan insana solunum yoluyla doğrudan geçer','Ateş nöbetleri karaciğer hücrelerinin eş zamanlı patlamasıyla başlar'],"a":0,"e":'Döllenme dişi Anopheles\'in midesinde olur. İnsanda karaciğer ve alyuvar evreleri eşeysizdir; ateş nöbeti alyuvarların eş zamanlı patlamasıyla başlar, karaciğer evresi belirtisizdir.'},
 {"s":'Aşağıdaki protist–hareket yapısı eşleştirmelerinden hangisi <b>yanlıştır</b>?',"o":['<i>Plasmodium</i>: kamçı','<i>Amoeba</i>: yalancı ayak','<i>Paramecium</i>: sil','<i>Trypanosoma</i>: kamçı'],"a":0,"e":'Plasmodium sporludur; yetişkin evrede hareket organeli yoktur. Diğer eşleştirmeler doğrudur. "Sporlu" adı hareketle değil, çok sayıda sporozoit üretmekle ilgilidir.'},
 {"tag":'bağlam',"s":'Büyük bir depremden sonra kurulan çadır kentte kanalizasyon hattının içme suyu tankına sızdığı fark ediliyor; birkaç gün sonra kanlı ishal vakaları görülüyor ve dışkı örneklerinde <i>Entamoeba histolytica</i> kistleri bulunuyor. Bulaşma yolu ve en uygun önlem hangi seçenekte birlikte doğru verilmiştir?',"o":['Kistlerle kirlenmiş suyun ağız yoluyla alınması; içme suyunu kaynatmak, sabunla el yıkamak ve kaçağı onarmak','Sivrisinek ısırığı; cibinlik dağıtmak','Hava yoluyla damlacık; yalnızca maske kullanmak','Kistler kaynatmaya dayanıklı olduğu için yalnızca suyu 121 °C\'de otoklavlamak'],"a":0,"e":'Amipli dizanteri dışkı-ağız yoluyla, kistlerle bulaşır. Kaynatma kisti öldürür (121 °C gerekliliği bakteri endosporu içindir). Vektör ya da solunum yolu söz konusu değildir.'},
 {"s":'<b>Bilgi:</b> Kontraktil koful, ozmozla hücreye giren fazla suyu dışarı atan bir organeldir.<br>Tatlı suda yaşayan bir amip, tuz oranı giderek artırılan bir ortama alınırsa kontraktil kofulunun boşalma sıklığı nasıl değişir?',"o":['Azalır; çünkü dış ortam yoğunlaştıkça hücreye ozmozla giren su azalır','Artar; çünkü hücreye giren tuzun atılması gerekir','Değişmez; koful sıklığı yalnız sıcaklığa bağlıdır','Artar; çünkü hücre su kaybettikçe koful daha çok çalışır'],"a":0,"e":'Koful su atar, tuz değil. İç-dış yoğunluk farkı azaldıkça su girişi ve boşaltma ihtiyacı azalır. Hücre su kaybediyorsa koful bunu telafi edemez; zaten neredeyse çalışmaz.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> PCR yönteminde DNA polimeraz enzimi her döngüde yaklaşık 95 °C\'ye dayanmalıdır. Taq enzimi <i>Thermus aquaticus</i>\'tan (hücre duvarında peptidoglikan var, zar lipitleri ester bağlı), Pfu enzimi <i>Pyrococcus furiosus</i>\'tan (peptidoglikan yok, DNA\'ya bağlı histon var, zar lipitleri eter bağlı) elde edilir.<br>Bu bilgilere göre hangisi doğrudur?',"o":['Taq bir bakteriden, Pfu bir arkeden elde edilir; ısıya dayanıklılık tek başına arke olmanın ölçütü değildir','İkisi de arkeden elde edilir; çünkü 95 °C\'ye yalnız arkeler dayanabilir','Taq bir arkeden, Pfu bir bakteriden elde edilir','İkisi de ökaryot kaynaklıdır; çünkü histon yalnız ökaryotlarda bulunur'],"a":0,"e":'Peptidoglikan → bakteri (Thermus); peptidoglikan yok + histon + eter lipidi → arke (Pyrococcus). Histon arkelerde de bulunur. Sıcak suda yaşayan bakteriler de vardır.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> <i>Plasmodium vivax</i>\'ın bazı sporozoitleri karaciğerde çoğalmadan uzun süre uyuyan bir evrede (hipnozoit) kalabilir. Yalnız alyuvar evresine etkili ilaçlar bu evreyi etkilemez.<br>Sıtma görülen bir bölgeden dönen ve yalnız alyuvar evresine etkili ilaçla tedavi edilen bir kişi, sivrisinek ısırığına maruz kalmadığı hâlde 8 ay sonra yeniden nöbetli ateşle hastalanıyor. En uygun açıklama hangisidir?',"o":['Karaciğerdeki hipnozoitler uyanarak merozoit üretmiş, bunlar alyuvarlara geçerek yeni bir alyuvar evresi başlatmıştır','Kandaki gametositler insanda döllenerek yeni sporozoitler oluşturmuştur','Parazit ilaca direnç kazanmak için mutasyona uğramış, sonra yeniden çoğalmıştır','Kişi parazite karşı kalıcı bağışıklık kazandığı için ateşlenmiştir'],"a":0,"e":'Hipnozoitler karaciğerde sessiz kalır, sonra merozoit üretir: sivrisineksiz nüks. Döllenme insanda olmaz (sivrisinekte olur). Direnç ilaçla "kazanılmaz", seçilir (H3); ayrıca ilacın bu evreye zaten etkisi yoktu.'},
 {"s":'Bir öğrenci öglena ile dört tüp hazırlıyor: A ışık + glikoz, B ışık, glikoz yok, C karanlık + glikoz, D karanlık, glikoz yok. 10 gün sonra A, B ve C\'de hücre sayısı artmış, D\'de azalmıştır.<br>"Öglena ışıksız ortamda heterotrof beslenebilir" sonucuna ulaşmak için hangi iki tüpün karşılaştırılması en uygundur?',"o":['C ve D','A ve B','B ve D','A ve D'],"a":0,"e":'C ve D\'de ışık aynı (karanlık), yalnız glikoz farklı: karanlıkta büyümenin organik besine bağlı olduğunu gösterir. B-D ototrofluğu (ışığın etkisini) gösterir; A-D\'de iki değişken birden farklıdır; A-B ışıkta glikozun etkisini sınar.'},
 {"open":True,"s":'Arkeleri bakterilerden ayıran en az üç özelliği yaz. Bu özelliklerden hangileri arkelerin ökaryotlara bakterilerden daha yakın akraba sayılmasını destekler? Açıkla.',"ans":'Farklar: peptidoglikan (bakteride var, arkede yok); histon (bakteride yok, arkede var); zar lipitleri (bakteride ester, arkede eter bağlı ve dallı); streptomisin gibi antibiyotiklere duyarlılık (bakteri duyarlı, arke duyarsız); metan üretimi yalnız arkelerde. Ökaryota yakınlığı destekleyenler: histon varlığı, ökaryotunkine benzeyen RNA polimeraz ve ribozom, rRNA dizi benzerliği ve bakteri antibiyotiklerine ökaryotlar gibi duyarsız olmaları.',"e":'Üç doğru fark + en az iki ökaryot benzerliği ve rRNA kanıtına gönderme beklenir.'},
 {"open":True,"s":'Sivrisinekli bir göl kıyısındaki köyde sıtma vakaları görülüyor. Sıtma döngüsünün iki farklı halkasını hedefleyen birer önlem öner; her önlemin döngüyü hangi noktada kırdığını açıkla.',"ans":'Örnek: (1) Durgun suları kurutmak, larva mücadelesi → sivrisinek popülasyonu azalır; parazitin eşeyli üreme yaptığı ve sporozoit ürettiği konak ortadan kalkar. (2) Cibinlik, kovucu, pencere teli → sivrisinek ile insan arasındaki geçiş (sporozoitin insana, gametositin sivrisineğe geçişi) engellenir. (3) Hastaları erken tanıyıp tedavi etmek → insandaki alyuvar evresi ve gametosit oluşumu durur; sivrisineğe parazit geçmez. (Fen lisesi: P. vivax için karaciğer evresine etkili ilaç nüksü önler.)',"e":'İki farklı halka (sivrisinek popülasyonu / konaklar arası geçiş / insandaki evre) ve her birinin gerekçesi beklenir.'}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- Aşırı ortam haritası --- */
const AO=[
 {n:'Hidrotermal baca',T:110,S:3.5,P:6,O:0,ex:'Hipertermofil arkeler (ör. <em>Pyrolobus</em>, <em>Methanopyrus</em>)',no:'Deniz tabanındaki yüksek basınç suyun 100 °C\'de kaynamasını önler.'},
 {n:'Kükürtlü sıcak kaynak',T:80,S:0.2,P:2.5,O:1,ex:'Termofil ve asidofil arkeler (ör. <em>Sulfolobus</em>)',no:'Hem sıcak hem asidik: iki "aşırılık" bir arada.'},
 {n:'Kaplıca havuzu',T:40,S:0.1,P:7,O:1,ex:'Aşırı ortam değil; sıradan bakteri, arke ve ökaryotlar',no:'İnsan için sıcak, bir hipertermofil için soğuk.'},
 {n:'Tuz gölü',T:30,S:30,P:8,O:1,ex:'Aşırı halofil arkeler (ör. <em>Halobacterium</em>) ve tuza dayanıklı alg <em>Dunaliella</em>',no:'Kırmızı-pembe renk bu canlıların pigmentlerinden gelir.'},
 {n:'İnek işkembesi',T:39,S:1,P:6.5,O:0,ex:'Metanojen arkeler',no:'Bakteri ve protistler selülozu parçalar; metanojenler H₂ ve CO₂\'den metan yapar.'},
 {n:'Çeltik tarlası çamuru',T:25,S:0.1,P:6.5,O:0,ex:'Metanojen arkeler',no:'"Bataklık gazı" metandır.'},
 {n:'Asidik maden suyu',T:35,S:0.5,P:1,O:1,ex:'Asidofil arkeler (ör. <em>Ferroplasma</em>) ve asidofil bakteriler',no:'pH 1: mide özsuyundan bile asidik.'},
 {n:'Açık deniz yüzeyi',T:18,S:3.5,P:8,O:1,ex:'Amonyağı nitrite çeviren arkeler: denizde çok bol',no:'Arkeler yalnız aşırı ortamlarda yaşamaz!'},
 {n:'İnsan bağırsağı',T:37,S:0.9,P:7,O:0,ex:'<em>Methanobrevibacter smithii</em> (metanojen arke)',no:'Bağırsak florasında bakterilerin yanında arkeler de var.'}];
let AOsel=-1;
function aoButtons(){$('#aoSt').innerHTML=AO.map((s,i)=>'<button class="'+(i===AOsel?'':'alt')+'" data-ao="'+i+'" style="min-height:34px;padding:5px 10px;font-size:14px">'+s.n+'</button>').join('');
  $$('#aoSt [data-ao]').forEach(b=>b.onclick=()=>{const s=AO[+b.dataset.ao];AOsel=+b.dataset.ao;$('#aoT').value=s.T;$('#aoS').value=s.S;$('#aoP').value=s.P;$('#aoO').value=s.O;aoButtons();drawAO();});}
function drawAO(){const T=+$('#aoT').value,S=+$('#aoS').value,P=+$('#aoP').value,O=+$('#aoO').value;$('#aoTo').value=T;$('#aoSo').value=String(S).replace('.',',');$('#aoPo').value=String(P).replace('.',',');
  const svg=$('#aoSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),ln=css('--line');
  const ox=20,w=380,X=t=>ox+Math.min(125,t)/125*w;
  svg.appendChild(el('text',{x:ox,y:16,'font-size':'13','font-weight':'700',fill:ink},'Çoğalabilen canlılar: sıcaklık sınırı (yaklaşık)'));
  [['Ökaryotlar',60,ok],['Bakteriler',95,nv],['Arkeler',122,gd]].forEach((r,i)=>{const y=28+i*30;svg.appendChild(el('rect',{x:ox,y,width:X(r[1])-ox,height:20,rx:5,fill:r[2],opacity:T<=r[1]?.85:.3}));svg.appendChild(el('text',{x:ox+6,y:y+15,'font-size':'13','font-weight':'700',fill:T<=r[1]?'#fff':ink},r[0]+' ≤ '+r[1]+' °C'+(T<=r[1]?'':' ✕')));});
  for(let t=0;t<=120;t+=20){svg.appendChild(el('line',{x1:X(t),y1:120,x2:X(t),y2:126,stroke:ink2}));svg.appendChild(el('text',{x:X(t),y:140,'text-anchor':'middle','font-size':'12',fill:ink2},t+' °C'));}
  svg.appendChild(el('line',{x1:ox,y1:120,x2:ox+w,y2:120,stroke:ink}));
  svg.appendChild(el('line',{x1:X(T),y1:22,x2:X(T),y2:124,stroke:bad,'stroke-width':3}));svg.appendChild(el('circle',{cx:X(T),cy:120,r:5,fill:bad}));
  const lab=[];if(T>=80)lab.push('hipertermofil');else if(T>=45)lab.push('termofil');else if(T>=20)lab.push('ılıman (mezofil)');else lab.push('soğuk');
  if(S>=15)lab.push('aşırı tuzlu (halofil)');else if(S>=5)lab.push('tuzlu');if(P<3)lab.push('asidik (asidofil)');else if(P>9)lab.push('bazik (alkalifil)');if(!O)lab.push('oksijensiz (anaerob)');
  const who=T>122?'Bilinen hiçbir canlı çoğalamaz.':T>95?'Yalnız bazı arkeler çoğalabilir.':T>60?'Arkeler ve bazı bakteriler; ökaryot yok.':'Üç üst âlem de bulunabilir.';
  let gas=O?'Oksijen var: metanojenler (oksijen onlar için zehir) çalışamaz.':(T<=110?'Oksijensiz: metanojen arkeler metan üretebilir; metan üretimi yalnız arkelere özgüdür.':'Oksijensiz ama çok sıcak: metan üretimi sınırda.');
  let salt=S>=20?' Bu tuzda çoğunluk halofil arkelerdir; birkaç uzman bakteri ve <em>Dunaliella</em> gibi bir alg dışında ökaryot yaşamaz.':'';
  const st=AOsel>=0&&+AO[AOsel].T===T&&+AO[AOsel].S===S&&+AO[AOsel].P===P&&+AO[AOsel].O===O?AO[AOsel]:null;if(!st&&AOsel>=0){AOsel=-1;aoButtons();}
  $('#aoOut').innerHTML=(st?'<b>'+st.n+':</b> '+st.ex+'. <span style="color:var(--ink2)">'+st.no+'</span><br>':'<b>Kendi ortamın.</b> ')+'Koşul: '+lab.join(', ')+'. '+who+' '+gas+salt;}
['#aoT','#aoS','#aoP'].forEach(s=>$(s).addEventListener('input',drawAO));$('#aoO').addEventListener('change',drawAO);
/* --- Protist hareket modları --- */
const MVI={K:{t:'Kamçı · öglena',v:'yaklaşık 50-100 μm/s; boy ≈ 50 μm → saniyede 1-2 boy',e:'Uzun kamçı dalga gibi kıvrılır ve hücreyi çeker. Kırmızı nokta göz lekesi: öglena ışığa doğru yüzer (yeşil noktalar kloroplast).',sp:0.9},
 S:{t:'Sil · paramesyum',v:'yaklaşık 1000 μm/s (1 mm/s); boy ≈ 200 μm → saniyede ~5 boy',e:'Yüzlerce sil kürek gibi ama hepsi aynı anda değil, dalga hâlinde sırayla çırpar (metakronal dalga). En hızlı protistlerdendir; siller besini ağız çukuruna da süpürür.',sp:2.6},
 Y:{t:'Yalancı ayak · amip',v:'saniyede birkaç μm; boy ≈ 500 μm → saniyede boyunun yüzde birinden az',e:'Sitoplazma öne akar, zar çıkıntı yapar (yalancı ayak), hücre o yöne kayar. Aynı çıkıntılar besini sarıp yutar (fagositoz); vücudumuzdaki akyuvarlar da böyle avlanır.',sp:0.12},
 N:{t:'Hareket organeli yok · Plasmodium',v:'kendi hareketi yok; kan akışıyla taşınır',e:'Sporlularda yetişkin evrede kamçı, sil ya da yalancı ayak yoktur. Alyuvar içindeki parazit (halka biçimi) kanla birlikte sürüklenir. (Fen lisesi: sporozoitler yüzeylerde kayarak ilerleyebilir.)',sp:1.6}};
let MV={m:'K',t:0,x:60,raf:null};
function mvDraw(){const svg=$('#mvSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),ok=css('--ok'),bad=css('--bad'),t=MV.t,x=MV.x,y=85;
  svg.appendChild(el('line',{x1:0,y1:160,x2:420,y2:160,stroke:css('--line')}));
  svg.appendChild(el('text',{x:410,y:20,'text-anchor':'end','font-size':'12',fill:ink2},'yön →'));
  if(MV.m==='K'){svg.appendChild(el('ellipse',{cx:x,cy:y,rx:42,ry:14,fill:'#cfe9c0',stroke:ok,'stroke-width':2}));for(let i=0;i<7;i++)svg.appendChild(el('ellipse',{cx:x-30+i*9,cy:y+((i%2)?5:-5),rx:4,ry:2.5,fill:ok}));
    svg.appendChild(el('circle',{cx:x+30,cy:y-5,r:3.5,fill:bad}));svg.appendChild(el('circle',{cx:x-4,cy:y,r:6,fill:'none',stroke:ink2}));
    let d='M'+(x+42)+' '+y;for(let s=0;s<=70;s+=3)d+=' L'+(x+42+s)+' '+(y+Math.sin(s/9-t/4)*(2+s/8));svg.appendChild(el('path',{d,fill:'none',stroke:ink,'stroke-width':2}));}
  else if(MV.m==='S'){svg.appendChild(el('ellipse',{cx:x,cy:y,rx:60,ry:24,fill:'#e7dcc6',stroke:'#8a6a2a','stroke-width':2}));
    svg.appendChild(el('ellipse',{cx:x-5,cy:y-2,rx:11,ry:7,fill:'#b08a40'}));svg.appendChild(el('circle',{cx:x+8,cy:y+4,r:3,fill:'#6b4f1c'}));svg.appendChild(el('circle',{cx:x+35,cy:y,r:6,fill:'none',stroke:nv}));svg.appendChild(el('circle',{cx:x-35,cy:y,r:6,fill:'none',stroke:nv}));
    for(let i=0;i<40;i++){const a=i/40*2*Math.PI,cx=x+60*Math.cos(a),cy=y+24*Math.sin(a),na=Math.atan2(Math.sin(a)/24,Math.cos(a)/60),sw=0.7*Math.sin(t/3-i*0.6);const ang=na+sw;svg.appendChild(el('line',{x1:cx,y1:cy,x2:cx+9*Math.cos(ang),y2:cy+9*Math.sin(ang),stroke:'#8a6a2a','stroke-width':1.4}));}}
  else if(MV.m==='Y'){let d='';for(let k=0;k<=60;k++){const a=k/60*2*Math.PI;let r=34+6*Math.sin(3*a+t/20)+4*Math.sin(5*a-t/13);r+=26*Math.max(0,Math.cos(a))*Math.pow(Math.max(0,Math.cos(a)),2)*(0.6+0.4*Math.sin(t/25));d+=(k?' L':'M')+(x+r*Math.cos(a))+' '+(y+r*0.8*Math.sin(a));}
    svg.appendChild(el('path',{d:d+' Z',fill:'#d9e6f5',stroke:nv,'stroke-width':2}));svg.appendChild(el('circle',{cx:x-8,cy:y,r:9,fill:'#9db7dc'}));svg.appendChild(el('circle',{cx:x+12,cy:y+10,r:5,fill:'none',stroke:nv}));
    for(let i=0;i<4;i++)svg.appendChild(el('line',{x1:x-20+i*10,y1:y-14+i*4,x2:x-5+i*10+((t/3)%10),y2:y-14+i*4,stroke:nv,'stroke-width':1,opacity:.6}));
    svg.appendChild(el('circle',{cx:x+80,cy:y-4,r:5,fill:css('--gold')}));svg.appendChild(el('text',{x:x+80,y:y-14,'text-anchor':'middle','font-size':'11',fill:ink2},'besin'));}
  else{for(let i=0;i<4;i++){const cx=((x+i*110)%480)-30,cy=y+(i%2?22:-18);svg.appendChild(el('circle',{cx,cy,r:22,fill:'#e7837a',stroke:bad}));svg.appendChild(el('circle',{cx,cy,r:13,fill:'#f2aaa3'}));if(i%2===0){svg.appendChild(el('circle',{cx:cx+5,cy:cy-3,r:6,fill:'none',stroke:'#4a1a6b','stroke-width':2.5}));svg.appendChild(el('circle',{cx:cx+9,cy:cy-6,r:2.2,fill:'#4a1a6b'}));}}
    svg.appendChild(el('text',{x:10,y:20,'font-size':'12',fill:ink2},'alyuvarlar kanla akıyor; mor halka = parazit'));}
  $('#mvOut').innerHTML='<b>'+MVI[MV.m].t+':</b> '+MVI[MV.m].e+'<br><span style="color:var(--ink2)">Hız: '+MVI[MV.m].v+'.</span>';}
function mvLoop(){MV.raf=null;if(!motionOn())return;MV.t+=1;MV.x+=MVI[MV.m].sp;if(MV.x>480)MV.x=-60;if(!document.hidden&&$('#t3').classList.contains('active'))mvDraw();MV.raf=requestAnimationFrame(mvLoop);}
function mvStart(){if(MV.raf==null&&motionOn())MV.raf=requestAnimationFrame(mvLoop);}
function mvSet(m){MV.m=m;MV.x=m==='N'?40:120;['K','S','Y','N'].forEach(k=>$('#mv'+k).className=k===m?'':'alt');mvDraw();mvStart();}
['K','S','Y','N'].forEach(k=>$('#mv'+k).onclick=()=>mvSet(k));
$('#motionBtn').addEventListener('click',()=>{if(motionOn())mvStart();});
/* --- Öglena ışık deneyi --- */
const EGR={LF:0.30,L:0.22,F:0.15,N:-0.12};
function egKey(L,F){return L&&F?'LF':L?'L':F?'F':'N';}
function egN(k,d){return Math.min(20000,100*Math.exp(EGR[k]*d));}
function drawEG(){const L=$('#egL').checked,F=$('#egF').checked,D=+$('#egD').value;$('#egDo').value=D;const svg=$('#egSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),ok=css('--ok'),nv=css('--navy2'),bad=css('--bad'),gd=css('--gold'),ln=css('--line');
  if(L){svg.appendChild(el('circle',{cx:30,cy:28,r:12,fill:'#ffd54a'}));for(let i=0;i<8;i++){const a=i/8*2*Math.PI;svg.appendChild(el('line',{x1:30+16*Math.cos(a),y1:28+16*Math.sin(a),x2:30+22*Math.cos(a),y2:28+22*Math.sin(a),stroke:'#e0a800','stroke-width':2}));}}
  else svg.appendChild(el('text',{x:12,y:33,'font-size':'13',fill:ink2},'☾ karanlık'));
  const cl=L?10:Math.max(1,Math.round(10-0.8*D));
  svg.appendChild(el('ellipse',{cx:95,cy:100,rx:62,ry:22,fill:'#eef6e8',stroke:ok,'stroke-width':2}));
  for(let i=0;i<10;i++){const big=i<cl;svg.appendChild(el('ellipse',{cx:50+i*9.5,cy:100+((i%2)?8:-8),rx:big?5:2,ry:big?3:1.5,fill:big?ok:'#b9c7b0'}));}
  svg.appendChild(el('circle',{cx:146,cy:93,r:4,fill:bad}));svg.appendChild(el('circle',{cx:88,cy:100,r:7,fill:'none',stroke:ink2}));
  let d='M157 100';for(let s=0;s<=40;s+=4)d+=' L'+(157+s)+' '+(100+Math.sin(s/6)*(2+s/8));svg.appendChild(el('path',{d,fill:'none',stroke:ink,'stroke-width':2}));
  svg.appendChild(el('text',{x:95,y:140,'text-anchor':'middle','font-size':'12',fill:ink2},'kloroplast: '+cl+'/10'));
  if(F)for(let i=0;i<6;i++)svg.appendChild(el('circle',{cx:30+i*24,cy:165,r:3,fill:gd}));if(F)svg.appendChild(el('text',{x:180,y:169,'font-size':'11',fill:ink2},'glikoz'));
  const ox=225,oy=165,w=185,h=135,lmax=Math.log10(20000),Y=n=>oy-Math.log10(Math.max(1,n))/lmax*h,X=dd=>ox+dd/14*w;
  svg.appendChild(el('line',{x1:ox,y1:oy,x2:ox+w,y2:oy,stroke:ink}));svg.appendChild(el('line',{x1:ox,y1:oy,x2:ox,y2:oy-h,stroke:ink}));
  [1,100,10000].forEach(n=>svg.appendChild(el('text',{x:ox-3,y:Y(n)+4,'text-anchor':'end','font-size':'10',fill:ink2},n>=10000?'10⁴':n>=100?'10²':'1')));
  svg.appendChild(el('text',{x:ox+w,y:oy+14,'text-anchor':'end','font-size':'10',fill:ink2},'gün (0-14)'));svg.appendChild(el('text',{x:ox+4,y:oy-h-4,'font-size':'10',fill:ink2},'hücre sayısı (log)'));
  const cur=egKey(L,F);[['LF','A'],['L','B'],['F','C'],['N','D']].forEach(p=>{let pd='';for(let dd=0;dd<=14;dd++)pd+=(dd?' L':'M')+X(dd)+' '+Y(egN(p[0],dd));const on=p[0]===cur;
    svg.appendChild(el('path',{d:pd,fill:'none',stroke:on?nv:ln,'stroke-width':on?3:1.5}));svg.appendChild(el('text',{x:X(14)+2,y:Y(egN(p[0],14))+4,'font-size':'11','font-weight':on?'700':'400',fill:on?nv:ink2},p[1]));});
  svg.appendChild(el('circle',{cx:X(D),cy:Y(egN(cur,D)),r:5,fill:bad}));
  const N=Math.round(egN(cur,D));const mode={LF:'miksotrof (fotosentez + organik madde emme)',L:'ototrof (fotosentez)',F:'heterotrof (organik maddeyi zardan emer)',N:'besin kaynağı yok: paramilon deposunu tüketir, sayı azalır'}[cur];
  $('#egOut').innerHTML='<b>Tüp '+{LF:'A',L:'B',F:'C',N:'D'}[cur]+' · Gün '+D+':</b> yaklaşık '+N.toLocaleString('tr-TR')+' hücre (başlangıç 100). Beslenme: <b>'+mode+'</b>.'+(!L&&D>=5?' Karanlıkta kloroplastlar küçüldü; ışığa dönünce yeniden gelişirler.':'');}
['#egL','#egF'].forEach(s=>$(s).addEventListener('change',drawEG));$('#egD').addEventListener('input',drawEG);
/* --- Sıtma döngüsü --- */
const SM=[
 {n:'Isırık',h:'insan',x:170,y:60,e:'Enfekte <b>dişi <em>Anopheles</em></b> kan emerken tükürüğüyle <b>sporozoitleri</b> kana bırakır.'},
 {n:'Karaciğer',h:'insan',x:110,y:40,e:'Sporozoitler karaciğer hücrelerine girer ve <b>eşeysiz</b> olarak (çok parçalı bölünme) binlerce <b>merozoit</b> üretir. Belirti yok; kuluçka genellikle 1-4 hafta. (Fen lisesi: <em>P. vivax</em>\'ta bazıları uyuyan hipnozoit olarak kalabilir.)'},
 {n:'Alyuvar',h:'insan',x:45,y:95,e:'Merozoitler alyuvarlara girer, <b>eşeysiz</b> çoğalır ve alyuvarı patlatır; serbest kalanlar yeni alyuvarları enfekte eder. Kansızlık başlar.'},
 {n:'Ateş nöbeti',h:'insan',x:60,y:170,e:'Alyuvarlar <b>eş zamanlı</b> patlar; açığa çıkan maddeler titreme ve yüksek ateş nöbetini başlatır. <em>P. vivax</em>\'ta yaklaşık 48 saatte bir.'},
 {n:'Gametosit',h:'insan',x:150,y:190,e:'Bazı merozoitler <b>gametosite</b> (eşey ana hücresi) dönüşür. İnsanda döllenme olmaz; gametositler sivrisinek bekler.'},
 {n:'Kan emme',h:'sivrisinek',x:265,y:190,e:'Dişi sivrisinek hastadan kan emerken <b>gametositleri</b> alır.'},
 {n:'Döllenme',h:'sivrisinek',x:388,y:140,e:'Sivrisinek midesinde gametler oluşur ve döllenme olur: <b>eşeyli üreme</b> → zigot. Zigot mide duvarında bir kist (ookist) oluşturur.'},
 {n:'Sporozoit',h:'sivrisinek',x:270,y:60,e:'Kist içinde binlerce <b>sporozoit</b> oluşur ve tükürük bezlerine göç eder (yaklaşık 1-2 hafta). Sivrisinek artık bulaştırıcıdır → 1. adıma dön.'}];
const SMQ=[['Eşeyli üremenin (döllenmenin) gerçekleştiği evreye dokun.',6],['Belirti vermeyen ilk çoğalma evresine dokun.',1],['Ateş nöbetine yol açan evreye dokun.',3],['Sivrisineği bulaştırıcı yapan evreye dokun.',7]];
let SMS={i:0,q:0,s:0,done:false};
function smCut(){const net=$('#smNet').checked,dry=$('#smDry').checked,drug=$('#smDrug').checked;const c={};if(net){c[0]=1;c[5]=1;}if(dry){c[5]=1;c[6]=1;c[7]=1;}if(drug){c[3]=1;c[4]=1;c[5]=1;}return c;}
function drawSM(){const svg=$('#smSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),bad=css('--bad'),ok=css('--ok'),ln=css('--line');
  const cut=smCut(),dry=$('#smDry').checked;
  svg.appendChild(el('ellipse',{cx:110,cy:118,rx:92,ry:92,fill:css('--sky'),opacity:.55}));svg.appendChild(el('ellipse',{cx:322,cy:125,rx:80,ry:80,fill:css('--gold2'),opacity:dry?.25:.7}));
  svg.appendChild(el('text',{x:110,y:122,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:nv},'İNSAN'));svg.appendChild(el('text',{x:110,y:138,'text-anchor':'middle','font-size':'11',fill:ink2},'eşeysiz çoğalma'));
  svg.appendChild(el('text',{x:312,y:120,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:gd},'SİVRİSİNEK'));svg.appendChild(el('text',{x:312,y:136,'text-anchor':'middle','font-size':'11',fill:ink2},'eşeyli üreme'));
  for(let i=0;i<SM.length;i++){const a=SM[i],b=SM[(i+1)%SM.length];const mx=(a.x+b.x)/2,my=(a.y+b.y)/2;
    svg.appendChild(el('line',{x1:a.x,y1:a.y,x2:b.x,y2:b.y,stroke:cut[(i+1)%SM.length]?bad:ink2,'stroke-width':2,'stroke-dasharray':cut[(i+1)%SM.length]?'5 4':''}));
    const ang=Math.atan2(b.y-a.y,b.x-a.x);svg.appendChild(el('path',{d:'M'+(mx+7*Math.cos(ang))+' '+(my+7*Math.sin(ang))+' L'+(mx-6*Math.cos(ang)+5*Math.sin(ang))+' '+(my-6*Math.sin(ang)-5*Math.cos(ang))+' L'+(mx-6*Math.cos(ang)-5*Math.sin(ang))+' '+(my-6*Math.sin(ang)+5*Math.cos(ang))+' Z',fill:ink2}));
    if(cut[(i+1)%SM.length]){svg.appendChild(el('text',{x:mx,y:my+6,'text-anchor':'middle','font-size':'20','font-weight':'700',fill:bad},'✕'));}}
  const quiz=$('#smMode').value==='quiz';
  SM.forEach((s,i)=>{const cur=!quiz&&i===SMS.i;const g=el('g',{});g.style.cursor='pointer';g.onclick=()=>smClick(i);
    g.appendChild(el('circle',{cx:s.x,cy:s.y,r:cur?17:14,fill:cur?(s.h==='insan'?nv:gd):css('--paper'),stroke:s.h==='insan'?nv:gd,'stroke-width':2.5}));
    g.appendChild(el('text',{x:s.x,y:s.y+5,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:cur?'#fff':ink},String(i+1)));
    const below=s.y>150,ty=below?s.y+30:s.y-20;g.appendChild(el('text',{x:s.x,y:ty,'text-anchor':'middle','font-size':'11',fill:ink},s.n));svg.appendChild(g);});
  if(quiz){$('#smOut').innerHTML=SMS.done?'<b>Soru modu bitti: '+SMS.s+' / '+SMQ.length+'</b>':'<b>Soru '+(SMS.q+1)+'/'+SMQ.length+':</b> '+SMQ[SMS.q][0];}
  else{const s=SM[SMS.i];$('#smOut').innerHTML='<b>'+(SMS.i+1)+' · '+s.n+'</b> <span style="color:var(--ink2)">('+s.h+')</span>: '+s.e;}
  const net=$('#smNet').checked,drug=$('#smDrug').checked;const msgs=[];
  if(net)msgs.push('Cibinlik ve kovucu: sivrisinek-insan teması kesilir → sporozoit insana (1), gametosit sivrisineğe (6) geçemez.');
  if(dry)msgs.push('Kurutma: larvalar durgun suda gelişemez → sivrisinek popülasyonu çöker; eşeyli üreme ve sporozoit üretimi (6-8) olmaz.');
  if(drug)msgs.push('Kan evresi ilacı: alyuvardaki çoğalma durur → nöbet ve gametosit oluşumu (4-5) kesilir, sivrisineğe parazit geçmez. (Karaciğerdeki hipnozoitler için ayrı ilaç gerekir.)');
  $('#smInt').innerHTML=msgs.length?'<b>Kırılan halkalar:</b><br>'+msgs.join('<br>')+'<br><span style="color:var(--ink2)">Zincirin tek halkası gerçekten kırılsa döngü durur; ama hiçbir önlem kusursuz değildir, bu yüzden birlikte uygulanır.</span>':'<b>Müdahale yok:</b> döngü kesintisiz dönüyor. Yukarıdan bir önlem seç.';}
function smClick(i){if($('#smMode').value==='quiz'){if(SMS.done)return;const want=SMQ[SMS.q][1];const ok=i===want;if(ok)SMS.s++;
    const fb=(ok?'✔ Doğru: ':'✘ Bu '+(i+1)+' · '+SM[i].n+'. Doğru: ')+(want+1)+' · '+SM[want].n+'. '+SM[want].e;SMS.q++;if(SMS.q>=SMQ.length)SMS.done=true;drawSM();$('#smOut').innerHTML=fb+'<br>'+(SMS.done?'<b>Bitti: '+SMS.s+' / '+SMQ.length+'</b>':'<b>Soru '+(SMS.q+1)+'/'+SMQ.length+':</b> '+SMQ[SMS.q][0]);return;}
  SMS.i=i;drawSM();}
$('#smNext').onclick=()=>{if($('#smMode').value==='quiz')$('#smMode').value='learn';SMS.i=(SMS.i+1)%SM.length;drawSM();};
$('#smPrev').onclick=()=>{if($('#smMode').value==='quiz')$('#smMode').value='learn';SMS.i=(SMS.i+SM.length-1)%SM.length;drawSM();};
$('#smMode').addEventListener('change',()=>{SMS.q=0;SMS.s=0;SMS.done=false;drawSM();});
['#smNet','#smDry','#smDrug'].forEach(s=>$(s).addEventListener('change',drawSM));
/* --- Protist kimlik oyunu --- */
const PKB=['Kamçılılar','Silliler','Kök ayaklılar','Sporlular','Algler','Cıvık mantarlar'];
const PK=[
 ['<em>Paramecium</em>: yüzeyi binlerce kısa uzantıyla kaplı; biri büyük biri küçük iki tip çekirdek; ağız çukuru var.',[1],'Hareket: sil. Tatlı su; kontraktil koful, besin kofulu, trikosist.'],
 ['<em>Amoeba proteus</em>: sabit bir şekli yok; sitoplazma çıkıntılarıyla ilerliyor ve besini sarıp yutuyor.',[2],'Hareket: yalancı ayak; beslenme: fagositoz.'],
 ['<em>Plasmodium</em>: yetişkin evrede hareket organeli yok; tümüyle parazit; alyuvar içinde çoğalıyor.',[3],'Hareket organeli yok. Sıtma etkeni; dişi Anopheles taşır.'],
 ['<em>Trypanosoma</em>: tek uzun kamçı; kanda yaşıyor; çeçe sineğiyle bulaşıyor.',[0],'Hareket: kamçı. Afrika uyku hastalığı.'],
 ['Diatom: iki parçalı silis (cam) kabuk; kloroplast; denizde fitoplankton.',[4],'Çoğu pasif yüzer. Fotosentezin büyük üreticilerinden; müsilaj olayında önemli.'],
 ['<em>Physarum</em>: sarı, çok çekirdekli dev bir sitoplazma kütlesi; çürüyen odunda sürünüyor; kuruyunca spor keseleri yapıyor.',[5],'Hareket: sitoplazma akışı (amip benzeri). Adı "mantar" ama protist.'],
 ['<em>Entamoeba histolytica</em>: kistle bulaşıyor; bağırsakta yalancı ayaklarla doku içine ilerliyor.',[2],'Hareket: yalancı ayak. Amipli dizanteri; dışkı-ağız yolu.'],
 ['<em>Vorticella</em>: bir sapla yüzeye tutunuyor; ağzı çevresindeki kısa uzantılarla su akımı yaratıp besin topluyor.',[1],'Sil hem hareket hem besin toplama işi görür.'],
 ['<em>Giardia</em>: dört çift kamçı; ince bağırsağa yapışıyor; kirli kamp ve kuyu suyuyla bulaşıyor.',[0],'Hareket: kamçı. İshal yapan bir parazit.'],
 ['<em>Toxoplasma</em>: hareket organeli yok; kedi dışkısı ve az pişmiş etle bulaşabiliyor.',[3],'Sporlu bir parazit; gebelikte önemlidir.'],
 ['Öglena: kamçı, göz lekesi ve kloroplast; ışıkta fotosentez, karanlıkta organik madde emme.',[0,4],'İki cevap da kabul: kamçısıyla kamçılı, kloroplastıyla alg. Bu ikili doğa, grupların kısmen yapay olduğunu gösterir.']];
let PG={i:0,s:0};
function drawPK(){const box=$('#pkgame');if(PG.i>=PK.length){box.innerHTML='<div class="readout">Puan: '+PG.s+' / '+PK.length+'</div>';return;}const q=PK[PG.i];
  box.innerHTML='<div class="readout">'+(PG.i+1)+' / '+PK.length+' · Puan '+PG.s+'</div><div class="q"><div class="stem">'+q[0]+'</div><div class="ctrl">'+PKB.map((b,j)=>'<button class="btn alt" data-v="'+j+'">'+b+'</button>').join('')+'</div><div class="fb" id="pkFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=q[1].includes(+b.dataset.v);if(ok)PG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);$('#pkFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğru: <b>'+q[1].map(k=>PKB[k]).join(' ya da ')+'</b>. ')+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="pkNext">Sonraki →</button>';$('#pkNext').onclick=()=>{PG.i++;drawPK();};});}
$('#pkReset').onclick=()=>{PG={i:0,s:0};drawPK();};
/* --- Arke mi bakteri mi D/Y --- */
const AB=[['Arkeler yalnızca aşırı ortamlarda yaşar.',false,'Okyanuslarda, toprakta ve insan bağırsağında da boldurlar.'],['Arkelerin hücre duvarında peptidoglikan yoktur.',true,'Peptidoglikan yalnız bakterilere özgüdür.'],['95 °C\'ye dayanıklı enzim üreten her mikroorganizma arkedir.',false,'Taq enziminin kaynağı Thermus aquaticus bir bakteridir; ısı dayanıklılığı üst âlemi belirlemez.'],['Bilinen bütün metanojenler (metan üreten canlılar) arkedir.',true,'Biyolojik metan üretimi yalnız arkelerde bilinir.'],['İnsanda hastalık yaptığı kesin gösterilmiş bir arke bilinmemektedir.',true,'Bakterilerin aksine; bağırsaktaki metanojenler zararsız flora üyesidir.'],['Arkelerin DNA\'sı zarla çevrili bir çekirdek içindedir.',false,'Arkeler prokaryottur; çekirdekleri yoktur.'],['Arkelerin DNA\'sına bağlı histon benzeri proteinler bulunur.',true,'Bu, ökaryotlarla ortak bir özelliktir.'],['Streptomisin gibi bakteri ribozomunu hedefleyen antibiyotikler arkeleri de öldürür.',false,'Arke ribozomu ökaryotunkine benzer; bu antibiyotiklere duyarsızdır.'],['Bazı arkeler klorofille fotosentez yapar.',false,'Klorofille fotosentez yapan arke bilinmez; tuzcul arkeler ışığı bakteriorodopsin pigmentiyle enerjiye çevirebilir (fen lisesi).'],['Arke zar lipitleri eter bağlıdır; bu bağ yüksek sıcaklıkta zarın kararlılığına katkı sağlar.',true,'Bakteri ve ökaryotlarda ester bağı bulunur (fen lisesi).']];
let AG={i:0,s:0};
function drawAB(){const box=$('#abgame');if(AG.i>=AB.length){box.innerHTML='<div class="readout">Puan: '+AG.s+' / '+AB.length+'</div>';return;}const q=AB[AG.i];
  box.innerHTML='<div class="readout">'+(AG.i+1)+' / '+AB.length+' · Puan '+AG.s+'</div><div class="q"><div class="stem">'+q[0]+'</div><div class="ctrl"><button class="btn" data-v="1">Doğru</button><button class="btn alt" data-v="0">Yanlış</button></div><div class="fb" id="abFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=(b.dataset.v==='1')===q[1];if(ok)AG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);$('#abFb').innerHTML=(ok?'✔ Doğru. ':'✘ Bu iddia '+(q[1]?'doğru':'yanlış')+'. ')+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="abNext">Sonraki →</button>';$('#abNext').onclick=()=>{AG.i++;drawAB();};});}
$('#abReset').onclick=()=>{AG={i:0,s:0};drawAB();};
function stopAll(){if(MV.raf!=null){cancelAnimationFrame(MV.raf);MV.raf=null;}}
"""
build({'TITLE':'Biyoloji 9 · Hafta 4 · Arkeler ve Protistler','CRUMB':'Biyoloji · Ünite 2 Organizasyon · Hafta 4','SUBTITLE':'Arkeler ve aşırı ortamlar, protist grupları ve hareket, öglena, sıtma ve amipli dizanteri','PALETTE':PALETTES['biy'],'FOOT':'Fen Lisesi 9 · Biyoloji · Ünite 2 · Hafta 4','KEY':'ah9-biy-h04','PACKAGE':'Biyoloji 9 · Ünite 2 · Hafta 4 · Arkeler ve protistler','PAKET':'biy-h04','HAFTA':'4','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'aoButtons();drawAO();mvSet("K");drawEG();drawSM();drawPK();drawAB();'},'biy-h04.html')
