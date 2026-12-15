import json, math, re as _re
from fractions import Fraction as Fr
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---- Sayısal kontroller (metinde geçen her hesap burada yeniden yapılır) ----
# Köprü: Matematik H1 üslü sayılar
assert 2**10==1024 and 2**20==1048576 and 2**30==1073741824                 # 30 döngü ≈ 1 milyar kat
# Konu 3.3: PZR'de 30 döngü
assert 10**9<2**30<1.1*10**9
# Günlük 2: mutfakta hamur (yüzde hacim artışı, üç tekrar)
assert Fr(20+30+25,3)==25 and Fr(85+95+90,3)==90
# Günlük 3: deprem sonrası kimlik belirleme, 10 kopya, 25 döngü
assert 10*2**25==335544320                                                  # ≈ 335 milyon
# Çözümlü orta 2: maya tablosu (3 tekrar)
assert Fr(7+9+8,3)==8 and Fr(17+20+17,3)==18 and Fr(22+19+19,3)==20
assert Fr(31+29+12,3)==24 and Fr(31+29,2)==30 and Fr(31+29+30,3)==30
# Çözümlü fen 1: PZR eşik hesabı
assert 100*2**23<10**9<=100*2**24                                           # 100 kopyadan 1 milyar: 24 döngü
assert 100*2**23==838860800 and 100*2**24==1677721600
assert 1000*2**19<10**9<=1000*2**20 and 2**19==524288                       # 1000 kopyadan: 20 döngü
assert 2**3<10<2**4                                                         # 10 kat fazla başlangıç ≈ 3-4 döngü kazanç
# Test orta: 50 kopya, 10 döngü
assert 50*2**10==51200 and 50*10==500 and 50*20==1000
# Test fen: 25. ve 20. döngü farkı
assert 2**(25-20)==32
# Sanal maya deneyi (JS ile aynı model): 20 dakikada CO2 (mL), 5 g şeker
MY_B={5:2,15:8,25:18,35:30,45:20,55:2}
MY_NZ=[2,-2,1,-1,0]
def my_runs(T,n,sug10):
    b=MY_B[T]*(1.2 if sug10 else 1)
    b=math.floor(b+0.5)
    return [max(0,b+MY_NZ[k]) for k in range(n)]
