import json, math
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---- Sayısal kontroller (metinde geçen her hesap burada yeniden yapılır) ----
assert math.isclose(3e8/6e6,50)                  # köprü + günlük 4: köpek ≈ 3×10⁸, insan ≈ 6×10⁶ koku algılayıcı hücre → 50 kat
assert sum([2,8,8,2])==20                        # köprü: Ca (Z = 20) 2-8-8-2 → 4. periyot, 2A grubu
assert math.isclose(200*0.95,190) and math.isclose(200-190,10)   # günlük 1: 200 g denizanası, ≈ %95 su
assert math.isclose(3000*0.80,2400) and math.isclose(2400*0.01,24) and math.isclose(5*0.6,3)   # çözümlü orta: kurbağa / kuş yavru sayısı
assert math.isclose(3000*0.80*0.01/3000*100,0.8) and math.isclose(3/5*100,60)                 # çözümlü orta: oranlar %0,8 ve %60
assert 50/2==25 and 50*30/15==100 and 2*30/5==12 # çözümlü fen: fare 50 kJ/gün, kertenkele 2 kJ/gün; tohum 15 kJ/g, böcek 5 kJ/g; 30 gün
assert math.isclose(100/30,10/3) and 100/30>3   # fare bir ayda kütlesinin 3 katından fazla tohum yer (30 g)
assert math.isclose(2.5/0.25,10) and 6.0>4.0>2.5 and 0.05<0.12<0.25 and 6.0/0.05>100   # test fen: oksijen tüketimi tablosu
assert 4*2==8 and 3*2==6                         # kene 4 çift = 8 bacak, böcek 3 çift = 6 bacak
# Vücut sıcaklığı simülasyonu (JS ile aynı formüller): metindeki nitel iddiaları doğrula
def ecto(Ta,sun): return min(Ta+12,36) if (sun and Ta<36) else Ta
def endo(Ta): return 37 if Ta<=40 else 37+(Ta-40)*0.6
def m_ecto(Tb): return 2**((Tb-30)/10)
def m_endo(Ta): return 8*(1+0.08*(28-Ta)) if Ta<28 else (8 if Ta<=34 else 8*(1+0.05*(Ta-34)))
assert math.isclose(m_endo(30)/m_ecto(ecto(30,False)),8)          # 30 °C'de ≈ 8 kat ("yaklaşık 5-10 kat")
assert m_endo(10)/m_ecto(ecto(10,False))>50                        # soğukta fark çok büyür
assert ecto(10,True)==22 and ecto(30,True)==36 and ecto(40,True)==40 and endo(-10)==37 and endo(45)==40
assert m_endo(-10)>m_endo(10)>m_endo(30) and m_ecto(ecto(-10,False))<m_ecto(ecto(10,False))<m_ecto(ecto(30,False))

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Körfezden ormana: omurgasız ve omurgalı komşularımız</h1>
  <p class="lead">Ağustos sonunda İzmit Körfezi'nin kıyısında yüzlerce saydam, şemsiye biçimli denizanası süzülür. Aynı gün balıkçı tezgâhında hamsi ve istavritin yanında mürekkep balığı, midye ve karides satılır. Tezgâhtakilerin hepsine "deniz ürünü" denir ama yalnız ikisi balıktır; kıyıdaki denizanası da ne balıktır ne de bir "ana". Kartepe yolunda pedal çeviren bir bisikletli eve dönünce dizinin arkasında küçük bir kene buluyor: bu bir böcek mi? Kışın kertenkeleler ortadan kaybolurken sokak kedisi nasıl karda dolaşabiliyor? Ve Avustralya'da yaşayan, yumurtlayan, ördek gagalı bir hayvan nasıl olur da memeli sayılır?</p>
  <div class="card">
    <p><b>Plan:</b> Ökaryot âlemlerinin sonuncusunu, <b>hayvanlar âlemini</b> açıyoruz. Önce hayvanların ortak özellikleri ve büyük ayrım: <b>omurgasızlar</b> ve <b>omurgalılar</b>. Omurgasızlarda yedi grup: süngerler, sölenterler, üç solucan grubu (yassı, yuvarlak, halkalı), yumuşakçalar, eklem bacaklılar ve derisi dikenliler. Omurgalılarda beş sınıf: balıklar, iki yaşamlılar, sürüngenler, kuşlar ve memeliler; bunları vücut örtüsü, solunum, kalp, <b>vücut sıcaklığı</b> ve <b>üreme</b> bakımından karşılaştıracağız. Kocaeli'nin denizinden, gölünden ve ormanından örnekler; "adı yanıltan" hayvanlar ve memelilerin istisnaları (ornitorenk, yarasa, yunus). Fen lisesi derinliği olarak: simetri, embriyonik doku tabakaları, vücut boşluğu ve derisi dikenlilerin omurgalılarla akrabalığı.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Deniz yıldızı mı, ahtapot mu: hangisi balıklara ve bize daha yakın akrabadır? İpucu: karar dış görünüşle değil, embriyonun gelişmesiyle verilir. İkinci soru: yumurtlayan bir hayvan memeli olabilir mi? Cevaplar 3. sekmede; ikincisini omurgalı sınıf anahtarında kendin bulacaksın.</div>
  <div class="box warn"><div class="t">Doğada güvenli gözlem</div>Bu hafta Kocaeli'nin hayvanlarını gözlemleyeceğiz; ama yaban hayvanı elle tutulmaz, beslenmez ve yuvasından alınmaz. Yılanlara yaklaşma: Türkiye'de zehirli engerek türleri de yaşar; ısırılan kişi hareketsiz tutulur ve 112 aranır. Ormandan ya da çayırdan dönüşte vücudu kene için kontrol et; yapışmış keneyi ezme, yakma, üzerine kolonya ya da yağ dökme (4. sekme). Kayalık kıyıda deniz kestanesine karşı deniz ayakkabısı giy.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Tema 2 · Organizasyon → Ökarya: hayvanlar âlemi)</div>Hayvanların ortak özelliklerini mantar ve bitkilerle karşılaştırarak açıklamak · omurgasız gruplarını (sünger, sölenter, yassı, yuvarlak ve halkalı solucanlar, yumuşakça, eklem bacaklı, derisi dikenli) ayırt edici özellikleriyle tanımak ve örnek vermek · omurgalı sınıflarını vücut örtüsü, solunum, kalp yapısı, vücut sıcaklığı, döllenme ve gelişme bakımından karşılaştırmak · değişken ve sabit vücut sıcaklıklı hayvanların sıcaklık düzenleme yollarını ve enerji gereksinimlerini yorumlamak · iki yaşamlılar ile sürüngenlerin üremesini karşılaştırıp karaya uyumla ilişkilendirmek · memelilerin istisnalarını (yumurtlayan memeliler, keseliler, uçan ve suda yaşayan memeliler) sınıflandırma ölçütleriyle açıklamak · Kocaeli ve çevresinden hayvan örneklerini sınıflandırmak · (fen lisesi) simetri, doku tabakası ve vücut boşluğu ile hayvan gruplarının akrabalığını yorumlamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: mantarlar ve hayvanlar</b><p>Mantarlar da hayvanlar da heterotroftur ve karbonhidratı glikojen olarak depolar; moleküler karşılaştırmalar iki âlemin yakın akraba olduğunu gösterir. Fark: mantar hücresinin kitin duvarı vardır ve besini dışarıda sindirip emer; hayvan hücresinin duvarı yoktur ve hayvanların çoğu besini yutup vücudunun içinde sindirir.</p></div>
    <div class="card"><b>Geçen haftadan: sınıflandırma ağacı</b><p>Bitkileri evrimsel yeniliklere göre sıralı sorularla ayırmıştık: damar → tohum → meyve → çenek. Bu hafta aynı mantıkla omurgalıları ayıracağız: tüy var mı? kıl ve süt bezi var mı? solungaç var mı? deri nemli ve çıplak mı?</p></div>
    <div class="card"><b>2 hafta önce: protistler ve sıtma</b><p>Amip ve paramesyum hayvan benzeri protistlerdir ama tek hücrelidir; hayvanların hepsi çok hücrelidir. Sıtma etkeni bir protisttir, onu insana taşıyan dişi sivrisinek ise bir eklem bacaklıdır (böcek). Bu hafta o taşıyıcının şubesini tanıyacağız.</p></div>
    <div class="card"><b>4 hafta önce: sınıflandırma birimleri</b><p>Tür → cins → familya → takım → sınıf → şube → âlem. Bu hafta "şube" (ör. eklem bacaklılar) ve "sınıf" (ör. memeliler) basamaklarında çalışıyoruz. Homolog yapılar (yarasa kanadı ile insan kolu) akrabalığı, analog yapılar (yarasa kanadı ile kelebek kanadı) yalnız benzer görevi gösterir.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Matematik H1 bilimsel gösterim: bir köpeğin burnunda yaklaşık 3 × 10⁸, insanınkinde yaklaşık 6 × 10⁶ koku algılayıcı hücre bulunur; oran (3 / 6) × 10² = 50 kat. Kimya H5 periyodik tablo: midye kabuğu, mercan ve deniz kestanesi iskeleti kalsiyum karbonattır (CaCO₃); kalsiyum (Z = 20, 2-8-8-2) 4. periyot 2A grubundadır.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Hayvanlar âlemi: ortak özellikler</h3>
  <p>Hayvanlar <b>çok hücreli</b>, <b>ökaryot</b> ve <b>heterotrof</b> canlılardır. Hücrelerinde hücre duvarı ve kloroplast yoktur; karbonhidratı glikojen olarak depolarlar. Çoğu besinini yutar ve vücudunun içinde sindirir. Süngerler dışındaki hayvanlarda <b>sinir</b> ve <b>kas</b> dokuları bulunur; bu yüzden hayvanların çoğu uyarılara hızla tepki verir ve hayatının en az bir evresinde yer değiştirir. Çoğunda eşeyli üreme görülür; döllenmiş yumurtadan (zigot) gelişen embriyo belli bir vücut planına göre şekillenir.</p>
  <table>
    <tr><th>Özellik</th><th>Hayvanlar</th><th>Mantarlar</th><th>Bitkiler</th></tr>
    <tr><td>Hücre duvarı</td><td><b>Yok</b></td><td>Kitin</td><td>Selüloz</td></tr>
    <tr><td>Beslenme</td><td>Heterotrof; çoğu <b>yutar</b>, içeride sindirir</td><td>Heterotrof; dışarıda sindirir, emer</td><td>Ototrof; fotosentez</td></tr>
    <tr><td>Depo karbonhidratı</td><td>Glikojen</td><td>Glikojen</td><td>Nişasta</td></tr>
    <tr><td>Sinir ve kas dokusu</td><td>Var (süngerler hariç)</td><td>Yok</td><td>Yok</td></tr>
    <tr><td>Hareket</td><td>Çoğu yer değiştirir; süngerler ve mercanlar ergin hâlde sabit</td><td>Sabit</td><td>Sabit</td></tr>
  </table>
  <p>Hayvanlar iki büyük gruba ayrılır. <b>Omurgasızlar</b> omurgası olmayan hayvanlardır ve bilinen hayvan türlerinin yaklaşık %95'ini oluşturur; yalnız böcekler bilinen hayvan türlerinin yarısından fazlasıdır. <b>Omurgalılar</b> ise iç iskeleti ve omurgası olan hayvanlardır: balıklar, iki yaşamlılar, sürüngenler, kuşlar ve memeliler. Sınıflandırma birimleriyle söylersek (H2): hayvanlar bir âlemdir; süngerler, sölenterler, eklem bacaklılar birer <b>şubedir</b>; omurgalılar Kordalılar şubesinin içinde yer alır ve balıklar, kuşlar, memeliler birer <b>sınıftır</b>.</p>
  <div class="box def"><div class="t">Fen lisesi derinliği: simetri, doku tabakası, vücut boşluğu</div><b>Simetri:</b> süngerlerin çoğu asimetriktir; sölenterler ve ergin derisi dikenliler <b>radyal</b> (bir pasta gibi merkezden geçen birçok düzlemle eş parçalara bölünür); diğerleri <b>bilateral</b>dir (tek bir düzlem sağ ve sol yarıyı ayırır; baş ve kuyruk ucu belirgindir). <b>Embriyonik tabaka:</b> süngerlerde gerçek doku yoktur; sölenterler iki tabakalı, diğer hayvanlar üç tabakalıdır (ektoderm, mezoderm, endoderm). <b>Vücut boşluğu (sölom):</b> yassı solucanlarda yoktur, yuvarlak solucanlarda yalancı bir boşluk vardır; halkalı solucanlar, yumuşakçalar, eklem bacaklılar, derisi dikenliler ve omurgalılarda gerçek vücut boşluğu bulunur. Organlar bu boşlukta sıvı içinde asılıdır ve gövde hareketinden bağımsız çalışabilir.</div>

  <h3>3.2 Süngerler ve sölenterler</h3>
  <div class="grid2">
    <div class="card"><b>Süngerler</b><p>En basit yapılı hayvanlardır; hemen hepsi denizde, kayalara yapışık yaşar. Vücutları gözeneklerle doludur; gözeneklerden giren su vücut boşluğundan geçip üstteki büyük delikten çıkar. Boşluğu döşeyen kamçılı <b>yakalık hücreleri</b> sudaki küçük besin parçalarını yakalar ve hücre içinde sindirir. Gerçek doku, organ, sinir ve kas yoktur. Tomurcuklanarak ve parçalardan yenilenerek (rejenerasyon) çoğalabilirler; eşeyli üremede çoğu <b>erselik</b>tir (aynı bireyde dişi ve erkek üreme hücreleri). Doğal banyo süngeri, bir süngerin kurutulmuş lifli iskeletidir.</p></div>
    <div class="card"><b>Sölenterler</b><p><b>Radyal simetrili</b>, iki hücre tabakalı hayvanlardır. Tek açıklıklı bir sindirim boşlukları vardır: ağız aynı zamanda anüs görevi yapar. Ağzın çevresindeki dokunaçlarda <b>yakıcı hücreler</b> (knidosit) bulunur; bu hücreler avı felç eden zehirli iplikçikler fırlatır. İki vücut biçimi vardır: bir yere tutunan <b>polip</b> (hidra, mercan, deniz şakayığı) ve serbest yüzen, şemsiye biçimli <b>medüz</b> (denizanası). Mercanlar kireç iskelet salgılayarak resifleri oluşturur. İzmit Körfezi'nde yaz aylarında sürüler hâlinde görülen <b>ay denizanası</b> (<em>Aurelia aurita</em>) bir sölenterdir.</p></div>
  </div>

  <h3>3.3 Solucanlar: yassı, yuvarlak, halkalı</h3>
  <p>"Solucan" bir şubenin adı değil, uzun ve bacaksız vücutlu üç ayrı şubenin ortak gündelik adıdır. Üçü de bilateral simetrili ve üç tabakalıdır; sindirim kanalı, vücut boşluğu ve vücudun halkalı olup olmaması bakımından ayrılırlar.</p>
  <table>
    <tr><th>Özellik</th><th>Yassı solucanlar</th><th>Yuvarlak solucanlar</th><th>Halkalı solucanlar</th></tr>
    <tr><td>Vücut</td><td>Yassı, halkasız</td><td>Silindir, halkasız, iki ucu sivri</td><td>Silindir, <b>halkalara (segment) bölünmüş</b></td></tr>
    <tr><td>Sindirim kanalı</td><td><b>Tek açıklıklı</b> (tenyada sindirim sistemi yok)</td><td>Tam: <b>ağız ve anüs</b></td><td>Tam: ağız ve anüs</td></tr>
    <tr><td>Dolaşım</td><td>Yok</td><td>Yok</td><td><b>Kapalı dolaşım</b></td></tr>
    <tr><td>Solunum</td><td>Deriden</td><td>Deriden</td><td>Nemli deriden (denizdekilerde solungaç)</td></tr>
    <tr><td>Üreme</td><td>Çoğu erselik; planarya rejenerasyonla yenilenir</td><td>Çoğu ayrı eşeyli</td><td>Toprak solucanı ve sülük erselik, döllenme çapraz</td></tr>
    <tr><td>Örnekler</td><td>Planarya (serbest), tenya ve karaciğer kelebeği (parazit)</td><td>Kıl kurdu, bağırsak solucanı, trişin (parazit); topraktaki serbest türler</td><td>Toprak solucanı, sülük, deniz kurtları</td></tr>
  </table>
  <div class="box warn"><div class="t">Sağlık bağlantısı</div>Kıl kurdu ve bağırsak solucanı yumurtaları kirli elle ve yıkanmamış sebzeyle ağza taşınır; en etkili korunma el yıkamadır. Trişin, az pişmiş domuz ya da yaban domuzu etiyle geçer; et iyice pişirilmelidir. Tenya da çiğ ya da az pişmiş etle bulaşır. Toprak solucanı ise zararlı değil yararlıdır: tüneller açarak toprağı havalandırır, bitki artıklarını toprağa karıştırır.</div>

  <h3>3.4 Yumuşakçalar ve eklem bacaklılar</h3>
  <p><b>Yumuşakçalar</b> yumuşak ve halkasız vücutludur. Vücudu saran <b>manto</b> çoğunda kalsiyum karbonattan bir <b>kabuk</b> salgılar; kaslı bir <b>ayakla</b> hareket ederler; çoğunun ağzında törpü gibi bir dil (radula) vardır. Dolaşımları çoğunlukla açıktır. Üç tanıdık grubu vardır: <b>karından bacaklılar</b> (salyangoz, sümüklü böcek; sümüklü böcek adı yanıltıcıdır, bir yumuşakçadır), <b>çift kabuklular</b> (midye, istiridye; solungaçlarıyla suyu süzerek beslenir, radulaları yoktur) ve <b>kafadan bacaklılar</b> (ahtapot, mürekkep balığı, kalamar; kapalı dolaşımlı, gelişmiş gözlü ve beyinli, çok hızlı avcılardır). Mürekkep balığının içindeki beyaz, yassı "kemik" omurga değil, iç kabuk kalıntısıdır.</p>
  <p><b>Eklem bacaklılar</b> hayvanlar âleminin en kalabalık şubesidir. Vücutları halkalıdır ve bölgelere ayrılmıştır; <b>kitinden bir dış iskeletleri</b> ve <b>eklemli üyeleri</b> vardır. Dış iskelet büyümediği için hayvan büyürken eski iskeletini atar ve yenisini oluşturur: <b>deri değiştirme</b>. Dolaşımları açıktır.</p>
  <table>
    <tr><th>Grup</th><th>Vücut bölümleri</th><th>Bacak</th><th>Anten</th><th>Solunum</th><th>Örnekler</th></tr>
    <tr><td><b>Böcekler</b></td><td>3: baş, göğüs, karın</td><td>3 çift</td><td>1 çift</td><td>Trake borucukları</td><td>Bal arısı, kelebek, sivrisinek, çekirge, uğur böceği</td></tr>
    <tr><td><b>Örümceğimsiler</b></td><td>2: baş-göğüs, karın</td><td>4 çift</td><td>Yok</td><td>Trake ya da kitap akciğer</td><td>Örümcek, akrep, kene</td></tr>
    <tr><td><b>Kabuklular</b></td><td>2: baş-göğüs, karın</td><td>Çok sayıda</td><td>2 çift</td><td>Çoğunda solungaç</td><td>Yengeç, karides, ıstakoz; karada tespihböceği</td></tr>
    <tr><td><b>Çok ayaklılar</b></td><td>Baş ve çok sayıda halka</td><td>Halka başına 1 (çıyan) ya da 2 çift (kırkayak)</td><td>1 çift</td><td>Trake</td><td>Çıyan, kırkayak</td></tr>
  </table>
  <p>Böceklerin çoğu yumurtadan ergine <b>başkalaşım</b> geçirerek ulaşır. <b>Tam başkalaşımda</b> yumurta → larva → pupa → ergin (kelebek, arı, sinek, sivrisinek); <b>eksik başkalaşımda</b> yumurta → nimf → ergin (çekirge, hamamböceği): nimf, kanatsız küçük bir ergine benzer.</p>

  <h3>3.5 Derisi dikenliler</h3>
  <p>Yalnız denizde yaşarlar: deniz yıldızı, deniz kestanesi, deniz hıyarı. Erginleri <b>beşli radyal simetrili</b>, larvaları ise bilateraldir. Derinin hemen altında kireç plakalardan oluşan bir <b>iç iskelet</b> ve dikenler bulunur. Vücutlarında deniz suyunun dolaştığı bir <b>su damarları sistemi</b> vardır; bu sisteme bağlı yüzlerce <b>tüp ayak</b> vantuz gibi tutunarak hareketi, beslenmeyi ve gaz alışverişini sağlar. Deniz yıldızı midesini ağzından dışarı çıkararak midyeyi kendi kabuğunun içinde sindirebilir; kopan kolunu yenileyebilir. Ayrı eşeylidirler, döllenme dışta, suda olur.</p>
  <div class="box def"><div class="t">Fen lisesi derinliği: deniz yıldızı bize ahtapottan yakındır</div>Embriyo gelişirken ilk açılan delik (blastopor) bazı hayvanlarda ağız, bazılarında anüs olur. Yumuşakçalar, halkalı solucanlar ve eklem bacaklılarda bu delik <b>ağız</b> olur. Derisi dikenliler ve kordalılarda (omurgalılar dahil) ise <b>anüs</b> olur; ağız sonradan açılır. Bu ve moleküler karşılaştırmalar, derisi dikenlilerin omurgalılara ahtapottan çok daha yakın akraba olduğunu gösterir. Merak sorusunun ilk cevabı: deniz yıldızı. Ahtapotun "akıllı" görünmesi ve gelişmiş gözü analog benzerliklerdir (H2).</div>
  <div class="sim">
    <h3>Omurgasız vücut planı gezgini</h3>
    <div class="hint">Bir şube seç: çizim o şubenin tipik bir üyesinin vücut planını gösterir. "Simetri" kutusu kırmızı kesikli simetri eksenlerini, "Sindirim yolu" kutusu turuncu oklarla besinin girdiği ve artığın çıktığı yolu gösterir. Alt kutuda simetri, sindirim, dolaşım, solunum, üreme ve Kocaeli'den örnekler var. "Fen lisesi" kutusu doku tabakası ve vücut boşluğu bilgisini ekler. Çizimler şemadır, ölçekli değildir.</div>
    <div class="ctrl" id="vpBtns"></div>
    <div class="ctrl"><label><input type="checkbox" id="vpSym" checked> Simetri</label><label><input type="checkbox" id="vpGut" checked> Sindirim yolu</label><label><input type="checkbox" id="vpFl"> Fen lisesi: tabaka ve vücut boşluğu</label></div>
    <div class="svgwrap"><svg id="vpSvg" viewBox="0 0 420 235" role="img" aria-label="Omurgasız vücut planı" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="vpOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Omurgasız şubelerinin basitten karmaşığa giden bir dizi "yenilikle" ayrıldığını: sünger (doku yok) → sölenter (doku ve tek açıklıklı sindirim boşluğu, radyal simetri) → yassı solucan (bilateral simetri, baş ucu) → yuvarlak solucan (ağız ve anüslü tam sindirim kanalı) → halkalı solucan (halkalı vücut, kapalı dolaşım) → eklem bacaklı (kitin dış iskelet, eklemli üyeler). Sindirim yolu tek açıklıklı olan hayvanlarda besin ile artık aynı delikten geçer; iki açıklıklı kanal ise "tek yönlü bir bant" gibi çalışır ve bölümleri farklı işler üstlenir. Derisi dikenlilerin radyal simetrisi ise ikincildir: larvaları bilateraldir.</div>

  <h3>3.6 Omurgalılar: beş sınıf</h3>
  <p>Omurgalıların kemik ya da kıkırdaktan bir <b>iç iskeleti</b> vardır; beyni kafatası, omuriliği <b>omurga</b> korur. İç iskelet hayvanla birlikte büyüdüğü için deri değiştirmeye gerek yoktur. Dolaşımları <b>kapalıdır</b>; kanları hemoglobin taşıyan alyuvarlar nedeniyle kırmızıdır; kalpleri karın tarafındadır. Hepsi ayrı eşeylidir.</p>
  <div class="box def"><div class="t">Fen lisesi derinliği: kordalıların ortak özellikleri</div>Omurgalılar Kordalılar şubesinin bir alt grubudur. Kordalıların hepsinde, en azından embriyo evresinde, dört özellik bulunur: sırt boyunca uzanan esnek bir destek çubuğu (<b>notokord</b>), onun üstünde içi boş bir <b>sırt sinir kordonu</b>, yutakta <b>yarıklar</b> ve anüsün gerisine uzanan bir <b>kuyruk</b>. Omurgalılarda notokordun yerini gelişme sırasında omurga alır; sinir kordonu omuriliğe dönüşür; yutak yarıkları balıklarda solungaçları oluşturur, kara omurgalılarında ise başka yapılara dönüşür.</div>
  <div class="sim">
    <h3>Omurgalı karşılaştırma tablosu ve kalp</h3>
    <div class="hint">Bir sınıf seç: aşağıdaki tabloda o sınıfın sütunu vurgulanır ve çizimde kalbinin odacıkları görünür. Mavi oksijensiz, kırmızı oksijenli, mor karışık kanı gösterir. Sürüngen seçiliyken "Timsah" kutusunu işaretle: sürüngenlerin istisnası görünür. Çizim şemadır.</div>
    <div class="ctrl" id="omBtns"></div>
    <div class="ctrl"><label><input type="checkbox" id="omCro"> Timsah kalbi (sürüngen istisnası)</label></div>
    <div class="svgwrap"><svg id="omSvg" viewBox="0 0 420 200" role="img" aria-label="Omurgalı kalbi" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="omOut" style="display:block;font-size:15px"></div>
  </div>
  <table id="omTab">
    <tr><th>Özellik</th><th>Balıklar</th><th>İki yaşamlılar</th><th>Sürüngenler</th><th>Kuşlar</th><th>Memeliler</th></tr>
    <tr><td>Vücut örtüsü</td><td>Pul; mukuslu deri</td><td>Çıplak, nemli, bezli deri</td><td>Kuru, keratin pul ya da plakalar</td><td>Tüy; bacakta pul</td><td>Kıl</td></tr>
    <tr><td>Solunum</td><td>Solungaç</td><td>Larvada solungaç; erginde akciğer ve deri</td><td>Akciğer</td><td>Akciğer ve hava keseleri</td><td>Akciğer; diyafram</td></tr>
    <tr><td>Kalp</td><td>2 odacık (1 kulakçık, 1 karıncık); tek dolaşım</td><td>3 odacık (2 kulakçık, 1 karıncık); karıncıkta kan karışır</td><td>3 odacık; karıncıkta eksik bölme (timsahta 4)</td><td>4 odacık; kan karışmaz</td><td>4 odacık; kan karışmaz</td></tr>
    <tr><td>Vücut sıcaklığı</td><td>Değişken</td><td>Değişken</td><td>Değişken</td><td>Sabit (≈ 40-42 °C)</td><td>Sabit (≈ 36-38 °C)</td></tr>
    <tr><td>Döllenme</td><td>Çoğunda dış (köpekbalıklarında iç)</td><td>Kurbağalarda dış, suda</td><td>İç</td><td>İç</td><td>İç</td></tr>
    <tr><td>Yumurta / doğum</td><td>Çoğu kabuksuz yumurta; bazı köpekbalıkları doğurur</td><td>Kabuksuz, jelatinli yumurta suya</td><td>Zarlı, kabuklu yumurta karaya; bazı yılan ve kertenkeleler doğurur</td><td>Kireç kabuklu yumurta; kuluçka</td><td>Çoğu doğurur (plasenta); ornitorenk ve ekidna yumurtlar</td></tr>
    <tr><td>Gelişme</td><td>Yumurtadan çıkan larva büyüyerek ergin olur</td><td>Belirgin başkalaşım: iribaş → ergin</td><td>Başkalaşım yok; yavru erginin küçüğüdür</td><td>Başkalaşım yok; yavru bakımı</td><td>Başkalaşım yok; sütle besleme, uzun yavru bakımı</td></tr>
    <tr><td>Kocaeli ve çevresinden</td><td>Hamsi, istavrit, lüfer, palamut; gölde sazan</td><td>Ova kurbağası</td><td>Kara kaplumbağası, çayır yılanı, kertenkele</td><td>Martı, karabatak, sakarmeke, ağaçkakan</td><td>Yaban domuzu, tilki, kirpi, yarasa; Marmara'da yunus</td></tr>
  </table>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Sudan karaya ve sabit vücut sıcaklığına giden yolda kalbin adım adım bölündüğünü: balıkta tek dolaşım ve 2 odacık; iki yaşamlıda akciğer dolaşımının eklenmesiyle 2 kulakçık ama tek karıncık, yani karışık kan; sürüngende karıncıkta eksik bir bölme; kuş ve memelide oksijenli ve oksijensiz kanı tamamen ayıran 4 odacık. Kanın karışmaması dokulara daha çok oksijen taşınmasını sağlar; bu, yüksek ve sabit vücut sıcaklığının gerektirdiği hızlı metabolizmayı destekler. Timsahın 4 odacıklı ama değişken vücut sıcaklıklı olması, tek bir özelliğin sınıfı belirlemediğini hatırlatır.</div>
  <div class="grid2">
    <div class="card"><b>Balıklar</b><p>Suda yaşar; yüzgeçlerle yüzer, solungaçla solur. Vücut yanlarındaki <b>yan çizgi</b> sudaki titreşimleri algılar. İskeleti <b>kıkırdak</b> olanlar (köpekbalığı, vatoz) ve <b>kemik</b> olanlar (hamsi, lüfer, sazan) vardır; kemikli balıkların çoğunda yüzme kesesi bulunur. Marmara'dan sonbaharda geçen lüfer ve palamut, Karadeniz ile Akdeniz arasında göç eden balıklardır.</p></div>
    <div class="card"><b>İki yaşamlılar</b><p>Yaşamlarının bir bölümünü suda, bir bölümünü karada geçirirler: kurbağalar, semenderler. Derileri çıplak, nemli ve bezlidir; deri solunuma katılır, bu yüzden kurumaya dayanıksızdırlar. Kurbağalarda döllenme suda ve dıştadır; kabuksuz yumurtadan çıkan <b>iribaş</b> solungaçla solur, kuyrukludur ve başkalaşımla akciğerli, dört ayaklı ergine dönüşür.</p></div>
    <div class="card"><b>Sürüngenler</b><p>Kuru, keratin pullarla kaplı derileri su kaybını önler. Akciğerle solurlar; iç döllenme yapar ve karaya zarlı, kabuklu yumurta bırakırlar. Böylece üremek için suya dönmeleri gerekmez. Kaplumbağalar, yılanlar, kertenkeleler, timsahlar. Yılanlar derilerini bütün hâlinde değiştirir.</p></div>
    <div class="card"><b>Kuşlar</b><p>Vücut tüylerle örtülüdür; ön üyeler kanattır; dişsiz bir <b>gaga</b> vardır. Kemiklerin çoğu içi boş ve hafiftir; akciğerlere bağlı <b>hava keseleri</b> solunumu verimli kılar. Vücut sıcaklığı sabittir; iç döllenme ve kireç kabuklu yumurta, kuluçka ve yavru bakımı görülür. Penguen ve devekuşu uçamaz ama kuştur.</p></div>
    <div class="card"><b>Memeliler</b><p>Ayırt edici iki özellik: vücudu örten <b>kıl</b> ve yavruyu besleyen <b>süt bezleri</b>. Göğüs ve karın boşluğunu ayıran <b>diyafram</b>, 4 odacıklı kalp, sabit vücut sıcaklığı, farklı görevli dişler ve gelişmiş beyin. Çoğunda yavru annenin rahminde <b>plasenta</b> ile beslenerek gelişir ve doğar. Alyuvarları çekirdeksizdir (fen lisesi).</p></div>
  </div>

  <h3>3.7 Vücut sıcaklığı: değişken ve sabit</h3>
  <p>Günlük dilde "soğukkanlı" ve "sıcakkanlı" denir; ama bu adlar yanıltır. <b>Değişken vücut sıcaklıklı</b> (ektoterm) hayvanlar (balıklar, iki yaşamlılar, sürüngenler ve omurgasızların hemen hepsi) ısıyı çoğunlukla dışarıdan alır; vücut sıcaklıkları ortamla birlikte değişir. Ama kanları her zaman soğuk değildir: güneşlenen bir kertenkelenin vücut sıcaklığı 30-35 °C'ye çıkabilir. <b>Sabit vücut sıcaklıklı</b> (endoterm) hayvanlar (kuşlar ve memeliler) ısıyı metabolizmalarıyla kendileri üretir ve vücut sıcaklıklarını dar bir aralıkta tutar.</p>
  <div class="grid2">
    <div class="card"><b>Ektoterm: davranışla düzenleme</b><p>Sabah güneşlenir, öğlen gölgeye ya da yuvaya çekilir, gece taş altına girer. Soğukta metabolizması yavaşlar, hareketi azalır; kışı toprağa ya da çamura gömülüp durgun geçirir (kara kaplumbağası, kurbağa). Az enerji harcar: aynı kütledeki bir memeliye göre çok daha az besinle yaşar.</p></div>
    <div class="card"><b>Endoterm: üret ve koru</b><p>Isıyı metabolizmasıyla üretir; kıl, tüy ve deri altı yağ ısıyı tutar. Soğukta titrer, kıllarını ya da tüylerini kabartır; sıcakta terler (insan, at) ya da solur (köpek). Soğukta da etkin kalabilir ama bunun bedeli çok besindir. Kirpi ve yarasalar gibi bazı memeliler kışı vücut sıcaklıklarını düşürdükleri <b>kış uykusunda</b> geçirir: kış uykusu ektotermlere özgü değildir.</p></div>
  </div>
  <div class="sim">
    <h3>Vücut sıcaklığı düzenleme</h3>
    <div class="hint">Ortam sıcaklığını değiştir: bir kertenkele (ektoterm) ile aynı kütlede bir fare (endoterm) karşılaştırılıyor. "Güneşli ortam" işaretliyse kertenkele güneşlenerek ısınabilir. Grafikte yatay eksen ortam, dikey eksen vücut sıcaklığıdır; sağdaki çubuklar göreli enerji (besin) ihtiyacını gösterir. "Bir günü oynat" düğmesi gece-gündüz döngüsünü canlandırır. Model basitleştirilmiştir; sayılar yaklaşık ve görelidir.</div>
    <div class="ctrl">
      <label>Ortam sıcaklığı <input type="range" id="vsT" min="-10" max="45" step="1" value="10"><output id="vsTo">10</output> °C</label>
      <label><input type="checkbox" id="vsSun" checked> Güneşli ortam</label>
      <button id="vsPlay" class="alt">▶ Bir günü oynat</button>
    </div>
    <div class="svgwrap"><svg id="vsSvg" viewBox="0 0 420 240" role="img" aria-label="Vücut sıcaklığı ve ortam sıcaklığı" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="vsOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Ektotermin vücut sıcaklığının ortamı izlediğini (grafikte eğik çizgi), güneşlenmenin onu belli bir sınıra kadar ısıtabildiğini; endotermin ise geniş bir aralıkta yaklaşık 37 °C'de kaldığını (yatay çizgi). Bedeli enerji çubuklarında görülür: güneşsiz bir ortamda fare kertenkeleden 30 °C'de yaklaşık 8 kat, 10 °C'de 50 kattan fazla enerji harcar; güneşlenen kertenkelede fark biraz küçülür ama yine büyüktür. Soğuk bir sabahta kertenkelenin kıpırtısız durması "tembellik" değil, soğumuş vücudun yavaşlayan metabolizmasıdır; buna karşılık az besinle hayatta kalabilir.</div>

  <h3>3.8 Üreme ve gelişme: sudan karaya</h3>
  <p><b>Dış döllenmede</b> dişi ve erkek üreme hücrelerini suya bırakır; döllenme vücut dışında olur (kemikli balıkların çoğu, kurbağalar). Üreme hücreleri ve yumurtalar kurumaya dayanıksız olduğu için bu yol suya bağlıdır ve yumurtaların çoğu yenip ya da kuruyup kaybolduğundan çok sayıda yumurta bırakılır. <b>İç döllenmede</b> sperm dişinin vücuduna aktarılır (sürüngenler, kuşlar, memeliler, köpekbalıkları, böcekler); döllenme suya bağlı değildir ve daha az sayıda ama daha korunmuş yavru oluşur.</p>
  <table>
    <tr><th>Özellik</th><th>Kurbağa (iki yaşamlı)</th><th>Kertenkele (sürüngen)</th></tr>
    <tr><td>Döllenme</td><td><b>Dış</b>, suda</td><td><b>İç</b></td></tr>
    <tr><td>Yumurta</td><td>Kabuksuz, jelatinli; suya bırakılır, kuruyunca ölür</td><td><b>Zarlı ve kabuklu</b>; karaya bırakılır</td></tr>
    <tr><td>Yumurta sayısı</td><td>Çok (yüzlerce-binlerce)</td><td>Az (birkaç-birkaç düzine)</td></tr>
    <tr><td>Gelişme</td><td><b>Başkalaşım</b>: iribaş (solungaç, kuyruk) → ergin (akciğer, dört ayak)</td><td>Doğrudan: yumurtadan erginin küçüğü çıkar</td></tr>
    <tr><td>Suya bağımlılık</td><td>Üremek için suya döner</td><td>Kurak karada çoğalabilir</td></tr>
  </table>
  <div class="box def"><div class="t">Fen lisesi derinliği: zarlı (amniyotik) yumurta</div>Sürüngen ve kuş yumurtasında embriyoyu saran sıvı dolu bir zar (amniyon), besin deposu olan büyük bir yumurta sarısı, artıkları biriktiren ve gaz alışverişine yardım eden zarlar ve gözenekli bir kabuk bulunur. Bu yapı embriyo için "taşınabilir bir gölet" gibidir: kurak karada bile embriyo suyun içinde gelişir. Memelilerde de aynı zarlar bulunur; çoğunda kabuk yerine plasenta gelişmiştir. Sürüngen, kuş ve memeliler bu yüzden birlikte "amniyotlar" olarak anılır. Karaya tam uyumun anahtarı tohumlu bitkilerde tohum, omurgalılarda zarlı yumurtadır (H5 ile karşılaştır).</div>

  <h3>3.9 İstisnalar ve adı yanıltan hayvanlar</h3>
  <div class="grid2">
    <div class="card"><b>Yumurtlayan memeliler</b><p>Avustralya ve Yeni Gine'de yaşayan <b>ornitorenk</b> (ördek gagalı) ve <b>ekidna</b> (dikenli karıncayiyen) yumurtlar. Ama vücutları kıllıdır, vücut sıcaklıkları sabittir ve yavrularını sütle beslerler; meme başları yoktur, süt deriye açılan bezlerden sızar. Kıl ve süt bezi onları memeli yapar. Merak sorusunun ikinci cevabı: evet.</p></div>
    <div class="card"><b>Keseli memeliler</b><p>Kanguru ve koala gibi keselilerde gebelik kısadır; çok küçük doğan yavru annenin karnındaki kesede meme emerek gelişir.</p></div>
    <div class="card"><b>Uçan ve yüzen memeliler</b><p><b>Yarasa</b> uçar ama kuş değildir: kanadı parmakları arasına gerilmiş deri zardır, vücudu kıllıdır, yavrusunu doğurup emzirir. <b>Yunus</b> ve <b>balina</b> suda yaşar ama balık değildir: akciğerle solur, nefes almak için yüzeye çıkar, yavrusunu emzirir; yeni doğan yunus yavrusunun burnunda birkaç kıl bulunur.</p></div>
    <div class="card"><b>Adı yanıltanlar</b><p><b>Denizanası</b> (sölenter), <b>mürekkep balığı</b> (yumuşakça), <b>deniz yıldızı</b> (derisi dikenli), <b>sümüklü böcek</b> (yumuşakça) balık ya da böcek değildir. Tersine <b>denizatı</b> görünüşüne rağmen bir kemikli balıktır. Penguen uçamaz ama kuştur; köpekbalıklarının bazıları doğurur ama balıktır.</p></div>
  </div>
  <div class="box warn"><div class="t">Tuzak: tek özelliğe ya da görünüşe göre sınıflandırmak</div>"Uçan = kuş", "suda yaşayan = balık", "yumurtlayan = memeli değil", "doğuran = memeli" kurallarının her birinin istisnası vardır. Sınıfı belirleyen, o sınıfa özgü ve bütün üyelerinde bulunan özelliklerdir: kuşta tüy, memelide kıl ve süt bezi, balıkta solungaç ve yüzgeç. Yaşam ortamına bağlı benzerlikler (yunus ile köpekbalığının iğ biçimli gövdesi) çoğunlukla analogdur.</div>

  <h3>3.10 Kocaeli ve çevresinden örnekler</h3>
  <div style="overflow-x:auto"><table>
    <tr><th>Ortam</th><th>Omurgasızlar</th><th>Omurgalılar</th></tr>
    <tr><td><b>İzmit Körfezi ve Marmara</b></td><td>Ay denizanası (sölenter); Akdeniz midyesi (<em>Mytilus galloprovincialis</em>) ve mürekkep balığı (yumuşakça); yengeç ve karides (eklem bacaklı); kayalık kıyılarda deniz yıldızı ve deniz kestanesi (derisi dikenli)</td><td>Hamsi, istavrit, lüfer, palamut (balık); martı, karabatak (kuş); yunus (memeli)</td></tr>
    <tr><td><b>Sapanca Gölü, dereler ve sulak alanlar</b></td><td>Sülük (halkalı solucan); tatlı su salyangozları (yumuşakça); yusufçuk larvaları ve su böcekleri (eklem bacaklı)</td><td>Sazan (balık); ova kurbağası (iki yaşamlı); çayır yılanı (sürüngen); sakarmeke, bahri (kuş)</td></tr>
    <tr><td><b>Kartepe ormanları ve çayırlar</b></td><td>Toprak solucanı (halkalı); salyangoz ve sümüklü böcek (yumuşakça); bal arısı, kelebekler, kene, örümcekler (eklem bacaklı)</td><td>Kara kaplumbağası, kertenkele (sürüngen); ağaçkakan (kuş); yaban domuzu, kızıl tilki, kirpi, yarasa (memeli)</td></tr>
  </table></div>
  <p style="font-size:14px;color:var(--ink2)">Tablo örnek amaçlıdır; görülen türler mevsime, yıla ve yere göre değişir. Lüfer ve palamut göç ederek geçer; kuşların bir bölümü yalnız kışın ya da göç döneminde görülür.</p>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · İzmit Körfezi'nde denizanası yazı</h3>
    <p><b>Durum:</b> Yaz sonunda Körfez kıyısında yüzenler suda çok sayıda saydam, şemsiye biçimli canlı görüyor. Kıyıya vurmuş bir tanesi tartılınca 200 g geliyor; birkaç saat güneşte kalınca geriye ince, buruşuk bir zar kalıyor. Yüzücülerden birinin bacağında hafif bir yanma ve kızarıklık oluşuyor.</p>
    <p><b>Kavramla bağ:</b> Bu canlılar ay denizanasıdır: medüz evresindeki bir <b>sölenter</b>. Radyal simetrilidir, iki hücre tabakalıdır, dokunaçlarındaki <b>yakıcı hücrelerle</b> küçük planktonları felç edip tek açıklıklı sindirim boşluğuna alır.</p>
    <p><b>Analiz:</b> Denizanası vücudunun yaklaşık %95'i sudur: 200 g'lık bir denizanasında 200 × 0,95 = 190 g su, yalnız 10 g kadar başka madde vardır. Güneşte kalınca geriye kalan zarın bu kadar ince olmasının nedeni budur. Az enerjiyle yaşayan, hızlı çoğalan bu canlıların, besin tuzlarıyla zenginleşen ve ısınan kıyı sularında plankton bolluğundan yararlanarak çoğaldığı düşünülür. Ay denizanasının yakıcı hücreleri insan derisinde genellikle yalnız hafif yanma yapar. Temas eden bölge ovuşturulmaz (ovmak patlamamış yakıcı hücreleri tetikler), deniz suyuyla durulanır, yapışan dokunaç parçaları eldivenle ya da bir kartın kenarıyla uzaklaştırılır. Nefes darlığı, yaygın kızarıklık ya da şiddetli ağrı olursa 112 aranır.</p>
    <p><b>Sonuç:</b> Denizanası ne balıktır ne de "ana": omurgasız bir sölenterdir. Kıyıdaki sayılarının artıp azalması Körfez suyunun durumu hakkında da ipucu verir.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Balıkçı tezgâhında sınıflandırma</h3>
    <p><b>Durum:</b> İzmit'te bir balıkçı tezgâhında hamsi, istavrit, midye, kalamar, mürekkep balığı ve karides satılıyor. Tezgâhtaki tabelada hepsi "deniz ürünleri" başlığı altında. Bir öğrenci hangilerinin gerçekten balık olduğunu bulmak istiyor.</p>
    <p><b>Kavramla bağ:</b> "Deniz ürünü" bir sınıflandırma birimi değil, bir pazar adıdır. Balık olmak için omurga, solungaç ve yüzgeç gerekir.</p>
    <p><b>Analiz:</b> Hamsi ve istavritin omurgası, solungaç kapağı ve yüzgeçleri vardır: <b>kemikli balık</b> (omurgalı). Midyenin iki parçalı kireç kabuğu var, suyu solungaçlarıyla süzerek beslenir: <b>çift kabuklu yumuşakça</b>. Kalamar ve mürekkep balığının kolları ve vantuzları var, omurgaları yok: <b>kafadan bacaklı yumuşakça</b>; mürekkep balığının içindeki yassı beyaz "kemik" bir kabuk kalıntısıdır. Karidesin kitin dış iskeleti, eklemli bacakları ve iki çift anteni var: <b>kabuklu eklem bacaklı</b>. Yani tezgâhta üç ayrı şube var. Midye süzerek beslendiği için kirli sudaki mikropları ve zararlı maddeleri vücudunda biriktirebilir; bu yüzden liman ve Körfez kıyısındaki kayalardan midye toplayıp yemek sağlık açısından risklidir; denetimli ürün tercih edilir.</p>
    <p><b>Sonuç:</b> Tezgâhtaki altı üründen yalnız ikisi balıktır. Bir hayvanın adı ve satıldığı yer, sınıfı hakkında bilgi vermez.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Kartepe'de bisiklet turu ve kene</h3>
    <p><b>Durum:</b> Kartepe'nin orman yollarında bisiklet süren biri, mola verdiği uzun otlu bir çayırdan geçtikten sonra eve dönüyor. Akşam dizinin arkasında deriye gömülmüş, mercimek büyüklüğünde koyu renkli bir hayvan fark ediyor. Büyüteçle bakınca dört çift bacak görüyor, anten göremiyor.</p>
    <p><b>Kavramla bağ:</b> Bu bir <b>kenedir</b>: eklem bacaklıdır ama böcek değil, örümcek ve akreple aynı gruptaki bir <b>örümceğimsidir</b>. Böceklerde 3 çift (6), örümceğimsilerde 4 çift (8) bacak bulunur; örümceğimsilerde anten yoktur ve vücut bölümleri kaynaşmış görünür.</p>
    <p><b>Analiz:</b> Keneler otların ucunda bekleyip yanından geçen hayvana ya da insana tutunur, deriye ağız parçalarını gömerek günlerce kan emebilir. Bazı keneler bakteri ve başka mikroplar taşıyarak hastalık bulaştırabilir. Kene ezilmez, yakılmaz, üzerine kolonya, yağ ya da deterjan dökülmez: bu işlemler kenenin vücut sıvısının deriye geçme riskini artırabilir. En güvenlisi en yakın sağlık kuruluşunda çıkarılmasıdır; kişi kendisi çıkaracaksa eldivenle ve ince uçlu bir pensle deriye en yakın yerden tutup çevirmeden, yavaşça ve düz çekerek çıkarır, bölgeyi temizler. Sonraki günlerde ateş, halsizlik, kas ağrısı ya da kızarıklık olursa hekime başvurulur ve kene teması söylenir. Korunmak için açık renkli, uzun kollu giysi giyilir, pantolon paçası çorabın içine alınır, dönüşte bütün vücut (özellikle diz arkası, koltuk altı, saç dibi) kontrol edilir.</p>
    <p><b>Sonuç:</b> Bacak sayısı, bir eklem bacaklının hangi gruba ait olduğunu bulmanın en hızlı yoludur: 8 bacaklı kene böcek değildir. Doğa sporundan sonra vücut kontrolü kalıcı bir alışkanlık olmalıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Deprem ve arama-kurtarma: memeli burnu, memeli sıcaklığı</h3>
    <p><b>Durum:</b> 1999 Marmara (Gölcük) depreminde ve 2023 Kahramanmaraş depremlerinde arama-kurtarma ekipleri enkaz altındaki insanları bulmak için eğitimli köpekler ve termal kameralar kullandı. Bugün bazı telefonlara takılabilen küçük termal kameralar da var.</p>
    <p><b>Kavramla bağ:</b> İki memeli özelliği iş başında: köpeğin çok gelişmiş <b>koku duyusu</b> ve insanın <b>sabit vücut sıcaklığı</b>.</p>
    <p><b>Analiz:</b> Bir köpeğin burnunda yaklaşık 3 × 10⁸, insanın burnunda yaklaşık 6 × 10⁶ koku algılayıcı hücre bulunur: (3 × 10⁸) / (6 × 10⁶) = 0,5 × 10² = 50 kat. Köpek, enkaz boşluklarından sızan çok az miktardaki insan kokusunu bu sayede algılayabilir. Termal kamera ise cisimlerin yaydığı kızılötesi ışınımı görüntüler: endoterm bir insanın vücut yüzeyi çevresindeki soğuk betondan daha sıcak olduğu için görüntüde parlak bir leke olarak seçilir. Aynı nedenle soğuk bir kış gecesinde enkaz altındaki kişi sürekli ısı kaybeder; vücut sıcaklığını korumak için enerji harcar ve zamanla tehlikeli biçimde üşüyebilir (hipotermi). Kurtarılan kişilerin hemen battaniyeye sarılmasının nedeni budur.</p>
    <p><b>Sonuç:</b> Sabit vücut sıcaklığı memeliye soğukta da etkin kalma gücü verir ama sürekli ısı üretmeyi gerektirir; aramada ise bu sıcaklık bir "işaret" olur. Kocaeli gibi deprem bölgelerinde arama köpekleri ve termal kameralar kurtarmanın temel araçlarıdır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Bu canlı hangi şube?</h3>
    <div class="hint">Her kartta Kocaeli kıyısından, ormanından ya da evden bir canlının tanımı var. Yedi seçenekten birini seç: altı omurgasız şubesi (solucanlar tek düğmede) ve omurgalılar. Geri bildirim, karar veren özelliği gösterir. 12 kart; birkaçının adı seni yanıltmak için orada.</div>
    <div id="hsgame"></div>
    <div class="ctrl"><button id="hsReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir hayvanın şubesini adı, yaşadığı yer ya da görünüşü değil, ayırt edici yapıları belirler: dokusuz gözenekli vücut (sünger), yakıcı hücre ve radyal simetri (sölenter), kitin dış iskelet ve eklemli üyeler (eklem bacaklı), manto ve kabuk (yumuşakça), kireç plakalı iç iskelet ve tüp ayaklar (derisi dikenli), omurga (omurgalı). Denizanası, mürekkep balığı ve deniz yıldızı adlarındaki "balık" çağrışımına rağmen omurgasızdır; denizatı ise tuhaf görünüşüne rağmen bir balıktır.</div>
  <div class="sim">
    <h3>Omurgalı sınıf anahtarı</h3>
    <div class="hint">Kartta bir omurgalının tanımı var. Ağaçtaki soruları sırayla cevapla: tüy var mı, kıl ve süt bezi var mı, ergin hâlde solungaçla mı soluyor, derisi çıplak ve nemli mi? Yanlış cevapta doğru yol gösterilir ve ağaçta ilerlemeye devam edersin. Hatasız sınıflandırdığın her hayvan 1 puan. 12 hayvan; aralarında memelilerin ve kuşların istisnaları var.</div>
    <div id="okCard"></div>
    <div class="svgwrap"><svg id="okSvg" viewBox="0 0 420 260" role="img" aria-label="Omurgalı sınıf anahtarı" style="max-width:640px;margin:auto"></svg></div>
    <div class="ctrl"><button id="okReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir ikili anahtarın, her sınıfa özgü bir özelliği sırayla sorarak çalıştığını: tüy yalnız kuşlarda, kıl ve süt bezi yalnız memelilerde, ergin hâlde solungaç yalnız balıklarda, çıplak ve nemli deri yalnız iki yaşamlılarda bulunur. Penguen, yarasa, yunus ve ornitorenk kartları "uçan, yüzen, yumurtlayan" gibi görünüşe dayalı ölçütlerin neden kullanılmadığını gösterir. Kurbağanın iribaşı solungaçlıdır ama soru ergini sorar; bu yüzden kurbağa balıklar kolundan ayrılır.</div>
  <div class="sim">
    <h3>Hayvan efsaneleri: doğru mu, yanlış mı?</h3>
    <div class="hint">10 iddia; her biri için karar ver. Bazıları sınav çeldiricisi, bazıları gündelik yanılgı.</div>
    <div id="hegame"></div>
    <div class="ctrl"><button id="heReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Hayvanlarla ilgili yanılgıların çoğunun iki kaynaktan geldiğini: gündelik adlar ("soğukkanlı", "mürekkep balığı", "sümüklü böcek") ve tek özelliğe dayalı genellemeler ("uçan kuştur", "yumurtlayan memeli değildir", "kış uykusu soğukkanlılara özgüdür"). Bilimsel sınıflandırma ise bir grubun bütün üyelerinde ortak olan yapılara bakar.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Vücut planı gezgininde "Sindirim yolu" kutusu açıkken sekiz şubeyi tek tek seç. Hangi şubelerde besin ve artık aynı delikten geçiyor? &nbsp; 2) Vücut sıcaklığı simülasyonunda ortamı 10 °C'ye ayarla, güneşi aç ve kapat. Kertenkelenin vücut sıcaklığı ve enerji ihtiyacı nasıl değişiyor; farenin enerji ihtiyacı neden değişmiyor? &nbsp; 3) Omurgalı tablosunda kalp odacık sayısı ile vücut sıcaklığı satırlarını karşılaştır. 4 odacıklı kalp ile sabit vücut sıcaklığı arasında nasıl bir ilişki görüyorsun; timsah bu ilişkiye nasıl bir sınır koyuyor?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Bir bahçede bulunan canlının vücudu üç bölümden (baş, göğüs, karın) oluşuyor; göğsünde üç çift eklemli bacak ve iki çift kanat, başında bir çift anten var. Vücudu sert bir kitin örtüyle kaplı. Şubesi ve sınıfı nedir? Bu canlı büyürken neden deri değiştirmek zorundadır?</h3>
    <ol class="steps"><li>Kitin dış iskelet ve eklemli üyeler → <b>eklem bacaklılar</b> şubesi. Üç vücut bölümü, 3 çift bacak, 1 çift anten → <b>böcekler</b> sınıfı.<div class="why">Önce şubeyi belirleyen ortak özelliğe (dış iskelet ve eklemli üye), sonra sınıfı ayıran özelliklere (bölüm, bacak ve anten sayısı) bakılır. 4 çift bacak ve antensizlik örümceğimsi, 2 çift anten kabuklu olurdu.</div></li><li>Kitin dış iskelet sert ve cansızdır; hayvanla birlikte büyümez. Büyüyebilmek için eski iskelet atılır, altındaki yumuşak yeni iskelet sertleşmeden önce vücut büyür.<div class="why">Omurgalılarda iç iskelet canlı dokudur ve hayvanla birlikte büyür; bu yüzden omurgalılar deri değiştirmez (yılanın deri değiştirmesi ise derinin dış katmanının yenilenmesidir, iskeletle ilgisi yoktur).</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Marmara kıyısında kayalara tutunan beş kollu, sert ve dikenli derili bir canlının alt yüzünde yüzlerce küçük tüp ayak var. Halk arasında "yıldız balığı" da deniliyor. Şubesi nedir? "Balık" adı neden yanlıştır?</h3>
    <ol class="steps"><li>Beşli radyal simetri, dikenli deri, tüp ayaklar → <b>derisi dikenliler</b> (deniz yıldızı).<div class="why">Tüp ayaklar su damarları sistemine bağlıdır ve yalnız derisi dikenlilerde bulunur: tek başına karar verdirici bir özelliktir.</div></li><li>Balık bir omurgalı sınıfıdır: omurga, solungaç ve yüzgeç gerekir. Deniz yıldızının omurgası yoktur; iskeleti deri altındaki kireç plakalardır. Yani bir <b>omurgasızdır</b>, balık olamaz.<div class="why">Adlandırma gündelik dilin tercihidir; sınıflandırma ise yapılara göre yapılır (H2'deki bilimsel adlandırma ile gündelik ad ayrımı gibi).</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir ova kurbağası bir üreme döneminde 3000 yumurta bırakıyor; yumurtaların %80'i döllenip iribaşa dönüşüyor, iribaşların ise yalnız %1'i ergin kurbağa olabiliyor. Bir kuş çifti 5 yumurta bırakıyor ve yavruların %60'ı uçacak hâle gelebiliyor. (Sayılar örnek amaçlıdır.) (a) Kaç kurbağa ve kaç kuş yavrusu erginliğe ulaşır? (b) Bırakılan yumurtaların yüzde kaçı ergin olur? (c) Farkı döllenme ve yumurta yapısıyla açıkla.</h3>
    <ol class="steps"><li>(a) Kurbağa: 3000 × 0,80 = 2400 iribaş; 2400 × 0,01 = <b>24 ergin</b>. Kuş: 5 × 0,60 = <b>3 yavru</b>.<div class="why">Yüzdeleri sırayla uygula: önce döllenen yumurta, sonra hayatta kalan iribaş. Ardışık yüzdeler toplanmaz, çarpılır.</div></li><li>(b) Kurbağa: 24 / 3000 = %0,8. Kuş: 3 / 5 = %60.<div class="why">Mutlak sayıda kurbağa (24) kuştan (3) fazla görünür, ama yumurta başına başarı kuşta yaklaşık 75 kat yüksektir. Karşılaştırmada oran kullanmak gerekir (Matematik H1).</div></li><li>(c) Kurbağada döllenme <b>dışta</b> ve suda olur; kabuksuz yumurtalar ve iribaşlar korunmasızdır, çoğu yenir ya da su kuruyunca ölür. Bu kayba karşı çok sayıda yumurta bırakılır. Kuşta döllenme <b>içtedir</b>; kireç kabuklu yumurta embriyoyu korur, yumurta kuluçkaya yatılarak ısıtılır, yavrular beslenir. Az yumurta, çok yatırım.<div class="why">İki strateji de işe yarar: biri "çok ve korumasız", öteki "az ve korunmuş". Sürüngenler kabuklu yumurta sayesinde kuşlara yakın bir yerdedir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Balık, kurbağa ve kuşun kalplerini odacık sayısına göre karşılaştır. Hangisinde oksijenli ve oksijensiz kan kalpte karışır? Bunun hayvanın vücut sıcaklığıyla nasıl bir ilişkisi vardır?</h3>
    <ol class="steps"><li>Balık: <b>2 odacık</b> (1 kulakçık, 1 karıncık); kalpten yalnız oksijensiz kan geçer, solungaçta oksijenlenen kan doğrudan vücuda gider (tek dolaşım). Kurbağa: <b>3 odacık</b> (2 kulakçık, 1 karıncık). Kuş: <b>4 odacık</b> (2 kulakçık, 2 karıncık).<div class="why">Akciğerin ortaya çıkmasıyla kan kalbe iki kez döner (akciğerden ve vücuttan): çift dolaşım. İki ayrı kulakçık bu iki dönüşü karşılar.</div></li><li>Kurbağada akciğerden gelen oksijenli kan ile vücuttan gelen oksijensiz kan tek karıncıkta <b>karışır</b>. Kuşta karıncıklar tam ayrıldığı için kan karışmaz.<div class="why">Sürüngenlerin çoğunda karıncık kısmen bölünmüştür ve karışma azalır; timsahta bölme tamdır.</div></li><li>Karışmayan kan dokulara daha çok oksijen taşır; bu, sürekli ısı üreten hızlı bir metabolizmayı destekler. Kuş ve memeliler (4 odacık) sabit, balık ve kurbağa değişken vücut sıcaklıklıdır.<div class="why">İlişki bir eğilimdir, tek başına kural değildir: timsahın kalbi 4 odacıklıdır ama vücut sıcaklığı değişkendir. Sabit sıcaklık için yalıtım (kıl, tüy) ve yüksek metabolizma da gerekir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Kütleleri 30 g olan bir tarla faresi ve bir kertenkele aynı bahçede yaşıyor. Ilık bir günde farenin günlük enerji harcaması yaklaşık 50 kJ, kertenkeleninki yaklaşık 2 kJ (değerler yaklaşık). Fare tohumla (yaklaşık 15 kJ/g), kertenkele böcekle (yaklaşık 5 kJ/g) besleniyor. (a) Fare kertenkeleden kaç kat enerji harcar? (b) 30 günde her biri kaç gram besin yemelidir? (c) Bu fark hangi ortamlarda kimin işine yarar?</h3>
    <ol class="steps"><li>(a) 50 / 2 = <b>25 kat</b>.<div class="why">Fare endotermdir: vücut sıcaklığını yaklaşık 37 °C'de tutmak için enerjisinin büyük kısmını ısı üretmeye harcar. Kertenkele ısıyı güneşten alır.</div></li><li>(b) Fare: 50 × 30 = 1500 kJ; 1500 / 15 = <b>100 g tohum</b>. Kertenkele: 2 × 30 = 60 kJ; 60 / 5 = <b>12 g böcek</b>.<div class="why">Önce toplam enerji, sonra besinin birim kütlesindeki enerjiyle bölme: birimler kJ / (kJ/g) = g. Fare bir ayda kendi kütlesinin 3 katından fazla (100 / 30 ≈ 3,3) besin yer.</div></li><li>(c) Besinin az olduğu ama güneşin bol olduğu kurak ortamlarda ektoterm avantajlıdır: az besinle yaşar, uzun süre aç kalabilir. Soğuk ortamlarda, gecede ve kışın ise endoterm avantajlıdır: ortam soğusa da etkin kalır, avlanır, kaçar. Bedeli sürekli besin bulmaktır.<div class="why">Simülasyondaki model de aynı sonucu verir: soğukta fark büyür (güneşsiz 10 °C'de 50 kattan fazla), çünkü fare daha çok ısı üretmek zorundadır, kertenkele ise yavaşlar. "Hangisi daha gelişmiş?" sorusu yerine "hangi ortamda hangisi avantajlı?" sorusu bilimsel sorudur.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Yunus ve köpekbalığı ikisi de iğ biçimli gövdeli, yüzgeçli, denizde yaşayan avcılardır. Bir öğrenci "ikisi de balıktır" diyor. Her birinin sınıfını en az üç kanıtla belirle ve benzerliklerinin nedenini açıkla.</h3>
    <ol class="steps"><li><b>Köpekbalığı:</b> solungaçla solur, kıkırdak iç iskeleti vardır, vücut sıcaklığı değişkendir → <b>balıklar</b> sınıfı (kıkırdaklı balık). Bazı türlerinin yavru doğurması onu memeli yapmaz.<div class="why">Balığın ayırt edici yapıları solungaç ve yüzgeçtir; doğurma ya da yumurtlama sınıfı belirlemez.</div></li><li><b>Yunus:</b> akciğerle solur ve nefes almak için yüzeye çıkar, yavrusunu doğurup sütle besler, vücut sıcaklığı sabittir, yeni doğan yavrusunda kıl bulunur, kuyruk yüzgeci yatay çırpar → <b>memeliler</b> sınıfı.<div class="why">Süt bezi ve kıl memeliye özgüdür; yunusun kıllarının çoğunu kaybetmiş olması bir istisna değil, su yaşamına uyumdur.</div></li><li>İğ biçimli gövde ve yüzgeçler, suda hızlı yüzmeye yarayan <b>aynı göreve</b> sahiptir ama farklı soylardan bağımsız olarak gelişmiştir: <b>analog</b> benzerlik. Yunusun ön yüzgecinin içindeki kemikler ise insan koluyla homologdur.<div class="why">H2'deki ayrım: sınıflandırmada akrabalığı homolog yapılar gösterir. Aynı ortam, farklı soylarda benzer biçimler doğurabilir; bu benzerlik akrabalığın kanıtı değildir.</div></li></ol></div>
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
    <div class="card"><b>Hayvanlar ve basit omurgasızlar</b>Çok hücreli, ökaryot, heterotrof; duvarsız hücre, glikojen; süngerler dışında sinir ve kas. Türlerin ≈ %95'i omurgasız. Sünger: dokusuz, gözenekli, süzerek beslenir. Sölenter: radyal, yakıcı hücre, tek açıklıklı sindirim boşluğu; polip ve medüz. Solucanlar: yassı (tek açıklık), yuvarlak (ağız + anüs), halkalı (segment, kapalı dolaşım).</div>
    <div class="card"><b>Yumuşakça, eklem bacaklı, derisi dikenli</b>Yumuşakça: manto, çoğunda kireç kabuk, kaslı ayak (salyangoz, midye, ahtapot, mürekkep balığı). Eklem bacaklı: kitin dış iskelet, eklemli üye, deri değiştirme; böcek 3 bölüm-3 çift bacak-1 çift anten, örümceğimsi 4 çift bacak-antensiz (kene), kabuklu 2 çift anten. Derisi dikenli: erginde beşli radyal, kireç plakalı iç iskelet, tüp ayak; omurgalılara yakın akraba.</div>
    <div class="card"><b>Omurgalı sınıfları</b>Balık: pul, solungaç, 2 odacık. İki yaşamlı: nemli çıplak deri, iribaşta solungaç-erginde akciğer ve deri, 3 odacık, başkalaşım. Sürüngen: kuru pul, akciğer, 3 odacık (timsah 4), kabuklu yumurta. Kuş: tüy, gaga, hava kesesi, 4 odacık. Memeli: kıl, süt bezi, diyafram, 4 odacık, çoğu plasentalı.</div>
    <div class="card"><b>Vücut sıcaklığı, üreme, istisnalar</b>Değişken (ektoterm): balık, iki yaşamlı, sürüngen; davranışla düzenler, az enerji. Sabit (endoterm): kuş, memeli; ısıyı kendisi üretir, çok enerji. Kurbağa: dış döllenme, kabuksuz yumurta suda. Sürüngen: iç döllenme, zarlı kabuklu yumurta karada. Ornitorenk yumurtlar ama memelidir; yarasa memeli, yunus memeli, penguen kuş, denizatı balık.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Adına bakarak sınıflandırmak: denizanası, mürekkep balığı, deniz yıldızı balık değil omurgasızdır; sümüklü böcek bir yumuşakçadır; denizatı ise bir balıktır.</li>
    <li>"Örümcek ve kene böcektir": böcekte 3 çift bacak ve 1 çift anten, örümceğimsilerde 4 çift bacak vardır ve anten yoktur. İkisi de eklem bacaklıdır ama farklı sınıflardadır.</li>
    <li>"Soğukkanlının kanı soğuktur", "kış uykusu yalnız soğukkanlılarda olur": ektotermin vücut sıcaklığı güneşte 30-35 °C'ye çıkabilir; kirpi ve yarasa gibi endotermler de kış uykusuna yatar.</li>
    <li>Kurbağa ile sürüngenin üremesini karıştırmak: kurbağada döllenme dışta, yumurta kabuksuz ve suda, gelişme başkalaşımlı; sürüngende döllenme içte, yumurta zarlı ve kabuklu, karada, gelişme doğrudan.</li>
    <li>Memeliyi "doğurmak", kuşu "uçmak", balığı "suda yaşamak" ile tanımlamak: ornitorenk yumurtlar ama memelidir; yarasa uçar ama memelidir; penguen uçamaz ama kuştur; yunus suda yaşar ama memelidir. Belirleyici olan kıl ve süt bezi, tüy, solungaç ve yüzgeçtir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Üç üst âlemin ve ökaryot âlemlerinin hepsini tamamladık: bakteriler, arkeler, protistler, mantarlar, bitkiler ve hayvanlar. <b>Hafta 7 · Virüsler ve biyoçeşitlilik kavramı</b>'nda önce bu sistemin hiçbir âlemine yerleştirilemeyen yapıları soracağız: hücresi olmayan, yalnız başka bir hücrenin içinde çoğalabilen virüsler canlı mıdır? Ardından bu hafta Körfez'den Kartepe'ye saydığımız tür zenginliğine bilimsel bir ad vereceğiz: biyoçeşitlilik. Bu haftanın Kocaeli tablosunu sakla; gelecek hafta onu yeniden kullanacağız.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

