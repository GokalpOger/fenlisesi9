import json, math
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---- Sayısal kontroller (metinde geçen her hesap burada yeniden yapılır) ----
assert math.isclose(1e-6/1e-7,10) and math.isclose((1e-6/1e-7)**3,1000)   # köprü: bakteri 1 μm / virüs 100 nm = 10 kat; hacim 1000 kat
assert 100**3==10**6 and 100**2==10**4                                      # köprü + çözümlü orta: 100 → 10⁴ → 10⁶
assert 3*30==90 and 90//20==4 and 2**4==16                                  # çözümlü orta: 3 döngü × 30 dk = 90 dk; bakteri 20 dk'da bir → 4 bölünme → 16
assert 10**6//16==62500                                                     # faj / bakteri oranı (çözümlü orta)
def esik(R0,E=1.0): return (1-1/R0)/E
assert round(esik(12)*100,1)==91.7 and round(esik(18)*100,1)==94.4         # kızamık R₀ 12-18 → ≈ %92-94
assert round(esik(15)*100,1)==93.3 and round(esik(15,0.97)*100,1)==96.2    # çözümlü fen: R₀ = 15; aşı koruması %97
assert round(esik(3)*100,1)==66.7                                           # çözümlü fen: R₀ = 3
assert math.isclose(esik(5),0.8) and round(esik(5,0.9)*100)==89 and math.isclose(0.8*0.9,0.72)   # test fen: R₀ = 5 → %80; /0,9 ≈ %89 (çeldirici 0,72)
def simpson(c):
    N=sum(c); return 1-sum((x/N)**2 for x in c)
assert sum([8,7,6,5,5,4,3,2])==40 and round(simpson([8,7,6,5,5,4,3,2]),2)==0.86   # sim: orman kenarı çayırı
assert sum([34,3,2,1])==40 and round(simpson([34,3,2,1]),2)==0.27                  # sim: mısır tarlası
assert sum([30,6,4])==40 and round(simpson([30,6,4]),2)==0.41                      # sim: park çimi
assert sum([6,5,4,3,2])==20 and math.isclose(simpson([6,5,4,3,2]),0.775)           # günlük 4: çayır D = 0,775
assert sum([17,2,1])==20 and math.isclose(simpson([17,2,1]),0.265) and math.isclose(17/20,0.85)   # günlük 4: çim D = 0,265; baskın %85
assert math.isclose(simpson([10,10,10,10]),0.75) and math.isclose(simpson([37,1,1,1]),0.1425)    # çözümlü fen
assert math.isclose(simpson([4]*5),0.80) and math.isclose(simpson([16,1,1,1,1]),0.35)            # test fen
assert math.isclose(1-simpson([4]*5),0.20) and math.isclose(1-simpson([16,1,1,1,1]),0.65)        # test çeldiricisi (1 − unutulmuş)
r5=lambda x:math.floor(x*100+0.5)                                            # yüzdeyi yarımdan yukarı yuvarla
assert r5(34/40)==85 and r5(1-simpson([37,1,1,1]))==86                      # sim metni: mısır %85; çözümlü fen: aynı türden ≈ %86
assert r5(simpson([6,5,4,3,2]))==78 and r5(simpson([17,2,1]))==27          # günlük 4: ≈ %78 ve ≈ %27
assert r5(esik(4))==75 and r5(esik(10))==90                                 # toplum sim metni: R₀ = 4 → %75, R₀ = 10 → %90
assert r5(esik(3))==67 and r5(esik(15))==93 and r5(esik(15,0.97))==96       # çözümlü fen yuvarlamaları
# Aşı ve bellek simülasyonu (JS ile aynı formüller): metindeki nitel iddiaları doğrula
def resp(t,t0,sec):
    if t<t0: return 0
    lag,pk,P=(2,7,10) if sec else (5,14,1)
    dt=t-t0
    if dt<lag: return 0
    if dt<pk: return P*(dt-lag)/(pk-lag)
    return P*0.5**((dt-pk)/20)
def asEv(vac,te,rep):
    ev=[(0,False,'a')] if vac else []
    ev.append((te,bool(ev),'v'))
    if rep: ev.append((te+40,True,'v'))
    return ev
def asA(t,ev): return sum(resp(t,a,s) for a,s,k in ev)
def asVir(te,ev):
    V=1;out=[(te,1)];d=te+1
    while V>=0.5 and d<=150:
        V=V*2 if asA(d-1,ev)<0.5 else V*0.25
        out.append((d,V));d+=1
    return out
for te in range(20,101,5):
    assert max(v for d,v in asVir(te,asEv(False,te,False)))>100            # aşısız: virüs belirti eşiğini (100) aşar
    assert max(v for d,v in asVir(te,asEv(True,te,False)))<100             # aşılı: eşiğe ulaşmadan temizlenir
    assert max(v for d,v in asVir(te+40,asEv(False,te,True)))<100          # aşısız ama hastalığı geçirmiş: ikinci karşılaşmada belirti yok
