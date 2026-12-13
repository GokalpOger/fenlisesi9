import json, re, itertools
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
# Hafta 9 · Fizik · FİZ.9.2.7 Hareket türlerini sınıflandırabilme (öteleme, dönme, titreşim).
# Program sınırı: matematiksel modellerden kaçınılır. Pakette denklem, sayısal hız/süre hesabı yok;
# "ne kadar hızlı" sorusu hiç sorulmuyor. Konum, yer değiştirme, sürat, hız H10'un konusu (yalnız günlük anlamıyla geçer).
CODE='FİZ.9.2.7'
CRUMB='Fizik · Tema 2 Kuvvet ve Hareket · Hafta 09 · '+CODE

# ---------- sınıflandırma verileri (metin, test ve simülasyonlar aynı tablodan beslenir) ----------
# Hareket galerisi: [ad, tek etiket (Ö/D/T), çizim türü, açıklama]. Tek etiket kuralı: tekrarlı gidip gelme varsa T,
# yoksa ok yönünü koruyorsa Ö, ok dönüyorsa D.
HG=[
 ['Çalışan tavan vantilatörünün pervanesi','D','pervane','Pervanenin göbeği (ekseni) yerinde kalıyor, kanatların noktaları bu eksen çevresinde çember çiziyor; mavi ok sürekli yön değiştiriyor: dönme. Hep aynı yönde döndüğü için gidip gelme (titreşim) yok.'],
 ['Açılan çekmece','Ö','cekmece','Çekmecenin bütün noktaları aynı yönde, aynı miktarda yer değiştiriyor; mavi ok hep aynı yönü gösteriyor: öteleme.'],
 ['Çekilip bırakılan gitar teli','T','gitar','Telin noktaları, telin düz durduğu konum (denge konumu) çevresinde aynı yol üzerinde tekrar tekrar gidip geliyor: titreşim. Gerçek tel çok daha hızlı titreşir; animasyon yavaşlatıldı.'],
 ['Açılan kapı (üstten görünüş)','D','kapi','Menteşe üzerindeki noktalar yerinde kalıyor, öteki noktalar menteşe ekseni çevresinde yay çiziyor; mavi ok dönüyor: dönme. Kapı bir kez açılıyor, gidip gelmiyor (animasyon başa sarıyor).'],
 ['Yukarı çıkan asansör kabini','Ö','asansor','Kabinin bütün noktaları aynı anda aynı miktarda yukarı gidiyor; mavi ok yönünü koruyor: öteleme. Kabini çeken makaranın dönmesi makaranın hareketidir, kabinin değil.'],
 ['Yaydaki kütle','T','yay','Kütle denge konumu çevresinde aşağı yukarı gidip geliyor: titreşim. Mavi ok yönünü koruyor, yani kütle ötelenerek titreşiyor; tekrarlı gidip gelme olduğu için tek etiket kuralında titreşim kutusuna girer.'],
 ['Saatin yelkovanı (hızlandırılmış)','D','yelkovan','Yelkovan saatin merkezinden geçen eksen çevresinde dönüyor: dönme. Gerçekte çok yavaş dönmesi hareketin türünü değiştirmez.'],
 ['Rampadan kayan kutu','Ö','rampa','Kutu eğik bir doğru boyunca kayıyor; mavi ok rampaya dik kalıyor ve yönünü hiç değiştirmiyor: öteleme. Öteleme yalnız yatay ya da düşey olmak zorunda değildir.'],
 ['Diyapazonun kolları','T','diyapazon','Kollar denge konumları çevresinde birbirine yaklaşıp uzaklaşarak tekrar tekrar gidip geliyor: titreşim. Diyapazonun sesi bu titreşimden gelir (animasyonda hareket büyütüldü ve yavaşlatıldı).'],
 ['Yerinde dönen topaç (üstten görünüş)','D','topac','Topacın ekseni yerinde kalıyor, öteki noktaları eksen çevresinde çember çiziyor: dönme.'],
 ['Raylarda giden tren vagonunun gövdesi','Ö','vagon','Vagonun gövdesi bütün noktalarıyla aynı yönde ilerliyor; mavi ok hep yukarıyı gösteriyor: öteleme. Vagonun tekerlekleri ayrıca döner; burada yalnız gövdeye bakıyoruz.'],
 ['Masada titreşen telefon (üstten görünüş)','T','telefon','Telefonun gövdesi denge konumu çevresinde hızla sağa sola gidip geliyor: titreşim.'],
 ['Sıkma programında çamaşır makinesinin kazanı','D','kazan','Kazan, makinenin içinde sabit bir eksen çevresinde hızla dönüyor: dönme.'],
 ['Duvar saatinin sarkacı','T','sarkac','Sarkaç askı noktası çevresinde dönerek bir sağa bir sola gidip geliyor. Tekrarlı gidip gelme var: tek etiket kuralında titreşim kutusuna girer (dönme niteliği de taşır).'],
 ['Dönme dolabın turuncu kabini (yere göre)','Ö','kabin','Zor kart: kabin bir çember üzerinde gidiyor ama mavi ok hep yukarıyı gösteriyor ve kabinin her noktası aynı büyüklükte bir çember çiziyor. Yere göre kabin eğrisel öteleme yapar; dönen, kabinleri taşıyan çarktır.'],
]
assert len(HG)==15 and [sum(1 for x in HG if x[1]==k) for k in 'ÖDT']==[5,5,5]
assert len(set(x[2] for x in HG))==15
# Birleşik hareket ayrıştırıcı: a = [öteleme, dönme, titreşim] (yerdeki gözlemciye göre)
BH=[
 {'n':'Yolda giden bisiklet tekerleği','d':'teker','a':[1,1,0],'e':'Merkez düz bir çizgi boyunca ilerliyor (öteleme); tekerlek bu merkezden geçen eksen çevresinde dönüyor (dönme). Gidip gelme yok. Bisikletin üzerindeki sürücüye göre ise yalnız dönme var.'},
 {'n':'Salıncak','d':'salincak','a':[0,1,1],'e':'Zincirler ve oturak askı ekseni çevresinde yay çiziyor; oturağa çizilen mavi ok bir öne bir arkaya eğiliyor (dönme). Hareket en alt nokta (denge konumu) çevresinde tekrar tekrar gidip geliyor (titreşim). Oturak yönünü korumadığı için öteleme yok.'},
 {'n':'Koşan çocuğun elindeki rüzgâr gülü','d':'firildak','a':[1,1,0],'e':'Çubuk ve pervanenin göbeği çocukla birlikte ilerliyor (öteleme); pervane göbekten geçen eksen çevresinde dönüyor (dönme). Çocuğa göre pervane yalnız döner.'},
 {'n':'Duvarı delen matkap ucu','d':'matkap','a':[1,1,0],'e':'Matkap ucu kendi ekseni çevresinde dönerken (dönme) bu eksen boyunca duvarın içine ilerliyor (öteleme). Vida sıkmak da aynı birleşik harekettir.'},
 {'n':'Sıkmadaki çamaşır makinesi','d':'camasir','a':[0,1,1],'e':'Farklı parçalar farklı hareket yapıyor: kazan sabit bir eksen çevresinde dönüyor (dönme), gövde ise denge konumu çevresinde titriyor (titreşim). Makine yerinden kaymadığı sürece öteleme yok.'},
 {'n':'Dönme dolabın turuncu kabini','d':'kabin','a':[1,0,0],'e':'Kabin çember üzerinde gidiyor ama mavi ok hep yukarıyı gösteriyor; kabinin iki köşesi aynı büyüklükte, birbirinden kaymış çemberler çiziyor: yere göre yalnız öteleme (eğrisel öteleme). Dönme, çarkın ve kollarının hareketidir. Kabin her turda başladığı yere dönse de bir denge konumu çevresinde gidip gelmez, hep aynı yönde dolaşır: titreşim yok.'},
]
assert [b['a'] for b in BH]==[[1,1,0],[0,1,1],[1,1,0],[1,1,0],[0,1,1],[1,0,0]]
# Ölçüt laboratuvarı: [ok yön değiştiriyor, denge konumu çevresinde tekrarlı gidip gelme, cisim/ekseni başka yere taşınıyor, motorlu]
OLC=[
 ['Asansör kabini',[0,0,1,1]],['Açılan çekmece',[0,0,1,0]],['Rampadan kayan kutu',[0,0,1,0]],['Dönme dolap kabini',[0,0,1,1]],
 ['Vantilatör pervanesi',[1,0,0,1]],['Açılan kapı',[1,0,0,0]],['Çamaşır makinesi kazanı',[1,0,0,1]],['Yuvarlanan bisiklet tekerleği',[1,0,1,0]],
 ['Delen matkap ucu',[1,0,1,1]],['Salıncak',[1,1,0,0]],['Yaydaki kütle',[0,1,0,0]],['Titreşen telefon',[0,1,0,1]],
]
OK_=dict(OLC); assert len(OK_)==12
def groups(sel):
    g={}
    for n,v in OLC: g.setdefault(','.join(str(v[k]) for k in sel),set()).add(n)
    return g
assert groups([1])['1']=={'Salıncak','Yaydaki kütle','Titreşen telefon'}                       # Görev 1
assert groups([0,1])['0,0']=={'Asansör kabini','Açılan çekmece','Rampadan kayan kutu','Dönme dolap kabini'}
assert groups([0,1])['1,1']=={'Salıncak'} and groups([0,1])['0,1']=={'Yaydaki kütle','Titreşen telefon'}
assert groups([0,2])['1,1']=={'Yuvarlanan bisiklet tekerleği','Delen matkap ucu'}                 # Görev 2
assert groups([0,2])['0,0']=={'Yaydaki kütle','Titreşen telefon'} and groups([0,2])['0,1']==groups([0,1])['0,0']
assert groups([1,2])['0,0']=={'Vantilatör pervanesi','Açılan kapı','Çamaşır makinesi kazanı'} and '1,1' not in groups([1,2])
assert groups([1,2])['1,0']==groups([1])['1']
pairs=[p for p in itertools.combinations(range(4),2) if any(s=={'Yuvarlanan bisiklet tekerleği','Delen matkap ucu'} for s in groups(list(p)).values())]
assert pairs==[(0,2)]                                                                            # Görev 2'nin tek cevabı
assert OK_['Asansör kabini'][3]!=OK_['Açılan çekmece'][3]                                         # Görev 3: motor ölçütü iki ötelemeyi ayırır
# Test Q11: pervane+salıncak / asansör+yaydaki kütle gruplamasını yalnız ok ölçütü verir
def splits(k,A,B):
    a={OK_[x][k] for x in A}; b={OK_[x][k] for x in B}
    return len(a)==1 and len(b)==1 and a!=b