assert math.isclose(60/0.8,75)                   # çözümlü orta: kuşta yumurta başına başarı ≈ 75 kat

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Mantarlar ve hayvanlar heterotroftur ve karbonhidratı glikojen olarak depolar. Bu iki âlemi birbirinden ayıran özellik hangisidir?',"o":['Mantar hücresinde kitin duvar vardır ve besin dışarıda sindirilip emilir; hayvan hücresi duvarsızdır','Hayvanlar ototroftur ve besinini fotosentezle üretir; mantarlar ise hazır besin alır','Mantar hücreleri prokaryottur; hayvan hücrelerinde ise zarla çevrili çekirdek bulunur','Hayvanlar karbonhidratı nişasta, mantarlar ise glikojen olarak depolar'],"a":0,"e":'Mantar duvarı kitindir ve mantarlar enzim salgılayıp besini dışarıda sindirerek emer (H5). Hayvan hücresinin duvarı yoktur; hayvanların çoğu besini yutup vücudunun içinde sindirir. İki âlem de heterotrof ve ökaryottur, ikisi de glikojen depolar.'},
 {"s":'<span class="tag">2 hafta önce</span> Amip ve paramesyum hayvanlar gibi heterotroftur ve hareket eder. Yine de hayvanlar âlemine değil, protistlere konulmalarının temel nedeni hangisidir?',"o":['Tek hücreli olmaları; hayvanların hepsi çok hücrelidir','Prokaryot olmaları; hayvanların hepsi ökaryottur','Fotosentez yapmaları; hayvanlar ise heterotroftur','Hücre duvarlarının kitinden yapılmış olması'],"a":0,"e":'Protist: ökaryot ama hayvan, bitki ya da mantar olmayan canlı (H4). Amip ve paramesyum tek hücreli ökaryotlardır; fotosentez yapmazlar ve kitin duvarları yoktur. Hayvanlar ise çok hücrelidir. Bağlantı: sıtma etkenini (bir protist) insana taşıyan sivrisinek bir eklem bacaklıdır.'},
 {"s":'<span class="tag">4 hafta önce</span> Yarasanın kanadı ile insanın kolu aynı kemik dizilişini taşır. Yarasa kanadı ile kelebek kanadı ise ikisi de uçmaya yarar ama yapı ve köken bakımından farklıdır. Hangi eşleştirme doğrudur?',"o":['Yarasa kanadı–insan kolu homolog; yarasa kanadı–kelebek kanadı analog','Yarasa kanadı–insan kolu analog; yarasa kanadı–kelebek kanadı homolog','İki çift de homologdur; çünkü her iki çiftte de yapılar aynı görevi yapar','İki çift de analogdur; çünkü kanat ile kol farklı görevler yapar'],"a":0,"e":'Homolog yapıların kökeni (temel yapısı) ortaktır, görevleri farklı olabilir; analog yapıların görevi aynı, kökeni farklıdır (H2). Sınıflandırmada akrabalığı homolog yapılar gösterir: yarasa bu yüzden kuşlara değil memelilere konur.'}]

