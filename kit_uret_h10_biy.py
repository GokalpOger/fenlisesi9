import json, math, re as _re, html as _html, datetime as _dt
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
r5=lambda x:math.floor(x+0.5)                                              # JS Math.round ile aynı (yarımdan yukarı)

# ---- Olgu ve sayı kontrolleri (metinde geçen her tarih/sayı burada yeniden hesaplanır) ----
def yas(d,o):
    return o.year-d.year-((o.month,o.day)<(d.month,d.day))
assert yas(_dt.date(1920,7,25),_dt.date(1958,4,16))==37                   # Rosalind Franklin: 25.07.1920 – 16.04.1958
assert yas(_dt.date(1920,8,1),_dt.date(1951,10,4))==31                    # Henrietta Lacks: 01.08.1920 – 04.10.1951
assert 1962>1958 and 1962-1958==4 and 1962-1953==9                         # ödül Franklin'in ölümünden 4 yıl, modelden 9 yıl sonra
assert 2013-1951==62 and 1964-1947==17 and 2010-1998==12                   # HeLa → NIH anlaşması; Nürnberg → Helsinki; 1998 makalesi → geri çekme
assert 1952<1953<1958<1962                                                # Fotoğraf 51 → model → ölüm → ödül sırası
# Ders süresi planı (dk)
_plan=[10,30,20,10,10]; assert sum(_plan)==80
# Faz tasarlayıcı: 1/10 000 ve 1/1000 sıklığındaki yan etkinin en az bir kez görülme olasılığı
FZN=[300,1000,3000,10000,30000]
P=lambda p,n:1-(1-p)**n
assert [r5(100*P(1e-4,n)) for n in FZN]==[3,10,26,63,95]
assert [r5(100*P(1e-3,n)) for n in FZN]==[26,63,95,100,100] and P(1e-3,10000)>0.99
assert math.isclose(P(1e-4,30000),1-math.exp(-3),abs_tol=1e-3)            # ≈ %95

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Bir buluşun hikâyesinde kimin adı eksik?</h1>
  <p class="lead">1962'de Nobel Fizyoloji veya Tıp Ödülü, DNA'nın molekül yapısıyla ilgili buluşları için James Watson, Francis Crick ve Maurice Wilkins'e verildi. Modelin kurulmasında belirleyici olan X-ışını kırınım verilerini elde edenlerden Rosalind Franklin törende yoktu: 1958'de, 37 yaşında hayatını kaybetmişti. 1951'de ise ABD'de kanser tedavisi gören Henrietta Lacks'tan, bilgisi dışında alınan hücreler bugün hâlâ dünyanın dört bir yanındaki laboratuvarlarda çoğalıyor. İki hikâye aynı soruyu sorar: Bir buluş doğru ve yararlı olsa bile <b>nasıl</b> yapıldığı neden önemlidir? Bu hafta bir araştırmanın bilim etiğine uygun olup olmadığını <b>araştırmayı</b>, bulduğumuz bilgiyi <b>doğrulamayı</b> ve <b>kaydetmeyi</b> öğreniyoruz.</p>
  <div class="card"><b>Program çıktıları</b>
    <p><b>BİY.9.1.3</b> Bilimsel araştırmaların bilim etiğine uygunluğu ile ilgili bilgi toplayabilme<br>a) Uygunluğu tespit edebilmek için kullanacağı araçları belirler · b) Belirlediği araçları kullanarak bilgilere ulaşır · c) Ulaştığı bilgileri doğrular · ç) Ulaştığı bilgileri kaydeder.</p>
    <p style="font-size:14px;color:var(--ink2)">Fen lisesi zorunlu (*) zenginleştirme uygulaması 1 bu hafta karşılanır: bilim etiğine uymayan örnek durumların (1962 Nobel'de Rosalind Franklin'e yer verilmemesi, HeLa hücreleri vb.) çözümlenmesi. Etkinlik kutusu 5. sekmede.</p>
  </div>
  <div class="card">
    <p><b>Plan (yaklaşık 80 dk, 2 ders saati):</b> Neden ve hatırlatma (10 dk) → konu: bilim etiğinin alanları ve dört vaka (30 dk) → etkileşim: vaka değerlendirici, yazarlık terazisi, faz tasarlayıcı, kaynak doğrulama (20 dk) → çözümlü örnekler (10 dk) → kendini sına (10 dk). Fen lisesi uygulaması (*) bir sonraki derse ya da ev çalışmasına taşan bir grup etkinliğidir.</p>
    <p>Birinci haftada bilim etiğinin temel ilkelerini (dürüstlük, bilgilendirilmiş onam, 3R, çevreye saygı, şeffaflık) tanımış ve kısa senaryolarda karar vermiştik. Bu hafta bir adım ileri gidiyoruz: gerçek, tarihî vakaları inceleyip <b>bir araştırmanın etiğe uygunluğunu nasıl araştıracağımızı</b> öğreniyoruz. Hangi soruları soracağız (kontrol listesi)? Bilgiyi nereden bulacağız? Kaynak güvenilir mi, bilgi doğru mu? Bulduklarımızı nasıl kaydedeceğiz?</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Franklin'in 1962 Nobel'inde yer almaması bir etik ihlal miydi, yoksa bir kuralın sonucu mu? Bu ikisini birbirinden ayırmak için hangi bilgilere, hangi kaynaklardan ulaşman gerekir? Cevap 3. ve 6. sekmede.</div>
  <div class="box warn"><div class="t">Saygılı dil</div>Bu haftaki vakalar gerçek insanların yaşamlarıyla ilgilidir. Onları tartışırken kişileri değil eylemleri ve kararları değerlendiririz; olguyu yorumdan ayırırız; ailelerin ve toplulukların duyarlılıklarını gözetiriz. Emin olmadığımız bir ayrıntıyı "kesin" diye yazmayız: bu da bilim etiğinin bir parçasıdır.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Tema 1 · Yaşam → bilim etiği)</div>Bilim etiğinin üç alanını (araştırmaya katılan insanlar; deney hayvanları ve çevre; bilimsel dürüstlük ve emeğin tanınması) ve temel belgeleri (Nürnberg Kodu 1947, Helsinki Bildirgesi 1964, 3R ilkeleri) açıklamak · Franklin ve 1962 Nobel, HeLa hücreleri, aşı araştırmaları ve salgında etik vakalarını bir kontrol listesiyle çözümlemek · bir araştırmanın etiğe uygunluğunu belirlemek için kullanılacak araçları seçmek (a) · bu araçlarla bilgiye ulaşmak (b) · bilgiyi birden çok bağımsız ve güvenilir kaynakla doğrulamak (c) · ulaşılan bilgiyi kaynakça ve doğrulama tablosuyla kaydetmek (ç).</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen hafta: dönüm noktaları ve bilimin doğası</b><p>DNA'nın ikili sarmal yapısının bulunması (1953) ve aşıların geliştirilmesi biyolojinin dönüm noktalarındandır. Bilimsel bilgi kanıta dayanır, yeni kanıtlarla değişebilir; sonuçlar hakem değerlendirmesinden geçer ve başka ekiplerce tekrarlanabilmelidir. Bu hafta aynı dönüm noktalarının "arka planına" bakıyoruz: o buluşlara giden yolda kimin emeği nasıl kullanıldı, kimin onamı alındı?</p></div>
    <div class="card"><b>2 hafta önce: biyoçeşitliliğin korunması</b><p>Doğada gözlem yaparken bitki koparılmaz, yuva bozulmaz; akvaryum balıkları ve kaplumbağalar asla göle ya da dereye bırakılmaz, çünkü yabancı türler istilacı olabilir. Bu kurallar, birinci haftada gördüğümüz "çevreye saygı" ilkesinin uygulamasıdır: bir araştırma ya da proje, kullandığı canlıların sonrasını da planlamalıdır.</p></div>
    <div class="card"><b>1. haftadan: bilim etiğinin ilkeleri</b><p>Dürüstlük (veri uydurulmaz, seçilmez, çalınmaz), bilgilendirilmiş onam (katılımcı riski bilir, gönüllü katılır, istediğinde ayrılır), hayvan refahı (3R: yerine koyma, azaltma, iyileştirme), çevreye saygı, şeffaflık ve hakemlik. Bu hafta bu ilkeleri bir <b>kontrol listesine</b> dönüştürüp gerçek vakalara uyguluyoruz.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Fizik ve kimya laboratuvar raporlarında ölçümü olduğu gibi yazmak, beklenmeyen sonucu silmemek ve kaynak göstermek aynı dürüstlük ilkesidir. Türkçe ve tarih derslerindeki kaynakça yazımı ve birincil/ikincil kaynak ayrımı, bu haftanın "kaydetme" ve "doğrulama" adımlarında doğrudan kullanılacak.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Bilim etiği: neyi korur?</h3>
  <p><b>Bilim etiği</b>, bir araştırmanın planlanmasından yayımlanmasına kadar her aşamada uyulan dürüstlük, saygı ve sorumluluk ilkeleridir. Üç alanı korur:</p>
  <table>
    <tr><th>Alan</th><th>Temel ilkeler</th><th>İhlal örneği</th></tr>
    <tr><td><b>Araştırmaya katılan insanlar</b></td><td>Bilgilendirilmiş onam ve gönüllülük (istediği an ayrılabilme), etik kurul onayı, risk–yarar dengesi, savunmasız grupların ek korunması, gizlilik</td><td>Bir doku örneğini sahibine sormadan araştırmada kullanmak; katılımcıya plasebo alabileceğini söylememek</td></tr>
    <tr><td><b>Deney hayvanları ve çevre</b></td><td>3R: Yerine koyma (Replacement), Azaltma (Reduction), İyileştirme (Refinement); hayvan deneyleri etik kurulu onayı; habitata ve türlere zarar vermeme</td><td>Gereğinden fazla hayvan kullanmak; ağrıyı azaltacak önlemi almamak</td></tr>
    <tr><td><b>Bilimsel dürüstlük ve emeğin tanınması</b></td><td>Verinin olduğu gibi raporlanması; katkının yazarlık, teşekkür ya da atıfla tanınması; başkasının verisinin izinle kullanılması; çıkar çatışmasının açıklanması</td><td>Veri uydurmak ya da çarpıtmak; başkasının metnini kaynaksız kullanmak; katkısı olmayanı yazar yapmak</td></tr>
  </table>
  <p><b>Bilgi:</b> Bugünkü ilkeler, geçmişte yaşanan ağır ihlallere verilen tepkilerle biçimlendi. En sık başvurulan belgeler:</p>
  <table>
    <tr><th>Belge / ilke</th><th>Ne zaman, kim?</th><th>Ne getirdi?</th></tr>
    <tr><td><b>Nürnberg Kodu</b></td><td>1947; İkinci Dünya Savaşı'nda toplama kamplarındaki tutsaklar üzerinde rızaları alınmadan yapılan deneylerin yargılandığı Nürnberg Hekimler Davası'nın sonunda</td><td>İnsan üzerinde araştırmanın ilk koşulu <b>gönüllü onamdır</b>; katılımcı istediği an çalışmadan ayrılabilir; gereksiz acı ve zarardan kaçınılır.</td></tr>
    <tr><td><b>Helsinki Bildirgesi</b></td><td>1964; Dünya Tabip Birliği (Helsinki'de kabul edildi, sonraki yıllarda birçok kez güncellendi)</td><td>Hekimlerin yürüttüğü insan araştırmaları için ilkeler: araştırma planının bağımsız bir <b>etik kurulca</b> önceden incelenmesi, risklerin yararlarla dengelenmesi, savunmasız grupların korunması, plasebo kullanımına sınırlar.</td></tr>
    <tr><td><b>3R ilkeleri</b></td><td>1959; William Russell ve Rex Burch</td><td>Hayvan deneylerinde mümkünse başka yöntem (hücre kültürü, bilgisayar modeli), mümkün olan en az sayıda hayvan, en az acı veren yöntem.</td></tr>
    <tr><td><b>Etik kurullar</b></td><td>Günümüzde araştırma yapılan kurumlarda</td><td>Türkiye'de insan katılımcılı ilaç ve aşı araştırmaları etik kurul onayı ve Türkiye İlaç ve Tıbbi Cihaz Kurumu (TİTCK) izniyle; hayvan deneyleri yerel etik kurulu onayıyla yapılır.</td></tr>
  </table>
  <div class="grid2">
    <div class="card"><b>Bilimsel yanıltma: üç ağır ihlal</b><p><b>Uydurma:</b> hiç yapılmamış ölçüm ya da deney sonucu üretmek. <b>Çarpıtma:</b> gerçek veriyi değiştirmek, işine gelmeyen ölçümü atmak, görselleri oynamak. <b>İntihal:</b> başkasının fikrini, verisini, metnini ya da görselini kaynak göstermeden kendi işi gibi sunmak. Hatalı ya da etik dışı olduğu anlaşılan makaleler dergi tarafından <b>geri çekilir</b>; makale silinmez, "geri çekildi" bildirimiyle kalır ki okur uyarılsın.</p></div>
    <div class="card"><b>Yazarlık ve atıf</b><p>Bir makalenin <b>yazarı</b>, araştırmaya önemli bilimsel katkı vermiş (fikir, tasarım, veri, analiz, yorum), yazıma ya da gözden geçirmeye katılmış ve sonuçların sorumluluğunu üstlenmiş kişidir. Bilimsel karara katılmadan destek verenler <b>teşekkür</b> bölümünde anılır. Daha önce yayımlanmış bir çalışmadan yararlanılırsa ona <b>atıf</b> yapılır (kaynakça). Katkısı olmayanı yazar yapmak ("hediye yazarlık") ya da katkı vereni yok saymak emeğin tanınması ilkesine aykırıdır.</p></div>
    <div class="card"><b>Çıkar çatışması</b><p>Araştırmacının, sonucun yönünden para, iş ya da başka bir yarar sağlayabileceği durumdur. Çıkar çatışması tek başına ihlal değildir; <b>açıklanmaması</b> ihlaldir. Okur, sonucu değerlendirirken araştırmayı kimin desteklediğini bilmelidir.</p></div>
    <div class="card"><b>Dönemin kuralları ve bugünün ilkeleri</b><p>Geçmişteki bir vakayı çözümlerken iki şeyi birlikte kaydederiz: o dönemde hangi kurallar geçerliydi ve bugünkü ilkelere göre hangi sorunlar görülür? "O zaman yasaldı, sorun yok" demek de, dönemin koşullarını hiç anmadan yargılamak da eksik bir çözümlemedir. İlkeler, tam da bu vakalar sayesinde gelişti.</p></div>
  </div>

  <h3>3.2 Vaka 1: Rosalind Franklin, Fotoğraf 51 ve 1962 Nobel</h3>
  <table>
    <tr><th>Yıl</th><th>Olay</th></tr>
    <tr><td>1951</td><td>Kimyager ve kristalograf Rosalind Franklin, Londra'daki King's College'da DNA liflerinin X-ışını kırınım çalışmalarına başlar. Aynı kurumda Maurice Wilkins de DNA üzerinde çalışmaktadır.</td></tr>
    <tr><td>1952</td><td>Franklin ve doktora öğrencisi Raymond Gosling, DNA'nın sarmal yapısına işaret eden çok net bir kırınım fotoğrafı elde eder: <b>Fotoğraf 51</b>.</td></tr>
    <tr><td>Ocak 1953</td><td>Wilkins, Fotoğraf 51'i <b>Franklin'in haberi ve izni olmadan</b>, Cambridge'de Crick ile model kurmaya çalışan James Watson'a gösterir.</td></tr>
    <tr><td>Nisan 1953</td><td>Watson ve Crick ikili sarmal modelini <em>Nature</em> dergisinde yayımlar. Aynı sayıda Wilkins ve çalışma arkadaşlarının ve Franklin ile Gosling'in kırınım verilerini sunan makaleleri de yer alır. Watson ve Crick'in makalesinde, King's College'daki araştırmacıların yayımlanmamış sonuçlarından haberdar olmanın kendilerini teşvik ettiğini belirten kısa bir teşekkür cümlesi vardır; bu verilerin modele katkısı açıkça yazılmamıştır.</td></tr>
    <tr><td>1958</td><td>Franklin, 37 yaşında kanserden hayatını kaybeder.</td></tr>
    <tr><td>1962</td><td>Nobel Fizyoloji veya Tıp Ödülü Watson, Crick ve Wilkins'e verilir.</td></tr>
  </table>
  <p><b>Bilgi:</b> Nobel ödülü bir dalda en fazla üç kişiye verilir ve kural olarak ölümünden sonra verilmez. Franklin ödül verildiğinde dört yıl önce ölmüş olduğu için aday olamazdı.</p>
  <div class="box warn"><div class="t">Kural mı, ihlal mi?</div>"Franklin'e Nobel verilmedi" bir <b>olgudur</b> ve nedeni Nobel kurallarıdır; bu tek başına bir etik ihlal değildir. Etik tartışma başka bir yerdedir: (1) yayımlanmamış bir verinin, sahibinin bilgisi ve izni olmadan başkasıyla paylaşılması (<b>veri paylaşım izni</b>), (2) bu verinin modele katkısının yayında açıkça belirtilmemesi (<b>emeğin tanınması ve atıf</b>). Bugün bilim insanları yayımlanmamış veriyi ancak sahibinin izniyle kullanır; katkı yazarlıkla ya da açık atıfla tanınır. Olayın ayrıntılarını (kim, neyi, ne zaman gördü) tarihçiler mektuplar ve arşiv belgeleriyle hâlâ inceliyor: bu, tek bir kaynağa değil birden çok kaynağa dayanmanın neden gerekli olduğunun iyi bir örneğidir.</div>

  <h3>3.3 Vaka 2: HeLa hücreleri ve Henrietta Lacks</h3>
  <p>1951'de ABD'nin Baltimore kentindeki Johns Hopkins Hastanesi'nde rahim ağzı kanseri tedavisi gören Henrietta Lacks'tan, tedavi sırasında tümörden doku örneği alındı ve <b>bilgisi ve onamı alınmadan</b> hastanedeki araştırmacılara verildi. Bu hücreler laboratuvarda sürekli bölünerek çoğalmayı sürdürdü: laboratuvarda sürekli çoğalan <b>ilk insan hücre hattı</b> oldu ve adının ve soyadının ilk iki harfinden <b>HeLa</b> adını aldı. Henrietta Lacks aynı yıl 31 yaşında hayatını kaybetti.</p>
  <div class="grid2">
    <div class="card"><b>Bilimsel yarar</b><p>HeLa hücreleri dünyanın dört bir yanındaki laboratuvarlara dağıtıldı; çocuk felci aşısının denenmesi başta olmak üzere kanser, virüs ve genetik araştırmalarında kullanıldı. Hücre kültürleri bazı deneylerde hayvan kullanımının yerine de geçebilir (3R: yerine koyma).</p></div>
    <div class="card"><b>Etik sorunlar</b><p><b>Onam:</b> Doku, hastanın bilgisi ve onamı olmadan araştırmaya verildi. <b>Bilgilendirme:</b> Aile, hücrelerin varlığını ancak yıllar sonra, 1970'lerde öğrendi. <b>Gizlilik:</b> Hastanın adı ve tıbbi bilgileri kamuya yayıldı. <b>Yararın paylaşımı:</b> Hücreler ticari olarak da satıldı; aile bundan pay almadı.</p></div>
    <div class="card"><b>Dönemin kuralları</b><p>1951'de hastadan alınan dokunun araştırmada kullanılması için onam alınması yasal bir zorunluluk değildi ve bugünkü gibi bir etik kurul düzeni yoktu. Bu, yaşananı bugünkü ilkelere göre sorunlu saymamıza engel değildir; ama çözümlemede dönemin koşulları da kaydedilir.</p></div>
    <div class="card"><b>2013: genom verisi ve gizlilik</b><p>2013'te HeLa hücrelerinin genom dizisi yayımlandığında, bu verinin Lacks ailesinin yaşayan üyelerinin genetik bilgisi hakkında da ipucu verebileceği tartışıldı. Aynı yıl aile ile ABD Ulusal Sağlık Enstitüleri (NIH) arasında bir anlaşma yapıldı: HeLa genom verisine erişim başvuruyla ve aileden temsilcilerin de yer aldığı bir kurulun değerlendirmesiyle sağlanacaktı.</p></div>
  </div>
  <div class="box warn"><div class="t">Tuzak: "Çok yararlı oldu, öyleyse sorun yok"</div>Bir araştırmanın büyük yarar sağlaması onamın yerine geçmez. Etik çözümlemede yarar ve hak ihlali ayrı ayrı yazılır: HeLa hücreleri hem tıbbın en önemli araçlarından biridir, hem de onam, bilgilendirme ve gizlilik ilkelerinin neden gerekli olduğunu gösteren bir vakadır.</div>

  <h3>3.4 Vaka 3: Aşı araştırmalarında etik</h3>
  <p>Bir aşı, insanlarda kullanılmadan önce aşamalı olarak denenir. Aşının vücutta nasıl bağışıklık oluşturduğu 11. sınıf konusudur; burada yalnız araştırma sürecinin <b>etik</b> yönünü ele alıyoruz.</p>
  <table>
    <tr><th>Aşama</th><th>Kimlerle?</th><th>Temel soru</th><th>Etik odak</th></tr>
    <tr><td><b>Klinik öncesi</b></td><td>Hücre kültürleri ve deney hayvanları</td><td>İnsanda denemeye değecek kadar güvenli ve umut verici mi?</td><td>3R, hayvan deneyleri etik kurulu</td></tr>
    <tr><td><b>Faz 1</b></td><td>Onlarca sağlıklı yetişkin gönüllü</td><td>Güvenli mi, hangi doz uygun?</td><td>Riskin en az bilindiği aşama: küçük grup, sıkı izleme</td></tr>
    <tr><td><b>Faz 2</b></td><td>Yüzlerce gönüllü</td><td>Güvenlik ve doz; beklenen etkiye ilişkin ilk veriler</td><td>Gruplar genişler; her gönüllüden yeniden onam</td></tr>
    <tr><td><b>Faz 3</b></td><td>Binlerce, çoğu zaman on binlerce gönüllü</td><td>Hastalığa karşı koruyor mu? Daha seyrek yan etkiler var mı?</td><td>Rastgele gruplar, plasebo ya da onaylı bir aşıyla karşılaştırma, bağımsız veri izleme kurulu</td></tr>
    <tr><td><b>Ruhsat ve Faz 4</b></td><td>Aşıyı kullanan toplum</td><td>Çok nadir yan etkiler, uzun dönem güvenlik</td><td>Şeffaf raporlama, yan etki bildirim sistemleri</td></tr>
  </table>
  <div class="grid2">
    <div class="card"><b>Bilgilendirilmiş onam ve gönüllülük</b><p>Gönüllü; araştırmanın amacını, olası riskleri ve yararları, plasebo grubuna düşebileceğini ve istediği an hiçbir cezaya uğramadan ayrılabileceğini anlayarak, baskı altında olmadan karar verir. Onam yazılıdır, anlaşılır dille hazırlanır ve gönüllüye soru sorma ve düşünme süresi tanınır.</p></div>
    <div class="card"><b>Plasebo tartışması</b><p><b>Plasebo</b>, görünüşte aşıya benzeyen ama etkisi olmayan bir uygulamadır (ör. tuzlu su). Gönüllüler gruplara kurayla ayrılır; çift kör çalışmada ne gönüllü ne araştırmacı kimin ne aldığını bilir. Hastalığın onaylı ve etkili bir aşısı yoksa plasebo kullanımı genellikle kabul edilir. Etkili bir aşı zaten varsa kontrol grubunu ondan yoksun bırakmak tartışmalıdır; yeni aşı çoğunlukla onaylı aşıyla karşılaştırılır.</p></div>
    <div class="card"><b>Savunmasız gruplar</b><p>Çocuklar, gebeler, karar verme yeterliği kısıtlı kişiler, hükümlüler ya da ekonomik baskı altındakiler ek koruma gerektirir. Çocuklarla yapılan çalışmalar genellikle yetişkinlerde güvenlik verisi elde edildikten sonra yapılır; velinin onamı ve çocuğun yaşına uygun bilgilendirilip kendi rızasını vermesi gerekir.</p></div>
    <div class="card"><b>Bir ihlal örneği: 1998'de yayımlanan, 2010'da geri çekilen makale</b><p>1998'de <em>The Lancet</em> dergisinde, Andrew Wakefield ve arkadaşlarının 12 çocuğu kapsayan makalesi kızamık-kabakulak-kızamıkçık (KKK) aşısı ile otizm arasında bağ olabileceğini ileri sürdü. Sonraki incelemelerde çocuklara etik kurul onayı olmadan gereksiz girişimsel işlemler uygulandığı, çocukların tıbbi bilgilerinin makalede değiştirilmiş biçimde sunulduğu ve aşı üreticilerine karşı yürütülen bir dava sürecinden alınan finansmanın açıklanmadığı ortaya çıktı. Dergi makaleyi 2010'da geri çekti. Milyonlarca çocuğu kapsayan sonraki geniş çalışmalar aşı ile otizm arasında bağ bulmadı. Bu arada bazı ülkelerde aşılanma oranları düştü ve kızamık vakaları arttı: bilimsel yanıltmanın zararı makalenin geri çekilmesiyle sona ermez.</p></div>
  </div>

  <h3>3.5 Vaka 4: Acil durumlarda (salgında) etik</h3>
  <p>Bir salgında hem hızlı hem güvenli olmak gerekir. COVID-19 salgını (2020-2021) bu dengenin bütün yönlerini gösterdi.</p>
  <div class="grid2">
    <div class="card"><b>Hız ile güvenlik dengesi</b><p>Araştırma süresi şu yollarla kısaltılabilir: önceki yılların araştırmalarından yararlanmak, finansmanı ve izin süreçlerini öncelikli yürütmek, aşamaları <b>örtüştürmek</b> (bir sonrakine, öncekinin güvenlik verisi bağımsız kurulca incelenince geçmek), üretime riski göze alarak önceden başlamak. Kısaltılamayan şey güvenlik ölçütleridir: aşamalar <b>atlanmaz</b>.</p></div>
    <div class="card"><b>Acil kullanım onayı</b><p>Normal ruhsat sürecinin tamamlanmasını beklemeden, eldeki verilerle yararın riskten büyük olduğu görüldüğünde bağımsız düzenleyici kurumların verdiği geçici izindir. COVID-19 aşılarına 2020'nin sonunda, binlerce gönüllüyle yapılan faz 3 çalışmalarının ara sonuçları değerlendirildikten sonra bazı ülkelerde acil kullanım onayları verildi; güvenlik izlemesi sonrasında da sürdü.</p></div>
    <div class="card"><b>Veri şeffaflığı</b><p>Yeni koronavirüsün genom dizisi Ocak 2020'de araştırmacılar tarafından herkese açık paylaşıldı; bu, aşı ve test geliştirmeyi hızlandırdı. Pek çok sonuç önce <b>ön baskı</b> olarak, yani hakem değerlendirmesinden geçmeden paylaşıldı. Hızlı paylaşım yararlıdır ama doğrulanmamış sonuçlar kesin bilgi gibi sunulursa yanlış kararlara yol açabilir. Haziran 2020'de iki büyük tıp dergisi (<em>The Lancet</em> ve <em>The New England Journal of Medicine</em>), bir şirketin hasta veri tabanına dayanan COVID-19 makalelerini, verilerin varlığı bağımsız olarak doğrulanamadığı için geri çekti.</p></div>
    <div class="card"><b>Adil dağıtım</b><p>İlk aylarda dozlar sınırlıydı. Öncelik genellikle hastalığa en çok maruz kalanlara ve ağır hastalık riski en yüksek olanlara (sağlık çalışanları, yaşlılar, kronik hastalığı olanlar) verildi. Ülkeler arasında da eşitsizlik oluştu; COVAX gibi uluslararası girişimler aşıların daha adil dağıtılmasını amaçladı. Acil durum, bilgilendirilmiş onamı ve şeffaflığı askıya almaz.</p></div>
  </div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div><b>Belmont Raporu (1979, ABD):</b> İnsan araştırmalarını üç ilkede toplar: kişilere saygı (onam, özerklik), yararlılık (zararı en aza, yararı en çoğa indirme) ve adalet (yüklerin ve yararların hakkaniyetle paylaşılması). Bugün pek çok ülkedeki etik kurulların kullandığı çerçeveyi etkilemiştir. <b>Nadir yan etkiler ve gönüllü sayısı:</b> 10 000 kişiden birinde görülen bir yan etkinin, n kişilik bir grupta en az bir kez görülme olasılığı 1 − (1 − 1/10 000)<sup>n</sup> ile hesaplanır. n = 3000 için yaklaşık 0,26; n = 30 000 için yaklaşık 0,95'tir. Bu yüzden faz 3 büyük tutulur ve çok nadir yan etkiler ancak ruhsattan sonra milyonlarca kişinin izlendiği faz 4'te ortaya çıkabilir.</div>

  <h3>3.6 Bilgi toplama: araç seç, ulaş, doğrula, kaydet</h3>
  <p>BİY.9.1.3'ün dört adımı, bir dedektifin çalışma düzenine benzer. <b>(a) Araçları belirle:</b> Ne soracağını (kontrol listesi) ve nereye bakacağını (kaynak türleri) önceden seç. <b>(b) Bilgiye ulaş:</b> Kütüphane, akademik arama motorları, kurumların resmî siteleri, derginin geri çekme bildirimleri, arşivler. <b>(c) Doğrula:</b> Her önemli olguyu en az iki bağımsız ve güvenilir kaynakla karşılaştır; mümkünse birincil kaynağa git. <b>(ç) Kaydet:</b> Kaynakçayı ve hangi bilgiyi hangi kaynakla doğruladığını yaz.</p>
  <table>
    <tr><th>Vaka analiz formu (kontrol listesi)</th><th>Ne ararım?</th><th>Nereden doğrularım?</th></tr>
    <tr><td>1. Bilgilendirilmiş onam ve gönüllülük</td><td>Katılımcı amacı, riskleri, plaseboyu biliyor muydu? Baskı var mıydı? İstediğinde ayrılabiliyor muydu?</td><td>Onam formu, makalenin yöntem bölümü</td></tr>
    <tr><td>2. Etik kurul onayı</td><td>Onay var mı, çalışma başlamadan mı alındı, onaylanan plana uyuldu mu?</td><td>Onay numarası, kayıtlı araştırma planı (protokol)</td></tr>
    <tr><td>3. Risk–yarar, katılımcının korunması</td><td>Riskler en aza indirildi mi? Savunmasız gruplar korundu mu?</td><td>Protokol, veri izleme kurulu raporları</td></tr>
    <tr><td>4. Gizlilik</td><td>Kimlik bilgileri korunuyor mu? Veri kimlerle paylaşılıyor?</td><td>Veri yönetim planı, kurum açıklamaları</td></tr>
    <tr><td>5. Hayvan refahı (3R) ve çevre</td><td>Başka yöntem var mıydı? Hayvan sayısı gerekçeli mi? Acı azaltıldı mı?</td><td>Hayvan deneyleri etik kurulu kararı, yöntem bölümü</td></tr>
    <tr><td>6. Emeğin tanınması</td><td>Katkı verenler yazarlık, teşekkür ya da atıfla tanındı mı? Başkasının verisi izinle mi kullanıldı?</td><td>Yazar katkı beyanı, kaynakça, arşiv belgeleri</td></tr>
    <tr><td>7. Veri dürüstlüğü</td><td>Uydurma, çarpıtma ya da intihal belirtisi var mı? Makale geri çekildi mi?</td><td>Derginin düzeltme ve geri çekme bildirimleri, bağımsız tekrar çalışmaları</td></tr>
    <tr><td>8. Çıkar çatışması</td><td>Fon kaynağı ve ilişkiler açıklandı mı?</td><td>Makalenin beyan bölümü</td></tr>
  </table>
  <div class="grid2">
    <div class="card"><b>Kaynak türleri</b><p><b>Birincil kaynak:</b> olaya en yakın belge: özgün araştırma makalesi, resmî tüzük ya da kurum açıklaması, arşiv belgesi, mektup. <b>İkincil kaynak:</b> birincil kaynakları inceleyip yorumlayan çalışma: derleme makale, bilim tarihi kitabı, ders kitabı, ansiklopedi. Haber, blog ve sosyal medya paylaşımları ancak dayandıkları birincil kaynağa ulaşılabiliyorsa işe yarar: iddianın izini kaynağına kadar sür.</p></div>
    <div class="card"><b>Güvenilirlik ölçütleri</b><p><b>Yazar ve kurum</b> belli mi, konunun uzmanı mı? <b>Kanıt</b> ve kaynak gösteriyor mu? <b>Denetim:</b> hakem ya da editör değerlendirmesinden geçti mi; ön baskı mı? <b>Tarih:</b> ne zaman yazıldı, bilgi güncel mi? <b>Amaç ve çıkar:</b> bir ürün mü satıyor, bir tarafı mı savunuyor? <b>Tutarlılık:</b> öteki güvenilir kaynaklarla ve bilinen olgularla çelişiyor mu? Bir paylaşımın çok beğenilmesi güvenilirlik ölçütü değildir.</p></div>
  </div>
  <p><b>Bilgi:</b> Doğrulama, bir iddiayı "onaylamak" değil kanıtla <b>sınamaktır</b>: sonuç "doğrulandı", "çürütüldü" ya da "doğrulanamadı" olabilir. Doğrulanamayan bilgi kesin gibi yazılmaz; "tek kaynak" ya da "doğrulanamadı" notuyla kaydedilir. Kayıt için örnek bir doğrulama tablosu:</p>
  <table>
    <tr><th>İddia</th><th>Kaynak 1</th><th>Kaynak 2</th><th>Sonuç</th></tr>
    <tr><td>HeLa hücreleri 1951'de onam alınmadan alındı.</td><td>NIH'nin 2013 açıklaması (birincil)</td><td>Hakemli bir bilim tarihi makalesi (ikincil)</td><td>Doğrulandı</td></tr>
    <tr><td>1962 Nobel'i Watson, Crick ve Wilkins aldı.</td><td>Nobel Vakfı resmî sayfası (birincil)</td><td>Bir bilim tarihi kitabı (ikincil)</td><td>Doğrulandı</td></tr>
    <tr><td>"KKK aşısı otizme yol açar."</td><td>Geri çekme bildirimi (1998 makalesi, 2010)</td><td>Geniş, hakemli çalışmalar</td><td>Çürütüldü</td></tr>
  </table>
  <p style="font-size:14px;color:var(--ink2)">Kaynakça öğeleri: yazar ya da kurum, yıl, başlık, yayın yeri (dergi adı, cilt, sayfa) ya da internet adresi ve internet kaynakları için erişim tarihi. Başkasının cümlesi tırnak içinde ve kaynağıyla verilir; geri kalan metin kendi cümlelerinle yazılır.</p>
  <div class="sim">
    <h3>Etik kontrol listesi: vaka değerlendirici</h3>
    <div class="hint">Üstteki düğmelerden bir vaka seç ve metni oku. Kontrol listesindeki sekiz maddeden, bu vakada ilkesinin çiğnendiğini düşündüklerini işaretle, sonra "Değerlendir"e dokun. Geri bildirim her madde için gerekçeyi, "koşullu" maddeleri (iki cevabın da kabul edildiği tartışmalı noktaları) ve vakayı doğrulamak için hangi kaynaklara bakılacağını gösterir. Dört vaka tarihî, üçü kurgusaldır; kurgusal vakalardan biri etik kurala uygun bir araştırmadır.</div>
    <div class="ctrl" id="evCases"></div>
    <div class="card" id="evText" style="margin:8px 0"></div>
    <div class="ctrl" id="evList" style="flex-direction:column;align-items:flex-start;gap:4px"></div>
    <div class="ctrl"><button id="evGo">Değerlendir</button><button id="evClr" class="alt">İşaretleri temizle</button></div>
    <div class="readout" id="evOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir kontrol listesinin, vakaları aynı sorularla ve hiçbir maddeyi atlamadan incelemeyi sağlayan bir <b>bilgi toplama aracı</b> olduğunu (BİY.9.1.3 a). Her vakada her ilke çiğnenmez: Franklin vakasının sorunu emeğin tanınması ve veri izni, HeLa vakasının sorunu onam ve gizlilik, 1998 makalesinin sorunu etik kurul, risk, veri dürüstlüğü ve çıkar çatışmasıdır. Etik kurala uygun kurgusal vakada hiçbir maddeyi işaretlememek doğru cevaptır. "Koşullu" maddeler, bir değerlendirmenin bazen kanıt ve tartışma gerektirdiğini; her vakanın sonundaki "Doğrulamak için" satırı da çözümlemenin bir kaynakla doğrulanmadan bitmediğini gösterir.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşama geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamda bilim etiği</h2>
  <div class="card"><h3 style="margin-top:0">1 · Ödevde yapay zekâ ve kaynak: intihal ve uydurma kaynak</h3>
    <p><b>Durum:</b> Bir öğrenci, bilim etiği ödevi için bir yapay zekâ sohbet aracından HeLa hücreleri hakkında bir paragraf ve beş maddelik bir "kaynakça" alıyor; paragrafı olduğu gibi ödevine koymayı düşünüyor.</p>
    <p><b>Kavramla bağ:</b> İntihal; kaynak doğrulama (BİY.9.1.3 c) ve kayıt (ç).</p>
    <p><b>Analiz:</b> Yapay zekâ araçları akıcı ama yanlış bilgi, hatta hiç var olmayan kaynaklar üretebilir. Her kaynağın gerçekten var olup olmadığı (yazar, yıl, başlık, dergi) kütüphane kataloğunda ya da akademik bir arama motorunda aranır. Olgular (1951, onam alınmadı, 2013 NIH anlaşması) en az iki bağımsız kaynakla karşılaştırılır. Başkasının ya da bir aracın ürettiği metni kendi cümlesi gibi sunmak intihaldir; öğretmen izin veriyorsa aracın kullanıldığı ödevde açıkça belirtilir.</p>
    <p><b>Sonuç:</b> Araç bir başlangıç noktası olabilir, kaynak olamaz. Ödevde kendi cümleleriyle yazılmış bir metin, gerçek kaynaklardan oluşan bir kaynakça ve hangi bilginin hangi kaynakla doğrulandığını gösteren küçük bir tablo bulunmalıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Aile grubundaki "mucize" iddia</h3>
    <p><b>Durum:</b> Bir salgın döneminde, Kocaeli'deki bir ailenin mesajlaşma grubunda "Bir bitki çayı virüsü 24 saatte öldürüyor, araştırmayla kanıtlandı" mesajı paylaşılıyor. Mesajda bir "araştırma" ekran görüntüsü var ama dergi adı ve yazarlar okunmuyor.</p>
    <p><b>Kavramla bağ:</b> Kaynağın güvenilirliği, birincil kaynak, hakem değerlendirmesi ve ön baskı; acil durumda veri şeffaflığı.</p>
    <p><b>Analiz:</b> Kontrol soruları: Araştırmanın adı, yazarları, yayımlandığı yer bulunabiliyor mu? Çalışma insanda mı, yoksa laboratuvar kabındaki hücre kültüründe mi yapıldı? Kontrol grubu var mı, kaç kişi? Hakem değerlendirmesinden geçti mi, yoksa ön baskı mı? Sağlık Bakanlığı ya da Dünya Sağlık Örgütü gibi kurumların değerlendirmesi ne diyor? Mesajı yayanın bir ürün satma çıkarı var mı? Laboratuvar kabında virüsü etkileyen pek çok madde insan vücudunda aynı etkiyi göstermez.</p>
    <p><b>Sonuç:</b> Kaynağına ulaşılamayan iddia "doğrulanmadı" sayılır ve iletilmez. Gruba iddianın kaynağını sormak ve resmî kurumların açıklamasını paylaşmak daha sorumlu bir davranıştır: salgında yanlış bilgi de bir halk sağlığı sorunudur.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Klinik araştırmaya davet: onam formunu okumak</h3>
    <p><b>Durum:</b> Bir hastanede, ailenin büyüklerinden biri yeni bir ilaç araştırmasına gönüllü olarak katılmaya davet ediliyor; eline birkaç sayfalık bir bilgilendirilmiş onam formu veriliyor. Aile formu birlikte okumak istiyor.</p>
    <p><b>Kavramla bağ:</b> Bilgilendirilmiş onam, gönüllülük, etik kurul, plasebo, gizlilik; savunmasız gruplar (yaşlılar).</p>
    <p><b>Analiz:</b> Formda aranacaklar: araştırmanın amacı ve süresi; etik kurul onayı ve Türkiye İlaç ve Tıbbi Cihaz Kurumu izni; olası riskler ve yararlar; plasebo grubuna düşme olasılığı; katılmamanın ya da ayrılmanın tedaviyi etkilemeyeceği; verilerin nasıl saklanacağı; soru ve şikâyet için iletişim bilgisi. Anlaşılmayan her terim sorulur; imza için acele ettirilmez.</p>
    <p><b>Sonuç:</b> Onam bir imza değil, anlama ve özgürce karar verme sürecidir. Soru sormak, düşünmek için süre istemek ve "hayır" demek katılımcının hakkıdır; bunlar tedavisini etkilemez.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Evde genetik test: kimin verisi?</h3>
    <p><b>Durum:</b> Bir aile, tükürük örneğiyle soy ve sağlık eğilimi bilgisi veren bir genetik test yaptırmayı düşünüyor. Kullanım koşullarında "Verileriniz araştırma amacıyla iş ortaklarımızla paylaşılabilir" yazıyor.</p>
    <p><b>Kavramla bağ:</b> Gizlilik ve onam; HeLa genom verisinin 2013'teki gizlilik tartışması.</p>
    <p><b>Analiz:</b> Bir kişinin DNA'sı anne-babası, kardeşleri ve çocuklarıyla ortak bilgiler taşır: test yaptıran kişi, akrabaları adına da bilgi paylaşmış olur. HeLa genomu 2013'te yayımlandığında aynı sorun tartışıldı ve verilere erişim bir kurulun değerlendirmesine bağlandı. Kontrol soruları: Veriler araştırmada kullanılacaksa ayrı ve açık onam isteniyor mu? Veriler silinebiliyor mu? Kimlerle paylaşılıyor? Ad yerine kod kullanılıyor mu?</p>
    <p><b>Sonuç:</b> Genetik veri en kişisel veridir ve paylaşımı geri alınamayabilir. Karar vermeden önce koşullar okunmalı, araştırmaya katılım için ayrı onam aranmalı ve aile üyeleriyle konuşulmalıdır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Kim katkı verdi? Yazarlık terazisi</h3>
    <div class="hint">Kurgusal bir araştırma ekibinin makalesi yayıma hazırlanıyor. Dokuz kişi ya da kurum araştırmaya farklı biçimlerde katkı verdi. Her biri için "Yazar", "Teşekkür", "Kaynakça" (atıf) ya da "Yer almaz" seç. Terazinin sol kefesi verilen emeği, sağ kefesi tanınmayı gösterir: emeği tanınmayan katkılar sol kefeyi, hak etmeden yazar yapılanlar sağ kefeyi ağırlaştırır. Her seçiminden sonra o katkı için ✔ ya da ✘ görürsün; puan, her katkıda <b>ilk</b> seçimine göre sayılır. Hepsini doğru yerleştirince terazi dengeye gelir.</div>
    <style>#ytWrap{background:var(--paper);z-index:5;padding:4px 0}@media(max-width:699px){#ytWrap{position:sticky;border-bottom:1px solid var(--line)}#ytWrap svg{max-height:130px}#ytOut{font-size:14px!important}}.ytfb{font-size:14px;margin-top:6px}</style>
    <div id="ytWrap"><div class="svgwrap" style="margin:0"><svg id="ytSvg" viewBox="-10 -20 380 200" role="img" aria-label="Emek ve tanınma terazisi" style="max-width:480px;margin:auto"></svg></div>
    <div class="readout" id="ytOut" style="display:block;font-size:15px;margin:4px 0 0"></div></div>
    <div id="ytList"></div>
    <div class="ctrl"><button id="ytShow" class="alt">Doğru dağılımı göster</button><button id="ytReset" class="alt">Yeniden dene</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Yazarlığın bir unvan değil, <b>bilimsel katkı ve sorumluluk</b> olduğunu. Fikir, tasarım, veri, analiz ya da yorumla katkı verip metni gözden geçirenler yazardır; bilimsel karara katılmadan destek verenler (teknisyen, dil düzeltmesi, malzeme gönderen laboratuvar) teşekkür bölümünde; daha önce yayımlanmış yöntem ve veriler kaynakçada yer alır. Katkısı olmayan yöneticiyi yazar yapmak teraziyi sağa (hak edilmemiş tanınma), katkı vereni yok saymak sola (tanınmayan emek) eğer. Franklin vakasında yayımlanmamış veri, sahibinin izni olmadan kullanıldı ve katkısı yayında açıkça belirtilmedi: terazi sol kefeye eğikti.</div>
  <div class="sim">
    <h3>Aşı araştırması faz tasarlayıcı</h3>
    <div class="hint">Bir etik kurula sunulacak kurgusal bir aşı araştırması planı hazırla. Kutuları işaretle, kontrol grubunu ve katılımcı sırasını seç, faz 3'te aşı alacak gönüllü sayısını kaydırıcıyla belirle. Gösterge planın etik uygunluğunu (0-100), altındaki çubuklar ise faz 3'ün seyrek yan etkileri yakalayabilme olasılığını gösterir. Hazır düğmelerle iki uç planı karşılaştır. Puanlar karşılaştırma içindir; gerçek etik kurullar puan değil gerekçeli karar verir.</div>
    <div class="ctrl" id="fzBtns"></div>
    <div class="ctrl" style="flex-direction:column;align-items:flex-start;gap:4px">
      <label><input type="checkbox" id="fzPre"> Klinik öncesi (hücre kültürü ve hayvan) güvenlik verisi var</label>
      <label><input type="checkbox" id="fzEk"> Etik kurul onayı çalışma başlamadan alınacak</label>
      <label><input type="checkbox" id="fzOn"> Yazılı bilgilendirilmiş onam: amaç, riskler, plasebo olasılığı</label>
      <label><input type="checkbox" id="fzAy"> Gönüllü istediği an cezasız ayrılabilir</label>
      <label><input type="checkbox" id="fzIz"> Bağımsız veri izleme kurulu var</label>
      <label><input type="checkbox" id="fzYa"> Olumsuz sonuçlar da yayımlanacak</label>
      <label><input type="checkbox" id="fzAt"> Zaman kazanmak için faz 2 atlanacak</label>
    </div>
    <div class="ctrl"><label>Kontrol grubu <select id="fzKon" style="font:inherit;font-size:14px;max-width:100%"><option value="0">Plasebo (hastalığın onaylı aşısı yok)</option><option value="1">Plasebo (onaylı etkili bir aşı zaten var)</option><option value="2">Onaylı aşıyla karşılaştırma</option></select></label></div>
    <div class="ctrl"><label>Katılımcı sırası <select id="fzSir" style="font:inherit;font-size:14px;max-width:100%"><option value="0">Önce sağlıklı yetişkinler, çocuklar sonra</option><option value="1">İlk deneme doğrudan çocuklarla</option></select></label></div>
    <div class="ctrl"><label>Faz 3'te aşı alan gönüllü <input type="range" id="fzN" min="0" max="4" step="1" value="1"><output id="fzNo">1000</output></label></div>
    <div class="svgwrap"><svg id="fzSvg" viewBox="0 0 420 120" role="img" aria-label="Etik uygunluk ve yan etki yakalama olasılığı" style="max-width:560px;margin:auto"></svg></div>
    <div class="readout" id="fzOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir etik kurulun aşı araştırması planına hangi sorularla baktığını. Klinik öncesi güvenlik verisi, etik kurul onayı, yazılı bilgilendirilmiş onam ve cezasız ayrılma hakkı vazgeçilmezdir: biri eksikse çalışma başlayamaz. Etkili bir aşı varken yalnız plasebo kullanmak, ilk denemeyi çocuklarla yapmak ya da faz 2'yi atlamak planın düzeltilmesini gerektirir. Gönüllü sayısı da etik bir konudur: modelde 10 000 kişiden birinde görülen bir yan etki, aşı alan 3000 kişide yalnız yaklaşık %26, 30 000 kişide yaklaşık %95 olasılıkla en az bir kez görülür (olasılık hesabı fen lisesi derinliğidir). Riskleri göremeyecek kadar küçük bir çalışma, gönüllüleri yararlı bilgi üretmeden riske atar.</div>
  <div class="sim">
    <h3>Kaynak doğrulama oyunu</h3>
    <div class="hint">Her turda bir iddia ve üç kaynak var. İddiayı doğrulamak ya da çürütmek için en güvenilir kaynağı seç. Geri bildirim, üç kaynağın neden güvenilir ya da güvenilmez olduğunu ve seçtiğin kaynağın raporda nasıl kaydedileceğini gösterir. Bazı iddialar doğru, bazıları yanlıştır: doğrulama, iddiayı onaylamak değil kanıtla sınamaktır.</div>
    <div id="kdBox"></div>
    <div class="ctrl"><button id="kdReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Kaynak güvenilirliğinin ölçütlerini: resmî ve birincil belge (Nobel Vakfı tüzüğü, NIH açıklaması, derginin geri çekme bildirimi), hakemli ve kontrollü çalışmalar, kaynak gösteren ikincil eserler güvenilirdir; kaynaksız paylaşımlar, çok izlenen videolar, reklam broşürleri, kurgusal anlatımlar ve tarihi uymayan yazılar doğrulama için yetersizdir. Bir iddia güvenilir kaynakla da çürütülebilir: "KKK aşısı otizme yol açar" iddiası geniş, hakemli çalışmalarla sınanmış ve desteklenmemiştir. Her doğru seçimden sonra gösterilen kayıt örneği, doğrulamanın kaydedilmeden tamamlanmadığını hatırlatır.</div>
  <div class="box life"><div class="t">Fen lisesi uygulaması (*) · Bilim etiğine uymayan bir örnek durumu çözümle</div>
    <p>Programın fen lisesi için zorunlu zenginleştirme uygulaması: bilim etiğine uymayan örnek durumların (1962 Nobel'de Rosalind Franklin'e yer verilmemesi, HeLa hücreleri vb.) çözümlenmesi. 3-4 kişilik gruplar hâlinde çalışın.</p>
    <ol class="steps">
      <li><b>Vaka seç:</b> Franklin ve 1962 Nobel, HeLa hücreleri ya da öğretmeninizin onayladığı başka bir vaka (ör. 1932-1972 yılları arasında ABD'de yürütülen Tuskegee frengi çalışması, 1998'de yayımlanıp 2010'da geri çekilen KKK makalesi).</li>
      <li><b>Araçları belirle (a):</b> 3. sekmedeki sekiz maddelik vaka analiz formu, en az bir birincil ve iki ikincil kaynak, doğrulama tablosu. Kullanacağınız arama yerlerini (kütüphane, akademik arama motoru, kurumların resmî siteleri, derginin geri çekme bildirimleri) önceden yazın.</li>
      <li><b>Bilgiye ulaş (b):</b> Vakanın zaman çizelgesini çıkarın: kim, ne zaman, ne yaptı? Dönemin kurallarını da not edin.</li>
      <li><b>Doğrula (c):</b> Her tarih ve önemli olgu için en az iki bağımsız kaynak bulun. Çelişen bilgileri silmeyin; hangi kaynağın neden daha güvenilir olduğunu yazın. Tek kaynaklı bilgiyi "tek kaynak" diye işaretleyin.</li>
      <li><b>Kaydet (ç):</b> Doldurulmuş vaka analiz formu, doğrulama tablosu ve erişim tarihli kaynakça. Alıntıları tırnakla ve kaynağıyla, geri kalanı kendi cümlelerinizle yazın.</li>
      <li><b>Sun ve tartış:</b> 5 dakikalık sunum: hangi ilkeler çiğnendi, hangileri vakayla ilgisiz, bugün aynı araştırma nasıl yapılırdı? Kişilere saygılı, sansasyondan uzak bir dil kullanın.</li>
    </ol>
    <p style="font-size:14px">Değerlendirme ölçütleri: kontrol listesinin eksiksiz uygulanması · olgu ile yorumun ayrılması · kaynakların türü ve güvenilirliğinin gerekçelendirilmesi · çelişkilerin kaydı · kaynakçanın doğruluğu · sunumun açıklığı.</p>
  </div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Vaka değerlendiricide (3. sekme) HeLa vakasında yalnız "Etik kurul onayı"nı işaretle. Neden koşullu sayılıyor; onam maddesini işaretlemezsen ne oluyor? &nbsp; 2) Yazarlık terazisinde laboratuvar yöneticisini "Yazar" yap, teknisyeni "Yer almaz" bırak. Terazi hangi yöne eğiliyor, neden? &nbsp; 3) Faz tasarlayıcıda "Etik kurala uygun plan"ı seç, sonra yalnız gönüllü sayısını önce 3000'e, sonra 1000'e indir. Etik uygunluk ve yan etki yakalama olasılığı hangi adımda nasıl değişiyor, neden? &nbsp; 4) Kaynak doğrulama oyununda HeLa turunda 2008 tarihli blog yazısı neden 2013'teki bir olayı doğrulayamaz?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Kısa vaka (kurgusal): Bir araştırma ekibi, bir hastanede tahlil için kan veren hastaların artan örneklerini, hastalara sormadan yeni bir genetik araştırmada kullanıyor ve sonuçları hastaların adlarıyla birlikte bir tabloda yayımlıyor. (a) Hangi etik ilkeler ihlal edilmiştir? (b) Çalışmanın etik kurul onayı olup olmadığını bilmiyorsan ne yaparsın?</h3>
    <ol class="steps"><li>Kontrol listesini sırayla uygula: onam → etik kurul → risk–yarar → gizlilik → 3R → emeğin tanınması → veri dürüstlüğü → çıkar çatışması.<div class="why">Liste, gözden kaçırmayı önleyen bir araçtır (BİY.9.1.3 a): her vakaya aynı sorular sorulur.</div></li><li>(a) <b>Onam:</b> Hastalar tahlil için kan verdi; örneklerin yeni bir araştırmada kullanılması için onamları alınmadı: ihlal.<div class="why">Onam amaca özgüdür: bir amaç için verilen izin başka bir amaç için verilmiş sayılmaz. HeLa vakasının özü de budur.</div></li><li>(a) <b>Gizlilik:</b> Genetik sonuçların adlarla yayımlanması: ihlal.<div class="why">Genetik sonuçlar kişinin ve akrabalarının sağlığı hakkında bilgi verir; yayında ad yerine kod kullanılır.</div></li><li>(b) Bilgi yoksa "etik kurul onayı yok" diye yazmam: makalenin yöntem bölümünde onay numarasını ararım, bulamazsam kurumdan sorarım; kayda "doğrulanamadı" yazarım.<div class="why">Doğrulanmamış bir şeyi kesin gibi yazmak da etik bir hatadır; eksik bilgi açıkça kaydedilir (BİY.9.1.3 c-ç).</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · HeLa vakası hakkında ödev hazırlayan bir öğrenci dört kaynak buluyor: (1) ABD Ulusal Sağlık Enstitüleri'nin (NIH) 2013 anlaşmasını duyuran resmî açıklaması, (2) hakemli bir dergide yayımlanmış bir bilim tarihi makalesi, (3) kaynakçası olan bir popüler bilim kitabı, (4) kaynak göstermeyen ve tarihi belli olmayan bir sosyal medya paylaşımı. (a) Kaynakları birincil ve ikincil olarak ayır. (b) Güvenilirliğe göre sırala. (c) Kayda ne yazmalı?</h3>
    <ol class="steps"><li>(a) <b>Birincil:</b> (1), olayın tarafı olan kurumun kendi belgesi. <b>İkincil:</b> (2) ve (3), başka kaynakları inceleyip yorumluyor. (4) için izi sürülebilecek bir kaynak yok.<div class="why">Birincil kaynak olaya en yakın belgedir; ikincil kaynak onu yorumlar. İkincil kaynak da değerlidir ama söylediğini birincil kaynaklara dayandırmalıdır.</div></li><li>(b) (1) ve (2) en güvenilir; sonra (3); (4) doğrulama için kullanılmaz.<div class="why">Ölçütler: yazar ve kurum belli mi, kaynak gösteriyor mu, hakem ya da editör denetiminden geçti mi, tarihi belli mi, bir çıkarı var mı? (2) hakemli, (3) yalnız editör denetimli, (4) hiçbir ölçütü karşılamıyor.</div></li><li>(c) Her kaynak için yazar ya da kurum, yıl, başlık, yayın yeri ya da internet adresi ve erişim tarihi. (4) kaynakçaya girmez; gerekiyorsa "doğrulanamadı" notuyla anılır.<div class="why">Kayıt, başkasının aynı kaynağa ulaşıp çalışmanı denetleyebilmesini sağlar: şeffaflık ilkesinin ödevdeki karşılığıdır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Franklin vakasını kontrol listesiyle çözümle. (a) Hangi maddelerde etik sorun vardır, hangilerinde yoktur? (b) "Franklin'e Nobel verilmemesi bir etik ihlaldir" ifadesini değerlendir. (c) Değerlendirmeni doğrulamak için hangi kaynaklara ulaşırsın?</h3>
    <ol class="steps"><li>(a) <b>Emeğin tanınması ve veri paylaşım izni:</b> sorun var. Yayımlanmamış Fotoğraf 51, Franklin'in haberi ve izni olmadan Watson'a gösterildi; 1953 makalesinde bu verinin modele katkısı açıkça yazılmadı. <b>Onam, gizlilik, 3R:</b> vakayla ilgisiz (insan ya da hayvan katılımcı yok). <b>Veri dürüstlüğü:</b> veriler uydurulmadı ya da çarpıtılmadı.<div class="why">Her vakada her ilke çiğnenmez; ilgisiz maddeyi "ilgisiz" diye işaretlemek de çözümlemenin parçasıdır.</div></li><li>(b) Nobel bir dalda en fazla üç kişiye ve kural olarak yalnız yaşayan kişilere verilir. Franklin 1958'de öldü, ödül 1962'de verildi. Ödülün verilmemesi tek başına ihlal değildir; etik tartışma verinin kullanılma biçimi ve katkının tanınmasıyla ilgilidir.<div class="why">Kural ile ihlali ayırmak, olguyu yorumdan ayırmaktır: "ödül verilmedi" olgudur; "haksızlık yapıldı" yorumu ancak doğru gerekçeye (veri izni, atıf) dayandırılırsa savunulabilir.</div></li><li>(c) Nobel Vakfı'nın resmî sayfası ve tüzüğü; 1953 <em>Nature</em> makaleleri (aynı sayıda Franklin ile Gosling'in makalesi de var); mektuplar, arşiv belgeleri ve bilim tarihçilerinin çalışmaları; Watson'ın 1968'de yayımlanan anı kitabı, olayın taraflarından birinin anlatımı olduğu not edilerek.<div class="why">Olayın taraflarından birinin anlatımı değerli ama tek başına yeterli değildir; bağımsız kaynaklarla karşılaştırılır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir aşı araştırması planından beş madde (kurgusal): (1) İlk deneme doğrudan 8-12 yaş çocuklarla yapılacak. (2) Onam formunda gönüllünün plasebo alabileceği yazmıyor. (3) Çalışmadan ayrılan gönüllünün o güne kadarki ulaşım masrafları ödenmeyecek. (4) Etik kurula, ilk sonuçlar alındıktan sonra başvurulacak. (5) Verileri bağımsız bir veri izleme kurulu izleyecek. Hangi maddeler sorunludur, nasıl düzeltilir?</h3>
    <ol class="steps"><li>(1) Sorunlu: ilk deneme sağlıklı yetişkinlerle yapılır; çocuklar yetişkinlerdeki güvenlik verisinden sonra, veli onamı ve çocuğun kendi rızasıyla katılır.<div class="why">Riskin en az bilindiği ilk aşamada kendi kararını verebilen yetişkinler yer alır; savunmasız gruplar ek koruma gerektirir.</div></li><li>(2) Sorunlu: plasebo olasılığı ve ne anlama geldiği forma yazılır.<div class="why">Bilgilendirilmiş onam, kararı etkileyebilecek her bilginin anlaşılır biçimde verilmesidir; eksik bilgiyle verilen onam geçerli değildir.</div></li><li>(3) Sorunlu: ayrılma cezasız olmalı, o güne kadarki masraflar ödenmelidir.<div class="why">Ayrılmayı pahalı hâle getirmek gönüllülüğe baskıdır; onam her an geri alınabilmelidir (Nürnberg Kodu'ndan beri temel ilke).</div></li><li>(4) Sorunlu: etik kurul onayı çalışma başlamadan alınır.<div class="why">Etik kurul riskleri, katılımcılar riske girmeden önce değerlendirir; sonradan alınan onay korumayı anlamsız kılar.</div></li><li>(5) Uygun.<div class="why">Bağımsız izleme, beklenmeyen bir zarar görülürse çalışmanın zamanında durdurulmasını sağlar.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir öğrenci ödevi için üç kaynak buluyor. Kaynak A (Nobel Vakfı'nın resmî sayfası): "1962 Nobel Fizyoloji veya Tıp Ödülü: Watson, Crick, Wilkins." Kaynak B (kaynaksız bir web sayfası): "Franklin 1962'deki törene katıldı ama ödülü paylaşamadı." Kaynak C (kaynakçalı bir bilim tarihi kitabı): "Franklin 1958'de, 37 yaşında öldü." (a) B'deki iddiayı başka bir kaynağa bakmadan nasıl sınarsın? (b) Doğrulama tablosunu kur. (c) Raporuna ne yazarsın?</h3>
    <ol class="steps"><li>(a) <b>Mantıksal tutarlılık:</b> C'ye göre Franklin 1958'de öldü; 1962'deki törene katılamaz. A ile C birbiriyle uyumlu, B ikisiyle de çelişiyor.<div class="why">Tarih ve sayı tutarlılığı güçlü bir doğrulama aracıdır: bir iddia, güvenilir olgularla bir arada doğru olamıyorsa reddedilir.</div></li><li>(b) "Ödül Watson, Crick ve Wilkins'e verildi": A (birincil) doğrular → ikinci bir bağımsız kaynakla doğrulandı. "Franklin 1958'de öldü": C doğrular, A'da bu bilgi yok → ikinci bir kaynak (ör. çalıştığı kurumun arşivi) aranır, bulunana dek "tek kaynak" notu. "Franklin törene katıldı": A ve C ile çelişir → çürütüldü.<div class="why">Her önemli olgu en az iki bağımsız kaynakla desteklenmelidir; tek kaynaklı bilgi notuyla kaydedilir.</div></li><li>(c) B kaynakçaya girmez. Raporda "Bazı internet kaynaklarında Franklin'in 1962 törenine katıldığı yazmaktadır; bu, 1958'deki ölümüyle çelişir" diye not düşülebilir. Kaynakçada A ve C, erişim tarihleriyle yer alır.<div class="why">Yanlış bilgiyi sessizce atlamak yerine neden reddedildiğini kaydetmek, okura da doğrulama yolunu gösterir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir salgın sırasında bir sağlık kurulu beş öneriyi tartışıyor (kurgusal): (1) Faz 2 ve faz 3 çalışmalarını örtüştürerek zaman kazanmak. (2) Faz 3'ü atlayıp aşıyı laboratuvar verisiyle dağıtmak. (3) Ara sonuçları hakem değerlendirmesi tamamlanmadan ön baskı olarak paylaşmak. (4) İlk dozları yalnız ödeme gücü yüksek gruplara vermek. (5) Gönüllülere "panik olmasınlar" diye yan etki olasılıklarını anlatmamak. Her öneriyi uygun, koşullu ya da uygun değil olarak değerlendir.</h3>
    <ol class="steps"><li>(1) <b>Koşullu uygun:</b> aşamalar örtüşebilir ama hiçbiri atlanmaz; her aşamanın güvenlik verisi bağımsız bir kurulca incelenmeden bir sonrakine geçilmez.<div class="why">Salgında zaman, aşamaları kısaltarak değil; paralel yürütme, öncelikli finansman ve hızlı izin süreçleriyle kazanılır. Güvenlik ölçütleri gevşetilmez.</div></li><li>(2) <b>Uygun değil.</b><div class="why">Hastalığa karşı koruma ve seyrek yan etkiler ancak binlerce gönüllüyle yapılan faz 3'te görülebilir; laboratuvar verisi insanda güvenliği göstermez.</div></li><li>(3) <b>Koşullu uygun:</b> "hakem değerlendirmesinden geçmemiş ön baskı" diye açıkça etiketlenir, sınırlılıklar yazılır.<div class="why">Hızlı veri paylaşımı başka ekiplerin çalışmasını hızlandırır; ama doğrulanmamış sonuç kesin bilgi gibi sunulursa yanlış kararlara yol açar.</div></li><li>(4) <b>Uygun değil:</b> öncelik, ödeme gücüne göre değil hastalığa maruz kalma ve ağır hastalık riskine göre belirlenir (sağlık çalışanları, yaşlılar, kronik hastalığı olanlar).<div class="why">Adil dağıtım: araştırmanın yararları ve yükleri toplumda hakkaniyetle paylaşılmalıdır.</div></li><li>(5) <b>Uygun değil.</b><div class="why">Acil durum bilgilendirilmiş onamı askıya almaz; riskleri saklamak hem onamı geçersiz kılar hem de toplumun bilime güvenini zedeler.</div></li></ol></div>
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
    <div class="card"><b>Bilim etiğinin alanları ve belgeleri</b>Katılımcılar (onam, gönüllülük, etik kurul, risk–yarar, savunmasız gruplar, gizlilik), hayvanlar ve çevre (3R: yerine koyma, azaltma, iyileştirme), bilimsel dürüstlük (uydurma, çarpıtma, intihal yok; yazarlık, atıf, veri izni, çıkar çatışması beyanı). Nürnberg Kodu 1947, Helsinki Bildirgesi 1964 (Dünya Tabip Birliği), 3R 1959.</div>
    <div class="card"><b>Dört vaka</b>Franklin: Fotoğraf 51 (1952) izinsiz gösterildi, 1953 modelinde katkı açıkça yazılmadı; Nobel 1962'de Watson, Crick, Wilkins'e; Franklin 1958'de öldü, ödül ölümünden sonra verilmez. HeLa: 1951, onam yok, ilk sürekli çoğalan insan hücre hattı, 2013 NIH anlaşması. Aşı: faz 1-3, onam, plasebo, savunmasız gruplar; 1998 makalesi 2010'da geri çekildi. Salgın: hız-güvenlik, acil kullanım onayı, şeffaflık, adil dağıtım.</div>
    <div class="card"><b>Araç seç ve bilgiye ulaş (a-b)</b>Sekiz maddelik vaka analiz formu; birincil kaynak (özgün makale, resmî belge, arşiv) ve ikincil kaynak (derleme, bilim tarihi kitabı); kütüphane, akademik arama motoru, kurumların resmî siteleri, geri çekme bildirimleri.</div>
    <div class="card"><b>Doğrula ve kaydet (c-ç)</b>Her önemli olgu en az iki bağımsız güvenilir kaynakla; yazar, kanıt, denetim, tarih, çıkar ve tutarlılık ölçütleri. Sonuç: doğrulandı, çürütüldü ya da doğrulanamadı. Kayıt: doğrulama tablosu + kaynakça (yazar, yıl, başlık, yayın yeri, erişim tarihi); alıntı tırnakla, gerisi kendi cümlelerinle.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Kuralı ihlalle karıştırmak: Franklin'e Nobel verilmemesinin nedeni ödülün ölümünden sonra verilmemesidir; etik tartışma verinin izinsiz kullanılması ve katkının açıkça tanınmamasıyla ilgilidir.</li>
    <li>Yararı onamın yerine koymak: "HeLa hücreleri çok yararlı oldu, öyleyse sorun yok." Yarar ve hak ihlali ayrı ayrı yazılır; büyük yarar onamsız kullanımı etik yapmaz.</li>
    <li>Geçmişi yalnız bugünün kurallarıyla yargılamak ya da tersine "o dönem yasaldı, sorun yoktu" demek: dönemin kuralları da kaydedilir, değerlendirme bugünkü ilkelere göre yapılır.</li>
    <li>Tek kaynakla yetinmek, çok paylaşılan bir iddiayı güvenilir sanmak ya da hakemsiz bir ön baskıyı kesin sonuç gibi aktarmak; geri çekilmiş bir makaleyi kaynak göstermek.</li>
    <li>Kaydı ihmal etmek: kaynakçayı ve erişim tarihini yazmamak, doğrulanamayan bilgiyi kesin gibi sunmak ya da başkasının cümlesini kaynaksız kullanmak (intihal).</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div><b>Hafta 11 · Canlıların ortak özellikleri:</b> Doğrudan ve dolaylı gözlemlenebilen canlılık özellikleri, gözlem formu ve veri kaydı (BİY.9.1.4). Bu hafta etik uygunluğu araştırmak için bir vaka analiz formu ve doğrulama tablosu kullandık; gelecek hafta çevremizdeki canlıları gözlemlemek için bir gözlem formu hazırlayıp verileri aynı özenle kaydedeceğiz. Gözlem yaparken bu haftanın ilkeleri de geçerli: canlıya zarar vermemek, ölçümü olduğu gibi yazmak.<br><b>Ara değerlendirme:</b> AD-2, Hafta 12'den sonra gelir ve H5–H12'yi kapsar.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> Bir araştırma ekibi önemli bir sonuç yayımlıyor; başka laboratuvarlar aynı yöntemle deneyi tekrarlayınca aynı sonucu elde edemiyor. Bilimin doğasına göre en uygun yorum hangisidir?","o":["Sonuç henüz güvenilir sayılmaz; yöntem ve veriler yeniden incelenmelidir","İlk yayımlanan sonuç geçerlidir; sonraki tekrar deneylerinin hiçbir önemi yoktur","Sonuç hakemli bir dergide çıktıysa kesin olarak doğrudur ve artık tartışılamaz","Araştırmacılar tanınmış kişilerse sonuç tekrarlanamasa da doğru kabul edilir"],"a":0,"e":"Bilimsel bilgi tekrarlanabilir kanıta dayanır ve yeni kanıtlarla değişebilir. Hakem değerlendirmesi hataları azaltır ama her hatayı yakalayamaz. Bu hafta: tekrarlanamayan sonuçların bir kısmı hatadan, bir kısmı ise veri uydurma ya da çarpıtmadan kaynaklanır; bu yüzden doğrulama bir etik araçtır."},
 {"s":"<span class='tag'>2 hafta önce</span> Bir okul projesinde gözlem bitince, sınıftaki akvaryumda beslenen yabancı kökenli balıkların yakındaki göle bırakılması öneriliyor. En doğru değerlendirme hangisidir?","o":["Bırakılmamalı: yabancı tür gölde istilacı olabilir; proje canlıların sonrasını da planlamalı","Bırakılmalı: balıklar doğaya dönünce özgür olur, bu da hayvan refahına en uygun seçenektir","Bırakılabilir: göl çok büyük olduğu için birkaç balığın ekosisteme hiçbir etkisi olmaz","Yalnız balıklar zehirliyse sorun olur; zehirli değillerse göle bırakılmaları uygundur"],"a":0,"e":"Doğal düşmanı olmayan yabancı bir tür yeni ortamında hızla çoğalıp yerli türlere zarar verebilir; akvaryum ve bahçe canlılarının doğaya bırakılması istilacı türlerin önemli bir giriş yoludur. Bir proje, kullandığı canlıların sonrasını da planlamalıdır (çevreye saygı)."},
 {"s":"<span class='tag'>9 hafta önce</span> Bir araştırma ekibi, bir maddenin zehirli etkisini laboratuvarda çoğaltılan insan hücre kültürlerinde deniyor ve böylece deney hayvanı kullanmıyor. Bu, 3R ilkelerinden hangisine örnektir?","o":["Yerine koyma (Replacement)","Azaltma (Reduction)","İyileştirme (Refinement)","Bilgilendirilmiş onam"],"a":0,"e":"Hayvan yerine başka bir yöntem (hücre kültürü, bilgisayar modeli) kullanmak yerine koymadır. Azaltma, aynı bilgiyi daha az hayvanla elde etmek; iyileştirme, hayvanın acısını ve stresini azaltmaktır. Bu hafta: HeLa gibi insan hücre hatları bazı deneylerde hayvan kullanımının yerine geçebilir."}]