assert my_runs(35,1,False)==[32] and Fr(sum(my_runs(35,5,False)),5)==30
assert Fr(sum(my_runs(35,2,False)),2)==30 and Fr(sum(my_runs(35,3,False)),3)==Fr(91,3)
assert my_runs(45,1,True)==[26] and math.floor(20*1.2+0.5)==24 and Fr(sum(my_runs(45,5,True)),5)==24
assert min(min(my_runs(T,5,s)) for T in MY_B for s in (False,True))>=0
assert [MY_B[t] for t in (15,25,35,45)]==[8,18,30,20]                       # test fen sorusu ve çözümlü örnekle aynı
assert max(MY_B,key=MY_B.get)==35

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Görünmezi görmeden önce düşünmek</h1>
  <p class="lead">15. yüzyılda, mikroskop henüz yokken, Osmanlı âlimi ve hekimi Akşemseddin hastalıkların insandan insana gözle görülmeyecek kadar küçük, tohum gibi çoğalan canlılarla geçtiğini yazdı. Bu fikrin bilimsel kanıtla desteklenmesi için önce Leeuwenhoek'in mercekleri, sonra Pasteur'ün ve Koch'un deneyleri gerekti: yaklaşık dört yüzyıl. Bugün ise bir PZR cihazı, burnundan alınan örnekteki birkaç virüs parçasını milyarlarca kat çoğaltıp kısa sürede görünür kılabiliyor. İlk haftada biyolojinin dönüm noktalarını bir zaman çizelgesinde hızla gezdik. Bu hafta yavaşlıyoruz: her dönüm noktası hangi soruyu cevapladı, insan hayatına ne kattı, hangi kanıta dayandı ve bilim bu bilgiye nasıl ulaştı?</p>
  <div class="card">
    <p><b>Plan:</b> Önce "dönüm noktası" sayılmanın ölçütlerini ve Türk-İslam bilim insanlarından Akşemseddin, İbn-i Sina ve İbn-i Nefis'in katkılarını görüyoruz. Ardından aşı, antibiyotik, kalıtım, DNA'nın yapısı, rekombinant DNA, PZR, klonlama, İnsan Genom Projesi ve CRISPR-Cas'ı "hangi soru, hangi kanıt, hangi katkı, hangi yeni soru" dörtlüsüyle inceliyoruz. Üçüncü adımda topladığın bilginin doğruluğunu nasıl değerlendireceğini (kaynak, tarih, kanıt, hakem, çıkar) öğreniyoruz. Son olarak bilimin doğasını (kanıt, değişebilirlik, gözlem ve çıkarım, yaratıcılık, toplumsal bağlam, kanun ve teori) ve bir araştırmanın soru → hipotez → değişkenler → veri → rapor yolculuğunu kendi küçük araştırma raporunu kurgulayarak çalışıyoruz.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Akşemseddin haklıydı; o hâlde onun fikri neden 15. yüzyılda "bilimsel bilgi" sayılmadı? İkinci soru: bir PZR testinde örnek A 25. döngüde, örnek B 20. döngüde "pozitif" çıkıyorsa hangisinde başta daha çok virüs vardı ve kaç kat? Cevaplar 3. ve 6. sekmede.</div>
  <div class="box def"><div class="t">Program çıktıları (Tema 1 · Yaşam)</div>
    <p><b>BİY.9.1.1</b> Biyolojideki dönüm noktalarının insan hayatına katkılarını sorgulayabilme: a) katkılarını belirtir · b) katkılarıyla ilgili sorular sorar · c) bilgi toplar · ç) topladığı bilgilerin doğruluğunu değerlendirir · d) topladığı bilgiler üzerinden çıkarım yapar.</p>
    <p><b>BİY.9.1.2</b> Bilimsel araştırma süreçlerinde bilimin doğasını yorumlayabilme: a) bilimin doğasının özelliklerini inceler · b) elde ettiği bilgileri bağlamdan kopmadan dönüştürür · c) anlamı değiştirmeden kendi cümleleriyle yeniden ifade eder.</p>
    <p style="font-size:15px;color:var(--ink2)">Hafta 1 bu iki çıktıya kısaca girmişti; bu hafta program derinliğinde tamamlıyoruz. Gelecek hafta aynı temanın üçüncü çıktısıyla (BİY.9.1.3, bilim etiği) devam edeceğiz.</p></div>
  <div class="box def"><div class="t">Bu haftanın hedefleri</div>Biyolojideki dönüm noktalarını (aşı, antibiyotik, kalıtım, DNA'nın yapısı, rekombinant DNA, PZR, klonlama, İnsan Genom Projesi, CRISPR-Cas) insan hayatına katkılarıyla açıklamak · Akşemseddin ve diğer bilim insanlarının katkılarını örneklemek · bir dönüm noktası hakkında "Ne Biliyorum? / Ne Bilmek İstiyorum? / Ne Öğrendim?" tablosu doldurup araştırılabilir sorular sormak · topladığı bilginin doğruluğunu kaynak, tarih, kanıt, hakem ve çıkar ölçütleriyle değerlendirmek · bilimin doğasının özelliklerini tarihî araştırmalarda bulmak; gözlem ile çıkarımı, kanun ile teoriyi ayırmak · araştırılabilir soru, hipotez, bağımsız, bağımlı ve kontrol değişkeni, tekrar ve sonuç cümlesi kurmak · bir bilgiyi bağlamından koparmadan tablo, grafik ve cümle arasında dönüştürmek ve anlamını değiştirmeden kendi cümleleriyle yeniden yazmak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: doğa bir ilaç deposudur</b><p>İlaç hammaddeleri ve genetik kaynaklar biyoçeşitliliğin sağlayıcı hizmetleridir: söğüt kabuğundaki maddeler aspirinin geliştirilmesine yol açtı. Bu hafta göreceğimiz dönüm noktalarının bir bölümü de doğadaki bir canlının dikkatle gözlenmesiyle başladı: bir küf mantarı (penisilin) ve bakterilerin virüslere karşı savunması (CRISPR-Cas).</p></div>
    <div class="card"><b>2 hafta önce: virüsler ve ilk aşı</b><p>Virüsler hücresel yapıda değildir, yalnız canlı bir hücrenin içinde çoğalabilir; penisilin gibi antibiyotikler onlara etki etmez. İlk aşı 1796'da Jenner'ın inek çiçeğiyle yaptığı denemeye dayanır; dünya çapındaki aşılama sonucunda çiçek hastalığı 1980'de yeryüzünden silinmiş ilan edildi.</p></div>
    <div class="card"><b>4 hafta önce: küf mantarı ve penisilin</b><p>Mantarlar âleminin üyeleri ökaryottur, hücre duvarlarında kitin bulunur ve hazır besinle beslenirler. İlk antibiyotik penisilin (Fleming, 1928) bir küf mantarından elde edildi. Bu hafta aynı olayı bir gözlem-çıkarım örneği olarak yeniden okuyacağız.</p></div>
    <div class="card"><b>Hafta 1'den: bilimsel yöntemin temelleri</b><p>Kontrollü deneyde yalnız bir etken değiştirilir (bağımsız değişken), sonuç ölçülür (bağımlı değişken), geri kalanlar sabit tutulur (kontrol değişkenleri); karşılaştırma için bir kontrol grubu gerekir. Hipotez gerekçeli ve sınanabilir bir öneridir; teori çok sayıda kanıtla desteklenen kapsamlı açıklamadır. Bu hafta bu temeli derinleştiriyoruz: tek bir "bilimsel yöntem" yoktur, araştırma soruya göre biçimlenir.</p></div>
    <div class="card"><b>Dersler arası köprü: üslü sayılar</b><p>Matematik H1: 2¹⁰ = 1024 ≈ 10³, dolayısıyla 2²⁰ ≈ 10⁶ ve 2³⁰ ≈ 10⁹. PZR'de her döngüde kopya sayısı iki katına çıktığı için 30 döngü yaklaşık bir milyar kat (2³⁰ = 1 073 741 824) çoğaltma demektir. Hafta 1'de bakterilerin ikiye bölünerek çoğalmasında da aynı üslü büyümeyi görmüştük.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Bir buluşu "dönüm noktası" yapan nedir?</h3>
  <p>Biyoloji tarihinde her yıl binlerce araştırma yayımlanır; bunların küçük bir bölümü sonradan "dönüm noktası" diye anılır. Bir araştırma ya da buluş genellikle şu durumlarda dönüm noktası sayılır:</p>
  <ul>
    <li><b>Büyük bir soruyu cevaplar:</b> Hastalıklar neden bulaşır? Kalıtsal bilgi nerede ve nasıl saklanır?</li>
    <li><b>Yeni bir araç ya da yöntem kazandırır:</b> mikroskop, PZR ve CRISPR-Cas yüzlerce yeni araştırmayı mümkün kıldı.</li>
    <li><b>İnsan hayatına geniş bir katkı yapar:</b> program bu katkıları dört alanda toplar: <b>sağlık</b> (aşı, antibiyotik, genetik tanı), <b>gıda</b> (ıslah, dayanıklı çeşitler), <b>çevre</b> (kirliliği izleme, türleri tanıma) ve <b>enerji</b> (canlılardan yakıt ve malzeme üretimi araştırmaları).</li>
    <li><b>Yeni sorular doğurur:</b> her cevap bir sonraki araştırmanın sorusuna dönüşür. Bilimin birikimli ilerlemesi buradan gelir.</li>
  </ul>
  <div class="box def"><div class="t">Etkinlik: "Ne Biliyorum? / Ne Bilmek İstiyorum? / Ne Öğrendim?" tablosu</div>Defterine üç sütunlu bir tablo çiz. Bu sekmeyi okumadan önce bir dönüm noktası seç (ör. aşı ya da PZR). <b>Ne Biliyorum?</b> sütununa bildiklerini, <b>Ne Bilmek İstiyorum?</b> sütununa merak ettiğin soruları yaz. <b>Ne Öğrendim?</b> sütununu şimdi boş bırak; haftanın sonunda, topladığın bilgileri ve kaynaklarını değerlendirdikten sonra dolduracaksın.
    <table>
      <tr><th>Ne Biliyorum?</th><th>Ne Bilmek İstiyorum?</th><th>Ne Öğrendim?</th></tr>
      <tr><td>Örnek: Aşı olunca bazı hastalıklara yakalanmıyoruz. İlk aşı çiçek hastalığına karşıydı.</td><td>Örnek: İlk aşı nasıl bulundu? Hangi hastalıklar aşıyla neredeyse yok edildi? Bu bilgiyi hangi kaynaklardan doğrulayabilirim?</td><td>(Hafta sonunda doldurulacak.)</td></tr>
    </table>
    İyi bir "Ne Bilmek İstiyorum?" sorusu cevabı tek kelime olmayan, araştırılarak cevaplanabilen bir sorudur: "Aşı iyi mi?" yerine "Çiçek hastalığı aşısı yaygınlaştıktan sonra hastalığın görülme sıklığı nasıl değişti?"</div>

  <h3>3.2 Mikroskop öncesi bir fikir: Akşemseddin ve diğer bilim insanları</h3>
  <p>Program, biyolojinin gelişimine katkı yapan Türk-İslam bilim insanlarından özellikle <b>Akşemseddin</b>'in örneklendirilmesini ister. Akşemseddin 15. yüzyılda yaşamış bir Osmanlı âlimi ve hekimidir; Fatih Sultan Mehmet'in hocası olarak da tanınır. <i>Maddetü'l-Hayat</i> adlı eserinde hastalıkların insanlara gözle görülmeyecek kadar küçük, tohum gibi çoğalan canlılarla bulaştığı fikrini ileri sürdüğü aktarılır. Bu düşünce, mikroorganizmaların mikroskopla gözlenmesinden (Leeuwenhoek, 1670'ler) yaklaşık iki yüzyıl öncedir.</p>
  <div class="grid2">
    <div class="card"><b>İbn-i Sina (10.-11. yüzyıl)</b><p>Hekim ve filozof. Hastalıkları, belirtilerini ve ilaçları sistemli biçimde derlediği <i>El-Kânûn fi't-Tıb</i> adlı eseri Avrupa'da yüzyıllarca tıp ders kitabı olarak okutuldu. Katkısı: tıp bilgisinin düzenli ve öğretilebilir hâle gelmesi.</p></div>
    <div class="card"><b>İbn-i Nefis (13. yüzyıl)</b><p>Kanın kalbin sağ tarafından akciğerlere gidip orada havayla karşılaştıktan sonra kalbin sol tarafına döndüğünü, yani küçük kan dolaşımını tanımladı. Katkısı: kalp ve akciğerlerin birlikte çalıştığının anlaşılmasına erken bir adım.</p></div>
    <div class="card"><b>Akşemseddin (15. yüzyıl)</b><p>Bulaşıcı hastalıkların görünmez canlılarla yayıldığı fikri. Katkısı: hastalığın nedenini doğaüstü ya da belirsiz etkenlerde değil, kişiden kişiye geçen canlılarda arayan bir bakış açısı.</p></div>
    <div class="card"><b>Yakın dönemden: Hulusi Behçet ve Aziz Sancar</b><p>Dermatolog Hulusi Behçet 1937'de bugün kendi adıyla anılan hastalığı tanımladı. Aziz Sancar, hücrelerin hasar gören DNA'yı nasıl onardığını aydınlatan çalışmalarıyla 2015 Nobel Kimya Ödülü'nü iki bilim insanıyla paylaştı.</p></div>
  </div>
  <div class="box warn"><div class="t">Tuzak: "Akşemseddin mikrobu keşfetti"</div>Bu cümle anlamı değiştirir. Akşemseddin görünmez canlıların varlığını ve bulaşmadaki rolünü <b>öngördü</b>; bu canlıları gözle ya da araçla gözlemedi. Fikrin bilimsel bilgiye dönüşmesi için gözlem (Leeuwenhoek), kontrollü deney (Pasteur) ve belirli bir mikrop ile belirli bir hastalık arasındaki ilişkiyi gösteren kanıt (Koch, 1882'de verem etkeni) gerekti. Bir fikrin değerini küçümsemeden "öngörü" ile "kanıtlanmış bilgi"yi ayırmak bilimin doğasını anlamanın ilk adımıdır.</div>

  <h3>3.3 Aşıdan CRISPR'a: dönüm noktaları</h3>
  <p>Aşağıdaki tabloda her dönüm noktası dört soruyla incelenmiştir. Tarihler yuvarlanmıştır; bir buluş çoğu zaman tek bir günde değil, yıllara yayılan bir çalışmayla ortaya çıkar.</p>
  <table>
    <tr><th>Dönüm noktası</th><th>Hangi soruyu cevapladı? Hangi kanıta dayandı?</th><th>İnsan hayatına katkısı</th><th>Doğurduğu yeni soru</th></tr>
    <tr><td><b>Aşı</b> · Jenner (1796); Pasteur (kuduz aşısı, 1885)</td><td>Bir hastalığa karşı önceden koruma sağlanabilir mi? Jenner inek çiçeği geçirenlerin çiçek hastalığına yakalanmadığını gözledi ve bunu bir denemeyle sınadı.</td><td>Çiçek hastalığı 1980'de yeryüzünden silinmiş ilan edildi; çocuk felci, kızamık gibi hastalıklar aşılamayla büyük ölçüde azaldı.</td><td>Her hastalığa aşı geliştirilebilir mi?</td></tr>
    <tr><td><b>Antibiyotik</b> · Fleming (1928); ilaç olarak üretimi 1940'lar</td><td>Bakterileri öldüren ama insana zarar vermeyen bir madde var mı? Fleming küf bulaşmış bir kültürde küfün çevresinde bakteri üremediğini gözledi.</td><td>Yara ve zatürre gibi bakteriyel enfeksiyonlardan ölümler büyük ölçüde azaldı; ameliyatlar daha güvenli hâle geldi.</td><td>Virüslere karşı da benzer ilaçlar bulunabilir mi?</td></tr>
    <tr><td><b>Kalıtım</b> · Mendel (1866)</td><td>Özellikler kuşaktan kuşağa nasıl aktarılır? Binlerce bezelye bitkisinde yapılan çaprazlamaların sayılması.</td><td>Bitki ve hayvan ıslahına bilimsel temel; kalıtsal hastalıkların anlaşılması.</td><td>Kalıtsal birimler hücrenin neresinde, neyden yapılmış?</td></tr>
    <tr><td><b>DNA'nın yapısı</b> · Watson ve Crick (1953)</td><td>Kalıtsal bilgi nasıl saklanır ve kopyalanır? Rosalind Franklin'in X-ışını kırınım verisi (Fotoğraf 51), Maurice Wilkins'in çalışmaları ve Chargaff'ın baz oranı verileri birleştirilerek çift sarmal modeli kuruldu.</td><td>Genetik tanı, adli bilim ve biyoteknolojinin temeli.</td><td>Genler nasıl okunur, nasıl değiştirilebilir?</td></tr>
    <tr><td><b>Rekombinant DNA</b> · 1970'ler</td><td>Bir canlının geni başka bir canlıya aktarılıp çalıştırılabilir mi?</td><td>İnsan insülini bakterilere ürettirildi ve 1980'lerin başında kullanıma girdi; şeker hastaları için güvenilir ve bol insülin.</td><td>Hangi ilaçlar daha bu yolla üretilebilir?</td></tr>
    <tr><td><b>PZR (polimeraz zincir reaksiyonu)</b> · Mullis (1983; 1993 Nobel Kimya)</td><td>Çok az miktardaki DNA incelenebilecek kadar çoğaltılabilir mi? DNA'nın belirli bir bölgesi laboratuvarda döngüler hâlinde kopyalanır; ideal koşullarda her döngüde kopya sayısı iki katına çıkar: 30 döngüde 2³⁰ ≈ 1 milyar kat.</td><td>Hastalık tanısı (COVID-19 testlerinde virüsün RNA'sı önce DNA'ya çevrilip çoğaltılır), adli bilimde kimlik belirleme, akrabalık testleri.</td><td>Çok az DNA'dan bir canlının bütün genomu okunabilir mi?</td></tr>
    <tr><td><b>Klonlama</b> · Dolly koyunu (1996)</td><td>Yetişkin bir hücrenin çekirdeğindeki bilgi bütün bir canlıyı oluşturabilir mi? Dolly, yetişkin bir hücreden klonlanan ilk memeliydi.</td><td>Hücrelerin gelişim yeteneği üzerine yeni araştırmalar; nesli tehlikedeki türler için tartışılan yeni yollar.</td><td>Klonlamanın sınırları ve etik kuralları ne olmalı?</td></tr>
    <tr><td><b>İnsan Genom Projesi</b> · 1990-2003</td><td>İnsan DNA'sının tam dizisi nedir? Uluslararası bir ekip yaklaşık 3 milyar baz çiftinin sırasını belirledi ve verileri bütün araştırmacılara açık paylaştı.</td><td>Hastalıklarla ilişkili genlerin bulunması, kişiye özel tedavi araştırmaları, biyoinformatik.</td><td>Genlerimiz hastalık riskimizi ne kadar belirler?</td></tr>
    <tr><td><b>CRISPR-Cas</b> · Charpentier ve Doudna (2012; 2020 Nobel Kimya)</td><td>DNA istenen bir noktadan hassasça kesilip düzenlenebilir mi? Bakterilerin virüslere karşı kullandığı bir savunma sistemi laboratuvarda bir "moleküler makasa" dönüştürüldü.</td><td>Kalıtsal hastalıklara yönelik tedavi araştırmaları, hastalığa dayanıklı bitki çeşitleri üzerine çalışmalar.</td><td>İnsan embriyosunda gen düzenleme yapılmalı mı?</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: dönüm noktası = tek kişinin tek anlık buluşu</div>Penisilini Fleming fark etti; ama ilaç olarak saflaştırılıp üretilmesi 1940'larda başka bir ekibin (Florey ve Chain) yıllarca süren çalışmasıyla oldu ve üçü 1945'te Nobel Ödülü'nü paylaştı. DNA modeli Watson ve Crick'in adıyla anılır; ama model Franklin'in, Wilkins'in ve Chargaff'ın verileri olmadan kurulamazdı. İnsan Genom Projesi birçok ülkeden binlerce araştırmacının ortak işidir. Bilim birikimli ve iş birliğine dayalı ilerler.</div>
  <div class="sim">
    <h3>Dönüm noktaları zaman çizelgesi: sırala ve katkıyı keşfet</h3>
    <div class="hint">Aşağıda karışık sırada 12 dönüm noktası var. Hangisinin <b>en önce</b> gerçekleştiğini düşünüyorsan ona dokun; doğruysa olay zaman çizelgesine yerleşir ve "insan hayatına katkısı" ile "doğurduğu yeni soru" kartı açılır. Yanlışsa ipucu alırsın. Renkler katkının alanını gösterir: kırmızı sağlık, mor kalıtım ve biyoteknoloji, mavi temel bilgi ve araçlar. "Karıştır ve baştan başla" ile yeniden oynayabilirsin.</div>
    <div class="ctrl" id="tlPool"></div>
    <div class="ctrl"><button id="tlReset" class="alt">Karıştır ve baştan başla</button><button id="tlShow" class="alt">Hepsini sırala (çözüm)</button></div>
    <div class="svgwrap"><svg id="tlSvg" viewBox="0 0 420 190" role="img" aria-label="Dönüm noktaları zaman çizelgesi" style="max-width:640px;margin:auto"></svg></div>
    <div class="readout" id="tlOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Dönüm noktalarının birbirinin üzerine kurulduğunu. Akşemseddin'in öngörüsünü Leeuwenhoek'in gözlemi, onu Pasteur'ün deneyleri izler; Mendel'in kalıtım ilkeleri olmadan DNA'nın yapısı, DNA'nın yapısı olmadan PZR, İnsan Genom Projesi ve CRISPR-Cas olmazdı. Her kartta bir "yeni soru" var: bir dönüm noktasının cevapladığı soru çoğu zaman bir sonrakinin sorusuna dönüşür. Kırmızı (sağlık) kartların çizelgenin her döneminde bulunması, biyolojinin insan hayatına en doğrudan katkısının sağlık alanında olduğunu da gösterir.</div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>PZR'nin bir döngüsü üç sıcaklık basamağından oluşur: yaklaşık 95 °C'de DNA'nın iki ipliği birbirinden ayrılır; yaklaşık 50-65 °C'de çoğaltılacak bölgenin iki ucunu tanıyan kısa DNA parçaları (primerler) ipliklere bağlanır; 72 °C civarında DNA polimeraz enzimi yeni iplikleri sentezler. Döngü her tekrarlandığında kopya sayısı iki katına çıkar. Yüksek sıcaklıkta bozulmayan bu enzim (Taq polimeraz), kaplıcalarda yaşayan <i>Thermus aquaticus</i> adlı bir bakteriden elde edildi: biyoçeşitliliğin bir laboratuvar yöntemine katkısına güzel bir örnek. CRISPR-Cas9'da ise Cas9 enzimini DNA'daki doğru adrese, o bölgeye eşleşen bir kılavuz RNA götürür. Bu ayrıntılar programın 9. sınıf kapsamında değildir; test sorularında sorulmaz.</div>

  <h3>3.4 Bilgi toplamak ve doğruluğunu değerlendirmek</h3>
  <p>Bir dönüm noktasının insan hayatına katkısını sorgulamak için bilgi toplarız: kitaplar, ansiklopediler, bilimsel dergiler, resmî kurumların sayfaları, belgeseller, uzmanlarla görüşmeler. Program, araştırırken yararlandığın kaynakları <b>not etmeni</b> ve bilginin doğruluğunu değerlendirmek için kaynakların <b>güvenilir olup olmadığını belirlemeni</b> ister. Beş soru sor:</p>
  <table>
    <tr><th>Ölçüt</th><th>Soru</th><th>Uyarı işareti</th></tr>
    <tr><td><b>Yazar / kurum</b></td><td>Kim yazmış? Bu konunun uzmanı mı, bir kurumu var mı?</td><td>Yazar yok, anonim hesap, "bir uzman" gibi belirsiz ifadeler</td></tr>
    <tr><td><b>Tarih</b></td><td>Ne zaman yayımlanmış, güncellenmiş mi?</td><td>Tarih yok; hızla değişen bir konuda eski bilgi</td></tr>
    <tr><td><b>Kanıt</b></td><td>İddia hangi veriye, deneye ya da kaynağa dayanıyor? Kaynak gösterilmiş mi?</td><td>"Bilim insanları kanıtladı" deyip araştırmanın adını vermemek</td></tr>
    <tr><td><b>Hakem / denetim</b></td><td>Başka uzmanlar tarafından incelenmiş mi (hakemli dergi, uzman kurul)?</td><td>Kişisel paylaşım, denetimden geçmemiş metin</td></tr>
    <tr><td><b>Çıkar</b></td><td>Bir ürün satmak, tıklanma ya da paylaşım toplamak amacı var mı?</td><td>"Hemen sipariş ver", abartılı başlıklar, korku ya da mucize dili</td></tr>
  </table>
  <p>Güvenilir kaynaklar bile birbirini tamamlamalıdır: bir bilgiyi en az iki bağımsız ve güvenilir kaynakta karşılaştır. Topladığın bilgiler tutarlıysa onlardan <b>çıkarım</b> yapabilirsin (ör. "aşılama yaygınlaştıkça bu hastalıkların görülme sıklığı azalmıştır"); çıkarımın, kanıtın gösterdiğinden daha büyük bir iddia taşımamalıdır.</p>

  <h3>3.5 Bilimin doğası</h3>
  <p>Hafta 1'de bilimin sınanabilir ve tekrarlanabilir olduğunu söylemiştik. Bilimin doğasının program açısından önemli özellikleri şunlardır; her birini bir dönüm noktasında bulabiliriz:</p>
  <div class="grid2">
    <div class="card"><b>Kanıta dayanır</b><p>Bilimsel bilgi gözlem ve deneyden elde edilen kanıtla desteklenir. Jenner'ın aşı fikrini yaygınlaştıran şey, sınadığı kişinin hastalığa yakalanmamasıydı; Akşemseddin'in fikrinin bilimsel bilgiye dönüşmesi için de kanıt gerekti.</p></div>
    <div class="card"><b>Değişebilir ama keyfî değildir</b><p>Yeni kanıt bulunduğunda bilgi değişebilir. İnsan Genom Projesi öncesinde insanda on binlerce, hatta 100 000 civarında gen olduğu tahmin ediliyordu; proje sonrasında protein kodlayan gen sayısının yaklaşık 20 000 olduğu anlaşıldı. Güçlü kanıtlarla desteklenen bilgiler (ör. hücre teorisi) ise kolay değişmez.</p></div>
    <div class="card"><b>Gözlem ile çıkarım farklıdır</b><p><b>Gözlem</b> duyularla ya da araçlarla doğrudan saptanandır: "küfün çevresinde bakteri üremeyen bir halka var". <b>Çıkarım</b> gözleme dayanan yorumdur: "küf bakterileri öldüren bir madde salgılıyor". Çıkarım sınanana kadar bir açıklama önerisidir.</p></div>
    <div class="card"><b>Yaratıcılık ve hayal gücü içerir</b><p>Watson ve Crick kendileri deney yapmadan başkalarının verilerini birleştirip karton ve metal parçalarla bir model kurdular. Bir veri yığınından bir model çıkarmak hayal gücü ister; model daha sonra kanıtla sınanır.</p></div>
    <div class="card"><b>Toplumsal ve kültürel bağlamdan etkilenir</b><p>İkinci Dünya Savaşı'nda yaralı askerlerin tedavisi ihtiyacı penisilinin seri üretimini hızlandırdı; COVID-19 salgını aşı ve test araştırmalarına büyük kaynak yönlendirdi. Hangi sorunun araştırılacağı, toplumun ihtiyaçlarından ve değerlerinden etkilenir.</p></div>
    <div class="card"><b>Tek bir "bilimsel yöntem" yoktur</b><p>Mendel çaprazlama yapıp saydı (deney), Leeuwenhoek gözledi ve çizdi (betimleyici gözlem), Watson ve Crick model kurdu, İnsan Genom Projesi çok büyük bir veri topladı. Hepsi kanıta dayanır ama izlediği yol soruya göre değişir; basamaklar her zaman aynı sırayla izlenmez.</p></div>
  </div>
  <div class="box def"><div class="t">Kanun ve teori</div><b>Bilimsel kanun</b> doğadaki bir düzenliliği ya da ilişkiyi <b>betimler</b>: Mendel'in kalıtım ilkeleri, özelliklerin kuşaklara hangi oranlarla aktarıldığını söyler. <b>Bilimsel teori</b> düzenliliklerin ve gözlemlerin <b>nedenini açıklar</b>: mikrop teorisi bulaşıcı hastalıkların neden ve nasıl yayıldığını, hücre teorisi canlıların neden hücrelerden oluştuğunu ve yeni hücrelerin nereden geldiğini açıklar. Teori "kanıtlanınca kanuna dönüşen" bir tahmin değildir; ikisi farklı türde bilgidir ve ikisi de yeni kanıtla değişebilir.</div>
  <div class="sim">
    <h3>Gözlem mi, çıkarım mı? Doğru mu, mit mi?</h3>
    <div class="hint">İki tur var. "Gözlem / çıkarım" turunda dönüm noktalarından alınmış her cümlenin doğrudan bir gözlem mi, yoksa gözleme dayanan bir yorum (çıkarım) mu olduğuna karar ver. "Bilimin doğası" turunda her cümlenin bilimin doğasına uygun mu, yoksa yaygın bir mit mi olduğuna karar ver. Her kartta geri bildirim, kararı belirleyen ölçütü gösterir.</div>
    <div class="ctrl" id="kcMode"></div>
    <div id="kcBox"></div>
    <div class="ctrl"><button id="kcReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Gözlemi çıkarımdan ayıran ölçütün cümlenin doğru ya da yanlış olması değil, <b>doğrudan saptanıp saptanmadığı</b> olduğunu: "balon daha çok şişti" ölçülür, "maya daha hızlı çalıştı" ise bu ölçümden yapılan bir yorumdur. Doğru bir çıkarım da hâlâ bir çıkarımdır. İkinci turda bilimin doğasıyla ilgili en yaygın mitleri (teori kanıtlanınca kanun olur, tek bir bilimsel yöntem vardır, bilim toplumdan bağımsızdır, desteklenmeyen hipotez boşa gitmiştir) tanırsın.</div>

  <h3>3.6 Bir araştırmanın yolculuğu: sorudan rapora</h3>
  <p>Araştırmalar aynı sırayı izlemese de çoğunda şu öğeler bulunur. Program, gözlemlerinden ya da merak ettiğin bir konudan yola çıkarak bir problem belirlemeni, araştırılabilir bir soru sormanı ve hipotez üretmeni ister.</p>
  <ol class="steps">
    <li><b>Problem ve araştırılabilir soru:</b> Gözlem: "Kışın evde hamur geç kabarıyor." Araştırılabilir soru, ölçülebilir bir nedeni ve ölçülebilir bir sonucu birbirine bağlar: "Ortam sıcaklığı, mayalı hamurun bir saatteki hacim artışını nasıl etkiler?" "Maya hamuru sever mi?" gibi sorular ölçülemeyen kavramlar içerdiği için doğrudan araştırılamaz.</li>
    <li><b>Hipotez:</b> Soruya gerekçeli ve sınanabilir bir ön cevap: "Ortam sıcaklığı 15 °C'den 35 °C'ye arttıkça hamurun hacim artışı artar, çünkü maya canlıdır ve ılık ortamda daha etkin çalışır." Deneyden sonra hipotez <b>desteklenir</b> ya da <b>desteklenmez</b>; "kesin olarak kanıtlandı" denmez.</li>
    <li><b>Değişkenler ve kontrol grubu:</b> bağımsız değişken (araştırmacının değiştirdiği: sıcaklık), bağımlı değişken (ölçülen: hacim artışı), kontrol değişkenleri (sabit tutulan: un, maya, su, kap). Karşılaştırma için bir kontrol grubu ya da bir başlangıç koşulu belirlenir.</li>
    <li><b>Veri toplama:</b> Ölçümler birden çok kez tekrarlanır; tek bir ölçüm rastlantısal hatalara açıktır. Veriler bir tabloya birimleriyle yazılır; beklenmeyen ölçümler de kaydedilir ve nedenleri not edilir.</li>
    <li><b>Analiz ve sonuç:</b> Ortalamalar hesaplanır, grafik çizilir, sonuç cümlesi kurulur: sonuç yalnız ölçülen aralık ve koşullar için söylenir.</li>
    <li><b>Rapor ve paylaşım:</b> Başkalarının tekrarlayabilmesi için yöntem eksiksiz yazılır; sonuçlar sınıfta, bilimde ise hakemli dergilerde paylaşılır ve eleştiriye açılır.</li>
  </ol>
  <p>Fizik ve kimyada da araştırmacılar benzer biçimde çalışır: biyoloji de doğayı anlamak için gözlem ve deneyden yararlanır. Ancak canlılar üzerinde çalışırken güvenlik ve etik kurallar ayrıca önemlidir (gelecek haftanın konusu).</p>

  <h3>3.7 Bilgiyi dönüştürmek ve kendi cümlelerinle yazmak</h3>
  <p>Topladığın bilgiyi rapora aktarırken iki beceri gerekir. Birincisi <b>bağlamdan kopmadan dönüştürmek</b>: bir tablodaki veriyi grafiğe ya da cümleye çevirirken koşulları (hangi canlıda, hangi aralıkta, kaç tekrarla) korumak. İkincisi <b>anlamı değiştirmeden kendi cümlelerinle yeniden ifade etmek</b>: kopyalamadan, ama ekleme, abartma ya da çıkarma yapmadan yazmak.</p>
  <table>
    <tr><th>Özgün bilgi</th><th>Anlamı koruyan ifade</th><th>Anlamı değiştiren ifade</th></tr>
    <tr><td>Fleming 1928'de küf bulaşmış bir bakteri kültüründe küfün çevresinde bakterilerin üremediğini gözledi.</td><td>1928'de Fleming, küf üremiş bir kültürde küfün yakınında bakteri olmadığını fark etti.</td><td>"Fleming 1928'de bütün hastalıkları tedavi eden ilacı buldu." (abartma; gözlem ilaçla karıştırıldı)</td></tr>
    <tr><td>Bir araştırmada farelerde bir genin baskılanması bir tümör türünün büyümesini yavaşlattı.</td><td>Farelerde yapılan bir çalışmada, bir genin etkisi azaltıldığında bir tümör türü daha yavaş büyüdü.</td><td>"Bilim insanları kanseri yenen geni buldu!" (bağlamdan kopma: fare → insan, yavaşlama → yenme)</td></tr>
  </table>
  <div class="box def"><div class="t">Araştırma raporu kurgusu</div>1) <b>Başlık:</b> soruyu yansıtan kısa bir başlık · 2) <b>Problem ve araştırılabilir soru</b> · 3) <b>Hipotez</b> (gerekçesiyle) · 4) <b>Yöntem:</b> değişkenler, kontrol grubu, malzemeler, adımlar, tekrar sayısı, güvenlik önlemleri · 5) <b>Veriler:</b> birimli tablo ve grafik, beklenmeyen ölçümler ve nedenleri · 6) <b>Sonuç ve tartışma:</b> hipotez desteklendi mi; sonuç hangi koşullar için geçerli; hata kaynakları; yeni sorular · 7) <b>Kaynakça:</b> yararlanılan kaynaklar ve güvenilirlik notları · 8) <b>Öz değerlendirme:</b> neyi öğrendim, nerede zorlandım, raporu yeniden yazsam neyi değiştirirdim. Bu sıra bir kalıptır, kural değil: gözleme dayalı bir araştırmada "deney" yerine "gözlem planı" yazılır.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Telefonda bir haber başlığı: bağlamdan kopan bilgi</h3>
    <p><b>Durum:</b> İzmit'te otobüste telefonuna bakan biri bir haber başlığı görüyor: "Bilim insanları kanseri yenen geni buldu!" Haberi okumadan paylaşmak üzere. Haberin sonunda küçük harflerle özgün makaleye bir bağlantı var.</p>
    <p><b>Kavramla bağ:</b> Bilgiyi bağlamdan kopmadan dönüştürme ve anlamı değiştirmeden yeniden ifade etme (BİY.9.1.2 b-c); kaynağın güvenilirliği (BİY.9.1.1 ç).</p>
    <p><b>Analiz:</b> Bağlantıya gidince özgün makalenin bir hakemli dergide yayımlandığı, çalışmanın <b>farelerde</b> yapıldığı ve bir genin etkisi azaltılınca <b>bir tümör türünün büyümesinin yavaşladığı</b> görülüyor. Başlık üç yerde anlamı değiştirmiş: fare → insan, bir tümör türü → kanser, yavaşlama → yenme. Haberin yazarı bir muhabir; tıklanma amacı başlığı abartmış olabilir. Asıl kaynak güvenilir, başlık güvenilir değil.</p>
    <p><b>Sonuç:</b> Paylaşmadan önce özgün kaynağa git; iddiayı kanıtın söylediği kadar aktar: "Farelerde yapılan bir çalışmada bir tümör türünün büyümesi yavaşladı." Çok paylaşılması bir bilgiyi doğru yapmaz.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfakta kabarmayan hamur: bir araştırma sorusu doğuyor</h3>
    <p><b>Durum:</b> Kış günü mutfakta yoğrulan mayalı hamur, yazın olduğu kadar kabarmıyor. Evde "maya bozuk" mu, "un mu farklı", yoksa "mutfak mı soğuk" tartışılıyor.</p>
    <p><b>Kavramla bağ:</b> Gözlemden araştırılabilir soruya, hipoteze ve kontrollü deneye geçiş; tekrarlı ölçüm ve ortalama.</p>
    <p><b>Hesap:</b> Üç olası neden var; aynı anda hepsini değiştirmek sonucu yorumsuz bırakır. Önce yalnız sıcaklık değiştirilir: aynı paketten un ve maya, aynı tarif, aynı kaplar; biri soğuk tezgâhta (yaklaşık 15 °C), biri ılık bir yerde (yaklaşık 30 °C). Her koşul üç kez denenir ve bir saatteki hacim artışı ölçülür: soğukta %20, %30, %25 → ortalama (20 + 30 + 25) / 3 = <b>%25</b>; ılıkta %85, %95, %90 → ortalama <b>%90</b> (sayılar örnek amaçlıdır).</p>
    <p><b>Sonuç:</b> Bu koşullarda ılık ortamda hamur belirgin biçimde daha çok kabardı; "mutfak soğuk" hipotezi desteklendi. "Maya bozuk" ve "un farklı" hipotezleri ise bu deneyle sınanmadı; onlar için ayrı deneyler gerekir. Bir deney bir soruyu cevaplar. (Mayanın sıcaklığa neden böyle tepki verdiği, enzimler konusunda Tema 1'in ilerleyen haftalarında işlenecek.)</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Depremden sonra kimlik belirleme: üç dönüm noktası bir arada</h3>
    <p><b>Durum:</b> Büyük depremlerden sonra kimliği belirlenemeyen kişilerin yakınlarıyla eşleştirilmesinde DNA incelemesi kullanılır. Bazen elde yalnız çok az miktarda, kısmen bozulmuş bir örnek vardır.</p>
    <p><b>Kavramla bağ:</b> DNA'nın yapısının bilinmesi (1953), PZR (1983) ve insan genomu bilgisinin (2003) insan hayatına birlikte katkısı (BİY.9.1.1 a).</p>
    <p><b>Hesap:</b> Örnekte aranan DNA bölgesinin yalnız 10 kopyası bulunsun. İdeal koşullarda her PZR döngüsü kopya sayısını iki katına çıkarır; 25 döngü sonra 10 × 2²⁵ = 335 544 320, yani yaklaşık <b>335 milyon</b> kopya olur: incelenebilecek kadar çok.</p>
    <p><b>Sonuç:</b> Bir yakının DNA'sıyla karşılaştırma, DNA'nın yapısı ve kalıtım bilgisi sayesinde mümkündür; PZR çok az örneği bile çalışılabilir hâle getirir. Aynı yöntem hastalık tanısında ve adli bilimde de kullanılır. Bu bilgiler kişisel ve hassas olduğu için kim tarafından, hangi izinle kullanılacağı ayrıca etik bir sorudur (gelecek hafta).</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Bisiklet kazası ve bir sosyal medya önerisi</h3>
    <p><b>Durum:</b> Kartepe yolunda bisikletten düşen birinin dizinde derin bir sıyrık var. Telefondaki bir paylaşım "yaraya diş macunu sür, mikrop kapmaz" diyor. Sağlık kuruluşunda ise yara temizleniyor, aşı kartına bakılıyor ve hekim gerekirse antibiyotik yazacağını söylüyor.</p>
    <p><b>Kavramla bağ:</b> Pasteur ve mikrop teorisi (temizlik ve mikroptan arındırma), aşı ve antibiyotik dönüm noktalarının bir sağlık hizmetinde birleşmesi; kaynağın güvenilirliği.</p>
    <p><b>Analiz:</b> Paylaşımın yazarı, tarihi ve kanıtı yok; diş macunu yara için üretilmiş bir ürün değildir. Sağlık kuruluşunun uyguladığı adımlar ise dönüm noktalarına dayanır: yaranın temizlenmesi, hastalıkların mikroorganizmalarla bulaştığının anlaşılmasının (Akşemseddin'in öngörüsü, Pasteur ve Koch'un kanıtları) bir sonucudur; aşı kartı kontrolü aşılamanın; gerektiğinde verilen antibiyotik ise Fleming'in gözleminin bir sonucudur. Antibiyotik bakterilere etki eder, virüslere etki etmez; bu yüzden yalnız hekim önerisiyle kullanılır.</p>
    <p><b>Sonuç:</b> Sağlıkla ilgili bir öneriyi uygulamadan önce kaynağını sor; resmî sağlık kurumlarının ve hekimin önerisini esas al. Sıradan bir yara bakımında bile yüzyıllar süren bilimsel birikim vardır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Araştırılabilir soru atölyesi</h3>
    <div class="hint">Bir senaryo seç. Önce araştırılamayan merak sorusunu, araştırılabilir hâle getiren seçeneği bul. Sonra bir rol düğmesi seç (bağımsız, bağımlı ya da kontrol) ve o role uyan değişken kartlarına dokun; aynı rolle yeniden dokunduğun kartın rolü kalkar. Deneyle ilgisi olmayan kartları "—" bırak. "Değişkenleri kontrol et" düğmesi her kartı değerlendirir ve iyi bir hipotez örneği gösterir.</div>
    <div class="ctrl" id="sqSc"></div>
    <div id="sqBox"></div>
    <div class="readout" id="sqOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir merak sorusunun araştırılabilir olması için ölçülebilir bir neden (bağımsız değişken) ile ölçülebilir bir sonucu (bağımlı değişken) bağlaması gerektiğini. "Sever mi?", "daha güzel mi?", "neden daha mutlu?" gibi sorular ölçülemeyen kavramlar içerir. Her senaryoda tam bir bağımsız ve bir bağımlı değişken vardır; sonucu etkileyebilecek öteki etkenler kontrol değişkeni olarak sabit tutulur; lezzet, güzellik ya da renk gibi ilgisiz özellikler değişken olarak seçilmez.</div>
  <div class="sim">
    <h3>Kaynak dedektifi: bu bilgi ne kadar güvenilir?</h3>
    <div class="hint">Her kartta bir kaynağın özellikleri yazıyor. Kartı oku ve kaynağın sağladığını düşündüğün ölçütleri işaretle; güven göstergesi işaretlerine göre anında değişir. "Kontrol et" düğmesi doğru değerlendirmeyi ve gerekçesini gösterir. "Sonraki kart" ile altı kartı tamamla.</div>
    <div id="ksCard"></div>
    <div id="ksCrit"></div>
    <div class="ctrl"><button id="ksCheck">Kontrol et</button><button id="ksPrev" class="alt">← Önceki kart</button><button id="ksNext" class="alt">Sonraki kart →</button></div>
    <div class="readout" id="ksOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Güvenilirliğin tek bir ölçütle değil, birkaç ölçütün birlikte değerlendirilmesiyle belirlendiğini. Hakemli bir makale ve resmî bir sağlık kurumunun güncel sayfası beş ölçütü de sağlar; anonim bir paylaşım hiçbirini sağlamaz. İki kart özellikle düşündürür: uzmanların yazdığı ama 1990 basımı bir kitap güvenilir bir kaynaktır ama <b>güncel değildir</b> (bilimsel bilgi değişebilir); abartılı başlıklı bir haber ise <b>güvenilir bir kaynağa</b> bağlantı verse de onu bağlamından koparmıştır. Çözüm, özgün kaynağa gitmek ve bilgiyi en az iki bağımsız kaynakta karşılaştırmaktır.</div>
  <div class="sim">
    <h3>Sanal deney: sıcaklık mayanın CO₂ üretimini nasıl etkiler?</h3>
    <div class="hint">Şekerli suya maya eklenmiş bir şişenin ağzına balon geçirildiğini düşün: maya çalıştıkça açığa çıkan CO₂ balonu şişirir ve 20 dakikada toplanan gaz hacmi (mL) ölçülür. Sıcaklığı seç, tekrar sayısını belirle ve "Ölç ve tabloya ekle" düğmesine bas. Farklı sıcaklıklarda ölçüm yapıp grafiği tamamla. Şeker miktarı bir kontrol değişkenidir: kutuyu işaretleyip şekeri 10 g'a çıkarırsan ne olduğunu gör. Değerler temsilî bir modelden gelir; gerçek deneyde sayılar farklı olabilir.</div>
    <div class="ctrl">
      <label>Sıcaklık <input type="range" id="myT" min="5" max="55" step="10" value="25"><output id="myTo">25</output> °C</label>
      <label>Tekrar sayısı <input type="range" id="myN" min="1" max="5" step="1" value="1"><output id="myNo">1</output></label>
      <label><input type="checkbox" id="myS"> Şekeri 10 g'a çıkar (standart: 5 g)</label>
    </div>
    <div class="ctrl"><button id="myRun">Ölç ve tabloya ekle</button><button id="myClr" class="alt">Tabloyu temizle</button></div>
    <div class="svgwrap"><svg id="mySvg" viewBox="0 0 420 240" role="img" aria-label="Sıcaklık ve CO2 hacmi grafiği" style="max-width:560px;margin:auto"></svg></div>
    <div id="myTab"></div>
    <div class="readout" id="myOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Kontrollü bir deneyin üç önemli öğesini. <b>Tekrar:</b> 35 °C'de tek bir deneme 32 mL verir, beş denemenin ortalaması ise 30 mL'dir; tek ölçüme dayanan sonuç rastlantısal hataya açıktır. <b>Kontrol değişkeni:</b> şeker miktarı değiştirilen bir ölçüm (ör. 45 °C'de 10 g şekerle ortalama 24 mL) öteki ölçümlerle karşılaştırılamaz; simülasyon bu durumda seni uyarır. <b>Sonuç cümlesi:</b> modelde CO₂ hacmi 15 °C'de 8, 25 °C'de 18, 35 °C'de 30 mL'ye çıkar, 45 °C'de 20'ye iner; 5 °C ve 55 °C'de yalnız yaklaşık 2 mL'dir. Doğru sonuç yalnız ölçülen aralık için söylenir: "5-55 °C arasında en çok CO₂ 35 °C'de açığa çıktı; bu sıcaklığa kadar arttı, sonra azaldı."</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Zaman çizelgesinde (3. sekme) her kartın "yeni soru"suna bak: hangi kartın sorusu, çizelgede daha sonra gelen bir kartın cevapladığı soruya en yakın? &nbsp; 2) Soru atölyesinde "Bisiklet ve nabız" senaryosunda sürüş süresini kontrol değil bağımsız değişken yaparsan deney neden iki bağımsız değişkenli olur? &nbsp; 3) Kaynak dedektifinde 1990 basımı kitap hangi ölçütü sağlamıyor; bu, kitabın "yanlış" olduğu anlamına mı gelir? &nbsp; 4) Sanal deneyde önce tek tekrarla, sonra beş tekrarla 35 °C'yi ölç. Ortalama ne kadar değişti? Sonra şekeri 10 g yapıp 45 °C'yi ölç: sonuç cümlesi neden geçersiz hâle geliyor?</div>
  <div class="box life"><div class="t">Zenginleştirme (isteğe bağlı)</div>Program, Nobel Ödülü almış bilim insanlarının keşiflerini bilimin doğası ve araştırma süreçleri bağlamında anlatan kısa video ya da animasyonlar hazırlamayı önerir. Örnekler: Baruch Blumberg (1976, hepatit B virüsüyle ilgili keşifler), Robert Edwards (2010, tüp bebek yöntemi), Katalin Karikó ve Drew Weissman (2023, mRNA aşılarının geliştirilmesini sağlayan buluşlar). Birini seç; araştırmanın sorusunu, kanıtını, insan hayatına katkısını ve bilimin doğasının hangi özelliklerini gösterdiğini bir dakikalık bir anlatıma dönüştür. Kaynaklarını ve güvenilirlik değerlendirmeni ekle.</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Fleming'in 1928'deki gözleminden alınan aşağıdaki cümleleri gözlem ve çıkarım olarak ayır. (1) Petri kabında bir küf kolonisi üremiş. (2) Küfün çevresinde bakteri kolonisi bulunmayan bir halka var. (3) Küf, bakterilerin üremesini durduran bir madde salgılıyor. (4) Bu madde insanlardaki bakteriyel hastalıkları tedavi etmekte kullanılabilir.</h3>
    <ol class="steps"><li>(1) ve (2) <b>gözlemdir</b>: petri kabına bakan herkes aynı şeyi görebilir ve ölçebilir (halkanın çapı gibi).<div class="why">Gözlemin ölçütü doğrudan, duyularla ya da araçla saptanabilmesidir; yorum içermez.</div></li><li>(3) <b>çıkarımdır</b>: "madde salgılıyor" doğrudan görülmedi; halka gözleminden yapılan bir açıklamadır. Sınamak için küfün yetiştiği sıvı süzülüp bakterilere eklenebilir.<div class="why">Bir çıkarım doğru çıkabilir; ama sınanana kadar açıklama önerisi olarak kalır.</div></li><li>(4) daha ileri bir <b>çıkarım ve hipotezdir</b>: petri kabındaki bir gözlemden insan vücuduna genelleme yapıyor. Sınanması 1940'larda maddenin saflaştırılması ve hastalarda denenmesiyle oldu.<div class="why">Çıkarım, kanıtın kapsadığı koşullardan (petri kabı) uzaklaştıkça yeni kanıt gerektirir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · "Bitkiler müziği sever mi?" sorusunu araştırılabilir bir soruya dönüştür; bağımsız, bağımlı ve kontrol değişkenlerini ve kontrol grubunu belirt.</h3>
    <ol class="steps"><li>Araştırılabilir soru: "Günde 2 saat müzik dinletilen fasulye fidelerinin 3 haftalık boy artışı, müzik dinletilmeyen fidelerinkinden farklı mıdır?"<div class="why">"Sevmek" ölçülemez; yerine ölçülebilir bir sonuç (boy artışı, cm) konuldu.</div></li><li>Bağımsız değişken: müzik dinletilip dinletilmemesi. Bağımlı değişken: 3 haftalık boy artışı. Kontrol değişkenleri: tohum çeşidi, toprak, su, ışık süresi, sıcaklık, saksı.<div class="why">Sonucu etkileyebilecek her etken iki grupta da aynı tutulmalı; yoksa farkın müzikten mi başka bir etkenden mi kaynaklandığı bilinemez.</div></li><li>Kontrol grubu: aynı koşullarda müzik dinletilmeyen fideler. Her grupta tek fide değil, örneğin 10'ar fide kullanılır.<div class="why">Fideler arasında doğal farklar vardır; çok sayıda birey ve tekrar, rastlantısal farkların sonucu yanıltmasını azaltır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Canlılar kendiliğinden oluşur mu? 17. yüzyılda Redi, üstü açık ve tülle örtülü kavanozlara et koyup kurtçukların yalnız sineklerin ulaşabildiği ette oluştuğunu gösterdi. Yine de birçok kişi mikroorganizmaların kendiliğinden oluştuğuna inanmayı sürdürdü. Kapalı şişelerde kaynatılan et suyunun bozulmaması da "hava kesildiği için yaşam oluşamadı" diye yorumlandı. Pasteur 1860'larda kuğu boyunlu şişeyle bu itirazı nasıl cevapladı ve bu öykü bilimin doğası hakkında ne söyler?</h3>
    <ol class="steps"><li>Pasteur et suyunu ağzı açık ama uzun, kıvrık boyunlu şişelerde kaynattı: <b>hava girebiliyor</b>, ama havadaki toz ve mikroorganizmalar kıvrımda takılıyordu. Et suyu uzun süre bozulmadı; boyun kırılınca kısa sürede bozuldu.<div class="why">Eleştirinin değişkeni "hava"ydı. Pasteur havayı serbest bırakıp yalnız mikroorganizmaların ulaşmasını değiştirdi: tek değişkenli bir deney.</div></li><li>Çıkarım: et suyundaki mikroorganizmalar kendiliğinden oluşmaz, dışarıdan (havadaki tozla) gelir; canlı canlıdan oluşur.<div class="why">Hafta 1'de gördüğümüz biyogenez ilkesi; sterilizasyon ve pastörizasyonun dayanağı.</div></li><li>Bilimin doğası: (a) bilgi <b>birikimlidir</b>: Redi'den Pasteur'e iki yüzyıl; (b) bilim <b>eleştiriyle</b> ilerler: Pasteur'ün düzeneği bir itiraza cevap olarak tasarlandı; (c) bilgi <b>kanıtla değişebilir</b>: yüzyıllarca kabul gören bir görüş terk edildi; (d) <b>yaratıcılık</b>: kıvrık boyun, problemi çözen özgün bir tasarımdı.<div class="why">"Pasteur tek bir deneyle her şeyi çözdü" demek, bilimin birikimli ve eleştiriye açık doğasını gözden kaçırır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir grup, şekerli suya maya ekleyip balonla 20 dakikada toplanan CO₂ hacmini ölçüyor (her sıcaklıkta 3 tekrar). 15 °C: 7, 9, 8 mL · 25 °C: 17, 20, 17 mL · 35 °C: 31, 29, 12 mL · 45 °C: 22, 19, 19 mL. 35 °C'deki üçüncü denemede balonun ağzının gevşek olduğu not edilmiş. (a) Ortalamaları hesapla. (b) 12 mL'lik ölçüm için ne yapılmalı? (c) Bir sonuç cümlesi yaz.</h3>
    <ol class="steps"><li>(a) 15 °C: (7 + 9 + 8) / 3 = <b>8 mL</b>; 25 °C: (17 + 20 + 17) / 3 = <b>18 mL</b>; 45 °C: (22 + 19 + 19) / 3 = <b>20 mL</b>. 35 °C'de üç ölçümün ortalaması (31 + 29 + 12) / 3 = 24 mL olur.<div class="why">Ortalama, rastlantısal farkları dengeler; ama sistematik bir hata (kaçıran balon) ortalamayı da bozar.</div></li><li>(b) Ölçüm silinmez; tabloda bırakılır, nedeni (gevşek balon) not edilir ve deneme aynı koşullarda tekrarlanır. Tekrarda 30 mL ölçülürse ortalama (31 + 29 + 30) / 3 = <b>30 mL</b> olur; raporda hangi ölçümün neden yinelendiği açıkça yazılır.<div class="why">Beklenmeyen veriyi sessizce atmak dürüstlük ilkesine aykırıdır; hatanın kaynağını kaydedip denemeyi yinelemek ise bilimsel bir davranıştır.</div></li><li>(c) "Bu deneyde 15-35 °C arasında sıcaklık arttıkça maya daha çok CO₂ açığa çıkardı (8 → 18 → 30 mL); 45 °C'de bu miktar azaldı (20 mL)." Sonuç ölçülen aralık ve koşullar (5 g şeker, 20 dakika) için geçerlidir.<div class="why">Sonuç cümlesi bağımsız ve bağımlı değişkeni ilişkilendirir, sayılarla desteklenir ve ölçülmeyen aralıklara genellenmez.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · PZR'de ideal koşullarda her döngü kopya sayısını iki katına çıkarır. Bir örnekte aranan DNA bölgesinin 100 kopyası var ve incelemek için en az 1 milyar (10⁹) kopya gerekiyor. (a) En az kaç döngü gerekir? (b) Örnekte başta 1000 kopya olsaydı? (c) Merak sorusundaki A ve B örneklerini yorumla.</h3>
    <ol class="steps"><li>(a) 100 × 2ⁿ ≥ 10⁹ ⇒ 2ⁿ ≥ 10⁷. 2²³ = 8 388 608 &lt; 10⁷, 2²⁴ = 16 777 216 ≥ 10⁷: en az <b>24 döngü</b>. Kontrol: 100 × 2²³ = 838 860 800 (yetmez), 100 × 2²⁴ = 1 677 721 600 (yeter).<div class="why">2¹⁰ ≈ 10³ yaklaşımıyla 10⁷ ≈ 2²³,³ tahmin edilir; tam değer için komşu iki kuvvet denenir.</div></li><li>(b) 1000 × 2ⁿ ≥ 10⁹ ⇒ 2ⁿ ≥ 10⁶; 2¹⁹ = 524 288 yetmez, 2²⁰ = 1 048 576 yeter: <b>20 döngü</b>. Başlangıçta 10 kat fazla kopya, yaklaşık 3-4 döngü (2³ = 8 &lt; 10 &lt; 16 = 2⁴) daha erken eşiğe ulaşmak demektir.<div class="why">Üslü büyümede başlangıç miktarındaki kat farkı, döngü sayısında küçük bir toplama farkına dönüşür.</div></li><li>(c) Aynı eşiğe B 20., A 25. döngüde ulaşıyorsa B'nin başlangıç kopya sayısı A'nınkinin 2²⁵⁻²⁰ = 2⁵ = <b>32 katıdır</b>. Daha erken pozitif çıkan örnekte başta daha çok genetik materyal vardır.<div class="why">Sık yapılan hata "daha çok döngü = daha çok virüs" sanmaktır; tersine, eşiğe ulaşmak için ne kadar çok döngü gerekiyorsa başlangıç miktarı o kadar azdır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Şu metni oku: "1953'te Watson ve Crick, kendileri X-ışını deneyi yapmadan; Franklin'in X-ışını kırınım fotoğrafını, Wilkins'in çalışmalarını ve Chargaff'ın DNA'daki A ile T, G ile C miktarlarının eşit olduğunu gösteren verilerini birleştirerek çift sarmal modelini önerdi. Aynı dönemde başka bir ünlü bilim insanının önerdiği üçlü sarmal modeli verilerle uyuşmadığı için kabul görmedi." (a) Metinde bilimin doğasının hangi özellikleri görülür? (b) Metni anlamını değiştirmeden iki cümleyle yeniden yaz.</h3>
    <ol class="steps"><li>(a) <b>Kanıta dayanma:</b> model kırınım verisine ve baz oranlarına dayandı; verilerle uyuşmayan üçlü sarmal reddedildi. <b>Yaratıcılık ve hayal gücü:</b> veriler hazır bir cevap vermiyordu, bir model hayal edilip kuruldu. <b>Birikim ve iş birliği:</b> en az dört araştırmacının verisi birleşti. <b>Değişebilirlik:</b> ünlü bir bilim insanının modeli bile kanıta uymayınca terk edildi.<div class="why">Bilimde bir fikrin kabulünü belirleyen, öneren kişinin ünü değil kanıtla uyumudur.</div></li><li>(b) Örnek: "Watson ve Crick 1953'te deney yapmadan, Franklin'in, Wilkins'in ve Chargaff'ın verilerini bir araya getirerek DNA'nın çift sarmal modelini önerdi. O yıllarda önerilen üçlü sarmal modeli ise verilerle çeliştiği için kabul edilmedi."<div class="why">Kopyalamadan yazıldı; ama hiçbir bilgi eklenmedi, çıkarılmadı ya da abartılmadı: tarih, veri sahipleri ve reddedilme gerekçesi korundu.</div></li><li>Anlamı değiştiren bir örnek: "Watson ve Crick DNA'yı keşfetti." DNA 19. yüzyılda bulunmuştu; 1953'ün katkısı <b>yapısının</b> modelidir. Franklin'in verisinin bu modeldeki yeri, bilim etiği açısından gelecek hafta ayrıca tartışılacak.<div class="why">"Yapısını modelledi" ile "keşfetti" arasındaki fark küçük görünür ama bilgiyi bağlamından koparır.</div></li></ol></div>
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
    <div class="card"><b>Dönüm noktaları ve katkıları</b>Akşemseddin (15. yy, görünmez canlılarla bulaşma fikri) · Leeuwenhoek (1670'ler, mikroorganizmalar) · Jenner (1796, aşı; çiçek 1980'de silindi) · Mendel (1866, kalıtım) · Pasteur (kuğu boyunlu şişe; kuduz aşısı 1885) · Fleming (1928, penisilin) · DNA çift sarmalı (1953; Watson, Crick, Franklin, Wilkins) · rekombinant DNA (insülin) · PZR (1983) · Dolly (1996) · İnsan Genom Projesi (1990-2003) · CRISPR-Cas (2012) · Aziz Sancar (2015, DNA onarımı). Alanlar: sağlık, gıda, çevre, enerji.</div>
    <div class="card"><b>Bilgi toplama ve doğruluk</b>"Ne Biliyorum? / Ne Bilmek İstiyorum? / Ne Öğrendim?" tablosu. Kaynağı not et; beş ölçüt: yazar/kurum, tarih, kanıt, hakem/denetim, çıkar. Bilgiyi en az iki bağımsız güvenilir kaynakta karşılaştır; çıkarımın kanıttan büyük olmasın.</div>
    <div class="card"><b>Bilimin doğası</b>Kanıta dayanır; yeni kanıtla değişebilir ama keyfî değildir; gözlem doğrudan saptanır, çıkarım yorumdur; yaratıcılık ve hayal gücü içerir; toplumsal-kültürel bağlamdan etkilenir; tek bir bilimsel yöntem yoktur. Kanun betimler, teori açıklar; teori kanuna dönüşmez.</div>
    <div class="card"><b>Araştırma ve rapor</b>Problem → araştırılabilir soru (ölçülebilir neden + sonuç) → hipotez (desteklenir/desteklenmez) → bağımsız, bağımlı, kontrol değişkenleri ve kontrol grubu → tekrarlı veri → ortalama, grafik, sonuç cümlesi (yalnız ölçülen aralık) → rapor, kaynakça, öz değerlendirme. Bilgiyi bağlamından koparmadan ve anlamını değiştirmeden kendi cümlelerinle yaz.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Bir öngörüyü kanıtlanmış bilgiyle karıştırmak ya da dönüm noktasını tek bir kişinin tek anlık buluşu sanmak: Akşemseddin mikrobu öngördü, gözlemlemedi; penisilin ilacı ve DNA modeli birçok araştırmacının birikimiyle ortaya çıktı.</li>
    <li>Gözlem ile çıkarımı karıştırmak: "balon daha çok şişti" gözlemdir, "maya daha hızlı çalıştı" çıkarımdır; doğru bir çıkarım da çıkarımdır.</li>
    <li>Teorinin kanıtlanınca kanuna dönüştüğünü ya da tek bir bilimsel yöntem olduğunu sanmak: kanun betimler, teori açıklar; araştırmanın yolu soruya göre değişir.</li>
    <li>Bir bilgiyi çok paylaşıldığı, "bilim insanları kanıtladı" dediği ya da bir zamanlar güvenilir bir kitapta yazdığı için doğru kabul etmek: yazar, tarih, kanıt, hakem ve çıkar birlikte değerlendirilir.</li>
    <li>Deneyde birden çok etkeni aynı anda değiştirmek, tek ölçümle yetinmek, beklenmeyen ölçümü kayıt dışı bırakmak ya da sonucu ölçülmeyen koşullara genellemek.</li>
  </ol>
  <div class="box def"><div class="t">"Ne Öğrendim?" sütununu şimdi doldur</div>3. sekmede başladığın tabloya dön. Seçtiğin dönüm noktasıyla ilgili öğrendiklerini kendi cümlelerinle yaz; her bilginin yanına kaynağını ve güvenilirlik notunu ekle. Hangi sorunun cevabını bulamadın? O soru, gelecekteki bir araştırmanın sorusu olabilir. İstersen kısa bir öğrenme günlüğü yazıp portfolyona ekle.</div>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div><b>Hafta 10 · Bilim etiği: vaka çözümlemeleri (BİY.9.1.3).</b> Bu hafta bilimin nasıl bilgi ürettiğine baktık. Gelecek hafta bu sürecin etik boyutunu gerçek vakalar üzerinden çözümleyeceğiz: Rosalind Franklin'in verisinin DNA modelindeki yeri ve 1962 Nobel Fizyoloji veya Tıp Ödülü, HeLa hücrelerinin bir hastadan habersiz alınıp çoğaltılması, aşı araştırmalarında uyulması gereken kurallar ve "deprem, salgın gibi acil durumlar etik kuralların gevşetilmesini haklı çıkarır mı?" sorusu. Bu çözümleme, programın fen liselerinde zorunlu tuttuğu zenginleştirme uygulamasıdır.<br><b>Ara değerlendirme:</b> AD-2, Hafta 12'den sonra yapılacak ve Hafta 5-12'yi (bu haftanın dönüm noktaları ve bilimin doğası dahil) kapsayacak.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> Söğüt kabuğundaki maddelerin incelenmesi aspirinin geliştirilmesine yol açtı; ilk antibiyotik penisilin de bir küf mantarından elde edildi. Bu örnekler biyoçeşitliliğin hangi ekosistem hizmetine girer?","o":["Sağlayıcı hizmet: ilaç hammaddeleri ve genetik kaynaklar","Düzenleyici hizmet: ekosistem süreçleriyle sel, erozyon ve iklimin denetlenmesi","Kültürel hizmet: doğanın eğitsel ve estetik yararları","Destekleyici hizmet: toprak oluşumu ve birincil üretim"],"a":0,"e":"Ekosistemden doğrudan elde edilen ürünler (besin, su, odun, ilaç hammaddesi, genetik kaynak) sağlayıcı hizmettir (H8). Bu hafta: dönüm noktalarının bir bölümü (penisilin, CRISPR-Cas) doğadaki canlıların dikkatle incelenmesinden doğdu."},
 {"s":"<span class='tag'>2 hafta önce</span> Penisilin, bakterilerin hücre duvarı yapımını engelleyerek etki eder. Penisilinin grip virüsüne karşı etkisiz olmasının nedeni hangisidir?","o":["Virüsler hücresel yapıda değildir, hücre duvarları yoktur; yalnız canlı hücre içinde çoğalırlar","Virüslerin hücre duvarı bakterilerinkinden çok daha kalın olduğu için penisilin içeri geçemez","Virüsler penisilini parçalayan enzimleri kendi metabolizmalarıyla bol miktarda üretirler","Penisilin yalnız bitki hücrelerinde etkili olduğu için insanda ve hayvanlarda görülen hastalıklarda işe yaramaz"],"a":0,"e":"Virüslerin hücre yapısı, hücre duvarı ve kendi metabolizması yoktur (H7); penisilinin hedeflediği yapı onlarda bulunmaz. Bu hafta: antibiyotik bir dönüm noktasıdır ama her hastalığın ilacı değildir; 'virüslere karşı da benzer ilaçlar bulunabilir mi?' sorusu onun doğurduğu yeni sorulardandır."},
 {"s":"<span class='tag'>4 hafta önce</span> Fleming'in 1928'de penisilini fark etmesine yol açan küf hangi canlı grubundadır?","o":["Mantarlar: hücre duvarında kitin bulunan, hazır besinle beslenen ökaryotlar","Bakteriler: çekirdek zarı bulunmayan, ikiye bölünerek hızla çoğalan tek hücreli prokaryotlar","Bitkiler: hücre duvarı selülozdan oluşan, fotosentez yapan ökaryotlar","Arkeler: bazıları aşırı tuzlu ya da sıcak ortamlarda yaşayabilen prokaryotlar"],"a":0,"e":"Küfler mantarlar âlemindedir: ökaryot, hücre duvarında kitin, hazır besinle beslenme (H5). Bu hafta: Fleming'in petri kabındaki halkayı fark etmesi bir gözlem, 'küf bakterileri öldüren bir madde salgılıyor' ise bir çıkarımdır."}]