QUIZ_L=[
 {"s":'Süngerler için hangisi doğrudur?',"o":['Gerçek doku ve organları yoktur; gözeneklerden aldıkları suyu süzerek beslenirler','Radyal simetrilidirler ve dokunaçlarındaki yakıcı hücrelerle avlarını felç ederler','Vücutları birbirine benzeyen halkalara bölünmüştür ve kapalı dolaşımları vardır','Su damarları sistemine bağlı tüp ayaklarıyla deniz tabanında yavaşça ilerlerler'],"a":0,"e":'Süngerler en basit yapılı hayvanlardır: gerçek doku ve organları yoktur; yakalık hücreleri gözeneklerden giren sudaki besinleri yakalar. Yakıcı hücreli dokunaçlar sölenterlere, halkalı vücut ve kapalı dolaşım halkalı solucanlara, tüp ayaklar derisi dikenlilere aittir.'},
 {"s":'Aşağıdakilerden hangisi bütün eklem bacaklılarda ortak olan bir özelliktir?',"o":['Kitinden bir dış iskelet ve eklemli üyeler taşımaları','Üç çift bacak ve bir çift anten taşımaları','Solungaçla solumaları ve yalnızca suda yaşamaları','Deri altında kireç plakalardan oluşan bir iç iskelet taşımaları'],"a":0,"e":'Şubenin ortak özellikleri kitin dış iskelet ve eklemli üyelerdir. Üç çift bacak ve bir çift anten yalnız böceklere özgüdür (örümceğimsilerde 4 çift bacak, kabuklularda 2 çift anten). Solungaç çoğu kabukluda vardır; böcekler trakeyle solur. Kireç plakalı iç iskelet derisi dikenlilere aittir.'},
 {"s":'Hangisi memelileri diğer bütün omurgalılardan ayıran özelliktir?',"o":['Süt bezleri taşımaları ve vücutlarının kılla örtülü olması','Bütün türlerinin yavru doğurması, hiçbirinin yumurtlamaması','Sabit vücut sıcaklığına sahip olan tek omurgalı grubu olmaları','Akciğerle solunum yapan tek omurgalı grubu olmaları'],"a":0,"e":'Kıl ve süt bezleri yalnız memelilerde bulunur. Ornitorenk ve ekidna yumurtlar; kuşlar da sabit vücut sıcaklıklıdır; iki yaşamlı erginleri, sürüngenler ve kuşlar da akciğerle solur.'},
 {"s":'Hangi seçenekteki omurgalı gruplarının hepsi değişken vücut sıcaklıklıdır (ektoterm)?',"o":['Balıklar, iki yaşamlılar ve sürüngenler','Kuşlar, memeliler ve sürüngenler','Balıklar, sürüngenler ve kuşlar','Memeliler, iki yaşamlılar ve kemikli balıklar'],"a":0,"e":'Balıklar, iki yaşamlılar ve sürüngenler ısıyı çoğunlukla dışarıdan alır; vücut sıcaklıkları ortamla değişir. Kuşlar ve memeliler sabit vücut sıcaklıklıdır (endoterm).'},
 {"tag":'bağlam',"s":'Ağustos sonunda İzmit Körfezi kıyısında suda süzülen yüzlerce saydam, şemsiye biçimli hayvan görülüyor. Şemsiyenin kenarında ince dokunaçlar var; ağız şemsiyenin alt ortasında ve sindirim boşluğunun tek açıklığı bu ağız. Bu hayvanlar hangi şubededir ve hangi özellik bu şubeye aittir?',"o":['Sölenterler; dokunaçlarında yakıcı hücreler bulunur ve radyal simetrilidirler','Balıklar; omurgaları olmadığı için yüzgeç yerine şemsiyeyle yüzerler','Süngerler; doku taşımayan gözenekli vücutlarıyla sudaki besinleri süzerek beslenirler','Yumuşakçalar; kabuğunu kaybetmiş, kafadan bacaklı salyangozlardır'],"a":0,"e":'Bunlar ay denizanasıdır: medüz evresindeki bir sölenter. Radyal simetri, yakıcı hücreli dokunaçlar ve tek açıklıklı sindirim boşluğu sölenterlere özgüdür. Omurgası olmayan bir hayvan balık olamaz; süngerlerin dokunaç ve ağzı yoktur; kafadan bacaklılar salyangoz değildir ve tam sindirim kanalları vardır.'},
 {"s":'Kurbağaların ve sürüngenlerin üremesiyle ilgili hangisi doğrudur?',"o":['Kurbağada döllenme çoğunlukla dışta ve suda, sürüngende içte olur; sürüngen yumurtası kabukludur','Kurbağada döllenme içte, sürüngende dışta olur; ikisinin de yumurtası kabuksuzdur ve suya bırakılır','İkisi de yumurtalarını suya bırakır; aralarındaki fark yalnızca yavruların solunum organındadır','Sürüngen yavruları da kurbağalar gibi başkalaşım geçirir ve larvaları suda solungaçla yaşar'],"a":0,"e":'Kurbağalarda döllenme suda ve dıştadır, yumurta kabuksuz ve jelatinlidir, gelişme başkalaşımlıdır. Sürüngenlerde döllenme içtedir; zarlı ve kabuklu yumurta karaya bırakılır; yavru başkalaşım geçirmeden erginin küçüğü olarak çıkar.'},
 {"tag":'bağlam',"s":'Kartepe\'de orman yolunda bisiklet süren biri eve dönünce dizinin arkasında deriye gömülmüş, kan emmiş, mercimek büyüklüğünde bir hayvan buluyor. Büyüteçle bakınca dört çift bacak görülüyor; anten yok, vücut bölümleri kaynaşmış görünüyor. Bu hayvanın sınıflandırılması hangisidir?',"o":['Eklem bacaklı; örümcek ve akreple aynı gruptaki bir örümceğimsi','Eklem bacaklı; üç çift bacaklı ve bir çift antenli bir böcek','Halkalı solucan; sülük gibi kan emen ve vücudu halkalara bölünmüş bir solucan','Yumuşakça; kabuğunu kaybetmiş, deriye yapışarak beslenen küçük bir salyangoz'],"a":0,"e":'Bu bir kenedir: 4 çift bacak ve anten yokluğu örümceğimsilerin özelliğidir. Böceklerde 3 çift bacak ve 1 çift anten bulunur. Sülük de kan emer ama bacaksızdır; yumuşakçaların eklemli bacakları yoktur. Kene ezilmeden, tercihen sağlık kuruluşunda çıkarılmalıdır.'},
 {"s":'Hangi hayvan–solunum yapısı eşleştirmesi doğrudur?',"o":['Kurbağa: larvada solungaç, erginde akciğer ve deri','Yunus: suda yaşadığı için ergin hâlde de solungaç','Çekirge: memelilerdeki gibi diyaframlı akciğerler','Toprak solucanı: böceklerdeki gibi trake borucukları'],"a":0,"e":'İribaş solungaçla, ergin kurbağa akciğer ve nemli derisiyle solur. Yunus bir memelidir ve akciğerle solur, nefes için yüzeye çıkar. Çekirge (böcek) trakeyle, toprak solucanı nemli derisiyle solur; diyafram yalnız memelilerde bulunur.'},
 {"tag":'bağlam',"s":'Ocak ayında bir sabah hava sıcaklığı 5 °C. Bahçe duvarının dibinde kıpırtısız duran bir kertenkele ile aynı bahçede dolaşan bir sokak kedisi gözleniyor. Hangi açıklama doğrudur?',"o":['Kertenkele ortamla birlikte soğumuştur; kedi sıcaklığını korumak için daha çok enerji harcar','Kertenkelenin kanı her zaman soğuk olduğundan güneşlense bile vücut sıcaklığı hiç yükselmez','Kedi sabit sıcaklıklı olduğu için soğukta hiç ek enerji harcamadan vücut sıcaklığını korur','İkisinin de vücut sıcaklığı 5 °C\'dir; kedinin daha hareketli olması yalnızca kıllarından kaynaklanır'],"a":0,"e":'Kertenkele ektotermdir: vücut sıcaklığı ortamla düşer, metabolizması yavaşlar ve hareketsiz kalır; güneşlenirse ısınabilir. Kedi endotermdir: vücut sıcaklığı yaklaşık 37-39 °C\'de kalır; soğukta daha çok ısı kaybettiği için daha çok enerji harcar. Kıllar ısıyı tutar ama ısı üretmez.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Kütleleri 20 g olan bir fare ve bir kertenkelenin dinlenirken oksijen tüketimi üç farklı ortam sıcaklığında ölçülüyor (birim: mL O₂ / g · saat; değerler yaklaşık).<br>10 °C: fare 6,0 · kertenkele 0,05<br>20 °C: fare 4,0 · kertenkele 0,12<br>30 °C: fare 2,5 · kertenkele 0,25<br>Bu verilerle en iyi desteklenen yargı hangisidir?',"o":['Ortam soğudukça farenin oksijen tüketimi artar, kertenkeleninki azalır; 30 °C\'de fare yaklaşık 10 kat fazla tüketir','İki hayvanda da ortam ısındıkça oksijen tüketimi artar; ikisinin arasındaki fark yalnızca artışın hızındadır','Fare soğukta enerji tasarrufu yapmak için oksijen tüketimini azaltır; bu yüzden soğukta kertenkeleye yaklaşır','10 °C\'de kertenkele vücudunu ısıtmak için fareden daha çok oksijen tüketir; bu yüzden hareketsiz kalır'],"a":0,"e":'Fare (endoterm) soğukta vücut sıcaklığını korumak için daha çok ısı üretir: tüketimi 2,5 → 4,0 → 6,0 artar. Kertenkele (ektoterm) soğukta yavaşlar: 0,25 → 0,12 → 0,05. 30 °C\'de 2,5 / 0,25 = 10 kat; 10 °C\'de fark 6,0 / 0,05 = 120 kattır.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Avustralya\'da yaşayan ornitorenk ördek gagasını andıran bir ağza ve perdeli ayaklara sahiptir; yumurtlar. Vücudu yoğun kıllıdır, vücut sıcaklığı sabittir; yavrularını meme başı olmayan bezlerden deriye sızan sütle besler.<br>Bu hayvanın sınıflandırılmasıyla ilgili en doğru yargı hangisidir?',"o":['Memelidir; sınıfı kıl ve süt bezleri belirler, yumurtlamak tek başına ayırt edici değildir','Kuştur; gagası olan ve yumurtlayan bütün omurgalılar kuşlar sınıfında yer alır','Sürüngendir; karada yumurtlayan omurgalıların hepsi sürüngenler sınıfındadır','Memeli ile kuş arasında ayrı bir sınıftır; çünkü iki sınıfın özelliklerini eşit oranda taşır'],"a":0,"e":'Kıl ve süt bezi yalnız memelilerde bulunur; ornitorenk memelilerin yumurtlayan küçük bir grubundandır (ekidna ile birlikte). Gaga benzeri ağız analog bir benzerliktir; tüyü olmadığı için kuş olamaz; kuşlar da karada yumurtlar, yani yumurtlamak sürüngene özgü değildir.'},
 {"s":'İki yaşamlılardan farklı olarak sürüngenlerin, üremek için suya dönmeden kurak karada yaşayabilmesini sağlayan en önemli yenilik hangisidir?',"o":['İç döllenme ve embriyoyu kurumaya karşı koruyan zarlı, kabuklu yumurta','Larvalarının suda solungaçla yaşaması ve sonra başkalaşım geçirmesi','Derilerinin nemli ve çıplak olması ve gaz alışverişine katılması','Kalplerinin iki odacıklı olması ve kanın vücutta tek bir dolaşım yolu izlemesi'],"a":0,"e":'İç döllenme spermin suya ihtiyaç duymadan yumurtaya ulaşmasını, zarlı ve kabuklu (amniyotik) yumurta da embriyonun karada kurumadan gelişmesini sağlar. Sucul larva ve nemli deri suya bağımlılığın işaretidir; iki odacıklı kalp balıklara aittir.'},
 {"open":True,"s":'Kurbağa ile kertenkeleyi (a) deri, (b) solunum, (c) döllenme ve yumurta bakımından karşılaştır. Bu farkların sürüngenlere kurak karada nasıl bir üstünlük sağladığını açıkla.',"ans":'(a) Kurbağa derisi çıplak, nemli ve bezlidir, kolay su kaybeder; kertenkele derisi kuru, keratin pullarla kaplıdır, su kaybını önler. (b) Kurbağa larvası (iribaş) solungaçla, ergini akciğer ve deriyle solur, deri solunumu için nemli kalmalıdır; kertenkele yalnız akciğerle solur. (c) Kurbağada döllenme dışta ve suda, yumurta kabuksuz ve jelatinlidir, gelişme başkalaşımlıdır; kertenkelede döllenme içte, yumurta zarlı ve kabukludur, karaya bırakılır, gelişme doğrudandır. Üstünlük: kuru deri su kaybını azaltır, iç döllenme ve kabuklu yumurta üremeyi sudan bağımsız kılar; sürüngen kurak karada yaşayıp çoğalabilir, kurbağa ise nemli ortama ve üremek için suya bağlıdır.',"e":'Üç başlıkta doğru karşılaştırma + kuru deri ile kabuklu yumurtanın (ve iç döllenmenin) sudan bağımsızlığa bağlanması beklenir.'},
 {"open":True,"s":'Yunus, köpekbalığı ve ornitorenk için hangi sınıfta olduklarını en az ikişer kanıtla yaz. Bu üç örnekte görünüşe ya da yaşam ortamına göre sınıflandırma yapmanın neden yanıltıcı olduğunu açıkla.',"ans":'Yunus: memeli; akciğerle solur, yavrusunu doğurup sütle besler, vücut sıcaklığı sabittir, yeni doğan yavrusunda kıl vardır. Köpekbalığı: balık (kıkırdaklı); solungaçla solur, yüzgeçlidir, kıkırdak iskeletlidir, vücut sıcaklığı değişkendir (bazı türlerin doğurması sınıfını değiştirmez). Ornitorenk: memeli; vücudu kıllıdır, yavrusunu sütle besler, vücut sıcaklığı sabittir (yumurtlaması ve gaga benzeri ağzı onu kuş ya da sürüngen yapmaz). Yanıltıcılık: yunus ile köpekbalığının iğ biçimli gövdesi aynı ortama uyumdan gelen analog bir benzerliktir; doğurmak ya da yumurtlamak birden çok sınıfta görülür. Sınıfı o sınıfa özgü ve bütün üyelerinde bulunan özellikler (kıl ve süt bezi, solungaç ve yüzgeç) belirler.',"e":'Üç hayvan için doğru sınıf ve ikişer doğru kanıt + analog benzerlik ya da "doğurma/yumurtlama ayırt edici değildir" gerekçesi beklenir.'}]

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
# H7 (virüsler ve biyoçeşitlilik) içeriği teste ve hatırlatmaya girmesin
for q in QUIZ_L+MINI_L:
    for w in ['virüs','biyoçeşitlilik','endemi','kapsit','antiviral']:
        assert w not in (q['s']+' '.join(q.get('o',[]))+q.get('ans','')+q['e']).lower(), w
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* ortak: ok çizimi */
function arr(svg,x1,y1,x2,y2,col,w){const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy)||1,ux=dx/L,uy=dy/L;
  svg.appendChild(el('line',{x1,y1,x2:x2-ux*6,y2:y2-uy*6,stroke:col,'stroke-width':w||2}));
  svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(x2-10*ux+5*uy)+' '+(y2-10*uy-5*ux)+' L'+(x2-10*ux-5*uy)+' '+(y2-10*uy+5*ux)+' Z',fill:col}));}