Q11A,Q11B=['Vantilatör pervanesi','Salıncak'],['Asansör kabini','Yaydaki kütle']
assert splits(0,Q11A,Q11B) and not any(splits(k,Q11A,Q11B) for k in (1,2,3))
# Test Q9 / Çözümlü O2: tek etiket kuralı (T önce, sonra ok)
def tek(ok,gg): return 'T' if gg else ('D' if ok else 'Ö')
assert [tek(*v) for v in [(0,1),(1,0),(0,0),(0,1),(1,0)]]==['T','D','Ö','T','D']   # diyapazon, yelkovan, kutu, yaydaki kütle, topaç
assert tek(1,1)=='T' and tek(0,1)=='T'                                                # sarkaç ve yaydaki kütle aynı grupta

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Dönme dolapta sen mi dönüyorsun, çark mı?</h1>
  <p class="lead">Lunaparkta dönme dolaba bindiğini düşün. Çark yavaş yavaş dönüyor; sen ise koltuğunda hep dik oturuyorsun, başın hep gökyüzüne bakıyor. Senin kabininin hareketi ile çarkın hareketi aynı türden mi? Bu soruyu cevaplamak için hareketleri <b>niteliklerine göre</b> gruplara ayırmayı öğreneceğiz.</p>
  <div class="card">
    <p>Etrafındaki hareketlere bak: Açılan bir çekmece bir yerden bir yere gidiyor. Tavan vantilatörünün pervanesi yerinden ayrılmadan dönüyor. Çekilip bırakılan bir gitar teli aynı yerde bir öne bir arkaya gidip geliyor. Yolda giden bisikletin tekerleği ise hem ilerliyor hem dönüyor. Fizikte bu hareketler üç temel türe ayrılır: <b>öteleme</b>, <b>dönme</b> ve <b>titreşim</b>. Bu hafta hiç hesap yapmayacağız; bilimin en temel becerilerinden birini çalışacağız: <b>sınıflandırmak</b>. Gözleyeceğiz, nitelikleri belirleyeceğiz, ayrıştıracağız, gruplayacağız ve gruplara ad vereceğiz.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Dönme dolabın kabini bir çember üzerinde gidiyor. Çember üzerinde giden her cisim "dönüyor" mu? Kabine yapıştırılmış bir okun hep yukarıyı gösterdiğini bilirsen cevabın değişir mi? (Cevap: 3.2'deki tuzak kutusu ve Çözümlü örneklerdeki ilk fen lisesi örneği.)</div>
  <div class="card"><b>Program çıktıları</b>
    <p><b>FİZ.9.2.7</b> Hareket türlerini sınıflandırabilme<br>a) Hareket türlerinin niteliklerini belirler · b) Ortak özelliklerine göre ayrıştırır · c) Ortak özelliklerine göre gruplandırır · ç) Oluşturduğu grupları adlandırır.<br><span style="font-size:15px;color:var(--ink2)">Kapsam: öteleme, dönme, titreşim; matematiksel modellerden kaçınılır.</span></p>
  </div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (Tema 2 · Kuvvet ve Hareket)</div>Bir hareketi gözleyip niteliklerini belirlemek (cisme çizilen ok yönünü koruyor mu, noktalar bir eksen çevresinde dönüyor mu, hareket bir denge konumu çevresinde tekrarlanıyor mu?) · öteleme, dönme ve titreşimi tanımlamak ve örneklerle ayırt etmek · hareketleri ortak özelliklerine göre ayrıştırıp gruplandırmak ve grupları adlandırmak · aynı anda birden fazla hareket türü yapan cisimleri (tekerlek, salıncak, rüzgâr gülü) ve parçaları farklı hareket yapan makineleri çözümlemek · bir sınıflandırmanın seçilen ölçüte ve gözlemciye bağlı olduğunu tartışmak.</div>
  <div class="box warn"><div class="t">Bu haftanın sınırları</div>Hareket türlerini yalnız gözleme dayalı niteliklerle tanıyor ve sınıflandırıyoruz. Hiçbir hareket için denklem yazmıyor, bir titreşimin ya da dönmenin "ne kadar hızlı" olduğunu hesaplamıyoruz (program: matematiksel modellerden kaçınılır). "Yol", "hızlı" gibi sözcükler bu hafta yalnız günlük anlamlarıyla geçiyor; referans noktası, konum, yer değiştirme, sürat ve hız kavramlarını Hafta 10'da tanımlayacağız.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Hafta 5'ten: kuvvetin etkileri</b><p>Kuvvet durgun bir cismi harekete geçirebilir, hareket eden cismin hızını ya da yönünü değiştirebilir, cismin şeklini değiştirebilir. Kuvvetin uygulama noktası da önemlidir: aynı kuvvetle kapıyı kolundan itmek, menteşeye yakın yerinden itmekten daha kolaydır. Kapı bu sırada menteşe çevresinde döner: bu haftanın "dönme" hareketi. Yay, gergin tel gibi esnek cisimler şekli değiştirilip bırakılınca eski şekillerine dönmeye çalışır; titreşimler çoğu zaman böyle başlar.</p></div>
    <div class="card"><b>Hafta 3'ten: yön bilgisi</b><p>Vektörel nicelikler büyüklüğün yanında yön de ister (kuvvet, yer değiştirme). Hareket türlerini anlatırken de yön önemlidir: ötelemede cisim belirli bir yönde gider; dönmede "saat yönünde" ya da "saat yönünün tersine" döner; titreşimde ise hareketin yönü sürekli tersine döner.</p></div>
    <div class="card"><b>Hafta 1'den: mekanik</b><p>Hareket ve kuvvet, fiziğin mekanik alt dalının konusudur. Saat, bisiklet, çamaşır makinesi, deprem yalıtımı gibi uygulamalarda mühendisler hareketleri önce türlerine ayırır; sonra her türü ayrı ayrı inceler.</p></div>
    <div class="card"><b>Sezgisel köprü: "kime göre?"</b><p>Bir cismin hareket edip etmediği, kime göre baktığımıza bağlıdır: otobüste oturan yolcu otobüse göre durur, yola göre hareket eder. Bu hafta hareket türünü söylerken çoğunlukla "yerdeki bir gözlemciye göre" diyeceğiz. Referans noktası kavramını Hafta 10'da ayrıntılı olarak ele alacağız.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Gözle ve nitelik belirle</h3>
  <p>Bir hareketi sınıflandırmanın ilk adımı onu dikkatle gözlemek ve <b>niteliklerini</b> belirlemektir. Bunun için cismin üzerinde birkaç noktayı izler ve cisme hayalî bir <b>ok</b> çizeriz. Sonra üç soru sorarız:</p>
  <div style="overflow-x:auto"><table>
    <tr><th>Nitelik sorusu</th><th>Cevap "evet" ise</th><th>Örnek</th></tr>
    <tr><td>1. Cisme çizilen ok hareket boyunca hep aynı yönü gösteriyor mu? Cismin bütün noktaları aynı yönde, aynı miktarda mı yer değiştiriyor?</td><td>öteleme niteliği</td><td>açılan çekmece, yukarı çıkan asansör</td></tr>
    <tr><td>2. Cismin noktaları ortak bir eksen (dönme ekseni) çevresinde çember ya da çember yayı çiziyor mu? Ok yön değiştiriyor mu?</td><td>dönme niteliği</td><td>vantilatör pervanesi, açılan kapı</td></tr>
    <tr><td>3. Cisim belirli bir orta konum (denge konumu) çevresinde aynı yol üzerinde tekrar tekrar gidip geliyor mu?</td><td>titreşim niteliği</td><td>gitar teli, yaydaki kütle</td></tr>
  </table></div>
  <p><b>Bilgi:</b> "Ok testi" pratik bir yoldur. Bir kitabın kapağına bir ok çiz ve kitabı masanın üzerinde düz it: ok hep aynı yönü gösterir. Şimdi kitabı masanın üzerinde çevir: ok yön değiştirir. Birinci hareket öteleme, ikincisi dönmedir.</p>

  <h3>3.2 Öteleme hareketi</h3>
  <div class="box def"><div class="t">Öteleme hareketi</div>Cismin bütün noktalarının aynı anda, aynı yönde ve aynı miktarda yer değiştirdiği harekettir. Ötelemede cismin üzerine çizilen ok (ya da cismin herhangi iki noktasını birleştiren doğru parçası) hareket boyunca kendine paralel kalır.</div>
  <p>Örnekler: açılan bir çekmece, yukarı çıkan asansör kabini, rampadan kayarak inen bir kutu, raylarda giden bir tren vagonunun gövdesi, yürüyen merdivende kıpırdamadan duran bir yolcu (yere göre). Bu cisimlerin hiçbiri yönünü değiştirmeden yer değiştirir.</p>
  <p><b>Bilgi:</b> Öteleme düz bir çizgi boyunca olabileceği gibi (doğrusal öteleme) eğri bir yol boyunca da olabilir (eğrisel öteleme). Eğrisel ötelemede de cismin bütün noktaları aynı biçimde ve aynı büyüklükte eğriler çizer; ok yine yönünü korur.</p>
  <div class="box warn"><div class="t">Tuzak: "Çember üzerinde gidiyorsa dönüyordur"</div>Dönme dolabın kabini bir çember üzerinde gider, ama kabine çizilen ok hep yukarıyı gösterir: kabinin her köşesi aynı büyüklükte bir çember çizer. Yere göre kabin <b>dönmez, ötelenir</b> (eğrisel öteleme). Dönen, kabinleri taşıyan çarktır. Merak sorusunun cevabı: dönme dolapta dönen çarktır; sen, yerdeki gözlemciye göre ötelenirsin.</div>

  <h3>3.3 Dönme hareketi</h3>
  <div class="box def"><div class="t">Dönme hareketi</div>Cismin bir doğru (dönme ekseni) çevresinde döndüğü harekettir. Eksen üzerindeki noktalar yerinde kalır; öteki noktalar eksen çevresinde çemberler ya da çember yayları çizer. Cisme çizilen ok sürekli yön değiştirir.</div>
  <p>Dönme ekseni cismin içinden geçebilir (vantilatör pervanesi, topaç, çamaşır makinesinin kazanı, kendi ekseni çevresinde dönen Dünya) ya da cismin bir kenarından geçebilir (kapı ve menteşesi, buzdolabının kapağı). Eksene uzak noktalar daha büyük çemberler çizer: kapı açılırken kapının kolu, menteşeye yakın noktalardan daha uzun bir yay çizer. Dönmenin yönü "saat yönünde" ya da "saat yönünün tersine" diye anlatılır.</p>
  <p><b>Bilgi:</b> Saatin yelkovanı da çamaşır makinesinin kazanı da dönme yapar; biri çok yavaş, öteki çok hızlı döner. Bir hareketin türü, hızlı ya da yavaş, büyük ya da küçük olmasına bağlı değildir; yalnız niteliklerine bağlıdır.</p>

  <h3>3.4 Aynı anda iki hareket: yuvarlanan tekerlek</h3>
  <p>Düz yolda kaymadan yuvarlanan bir bisiklet tekerleğinin merkezi düz bir çizgi boyunca ilerler: tekerlek bir bütün olarak <b>ötelenir</b>. Aynı anda tekerlek, merkezinden geçen eksen çevresinde <b>döner</b>. Bisikletin üzerindeki sürücüye göre tekerlek yalnız döner; yerdeki gözlemciye göre ise hem ötelenir hem döner. Kenardaki bir nokta (örneğin sibop) bu iki hareket birleştiği için yerde kemerler çizer.</p>
  <div class="sim">
    <h3>Bir noktayı izle: tekerlek</h3>
    <div class="hint">Üç düğmeyle tekerleğin hareketini seç: yolda yuvarlanma, kilitlenmiş tekerleğin kayması (fren kilitlenmiş gibi) ya da ters çevrilmiş bir bisiklette havada dönme. "Oynat" ile izle ya da "Zaman" sürgüsüyle gez. Yeşil M merkezi, kırmızı K kenardaki bir noktayı (sibop), turuncu A göbekle kenar arasındaki bir noktayı izler; renkli çizgiler bu noktaların izidir. Tekerleğe çizilmiş mavi ok, tekerleğin yönünü koruyup korumadığını gösterir; "Ardışık konumlar" tekerleği her çeyrek turda bir soluk olarak çizer. Görev: Üç durumda K'nin izini karşılaştır. Yuvarlanmadaki kemer hangi iki hareketin birleşimi?</div>
    <div class="ctrl"><button data-tkm="0">Yolda yuvarlanıyor</button><button class="alt" data-tkm="1">Kilitli, kayıyor</button><button class="alt" data-tkm="2">Havada dönüyor</button></div>
    <div class="ctrl"><label><input type="checkbox" id="tkM" checked> M (merkez)</label><label><input type="checkbox" id="tkK" checked> K (kenar)</label><label><input type="checkbox" id="tkA"> A (ara nokta)</label><label><input type="checkbox" id="tkG" checked> Ardışık konumlar</label></div>
    <div class="ctrl"><button id="tkPlay">▶ Oynat</button><label>Zaman <input type="range" id="tkT" min="0" max="100" step="1" value="40"><output id="tkTo">40</output> %</label></div>
    <div class="svgwrap"><svg id="tkSvg" viewBox="0 0 720 300" role="img" aria-label="Yolda yuvarlanan, kayan ya da havada dönen tekerlek ve noktalarının izleri"></svg></div>
    <div class="readout" id="tkOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Yuvarlanan tekerleğin hareketinin iki basit hareketin birleşimi olduğunu: merkez düz bir çizgi boyunca ilerler (öteleme), tekerlek bu merkez çevresinde döner (dönme). Hareketler ayrı ayrı gösterildiğinde (kilitli kayma: yalnız öteleme; havada dönme: yalnız dönme) kenar noktası düz bir çizgi ya da bir çember çizer; ikisi birleşince kemerler çizer. Mavi ok testi: ötelemede ok yönünü korur, dönmede ok döner.</div>

  <h3>3.5 Titreşim hareketi</h3>
  <div class="box def"><div class="t">Titreşim hareketi</div>Bir cismin bir denge konumu çevresinde, aynı yol üzerinde tekrar tekrar gidip gelmesidir. Denge konumu, cismin titreşim başlamadan önce kendi başına durduğu yerdir. Cisim en uç konumlarda bir an durup geri döner; denge konumundan geçerken en hızlıdır.</div>
  <p>Örnekler: çekilip bırakılan gitar teli, yaydaki kütle, diyapazonun kolları, duvar saatinin sarkacı, salıncak, titreşen bir telefon, deprem sırasında binalar, konuşurken ses telleri.</p>
  <p><b>Bilgi:</b> Gerçek titreşimler zamanla söner: hava ve sürtünme yüzünden uç konumlar giderek denge konumuna yaklaşır ve cisim sonunda denge konumunda durur. Titreşimi sürdürmek için cismi dışarıdan tekrar tekrar itmek gerekir; salıncağı itmek gibi.</p>
  <div class="sim">
    <h3>Titreşim: denge konumu çevresinde gidip gelme</h3>
    <div class="hint">Bir sistem seç: yaydaki kütle, sarkaç (salıncak gibi) ya da iki ucu sabit gerilmiş bir tel. Kesikli çizgi denge konumunu, noktalı çizgiler uç konumları gösterir. "Genlik" sürgüsü cismi denge konumundan ne kadar uzağa çekip bıraktığını seçer (sayısal değer yok). "Sönüm" açıksa hava ve sürtünmenin etkisiyle gidip gelmeler giderek küçülür. Mavi ok cisme çizilmiş bir işarettir. "Adım" düğmesi hareketi küçük adımlarla ilerletir (bir tam gidip gelme 8 adım). "Ardışık konumlar" bir tam gidip gelmenin konumlarını soluk olarak çizer. Görev: Cisim nerede en hızlı, nerede bir an duruyor? Mavi ok hangi sistemde yön değiştiriyor?</div>
    <div class="ctrl"><button data-tis="0">Yaydaki kütle</button><button class="alt" data-tis="1">Sarkaç</button><button class="alt" data-tis="2">Gerilmiş tel</button></div>
    <div class="ctrl"><label>Genlik <input type="range" id="tiG" min="1" max="5" step="1" value="3"><output id="tiGo">orta</output></label><label><input type="checkbox" id="tiS"> Sönüm</label><label><input type="checkbox" id="tiGh"> Ardışık konumlar</label></div>
    <div class="ctrl"><button id="tiPlay">▶ Oynat</button><button class="alt" id="tiStep">Adım ›</button><button class="alt" id="tiRe">Yeniden çek ve bırak</button></div>
    <div class="svgwrap"><svg id="tiSvg" viewBox="0 0 720 280" role="img" aria-label="Yaydaki kütle, sarkaç ya da gerilmiş telin denge konumu çevresinde titreşimi"></svg></div>
    <div class="readout" id="tiOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Titreşimin ortak niteliklerini üç farklı sistemde: her birinde bir denge konumu var; cisim bu konum çevresinde aynı yol üzerinde tekrar tekrar gidip geliyor, uç konumlarda bir an durup yön değiştiriyor, denge konumundan en hızlı geçiyor. Sönüm açıkken uç konumlar denge konumuna yaklaşır ama denge konumu değişmez. Mavi ok, titreşimin ötelenerek (yaydaki kütle) ya da dönerek (sarkaç) yapılabildiğini gösterir.</div>
  <div class="box def"><div class="t">Titreşim, öteleme ve dönme birlikte olabilir mi?</div>Öteleme ve dönme, cismin <b>nasıl</b> yer değiştirdiğini anlatır: ok yönünü koruyor mu, cisim bir eksen çevresinde mi dönüyor? Titreşim ise hareketin <b>düzenini</b> anlatır: denge konumu çevresinde tekrarlı gidip gelme. Bu yüzden bir titreşim ötelenerek (yaydaki kütle: ok hep aynı yönde) ya da dönerek (sarkaç, salıncak: ok bir sağa bir sola eğiliyor) yapılabilir. Bir hareketi tek bir gruba koymamız istendiğinde önce tekrarlı gidip gelmeye bakarız: varsa hareketi "titreşim" diye adlandırırız.</div>
  <div class="box warn"><div class="t">Tuzak: "Titreşim küçük ve hızlı bir sarsıntıdır"</div>Titreşim küçük ya da hızlı olmak zorunda değildir: salıncağın yavaş ve geniş gidip gelmesi de titreşimdir. Öte yandan sürekli aynı yönde dönen bir pervane titreşim yapmaz: hareketi her turda tekrarlansa da bir denge konumu çevresinde ileri geri gidip gelmez.</div>

  <h3>3.6 Sınıflandırma: ayrıştır, grupla, adlandır</h3>
  <ol class="steps">
    <li><b>Nitelikleri belirle:</b> Hareketi gözle; ok testini uygula, yerinde kalan noktaları (ekseni) ara, denge konumu çevresinde gidip gelme olup olmadığına bak.</li>
    <li><b>Ayrıştır:</b> Hangi ölçütü kullandığını söyle ("ok yön değiştiriyor mu?" gibi) ve hareketleri bu ölçüte göre birbirinden ayır.<div class="why">Ölçüt söylenmeden yapılan gruplama ne doğru ne yanlış olabilir; aynı hareketler farklı ölçütlerle farklı gruplara düşer (Etkileşim sekmesindeki ölçüt laboratuvarı).</div></li>
    <li><b>Grupla:</b> Ortak özelliği olan hareketleri bir araya getir.</li>
    <li><b>Adlandır:</b> Her gruba ortak niteliği anlatan bir ad ver: "yönünü koruyarak yer değiştirenler" grubunun adı öteleme, "bir eksen çevresinde dönenler" grubunun adı dönme, "denge konumu çevresinde tekrar tekrar gidip gelenler" grubunun adı titreşimdir.</li>
  </ol>
  <div class="box def"><div class="t">Tek etiketli sınıflandırmada karar sırası</div>1) Denge konumu çevresinde tekrarlı gidip gelme var mı? Evet → <b>titreşim</b>. &nbsp; 2) Yoksa: cisme çizilen ok yön değiştiriyor mu? Hayır → <b>öteleme</b>; evet → <b>dönme</b> var. Dönme ekseni de bir yerden bir yere taşınıyorsa hareket <b>öteleme + dönme</b> (birleşik hareket) olur. &nbsp; 3) Her zaman gözlemciyi ve parçayı belirt: "yerdeki gözlemciye göre tekerlek", "makinenin kazanı" gibi.</div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>Aynı üç hareket türü gözle göremediğimiz ölçekte de karşımıza çıkar. Çok atomlu bir gazın (örneğin su buharının ya da karbondioksidin) molekülleri bir bütün olarak bir yerden bir yere gider (öteleme), kendi çevrelerinde döner (dönme), molekülü oluşturan atomlar arasındaki bağlar da uzayıp kısalarak titreşir (titreşim). Üst sınıflarda maddenin ısı alıp vermesi incelenirken bu üç hareket ayrı ayrı ele alınır. Bu kutudan soru gelmez.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · İzmit sahil yolunda bisiklet: tek araç, çok hareket</h3>
    <p><b>Durum:</b> Bir bisikletli İzmit sahil yolunda, düz bir yolda pedal çeviriyor. Bisikletin kadrosu, tekerlekleri, pedal kolları ve zinciri aynı anda hareket ediyor.</p>
    <p><b>Kavramla bağ:</b> "Bisiklet hangi hareketi yapar?" sorusu eksiktir: her parçayı ayrı ayrı ve bir gözlemciye göre incelemek gerekir.</p>
    <p><b>Analiz:</b> Yerdeki gözlemciye göre kadro öteleme yapar: kadroya çizilen ok yön değiştirmez. Tekerlekler öteleme + dönme yapar. Pedal kolları kadroya bağlı bir eksen çevresinde döner, bu eksen de bisikletle birlikte ilerler: öteleme + dönme. Zincirin dişliler arasındaki düz kısımlarındaki halkalar bisiklete göre ötelenir, dişlilerin üzerindeki halkalar dişli ekseni çevresinde döner. Sürücüye göre ise kadro durur, tekerlekler yalnız döner.</p>
    <p><b>Sonuç:</b> Tek bir araç bile farklı parçalarında farklı hareket türleri barındırır. Bir hareketi sınıflandırırken hangi parçaya ve kime göre baktığını söylemek gerekir.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Çamaşır makinesi ve mikser: dönmeden doğan titreşim</h3>
    <p><b>Durum:</b> Çamaşır makinesi sıkma programında: kazan çok hızlı dönüyor, makinenin gövdesi titriyor. Çamaşırlar kazanın bir yanında toplanırsa titreşim artıyor; ayakları iyi ayarlanmamış bir makine yerinde azar azar kayabiliyor. Mutfakta mikserin çırpıcıları dönerken mikserin gövdesi de elde hafifçe titriyor.</p>
    <p><b>Kavramla bağ:</b> Bir parçadaki dönme, başka bir parçada titreşime yol açabiliyor; titreşen bir cisim de zamanla yer değiştirebiliyor.</p>
    <p><b>Analiz:</b> Kazan, makineye göre sabit bir eksen çevresinde döner: dönme. Gövde, yerdeki gözlemciye göre denge konumu çevresinde küçük gidip gelmeler yapar: titreşim. Makine kayarsa gövdenin bütünü yön değiştirmeden yer değiştirir: öteleme. Mikserin çırpıcıları dönme, gövdesi titreşim yapar.</p>
    <p><b>Sonuç:</b> Çamaşırlar bir yana toplanınca dönen yük dengesiz olur ve gövdeyi daha çok sarsar. Makinenin ayaklarını ayarlayıp düz bir zemine oturtmak titreşimi azaltır ve kaymayı önler. Aynı makinede üç hareket türü birden görülebilir.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Telefonun titreşim modu</h3>
    <p><b>Durum:</b> Sessiz moddaki bir telefon, mesaj gelince masanın üzerinde titriyor ve bazen azar azar kayıyor.</p>
    <p><b>Kavramla bağ:</b> Dışarıda hissettiğimiz titreşim, telefonun içindeki küçük bir dönme ya da gidip gelme hareketiyle üretilir.</p>
    <p><b>Analiz:</b> Birçok telefonda titreşimi, ekseninde ağırlığı bir yana kaymış küçük bir parçayı döndüren minik bir motor üretir; bazı telefonlarda ise küçük bir kütle ileri geri gidip gelir. Dönen dengesiz parça telefonun gövdesini bir o yana bir bu yana iter: gövde denge konumu çevresinde titreşir. Telefon masada kaydığında gövdenin bütünü yönünü koruyarak yer değiştirir: öteleme.</p>
    <p><b>Sonuç:</b> İçerideki dönme, dışarıda titreşim olarak hissedilir. Küçük bir cihazda bile hareket türleri birbirine bağlıdır; mühendisler bir hareketi istedikleri türe çevirmek için bu bağlantıları kullanır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Deprem: tek olayda üç hareket türü</h3>
    <p><b>Durum:</b> 17 Ağustos 1999 Kocaeli depremi gibi bir depremde zemin ve binalar sarsılır. Bir evde tavandan sarkan avize sallanır, raftaki şişeler kayar ya da devrilir, duvara sabitlenmemiş dolaplar devrilebilir.</p>
    <p><b>Kavramla bağ:</b> Aynı olaydaki farklı cisimler farklı hareket türleri yapar; her birini nitelik sorularıyla ayrı ayrı sınıflandırabiliriz.</p>
    <p><b>Analiz:</b> Zemin ve bina denge konumları çevresinde gidip gelir: titreşim. Avize askı noktası çevresinde dönerek gidip gelir: dönme + titreşim. Rafta yönünü koruyarak kayan şişe: öteleme. Devrilen dolap, alt kenarından geçen eksen çevresinde döner: dönme.</p>
    <p><b>Sonuç:</b> Deprem hazırlığında önerilen önlemlerden biri dolap ve rafları duvara sabitlemektir: bu, dolabın alt kenarı çevresinde dönerek devrilmesini önler. Ağır eşyaları alt raflara koymak da kaymayı ve düşmeyi azaltır. Hangi hareketi önlemek istediğimizi bilmek, doğru önlemi seçmemizi sağlar.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Hareket galerisi: sınıflandır</h3>
    <div class="hint">Her kartta bir hareketi izle ve onu tek bir kutuya koy: Öteleme, Dönme ya da Titreşim. Karar sırası: önce "Denge konumu çevresinde tekrar tekrar gidip geliyor mu?" (evet → titreşim), sonra "Mavi ok yön değiştiriyor mu?" (hayır → öteleme, evet → dönme). Çekmece, kapı ve asansör gibi bazı animasyonlar bir kez hareket edip başa sarar; bu başa sarma gidip gelme değildir. Animasyon durduğunda hareketin ardışık konumları soluktan koyuya doğru çizilir. 15 kartın sonunda oluşturduğun grupları adlarıyla görürsün.</div>
    <div class="ctrl"><button id="hgPlay">▶ Oynat</button><button class="alt" id="hgPrev">← Önceki</button><button class="alt" id="hgNext">Sonraki →</button><button class="alt" id="hgReset">Baştan başla</button></div>
    <div class="svgwrap"><svg id="hgSvg" viewBox="0 0 720 295" role="img" aria-label="Hareket kartı: animasyonlu cisim"></svg></div>
    <div class="ctrl"><button class="alt" data-hgk="Ö">Öteleme</button><button class="alt" data-hgk="D">Dönme</button><button class="alt" data-hgk="T">Titreşim</button></div>
    <div class="readout" id="hgOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Hareketleri niteliklerine göre ayrıştırıp üç gruba toplamayı ve grupları adlandırmayı: her kartta önce tekrarlı gidip gelmeye, sonra mavi okun yönüne bakarak karar verilir. Hareketin hızlı ya da yavaş, büyük ya da küçük olması türünü değiştirmez. Son tablo, oluşturduğun grupları adlarıyla ve yanlış yerleştirdiğin kartlarla birlikte gösterir.</div>
  <div class="sim">
    <h3>Birleşik hareket ayrıştırıcı</h3>
    <div class="hint">Bir cisim seç ve izle. Yerdeki gözlemciye göre bu cisimde (ya da parçalarında) hangi hareket türleri var? Öteleme, dönme ve titreşim kutularından gerekenleri işaretle ve "Kontrol et"e bas. "Ayrıştır" açıkken hareketin bileşenleri çizilir: yeşil kesikli düz çizgi taşınan merkezin ya da eksenin yolu ya da denge konumu, kırmızı kesikli çember ya da yay eksen çevresindeki dönüş. Mavi ok her zaman cisme çizilmiş işarettir.</div>
    <div class="ctrl"><button data-bho="0">Tekerlek</button><button class="alt" data-bho="1">Salıncak</button><button class="alt" data-bho="2">Rüzgâr gülü</button><button class="alt" data-bho="3">Matkap ucu</button><button class="alt" data-bho="4">Çamaşır makinesi</button><button class="alt" data-bho="5">Dönme dolap kabini</button></div>
    <div class="ctrl"><button id="bhPlay">▶ Oynat</button><button class="alt" id="bhSep">Ayrıştır: kapalı</button></div>
    <div class="svgwrap"><svg id="bhSvg" viewBox="0 0 720 280" role="img" aria-label="Birden fazla hareket türü yapan cisim ve hareket bileşenleri"></svg></div>
    <div class="ctrl"><label><input type="checkbox" id="bhO"> Öteleme</label><label><input type="checkbox" id="bhD"> Dönme</label><label><input type="checkbox" id="bhT"> Titreşim</label><button id="bhCheck">Kontrol et</button></div>
    <div class="readout" id="bhOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Birçok gerçek hareketin birden fazla türü aynı anda içerdiğini ve bir makinenin farklı parçalarının farklı hareket yapabildiğini. "Ayrıştır" görünümü hareketi bileşenlerine ayırır: taşınan eksen (öteleme), eksen çevresinde dönüş (dönme), denge konumu çevresinde gidip gelme (titreşim). Dönme dolap kabini, çember üzerinde gitmenin dönme anlamına gelmediğini gösterir: kabinin iki köşesi aynı büyüklükte, kaymış çemberler çizer.</div>
  <div class="sim">
    <h3>Ölçüt laboratuvarı: ayrıştır, grupla, adlandır</h3>
    <div class="hint">En çok iki ölçüt seç: 12 kart, seçtiğin ölçütlerin cevaplarına göre kendiliğinden gruplara ayrılır (üçüncü bir ölçüt seçersen ilk seçtiğin bırakılır). Önce her gruba kendin bir ad bul, sonra "Adları göster" ile karşılaştır. Bir görev seçip ölçütleri ayarla ve "Kontrol et"e bas. Kartlardaki hareketler yerdeki bir gözlemciye göredir.</div>
    <div class="ctrl"><button data-olk="0">Ok yön değiştiriyor mu?</button><button class="alt" data-olk="1">Tekrarlı gidip gelme var mı?</button><button class="alt" data-olk="2">Başka yere taşınıyor mu?</button><button class="alt" data-olk="3">Motorlu mu?</button></div>
    <div class="ctrl"><button class="alt" id="olName">Adları göster</button><button class="alt" data-olg="0">Görev 1</button><button class="alt" data-olg="1">Görev 2</button><button class="alt" data-olg="2">Görev 3</button><button id="olCheck">Kontrol et</button></div>
    <div id="olBox" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin:8px 0"></div>
    <div class="readout" id="olOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir sınıflandırmanın seçilen ölçüte bağlı olduğunu: aynı 12 hareket, farklı ölçütlerle farklı gruplara ayrılır. Ok ölçütü dönme niteliğini, gidip gelme ölçütü titreşimi, taşınma ölçütü öteleme niteliğini ayırır; iki ölçüt birlikte kullanılınca birleşik hareketler ayrı bir grupta toplanır. "Motorlu mu?" gibi hareketin biçimiyle ilgisi olmayan bir ölçüt ise aynı türden hareketleri ayrı gruplara düşürür.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Galerideki 15 kartın hepsini karar sırasıyla sınıflandır. Hangi kartta takıldın, hangi nitelik sorusu karar vermene yardım etti? &nbsp; 2) Ayrıştırıcıda "Ayrıştır"ı aç ve tekerlek ile dönme dolap kabinini karşılaştır. İkisinde de noktalar çember çiziyor gibi; fark nerede? &nbsp; 3) Ölçüt laboratuvarında yalnız "Tekrarlı gidip gelme var mı?" ölçütünü seç, sonra "Ok yön değiştiriyor mu?" ölçütünü ekle. Titreşim grubu nasıl ikiye ayrıldı ve bu iki alt gruba hangi adları verirdin?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Aşağıdaki üç hareketin niteliklerini belirle ve türünü adlandır: (a) açılan bir çekmece, (b) çalışan bir tavan vantilatörünün pervanesi, (c) çekilip bırakılan bir gitar teli.</h3>
    <ol class="steps"><li>(a) Çekmeceye bir ok çiz: çekmece açılırken ok hep aynı yönü gösterir; çekmecenin bütün noktaları aynı yönde, aynı miktarda yer değiştirir → <b>öteleme</b>.<div class="why">Ok testi ötelemeyi hızla tanır: ok yönünü koruyorsa cisim dönmüyor demektir.</div></li>
    <li>(b) Pervanenin göbeği yerinde kalır; kanatların uçları göbekten geçen eksen çevresinde çember çizer; ok sürekli yön değiştirir → <b>dönme</b>.<div class="why">Yerinde kalan noktalar dönme eksenini gösterir. Pervane hep aynı yönde döndüğü için gidip gelme (titreşim) yoktur.</div></li>
    <li>(c) Tel, düz durduğu konum (denge konumu) çevresinde aynı yol üzerinde tekrar tekrar gidip gelir → <b>titreşim</b>.<div class="why">Telin uçları sabittir, ortası en geniş gidip gelmeyi yapar. Hareketin tekrarlı ve ileri geri olması titreşimin işaretidir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Bir kapı açılırken kapının kolu ve menteşeye yakın bir noktası nasıl hareket eder? Kapının hareket türü nedir?</h3>
    <ol class="steps"><li>Menteşe üzerindeki noktalar yerinde kalır: bu noktaların oluşturduğu doğru dönme eksenidir.<div class="why">Dönme ekseni her zaman cismin ortasından geçmez; kapıda cismin bir kenarındadır.</div></li>
    <li>Kol da menteşeye yakın nokta da eksen çevresinde bir yay çizer; kolun çizdiği yay daha büyüktür.<div class="why">Eksene uzak noktalar aynı sürede daha uzun yay çizer. (Hafta 5'te gördüğün gibi kapıyı kolundan itmek de daha kolaydır; kol bu yüzden menteşeden uzağa takılır.)</div></li>
    <li>Kapıya çizilen ok yön değiştirir → kapının hareketi <b>dönme</b>dir.<div class="why">Bir kez açılan kapı gidip gelmez; bu yüzden titreşim yoktur. Kolun yer değiştirmesi öteleme için yetmez: ötelemede bütün noktalar aynı biçimde yer değiştirmelidir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Düz yolda giden bir bisikletin ön tekerleğinde göbek (merkez) ve sibop nasıl hareket eder? Tekerleğin hareketi hangi türlerin birleşimidir? Sürücüye göre ne değişir?</h3>
    <ol class="steps"><li>Göbek, bisikletle birlikte düz bir çizgi boyunca ilerler: tekerlek bir bütün olarak <b>ötelenir</b>.<div class="why">Merkezin yolu, cismin bir bütün olarak nereye gittiğini gösterir.</div></li>
    <li>Tekerleğe çizilen ok döner; göbeğe göre bakıldığında sibop göbek çevresinde bir çember çizer: tekerlek <b>döner</b>.<div class="why">Göbeğe göre bakınca öteleme "kaybolur", geriye yalnız dönme kalır.</div></li>
    <li>Yerdeki gözlemciye göre sibop bu iki hareketin birleşimini yapar: yerde kemerler çizer, yere değdiği an bir an durur → tekerleğin hareketi <b>öteleme + dönme</b>.<div class="why">Sibop alçalıp yükselse de titreşim yapmaz: aynı yol üzerinde gidip gelmez, sürekli ilerler. Konu sekmesindeki "Bir noktayı izle" simülasyonunda dene.</div></li>
    <li>Sürücüye göre göbek yerinde durur; tekerlek yalnız döner.<div class="why">Hareketin türü gözlemciye bağlıdır: sürücü bisikletle birlikte ötelendiği için tekerleğin ötelemesini görmez.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Şu hareketleri tek etiketle ayrıştır, gruplandır ve adlandır: asansör kabini, saatin yelkovanı, diyapazonun kolları, rampadan kayan kutu, yerinde dönen topaç, yaydaki kütle, açılan çekmece, duvar saatinin sarkacı.</h3>
    <ol class="steps"><li>Nitelikleri belirle: her hareket için iki soru sor (ok yön değiştiriyor mu? denge konumu çevresinde tekrarlı gidip gelme var mı?).
      <div style="overflow-x:auto"><table><tr><th>Hareket</th><th>Ok yön değiştiriyor mu?</th><th>Tekrarlı gidip gelme?</th></tr>
      <tr><td>Asansör kabini</td><td>hayır</td><td>hayır</td></tr><tr><td>Yelkovan</td><td>evet</td><td>hayır</td></tr><tr><td>Diyapazonun kolları</td><td>— (kollar bükülür)</td><td>evet</td></tr><tr><td>Kayan kutu</td><td>hayır</td><td>hayır</td></tr>
      <tr><td>Topaç</td><td>evet</td><td>hayır</td></tr><tr><td>Yaydaki kütle</td><td>hayır</td><td>evet</td></tr><tr><td>Çekmece</td><td>hayır</td><td>hayır</td></tr><tr><td>Sarkaç</td><td>evet</td><td>evet</td></tr></table></div>
      <div class="why">Önce gözlem, sonra grup: nitelikleri yazmadan gruplamak tahminden öteye geçmez.</div></li>
    <li>Ayrıştır, birinci ölçüt (tekrarlı gidip gelme): diyapazonun kolları, yaydaki kütle ve sarkaç ayrılır → <b>titreşim</b>.<div class="why">Karar sırası tekrarlı gidip gelmeyi öncelediği için dönerek gidip gelen sarkaç ile ötelenerek gidip gelen yaydaki kütle aynı gruba girer.</div></li>
    <li>Kalanlara ikinci ölçüt (ok): ok yönünü koruyan asansör kabini, kutu ve çekmece → <b>öteleme</b>; ok dönen yelkovan ve topaç → <b>dönme</b>.<div class="why">İkinci ölçüt, birincinin ayıramadığı hareketleri ayırır. Yelkovanın çok yavaş dönmesi onu ötelemeye çevirmez.</div></li>
    <li>Adlandır: Öteleme {asansör kabini, kutu, çekmece} · Dönme {yelkovan, topaç} · Titreşim {diyapazonun kolları, yaydaki kütle, sarkaç}.<div class="why">Grubun adı ortak niteliği söylemelidir: "yönünü koruyarak yer değiştirenler" grubunun adı ötelemedir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Merak sorusu: dönme dolabın kabini. Kabinin iki köşesini izle; yere göre hangi yolları çizerler? Kabinin ve çarkın hareket türleri nedir? Çarkla birlikte dönen bir gözlemci kabini nasıl görür?</h3>
    <ol class="steps"><li>Kabin hep dik kaldığı için sol üst köşe ile sağ alt köşe aynı büyüklükte çemberler çizer; bu çemberler birbirinden kaymıştır (merkezleri farklıdır).<div class="why">Ötelemede bütün noktalar aynı biçimde yer değiştirir; yol eğri olsa da bu değişmez.</div></li>
    <li>Kabine çizilen ok hep yukarıyı gösterir → yere göre kabin <b>eğrisel öteleme</b> yapar.<div class="why">Çember üzerinde gitmek dönme için yetmez: belirleyici olan, cismin yönünü değiştirip değiştirmediğidir.</div></li>
    <li>Çark ve kolları, merkezden geçen eksen çevresinde döner; bir kola çizilen ok yön değiştirir → <b>dönme</b>.<div class="why">Kolun iki ucunun çizdiği çemberler aynı merkezlidir ama farklı büyüklüktedir: dönmenin işareti budur.</div></li>
    <li>Çarkla birlikte dönen (bir kola oturmuş) gözlemciye göre kabinin askı noktası yerinde durur ve kabin bu nokta çevresinde döner.<div class="why">Aynı kabin yere göre ötelenir, çarka göre döner. Hareket türünü söylerken gözlemciyi belirtmek gerekir; referans fikrini Hafta 10'da işleyeceğiz.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Ölçüt seçimi: titreşim mi, dönme mi? Bir öğrenci salıncağı vantilatör pervanesiyle aynı gruba, yaydaki kütleyi asansör kabiniyle aynı gruba koyuyor. Başka bir öğrenci salıncak ile yaydaki kütleyi aynı gruba koyuyor. Hangisi doğrudur?</h3>
    <ol class="steps"><li>Ok testi: salıncakta ve pervanede ok yön değiştirir, yaydaki kütlede ve asansör kabininde değiştirmez. Birinci öğrencinin ölçütü "ok yön değiştiriyor mu?" ise gruplaması tutarlıdır.<div class="why">Bir gruplama ancak kullanılan ölçüte göre doğru ya da yanlış olabilir.</div></li>
    <li>Denge konumu ölçütü: salıncak ve yaydaki kütle denge konumu çevresinde tekrar tekrar gidip gelir; pervane ve asansör kabini gidip gelmez. İkinci öğrencinin ölçütü "tekrarlı gidip gelme var mı?" ise o da tutarlıdır.<div class="why">Pervane de her turda aynı konuma gelir, ama ileri geri değil hep aynı yönde döner; denge konumu çevresinde gidip gelme yoktur.</div></li>
    <li>Sonuç: İki ölçüt birbirinden bağımsız iki niteliği yoklar. Salıncak <b>dönme + titreşim</b>, yaydaki kütle <b>öteleme + titreşim</b>, pervane yalnız <b>dönme</b>, asansör kabini yalnız <b>öteleme</b> yapar.<div class="why">İki öğrenci de doğru gruplamış ama farklı soruları cevaplamış; tam bir sınıflandırma iki ölçütü birlikte kullanır (Etkileşim sekmesindeki ölçüt laboratuvarı).</div></li></ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Aksi belirtilmedikçe hareketler yerdeki bir gözlemciye göre sınıflandırılır. Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Öteleme</b>Cismin bütün noktaları aynı anda, aynı yönde, aynı miktarda yer değiştirir; cisme çizilen ok yönünü korur. Doğrusal (çekmece, asansör) ya da eğrisel (dönme dolap kabini) olabilir.</div>
    <div class="card"><b>Dönme</b>Cisim bir eksen çevresinde döner: eksendeki noktalar yerinde kalır, öteki noktalar çember ya da yay çizer, ok yön değiştirir. Eksen cismin içinden (pervane) ya da kenarından (kapı) geçebilir.</div>
    <div class="card"><b>Titreşim</b>Cisim bir denge konumu çevresinde aynı yol üzerinde tekrar tekrar gidip gelir; uç konumlarda bir an durur, denge konumundan en hızlı geçer, zamanla söner. Ötelenerek (yaydaki kütle) ya da dönerek (sarkaç) yapılabilir.</div>
    <div class="card"><b>Sınıflandırma</b>Nitelik belirle → ölçütü söyleyerek ayrıştır → grupla → adlandır. Birleşik hareketler: tekerlek öteleme + dönme, salıncak dönme + titreşim. Parçayı ve gözlemciyi belirt: sürücüye göre tekerlek yalnız döner.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Ötelemeyi "düz bir çizgide gitmek" sanmak: dönme dolap kabini çember üzerinde gittiği hâlde yönünü koruduğu için öteleme yapar.</li>
    <li>Çember üzerinde giden her cismi "dönüyor" saymak; ok testini yapmamak. Dönmede cisme çizilen ok da döner.</li>
    <li>Titreşimi yalnız "küçük ve hızlı sarsıntı" sanmak (salıncağın yavaş gidip gelmesi de titreşimdir) ya da hep aynı yönde dönen bir pervaneyi titreşim saymak.</li>
    <li>Bir cismin bütününe tek bir hareket türü yapıştırmak: parçaları (tekerlek ve kadro, kazan ve gövde) ayrı ayrı incelememek, birleşik harekette bir türü (tekerlekteki ötelemeyi) unutmak.</li>
    <li>Gruplarken ölçütü söylememek ya da hareket türünü söylerken gözlemciyi belirtmemek: aynı kabin yere göre ötelenir, çarka göre döner.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü: Hafta 10 · Hareketin temel kavramları</div>Bu hafta hareketleri türlerine ayırdık. Hafta 10'da hareketi anlatan kavramları gözlemlerden yola çıkarak tanımlayacağız: referans noktası, konum, alınan yol, yer değiştirme, sürat, hız ve ivme (ivme yalnız kavram olarak; grafik ve ivme hesabı yok). Hazırlık sorusu: Dönme dolabın kabini bir tam tur atıp başladığı yere döndüğünde "kabin ne kadar yol aldı?" ile "kabin başladığı yerden ne kadar uzaklaştı?" sorularının cevabı aynı mıdır? <b>Ara değerlendirme:</b> AD-2, Hafta 12'den sonra yapılacak ve H5–H12 haftalarını kapsayacak.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

MINI_L=[
 {"s":'<span class="tag">Hafta 5 · kuvvet</span> Aynı büyüklükteki kuvvetle itildiğinde bir kapı, kolunun bulunduğu kenardan kolay; menteşeye yakın yerinden zor açılıyor. Bu durum kuvvetin hangi özelliğinin önemli olduğunu gösterir?',"o":['Uygulama noktası','Büyüklüğü','Birimi','Temas kuvveti mi alan kuvveti mi olduğu'],"a":0,"e":"Kuvvetin büyüklüğü iki durumda da aynı; değişen, kuvvetin kapının neresine uygulandığıdır (H5: kuvvetin uygulama noktası). Birim ve kuvvetin türü de değişmiyor. Kapı açılırken menteşeden geçen eksen çevresinde döner: bu haftanın dönme hareketi."},
 {"s":'<span class="tag">Hafta 3 · vektörler</span> Aşağıdakilerden hangisi yalnız büyüklükle tam olarak ifade edilemez, yönünün de belirtilmesi gerekir?',"o":['Bir kutuya uygulanan kuvvet','Bir kutunun kütlesi','Odanın sıcaklığı','Bir filmin süresi'],"a":0,"e":"Kuvvet vektörel bir niceliktir: büyüklüğü yanında doğrultusu ve yönü de gerekir (H3). Kütle, sıcaklık ve süre skalerdir. Hareket türlerinde de yön önemlidir: dönmede 'saat yönünde' ya da 'tersine', titreşimde ise yön sürekli tersine döner."},
 {"s":'<span class="tag">Hafta 1 · alt dallar</span> Cisimlerin hareketini ve harekete neden olan kuvvetleri inceleyen fizik alt dalı hangisidir?',"o":['Mekanik','Optik','Termodinamik','Nükleer fizik'],"a":0,"e":"Hareket ve kuvvet mekaniğin konusudur (H1). Optik ışığı, termodinamik ısı ve sıcaklığı, nükleer fizik çekirdeğin yapısını ve tepkimelerini inceler. Öteleme, dönme ve titreşim de mekaniğin temel hareket türleridir."}]

QUIZ_L=[
 {"s":"Bir cisim hareket ederken üzerine çizilen ok hep aynı yönü gösteriyor ve cismin bütün noktaları aynı yönde, aynı miktarda yer değiştiriyor. Bu hareketin türü nedir?","o":['Öteleme','Dönme','Titreşim','Dönme ve titreşim birlikte'],"a":0,"e":"Bütün noktaların aynı biçimde yer değiştirmesi ve okun yönünü koruması ötelemenin tanımıdır. Dönmede ok yön değiştirir; titreşimde cisim bir denge konumu çevresinde gidip gelir. Soruda ne yön değişimi ne gidip gelme var."},
 {"s":"Aşağıdakilerden hangisi dönme hareketine örnektir?","o":['Vantilatörün pervanesi','Açılan bir çekmece','Çekilip bırakılan gitar teli','Raylarda ilerleyen tren vagonu'],"a":0,"e":"Pervanenin göbeği yerinde kalır, kanatların noktaları göbekten geçen eksen çevresinde çember çizer: dönme. Açılan çekmece ve vagonun gövdesi öteleme, gitar teli titreşim yapar."},
 {"s":"Titreşim hareketini öteki hareket türlerinden ayıran nitelik hangisidir?","o":['Bir denge konumu çevresinde tekrar tekrar gidip gelme','Bir eksen çevresinde hep aynı yönde dönme','Bütün noktaların aynı yönde, eşit miktarda yer değiştirmesi','Çok küçük ve çok hızlı hareket etme'],"a":0,"e":"Titreşimin ayırt edici niteliği denge konumu çevresinde tekrarlı gidip gelmedir. Hep aynı yönde dönmek dönmenin, bütün noktaların eşit yer değiştirmesi ötelemenin niteliğidir. Küçük ve hızlı olmak gerekmez: salıncak yavaş ve geniş gidip gelir, yine de titreşim yapar."},
 {"tag":'bağlam',"s":"Kocaeli'de bir apartmanın asansörü zemin kattan 5. kata durmadan çıkıyor. Yerdeki bir gözlemciye göre asansör kabininin bu hareketi hangi türdendir?","o":['Öteleme','Dönme; çünkü kabini çeken makara dönmektedir','Titreşim; çünkü asansör gün boyu inip çıkmaktadır','Öteleme ve dönme birlikte'],"a":0,"e":"Kabinin bütün noktaları aynı anda aynı miktarda yukarı gider; kabine çizilen ok yönünü korur: öteleme. Makaranın dönmesi makaranın hareketidir, kabinin değil (farklı parçalar farklı hareket yapabilir). Gün içindeki inip çıkmalar bir denge konumu çevresinde düzenli gidip gelme değildir; soruda da tek bir çıkış anlatılıyor."},
 {"s":"Düz bir yolda kaymadan yuvarlanan bir bisiklet tekerleğinin yerdeki gözlemciye göre hareketi için hangisi doğrudur?","o":['Öteleme ve dönme birlikte','Yalnız dönme; çünkü tekerleğin her noktası merkezi çevresinde döner','Yalnız öteleme; çünkü bisiklet ve tekerlek birlikte ilerler','Titreşim; çünkü sibop bir alçalıp bir yükselir'],"a":0,"e":"Tekerleğin merkezi düz bir çizgi boyunca ilerler (öteleme), tekerlek de bu merkezden geçen eksen çevresinde döner (dönme). 'Yalnız dönme' bisikletin sürücüsüne göre doğru olurdu; 'yalnız öteleme' tekerleğe çizilen okun döndüğünü gözden kaçırır. Sibop alçalıp yükselse de aynı yol üzerinde gidip gelmez, kemerler çizerek ilerler: titreşim değildir."},
 {"tag":'bağlam',"s":"Bir çamaşır makinesi sıkma programında çalışırken kazanı hızla dönüyor, gövdesi ise yerinde hafifçe titriyor. Bu gözlem için hangisi doğrudur?","o":['Aynı makinenin farklı parçaları farklı türde hareket yapabilir','Kazan döndüğü için makinenin bütün parçaları dönme yapar','Gövde titrediği için kazan da yalnız titreşim yapar','Makine yerinden ayrılmadığı için parçalarının hiçbiri hareket etmiş sayılmaz'],"a":0,"e":"Kazan sabit bir eksen çevresinde döner, gövde ise denge konumu çevresinde gidip gelir: aynı makinede dönme ve titreşim birlikte bulunur. Bir parçanın hareket türü bütün makineye genellenemez. Makinenin yerinden ayrılmaması hareketsiz olduğunu göstermez: dönme ve titreşim yerinde yapılabilir."},
 {"s":"Bir salıncak en alt noktası çevresinde ileri geri sallanıyor. Oturağa çizilen bir ok, salıncak öne çıkınca bir yana, geri gidince öbür yana eğiliyor. Salıncağın hareketinde hangi hareket türleri birlikte bulunur?","o":['Dönme ve titreşim','Öteleme ve dönme','Öteleme ve titreşim','Yalnız öteleme'],"a":0,"e":"Zincirler ve oturak askı ekseni çevresinde yay çizer, ok yön değiştirir: dönme. Hareket en alt nokta (denge konumu) çevresinde tekrar tekrar gidip gelir: titreşim. Ok yönünü korumadığı için öteleme yoktur; salıncağın alçalıp yükselmesi onu öteleme yapmaz."},
 {"s":"Bir öğrenci bir kapının yüzeyine ok çiziyor. Kapı açılırken okun yön değiştirdiğini, menteşe üzerindeki noktaların ise yerinde kaldığını gözlüyor. Öğrenci hangi sonuca varmalıdır?","o":['Kapı, menteşeden geçen eksen çevresinde dönme yapar','Kapı öteleme yapar; çünkü kapının kolu yer değiştirir','Kapı titreşim yapar; çünkü açılıp kapanabilir','Kapı hareket etmez; çünkü menteşesi yerinde kalır'],"a":0,"e":"Yerinde kalan noktaların oluşturduğu doğru (menteşe ekseni) dönme eksenidir; öteki noktalar bu eksen çevresinde yay çizer ve ok yön değiştirir: dönme. Kolun yer değiştirmesi öteleme için yetmez; ötelemede bütün noktalar aynı biçimde yer değiştirir. Bir kez açılan kapı gidip gelmez; menteşenin yerinde kalması kapının geri kalanının hareket ettiği gerçeğini değiştirmez."},
 {"s":"Aşağıdaki hareketler tek etiketle 'öteleme', 'dönme' ve 'titreşim' gruplarına ayrılacak. Kural: denge konumu çevresinde tekrarlı gidip gelme olan hareket titreşim grubuna konur.<br>I. Diyapazonun kolları · II. Saatin yelkovanı · III. Rampadan kayan kutu · IV. Yaydaki kütlenin aşağı yukarı gidip gelmesi · V. Yerinde dönen topaç<br>Hangi gruplama doğrudur?","o":['Öteleme: III · Dönme: II, V · Titreşim: I, IV','Öteleme: III, IV · Dönme: II, V · Titreşim: I','Öteleme: III · Dönme: I, II, V · Titreşim: IV','Öteleme: II, III · Dönme: V · Titreşim: I, IV'],"a":0,"e":"Kutu ötelenir; yelkovan ve topaç dönme yapar; diyapazonun kolları ve yaydaki kütle denge konumu çevresinde tekrar tekrar gidip gelir, kurala göre titreşim grubuna girer. Yaydaki kütlenin oku yönünü korur (ötelenerek titreşir), ama kural tekrarlı gidip gelmeyi önceliyor. Diyapazonun kolları bir eksen çevresinde dönmez; yelkovanın çok yavaş olması onu ötelemeye çevirmez."},
 {"tag":'bağlam',"s":"Lunaparktaki dönme dolabın çarkı dönerken kabinler hep dik kalıyor; bir kabine çizilen ok hareket boyunca hep yukarıyı gösteriyor. Yerdeki bir gözlemciye göre kabinin hareketi için hangisi doğrudur?","o":['Kabin çember üzerinde gittiği hâlde öteleme yapar','Kabin bir çember üzerinde gittiği için dönme hareketi yapar','Kabin bir alçalıp bir yükseldiği için titreşim hareketi yapar','Kabin aynı anda hem dönme hem titreşim hareketi yapar'],"a":0,"e":"Ok yönünü koruyor ve kabinin her noktası aynı büyüklükte bir çember çiziyor: bu eğrisel ötelemedir. Çember üzerinde gitmek dönme için yetmez; dönmede cisme çizilen ok da döner (çarkın kollarında olduğu gibi). Kabin bir denge konumu çevresinde gidip gelmez, hep aynı yönde dolaşır: titreşim de yoktur."},
 {"s":"Bir öğrenci vantilatör pervanesini ve salıncağı bir gruba, yukarı çıkan asansör kabinini ve yaydaki kütleyi başka bir gruba koyuyor. Öğrencinin kullandığı ölçüt hangisidir?","o":['Cisme çizilen okun hareket boyunca yön değiştirip değiştirmediği','Hareketin bir denge konumu çevresinde tekrarlanıp tekrarlanmadığı','Cismin bir yerden başka bir yere taşınıp taşınmadığı','Hareketin bir motorla sağlanıp sağlanmadığı'],"a":0,"e":"Pervanede ve salıncakta ok yön değiştirir (ikisinde de dönme niteliği var); asansör kabininde ve yaydaki kütlede ok yönünü korur. Denge konumu ölçütü salıncağı yaydaki kütleyle bir araya, pervaneyi asansörle öbür gruba koyardı. Taşınma ölçütü asansörü ötekilerden ayırırdı (pervane, salıncak ve yaydaki kütle yerinde kalır). Motor ölçütü pervaneyi asansörle (motorlu) bir araya getirirdi."},
 {"tag":'bağlam',"s":"Bir çocuk, elindeki oyuncak rüzgâr gülünün çubuğunu dik tutarak düz bir yolda koşuyor; rüzgâr gülünün pervanesi dönüyor. Yerdeki bir gözlemciye göre çubuğun ve pervanenin hareketi için hangisi doğrudur?","o":['Çubuk öteleme yapar; pervane hem öteleme hem dönme yapar','Çubuk öteleme yapar; pervane yalnız dönme yapar','Çubuk ve pervane yalnız dönme yapar','Çubuk ve pervane yalnız öteleme yapar'],"a":0,"e":"Çubuk yönünü koruyarak çocukla birlikte ilerler: öteleme. Pervane hem çocukla birlikte taşınır (göbeği ilerler: öteleme) hem göbekten geçen eksen çevresinde döner: dönme. 'Pervane yalnız dönme yapar' çocuğa göre doğrudur; yerdeki gözlemciye göre pervanenin taşınması unutulmuştur."},
 {"open":True,"s":"Hızla giden bir trenin vagonunda tavana asılı bir lamba, trenin sarsıntısıyla ileri geri sallanıyor; vagonun tekerlekleri dönüyor. (a) Vagonda oturan bir yolcuya göre lamba ve tekerlek hangi hareket türlerini yapar? (b) Yerdeki bir gözlemciye göre? (c) Hareket türünün gözlemciye bağlı olmasını bir cümleyle açıkla.","ans":"(a) Yolcuya göre lamba askı noktası çevresinde dönerek denge konumu çevresinde gidip gelir: dönme + titreşim. Tekerleğin ekseni vagona göre yerinde kalır; tekerlek vagona göre yalnız döner. (b) Yerdeki gözlemciye göre lamba ayrıca trenle birlikte taşınır: öteleme + dönme + titreşim. Tekerlek yere göre öteleme + dönme yapar. (c) Yerdeki gözlemci, yolcunun gördüğü harekete vagonun ötelemesini de ekleyerek görür; bu yüzden bir hareketin türünü söylerken kime göre bakıldığını belirtmek gerekir.","e":"Ölçüt: yolcuya göre lambada dönme + titreşim ve tekerlekte yalnız dönme; yere göre her ikisine öteleme eklenmesi; gerekçede ok testi, eksen ya da denge konumu nitelikleriyle açıklama; (c)'de gözlemciye bağlılığın vagonun ötelemesiyle açıklanması."},
 {"open":True,"s":"Aşağıdaki altı hareketi sınıflandır: (1) yürüyen merdivende kıpırdamadan duran yolcu (yere göre), (2) rüzgârda dönen bir rüzgâr türbininin kanatları, (3) konuşurken ses telleri, (4) bir deprem sırasında tavandan sarkan avize, (5) tahtaya sıkılan bir vida, (6) raylarda giden trenin tekerleği. (a) Her birinin niteliklerini yaz. (b) Öteleme, dönme ve titreşim gruplarına ayır; birden fazla gruba giren hareketleri belirt. (c) Gruplarını adlandır ve kullandığın ölçütleri yaz.","ans":"(a) (1) Ok yönünü korur, bütün noktalar aynı yönde eğik bir doğru boyunca ilerler. (2) Kanatlar göbekten geçen, yerinde kalan bir eksen çevresinde döner, ok döner. (3) Ses telleri denge konumları çevresinde hızla tekrar tekrar gidip gelir. (4) Avize askı noktası çevresinde dönerek denge konumu çevresinde gidip gelir. (5) Vida kendi ekseni çevresinde dönerken bu eksen boyunca tahtanın içine ilerler. (6) Tekerleğin merkezi raylar boyunca ilerler, tekerlek bu merkez çevresinde döner. (b) Yalnız öteleme: 1. Yalnız dönme: 2. Titreşim: 3 ve 4 (avize aynı zamanda dönme yapar). Öteleme + dönme: 5 ve 6. (c) Gruplar: 'yönünü koruyarak yer değiştirenler' (öteleme), 'yerinde kalan bir eksen çevresinde dönenler' (dönme), 'denge konumu çevresinde tekrar tekrar gidip gelenler' (titreşim), 'ekseni taşınarak dönenler' (öteleme + dönme). Ölçütler: ok yön değiştiriyor mu, eksen yerinde mi taşınıyor mu, tekrarlı gidip gelme var mı.","e":"Ölçüt: altı hareketin doğru nitelikleri; 1 öteleme, 2 dönme, 3 titreşim, 4 titreşim (dönme niteliğiyle), 5 ve 6 öteleme + dönme; ölçütlerin açıkça yazılması ve grup adlarının ortak niteliği anlatması."},
]

# ---------- test yapı kontrolleri ----------
strip=lambda h:re.sub(r'<[^>]+>','',re.sub(r'<svg[\s\S]*?</svg>','',h))
mc=[q for q in QUIZ_L if not q.get('open')]
assert len(mc)==12 and len(QUIZ_L)==14 and len(MINI_L)==3 and sum(1 for q in QUIZ_L if q.get('open'))==2
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc+MINI_L)
assert all(q.get('e') for q in QUIZ_L+MINI_L) and all(q.get('ans') for q in QUIZ_L if q.get('open'))
longest=sum(1 for q in mc if len(strip(q['o'][0]))>=max(len(strip(o)) for o in q['o'][1:]))
assert longest<=4, longest
assert all('class="tag"' in q['s'] for q in MINI_L)
ALL=SEC+J(QUIZ_L)+J(MINI_L)
QM=J(QUIZ_L)+J(MINI_L)
# program sınırı: matematiksel model yok
for w in ['periyot','frekans','açısal','ω','2π','yay sabiti','m/s','Hz','denklem:','formül']:
    assert w not in ALL, w