QUIZ_L=[
 {"s":"15. yüzyılda yaşamış Akşemseddin'in <i>Maddetü'l-Hayat</i> adlı eserinde ileri sürdüğü aktarılan fikir hangisidir?","o":["Hastalıkların gözle görülmeyen, tohum gibi çoğalan canlılarla bulaştığı","Kanın kalpten akciğerlere gidip yeniden kalbe döndüğü, yani küçük kan dolaşımının varlığı","Canlıların uygun koşullarda et suyu gibi cansız maddelerden kendiliğinden oluşabildiği","Kalıtsal özelliklerin anne ve babadan yavrulara belirli sayısal oranlarla aktarıldığı"],"a":0,"e":"Akşemseddin, mikroorganizmaların mikroskopla gözlenmesinden yaklaşık iki yüzyıl önce bulaşıcı hastalıkların görünmez canlılarla yayıldığı fikrini ileri sürdü. Küçük kan dolaşımını 13. yüzyılda İbn-i Nefis tanımladı; kendiliğinden oluşum Pasteur'ün deneyleriyle çürütülen eski bir görüştür; kalıtım oranlarını Mendel ortaya koydu."},
 {"s":"Bir mutfak deneyinde yazılan aşağıdaki ifadelerden hangisi bir <b>gözlemdir</b>?","o":["Ilık ortamdaki hamurun hacmi bir saatte yaklaşık iki katına çıktı","Maya, hamurdaki şekeri kullanarak hamuru kabartan bir gaz üretti","Ilık ortam, mayanın soğuk ortama göre daha hızlı çalışmasını sağladı","Hamurun kabarmasının nedeni, içindeki mayanın canlı bir organizma olmasıdır"],"a":0,"e":"Gözlem duyularla ya da ölçüm aracıyla doğrudan saptanır: hacim ölçülebilir. Gaz üretimi, mayanın hızı ve canlılığı bu deneyde doğrudan görülmedi; bunlar gözleme dayanan açıklamalardır (çıkarım). Bir çıkarımın doğru olması onu gözlem yapmaz."},
 {"s":"Bir araştırmacı aynı tür fasulye fidelerini aynı toprak ve suyla, günde 4, 8 ve 12 saat ışık alacak şekilde büyütüyor ve üç hafta sonra boylarını ölçüyor. Bu deneyde <b>bağımsız değişken</b> hangisidir?","o":["Günlük ışık süresi","Üç hafta sonundaki fide boyu","Fidelere verilen su miktarı","Saksılarda kullanılan toprak türü"],"a":0,"e":"Bağımsız değişken araştırmacının bilerek değiştirdiği etkendir: ışık süresi. Ölçülen fide boyu bağımlı değişkendir; su ve toprak bütün gruplarda aynı tutulan kontrol değişkenleridir."},
 {"s":"Bilimsel kanun ve teori ile ilgili hangisi doğrudur?","o":["Kanun bir düzenliliği betimler, teori onu açıklar; teori kanıtlanınca kanuna dönüşmez","Teori yeterince kanıtlanınca kanuna dönüşür; bu yüzden kanun bilimsel bilginin en kesin biçimidir","Teori, bilim insanının henüz sınanmamış kişisel bir tahminidir; bu nedenle kanundan değersizdir","Kanunlar hiçbir koşulda değişmez; teoriler ise her yeni deneyde baştan yazılmak zorundadır"],"a":0,"e":"Kanun doğadaki bir düzenliliği betimler (Mendel'in kalıtım ilkeleri), teori düzenliliklerin nedenini açıklar (mikrop teorisi, hücre teorisi). İkisi farklı türde bilgidir; teori kanunun 'olgunlaşmamış' hâli değildir. İkisi de yeni kanıtla değişebilir; güçlü kanıtlı teoriler kolay değişmez."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Akşemseddin 15. yüzyılda hastalıkların görünmez canlılarla bulaştığını öne sürdü. Mikroorganizmalar 1670'lerde Leeuwenhoek'in mercekleriyle gözlendi; belirli hastalıklara belirli mikropların yol açtığı ise 19. yüzyılın sonunda Pasteur ve Koch'un deneyleriyle gösterildi.<br>Akşemseddin'in fikrinin bilimsel bilgi olarak kabul görmesinin neden yüzyıllar sürdüğünü bilimin doğasıyla en iyi açıklayan hangisidir?","o":["Bilimsel bilgi kanıta dayanır; fikri sınayacak araç ve deneyler sonradan geliştirildi","Fikir yanlıştı; hastalıkların mikroorganizmalarla bulaştığı bugün de bilim dünyasında kabul edilmemektedir","Bilimsel bilgi yalnız tek bir ülkede üretilebildiği için başka ülkelerde ortaya atılan fikirler dikkate alınmaz","Bir fikrin bilimsel bilgi sayılması için onu ilk ortaya atan kişinin ünlü ve saygın olması tek başına yeterlidir"],"a":0,"e":"Bir öngörünün bilimsel bilgiye dönüşmesi için gözlem ve deneyle elde edilen kanıt gerekir. Mikroskop (gözlem) ve kontrollü deneyler (Pasteur, Koch) bu kanıtı sağladı. Fikir doğruydu; gecikmenin nedeni yanlışlık, coğrafya ya da ün değil, kanıt elde etme olanağıdır."},
 {"tag":'bağlam',"s":"<b>Bilgi:</b> PZR (polimeraz zincir reaksiyonu) DNA'nın belirli bir bölgesini laboratuvarda çoğaltır; ideal koşullarda her döngüde kopya sayısı iki katına çıkar. 2¹⁰ = 1024 ≈ 10³ alınabilir.<br>Bir örnekte aranan DNA bölgesinden yalnız 1 kopya var. İdeal koşullarda kopya sayısı ilk kez kaçıncı döngünün sonunda bir milyonu geçer?","o":['20.','10.','500 000.','1 000 000.'],"a":0,"e":"n döngü sonra kopya sayısı 2ⁿ'dir. 2²⁰ = 2¹⁰ × 2¹⁰ ≈ 10³ × 10³ = 10⁶; tam değer 1 048 576, bir milyonun üstündedir. 2¹⁹ = 524 288 henüz altındadır; bu yüzden 20. döngü. 10 döngü yalnız 1024 kopya verir (≈ 10³). 500 000 her döngüde 2 kopya, 1 000 000 her döngüde 1 kopya eklendiğini varsayar: üslü değil doğrusal büyüme."},
 {"s":"Aşağıdaki sorulardan hangisi bir okul laboratuvarında <b>araştırılabilir</b> bir sorudur?","o":["Sudaki tuz miktarı, turp tohumlarının bir haftadaki çimlenme yüzdesini nasıl etkiler?","Turp mu yoksa fasulye mi daha güzel, daha değerli ve insanlar için daha önemli bir bitkidir?","Bitkiler kendilerine müzik dinletildiğinde kendilerini daha mutlu ve huzurlu hisseder mi?","Yeryüzünde ilk çimlenen tohum hangi bitkiye aitti ve bu olay tam olarak hangi yıl gerçekleşti?"],"a":0,"e":"Araştırılabilir soru, ölçülebilir bir nedeni (tuz miktarı) ölçülebilir bir sonuca (çimlenme yüzdesi) bağlar ve sınıf koşullarında sınanabilir. 'Güzel, değerli' ve 'mutlu' ölçülemez; ilk çimlenen tohum ise bir deneyle cevaplanamayacak tarihsel bir sorudur."},
 {"tag":"bağlam","s":"Telefonuna gelen bir mesajda \"Bilim insanları kanıtladı: sarımsak bütün virüsleri öldürür, aşıya gerek kalmadı!\" yazıyor; mesajda yazar adı, tarih ve kaynak yok. Bu bilginin doğruluğunu değerlendirmek için en uygun yol hangisidir?","o":["İddiayı hakemli araştırmalar ve resmî sağlık kurumlarının güncel kaynaklarıyla karşılaştırmak","Mesajın kaç kişi tarafından paylaşıldığına bakmak; çok paylaşılan bir bilgi büyük olasılıkla doğrudur","Mesajda \"bilim insanları kanıtladı\" ifadesi geçtiği için onu güvenilir kabul edip hemen paylaşmak","Mesajı gönderen yakınına güvendiğin için başka hiçbir kaynağa bakmadan doğrudan kabul etmek"],"a":0,"e":"Yazarı, tarihi ve kanıtı olmayan bir iddia, hakemli araştırmalar ve resmî kurumların güncel bilgileriyle karşılaştırılarak değerlendirilir. Paylaşım sayısı, 'bilim insanları kanıtladı' gibi belirsiz bir ifade ya da gönderene duyulan güven kanıt yerine geçmez."},
 {"s":"Özgün cümle: \"Fleming 1928'de, küf bulaşmış bir bakteri kültüründe küfün çevresinde bakterilerin üremediğini gözledi.\" Bu cümleyi <b>anlamını değiştirmeden</b> yeniden ifade eden hangisidir?","o":["1928'de Fleming, küf üremiş bir bakteri kültüründe küfün yakınında bakteri olmadığını fark etti","Fleming 1928'de bütün bakterileri öldüren penisilin ilacını üretti ve ilk kez hastalara uygulayarak onları tedavi etti","Fleming 1928'de bakterilerin küfün çevresinde çok hızlı üreyerek küfü tamamen yok ettiğini gözledi","Fleming 1928'de küfün bakterileri yiyerek beslendiğini ve bu sayede çoğaldığını deneyle kesin olarak kanıtladı"],"a":0,"e":"Doğru seçenek kelimeleri değiştirir ama tarih, koşul (küf bulaşmış kültür) ve gözlem (küfün yakınında bakteri yok) korunur. Öteki seçenekler abartır (ilaç üretimi ve tedavi 1940'larda başka bir ekiple oldu), anlamı tersine çevirir ya da gözlemi kanıtlanmamış bir çıkarıma dönüştürür."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bir grup, şekerli suya maya ekleyip ağzına balon geçirdiği şişelerde 20 dakikada toplanan CO₂ hacmini ölçüyor (her sıcaklıkta 3 tekrarın ortalaması, 5 g şeker): 15 °C → 8 mL, 25 °C → 18 mL, 35 °C → 30 mL. 45 °C'deki şişelere ise yanlışlıkla iki kat şeker (10 g) konmuş: 24 mL.<br>Bu verilerle hangi sonuca <b>ulaşılabilir</b>?","o":["15-35 °C arasında sıcaklık arttıkça CO₂ arttı; 45 °C için sıcaklığın etkisine karar verilemez","Mayanın en iyi çalıştığı sıcaklık kesin olarak 35 °C'dir ve 45 °C'de şişelerdeki mayanın tamamı ölmüştür","Sıcaklık hangi aralıkta olursa olsun, arttıkça mayanın açığa çıkardığı CO₂ miktarı her zaman düzenli olarak artar","Şeker miktarı iki katına çıkarıldığında, mayanın aynı sürede açığa çıkardığı CO₂ miktarı da tam iki katına çıkar"],"a":0,"e":"15, 25 ve 35 °C'de yalnız sıcaklık değişti: bu aralıkta sıcaklık arttıkça CO₂ arttı. 45 °C'de hem sıcaklık hem şeker değiştiği için oradaki farkın nedeni ayırt edilemez; bu yüzden 'en iyi sıcaklık kesin 35 °C' ya da 'maya öldü' denemez. Şekerin etkisi de ayrı bir deneyle sınanmadı."},
 {"s":"\"1953'te Watson ve Crick, kendileri X-ışını deneyi yapmadan; Franklin'in kırınım fotoğrafını ve Chargaff'ın baz oranı verilerini birleştirerek DNA'nın çift sarmal modelini kurdu.\" Bu süreç bilimin doğasının hangi iki özelliğini en iyi örnekler?","o":["Kanıta dayanma ve model kurmada yaratıcılık","Kesinlik ve tek bir bilimsel yöntemin varlığı","Teorinin kanuna dönüşmesi ve deneyin zorunluluğu","Toplumdan bağımsızlık ve gözlemle çıkarımın aynılığı"],"a":0,"e":"Model verilere (kırınım fotoğrafı, baz oranları) dayandı ve veriler hazır bir cevap vermediği için bir model hayal edilip kuruldu: kanıt ve yaratıcılık. Bilimsel bilgi kesin değildir; tek bir yöntem yoktur (burada deney değil model kurma); teori kanuna dönüşmez; bilim toplumdan bağımsız değildir ve gözlem ile çıkarım farklıdır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> PZR'de ideal koşullarda her döngüde kopya sayısı iki katına çıkar; test cihazı kopya sayısı belirli bir eşiğe ulaştığında \"pozitif\" sinyal verir.<br>Aynı testte A örneği 25. döngüde, B örneği 20. döngüde eşiğe ulaşıyor. B örneğindeki başlangıç kopya sayısı A'dakinin kaç katıdır?","o":["32","5","10","1/32"],"a":0,"e":"B, eşiğe 5 döngü önce ulaştığına göre başta 2⁵ = 32 kat fazla kopyaya sahiptir. 5 döngü farkını 5 kat sanmak doğrusal düşünmektir; 10 ise 2 × 5 hesabıdır (beş kez iki katına çıkmak 2⁵'tir, 2 × 5 değil); 1/32 ilişkiyi tersine çevirir: daha az döngü, daha çok başlangıç miktarı demektir."},
 {"open":True,"s":"Bir dönüm noktası seç (aşı, antibiyotik, PZR, CRISPR-Cas ya da İnsan Genom Projesi). \"Ne Biliyorum?\" sütunu için insan hayatına bir katkısını, \"Ne Bilmek İstiyorum?\" sütunu için araştırılabilir iki soru yaz. Bu soruları hangi tür kaynaklardan araştıracağını ve kaynakların güvenilirliğini hangi iki ölçütle denetleyeceğini belirt.","ans":"Doğru bir katkı (ör. PZR: hastalık tanısı ve adli bilimde çok az DNA'nın incelenebilmesi) + cevabı tek kelime olmayan, araştırılarak cevaplanabilen iki soru (ör. 'PZR testleri hangi hastalıkların tanısında kullanılır?', 'PZR'nin yaygınlaşması adli olayların çözülmesini nasıl etkiledi?') + kaynak türleri (hakemli dergi, resmî kurum, uzman yazarlı güncel kitap) + iki ölçüt (yazar/kurum, tarih, kanıt, hakem/denetim, çıkar arasından) beklenir. 'Ne Öğrendim?' sütununun araştırmadan sonra doldurulacağının belirtilmesi artı puandır.","e":"İyi bir 'Ne Bilmek İstiyorum?' sorusu ölçülebilir ya da kaynakla doğrulanabilir bir cevaba yönelir. Kaynakların güvenilirliği tek ölçütle değil yazar/kurum, tarih, kanıt, hakem ve çıkar birlikte düşünülerek değerlendirilir; bilgi en az iki bağımsız kaynakta karşılaştırılır."},
 {"open":True,"s":"Aşağıdaki metni anlamını değiştirmeden, kopyalamadan, kendi cümlelerinle iki cümlede yeniden yaz: \"İnsan Genom Projesi 1990'da başlayan uluslararası bir çalışmadır. 2003'te tamamlandığı duyurulan proje, insan DNA'sındaki yaklaşık 3 milyar baz çiftinin sırasını belirlemiş ve verileri bütün araştırmacılara açık olarak paylaşmıştır.\"","ans":"Tarihlerin (1990 başlangıç, 2003 tamamlanma), uluslararası olmanın, yaklaşık 3 milyar baz çiftinin sırasının belirlenmesinin ve verilerin açık paylaşılmasının korunması; bilgi eklenmemesi, çıkarılmaması ve abartılmaması ('bütün genleri keşfetti', 'bütün hastalıkları çözdü' gibi) beklenir. Örnek: 'Birçok ülkenin katıldığı İnsan Genom Projesi 1990'da başladı ve 2003'te bittiği açıklandı. Proje, insan DNA'sındaki yaklaşık 3 milyar baz çiftinin dizilişini ortaya koydu ve bu verileri herkesin kullanımına açtı.'","e":"Kendi cümlelerinle yazmak, kelimeleri değiştirirken bilginin içeriğini ve bağlamını korumaktır. Tarih, sayı ve kapsam gibi ayrıntılar değişmemeli; 'genom dizilendi' ile 'bütün genlerin işlevi çözüldü' aynı anlama gelmez."}]

# ---- Test yapısı kontrolleri ----
_mc=[q for q in QUIZ_L if not q.get('open')]
assert len(QUIZ_L)==14 and len(_mc)==12 and len(QUIZ_L)-len(_mc)==2
assert all(q['a']==0 for q in _mc) and all(len(q['o'])==4 and len(set(q['o']))==4 for q in _mc)
assert all(q.get('e') for q in QUIZ_L) and all(q.get('ans') for q in QUIZ_L if q.get('open'))
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
_plain=lambda h:_re.sub('<[^>]+>','',h)
_longest=[i for i,q in enumerate(_mc) if len(_plain(q['o'][0]))>=max(len(_plain(o)) for o in q['o'][1:])]
assert len(_longest)<=4, ('doğru seçenek en uzun', _longest)
assert len(MINI_L)==3 and all(m['a']==0 for m in MINI_L) and all(len(set(m['o']))==4 for m in MINI_L) and all(m.get('e') for m in MINI_L)
_ml=[i for i,q in enumerate(MINI_L) if len(_plain(q['o'][0]))>=max(len(_plain(o)) for o in q['o'][1:])]
assert len(_ml)<=1, _ml
# Bölüm yapısı
assert SEC.count('class="sim"')==5 and SEC.count('class="hint"')==5 and SEC.count('Bu simülasyon neyi gösteriyor?')==5
_t=lambda a,b:SEC.split('id="t%d"'%a)[1].split('id="t%d"'%b)[0] if b else SEC.split('id="t%d"'%a)[1]
t1,t3,t4,t5,t6,t8=_t(1,2),_t(3,4),_t(4,5),_t(5,6),_t(6,7),_t(8,None)
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2
assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4
assert t8.count('<li>')==5 and 'AD-2' in t8 and 'Hafta 12' in t8 and 'Hafta 5-12' in t8 and 'Hafta 10' in t8
CRUMB='Biyoloji · Tema 1 Yaşam · Hafta 9 · BİY.9.1.1, BİY.9.1.2'
for k in ['BİY.9.1.1','BİY.9.1.2']:
    assert k in CRUMB and k in t1
assert 'Program çıktıları' in t1 and 'Ünite' not in CRUMB
# Fen lisesi derinliği (program dışı) kutusu: anahtar terimleri test, mini ve hatırlatmada yok
assert SEC.count('Fen lisesi derinliği (program dışı)')==1 and '<div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>' in SEC
_qm=(J(QUIZ_L)+J(MINI_L)+_t(2,3)).lower()
for w in ['primer','taq','thermus','72 °c','95 °c','kılavuz rna','polimeraz enzimi','kaplıca','ısıya dayanıklı']:
    assert w not in _qm, w
# H10 (bilim etiği vakaları) içeriği teste ve hatırlatmaya girmez; konu anlatımında da vaka olarak işlenmez
for w in ['hela','1962','bilgilendirilmiş onam']:
    assert w not in _qm, w
    assert w not in (SEC.split('id="t8"')[0]).lower(), w
# kişi adı, yer tutucu, çıplak "<"
_all=(SEC+J(QUIZ_L)+J(MINI_L))
for w in ['Ali Han','{{']:
    assert w not in _all, w
for w in ['annen','baban','lisesi öğrencisi']:
    assert w not in _all.lower(), w
for blk in [SEC]+[q["s"] for q in QUIZ_L+MINI_L]+[o for q in _mc+MINI_L for o in q["o"]]+[q["e"] for q in QUIZ_L+MINI_L]+[q["ans"] for q in QUIZ_L if q.get('open')]:
    assert not _re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]
# Tarih ve olgu tutarlılığı (metin içinde aynı olgu tek biçimde)
for f in ['1796','1928','1953','1983','1993','1996','2003','2012','2020','2015','1885','1866','1937','1980']:
    assert f in SEC, f
assert '1990-2003' in SEC and "1670'ler" in SEC and '15. yüzyıl' in SEC
print('Doğru seçeneğin en uzun olduğu soru:',_longest,'· mini:',_ml,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'),'· why:',t6.count('class="why"'))

MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* ortak */
function tx(svg,x,y,t,o){const a=Object.assign({x,y,'text-anchor':'middle','font-size':'11',fill:css('--ink2')},o||{});svg.appendChild(el('text',a,t));}
const dc=(v,d)=>v.toFixed(d).replace('.',',');
/* --- Dönüm noktaları zaman çizelgesi --- */
const TLC=['#c0392b','#7b3fa0','#1f6fb2'],TLA=['sağlık','kalıtım ve biyoteknoloji','temel bilgi ve araçlar'];
const TLE=[
 [1450,"15. yy","Akşemseddin","Maddetü'l-Hayat'ta hastalıkların gözle görülmeyen, tohum gibi çoğalan canlılarla bulaştığı fikrini ileri sürdü.","Mikroskop öncesinde bulaşıcı hastalıkların nedenine dair ileri bir öngörü: hastalığın kaynağını kişiden kişiye geçen canlılarda aramak.","Bu görünmez canlılar gözle ya da bir araçla nasıl görülebilir?",0],
 [1675,"1670'ler","Leeuwenhoek","Kendi yaptığı merceklerle su damlasında küçük canlıları (mikroorganizmaları) gözledi.","Görünmez bir canlı dünyasının varlığı gözlemle gösterildi; mikrobiyolojinin başlangıcı.","Bu küçük canlılar hastalık yapar mı, nereden gelir?",2],
 [1796,"1796","Jenner","İnek çiçeği materyaliyle çiçek hastalığına karşı koruma sağladı: ilk aşı.","Aşılama yayıldı; çiçek hastalığı 1980'de yeryüzünden silinmiş ilan edildi.","Başka hastalıklara karşı da aşı geliştirilebilir mi?",0],
 [1866,"1866","Mendel","Bezelyelerle yaptığı çaprazlamaları sayarak kalıtsal özelliklerin aktarılma oranlarını buldu.","Kalıtımın ilkeleri; bitki ve hayvan ıslahına bilimsel temel.","Kalıtsal birimler hücrenin neresinde, neyden yapılmış?",1],
 [1885,"1885","Pasteur","1860'larda kuğu boyunlu şişeyle kendiliğinden oluşumu çürüttü; 1885'te kuduz aşısını ilk kez bir insanda kullandı.","Sterilizasyon, pastörizasyon, mikrop teorisinin kabulü ve yeni aşılar.","Her bulaşıcı hastalığın belirli bir etkeni var mıdır?",0],
 [1928,"1928","Fleming","Küf bulaşmış bir kültürde küfün çevresinde bakteri üremediğini fark etti: penisilin.","İlk antibiyotik; 1940'larda ilaç olarak üretilince bakteriyel enfeksiyonlardan ölümler büyük ölçüde azaldı.","Virüslere karşı da benzer ilaçlar bulunabilir mi?",0],
 [1953,"1953","DNA çift sarmalı","Watson ve Crick; Franklin'in X-ışını kırınım verisi, Wilkins'in çalışmaları ve Chargaff'ın baz oranlarıyla modeli kurdu.","Kalıtımın moleküler temeli anlaşıldı; genetik tanı ve biyoteknolojinin kapısı açıldı.","Genler nasıl okunur, nasıl değiştirilebilir?",1],
 [1983,"1983","PZR · Mullis","DNA'nın belirli bir bölgesini döngüler hâlinde milyarlarca kez kopyalayan yöntem (1993 Nobel Kimya).","Hastalık tanısı (COVID-19 testleri dahil), adli bilim, akrabalık ve kimlik belirleme.","Çok az DNA'dan bütün genom okunabilir mi?",1],
 [1996,"1996","Dolly koyunu","Yetişkin bir hücreden klonlanan ilk memeli.","Hücrelerin gelişim yeteneği üzerine yeni araştırmalar; klonlamanın sınırları tartışıldı.","Klonlamanın etik kuralları ne olmalı?",1],
 [2003,"1990-2003","İnsan Genom Projesi","Uluslararası bir ekip insan DNA'sındaki yaklaşık 3 milyar baz çiftinin sırasını belirledi.","Hastalıklarla ilişkili genlerin bulunması, kişiye özel tedavi araştırmaları; veriler herkese açık paylaşıldı.","Genlerimiz hastalık riskimizi ne kadar belirler?",1],
 [2012,"2012","CRISPR-Cas9","Charpentier ve Doudna, bakterilerin virüslere karşı savunma sisteminden DNA'yı istenen yerden kesen bir araç geliştirdi (2020 Nobel Kimya).","Kalıtsal hastalıklara yönelik tedavi araştırmaları, dayanıklı bitki çeşitleri üzerine çalışmalar.","İnsan embriyosunda gen düzenleme yapılmalı mı?",1],
 [2015,"2015","Aziz Sancar","DNA onarım mekanizmaları üzerine çalışmalarıyla Nobel Kimya Ödülü'nü paylaştı.","Hücrelerin hasarlı DNA'yı nasıl onardığının anlaşılması; kanser araştırmalarına katkı.","Onarım sistemleri bozulduğunda hücrede neler olur?",2]];
let TS={pool:[],done:[],err:0,msg:''};
function tlInit(){TS={pool:shuf(TLE.map((_,i)=>i),'tl'+Math.random()),done:[],err:0,msg:''};drawTL();}
function tlCard(i){const e=TLE[i];return '<b style="color:'+TLC[e[6]]+'">'+e[1]+' · '+e[2]+'</b> ('+TLA[e[6]]+')<br>'+e[3]+'<br><b>İnsan hayatına katkısı:</b> '+e[4]+'<br><b>Doğurduğu yeni soru:</b> '+e[5];}
function tlPick(i){const first=TS.pool.reduce((m,k)=>TLE[k][0]<TLE[m][0]?k:m,TS.pool[0]);
  if(i===first){TS.pool=TS.pool.filter(k=>k!==i);TS.done.push(i);TS.msg='<span style="color:var(--ok)">✔ Doğru.</span> '+tlCard(i);}
  else{TS.err++;TS.msg='<span style="color:var(--bad)">✘ Daha önce gerçekleşmiş bir olay var.</span> "'+TLE[i][2]+'" havuzdaki en az bir olaydan sonra geldi. İpucu: '+(TLE[i][0]>1900?'bu olay 20. yüzyıl ya da sonrasında.':TLE[i][0]>1800?'bu olay 19. yüzyılda.':'bu olay mikroskop çağının başlarında.');}
  drawTL();}
function drawTL(){const svg=$('#tlSvg');svg.innerHTML='';const ink=css('--ink'),ln=css('--line');
  const n=TLE.length,x0=44,x1=380,dx=(x1-x0)/(n-1),y=95;
  svg.appendChild(el('line',{x1:x0-8,y1:y,x2:x1+8,y2:y,stroke:ink,'stroke-width':2}));
  for(let k=0;k<n;k++){const x=x0+k*dx;
    if(k<TS.done.length){const e=TLE[TS.done[k]],up=k%2===0;
      svg.appendChild(el('line',{x1:x,y1:y,x2:x,y2:up?y-28:y+28,stroke:TLC[e[6]],'stroke-width':1.5}));
      svg.appendChild(el('circle',{cx:x,cy:y,r:7,fill:TLC[e[6]],stroke:'#fff','stroke-width':1.5}));
      tx(svg,x,up?y-33:y+42,e[1],{fill:ink,'font-size':'10','font-weight':'700'});
      const nm=e[2].length>12?e[2].slice(0,11)+'…':e[2];tx(svg,x,up?y-45:y+54,nm,{'font-size':'9'});}
    else svg.appendChild(el('circle',{cx:x,cy:y,r:5,fill:'none',stroke:ln,'stroke-width':1.5}));}
  TLA.forEach((a,k)=>{svg.appendChild(el('rect',{x:22+k*132,y:168,width:10,height:10,fill:TLC[k]}));tx(svg,36+k*132,177,a,{'text-anchor':'start',fill:ink,'font-size':'10'});});
  const p=$('#tlPool');p.innerHTML=TS.pool.map(i=>'<button class="alt" data-i="'+i+'">'+TLE[i][2]+'</button>').join('');
  p.querySelectorAll('button').forEach(b=>b.onclick=()=>tlPick(+b.dataset.i));
  let h='Yerleştirilen: <b>'+TS.done.length+' / '+n+'</b> · Hatalı seçim: <b>'+TS.err+'</b>';
  if(!TS.pool.length)h+='<br><b>Çizelge tamam!</b> '+(TS.err===0?'Hiç hata yapmadın. ':'')+'Şimdi kartların "yeni soru"larını izle: her biri bir sonraki dönüm noktasının sorusuna nasıl bağlanıyor?';
  if(TS.msg)h+='<br>'+TS.msg;else h+='<br>En önce gerçekleştiğini düşündüğün olaya dokun.';
  $('#tlOut').innerHTML=h;}
$('#tlReset').onclick=tlInit;
$('#tlShow').onclick=()=>{TS.done=TLE.map((_,i)=>i).sort((a,b)=>TLE[a][0]-TLE[b][0]);TS.pool=[];TS.msg='Çözüm gösterildi. Son kart: '+tlCard(TS.done[TS.done.length-1]);drawTL();};
/* --- Gözlem/çıkarım ve bilimin doğası kartları --- */
const KCM=[{n:'Gözlem / çıkarım',c:['Gözlem','Çıkarım'],q:[
 ["Petri kabında küfün çevresinde yaklaşık 1 cm genişliğinde, bakteri kolonisi bulunmayan bir halka var.",0,"Bakan herkes aynı halkayı görür ve genişliğini ölçebilir: doğrudan saptanan bir gözlem."],
 ["Küf, bakterilerin üremesini durduran bir madde salgılıyor.",1,"Madde doğrudan görülmedi; halka gözleminden yapılan bir açıklama: çıkarım."],
 ["Kuğu boyunlu şişedeki kaynatılmış et suyu haftalarca berrak kaldı.",0,"Et suyunun berraklığı gözle saptanır: gözlem."],
 ["Et suyunu bozan mikroorganizmalar havadaki tozlarla gelir.",1,"Tozla gelen mikroorganizmalar doğrudan izlenmedi; deney sonuçlarından yapılan bir yorum: çıkarım (sonradan kanıtlarla desteklendi)."],
 ["Mikroskopta bir su damlasında hareket eden çok küçük cisimler görülüyor.",0,"Mikroskop bir gözlem aracıdır; görülen hareket gözlemdir."],
 ["Su damlasında görülen bu küçük cisimler canlıdır.",1,"Hareket etmek tek başına canlılık değildir; bu bir yorumdur: çıkarım."],
 ["Ilık ortamdaki balon, 20 dakikada soğuk ortamdakinden daha çok şişti.",0,"Balonların büyüklüğü karşılaştırılarak doğrudan saptanır: gözlem."],
 ["Maya ılık ortamda daha hızlı çalışıyor.",1,"Mayanın hızı doğrudan görülmedi; balon gözleminden yapılan bir açıklama: çıkarım."],
 ["DNA'nın X-ışını kırınım fotoğrafında X biçiminde bir desen var.",0,"Fotoğraftaki desen doğrudan görülür: gözlem."],
 ["DNA molekülü sarmal bir yapıdadır.",1,"Sarmal yapı doğrudan görülmedi; desenden ve öteki verilerden çıkarıldı: çıkarım (sonradan güçlü kanıtlarla desteklendi)."]]},
 {n:'Bilimin doğası',c:['Bilimin doğasına uygun','Mit'],q:[
 ["Bilimsel bilgi, yeni kanıtlar bulunduğunda değişebilir.",0,"İnsandaki gen sayısı tahmini İnsan Genom Projesi'nden sonra büyük ölçüde düzeltildi."],
 ["Yeterince kanıtlanan bir teori sonunda kanuna dönüşür.",1,"Kanun betimler, teori açıklar; ikisi farklı türde bilgidir ve biri diğerine dönüşmez."],
 ["Bütün bilim insanları aynı basamakları aynı sırayla izleyen tek bir bilimsel yöntem kullanır.",1,"Mendel deney yaptı, Leeuwenhoek gözledi, Watson ve Crick model kurdu: yol soruya göre değişir."],
 ["Bilim insanları model kurarken yaratıcılık ve hayal gücünden yararlanır.",0,"DNA modeli, verilerden hayal gücüyle kurulan bir yapıydı; sonra kanıtla sınandı."],
 ["Bilim toplumdan bağımsızdır; savaşlar ya da salgınlar araştırmaları etkilemez.",1,"Savaş penisilinin seri üretimini, COVID-19 salgını aşı ve test araştırmalarını hızlandırdı."],
 ["Aynı veriye bakan iki bilim insanı farklı yorumlar yapabilir.",0,"Gözlem aynı olsa da çıkarım bilim insanının bilgi birikiminden ve bakış açısından etkilenir; tartışma ve yeni kanıt yorumları sınar."],
 ["Hipotezi desteklenmeyen bir araştırma başarısızdır ve boşa gitmiştir.",1,"Desteklenmeyen bir hipotez de bilgi üretir: bir olası açıklamayı eler ve yeni soruya yol açar."],
 ["Bilimsel bilgi, gözlem ve deneyden elde edilen kanıta dayanır.",0,"Akşemseddin'in öngörüsünün bilimsel bilgiye dönüşmesi için kanıt gerekti."],
 ["Bir deneyin sonucu tek denemeyle kesinleşir; tekrar gereksizdir.",1,"Tek ölçüm rastlantısal hatalara açıktır; tekrar ve başkalarınca yinelenebilirlik güven sağlar."],
 ["Bir bilim insanı ne kadar ünlü olursa olsun, önerisi kanıtla uyuşmazsa kabul görmez.",0,"1950'lerin başında ünlü bir bilim insanının önerdiği üçlü sarmal modeli verilerle uyuşmadığı için kabul görmedi."]]}];
let KC={m:0,i:0,s:0};
function drawKC(){$('#kcMode').innerHTML=KCM.map((m,i)=>'<button class="'+(i===KC.m?'':'alt')+'" data-m="'+i+'">'+m.n+'</button>').join('');
  $('#kcMode').querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{KC={m:+b.dataset.m,i:0,s:0};drawKC();});
  const M=KCM[KC.m],box=$('#kcBox');if(KC.i>=M.q.length){box.innerHTML='<div class="readout">'+M.n+' turu bitti · Puan: '+KC.s+' / '+M.q.length+'</div>';return;}const q=M.q[KC.i];
  box.innerHTML='<div class="readout">'+(KC.i+1)+' / '+M.q.length+' · Puan '+KC.s+'</div><div class="q"><div class="stem">'+q[0]+'</div><div class="ctrl">'+M.c.map((c,k)=>'<button class="btn alt" data-v="'+k+'">'+c+'</button>').join('')+'</div><div class="fb" id="kcFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=+b.dataset.v===q[1];if(ok)KC.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);
    $('#kcFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğru cevap: '+M.c[q[1]]+'. ')+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="kcNext">Sonraki →</button>';$('#kcNext').onclick=()=>{KC.i++;drawKC();};});}
$('#kcReset').onclick=()=>{KC={m:KC.m,i:0,s:0};drawKC();};
/* --- Araştırılabilir soru atölyesi --- */
const SQR=['—','bağımsız','bağımlı','kontrol'];
const SQ=[
 {n:'Hamur ve maya',raw:'Maya hamuru sever mi?',o:[
  ['Ortam sıcaklığı (15, 25, 35 °C), mayalı hamurun 1 saatteki hacim artışını nasıl etkiler?',1,'Ölçülebilir bir neden (sıcaklık) ile ölçülebilir bir sonucu (hacim artışı) bağlıyor; sınanabilir.'],
  ['Maya en çok hangi mutfakta mutlu olur?',0,'"Mutlu olmak" ölçülemez; maya için tanımlı bir değişken değildir.'],
  ['Mayalı hamurdan yapılan ekmek neden daha lezzetlidir?',0,'Lezzet kişiden kişiye değişir; ölçümü ve neden-sonuç ilişkisi tanımlanmamış.']],
  c:[['Ortam sıcaklığı',1,'Araştırmacının bilerek değiştirdiği etken.'],['1 saatteki hacim artışı',2,'Ölçülen sonuç.'],['Un miktarı',3,'Sonucu etkileyebilir; her kapta aynı tutulmalı.'],['Maya miktarı',3,'Sonucu etkileyebilir; sabit tutulmalı.'],['Kap büyüklüğü',3,'Hacim ölçümünü etkiler; aynı kaplar kullanılmalı.'],['Ekmeğin lezzeti',0,'Bu deneyde ölçülmüyor; değişken olarak seçilmez.']],
  hyp:'Ortam sıcaklığı 15 °C\'den 35 °C\'ye arttıkça hamurun 1 saatteki hacim artışı artar, çünkü maya canlıdır ve ılık ortamda daha etkin çalışır.'},
 {n:'Fide ve müzik',raw:'Bitkiler müziği sever mi?',o:[
  ['Hangi müzik türü bitkileri daha mutlu eder?',0,'Bitkinin "mutluluğu" ölçülemez.'],
  ['Günde 2 saat müzik dinletilen fasulye fidelerinin 3 haftalık boy artışı, müzik dinletilmeyenlerden farklı mıdır?',1,'Ölçülebilir bir sonuç (boy artışı) ve bir kontrol grubu (müziksiz fideler) var.'],
  ['Bitkilerin kulakları olmadığına göre müziği nasıl duyarlar?',0,'Bir merak sorusu; "duymak" doğrudan ölçülemez, önce ölçülebilir bir sonuç tanımlanmalı.']],
  c:[['Müzik dinletme (var/yok)',1,'Değiştirilen etken; müziksiz grup kontrol grubudur.'],['3 haftalık boy artışı',2,'Ölçülen sonuç (cm).'],['Işık süresi',3,'Büyümeyi etkiler; iki grupta aynı olmalı.'],['Verilen su',3,'Büyümeyi etkiler; sabit tutulmalı.'],['Toprak türü',3,'Büyümeyi etkiler; aynı toprak kullanılmalı.'],['Fidelerin güzelliği',0,'Ölçülemez ve deneyin konusu değil.']],
  hyp:'Günde 2 saat müzik dinletilen fasulye fidelerinin 3 haftalık boy artışı, müzik dinletilmeyenlerinkinden farklı olmaz; çünkü bitkilerin sesi algılayan bir kulağı yoktur. (Hipotez "fark olur" biçiminde de kurulabilir; önemli olan gerekçeli ve sınanabilir olması.)'},
 {n:'Bisiklet ve nabız',raw:'Bisiklet sürmek kalbe iyi gelir mi?',o:[
  ['Bisiklet sürenler neden daha mutlu insanlardır?',0,'"Daha mutlu" ölçülemez ve önceden doğru kabul edilmiş bir yargı içeriyor.'],
  ['Bisiklet sürmek mi yoksa yüzmek mi daha eğlencelidir?',0,'Eğlence kişiye göre değişir; ölçülebilir bir sonuç tanımlanmamış.'],
  ['Sürüş hızı (yavaş, orta, hızlı), 10 dakikalık sürüşün sonundaki nabzı nasıl etkiler?',1,'Ölçülebilir neden (hız) ve ölçülebilir sonuç (dakikadaki atım sayısı). Güvenli bir alanda ve sağlık durumuna uygun yapılmalı.']],
  c:[['Sürüş hızı',1,'Değiştirilen etken.'],['Sürüş sonundaki nabız (atım/dk)',2,'Ölçülen sonuç.'],['Sürüş süresi (10 dk)',3,'Nabzı etkiler; her denemede aynı olmalı.'],['Yolun eğimi',3,'Nabzı etkiler; düz bir yol seçilmeli.'],['Sürüşten önceki dinlenme süresi',3,'Başlangıç nabzını etkiler; sabit tutulmalı.'],['Bisikletin rengi',0,'Nabızla ilgisi yok; değişken olarak seçilmez.']],
  hyp:'Sürüş hızı arttıkça 10 dakikalık sürüşün sonundaki nabız artar, çünkü daha hızlı sürüşte kaslar daha çok enerji ve oksijen kullanır.'}];
let SQS={s:0,pick:-1,r:[],chk:false};
function sqInit(){SQS={s:SQS.s,pick:-1,r:SQ[SQS.s].c.map(()=>0),chk:false};drawSQ();}
function drawSQ(){const S0=SQ[SQS.s];
  $('#sqSc').innerHTML=SQ.map((x,i)=>'<button class="'+(i===SQS.s?'':'alt')+'" data-s="'+i+'">'+x.n+'</button>').join('');
  $('#sqSc').querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>{SQS.s=+b.dataset.s;sqInit();});
  let h='<p><b>Merak sorusu:</b> "'+S0.raw+'" Bu soru olduğu gibi araştırılamaz. Hangi seçenek onu araştırılabilir hâle getirir?</p><div class="opts">';
  S0.o.forEach((o,k)=>{const st=SQS.pick===k?(o[1]?'border-color:var(--ok);background:var(--ok2)':'border-color:var(--bad);background:var(--bad2)'):'';h+='<button class="btn alt" style="text-align:left;'+st+'" data-o="'+k+'">'+o[0]+'</button>';});
  h+='</div>';
  if(SQS.pick>=0)h+='<p style="font-size:15px">'+(S0.o[SQS.pick][1]?'✔ ':'✘ ')+S0.o[SQS.pick][2]+'</p>';
  const good=SQS.pick>=0&&S0.o[SQS.pick][1];
  if(good){h+='<p><b>Değişken kartları:</b> önce bir rol seç, sonra o role uyan kartlara dokun. Aynı rolle yeniden dokunduğun kartın rolü kalkar.</p><div class="ctrl" id="sqRole"></div><div class="ctrl">';
    S0.c.forEach((c,k)=>{let st='';if(SQS.chk)st=SQS.r[k]===c[1]?'border-color:var(--ok);background:var(--ok2)':'border-color:var(--bad);background:var(--bad2)';
      h+='<button class="btn alt" style="'+st+'" data-c="'+k+'">'+c[0]+': <b>'+SQR[SQS.r[k]]+'</b></button>';});
    h+='</div><div class="ctrl"><button id="sqChk">Değişkenleri kontrol et</button></div>';}
  $('#sqBox').innerHTML=h;
  if(good)k5seg($('#sqRole'),['Bağımsız','Bağımlı','Kontrol'],(SQS.rp||1)-1,i=>{SQS.rp=i+1;});
  $('#sqBox').querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{SQS.pick=+b.dataset.o;SQS.chk=false;drawSQ();});
  $('#sqBox').querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{const k=+b.dataset.c,rp=SQS.rp||1;SQS.r[k]=SQS.r[k]===rp?0:rp;SQS.chk=false;drawSQ();});
  if(good)$('#sqChk').onclick=()=>{SQS.chk=true;drawSQ();};
  let o='';
  if(!good)o='Önce araştırılabilir soruyu seç.';
  else{const ib=S0.c.filter((c,k)=>SQS.r[k]===1),db=S0.c.filter((c,k)=>SQS.r[k]===2),kb=S0.c.filter((c,k)=>SQS.r[k]===3);
    o='Bağımsız: <b>'+ib.length+'</b> · Bağımlı: <b>'+db.length+'</b> · Kontrol: <b>'+kb.length+'</b><br>';
    if(ib.length===1&&db.length===1)o+='<b>Hipotez taslağın:</b> "'+ib[0][0]+'" değiştikçe "'+db[0][0]+'" değişir. Yönünü ve gerekçesini ekleyerek güçlendir.';
    else if(ib.length>1)o+='⚠ Birden çok bağımsız değişken seçtin: sonuç değişirse hangisinin etkisi olduğunu ayırt edemezsin.';
    else o+='Tam olarak bir bağımsız ve bir bağımlı değişken seç.';
    if(SQS.chk){const nOk=S0.c.filter((c,k)=>SQS.r[k]===c[1]).length;
      o+='<br><b>Değerlendirme: '+nOk+' / '+S0.c.length+' kart doğru.</b> '+S0.c.map((c,k)=>(SQS.r[k]===c[1]?'✔ ':'✘ ')+c[0]+' → '+SQR[c[1]]+': '+c[2]).join(' · ');
      o+='<br><b>İyi bir hipotez örneği:</b> '+S0.hyp;}}
  $('#sqOut').innerHTML=o;}