function tx(svg,x,y,t,o){const a=Object.assign({x,y,'text-anchor':'middle','font-size':'11',fill:css('--ink2')},o||{});svg.appendChild(el('text',a,t));}
/* --- Omurgasız vücut planı gezgini --- */
const VP=[
 {k:'sun',n:'Süngerler',sym:'Çoğu asimetrik (bazıları radyal)',tis:'Gerçek doku ve organ yok; sinir ve kas yok',gut:'Sindirim boşluğu yok; yakalık hücreleri besini hücre içinde sindirir',cir:'Yok; gözeneklerden giren su akımı taşır',res:'Hücreler sudan difüzyonla',rep:'Tomurcuklanma ve parçalardan yenilenme; eşeyli üremede çoğu erselik',ex:'Doğal banyo süngeri; Marmara kayalıklarındaki deniz süngerleri',fl:'Embriyonik doku tabakası yok; vücut boşluğu yok'},
 {k:'sol',n:'Sölenterler',sym:'Radyal',tis:'İki hücre tabakası, arada jelimsi katman; yakıcı hücreli dokunaçlar',gut:'Tek açıklıklı sindirim boşluğu: ağız aynı zamanda anüs',cir:'Yok; sindirim boşluğu dağıtır',res:'Vücut yüzeyinden difüzyon',rep:'Polip evresinde tomurcuklanma, medüz evresinde eşeyli üreme (birçok türde)',ex:'Ay denizanası (İzmit Körfezi), hidra (tatlı su), mercan, deniz şakayığı',fl:'İki embriyonik tabaka (ektoderm, endoderm); gerçek vücut boşluğu yok'},
 {k:'yas',n:'Yassı solucanlar',sym:'Bilateral (iki yanlı); baş ucu belirgin',tis:'Üç tabaka; yassı, halkasız vücut; basit organlar',gut:'Tek açıklıklı, dallanmış sindirim boşluğu; tenyada sindirim sistemi yok',cir:'Yok; yassı vücut difüzyonu kolaylaştırır',res:'Deriden difüzyon',rep:'Çoğu erselik; planarya parçalarından yenilenebilir',ex:'Planarya (tatlı su), tenya, karaciğer kelebeği (parazit)',fl:'Üç tabaka; vücut boşluğu yok'},
 {k:'yuv',n:'Yuvarlak solucanlar',sym:'Bilateral',tis:'Üç tabaka; silindir, halkasız, iki ucu sivri vücut',gut:'İki açıklıklı tam sindirim kanalı: ağız → bağırsak → anüs',cir:'Yok; vücut boşluğundaki sıvı taşır',res:'Deriden difüzyon',rep:'Çoğu ayrı eşeyli',ex:'Kıl kurdu, bağırsak solucanı, trişin (parazit); topraktaki serbest türler',fl:'Üç tabaka; yalancı vücut boşluğu'},
 {k:'hal',n:'Halkalı solucanlar',sym:'Bilateral',tis:'Üç tabaka; vücut birbirine benzeyen halkalara (segment) bölünmüş',gut:'Tam sindirim kanalı: ağız → anüs',cir:'Kapalı dolaşım: kan damarlar içinde akar',res:'Nemli deriden; denizdeki türlerde solungaç',rep:'Toprak solucanı ve sülük erselik, döllenme çapraz',ex:'Toprak solucanı (bahçe, çayır), sülük (göl ve dereler), deniz kurtları',fl:'Üç tabaka; gerçek vücut boşluğu'},
 {k:'yum',n:'Yumuşakçalar',sym:'Bilateral (salyangozda kabuk burgulu)',tis:'Üç tabaka; yumuşak, halkasız vücut; manto, çoğunda kireç kabuk, kaslı ayak',gut:'Tam sindirim kanalı; çoğunda törpü dil (radula)',cir:'Açık dolaşım; ahtapot ve mürekkep balığında kapalı',res:'Suda solungaç; kara salyangozunda manto boşluğu',rep:'Çoğu ayrı eşeyli; kara salyangozları erselik',ex:'Akdeniz midyesi ve mürekkep balığı (Marmara), salyangoz, sümüklü böcek',fl:'Üç tabaka; gerçek ama küçülmüş vücut boşluğu'},
 {k:'ekl',n:'Eklem bacaklılar',sym:'Bilateral',tis:'Üç tabaka; halkalı vücut bölgelere ayrılmış; kitin dış iskelet, eklemli üyeler',gut:'Tam sindirim kanalı',cir:'Açık dolaşım',res:'Böcekte trake; kabukluda solungaç; örümcekte trake ya da kitap akciğer',rep:'Ayrı eşeyli; büyürken deri değiştirir; böceklerde başkalaşım',ex:'Bal arısı, kelebek, kene, örümcek, yengeç, karides, kırkayak',fl:'Üç tabaka; gerçek ama küçülmüş vücut boşluğu'},
 {k:'der',n:'Derisi dikenliler',sym:'Erginde beşli radyal; larvada bilateral',tis:'Üç tabaka; deri altında kireç plakalı iç iskelet ve dikenler',gut:'Tam sindirim kanalı; ağız alt yüzde, anüs üst yüzde',cir:'Gelişmiş dolaşım yok; su damarları sistemi ve vücut sıvısı taşır',res:'Deri solungaçları ve tüp ayaklar',rep:'Ayrı eşeyli, dış döllenme; kopan kolunu yenileyebilir',ex:'Deniz yıldızı, deniz kestanesi, deniz hıyarı (yalnız denizde)',fl:'Üç tabaka; gerçek vücut boşluğu; embriyoda ilk açılan delik anüs olur (omurgalılardaki gibi)'}];