assert '<svg' not in QM
# Fen lisesi derinliği (program dışı) kutusu: anahtar terimleri test ve hatırlatma sorularında geçmez
assert SEC.count('Fen lisesi derinliği (program dışı)')==1
for w in ['molekül','atom','karbondioksit','su buharı']: assert w not in QM, w
assert 'Ali Han' not in ALL and '{{' not in ALL and 'Muammer' not in ALL
# çıktı kodu CRUMB'da ve t1'de
t1=SEC.split('id="t1"')[1].split('id="t2"')[0]
assert CODE in CRUMB and CODE in t1 and 'Program çıktıları' in t1 and 'Tema' in CRUMB and 'Ünite' not in CRUMB
# simülasyon ve sekme yapıları
nsim=SEC.count('class="sim"')
assert nsim==5 and SEC.count('class="hint"')==nsim and SEC.count('Bu simülasyon neyi gösteriyor?')==nsim
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2 and t3.count('<b>Bilgi:</b>')>=3
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and 'H5–H12' in t8 and 'Hafta 10' in t8 and t8.count('class="card"')==4
# HTML metninde çıplak "<" kalmasın (etiket dışı)
for blk in [SEC]+[q["s"] for q in QUIZ_L+MINI_L]+[o for q in mc+MINI_L for o in q["o"]]+[q["e"] for q in QUIZ_L+MINI_L]+[q.get("ans","") for q in QUIZ_L]+[x[0]+x[3] for x in HG]+[b['n']+b['e'] for b in BH]:
    assert not re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]
