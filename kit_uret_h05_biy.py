import json, math
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---- Sayısal kontroller (metinde geçen her hesap burada yeniden yapılır) ----
assert 70/5==14                                  # köprü: saç teli 70 μm / hif 5 μm
assert (1000-500)/500*100==100                   # günlük 1: hamur 500 mL → 1000 mL, %100 artış
assert round(240/50,1)==4.8                      # çözümlü orta: 240 mL / 50 mL
assert math.isclose((12/2)/0.15,40)              # çözümlü fen: cadı halkası çap 12 m, yarıçap 6 m, 0,15 m/yıl → 40 yıl
assert 12/4==3 and 13<14                         # test fen: mikoriza deneyi verisi
assert 6%3==0 and 5%3!=0                         # lale 6 parça (3'ün katı), elma çiçeği 5 parça
# Simülasyon modelleri (JS ile aynı formüller): metindeki nitel iddiaları doğrula
def mk(P,W,M):
    up=1-math.exp(-3*P/100*(5 if M else 1)); uw=1-math.exp(-3*W/100*(1.5 if M else 1))
    return min(up,uw)*(0.88 if M else 1)
assert mk(20,70,True)>mk(20,70,False)+0.3        # fakir toprakta mikoriza belirgin yarar
assert mk(100,70,True)<mk(100,70,False)          # zengin toprakta ortaklığın bedeli kazancı aşar
def mb(T): return 0 if (T<=4 or T>=55) else math.exp(-((T-35)/12)**2)
assert max(range(0,81),key=mb)==35 and mb(60)==0 and mb(3)==0 and mb(20)<mb(35)>mb(45)

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Ormanın görünmeyen ağı ve yeşil merdiven</h1>
  <p class="lead">Kartepe'nin kayın ormanında her sonbahar tonlarca yaprak yere düşer. Ama orman yıllar içinde yaprak çöpüyle dolup taşmaz. Bu çöpü kim yok ediyor? Aynı ormanda yağmurdan sonra bir gecede yüzlerce mantar çıkar; birkaç gün sonra kaybolur. Mantar gerçekten kayboldu mu, yoksa hep oradaydı da biz mi görmedik? Ve neden fidanlıklar çam fidesi yetiştirirken topraklarına çam ormanından bir avuç toprak karıştırır?</p>
  <div class="card">
    <p><b>Plan:</b> Ökaryotların iki büyük âlemini açıyoruz. Önce <b>mantarlar</b>: hif, misel ve spor; emerek beslenme ve ayrıştırıcılık; maya, küf ve şapkalı mantarlar; yararları, zararları ve zehirlenme riski; bitki kökleriyle kurdukları <b>mikoriza</b> ortaklığı. Sonra <b>bitkiler</b>: sudan karaya uzanan bir merdiven gibi damarsız bitkiler, damarlı tohumsuz bitkiler, açık tohumlular ve kapalı tohumlular; kapalı tohumlularda <b>monokotil</b> ve <b>dikotil</b> ayrımı. Fen lisesi derinliği olarak: mantarlarda çekirdek durumu, bitkilerde döl almaşı ve mantarların hayvanlara olan akrabalığı.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Ormanda gördüğün şapkalı mantar, aslında görmediğin bir canlının yalnızca üreme yapısıdır. Asıl canlı nerede yaşar, ne kadar büyüyebilir? Ve çam fidesi, ormandan getirilen bir avuç toprağa neden "muhtaçtır"? Cevaplar 3. sekmede; ikincisini mikoriza simülasyonunda kendin bulacaksın.</div>
  <div class="box warn"><div class="t">Güvenlik: toplanan yabani mantar yenmez</div>Bu hafta mantarları inceleyeceğiz, ama bir kural her bilginin önünde gelir: <b>doğadan toplanan yabani mantar yenmez.</b> Türkiye'de her yıl, özellikle sonbahar yağmurlarından sonra, yabani mantar zehirlenmeleri ve ölümler görülür. Zehirli türler görünüşle, kokuyla, "gümüş kaşık" gibi halk testleriyle ya da telefon uygulamasıyla güvenilir biçimde ayırt edilemez; zehirlerin bir kısmı pişirmekle de yok olmaz. Yalnız denetimli üretilmiş, etiketli kültür mantarı tüketilir. Şüphede 112'yi ya da Ulusal Zehir Danışma Merkezi'ni (114) ara.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Tema 2 · Organizasyon → Ökarya: mantarlar ve bitkiler)</div>Mantarları hücre duvarı, beslenme ve depo maddesi bakımından bitkilerden ayırmak · hif, misel ve spor kavramlarıyla şapkalı bir mantarın yaşam döngüsünü açıklamak · maya, küf ve şapkalı mantarı yapı ve önem bakımından karşılaştırmak · mantarların ayrıştırıcı rolünü ve mikoriza ortaklığını madde döngüsüyle ilişkilendirmek · zehirli mantar riskini ve korunma yollarını açıklamak · bitkileri iletim demeti, tohum ve meyve ölçütleriyle dört gruba ayırmak · monokotil ve dikotil bitkileri yaprak, kök, gövde, çiçek ve tohum özellikleriyle tanımak · (fen lisesi) bitkilerde döl almaşını ve tohumun karaya uyumdaki önemini yorumlamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: protist tanımı</b><p>Protist = ökaryot ama hayvan, bitki ya da mantar olmayan canlı. Cıvık mantar adında "mantar" geçse de protisttir: beslenme evresinde amip gibi sürünür, hifi ve kitin duvarı yoktur. Bu hafta "gerçek" mantarın tanımını yapıyoruz.</p></div>
    <div class="card"><b>Geçen haftadan: algler</b><p>Yeşil algler klorofil a ve b taşır, nişasta depolar, selüloz duvarlıdır. Kara bitkileri de bu özelliklerin hepsine sahiptir: bugünkü bilgiye göre kara bitkilerinin atası yeşil alglerdir.</p></div>
    <div class="card"><b>2 hafta önce: bakteriler ve penisilin</b><p>Bakteriler ayrıştırıcıdır (aktif çamur). İlk antibiyotik penisilin (Fleming, 1928) bir küf mantarından elde edildi ve bakterinin peptidoglikan duvar yapımını engeller. Bu hafta ayrıştırıcıların öteki büyük grubunu ve o küfün kendisini tanıyacağız.</p></div>
    <div class="card"><b>4 hafta önce: canlılığın ölçütleri ve deney</b><p>Mantar hareket etmez, fotosentez yapmaz; ama metabolizması, üremesi, uyarılara tepkisi vardır: canlıdır. Maya balonu deneyinde H1'deki bağımsız, bağımlı ve kontrol değişkenlerini yeniden kullanacağız.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Fizik H2 birim çevirme: bir hifin çapı yaklaşık 2-10 μm, bir saç teli yaklaşık 70 μm; 5 μm'lik bir hif saç telinden 70 / 5 = 14 kat incedir. Matematik H1 bilimsel gösterim: tek bir şapka milyarlarca, yani 10⁹ mertebesinde spor saçabilir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Mantarlar âlemi: bitki değil, hayvan da değil</h3>
  <p>Uzun süre bitki sayılan mantarlar, kloroplastsız oldukları ve besini dışarıdan hazır aldıkları için ayrı bir âlemde toplanır. Bilinen mantar türü sayısı yüz binin üzerindedir; tahminler gerçek sayının milyonlarla ifade edildiğini söyler. Ekmek mayası gibi tek hücreli olanlar da, ormanda kilometrelerce yayılan çok hücreli olanlar da aynı âlemdedir.</p>
  <table>
    <tr><th>Özellik</th><th>Mantarlar</th><th>Bitkiler</th></tr>
    <tr><td>Hücre tipi</td><td>Ökaryot; çoğu çok hücreli (maya tek hücreli)</td><td>Ökaryot; çok hücreli</td></tr>
    <tr><td>Hücre duvarı</td><td><b>Kitin</b></td><td><b>Selüloz</b></td></tr>
    <tr><td>Kloroplast, fotosentez</td><td>Yok; <b>heterotrof</b></td><td>Var; <b>ototrof</b></td></tr>
    <tr><td>Beslenme biçimi</td><td>Enzimlerini dışarı salgılar, parçalanmış besini <b>emer</b></td><td>Fotosentezle kendi besinini üretir</td></tr>
    <tr><td>Depo karbonhidratı</td><td><b>Glikojen</b> (hayvanlardaki gibi)</td><td><b>Nişasta</b></td></tr>
    <tr><td>Vücut yapısı</td><td>İplik gibi <b>hifler</b> ve onların oluşturduğu ağ: <b>misel</b></td><td>Damarlı bitkilerde kök, gövde, yaprak</td></tr>
    <tr><td>Üreme</td><td>Spor (eşeyli ve eşeysiz), mayada tomurcuklanma, misel parçalanması</td><td>Spor ya da tohum</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: "mantar bir bitkidir"</div>Mantar bir yere bağlı yaşar ve hücre duvarı vardır; bu iki benzerlik yanıltır. Ama duvar kitindir, kloroplast yoktur, depo maddesi glikojendir. Moleküler karşılaştırmalar mantarların hayvanlara bitkilerden daha yakın akraba olduğunu gösterir (fen lisesi). Ayrıca mantarın "kökü" yoktur: toprağa giren yapı misel, sap ise sıkı örülmüş hiflerdir.</div>

  <h3>3.2 Hif, misel ve emerek beslenme</h3>
  <p><b>Hif</b>, mantarın temel yapı birimidir: kitin duvarlı, ince bir boru. Hifler yalnız uçlarından uzar ve dallanır; dallanan hiflerin oluşturduğu ağa <b>misel</b> denir. Birçok mantarda hif enine bölmelerle (septa) hücrelere ayrılmıştır; bölmelerdeki deliklerden sitoplazma ve çekirdekler geçebilir. Bazı küflerde ise bölme yoktur: tek, uzun, çok çekirdekli bir sitoplazma borusu (fen lisesi).</p>
  <p><b>Emerek beslenme:</b> Hif ucu sindirim enzimlerini dışarıdaki besinin üzerine salgılar; selüloz, nişasta ve proteinler küçük moleküllere parçalanır; mantar bunları hücre duvarı ve zarından emer. Sindirim hücrenin dışında olur. İnce ve uzun hiflerin yüzey alanı çok büyük olduğu için bu yöntem verimlidir: bir avuç orman toprağında metrelerce hif bulunabilir. Bilinen en büyük misellerden biri, ABD'de yaklaşık 9 km²'lik bir orman alanına yayılmış tek bir bal mantarı (<em>Armillaria</em>) bireyidir.</p>
  <div class="grid2">
    <div class="card"><b>Çürükçül (ayrıştırıcı)</b><p>Ölü yaprak, odun, gübre ve besin artıklarını parçalar. Odundaki dayanıklı lignini parçalayabilen başlıca canlılar mantarlardır. Ayrıştırıcılar olmasaydı karbon, azot ve fosfor ölü maddede kilitli kalır, toprak verimsizleşirdi.</p></div>
    <div class="card"><b>Parazit</b><p>Canlı bir konaktan beslenir: buğdayda pas, bağ ve sebzede külleme hastalığı; insanda ayak mantarı ve ağız-bağırsak pamukçuğu (<em>Candida</em>). Mantar hücresi insan hücresine bakteriden çok daha benzediği için mantar ilaçları seçmek antibiyotik seçmekten zordur.</p></div>
    <div class="card"><b>Ortak yaşayan</b><p><b>Mikoriza</b>: mantar ile bitki kökü ortaklığı (3.6). <b>Liken</b>: mantar ile bir alg ya da siyanobakteri ortaklığı; mantar korur ve su tutar, ortak fotosentezle besin üretir. Likenler çıplak kayada ilk yerleşen öncü canlılardandır ve hava kirliliğine duyarlıdır.</p></div>
  </div>

  <h3>3.3 Üreme ve şapkalı mantarın yaşam döngüsü</h3>
  <p>Mantarların çoğu hem eşeysiz hem eşeyli ürer. <b>Eşeysiz:</b> çok sayıda hafif spor üretmek (ekmek küfünün siyah noktaları ve yeşil küfün tozumsu yüzeyi spor kümeleridir), mayada <b>tomurcuklanma</b> (ana hücreden küçük bir çıkıntının büyüyüp ayrılması), misel parçalarından yeni misel gelişmesi. <b>Eşeyli:</b> uyumlu iki farklı miselin hiflerinin kaynaşması ve sonunda eşeyli sporların oluşması. Spor tohum değildir: içinde embriyo ve besin deposu yoktur, tek hücrelidir.</p>
  <div class="sim">
    <h3>Mantar yaşam döngüsü</h3>
    <div class="hint">"Sonraki adım" ile döngüyü izle ya da bir numaraya dokun. Sonra nem ve sıcaklığı değiştir: kırmızı çarpı, o koşulda gerçekleşmeyen adımı gösterir. Ortadaki çizimde toprak altındaki misel ve toprak üstündeki şapka koşula göre değişir. "Fen lisesi" kutusu her evrenin çekirdek durumunu ekler. Eşik değerleri bu model için yaklaşıktır; türden türe değişir.</div>
    <div class="ctrl"><button id="myPrev" class="alt">◀ Önceki</button><button id="myNext">Sonraki adım ▶</button><label><input type="checkbox" id="myFl"> Fen lisesi: çekirdek durumu</label></div>
    <div class="ctrl">
      <label>Nem <input type="range" id="myH" min="0" max="100" step="5" value="85"><output id="myHo">85</output> %</label>
      <label>Sıcaklık <input type="range" id="myT" min="0" max="40" step="1" value="15"><output id="myTo">15</output> °C</label>
    </div>
    <div class="svgwrap"><svg id="mySvg" viewBox="0 0 420 270" role="img" aria-label="Şapkalı mantarın yaşam döngüsü" style="max-width:640px;margin:auto;cursor:pointer"></svg></div>
    <div class="readout" id="myOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Şapkalı mantarın asıl gövdesinin toprak altındaki misel olduğunu; şapkanın yalnız koşullar uygun olduğunda (serin ve çok nemli) çıkan, spor üreten bir üreme yapısı olduğunu. Kuru dönemde şapka görünmez ama misel yaşar; sporlar da kuraklıkta bekleyebilir. Sonbahar yağmurlarından sonra ormanda bir gecede çok sayıda mantar çıkmasının nedeni, haftalardır hazır bekleyen miselin nem eşiği aşılınca hızla şapka yapmasıdır. Merak sorusunun ilk cevabı: asıl canlı topraktadır ve çok büyük olabilir.</div>
  <div class="box def"><div class="t">Fen lisesi derinliği: n, n+n, 2n</div>Şapkalı mantarlarda spordan gelişen hifin her hücresinde tek bir çekirdek (n) bulunur. Uyumlu iki misel kaynaştığında çekirdekler hemen birleşmez; hücrelerde iki ayrı çekirdek (n+n) yan yana yaşar ve misel bu hâlde yıllarca büyüyebilir. Çekirdekler ancak lamellerdeki özel hücrelerde birleşir (2n) ve bu hücreler hemen yeniden n çekirdekli sporlar üretir. Yani mantarın yaşamının neredeyse tamamı "iki çekirdekli ama birleşmemiş" evrede geçer; bitki ve hayvanlarda böyle bir evre yoktur.</div>

  <h3>3.4 Maya, küf ve şapkalı mantar</h3>
  <table>
    <tr><th>Grup (gündelik ad)</th><th>Yapı</th><th>Örnekler ve önemi</th></tr>
    <tr><td><b>Maya</b></td><td>Tek hücreli; tomurcuklanarak çoğalır; oksijensiz ortamda şekeri <b>fermantasyonla</b> etil alkol ve CO₂'ye çevirir</td><td>Ekmek mayası (<em>Saccharomyces cerevisiae</em>): hamuru kabartan CO₂ kabarcıklarıdır; fırında alkol buharlaşır, maya ölür. Biyoteknolojide insülin gibi ilaçların üretiminde de kullanılır. <em>Candida</em>: insanda pamukçuk.</td></tr>
    <tr><td><b>Küf</b></td><td>Çok hücreli; besin yüzeyinde ve içinde yayılan misel; renkli, tozumsu spor kümeleri</td><td>Siyah ekmek küfü (<em>Rhizopus</em>) · <em>Penicillium</em>: penisilin, ayrıca küflü peynirlerin aroması · <em>Aspergillus flavus</em>: nemli depolanan fındık, yer fıstığı, kuru incir ve kırmızı biberde <b>aflatoksin</b> adlı, ısıya dayanıklı, karaciğere zararlı bir zehir üretebilir</td></tr>
    <tr><td><b>Şapkalı mantar</b></td><td>Çok hücreli; toprakta ya da odunda yaşayan misel ve toprak üstüne çıkan şapkalı üreme yapısı; şapka altında lameller</td><td>Kültür mantarı (<em>Agaricus bisporus</em>): kontrollü tesislerde kompost üzerinde üretilir · bal mantarı, kav mantarı: ağaç ve odunda · <b>köygöçüren</b> (<em>Amanita phalloides</em>): ölümcül zehirli</td></tr>
  </table>
  <div class="sim">
    <h3>Maya balonu deneyi</h3>
    <div class="hint">Bir şişeye ılık su, şeker ve kuru maya konup ağzına balon geçiriliyor. Su sıcaklığını, şeker miktarını ve süreyi değiştir; balonun şişmesini ve sağdaki "toplanan gaz - sıcaklık" eğrisini izle. "Maya ekle" kutusunu kapatırsan kontrol şişesini görürsün. Şişe, mayanın başına geleni hatırlar: maya bir kez ölürse soğutmak onu geri getirmez; taze maya için "↺ Yeni şişe". Değerler yaklaşıktır; model basitleştirilmiştir.</div>
    <div class="ctrl">
      <label>Su sıcaklığı <input type="range" id="mbT" min="0" max="80" step="1" value="35"><output id="mbTo">35</output> °C</label>
      <label>Şeker <input type="range" id="mbS" min="0" max="20" step="1" value="10"><output id="mbSo">10</output> g</label>
      <label>Süre <input type="range" id="mbD" min="0" max="60" step="5" value="30"><output id="mbDo">30</output> dk</label>
      <label><input type="checkbox" id="mbY" checked> Maya ekle</label>
      <button class="alt" id="mbNew">↺ Yeni şişe</button>
    </div>
    <div class="svgwrap"><svg id="mbSvg" viewBox="0 0 420 215" role="img" aria-label="Maya balonu deneyi" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="mbOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Mayanın canlı olduğunu ve gaz üretiminin enzimlerle yürüyen bir metabolizma olayı olduğunu: soğukta yavaşlar, yaklaşık 30-40 °C'de en hızlıdır, 55 °C'nin üstünde maya ölür ve soğutulsa da gaz üretmez. Şekersiz şişe besin kaynağının, mayasız şişe ise gazın kaynağının maya olduğunu gösterir. Deney tasarımı H1'deki gibidir: bağımsız değişken (sıcaklık) değiştirilirken şeker, süre ve maya miktarı sabit tutulmalıdır.</div>

  <h3>3.5 Mantarların önemi ve riskleri</h3>
  <div class="grid2">
    <div class="card"><b>Yararları</b><p>Ayrıştırıcı olarak madde döngüsü · ekmek, peynir ve fermente gıdalar · besin (kültür mantarı) · ilaç (penisilin ve başka antibiyotikler, organ nakline yardımcı bazı ilaçlar) · biyoteknoloji (maya ile ilaç ve enzim üretimi) · mikoriza ile tarım ve ormancılık.</p></div>
    <div class="card"><b>Zararları</b><p>Besin bozulması ve küf zehirleri (aflatoksin) · bitki hastalıkları (pas, külleme) ve ürün kaybı · insanda mantar enfeksiyonları (ayak mantarı, pamukçuk) · nemli binalarda küf ve sporlarla tetiklenen solunum yolu sorunları · zehirli mantarların yenmesi.</p></div>
  </div>
  <div class="box warn"><div class="t">Zehirli mantar: bilinmesi gereken dört gerçek</div>
    <ol class="steps">
      <li><b>Görünüş güvence değildir.</b> Ölümcül köygöçüren mantarı beyaz-yeşilimsi, sıradan görünüşlü, kokusuz olabilir; bazı yenen türlere benzer.</li>
      <li><b>Halk testleri yanlıştır.</b> "Gümüş kaşığı karartmayan", "soğanı morartmayan", "soyulabilen", "böceklerin ya da hayvanların yediği" mantar zararsız değildir. Telefon uygulaması ya da internetteki bir fotoğrafla tanımlama da yemek için güvence vermez.</li>
      <li><b>Pişirmek ve kurutmak zehri yok etmez.</b> Köygöçürenin zehirleri ısıya dayanıklıdır.</li>
      <li><b>Belirtiler gecikebilir.</b> En tehlikeli zehirlenmelerde kusma ve ishal yemekten genellikle 6-12 saat, bazen daha uzun süre sonra başlar; geçici bir düzelmenin ardından karaciğer hasarı ilerleyebilir. Mantar yedikten sonra şikâyeti olan kişi beklemeden 112'yi ya da 114'ü aramalı; elde kalan mantar örneği atılmamalı, hekime götürülmelidir.</li>
    </ol>
    <b>Kural: Doğadan toplanan yabani mantar yenmez.</b> Ormandaki mantarı izle, fotoğrafla, ama toplama ve yeme.</div>

  <h3>3.6 Mikoriza: kök ile hifin ticareti</h3>
  <p>Kara bitkilerinin büyük çoğunluğunun kökleri mantarlarla ortak yaşar. Mantar hifleri kökün çevresini sarar ya da kök hücrelerinin arasına girer; misel köklerden çok daha ince ve uzun olduğu için köklerin ulaşamadığı toprak hacmine yayılır. Mantar bitkiye <b>su ve mineraller</b> (özellikle fosfat ve azot) taşır; bitki de mantara fotosentezle ürettiği <b>şekerin</b> bir kısmını verir. Bu ilişki iki tarafın da yararlandığı bir ortak yaşamdır. Çam, meşe ve kayın gibi orman ağaçlarının birçoğu mikorizasız iyi büyüyemez; fidanlıkların ormandan getirilen toprağı fide toprağına karıştırması, bu toprağın mantar sporları ve misel parçaları taşımasındandır (merak sorusunun ikinci cevabı).</p>
  <div class="sim">
    <h3>Mikoriza ortaklığı</h3>
    <div class="hint">Mikorizayı aç-kapat; topraktaki fosfat ve su miktarını değiştir. Kesikli çizgiler bitkinin ulaşabildiği toprak hacmini gösterir; turuncu noktalar alınabilen fosfat parçacıklarıdır. Sağdaki çubuklar fosfat ve su alımını, bitki büyümesini ve karşılaştırma için "ortaklık olmasaydı / olsaydı" büyümesini gösterir. Sayılar göreli ve yaklaşıktır.</div>
    <div class="ctrl">
      <label><input type="checkbox" id="mkM" checked> Mikoriza var</label>
      <label>Topraktaki fosfat <input type="range" id="mkP" min="0" max="100" step="5" value="20"><output id="mkPo">20</output></label>
      <label>Su <input type="range" id="mkW" min="0" max="100" step="5" value="70"><output id="mkWo">70</output></label>
    </div>
    <div class="svgwrap"><svg id="mkSvg" viewBox="0 0 420 220" role="img" aria-label="Mikoriza ortaklığı" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="mkOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Mikorizanın bitkinin "kök yüzeyini" hiflerle büyüttüğünü: fosfatı az olan toprakta mikorizalı bitki çok daha iyi büyür. Ortaklığın bir bedeli de vardır: bitki şekerinin bir kısmını mantara verir. Toprak zaten fosfatça zenginse kazanç küçülür, hatta bedel kazancı aşabilir. Ortak yaşam sabit bir "iyilik" değil, koşula göre değişen bir alışveriştir.</div>

  <h3>3.7 Bitkiler âlemi: sudan karaya</h3>
  <p>Bitkiler çok hücreli, ökaryot, <b>ototrof</b> canlılardır: kloroplastlarındaki klorofil a ve b ile fotosentez yaparlar; hücre duvarları <b>selüloz</b>, depo karbonhidratları <b>nişastadır</b>. Embriyolarını ana bitki üzerinde korurlar. Karaya çıkış birkaç sorunu çözmeyi gerektirdi:</p>
  <div class="grid2">
    <div class="card"><b>Kurumamak</b><p>Yaprak ve gövde yüzeyini kaplayan mumsu <b>kütikula</b> su kaybını azaltır; yapraktaki <b>stomalar</b> (gözenekler) açılıp kapanarak gaz alışverişini ve su kaybını düzenler.</p></div>
    <div class="card"><b>Su ve besin taşımak, dik durmak</b><p>Damarlı bitkilerde <b>iletim demetleri</b> bulunur: ksilem kökten yapraklara su ve mineral, floem yapraklardan diğer organlara besin taşır. Odunlaşmış iletim dokusu bitkiyi aynı zamanda dik tutar; boy metrelerce uzayabilir.</p></div>
    <div class="card"><b>Suya bağlı olmadan üremek</b><p>Damarsız ve tohumsuz bitkilerde erkek gamet döllenme için su içinde yüzer; bu bitkiler nemli ortama bağlıdır. Tohumlu bitkilerde polen, erkek gameti rüzgarla ya da hayvanlarla taşır; döllenme için dışarıda su gerekmez.</p></div>
    <div class="card"><b>Yavruyu korumak</b><p><b>Tohum</b>, embriyoyu, onu besleyecek besin deposunu ve koruyucu kabuğu bir arada taşır; uygun koşul gelene kadar uzun süre bekleyebilir. Kapalı tohumlularda tohumu ayrıca <b>meyve</b> sarar.</p></div>
  </div>
  <div style="overflow-x:auto"><table>
    <tr><th>Grup</th><th>Damar</th><th>Tohum</th><th>Meyve</th><th>Örnekler</th></tr>
    <tr><td><b>Damarsız bitkiler</b></td><td>Yok</td><td>Yok (spor)</td><td>Yok</td><td>Kara yosunları, ciğer otları</td></tr>
    <tr><td><b>Damarlı tohumsuz bitkiler</b></td><td>Var</td><td>Yok (spor)</td><td>Yok</td><td>Eğrelti otları, atkuyrukları, kibrit otları</td></tr>
    <tr><td><b>Açık tohumlular</b></td><td>Var</td><td>Var, açıkta (kozalak pulunda)</td><td>Yok</td><td>Çam, köknar, ladin, sedir, ardıç, servi</td></tr>
    <tr><td><b>Kapalı tohumlular</b> (çiçekli bitkiler)</td><td>Var</td><td>Var, meyve içinde</td><td>Var</td><td>Buğday, lale, fasulye, elma, meşe, çınar</td></tr>
  </table></div>

  <h3>3.8 Damarsız ve damarlı tohumsuz bitkiler</h3>
  <p><b>Damarsız bitkiler</b> (kara yosunları, ciğer otları) iletim demeti taşımaz; su ve mineraller hücreden hücreye yavaşça geçer. Bu yüzden boyları genellikle birkaç santimetreyi geçmez ve nemli, gölgeli yerlerde yaşarlar. Gerçek kök, gövde ve yaprakları yoktur; toprağa ya da kayaya kök benzeri <b>rizoitlerle</b> tutunurlar. Sporla çoğalırlar; döllenme için su gerekir. Kara yosunları suyu sünger gibi tutar, çıplak kaya ve toprakta likenlerle birlikte öncü canlılardandır; turbalıklarda yığılarak yakıt olarak kullanılan turbayı oluştururlar.</p>
  <p><b>Damarlı tohumsuz bitkiler</b> (eğrelti otları, atkuyrukları) iletim demetleri sayesinde gerçek kök, gövde ve yaprak geliştirir ve daha uzun boylu olabilir. Ama tohum yapmazlar: eğrelti yapraklarının altındaki kahverengi noktalar (<b>sorus</b>) spor keseleridir. Döllenme için yine suya ihtiyaç duyarlar; bu yüzden çoğu nemli orman zemininde yaşar. Yüz milyonlarca yıl önceki dev eğrelti ve atkuyruğu ormanlarının kalıntıları bugünkü taş kömürü yataklarının önemli bir kaynağıdır.</p>
  <div class="box def"><div class="t">Fen lisesi derinliği: döl almaşı</div>Bitkilerin yaşam döngüsünde iki "döl" sırayla birbirini izler: spor üreten <b>sporofit</b> ve gamet üreten <b>gametofit</b>. Kara yosununda gördüğümüz yeşil bitki gametofittir; sporofit onun üzerinde yaşayan bir sap ve kapsülden ibarettir. Eğreltide gördüğümüz büyük bitki sporofittir; gametofit toprakta yaşayan, tırnak büyüklüğünde, kalp biçimli bir yapraktır. Tohumlu bitkilerde gametofit iyice küçülmüş ve sporofitin (çiçeğin, kozalağın) içine gizlenmiştir: polen erkek gametofittir. Sudan karaya gidildikçe sporofit büyür, gametofit küçülür.</div>

  <h3>3.9 Tohumlu bitkiler: açık ve kapalı tohumlular</h3>
  <p><b>Açık tohumlularda</b> tohum taslakları kozalak pullarının üzerinde açıkta durur; çiçek ve meyve yoktur. Polen çoğunlukla rüzgarla taşınır; ilkbaharda çam ağaçlarının çevresindeki sarı toz polendir. Çoğu iğne ya da pul yapraklı ve her dem yeşildir (karaçam, sarıçam, köknar, sedir, ardıç). Ardıcın etli, mavi-mor "meyvesi" aslında pulları etlenip kaynaşmış bir kozalaktır; gerçek meyve değildir.</p>
  <p><b>Kapalı tohumlular</b> (çiçekli bitkiler) bugünkü bitki türlerinin yaklaşık %90'ını oluşturur. Tohum taslakları çiçeğin <b>yumurtalığı</b> içinde gelişir; döllenmeden sonra yumurtalık <b>meyveye</b>, tohum taslağı <b>tohuma</b> dönüşür. Çiçekler polenin böcek, kuş ya da rüzgarla taşınmasını sağlar; meyveler tohumun hayvanlar, rüzgar ya da su ile yayılmasına yardım eder. Tahıllar, sebzeler, meyveler ve pamuk gibi besin ve hammaddemizin büyük kısmı kapalı tohumlulardandır.</p>
  <div class="box def"><div class="t">Fen lisesi derinliği: çift döllenme</div>Kapalı tohumlularda polen tüpü iki sperm taşır. Biri yumurta hücresiyle birleşerek embriyoyu verecek zigotu (2n), diğeri iki kutup çekirdeğiyle birleşerek tohumun besin dokusu <b>endospermi</b> (3n) oluşturur. Buğday ununun büyük kısmı endospermdir. Açık tohumlularda bu ikinci döllenme yoktur.</div>

  <h3>3.10 Monokotil ve dikotil</h3>
  <p>Kapalı tohumlular, tohumdaki embriyonun taşıdığı <b>tohum yaprağı (çenek)</b> sayısına göre iki gruba ayrılır. Çenek sayısını görmek için tohumu açmak gerekir; ama aynı ayrım bitkinin hemen her organında iz bırakır:</p>
  <table>
    <tr><th>Özellik</th><th>Monokotil (tek çenekli)</th><th>Dikotil (çift çenekli)</th></tr>
    <tr><td>Tohum yaprağı</td><td>1; tane tek parça</td><td>2; tohum iki parçaya ayrılır</td></tr>
    <tr><td>Yaprak damarı</td><td><b>Paralel</b></td><td><b>Ağsı</b></td></tr>
    <tr><td>Kök</td><td><b>Saçak kök</b> (benzer kalınlıkta çok sayıda kök)</td><td><b>Kazık kök</b> (kalın bir ana kök ve yan kökler)</td></tr>
    <tr><td>Gövdede iletim demetleri</td><td><b>Dağınık</b></td><td><b>Halka</b> şeklinde dizili</td></tr>
    <tr><td>Kalınlaşma (kambiyum)</td><td>Genellikle yok; çoğu otsu</td><td>Çoğunda var; ağaçlarda yıllık halkalar</td></tr>
    <tr><td>Çiçek kısımları</td><td>3 ve 3'ün katları</td><td>4 ya da 5 ve katları</td></tr>
    <tr><td>Örnekler</td><td>Buğday, arpa, mısır, pirinç, soğan, pırasa, lale, zambak, palmiye, muz</td><td>Fasulye, nohut, mercimek, ayçiçeği, domates, gül, elma, kiraz, meşe, çınar</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: tek özelliğe güvenmek</div>Özellikler genel eğilimdir; birkaç istisna vardır (ör. palmiye monokotil olduğu hâlde ağaç olur ama yıllık halka yapmaz). Bir bitkiyi sınıflandırırken iki üç özelliğe birlikte bak. Kesin ölçüt çenek sayısıdır.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Mutfakta: kabaran hamur, küflenen ekmek</h3>
    <p><b>Durum:</b> Ev ekmeği için un, ılık su, bir tutam şeker ve kuru maya yoğruluyor; 500 mL hacmindeki hamur ılık bir köşede yaklaşık bir saatte 1000 mL'ye çıkıyor. Aynı ekmekten kalan dilimler nemli bir poşette birkaç gün bekletilince üzerinde yeşil-mavi ve siyah lekeler beliriyor.</p>
    <p><b>Kavramla bağ:</b> Maya tek hücreli bir mantardır; şekeri fermantasyonla etil alkol ve CO₂'ye çevirir (C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂). Lekeler ise küf mantarlarıdır (<em>Penicillium</em>, <em>Rhizopus</em>): renkli kısım spor kümeleridir, hifler ise ekmeğin içine yayılır.</p>
    <p><b>Analiz:</b> Hamurun hacim artışı (1000 − 500) / 500 = %100'dür; kabarcıklar unun proteinlerinin oluşturduğu esnek ağda tutulan CO₂'dir. Soğuk suyla ya da buzdolabında aynı kabarma saatler sürer; çok sıcak suyla (≈ 60 °C ve üstü) maya ölür ve hamur hiç kabarmaz. Fırında alkol buharlaşır, maya ölür, kabarcıkların izi ekmeğin gözenekleri olarak kalır. Küfte ise görünen leke buzdağının ucudur: hifler gözle görülmeden ekmeğin içinde ilerler ve bazı küfler zehir üretir. Ekmek, reçel, yoğurt gibi yumuşak ve gözenekli gıdalarda küflü kısmı kesip kalanını yemek güvenli değildir; ürünün tamamı atılır.</p>
    <p><b>Sonuç:</b> Aynı âlemin iki üyesi: biri ekmeği yapar, öteki bozar. Kuru, serin ve kapalı saklama küf sporlarının çimlenmesi için gereken nemi keser.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Kartepe ormanında sonbahar: ayrıştırıcılar ve zehir riski</h3>
    <p><b>Durum:</b> Sonbahar yağmurlarının ardından Kartepe'nin kayın ve göknar ormanında yürüyüş yapan bir grup, yaprak çöpünün altında beyaz iplik ağları, ağaç köklerinin çevresinde ve devrik gövdeler üzerinde onlarca şapkalı mantar görüyor. Gruptan biri bir mantarı fotoğraflayıp telefon uygulamasına soruyor; uygulama "büyük olasılıkla yenebilir" diyor.</p>
    <p><b>Kavramla bağ:</b> Yaprak çöpünün altındaki beyaz ağlar misellerdir: çürükçül mantarlar yaprakları ve odunu parçalayıp mineralleri toprağa geri verir. Köklerin çevresindeki mantarların bir kısmı ağaçlarla mikoriza ortaklığı kurmuştur. Gördüğümüz şapkalar, bu misellerin nemle tetiklenen üreme yapılarıdır.</p>
    <p><b>Analiz:</b> Ayrıştırıcılar olmasaydı her yıl dökülen yapraklar birikir, içlerindeki azot ve fosfor ağaçlara geri dönemezdi. Öte yandan aynı ormanda ölümcül köygöçüren mantarı da yetişebilir. Uygulamanın "büyük olasılıkla" demesi, bir fotoğrafın ve olasılığın yemek kararı için yetmediğini gösterir: zehirli ve yenen türler birbirine çok benzeyebilir, zehir pişirmekle yok olmaz, belirtiler 6-12 saat gecikebilir. Yanlış tanımlamanın bedeli karaciğer yetmezliği olabilir.</p>
    <p><b>Sonuç:</b> Ormandaki mantar ekosistemin vazgeçilmez bir parçasıdır; ona bak, fotoğrafla, ama <b>toplama ve yeme</b>. Yanlışlıkla yenirse belirti beklemeden 112 ya da 114 aranır.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Pazar filesinde monokotil ve dikotil</h3>
    <p><b>Durum:</b> Semt pazarından alınan file boşaltılıyor: pırasa, taze soğan, mısır, pirinç; fasulye, nohut, havuç, maydanoz, elma. Bir öğrenci hangilerinin monokotil, hangilerinin dikotil olduğunu mutfak bıçağı ve bir kâse suyla bulmaya çalışıyor.</p>
    <p><b>Kavramla bağ:</b> Monokotil-dikotil ayrımı çenek sayısına dayanır, ama yaprak damarı, kök tipi ve çiçek sayısı da ipucu verir.</p>
    <p><b>Analiz:</b> Pırasa yaprağı boyuna yırtıldığında düz, paralel damarlar boyunca ayrılır: monokotil. Taze soğanın dibinde benzer kalınlıkta çok sayıda ince kök vardır: saçak kök, monokotil. Havuç, besin depolayan kalın bir <b>kazık köktür</b>: dikotil. Bir gece suda bekletilen fasulye ve nohut tohumu kabuğu soyulunca kolayca iki parçaya ayrılır: iki çenek, dikotil. Mısır tanesi ise bölünmez, tek parçadır: monokotil. Maydanoz yaprağında ağsı damarlar görülür; elma çiçeğinin 5 taç yaprağı vardır (5, 3'ün katı değildir): ikisi de dikotil. Pirinç, buğday gibi bir tahıldır: monokotil.</p>
    <p><b>Sonuç:</b> Tahıllarımızın neredeyse hepsi monokotil, baklagillerimiz dikotildir. Bir mutfak, bitki sınıflandırmasının küçük bir laboratuvarıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Depremden sonra konteynerde nem ve küf</h3>
    <p><b>Durum:</b> Bir deprem sonrasında kış aylarını konteyner kentte geçiren bir ailenin konteynerinde, soğuk dış duvarın köşelerinde ve yatak altında siyah lekeler beliriyor. Bir nem ölçer içerideki bağıl nemi %75 gösteriyor; ailedeki astımlı çocuğun öksürüğü artıyor.</p>
    <p><b>Kavramla bağ:</b> Havada her zaman küf sporları bulunur. Bu sporlar nemli, organik madde içeren yüzeylerde (ahşap, karton, kumaş, toz) çimlenir ve misel oluşturur. Çürükçül mantarlar ormanda yaptıkları işi burada "yanlış yerde" yapmaktadır.</p>
    <p><b>Analiz:</b> Dar bir alanda yemek pişirme, kurutulan çamaşır ve solunum havaya bol su buharı katar. Bu nemli hava soğuk duvara değince su damlacıkları oluşur (Fizik köprüsü: yoğuşma); duvar yüzeyi sürekli ıslak kalır. Küf sporları ve küften çıkan maddeler hassas kişilerde astım ve alerji belirtilerini tetikleyebilir. Önlem nemi kaynağında kesmektir: düzenli havalandırma, çamaşırı dışarıda ya da havalandırılan yerde kurutma, ıslanan karton ve kumaşı uzaklaştırma, eşyayı duvara yaslamama. İç ortam bağıl neminin genellikle %40-60 arasında tutulması önerilir.</p>
    <p><b>Sonuç:</b> Afet sonrası barınmada sağlık yalnız su ve gıdayla değil, kuru ve havalandırılan bir yaşam alanıyla da korunur. Küfü silmek geçici, nemi kesmek kalıcı çözümdür.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Bitki sınıflandırma ağacı</h3>
    <div class="hint">Kartta bir bitkinin tanımı var. Ağaçtaki soruları sırayla cevapla: damar var mı, tohum var mı, tohum meyve içinde mi, kaç çenek? Yanlış cevapta doğru yol gösterilir ve ağaçta ilerlemeye devam edersin. Hatasız sınıflandırdığın her bitki 1 puan. 10 bitki; birinde bir tuzak var.</div>
    <div id="baCard"></div>
    <div class="svgwrap"><svg id="baSvg" viewBox="0 0 420 260" role="img" aria-label="Bitki sınıflandırma ağacı" style="max-width:640px;margin:auto"></svg></div>
    <div class="ctrl"><button id="baReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bitki gruplarının evrimsel sırayla eklenen dört yeniliğe göre ayrıldığını: önce iletim demeti, sonra tohum, sonra meyve (çiçek), en sonda kapalı tohumlular içinde çenek sayısı. Her soru bir öncekinin "evet" kolunda sorulur; bu yüzden "tohumu var ama damarı yok" diye bir bitki grubu yoktur. Ardıç kartı, "etli ve renkli = meyve" düşüncesinin bir tuzak olduğunu gösterir: meyve, yumurtalıktan gelişen yapıdır.</div>
  <div class="sim">
    <h3>Yaprak, kök, gövde: monokotil mi, dikotil mi?</h3>
    <div class="hint">Her kartta bir bitki organının çizimi var: yaprak, kök, gövde enine kesiti, çiçek ya da tohum. Çizime bakıp "Monokotil" ya da "Dikotil" seç. Geri bildirim, o özelliği taşıyan bitkilerden örnekler verir. 10 kart.</div>
    <div class="svgwrap"><svg id="mdSvg" viewBox="0 0 420 175" role="img" aria-label="Bitki organı çizimi" style="max-width:520px;margin:auto"></svg></div>
    <div id="mdgame"></div>
    <div class="ctrl"><button id="mdReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Çenek sayısındaki farkın bitkinin bütün vücuduna yansıdığını: paralel ve ağsı damar, saçak ve kazık kök, dağınık ve halkalı iletim demeti, 3'lü ve 5'li çiçek. Tohumu görmeden de, bir yaprağa ya da köke bakarak güçlü bir tahmin yapabilirsin; ama kesin sonuç için birden çok özelliğe bakmak gerekir.</div>
  <div class="sim">
    <h3>Mantar efsaneleri: doğru mu, yanlış mı?</h3>
    <div class="hint">10 iddia; her biri için karar ver. Bazıları sınav çeldiricisi, bazıları hayati önemde güvenlik bilgisi.</div>
    <div id="megame"></div>
    <div class="ctrl"><button id="meReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Mantarlarla ilgili yaygın yanılgıların iki türlü olduğunu: biyolojik yanılgılar ("mantar bitkidir", "şapka mantarın tamamıdır", "duvarı selülozdur") ve hayati yanılgılar ("pişirince zehri kalmaz", "gümüş kaşık testi", "uygulama yenebilir dedi"). İkinci gruptaki her yanılgının sonucu zehirlenme olabilir; tek güvenli kural, toplanan yabani mantarı yememektir.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Mantar yaşam döngüsünde nemi %60'ta tut ve sıcaklığı değiştir. Hangi adımlar her zaman kapalı kalıyor; bu, kuru bir ormanda mantarın "yok" görünmesini nasıl açıklar? &nbsp; 2) Maya balonu deneyinde 70 °C'de 60 dakika bekle, sonra sıcaklığı 35 °C'ye indir. Eğri ve balon neden yine sıfır gösteriyor? &nbsp; 3) Mikoriza simülasyonunda fosfatı 100'e çıkar ve mikorizayı aç-kapat. Bitki neden ortaklık olmadan biraz daha iyi büyüyor; doğada bitki bu durumda ne yapıyor olabilir?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Ekmek üzerinde büyüyen siyah küf (<em>Rhizopus</em>) kloroplast taşımıyor, hücre duvarı kitinden, ekmeğin içine iplik gibi yapılar uzatıyor. Hangi âlemdedir? İplik gibi yapıların adı ve görevi nedir?</h3>
    <ol class="steps"><li>Kloroplast yok → ototrof değil, bitki olamaz. Kitin duvar → <b>mantarlar âlemi</b>.<div class="why">Hücre duvarı olan heterotrof bir ökaryot ve duvar kitin: mantarın iki temel ölçütü bir arada. Bitkide duvar selülozdur.</div></li><li>İplik gibi yapılar <b>hiflerdir</b>; ağ hâline gelmiş hâlleri <b>misel</b>. Görevleri ekmeğe enzim salgılayıp parçalanan besini <b>emmektir</b>; siyah noktalar ise spor keseleridir.<div class="why">Mantar besini yutmaz; dışarıda sindirip emer. Bu yüzden misel besinin içine doğru yayılır ve görünen lekeden çok daha geniş bir alanı kaplayabilir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Nemli bir kayanın üzerinde 3 cm boyunda, iletim demeti olmayan, toprağa ince rizoitlerle tutunan ve sporla çoğalan yeşil bir bitki bulunuyor. Hangi gruptandır? Neden kısa boyludur?</h3>
    <ol class="steps"><li>İletim demeti yok → <b>damarsız bitkiler</b> (bu tanımla bir <b>kara yosunu</b>).<div class="why">Sınıflandırma ağacının ilk sorusu yeter: damar yoksa tohum ve meyve sorusuna gerek kalmaz; damarsız tohumlu bitki yoktur.</div></li><li>Su ve mineraller iletim demetleriyle değil, hücreden hücreye geçerek taşınır; bu yavaş ve kısa mesafelidir. Gövdeyi dik tutacak odunsu doku da yoktur → boy birkaç santimetrede kalır.<div class="why">Rizoit kök değildir: su ve mineral taşıyan iletim dokusu içermez, yalnız tutunmaya yarar. Döllenme için suya muhtaç oluşları da onları nemli yerlere bağlar.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Yaprakları paralel damarlı, çiçeğinde 6 taç yaprağı benzeri parça bulunan bir bitkinin tohum yaprağı sayısı, kök tipi ve gövdesindeki iletim demetlerinin dizilişi ne olabilir?</h3>
    <ol class="steps"><li>Paralel damar + çiçek parçaları 6 (3'ün katı) → <b>monokotil</b>.<div class="why">İki bağımsız özellik aynı grubu gösteriyor; tek özelliğe dayanmaktan daha güvenilir bir karar.</div></li><li>Monokotil olduğu için: <b>1 tohum yaprağı</b>, <b>saçak kök</b>, gövdede <b>dağınık</b> iletim demetleri; genellikle kambiyum yok.<div class="why">Lale ve zambak bu tanıma uyar. Dikotil olsaydı çiçek parçaları 4 ya da 5 ve katları, kök kazık, demetler halka şeklinde olurdu.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Üç şişeye eşit miktarda su, şeker ve maya konup ağızlarına balon geçiriliyor; su sıcaklıkları 20 °C, 35 °C ve 70 °C. 30 dakika sonra 35 °C'deki şişede 240 mL, 20 °C'dekinde 50 mL gaz toplanıyor; 70 °C'deki balon hiç şişmiyor. (a) Bağımsız ve bağımlı değişken nedir? (b) 35 °C'deki gaz 20 °C'dekinin kaç katıdır? (c) 70 °C'deki şişe 35 °C'ye soğutulursa ne beklenir?</h3>
    <ol class="steps"><li>(a) Bağımsız değişken <b>su sıcaklığı</b>; bağımlı değişken <b>toplanan gaz (CO₂) hacmi</b>. Şeker, maya miktarı, su miktarı ve süre sabit tutulan değişkenlerdir.<div class="why">H1'deki tanım: araştırmacının bilerek değiştirdiği değişken bağımsız, onun etkisiyle ölçülen değişken bağımlıdır.</div></li><li>(b) 240 / 50 = <b>4,8 kat</b>. Gaz, mayanın fermantasyonla şekerden ürettiği CO₂'dir.<div class="why">Soğukta enzim tepkimeleri yavaş yürür; sıcaklık optimuma yaklaştıkça hızlanır.</div></li><li>(c) Balon yine şişmez. 70 °C'de maya hücrelerinin enzimleri ve zarları kalıcı olarak bozulmuş, hücreler ölmüştür.<div class="why">Soğuk mayayı yavaşlatır ama öldürmez (ısınınca çalışır); aşırı sıcak ise öldürür. Bu fark sıcaklık etkisinin iki yönünü ayırt etmeyi sağlar.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir çayırda çapı 12 m olan bir halka boyunca her sonbahar şapkalı mantarlar çıkıyor ("cadı halkası"). Halkanın yarıçapı yılda yaklaşık 15 cm büyüyor. Misel tek bir spordan, halkanın merkezinden başladıysa yaşı yaklaşık kaçtır? Şapkalar neden merkezde değil de halkada çıkar?</h3>
    <ol class="steps"><li>Yarıçap = 12 / 2 = 6 m = 600 cm. Yaş ≈ 600 cm / (15 cm/yıl) = <b>40 yıl</b>.<div class="why">Misel hif uçlarından büyüdüğü için her yöne eşit hızla yayılan bir daire oluşturur; yarıçap, büyüme hızı × zamandır. Birimleri eşitlemeyi unutma (Fizik H2): 6 m = 600 cm.</div></li><li>Merkezdeki toprakta mantarın kullanabileceği organik madde tükenmiştir; eski misel oradan çekilir. Canlı, aktif ve besin bulan kısım dış kenardaki hif uçlarıdır. Şapkalar üreme yapısı olduğu için misel enerjisinin bol olduğu bu dış halkada çıkar.<div class="why">Mantarın görünen kısmı (şapka) miselin hangi bölgesinin canlı ve etkin olduğunu haritalar. Bu kadar büyük ve yaşlı bir canlı yalnız sonbaharda birkaç gün görünür olur: merak sorusunun cevabı.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Ardıç ağacının mavi-mor, etli ve tatlımsı "meyveleri" var; pul ya da iğne yaprakları ve iletim demetleri bulunuyor, tohum oluşturuyor. Bir öğrenci "meyvesi olduğuna göre kapalı tohumludur" diyor. Değerlendir.</h3>
    <ol class="steps"><li>İletim demeti var → damarlı; tohum var → tohumlu. Kalan soru: tohum bir <b>meyve</b> içinde mi?<div class="why">Sınıflandırma ağacında karar noktası "etli bir yapı var mı?" değil, "tohum yumurtalıktan gelişen bir meyvenin içinde mi?" sorusudur.</div></li><li>Meyve, çiçeğin yumurtalığından gelişir. Ardıçta çiçek ve yumurtalık yoktur; etli yapı, pulları etlenip kaynaşmış bir <b>kozalaktır</b>. Tohumlar bu pulların üzerinde oluşur → <b>açık tohumlu</b>. Öğrencinin gerekçesi yanlıştır.<div class="why">Biyolojide bir yapının adı (gündelik dilde "ardıç meyvesi") ile kökeni farklı olabilir; H2'deki homolog-analog ayrımında olduğu gibi karar yapının kökenine göre verilir.</div></li></ol></div>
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
    <div class="card"><b>Mantarların yapısı</b>Ökaryot, heterotrof; duvar kitin, depo glikojen, kloroplast yok. Hif → misel; enzim salgılayıp emerek beslenir. Spor (eşeyli, eşeysiz), mayada tomurcuklanma. Şapka = spor üreten üreme yapısı; asıl canlı topraktaki misel. Hayvanlara bitkilerden yakın akraba.</div>
    <div class="card"><b>Mantarların önemi ve güvenlik</b>Ayrıştırıcı (madde döngüsü), maya (ekmek, fermantasyon), penisilin, mikoriza (bitkiye su ve mineral ↔ mantara şeker), liken. Zararlar: küf ve aflatoksin, pas ve külleme, ayak mantarı ve pamukçuk. <b>Toplanan yabani mantar yenmez</b>; pişirmek zehri yok etmez; şüphede 112 / 114.</div>
    <div class="card"><b>Bitkilerin dört grubu</b>Ototrof, selüloz duvar, nişasta. Damarsız (kara yosunu, ciğer otu; rizoit, nemli yer) → damarlı tohumsuz (eğrelti, atkuyruğu; sorus, spor) → açık tohumlu (çam, köknar, ardıç; kozalak, meyve yok) → kapalı tohumlu (çiçek, meyve; türlerin yaklaşık %90'ı).</div>
    <div class="card"><b>Monokotil ve dikotil</b>Mono: 1 çenek, paralel damar, saçak kök, dağınık demet, 3'lü çiçek (buğday, mısır, soğan, lale). Di: 2 çenek, ağsı damar, kazık kök, halka demet ve kambiyum, 4-5'li çiçek (fasulye, havuç, elma, çınar).</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>"Mantar bir bitkidir", "mantarın kökü vardır": mantar kloroplastsızdır, duvarı kitin, deposu glikojendir; toprağa giren yapı kök değil misel, rizoit de kök değildir.</li>
    <li>"Gördüğümüz şapka mantarın tamamıdır": şapka üreme yapısıdır; mantarın asıl gövdesi toprak ya da odun içindeki miseldir.</li>
    <li>"Pişirilen ya da halk testinden geçen yabani mantar güvenlidir": köygöçüren zehirleri ısıya dayanıklıdır; gümüş kaşık, soğan, uygulama testleri güvence vermez. Toplanan yabani mantar yenmez.</li>
    <li>Sporla tohumu ve grupların ölçütünü karıştırmak: eğrelti otu damarlıdır ama tohumsuzdur; çam tohumludur ama meyvesizdir; "etli yapı = meyve" değildir (ardıç).</li>
    <li>Monokotil-dikotil özelliklerini ters eşlemek: paralel damar ve saçak kök monokotilde, ağsı damar ve kazık kök dikotilde; tek özelliğe güvenmek de bir hatadır.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Ökaryot âlemlerinin sonuncusuna geçiyoruz: <b>Hafta 6 · Hayvanlar âlemi</b>. Hayvanlar da mantarlar gibi heterotrof ve glikojen depolayan ökaryotlardır; ama hücre duvarları yoktur ve besinlerini çoğunlukla emmek yerine yutup vücut içinde sindirirler. Omurgasızlardan (sünger, solucan, yumuşakça, eklem bacaklı…) omurgalılara (balık, kurbağa, sürüngen, kuş, memeli) uzanan bir sınıflandırma yolculuğu ve Kocaeli faunasından örnekler bizi bekliyor. Bu haftanın sınıflandırma ağacını hatırla: orada da sorular "omurga var mı?" gibi evrimsel yeniliklerle sıralanacak.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Çürüyen bir odunun üzerinde sarı, çok çekirdekli, amip gibi sürünen bir sitoplazma kütlesi (<i>Physarum</i>) bulunuyor. Adı "cıvık mantar" olan bu canlı hangi âlemdedir?',"o":['Protistler; beslenme evresinde hifi ve kitin duvarı yoktur, amip gibi sürünür','Mantarlar; çürüyen odunla beslenen her ökaryot canlı mantar sayılır','Bitkiler; sarı rengini fotosentez yapan klorofil pigmentinden alır','Bakteriler; çekirdeği zarla çevrili olmayan, tek ve dev bir hücredir'],"a":0,"e":'Cıvık mantar protisttir: beslenme evresi çok çekirdekli, duvarsız, amip gibi sürünen bir kütledir (plazmodyum). Gerçek mantarın hifi, miseli ve kitin duvarı vardır. Çürükçül beslenme tek başına âlemi belirlemez; çok çekirdekli bir canlı da prokaryot olamaz.'},
 {"s":'<span class="tag">2 hafta önce</span> Penisilin bir küf mantarından (<i>Penicillium</i>) elde edilir ve bakterinin peptidoglikan duvarının yapımını engeller. Penisilin, onu üreten küfe ve insan hücrelerine neden aynı zararı vermez?',"o":['İkisinde de peptidoglikan yoktur: küfün duvarı kitindir, insan hücresinde duvar bulunmaz','Küf ve insan hücreleri prokaryot olduğu için penisilin onlara etki etmez','Penisilin yalnız virüslerin protein kılıfına etki ettiği için hücrelere dokunmaz','Küfün duvarı da peptidoglikandır ama bakterininkinden çok daha kalındır'],"a":0,"e":'Penisilinin hedefi peptidoglikandır ve bu madde yalnız bakterilerde bulunur. Mantar duvarı kitin, bitki duvarı selülozdur; hayvan hücresinin duvarı yoktur. Küf ve insan ökaryottur; antibiyotikler virüslere etki etmez (H3).'},
 {"s":'<span class="tag">4 hafta önce</span> Bir öğrenci "ekmek nemli ortamda daha çabuk küflenir" hipotezini sınamak istiyor. Aynı ekmekten kesilen dilimleri nem düzeyi farklı kaplara koyup küfün ilk görüldüğü günü kaydedecek. Bu deneyde hangisi sabit tutulması gereken bir değişkendir?',"o":['Ortamın sıcaklığı','Kaplardaki nem düzeyi','Küfün ilk görüldüğü gün','Hipotezin doğrulanıp doğrulanmadığı'],"a":0,"e":'Nem bağımsız değişkendir (bilerek değiştirilir), küfün görüldüğü gün bağımlı değişkendir (ölçülür). Sıcaklık da küf büyümesini etkilediği için tüm kaplarda aynı tutulmalıdır; yoksa farkın nemden mi sıcaklıktan mı geldiği bilinemez. Hipotezin sonucu bir değişken değildir.'}]

QUIZ_L=[
 {"s":'Mantarların hücre duvarının temel yapı maddesi hangisidir?',"o":['Kitin','Selüloz','Peptidoglikan','Hücre duvarı yoktur'],"a":0,"e":'Mantar duvarı kitindir. Selüloz bitkilerde, peptidoglikan bakterilerde bulunur; mantarların duvarı vardır, duvarsız olan hayvan hücresidir.'},
 {"s":'Aşağıdakilerden hangisi iletim demeti (damar) bulunmayan bir bitkidir?',"o":['Kara yosunu','Eğrelti otu','Karaçam','Buğday'],"a":0,"e":'Kara yosunu damarsızdır; su hücreden hücreye taşınır. Eğrelti otu damarlı tohumsuz, karaçam açık tohumlu, buğday kapalı tohumlu (monokotil) bir bitkidir: üçünde de iletim demeti vardır.'},
 {"s":'Açık tohumlu bitkileri kapalı tohumlu bitkilerden ayıran özellik hangisidir?',"o":['Tohumlarının bir meyve içinde değil, açıkta bulunması','Tohum yerine yapraklarının altındaki keselerde spor üretmeleri','İletim demetleri olmadığı için boylarının kısa kalması','Tohumlarında her zaman iki tohum yaprağı (çenek) bulunması'],"a":0,"e":'Açık tohumlularda (çam, köknar) tohum kozalak pulu üzerinde açıktadır; meyve ve çiçek yoktur. Yaprak altında spor üretmek eğreltiye, iletim demeti yokluğu kara yosununa özgüdür; çenek sayısı kapalı tohumluları kendi içinde ayırır.'},
 {"s":'Hangisi monokotil bir bitkinin özelliğidir?',"o":['Paralel damarlı yapraklar','Kalın bir ana kökten oluşan kazık kök','Gövdede halka şeklinde dizili iletim demetleri','Dörderli ya da beşerli çiçek kısımları'],"a":0,"e":'Monokotillerde yaprak damarları paraleldir (buğday, mısır, pırasa). Kazık kök, halka şeklinde iletim demetleri ve 4-5\'li çiçek dikotil özellikleridir.'},
 {"tag":'bağlam',"s":'Sonbaharda Kartepe\'deki bir kayın ormanında yere düşen yapraklar birkaç yıl içinde kayboluyor. Yaprak çöpü kaldırıldığında altında beyaz, ince iplik ağları görülüyor. Bu ağların sahibi canlıların ekosistemdeki rolü ve beslenme biçimi hangi seçenekte doğru verilmiştir?',"o":['Ayrıştırıcı; enzim salgılayıp parçaladıkları besini emerler','Üretici; yaprak çöpünün altında ışık az olduğu için kemosentez yaparlar','Ayrıştırıcı; yaprak parçalarını yutarak hücre içindeki besin kofullarında sindirirler','Ağaçların kökleridir; topraktan su ve mineral emip yapraklara taşırlar'],"a":0,"e":'Beyaz iplikler mantar hifleridir (misel). Mantarlar sindirim enzimlerini dışarı salgılar, parçalanan küçük molekülleri emer; ölü maddeyi parçalayıp mineralleri toprağa döndürdükleri için ayrıştırıcıdır. Yutarak sindirim (besin kofulu) protist ve hayvanlara özgüdür; kök değil hiftir.'},
 {"s":'Şapkalı bir mantarın toprak üstünde gördüğümüz kısmı için hangisi doğrudur?',"o":['Spor üreten üreme yapısıdır; mantarın asıl gövdesi topraktaki miseldir','Fotosentez yapan yaprak ve gövdedir; asıl besin üretimi şapkada gerçekleşir','Mantarın tamamıdır; toprağa yalnızca kısa rizoitlerle tutunur ve onlarla su alır','Tohum üreten bir çiçektir; tohumlar şapkanın altındaki lamellerde olgunlaşır'],"a":0,"e":'Şapka sıkı örülmüş hiflerden oluşan, sporları lamellerde üreten üreme yapısıdır. Mantar fotosentez yapmaz, tohum ve çiçek oluşturmaz; asıl gövde topraktaki miseldir. Rizoit damarsız bitkilere ait bir terimdir.'},
 {"tag":'bağlam',"s":'Ev yapımı ekmek hamuru mayalandıktan hemen sonra bir gece buzdolabında (≈ 4 °C) bekletiliyor; sabah hamurun çok az kabardığı görülüyor. Hamur mutfakta ılık bir yere alınınca birkaç saatte kabarıyor. En uygun açıklama hangisidir?',"o":['Soğuk, maya enzimlerini yavaşlatmış ama mayayı öldürmemiş; ısınınca fermantasyon hızlanmıştır','Soğuk mayayı öldürmüş; hamuru mutfakta havadan gelen yeni maya hücreleri kabartmıştır','Maya ışıkla fotosentez yaptığı için karanlık buzdolabında gaz üretememiştir',"Soğukta şeker tükenmiş; ılık ortamda maya havadaki CO₂'yi hamura doldurarak onu kabartmıştır"],"a":0,"e":"Hamuru kabartan, mayanın fermantasyonla ürettiği CO₂'dir. Düşük sıcaklıkta enzim tepkimeleri yavaşlar; maya canlı kalır ama çok az gaz üretir. Isınınca enzimler yeniden hızlanır. Mayayı yüksek sıcaklık (≈ 60 °C ve üstü) öldürür, soğuk öldürmez. Havadan birkaç saatte hamuru kabartacak kadar maya gelmez; maya fotosentez yapmaz; CO₂'yi havadan almaz, kendisi üretir."},
 {"s":'Eğrelti otlarının kara yosunlarından çok daha uzun boylu olabilmesini sağlayan temel özellik hangisidir?',"o":['İletim demetlerinin (ksilem ve floem) bulunması','Tohum oluşturup kuru toprakta çimlenebilmeleri','Döllenme için suya hiç ihtiyaç duymamaları ve rüzgarla tozlaşmaları','Hücre duvarlarının kitinden yapılmış, sert ve dayanıklı olması'],"a":0,"e":'İletim demetleri suyu ve besini uzun mesafeye taşır, odunlaşmış doku bitkiyi dik tutar. Eğreltiler tohum yapmaz, döllenme için yine suya muhtaçtır; bitki duvarı kitin değil selülozdur.'},
 {"tag":'bağlam',"s":'Sonbahar yağmurlarından sonra ormanda yürüyen bir aile beyazımsı şapkalı mantarlar topluyor. Biri "İyice pişirirsek zehri kalmaz" diyor, diğeri "Telefon uygulaması yenebilir dedi" diye ekliyor. Bilimsel olarak en doğru tutum hangisidir?',"o":['Yenmez; zehirli türler görünüşle ya da testlerle güvenle ayırt edilemez','Pişirmek mantar zehirlerinin tamamını bozduğu için iyice pişirilerek yenebilir','Uygulama ve gümüş kaşık testinin ikisi de olumluysa güvenle yenebilir','Böceklerin ya da hayvanların kemirdiği mantarlar zararsız olduğundan onlar seçilip yenebilir'],"a":0,"e":'Toplanan yabani mantar yenmez. Köygöçüren gibi ölümcül türlerin zehirleri ısıya dayanıklıdır; gümüş kaşık, uygulama ya da "hayvan yemiş" testleri güvence vermez. Belirtiler saatlerce gecikebilir; şüphede 112 ya da 114 aranır.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Bir serada aynı türden çam fideleri dört gruba ayrılıyor. Yarısının köklerine mikoriza mantarı aşılanıyor. Fideler fosforca fakir ve fosforca zengin iki toprakta 8 hafta yetiştiriliyor; diğer koşullar aynı. Ortalama kuru kütleler (g): fakir toprak: mikorizasız 4, mikorizalı 12 · zengin toprak: mikorizasız 14, mikorizalı 13.<br>Bu verilerle en iyi desteklenen yargı hangisidir?',"o":['Mikorizanın yararı fosforca fakir toprakta belirgin, zengin toprakta önemsizdir','Mikoriza her koşulda fidelerin kütlesini yaklaşık üç katına çıkarır','Mikorizalı fideler topraktaki fosfora hiç ihtiyaç duymadan büyüyebilir','Zengin toprakta mikorizalı fidelerin biraz daha az büyümesi mantarın her durumda parazit olduğunu kanıtlar'],"a":0,"e":'Fakir toprakta 12 / 4 = 3 kat fark var; zengin toprakta 13 ile 14 g neredeyse aynı. Üç katlık etki yalnız fakir toprakta görülür. Mikorizanın işi fosfatı toplamaktır; fosfora ihtiyaç ortadan kalkmaz. Bitkinin mantara verdiği şeker, kazanç küçük olduğunda küçük bir kayba yol açabilir; bu, ilişkinin her durumda parazitlik olduğunu kanıtlamaz.'},
 {"s":'Mantarların bitkilerden çok hayvanlara benzediğini gösteren özellik çifti hangisidir?',"o":['Heterotrof olmaları ve karbonhidratı glikojen olarak depolamaları','Hücre duvarı taşımaları ve bir yere bağlı, hareketsiz yaşamaları','Sporla çoğalmaları ve bazı türlerinin nemli topraklarda yaşaması','Ökaryot olmaları ve hücrelerinde zarla çevrili organeller bulunması'],"a":0,"e":'Heterotrof beslenme ve glikojen depolama hayvan hücreleriyle ortaktır. Duvar taşımak ve hareketsizlik bitkilere benzerliktir; sporla çoğalma bitkilerde de vardır; ökaryotluk ve zarlı organeller bütün ökaryotlarda ortak olduğu için ayırt edici değildir.'},
 {"s":'Tohumlu bitkilerin kurak karasal ortamlarda tohumsuz bitkilerden daha başarılı olmasının en önemli nedeni hangisidir?',"o":['Döllenmenin dışarıdaki suya bağlı olmaması ve tohumun embriyoyu koruması','Fotosentezi bitkiler arasında yalnız tohumlu bitkilerin yapabilmesi','Tohumlu bitkilerin yaprak ve gövdelerinden hiç su kaybetmemesi','Sporların tohumlardan daha ağır olduğu için rüzgarla hiç taşınamaması'],"a":0,"e":'Polen erkek gameti suya ihtiyaç duymadan taşır; tohum embriyoyu besin deposu ve kabukla korur, uygun koşulu bekleyebilir. Bütün bitkiler fotosentez yapar; tohumlu bitkiler de su kaybeder (stoma, terleme); sporlar tohumlardan çok daha hafiftir ve rüzgarla kolayca taşınır.'},
 {"open":True,"s":'Mantarları bitkilerden ayıran en az üç özelliği yaz. Mantarların bir orman ekosistemindeki ayrıştırıcı rolünü madde döngüsü açısından açıkla.',"ans":'Farklar: hücre duvarı kitin (bitkide selüloz); kloroplast ve klorofil yok, heterotrof (bitki ototrof); besini dışarıda sindirip emer; depo karbonhidratı glikojen (bitkide nişasta); vücut hif ve misel (bitkide kök-gövde-yaprak); sporla ya da tomurcuklanmayla çoğalır. Ayrıştırıcı rol: çürükçül mantarlar ölü yaprak ve odundaki selüloz ve lignini enzimleriyle parçalar; karbonu CO₂ olarak havaya, azot, fosfor gibi mineralleri toprağa geri verir; bu mineraller yeniden bitkilerce (mikoriza yardımıyla da) kullanılır. Ayrıştırıcılar olmasa ölü madde birikir, mineraller kilitli kalır.',"e":'Üç doğru fark + ölü maddenin parçalanıp mineral ve CO₂\'nin döngüye geri verildiğinin açıklanması beklenir.'},
 {"open":True,"s":'Bir bitkinin monokotil mi dikotil mi olduğunu anlamak için yapabileceğin üç gözlemi ve her gözlemde beklenen sonucu yaz. Mısır ve fasulye örneklerini kullan.',"ans":'(1) Tohum: suda bekletip açılır; fasulye iki parçaya ayrılır (2 çenek, dikotil), mısır tanesi tek parçadır (1 çenek, monokotil). (2) Yaprak damarı: mısırda paralel, fasulyede ağsı. (3) Kök: mısırda saçak kök, fasulyede kazık kök. Diğer kabul edilebilir gözlemler: gövde enine kesitinde iletim demetlerinin dağınık (mısır) ya da halka şeklinde (fasulye) dizilişi; çiçek kısımlarının 3\'ün katı (monokotil) ya da 4-5 ve katları (dikotil) olması. Tek özellik yerine birkaç özelliğe birlikte bakmak gerekir.',"e":'Üç farklı organdan gözlem, her biri için mısır ve fasulyede beklenen sonuç doğru eşlenmeli.'}]

# ---- Test yapısı kontrolleri ----
_mc=[q for q in QUIZ_L if not q.get('open')]
assert len(QUIZ_L)==14 and len(_mc)==12 and len(QUIZ_L)-len(_mc)==2
assert all(q['a']==0 for q in _mc) and all(len(q['o'])==4 and len(set(q['o']))==4 for q in _mc)
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
import re as _re
_plain=lambda h:_re.sub('<[^>]+>','',h)
_longest=[i for i,q in enumerate(_mc) if len(_plain(q['o'][0]))>=max(len(_plain(o)) for o in q['o'][1:])]
assert len(_longest)<=4, ('doğru seçenek en uzun', _longest)
assert len(MINI_L)==3 and all(m['a']==0 for m in MINI_L)
# H6 (hayvanlar âlemi) içeriği teste girmesin
for q in QUIZ_L:
    for w in ['omurga','memeli','sürüngen','kurbağa','eklem bacak','sölenter','sünger']:
        assert w not in (q['s']+' '.join(q.get('o',[]))+q.get('ans','')).lower(), w
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- Mantar yaşam döngüsü --- */
const MY=[
 {n:'Spor',p:'n',x:330,y:45,e:'Lamellerden saçılan mikroskobik, tek hücreli <b>spor</b> rüzgarla uzaklara taşınır. Kuru ortamda uzun süre çimlenmeden bekleyebilir: hem yayılma hem dayanma yapısıdır.',k:null},
 {n:'Çimlenme',p:'n',x:385,y:140,e:'Uygun <b>nem</b> ve sıcaklık bulan spor çimlenir ve ilk <b>hif</b> ipliğini uzatır. Hif yalnız ucundan uzar ve dallanır.',k:'germ'},
 {n:'Misel',p:'n',x:300,y:235,e:'Dallanan hifler toprakta ya da çürüyen odunda bir ağ oluşturur: <b>misel</b>. Hif uçları sindirim enzimlerini dışarı salgılar, parçalanan küçük molekülleri emer.',k:'grow'},
 {n:'Kaynaşma',p:'n+n',x:125,y:235,e:'Uyumlu iki miselin hifleri kaynaşır (eşeyli üremenin başlangıcı). Bu misel toprak altında yıllarca büyüyebilir; mantar "görünmez" ama oradadır.',k:'grow'},
 {n:'Şapka',p:'n+n',x:40,y:140,e:'Serin ve çok nemli bir dönemde misel, sıkıca örülmüş hiflerden toprak üstüne <b>şapkalı üreme yapısını</b> çıkarır. Gördüğümüz "mantar" budur; asıl canlı topraktaki miseldir.',k:'cap'},
 {n:'Lamel ve sporlar',p:'2n → n',x:120,y:45,e:'Şapkanın altındaki ince yaprakçıklar (<b>lameller</b>) üzerinde yeni <b>sporlar</b> oluşur ve dökülür. Tek bir şapka milyarlarca spor saçabilir → 1. adıma dön.',k:null}];
let MYi=0;
function myCond(){const H=+$('#myH').value,T=+$('#myT').value;return {H,T,germ:H>=70&&T>=5&&T<=35,grow:H>=50&&T>=5&&T<=35,cap:H>=80&&T>=8&&T<=22};}
function arrowAB(svg,a,b,col,dash,r){const dx=b.x-a.x,dy=b.y-a.y,L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L;const x1=a.x+ux*r,y1=a.y+uy*r,x2=b.x-ux*(r+2),y2=b.y-uy*(r+2);
  svg.appendChild(el('line',{x1,y1,x2,y2,stroke:col,'stroke-width':2,'stroke-dasharray':dash?'5 4':'none'}));
  svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(x2-9*ux+5*uy)+' '+(y2-9*uy-5*ux)+' L'+(x2-9*ux-5*uy)+' '+(y2-9*uy+5*ux)+' Z',fill:col}));}