assert max(asA(t,asEv(False,60,False)) for t in range(60,100))<=1 and max(asA(t,asEv(True,60,False)) for t in range(60,100))>=10   # ikincil yanıt ≈ 10 kat

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Canlı mı, cansız mı? Bir çayırda kaç çeşit yaşam var?</h1>
  <p class="lead">Kasım sonunda sınıfın yarısı öksürüyor, burnu akıyor. Biri eczaneye gidip "bana bir antibiyotik verin, çabuk geçsin" diyor; eczacı antibiyotiğin reçetesiz verilmediğini, gribe de etki etmeyeceğini söylüyor. Neden? Grip etkeni, geçen haftalarda incelediğimiz canlıların hiçbirine benzemez: hücresi yoktur, beslenmez, kendi başına çoğalamaz; ama bir hücrenin içine girdiğinde onu birkaç saat içinde yüzlerce kopyasını üreten bir fabrikaya çevirebilir. Haftanın ikinci yarısında Kartepe yolundaki bir orman kenarı çayırını bir mısır tarlasıyla karşılaştıracağız: ikisi de yeşil, ikisinde de bitki var; ama hangisi daha "zengin"? Ve dünyada yalnız bir gölün çevresinde yaşayan bir balık nadir bir balık mıdır?</p>
  <div class="card">
    <p><b>Plan:</b> Önce sınıflandırma sistemimize hiç girmeyen yapıları, <b>virüsleri</b> açıyoruz: yapıları (kapsit, genom, zarf), DNA ve RNA virüsleri, bir hücrenin içinde nasıl çoğaldıkları (litik ve lizogenik döngü, tomurcuklanma). Ardından bu bilginin sağlığımıza dönüşen yanı: <b>antibiyotik neden virüse etki etmez</b>, antiviral ilaçlar neyi hedefler, <b>aşı</b> bağışıklık sistemine nasıl "bellek" kazandırır ve toplum bağışıklığı nedir. İkinci bölümde geçen hafta Körfez'den Kartepe'ye saydığımız canlı zenginliğine bilimsel bir ad veriyoruz: <b>biyoçeşitlilik</b> ve üç düzeyi (genetik, tür, ekosistem), tür zenginliği ile eşitlik ayrımı ve <b>endemizm</b>. Fen lisesi derinliği olarak: retrovirüsler, Simpson çeşitlilik indeksi ve toplum bağışıklığı eşiği.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Antibiyotik bir bakteriyi öldürebiliyorsa, ondan yaklaşık on kat küçük ve çok daha "basit" olan bir virüsü neden öldüremez? İkinci soru: dünyada yalnız bir gölün havzasında yaşayan bir balık o gölde milyonlarca bireyle bulunabilir mi? Cevaplar 3. sekmede; ikincisini 7. sekmede bir soruda yeniden göreceksin.</div>
  <div class="box warn"><div class="t">Sağlık notu</div>Bu paket bilgi verir, tıbbi tavsiye vermez. Hastalık belirtilerinde, ilaç kullanımında ve aşılarda karar hekimindir; aşı takvimi Sağlık Bakanlığınca belirlenir ve aile hekimliklerinde uygulanır. Antibiyotik yalnız hekim önerisiyle, önerilen doz ve sürede kullanılır; evde kalmış antibiyotikle kendi kendine tedavi yapılmaz, ilaç başkasına verilmez. Hayvan ısırığı ya da tırmalamasında yara hemen bol su ve sabunla yıkanır ve vakit kaybetmeden sağlık kuruluşuna başvurulur.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Tema 2 · Organizasyon → virüsler ve biyoçeşitlilik)</div>Virüslerin yapısını (kapsit, genom, zarf, yüzey proteinleri) açıklamak ve virüsleri hücreli canlılarla karşılaştırmak · DNA ve RNA virüslerine örnek vermek · bakteriyofajın litik ve lizogenik döngüsünü ve zarflı virüslerin tomurcuklanmasını basamaklarıyla açıklamak · antibiyotiklerin virüslere neden etki etmediğini ve antiviral ilaçların mantığını açıklamak · aşının bağışıklık belleğine dayalı çalışma ilkesini ve toplum bağışıklığını yorumlamak · biyoçeşitliliği genetik, tür ve ekosistem düzeylerinde örneklerle açıklamak · tür zenginliği ile eşitliği ayırt etmek · endemik türü tanımlamak ve "endemik" ile "nadir" kavramlarını ayırt etmek · (fen lisesi) retrovirüslerde ters transkripsiyonu, Simpson çeşitlilik indeksini ve toplum bağışıklığı eşiğini (1 − 1/R₀) yorumlamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: Kocaeli'nin hayvanları</b><p>Körfez'de hamsi, istavrit, ay denizanası ve midye; Sapanca'da sazan ve sülük; Kartepe'de kara kaplumbağası, ağaçkakan ve yaban domuzu. Bu listeyi yapabilmek için önce her canlıyı doğru sınıflandırmak gerekiyordu. Bu hafta aynı listeye "kaç tür, kaçar birey?" diye bakacağız: biyoçeşitliliğin tür düzeyi.</p></div>
    <div class="card"><b>2 hafta önce: mantarlar ve penisilin</b><p>Maya tek hücreli ama ökaryot bir mantardır: çekirdeği, mitokondrisi ve kitin içeren hücre duvarı vardır. İlk antibiyotik penisilin bir küf mantarından elde edildi ve bakterinin peptidoglikan duvarının yapımını engeller. Bu hafta soracağımız: duvarı olmayan bir yapıya penisilin ne yapabilir?</p></div>
    <div class="card"><b>4 hafta önce: bakteri hücresi ve antibiyotik</b><p>Bakteride zarla çevrili çekirdek ve zarlı organel yoktur; ama hücre zarı, peptidoglikan duvar, ribozom, halkasal DNA ve çoğunda plazmit vardır. Antibiyotikler bu yapıları (duvar yapımı, bakteri ribozomu, bakteriye özgü enzimler) hedefler. Direnç, ilacın duyarlı bakterileri elemesiyle seçilir.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Fizik H2 birimler: bir grip virüsünün çapı yaklaşık 100 nm = 1 × 10⁻⁷ m, tipik bir bakteri yaklaşık 1 μm = 1 × 10⁻⁶ m: uzunlukta 10 kat, hacimde 10³ = 1000 kat fark. Işık mikroskobu yaklaşık 200 nm'den küçük ayrıntıyı ayıramaz; virüslerin çoğu ancak elektron mikroskobuyla görülür. Matematik H1 üslü sayılar: bir hücreden 100 virüs çıkıyorsa üç döngüde 100 → 100² → 100³ = 10⁶.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Virüs nedir?</h3>
  <p><b>Virüsler</b>, bir nükleik asit (DNA ya da RNA) ve onu saran bir protein kılıftan oluşan, <b>hücre yapısında olmayan</b> parçacıklardır. Kendi metabolizmaları, ribozomları ve enerji (ATP) üreten sistemleri yoktur. Bu yüzden yalnız canlı bir hücrenin (<b>konak hücre</b>) içinde, o hücrenin ribozomlarını, enzimlerini, ATP'sini ve yapı taşlarını kullanarak çoğalabilirler: virüsler <b>zorunlu hücre içi parazitlerdir</b>. Hücre dışındaki tam virüs parçacığına <b>virion</b> denir; hücre dışında beslenmez, büyümez, solunum yapmaz. Boyutları çoğunlukla 20-300 nm arasındadır.</p>
  <p>Virüslerin varlığı hastalıklarından anlaşıldı. 1892'de Dmitri Ivanovsky, tütün yapraklarında lekeler oluşturan tütün mozaik hastalığının etkeninin bakterileri tutan çok ince bir süzgeçten geçtiğini gösterdi. 1935'te Wendell Stanley tütün mozaik virüsünü kristal hâlinde elde etti: tuz gibi kristallenebilen ama bir yaprağa sürülünce çoğalan bir yapı. Virüsler ancak 1930'lardan sonra elektron mikroskobuyla görülebildi.</p>
  <table>
    <tr><th>Özellik</th><th>Virüs</th><th>Bakteri</th><th>Ökaryot hücre</th></tr>
    <tr><td>Hücre yapısı</td><td><b>Yok</b></td><td>Prokaryot hücre</td><td>Ökaryot hücre</td></tr>
    <tr><td>Boyut</td><td>Çoğu 20-300 nm</td><td>Çoğu 1-5 μm</td><td>Çoğu 10-100 μm</td></tr>
    <tr><td>Genetik madde</td><td>DNA <b>ya da</b> RNA (genom ikisinden biridir)</td><td>DNA; ayrıca RNA'lar</td><td>DNA; ayrıca RNA'lar</td></tr>
    <tr><td>Ribozom, metabolizma</td><td><b>Yok</b>; konağınkini kullanır</td><td>Var</td><td>Var</td></tr>
    <tr><td>Çoğalma</td><td>Yalnız konak hücrede: parçaları ayrı ayrı üretilip birleştirilir</td><td>İkiye bölünme</td><td>Mitoz (ve eşeyli üreme)</td></tr>
    <tr><td>Antibiyotik</td><td><b>Etkisiz</b></td><td>Çoğu duyarlı (direnç gelişebilir)</td><td>Etkilenmez (bu yüzden ilaç seçici olabilir)</td></tr>
  </table>
  <div class="box def"><div class="t">Virüs canlı mı?</div>H1'de saydığımız canlıların ortak özelliklerinden bazıları virüslerde vardır: kalıtım maddesi taşırlar, çoğalırlar (yalnız konakta), mutasyonla değişir ve evrimleşirler. Ama hücreleri, metabolizmaları ve homeostazileri yoktur; büyümez, beslenmez, uyarılara tepki vermezler. Bu yüzden virüsler çoğunlukla canlı ile cansız arasındaki sınırda bir yapı olarak tanımlanır. Üç üst âlem sistemi (H3) <b>hücreli</b> canlıları sınıflandırır; virüsler bu sistemin hiçbir âlemine konmaz, kendi ayrı sistemleriyle sınıflandırılır.</div>

  <h3>3.2 Virüsün yapısı</h3>
  <div class="grid2">
    <div class="card"><b>Kapsit</b><p>Genomu saran protein kılıftır; <b>kapsomer</b> adlı çok sayıda aynı protein alt biriminin bir araya gelmesiyle oluşur. Biçimi virüse göre değişir: çok yüzlü (20 yüzlü, ikozahedral; çocuk felci virüsü, adenovirüs), sarmal (çubuk biçimli; tütün mozaik virüsü) ya da karmaşık (baş ve kuyruklu; bakteriyofajlar).</p></div>
    <div class="card"><b>Genom</b><p>Virüsün kalıtım maddesidir: <b>DNA ya da RNA</b>; bir virüs parçacığında genom bu ikisinden yalnız biridir. Tek ya da çift iplikli, doğrusal ya da halkasal olabilir. Genom, konak hücreye yeni virüs parçalarının nasıl yapılacağını "yazdıran" tariftir. Kapsit ile genom birlikte <b>nükleokapsit</b> adını alır.</p></div>
    <div class="card"><b>Zarf (yalnız bazı virüslerde)</b><p>Bazı virüslerde nükleokapsidin dışında bir lipit çift katman bulunur. Zarf, virüs hücreden <b>tomurcuklanarak</b> çıkarken <b>konak hücrenin zarından</b> alınır; içine virüsün kendi glikoproteinleri yerleşir. Lipit zarf sabun, alkol ve kurumayla kolayca bozulur; zarfı bozulan virüs çoğunlukla enfekte etme yeteneğini yitirir. Zarfsız virüsler (norovirüs, çocuk felci virüsü) çevrede daha dayanıklıdır.</p></div>
    <div class="card"><b>Yüzey proteinleri ve konak özgüllüğü</b><p>Virüs, yüzeyindeki proteinlerle konak hücre zarındaki belirli bir <b>reseptöre</b> bağlanır; anahtar-kilit gibi. Bu yüzden her virüs belirli canlıları ve belirli hücreleri enfekte eder: bakteriyofajlar bakterileri, tütün mozaik virüsü bitkileri, kuduz virüsü memelilerin sinir hücrelerini, HIV ise insan bağışıklık sisteminin yardımcı T hücrelerini.</p></div>
  </div>
  <p><b>Bakteriyofaj</b> (kısaca faj), bakterileri enfekte eden virüstür. T4 gibi fajlarda DNA içeren çok yüzlü bir baş, kasılabilen bir kuyruk ve bakteri yüzeyine tutunan kuyruk iplikleri bulunur. Fajlar insan hücrelerini enfekte etmez; bu özellikleri yüzünden bazı ülkelerde antibiyotiğe dirençli bakteri enfeksiyonlarına karşı "faj tedavisi" araştırılmaktadır.</p>
  <table>
    <tr><th>Genom</th><th>Zarflı</th><th>Zarfsız</th></tr>
    <tr><td><b>DNA virüsleri</b></td><td>Uçuk virüsü (herpes simpleks), su çiçeği-zona virüsü, hepatit B virüsü</td><td>İnsan papilloma virüsü (HPV), adenovirüs, T4 bakteriyofajı</td></tr>
    <tr><td><b>RNA virüsleri</b></td><td>Grip (influenza) virüsü, SARS-CoV-2 (COVID-19), kızamık virüsü, kuduz virüsü, HIV</td><td>Soğuk algınlığı yapan rinovirüsler, çocuk felci (polio) virüsü, norovirüs, hepatit A virüsü, tütün mozaik virüsü</td></tr>
  </table>
  <p>RNA virüslerinin çoğunda genom kopyalanırken yapılan hatalar düzeltilmez; bu yüzden mutasyon hızları yüksektir. Grip virüsünün yüzey proteinleri bu nedenle sürekli değişir; grip aşısının bileşimi her yıl, dolaşımdaki virüslere göre yeniden belirlenir.</p>
  <div class="box def"><div class="t">Fen lisesi derinliği: retrovirüsler</div>HIV gibi <b>retrovirüslerin</b> genomu RNA'dır ama virüs, kapsidinin içinde <b>ters transkriptaz</b> adlı bir enzim taşır. Bu enzim konak hücrede virüs RNA'sını kalıp alarak DNA üretir (ters transkripsiyon: RNA → DNA). Oluşan virüs DNA'sı konak hücrenin DNA'sına eklenir ve hücre her bölündüğünde onunla birlikte kopyalanır. Genetik bilginin genellikle DNA → RNA → protein yönünde aktığını biliyoruz; retrovirüsler bu akışın ters yönde de olabildiğini gösterir. Ters transkriptaz insan hücrelerinde bu görevle bulunmadığı için HIV ilaçlarının önemli bir hedefidir.</div>

  <h3>3.3 Çoğalma döngüsü</h3>
  <p>Virüs bir hücreye girdiğinde ikiye bölünmez; hücreye kendi parçalarını ayrı ayrı ürettirir ve bunları birleştirir. Temel basamaklar bütün virüslerde benzerdir:</p>
  <ol class="steps">
    <li><b>Tutunma:</b> Virüsün yüzey proteinleri ya da faj kuyruk iplikleri konak hücredeki reseptöre bağlanır.<div class="why">Reseptörü olmayan hücre enfekte olmaz: konak özgüllüğünün nedeni budur.</div></li>
    <li><b>Giriş:</b> Faj yalnız DNA'sını bakterinin içine aktarır, boş kapsit dışarıda kalır. Hayvan virüsleri ise hücre zarıyla kaynaşarak ya da hücre tarafından içeri alınarak (endositoz) girer; ardından kapsit açılır ve genom serbest kalır.</li>
    <li><b>Kopyalama ve sentez:</b> Virüs genomu kopyalanır; virüs proteinleri <b>konak hücrenin ribozomlarında</b>, konağın amino asitleri ve ATP'si kullanılarak üretilir.<div class="why">Virüsün ribozomu yoktur; bütün protein yapımı konağın "fabrikasında" olur. Antibiyotiklerin hedef bulamamasının nedeni de budur (3.4).</div></li>
    <li><b>Birleşme:</b> Yeni genomlar ve kapsit proteinleri bir araya gelerek yeni virüs parçacıklarını oluşturur.</li>
    <li><b>Çıkış:</b> Faj ve zarfsız virüslerin çoğunda hücre patlar (<b>lizis</b>) ve yeni virüsler bir anda dışarı çıkar. Zarflı virüsler hücre zarından bir parça alarak <b>tomurcuklanır</b>; hücre bir süre daha virüs üretmeyi sürdürebilir.</li>
  </ol>
  <div class="sim">
    <h3>Virüs çoğalma döngüsü</h3>
    <div class="hint">Üstten bir döngü seç, sonra "İleri" ve "Geri" düğmeleriyle basamakları tek tek izle ya da "Oynat" ile kendiliğinden ilerlet. Turuncu kıvrımlı çizgi virüs genomunu, yeşil halka bakteri kromozomunu, mor çıkıntılar zarflı virüsün zarf proteinlerini gösterir. Alttaki iki kaydırıcı, bir hücreden çıkan virüs sayısı (patlama büyüklüğü) ve döngü sayısıyla toplam virüs sayısını hesaplar. Çizimler şemadır, ölçekli değildir.</div>
    <div class="ctrl" id="vcBtns"></div>
    <div class="ctrl"><button id="vcPrev" class="alt">◀ Geri</button><button id="vcNext">İleri ▶</button><button id="vcPlay" class="alt">▶ Oynat</button></div>
    <div class="svgwrap"><svg id="vcSvg" viewBox="0 0 420 240" role="img" aria-label="Virüs çoğalma döngüsü" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="vcOut" style="display:block;font-size:15px"></div>
    <div class="ctrl">
      <label>Patlama büyüklüğü <input type="range" id="vcB" min="10" max="200" step="10" value="100"><output id="vcBo">100</output> virüs/hücre</label>
      <label>Döngü sayısı <input type="range" id="vcK" min="1" max="4" step="1" value="3"><output id="vcKo">3</output></label>
    </div>
    <div class="readout" id="vcCnt" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Virüsün bir hücreye "girip bölünmediğini", hücreye kendi parçalarını ürettirdiğini: genom kopyalanır, kapsit proteinleri konağın ribozomlarında yapılır, parçalar birleşir. Litik döngüde hücre ölür ve yüzlerce yeni faj çıkar; lizogenik döngüde faj DNA'sı (profaj) bakteri kromozomunun bir parçası olur ve bakteri her bölündüğünde sessizce kopyalanır; bir uyarıyla litik döngüye geçebilir. Zarflı virüs ise hücre zarından bir parça alarak tomurcuklanır; zarfı konaktan gelir. Sayaç, çoğalmanın üslü büyüdüğünü gösterir: 100 virüs çıkaran hücrelerle üç döngüde 100³ = 10⁶ virüs.</div>
  <table>
    <tr><th>Özellik</th><th>Litik döngü</th><th>Lizogenik döngü</th></tr>
    <tr><td>Faj DNA'sı</td><td>Bakteri içinde serbest kalır, hemen kopyalanır</td><td>Bakteri kromozomuna katılır (<b>profaj</b>)</td></tr>
    <tr><td>Yeni faj üretimi</td><td>Hemen, çok sayıda</td><td>Yok (profaj sessiz kalır)</td></tr>
    <tr><td>Bakterinin durumu</td><td>Patlar (lizis), ölür</td><td>Yaşar ve bölünür; profaj yavru hücrelere geçer</td></tr>
    <tr><td>Geçiş</td><td>—</td><td>UV ışını, bazı kimyasallar gibi uyarılarla profaj ayrılır ve litik döngü başlar</td></tr>
  </table>
  <div class="box warn"><div class="t">İnsanda "gizli kalan" virüsler</div>Bazı insan virüsleri de hücrede uzun süre sessiz kalabilir. Uçuk virüsü sinir hücrelerinde yerleşip yıllarca belirti vermeyebilir; ateş, güneş ya da stres gibi durumlarda yeniden etkinleşip uçuk yapar. Çocuklukta su çiçeği geçirmiş kişide aynı virüs yıllar sonra etkinleşerek zona hastalığına yol açabilir. Lizogenik döngüdeki faja benzer bir "bekleme" durumudur; ama ayrıntıları farklıdır.</div>

  <h3>3.4 Antibiyotik neden virüse etki etmez? Antiviral ilaçlar neyi hedefler?</h3>
  <p>Antibiyotikler bakterilere özgü yapı ve süreçleri hedefler. İnsan hücrelerinde bu hedefler ya yoktur ya da farklıdır; ilacın seçici olabilmesinin nedeni budur. Virüslerde ise bu hedeflerin hiçbiri bulunmaz.</p>
  <table>
    <tr><th>Antibiyotiğin hedefi</th><th>Bakteride</th><th>Virüste</th></tr>
    <tr><td>Peptidoglikan hücre duvarının yapımı (ör. penisilin)</td><td>Var</td><td><b>Duvar yok</b></td></tr>
    <tr><td>Bakteri ribozomunda protein sentezi</td><td>Var</td><td><b>Ribozom yok</b>; konağın ribozomunu kullanır</td></tr>
    <tr><td>Bakteriye özgü enzimler ve metabolizma yolları</td><td>Var</td><td><b>Metabolizma yok</b></td></tr>
  </table>
  <p>Grip ya da soğuk algınlığında antibiyotik kullanmak virüse dokunmaz; ama bağırsaktaki yararlı bakterileri (H3) etkiler, yan etki riski taşır ve vücuttaki bakterilerde <b>direnç seçilimine</b> katkı yapar. Bazı virüs hastalıklarından sonra bakteriyel bir enfeksiyon da gelişebilir (ör. orta kulak iltihabı, zatürre); bunu ayırt etmek ve gerekiyorsa antibiyotik önermek hekimin kararıdır.</p>
  <p><b>Antiviral ilaçlar</b> virüse özgü basamakları hedefler: virüsün hücreye tutunmasını ya da girmesini, genomunu kopyalayan virüse özgü enzimleri (ör. HIV'in ters transkriptazı) ya da yeni virüslerin hücreden çıkışını engelleyebilirler. Antiviral ilaç geliştirmek antibiyotikten zordur: virüs çoğalmak için konak hücrenin kendi düzeneğini kullandığından, virüsü durdururken konak hücreye zarar vermemek güçtür. Bu yüzden antivirallerin sayısı azdır, çoğu yalnız belirli bir virüse ya da virüs ailesine etki eder, bazıları ancak hastalığın erken döneminde başlanırsa etkilidir ve virüslerde de ilaca direnç gelişebilir.</p>
  <div class="box warn"><div class="t">Tuzak: "Güçlü antibiyotik her mikrobu öldürür"</div>Antibiyotiğin "gücü" değil hedefi önemlidir. Hedefi olmayan bir yapıya (virüse) en güçlü antibiyotik de etki etmez. Aynı şekilde antibiyotik virüsü "dirençli" yapmaz; direnç bakterilerde, ilacın duyarlı bakterileri elemesiyle seçilir (H3).</div>

  <h3>3.5 Bağışıklık belleği ve aşı</h3>
  <p>Bağışıklık sistemi vücuda giren yabancı yapıları, özellikle yüzeylerindeki moleküllerden tanır; bağışıklık yanıtını başlatan bu moleküllere <b>antijen</b> denir (ör. virüsün yüzey proteinleri). Bazı akyuvarlar antijene özgü <b>antikor</b> adlı proteinler üretir; antikorlar virüse bağlanarak onun hücreye tutunmasını engeller ve virüsün yok edilmesini kolaylaştırır. Yanıt sırasında uzun ömürlü <b>bellek hücreleri</b> de oluşur.</p>
  <div class="grid2">
    <div class="card"><b>Birinci karşılaşma (birincil yanıt)</b><p>Antijeni tanıyan hücrelerin çoğalması zaman alır: antikor düzeyi birkaç gün sonra yükselmeye başlar, yaklaşık 1-2 haftada en yüksek düzeye ulaşır. Bu sürede virüs çoğalabilir ve hastalık belirtileri ortaya çıkabilir.</p></div>
    <div class="card"><b>İkinci karşılaşma (ikincil yanıt)</b><p>Bellek hücreleri antijeni hemen tanır: antikor düzeyi çok daha <b>hızlı</b> yükselir ve çok daha <b>yüksek</b> bir düzeye çıkar. Virüs çoğu zaman belirti yapacak sayıya ulaşmadan temizlenir.</p></div>
  </div>
  <p><b>Aşı</b>, hastalığı geçirmeden bu belleği oluşturmanın yoludur: bağışıklık sistemine hastalık yapmayan bir biçimde virüsün antijeni tanıtılır. Aşı türleri: <b>zayıflatılmış canlı aşılar</b> (kızamık-kızamıkçık-kabakulak, su çiçeği), <b>inaktif (öldürülmüş) aşılar</b> (grip aşılarının çoğu, inaktif çocuk felci aşısı, hepatit A), <b>alt birim (protein) aşılar</b> (hepatit B, HPV) ve <b>mRNA aşıları</b> (COVID-19 aşılarının bir bölümü). mRNA aşısında hücreye virüsün bir proteininin "tarifi" verilir; mRNA hücre çekirdeğine girmez, DNA'ya dönüşmez ve kısa sürede parçalanır; hücre bu tariften proteini üretir, bağışıklık sistemi de onu tanımayı öğrenir.</p>
  <p>İlk aşı 1796'da Edward Jenner'ın inek çiçeği ile çiçek hastalığına karşı yaptığı denemeye dayanır; dünya çapındaki aşılama sonucunda çiçek hastalığı 1980'de Dünya Sağlık Örgütünce yeryüzünden silinmiş ilan edildi. Aşılar kullanıma girmeden önce klinik araştırmalarla güvenlik ve etkinlik bakımından denenir, kullanıma girdikten sonra da izlenir. En sık yan etkiler aşı yerinde ağrı ve hafif ateş gibi geçici etkilerdir; ciddi yan etkiler çok seyrektir.</p>
  <div class="box def"><div class="t">Toplum bağışıklığı ve R₀ (fen lisesi derinliği)</div>Bir hastalığın <b>temel üreme sayısı R₀</b>, hiç bağışık olmayan bir toplumda bir hastanın ortalama kaç kişiye bulaştırdığıdır. Toplumun yeterince büyük bir kısmı bağışık olursa her hasta ortalama birden az kişiye bulaştırır ve salgın sönmeye başlar. Gereken bağışık oran yaklaşık <b>1 − 1/R₀</b>'dır. Kızamığın R₀ değeri yaklaşık 12-18 olduğundan eşik yaklaşık %92-94'tür; bu, kızamık aşılamasında çok yüksek oranın neden gerektiğini açıklar. Yeterli oran sağlandığında aşı olamayanlar (yeni doğanlar, bazı hastalıklar nedeniyle bağışıklığı baskılanmış kişiler) de dolaylı olarak korunur.</div>

  <h3>3.6 Biyoçeşitlilik kavramı</h3>
  <p><b>Biyoçeşitlilik</b> (biyolojik çeşitlilik), belirli bir bölgedeki genlerin, türlerin ve ekosistemlerin çeşitliliği ve bunlar arasındaki ilişkilerin bütünüdür. Üç düzeyde incelenir:</p>
  <div class="grid2">
    <div class="card"><b>Genetik çeşitlilik</b><p>Aynı türün bireyleri arasındaki kalıtsal (gen) farklılıklardır. Elmanın yüzlerce çeşidi, sokak kedilerinin farklı tüy renkleri, insanlarda kan gruplarının farklı olması bu düzeye örnektir. Genetik çeşitliliği yüksek bir popülasyonda bir hastalığa ya da değişen koşullara dayanıklı bireylerin bulunma olasılığı daha yüksektir. Tersine örnek: dünyanın muz ticareti 20. yüzyılın ortasına kadar büyük ölçüde tek bir çeşide (Gros Michel) dayanıyordu; bu çeşidin bitkileri genetik olarak birbirinin kopyası olduğundan bir mantar hastalığı (Panama hastalığı) plantasyonları büyük ölçüde yok etti.</p></div>
    <div class="card"><b>Tür çeşitliliği</b><p>Bir bölgedeki türlerin çeşitliliğidir. İki bileşeni vardır: <b>tür zenginliği</b> (kaç tür var?) ve <b>eşitlik</b> (bireyler türlere ne kadar dengeli dağılmış?). Aynı sayıda tür bulunan iki alandan, bireyleri türlere daha dengeli dağılmış olanın tür çeşitliliği daha yüksektir. Geçen hafta Körfez'de saydığımız hamsi, istavrit, midye, ay denizanası, martı ve yunus bu düzeyin örnekleridir.</p></div>
    <div class="card"><b>Ekosistem çeşitliliği</b><p>Bir bölgedeki farklı ekosistemlerin (yaşam ortamı ve canlı toplulukları) çeşitliliğidir. Kocaeli küçük bir alanda deniz (İzmit Körfezi), tatlı su gölü (Sapanca Gölü), dereler, Kartepe'nin ormanları, çayırlar ve tarım alanlarını bir arada barındırır: her biri farklı türlere ev sahipliği yapar.</p></div>
    <div class="card"><b>Türkiye'de biyoçeşitlilik</b><p>Türkiye üç büyük bitki coğrafyası bölgesinin (Avrupa-Sibirya, Akdeniz, İran-Turan) kesiştiği yerdedir; dağlar, göller, kıyılar ve farklı iklimler bir aradadır. Yaklaşık 12 000 bitki taksonu (tür ve alt tür) bulunur ve bunların yaklaşık üçte biri endemiktir (3.7). Bu zenginliğin neden önemli olduğunu ve nasıl korunacağını H8'de inceleyeceğiz.</p></div>
  </div>
  <div class="sim">
    <h3>Biyoçeşitlilik sayacı</h3>
    <div class="hint">Bir örnek alan seç: 1 m²'lik bir çerçevedeki 40 bitki, türüne göre farklı renk ve biçimle gösterilir. Tür sayısını ve her türün birey sayısını alttaki kutuda gör. "Kendin kur" ile tür sayısını ve en kalabalık (baskın) türün payını kendin ayarla. "Önce kendim sayayım" kutusu işaretliyse sayılar gizlenir; şekilleri sayıp tahminini seç. "Fen lisesi" kutusu Simpson çeşitlilik indeksini ekler. Sayılar örnek amaçlıdır.</div>
    <div class="ctrl" id="bsBtns"></div>
    <div class="ctrl" id="bsCustom">
      <label>Tür sayısı <input type="range" id="bsS" min="1" max="8" step="1" value="4"><output id="bsSo">4</output></label>
      <label>Baskın türün payı <input type="range" id="bsP" min="13" max="100" step="1" value="40"><output id="bsPo">40</output> %</label>
    </div>
    <div class="ctrl"><label><input type="checkbox" id="bsCnt"> Önce kendim sayayım</label><label><input type="checkbox" id="bsSim"> Fen lisesi: Simpson indeksi</label></div>
    <div class="svgwrap"><svg id="bsSvg" viewBox="0 0 420 290" role="img" aria-label="Örnek alandaki bitkiler" style="max-width:640px;margin:auto"></svg></div>
    <div id="bsGuess"></div>
    <div class="readout" id="bsOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Biyoçeşitliliği yalnız "kaç tür var?" sorusunun ölçmediğini. Orman kenarı çayırında 8 tür ve dengeli bir dağılım vardır; mısır tarlasında 4 tür bulunur ama bireylerin %85'i tek türdür (mısır). Kendin kur modunda tür sayısını sabit tutup baskın türün payını artırırsan tür zenginliği değişmez ama alan bir tür tarafından "kaplanır" ve rastgele seçilen iki bitkinin farklı türden olma olasılığı düşer. Simpson indeksi bu olasılığı ölçer: orman kenarı çayırında yaklaşık 0,86, park çiminde 0,41, mısır tarlasında 0,27.</div>
  <div class="box def"><div class="t">Fen lisesi derinliği: Simpson çeşitlilik indeksi</div><b>D = 1 − Σ(nᵢ / N)²</b>. Burada nᵢ bir türün birey sayısı, N toplam birey sayısıdır. Her türün oranının karesi alınıp toplanır; bu toplam, rastgele (geri koyarak) seçilen iki bireyin <em>aynı</em> türden olma olasılığıdır. 1'den çıkarınca <em>farklı</em> türden olma olasılığı bulunur. D, 0 (tek tür) ile 1'e yakın değerler (çok sayıda dengeli tür) arasında değişir. Hem zenginliği hem eşitliği hesaba katar: dört türün her biri 10 bireyse D = 1 − 4 × (0,25)² = 0,75; aynı dört türde bireyler 37-1-1-1 dağılmışsa D ≈ 0,14.</div>

  <h3>3.7 Endemizm</h3>
  <p><b>Endemik tür</b>, doğal olarak yalnız belirli bir coğrafi bölgede yaşayan türdür. Bölge bir ülke, bir dağ, bir ada ya da tek bir göl havzası olabilir: "Türkiye endemiği", "Van Gölü havzası endemiği" gibi. Endemizm, bir bölgedeki endemik türlerin varlığı ve oranıdır.</p>
  <p>Endemik türler en çok <b>yalıtılmış</b> yerlerde görülür: adalarda, yüksek dağlarda, kapalı göl havzalarında. Bu yerlerdeki popülasyonlar çevrelerinden uzun süre ayrı kaldıkları için kendi yollarında evrimleşir. Madagaskar'ın lemurları, Galápagos dev kaplumbağaları ve Avustralya'nın kanguruları bilinen örneklerdir. Türkiye'de Van Gölü'nün tuzlu ve sodalı suyunda yaşayan <b>inci kefali</b> (<em>Alburnus tarichi</em>) yalnız Van Gölü havzasında bulunur.</p>
  <table>
    <tr><th></th><th>Bol (bulunduğu yerde kalabalık)</th><th>Nadir (az sayıda birey)</th></tr>
    <tr><td><b>Endemik</b></td><td>İnci kefali (Van Gölü havzası; her yıl çok sayıda avlanır), kırmızı kanguru (Avustralya)</td><td>Galápagos dev kaplumbağaları (yalnız Galápagos Adaları; sayıları az)</td></tr>
    <tr><td><b>Endemik değil</b></td><td>Kızıl tilki (Kuzey Yarım Küre'nin büyük bölümü), martılar</td><td>Kelaynak (Türkiye'de Birecik çevresinde, ayrıca Fas'ta; dünyada az sayıda)</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: "Endemik = nadir"</div>Endemik bir türün yayılış alanı dardır ama o alanda çok kalabalık olabilir; nadir bir tür ise geniş bir alana az sayıda yayılmış olabilir. "Endemik" nerede yaşadığını, "nadir" kaç bireyi olduğunu anlatır. Ortak noktaları şudur: endemik bir tür yaşadığı tek bölgede yok olursa dünyadan da yok olur.</div>
  <p style="font-size:14px;color:var(--ink2)">Not: Bir türün bir ile ya da küçük bir bölgeye endemik olup olmadığı, bilimsel flora ve fauna çalışmalarıyla belirlenir. Bu pakette yalnız iyi bilinen örnekler verildi; Kocaeli ve çevresinin habitatları gelecek hafta ele alınacak.</p>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Kış, grip ve "bir antibiyotik verin"</h3>
    <p><b>Durum:</b> İzmit'te kasım ayında bir öğrencinin ateşi, öksürüğü ve kas ağrısı var. Telefonda okuduğu bir yorumda "antibiyotik al, iki günde geçer" yazıyor. Eczanede antibiyotik reçetesiz verilmiyor; aile hekimi de grip tanısı koyup dinlenmeyi ve bol sıvı almayı öneriyor, antibiyotik yazmıyor.</p>
    <p><b>Kavramla bağ:</b> Grip etkeni zarflı bir RNA virüsüdür (influenza). Antibiyotiklerin hedefleri (peptidoglikan duvar, bakteri ribozomu, bakteri metabolizması) virüste bulunmaz.</p>
    <p><b>Analiz:</b> Grip virüsü yaklaşık 100 nm, bir bakteri yaklaşık 1 μm boyundadır: virüs on kat küçüktür ama asıl fark boyut değil yapıdır. Virüs, solunum yolu hücrelerinin içinde o hücrelerin ribozomlarıyla çoğalır; antibiyotiğin bu süreçte vuracağı bir hedef yoktur. Antibiyotik içilseydi virüse dokunmayacak, ama bağırsaktaki yararlı bakterileri etkileyecek ve vücuttaki bakteriler arasında dirençli olanların seçilmesine katkı yapacaktı (H3). Türkiye'de antibiyotiklerin reçeteyle satılması bu yüzdendir. Hekim, belirtiler ağırlaşırsa ya da üzerine bakteriyel bir enfeksiyon eklenirse tedaviyi yeniden değerlendirir.</p>
    <p><b>Sonuç:</b> Gripte antibiyotik iyileşmeyi hızlandırmaz. Grip mevsiminde korunmanın yolları aşı (hekimin önerdiği gruplarda), el hijyeni, öksürürken ağzı dirsek içiyle kapatmak ve hastayken kalabalıktan uzak durmaktır.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfakta sabun ve 20 saniye</h3>
    <p><b>Durum:</b> Yemek hazırlamadan önce eller sabunla en az 20 saniye ovuşturularak yıkanıyor. Evdeki biri "sabunun virüsü öldürdüğüne inanmıyorum, virüs canlı bile değil" diyor.</p>
    <p><b>Kavramla bağ:</b> Zarflı virüslerin (grip, SARS-CoV-2) dış katmanı konak hücre zarından gelen bir <b>lipit</b> zarftır; virüs hücreye bu zarftaki proteinlerle tutunur.</p>
    <p><b>Analiz:</b> Sabun molekülünün bir ucu suyu, öteki ucu yağı sever. Yağı seven uçlar lipit zarfın içine girip onu dağıtır; zarfı ve yüzey proteinleri bozulan virüs enfekte etme yeteneğini büyük ölçüde yitirir. Virüsün "canlı" olup olmaması önemli değildir: amaç onu öldürmek değil, yapısını bozup işlevsiz kılmaktır. Ovuşturma ve bol suyla durulama ayrıca virüsleri ve kiri elden mekanik olarak uzaklaştırır. Norovirüs gibi zarfsız virüsler daha dayanıklıdır; alkollü el jeli bunlara karşı sabun ve su kadar etkili değildir. Mide-bağırsak enfeksiyonlarında yemek hazırlayan kişinin elini sabunla yıkaması bu yüzden önemlidir.</p>
    <p><b>Sonuç:</b> Sabunla el yıkama, virüsün en zayıf yapısını (lipit zarfı) hedefler. Bulunabilen her durumda sabun ve su, alkollü jelden önce gelir.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deprem sonrası toplu barınma ve aşı</h3>
    <p><b>Durum:</b> 1999 Marmara (Gölcük) depreminden sonra Kocaeli'de binlerce kişi aylarca çadır kentlerde ve prefabrik konutlarda yaşadı. Afet planlarında temiz su, tuvalet ve aşı hizmetleri önceliklidir.</p>
    <p><b>Kavramla bağ:</b> Kalabalık barınma alanlarında insanlar birbirine yakın yaşar, su ve tuvaleti ortak kullanır; bulaşıcı hastalıkların yayılma olasılığı artar. Toplum bağışıklığı bu yayılmayı sınırlar.</p>
    <p><b>Analiz:</b> Kızamığın R₀ değeri yaklaşık 12-18'dir: hiç bağışık olmayan bir toplumda bir hasta ortalama 12-18 kişiye bulaştırır. Salgının sönmesi için gereken bağışık oran yaklaşık 1 − 1/R₀'dır: R₀ = 12 için 1 − 1/12 ≈ 0,917; R₀ = 18 için 1 − 1/18 ≈ 0,944. Yani toplumun yaklaşık %92-94'ünün bağışık olması gerekir. Aşı oranı bu eşiğin altına düşen bir topluluk, kalabalık bir barınma alanında salgına açık hâle gelir; en çok da aşı olamayan bebekler risk altındadır. Bu yüzden afet sonrasında temiz su ve hijyenin yanında aşı kayıtlarının gözden geçirilmesi de sağlık hizmetlerinin parçasıdır.</p>
    <p><b>Sonuç:</b> Bir kişinin aşısı yalnız kendisini değil, aşı olamayanları da korur. Deprem çantasının yanında ailenin aşı bilgilerine aile hekimliğinden ulaşılabildiğini bilmek de hazırlığın parçasıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Kartepe yolunda bisiklet molası: hangi alan daha çeşitli?</h3>
    <p><b>Durum:</b> Kartepe'ye bisikletle çıkan biri iki yerde mola veriyor: orman kenarındaki bir çayırda ve yol kenarındaki biçilmiş bir çim alanda. İkisinde de 1 m²'lik bir çerçeve bırakıp içindeki çiçekli bitkileri koparmadan, fotoğraflayarak sayıyor (sayılar örnek amaçlıdır).<br>Çayır: 5 tür; 6, 5, 4, 3 ve 2 birey (toplam 20) · Çim alan: 3 tür; 17, 2 ve 1 birey (toplam 20)</p>
    <p><b>Kavramla bağ:</b> Tür çeşitliliğinin iki bileşeni: tür zenginliği ve eşitlik. Simpson indeksi D = 1 − Σ(nᵢ / N)² ikisini birlikte ölçer.</p>
    <p><b>Analiz:</b> Tür zenginliği: çayırda 5, çim alanda 3. Eşitlik: çim alanda bireylerin 17 / 20 = %85'i tek türdür. Simpson: çayırda Σ(nᵢ / N)² = (36 + 25 + 16 + 9 + 4) / 400 = 90 / 400 = 0,225, D = 1 − 0,225 = 0,775. Çim alanda (289 + 4 + 1) / 400 = 294 / 400 = 0,735, D = 0,265. Çayırda rastgele seçilen iki bitkinin farklı türden olma olasılığı yaklaşık %78, çim alanda yaklaşık %27'dir. Biçilen çim alanda düzenli biçme ve ekim birkaç türü öne çıkarmıştır; orman kenarı ise orman ile açık alanın türlerini bir araya getirir.</p>
    <p><b>Sonuç:</b> Çayır hem daha zengin hem daha dengelidir. Tek bir sayım ölçüsüne bakmak yanıltır; bilimsel karşılaştırmada aynı büyüklükte çerçeve ve aynı yöntem kullanılır. Doğada sayım yaparken bitki koparılmaz, fotoğraf ve not yeterlidir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Aşı ve bağışıklık belleği</h3>
    <div class="hint">Üst grafik kandaki antikor düzeyini (göreli birim), alt grafik vücuttaki virüs miktarını (logaritmik ölçek) gösterir; kırmızı kesikli çizgi "belirti eşiği"dir. "Aşı" kutusu 0. günde bir aşı ekler; kaydırıcı virüsle karşılaşılan günü değiştirir; "İkinci karşılaşma" kutusu 40 gün sonra aynı virüsle yeniden karşılaşmayı ekler. Model basitleştirilmiştir: gerçek bağışıklık yanıtında antikorların yanında bağışıklık hücreleri de görev alır; sayılar temsilidir.</div>
    <div class="ctrl">
      <label><input type="checkbox" id="asV"> Aşı (0. gün)</label>
      <label>Virüsle karşılaşma günü <input type="range" id="asT" min="20" max="100" step="5" value="60"><output id="asTo">60</output></label>
      <label><input type="checkbox" id="asR"> İkinci karşılaşma (40 gün sonra)</label>
    </div>
    <div class="svgwrap"><svg id="asSvg" viewBox="0 0 420 270" role="img" aria-label="Antikor düzeyi ve virüs miktarı" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="asOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aşısız bir kişide birincil yanıtın geç başladığını (yaklaşık 5. gün) ve yavaş yükseldiğini: bu sürede virüs her gün ikiye katlanarak belirti eşiğini aşar. Aşıdan sonra ise aynı virüsle karşılaşmada bellek hücreleri sayesinde ikincil yanıt 2. günden itibaren hızla ve yaklaşık 10 kat yüksek bir düzeye çıkar; virüs belirti eşiğine ulaşmadan temizlenir. Hastalığı geçirmek de bellek bırakır (ikinci karşılaşma kutusu), ama bunun bedeli hastalığın kendisidir; aşı aynı belleği hastalık geçirmeden kazandırır. Antikorların zamanla azalması da görülür: bazı aşıların tekrar dozlarının nedeni budur.</div>
  <div class="sim">
    <h3>Toplum bağışıklığı</h3>
    <div class="hint">Her daire bir kişidir (400 kişi). Mavi: aşılı; gri: duyarlı; kırmızı: hasta; turuncu: iyileşmiş. Halkalı daireler aşı olamayan 20 kişidir (bebek ya da bağışıklığı baskılanmış). Aşılama oranını ve R₀'ı ayarla, sonra "Salgını başlat" ile bir hastanın topluma girmesini izle. Her adımda her hasta rastgele R₀ kişiyle etkili temas kurar; temas edilen kişi duyarlıysa hastalanır. "Yeni nüfus" aynı ayarlarla farklı bir rastgele dağılım üretir. Modelde aşı tam koruma sağlar; gerçek aşıların koruma oranı %100 değildir.</div>
    <div class="ctrl">
      <label>Aşılama oranı <input type="range" id="tbC" min="0" max="95" step="5" value="50"><output id="tbCo">50</output> %</label>
      <label>R₀ <input type="range" id="tbR" min="2" max="10" step="1" value="4"><output id="tbRo">4</output></label>
    </div>
    <div class="ctrl"><button id="tbPlay">▶ Salgını başlat</button><button id="tbNew" class="alt">Yeni nüfus</button></div>
    <div class="svgwrap"><svg id="tbSvg" viewBox="0 0 400 430" role="img" aria-label="Toplum bağışıklığı modeli" style="max-width:460px;margin:auto"></svg></div>
    <div class="readout" id="tbOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aşılama oranı 1 − 1/R₀ eşiğinin altındayken tek bir hastanın topluma girmesinin büyük bir salgına dönüşebildiğini; eşiğin üstünde ise hastalığın birkaç kişide sönmeye eğilimli olduğunu. Eşiğin üstünde halkalı dairelerin (aşı olamayanların) da çoğunlukla hastalanmaması toplum bağışıklığıdır: onları çevrelerindeki aşılı kişiler korur. R₀ büyüdükçe eşik yükselir: R₀ = 4 için %75, R₀ = 10 için %90. Rastgelelik nedeniyle aynı ayarlar farklı sonuçlar verebilir; eşiğin çevresinde "Yeni nüfus" ile birkaç kez dene.</div>
  <div class="sim">
    <h3>Doğru mu, yanlış mı?</h3>
    <div class="hint">12 iddia; her biri için karar ver. Bazıları sınav çeldiricisi, bazıları gündelik yanılgı.</div>
    <div id="efgame"></div>
    <div class="ctrl"><button id="efReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Virüs ve biyoçeşitlilik yanılgılarının çoğunun bir kavramı başka bir kavramla karıştırmaktan doğduğunu: virüsü küçük bir bakteri sanmak (antibiyotik, ribozom), aşıyı ilaç ya da genetik müdahale sanmak, "endemik" ile "nadir"i, "tür sayısı" ile "biyoçeşitlilik"i eş tutmak.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Çoğalma döngüsü simülasyonunda litik ve lizogenik döngülerin 3. basamaklarını karşılaştır. Hangisinde bakteri hayatta kalır, faj DNA'sı nerede durur? &nbsp; 2) Aşı simülasyonunda aşı kutusu kapalıyken ve açıkken virüs eğrisinin en yüksek değerini karşılaştır. Karşılaşma gününü 100'e kaydırınca aşılı kişide antikor düzeyi neden düşmüş olduğu hâlde yine belirti görülmüyor? &nbsp; 3) Toplum bağışıklığında R₀ = 4 iken aşılama oranını %50, %70 ve %80 yap. Halkalı dairelerden kaçı hastalanıyor? &nbsp; 4) Biyoçeşitlilik sayacında "Kendin kur" ile 4 tür seç; baskın türün payını %25'ten %85'e çıkar. Tür zenginliği ve Simpson indeksi nasıl değişiyor?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Bir yapı için şu özellikler veriliyor: çapı yaklaşık 100 nm; protein bir kılıfın içinde RNA taşıyor; ribozomu yok; yalnız canlı hücrelerin içinde çoğalıyor; hücre dışında kristal hâline getirilebiliyor. Bu yapı bir bakteri olabilir mi? Üç üst âlemden hangisine konur?</h3>
    <ol class="steps"><li>Bakteri olamaz: bakteri bir prokaryot <b>hücredir</b>; hücre zarı, sitoplazması, ribozomu, kendi metabolizması vardır ve ikiye bölünerek çoğalır. Verilen yapının ribozomu ve metabolizması yoktur, yalnız konak hücrede çoğalır: bir <b>virüstür</b>.<div class="why">Ayırt edici ölçüt boyut değil hücre yapısıdır. Boyut yalnız bir ipucudur: bakterilerin çoğu 1-5 μm, virüslerin çoğu 20-300 nm'dir.</div></li><li>Hiçbirine: üç üst âlem (Bakteri, Arke, Ökarya) hücreli canlıları sınıflandırır. Virüsler hücre yapısında olmadığı için bu sistemin dışında, kendi sistemleriyle sınıflandırılır.<div class="why">Kristallenebilmek, virüsün hücre dışında hiçbir yaşamsal etkinlik göstermeyen bir parçacık olduğunu vurgular.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Grip virüsünde protein bir kapsit, RNA genom ve dışta lipit bir zarf bulunur. Çocuk felci virüsünde ise kapsit ve RNA genom vardır, zarf yoktur. (a) Her virüste mutlaka bulunan yapılar hangileridir? (b) Grip virüsünün zarfı nereden gelir? (c) Sabunla el yıkama hangisine karşı daha etkilidir?</h3>
    <ol class="steps"><li>(a) <b>Kapsit ve genom</b> (DNA ya da RNA). Zarf yalnız bazı virüslerde bulunur.<div class="why">Kapsit genomu korur ve hücreye taşır; genom yeni virüslerin tarifidir. İkisi olmadan virüs olmaz.</div></li><li>(b) Virüs hücreden tomurcuklanarak çıkarken <b>konak hücrenin zarından</b> bir parça alır; zarfın lipitleri konaktan, içindeki glikoproteinler virüsten gelir.<div class="why">Zarflı virüs çıkarken hücreyi hemen patlatmak zorunda değildir.</div></li><li>(c) Sabun lipit zarfı dağıttığı için <b>zarflı</b> grip virüsüne karşı daha etkilidir. Zarfsız virüsler daha dayanıklıdır; onlara karşı ovuşturup bol suyla durulamak (mekanik uzaklaştırma) önemlidir.<div class="why">Sabun virüsü "öldürmez"; yapısını bozar. Hedef, virüsün tutunmak için kullandığı zarf ve yüzey proteinleridir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir bakteriyofaj bir bakteriyi enfekte ediyor. Bir litik döngü yaklaşık 30 dakika sürüyor ve her bakteriden 100 yeni faj çıkıyor (değerler örnek amaçlıdır). Çevrede yeterince bakteri olduğu ve her yeni fajın yeni bir bakteriyi enfekte ettiği varsayılırsa (a) 90 dakika sonunda kaç faj olur? (b) Aynı sürede 20 dakikada bir bölünen tek bir bakteriden kaç bakteri oluşur? (c) Lizogenik döngüde 90 dakika sonra faj sayısı ne olurdu?</h3>
    <ol class="steps"><li>(a) 90 / 30 = 3 döngü. 1 → 100 → 100² = 10⁴ → 100³ = <b>10⁶ faj</b>.<div class="why">Her döngüde sayı 100 ile çarpılır: üslü büyüme (Matematik H1). Döngü sayısı üsse, patlama büyüklüğü tabana karşılık gelir.</div></li><li>(b) 90 dakikada 20 dakikalık 4 tam bölünme sığar (80 dakika): 2⁴ = <b>16 bakteri</b>. Faj sayısı bakteri sayısının 10⁶ / 16 = 62 500 katıdır.<div class="why">Bakteri her bölünmede yalnız 2 katına çıkar; faj her döngüde 100 katına. Bir faj salgını bir bakteri kültürünü bu yüzden saatler içinde temizleyebilir.</div></li><li>(c) Lizogenik döngüde yeni faj üretilmez: faj DNA'sı profaj olarak bakteri kromozomuna katılır ve bakteri bölündükçe çoğalır. 90 dakikada <b>yeni serbest faj yoktur</b>, ama profaj taşıyan bakteri sayısı bakteriler gibi 16'ya çıkabilir.<div class="why">Lizogenik döngüde virüs "sayıca" değil, konağının içinde "kopya olarak" çoğalır. Bir uyarı gelince bu 16 bakterinin her biri litik döngüye geçebilir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Aşağıdaki durumları biyoçeşitliliğin düzeyine göre sınıflandır ve son durumu değerlendir. (1) Bir köyde aynı fasulye türünün yaprak bitine dayanıklı ve dayanıksız yerel çeşitleri ekiliyor. (2) Kocaeli'de deniz, göl, dere, orman ve çayır ekosistemleri bir arada bulunuyor. (3) Sapanca Gölü'nde balık, kuş, iki yaşamlı ve sürüngen türleri sayılıyor. (4) Bir öğrenci "inci kefali çok avlandığına göre endemik olamaz" diyor.</h3>
    <ol class="steps"><li>(1) <b>Genetik çeşitlilik</b>: aynı türün bireyleri arasındaki kalıtsal farklar. (2) <b>Ekosistem çeşitliliği</b>: farklı yaşam ortamları ve toplulukları. (3) <b>Tür çeşitliliği</b>: bir ekosistemdeki türlerin sayısı ve dağılımı.<div class="why">Anahtar soru: karşılaştırılan şey aynı türün bireyleri mi (genetik), farklı türler mi (tür), farklı ekosistemler mi (ekosistem)?</div></li><li>(4) Yanlış: endemik olmak bir türün <b>nerede</b> yaşadığıyla ilgilidir, <b>kaç bireyi</b> olduğuyla değil. İnci kefali doğal olarak yalnız Van Gölü havzasında yaşar: endemiktir. Orada çok sayıda bulunması bunu değiştirmez.<div class="why">Endemik ≠ nadir. Ama yayılış alanı dar olduğu için, o tek havzada olacak bir değişiklik türün tamamını etkiler; bu yüzden avlanması kurallara bağlıdır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · İki göl kıyısında 40'ar kuş sayılıyor; ikisinde de 4 tür var (değerler örnek amaçlıdır). A gölü: 10, 10, 10, 10. B gölü: 37, 1, 1, 1. (a) Tür zenginliklerini karşılaştır. (b) Simpson indeksini (D = 1 − Σ(nᵢ / N)²) hesapla. (c) Hangi göl daha çeşitlidir ve neden?</h3>
    <ol class="steps"><li>(a) İkisinde de <b>4 tür</b>: tür zenginlikleri eşit.<div class="why">Tür zenginliği yalnız tür sayısıdır; bireylerin dağılımını göstermez.</div></li><li>(b) A: her tür 10 / 40 = 0,25; Σ = 4 × 0,0625 = 0,25; D = 1 − 0,25 = <b>0,75</b>. B: (37 / 40)² + 3 × (1 / 40)² = (1369 + 3) / 1600 = 0,8575; D = 1 − 0,8575 ≈ <b>0,14</b>.<div class="why">Sık yapılan hata 1'den çıkarmayı unutmaktır: Σ(nᵢ / N)² "iki bireyin aynı türden olma" olasılığıdır; çeşitlilik bunun tümleyenidir.</div></li><li>(c) <b>A gölü</b> daha çeşitlidir: bireyler türlere eşit dağılmıştır. B'de bir tür alanı kaplamıştır; rastgele iki kuştan ikisinin de aynı türden olma olasılığı yaklaşık %86'dır.<div class="why">Eşitlik düşükse az bireyli türler küçük bir değişiklikte kolayca kaybolabilir. Bu yüzden ekologlar zenginlik ile eşitliği birlikte ölçer.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Toplum bağışıklığı eşiği yaklaşık 1 − 1/R₀ ile hesaplanır. (a) R₀ = 3 olan bir hastalık ve R₀ = 15 olan kızamık için eşikleri bul. (b) İki doz kızamık aşısının koruma oranı yaklaşık %97 ise aşılanması gereken oran nedir? (c) Neden eşiğin altına düşen küçük bir topluluk büyük bir şehirde bile salgın yaşayabilir?</h3>
    <ol class="steps"><li>(a) R₀ = 3: 1 − 1/3 ≈ 0,667 → yaklaşık <b>%67</b>. Kızamık: 1 − 1/15 ≈ 0,933 → yaklaşık <b>%93</b>.<div class="why">R₀ büyüdükçe 1/R₀ küçülür ve eşik %100'e yaklaşır. Bulaşıcılığı çok yüksek hastalıklarda eşiğin çok yüksek olmasının nedeni budur.</div></li><li>(b) Aşılananların yalnız %97'si bağışık olur: gereken aşılama oranı 0,933 / 0,97 ≈ 0,962 → yaklaşık <b>%96</b>.<div class="why">Bağışık oran = aşılama oranı × aşının koruma oranı. Eşiği yakalamak için bölme yapılır; çarpmak (0,933 × 0,97) gereken oranı yanlışlıkla düşürür.</div></li><li>(c) Bulaşma, insanların birbirine temas ettiği topluluklar içinde olur. Şehrin ortalaması eşiğin üstünde olsa bile aşılama oranı düşük bir okul, yurt ya da mahalle kendi içinde eşiğin altındadır ve oraya giren tek bir hasta orada yayılabilir.<div class="why">Model ortalamayla çalışır; gerçek toplumlar kümelerden oluşur. Bu yüzden aşılamada her topluluğun ayrı ayrı yüksek orana ulaşması hedeflenir.</div></li></ol></div>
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
    <div class="card"><b>Virüs: yapı ve yeri</b>Hücresiz; ribozom ve metabolizma yok; yalnız konak hücrede çoğalır (zorunlu hücre içi parazit). Çoğu 20-300 nm. Her virüste kapsit (protein) + genom (DNA ya da RNA, biri); bazılarında konak zarından gelen lipit zarf. Yüzey proteini–reseptör uyumu konak özgüllüğünü belirler. Üç üst âlemin dışında. RNA virüsleri hızlı mutasyon; retrovirüste ters transkriptaz (RNA → DNA).</div>
    <div class="card"><b>Çoğalma döngüleri</b>Tutunma → giriş → kopyalama ve sentez (konağın ribozomlarıyla) → birleşme → çıkış. Litik: hücre patlar, çok sayıda yeni faj. Lizogenik: faj DNA'sı kromozoma katılır (profaj), bakteriyle birlikte bölünür; uyarıyla litiğe geçer. Zarflı virüs tomurcuklanır. Çoğalma üslü: 100 virüs/hücre, 3 döngü → 10⁶.</div>
    <div class="card"><b>Antibiyotik, antiviral, aşı</b>Antibiyotik bakteri duvarı, ribozomu ve metabolizmasını hedefler: virüste yok, etkisiz; gereksiz kullanım direnç seçer. Antiviral virüse özgü basamakları (giriş, virüs enzimi, çıkış) hedefler; az sayıda ve çoğu virüse özgü. Aşı antijeni hastalıksız tanıtır; bellek hücreleri sayesinde ikincil yanıt hızlı ve güçlü. Toplum bağışıklığı eşiği ≈ 1 − 1/R₀.</div>
    <div class="card"><b>Biyoçeşitlilik ve endemizm</b>Üç düzey: genetik (aynı türün bireyleri arası), tür (zenginlik + eşitlik), ekosistem (farklı yaşam ortamları). Simpson D = 1 − Σ(nᵢ / N)². Endemik: doğal olarak yalnız belirli bir bölgede yaşar (inci kefali: Van Gölü havzası). Endemik ≠ nadir. Yalıtılmış yerlerde (ada, dağ, kapalı göl) endemizm yüksek; Türkiye'de bitki taksonlarının yaklaşık üçte biri endemik.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Virüsü "çok küçük bir bakteri" sanmak: fark boyutta değil yapıdadır; virüsün hücresi, ribozomu ve metabolizması yoktur, ikiye bölünmez.</li>
    <li>Gripte ya da soğuk algınlığında antibiyotik beklemek: antibiyotiğin hedefi virüste yoktur. Antibiyotik virüsü "dirençli" de yapmaz; direnç bakterilerde seçilir.</li>
    <li>Zarfı her virüste var sanmak ya da bir virüste DNA ve RNA'nın birlikte bulunduğunu düşünmek: her virüste kapsit ve tek tip genom vardır; zarf yalnız bazılarında ve konak zarından gelir.</li>
    <li>"Endemik = nadir" demek: endemik nerede yaşadığını, nadir kaç birey olduğunu anlatır; inci kefali endemiktir ama kalabalıktır.</li>
    <li>Biyoçeşitliliği yalnız tür sayısı sanmak: aynı tür sayısında eşitlik farklı olabilir; genetik ve ekosistem düzeyleri de biyoçeşitliliktir. Simpson hesabında 1'den çıkarmayı unutmak da bu hatanın sayısal biçimidir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta biyoçeşitliliği tanımladık ve ölçtük. <b>Hafta 8 · Biyoçeşitliliğin önemi ve korunması</b>'nda şu sorulara geçeceğiz: Bir orman, bir göl ya da bir çayır bize hangi "hizmetleri" sunar? Türkiye neden biyoçeşitlilik bakımından öne çıkan bir ülkedir? Sapanca Gölü, İzmit Körfezi ve Kartepe ormanları hangi tehditlerle karşı karşıyadır ve türler nasıl korunur? Bu haftanın biyoçeşitlilik sayacını ve Kocaeli'nin ekosistem listesini aklında tut; gelecek hafta onlara "bir tür yok olursa ne olur?" sorusuyla döneceğiz.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> İzmit Körfezi kıyısında yunus, karabatak, hamsi ve yengeç gözleniyor. Bu hayvanlarla ilgili hangisi doğrudur?',"o":['Yunus ve karabatak sabit, hamsi ve yengeç değişken vücut sıcaklıklıdır','Yunus suda yaşadığı için solungaçla solur ve balıklar sınıfında yer alır','Yengeç bir yumuşakçadır; kitin dış iskeleti ve eklemli bacakları yoktur','Karabatak ve hamsi omurgasızdır; yunus ile yengeç ise omurgalı hayvanlardır'],"a":0,"e":'Yunus (memeli) ve karabatak (kuş) sabit, hamsi (balık) ve yengeç (eklem bacaklı) değişken vücut sıcaklıklıdır (H6). Yunus akciğerle solur; yengeç kitin dış iskeletli bir kabukludur; yengeç dışındakilerin hepsi omurgalıdır. Bu hafta: Körfez\'deki bu türler biyoçeşitliliğin "tür" düzeyinin örnekleridir.'},
 {"s":'<span class="tag">2 hafta önce</span> Ekmek mayası tek hücreli bir canlıdır. Mayanın bakteriler arasında değil mantarlar âleminde yer almasının nedeni hangisidir?',"o":['Zarla çevrili çekirdeği ve kitin içeren hücre duvarı olan ökaryot bir hücredir','Hücre duvarında peptidoglikan bulunan, çekirdeksiz bir prokaryot hücredir','Kloroplastlarıyla fotosentez yapar ve besinini nişasta olarak depolar','Hücresi yoktur; yalnızca başka bir canlının hücresinin içinde çoğalabilir'],"a":0,"e":'Maya tek hücreli ama ökaryot bir mantardır: çekirdeği, mitokondrisi ve kitin içeren duvarı vardır (H5). Peptidoglikan bakterilere özgüdür; fotosentez mantarlarda yoktur. Son seçenek bu haftanın konusunu, virüsü tanımlar: virüsler hiçbir âleme konmaz.'},
 {"s":'<span class="tag">4 hafta önce</span> Aşağıdakilerden hangisi bir bakteri hücresinde bulunmaz?',"o":['Zarla çevrili çekirdek','Ribozom','Hücre zarı','Halkasal DNA'],"a":0,"e":'Bakteri prokaryottur: DNA\'sı sitoplazmada, zarla çevrili bir çekirdek olmadan bulunur (H3). Ribozom, hücre zarı ve halkasal DNA bakteride vardır. Antibiyotikler bakteri ribozomunu ve peptidoglikan duvarını hedefler; bu hafta göreceğimiz gibi virüslerde bunların hiçbiri yoktur.'}]