print('doğru seçeneğin en uzun (ya da eşit) olduğu ÇS sayısı:',longest)

MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* ---------- ortak çizim yardımcıları ---------- */
const C=()=>({ink:css('--ink'),i2:css('--ink2'),ln:css('--line'),nv:css('--navy2'),gd:css('--gold'),ok:css('--ok'),bad:css('--bad'),pp:css('--paper'),sk:css('--sky')});
function grp(svg,op){const g=el('g',op!=null?{opacity:op}:{});svg.appendChild(g);return g;}
function txt(g,x,y,s,o){g.appendChild(el('text',Object.assign({x,y,'font-size':'14',fill:css('--ink')},o||{}),s));}
function rect(g,x,y,w,hh,o){g.appendChild(el('rect',Object.assign({x,y,width:w,height:hh},o||{})));}
function circ(g,cx,cy,r,o){g.appendChild(el('circle',Object.assign({cx,cy,r},o||{})));}
function line(g,x1,y1,x2,y2,o){g.appendChild(el('line',Object.assign({x1,y1,x2,y2},o||{})));}
function pl(g,P,o){g.appendChild(el('polyline',Object.assign({points:P.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' '),fill:'none'},o||{})));}
function pg(g,P,o){g.appendChild(el('polygon',Object.assign({points:P.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' ')},o||{})));}
function arw(g,x1,y1,x2,y2,col,w){const L=Math.hypot(x2-x1,y2-y1);if(L<1)return;const ux=(x2-x1)/L,uy=(y2-y1)/L,hl=Math.min(12,L*0.45),bx=x2-ux*hl,by=y2-uy*hl;
  g.appendChild(el('line',{x1,y1,x2:bx,y2:by,stroke:col,'stroke-width':w||3,'stroke-linecap':'round'}));
  g.appendChild(el('path',{d:'M'+x2.toFixed(1)+' '+y2.toFixed(1)+' L'+(bx-uy*hl*0.55).toFixed(1)+' '+(by+ux*hl*0.55).toFixed(1)+' L'+(bx+uy*hl*0.55).toFixed(1)+' '+(by-ux*hl*0.55).toFixed(1)+' Z',fill:col}));}