/* --- Kaynak dedektifi --- */
const KSK=['Yazar ya da kurum belli ve konunun uzmanı','Yayın ya da güncellenme tarihi belli ve güncel','İddia için kanıt, veri ya da kaynak gösteriliyor','Hakem ya da bağımsız uzman denetiminden geçmiş','Satış, tıklanma gibi bir çıkar amacı görünmüyor'];
const KS=[
 ['Bilimsel dergi makalesi','Bir üniversiteden araştırmacıların yazdığı, 2022\'de hakemli bir dergide yayımlanmış makale. Yöntem, ham veriler ve kırk kaynak ekte. Konu: bir aşının etkililiği.',[1,1,1,1,1],'Beş ölçütü de sağlıyor. Yine de tek bir çalışma yerine konuyla ilgili birden çok araştırmaya bakmak daha güçlü bir sonuç verir.'],
 ['Sosyal medya paylaşımı','Adı olmayan bir hesap: "Sarımsak bütün virüsleri öldürür, aşıya gerek kalmadı! Bilim insanları kanıtladı." Tarih, kaynak ya da bağlantı yok; on binlerce kez paylaşılmış.',[0,0,0,0,0],'Hiçbir ölçütü sağlamıyor. Paylaşım sayısı bir güvenilirlik ölçütü değildir. Çıkar durumu bilinmiyor; bilinmeyen bir ölçüt güvence sayılmaz.'],
 ['Ürün satan site','Bir takviye satan şirketin 2024 tarihli sayfası: "Klinik olarak kanıtlanmış bağışıklık güçlendirici!" Araştırmanın adı ya da bağlantısı verilmemiş; sayfanın altında "Hemen sipariş ver" düğmesi var.',[0,1,0,0,0],'Yalnız tarih belli. "Klinik olarak kanıtlanmış" deyip araştırmayı göstermemek ve satış amacı, iddiaya kuşkuyla bakmayı gerektirir.'],
 ['Resmî sağlık kurumu sayfası','Ulusal sağlık kurumunun aşı takvimi sayfası. Uzman bir kurul tarafından hazırlanmış, 2025\'te güncellenmiş, kaynakçası var.',[1,1,1,1,1],'Beş ölçütü de sağlıyor. Sağlıkla ilgili kararlarda resmî kurumların güncel sayfaları ve hekim önerisi esas alınır.'],
 ['Eski bir ders kitabı','Uzman yazarların yazdığı, editörlerce incelenmiş, kaynakları belli, 1990 basımı bir biyoloji kitabı: "İnsanda yaklaşık 100 000 gen bulunduğu tahmin edilmektedir."',[1,0,1,1,1],'Güvenilir bir kaynak ama güncel değil. İnsan Genom Projesi sonrasında protein kodlayan gen sayısının yaklaşık 20 000 olduğu anlaşıldı: bilimsel bilgi yeni kanıtla değişebilir. Eski kaynak "yanlış" değil, zamanının bilgisini yansıtır; güncel bir kaynakla karşılaştırılmalı.'],
 ['Haber sitesi','"Bilim insanları kanseri yenen geni buldu!" başlıklı 2025 tarihli haber; yazarı bir muhabir. Haberin sonunda hakemli bir makaleye bağlantı var; makalede çalışmanın farelerde yapıldığı ve bir tümör türünün büyümesinin yavaşladığı yazıyor.',[0,1,1,0,0],'Tarih belli ve kanıta bağlantı veriyor; ama haber metni uzman denetiminden geçmemiş ve başlık bilgiyi bağlamından koparmış (fare → insan, yavaşlama → yenme). Tıklanma amacı başlığı abartmış olabilir. Çözüm: özgün makaleyi oku.']];