let VPi=0;
function vpBtns(){const b=$('#vpBtns');b.innerHTML=VP.map((p,i)=>'<button class="'+(i===VPi?'':'alt')+'" data-i="'+i+'">'+p.n+'</button>').join('');
  b.querySelectorAll('button').forEach(x=>x.onclick=()=>{VPi=+x.dataset.i;drawVP();});}
function drawVP(){vpBtns();const p=VP[VPi],svg=$('#vpSvg');svg.innerHTML='';const ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),bad=css('--bad'),pap=css('--paper');
  const sym=$('#vpSym').checked,gut=$('#vpGut').checked,fl=$('#vpFl').checked;
  const P=(d,f,s,w)=>svg.appendChild(el('path',{d,fill:f||'none',stroke:s||ink2,'stroke-width':w||1.5}));
  const C=(cx,cy,r,f,s)=>svg.appendChild(el('circle',{cx,cy,r,fill:f,stroke:s||'none'}));
  const AX=(x1,y1,x2,y2)=>svg.appendChild(el('line',{x1,y1,x2,y2,stroke:bad,'stroke-width':1.5,'stroke-dasharray':'6 4'}));
  if(p.k==='sun'){P('M150 205 Q105 200 112 120 Q118 55 140 38 L240 38 Q262 55 268 120 Q275 200 230 205 Z','#f2d27a','#b8901a',2);
    svg.appendChild(el('ellipse',{cx:190,cy:38,rx:50,ry:9,fill:pap,stroke:'#b8901a','stroke-width':2}));
    for(let i=0;i<18;i++)C(132+((i*37)%116),72+((i*53)%118),4,pap,'#b8901a');
    tx(svg,190,224,'gözenekli vücut duvarı; içi yakalık hücreleriyle döşeli');
    if(gut){[[62,110,110,118],[62,165,114,165],[318,110,270,118],[318,165,267,165]].forEach(a=>arr(svg,a[0],a[1],a[2],a[3],gd));arr(svg,190,52,190,6,gd);
      tx(svg,62,100,'su girer');tx(svg,250,14,'su çıkar (üst delik)',{'text-anchor':'start'});}
    if(sym)tx(svg,355,120,'simetri ekseni yok',{fill:bad});}
  else if(p.k==='sol'){P('M100 110 Q180 15 260 110 Q180 96 100 110 Z','#cfe7f2',nv,2);
    for(let i=0;i<9;i++){const x=106+i*18.5;P('M'+x+' 107 Q'+(x-8)+' 138 '+x+' 162 Q'+(x+8)+' 186 '+x+' 205',null,nv,1.1);}
    P('M170 103 L174 140 L186 140 L190 103','#a9d3e6',nv,1.5);tx(svg,180,222,'medüz (denizanası): şemsiye, dokunaçlar, ağız');
    if(gut){arr(svg,168,182,176,146,gd);arr(svg,184,146,192,182,gd);tx(svg,286,190,'tek açıklık:',{'text-anchor':'start'});tx(svg,286,204,'ağız = anüs',{'text-anchor':'start'});}
    C(355,70,38,'#cfe7f2',nv);C(355,70,6,'#a9d3e6',nv);tx(svg,355,126,'üstten görünüş');
    if(sym){for(let i=0;i<4;i++){const a=i*Math.PI/4;AX(355+46*Math.cos(a),70+46*Math.sin(a),355-46*Math.cos(a),70-46*Math.sin(a));}tx(svg,355,142,'radyal simetri',{fill:bad});}}
  else if(p.k==='yas'){P('M40 120 Q48 88 75 92 Q100 82 140 88 Q220 96 285 112 Q298 120 285 128 Q220 144 140 152 Q100 158 75 148 Q48 152 40 120 Z','#e9c9b8','#9a5a40',2);
    C(68,110,4,css('--ink'));C(68,130,4,css('--ink'));tx(svg,170,222,'planarya (üstten): yassı vücut, baş ucunda göz noktaları');
    if(gut){P('M165 120 L85 120',null,gd,3);P('M165 120 Q185 106 270 113',null,gd,3);P('M165 120 Q185 134 270 127',null,gd,3);
      for(let i=0;i<6;i++){const x=95+i*30;P('M'+x+' 120 L'+(x+8)+' 104',null,gd,1.5);P('M'+x+' 120 L'+(x+8)+' 136',null,gd,1.5);}
      C(165,120,6,pap,gd);arr(svg,150,190,162,128,gd);arr(svg,170,128,182,190,gd);tx(svg,300,196,'tek açıklık (yutak)',{'text-anchor':'end'});}
    if(sym){AX(22,120,305,120);tx(svg,305,66,'tek simetri düzlemi',{'text-anchor':'end',fill:bad});}}
  else if(p.k==='yuv'||p.k==='hal'){const hl=p.k==='hal';
    P('M30 120 Q40 106 70 106 L290 110 Q306 120 290 130 L70 134 Q40 134 30 120 Z',hl?'#e8b9a8':'#efe0c8',hl?'#9a5a40':'#9a7a4a',2);
    if(hl){for(let i=0;i<20;i++){const x=48+i*12.4;P('M'+x+' 107 L'+x+' 133',null,'#9a5a40',1);}svg.appendChild(el('rect',{x:96,y:106,width:34,height:28,fill:'#c97a68',opacity:.6}));
      tx(svg,170,170,'birbirine benzeyen halkalar (segment); kalın bant: kemer');}
    else tx(svg,170,170,'silindir, halkasız, iki ucu sivri vücut');
    if(gut){arr(svg,36,120,298,120,gd,2.5);tx(svg,36,98,'ağız',{'text-anchor':'start'});tx(svg,300,150,'anüs',{'text-anchor':'end'});tx(svg,170,196,'iki açıklıklı tam sindirim kanalı');}
    if(sym){AX(18,120,318,120);tx(svg,318,92,'tek simetri düzlemi',{'text-anchor':'end',fill:bad});}
    if(hl&&fl){svg.appendChild(el('line',{x1:40,y1:112,x2:285,y2:113,stroke:'#c0392b','stroke-width':1.5}));svg.appendChild(el('line',{x1:40,y1:128,x2:285,y2:127,stroke:'#c0392b','stroke-width':1.5}));tx(svg,345,118,'kan damarları',{'text-anchor':'start'});}}
  else if(p.k==='yum'){P('M40 172 Q55 150 120 150 L280 152 Q302 162 290 178 L60 180 Q40 180 40 172 Z','#d8c3a5','#8a6a40',2);
    P('M60 155 L46 118',null,'#8a6a40',2);P('M74 153 L70 114',null,'#8a6a40',2);C(46,116,4,css('--ink'));C(70,112,4,css('--ink'));
    C(195,105,56,'#c98b5a','#8a5a30');let d='';for(let t=0;t<=70;t++){const th=t/70*5*Math.PI,r=52*(1-t/76);d+=(t?' L':'M')+(195+r*Math.cos(th))+' '+(105+r*Math.sin(th));}P(d,null,'#8a5a30',1.5);
    tx(svg,190,204,'salyangoz: kaslı ayak, burgulu kireç kabuk, dokunaçlarda göz');
    if(gut){P('M50 168 Q120 168 160 140 Q200 110 175 95 Q150 85 140 115 Q130 140 96 152',null,gd,2.5);arr(svg,104,150,94,153,gd);tx(svg,30,190,'ağız',{'text-anchor':'start'});tx(svg,96,140,'anüs');}
    if(sym)tx(svg,350,100,'bilateral; kabuk burgulu',{fill:bad});}
  else if(p.k==='ekl'){const sh='#6b4a2a',fi='#c9a06a';
    [100,116,132].forEach((x,i)=>{[1,-1].forEach(s=>P('M'+x+' 120 L'+(x-8+i*6)+' '+(120-s*34)+' L'+(x-20+i*14)+' '+(120-s*56),null,sh,2));});
    P('M60 112 Q44 86 26 80',null,sh,1.5);P('M60 128 Q44 154 26 160',null,sh,1.5);
    svg.appendChild(el('ellipse',{cx:150,cy:96,rx:44,ry:14,fill:'#dbe9f5',stroke:ink2,opacity:.7,transform:'rotate(-12 150 96)'}));svg.appendChild(el('ellipse',{cx:150,cy:144,rx:44,ry:14,fill:'#dbe9f5',stroke:ink2,opacity:.7,transform:'rotate(12 150 144)'}));
    C(66,120,14,fi,sh);svg.appendChild(el('ellipse',{cx:116,cy:120,rx:28,ry:18,fill:fi,stroke:sh,'stroke-width':1.5}));svg.appendChild(el('ellipse',{cx:205,cy:120,rx:62,ry:26,fill:fi,stroke:sh,'stroke-width':1.5}));
    for(let i=0;i<6;i++){const x=165+i*14;P('M'+x+' '+(97+Math.abs(i-2.5)*2)+' Q'+(x+5)+' 120 '+x+' '+(143-Math.abs(i-2.5)*2),null,sh,1);}
    tx(svg,66,196,'baş');tx(svg,116,196,'göğüs');tx(svg,205,196,'karın');tx(svg,200,218,'böcek: 3 bölüm, 3 çift bacak, 1 çift anten, kitin dış iskelet');
    if(gut)arr(svg,56,120,270,120,gd,2.5);
    if(sym){AX(18,120,305,120);tx(svg,318,92,'tek simetri düzlemi',{'text-anchor':'end',fill:bad});}}
  else{const cx=170,cy=112;let d='';for(let i=0;i<10;i++){const r=i%2?24:88,a=(-90+i*36)*Math.PI/180;d+=(i?' L':'M')+(cx+r*Math.cos(a))+' '+(cy+r*Math.sin(a));}P(d+' Z','#e6884f','#a14d22',2);
    for(let k=0;k<5;k++){const a=(-90+k*72)*Math.PI/180;for(let j=1;j<=3;j++)C(cx+(18+j*18)*Math.cos(a),cy+(18+j*18)*Math.sin(a),2.6,'#fff3e6','#a14d22');}
    C(cx,cy,5,'#a14d22');tx(svg,190,224,'deniz yıldızı (üstten): dikenli deri, kireç plakalar');
    if(gut){tx(svg,292,130,'anüs: üst yüzde',{'text-anchor':'start'});tx(svg,292,150,'ağız: alt yüzün',{'text-anchor':'start'});tx(svg,292,164,'ortasında; tüp',{'text-anchor':'start'});tx(svg,292,178,'ayaklar alt yüzde',{'text-anchor':'start'});}
    if(sym){for(let k=0;k<5;k++){const a=(-90+k*72)*Math.PI/180;AX(cx+98*Math.cos(a),cy+98*Math.sin(a),cx-30*Math.cos(a),cy-30*Math.sin(a));}tx(svg,350,60,'beşli radyal simetri',{fill:bad});tx(svg,350,76,'(larvası bilateral)',{fill:bad});}}
  $('#vpOut').innerHTML='<b>'+p.n+'</b> · Simetri: '+p.sym+'<br>Vücut: '+p.tis+'<br>Sindirim: '+p.gut+'<br>Dolaşım: '+p.cir+' · Solunum: '+p.res+'<br>Üreme: '+p.rep+'<br>Örnekler: '+p.ex+(fl?'<br><span style="color:var(--ink2)">Fen lisesi: '+p.fl+'</span>':'');}