const DASH={'stroke-dasharray':'8 6'},DOT={'stroke-dasharray':'2 5'};
function spring(g,x,y1,y2,c){const n=12,P=[[x,y1]];for(let k=1;k<n;k++)P.push([x+(k%2?15:-15),y1+(y2-y1)*k/n]);P.push([x,y2]);pl(g,P,{stroke:c.i2,'stroke-width':2.5,'stroke-linejoin':'round'});}
function wheelD(g,cx,cy,R,rot,c,lite){circ(g,cx,cy,R,{fill:'none',stroke:c.ink,'stroke-width':lite?2:5});
  for(let k=0;k<6;k++){const a=rot+k*Math.PI/3;line(g,cx,cy,cx+R*Math.sin(a),cy-R*Math.cos(a),{stroke:c.i2,'stroke-width':lite?1:1.6});}
  circ(g,cx,cy,lite?3:6,{fill:c.ink});arw(g,cx,cy,cx+0.78*R*Math.sin(rot),cy-0.78*R*Math.cos(rot),c.gd,lite?2:4);}
function ferris(g,t,c,sp){const cx=360,cy=118,R=92,a=t*0.45;
  line(g,cx,cy,cx-70,252,{stroke:c.i2,'stroke-width':4});line(g,cx,cy,cx+70,252,{stroke:c.i2,'stroke-width':4});line(g,200,252,520,252,{stroke:c.ink,'stroke-width':3});
  circ(g,cx,cy,R,{fill:'none',stroke:c.i2,'stroke-width':3});let P0=null;
  for(let k=0;k<6;k++){const an=a+k*Math.PI/3,px=cx+R*Math.sin(an),py=cy-R*Math.cos(an);line(g,cx,cy,px,py,{stroke:c.i2,'stroke-width':2});line(g,px,py,px,py+5,{stroke:c.ink,'stroke-width':2});
    rect(g,px-17,py+5,34,26,{rx:4,fill:k?c.sk:c.nv,stroke:c.ink,'stroke-width':1.5});if(!k)P0=[px,py];}
  circ(g,cx,cy,6,{fill:c.ink});arw(g,P0[0],P0[1]+28,P0[0],P0[1]+9,c.gd,3);
  if(sp){circ(g,cx-17,cy+5,R,Object.assign({fill:'none',stroke:c.bad,'stroke-width':2},DASH));circ(g,cx+17,cy+31,R,Object.assign({fill:'none',stroke:c.ok,'stroke-width':2},DASH));
    circ(g,P0[0]-17,P0[1]+5,5,{fill:c.bad});circ(g,P0[0]+17,P0[1]+31,5,{fill:c.ok});
    txt(g,16,272,'kırmızı ve yeşil: kabinin iki köşesinin yolları, eş büyüklükte kaymış çemberler (öteleme)',{'font-size':'13','font-weight':'700'});
    arw(g,cx,cy,cx+0.62*R*Math.sin(a),cy-0.62*R*Math.cos(a),c.ink,3);txt(g,478,40,'siyah ok: çarkın kolu döner',{'font-size':'13'});}
  return P0;}