let KST={i:0,t:KS.map(()=>[0,0,0,0,0]),c:KS.map(()=>false)};
function ksInit(){drawKS();}
function drawKS(){const k=KST.i,C=KS[k];
  $('#ksCard').innerHTML='<div class="q"><div class="stem">Kart '+(k+1)+' / '+KS.length+' · '+C[0]+'</div><p style="margin:4px 0">'+C[1]+'</p></div>';
  $('#ksCrit').innerHTML=KSK.map((t,j)=>{let mk='';if(KST.c[k])mk=KST.t[k][j]===C[2][j]?' <span style="color:var(--ok)">✔</span>':' <span style="color:var(--bad)">✘ (doğrusu: '+(C[2][j]?'sağlıyor':'sağlamıyor')+')</span>';
    return '<div class="ctrl" style="margin:4px 0"><label><input type="checkbox" data-j="'+j+'"'+(KST.t[k][j]?' checked':'')+'> '+t+'</label>'+mk+'</div>';}).join('');
  $('#ksCrit').querySelectorAll('input').forEach(x=>x.onchange=()=>{KST.t[k][+x.dataset.j]=x.checked?1:0;KST.c[k]=false;drawKS();});
  const sc=KST.t[k].reduce((a,b)=>a+b,0),lab=sc>=4?'yüksek güven':sc>=2?'dikkatli kullan, başka kaynakla karşılaştır':'güvenilmez';
  let h='Senin işaretlerine göre: <b>'+sc+' / 5</b> ölçüt → <b>'+lab+'</b>';
  if(KST.c[k]){const ok=KST.t[k].filter((v,j)=>v===C[2][j]).length,tr=C[2].reduce((a,b)=>a+b,0);
    h+='<br><b>Bu kartta 5 ölçütten '+ok+' tanesini doğru değerlendirdin.</b> Kaynağın gerçek durumu: '+tr+' / 5. '+C[3];}
  const all=KST.c.filter(Boolean).length;h+='<br>Kontrol edilen kart: '+all+' / '+KS.length;
  $('#ksOut').innerHTML=h;}