QUIZ_L=[
 {"s":"1947'de hazırlanan Nürnberg Kodu, insan katılımcılarla yapılan araştırmalar için hangi koşulu en temel ilke olarak koymuştur?","o":["Katılımcının gönüllü onamının mutlaka alınması","Deneyin önce en az üç farklı ülkede tekrar edilmesi","Sonuçların bir bilim ödülü komitesine bildirilmesi","Araştırmanın yalnız devlet hastanelerinde yürütülmesi"],"a":0,"e":"Nürnberg Kodu, İkinci Dünya Savaşı'nda tutsaklar üzerinde rızaları alınmadan yapılan deneylerin yargılandığı davanın sonunda hazırlandı; ilk ilkesi gönüllü onamın mutlaka gerekli olduğudur. Katılımcının istediğinde çalışmadan ayrılabilmesi de kodda yer alır."},
 {"s":"Bir araştırmacının hiç yapmadığı ölçümler için veri tablosuna sayı yazması hangi bilimsel yanıltma türüdür?","o":["Uydurma","Çarpıtma","İntihal","Hediye yazarlık"],"a":0,"e":"Uydurma, var olmayan veri ya da sonuç üretmektir. Çarpıtma gerçek veriyi değiştirmek ya da işine gelmeyeni atmak; intihal başkasının fikrini, verisini ya da metnini kaynak göstermeden kendi işi gibi sunmak; hediye yazarlık ise katkısı olmayan birini yazar yapmaktır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> 1951'de rahim ağzı kanseri tedavisi gören Henrietta Lacks'tan alınan doku örneği araştırmacılara verildi; hücreler laboratuvarda sürekli çoğalan ilk insan hücre hattı (HeLa) oldu.<br>Bugünkü bilim etiği ilkelerine göre bu vakadaki temel sorun hangisidir?","o":["Doku örneğinin hastanın bilgisi ve onamı alınmadan araştırmaya verilip kullanılması","Hücrelerin yalnız hayvan deneylerinde kullanılarak 3R ilkelerinin çiğnenmiş olması","Hücrelerden hiçbir sonuç alınamadığı için kaynakların boşa harcanması","Araştırma sonuçlarının başka bir ekibin adıyla yayımlanarak intihal yapılmış olması"],"a":0,"e":"Doku, hastanın bilgisi ve onamı olmadan araştırmaya verildi; aile yıllarca bilgilendirilmedi. HeLa hücreleri insan hücreleridir ve çocuk felci aşısının denenmesi başta olmak üzere çok sayıda araştırmada büyük yarar sağladı; vakada intihal söz konusu değildir. Büyük yarar, onam eksikliğini ortadan kaldırmaz."},
 {"s":"Bir araştırmanın sonuçlarıyla ilgili aşağıdakilerden hangisi birincil kaynaktır?","o":["Araştırmayı yapan ekibin hakemli dergide yayımladığı özgün makale","Makaleyi özetleyen bir gazete haberi","Gazete haberine dayanarak yazılmış ve çok paylaşılan bir sosyal medya gönderisi","Konuyu genel hatlarıyla anlatan ve sonunda kaynakça bulunan bir ansiklopedi maddesi"],"a":0,"e":"Birincil kaynak olaya ya da araştırmaya en yakın belgedir: araştırmacıların kendi yayımladığı özgün makale. Ansiklopedi maddesi kaynakça içerse de ikincil kaynaktır; haber ve sosyal medya gönderisi ancak dayandıkları birincil kaynağa ulaşılabiliyorsa işe yarar."},
 {"tag":"bağlam","s":"Bir ilaç araştırmasında gönüllülere, çalışmadan ayrılmaları hâlinde o güne kadarki ulaşım masraflarının da ödenmeyeceği söyleniyor (kurgusal vaka). Bu uygulama en doğrudan hangi ilkeyle çelişir?","o":["Onamın gönüllü olması ve her an geri alınabilmesi","Hayvan deneylerinde azaltma (3R) ilkesinin uygulanması","Yayımlanan makalede bütün yazarların katkı beyanı vermesi","Verilerin ad yerine kodla saklanması"],"a":0,"e":"Ayrılmayı maddi bir kayba bağlamak gönüllüye baskıdır: onam baskısız verilmeli ve her an, cezasız geri alınabilmelidir (Nürnberg Kodu'ndan beri). Diğer seçenekler doğru ilkelerdir ama bu vakayla ilgili değildir."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Rosalind Franklin 1958'de öldü. 1962 Nobel Fizyoloji veya Tıp Ödülü, DNA'nın yapısıyla ilgili buluşlar için Watson, Crick ve Wilkins'e verildi. Nobel kural olarak ölümünden sonra verilmez.<br>Franklin vakasıyla ilgili hangi değerlendirme doğrudur?","o":["Ödülün verilmemesi kuraldan kaynaklanır; tartışma verisinin izinsiz paylaşımı ve katkısının tanınmasıyla ilgilidir","Franklin'e ödül verilmemesi Nobel kurallarının açıkça çiğnenmesidir; bu yüzden 1962 ödülü sonradan geçersiz sayılmıştır","Franklin'in verilerinin uydurma olduğu anlaşıldığı için ödül ona değil, modeli kuran araştırmacılara verilmiştir","Franklin'in DNA çalışmalarına hiçbir katkısı olmadığı için bu vakada tartışılacak herhangi bir etik sorun bulunmamaktadır"],"a":0,"e":"Franklin ödül verildiğinde dört yıl önce ölmüştü ve Nobel kural olarak ölümünden sonra verilmez; bu bir kuraldır, ihlal değildir. Etik tartışma, yayımlanmamış Fotoğraf 51'in onun haberi ve izni olmadan Watson'a gösterilmesi ve 1953 yayınında katkısının açıkça belirtilmemesi üzerinedir. Ödül geçersiz sayılmadı; Franklin'in verileri gerçek ve belirleyiciydi."},
 {"s":"Bir öğrenci, \"Helsinki Bildirgesi 1964'te Dünya Tabip Birliği tarafından kabul edildi\" bilgisini kaynağı belirsiz bir blogda buluyor. Bu bilgiyi doğrulamak için en uygun adım hangisidir?","o":["Dünya Tabip Birliği'nin resmî sitesini ve bağımsız bir akademik kaynağı karşılaştırmak","Blog yazısının kaç kez beğenildiğine ve paylaşıldığına bakarak bilginin yaygınlığını ölçmek","Aynı blogdaki başka yazıları da okuyup yazarın genel olarak tutarlı olup olmadığına bakmak","Bilgiyi sınıftaki arkadaşlarına sorup çoğunluğun doğru dediği seçeneği kabul etmek"],"a":0,"e":"Doğrulama için birincil kaynağa (bildirgeyi kabul eden kurumun kendi sitesi) ve ondan bağımsız ikinci bir güvenilir kaynağa gidilir. Beğeni sayısı, yazarın kendi içinde tutarlı olması ya da çoğunluğun görüşü bir bilginin doğruluğunu göstermez."},
 {"s":"Onaylı ve etkili bir aşısı bulunan bir hastalık için yeni bir aşı denenecek. Kontrol grubuna yalnız plasebo verilmesi neden etik tartışma yaratır?","o":["Kontrol grubu, zaten var olan etkili korumadan yoksun bırakılarak önlenebilir bir riske girer","Plasebo hiçbir koşulda geçerli bir kontrol yöntemi olmadığı için sonuçlar bilimsel sayılmaz","Plasebo, gönüllülerde denenen aşıdan her zaman daha fazla yan etkiye yol açan bir maddedir","Plasebo kullanılan çalışmalar etik kurul onayı gerektirmediği için her türlü denetimin dışında kalır"],"a":0,"e":"Etkili bir aşı zaten varken kontrol grubunu ondan yoksun bırakmak, gönüllüleri önlenebilir bir hastalık riskine sokar; bu yüzden yeni aşı çoğunlukla onaylı aşıyla karşılaştırılır. Onaylı aşısı olmayan hastalıklarda plasebo geçerli ve yaygın bir kontrol yöntemidir; plasebolu çalışmalar da etik kurul onayı gerektirir."},
 {"s":"Salgın gibi acil durumlarda bir aşıya verilen acil kullanım onayıyla ilgili hangisi doğrudur?","o":["Eldeki verilerle yararın riskten büyük olduğu görülünce verilir; güvenlik izlemesi sürer","Faz çalışmaları hiç yapılmadan, yalnız laboratuvar sonuçlarına dayanarak hemen verilir","Bir kez verildiğinde aşının yan etkileri artık izlenmez ve veri toplanması tamamen biter","Yalnız aşıyı geliştiren şirketin kendi kararıyla verilir; bağımsız bir kurumun incelemesi gerekmez"],"a":0,"e":"Acil kullanım onayı, normal ruhsat sürecinin tamamlanması beklenmeden, bağımsız düzenleyici kurumların eldeki verilerle yararın riskten büyük olduğuna karar vermesiyle verilir. COVID-19 aşılarına 2020'nin sonunda, faz 3 çalışmalarının ara sonuçları incelendikten sonra verildi; izleme sonrasında da sürdü."},
 {"tag":"bağlam","s":"Bir salgın sırasında bir laboratuvar, yeni bir tedaviyle ilgili sonuçlarını hakem değerlendirmesinden geçmeden ön baskı olarak paylaşıyor: çalışmada 30 hasta var, kontrol grubu yok. Bir haber sitesi \"Kesin tedavi bulundu\" başlığını atıyor. En uygun değerlendirme hangisidir?","o":["Hızlı paylaşım yararlı olabilir; ama küçük, kontrol grubu olmayan ve hakemsiz bir çalışma kesin sonuç sayılmaz; başlık kanıtı aşıyor","Ön baskı paylaşmak her durumda bilimsel yanıltma sayılır; çalışma derhâl geri çekilmeli ve yazarları cezalandırılmalıdır","Salgında hız her şeyden önemli olduğu için hakem değerlendirmesi gereksizdir; haber başlığı da bu yüzden doğrudur","Çalışmaya 30 hasta katıldığı için sonuç istatistik olarak kesindir; kontrol grubunun olmaması sonucu etkilemez"],"a":0,"e":"Ön baskı, açıkça etiketlendiğinde salgında yararlı bir hızlı paylaşım yoludur; bilimsel yanıltma değildir. Ancak kontrol grubu olmayan küçük bir çalışma, iyileşmenin tedaviden mi başka nedenlerden mi kaynaklandığını gösteremez; hakemsiz sonuç kesin bilgi gibi sunulamaz. Haber başlığı kanıtın söylediğini aşıyor."},
 {"s":'Bir web sayfasında "Watson ve Crick, 1953\'teki çift sarmal modelini PZR ile çoğalttıkları DNA örneklerini inceleyerek kurdu" yazıyor. Aşağıdaki bilgilerden hangisi, bu iddiayı başka bir kaynağa bakmadan bile çürütmeye yeter?',"o":["PZR yönteminin 1983'te geliştirilmiş olması","Fotoğraf 51'in 1952'de elde edilmiş olması","Chargaff'ın baz oranı verilerinin modelde kullanılmış olması","1962 Nobel Ödülü'nün Watson, Crick ve Wilkins'e verilmiş olması"],"a":0,"e":"Mantıksal tutarlılık bir doğrulama aracıdır: 1983'te geliştirilen bir yöntem (Hafta 9: PZR, Mullis) 1953'teki bir çalışmada kullanılamaz. Diğer üç bilgi de doğrudur ama iddiayla çelişmez; model başka verilere de dayanmış olabilir. Bu yüzden onlar iddiayı çürütmeye yetmez."},
 {"s":"Bir araştırma ekibi (kurgusal) aynı bilgiyi verecek bir hücre kültürü yöntemi varken gerekçe göstermeden deneyi farelerle yapıyor; hipotezi desteklemeyen iki ölçümü raporda göstermiyor; giriş bölümündeki üç paragrafı yayımlanmış bir makaleden kaynak göstermeden aynen alıyor. İhlal edilen ilkeler hangi seçenekte doğru verilmiştir?","o":["Yerine koyma (3R), veri dürüstlüğü (çarpıtma) ve kaynak göstermeden alıntı (intihal)","Yalnız intihal; öteki adımlar araştırmacının kendi yöntem tercihidir","Azaltma (3R) ve uydurma; ölçüm gösterilmeyince veri uydurulmuş sayılır","Bilgilendirilmiş onam ve gizlilik; deney farelerinden de onam alınmalıdır"],"a":0,"e":"Hayvan yerine kullanılabilecek bir yöntem varken hayvan kullanmak yerine koyma ilkesine aykırıdır (hayvan sayısıyla ilgili bir bilgi yok, azaltma değil). Var olan ölçümleri gizlemek çarpıtmadır; var olmayan veri üretilmediği için uydurma değildir. Başkasının metnini kaynaksız almak intihaldir. Onam insan katılımcılar içindir."},
 {"open":True,"s":"HeLa ya da Franklin vakasından birini seç. (a) Vaka analiz formunu kullanarak vakadaki iki etik sorunu ilkeleriyle birlikte yaz; bir ilkenin bu vakada neden sorun olmadığını da belirt. (b) Vakadaki bir tarihi ya da olguyu doğrulamak için kullanacağın iki bağımsız kaynağı türüyle (birincil ya da ikincil) yaz ve neden güvenilir olduklarını açıkla. (c) Bu bilgileri nasıl kaydedeceğini göster.","ans":"Örnek (HeLa): (a) Onam: 1951'de Henrietta Lacks'tan alınan doku, bilgisi ve onamı olmadan araştırmaya verildi. Gizlilik: adı ve tıbbi bilgileri kamuya yayıldı; 2013'te genom verisinin yayımlanması akrabaların genetik gizliliğini de etkiledi. (Aileye yıllarca bilgi verilmemesi ve ticari kazançtan pay verilmemesi de kabul.) Sorun olmayan ilke: veri dürüstlüğü; HeLa ile yapılan araştırmalarda veri uydurulduğuna dair bir bilgi yok (ya da 3R: vaka hayvan deneyi değil). Dönemin kuralı not edilmeli: 1951'de doku kullanımı için onam yasal zorunluluk değildi. (b) NIH'nin 2013 anlaşmasıyla ilgili resmî açıklaması (birincil: olayın tarafı olan kurumun belgesi) ve hakemli bir dergide yayımlanmış bilim tarihi makalesi (ikincil: hakem denetiminden geçmiş, kaynak gösteren). (c) Doğrulama tablosu: iddia | kaynak 1 | kaynak 2 | sonuç (doğrulandı / tek kaynak / çürütüldü); kaynakça: kurum ya da yazar, yıl, başlık, yayın yeri ya da internet adresi, erişim tarihi. Örnek (Franklin): (a) Emeğin tanınması ve veri paylaşım izni (Fotoğraf 51 izinsiz gösterildi, 1953 makalesinde katkı açıkça yazılmadı); sorun olmayan: onam (insan katılımcı yok); Nobel verilmemesi kuraldan kaynaklanır. (b) Nobel Vakfı resmî sayfası ve tüzüğü (birincil), 1953 Nature makaleleri (birincil), kaynakçalı bilim tarihi kitabı (ikincil).","e":"İki doğru adlandırılmış etik sorun + gerekçeli bir 'sorun yok' maddesi + türü doğru belirtilmiş iki bağımsız kaynak ve güvenilirlik gerekçesi + doğrulama tablosu ve kaynakça öğelerini içeren kayıt beklenir. Kural (Nobel) ile ihlali, dönemin koşulları ile bugünkü ilkeleri ayırmak artı puandır."},
 {"open":True,"s":"Bir salgında yeni bir aşı geliştiriliyor ve ilk aylarda dozlar sınırlı. (a) Hız ile güvenlik arasındaki dengeyi korumak için araştırma sürecinde uyulması gereken iki ilkeyi açıkla. (b) Sınırlı dozların dağıtımı için adil bir öncelik ölçütü öner ve gerekçelendir. (c) Sosyal medyada yayılan \"aşı hiç denenmeden dağıtıldı\" iddiasını doğrulamak ya da çürütmek için hangi kaynaklara ve hangi bilgilere bakarsın?","ans":"(a) Aşamalar örtüşebilir ama atlanmaz: faz 1, 2 ve 3'ün güvenlik verileri bağımsız bir kurulca incelenmeden bir sonrakine geçilmez ve binlerce gönüllülü faz 3 yapılır. Bilgilendirilmiş onam ve gönüllülük acil durumda da tamdır: riskler, plasebo olasılığı ve ayrılma hakkı anlatılır. (Etik kurul onayı, bağımsız veri izleme, sonuçların ve yan etkilerin şeffaf paylaşımı, ön baskıların 'hakemsiz' diye etiketlenmesi de kabul.) (b) Öncelik ödeme gücüne göre değil, hastalığa maruz kalma ve ağır hastalık riskine göre: sağlık çalışanları, yaşlılar, kronik hastalığı olanlar; gerekçe: en çok zarar görebilecek olanları korumak ve sağlık sistemini ayakta tutmak (adil dağıtım). Ülkeler arası eşitsizliğe değinmek artı puan. (c) Düzenleyici kurumun acil kullanım onayı kararı ve gerekçesi, faz 3 çalışmasının hakemli makalesi ya da kayıtlı protokolü (gönüllü sayısı, kontrol grubu, sonuçlar), Sağlık Bakanlığı ya da Dünya Sağlık Örgütü açıklamaları; en az iki bağımsız kaynak; tarihler tutarlı mı? Sonuç: iddia çürütüldü, doğrulandı ya da doğrulanamadı olarak kaydedilir.","e":"Hız-güvenlik dengesine ilişkin iki doğru ilke + gerekçeli ve adil bir öncelik ölçütü + birincil kaynak türlerini ve aranacak bilgileri (onay kararı, faz 3 verisi, gönüllü sayısı, kontrol grubu) içeren bir doğrulama planı beklenir. Sonucun 'doğrulandı / çürütüldü / doğrulanamadı' olarak kaydedilmesi artı puandır."}]

# ---- Simülasyon verileri ----
EVI=['Bilgilendirilmiş onam ve gönüllülük','Etik kurul onayı','Risk–yarar dengesi, katılımcının korunması','Gizlilik ve kişisel verilerin korunması','Hayvan refahı (3R)','Emeğin tanınması: atıf, yazarlık, veri izni','Veri dürüstlüğü: uydurma, çarpıtma, intihal','Çıkar çatışmasının açıklanması']
EVC=[
 {"n":"Franklin · Fotoğraf 51 (1952-1953)","t":"1952'de King's College London'da Rosalind Franklin ve doktora öğrencisi Raymond Gosling, DNA'nın X-ışını kırınım fotoğraflarını elde etti; en ünlüsü \"Fotoğraf 51\". Ocak 1953'te aynı kurumdaki Maurice Wilkins bu fotoğrafı Franklin'in haberi ve izni olmadan James Watson'a gösterdi. Watson ve Crick Nisan 1953'te ikili sarmal modelini yayımladı; makalede Franklin'in verilerinin modele katkısı açıkça yazılmadı, yalnız kısa bir teşekkür cümlesi vardı.",
  "v":[5],"u":[6],"f":{5:"Yayımlanmamış veri, sahibinin izni olmadan paylaşıldı ve modelde kullanıldı; katkı yayında açıkça belirtilmedi. Vakanın ana sorunu budur.",6:"Veriler uydurulmadı ya da çarpıtılmadı. Ancak başkasının yayımlanmamış verisini izinsiz ve açık atıfsız kullanmak intihale yakın bir sorun olarak da tartışılır."},
  "not":"Not: Franklin'in 1962 Nobel'inde yer almaması tek başına bir ihlal değildir: ödül kural olarak ölümünden sonra verilmez ve Franklin 1958'de ölmüştü.",
  "d":"Nobel Vakfı'nın 1962 sayfası ve tüzüğü; 1953 Nature makaleleri (teşekkür cümlesi, aynı sayıdaki Franklin-Gosling makalesi); arşiv belgeleri ve bilim tarihçilerinin çalışmaları. Ayrıntılar hâlâ tartışılıyor: birden çok kaynağı karşılaştır."},
 {"n":"HeLa hücreleri (1951)","t":"1951'de ABD'de Johns Hopkins Hastanesi'nde rahim ağzı kanseri tedavisi gören Henrietta Lacks'tan, tedavi sırasında bilgisi ve onamı alınmadan doku örneği alınıp araştırmacılara verildi. Hücreler laboratuvarda sürekli çoğalan ilk insan hücre hattı (HeLa) oldu ve dünyaya dağıtıldı. Aile bunu ancak 1970'lerde öğrendi; 2013'te HeLa genom verisinin yayımlanması ailenin genetik gizliliği tartışmasını başlattı.",
  "v":[0,3],"u":[1,5],"f":{0:"Doku, hastanın bilgisi ve onamı olmadan araştırmada kullanıldı. 1951'de bu yasal bir zorunluluk değildi; ama bugünkü ilkelere göre temel sorun budur.",3:"Hastanın adı ve tıbbi bilgileri kamuya yayıldı; genom verisi akrabalarının genetik bilgisini de açığa çıkarabilir. 2013'te aile ile NIH arasında veriye erişimin denetimli olacağı bir anlaşma yapıldı.",1:"1951'de bugünkü gibi bir etik kurul düzeni yoktu; bugün böyle bir kullanım etik kurul onayı gerektirir.",5:"Lacks'in katkısının ve ailesinin haklarının yıllarca tanınmaması da tartışılır; bu madde daha çok bilim insanlarının emeği için tanımlandığından koşullu."},
  "d":"NIH'nin 2013 anlaşmasıyla ilgili resmî açıklaması, hakemli bilim tarihi makaleleri, kaynakçalı kitaplar. Tarihleri (1951, 2013) en az iki kaynakta karşılaştır."},
 {"n":"KKK aşısı makalesi (1998)","t":"1998'de bir tıp dergisinde yayımlanan ve 12 çocuğu kapsayan bir makale, kızamık-kabakulak-kızamıkçık (KKK) aşısı ile otizm arasında bağ olabileceğini ileri sürdü. Sonraki incelemelerde çocuklara etik kurul onayı olmadan gereksiz girişimsel işlemler uygulandığı, çocukların tıbbi bilgilerinin makalede değiştirilmiş biçimde sunulduğu ve aşı üreticilerine karşı yürütülen bir dava sürecinden alınan finansmanın açıklanmadığı ortaya çıktı. Dergi makaleyi 2010'da geri çekti; milyonlarca çocuğu kapsayan sonraki çalışmalar böyle bir bağ bulmadı.",
  "v":[1,2,6,7],"u":[0],"f":{1:"Çocuklara uygulanan girişimsel işlemler için gerekli etik kurul onayı yoktu.",2:"Çocuklar kendilerine yararı olmayan, riskli işlemlerle karşı karşıya bırakıldı; savunmasız gruplar ek koruma gerektirir.",6:"Çocukların tıbbi bilgileri makalede değiştirilmiş biçimde sunuldu: çarpıtma.",7:"Sonucun yönünü etkileyebilecek mali ilişki dergiye ve okura açıklanmadı.",0:"Ailelerin işlemler hakkında ne ölçüde bilgilendirildiği tartışmalıdır."},
  "d":"Derginin 2010 geri çekme bildirimi, sonraki geniş ve hakemli çalışmalar, sağlık kurumlarının değerlendirmeleri. Geri çekilmiş bir makale kaynak olarak kullanılmaz, yalnız 'geri çekildi' notuyla anılır."},
 {"n":"Salgında aşı denemesi (kurgusal)","t":"Bir araştırma ekibi, salgın sırasında yeni bir aşının güvenlik çalışmasında zaman kazanmak için gönüllülere yalnız birkaç dakikalık sözlü bilgi veriyor; plasebo alabilecekleri söylenmiyor. Çalışma etik kurul onaylı; ancak ekip, gözlenen hafif yan etkileri \"panik yaratmasın\" diye raporda göstermiyor.",
  "v":[0,6],"u":[2],"f":{0:"Gönüllü, plasebo olasılığını ve riskleri bilmeden geçerli bir karar veremez; onam yazılı, anlaşılır ve eksiksiz olmalıdır.",6:"Gözlenen yan etkileri raporlamamak veriyi çarpıtmaktır; acil durumda şeffaflık daha da önemlidir.",2:"Yan etkilerin gizlenmesi katılımcıların ve toplumun korunmasını da zayıflatır."},
  "d":"Etik kurul onay belgesi, onam formunun kendisi, çalışmanın kayıtlı protokolü ve ham yan etki verileri."},
 {"n":"Bilim fuarı verisi (kurgusal)","t":"Bir laboratuvar, bir lise öğrencisinin bilim fuarı projesinde topladığı veri setini ve grafikleri, öğrenciden izin almadan ve kaynak göstermeden kendi makalesinde kullanıyor. Projeye hiçbir katkısı olmayan laboratuvar yöneticisi de yazar listesine ekleniyor.",
  "v":[5,6],"u":[],"f":{5:"Veriyi toplayanın izni alınmadı ve katkısı tanınmadı; katkısı olmayan birinin yazar yapılması (hediye yazarlık) da bu ilkeye aykırıdır.",6:"Başkasının veri ve grafiklerini kaynak göstermeden kendi işi gibi sunmak intihaldir."},
  "d":"Bilim fuarı proje raporunun tarihi, veri dosyalarının oluşturulma kayıtları, derginin yazar katkı beyanı."},
 {"n":"Fare deneyi (kurgusal)","t":"Bir araştırma ekibi, etik kurula 20 farelik bir plan sunup onay alıyor; ancak \"sonuç daha kesin çıksın\" diye deneyde 60 fare kullanıyor ve işlem sırasında ağrı kesici vermiyor.",
  "v":[1,4],"u":[2],"f":{1:"Onaylanan planın dışına çıkmak etik kurul onayını geçersiz kılar.",4:"Gerekçesiz fazla hayvan (azaltma) ve önlenebilir acı (iyileştirme) 3R ilkelerine aykırıdır.",2:"Hayvanlara gereksiz acı verilmesi risk–yarar dengesini de bozar."},
  "d":"Etik kurul kararı ve onaylanan hayvan sayısı, laboratuvarın hayvan kullanım kayıtları, makalenin yöntem bölümü."},
 {"n":"Örnek araştırma (kurgusal)","t":"Bir araştırma ekibi, etik kurul onayı aldıktan sonra yetişkin gönüllülere riskleri ve plasebo olasılığını anlatan yazılı onam formu veriyor; gönüllüler istedikleri an ayrılabiliyor. Veriler ad yerine kodlarla saklanıyor. İstatistik analizini tasarlayan uzman yazar, cihazların bakımını yapan teknisyen teşekkür bölümünde yer alıyor; olumsuz sonuçlar da yayımlanıyor ve fon kaynağı açıklanıyor.",
  "v":[],"u":[],"f":{},
  "d":"İyi bir uygulama da doğrulanır: etik kurul onay numarası, onam formu ve kayıtlı protokol kontrol edilebilir."}]
assert len(EVI)==8 and all(set(c['v'])|set(c['u'])<=set(range(8)) and not set(c['v'])&set(c['u']) for c in EVC)
assert all(set(c['f'])==set(c['v'])|set(c['u']) for c in EVC)                # her ihlal/koşullu maddenin gerekçesi var
assert sum(1 for c in EVC if '(kurgusal)' in c['n'])==4 and len(EVC)==7

YTI=[{"t":"Araştırma sorusunu ve deney tasarımını oluşturdu, sonuçları yorumladı, makaleyi yazdı.","c":0,"w":"bilimsel katkı + yazım + sorumluluk."},
 {"t":"Ölçümlerin çoğunu yaptı, verileri analiz etti, taslağı okuyup düzeltti ve son hâlini onayladı.","c":0,"w":"veri ve analizle önemli katkı, metni gözden geçirip onayladı."},
 {"t":"İstatistik analizini tasarladı ve sonuç bölümünü birlikte yazdı.","c":0,"w":"analiz tasarımı bilimsel bir katkıdır."},
 {"t":"Laboratuvar cihazlarının bakımını yaptı; bilimsel kararlara katılmadı.","c":1,"w":"değerli bir destek ama bilimsel karar ve yazım katkısı yok."},
 {"t":"Kullanılan hücre hattını ücretsiz gönderdi; araştırmanın tasarımına ve yorumuna katılmadı.","c":1,"w":"malzeme desteği teşekkürle tanınır."},
 {"t":"Taslağın dilini ve yazım hatalarını düzeltti; içeriğe katkı vermedi.","c":1,"w":"dil düzeltmesi bilimsel katkı sayılmaz."},
 {"t":"Kullanılan ölçüm yöntemini daha önce bir makalede yayımlamış başka bir araştırma ekibi.","c":2,"w":"yayımlanmış bir çalışmadan yararlanıldıysa ona atıf yapılır."},
 {"t":"Kullanılan sıcaklık verilerini herkese açık bir veri tabanında yayımlayan kurum.","c":2,"w":"açık veri de kaynak gösterilerek kullanılır."},
 {"t":"Laboratuvarın yöneticisi; projeye hiçbir katkısı ve desteği yok, yalnız unvanı nedeniyle yazar olmak istiyor.","c":3,"w":"katkısı olmayanı yazar yapmak hediye yazarlıktır."}]
YTL=[2,1,1,0]
assert sum(YTL[x['c']] for x in YTI)==11 and [x['c'] for x in YTI].count(0)==3

KDR=[
 {"c":"1962 Nobel Fizyoloji veya Tıp Ödülü, nükleik asitlerin molekül yapısıyla ilgili buluşlar için Watson, Crick ve Wilkins'e verildi.","k":["Kaynak göstermeyen bir sosyal medya paylaşımı: \"Nobel'i Franklin de paylaştı.\"","Nobel Vakfı'nın resmî sitesindeki 1962 ödül sayfası","Olayları dramatize eden bir film senaryosu"],"a":1,
  "e":"Ödülü veren kurumun kendi belgesi birincil ve en güvenilir kaynaktır; iddiayı doğrular. Sosyal medya paylaşımı hem kaynaksız hem yanlıştır; film senaryosu kurgu içerir, olgu kaynağı olarak kullanılmaz.","r":"Nobel Vakfı. The Nobel Prize in Physiology or Medicine 1962. nobelprize.org (erişim tarihi: gün.ay.yıl)."},
 {"c":"HeLa genom verisine erişim için 2013'te Lacks ailesi ile ABD Ulusal Sağlık Enstitüleri (NIH) arasında bir anlaşma yapıldı.","k":["NIH'nin anlaşmayı duyuran resmî açıklaması ve onu aktaran hakemli bir dergideki haber","Bir forumda adı belirsiz bir kullanıcının yorumu","2008'de yazılmış, kaynakçalı bir blog yazısı"],"a":0,
  "e":"Olayın tarafı olan kurumun açıklaması birincil kaynaktır; hakemli dergideki haber bağımsız ikinci kaynaktır. Anonim yorum doğrulanamaz. 2008 tarihli yazı ne kadar özenli olursa olsun 2013'teki bir olayı doğrulayamaz: tarih ölçütü.","r":"ABD Ulusal Sağlık Enstitüleri (NIH). HeLa genom verisi anlaşmasına ilişkin açıklama, 2013. nih.gov (erişim tarihi: …)."},
 {"c":"KKK (kızamık-kabakulak-kızamıkçık) aşısı otizme yol açar.","k":["1998'de yayımlanmış ve 2010'da dergi tarafından geri çekilmiş tek bir makale","Çok sayıda ülkede milyonlarca çocuğun verisiyle yapılmış hakemli çalışmalar ve sağlık kurumlarının değerlendirmeleri","Çok izlenen, kaynak göstermeyen bir video"],"a":1,
  "e":"Güvenilir kaynaklar iddiayı doğrulamaz, çürütür: geniş çalışmalarda aşı ile otizm arasında bağ bulunmadı. Geri çekilmiş makale kanıt sayılmaz; izlenme sayısı güvenilirlik ölçütü değildir.","r":"Çalışmaların künyesi (yazarlar, yıl, başlık, dergi, cilt, sayfa) ve sağlık kurumunun raporu; 1998 makalesi yalnız \"2010'da geri çekildi\" notuyla anılır."},
 {"c":"Yeni bir ilaç, salgın hastalığını kesin olarak tedavi ediyor.","k":["Hakem değerlendirmesinden geçmemiş, 30 hastalık, kontrol grubu olmayan bir ön baskı","İlacı üreten şirketin reklam broşürü","Birkaç ülkede, binlerce hastayı kurayla gruplara ayıran hakemli kontrollü çalışmalar"],"a":2,
  "e":"Kontrollü, büyük ve hakemli çalışmalar iddiayı sınamak için en güçlü kanıttır. Küçük, kontrolsüz ön baskı yalnız bir ipucudur; reklam broşüründe çıkar çatışması vardır.","r":"Kontrollü çalışmaların künyesi (yazarlar, yıl, başlık, dergi); ön baskı kullanılırsa \"hakem değerlendirmesinden geçmemiş\" notuyla."},
 {"c":"Nobel ödülleri kural olarak ölümünden sonra verilmez.","k":["Bir bilgi yarışması uygulamasındaki soru","Nobel Vakfı'nın resmî sitesindeki tüzük ve ödül kuralları","Bir arkadaşının hatırladığı bilgi"],"a":1,
  "e":"Kuralı koyan kurumun tüzüğü birincil kaynaktır ve iddiayı doğrular. Yarışma uygulaması ve hatırlanan bilgi doğru olabilir ama kaynağı belirsizdir; doğrulama için yetmez.","r":"Nobel Vakfı. Tüzük (Statutes of the Nobel Foundation). nobelprize.org (erişim tarihi: …)."},
 {"c":"Bir laboratuvarın makalesindeki iki grafiğin başka bir çalışmadan kopyalandığı anlaşıldı (kurgusal).","k":["Laboratuvarın kendi tanıtım broşürü","Adı ve kaynağı belirtilmemiş bir e-posta","Makaleyi yayımlayan derginin resmî düzeltme ya da geri çekme bildirimi"],"a":2,
  "e":"Derginin resmî bildirimi, incelemenin sonucunu gösteren birincil kaynaktır. Laboratuvarın broşüründe çıkar çatışması vardır; imzasız e-posta doğrulanamaz.","r":"Dergi adı, bildirim türü (düzeltme ya da geri çekme), tarih ve bildirimin adresi (erişim tarihiyle)."}]
assert len(KDR)==6 and all(len(r['k'])==3 and 0<=r['a']<3 for r in KDR) and sorted(set(r['a'] for r in KDR))==[0,1,2]

# ---- Test yapısı kontrolleri ----
_mc=[q for q in QUIZ_L if not q.get('open')]
assert len(QUIZ_L)==14 and len(_mc)==12 and len(QUIZ_L)-len(_mc)==2
assert all(q['a']==0 for q in _mc) and all(len(q['o'])==4 and len(set(q['o']))==4 for q in _mc)
assert all(q.get('e') for q in QUIZ_L) and all(q.get('ans') for q in QUIZ_L if q.get('open'))
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
_plain=lambda h:_html.unescape(_re.sub('<[^>]+>','',h))
_longest=[i for i,q in enumerate(_mc) if len(_plain(q['o'][0]))>=max(len(_plain(o)) for o in q['o'][1:])]
assert len(_longest)<=4, ('doğru seçenek en uzun', _longest)
print('Doğru seçeneğin en uzun olduğu sorular:',_longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'))
assert len(MINI_L)==3 and all(m['a']==0 and m.get('e') for m in MINI_L) and all(len(set(m['o']))==4 for m in MINI_L)
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
# "Fen lisesi derinliği (program dışı)" kutusuna özgü terimler teste, mini sorulara, hatırlatmaya girmesin
_qm=(J(QUIZ_L)+J(MINI_L)).lower()
for w in ['belmont','yararlılık','1 − (1','en az bir kez görülme','10 000']:
    assert w not in _qm, w
# Üst sınıf (11. sınıf bağışıklık) içeriği yok
for w in ['bağışıklık belleği','antikor','toplum bağışıklığı','lenfosit']:
    assert w not in (SEC+J(QUIZ_L)+J(MINI_L)).lower(), w

SIM=r"""
/* ortak */
function tx(svg,x,y,t,o){const a=Object.assign({x,y,'text-anchor':'middle','font-size':'12',fill:css('--ink2')},o||{});svg.appendChild(el('text',a,t));}
const pct=v=>(v>0.99&&v<1?'%99\'dan fazla':'%'+Math.round(v*100));
/* --- Etik kontrol listesi: vaka değerlendirici --- */
const EVI=__EVI__, EVC=__EVC__;
let EV={c:0};
function evInit(){$('#evCases').innerHTML=EVC.map((c,i)=>'<button class="alt" data-c="'+i+'" style="min-height:34px;padding:4px 10px;font-size:14px">'+c.n+'</button>').join('');
  $$('#evCases button').forEach(b=>b.onclick=()=>{EV.c=+b.dataset.c;evDraw();});
  $('#evGo').onclick=evFb;$('#evClr').onclick=evDraw;evDraw();}
function evDraw(){$$('#evCases button').forEach((b,i)=>b.className=i===EV.c?'':'alt');
  const c=EVC[EV.c];$('#evText').innerHTML='<b>'+c.n+'</b><br>'+c.t;
  $('#evList').innerHTML=EVI.map((x,i)=>'<label><input type="checkbox" id="evk'+i+'"> '+(i+1)+'. '+x+'</label>').join('');
  $('#evOut').innerHTML='Vakayı oku; ilkesinin çiğnendiğini düşündüğün maddeleri işaretle ve "Değerlendir"e dokun. Hiçbir ilke çiğnenmemişse hiçbirini işaretlemeden değerlendir.';}
function evFb(){const c=EVC[EV.c];let f=0,ms=0,fa=0,V=0,any=0,h='';
  EVI.forEach((x,i)=>{const v=c.v.includes(i),u=c.u.includes(i),m=$('#evk'+i).checked;let s;if(m)any++;
    if(u)s='<b>Koşullu</b> · <b>'+x+'</b>: iki cevap da kabul. ';
    else{if(v)V++;
      if(v&&m){f++;s='✔ <b>Buldun</b> · ';}else if(v){ms++;s='✘ <b>Gözden kaçtı</b> · ';}else if(m){fa++;s='✘ <b>Yanlış alarm</b> · ';}else s='';
      s+='<b>'+x+'</b>: '+(v?'ilke çiğnenmiş. ':'bu vakada bir sorun belirtilmiyor. ');}
    if(c.f[i])s+=c.f[i];if(v||u||m)h+='<li>'+s+'</li>';});
  if(V>0&&!any){$('#evOut').innerHTML='<b>Hiçbir maddeyi işaretlemedin.</b> Bu vakada en az bir ilke çiğnenmiş. Vakayı yeniden oku, ilkesinin çiğnendiğini düşündüğün maddeleri işaretle ve yeniden "Değerlendir"e dokun.';return;}
  let top;
  if(V===0)top=fa===0?'<b style="color:var(--ok)">Doğru:</b> bu vakada ilke ihlali yok. Her araştırma bir ihlal değildir.':'<b>'+fa+'</b> yanlış alarm: bu vakada ilke ihlali yok. Her araştırma bir ihlal değildir.';
  else top='Bulunan ihlal: <b>'+f+' / '+V+'</b> · gözden kaçan: <b>'+ms+'</b> · yanlış alarm: <b>'+fa+'</b>'+(f===V&&fa===0?' · <span style="color:var(--ok)">tam isabet!</span>':'');
  $('#evOut').innerHTML=top+(h?'<ul style="margin:6px 0;padding-left:20px">'+h+'</ul>':'')+(c.not?'<p style="margin:4px 0">'+c.not+'</p>':'')+'<p style="margin:4px 0"><b>Doğrulamak için:</b> '+c.d+'</p>';}
/* --- Yazarlık terazisi --- */
const YTI=__YTI__, YTC=['Yazar','Teşekkür','Kaynakça','Yer almaz'], YTL=[2,1,1,0];
let YT=[],YF=[];
function ytInit(){YT=YTI.map(()=>null);YF=YTI.map(()=>null);$('#ytReset').onclick=()=>{YT=YTI.map(()=>null);YF=YTI.map(()=>null);ytDraw();};$('#ytShow').onclick=()=>{YF=YF.map(f=>f===null?-1:f);YT=YTI.map(x=>x.c);ytDraw();};ytDraw();}
function ytDraw(){
  const nv0=document.querySelector('nav.tabs');$('#ytWrap').style.top=(nv0?nv0.offsetHeight:0)+'px';
  $('#ytList').innerHTML=YTI.map((x,i)=>{const a=YT[i];let fb='';
    if(a!==null)fb='<div class="ytfb" style="color:var('+(a===x.c?'--ok':'--bad')+')">'+(a===x.c?'✔ Doğru · <b>'+YTC[x.c]+'</b>: ':'✘ '+YTC[a]+' değil, <b>'+YTC[x.c]+'</b>: ')+x.w+(YF[i]===-1?' <i>(gösterildi)</i>':'')+'</div>';
    return '<div class="q" style="padding:10px;margin:8px 0"><div style="font-size:15px">'+(i+1)+') '+x.t+'</div><div class="ctrl" style="margin:6px 0 0">'+YTC.map((c,k)=>'<button class="'+(a===k?'':'alt')+'" data-i="'+i+'" data-k="'+k+'" style="min-height:34px;padding:4px 10px;font-size:14px">'+c+'</button>').join('')+'</div>'+fb+'</div>';}).join('');
  $$('#ytList button').forEach(b=>b.onclick=()=>{const i=+b.dataset.i,k=+b.dataset.k;YT[i]=k;if(YF[i]===null)YF[i]=k;ytDraw();});
  let d=0,ok=0,n=0,f1=0,fn=0;
  YTI.forEach((x,i)=>{const a=YT[i];if(a!==null)n++;d+=YTL[x.c]-(a===null?0:YTL[a]);if(a===x.c)ok++;if(YF[i]!==null){fn++;if(YF[i]===x.c)f1++;}});
  const th=Math.max(-20,Math.min(20,d*4))*Math.PI/180,svg=$('#ytSvg');svg.innerHTML='';
  const ink=css('--ink'),nv=css('--navy2'),gd=css('--gold'),cx=180,cy=42,L=130;
  const lx=cx-L*Math.cos(th),ly=cy+L*Math.sin(th),rx=cx+L*Math.cos(th),ry=cy-L*Math.sin(th);
  svg.appendChild(el('polygon',{points:(cx-26)+',160 '+(cx+26)+',160 '+cx+','+cy,fill:css('--line')}));
  svg.appendChild(el('line',{x1:lx,y1:ly,x2:rx,y2:ry,stroke:ink,'stroke-width':4,'stroke-linecap':'round'}));
  svg.appendChild(el('circle',{cx,cy,r:6,fill:ink}));
  [[lx,ly,nv,'Emek'],[rx,ry,gd,'Tanınma']].forEach(p=>{svg.appendChild(el('line',{x1:p[0],y1:p[1],x2:p[0]-26,y2:p[1]+40,stroke:ink}));svg.appendChild(el('line',{x1:p[0],y1:p[1],x2:p[0]+26,y2:p[1]+40,stroke:ink}));
    svg.appendChild(el('path',{d:'M'+(p[0]-34)+' '+(p[1]+40)+' Q'+p[0]+' '+(p[1]+62)+' '+(p[0]+34)+' '+(p[1]+40)+' Z',fill:p[2]}));tx(svg,p[0],p[1]+76,p[3],{fill:ink,'font-weight':'700'});});
  let h='Yerleştirilen: <b>'+n+' / '+YTI.length+'</b> · ilk denemede doğru: <b>'+f1+' / '+fn+'</b>';
  if(n===0)h+='<br>Her katkı için bir seçim yap; terazi seçimlerine göre eğilir.';
  else if(d>0)h+='<br>Terazi <b>emek</b> tarafına eğik: bazı katkılar hak ettiği kadar tanınmıyor.';
  else if(d<0)h+='<br>Terazi <b>tanınma</b> tarafına eğik: katkısı olmayan biri hak etmediği bir tanınma alıyor.';
  else if(ok===YTI.length)h+='<br><span style="color:var(--ok)">Terazi dengede: her katkı doğru biçimde tanındı.</span>';
  else h+='<br>Terazi dengede görünüyor ama bazı katkılar yanlış yerde (teşekkür ile kaynakça karıştı).';
  $('#ytOut').innerHTML=h;}
/* --- Aşı araştırması faz tasarlayıcı --- */
const FZN=__FZN__, FZK=['fzPre','fzEk','fzOn','fzAy','fzIz','fzYa','fzAt'];
const FZP=[['Varsayılan',[1,1,0,1,0,0,0],0,0,1],['Etik kurala uygun plan',[1,1,1,1,1,1,0],0,0,4],['Aceleci plan',[1,0,0,0,0,0,1],1,1,0]];
function fzSet(p){FZK.forEach((k,j)=>$('#'+k).checked=!!p[1][j]);$('#fzKon').value=p[2];$('#fzSir').value=p[3];$('#fzN').value=p[4];fzDraw();}
function fzInit(){$('#fzBtns').innerHTML=FZP.map((p,i)=>'<button class="alt" data-i="'+i+'">'+p[0]+'</button>').join('');
  $$('#fzBtns button').forEach(b=>b.onclick=()=>fzSet(FZP[+b.dataset.i]));
  FZK.forEach(k=>$('#'+k).addEventListener('change',fzDraw));['fzKon','fzSir'].forEach(k=>$('#'+k).addEventListener('change',fzDraw));$('#fzN').addEventListener('input',fzDraw);fzSet(FZP[0]);}
function fzDraw(){const c=k=>$('#'+k).checked,kon=+$('#fzKon').value,sir=+$('#fzSir').value,N=FZN[+$('#fzN').value];
  const fN=x=>x.toLocaleString('tr-TR').replace(/\./g,' ');$('#fzNo').value=fN(N);
  const cr=[],mj=[],mn=[];
  if(!c('fzPre'))cr.push('Klinik öncesi güvenlik verisi yok: insanda denemeye geçilemez.');
  if(!c('fzEk'))cr.push('Etik kurul onayı başlamadan alınmalı; sonradan onay korumayı anlamsız kılar.');
  if(!c('fzOn'))cr.push('Yazılı bilgilendirilmiş onam eksik: gönüllü riskleri ve plasebo olasılığını bilmeden karar veremez.');
  if(!c('fzAy'))cr.push('Cezasız ayrılma hakkı yok: gönüllülüğe baskı (Nürnberg Kodu\'ndan beri temel ilke).');
  if(kon===1)mj.push('Etkili bir aşı varken yalnız plasebo: kontrol grubu önlenebilir bir riske girer; onaylı aşıyla karşılaştır.');
  if(sir===1)mj.push('İlk deneme çocuklarla: savunmasız grup; önce sağlıklı yetişkinler, sonra veli onamı ve çocuğun rızasıyla.');
  if(c('fzAt'))mj.push('Faz 2 atlanıyor: aşamalar örtüşebilir ama atlanmaz.');
  if(!c('fzIz'))mn.push('Bağımsız veri izleme kurulu yok: beklenmeyen zarar zamanında fark edilmeyebilir.');
  if(!c('fzYa'))mn.push('Olumsuz sonuçları yayımlama taahhüdü yok: yalnız olumlu sonuç yayımlamak bilgiyi çarpıtır.');
  if(N<=1000)mn.push('Faz 3 çok küçük: seyrek yan etkiler görülemez; gönüllüler yararlı bilgi üretmeden riske girer.');
  const sc=Math.max(0,100-25*cr.length-20*mj.length-10*mn.length);
  const kar=cr.length?['Reddedilir','var(--bad)']:mj.length?['Düzeltme gerekli','var(--gold)']:mn.length?['Koşullu onay: eksikleri tamamla','var(--gold)']:['Onaylanabilir','var(--ok)'];
  const p4=1-Math.pow(1-1e-4,N),p3=1-Math.pow(1-1e-3,N);
  const svg=$('#fzSvg');svg.innerHTML='';const ink=css('--ink');
  [['Etik uygunluk',sc/100,String(sc),sc>=80?'#1f8a4c':sc>=50?css('--gold'):'#b42318'],['Yan etki 1/1000',p3,pct(p3),css('--navy2')],['Yan etki 1/10 000',p4,pct(p4),css('--navy2')]].forEach((b,k)=>{const y=20+k*36;
    tx(svg,4,y+4,b[0],{'text-anchor':'start',fill:ink,'font-size':'12'});svg.appendChild(el('rect',{x:140,y:y-9,width:260,height:18,fill:'none',stroke:css('--line')}));
    svg.appendChild(el('rect',{x:140,y:y-9,width:260*b[1],height:18,fill:b[3]}));const inside=b[1]>0.7;tx(svg,inside?396:144+260*b[1],y+4,b[2],{'text-anchor':inside?'end':'start',fill:inside?'#ffffff':ink,'font-size':'12','font-weight':'700'});});
  let h='Etik kurul kararı: <b style="color:'+kar[1]+'">'+kar[0]+'</b> · etik uygunluk <b>'+sc+'</b> / 100';
  h+='<br>Faz 3\'te aşı alan '+fN(N)+' gönüllüde, 1000 kişide birinde görülen bir yan etkinin en az bir kez görülme olasılığı '+pct(p3)+', 10 000 kişide birinde görülenin '+pct(p4)+'.';
  const L=[].concat(cr.map(x=>'<span style="color:var(--bad)">Vazgeçilmez:</span> '+x),mj.map(x=>'<b>Düzeltilmeli:</b> '+x),mn.map(x=>'Eksik: '+x));
  if(L.length)h+='<ul style="margin:6px 0;padding-left:20px">'+L.map(x=>'<li>'+x+'</li>').join('')+'</ul>';
  else h+='<br><span style="color:var(--ok)">Plan, etik kurulun aradığı bütün güvenceleri içeriyor.</span>';
  $('#fzOut').innerHTML=h;}
/* --- Kaynak doğrulama oyunu --- */
const KDR=__KDR__;let KD={i:0,s:0};
function kdInit(){$('#kdReset').onclick=()=>{KD={i:0,s:0};kdDraw();};kdDraw();}
function kdDraw(){const box=$('#kdBox');
  if(KD.i>=KDR.length){box.innerHTML='<div class="readout">Bitti · Puan: '+KD.s+' / '+KDR.length+'</div><p>Kontrol listesi: yazar ve kurum belli mi · birincil kaynağa ulaşılabiliyor mu · hakem ya da editör denetimi var mı · tarih iddiayla uyumlu mu · bir çıkar var mı · öteki güvenilir kaynaklarla tutarlı mı · ve en sonda: kaydettin mi?</p>';return;}
  const r=KDR[KD.i];
  box.innerHTML='<div class="readout">'+(KD.i+1)+' / '+KDR.length+' · Puan '+KD.s+'</div><div class="q"><div class="stem">İddia: '+r.c+'</div><p style="font-size:15px;margin:4px 0">Bu iddiayı doğrulamak ya da çürütmek için en güvenilir kaynak hangisi?</p><div class="opts">'+r.k.map((k,j)=>'<button class="btn alt" data-j="'+j+'" style="text-align:left;font-size:15px">'+String.fromCharCode(65+j)+') '+k+'</button>').join('')+'</div><div class="fb" id="kdFb"></div></div>';
  $$('#kdBox [data-j]').forEach(b=>b.onclick=()=>{const j=+b.dataset.j,ok=j===r.a;if(ok)KD.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');$$('#kdBox [data-j]').forEach(x=>x.disabled=true);
    $('#kdFb').innerHTML=(ok?'✔ Doğru. ':'✘ En güvenilir kaynak: '+String.fromCharCode(65+r.a)+'. ')+r.e+'<br><b>Kayıt örneği:</b> '+r.r+' <button class="btn" id="kdNext" style="min-height:32px;padding:4px 10px;margin-left:6px">Sonraki →</button>';
    $('#kdNext').onclick=()=>{KD.i++;kdDraw();};});}
$('#themeBtn').addEventListener('click',()=>{ytDraw();fzDraw();});
function stopAll(){}
""".replace('__EVI__',J(EVI)).replace('__EVC__',J(EVC)).replace('__YTI__',J(YTI)).replace('__FZN__',J(FZN)).replace('__KDR__',J(KDR))

# ---------------- Yapı denetimleri ----------------
CODES=['BİY.9.1.3']
CRUMB='Biyoloji · Tema 1 Yaşam · Hafta 10 · '+', '.join(CODES)
t1=SEC.split('id="t1"')[1].split('id="t2"')[0]
assert all(c in CRUMB and c in t1 for c in CODES) and 'Program çıktıları' in t1
for bad in ['Ali Han','{{']: assert bad not in SEC+MINI+QUIZ+SIM
assert SEC.count('class="sim"')==4 and SEC.count('Bu simülasyon neyi gösteriyor?')==4 and SEC.count('class="hint"')==4
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2 and t3.count('<b>Bilgi:</b>')>=3
assert 'Fen lisesi uygulaması (*)' in SEC and SEC.count('Fen lisesi derinliği (program dışı)')==1
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and 'H5–H12' in t8 and 'Hafta 11' in t8
print('why:',t6.count('class="why"'))
# HTML metninde çıplak "<" kalmasın (etiket dışı)
for blk in [SEC]+[q["s"] for q in QUIZ_L+MINI_L]+[o for q in _mc+MINI_L for o in q["o"]]+[q["e"] for q in QUIZ_L+MINI_L]:
    assert not _re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]

OUT='biy-h10.html'
build({'TITLE':'Biyoloji 9 · Hafta 10 · Bilim Etiği: Vaka Çözümlemeleri','CRUMB':CRUMB,'SUBTITLE':'Franklin ve 1962 Nobel, HeLa hücreleri, aşı araştırmalarında ve salgında etik; kontrol listesi, kaynak doğrulama ve kayıt','PALETTE':PALETTES['biy'],'FOOT':'Fen Lisesi 9 · Biyoloji · Tema 1 · Hafta 10','KEY':'ah9-biy-h10','PACKAGE':'Biyoloji 9 · Tema 1 · Hafta 10 · Bilim etiği: vaka çözümlemeleri','PAKET':'biy-h10','HAFTA':'10','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'evInit();ytInit();fzInit();kdInit();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