/* animasyon denetimi: motionOn() kapalıysa oynatmaz, durağan (ardışık konumlu) çizim kalır */
function mkLoop(S,draw,btn,maxT,onOff,onStart){
  function stop(){S.run=false;cancelAnimationFrame(S.raf);$(btn).textContent='▶ Oynat';draw();}
  function step(ts){if(!S.run)return;const d=Math.min(0.05,Math.max(0,(ts-S.last)/1000));S.last=ts;S.t+=d;if(maxT&&S.t>=maxT){S.t=maxT;stop();return;}draw();S.raf=requestAnimationFrame(step);}
  function start(){if(onStart)onStart();if(!motionOn()){S.run=false;if(onOff)onOff();draw();return;}S.run=true;$(btn).textContent='⏸ Durdur';S.last=performance.now();S.raf=requestAnimationFrame(step);}
  $(btn).onclick=()=>{if(S.run)stop();else start();};return {stop,start};}

/* --- 1 · Bir noktayı izle: tekerlek --- */
const TKR=45,TKX0=70,TKY=250,TKMAX=4*Math.PI,TKD=12;
const TKN=['Yolda yuvarlanıyor','Kilitli tekerlek kayıyor','Havada dönüyor (bisiklet ters çevrilmiş)'];
let TK={m:0,run:false,raf:0,last:0,t:0.4*TKD};
function tkPose(m,p){const f=p*TKMAX;if(m===2)return {cx:360,cy:TKY-TKR-45,rot:f};return {cx:TKX0+TKR*f,cy:TKY-TKR,rot:m===0?f:0};}
function tkPt(P,r){return [P.cx-r*Math.sin(P.rot),P.cy+r*Math.cos(P.rot)];}
function tkDraw(){const c=C(),svg=$('#tkSvg');svg.innerHTML='';const m=TK.m,p=Math.min(1,TK.t/TKD);$('#tkT').value=Math.round(p*100);$('#tkTo').value=Math.round(p*100);
  $$('[data-tkm]').forEach(b=>b.classList.toggle('alt',+b.dataset.tkm!==m));
  const g0=grp(svg);
  if(m===2){line(g0,240,TKY,480,TKY,{stroke:c.ink,'stroke-width':3});const P=tkPose(2,0);line(g0,P.cx,P.cy,P.cx-40,TKY,{stroke:c.i2,'stroke-width':5});line(g0,P.cx,P.cy,P.cx+40,TKY,{stroke:c.i2,'stroke-width':5});txt(g0,488,TKY-6,'ters çevrilmiş bisikletin çatalı',{'font-size':'12',fill:c.i2});}
  else{line(g0,20,TKY,700,TKY,{stroke:c.ink,'stroke-width':3});for(let x=30;x<700;x+=28)line(g0,x,TKY+2,x-10,TKY+12,{stroke:c.i2,'stroke-width':1});}
  const show={M:$('#tkM').checked,K:$('#tkK').checked,A:$('#tkA').checked},col={M:c.ok,K:c.bad,A:c.nv};
  if($('#tkG').checked){for(let k=0;k<=16;k++){const q=k/16;if(q>p+1e-9)break;tkWheel(grp(svg,0.22),tkPose(m,q),c,true);}}
  const N=Math.max(2,Math.round(p*240)),tr={M:[],K:[],A:[]};
  for(let i=0;i<=N;i++){const P=tkPose(m,p*i/N);tr.M.push([P.cx,P.cy]);tr.K.push(tkPt(P,TKR));tr.A.push(tkPt(P,TKR/2));}
  ['A','K','M'].forEach(k=>{if(show[k]&&p>0)pl(svg,tr[k],{stroke:col[k],'stroke-width':3,'stroke-linejoin':'round'});});
  const P=tkPose(m,p);tkWheel(grp(svg),P,c,false);
  ['M','K','A'].forEach(k=>{if(!show[k])return;const q=k==='M'?[P.cx,P.cy]:tkPt(P,k==='K'?TKR:TKR/2);circ(svg,q[0],q[1],6,{fill:col[k],stroke:c.pp,'stroke-width':2});txt(svg,q[0]+9,q[1]-8,k,{'font-weight':'800',fill:col[k],'font-size':'15'});});
  let s='<b>'+TKN[m]+'</b><br><span style="font-size:15px">';
  if(m===0)s+='M düz bir çizgi boyunca ilerliyor: tekerleğin bütünü <b>öteleniyor</b>. Mavi ok yön değiştiriyor: tekerlek merkezi çevresinde <b>dönüyor</b>. K hem ilerleyip hem döndüğü için kemerler, A daha basık dalgalar çiziyor. Sonuç: <b>öteleme + dönme</b>.';
  else if(m===1)s+='Tekerlek dönmeden kayıyor (fren kilitlenmiş gibi): M, K ve A birbirine paralel, aynı biçimde düz çizgiler çiziyor; mavi ok hep aynı yönü gösteriyor. Sonuç: <b>yalnız öteleme</b>.';
  else s+='M yerinde kalıyor (dönme ekseni üzerinde); K büyük, A küçük bir çember çiziyor; mavi ok sürekli yön değiştiriyor. Sonuç: <b>yalnız dönme</b>.';
  if(m===0&&show.K&&p>0){const a=((P.rot%(2*Math.PI))+2*Math.PI)%(2*Math.PI);
    if(a<0.3||a>2*Math.PI-0.3)s+='<br>Şu an K yere değmek üzere ya da yerden yeni ayrılıyor: yere değdiği an yere göre bir an durur.';
    else if(Math.abs(a-Math.PI)<0.3)s+='<br>Şu an K en tepede: tekerleğin en hızlı ilerleyen noktası.';
    else s+='<br>K şu an '+(a<Math.PI?'merkezin gerisinde, yükseliyor':'merkezin önünde, alçalıyor')+'.';}
  if(!motionOn())s+='<br>Animasyonlar kapalı: "Zaman" sürgüsüyle hareketi adım adım izleyebilirsin.';
  $('#tkOut').innerHTML=s+'</span>';}
function tkWheel(g,P,c,lite){wheelD(g,P.cx,P.cy,TKR,P.rot,c,lite);}
const TKL=mkLoop(TK,tkDraw,'#tkPlay',TKD,()=>{TK.t=TKD;},()=>{if(TK.t>=TKD-1e-9)TK.t=0;});
$('#tkT').addEventListener('input',()=>{const v=+$('#tkT').value;TKL.stop();TK.t=v/100*TKD;tkDraw();});
['#tkM','#tkK','#tkA','#tkG'].forEach(s=>$(s).addEventListener('change',tkDraw));
$$('[data-tkm]').forEach(b=>b.onclick=()=>{TKL.stop();TK.m=+b.dataset.tkm;TK.t=0.4*TKD;tkDraw();});

/* --- 2 · Titreşim: denge konumu --- */
const TIN=['Yaydaki kütle','Sarkaç','Gerilmiş tel'],TIW=['çok küçük','küçük','orta','büyük','çok büyük'];
let TI={s:0,run:false,raf:0,last:0,t:0};
function tiA(t){return (+$('#tiG').value)/5*($('#tiS').checked?Math.exp(-0.1*t):1);}
function tiX(t){return tiA(t)*Math.cos(Math.PI*t);}
function tiBody(g,tt,main,c){const s=TI.s,x=tiX(tt);
  if(s===0){const my=165+x*75;spring(g,360,22,my-22,c);rect(g,322,my-22,76,44,{rx:5,fill:main?c.sk:'none',stroke:c.ink,'stroke-width':2});arw(g,360,my+15,360,my-15,c.gd,main?4:2);}
  else if(s===1){const px=360,py=25,L=205,th=x*0.5,bx=px+L*Math.sin(th),by=py+L*Math.cos(th),ux=(px-bx)/L,uy=(py-by)/L;line(g,px,py,bx,by,{stroke:c.ink,'stroke-width':main?3:1.5});circ(g,bx,by,18,{fill:main?c.nv:'none',stroke:c.ink,'stroke-width':2});arw(g,bx+ux*24,by+uy*24,bx+ux*72,by+uy*72,c.gd,main?4:2);}
  else{const P=[];for(let k=0;k<=40;k++){const u=k/40;P.push([160+400*u,150-x*70*Math.sin(Math.PI*u)]);}pl(g,P,{stroke:main?c.nv:c.i2,'stroke-width':main?4:1.5});if(main)circ(g,360,150-x*70,6,{fill:c.bad,stroke:c.pp,'stroke-width':2});}}
function tiDraw(){const c=C(),svg=$('#tiSvg');svg.innerHTML='';const s=TI.s,t=TI.t,A=tiA(t),x=tiX(t),v=-Math.sin(Math.PI*t);$('#tiGo').value=TIW[+$('#tiG').value-1];
  $$('[data-tis]').forEach(b=>b.classList.toggle('alt',+b.dataset.tis!==s));
  const g0=grp(svg),lab={'font-size':'13',fill:c.i2};
  if(s===0){line(g0,250,22,470,22,{stroke:c.ink,'stroke-width':4});line(g0,230,165,490,165,Object.assign({stroke:c.ok,'stroke-width':2},DASH));txt(g0,496,169,'denge konumu',Object.assign({},lab,{fill:c.ok,'font-weight':'700'}));
    [-1,1].forEach(k=>{line(g0,250,165+k*A*75,470,165+k*A*75,Object.assign({stroke:c.i2,'stroke-width':2},DOT));});txt(g0,496,165+A*75+4,'uç konum',lab);txt(g0,496,165-A*75+4,'uç konum',lab);}
  else if(s===1){line(g0,300,25,420,25,{stroke:c.ink,'stroke-width':4});circ(g0,360,25,4,{fill:c.ink});line(g0,360,25,360,262,Object.assign({stroke:c.ok,'stroke-width':2},DASH));txt(g0,368,262,'denge konumu',Object.assign({},lab,{fill:c.ok,'font-weight':'700'}));
    const P=[];for(let k=-20;k<=20;k++){const th=A*0.5*k/20;P.push([360+205*Math.sin(th),25+205*Math.cos(th)]);}pl(g0,P,Object.assign({stroke:c.i2,'stroke-width':2},DOT));
    [-1,1].forEach(k=>{const th=k*A*0.5;line(g0,360,25,360+222*Math.sin(th),25+222*Math.cos(th),Object.assign({stroke:c.i2,'stroke-width':1.5},DOT));});txt(g0,360+230*Math.sin(A*0.5),25+230*Math.cos(A*0.5),'uç konum',lab);}
  else{line(g0,160,150,560,150,Object.assign({stroke:c.ok,'stroke-width':2},DASH));txt(g0,300,262,'kesikli çizgi: denge konumu (düz tel)',Object.assign({},lab,{fill:c.ok,'font-weight':'700'}));
    [-1,1].forEach(k=>{const P=[];for(let j=0;j<=40;j++){const u=j/40;P.push([160+400*u,150-k*A*70*Math.sin(Math.PI*u)]);}pl(g0,P,Object.assign({stroke:c.i2,'stroke-width':1.5},DOT));});
    [160,560].forEach(px=>pg(g0,[[px,150],[px-10,170],[px+10,170]],{fill:c.ink}));txt(g0,370,150-A*70-10,'uç konum',lab);}
  if($('#tiGh').checked){for(let k=0;k<8;k++)tiBody(grp(svg,0.25),t+k*0.25,false,c);}
  tiBody(grp(svg),t,true,c);
  const who=['Kütle','Sarkaç','Telin ortası'][s];let st;
  if(A<0.04)st='Titreşim neredeyse söndü: '+who.toLowerCase()+' denge konumunda duruyor.';
  else if(!TI.run&&t===0)st=motionOn()?who+' uç konumda tutuluyor; "Oynat" ile bırak ya da "Adım" ile adım adım ilerlet.':who+' uç konumda tutuluyor. "Adım" düğmesiyle hareketi adım adım ilerletebilirsin.';
  else if(Math.abs(x)<0.25*A)st=who+' denge konumundan geçiyor: en hızlı olduğu yer.';
  else if(Math.abs(x)>0.92*A)st=who+' uç konumda: bir an duruyor, sonra yön değiştirecek.';
  else{const side=s===0?(x>0?'denge konumunun altında':'denge konumunun üstünde'):s===1?(x>0?'denge konumunun sağında':'denge konumunun solunda'):(x>0?'denge konumunun üstünde':'denge konumunun altında');
    st=who+' '+side+'; '+(x*v<0?'denge konumuna doğru gidiyor ve hızlanıyor.':'denge konumundan uzaklaşıyor ve yavaşlıyor.');}
  let o='<b>'+TIN[s]+'</b> · genlik: '+TIW[+$('#tiG').value-1]+' · tam gidip gelme sayısı: <b>'+Math.floor(t/2+1e-9)+'</b><br><span style="font-size:15px">'+st;
  o+='<br>'+['Mavi ok hep yukarıyı gösteriyor: kütle <b>ötelenerek</b> gidip geliyor (öteleme + titreşim).','Mavi ok bir sağa bir sola eğiliyor: sarkaç askı noktası çevresinde <b>dönerek</b> gidip geliyor (dönme + titreşim), salıncak gibi.','Telin uçları sabit; her noktası kendi denge konumu çevresinde aşağı yukarı gidip geliyor, en geniş gidip gelme ortada. Tel bükülerek titreşir.'][s];
  if($('#tiS').checked)o+='<br>Sönüm açık: uç konumlar giderek denge konumuna yaklaşıyor; denge konumu ise hiç değişmiyor.';
  if(!motionOn())o+='<br>Animasyonlar kapalı: bir tam gidip gelmenin ardışık konumları soluk olarak gösteriliyor.';
  $('#tiOut').innerHTML=o+'</span>';}
const TIL=mkLoop(TI,tiDraw,'#tiPlay',60,()=>{$('#tiGh').checked=true;});
$('#tiRe').onclick=()=>{TIL.stop();TI.t=0;tiDraw();};
$('#tiStep').onclick=()=>{TIL.stop();TI.t=Math.round((TI.t+0.25)*100)/100;tiDraw();};
$$('[data-tis]').forEach(b=>b.onclick=()=>{TIL.stop();TI.s=+b.dataset.tis;TI.t=0;tiDraw();});
$('#tiG').addEventListener('input',()=>{TI.t=TI.run?TI.t:0;tiDraw();});['#tiS','#tiGh'].forEach(s=>$(s).addEventListener('change',tiDraw));