['#vpSym','#vpGut','#vpFl'].forEach(s=>$(s).addEventListener('change',drawVP));
/* --- Omurgalı karşılaştırma ve kalp --- */
const OM=[
 {n:'Balıklar',h:2,t:'Kalp 2 odacıklı: kulakçık vücuttan gelen oksijensiz kanı toplar, karıncık onu solungaçlara pompalar; solungaçta oksijenlenen kan kalbe dönmeden vücuda gider (<b>tek dolaşım</b>). Kalpten yalnız oksijensiz kan geçer.'},
 {n:'İki yaşamlılar',h:3,t:'Kalp 3 odacıklı: biri akciğerden oksijenli, öteki vücuttan oksijensiz kan alan iki kulakçık; tek karıncıkta iki kan <b>karışır</b>. Kan kalbe iki kez döner (<b>çift dolaşım</b>). Deri solunumu oksijen alımına katkı yapar.'},
 {n:'Sürüngenler',h:'3e',t:'Kalp 3 odacıklı ama karıncıkta <b>eksik bir bölme</b> var: kanın karışması kurbağadakinden azdır. Çift dolaşım. Timsahta bölme tamdır: 4 odacık.'},
 {n:'Kuşlar',h:4,t:'Kalp 4 odacıklı: oksijenli ve oksijensiz kan <b>hiç karışmaz</b>; çift dolaşım. Hava keseleriyle desteklenen verimli solunumla birlikte uçuşun ve yüksek, sabit vücut sıcaklığının (≈ 40-42 °C) gerektirdiği yüksek metabolizmayı karşılar.'},
 {n:'Memeliler',h:4,t:'Kalp 4 odacıklı: kan karışmaz; çift dolaşım. Diyaframla güçlenen akciğer solunumu ve kılla yalıtım, sabit vücut sıcaklığını (≈ 36-38 °C) destekler.'}];