$('#ksCheck').onclick=()=>{KST.c[KST.i]=true;drawKS();};
$('#ksPrev').onclick=()=>{KST.i=(KST.i+KS.length-1)%KS.length;drawKS();};
$('#ksNext').onclick=()=>{KST.i=(KST.i+1)%KS.length;drawKS();};
/* --- Sanal maya deneyi --- */
const MYB={5:2,15:8,25:18,35:30,45:20,55:2},MYNZ=[2,-2,1,-1,0];
let MY=[];
function myRuns(T,n,s10){const b=Math.floor(MYB[T]*(s10?1.2:1)+0.5);const r=[];for(let k=0;k<n;k++)r.push(Math.max(0,b+MYNZ[k]));return r;}
function myUpd(){$('#myTo').value=$('#myT').value;$('#myNo').value=$('#myN').value;}
$('#myT').addEventListener('input',()=>{myUpd();drawMY();});$('#myN').addEventListener('input',()=>{myUpd();drawMY();});$('#myS').addEventListener('change',()=>drawMY());
$('#myRun').onclick=()=>{const T=+$('#myT').value,n=+$('#myN').value,s=$('#myS').checked;const r=myRuns(T,n,s);
  MY=MY.filter(m=>!(m.T===T&&m.s===s));MY.push({T,n,s,r,m:r.reduce((a,b)=>a+b,0)/n});MY.sort((a,b)=>a.T-b.T||(a.s-b.s));drawMY(true);};