QUIZ_L=[
 {"s":'Aşağıdakilerden hangisi bütün virüslerde bulunur?',"o":['Protein kapsit ve onun içinde DNA ya da RNA olan bir genom','Konak hücre zarından alınmış lipit zarf ve onun üzerindeki proteinler','Kendi proteinlerini üreten ribozomlar ve enerji sağlayan ATP üretim sistemi','Peptidoglikan bir duvar ve içinde hem DNA hem RNA taşıyan bir sitoplazma'],"a":0,"e":'Her virüste bir protein kapsit ve tek tip bir genom (DNA ya da RNA) bulunur. Lipit zarf yalnız bazı virüslerde vardır. Virüslerin ribozomu, ATP üretim sistemi, sitoplazması ve peptidoglikan duvarı yoktur.'},
 {"s":'Çocukken su çiçeği geçirmiş bir kişide yıllar sonra zona hastalığı görülüyor. Zonaya su çiçeği virüsü yol açar. Bunun açıklaması hangisidir?',"o":['Virüs yıllarca sessiz kalmış, sonra yeniden etkinleşmiştir','Kişi su çiçeğine karşı hiç bağışıklık kazanmamıştır','Virüs yıllar boyunca hücreleri sürekli patlatarak çoğalmaya devam etmiştir','Bağışıklık belleği virüsü saklamış ve yıllar sonra kana salmıştır'],"a":0,"e":'Bazı insan virüsleri hücrede uzun süre sessiz kalabilir: su çiçeği virüsü yıllar sonra etkinleşerek zonaya yol açar; lizogenik döngüdeki faja benzer bir bekleme durumudur. Litik döngü hücreyi hemen patlatır; yıllarca belirtisiz sürmez. Su çiçeği geçiren kişi bağışıklık kazanır; zona yeni bir bulaşma değildir. Bağışıklık belleği virüsü saklamaz, tanır.'},
 {"s":'Bir bahçedeki elma ağaçlarının hepsi aynı türdendir; ama bazılarının meyvesi kırmızı ve ekşi, bazılarınınki sarı ve tatlıdır; bazıları bir mantar hastalığına dayanıklıdır. Bu farklılıklar biyoçeşitliliğin hangi düzeyine örnektir?',"o":['Genetik çeşitlilik','Tür çeşitliliği','Ekosistem çeşitliliği','Endemizm'],"a":0,"e":'Aynı türün bireyleri arasındaki kalıtsal farklar genetik çeşitliliktir. Tür çeşitliliği farklı türleri, ekosistem çeşitliliği farklı yaşam ortamlarını karşılaştırır. Endemizm bir türün yalnız belirli bir bölgede yaşamasıdır.'},
 {"s":'Endemik tür için hangi tanım doğrudur?',"o":['Doğal olarak yalnız belirli bir coğrafi bölgede yaşayan tür','Sayısı çok azalmış ve yok olma tehlikesi altında bulunan her tür','İnsanlar tarafından başka bir bölgeden getirilip yerleştirilmiş tür','Dünyanın hemen her bölgesinde doğal olarak yaygın bulunan tür'],"a":0,"e":'Endemik, bir türün yayılış alanıyla ilgilidir: doğal olarak yalnız belirli bir bölgede yaşar. Sayısı azalmış tür nadir ya da tehlike altındaki türdür; bunlar endemik olabilir de olmayabilir de. İnsanların taşıdığı tür yabancı türdür; her yerde yaygın tür endemiğin tersidir.'},
 {"tag":'bağlam',"s":'Kasım ayında ateş, öksürük ve kas ağrısıyla aile hekimine giden bir öğrenciye hekim grip tanısı koyuyor; dinlenmeyi ve bol sıvı almayı öneriyor, antibiyotik yazmıyor. Öğrenci "antibiyotik daha çabuk iyileştirirdi" diye düşünüyor. Hangi açıklama bilimsel olarak doğrudur?',"o":['Grip etkeni bir virüstür; antibiyotik ona etki etmez ve gereksiz kullanım bakterilerde direnç seçer','Grip etkeni bir bakteridir; ancak hastalık kendiliğinden geçtiği için hekim antibiyotiği gereksiz bulmuştur','Antibiyotik grip virüsünü öldürür; hekim onu yalnızca olası yan etkilerinden kaçınmak için yazmamıştır','Antibiyotik grip virüsünü antibiyotiğe dirençli hâle getirir; bu yüzden gripte kullanılması önerilmez'],"a":0,"e":'Grip etkeni bir RNA virüsüdür (influenza). Antibiyotiğin hedefleri virüste bulunmaz; gereksiz antibiyotik vücuttaki bakteriler arasında dirençli olanların seçilmesine katkı yapar. Antibiyotik virüsü öldürmez ve virüsü dirençli yapmaz; direnç bakterilerde seçilir.'},
 {"s":'Bir bakteriyofajın DNA\'sı bakterinin kromozomuna katılıyor. Bakteri patlamıyor; bölündükçe faj DNA\'sı da kopyalanıp yavru hücrelere geçiyor. Bu süreçle ilgili hangisi doğrudur?',"o":['Lizogenik döngüdür; profaj bir uyarıyla ayrılıp litik döngüyü başlatabilir','Litik döngüdür; yeni fajlar birleşir ve hücreyi hemen patlatarak dışarı çıkar','Faj DNA\'sı kromozoma katıldığı için bakteri artık bir virüse dönüşmüştür','Faj bu sırada bakterinin ribozomlarını kullanmadan kendi enzimleriyle protein üretir'],"a":0,"e":'Faj DNA\'sının bakteri kromozomuna katılıp (profaj) bakteriyle birlikte bölünmesi lizogenik döngüdür; UV ışını gibi bir uyarı profajın ayrılıp litik döngüyü başlatmasına yol açabilir. Litik döngüde hücre patlar. Bakteri hücre olmayı sürdürür; faj proteinleri her zaman konağın ribozomlarında üretilir.'},
 {"tag":'bağlam',"s":'Mutfakta yemek hazırlamadan önce eller sabunla en az 20 saniye ovuşturularak yıkanıyor. Sabunun grip virüsü gibi zarflı virüsleri etkisiz hâle getirmesinin nedeni hangisidir?',"o":['Sabun, konak hücre zarından gelen lipit zarfı dağıtır; zarfı bozulan virüs enfekte etme yeteneğini büyük ölçüde yitirir','Sabun, virüsün peptidoglikan hücre duvarını yıkar ve virüs ozmotik basınç nedeniyle patlar','Sabun, virüsün ribozomlarını durdurarak onun yeni proteinler üretmesini engeller','Sabun, virüsün genomundaki RNA\'yı DNA\'ya çevirerek virüsü zararsız hâle getirir'],"a":0,"e":'Zarflı virüslerin dış katmanı konak zarından gelen bir lipit çift katmandır; sabun molekülleri bu katmanı dağıtır ve zarftaki tutunma proteinleri işlevini yitirir. Virüslerde duvar ve ribozom yoktur; sabun RNA\'yı DNA\'ya çeviremez (bunu yalnız retrovirüslerin ters transkriptazı konak hücrede yapar).'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Bir kişinin kanında bir virüse karşı antikor düzeyi (göreli birim) ölçülüyor. Aşıdan sonra antikorlar 5. günden itibaren yükselip 14. günde 1 birimle en yüksek düzeye çıkıyor, sonra yavaşça azalıyor. Aylar sonra aynı virüsle karşılaşınca antikorlar 2. günden itibaren yükselip 7. günde 10 birime çıkıyor ve kişi hastalanmıyor.<br>Bu farkın en iyi açıklaması hangisidir?',"o":['Aşı bellek hücreleri oluşturmuştur; aynı antijen yeniden görülünce yanıt daha hızlı ve güçlü olur','Aşıyla oluşan antikorlar aylar boyunca hiç azalmadan kanda en yüksek düzeyde kalmıştır','İkinci karşılaşmada virüs, aşıdaki virüs tarafından zayıflatıldığı için daha az çoğalabilmiştir','Aşı kişinin DNA\'sını değiştirmiş ve hücrelerini virüse karşı tamamen geçirimsiz hâle getirmiştir'],"a":0,"e":'İkincil yanıtın daha erken başlaması (2. gün) ve yaklaşık 10 kat yüksek olması bellek hücrelerinin işidir. Verilere göre antikorlar zamanla azalmıştır; aşı virüsü zayıflatmaz ve DNA\'yı değiştirmez; hücreleri geçirimsiz yapmaz.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> İnci kefali (<i>Alburnus tarichi</i>) doğal olarak yalnız Van Gölü havzasında yaşayan bir balıktır. Gölün tuzlu ve sodalı suyunda yaşar, üremek için gölü besleyen tatlı su derelerine göç eder; her yıl çok sayıda inci kefali avlanır.<br>Bu balıkla ilgili hangi yargı doğrudur?',"o":['Endemik bir türdür; endemik olmak bir türün mutlaka nadir olduğu anlamına gelmez','Çok sayıda bireyi olduğu için endemik sayılamaz; çünkü endemik türlerin hepsi nadirdir','Van Gölü\'ne başka bir bölgeden getirildiği için endemik tür olarak adlandırılmaktadır','Hem gölde hem derelerde yaşadığı için endemik değildir, dünyaya yayılmış bir türdür'],"a":0,"e":'Endemik olmak yayılış alanıyla ilgilidir: inci kefali doğal olarak yalnız Van Gölü havzasında yaşar. Kalabalık olması endemikliğini değiştirmez (endemik ≠ nadir). Dışarıdan getirilmiş tür endemik değil yabancı türdür; göl ve derelerin ikisi de aynı havzadadır.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Simpson çeşitlilik indeksi D = 1 − Σ(nᵢ/N)² bağıntısıyla hesaplanır (nᵢ: bir türün birey sayısı, N: toplam birey sayısı); D büyüdükçe çeşitlilik artar.<br>Kartepe yolunda iki alanda 1 m²\'lik çerçevede çiçekli bitkiler sayılıyor (değerler örnek amaçlıdır):<br>Orman kenarı: 5 tür, her birinden 4 birey (N = 20)<br>Tarla kenarı: 5 tür; bir türden 16, diğer dördünden 1\'er birey (N = 20)<br>Hangi yargı doğrudur?',"o":['Tür zenginlikleri eşittir; orman kenarında D = 0,80, tarla kenarında D = 0,35 olduğundan orman kenarı daha çeşitlidir','İki alanda tür sayısı da toplam birey sayısı da aynı olduğu için iki alanın tür çeşitliliği de birbirine eşittir','Orman kenarında D = 0,20, tarla kenarında D = 0,65 olduğundan tarla kenarının tür çeşitliliği daha yüksektir','Tarla kenarındaki baskın tür çok sayıda birey içerdiği için tarla kenarının tür çeşitliliği orman kenarından yüksektir'],"a":0,"e":'Orman kenarı: 1 − 5 × (4/20)² = 1 − 0,20 = 0,80. Tarla kenarı: 1 − [(16/20)² + 4 × (1/20)²] = 1 − (256 + 4)/400 = 1 − 0,65 = 0,35. Zenginlik eşit (5 tür) ama eşitlik orman kenarında yüksek. 0,20 ve 0,65, 1\'den çıkarmayı unutunca bulunan değerlerdir.'},
 {"s":'<b>Bilgi:</b> Bir hastalığın temel üreme sayısı R₀, hiç bağışık olmayan bir toplumda bir hastanın ortalama kaç kişiye bulaştırdığını gösterir. Salgının yayılmasını durdurmak için gereken bağışık kişi oranı yaklaşık 1 − 1/R₀ bağıntısıyla hesaplanır.<br>R₀ = 5 olan bir hastalık için aşağıdakilerden hangisi doğrudur?',"o":['Toplumun en az %80\'i bağışık olmalıdır; aşının koruma oranı %90 ise aşılanması gereken oran yaklaşık %89\'dur','Toplumun %20\'sinin bağışık olması yeterlidir; çünkü her hasta ortalama olarak yalnızca 5 kişiye bulaştırır','Eşik %80\'dir; aşının koruma oranı %90 ise aşılanması gereken oran 0,80 × 0,90 = %72\'ye düşer','Salgını durdurmanın tek yolu toplumun %100\'ünü aşılamaktır; bundan düşük oranlar hiçbir koruma sağlamaz'],"a":0,"e":'1 − 1/5 = 0,80. Aşılananların yalnız %90\'ı bağışık olacağından gereken aşılama oranı 0,80 / 0,90 ≈ 0,89. %20 değeri 1/R₀\'dır (eşik değil); 0,80 × 0,90 çarpımı gereken oranı yanlışlıkla düşürür. Eşiğin üstünde salgın sönmeye eğilimlidir; %100 şart değildir.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Kuduz, kuduz virüsünün (zarflı bir RNA virüsü) ısırık ya da tırmalamayla bulaştığı, belirtiler başladıktan sonra neredeyse her zaman ölümle sonuçlanan bir hastalıktır. Virüs yaradan sinirler boyunca yavaş ilerler; belirtilerin başlaması genellikle birkaç hafta ile birkaç ay arasında sürer.<br>Kartepe yolunda bisiklet süren birini sahipsiz bir köpek bacağından ısırıyor. Yara hemen bol su ve sabunla yıkanıyor, kişi vakit kaybetmeden sağlık kuruluşuna başvuruyor ve hekim aşı uygulamasına başlıyor. Isırıktan <i>sonra</i> yapılan aşının koruyabilmesinin en iyi açıklaması hangisidir?',"o":['Virüs beyne ulaşmadan aşının uyardığı bağışıklık yanıtı gelişir ve virüsü etkisiz hâle getirir','Aşı, bir antibiyotik gibi virüsün ribozomlarını durdurarak onun çoğalmasını hemen engeller','Aşı yalnızca sonraki ısırıklara karşı korur; ilk ısırıkla giren virüse karşı hiçbir etkisi yoktur','Aşı, virüsün genomunu hücrelerin DNA\'sından ayırarak virüsü yapısal olarak hemen yok eder'],"a":0,"e":'Kuduzda virüsün sinir sistemine ulaşması uzun sürdüğü için, temastan hemen sonra başlanan aşı bu sürede antikor ve bellek yanıtını geliştirir. Gerekirse hekim hazır antikor içeren serum da uygular. Virüsün ribozomu yoktur; aşı ilaç gibi doğrudan etki etmez ve DNA ile ilgisi yoktur.'},
 {"open":True,"s":'Bir arkadaşın "Virüsler çok küçük bakterilerdir; bu yüzden güçlü bir antibiyotik onları da öldürür" diyor. (a) Bu ifadedeki iki yanlışı yapı ve çoğalma bakımından açıkla. (b) Antiviral ilaçların neyi hedeflediğini ve neden antibiyotiklerden daha az sayıda olduğunu yaz.',"ans":'(a) Birinci yanlış: virüs bakteri değildir; hücre yapısı, ribozomu, metabolizması yoktur; yalnız kapsit ve tek tip genomdan (DNA ya da RNA; bazılarında zarf) oluşur ve ikiye bölünmez, yalnız konak hücrenin içinde konağın ribozomları ve ATP\'siyle parçaları üretilip birleştirilerek çoğalır. İkinci yanlış: antibiyotiğin etkisi "gücüne" değil hedefine bağlıdır; hedefleri (peptidoglikan duvar, bakteri ribozomu, bakteriye özgü enzimler) virüste olmadığı için en güçlü antibiyotik de virüse etki etmez; gereksiz kullanım bakterilerde direnç seçer. (b) Antiviraller virüse özgü basamakları hedefler: tutunma ya da giriş, virüse özgü enzimler (ör. ters transkriptaz), yeni virüslerin çıkışı. Virüs konak hücrenin kendi düzeneğini kullandığı için virüsü durdururken konağa zarar vermemek zordur; bu yüzden antiviraller azdır ve çoğu belirli bir virüse özgüdür.',"e":'İki yanlışın (yapı/çoğalma ve hedef) doğru açıklanması + antiviral hedeflerinden en az biri + "konak düzeneğini kullanma" gerekçesi beklenir.'},
 {"open":True,"s":'Kocaeli ve çevresinden ya da günlük yaşamdan örneklerle biyoçeşitliliğin üç düzeyini (genetik, tür, ekosistem) birer cümleyle açıkla. Ardından "Endemik tür nadir türdür" ifadesini bir örnekle değerlendir.',"ans":'Genetik çeşitlilik: aynı türün bireyleri arasındaki kalıtsal farklardır (ör. aynı elma türünün farklı renk ve tatta çeşitleri, sokak kedilerinin farklı tüy renkleri). Tür çeşitliliği: bir bölgedeki türlerin sayısı (zenginlik) ve bireylerin türlere dağılımıdır (eşitlik); ör. İzmit Körfezi\'nde hamsi, istavrit, midye, ay denizanası, martı ve yunus. Ekosistem çeşitliliği: bir bölgedeki farklı ekosistemlerin çeşitliliğidir; ör. Kocaeli\'de Körfez, Sapanca Gölü, dereler, Kartepe ormanları ve çayırlar. Değerlendirme: ifade yanlıştır; endemik bir türün nerede yaşadığını, nadir ise kaç bireyi olduğunu anlatır. İnci kefali yalnız Van Gölü havzasında yaşar (endemik) ama orada çok sayıdadır ve avlanır; tersine kelaynak gibi bir tür nadir olduğu hâlde endemik olmayabilir.',"e":'Üç düzeyin doğru tanımı ve uygun birer örnek + endemik ile nadirin farkını gösteren bir örnek (ör. inci kefali) beklenir.'}]