let OMi=0;
function omBtns(){const b=$('#omBtns');b.innerHTML=OM.map((p,i)=>'<button class="'+(i===OMi?'':'alt')+'" data-i="'+i+'">'+p.n+'</button>').join('');
  b.querySelectorAll('button').forEach(x=>x.onclick=()=>{OMi=+x.dataset.i;drawOM();});}
function drawOM(){omBtns();const p=OM[OMi],cro=$('#omCro').checked&&OMi===2,h=cro?4:p.h;const svg=$('#omSvg');svg.innerHTML='';
  const B='#4a6fd1',R='#d1495b',M='#8a5aa8',ink=css('--ink'),ink2=css('--ink2');
  const box=(x,y,w,hh,f,lab)=>{svg.appendChild(el('rect',{x,y,width:w,height:hh,rx:12,fill:f,stroke:ink,'stroke-width':2,opacity:.9}));if(lab)tx(svg,x+w/2,y+hh/2+4,lab,{fill:'#fff','font-weight':'700'});};
  if(h===2){box(90,30,110,55,B,'kulakçık');box(80,100,130,70,B,'karıncık');arr(svg,145,85,145,100,ink);
    svg.appendChild(el('rect',{x:300,y:110,width:100,height:34,rx:8,fill:'none',stroke:ink2}));tx(svg,350,131,'solungaç');svg.appendChild(el('rect',{x:300,y:30,width:100,height:34,rx:8,fill:'none',stroke:ink2}));tx(svg,350,51,'vücut');
    arr(svg,210,135,298,128,B);arr(svg,350,110,350,66,R);arr(svg,298,47,202,57,B);tx(svg,150,192,'tek dolaşım: kalp → solungaç → vücut → kalp');}
  else{box(40,30,110,50,B,'kulakçık');box(160,30,110,50,R,'kulakçık');tx(svg,95,20,'vücuttan (oksijensiz)');tx(svg,215,20,'akciğerden (oksijenli)');
    if(h===3){box(40,95,230,75,M,'tek karıncık: kan karışır');}
    else if(h==='3e'){svg.appendChild(el('defs',{})).innerHTML='<linearGradient id="omG" x1="0" x2="1"><stop offset="0" stop-color="'+B+'"/><stop offset=".42" stop-color="'+B+'"/><stop offset=".5" stop-color="'+M+'"/><stop offset=".58" stop-color="'+R+'"/><stop offset="1" stop-color="'+R+'"/></linearGradient>';
      box(40,95,230,75,'url(#omG)',null);svg.appendChild(el('line',{x1:155,y1:170,x2:155,y2:122,stroke:ink,'stroke-width':4}));tx(svg,155,112,'eksik bölme',{fill:'#fff','font-weight':'700'});}
    else{box(40,95,110,75,B,'karıncık');box(160,95,110,75,R,'karıncık');}
    arr(svg,95,80,95,95,ink);arr(svg,215,80,215,95,ink);
    svg.appendChild(el('rect',{x:300,y:30,width:105,height:34,rx:8,fill:'none',stroke:ink2}));tx(svg,352,51,'akciğer');svg.appendChild(el('rect',{x:300,y:120,width:105,height:34,rx:8,fill:'none',stroke:ink2}));tx(svg,352,141,'vücut');
    arr(svg,272,125,298,62,B);arr(svg,300,47,272,52,R);arr(svg,272,150,298,140,h===4?R:M);
    tx(svg,150,192,'çift dolaşım: akciğer ve vücut dolaşımı');}
  svg.appendChild(el('rect',{x:300,y:170,width:9,height:9,fill:B}));tx(svg,313,178,'oksijensiz',{'text-anchor':'start','font-size':'10'});
  svg.appendChild(el('rect',{x:300,y:184,width:9,height:9,fill:R}));tx(svg,313,192,'oksijenli',{'text-anchor':'start','font-size':'10'});
  svg.appendChild(el('rect',{x:360,y:170,width:9,height:9,fill:M}));tx(svg,373,178,'karışık',{'text-anchor':'start','font-size':'10'});
  const rows=$$('#omTab tr');rows.forEach(r=>[...r.children].forEach((c,j)=>{const on=j===OMi+1;c.style.background=on?'var(--gold2)':'';c.style.fontWeight=on&&r.rowIndex>0?'600':'';}));
  $('#omOut').innerHTML='<b>'+p.n+'</b>: '+(cro?'Timsah kalbi 4 odacıklıdır; karıncıklar arasındaki bölme tamdır. Yine de timsah değişken vücut sıcaklıklı bir sürüngendir: 4 odacıklı kalp tek başına sabit vücut sıcaklığı sağlamaz.':p.t)+(OMi===2&&!$('#omCro').checked?' <span style="color:var(--ink2)">(Timsah kutusunu işaretle.)</span>':'');}