$('#myClr').onclick=()=>{MY=[];drawMY();};
function drawMY(justRan){myUpd();const svg=$('#mySvg');svg.innerHTML='';const ink=css('--ink'),nv=css('--navy2'),gd=css('--gold'),ln=css('--line');
  const X=t=>48+t*(360/60),Y=v=>200-v*(175/40);
  for(let v=0;v<=40;v+=10){svg.appendChild(el('line',{x1:X(0),y1:Y(v),x2:X(60),y2:Y(v),stroke:ln,'stroke-width':v?0.6:1.4}));tx(svg,X(0)-6,Y(v)+4,String(v),{'text-anchor':'end','font-size':'10'});}
  for(let t=5;t<=55;t+=10){svg.appendChild(el('line',{x1:X(t),y1:Y(0),x2:X(t),y2:Y(0)+4,stroke:ink}));tx(svg,X(t),Y(0)+16,t+' °C',{'font-size':'10'});}
  tx(svg,16,110,'CO₂ (mL)',{transform:'rotate(-90 16 110)','font-size':'10'});
  const std=MY.filter(m=>!m.s);
  if(std.length>1){let d='';std.forEach((m,i)=>{d+=(i?'L':'M')+X(m.T)+','+Y(m.m);});svg.appendChild(el('path',{d,fill:'none',stroke:nv,'stroke-width':1.6,'stroke-dasharray':'4 3'}));}
  MY.forEach(m=>{const c=m.s?gd:nv,mn=Math.min(...m.r),mx=Math.max(...m.r);
    if(m.n>1)svg.appendChild(el('line',{x1:X(m.T),y1:Y(mn),x2:X(m.T),y2:Y(mx),stroke:c,'stroke-width':2}));
    m.r.forEach(v=>svg.appendChild(el('circle',{cx:X(m.T)+(m.s?6:0),cy:Y(v),r:2.2,fill:c,opacity:0.5})));
    svg.appendChild(el(m.s?'rect':'circle',m.s?{x:X(m.T)+2,y:Y(m.m)-5,width:10,height:10,fill:c}:{cx:X(m.T),cy:Y(m.m),r:5.5,fill:c}));});
  tx(svg,X(60),14,'● 5 g şeker   ■ 10 g şeker',{'text-anchor':'end',fill:ink,'font-size':'10'});
  let t='';if(MY.length){t='<table><tr><th>Sıcaklık</th><th>Şeker</th><th>Ölçümler (mL)</th><th>Ortalama</th></tr>'+MY.map(m=>'<tr><td>'+m.T+' °C</td><td>'+(m.s?'10 g':'5 g')+'</td><td>'+m.r.join(', ')+'</td><td>'+dc(m.m,1)+'</td></tr>').join('')+'</table>';}
  $('#myTab').innerHTML=t;
  const T=+$('#myT').value,n=+$('#myN').value,s=$('#myS').checked;
  let h='Seçili koşul: <b>'+T+' °C</b>, <b>'+n+'</b> tekrar, şeker <b>'+(s?'10 g':'5 g')+'</b>.';
  if(justRan){const L=MY.find(m=>m.T===T&&m.s===s);h+=' Son ölçüm: '+L.r.join(', ')+' mL → ortalama <b>'+dc(L.m,1)+' mL</b>.';}
  if(s)h+='<br>⚠ Şeker miktarını değiştirdin: bu ölçüm, 5 g şekerle yapılanlarla karşılaştırılamaz (kontrol değişkeni bozuldu).';
  if(std.some(m=>m.n<3))h+='<br>⚠ Bazı ölçümler 3\'ten az tekrarla yapıldı; tek ölçüm rastlantısal hataya açıktır.';
  if(std.length>=3){const best=std.reduce((a,b)=>b.m>a.m?b:a);const lo=std[0].T,hi=std[std.length-1].T;
    const before=std.filter(m=>m.T<=best.T),after=std.filter(m=>m.T>=best.T);
    const up=before.every((m,i)=>!i||m.m>before[i-1].m),dn=after.every((m,i)=>!i||m.m<after[i-1].m);
    h+='<br><b>Sonuç cümlesi taslağı:</b> '+lo+'-'+hi+' °C arasında (5 g şeker, 20 dk) en çok CO₂ '+best.T+' °C\'de açığa çıktı (ortalama '+dc(best.m,1)+' mL)';
    h+=(best.T>lo&&best.T<hi&&up&&dn)?'; bu sıcaklığa kadar arttı, sonra azaldı.':(best.T===hi&&up)?'; ölçülen aralıkta sıcaklık arttıkça arttı. Daha yüksek sıcaklıkları da ölç.':(best.T===lo&&dn)?'; ölçülen aralıkta sıcaklık arttıkça azaldı.':'. Eğilim düzenli değil: tekrar sayısını artır.';
    if(MY.some(m=>m.s))h+=' (10 g şekerli ölçümler bu cümleye katılmadı.)';}
  else h+='<br>Sonuç cümlesi için 5 g şekerle en az üç farklı sıcaklıkta ölçüm yap.';
  $('#myOut').innerHTML=h;}