/* --- 3 · Hareket galerisi --- */
const HG=__HG__;
const HGN={'Ö':'Öteleme','D':'Dönme','T':'Titreşim'},HGA={'Ö':'yönünü koruyarak yer değiştirenler','D':'bir eksen çevresinde dönenler','T':'denge konumu çevresinde tekrar tekrar gidip gelenler'};
const HGF={
 cekmece:{sp:2,f:(g,t,c)=>{const o=Math.min(1,(t%4)/2)*120;rect(g,230,60,240,170,{fill:'none',stroke:c.ink,'stroke-width':2});rect(g,240+o,110,220,60,{fill:c.pp,stroke:c.ink,'stroke-width':2});rect(g,452+o,128,12,24,{fill:c.ink});arw(g,300+o,140,380+o,140,c.gd,4);txt(g,230,252,'yandan görünüş',{'font-size':'12',fill:c.i2});}},
 asansor:{sp:2.5,f:(g,t,c)=>{const y=190-Math.min(1,(t%4)/2.5)*160;rect(g,318,15,84,236,{fill:'none',stroke:c.i2,'stroke-width':3});line(g,360,15,360,y,{stroke:c.i2,'stroke-width':2});rect(g,325,y,70,55,{fill:c.sk,stroke:c.ink,'stroke-width':2});arw(g,360,y+46,360,y+10,c.gd,4);}},
 rampa:{sp:2.5,f:(g,t,c)=>{const x0=170,y0=50,x1=550,y1=230,a=Math.atan2(y1-y0,x1-x0),ux=Math.cos(a),uy=Math.sin(a),nx=uy,ny=-ux,s=Math.min(1,(t%4)/2.5);
   pg(g,[[x0,y0],[x1,y1],[x0,y1]],{fill:c.sk,stroke:c.ink,'stroke-width':2});const bx=x0+ux*(40+s*300),by=y0+uy*(40+s*300);
   pg(g,[[bx-25*ux,by-25*uy],[bx+25*ux,by+25*uy],[bx+25*ux+40*nx,by+25*uy+40*ny],[bx-25*ux+40*nx,by-25*uy+40*ny]],{fill:c.nv,stroke:c.ink,'stroke-width':2});arw(g,bx+6*nx,by+6*ny,bx+36*nx,by+36*ny,c.gd,3);}},
 vagon:{sp:2.5,f:(g,t,c)=>{const x=60+((t%5)/5)*480;line(g,20,222,700,222,{stroke:c.ink,'stroke-width':3});rect(g,x,130,150,72,{rx:6,fill:c.sk,stroke:c.ink,'stroke-width':2});[x+30,x+120].forEach(wx=>circ(g,wx,211,11,{fill:c.ink}));arw(g,x+75,190,x+75,142,c.gd,4);}},
 kabin:{sp:3,f:(g,t,c)=>{ferris(g,t,c,false);}},
 pervane:{sp:0.6,f:(g,t,c)=>{const a=t*4,cx=360,cy=130;for(let k=0;k<3;k++){const an=a+k*2*Math.PI/3,dx=Math.sin(an),dy=-Math.cos(an),qx=Math.cos(an),qy=Math.sin(an);
   pg(g,[[cx+dx*14+qx*8,cy+dy*14+qy*8],[cx+dx*105+qx*16,cy+dy*105+qy*16],[cx+dx*108-qx*4,cy+dy*108-qy*4],[cx+dx*14-qx*8,cy+dy*14-qy*8]],{fill:k?c.sk:c.nv,stroke:c.ink,'stroke-width':1.5});}
   circ(g,cx,cy,15,{fill:c.ink});arw(g,cx+Math.sin(a)*25,cy-Math.cos(a)*25,cx+Math.sin(a)*90,cy-Math.cos(a)*90,c.gd,3);txt(g,20,250,'alttan görünüş',{'font-size':'12',fill:c.i2});}},
 kapi:{sp:2,f:(g,t,c)=>{const a=Math.min(1,(t%4)/2)*1.4,hx=300,hy=200,ex=hx+130*Math.cos(a),ey=hy-130*Math.sin(a);line(g,180,hy,hx,hy,{stroke:c.ink,'stroke-width':8});line(g,hx+135,hy,560,hy,{stroke:c.ink,'stroke-width':8});
   line(g,hx,hy,ex,ey,{stroke:c.nv,'stroke-width':9,'stroke-linecap':'round'});circ(g,hx,hy,7,{fill:c.ink});arw(g,hx+28*Math.cos(a),hy-28*Math.sin(a)-14*Math.cos(a)*0,hx+100*Math.cos(a),hy-100*Math.sin(a),c.gd,3);txt(g,180,240,'üstten görünüş: menteşe solda',{'font-size':'12',fill:c.i2});}},
 yelkovan:{sp:1.5,f:(g,t,c)=>{const cx=360,cy=130,a=t*1.2;circ(g,cx,cy,100,{fill:'none',stroke:c.ink,'stroke-width':3});for(let k=0;k<12;k++){const b=k*Math.PI/6;line(g,cx+88*Math.sin(b),cy-88*Math.cos(b),cx+97*Math.sin(b),cy-97*Math.cos(b),{stroke:c.ink,'stroke-width':2});}
   line(g,cx,cy,cx+50*Math.sin(a/12),cy-50*Math.cos(a/12),{stroke:c.ink,'stroke-width':6,'stroke-linecap':'round'});arw(g,cx,cy,cx+82*Math.sin(a),cy-82*Math.cos(a),c.gd,5);circ(g,cx,cy,6,{fill:c.ink});}},
 topac:{sp:0.8,f:(g,t,c)=>{const cx=360,cy=130,a=t*5;circ(g,cx,cy,82,{fill:'none',stroke:c.ink,'stroke-width':2});[0,Math.PI].forEach(b=>{const P=[[cx,cy]];for(let k=0;k<=8;k++){const an=a+b+k*0.08;P.push([cx+80*Math.sin(an),cy-80*Math.cos(an)]);}pg(g,P,{fill:c.nv});});
   circ(g,cx,cy,6,{fill:c.ink});arw(g,cx,cy,cx+66*Math.sin(a+Math.PI/2),cy-66*Math.cos(a+Math.PI/2),c.gd,3);txt(g,20,250,'üstten görünüş',{'font-size':'12',fill:c.i2});}},
 kazan:{sp:0.6,f:(g,t,c)=>{const cx=360,cy=140,a=t*6;rect(g,250,28,220,226,{rx:8,fill:'none',stroke:c.ink,'stroke-width':2});circ(g,cx,cy,86,{fill:'none',stroke:c.ink,'stroke-width':3});
   for(let k=0;k<10;k++){const an=a+k*Math.PI/5;circ(g,cx+64*Math.sin(an),cy-64*Math.cos(an),5,{fill:c.pp,stroke:c.ink});}circ(g,cx+40*Math.sin(a),cy-40*Math.cos(a),16,{fill:c.nv,opacity:.8});arw(g,cx,cy,cx+70*Math.sin(a+Math.PI),cy-70*Math.cos(a+Math.PI),c.gd,3);}},
 gitar:{sp:0.667,f:(g,t,c)=>{const A=38*Math.cos(2*Math.PI*1.5*t),P=[];for(let k=0;k<=40;k++){const u=k/40;P.push([140+440*u,130-A*Math.sin(Math.PI*u)]);}line(g,140,130,580,130,Object.assign({stroke:c.ok,'stroke-width':1.5},DASH));
   pl(g,P,{stroke:c.nv,'stroke-width':4});[140,580].forEach(x=>rect(g,x-6,112,12,36,{fill:c.ink}));txt(g,140,220,'kesikli çizgi: denge konumu (düz tel)',{'font-size':'12',fill:c.i2});}},
 yay:{sp:1.667,f:(g,t,c)=>{const yd=150,my=yd+45*Math.cos(2*Math.PI*0.6*t);line(g,280,18,440,18,{stroke:c.ink,'stroke-width':4});spring(g,360,18,my-25,c);line(g,240,yd,480,yd,Object.assign({stroke:c.ok,'stroke-width':1.5},DASH));txt(g,486,yd+4,'denge konumu',{'font-size':'12',fill:c.ok});
   rect(g,325,my-25,70,50,{rx:5,fill:c.sk,stroke:c.ink,'stroke-width':2});arw(g,360,my+16,360,my-16,c.gd,4);}},
 diyapazon:{sp:0.5,f:(g,t,c)=>{const d=9*Math.cos(2*Math.PI*2*t);rect(g,352,195,16,55,{fill:c.ink});
   [-1,1].forEach(k=>{const P=[];for(let j=0;j<=10;j++){const y=195-155*j/10;P.push([360+k*25+k*d*Math.pow(j/10,2),y]);}pl(g,P,{stroke:c.nv,'stroke-width':9,'stroke-linecap':'round'});
     line(g,360+k*25,40,360+k*25,195,Object.assign({stroke:c.ok,'stroke-width':1},DASH));});
   g.appendChild(el('path',{d:'M335 195 Q360 225 385 195',fill:'none',stroke:c.nv,'stroke-width':9}));txt(g,20,250,'kolların hareketi büyütüldü ve yavaşlatıldı',{'font-size':'12',fill:c.i2});}},
 telefon:{sp:0.0833,f:(g,t,c)=>{const on=(t%1.5)<1,dx=on?6*Math.sin(2*Math.PI*12*t):0;line(g,360,30,360,240,Object.assign({stroke:c.ok,'stroke-width':1.5},DASH));
   rect(g,320+dx,45,80,170,{rx:12,fill:c.pp,stroke:c.ink,'stroke-width':3});rect(g,328+dx,60,64,130,{rx:4,fill:c.sk});arw(g,360+dx,170,360+dx,80,c.gd,4);
   if(on)[[300,90],[300,170],[420,90],[420,170]].forEach(p=>line(g,p[0]-6,p[1],p[0]+6,p[1]-10,{stroke:c.i2,'stroke-width':2}));txt(g,20,250,'üstten görünüş · kesikli çizgi: denge konumu',{'font-size':'12',fill:c.i2});}},
 sarkac:{sp:1.667,f:(g,t,c)=>{const px=360,py=75,L=150,th=0.35*Math.cos(2*Math.PI*0.6*t),bx=px+L*Math.sin(th),by=py+L*Math.cos(th);rect(g,290,8,140,252,{rx:8,fill:'none',stroke:c.ink,'stroke-width':2});
   circ(g,360,42,24,{fill:'none',stroke:c.ink,'stroke-width':2});line(g,px,py,px,py+L+25,Object.assign({stroke:c.ok,'stroke-width':1.5},DASH));line(g,px,py,bx,by,{stroke:c.ink,'stroke-width':3});circ(g,bx,by,16,{fill:c.nv,stroke:c.ink,'stroke-width':2});
   const ux=(px-bx)/L,uy=(py-by)/L;arw(g,bx+ux*22,by+uy*22,bx+ux*80,by+uy*80,c.gd,3);}}
};
let HGS={i:0,ans:{},run:false,raf:0,last:0,t:0};
function hgSum(){const rows=['Ö','D','T'].map(k=>{const it=HG.map((x,i)=>[x,i]).filter(([x,i])=>HGS.ans[i]===k);
    return '<b>'+HGN[k]+'</b> ('+HGA[k]+'): '+(it.length?it.map(([x,i])=>x[1]===k?x[0]:'<span style="color:var(--bad)">✘ '+x[0]+'</span>').join(' · '):'—');}).join('<br>');
  const sc=HG.filter((x,i)=>HGS.ans[i]===x[1]).length;
  return '<br><b>Senin gruplaman ('+sc+' / '+HG.length+' doğru):</b><br>'+rows+(sc<HG.length?'<br>Kırmızı kartlar yanlış gruba konmuş; o kartlara dönüp açıklamayı oku.':'<br>Bütün kartlar doğru grupta!');}
function hgDraw(){const c=C(),svg=$('#hgSvg');svg.innerHTML='';const it=HG[HGS.i],F=HGF[it[2]];
  const G=op=>{const g=grp(svg,op);g.setAttribute('transform','translate(0,22)');return g;};
  if(HGS.run)F.f(G(),HGS.t,c);else[0.18,0.32,0.55,1].forEach((op,k)=>F.f(G(op),(k+1)*F.sp/4,c));
  txt(svg,12,22,(HGS.i+1)+' / '+HG.length+' · '+it[0],{'font-weight':'700','font-size':'15'});
  const a=HGS.ans[HGS.i],n=Object.keys(HGS.ans).length;
  $$('[data-hgk]').forEach(b=>b.classList.toggle('alt',b.dataset.hgk!==a));
  let s='Doğru sayısı: <b>'+HG.filter((x,i)=>HGS.ans[i]===x[1]).length+' / '+n+'</b> · cevaplanan kart: '+n+' / '+HG.length+'<br><span style="font-size:15px">';
  if(a==null)s+='Bu hareket hangi gruba girer? Aşağıdaki üç düğmeden birini seç.';
  else s+=(a===it[1]?'<b style="color:var(--ok)">✔ Doğru: '+HGN[it[1]]+'.</b> ':'<b style="color:var(--bad)">✘ Doğrusu: '+HGN[it[1]]+'.</b> ')+it[3]+' <b>"Sonraki →" ile devam et.</b>';
  if(n===HG.length)s+=hgSum();
  if(!HGS.run&&!motionOn())s+='<br>Animasyonlar kapalı: hareketin ardışık konumları soluktan koyuya doğru gösteriliyor.';
  $('#hgOut').innerHTML=s+'</span>';}
const HGL=mkLoop(HGS,hgDraw,'#hgPlay',0);
$$('[data-hgk]').forEach(b=>b.onclick=()=>{if(HGS.ans[HGS.i]!=null){$('#hgOut').innerHTML+='<br><b>Bu kartı cevapladın; "Sonraki →" ile devam et.</b>';return;}HGS.ans[HGS.i]=b.dataset.hgk;hgDraw();});
$('#hgNext').onclick=()=>{HGS.i=(HGS.i+1)%HG.length;HGS.t=0;hgDraw();};$('#hgPrev').onclick=()=>{HGS.i=(HGS.i+HG.length-1)%HG.length;HGS.t=0;hgDraw();};
$('#hgReset').onclick=()=>{HGS.ans={};HGS.i=0;HGS.t=0;hgDraw();};