$('#omCro').addEventListener('change',drawOM);
/* --- Vücut sıcaklığı düzenleme --- */
function vsEcto(Ta,sun){return (sun&&Ta<36)?Math.min(Ta+12,36):Ta;}
function vsEndo(Ta){return Ta<=40?37:37+(Ta-40)*0.6;}
function vsMe(Tb){return Math.pow(2,(Tb-30)/10);}
function vsMn(Ta){return Ta<28?8*(1+0.08*(28-Ta)):(Ta<=34?8:8*(1+0.05*(Ta-34)));}
function vsCol(T){const f=Math.max(0,Math.min(1,(T+10)/55));return 'hsl('+Math.round(230-230*f)+',70%,52%)';}
let vsTimer=null,vsPh=0;
function drawVS(){const Ta=+$('#vsT').value,sun=$('#vsSun').checked;$('#vsTo').value=Ta;
  const Te=vsEcto(Ta,sun),Tn=vsEndo(Ta),Me=vsMe(Te),Mn=vsMn(Ta);const svg=$('#vsSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),bad=css('--bad');
  const ox=40,oy=205,w=200,h=180,X=t=>ox+(t+10)/55*w,Y=v=>oy-(v+10)/55*h;
  svg.appendChild(el('line',{x1:ox,y1:oy,x2:ox+w,y2:oy,stroke:ink}));svg.appendChild(el('line',{x1:ox,y1:oy,x2:ox,y2:oy-h,stroke:ink}));
  [-10,0,10,20,30,40].forEach(t=>{tx(svg,X(t),oy+13,t+'',{'font-size':'10'});tx(svg,ox-4,Y(t)+4,t+'',{'font-size':'10','text-anchor':'end'});});
  tx(svg,ox+w,oy+26,'ortam sıcaklığı (°C)',{'text-anchor':'end','font-size':'10'});tx(svg,ox+2,oy-h-6,'vücut sıcaklığı (°C)',{'text-anchor':'start','font-size':'10'});
  svg.appendChild(el('line',{x1:X(-10),y1:Y(-10),x2:X(45),y2:Y(45),stroke:gd,'stroke-width':2}));
  if(sun){let d='';for(let t=-10;t<=45;t++)d+=(t>-10?' L':'M')+X(t)+' '+Y(vsEcto(t,true));svg.appendChild(el('path',{d,fill:'none',stroke:gd,'stroke-width':2,'stroke-dasharray':'5 4'}));}
  let d2='';for(let t=-10;t<=45;t++)d2+=(t>-10?' L':'M')+X(t)+' '+Y(vsEndo(t));svg.appendChild(el('path',{d:d2,fill:'none',stroke:nv,'stroke-width':2.5}));
  tx(svg,X(-8),Y(39),'fare (endoterm)',{'text-anchor':'start',fill:nv});tx(svg,X(10),Y(-6),'kertenkele',{'text-anchor':'start',fill:gd});
  svg.appendChild(el('line',{x1:X(Ta),y1:oy,x2:X(Ta),y2:oy-h,stroke:ink2,'stroke-dasharray':'3 3'}));
  svg.appendChild(el('circle',{cx:X(Ta),cy:Y(Tn),r:5,fill:nv}));svg.appendChild(el('circle',{cx:X(Ta),cy:Y(Te),r:5,fill:gd}));
  const lc=vsCol(Te),mc=vsCol(Tn);
  svg.appendChild(el('path',{d:'M262 46 Q300 30 330 44 Q350 40 368 52 Q350 58 330 54 Q300 64 262 50 Z',fill:lc,stroke:ink2}));
  svg.appendChild(el('path',{d:'M262 48 Q250 46 240 58',fill:'none',stroke:lc,'stroke-width':4}));
  [[285,50,1],[285,50,-1],[320,50,1],[320,50,-1]].forEach(a=>svg.appendChild(el('line',{x1:a[0],y1:a[1],x2:a[0]-6,y2:a[1]+a[2]*14,stroke:lc,'stroke-width':3})));
  tx(svg,305,78,'kertenkele '+Math.round(Te)+' °C',{fill:ink});
  svg.appendChild(el('ellipse',{cx:345,cy:118,rx:26,ry:15,fill:mc,stroke:ink2}));svg.appendChild(el('circle',{cx:370,cy:110,r:9,fill:mc,stroke:ink2}));svg.appendChild(el('circle',{cx:368,cy:99,r:6,fill:mc,stroke:ink2}));
  svg.appendChild(el('path',{d:'M319 122 Q300 134 286 120',fill:'none',stroke:ink2,'stroke-width':1.5}));tx(svg,340,148,'fare '+(Tn).toFixed(0)+' °C',{fill:ink});
  if(sun){svg.appendChild(el('circle',{cx:400,cy:20,r:10,fill:'#f5c84a'}));}
  const bx=262,bw=150,sc=v=>Math.min(1,v/35);tx(svg,bx,170,'Göreli enerji (besin) ihtiyacı',{'text-anchor':'start',fill:ink});
  [['fare',Mn,nv,182],['kertenkele',Me,gd,206]].forEach(r=>{svg.appendChild(el('rect',{x:bx,y:r[3],width:bw,height:12,rx:4,fill:css('--line')}));svg.appendChild(el('rect',{x:bx,y:r[3],width:Math.max(1.5,bw*sc(r[1])),height:12,rx:4,fill:r[2]}));
    tx(svg,bx,r[3]+24,r[0]+': '+(r[1]<1?r[1].toFixed(2):r[1].toFixed(1)).replace('.',','),{'text-anchor':'start','font-size':'10'});});
  let ae;if(Te<10)ae='uyuşuk, neredeyse hareketsiz; kışı toprakta durgun geçirir';else if(Te<20)ae='yavaş; avlanması ve kaçması güç';else if(Te<=38)ae='etkin';else ae='aşırı ısınma tehlikesi; gölgeye ya da yuvaya kaçar';
  let an;if(Ta<10)an='titrer, kıllarını kabartır; ısı üretmek için çok besin gerekir';else if(Ta<28)an='etkin; ısı kaybını karşılamak için ek enerji harcar';else if(Ta<=34)an='en az enerjiyle rahat (nötr) aralıkta';else if(Ta<=40)an='fazla ısıyı atmak zorunda; gölge arar, solur';else an='tehlike: vücut sıcaklığı yükseliyor';
  $('#vsOut').innerHTML='<b>Ortam '+Ta+' °C'+(sun?', güneşli':', gölge/bulutlu')+'</b><br>Kertenkele: vücut ≈ '+Math.round(Te)+' °C, '+ae+'.<br>Fare: vücut ≈ '+Tn.toFixed(0)+' °C, '+an+'.<br><span style="color:var(--ink2)">Fare / kertenkele enerji oranı ≈ '+Math.round(Mn/Me)+' kat.</span>';}
function vsStop(){if(vsTimer){clearInterval(vsTimer);vsTimer=null;}$('#vsPlay').textContent='▶ Bir günü oynat';}
$('#vsT').addEventListener('input',()=>{vsStop();drawVS();});$('#vsSun').addEventListener('change',drawVS);
$('#vsPlay').onclick=()=>{if(vsTimer){vsStop();return;}if(!motionOn()){$('#vsT').value=22;$('#vsSun').checked=true;drawVS();return;}
  vsPh=0;$('#vsPlay').textContent='⏸ Durdur';vsTimer=setInterval(()=>{vsPh++;const hr=vsPh%24,s=Math.sin((hr-9)/24*2*Math.PI);$('#vsT').value=Math.round(12+10*s);$('#vsSun').checked=hr>=7&&hr<=18;drawVS();
    $('#vsOut').innerHTML='<b>Saat '+String(hr).padStart(2,'0')+':00</b> · '+$('#vsOut').innerHTML;if(vsPh>=48)vsStop();},450);};
/* --- Bu canlı hangi şube? --- */
const HSO=['Süngerler','Sölenterler','Solucanlar','Yumuşakçalar','Eklem bacaklılar','Derisi dikenliler','Omurgalılar'];
const HSC=[
 ['Ay denizanası','İzmit Körfezi\'nde yazın sürüler hâlinde görülen, saydam, şemsiye biçimli, dokunaçlı bir hayvan. Sindirim boşluğunun tek açıklığı var.',1,'Sölenter: radyal simetri, yakıcı hücreli dokunaçlar, tek açıklıklı sindirim boşluğu. Adında "ana" geçse de omurgasızdır, balık değildir.'],
 ['Mürekkep balığı','Marmara\'da avlanan, yumuşak vücutlu, kollarında vantuzlar bulunan, tehlikede koyu bir sıvı püskürten hayvan. Vücudunun içinde kireçli, yassı bir kabuk kalıntısı var; omurgası yok.',3,'Yumuşakça (kafadan bacaklı). Adında "balık" geçmesi yanıltır: omurgası, solungaç kapağı, yüzgeç ışınları yok. İçteki beyaz "kemik" omurga değil, kabuk kalıntısıdır.'],
 ['Deniz yıldızı','Kayalık deniz kıyısında kayalara tutunan, beş kollu, sert dikenli derili bir hayvan; alt yüzündeki yüzlerce küçük tüp ayakla ilerliyor.',5,'Derisi dikenli: beşli radyal simetri, kireç plakalı iç iskelet, su damarları sistemi ve tüp ayaklar.'],
 ['Doğal banyo süngeri','Denizde bir kayaya yapışık yaşayan, gözenekli, dokusu ve organı olmayan bir hayvanın kurutulmuş iskeleti. Canlıyken gözeneklerden suyu süzerek beslenir.',0,'Sünger: en basit yapılı hayvanlar. Hareket etmediği için bitkiye benzetilir ama heterotroftur ve hücre duvarı yoktur.'],
 ['Toprak solucanı','Yağmurdan sonra bahçede görülen, vücudu çok sayıda benzer halkadan oluşan, nemli derisinden soluyan bir hayvan.',2,'Halkalı solucan: segmentli vücut, tam sindirim kanalı, kapalı dolaşım, deri solunumu. Toprağı havalandırır ve karıştırır.'],
 ['Kıl kurdu','İnsan bağırsağında yaşayan, beyaz, iplik gibi ince, halkasız bir parazit; özellikle çocuklarda geceleri kaşıntı yapar.',2,'Yuvarlak solucan: halkasız silindir vücut, ağız ve anüslü tam sindirim kanalı. Yumurtaları elle ağza taşındığı için el yıkama en etkili korunmadır.'],
 ['Midye','Körfez kıyısındaki kayalara tutunan, iki parçalı kireç kabuğu olan, solungaçlarıyla suyu süzerek beslenen bir hayvan.',3,'Yumuşakça (çift kabuklu). Kabuk kalsiyum karbonattır. Süzerek beslendiği için kirli sudaki zararlı maddeleri biriktirebilir.'],
 ['Kene','Ormanda otların ucunda bekleyen, kan emen, ergin hâlde dört çift bacaklı, antensiz küçük bir hayvan.',4,'Eklem bacaklı (örümceğimsi). 8 bacaklı olduğu için böcek değildir; örümcek ve akreple aynı gruptadır.'],
 ['Deniz kestanesi','Kayalık deniz tabanında yaşayan, küre biçimli, uzun dikenlerle kaplı, iskeleti kireç plakalardan oluşan bir hayvan.',5,'Derisi dikenli. Basılınca dikenleri deriye batabilir; kayalık kıyıda deniz ayakkabısı bu yüzden önerilir.'],
 ['Mercan','Sıcak denizlerde resifler oluşturan, taşa benzeyen kireç iskeletli; üzerindeki minik poliplerin dokunaçlarında yakıcı hücreler bulunan canlılar.',1,'Sölenter: polip evresinde yaşayan, kireç iskelet salgılayan hayvanlar. Taşa ya da bitkiye benzemesi yanıltıcıdır.'],
 ['Denizatı','Dik yüzen, at başına benzeyen başlı, kemik plakalarla örtülü, solungaçlı ve omurgalı küçük bir hayvan; yavrularını erkeğin karın kesesinde büyütür.',6,'Omurgalı (kemikli balık). Adında "at" geçmesi ve tuhaf görünüşü yanıltır: omurga, solungaç ve yüzgeç onu balık yapar.'],
 ['Yengeç','Kıyıda yan yan yürüyen, sert kitin kabuklu, iki çift antenli, solungaçla soluyan, kıskaçlı bir hayvan.',4,'Eklem bacaklı (kabuklu). Dış iskelet büyümediği için büyürken kabuğunu değiştirir.']];
let HSG={i:0,s:0};
function drawHS(){const box=$('#hsgame');if(HSG.i>=HSC.length){box.innerHTML='<div class="readout">Puan: '+HSG.s+' / '+HSC.length+'</div>';return;}const q=HSC[HSG.i];
  box.innerHTML='<div class="readout">'+(HSG.i+1)+' / '+HSC.length+' · Puan '+HSG.s+'</div><div class="q"><div class="stem">'+q[0]+': <span style="font-weight:400">'+q[1]+'</span></div><div class="ctrl">'+HSO.map((o,k)=>'<button class="btn alt" data-v="'+k+'">'+o+'</button>').join('')+'</div><div class="fb" id="hsFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=(+b.dataset.v)===q[2];if(ok)HSG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);
    $('#hsFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğru cevap: '+HSO[q[2]]+'. ')+q[3]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="hsNext">Sonraki →</button>';$('#hsNext').onclick=()=>{HSG.i++;drawHS();};});}
$('#hsReset').onclick=()=>{HSG={i:0,s:0};drawHS();};
/* --- Omurgalı sınıf anahtarı --- */
const OKQ=[{q:'Vücudu tüylerle örtülü mü?',k:'t'},{q:'Kılı ve süt bezleri var mı?',k:'k'},{q:'Ergin hâlde solungaçla mı soluyor?',k:'s'},{q:'Derisi çıplak (pulsuz) ve nemli mi?',k:'n'}];
const OKL=['Kuşlar','Memeliler','Balıklar','İki yaşamlılar','Sürüngenler'];
const OKP=[
 {n:'Lüfer',d:'Marmara\'da sonbaharda avlanan, pullu ve yüzgeçli, solungaçla soluyan, kemik iskeletli bir hayvan.',t:0,k:0,s:1,n2:0,x:'Solungaç ve yüzgeç: kemikli balık.'},
 {n:'Köpekbalığı',d:'İskeleti kıkırdaktan, derisi pürüzlü küçük pullarla örtülü, solungaçlı ve yüzgeçli bir avcı; bazı türleri yumurtlamak yerine yavru doğurur.',t:0,k:0,s:1,n2:0,x:'Yavru doğurması onu memeli yapmaz: kılı ve süt bezi yoktur, solungaçla solur. Kıkırdaklı balıktır.'},
 {n:'Ova kurbağası',d:'Göl kıyısında ilkbaharda öten; derisi çıplak ve nemli; yumurtalarını jelatinli kümeler hâlinde suya bırakıyor; iribaşı solungaçlı, ergini akciğerli.',t:0,k:0,s:0,n2:1,x:'Tuzak: solungaç yalnız iribaşta var; ergin akciğer ve deriyle solur. Nemli çıplak deri iki yaşamlıların özelliğidir.'},
 {n:'Semender',d:'Kertenkeleye benzer ama derisi pulsuz, nemli ve bezli; larvası suda solungaçla yaşıyor, ergini nemli orman zemininde dolaşıyor.',t:0,k:0,s:0,n2:1,x:'Görünüşü kertenkeleye benzese de pulsuz nemli deri ve sucul larva onu iki yaşamlı yapar.'},
 {n:'Kara kaplumbağası',d:'Kuru çayırlarda yaşar; kabuğu keratin plakalarla örtülü; akciğerle solur; iç döllenmeyle karada kabuklu yumurta bırakır; kışı toprağa gömülerek geçirir.',t:0,k:0,s:0,n2:0,x:'Kuru, keratin örtü ve karaya bırakılan kabuklu yumurta: sürüngen.'},
 {n:'Çayır yılanı',d:'Göl ve dere kenarlarında yaşayan, bacaksız, kuru pullu derili bir hayvan; derisini zaman zaman bütün hâlinde değiştirir; yumurtalarını çürüyen bitki yığınlarına bırakır.',t:0,k:0,s:0,n2:0,x:'Bacaksız olması bir sınıf ölçütü değildir: kuru pullu deri ve kabuklu yumurta onu sürüngen yapar. Zehirsizdir ama yaban hayvanı elle tutulmaz.'},
 {n:'Martı',d:'Körfez kıyısında uçan, vücudu tüylerle örtülü, dişsiz gagalı, perdeli ayaklı; kayalıklarda kireç kabuklu yumurtalarını kuluçkaya yatıyor.',t:1,k:0,s:0,n2:0,x:'Tüy yalnız kuşlarda bulunur: ilk soru yeter.'},
 {n:'Penguen',d:'Uçamaz; kanatlarını suda kürek gibi kullanır; vücudu sık, kısa tüylerle örtülü; yumurtlar ve yavrusunu besler.',t:1,k:0,s:0,n2:0,x:'Uçamaz ama kuştur: tüy, gaga ve kireç kabuklu yumurta.'},
 {n:'Yarasa',d:'Gece uçar; kanadı uzun parmakları arasına gerilmiş deri zardır; vücudu kıllı; yavrusunu doğurup sütle besler; kışı kış uykusunda geçirir.',t:0,k:1,s:0,n2:0,x:'Uçar ama kuş değildir: tüyü yok, kılı ve süt bezleri var. Endoterm olduğu hâlde kış uykusuna yatar.'},
 {n:'Yunus',d:'Marmara\'da yaşar; balık biçimli ve yüzgeçlidir; nefes almak için yüzeye çıkar; yavrusunu doğurup sütle besler; yeni doğan yavrunun burnunda birkaç kıl bulunur.',t:0,k:1,s:0,n2:0,x:'Suda yaşar ama balık değildir: akciğerle solur, süt bezleri ve kılı vardır.'},
 {n:'Ornitorenk',d:'Avustralya\'da yaşar; ördek gagasına benzeyen bir ağzı ve perdeli ayakları var; yumurtlar; vücudu yoğun kıllı; yavrusunu deriden sızan sütle besler.',t:0,k:1,s:0,n2:0,x:'Yumurtlar ama memelidir: kıl ve süt bezi belirleyicidir. Merak sorusunun cevabı.'},
 {n:'Yaban domuzu',d:'Kartepe ormanlarında ve tarla kenarlarında görülen, kalın kıllı, hem bitki hem hayvan yiyen (hepçil) bir hayvan; yavrularını doğurup emzirir.',t:0,k:1,s:0,n2:0,x:'Kıl ve süt bezi: memeli. Eti trişin taşıyabilir; iyice pişirilmeden yenmez.'}];
let OK={i:0,qi:0,err:0,score:0,fb:'',done:false};
function okLeaf(p){return p.t?0:p.k?1:p.s?2:p.n2?3:4;}
function okVal(p,k){return k==='n'?p.n2:p[k];}
function okAns(val){const p=OKP[OK.i],q=OKQ[OK.qi],cor=okVal(p,q.k);const ok=val===cor;if(!ok)OK.err++;
  OK.fb+=(ok?'✔ ':'✘ ')+q.q+' → <b>'+(cor?'Evet':'Hayır')+'</b>'+(ok?'':' (senin cevabın: '+(val?'Evet':'Hayır')+')')+'<br>';
  const nq=[1,2,3,4,4][okLeaf(p)];OK.qi++;if(OK.qi>=nq){OK.done=true;if(!OK.err)OK.score++;}drawOK();}
function drawOK(){const box=$('#okCard');const svg=$('#okSvg');svg.innerHTML='';
  if(OK.i>=OKP.length){box.innerHTML='<div class="readout">Bitti · hatasız sınıflandırılan: '+OK.score+' / '+OKP.length+'</div>';okTree(svg,[],null);return;}
  const p=OKP[OK.i],L=okLeaf(p);
  let h='<div class="readout">'+(OK.i+1)+' / '+OKP.length+' · Puan '+OK.score+'</div><div class="q"><div class="stem">'+p.n+': <span style="font-weight:400">'+p.d+'</span></div>';
  if(!OK.done){const q=OKQ[OK.qi];h+='<div><b>Soru:</b> '+q.q+'</div><div class="ctrl"><button class="btn" data-v="1">Evet</button><button class="btn alt" data-v="0">Hayır</button></div>';}
  h+='<div style="font-size:15px">'+OK.fb+'</div>';
  if(OK.done)h+='<div style="font-size:15px"><b>Sonuç: '+OKL[L]+'.</b> '+p.x+' '+(OK.err?'<span style="color:var(--bad)">('+OK.err+' hata)</span>':'<span style="color:var(--ok)">Hatasız: +1</span>')+'</div><div class="ctrl"><button class="btn" id="okNext">Sonraki hayvan →</button></div>';
  box.innerHTML=h+'</div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>okAns(+b.dataset.v));
  if(OK.done)$('#okNext').onclick=()=>{OK.i++;OK.qi=0;OK.err=0;OK.fb='';OK.done=false;drawOK();};
  const path=['q0'];const vals=[p.t,p.k,p.s];for(let k=0;k<Math.min(OK.qi,3);k++){if(vals[k]){path.push('L'+k);break;}path.push('q'+(k+1));}
  if(OK.done&&L>=3)path.push('L'+L);
  okTree(svg,path,OK.done?'L'+L:'q'+Math.min(OK.qi,3));}
function okTree(svg,path,cur){const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),ln=css('--line');
  const N={q0:[220,22,'Tüy var mı?'],L0:[70,78,'Kuş'],q1:[300,78,'Kıl ve süt bezi?'],L1:[175,134,'Memeli'],q2:[330,134,'Erginde solungaç?'],L2:[220,190,'Balık'],q3:[345,190,'Deri çıplak, nemli?'],L3:[283,244,'İki yaşamlı'],L4:[372,244,'Sürüngen']};
  const E=[['q0','L0','Evet'],['q0','q1','Hayır'],['q1','L1','Evet'],['q1','q2','Hayır'],['q2','L2','Evet'],['q2','q3','Hayır'],['q3','L3','Evet'],['q3','L4','Hayır']];
  E.forEach(e=>{const a=N[e[0]],b=N[e[1]],on=path.includes(e[0])&&path.includes(e[1]);svg.appendChild(el('line',{x1:a[0],y1:a[1]+11,x2:b[0],y2:b[1]-11,stroke:on?nv:ln,'stroke-width':on?3:1.5}));
    svg.appendChild(el('text',{x:(a[0]+b[0])/2+(b[0]<a[0]?-10:10),y:(a[1]+b[1])/2+4,'text-anchor':'middle','font-size':'10',fill:ink2},e[2]));});
  Object.keys(N).forEach(k=>{const n=N[k],w=n[2].length*6.3+14,leaf=k[0]==='L',isCur=k===cur,on=path.includes(k);
    svg.appendChild(el('rect',{x:n[0]-w/2,y:n[1]-11,width:w,height:22,rx:leaf?11:5,fill:isCur?(leaf?ok:css('--gold2')):(on?css('--sky'):css('--paper')),stroke:isCur?(leaf?ok:gd):(on?nv:ln),'stroke-width':isCur?2.5:1.5}));
    svg.appendChild(el('text',{x:n[0],y:n[1]+4,'text-anchor':'middle','font-size':'11','font-weight':leaf?'700':'400',fill:isCur&&leaf?'#fff':ink},n[2]));});}
$('#okReset').onclick=()=>{OK={i:0,qi:0,err:0,score:0,fb:'',done:false};drawOK();};
/* --- Hayvan efsaneleri D/Y --- */
const HE=[['Yarasa uçtuğu için bir kuştur.',false,'Yarasa memelidir: vücudu kıllıdır, yavrusunu doğurup emzirir; kanadı tüylü değil, parmaklar arasına gerilmiş deri zardır.'],
 ['Yunus ve balina balık değil memelidir; akciğerle solurlar.',true,'Nefes almak için yüzeye çıkarlar ve yavrularını sütle beslerler.'],
 ['"Soğukkanlı" bir kertenkelenin vücut sıcaklığı güneşlenince 30 °C\'nin üstüne çıkabilir.',true,'Ektotermin kanı her zaman soğuk değildir; vücut sıcaklığı ortama ve davranışına bağlıdır.'],
 ['Ornitorenk yumurtladığı için memeli sayılmaz.',false,'Kıl ve süt bezleri olduğu için memelidir; yumurtlamak tek başına ayırt edici değildir.'],
 ['Örümcek, sekiz bacaklı bir böcektir.',false,'Örümcek bir örümceğimsidir: 4 çift bacak, anten yok, iki vücut bölümü. Böceklerde 3 çift bacak ve 1 çift anten bulunur.'],
 ['Mürekkep balığı bir yumuşakçadır.',true,'Kafadan bacaklı bir yumuşakçadır; omurgası yoktur. Adındaki "balık" yanıltıcıdır.'],
 ['Kurbağanın derisi solunuma katılır; bu yüzden derisi nemli kalmalıdır.',true,'Ergin kurbağa akciğerin yanında nemli derisinden de gaz alışverişi yapar; kuruyan kurbağa zarar görür.'],
 ['Kış uykusuna yatan bütün hayvanlar soğukkanlıdır.',false,'Kirpi ve yarasa gibi bazı endoterm memeliler kışı, vücut sıcaklıklarını düşürdükleri kış uykusunda geçirir.'],
 ['Deniz yıldızının iskeleti deri altında, kireç plakalardan oluşur ve kopan kolunu yenileyebilir.',true,'Derisi dikenlilerin iç iskeleti kireçtir; rejenerasyon yetenekleri yüksektir.'],
 ['Penguen uçamadığı için kuş sayılmaz.',false,'Penguenin tüyleri, gagası ve kireç kabuklu yumurtası vardır: kuştur. Kanatlarını suda yüzmek için kullanır.']];
let HEG={i:0,s:0};
function drawHE(){const box=$('#hegame');if(HEG.i>=HE.length){box.innerHTML='<div class="readout">Puan: '+HEG.s+' / '+HE.length+'</div>';return;}const q=HE[HEG.i];
  box.innerHTML='<div class="readout">'+(HEG.i+1)+' / '+HE.length+' · Puan '+HEG.s+'</div><div class="q"><div class="stem">'+q[0]+'</div><div class="ctrl"><button class="btn" data-v="1">Doğru</button><button class="btn alt" data-v="0">Yanlış</button></div><div class="fb" id="heFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=(b.dataset.v==='1')===q[1];if(ok)HEG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);$('#heFb').innerHTML=(ok?'✔ Doğru. ':'✘ Bu iddia '+(q[1]?'doğru':'yanlış')+'. ')+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="heNext">Sonraki →</button>';$('#heNext').onclick=()=>{HEG.i++;drawHE();};});}
$('#heReset').onclick=()=>{HEG={i:0,s:0};drawHE();};
function stopAll(){vsStop();}
"""
build({'TITLE':'Biyoloji 9 · Hafta 6 · Hayvanlar Âlemi','CRUMB':'Biyoloji · Ünite 2 Organizasyon · Hafta 6','SUBTITLE':'Omurgasız şubeleri ve omurgalı sınıfları; vücut sıcaklığı, solunum ve üreme; Kocaeli faunası ve memelilerin istisnaları','PALETTE':PALETTES['biy'],'FOOT':'Fen Lisesi 9 · Biyoloji · Ünite 2 · Hafta 6','KEY':'ah9-biy-h06','PACKAGE':'Biyoloji 9 · Ünite 2 · Hafta 6 · Hayvanlar âlemi','PAKET':'biy-h06','HAFTA':'6','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawVP();drawOM();drawVS();drawHS();drawOK();drawHE();'},'biy-h06.html')