function drawMY(){const c=myCond();$('#myHo').value=c.H;$('#myTo').value=c.T;const fl=$('#myFl').checked;
  const svg=$('#mySvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),bad=css('--bad');
  svg.appendChild(el('rect',{x:0,y:180,width:420,height:90,fill:'#b98a5a',opacity:.25}));
  svg.appendChild(el('line',{x1:0,y1:180,x2:420,y2:180,stroke:'#8a6238','stroke-width':2}));
  svg.appendChild(el('text',{x:414,y:196,'text-anchor':'end','font-size':'11',fill:ink2},'toprak altı'));
  const nh=c.grow?9:(c.germ?3:0),L=c.grow?72:30;
  for(let i=0;i<nh;i++){const a=Math.PI*(0.14+0.72*i/Math.max(1,nh-1)),x2=210+L*Math.cos(a),y2=182+L*Math.sin(a)*0.8;
    svg.appendChild(el('path',{d:'M210 182 Q'+(210+L*0.5*Math.cos(a)+6)+' '+(182+L*0.45*Math.sin(a))+' '+x2+' '+y2,fill:'none',stroke:ink2,'stroke-width':1.3,opacity:.8}));
    if(c.grow){const mx=(210+x2)/2,my=(182+y2)/2;svg.appendChild(el('line',{x1:mx,y1:my,x2:mx+14*Math.cos(a+0.7),y2:my+14*Math.sin(a+0.7),stroke:ink2,'stroke-width':1,opacity:.7}));}}
  if(c.grow)svg.appendChild(el('text',{x:210,y:262,'text-anchor':'middle','font-size':'11',fill:ink2},'misel (hif ağı)'));
  if(c.cap&&c.grow){svg.appendChild(el('rect',{x:203,y:132,width:14,height:48,rx:4,fill:'#efe6d6',stroke:ink2}));
    svg.appendChild(el('path',{d:'M168 136 Q210 84 252 136 Z',fill:'#c98b5a',stroke:'#8a5a30','stroke-width':1.5}));
    for(let i=0;i<7;i++)svg.appendChild(el('line',{x1:176+i*10.5,y1:136,x2:180+i*9,y2:142,stroke:'#8a5a30','stroke-width':1}));
    if(MYi===5||MYi===0)for(let i=0;i<10;i++)svg.appendChild(el('circle',{cx:175+((i*29)%80),cy:150+((i*17)%26),r:1.8,fill:'#8a5a30'}));}
  else if(c.grow)svg.appendChild(el('ellipse',{cx:210,cy:176,rx:6,ry:4,fill:'#efe6d6',stroke:ink2}));
  for(let i=0;i<MY.length;i++){const a=MY[i],b=MY[(i+1)%MY.length];const blk=!!(b.k&&!c[b.k]);arrowAB(svg,a,b,blk?bad:ink2,blk,17);
    if(blk)svg.appendChild(el('text',{x:(a.x+b.x)/2,y:(a.y+b.y)/2+6,'text-anchor':'middle','font-size':'18','font-weight':'700',fill:bad},'✕'));}
  MY.forEach((s,i)=>{const cur=i===MYi;const g=el('g',{});g.style.cursor='pointer';g.onclick=()=>{MYi=i;drawMY();};
    g.appendChild(el('circle',{cx:s.x,cy:s.y,r:cur?17:14,fill:cur?nv:css('--paper'),stroke:nv,'stroke-width':2.5}));
    g.appendChild(el('text',{x:s.x,y:s.y+5,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:cur?'#fff':ink},String(i+1)));
    const ty=s.y<100?s.y-22:s.y+31;g.appendChild(el('text',{x:s.x,y:ty,'text-anchor':'middle','font-size':'11',fill:ink},s.n+(fl?' ('+s.p+')':'')));svg.appendChild(g);});
  const s=MY[MYi],ck=b=>b?'✔':'✕';let msg;
  if(c.T<5||c.T>35)msg='Sıcaklık uygun değil (bu modelde 5-35 °C): çimlenme ve büyüme durur; spor ve misel bekler.';
  else if(c.H<50)msg='Kuru: sporlar çimlenmez, misel büyümez. Spor dayanma yapısı olarak bekler.';
  else if(c.H<70)msg='Var olan misel büyüyebilir ama yeni sporlar çimlenmez: nem yetersiz.';
  else if(!c.cap)msg='Misel toprak altında büyüyor ama şapka çıkmıyor: mantar görünmüyor, oysa canlı orada.'+(c.H>=80?' (Şapka için serin hava gerek: bu modelde 8-22 °C.)':' (Şapka için nem en az %80 olmalı.)');
  else msg='Serin ve çok nemli: şapkalar çıkıyor. Sonbahar yağmurlarından sonraki "mantar mevsimi" budur.';
  $('#myOut').innerHTML='<b>'+(MYi+1)+' · '+s.n+'</b>'+(fl?' <span style="color:var(--ink2)">[çekirdek: '+s.p+']</span>':'')+': '+s.e+'<br><span style="color:var(--ink2)">Nem %'+c.H+', '+c.T+' °C → çimlenme '+ck(c.germ)+' · misel büyümesi '+ck(c.grow)+' · şapka '+ck(c.cap)+'.</span> '+msg;}
['#myH','#myT'].forEach(s=>$(s).addEventListener('input',drawMY));$('#myFl').addEventListener('change',drawMY);
$('#myNext').onclick=()=>{MYi=(MYi+1)%MY.length;drawMY();};$('#myPrev').onclick=()=>{MYi=(MYi+MY.length-1)%MY.length;drawMY();};
/* --- Maya balonu deneyi --- */
function mbRate(T){return (T<=4||T>=55)?0:Math.exp(-Math.pow((T-35)/12,2));}
function mbVol(T,s,t,y){return y?600*mbRate(T)*(s/(s+4))*t/60:0;}
let MB={dead:false};
function drawMB(){const T=+$('#mbT').value,s=+$('#mbS').value,t=+$('#mbD').value,y=$('#mbY').checked;$('#mbTo').value=T;$('#mbSo').value=s;$('#mbDo').value=t;
  if(y&&T>=55&&t>0)MB.dead=true;const dead=y&&MB.dead,vol=(tt)=>dead?0:mbVol(tt,s,t,y);
  const V=vol(T);const svg=$('#mbSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),bad=css('--bad');
  svg.appendChild(el('path',{d:'M60 110 L60 125 Q30 135 30 155 L30 190 Q30 197 37 197 L103 197 Q110 197 110 190 L110 155 Q110 135 80 125 L80 110 Z',fill:css('--sky'),stroke:ink2,'stroke-width':2}));
  svg.appendChild(el('rect',{x:32,y:160,width:76,height:35,fill:'#f1dfb6',opacity:.9}));
  if(y)for(let i=0;i<14;i++)svg.appendChild(el('circle',{cx:38+((i*23)%66),cy:191-((i*11)%28),r:1.6,fill:(T>=55||dead)?'#9a8a70':'#b8862f'}));
  const nb=Math.min(12,Math.round(V/30));for(let i=0;i<nb;i++)svg.appendChild(el('circle',{cx:40+((i*19)%62),cy:150-((i*13)%22),r:2.5,fill:'none',stroke:ink2}));
  const r=V<1?0:Math.max(10,10*Math.cbrt(V/8));
  if(r)svg.appendChild(el('ellipse',{cx:70,cy:110-r*0.95,rx:r,ry:r*1.05,fill:'#e8735f',opacity:.85,stroke:bad}));
  else svg.appendChild(el('path',{d:'M58 110 Q70 97 82 110 Z',fill:'#e8735f',opacity:.85}));
  svg.appendChild(el('text',{x:70,y:211,'text-anchor':'middle','font-size':'11',fill:ink2},y?'maya + şeker + su':'kontrol: maya yok'));
  const ox=165,oy=180,w=235,h=150,Vmax=550,X=tt=>ox+tt/80*w,Y=v=>oy-v/Vmax*h;
  svg.appendChild(el('rect',{x:X(55),y:oy-h,width:X(80)-X(55),height:h,fill:bad,opacity:.12}));
  svg.appendChild(el('text',{x:X(67.5),y:oy-h+14,'text-anchor':'middle','font-size':'11',fill:bad},'maya ölür'));
  svg.appendChild(el('line',{x1:ox,y1:oy,x2:ox+w,y2:oy,stroke:ink}));svg.appendChild(el('line',{x1:ox,y1:oy,x2:ox,y2:oy-h,stroke:ink}));
  [0,20,40,60,80].forEach(tt=>svg.appendChild(el('text',{x:X(tt),y:oy+14,'text-anchor':'middle','font-size':'10',fill:ink2},tt+'')));
  svg.appendChild(el('text',{x:ox+w,y:oy+27,'text-anchor':'end','font-size':'10',fill:ink2},'su sıcaklığı (°C)'));
  [0,250,500].forEach(v=>svg.appendChild(el('text',{x:ox-3,y:Y(v)+4,'text-anchor':'end','font-size':'10',fill:ink2},v+'')));
  svg.appendChild(el('text',{x:ox+4,y:oy-h-4,'font-size':'10',fill:ink2},'CO₂ (mL)'));
  let d='';for(let tt=0;tt<=80;tt++)d+=(tt?' L':'M')+X(tt)+' '+Y(vol(tt));svg.appendChild(el('path',{d,fill:'none',stroke:nv,'stroke-width':2.5}));
  svg.appendChild(el('circle',{cx:X(T),cy:Y(V),r:5,fill:bad}));
  let m;if(!y)m='Kontrol şişesi: maya yok, gaz da yok. Gazın kaynağının canlı maya olduğunu gösterir.';
  else if(T>=55)m='Maya hücreleri öldü: enzim proteinleri bozuldu. Şişeyi soğutsan da gaz çıkmaz.';
  else if(dead)m='Bu şişedeki maya daha önce 55 °C üstünde öldü. Su soğudu ama ölü hücreler yeniden çalışmaz: eğri ve balon sıfırda kalır. Taze maya için "↺ Yeni şişe".';
  else if(T<=4)m='Maya canlı ama metabolizması neredeyse durdu (buzdolabı sıcaklığı). Isınınca yeniden çalışır.';
  else if(s===0)m='Şeker yok: maya parçalayacak besin bulamıyor, gaz çıkmıyor.';
  else if(t===0)m='Süre sıfır: henüz gaz birikmedi.';
  else if(Math.abs(T-35)<=5)m='Optimuma yakın: maya enzimleri en hızlı bu aralıkta çalışır.';
  else m=T<35?'Soğukta enzim tepkimeleri yavaş: gaz az.':'Sıcaklık optimumu geçti: enzimler bozulmaya başlıyor, gaz azalıyor.';
  $('#mbOut').innerHTML='<b>Yaklaşık '+Math.round(V)+' mL CO₂</b> ('+t+' dakikada, '+s+' g şeker, '+T+' °C). '+m+'<br><span style="color:var(--ink2)">Fermantasyon: C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂ (glikoz → etil alkol + karbondioksit).</span>';}
['#mbT','#mbS','#mbD'].forEach(s=>$(s).addEventListener('input',drawMB));$('#mbY').addEventListener('change',()=>{if($('#mbY').checked)MB.dead=false;drawMB();});
$('#mbNew').addEventListener('click',()=>{MB.dead=false;$('#mbT').value=35;$('#mbS').value=10;$('#mbD').value=30;$('#mbY').checked=true;drawMB();});
/* --- Mikoriza ortaklığı --- */
function mkModel(P,W,M){const up=1-Math.exp(-3*P/100*(M?5:1)),uw=1-Math.exp(-3*W/100*(M?1.5:1));return {up,uw,g:Math.min(up,uw)*(M?0.88:1)};}
function drawMK(){const P=+$('#mkP').value,W=+$('#mkW').value,M=$('#mkM').checked;$('#mkPo').value=P;$('#mkWo').value=W;
  const r=mkModel(P,W,M),r0=mkModel(P,W,!M);const svg=$('#mkSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok');
  svg.appendChild(el('rect',{x:0,y:110,width:240,height:110,fill:'#b98a5a',opacity:.12+W/100*0.25}));
  svg.appendChild(el('line',{x1:0,y1:110,x2:240,y2:110,stroke:'#8a6238','stroke-width':2}));
  const cx=120,cy=140,rr=M?[108,78]:[36,28];
  const inZ=(x,y)=>Math.pow((x-cx)/rr[0],2)+Math.pow((y-cy)/rr[1],2)<=1;
  const nP=Math.round(P/100*44);for(let i=0;i<nP;i++){const x=8+((i*53)%224),y=116+((i*37)%98);svg.appendChild(el('circle',{cx:x,cy:y,r:2.6,fill:inZ(x,y)?gd:ink2,opacity:inZ(x,y)?1:.35}));}
  svg.appendChild(el('ellipse',{cx,cy,rx:rr[0],ry:rr[1],fill:'none',stroke:M?gd:nv,'stroke-width':1.5,'stroke-dasharray':'5 4'}));
  for(let i=0;i<5;i++){const a=Math.PI*(0.2+0.15*i);svg.appendChild(el('path',{d:'M120 110 Q'+(120+18*Math.cos(a))+' '+(130)+' '+(120+34*Math.cos(a))+' '+(110+34*Math.sin(a)),fill:'none',stroke:'#7a5a3a','stroke-width':2.2}));}
  if(M)for(let i=0;i<14;i++){const a=Math.PI*(0.05+0.9*i/13),x1=120+30*Math.cos(a),y1=112+26*Math.sin(a),x2=120+100*Math.cos(a),y2=118+70*Math.sin(a);
    svg.appendChild(el('path',{d:'M'+x1+' '+y1+' Q'+((x1+x2)/2+8)+' '+((y1+y2)/2-6)+' '+x2+' '+y2,fill:'none',stroke:gd,'stroke-width':1,opacity:.9}));}
  const hgt=15+80*r.g;svg.appendChild(el('line',{x1:120,y1:110,x2:120,y2:110-hgt,stroke:ok,'stroke-width':4}));
  const nl=Math.max(1,Math.round(r.g*5));for(let i=0;i<nl;i++){const yy=110-hgt*(0.3+0.65*i/Math.max(1,nl-1)),sd=i%2?1:-1;svg.appendChild(el('ellipse',{cx:120+sd*13,cy:yy,rx:12,ry:5,fill:ok,opacity:.85,transform:'rotate('+(sd*-25)+' '+(120+sd*13)+' '+yy+')'}));}
  if(M){svg.appendChild(el('text',{x:150,y:104,'font-size':'11',fill:ink},'şeker ↓'));svg.appendChild(el('text',{x:8,y:104,'font-size':'11',fill:ink},'fosfat, su ↑'));}
  const bx=258,bw=150,rows=[['Fosfat alımı',r.up,gd],['Su alımı',r.uw,nv],['Bitki büyümesi',r.g,ok],['Mikoriza '+(M?'olmasaydı':'olsaydı'),r0.g,ink2]];
  rows.forEach((q,i)=>{const yy=24+i*46;svg.appendChild(el('text',{x:bx,y:yy,'font-size':'12',fill:ink},q[0]+': '+Math.round(q[1]*100)));
    svg.appendChild(el('rect',{x:bx,y:yy+6,width:bw,height:14,rx:4,fill:css('--line')}));svg.appendChild(el('rect',{x:bx,y:yy+6,width:bw*q[1],height:14,rx:4,fill:q[2]}));});
  let m=(r.up<r.uw?'Sınırlayan etken: <b>fosfat</b>. ':'Sınırlayan etken: <b>su</b>. ');
  if(M&&r.g>r0.g+0.05)m+='Ortaklık bitkiye kazandırıyor: ince hifler köklerin ulaşamadığı toprak hacmindeki fosfatı ve suyu topluyor.';
  else if(M&&r.g<r0.g)m+='Toprak zaten zengin: bitkinin mantara verdiği şeker (fotosentez ürününün yaklaşık %10-20\'si) kazancı aşıyor. Doğada bitkiler böyle topraklarda ortaklığı azaltabilir.';
  else if(M)m+='Ortaklığın kazancı ile bedeli birbirine yakın.';
  else m+=(r0.g>r.g+0.05?'Ortak yok: bitki yalnız kök çevresindeki fosfatı alabiliyor; mikoriza burada büyük fark yaratırdı.':'Ortak yok: bu koşulda kökler yetiyor.');
  $('#mkOut').innerHTML='<b>Bitki büyümesi (göreli): '+Math.round(r.g*100)+' / 100</b> · mikoriza '+(M?'olmasaydı':'olsaydı')+': '+Math.round(r0.g*100)+'. '+m;}
['#mkP','#mkW'].forEach(s=>$(s).addEventListener('input',drawMK));$('#mkM').addEventListener('change',drawMK);
/* --- Bitki sınıflandırma ağacı --- */
const BAQ=[{q:'İletim demeti (damar) var mı?',k:'v'},{q:'Tohum oluşturur mu?',k:'s'},{q:'Tohumu meyve içinde mi (çiçekli bitki mi)?',k:'m'},{q:'Tohumunda kaç tohum yaprağı (çenek) var?',k:'c'}];
const BAL=['Damarsız bitkiler','Damarlı tohumsuz bitkiler','Açık tohumlular','Kapalı tohumlu · monokotil','Kapalı tohumlu · dikotil'];
const BAP=[
 {n:'Kara yosunu',d:'Nemli taş ve ağaç kabuklarında 2-5 cm\'lik yeşil halı. İletim demeti yok; rizoitlerle tutunuyor. Sapın ucundaki kapsülde spor üretiyor; tohumu yok.',v:0,s:0,m:0,c:0,x:'Su hücreden hücreye taşındığı için boyu kısa kalır; döllenme için su gerekir.'},
 {n:'Ciğer otu',d:'Nemli dere kenarında toprağa yapışık, yassı, dilimli yeşil şerit. İletim demeti ve gerçek kökü yok; sporla çoğalıyor.',v:0,s:0,m:0,c:0,x:'Kara yosunu gibi damarsızdır ve nemli ortama bağımlıdır.'},
 {n:'Eğrelti otu',d:'Orman zemininde 1 m\'ye uzanan yapraklar. Gerçek kök, gövde, yaprak ve iletim demeti var. Yaprak altında kahverengi spor keseleri (sorus); çiçek ve tohum yok.',v:1,s:0,m:0,c:0,x:'İletim demetleri boyunu uzatır; ama sporla çoğalır, döllenme için yine suya ihtiyaç duyar.'},
 {n:'Atkuyruğu',d:'Dere kenarında boğumlu, içi boş, sert gövde; iletim demeti var. Gövde ucundaki başakta spor üretiyor; çiçek ve tohum yok.',v:1,s:0,m:0,c:0,x:'Eğrelti gibi damarlı tohumsuzdur. Atalarının dev ormanları taş kömürü yataklarına kaynaklık etti.'},
 {n:'Karaçam',d:'İğne yapraklar ikişerli demetler hâlinde; iletim demeti var. Tohumlar odunsu kozalak pullarının üzerinde, açıkta; çiçek ve meyve yok.',v:1,s:1,m:0,c:0,x:'Tohum var ama meyve yok: tohum açıkta. Polen rüzgarla taşınır.'},
 {n:'Ardıç',d:'Pul ya da iğne yapraklı, her dem yeşil bir ağaççık; iletim demeti var, tohum oluşturuyor. Mavi-mor, etli "ardıç meyvesi" pulları etlenip kaynaşmış bir kozalak; yumurtalıktan gelişen gerçek bir meyve yok.',v:1,s:1,m:0,c:0,x:'Tuzak: etli görünen yapı meyve değil, kozalaktır. Meyve, kapalı tohumlularda çiçeğin yumurtalığından gelişir.'},
 {n:'Mısır',d:'Tarlada 2 m\'ye uzanan, iletim demetli bir bitki; püskül ve koçanda çiçekleri var; taneler (her biri bir meyve) koçanda dizili. Tane ikiye ayrılmıyor; yaprak damarları paralel.',v:1,s:1,m:1,c:1,x:'Tek çenek, paralel damar, saçak kök: tipik bir monokotil (tahıl).'},
 {n:'Lale',d:'Soğanlı, çiçekli bir bitki; tohumları kapsül meyve içinde. Çiçek parçaları 6 (3\'ün katı), yaprak damarları paralel, kökleri saçak.',v:1,s:1,m:1,c:1,x:'Çiçek parçalarının 3\'ün katı olması monokotil ipucudur.'},
 {n:'Fasulye',d:'Çiçekli bir bitki; tohumları bakla (meyve) içinde. Islatılan tohum kolayca iki parçaya ayrılıyor. Yapraklar ağsı damarlı, kök kazık.',v:1,s:1,m:1,c:2,x:'İki çenek, ağsı damar, kazık kök: tipik bir dikotil (baklagil).'},
 {n:'Çınar',d:'Gövdesi her yıl halka ekleyerek kalınlaşan, geniş ve ağsı damarlı yapraklı bir ağaç; çiçekli, top şeklindeki meyvesinde tohumlar var; tohumda iki çenek.',v:1,s:1,m:1,c:2,x:'Kambiyumla kalınlaşma ve yıllık halka dikotil ağaçların özelliğidir.'}];
let BA={i:0,qi:0,err:0,score:0,fb:'',done:false};
function baLeaf(p){return !p.v?0:!p.s?1:!p.m?2:(p.c===1?3:4);}
function baTxt(k,v){return k==='c'?v+' çenek':(v?'Evet':'Hayır');}
function baAns(val){const p=BAP[BA.i],q=BAQ[BA.qi],cor=p[q.k];const ok=val===cor;if(!ok)BA.err++;
  BA.fb+=(ok?'✔ ':'✘ ')+q.q+' → <b>'+baTxt(q.k,cor)+'</b>'+(ok?'':' (senin cevabın: '+baTxt(q.k,val)+')')+'<br>';
  const nq=[1,2,3,4,4][baLeaf(p)];BA.qi++;if(BA.qi>=nq){BA.done=true;if(!BA.err)BA.score++;}drawBA();}
function drawBA(){const box=$('#baCard');const svg=$('#baSvg');svg.innerHTML='';
  if(BA.i>=BAP.length){box.innerHTML='<div class="readout">Bitti · hatasız sınıflandırılan: '+BA.score+' / '+BAP.length+'</div>';baTree(svg,[],null);return;}
  const p=BAP[BA.i],L=baLeaf(p);
  let h='<div class="readout">'+(BA.i+1)+' / '+BAP.length+' · Puan '+BA.score+'</div><div class="q"><div class="stem">'+p.n+': <span style="font-weight:400">'+p.d+'</span></div>';
  if(!BA.done){const q=BAQ[BA.qi];h+='<div><b>Soru:</b> '+q.q+'</div><div class="ctrl">'+(q.k==='c'?'<button class="btn" data-v="1">1 çenek</button><button class="btn alt" data-v="2">2 çenek</button>':'<button class="btn" data-v="1">Evet</button><button class="btn alt" data-v="0">Hayır</button>')+'</div>';}
  h+='<div style="font-size:15px">'+BA.fb+'</div>';
  if(BA.done)h+='<div style="font-size:15px"><b>Sonuç: '+BAL[L]+'.</b> '+p.x+' '+(BA.err?'<span style="color:var(--bad)">('+BA.err+' hata)</span>':'<span style="color:var(--ok)">Hatasız: +1</span>')+'</div><div class="ctrl"><button class="btn" id="baNext">Sonraki bitki →</button></div>';
  box.innerHTML=h+'</div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>baAns(+b.dataset.v));
  if(BA.done)$('#baNext').onclick=()=>{BA.i++;BA.qi=0;BA.err=0;BA.fb='';BA.done=false;drawBA();};
  const path=['q0'];const vals=[p.v,p.s,p.m];for(let k=0;k<Math.min(BA.qi,3);k++){if(!vals[k]){path.push('L'+k);break;}path.push('q'+(k+1));}
  if(BA.done&&L>=3){path.push('L'+L);}
  baTree(svg,path,BA.done?'L'+L:'q'+Math.min(BA.qi,3));}
function baTree(svg,path,cur){const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),ln=css('--line');
  const N={q0:[220,22,'Damar var mı?'],L0:[70,78,'Damarsız'],q1:[300,78,'Tohum var mı?'],L1:[175,134,'Damarlı tohumsuz'],q2:[345,134,'Meyve içinde mi?'],L2:[240,190,'Açık tohumlu'],q3:[375,190,'Kaç çenek?'],L3:[315,244,'Monokotil'],L4:[390,244,'Dikotil']};
  const E=[['q0','L0','Hayır'],['q0','q1','Evet'],['q1','L1','Hayır'],['q1','q2','Evet'],['q2','L2','Hayır'],['q2','q3','Evet'],['q3','L3','1'],['q3','L4','2']];
  E.forEach(e=>{const a=N[e[0]],b=N[e[1]],on=path.includes(e[0])&&path.includes(e[1]);svg.appendChild(el('line',{x1:a[0],y1:a[1]+11,x2:b[0],y2:b[1]-11,stroke:on?nv:ln,'stroke-width':on?3:1.5}));
    svg.appendChild(el('text',{x:(a[0]+b[0])/2+(b[0]<a[0]?-8:8),y:(a[1]+b[1])/2+4,'text-anchor':'middle','font-size':'10',fill:ink2},e[2]));});
  Object.keys(N).forEach(k=>{const n=N[k],w=n[2].length*6.3+14,leaf=k[0]==='L',isCur=k===cur,on=path.includes(k);
    svg.appendChild(el('rect',{x:n[0]-w/2,y:n[1]-11,width:w,height:22,rx:leaf?11:5,fill:isCur?(leaf?ok:css('--gold2')):(on?css('--sky'):css('--paper')),stroke:isCur?(leaf?ok:gd):(on?nv:ln),'stroke-width':isCur?2.5:1.5}));
    svg.appendChild(el('text',{x:n[0],y:n[1]+4,'text-anchor':'middle','font-size':'11','font-weight':leaf?'700':'400',fill:isCur&&leaf?'#fff':ink},n[2]));});}
$('#baReset').onclick=()=>{BA={i:0,qi:0,err:0,score:0,fb:'',done:false};drawBA();};
/* --- Monokotil / dikotil tanıma --- */
const MDC=[['yaprak',1,'Paralel damarlı yaprak: buğday, mısır, pırasa, lale. Monokotil.'],['kok',0,'Kazık kök: fasulye, havuç, ayçiçeği. Havuç, besin depolayan kalın bir kazık köktür. Dikotil.'],['govde',1,'Gövdede dağınık iletim demetleri: mısır, buğday sapı. Kambiyum olmadığı için yıllık halka yapmaz. Monokotil.'],['cicek',0,'Beşli çiçek: elma, kiraz, gül. Dikotillerde çiçek kısımları 4 ya da 5 ve katlarıdır.'],['tohum',1,'Tek parça tane: mısır, buğday, pirinç. Tek tohum yaprağı (çenek): monokotil.'],['yaprak',0,'Ağsı damarlı yaprak: çınar, fasulye, gül, maydanoz. Dikotil.'],['kok',1,'Saçak kök: buğday, mısır, soğan. Ana kök yok; benzer kalınlıkta çok sayıda kök. Monokotil.'],['govde',0,'Halka şeklinde dizili iletim demetleri: ayçiçeği, fasulye. Halkadaki kambiyum kalınlaşmayı sağlar; ağaçlarda yıllık halkalar böyle oluşur. Dikotil.'],['cicek',1,'Altılı (3\'ün katı) çiçek: lale, zambak, soğan çiçeği. Monokotil.'],['tohum',0,'İki parçaya ayrılan tohum: fasulye, nohut, mercimek. İki çenek: dikotil.']];
const MDN={yaprak:'yaprak',kok:'kök sistemi',govde:'gövde enine kesiti',cicek:'çiçek (üstten)',tohum:'tohum (ıslatılıp açılmış)'};
let MDG={i:0,s:0};
function mdDraw(f,mono){const svg=$('#mdSvg');svg.innerHTML='';const ink2=css('--ink2'),gr='#3f9a4a',lg='#cfe9c0',br='#8a6238';const X=210,Yc=82;
  if(f==='yaprak'){if(mono){svg.appendChild(el('path',{d:'M70 82 Q210 42 350 82 Q210 122 70 82 Z',fill:lg,stroke:gr,'stroke-width':2}));for(let k=-3;k<=3;k++)svg.appendChild(el('path',{d:'M76 82 Q210 '+(82+k*11)+' 344 82',fill:'none',stroke:gr,'stroke-width':1.1}));}
    else{svg.appendChild(el('path',{d:'M110 82 Q190 8 320 82 Q190 156 110 82 Z',fill:lg,stroke:gr,'stroke-width':2}));svg.appendChild(el('line',{x1:95,y1:82,x2:318,y2:82,stroke:gr,'stroke-width':2.2}));
      for(let i=1;i<=6;i++){const x=120+i*28,sp=44-Math.abs(i-3)*7;[1,-1].forEach(sd=>{const ex=x+22,ey=82-sd*sp;svg.appendChild(el('line',{x1:x,y1:82,x2:ex,y2:ey,stroke:gr,'stroke-width':1.3}));
        svg.appendChild(el('line',{x1:(x+ex)/2,y1:(82+ey)/2,x2:(x+ex)/2+12,y2:(82+ey)/2+sd*6,stroke:gr,'stroke-width':.8}));svg.appendChild(el('line',{x1:(x+ex)/2+6,y1:(82+ey)/2-sd*3,x2:(x+ex)/2-4,y2:(82+ey)/2-sd*14,stroke:gr,'stroke-width':.8}));});}}}
  else if(f==='kok'){svg.appendChild(el('line',{x1:0,y1:30,x2:420,y2:30,stroke:br,'stroke-width':2}));svg.appendChild(el('line',{x1:X,y1:4,x2:X,y2:30,stroke:gr,'stroke-width':4}));
    if(mono){for(let i=0;i<11;i++){const a=Math.PI*(0.12+0.76*i/10);svg.appendChild(el('path',{d:'M'+X+' 32 Q'+(X+40*Math.cos(a))+' '+(32+70*Math.sin(a)*0.6)+' '+(X+95*Math.cos(a))+' '+(32+125*Math.sin(a)),fill:'none',stroke:br,'stroke-width':1.8}));}}
    else{svg.appendChild(el('path',{d:'M'+(X-7)+' 32 L'+X+' 165 L'+(X+7)+' 32 Z',fill:'#d8a25a',stroke:br,'stroke-width':1.5}));for(let i=0;i<6;i++){const yy=48+i*19,len=48-i*6;[1,-1].forEach(sd=>svg.appendChild(el('path',{d:'M'+(X+sd*4)+' '+yy+' Q'+(X+sd*len*0.6)+' '+(yy+4)+' '+(X+sd*len)+' '+(yy+16),fill:'none',stroke:br,'stroke-width':1})));}}}
  else if(f==='govde'){svg.appendChild(el('circle',{cx:X,cy:Yc,r:70,fill:'#e9f3df',stroke:gr,'stroke-width':2.5}));
    if(mono){for(let i=0;i<26;i++){const rr=58*Math.sqrt(((i*37)%101)/101),a=i*2.399;svg.appendChild(el('ellipse',{cx:X+rr*Math.cos(a),cy:Yc+rr*Math.sin(a),rx:4,ry:5,fill:gr,opacity:.8}));}}
    else{svg.appendChild(el('circle',{cx:X,cy:Yc,r:44,fill:'none',stroke:gr,'stroke-width':1,'stroke-dasharray':'3 3'}));for(let i=0;i<12;i++){const a=i/12*2*Math.PI;svg.appendChild(el('ellipse',{cx:X+44*Math.cos(a),cy:Yc+44*Math.sin(a),rx:5,ry:8,fill:gr,opacity:.8,transform:'rotate('+(a*180/Math.PI+90)+' '+(X+44*Math.cos(a))+' '+(Yc+44*Math.sin(a))+')'}));}}}
  else if(f==='cicek'){const n=mono?6:5;for(let i=0;i<n;i++){const ang=i*360/n+(mono&&i%2?0:0);const inner=mono&&i%2===1;svg.appendChild(el('ellipse',{cx:X,cy:Yc-36,rx:inner?13:16,ry:36,fill:mono?'#f2b8d0':'#f7d2dc',stroke:'#c0517e','stroke-width':1.5,transform:'rotate('+ang+' '+X+' '+Yc+')',opacity:inner?.9:1}));}
    svg.appendChild(el('circle',{cx:X,cy:Yc,r:12,fill:'#f5d34a',stroke:'#b8901a'}));}
  else{if(mono){svg.appendChild(el('path',{d:'M180 30 Q210 18 240 30 L250 130 Q210 150 170 130 Z',fill:'#f2cf55',stroke:'#b8901a','stroke-width':2}));svg.appendChild(el('ellipse',{cx:210,cy:110,rx:13,ry:24,fill:'#fbe9a8',stroke:'#b8901a'}));svg.appendChild(el('text',{x:270,y:115,'font-size':'11',fill:ink2},'embriyo'));}
    else{[[-1,'M205 30 Q140 30 140 85 Q140 140 205 140 Z'],[1,'M215 30 Q280 30 280 85 Q280 140 215 140 Z']].forEach(p=>svg.appendChild(el('path',{d:p[1],fill:'#efe2c4',stroke:'#9a7a4a','stroke-width':2})));
      svg.appendChild(el('ellipse',{cx:203,cy:46,rx:5,ry:10,fill:'#c9b07a'}));svg.appendChild(el('text',{x:300,y:60,'font-size':'11',fill:ink2},'embriyo'));}}
  svg.appendChild(el('text',{x:8,y:170,'font-size':'11',fill:ink2},'Görsel: '+MDN[f]));}
function drawMD(){const box=$('#mdgame');if(MDG.i>=MDC.length){$('#mdSvg').innerHTML='';box.innerHTML='<div class="readout">Puan: '+MDG.s+' / '+MDC.length+'</div>';return;}const q=MDC[MDG.i];mdDraw(q[0],q[1]);
  box.innerHTML='<div class="readout">'+(MDG.i+1)+' / '+MDC.length+' · Puan '+MDG.s+'</div><div class="q"><div class="stem">Bu çizimdeki özellik hangi gruba aittir?</div><div class="ctrl"><button class="btn" data-v="1">Monokotil</button><button class="btn alt" data-v="0">Dikotil</button></div><div class="fb" id="mdFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=(+b.dataset.v)===q[1];if(ok)MDG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);$('#mdFb').innerHTML=(ok?'✔ Doğru. ':'✘ Bu özellik '+(q[1]?'monokotil':'dikotil')+' bitkilere ait. ')+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="mdNext">Sonraki →</button>';$('#mdNext').onclick=()=>{MDG.i++;drawMD();};});}
$('#mdReset').onclick=()=>{MDG={i:0,s:0};drawMD();};
/* --- Mantar efsaneleri D/Y --- */
const ME=[['Mantarlar kloroplast taşımaz; besinlerini dışarıda sindirip emerler.',true,'Mantarlar heterotroftur: enzim salgılar, parçalanan besini emer.'],
 ['Şapkalı mantarın gördüğümüz kısmı mantarın kökü ve gövdesidir.',false,'Şapka spor üreten üreme yapısıdır; mantarda kök yoktur, asıl gövde topraktaki miseldir.'],
 ['Zehirli bir mantar iyice pişirilir ya da kurutulursa zararsız hâle gelir.',false,'Köygöçüren mantarının zehirleri ısıya dayanıklıdır; pişirmek ve kurutmak zehri yok etmez.'],
 ['Gümüş kaşığı karartmayan, soğanı morartmayan mantar yenebilir.',false,'Halk testlerinin hiçbiri güvenilir değildir; ölümcül türler bu testlerden "geçebilir".'],
 ['Ekmeğin bir köşesinde küf görüldüyse, görünmeyen hifler ekmeğin içine yayılmış olabilir.',true,'Görünen leke spor kümesidir; hifler gözle görülmeden ilerler. Yumuşak gıdanın tamamı atılır.'],
 ['Maya tek hücreli bir mantardır ve tomurcuklanarak çoğalır.',true,'Ekmek mayası tek hücreli bir mantardır; ana hücreden çıkan tomurcuk büyüyüp ayrılır.'],
 ['Mantarların hücre duvarı, bitkilerinki gibi selülozdandır.',false,'Mantar duvarı kitindir; selüloz bitkilere özgüdür.'],
 ['İlk antibiyotik olan penisilin bir küf mantarından elde edilmiştir.',true,'Fleming 1928\'de Penicillium küfünün bakterileri öldürdüğünü fark etti (H3).'],
 ['Telefon uygulaması bir mantarı fotoğraftan "yenebilir" olarak tanırsa yemek güvenlidir.',false,'Fotoğraf ve olasılık tahmini yemek için güvence vermez; zehirli ve yenen türler birbirine çok benzeyebilir. Toplanan yabani mantar yenmez.'],
 ['Bazı mantarlar bitki kökleriyle ortak yaşar: bitkiye su ve mineral, bitki de mantara şeker verir.',true,'Bu ortaklığa mikoriza denir; orman ağaçlarının birçoğu onsuz iyi büyüyemez.']];
let MEG={i:0,s:0};
function drawME(){const box=$('#megame');if(MEG.i>=ME.length){box.innerHTML='<div class="readout">Puan: '+MEG.s+' / '+ME.length+'</div><div class="box warn" style="margin-top:8px">Unutma: toplanan yabani mantar yenmez. Şüphede 112 ya da 114.</div>';return;}const q=ME[MEG.i];
  box.innerHTML='<div class="readout">'+(MEG.i+1)+' / '+ME.length+' · Puan '+MEG.s+'</div><div class="q"><div class="stem">'+q[0]+'</div><div class="ctrl"><button class="btn" data-v="1">Doğru</button><button class="btn alt" data-v="0">Yanlış</button></div><div class="fb" id="meFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=(b.dataset.v==='1')===q[1];if(ok)MEG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);$('#meFb').innerHTML=(ok?'✔ Doğru. ':'✘ Bu iddia '+(q[1]?'doğru':'yanlış')+'. ')+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="meNext">Sonraki →</button>';$('#meNext').onclick=()=>{MEG.i++;drawME();};});}
$('#meReset').onclick=()=>{MEG={i:0,s:0};drawME();};
function stopAll(){}
"""
build({'TITLE':'Biyoloji 9 · Hafta 5 · Mantarlar ve Bitkiler Âlemi','CRUMB':'Biyoloji · Ünite 2 Organizasyon · Hafta 5','SUBTITLE':'Hif, misel ve spor; maya, küf ve şapkalı mantar; mikoriza; bitki grupları, monokotil ve dikotil','PALETTE':PALETTES['biy'],'FOOT':'Fen Lisesi 9 · Biyoloji · Ünite 2 · Hafta 5','KEY':'ah9-biy-h05','PACKAGE':'Biyoloji 9 · Ünite 2 · Hafta 5 · Mantarlar ve bitkiler âlemi','PAKET':'biy-h05','HAFTA':'5','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawMY();drawMB();drawMK();drawBA();drawMD();drawME();'},'biy-h05.html')