# ---- Test yapısı kontrolleri ----
_mc=[q for q in QUIZ_L if not q.get('open')]
assert len(QUIZ_L)==14 and len(_mc)==12 and len(QUIZ_L)-len(_mc)==2
assert all(q['a']==0 for q in _mc) and all(len(q['o'])==4 and len(set(q['o']))==4 for q in _mc)
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
import re as _re
_plain=lambda h:_re.sub('<[^>]+>','',h)
_longest=[i for i,q in enumerate(_mc) if len(_plain(q['o'][0]))>=max(len(_plain(o)) for o in q['o'][1:])]
assert len(_longest)<=4, ('doğru seçenek en uzun', _longest)
assert len(MINI_L)==3 and all(m['a']==0 for m in MINI_L) and all(len(set(m['o']))==4 for m in MINI_L)
# H8 (biyoçeşitliliğin önemi, tehditler, koruma, sıcak noktalar) içeriği teste ve hatırlatmaya girmesin
for q in QUIZ_L+MINI_L:
    t=(q['s']+' '.join(q.get('o',[]))+q.get('ans','')+q['e']).lower()
    for w in ['sıcak nokta','istilacı','habitat kaybı','parçalan','yerinde koruma','yer dışı','ekosistem hizmet','tohum bankası','milli park']:
        assert w not in t, w
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* ortak */
function arr(svg,x1,y1,x2,y2,col,w){const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy)||1,ux=dx/L,uy=dy/L;
  svg.appendChild(el('line',{x1,y1,x2:x2-ux*6,y2:y2-uy*6,stroke:col,'stroke-width':w||2}));
  svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(x2-10*ux+5*uy)+' '+(y2-10*uy-5*ux)+' L'+(x2-10*ux-5*uy)+' '+(y2-10*uy+5*ux)+' Z',fill:col}));}