/* --- 4 · Birleşik hareket ayrıştırıcı --- */
const BH=__BH__;
const BHF={
 teker:(g,t,c,sp)=>{const R=40,u=(t%6)/6,cx=70+u*560,cy=200,rot=(cx-70)/R;line(g,20,240,700,240,{stroke:c.ink,'stroke-width':3});
   if(sp){line(g,30,cy,690,cy,Object.assign({stroke:c.ok,'stroke-width':2.5},DASH));circ(g,cx,cy,R+12,Object.assign({fill:'none',stroke:c.bad,'stroke-width':2.5},DASH));txt(g,20,268,'yeşil: merkezin yolu (öteleme) · kırmızı: merkez çevresinde dönme',{'font-size':'13','font-weight':'700'});}
   wheelD(g,cx,cy,R,rot,c,false);},
 salincak:(g,t,c,sp)=>{const px=360,py=30,L=170,th=0.5*Math.cos(Math.PI*0.9*t),sx=px+L*Math.sin(th),sy=py+L*Math.cos(th),ux=(px-sx)/L,uy=(py-sy)/L;
   line(g,210,py,510,py,{stroke:c.ink,'stroke-width':6});line(g,210,py,175,250,{stroke:c.ink,'stroke-width':4});line(g,510,py,545,250,{stroke:c.ink,'stroke-width':4});line(g,120,250,600,250,{stroke:c.ink,'stroke-width':2});
   if(sp){const P=[];for(let k=-20;k<=20;k++){const a=0.55*k/20;P.push([px+L*Math.sin(a),py+L*Math.cos(a)]);}pl(g,P,Object.assign({stroke:c.bad,'stroke-width':2.5},DASH));line(g,px,py,px,py+L+40,Object.assign({stroke:c.ok,'stroke-width':2.5},DASH));
     txt(g,20,270,'kırmızı: askı ekseni çevresinde dönme · yeşil: denge konumu (titreşim)',{'font-size':'13','font-weight':'700'});}
   line(g,px,py,sx,sy,{stroke:c.i2,'stroke-width':3});const qx=-uy,qy=ux;line(g,sx-28*qx,sy-28*qy,sx+28*qx,sy+28*qy,{stroke:c.nv,'stroke-width':9,'stroke-linecap':'round'});arw(g,sx+ux*8,sy+uy*8,sx+ux*55,sy+uy*55,c.gd,4);circ(g,px,py,5,{fill:c.ink});},
 firildak:(g,t,c,sp)=>{const u=(t%6)/6,x=80+u*540,hy=105,a=t*5;line(g,20,250,700,250,{stroke:c.ink,'stroke-width':2});line(g,x,hy,x,245,{stroke:c.ink,'stroke-width':5});
   if(sp){line(g,30,hy,690,hy,Object.assign({stroke:c.ok,'stroke-width':2.5},DASH));circ(g,x,hy,55,Object.assign({fill:'none',stroke:c.bad,'stroke-width':2.5},DASH));txt(g,20,272,'yeşil: göbeğin yolu (öteleme) · kırmızı: göbek çevresinde dönme',{'font-size':'13','font-weight':'700'});}
   for(let k=0;k<4;k++){const an=a+k*Math.PI/2,dx=Math.sin(an),dy=-Math.cos(an),qx=Math.cos(an),qy=Math.sin(an);pg(g,[[x,hy],[x+dx*45,hy+dy*45],[x+dx*30+qx*22,hy+dy*30+qy*22]],{fill:k%2?c.sk:c.nv,stroke:c.ink,'stroke-width':1.5});}
   circ(g,x,hy,5,{fill:c.ink});arw(g,x,hy,x+Math.sin(a+0.3)*40,hy-Math.cos(a+0.3)*40,c.gd,3);},
 matkap:(g,t,c,sp)=>{const adv=Math.min(1,(t%6)/4.5)*70;rect(g,440,20,200,232,{fill:c.sk,stroke:c.ink,'stroke-width':2});for(let y=30;y<250;y+=22)line(g,445,y,470,y+14,{stroke:c.i2,'stroke-width':1});
   rect(g,90+adv,105,170,70,{rx:10,fill:c.nv,stroke:c.ink,'stroke-width':2});rect(g,150+adv,172,42,62,{rx:6,fill:c.nv,stroke:c.ink,'stroke-width':2});
   const bx=260+adv;rect(g,bx,132,150,16,{fill:c.pp,stroke:c.ink,'stroke-width':1.5});for(let k=0;k<11;k++){const xx=bx+((k*14+t*55)%150);if(xx<bx+142)line(g,xx,132,xx+8,148,{stroke:c.ink,'stroke-width':2});}
   if(sp){line(g,40,140,700,140,Object.assign({stroke:c.ok,'stroke-width':2.5},DASH));g.appendChild(el('ellipse',Object.assign({cx:bx+60,cy:140,rx:12,ry:28,fill:'none',stroke:c.bad,'stroke-width':2.5},DASH)));arw(g,bx+52,113,bx+66,111,c.bad,2.5);
     txt(g,20,272,'yeşil: eksen boyunca ilerleme (öteleme) · kırmızı: eksen çevresinde dönme',{'font-size':'13','font-weight':'700'});}
   arw(g,120+adv,140,210+adv,140,c.gd,4);},
 camasir:(g,t,c,sp)=>{const dx=3.5*Math.sin(2*Math.PI*5*t),a=t*7,cx=360+dx,cy=140;line(g,150,250,570,250,{stroke:c.ink,'stroke-width':2});
   if(sp){[270,450].forEach(x=>line(g,x,15,x,255,Object.assign({stroke:c.ok,'stroke-width':2.5},DASH)));circ(g,360,cy,82,Object.assign({fill:'none',stroke:c.bad,'stroke-width':2.5},DASH));txt(g,20,272,'yeşil: gövdenin denge konumu (titreşim) · kırmızı: kazanın dönmesi',{'font-size':'13','font-weight':'700'});}
   rect(g,270+dx,30,180,215,{rx:8,fill:c.pp,stroke:c.ink,'stroke-width':3});line(g,270+dx,62,450+dx,62,{stroke:c.ink,'stroke-width':1.5});circ(g,cx,cy,68,{fill:c.sk,stroke:c.ink,'stroke-width':3});
   for(let k=0;k<8;k++){const an=a+k*Math.PI/4;circ(g,cx+52*Math.sin(an),cy-52*Math.cos(an),4,{fill:c.pp,stroke:c.ink});}circ(g,cx+34*Math.sin(a),cy-34*Math.cos(a),14,{fill:c.nv,opacity:.85});
   arw(g,cx,cy,cx+55*Math.sin(a+Math.PI),cy-55*Math.cos(a+Math.PI),c.gd,3);arw(g,300+dx,48,330+dx,48,c.gd,2.5);},
 kabin:(g,t,c,sp)=>{ferris(g,t,c,sp);}
};
let BHS={i:0,run:false,raf:0,last:0,t:1.2,sep:false,res:'',tries:0};
function bhDraw(){const c=C(),svg=$('#bhSvg');svg.innerHTML='';const o=BH[BHS.i],F=BHF[o.d];
  $$('[data-bho]').forEach(b=>b.classList.toggle('alt',+b.dataset.bho!==BHS.i));$('#bhSep').textContent=BHS.sep?'Ayrıştır: açık':'Ayrıştır: kapalı';
  if(BHS.run)F(grp(svg),BHS.t,c,BHS.sep);else{[0.2,0.4,1].forEach((op,k)=>F(grp(svg,op),BHS.t+(k-2)*0.35,c,BHS.sep&&k===2));}
  let s='<b>'+o.n+'</b><br><span style="font-size:15px">Yerdeki gözlemciye göre bu cisimde (ya da parçalarında) hangi hareket türleri var? Kutuları işaretle ve "Kontrol et"e bas.';
  if(BHS.res)s+='<br>'+BHS.res;
  if(BHS.sep)s+='<br>Ayrıştır açık: kesikli çizgiler hareketin bileşenlerini gösteriyor.';
  if(!BHS.run&&!motionOn())s+='<br>Animasyonlar kapalı: son üç konum soluktan koyuya doğru gösteriliyor.';
  $('#bhOut').innerHTML=s+'</span>';}
const BHL=mkLoop(BHS,bhDraw,'#bhPlay',0);
$$('[data-bho]').forEach(b=>b.onclick=()=>{BHS.i=+b.dataset.bho;BHS.t=1.2;BHS.res='';BHS.tries=0;['#bhO','#bhD','#bhT'].forEach(s=>$(s).checked=false);bhDraw();});
$('#bhSep').onclick=()=>{BHS.sep=!BHS.sep;bhDraw();};
$('#bhCheck').onclick=()=>{const o=BH[BHS.i],sel=['#bhO','#bhD','#bhT'].map(s=>$(s).checked?1:0),N=['öteleme','dönme','titreşim'];
  const ok=sel.every((v,k)=>v===o.a[k]),miss=N.filter((n,k)=>o.a[k]&&!sel[k]),extra=N.filter((n,k)=>!o.a[k]&&sel[k]);BHS.tries++;
  if(ok)BHS.res='<b style="color:var(--ok)">✔ Doğru.</b> '+o.e;
  else BHS.res='<b style="color:var(--bad)">✘ Henüz değil.</b> '+(miss.length?'Eksik: '+miss.join(', ')+'. ':'')+(extra.length?'Fazla: '+extra.join(', ')+'. ':'')+(BHS.tries>=2?'<br>Açıklama: '+o.e:'"Ayrıştır"ı açıp yeniden izle.');
  bhDraw();};

/* --- 5 · Ölçüt laboratuvarı --- */
const OLC=__OLC__;
const OLK=[{s:'Ok yön değiştiriyor mu?',y:'ok yön değiştiriyor',n:'ok yönünü koruyor'},{s:'Tekrarlı gidip gelme var mı?',y:'tekrarlı gidip geliyor',n:'gidip gelmiyor'},{s:'Başka yere taşınıyor mu?',y:'cisim ya da ekseni taşınıyor',n:'yerinde kalıyor'},{s:'Motorlu mu?',y:'motorlu',n:'motorsuz'}];
const OLN={'0':['Dönme niteliği olmayanlar','Dönme niteliği olanlar'],'1':['Titreşim olmayanlar','Titreşim'],'2':['Yerinde kalanlar','Taşınanlar (öteleme niteliği)'],'3':['Motorsuz','Motorlu'],
 '0,1':{'0,0':'Öteleme','1,0':'Dönme niteliği olan, titreşimsiz','0,1':'Ötelenerek titreşim','1,1':'Dönerek titreşim'},
 '0,2':{'0,1':'Öteleme','1,0':'Dönme (ekseni yerinde)','1,1':'Öteleme + dönme (birleşik)','0,0':'Yerinde, yönünü koruyarak gidip gelme (titreşim)'},
 '1,2':{'0,1':'Taşınanlar (öteleme niteliği)','0,0':'Yerinde dönenler (dönme)','1,0':'Titreşim','1,1':'—'}};
const OLG=[{s:'Görev 1: Titreşim yapanları tek başına ayıran ölçütü seç.',k:[1]},{s:'Görev 2: Yuvarlanan tekerlek ile delen matkap ucunu, yalnız bu ikisinden oluşan bir grupta toplayan iki ölçütü seç.',k:[0,2]},{s:'Görev 3: Aynı türden hareketleri (örneğin iki ötelemeyi) farklı gruplara düşüren, hareket türüyle ilgisiz ölçütü seç.',k:[3]}];
let OL={sel:[0],names:false,task:-1,res:''};
function olNm(sel,key){const v=key.split(',').map(Number);if(sel.includes(3))return sel.map((k,i)=>OLN[String(k)][v[i]]).join(' · ');if(sel.length===1)return OLN[String(sel[0])][v[0]];return OLN[sel.join(',')][key];}
function olDraw(){const sel=OL.sel.slice().sort((a,b)=>a-b);$$('[data-olk]').forEach(b=>b.classList.toggle('alt',!sel.includes(+b.dataset.olk)));$('#olName').textContent=OL.names?'Adları gizle':'Adları göster';
  $$('[data-olg]').forEach(b=>b.classList.toggle('alt',+b.dataset.olg!==OL.task));
  const G={};OLC.forEach(([n,v])=>{const key=sel.map(k=>v[k]).join(',');(G[key]=G[key]||[]).push(n);});
  const keys=sel.length===1?['1','0']:['1,1','1,0','0,1','0,0'];
  $('#olBox').innerHTML=keys.map(key=>{const it=G[key]||[],lab=key.split(',').map((v,i)=>+v?OLK[sel[i]].y:OLK[sel[i]].n).join(' · ');
    return '<div style="border:1.5px solid var(--line);border-radius:8px;padding:8px;background:var(--paper)"><div style="font-size:13px;color:var(--ink2)">'+lab+'</div>'+
      '<div style="font-weight:700;color:'+(OL.names?'var(--navy)':'var(--ink2)')+'">'+(OL.names?olNm(sel,key):'Ad: ?')+'</div><div style="margin-top:6px;display:flex;flex-wrap:wrap;gap:4px">'+
      (it.length?it.map(n=>'<span style="font-size:13px;background:var(--sky);border-radius:10px;padding:2px 8px">'+n+'</span>').join(''):'<span style="font-size:13px;color:var(--ink2)">(boş)</span>')+'</div></div>';}).join('');
  let s='Seçili ölçüt'+(sel.length>1?'ler':'')+': <b>'+sel.map(k=>OLK[k].s).join(' + ')+'</b> → '+keys.filter(k=>(G[k]||[]).length).length+' dolu grup.<br><span style="font-size:15px">';
  if(sel.includes(3))s+='Dikkat: bu ölçüt hareketin biçimine bakmıyor; örneğin asansör kabini ile açılan çekmece ikisi de öteleme yaptığı hâlde farklı gruplara düştü.';
  else if(sel.length===1)s+='Bir ölçüt iki grup verir. İkinci bir ölçüt ekleyerek grupları inceltebilirsin.';
  else s+='İki ölçüt dört grup verir; her grubun ortak niteliğini bir adla söyle. Boş kalan grup, o nitelik birleşiminin bu kartlarda olmadığını gösterir.';
  if(OL.task>=0)s+='<br><b>'+OLG[OL.task].s+'</b>'+(OL.res?'<br>'+OL.res:'');
  $('#olOut').innerHTML=s+'</span>';}
$$('[data-olk]').forEach(b=>b.onclick=()=>{const k=+b.dataset.olk,i=OL.sel.indexOf(k);if(i>=0){if(OL.sel.length>1)OL.sel.splice(i,1);}else{OL.sel.push(k);if(OL.sel.length>2)OL.sel.shift();}OL.res='';olDraw();});
$('#olName').onclick=()=>{OL.names=!OL.names;olDraw();};
$$('[data-olg]').forEach(b=>b.onclick=()=>{OL.task=+b.dataset.olg;OL.res='';olDraw();});
$('#olCheck').onclick=()=>{if(OL.task<0){OL.res='';$('#olOut').innerHTML+='<br><b>Önce bir görev seç.</b>';return;}const want=OLG[OL.task].k,sel=OL.sel.slice().sort((a,b)=>a-b);
  OL.res=(want.length===sel.length&&want.every((k,i)=>k===sel[i]))?'<b style="color:var(--ok)">✔ Görev tamam!</b> "Adları göster" ile grupların adlarına bak.':'<b style="color:var(--bad)">✘ Henüz değil.</b> Gruplara bak: istenen kartlar tek başına bir grupta mı?';olDraw();};

function stopAll(){[TKL,TIL,HGL,BHL].forEach(L=>L.stop());}
"""
SIM=SIM.replace('__HG__',J(HG)).replace('__BH__',J(BH)).replace('__OLC__',J(OLC))
assert '__' not in SIM.replace('__proto__','')
# JS içindeki adlar/veriler Python tablosuyla aynı
for x in HG: assert ' '+x[2]+':{sp:' in SIM or '\n '+x[2]+':{sp:' in SIM, x[2]
for b in BH: assert '\n '+b['d']+':(g,t,c,sp)=>' in SIM, b['d']
assert "k:[1]}" in SIM and "k:[0,2]}" in SIM and "k:[3]}" in SIM
assert not re.search(r'^(?:const|let|function)\s+(fmt|plain|el|css|go|tick|save|state|body|bar|h|S|KEY|TABS|grade|report|flush|shuf|makeQ|NS|MINI|QUIZ|motionOn|stopAll2)\b',SIM,re.M)
assert SIM.count('function stopAll(')==1 and 'motionOn()' in SIM

OUT='fiz-h09.html'
build({'TITLE':'Fizik 9 · Hafta 9 · Hareket türleri: öteleme, dönme, titreşim','CRUMB':CRUMB,'SUBTITLE':'Hareket türlerini sınıflandırma: nitelik belirleme, öteleme, dönme, titreşim, birleşik hareketler, ölçüt ve gözlemci',
       'PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Tema 2 · Hafta 9 · '+CODE,'KEY':'ah9-fiz-h09','PACKAGE':'Fizik 9 · Tema 2 · Hafta 9 · Hareket türleri (FİZ.9.2.7)','PAKET':'fiz-h09','HAFTA':'9',
       'SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'tkDraw();tiDraw();hgDraw();bhDraw();olDraw();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
print('boyut (KB):',round(len(html.encode('utf-8'))/1024,1))