$('#themeBtn').addEventListener('click',()=>{drawTL();drawMY();});
function stopAll(){}
"""
# JS sabitleri Python modeliyle aynı olmalı
assert "const MYB={5:2,15:8,25:18,35:30,45:20,55:2},MYNZ=[2,-2,1,-1,0];" in SIM and "Math.floor(MYB[T]*(s10?1.2:1)+0.5)" in SIM
assert J(MY_B).replace('"','').replace(' ','')=='{5:2,15:8,25:18,35:30,45:20,55:2}' and MY_NZ==[2,-2,1,-1,0]
assert 'id="myT" min="5" max="55" step="10" value="25"' in SEC and 'id="myN" min="1" max="5" step="1" value="1"' in SEC
assert not _re.search(r'^(?:const|let|function)\s+(fmt|plain|el|css|go|tick|save|state|body|bar|h|S|KEY|TABS|grade|report|flush|shuf|makeQ|NS|MINI|QUIZ)\b',SIM,_re.M)
# Zaman çizelgesindeki yıllar metindekilerle tutarlı ve sıralı
_yrs=[int(x) for x in _re.findall(r'^ \[(\d{4}),',SIM,_re.M)]
assert len(_yrs)==12 and _yrs==sorted(_yrs) and len(set(_yrs))==12

OUT='biy-h09.html'
build({'TITLE':'Biyoloji 9 · Hafta 9 · Biyolojide Dönüm Noktaları ve Bilimsel Araştırma Süreci','CRUMB':CRUMB,'SUBTITLE':'Akşemseddin ve diğer bilim insanları; aşı, antibiyotik, DNA, PZR, CRISPR-Cas, İnsan Genom Projesi; bilginin doğruluğu, bilimin doğası, sorudan rapora araştırma','PALETTE':PALETTES['biy'],'FOOT':'Fen Lisesi 9 · Biyoloji · Tema 1 · Hafta 9','KEY':'ah9-biy-h09','PACKAGE':'Biyoloji 9 · Tema 1 · Hafta 9 · Biyolojide dönüm noktaları ve bilimsel araştırma süreci','PAKET':'biy-h09','HAFTA':'9','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'tlInit();drawKC();sqInit();ksInit();drawMY();'},OUT)
_html=open(OUT,encoding='utf-8').read()
assert '{{' not in _html and len(_html.encode('utf-8'))<=400*1024