function tx(svg,x,y,t,o){const a=Object.assign({x,y,'text-anchor':'middle','font-size':'11',fill:css('--ink2')},o||{});svg.appendChild(el('text',a,t));}
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
const SUP={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','-':'⁻'};
function sci(n){if(n<1e4)return n.toLocaleString('tr-TR');const e=Math.floor(Math.log10(n)+1e-9),m=n/Math.pow(10,e);
  const ms=(Math.abs(m-Math.round(m))<0.05?String(Math.round(m)):m.toFixed(1).replace('.',','));return (ms==='1'?'':ms+' × ')+'10'+String(e).split('').map(c=>SUP[c]).join('');}
const dc=(v,d)=>v.toFixed(d).replace('.',',');
/* --- Virüs çoğalma döngüsü --- */
const VCM=['Bakteriyofaj: litik','Bakteriyofaj: lizogenik','Zarflı hayvan virüsü'];
const VCS=[
 [['Tutunma','Fajın kuyruk iplikleri bakteri duvarındaki reseptörlere bağlanır. Reseptörü olmayan bakteriye faj tutunamaz.'],
  ['Giriş','Kuyruk kasılır, faj DNA\'sını bakterinin içine aktarır. Boş protein kapsit dışarıda kalır.'],
  ['Kopyalama ve sentez','Faj DNA\'sı bakterinin kendi DNA\'sının parçalanmasını sağlar; bakterinin ribozomları, enzimleri ve ATP\'si artık faj DNA\'sını kopyalamak ve faj proteinlerini (baş, kuyruk) üretmek için çalışır.'],
  ['Birleşme','Yeni DNA kopyaları başlara paketlenir; baş, kuyruk ve kuyruk iplikleri birleşerek tam fajlar oluşur.'],
  ['Çıkış: lizis','Faj kaynaklı bir enzim bakteri duvarını yıkar; bakteri patlar ve ölür. Yaklaşık yüz yeni faj çevredeki başka bakterilere tutunmaya hazırdır.']],
 [['Tutunma','Fajın kuyruk iplikleri bakteri duvarındaki reseptörlere bağlanır.'],
  ['Giriş','Faj DNA\'sını bakterinin içine aktarır; kapsit dışarıda kalır.'],
  ['Katılma: profaj','Faj DNA\'sı bakteri kromozomuna katılır ve onun bir parçası olur (profaj). Yeni faj üretilmez; bakteri yaşamını sürdürür.'],
  ['Bölünme','Bakteri ikiye bölünürken kromozomunu kopyalar; profaj da her seferinde kopyalanıp iki yavru hücreye geçer. Faj, konağıyla birlikte sessizce çoğalır.'],
  ['Uyarı → litik döngü','UV ışını ya da bazı kimyasallar gibi bir uyarıyla profaj kromozomdan ayrılır; hücre litik döngünün 3. basamağına (kopyalama ve sentez) geçer ve sonunda patlar.']],
 [['Tutunma','Zarftaki virüs proteinleri (çıkıntılar), hücre zarındaki uygun reseptörlere bağlanır. Bu uyum virüsün hangi hücreyi enfekte edeceğini belirler.'],
  ['Giriş','Virüs zarı hücre zarıyla kaynaşır ya da virüs bir kesecikle içeri alınır (endositoz). Kapsit açılır ve genom serbest kalır.'],
  ['Kopyalama ve sentez','Virüs genomu kopyalanır; kapsit ve zarf proteinleri konak hücrenin ribozomlarında üretilir. Zarf proteinleri hücre zarına yerleşir.'],
  ['Birleşme','Yeni genomlar kapsit proteinleriyle birleşir; yeni nükleokapsitler, zarf proteinlerinin yerleştiği zar bölgelerinin altına gelir.'],
  ['Çıkış: tomurcuklanma','Nükleokapsit hücre zarını dışarı doğru iterek tomurcuklanır ve zarftan bir parça alarak ayrılır: zarf konaktan gelir. Hücre hemen patlamaz, bir süre daha virüs üretebilir.']]];
let VC={m:0,s:0,timer:null};
function vcStop(){if(VC.timer){clearInterval(VC.timer);VC.timer=null;}const b=$('#vcPlay');if(b)b.textContent='▶ Oynat';}
function vcBtns(){const b=$('#vcBtns');b.innerHTML=VCM.map((p,i)=>'<button class="'+(i===VC.m?'':'alt')+'" data-i="'+i+'">'+p+'</button>').join('');
  b.querySelectorAll('button').forEach(x=>x.onclick=()=>{vcStop();VC.m=+x.dataset.i;VC.s=0;drawVC();});}
function squig(svg,x,y,len,col,w,ang){let d='M'+x+' '+y;const n=Math.max(2,Math.round(len/6)),ca=Math.cos(ang||0),sa=Math.sin(ang||0);
  for(let i=1;i<=n;i++){const u=i*len/n,v=(i%2?4:-4);d+=' L'+(x+u*ca-v*sa)+' '+(y+u*sa+v*ca);}svg.appendChild(el('path',{d,fill:'none',stroke:col,'stroke-width':w||2,'stroke-linejoin':'round'}));}
function hexP(cx,cy,r){let d='';for(let i=0;i<6;i++){const a=Math.PI/6+i*Math.PI/3;d+=(i?' L':'M')+(cx+r*Math.cos(a))+' '+(cy+r*Math.sin(a));}return d+' Z';}
function phage(svg,x,y,s,rot,dna){const g=el('g',{transform:'translate('+x+' '+y+') rotate('+(rot||0)+') scale('+s+')'});const nv=css('--navy2'),ink=css('--ink');
  g.appendChild(el('path',{d:hexP(0,-26,11),fill:css('--sky'),stroke:nv,'stroke-width':2}));
  if(dna!==false)g.appendChild(el('path',{d:'M-5 -30 L-1 -25 L-5 -21 L1 -24 L5 -20',fill:'none',stroke:css('--gold'),'stroke-width':1.8}));
  g.appendChild(el('rect',{x:-3,y:-15,width:6,height:16,fill:nv}));g.appendChild(el('line',{x1:-7,y1:1,x2:7,y2:1,stroke:ink,'stroke-width':2}));
  [[-6,1,-13,10],[-3,1,-6,11],[3,1,6,11],[6,1,13,10]].forEach(a=>g.appendChild(el('line',{x1:a[0],y1:a[1],x2:a[2],y2:a[3],stroke:ink,'stroke-width':1.4})));
  svg.appendChild(g);}
function envV(svg,x,y,r,opts){opts=opts||{};const g=el('g',{});const gd='#8a5aa8',nv=css('--navy2');
  if(!opts.noEnv){for(let i=0;i<10;i++){const a=i*Math.PI/5;g.appendChild(el('line',{x1:x+r*Math.cos(a),y1:y+r*Math.sin(a),x2:x+(r+6)*Math.cos(a),y2:y+(r+6)*Math.sin(a),stroke:gd,'stroke-width':2}));
      g.appendChild(el('circle',{cx:x+(r+7)*Math.cos(a),cy:y+(r+7)*Math.sin(a),r:2.2,fill:gd}));}
    g.appendChild(el('circle',{cx:x,cy:y,r,fill:'#f1e6f7',stroke:'#8a5aa8','stroke-width':3}));}
  g.appendChild(el('path',{d:hexP(x,y,r*0.62),fill:css('--sky'),stroke:nv,'stroke-width':1.8}));
  if(!opts.empty)g.appendChild(el('path',{d:'M'+(x-r*0.35)+' '+(y-2)+' q'+r*0.18+' -6 '+r*0.35+' 0 t'+r*0.35+' 0',fill:'none',stroke:css('--gold'),'stroke-width':1.8}));
  svg.appendChild(g);}
function bact(svg,x,y,w,h){svg.appendChild(el('rect',{x,y,width:w,height:h,rx:h/2,fill:'#e6f2dc',stroke:'#4f7f35','stroke-width':3}));}
function chrom(svg,cx,cy,rx,ry,mode){const pts=[];for(let i=0;i<=48;i++){const a=i/48*2*Math.PI,r=1+0.08*Math.sin(a*7);pts.push([cx+rx*r*Math.cos(a),cy+ry*r*Math.sin(a)]);}
  if(mode==='broken'){for(let i=0;i<48;i+=4)svg.appendChild(el('path',{d:'M'+pts[i][0]+' '+pts[i][1]+' L'+pts[i+1][0]+' '+pts[i+1][1]+' L'+pts[i+2][0]+' '+pts[i+2][1],fill:'none',stroke:'#4f7f35','stroke-width':2}));return;}
  svg.appendChild(el('path',{d:'M'+pts.map(p=>p[0]+' '+p[1]).join(' L'),fill:'none',stroke:'#4f7f35','stroke-width':2.2}));
  if(mode==='pro'||mode==='cut'){const seg=pts.slice(4,11);svg.appendChild(el('path',{d:'M'+seg.map(p=>p[0]+' '+p[1]).join(' L'),fill:'none',stroke:css('--gold'),'stroke-width':4.5}));}}
function drawVC(){vcBtns();const m=VC.m,s=VC.s,st=VCS[m][s],svg=$('#vcSvg');svg.innerHTML='';const gd=css('--gold'),ink2=css('--ink2'),bad=css('--bad'),nv=css('--navy2');
  if(m<2){
    if(m===1&&s===3){bact(svg,20,100,180,100);bact(svg,220,100,180,100);chrom(svg,110,150,50,26,'pro');chrom(svg,310,150,50,26,'pro');arr(svg,190,70,230,70,ink2);tx(svg,210,60,'bölünme');tx(svg,210,225,'iki yavru hücrede de profaj (turuncu bölüm)');}
    else if(m===0&&s===4){svg.appendChild(el('rect',{x:70,y:95,width:280,height:120,rx:60,fill:'#f3f7ef',stroke:'#4f7f35','stroke-width':2.5,'stroke-dasharray':'14 10'}));
      chrom(svg,210,155,70,30,'broken');const P=[[40,70,-30],[95,40,-10],[160,30,5],[260,32,10],[330,45,25],[385,85,40],[40,200,-120],[385,200,130],[130,222,-160],[300,222,170]];
      P.forEach(p=>phage(svg,p[0],p[1],0.62,p[2]));tx(svg,210,160,'patlamış bakteri',{fill:bad});}
    else{bact(svg,70,95,280,120);
      if(m===0&&s>=2)chrom(svg,210,155,70,30,'broken');else chrom(svg,210,155,70,30,(m===1&&s>=2)?(s===4?'cut':'pro'):'');
      for(let i=0;i<5;i++)svg.appendChild(el('path',{d:'M'+(150+i*30)+' 95 l-4 -7 M'+(150+i*30)+' 95 l4 -7',stroke:'#4f7f35','stroke-width':1.5}));
      if(s<=1){phage(svg,210,95,1.35,0,s===0);if(s===1){squig(svg,210,100,48,gd,2.5,Math.PI/2);tx(svg,262,128,'faj DNA\'sı',{'text-anchor':'start',fill:gd});tx(svg,258,40,'boş kapsit dışarıda',{'text-anchor':'start'});}else tx(svg,262,50,'kuyruk iplikleri reseptöre',{'text-anchor':'start'});}
      if(m===0&&s===2){const R=rng(7);for(let i=0;i<7;i++)squig(svg,100+R()*190,112+R()*80,22,gd,2,R()*3);for(let i=0;i<6;i++)svg.appendChild(el('path',{d:hexP(105+R()*200,115+R()*80,7),fill:css('--sky'),stroke:nv,'stroke-width':1.5}));
        for(let i=0;i<5;i++)svg.appendChild(el('rect',{x:110+R()*190,y:115+R()*80,width:4,height:12,fill:nv}));tx(svg,210,232,'bakteri DNA\'sı parçalanıyor; faj DNA\'sı ve faj proteinleri üretiliyor');}
      if(m===0&&s===3){[[120,140],[165,135],[255,135],[300,140],[140,195],[190,190],[235,195],[285,195]].forEach(p=>phage(svg,p[0],p[1],0.6,0));tx(svg,210,232,'bakteri içinde tam fajlar birleşti');}
      if(m===1&&s===2)tx(svg,210,232,'faj DNA\'sı kromozoma katıldı: profaj',{fill:gd});
      if(m===1&&s===4){svg.appendChild(el('path',{d:'M60 30 L75 55 L66 55 L80 82',fill:'none',stroke:'#e0a800','stroke-width':3}));tx(svg,95,40,'UV ışını, stres',{'text-anchor':'start'});
        squig(svg,290,60,40,gd,3.5,0);arr(svg,262,120,288,72,ink2);tx(svg,300,50,'profaj ayrılıyor',{'text-anchor':'start',fill:gd});tx(svg,210,232,'→ litik döngünün 3. basamağına geçer');}}}
  else{const cx=210,cy=170,rx=195,ry=68;const yT=x=>cy-ry*Math.sqrt(Math.max(0,1-Math.pow((x-cx)/rx,2)));
    svg.appendChild(el('ellipse',{cx,cy,rx,ry,fill:'#fbeee6',stroke:'#b5541d','stroke-width':3}));svg.appendChild(el('ellipse',{cx:320,cy:185,rx:44,ry:26,fill:'none',stroke:'#b5541d','stroke-dasharray':'5 4'}));tx(svg,320,189,'çekirdek');
    [90,130,170,250].forEach(x=>{const y=yT(x);svg.appendChild(el('path',{d:'M'+x+' '+y+' l-4 -7 M'+x+' '+y+' l4 -7',stroke:'#b5541d','stroke-width':1.5}));});
    tx(svg,4,234,'hücre zarı',{'text-anchor':'start','font-size':'10'});
    if(s===0){envV(svg,170,yT(170)-26,16);tx(svg,250,40,'çıkıntılar reseptöre bağlanıyor',{'text-anchor':'start'});}
    if(s===1){svg.appendChild(el('circle',{cx:150,cy:160,r:30,fill:'none',stroke:'#b5541d','stroke-dasharray':'4 3'}));envV(svg,150,160,16,{noEnv:true,empty:true});squig(svg,166,166,40,gd,2,0.4);tx(svg,150,215,'kapsit açılıyor, genom serbest');}
    if(s>=2){[200,225,260,285].forEach(x=>{const y=yT(x);svg.appendChild(el('line',{x1:x,y1:y,x2:x,y2:y-8,stroke:'#8a5aa8','stroke-width':2.5}));svg.appendChild(el('circle',{cx:x,cy:y-9,r:2.4,fill:'#8a5aa8'}));});}
    if(s===2){const R=rng(11);for(let i=0;i<6;i++)squig(svg,70+R()*170,140+R()*55,22,gd,2,R()*3);for(let i=0;i<10;i++)svg.appendChild(el('circle',{cx:70+R()*190,cy:150+R()*60,r:3,fill:nv}));tx(svg,210,85,'zarf proteinleri zara yerleşiyor',{fill:'#8a5aa8'});}
    if(s===3){[[205,138],[245,132],[280,138]].forEach(p=>envV(svg,p[0],p[1],12,{noEnv:true}));tx(svg,120,190,'nükleokapsitler zarın altında');}
    if(s===4){[[205,yT(205)-6],[262,yT(262)-6]].forEach(p=>envV(svg,p[0],p[1],13));envV(svg,120,40,13);envV(svg,330,50,13);arr(svg,195,95,135,55,ink2);tx(svg,225,18,'hücre patlamadan virüs çıkarıyor',{'font-size':'10'});}}
  tx(svg,410,16,(s+1)+' / 5',{'text-anchor':'end',fill:css('--ink'),'font-weight':'700'});
  $('#vcOut').innerHTML='<b>'+VCM[m]+' · '+(s+1)+'. '+st[0]+'</b><br>'+st[1];
  $('#vcPrev').disabled=s===0;$('#vcNext').disabled=s===4;}
function drawCnt(){const b=+$('#vcB').value,k=+$('#vcK').value;$('#vcBo').value=b;$('#vcKo').value=k;let t='1 virüs';for(let i=1;i<=k;i++)t+=' → '+sci(Math.pow(b,i));
  $('#vcCnt').innerHTML='Bir hücreden '+b+' virüs çıkıyor ve her yeni virüs yeni bir hücreyi enfekte ediyor: '+t+'.<br><b>'+k+' döngü sonra: '+b+'<sup>'+k+'</sup> = '+sci(Math.pow(b,k))+' virüs.</b> <span style="color:var(--ink2)">(Konak hücre sayısı ve bağışıklık sınırlamaz varsayılmıştır.)</span>';}
$('#vcPrev').onclick=()=>{vcStop();if(VC.s>0){VC.s--;drawVC();}};$('#vcNext').onclick=()=>{vcStop();if(VC.s<4){VC.s++;drawVC();}};
$('#vcPlay').onclick=()=>{if(VC.timer){vcStop();return;}if(!motionOn()){VC.s=4;drawVC();return;}VC.s=0;drawVC();$('#vcPlay').textContent='⏸ Durdur';
  VC.timer=setInterval(()=>{if(VC.s>=4){vcStop();return;}VC.s++;drawVC();},1500);};
['#vcB','#vcK'].forEach(s=>$(s).addEventListener('input',drawCnt));
/* --- Biyoçeşitlilik sayacı --- */
const BSP=[{n:'Orman kenarı çayırı',sp:['çayır otu','yonca','papatya','gelincik','karahindiba','sinirotu','ballıbaba','eğrelti'],c:[8,7,6,5,5,4,3,2]},
 {n:'Mısır tarlası',sp:['mısır','semizotu','yabani hardal','gelincik'],c:[34,3,2,1]},
 {n:'Park çimi',sp:['çim','ak yonca','çayır papatyası'],c:[30,6,4]}];
const BSC=['#2e8b57','#d1495b','#e0a800','#4a6fd1','#8a5aa8','#e07b39','#2aa1b3','#7a5c3a'];
let BS={p:0,guess:null};
function bsCounts(){if(BS.p<3)return {sp:BSP[BS.p].sp,c:BSP[BS.p].c};const S=+$('#bsS').value,N=40;let p=+$('#bsP').value;
  let d=Math.round(p/100*N);d=Math.max(Math.ceil(N/S),Math.min(N-(S-1),d));const c=[d];const rest=N-d;for(let i=1;i<S;i++)c.push(Math.floor(rest/(S-1))+((i-1)<rest%(S-1)?1:0));
  return {sp:c.map((x,i)=>(i+1)+'. tür'),c};}
function bsShape(svg,k,x,y,r){const col=BSC[k],st=css('--ink');let d;
  if(k===0)return svg.appendChild(el('circle',{cx:x,cy:y,r,fill:col,stroke:st,'stroke-width':0.8}));
  if(k===1)d='M'+x+' '+(y-r)+' L'+(x+r)+' '+(y+r*0.8)+' L'+(x-r)+' '+(y+r*0.8)+' Z';
  else if(k===2)return svg.appendChild(el('rect',{x:x-r*0.85,y:y-r*0.85,width:r*1.7,height:r*1.7,fill:col,stroke:st,'stroke-width':0.8}));
  else if(k===3)d='M'+x+' '+(y-r)+' L'+(x+r)+' '+y+' L'+x+' '+(y+r)+' L'+(x-r)+' '+y+' Z';
  else if(k===4){d='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?r*0.45:r*1.1;d+=(i?' L':'M')+(x+rr*Math.cos(a))+' '+(y+rr*Math.sin(a));}d+=' Z';}
  else if(k===5){const w=r*0.4;d='M'+(x-w)+' '+(y-r)+' H'+(x+w)+' V'+(y-w)+' H'+(x+r)+' V'+(y+w)+' H'+(x+w)+' V'+(y+r)+' H'+(x-w)+' V'+(y+w)+' H'+(x-r)+' V'+(y-w)+' H'+(x-w)+' Z';}
  else if(k===6)d=hexP(x,y,r);
  else d='M'+x+' '+(y+r)+' L'+(x+r)+' '+(y-r*0.8)+' L'+(x-r)+' '+(y-r*0.8)+' Z';
  svg.appendChild(el('path',{d,fill:col,stroke:st,'stroke-width':0.8}));}
function bsBtns(){const b=$('#bsBtns');b.innerHTML=BSP.map((p,i)=>'<button class="'+(i===BS.p?'':'alt')+'" data-i="'+i+'">'+p.n+'</button>').join('')+'<button class="'+(BS.p===3?'':'alt')+'" data-i="3">Kendin kur</button>';
  b.querySelectorAll('button').forEach(x=>x.onclick=()=>{BS.p=+x.dataset.i;BS.guess=null;drawBS();});}
function drawBS(){bsBtns();const cu=BS.p===3;$('#bsCustom').style.opacity=cu?1:.45;$('#bsS').disabled=!cu;$('#bsP').disabled=!cu;
  const {sp,c}=bsCounts(),S=c.length,N=c.reduce((a,b)=>a+b,0);$('#bsSo').value=$('#bsS').value;$('#bsPo').value=Math.round(c[0]/N*100);
  const hide=$('#bsCnt').checked&&BS.guess===null,svg=$('#bsSvg');svg.innerHTML='';
  svg.appendChild(el('rect',{x:5,y:5,width:410,height:200,rx:8,fill:'#eef6e4',stroke:css('--line'),'stroke-width':2}));
  const R=rng(31+BS.p*101+S*7+c[0]),cells=[];for(let i=0;i<N;i++)cells.push(i);for(let i=N-1;i>0;i--){const j=Math.floor(R()*(i+1));[cells[i],cells[j]]=[cells[j],cells[i]];}
  let idx=0;c.forEach((n,k)=>{for(let t=0;t<n;t++){const cell=cells[idx++],cx=30+(cell%8)*51+(R()-0.5)*18,cy=27+Math.floor(cell/8)*39+(R()-0.5)*14;bsShape(svg,k,cx,cy,8);}});
  if(!hide){c.forEach((n,k)=>{const col=k%2,row=Math.floor(k/2),x=14+col*205,y=226+row*17;bsShape(svg,k,x,y-4,6);tx(svg,x+12,y,sp[k]+': '+n,{'text-anchor':'start',fill:css('--ink'),'font-size':'12'});});}
  else tx(svg,210,240,'Türler gizli: şekilleri ve renkleri say.',{fill:css('--ink')});
  const g=$('#bsGuess');
  if($('#bsCnt').checked){g.innerHTML='<div class="ctrl"><span>Kaç tür saydın?</span>'+[1,2,3,4,5,6,7,8].map(v=>'<button class="'+(BS.guess===v?'':'alt')+'" data-g="'+v+'">'+v+'</button>').join('')+'</div>'+(BS.guess!==null?'<div class="readout" style="display:block">'+(BS.guess===S?'✔ Doğru: '+S+' tür.':'✘ Bu alanda '+S+' tür var (sen '+BS.guess+' dedin). Benzer renkli ama farklı biçimli şekillere dikkat et.')+'</div>':'');
    g.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{BS.guess=+b.dataset.g;drawBS();});}else g.innerHTML='';
  if(hide){$('#bsOut').innerHTML='Önce say, sonra tahminini seç.';return;}
  const sq=c.reduce((a,n)=>a+(n/N)*(n/N),0),D=1-sq;
  let h='<b>'+(BS.p<3?BSP[BS.p].n:'Kendin kur')+'</b> · Tür zenginliği: <b>'+S+'</b> · Toplam birey: '+N+' · Baskın türün payı: %'+Math.round(c[0]/N*100);
  h+='<br>'+(c[0]/N>=0.7?'Bir tür alanı kaplamış: eşitlik düşük.':(S>=6&&c[0]/N<=0.3?'Çok tür ve dengeli dağılım: eşitlik yüksek.':'Orta düzeyde eşitlik.'));
  if($('#bsSim').checked)h+='<br><span style="color:var(--ink2)">Simpson: Σ(nᵢ/N)² = '+dc(sq,3)+' → D = 1 − '+dc(sq,3)+' = <b>'+dc(D,2)+'</b>. Rastgele seçilen iki bitkinin farklı türden olma olasılığı ≈ %'+Math.round(D*100)+'.</span>';
  $('#bsOut').innerHTML=h;}
['#bsS','#bsP'].forEach(s=>$(s).addEventListener('input',()=>{BS.guess=null;drawBS();}));['#bsCnt','#bsSim'].forEach(s=>$(s).addEventListener('change',()=>{BS.guess=null;drawBS();}));
/* --- Aşı ve bağışıklık belleği --- */
function asResp(t,t0,sec){if(t<t0)return 0;const lag=sec?2:5,pk=sec?7:14,P=sec?10:1,dt=t-t0;if(dt<lag)return 0;if(dt<pk)return P*(dt-lag)/(pk-lag);return P*Math.pow(0.5,(dt-pk)/20);}
function asEv(){const ev=[];if($('#asV').checked)ev.push({t:0,s:false,k:'a'});const te=+$('#asT').value;ev.push({t:te,s:ev.length>0,k:'v'});if($('#asR').checked)ev.push({t:te+40,s:true,k:'v'});return ev;}
function asA(t,ev){return ev.reduce((a,e)=>a+asResp(t,e.t,e.s),0);}
function asVir(te,ev){let V=1,d=te+1;const out=[[te,1]];while(V>=0.5&&d<=150){V=asA(d-1,ev)<0.5?V*2:V*0.25;out.push([d,V]);d++;}return out;}
function drawAS(){$('#asTo').value=$('#asT').value;const ev=asEv(),svg=$('#asSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),bad=css('--bad'),gd=css('--gold'),ln=css('--line');
  const X=t=>40+t/150*365,YA=a=>120-a/12*100,YV=v=>255-Math.log10(Math.max(v,1))/3.5*95;
  svg.appendChild(el('line',{x1:40,y1:120,x2:405,y2:120,stroke:ink}));svg.appendChild(el('line',{x1:40,y1:20,x2:40,y2:120,stroke:ink}));
  svg.appendChild(el('line',{x1:40,y1:255,x2:405,y2:255,stroke:ink}));svg.appendChild(el('line',{x1:40,y1:160,x2:40,y2:255,stroke:ink}));
  [0,30,60,90,120,150].forEach(t=>{tx(svg,X(t),133,String(t),{'font-size':'10'});tx(svg,X(t),267,String(t),{'font-size':'10'});});
  [0,5,10].forEach(a=>{tx(svg,36,YA(a)+4,String(a),{'text-anchor':'end','font-size':'10'});svg.appendChild(el('line',{x1:40,y1:YA(a),x2:405,y2:YA(a),stroke:ln,'stroke-width':0.6}));});
  [[1,'1'],[10,'10'],[100,'100'],[1000,'1000']].forEach(v=>tx(svg,36,YV(v[0])+4,v[1],{'text-anchor':'end','font-size':'9'}));
  tx(svg,44,14,'antikor düzeyi (göreli)',{'text-anchor':'start','font-size':'10'});tx(svg,44,152,'virüs miktarı (log ölçek)',{'text-anchor':'start','font-size':'10'});tx(svg,405,147,'gün',{'text-anchor':'end','font-size':'10'});
  svg.appendChild(el('line',{x1:40,y1:YV(100),x2:405,y2:YV(100),stroke:bad,'stroke-dasharray':'6 4'}));tx(svg,403,YV(100)-4,'belirti eşiği',{'text-anchor':'end',fill:bad,'font-size':'10'});
  let d='';for(let t=0;t<=150;t++)d+=(t?' L':'M')+X(t)+' '+YA(Math.min(12,asA(t,ev)));svg.appendChild(el('path',{d,fill:'none',stroke:nv,'stroke-width':2.5}));
  const info=[];
  ev.forEach((e,i)=>{if(e.k==='a'){svg.appendChild(el('path',{d:'M'+X(0)+' 120 l-6 10 h12 z',fill:gd}));tx(svg,X(0)+8,112,'aşı',{'text-anchor':'start',fill:gd});return;}
    svg.appendChild(el('path',{d:'M'+X(e.t)+' 120 l-6 10 h12 z',fill:bad}));
    const vr=asVir(e.t,ev);let p='';vr.forEach((q,j)=>p+=(j?' L':'M')+X(q[0])+' '+YV(q[1]));svg.appendChild(el('path',{d:p,fill:'none',stroke:bad,'stroke-width':2.2}));
    const pk=Math.max(...vr.map(q=>q[1])),ill=vr.filter(q=>q[1]>100).length;
    info.push('<b>'+e.t+'. gün karşılaşma</b> ('+(e.s?'ikincil yanıt: bellek var':'birincil yanıt: bellek yok')+'): virüs en çok ≈ '+Math.round(pk)+' birim; '+(ill?'<span style="color:var(--bad)">belirti eşiği aşıldı, yaklaşık '+ill+' gün hastalık</span>':'<span style="color:var(--ok)">belirti eşiğine ulaşmadan temizlendi</span>')+'.');});
  const te=+$('#asT').value;info.push('<span style="color:var(--ink2)">Karşılaşma günü antikor düzeyi: '+dc(asA(te,ev),2)+'. '+($('#asV').checked?'Aşı yalnız antijeni tanıtır; virüs çoğalmadığı için aşıdan sonra virüs eğrisi yoktur.':'Aşı kutusunu işaretleyip farkı gör.')+'</span>');
  $('#asOut').innerHTML=info.join('<br>');}
['#asV','#asR'].forEach(s=>$(s).addEventListener('change',drawAS));$('#asT').addEventListener('input',drawAS);
/* --- Toplum bağışıklığı --- */
let TB={seed:1,st:[],cant:[],step:0,timer:null,R:null};
function tbStop(){if(TB.timer){clearInterval(TB.timer);TB.timer=null;}const b=$('#tbPlay');if(b)b.textContent='▶ Salgını başlat';}
function tbSetup(){tbStop();const R=rng(TB.seed*9973+7),N=400,c=+$('#tbC').value;$('#tbCo').value=c;$('#tbRo').value=$('#tbR').value;
  const idx=[];for(let i=0;i<N;i++)idx.push(i);for(let i=N-1;i>0;i--){const j=Math.floor(R()*(i+1));[idx[i],idx[j]]=[idx[j],idx[i]];}
  TB.cant=new Array(N).fill(false);for(let i=0;i<20;i++)TB.cant[idx[i]]=true;TB.st=new Array(N).fill('S');
  const nv=Math.min(380,Math.round(c/100*N));for(let i=20;i<20+nv;i++)TB.st[idx[i]]='V';
  const sus=[];for(let i=0;i<N;i++)if(TB.st[i]==='S'&&!TB.cant[i])sus.push(i);TB.first=sus.length?sus[Math.floor(R()*sus.length)]:idx[0];
  TB.R=rng(TB.seed*31+5);TB.step=0;TB.started=false;drawTB();}
function tbNew(){TB.seed++;tbSetup();}
function tbStep(){const R0=+$('#tbR').value,N=400,R=TB.R;if(!TB.started){TB.st[TB.first]='I';TB.started=true;drawTB();return true;}
  const inf=[];for(let i=0;i<N;i++)if(TB.st[i]==='I')inf.push(i);if(!inf.length)return false;
  const nw=new Set();inf.forEach(i=>{for(let k=0;k<R0;k++){const j=Math.floor(R()*N);if(TB.st[j]==='S')nw.add(j);}});
  inf.forEach(i=>TB.st[i]='R');nw.forEach(j=>TB.st[j]='I');TB.step++;drawTB();return nw.size>0;}
function drawTB(){const svg=$('#tbSvg');svg.innerHTML='';const col={V:css('--navy2'),S:'#b9bfc7',I:css('--bad'),R:'#f0a04b'},ink=css('--ink');
  for(let i=0;i<400;i++){const x=10+(i%20)*20,y=10+Math.floor(i/20)*20;svg.appendChild(el('circle',{cx:x,cy:y,r:TB.cant[i]?5:7,fill:col[TB.st[i]]}));
    if(TB.cant[i])svg.appendChild(el('circle',{cx:x,cy:y,r:8,fill:'none',stroke:ink,'stroke-width':1.6}));}
  [['V','aşılı'],['S','duyarlı'],['I','hasta'],['R','iyileşmiş']].forEach((p,k)=>{svg.appendChild(el('circle',{cx:10+k*72,cy:418,r:6,fill:col[p[0]]}));tx(svg,19+k*72,422,p[1],{'text-anchor':'start',fill:ink,'font-size':'10'});});
  svg.appendChild(el('circle',{cx:304,cy:418,r:4,fill:'#b9bfc7'}));svg.appendChild(el('circle',{cx:304,cy:418,r:7,fill:'none',stroke:ink,'stroke-width':1.4}));tx(svg,314,422,'aşı olamayan',{'text-anchor':'start',fill:ink,'font-size':'10'});
  const cnt={V:0,S:0,I:0,R:0};TB.st.forEach(s=>cnt[s]++);const sick=cnt.I+cnt.R;let cs=0;for(let i=0;i<400;i++)if(TB.cant[i]&&(TB.st[i]==='I'||TB.st[i]==='R'))cs++;
  const R0=+$('#tbR').value,th=Math.round((1-1/R0)*1000)/10,c=+$('#tbC').value;const unv=400-cnt.V;
  let h='Aşılı: '+cnt.V+' kişi (%'+Math.round(cnt.V/4)+') · R₀ = '+R0+' · toplum bağışıklığı eşiği 1 − 1/R₀ ≈ %'+String(th).replace('.',',')+(c>=th?' <span style="color:var(--ok)">(oran eşiğin üstünde)</span>':' <span style="color:var(--bad)">(oran eşiğin altında)</span>');
  if(TB.started)h+='<br>Adım '+TB.step+': şu an hasta '+cnt.I+' · toplam hastalanan: <b>'+sick+'</b> / '+unv+' aşısız kişi · aşı olamayan 20 kişiden hastalanan: <b>'+cs+'</b>'+(cnt.I===0?' · <b>salgın sona erdi</b>':'');
  else h+='<br>"Salgını başlat" ile bir hasta topluma girer.';
  $('#tbOut').innerHTML=h;}
$('#tbPlay').onclick=()=>{if(TB.timer){tbStop();return;}if(TB.started&&!TB.st.includes('I'))tbSetup();
  if(!motionOn()){let g=0;while(tbStep()&&g++<200);drawTB();return;}
  $('#tbPlay').textContent='⏸ Durdur';TB.timer=setInterval(()=>{if(!tbStep()){tbStop();drawTB();}},450);};
$('#tbNew').onclick=tbNew;['#tbC','#tbR'].forEach(s=>$(s).addEventListener('input',tbSetup));
/* --- Doğru mu, yanlış mı? --- */
const EF=[['Antibiyotikler grip virüsünü öldürerek iyileşmeyi hızlandırır.',false,'Antibiyotiğin hedefleri (bakteri duvarı, bakteri ribozomu, bakteri metabolizması) virüste yoktur.'],
 ['Virüsler yalnız canlı bir hücrenin içinde çoğalabilir.',true,'Ribozomları ve metabolizmaları olmadığı için konak hücrenin düzeneğine muhtaçtırlar.'],
 ['Bir virüs parçacığının genomunda DNA ve RNA birlikte bulunur.',false,'Bir virüsün genomu ya DNA ya da RNA\'dır.'],
 ['Zarflı virüslerin zarı, konak hücrenin zarından gelir.',true,'Virüs tomurcuklanarak çıkarken hücre zarından bir parça alır; zarfa virüsün kendi proteinleri yerleşir.'],
 ['Bakteriyofajlar insan hücrelerini enfekte eder.',false,'Fajlar bakterileri enfekte eder; insan hücrelerinde onların tutunacağı reseptörler yoktur.'],
 ['Aşı, hastalığı geçirmeden bağışıklık belleği kazandırır.',true,'Antijen hastalık yapmayan bir biçimde tanıtılır; bellek hücreleri sonraki karşılaşmada hızlı ve güçlü yanıt verir.'],
 ['mRNA aşıları hücrenin DNA\'sını değiştirir.',false,'mRNA çekirdeğe girmez, DNA\'ya dönüşmez ve kısa sürede parçalanır; hücre yalnız tarif edilen proteini üretir.'],
 ['Antibiyotik kullanımı virüsleri antibiyotiğe dirençli hâle getirir.',false,'Antibiyotik virüse etki etmez; direnç bakterilerde, ilacın duyarlı bakterileri elemesiyle seçilir.'],
 ['Endemik bir tür her zaman nadir ve az sayıdadır.',false,'Endemik yayılış alanını anlatır: inci kefali yalnız Van Gölü havzasında yaşar ama orada kalabalıktır.'],
 ['Tür sayısı aynı olan iki alanın tür çeşitliliği her zaman eşittir.',false,'Eşitlik farklı olabilir: bir alanda bireyler türlere dengeli dağılmışken ötekinde tek bir tür baskın olabilir.'],
 ['Aynı türün bireyleri arasındaki kalıtsal farklar da biyoçeşitliliğin bir parçasıdır.',true,'Bu, biyoçeşitliliğin genetik düzeyidir.'],
 ['Adalar ve kapalı göl havzaları gibi yalıtılmış yerlerde endemik tür oranı genellikle yüksektir.',true,'Yalıtılmış popülasyonlar çevrelerinden ayrı evrimleşir.']];
let EFG={i:0,s:0};
function drawEF(){const box=$('#efgame');if(EFG.i>=EF.length){box.innerHTML='<div class="readout">Puan: '+EFG.s+' / '+EF.length+'</div>';return;}const q=EF[EFG.i];
  box.innerHTML='<div class="readout">'+(EFG.i+1)+' / '+EF.length+' · Puan '+EFG.s+'</div><div class="q"><div class="stem">'+q[0]+'</div><div class="ctrl"><button class="btn" data-v="1">Doğru</button><button class="btn alt" data-v="0">Yanlış</button></div><div class="fb" id="efFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=(b.dataset.v==='1')===q[1];if(ok)EFG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);$('#efFb').innerHTML=(ok?'✔ Doğru. ':'✘ Bu iddia '+(q[1]?'doğru':'yanlış')+'. ')+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="efNext">Sonraki →</button>';$('#efNext').onclick=()=>{EFG.i++;drawEF();};});}
$('#efReset').onclick=()=>{EFG={i:0,s:0};drawEF();};
function stopAll(){vcStop();tbStop();}
"""
build({'TITLE':'Biyoloji 9 · Hafta 7 · Virüsler ve Biyoçeşitlilik','CRUMB':'Biyoloji · Ünite 2 Organizasyon · Hafta 7','SUBTITLE':'Virüslerin yapısı ve çoğalma döngüleri; antibiyotik, antiviral ve aşı mantığı; biyoçeşitliliğin üç düzeyi ve endemizm','PALETTE':PALETTES['biy'],'FOOT':'Fen Lisesi 9 · Biyoloji · Ünite 2 · Hafta 7','KEY':'ah9-biy-h07','PACKAGE':'Biyoloji 9 · Ünite 2 · Hafta 7 · Virüsler ve biyoçeşitlilik kavramı','PAKET':'biy-h07','HAFTA':'7','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawVC();drawCnt();drawBS();drawAS();tbSetup();drawEF();'},'biy-h07.html')
