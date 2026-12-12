import json, math, re
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
R2,R3=math.sqrt(2),math.sqrt(3)
close=lambda a,b,t=1e-6:abs(a-b)<t

# ---------- sayısal doğrulamalar (metindeki her sayı burada yeniden hesaplanır) ----------
# Neden + Çözümlü O1: 6 N doğu + 8 N kuzey -> dengeleyici 10 N (6 batı, 8 güney)
assert math.hypot(6,8)==10
# Hatırlatma m1: 12 N yatayla 60°
assert close(12*0.5,6) and close(12*R3/2,6*R3) and round(6*R3,1)==10.4
# Konu 3.2 dinamometre örneği: 1 N -> 2 cm, 5 cm uzama -> 2,5 N
assert close(5/2,2.5)
# Konu 3.5 halka örneği: 5 doğu, 2 batı, 4 kuzey -> (3,4) -> 5 N
assert math.hypot(5-2,4)==5
# Konu 3.5 eşit 10 N, 60° -> 10√3
assert close(math.hypot(10+10*0.5,10*R3/2),10*R3)
# Konu 3.6 kitap: 4 N ağırlık, masa 4 N yukarı
# Dinamometre sim nesneleri ve ölçek
DMO=[('ataş kutusu',0.3),('elma',1.5),('telefon',2),('ders kitabı',4),('1 L dolu su şişesi',10),('gizemli cisim',3.4)]
for mx,cm in [(5,3),(10,1.5),(20,0.75)]: assert close(mx*cm,15)   # üç dinamometrenin tam skalası 15 cm
assert close(round(3.4/0.5)*0.5,3.5) and close(round(3.4/0.2)*0.2,3.4)  # gizemli cisim: 20 N'lukta 3,5 okunur, 10 N'lukta 3,4
# Ölçek çubuğu: EM / kütle çekim = 10^36 ; çözümlü F2 ile tutarlı
assert (-2)-(-38)==36
# Günlük 1 bisiklet: 24 = 16 + 8 ; karşı rüzgâr: 26 + 8 = 34 ; net 24 - 34 = -10
assert 24-16-8==0 and 26+8==34 and 24-34==-10
# Günlük 2 römorkör: 30 kN, aralarında 60° (eksene 30°)
along=2*30*R3/2; side_=30*0.5
assert close(along,30*R3) and round(along)==52 and close(side_-side_,0) and round(along/60,2)==0.87
# Günlük 3 mıknatıs: Dünya kütlesi 6×10^24 kg, mıknatıs 10 g = 10^-2 kg -> 6×10^26 kat
assert close(6e24/1e-2/6e26,1)
# Günlük 4 armatür: 200 N, iki kablo düşeyle 45° (aralarında 90°): T = 100√2 ≈ 141 N
T4=200/(2*R2/2)
assert close(T4,100*R2) and round(T4)==141
# Çözümlü T1: 1 N -> 1,5 cm ; 6 cm -> 4 N ; 18 cm -> 12 N > 10 N
assert close(6/1.5,4) and close(18/1.5,12) and 12>10
# Çözümlü T2: 180+170+150 = 500 batı ; 260+240 = 500 doğu ; +60 doğu
assert 180+170+150==500 and 260+240==500
# Çözümlü O2: 35 - 24 = 11 ; rüzgâr arkadan: 35 - 14 - 11 = 10 ileri
assert 35-24==11 and 35-14-11==10
# Çözümlü F1: 120 N tabela, ipler yatayla 30° ve 60° (birbirine dik)
W=120; T60=W*R3/2; T30=W/2
fx=T60*math.cos(math.radians(60))-T30*math.cos(math.radians(30)); fy=T60*math.sin(math.radians(60))+T30*math.sin(math.radians(30))-W
assert close(fx,0) and close(fy,0) and close(T60,60*R3) and round(T60,1)==103.9 and T30==60
# Çözümlü F2: 230 N / 1,9×10^-34 N ≈ 1,2×10^36
ratio=230/1.9e-34
assert 1.2e36<ratio<1.22e36
# Test
assert close(7/2,3.5)                                   # Q5
assert 250+230+220==700 and 340+320==660 and 700-660==40 # Q6
assert math.hypot(9,12)==15                              # Q7
assert 40-28==12                                         # Q8
assert close(math.hypot(20+20*math.cos(math.radians(120)),20*math.sin(math.radians(120))),20)  # Q11
F3=(12,5); assert math.hypot(*F3)==13 and (-12+F3[0],0+F3[1])==(0,5)  # Açık 2: 5 N'luk (güney) ip kopunca kalan (−12,0)+(12,5)
# Net kuvvet sim hazır ayarları
def net(fs): return (sum(m*math.cos(math.radians(a)) for m,a in fs), sum(m*math.sin(math.radians(a)) for m,a in fs))
assert close(math.hypot(*net([(3,0),(4,90)])),5)
assert close(math.hypot(*net([(8,0),(5,180),(3,180)])),0)
assert close(math.hypot(*net([(6,90),(6,210),(6,330)])),0)
assert close(math.hypot(*net([(10,0),(10,60)])),10*R3)
assert close(math.hypot(*net([(8,270),(4,150),(4*R3,60)])),0)
assert close(math.hypot(*net([(6,0),(6,120),(6,240)])),0)

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Kımıldamayan masada kuvvet yok mu?</h1>
  <p class="lead">Geçen haftanın sonunda bir soru bıraktık: bir masaya 6 N doğuya, 8 N kuzeye ve bir de bilinmeyen kuvvet etki ediyor; masa kımıldamıyor. Bilinmeyen kuvvet, ilk ikisinin bileşkesinin tam zıttı olmalı: 10 N, güneybatı tarafına (6 N batı, 8 N güney). Yani "kımıldamıyor" demek "kuvvet yok" demek değildir; kuvvetler <em>birbirini dengeliyor</em> demektir. Bu hafta vektör dilini gerçek bir fiziksel niceliğe, kuvvete uyguluyoruz.</p>
  <div class="card">
    <p>Kuvveti her gün kullanıyoruz: kapıyı itiyoruz, pedala basıyoruz, çantayı taşıyoruz. Ama "kuvvet" tam olarak nedir, nasıl ölçülür, kaç çeşittir? Şaşırtıcı bir gerçek: sürtünme, ipin gerilmesi, masanın kitabı tutması, mıknatıs, yer çekimi… Gördüğümüz bütün kuvvetler, doğadaki yalnızca <b>dört temel kuvvetin</b> görünümleridir. Bu hafta onları tanıyacak, birden fazla kuvvetin ortak etkisini (<b>net kuvvet</b>) hesaplayacak ve <b>denge</b> kavramını kuracağız.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Telefon kılıfındaki yaklaşık 10 gramlık küçük bir mıknatıs, masadaki bir ataşı yukarı doğru çekip kaldırabiliyor. Oysa ataşı aşağı çeken, kütlesi yaklaşık 6×10<sup>24</sup> kg olan <em>Dünya'nın tamamı</em>. Avuç içi kadar bir mıknatıs koca bir gezegeni nasıl yenebiliyor? Cevap, temel kuvvetlerin şiddetlerindeki inanılmaz farkta (3. ve 4. sekme).</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Kuvvet ve Hareket)</div>Kuvveti bir etkileşim olarak tanımlamak ve etkilerini (hareket durumunu ve şeklini değiştirme) örneklemek · kuvvetin vektörel olduğunu, SI birimini (newton) ve dinamometreyle nasıl ölçüldüğünü açıklamak; ölçüm aralığı ve duyarlılığı yorumlamak · kuvvetleri temas ve alan kuvvetleri olarak sınıflandırmak · doğadaki dört temel kuvveti (kütle çekim, elektromanyetik, güçlü ve zayıf çekirdek kuvveti) kaynak, menzil ve bağıl şiddet bakımından karşılaştırmak · aynı noktaya etki eden kuvvetlerin net kuvvetini (aynı doğrultuda, dik ve özel açılarda) bulmak · net kuvvetin sıfır olduğu durumu denge olarak yorumlamak; "net kuvvet sıfır" ile "hareketsiz" arasındaki farkı açıklamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: vektörlerde işlemler</b><p>Farklı doğrultudaki vektörler bileşenleriyle toplanır: x'ler kendi arasında, y'ler kendi arasında, işaretleriyle. Büyüklük √(R<sub>x</sub>² + R<sub>y</sub>²). Kapalı çokgen = bileşke sıfır. Özel üçgenler: 3-4-5, 1 : 1 : √2, 1 : √3 : 2. Bu hafta "vektör" yerine "kuvvet", "bileşke" yerine "net kuvvet" diyeceğiz; hesap aynı.</p></div>
    <div class="card"><b>2 hafta önce: skaler ve vektörel nicelikler</b><p>Vektörel niceliğin büyüklüğü, doğrultusu ve yönü vardır; aynı doğrultudakiler bir işaret sistemiyle toplanır (doğu +, batı −). Kuvvet vektöreldir: "20 N'luk kuvvet" eksik bir bilgidir; "20 N, kuzeye" tam bilgidir.</p></div>
    <div class="card"><b>4 hafta önce: fiziğin alt dalları</b><p>Kuvvet, hareket ve denge <b>mekaniğin</b> konusudur. Temel kuvvetlerin kendisini ve temel parçacıkları ise <b>yüksek enerji (parçacık) fiziği</b> inceler; çekirdeği bir arada tutan kuvvetler <b>nükleer fiziğin</b> alanına girer. Bu hafta üç dal aynı masada.</p></div>
    <div class="card"><b>Dersler arası köprü: Matematik H1 ve Kimya H3</b><p>Matematik H1: bilimsel gösterim. Temel kuvvetlerin şiddetleri 1 ile 10<sup>−38</sup> arasında değişir; bu aralığı ancak 10'un kuvvetleriyle konuşabiliriz. Kimya H3: çekirdekte protonlar ve nötronlar vardır; protonlar aynı yüklü olduğu için birbirini iter. Çekirdeğin dağılmamasını sağlayan kuvvet bu haftanın konusu: güçlü çekirdek kuvveti.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Kuvvet nedir?</h3>
  <p><b>Kuvvet</b>, iki cisim arasındaki bir <b>etkileşimin</b> ölçüsüdür: itme ya da çekme. Kuvvetin her zaman bir <em>uygulayanı</em> ve bir <em>uygulandığı cisim</em> vardır; bu yüzden kuvvetleri "Dünya'nın elmaya uyguladığı kuvvet", "ipin kovaya uyguladığı kuvvet" diye adlandırmak iyi bir alışkanlıktır. "Elmanın kuvveti" gibi tek cisimli ifadeler belirsizdir.</p>
  <p>Kuvveti doğrudan göremeyiz; <b>etkilerinden</b> tanırız:</p>
  <ul>
    <li><b>Hareket durumunu değiştirir:</b> duran cismi harekete geçirir, hareket edeni hızlandırır, yavaşlatır, durdurur ya da yönünü değiştirir. Futbol topuna vurmak, bisiklette fren yapmak, virajda direksiyonu çevirmek.</li>
    <li><b>Şeklini değiştirir:</b> yayı uzatır, hamuru ezer, arabanın kaportasını çökertir. Yay gibi esnek cisimler kuvvet kalkınca eski şekline döner; hamur gibi esnek olmayanlar dönmez.</li>
  </ul>
  <p>Kuvvet <b>vektörel</b> bir niceliktir (H3): büyüklüğü, doğrultusu, yönü ve bir de <b>uygulama noktası</b> vardır. Aynı büyüklükteki kuvvet kapıyı menteşeye yakın ittiğinizde zor, kolu ittiğinizde kolay açar; uygulama noktasının önemi budur (dönme etkisi ileriki yıllarda).</p>
  <div class="box warn"><div class="t">Tuzak: "Hareket eden cismin içinde kuvvet vardır"</div>Atılan topun "içinde" taşıdığı bir kuvvet yoktur. Kuvvet bir cismin sahip olduğu bir şey değil, iki cisim arasındaki etkileşimdir: el topa ancak temas ettiği sürece kuvvet uygular. Top elden çıktıktan sonra ona etki eden kuvvetler Dünya'nın çekimi ve havanın direncidir.</div>

  <h3>3.2 Kuvvetin birimi ve ölçülmesi: dinamometre</h3>
  <p>Kuvvetin SI birimi <b>newton</b>dur (N). Newton türetilmiş bir birimdir: 1 N = 1 kg·m/s² (bu ilişkinin nereden geldiğini H6'da göreceğiz). Fikir edinmek için: yaklaşık 100 g'lık küçük bir elmanın Dünya yüzeyindeki ağırlığı yaklaşık 1 N'dur. Bir akıllı telefon yaklaşık 2 N, dolu 1 L'lik bir su şişesi yaklaşık 10 N çeker.</p>
  <p>Kuvvet <b>dinamometre</b> (yaylı kuvvet ölçer) ile ölçülür. İçindeki yay, uygulanan kuvvetle <b>doğru orantılı</b> uzar: kuvvet iki katına çıkınca uzama da iki katına çıkar. Yay ölçeğe göre işaretlenmiştir; ibrenin gösterdiği çizgi kuvveti newton cinsinden verir.</p>
  <div class="formula"><div class="m">uzama ∝ kuvvet &nbsp;·&nbsp; 1 N → 2 cm ise 5 cm uzama → 2,5 N</div><div class="why">Doğru orantı (Hooke ilkesi) yalnız <b>esneklik sınırı</b> içinde geçerlidir. Sınır aşılırsa yay kalıcı olarak uzar, dinamometre bozulur.</div></div>
  <div class="box def"><div class="t">Ölçme kuralları (H2 köprüsü)</div><b>Ölçüm aralığı:</b> 0–5 N'luk dinamometreyle 8 N ölçülmez; yay zarar görür. <b>Duyarlılık:</b> en küçük bölme aralığıdır; 0,1 N bölmeli dinamometre 0,5 N bölmeliden daha hassas okur. Kuvvete uygun en küçük aralıklı dinamometre seçilir. <b>Sıfır ayarı:</b> ölçümden önce ibre sıfırda olmalı. <b>Doğrultu:</b> dinamometre ölçülen kuvvetin doğrultusunda tutulur.</div>
  <div class="sim">
    <h3>Dinamometre simülatörü</h3>
    <div class="hint">Bir dinamometre seç, kancaya cisim as (birden fazla da asabilirsin) ya da kaydırıcıyla elinle aşağı çek. Yayın uzamasını, ibrenin okunan değerini ve sağdaki kuvvet–uzama grafiğini izle. Görev: "gizemli cisim"i üç dinamometreyle de ölç; hangisi en hassas sonucu veriyor? Su şişesini 0–5 N'luk dinamometreye asınca ne oluyor?</div>
    <div class="ctrl">
      <label>Dinamometre <select id="dmSel" style="font:inherit;padding:6px;border-radius:8px"><option value="0">0–5 N (bölme 0,1 N)</option><option value="1" selected>0–10 N (bölme 0,2 N)</option><option value="2">0–20 N (bölme 0,5 N)</option></select></label>
      <label>Elle çekme <input type="range" id="dmPull" min="0" max="25" step="0.5" value="0"><output id="dmPullo">0</output> N</label>
    </div>
    <div class="ctrl"><button class="alt" data-dm="0">+ ataş kutusu</button><button class="alt" data-dm="1">+ elma</button><button class="alt" data-dm="2">+ telefon</button><button class="alt" data-dm="3">+ ders kitabı</button><button class="alt" data-dm="4">+ su şişesi</button><button class="alt" data-dm="5">+ gizemli cisim</button><button id="dmClear">Kancayı boşalt</button></div>
    <div class="svgwrap"><svg id="dmSvg" viewBox="0 0 720 410" role="img" aria-label="Dinamometre ve kuvvet-uzama grafiği"></svg></div>
    <div class="readout" id="dmOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Yayın uzamasının kuvvetle doğru orantılı olduğunu (grafik bir doğru), dinamometrenin bu orantıyı ölçeğe çevirdiğini ve her dinamometrenin bir ölçüm aralığı ile duyarlılığı olduğunu. Aynı 3,4 N'luk cisim 0–10 N'lukta 3,4 N, 0–20 N'lukta "yaklaşık 3,5 N" okunur: kaba ölçekli alet küçük kuvveti hassas ölçemez. Aralık aşılınca doğru orantı bozulur (kesikli kırmızı bölge).</div>

  <h3>3.3 Temas kuvvetleri ve alan kuvvetleri</h3>
  <p>Kuvvetleri, cisimlerin birbirine dokunup dokunmamasına göre iki gruba ayırırız:</p>
  <ul>
    <li><b>Temas kuvvetleri</b> ancak cisimler birbirine dokunurken etki eder: kas kuvvetiyle itme-çekme, ipteki <b>gerilme</b>, yayın kuvveti, bir yüzeyin üstündeki cismi itmesi (yüzeye dik kuvvet, "normal kuvvet"), <b>sürtünme</b> (H9), havanın ve suyun direnci, kaldırma kuvveti.</li>
    <li><b>Alan kuvvetleri</b> cisimler arasında boşluk olsa da etki eder: <b>kütle çekim</b> (ağırlık), <b>elektriksel</b> kuvvet (saça sürtülen balonun kâğıdı çekmesi), <b>manyetik</b> kuvvet (mıknatısın ataşı çekmesi). Her cisim çevresinde bir "alan" oluşturur, öbür cisim bu alanı hisseder.</li>
  </ul>
  <div style="overflow-x:auto"><table>
    <tr><th>Kuvvet</th><th>Tür</th><th>Günlük örnek</th><th>Atom düzeyinde kökeni</th></tr>
    <tr><td>Ağırlık</td><td>Alan</td><td>Elmanın düşmesi</td><td>Kütle çekim</td></tr>
    <tr><td>Manyetik, elektriksel</td><td>Alan</td><td>Mıknatıs, sürtülmüş balon</td><td>Elektromanyetik</td></tr>
    <tr><td>Gerilme</td><td>Temas</td><td>Kovayı çeken ip</td><td>Elektromanyetik</td></tr>
    <tr><td>Normal kuvvet</td><td>Temas</td><td>Masanın kitabı tutması</td><td>Elektromanyetik</td></tr>
    <tr><td>Sürtünme</td><td>Temas</td><td>Bisiklet freni</td><td>Elektromanyetik</td></tr>
  </table></div>
  <div class="box warn"><div class="t">Derin bakış: "temas" aslında yoktur</div>Elinizi masaya bastırdığınızda atomlarınız masanın atomlarına gerçekten "değmez"; iki yüzeyin elektronları birbirini <b>elektriksel olarak iter</b>. Bu yüzden ip gerilmesi, sürtünme, normal kuvvet gibi tüm temas kuvvetleri atom ölçeğinde <b>elektromanyetik</b> kuvvetin görünümleridir. Temas/alan ayrımı günlük ölçekte kullanışlı bir sınıflandırmadır, ayrı temel kuvvetler değildir.</div>

  <h3>3.4 Doğadaki dört temel kuvvet</h3>
  <p>Fizikçiler bugüne kadar gözlenen bütün etkileşimleri yalnız dört temel kuvvetle açıklayabiliyor. Etkileşim sekmesindeki <b>ölçek çubuğu</b> simülasyonunda bunları logaritmik bir eksende karşılaştıracaksın.</p>
  <div style="overflow-x:auto"><table>
    <tr><th>Temel kuvvet</th><th>Neyle etkileşir?</th><th>Menzil</th><th>Bağıl şiddet*</th><th>Nerede belirleyici?</th></tr>
    <tr><td><b>Güçlü çekirdek</b></td><td>Kuarklar; proton ve nötronlar</td><td>≈ 10<sup>−15</sup> m (çekirdek boyu)</td><td>1</td><td>Çekirdeği bir arada tutar</td></tr>
    <tr><td><b>Elektromanyetik</b></td><td>Elektrik yükleri</td><td>Sonsuz (uzaklıkla azalır)</td><td>≈ 10<sup>−2</sup></td><td>Atom, molekül, ışık, tüm temas kuvvetleri</td></tr>
    <tr><td><b>Zayıf çekirdek</b></td><td>Kuarklar, elektron, nötrino</td><td>≈ 10<sup>−18</sup> m</td><td>≈ 10<sup>−6</sup></td><td>Beta bozunması, Güneş'te füzyonun ilk adımı</td></tr>
    <tr><td><b>Kütle çekim</b></td><td>Kütle</td><td>Sonsuz (uzaklıkla azalır)</td><td>≈ 10<sup>−38</sup></td><td>Ağırlık, gezegenler, galaksiler</td></tr>
  </table></div>
  <p style="font-size:14px;color:var(--ink2)">* Çekirdek içi uzaklıkta iki protonun etkileşimi için yaklaşık değerler. Zayıf kuvvet için kaynaklarda 10<sup>−5</sup> ile 10<sup>−13</sup> arasında değerler görülür; seçilen ölçüte bağlıdır. Sıralama ise her kaynakta aynıdır: <b>güçlü &gt; elektromanyetik &gt; zayıf &gt; kütle çekim</b>.</p>
  <ul>
    <li><b>Güçlü çekirdek kuvveti:</b> çekirdekte birbirini elektriksel olarak iten protonları ve nötronları bir arada tutar. En güçlüsüdür ama menzili çekirdeğin boyu kadardır; bir atom ötede etkisi kalmaz.</li>
    <li><b>Elektromanyetik kuvvet:</b> elektrik yükleri arasında etki eder; hem <b>çeker hem iter</b>. Elektronları çekirdeğe, atomları moleküllere bağlar; ışık da elektromanyetik bir dalgadır. Günlük hayattaki kuvvetlerin neredeyse tamamı budur.</li>
    <li><b>Zayıf çekirdek kuvveti:</b> parçacıkların türünü değiştirebilen tek kuvvettir: çekirdekte bir nötronun protona dönüşmesi (beta bozunması, karbon-14 tarihleme) ve Güneş'te hidrojenden helyum üretiminin ilk adımı ona bağlıdır.</li>
    <li><b>Kütle çekim kuvveti:</b> kütleler arasında etki eder ve <b>yalnız çeker</b>. Açık ara en zayıfıdır; yine de gezegenleri, yıldızları ve galaksileri o yönetir.</li>
  </ul>
  <div class="box def"><div class="t">En zayıf kuvvet neden evreni yönetiyor?</div>Üç neden: (1) Güçlü ve zayıf kuvvetin menzili çekirdekle sınırlıdır. (2) Elektromanyetik kuvvet çeker de iter de; büyük cisimlerde artı ve eksi yükler neredeyse eşit olduğundan etkiler birbirini götürür, Dünya ve Ay elektrikçe yaklaşık nötrdür. (3) Kütle hep pozitiftir ve kütle çekim hep çeker; her kilogram katkı yapar, hiçbir şey onu götürmez. Bu yüzden büyük ölçekte kalan tek kuvvet kütle çekimdir. Merak sorusundaki ataş: mıknatıs ile ataş arasındaki elektromanyetik kuvvet, tüm Dünya'nın kütle çekimini yenebilir.</div>

  <h3>3.5 Net kuvvet</h3>
  <p>Bir cisme aynı anda birden fazla kuvvet etki edebilir. Bu kuvvetlerin tek başına yapacağı etkinin aynısını yapan tek kuvvete <b>net kuvvet</b> (bileşke kuvvet) denir. Kuvvet vektörel olduğu için net kuvvet, kuvvetlerin <b>vektörel toplamıdır</b>; geçen haftanın bütün yöntemleri burada geçerlidir.</p>
  <div class="formula"><div class="m">F⃗<sub>net</sub> = F⃗₁ + F⃗₂ + F⃗₃ + … &nbsp;·&nbsp; F<sub>net,x</sub> = ΣF<sub>x</sub>, F<sub>net,y</sub> = ΣF<sub>y</sub></div><div class="why">Büyüklükler değil vektörler toplanır: x bileşenleri ayrı, y bileşenleri ayrı, işaretleriyle.</div></div>
  <ol class="steps">
    <li><b>Aynı doğrultu:</b> işaret sistemi seç, işaretli topla. Halat çekmede 300 N doğu ve 250 N batı → net 50 N doğu.</li>
    <li><b>Dik kuvvetler:</b> Pisagor. Bir halkaya 5 N doğu, 2 N batı ve 4 N kuzey etki ediyorsa: x: 5 − 2 = 3 N, y: 4 N → net √(3² + 4²) = 5 N, kuzeydoğu tarafına.<div class="why">Önce aynı doğrultudakileri birleştir, sonra dik kalanları Pisagor'la topla. 5 + 2 + 4 = 11 N bir anlam taşımaz.</div></li>
    <li><b>Açılı kuvvetler:</b> özel üçgenlerle bileşenlere ayır. Eşit büyüklükte iki 10 N kuvvet arasında 60° varsa net 10√3 ≈ 17,3 N; 120° varsa net 10 N (H4).</li>
  </ol>
  <div class="box warn"><div class="t">Net kuvvetin sınırları</div>İki kuvvetin net kuvveti |F₁ − F₂| ile F₁ + F₂ arasındadır. 30 N ve 50 N'luk iki kuvvet bir kutuyu 90 N ile itemez, 10 N ile de itemez. Net kuvvet, kuvvetlerden en küçüğünden bile küçük olabilir; hatta sıfır olabilir.</div>

  <h3>3.6 Denge: net kuvvet sıfır</h3>
  <p>Bir cisme etki eden net kuvvet sıfırsa cisim <b>dengededir</b>. Kuvvetler uç uca eklendiğinde kapalı bir çokgen oluşturur (H4). Masadaki bir kitap: Dünya kitabı 4 N ile aşağı çeker (ağırlık, alan kuvveti), masa kitabı 4 N ile yukarı iter (normal kuvvet, temas kuvveti). İki kuvvet de <em>kitaba</em> etki eder, eşit büyüklükte ve zıt yöndedir: net kuvvet sıfır.</p>
  <div class="formula"><div class="m">Denge ⇔ F⃗<sub>net</sub> = 0⃗ ⇔ ΣF<sub>x</sub> = 0 ve ΣF<sub>y</sub> = 0</div><div class="why">İki boyutta denge, iki ayrı koşuldur: yatayda da düşeyde de kuvvetler birbirini götürmelidir.</div></div>
  <p><b>Peki net kuvvet sıfırsa cisim ne yapar?</b> Hareket durumu <b>değişmez</b>: duruyorsa durmaya devam eder; hareket ediyorsa aynı hızla, aynı doğrultuda gitmeye devam eder. Yani net kuvvet sıfır olan bir cisim <em>hareketli</em> de olabilir. Düz yolda sabit hızla giden bir bisiklet de dengededir: yolun tekerleğe uyguladığı ileri itiş, hava direnci ve diğer dirençlerin toplamına eşittir. (Bu ilkenin adını ve nedenini H6'da, Newton'un birinci yasası olarak göreceğiz.)</p>
  <div class="sim">
    <h3>Net kuvvet ve hareket durumu</h3>
    <div class="hint">Sürtünmesiz bir buz pistinde bir kızak var. Sağa (F₁) ve sola (F₂) itme kuvvetlerini kaydır, başlangıç durumunu seç ve başlat. Alttaki noktalar kızağın her 0,5 saniyedeki yeridir: eşit aralıklı noktalar sabit hız demektir. Dene: (1) F₁ = F₂ iken duran kızak; (2) F₁ = F₂ iken 3 m/s ile giden kızak; (3) hareket yönüne zıt net kuvvet.</div>
    <div class="ctrl">
      <label>F₁ (sağa) <input type="range" id="hdF1" min="0" max="50" step="5" value="20"><output id="hdF1o">20</output> N</label>
      <label>F₂ (sola) <input type="range" id="hdF2" min="0" max="50" step="5" value="20"><output id="hdF2o">20</output> N</label>
      <label>Başlangıç <select id="hdV0" style="font:inherit;padding:6px;border-radius:8px"><option value="0">duruyor</option><option value="3" selected>3 m/s sağa gidiyor</option><option value="-3">3 m/s sola gidiyor</option></select></label>
    </div>
    <div class="ctrl"><button id="hdGo">▶ Başlat</button><button class="alt" id="hdStep">+1 s ilerlet</button><button class="alt" id="hdReset">Baştan al</button></div>
    <div class="svgwrap"><svg id="hdSvg" viewBox="0 0 720 230" role="img" aria-label="Buz pistinde kızak ve kuvvetler"></svg></div>
    <div class="readout" id="hdOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Net kuvvetin hareketi değil, hareketin <em>değişimini</em> belirlediğini. Net kuvvet sıfırken duran kızak durur, giden kızak eşit aralıklı izler bırakarak sabit hızla gitmeye devam eder: ikisi de dengededir. Net kuvvet sıfırdan farklıysa hız değişir: net kuvvet hareket yönündeyse hızlanır, zıt yöndeyse yavaşlar, durur ve geri döner.</div>
  <div class="box def"><div class="t">Dengeleyici kuvvet ve "bir kuvveti kaldırma" ilkesi</div>Dengedeki bir cisimde kuvvetlerden biri, geri kalanların net kuvvetinin tam zıttıdır: F⃗<sub>3</sub> = −(F⃗<sub>1</sub> + F⃗<sub>2</sub>). Buradan güçlü bir sonuç çıkar: dengedeki bir cisimden <b>tek bir kuvvet kaldırılırsa</b>, net kuvvet o kuvvetle <b>aynı büyüklükte ve zıt yönde</b> olur. Öbür kuvvetleri tek tek bilmeye gerek yoktur.</div>
  <div class="box warn"><div class="t">Tuzaklar</div>1) "Net kuvvet sıfır → cisim duruyordur" yanlış: sabit hızla da gidiyor olabilir. &nbsp; 2) "Cisim hareket ediyor → hareket yönünde net kuvvet vardır" yanlış: sabit hızla giden bisiklette net kuvvet sıfırdır. &nbsp; 3) "Cisim duruyor → üstünde hiç kuvvet yoktur" yanlış: masadaki kitaba iki kuvvet etki eder, birbirini dengeler.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · İzmit sahil yolunda sabit hızlı bisiklet: hareketli ama dengede</h3>
    <p><b>Durum:</b> Bir bisikletli düz sahil yolunda hız göstergesi hep 6 m/s'yi gösterecek şekilde pedal çeviriyor. Yolun arka tekerleğe uyguladığı ileri yönlü itiş 24 N, hava direnci 16 N, yuvarlanma direnci ve öbür dirençlerin toplamı 8 N.</p>
    <p><b>Kavramla bağ:</b> Hız sabitse hareket durumu değişmiyor demektir; bu, net kuvvetin sıfır olduğu durumdur (denge). Bisikletli hareketli olduğu hâlde dengededir.</p>
    <p><b>Hesap:</b> İleri yön +: F<sub>net</sub> = 24 − 16 − 8 = 0. Karşıdan rüzgâr çıkınca hava direnci 26 N'a çıkarsa F<sub>net</sub> = 24 − 26 − 8 = −10 N: net kuvvet harekete zıt, bisiklet yavaşlar. Aynı hızı korumak için ileri itişin 26 + 8 = 34 N'a çıkması, yani bisikletlinin daha güçlü pedal çevirmesi gerekir.</p>
    <p><b>Sonuç:</b> Pedal çevirmek bisikleti "hızlandırmak" için değil, dirençleri dengelemek için gereklidir. Pedalı bırakınca net kuvvet geriye döner ve bisiklet yavaşlar; nedeni "kuvvetin bitmesi" değil, dirençlerin dengelenmemesidir.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Körfez'de iki römorkör: açılı kuvvetlerin net etkisi</h3>
    <p><b>Durum:</b> Körfez'deki bir limanda büyük bir tanker, iki römorkörle çekiliyor. Her römorkör halatına 30 kN (30 000 N) kuvvet uyguluyor; halatlar tankerin burnundan çıkıyor ve aralarında 60° açı var (her biri tankerin ekseniyle 30° yapıyor).</p>
    <p><b>Kavramla bağ:</b> Tankere etki eden çekme kuvvetlerinin net etkisi, iki halat kuvvetinin vektörel toplamıdır. Eksen boyunca ve eksene dik bileşenler ayrı ayrı toplanır.</p>
    <p><b>Hesap:</b> 30-60-90 üçgeni: her halatın eksene dik bileşeni hipotenüsün yarısı, 15 kN; eksen boyunca bileşeni 15√3 kN. Dik bileşenler zıt yönlü ve eşit: birbirini götürür. Eksen boyunca: 2 · 15√3 = 30√3 ≈ 52 kN. Halatlar paralel olsaydı 60 kN olurdu; açı nedeniyle kuvvetin yaklaşık %87'si işe yarıyor.</p>
    <p><b>Sonuç:</b> Römorkörler çarpışmamak ve tankeri yönlendirebilmek için açılı çeker; bunun bedeli net kuvvetteki kayıptır. Bir römorkör halatını gevşetirse öbürünün dik bileşeni dengelenmez ve tanker yana döner; kaptanlar dümeni bu dengeyle kullanır.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Telefon kılıfındaki mıknatıs Dünya'ya karşı: temel kuvvetlerin ölçeği</h3>
    <p><b>Durum:</b> Mıknatıslı bir telefon kılıfındaki yaklaşık 10 g'lık mıknatıs, masadaki bir ataşa yaklaştırılınca ataş masadan kalkıp mıknatısa yapışıyor.</p>
    <p><b>Kavramla bağ:</b> Ataşa iki alan kuvveti etki ediyor: Dünya'nın kütle çekimi (aşağı) ve mıknatısın manyetik kuvveti (yukarı). Manyetik kuvvet elektromanyetik temel kuvvetin bir görünümüdür. Ataş kalktığına göre yukarı kuvvet ağırlıktan büyüktür.</p>
    <p><b>Hesap:</b> Ataşı çeken iki "rakibin" kütlelerini karşılaştıralım: Dünya ≈ 6×10<sup>24</sup> kg, mıknatıs ≈ 10<sup>−2</sup> kg. Oran 6×10<sup>24</sup> / 10<sup>−2</sup> = 6×10<sup>26</sup>. Kütlesi 10<sup>26</sup> kattan fazla büyük bir gezegenin çekimini küçük bir mıknatıs yenebiliyor.</p>
    <p><b>Sonuç:</b> Kütle çekim, temel kuvvetlerin açık ara en zayıfıdır; onu yalnız Dünya'nın devasa kütlesi sayesinde hissederiz. Telefonun dokunmatik ekranı, hoparlörü, titreşim motoru ve şarjı ise elektromanyetik kuvvetle çalışır. Telefonun içindeki atom çekirdeklerini güçlü kuvvet bir arada tutar: tek bir cihazda en az üç temel kuvvet iş başındadır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Deprem güvenliği: iki kabloyla asılı armatür</h3>
    <p><b>Durum:</b> Kocaeli'de bir dükkânın tavanında 200 N ağırlığında bir aydınlatma armatürü, iki kabloyla asılı. Kablolar düşeyle 45° açı yapıyor (aralarında 90° var) ve armatür hareketsiz.</p>
    <p><b>Kavramla bağ:</b> Armatür dengede: iki kablo kuvvetinin net kuvveti, ağırlığı dengelemek için tam 200 N yukarı olmalı. Kablolar simetrik olduğundan eşit kuvvetle çeker; yatay bileşenleri birbirini götürür.</p>
    <p><b>Hesap:</b> Kablolar birbirine dik ve eşit: net kuvvet T√2 = 200 N (45-45-90 üçgeni, karenin köşegeni). T = 200/√2 = 100√2 ≈ 141 N. Her kablo ağırlığın yarısını (100 N) değil, yaklaşık 141 N'u taşır.</p>
    <p><b>Sonuç:</b> Açılı asılan cisimlerde kablolar ağırlığın yarısından fazlasını taşır; deprem sırasında sallanma bu yüke ek yatay kuvvetler bindirir. Bu yüzden asılı elemanlarda kablolar ve tavan bağlantıları yükün birkaç katını taşıyacak şekilde seçilir. Bir kablo koparsa kalan tek kablo ağırlığı dengeleyemez (aynı doğrultuda değildir): denge bozulur, armatür savrulur.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Net kuvvet hesaplayıcı (çok kuvvet, açılı)</h3>
    <div class="hint">Bir halkaya en çok dört kuvvet uygula: her biri için büyüklüğü (0 = yok) ve yönü seç. Açılar doğudan saat yönünün tersine ölçülür (90° kuzey, 180° batı, 270° güney); yalnız özel açılar var, bileşenler 3-4-5, 45-45-90 ve 30-60-90 üçgenleriyle tam bulunur. "Uç uca" gösteriminde dengede kapalı çokgeni gör. Son hazır ayar bir görevdir: F₃ ile dengeyi sen kur.</div>
    %%NKCTRL%%
    <div class="ctrl">
      <label>Gösterim <select id="nkMode" style="font:inherit;padding:6px;border-radius:8px"><option value="o">Ortak noktadan</option><option value="p">Uç uca (çokgen)</option></select></label>
      <label><input type="checkbox" id="nkEq"> Dengeleyici kuvveti göster</label>
    </div>
    <div class="ctrl"><button class="alt" data-nk="0">3-4-5</button><button class="alt" data-nk="1">Halat çekme</button><button class="alt" data-nk="2">Üç eşit kuvvet</button><button class="alt" data-nk="3">İki 10 N, 60°</button><button class="alt" data-nk="4">Asılı tabela</button><button class="alt" data-nk="5">Görev: dengele</button></div>
    <div class="svgwrap"><svg id="nkSvg" viewBox="0 0 720 400" role="img" aria-label="Kuvvetler ve net kuvvet"></svg></div>
    <div class="readout" id="nkOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Net kuvvetin, kuvvetlerin bileşen bileşen işaretli toplamı olduğunu ve büyüklüğünün büyüklükler toplamından genellikle küçük olduğunu. Dengede (ΣF<sub>x</sub> = 0, ΣF<sub>y</sub> = 0) kuvvetler uç uca eklenince kapalı çokgen oluşur; dengeleyici kuvvet net kuvvetin tam zıttıdır. Asılı tabela ayarında daha dik olan ipin daha büyük kuvvet taşıdığı görülür.</div>
  <div class="sim">
    <h3>Temel kuvvetler ölçek çubuğu (logaritmik)</h3>
    <div class="hint">Dört temel kuvvetin bağıl şiddeti logaritmik bir eksende: her çentik 10 kat fark demektir. Bir kuvvete dokun: kimlik kartı ve kütle çekime göre kaç kat güçlü olduğu görünsün. Ölçek kaydırıcısını çekirdekten galaksiye taşı: hangi ölçekte hangi kuvvet belirleyici, neden?</div>
    <div class="ctrl"><button class="alt" data-tk="0">Güçlü</button><button class="alt" data-tk="1">Elektromanyetik</button><button class="alt" data-tk="2">Zayıf</button><button class="alt" data-tk="3">Kütle çekim</button></div>
    <div class="ctrl"><label>Ölçek <input type="range" id="tkS" min="0" max="4" step="1" value="2"><output id="tkSo"></output></label></div>
    <div class="svgwrap"><svg id="tkSvg" viewBox="0 0 720 320" role="img" aria-label="Temel kuvvetlerin bağıl şiddeti"></svg></div>
    <div class="readout" id="tkOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Temel kuvvetlerin şiddetleri arasında akıl almaz farklar olduğunu (elektromanyetik ile kütle çekim arasında yaklaşık 10<sup>36</sup> kat) ve "en güçlü" kuvvetin her ölçekte belirleyici olmadığını: güçlü ve zayıf kuvvetin menzili çekirdekte biter, elektromanyetik etkiler nötr cisimlerde birbirini götürür; büyük ölçekte geriye yalnız çeken ve toplanan kütle çekim kalır.</div>
  <div class="sim">
    <h3>Kuvvet dedektifi</h3>
    <div class="hint">10 tur: her durumda kuvvetin temas mı alan kuvveti mi olduğunu ve hangi temel kuvvetten kaynaklandığını bul. Her cevaptan sonra gerekçe görünür.</div>
    <div id="kdGame"></div>
    <div class="ctrl"><button id="kdReset" class="alt">Oyunu sıfırla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Günlük hayatta adını koyduğumuz onlarca kuvvetin (gerilme, sürtünme, normal kuvvet, mıknatıs, ağırlık…) yalnız dört temel kuvvete indirgendiğini; temas kuvvetlerinin hepsinin atom ölçeğinde elektromanyetik kökenli olduğunu; çekirdekteki olaylarda ise güçlü ve zayıf kuvvetin devreye girdiğini.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Net kuvvet hesaplayıcıda F₁ = 8 N doğu, F₂ = 8 N batı yap. Net kuvvet nedir? F₂'yi 8 N kuzeye çevirince net kuvvet ne olur? &nbsp; 2) Ölçek çubuğunda elektromanyetik kuvvet kütle çekimden kaç kat güçlü? Buna rağmen Ay'ı Dünya'ya bağlayan neden elektromanyetik kuvvet değil? &nbsp; 3) Dedektif oyununda "temas" kuvvetlerinin kökeni olarak hep aynı temel kuvvet çıktı mı?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Ölçüm aralığı 0–10 N olan bir dinamometrede 1 N'luk kuvvet yayı 1,5 cm uzatıyor. Asılan bir cisim yayı 6 cm uzatıyor. Cismin ağırlığı kaç N'dur? Yay 18 cm uzasaydı ne söylerdik?</h3>
    <ol class="steps"><li>Uzama kuvvetle doğru orantılı: her 1,5 cm, 1 N demektir. 6 / 1,5 = 4 → cismin ağırlığı 4 N.<div class="why">Dinamometre uzamayı (cm) ölçer ama kuvveti (N) gösterir; aradaki köprü orantı sabitidir. "6 cm = 6 N" demek birimleri karıştırmaktır.</div></li><li>18 cm uzama orantıyla 18 / 1,5 = 12 N'a karşılık gelirdi. Ama dinamometrenin ölçüm aralığı 10 N.<div class="why">Aralık aşılınca yay esneklik sınırını geçebilir; orantı bozulur, okunan değer güvenilmez ve alet zarar görür. Doğru davranış: daha büyük aralıklı bir dinamometre seçmek.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Halat çekmede batı takımında 180 N, 170 N ve 150 N; doğu takımında 260 N ve 240 N çeken kişiler var. Net kuvvet nedir? Doğu takımına 60 N çeken biri katılırsa?</h3>
    <ol class="steps"><li>Doğu + seç. Batı: −(180 + 170 + 150) = −500 N; doğu: 260 + 240 = +500 N.<div class="why">Hepsi aynı doğrultuda olduğu için işaretli sayılar gibi toplanır (H3).</div></li><li>F<sub>net</sub> = 500 − 500 = 0: halat dengede. Halat duruyorsa durur; zaten yavaşça kayıyorsa aynı hızla kaymaya devam eder.<div class="why">Net kuvvet sıfır "hareketsiz" demek değil, "hareket durumu değişmez" demektir.</div></li><li>Yeni kişiyle: F<sub>net</sub> = 560 − 500 = 60 N doğuya. Denge bozulur; halatın hareket durumu doğu yönünde değişmeye başlar.</li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir masaya 6 N doğuya ve 8 N kuzeye iki kuvvet etki ediyor; masa kımıldamıyor. Masaya etki eden öbür kuvvetlerin net etkisi nedir? (H4 köprü sorusu)</h3>
    <ol class="steps"><li>Bilinen kuvvetlerin net kuvveti: (6, 8) → √(36 + 64) = 10 N, kuzeydoğu tarafına.<div class="why">Dik kuvvetler Pisagor'la birleşir; 6-8-10 üçgeni.</div></li><li>Masa dengede, demek ki öbür kuvvetlerin net etkisi bu bileşkenin tam zıttıdır: (−6, −8).<div class="why">Dengede F⃗<sub>3</sub> = −(F⃗<sub>1</sub> + F⃗<sub>2</sub>); uç uca eklenen üç kuvvet kapalı üçgen oluşturur.</div></li><li>Sonuç: 10 N, güneybatı tarafına (6 N batı, 8 N güney). Gerçekte bu kuvveti büyük ölçüde zeminin masa ayaklarına uyguladığı sürtünme sağlar.</li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir bisikletli düz yolda 5 m/s sabit hızla gidiyor. Yolun tekerleğe ileri itişi 35 N, hava direnci 24 N. Öbür dirençlerin toplamı kaç N'dur? Arkadan rüzgâr çıkıp hava direnci 14 N'a düşerse ne olur?</h3>
    <ol class="steps"><li>Sabit hız → hareket durumu değişmiyor → net kuvvet sıfır.<div class="why">Bu çıkarımın yönü önemli: hızın sabit olduğunu bildiğimiz için net kuvvetin sıfır olduğunu söyleyebiliyoruz.</div></li><li>İleri +: 35 − 24 − F<sub>d</sub> = 0 → F<sub>d</sub> = 11 N.</li><li>Rüzgâr arkadan: 35 − 14 − 11 = 10 N ileri. Net kuvvet hareket yönünde: bisiklet hızlanır (bisikletli pedalı hafifletmezse).<div class="why">Net kuvvet yönü, hızın nasıl değişeceğini söyler; hareketin yönünü değil. "Ne kadar hızlanır?" sorusu H6'nın konusu.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · 120 N ağırlığındaki bir tabela iki iple asılı. İplerden biri yatayla 60°, öbürü yatayla 30° açı yapıyor; ipler birbirine dik. İplerdeki kuvvetler kaç N'dur?</h3>
    <ol class="steps"><li>Tabela dengede: iki ip kuvvetinin net kuvveti 120 N yukarı olmalı. İpler birbirine dik olduğundan uç uca eklenince ağırlıkla birlikte bir <b>dik üçgen</b> oluşur: ip kuvvetleri dik kenarlar, 120 N hipotenüs.<div class="why">Kapalı çokgen fikri: dengedeki üç kuvvet uç uca kapalı üçgen yapar. Dik açı, Pisagor ve özel üçgen kullanmamızı sağlar.</div></li><li>Yatayla 60° yapan ip düşeyle 30° yapar. Üçgende 30°'nin karşısındaki kenar hipotenüsün yarısıdır: yatayla 30° yapan ipin kuvveti T₂ = 120 / 2 = 60 N. Öbürü yarısının √3 katı: T₁ = 60√3 ≈ 103,9 N.<div class="why">Hangi ip daha dikse ağırlığı o kadar çok "üstlenir": düşeye yakın ip büyük kuvvet taşır.</div></li><li>Kontrol (bileşenler): yatay: T₁·½ − T₂·(√3/2) = 30√3 − 30√3 = 0 ✓. Düşey: T₁·(√3/2) + T₂·½ = 90 + 30 = 120 N ✓.</li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir çekirdekte yan yana duran iki proton arasındaki elektriksel itme yaklaşık 230 N, kütle çekimi ise yaklaşık 1,9×10<sup>−34</sup> N. Elektriksel kuvvet kaç kat büyüktür? Çekirdek neden dağılmaz?</h3>
    <ol class="steps"><li>Oran: 230 / (1,9×10<sup>−34</sup>) = (230 / 1,9)×10<sup>34</sup> ≈ 121×10<sup>34</sup> ≈ 1,2×10<sup>36</sup>.<div class="why">Bilimsel gösterimde bölme: katsayılar bölünür, üsler çıkarılır (Mat H1). Ölçek çubuğundaki 10<sup>−2</sup> / 10<sup>−38</sup> = 10<sup>36</sup> ile uyumlu.</div></li><li>Protonlar arasındaki kütle çekimi, itmeyi dengelemek için 10<sup>36</sup> kat yetersiz. Demek ki çekirdeği başka bir kuvvet tutuyor: <b>güçlü çekirdek kuvveti</b>; bu uzaklıkta elektriksel itmeden de güçlüdür.<div class="why">Denge mantığı: protonlar dağılmıyorsa itmeyi yenen bir çekici kuvvet olmalı. Kütle çekim aday olamaz.</div></li><li>Menzil notu: güçlü kuvvet ≈ 10<sup>−15</sup> m'den uzakta etkisizleşir. Çok büyük çekirdeklerde uzak protonlar arası itme birikir; bu, ağır çekirdeklerin kararsızlığının bir nedenidir (Kimya'da radyoaktivite).</li></ol></div>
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
    <div class="card"><b>Kuvvet ve ölçümü</b>Kuvvet iki cisim arasındaki etkileşimdir (itme/çekme); hareket durumunu ve şekli değiştirir. Vektöreldir: büyüklük, doğrultu, yön, uygulama noktası. SI birimi newton (N). Dinamometre: uzama ∝ kuvvet (esneklik sınırı içinde); ölçüm aralığı ve duyarlılığa dikkat.</div>
    <div class="card"><b>Temas ve alan kuvvetleri</b>Temas: itme-çekme, gerilme, yay, normal kuvvet, sürtünme, akışkan direnci. Alan: kütle çekim (ağırlık), elektriksel, manyetik. Temas kuvvetlerinin hepsi atom düzeyinde elektromanyetiktir.</div>
    <div class="card"><b>Dört temel kuvvet</b>Güçlü &gt; elektromanyetik &gt; zayıf &gt; kütle çekim. Güçlü: çekirdeği tutar, menzil ≈ 10<sup>−15</sup> m. EM: yükler, çeker ve iter, sonsuz menzil. Zayıf: beta bozunması. Kütle çekim: yalnız çeker, sonsuz menzil, büyük ölçekte baskın.</div>
    <div class="card"><b>Net kuvvet ve denge</b>F⃗<sub>net</sub> = kuvvetlerin vektörel toplamı (bileşenlerle). Denge: F⃗<sub>net</sub> = 0 (ΣF<sub>x</sub> = ΣF<sub>y</sub> = 0), kapalı çokgen. Dengede hareket durumu değişmez: durur ya da sabit hızla gider. Bir kuvvet kaldırılırsa net kuvvet onun zıttı olur.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>"Net kuvvet sıfırsa cisim duruyordur" demek: sabit hızla giden bisiklet de dengededir. Net kuvvet sıfır, hareket durumunun değişmediğini söyler.</li>
    <li>Hareket yönünde mutlaka net kuvvet olduğunu sanmak: sabit hızlı harekette ileri itiş dirençlere eşittir, net kuvvet sıfırdır.</li>
    <li>Farklı doğrultudaki kuvvetlerin büyüklüklerini doğrudan toplamak: 9 N doğu + 12 N kuzey = 15 N, 21 N değil.</li>
    <li>Sürtünmeyi, ip gerilmesini ya da normal kuvveti ayrı bir temel kuvvet sanmak: hepsi elektromanyetik kökenlidir. "En zayıf kuvvet önemsizdir" sanmak da yanlış: kütle çekim büyük ölçekte baskındır.</li>
    <li>Dinamometrede uzamayı (cm) kuvvetle (N) karıştırmak, ölçüm aralığını aşmak ya da küçük bir kuvveti büyük aralıklı, düşük duyarlılıklı aletle ölçmek.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta net kuvvetin sıfır olduğu durumu (denge) inceledik ve "net kuvvet sıfırsa hareket durumu değişmez" dedik. Hafta 6: <b>Newton'un hareket yasaları</b>. Bu kuralın adı (eylemsizlik), net kuvvet sıfır <em>değilse</em> hareketin nasıl ve ne kadar değiştiği, kuvvetlerin neden hep çiftler hâlinde ortaya çıktığı (etki-tepki), serbest cisim diyagramı ve kütle ile ağırlığın farkı. Hazırlık sorusu: sabit hızla giden bir otobüste ayakta duran yolcuya etki eden net kuvvet nedir? Otobüs aniden fren yapınca yolcu öne doğru savrulur; yolcuyu öne iten bir kuvvet var mı, yoksa başka bir açıklama mı gerekir?</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# Net kuvvet hesaplayıcı kontrolleri
NKA=[0,30,45,60,90,120,135,150,180,210,225,240,270,300,315,330]
NKN={0:'0° (doğu)',90:'90° (kuzey)',180:'180° (batı)',270:'270° (güney)'}
NKD=[(6,0),(8,90),(0,0),(0,0)]
rows=[]
for i,(m,a) in enumerate(NKD):
    opts=''.join('<option value="%d"%s>%s</option>'%(x,' selected' if x==a else '',NKN.get(x,'%d°'%x)) for x in NKA)
    rows.append('<label>F<sub>%d</sub> <input type="range" id="nkm%d" min="0" max="12" step="0.5" value="%s"><output id="nkm%do">%s</output> N <select id="nka%d" style="font:inherit;padding:4px;border-radius:8px">%s</select></label>'%(i+1,i,m,i,m,i,opts))
SEC=SEC.replace('%%NKCTRL%%','<div class="ctrl">'+''.join(rows[:2])+'</div>\n    <div class="ctrl">'+''.join(rows[2:])+'</div>')

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Büyüklüğü 12 N olan bir kuvvet yatayla 60° açı yapıyor. Yatay ve düşey bileşenleri nedir?',"o":['Yatay 6 N, düşey 6√3 ≈ 10,4 N','Yatay 6√3 ≈ 10,4 N, düşey 6 N','Yatay 6 N, düşey 6 N','Yatay 12 N, düşey 0'],"a":0,"e":'30-60-90 üçgeni: kuvvet yatayla 60° yapıyorsa düşeyle 30° yapar. 30°\'nin karşısındaki kenar (yatay bileşen) hipotenüsün yarısı: 6 N; düşey bileşen bunun √3 katı: 6√3 ≈ 10,4 N. Vektör düşeye yakın, düşey bileşen büyük. Bu hafta açılı kuvvetlerin net kuvvetini aynı yolla bulacağız.'},
 {"s":'<span class="tag">2 hafta önce</span> Aşağıdakilerden hangisi vektörel bir niceliktir?',"o":['Kuvvet','Kütle','Sıcaklık','Zaman'],"a":0,"e":'Kuvvetin büyüklüğü yanında doğrultusu ve yönü de vardır: "20 N" eksik, "20 N kuzeye" tam bilgidir. Kütle, sıcaklık ve zaman yalnız büyüklükle tam tanımlanır; skalerdir.'},
 {"s":'<span class="tag">4 hafta önce</span> Doğadaki temel kuvvetleri ve temel parçacıkları inceleyen fizik alt dalı hangisidir?',"o":['Yüksek enerji ve parçacık fiziği','Termodinamik','Optik','Katıhal fiziği'],"a":0,"e":'H1\'deki alt dal haritasında temel parçacıklar ve temel kuvvetler yüksek enerji (parçacık) fiziğinin alanıydı (CERN, Higgs bozonu). Termodinamik ısı ve enerji dönüşümlerini, optik ışığı, katıhal fiziği kristal ve yarı iletkenleri inceler.'}]
QUIZ_L=[
 {"s":'Kuvvetin SI birimi ve kuvveti ölçmek için kullanılan araç aşağıdakilerin hangisinde doğru verilmiştir?',"o":['Newton (N); dinamometre','Kilogram (kg); eşit kollu terazi','Newton (N); eşit kollu terazi','Joule (J); dinamometre'],"a":0,"e":'Kuvvetin birimi newtondur ve yaylı kuvvet ölçer, yani dinamometreyle ölçülür. Kilogram kütle birimidir; eşit kollu terazi kütleleri karşılaştırır. Joule enerji birimidir.'},
 {"s":'Aşağıdakilerden hangisinde etki eden kuvvet bir <b>alan kuvvetidir</b>?',"o":['Elmanın daldan yere düşmesi','İpin kovayı yukarı doğru çekmesi','Masanın üstündeki kitabı yukarı itmesi','Fren balatasının jantı sıkıp yavaşlatması'],"a":0,"e":'Elmayı Dünya, aradaki boşluğa rağmen kütle çekimiyle çeker: alan kuvveti. İp gerilmesi, masanın normal kuvveti ve fren sürtünmesi ancak temas varken etki eder.'},
 {"s":'Doğadaki dört temel kuvvetin bağıl şiddetleri <b>büyükten küçüğe</b> doğru hangisinde doğru sıralanmıştır?',"o":['güçlü > elektromanyetik > zayıf > kütle çekim','kütle çekim > güçlü > elektromanyetik > zayıf','güçlü > zayıf > elektromanyetik > kütle çekim','elektromanyetik > güçlü > kütle çekim > zayıf'],"a":0,"e":'Güçlü çekirdek kuvveti en güçlü, kütle çekim açık ara en zayıftır. Gezegenleri yönettiği için kütle çekimi en güçlü sanmak tipik bir hatadır; büyük ölçekteki baskınlığı şiddetinden değil, hep çekmesinden ve toplanmasından gelir.'},
 {"s":'Bir cisme etki eden net kuvvet sıfırdır. Aşağıdakilerden hangisi <b>kesinlikle</b> doğrudur?',"o":['Cismin hareket durumu değişmez','Cisim kesinlikle durmaktadır','Cisme hiçbir kuvvet etki etmiyordur','Cisim yavaşlayarak durmaktadır'],"a":0,"e":'Net kuvvet sıfırsa cisim duruyorsa durur, hareket ediyorsa sabit hızla aynı doğrultuda gider. Durduğu kesin değildir (sabit hızlı bisiklet); birbirini dengeleyen kuvvetler olabilir (masadaki kitap); yavaşlama için net kuvvet gerekir.'},
 {"s":'Ölçüm aralığı 0–10 N olan bir dinamometrede 1 N\'luk kuvvet yayı 2 cm uzatıyor. Kancaya asılan bir cisim yayı 7 cm uzattığına göre cismin ağırlığı kaç N\'dur?',"o":['3,5 N','14 N','7 N','0,35 N'],"a":0,"e":'Uzama kuvvetle orantılı: 7 cm / (2 cm/N) = 3,5 N. 14 N çarpma ile bölmeyi karıştırmak, 7 N uzamayı kuvvet sanmaktır; 14 N ayrıca dinamometrenin aralığını da aşardı.'},
 {"tag":'bağlam',"s":'Kocaeli\'de bir okul şenliğindeki halat çekme yarışında doğu takımında 250 N, 230 N ve 220 N; batı takımında 340 N ve 320 N kuvvetle çeken öğrenciler var. Halata etki eden net kuvvet nedir?',"o":['40 N, doğuya','40 N, batıya','1360 N, doğuya','Sıfır'],"a":0,"e":'Doğu +: 250 + 230 + 220 = 700 N; batı: 340 + 320 = 660 N. Net: 700 − 660 = +40 N → 40 N doğuya. Kişi sayısı değil kuvvetlerin toplamı belirler; 1360 N ise zıt yönlü kuvvetleri de eklemektir.'},
 {"s":'Bir halkaya aynı anda 9 N doğuya ve 12 N kuzeye iki kuvvet etki ediyor. Halkayı dengede tutmak için uygulanması gereken üçüncü kuvvet hangisidir?',"o":['15 N, güneybatı tarafına','15 N, kuzeydoğu tarafına','21 N, güneybatı tarafına','3 N, güneybatı tarafına'],"a":0,"e":'İki kuvvetin net kuvveti √(9² + 12²) = 15 N, kuzeydoğu tarafına (9 doğu, 12 kuzey). Dengeleyici kuvvet bunun tam zıttı: 15 N, güneybatı tarafına (9 batı, 12 güney). 21 N büyüklükleri toplamak, kuzeydoğu ise net kuvvetin kendisidir.'},
 {"tag":'bağlam',"s":'İzmit sahil yolunda bir bisikletli düz yolda 7 m/s sabit hızla gidiyor. Yolun tekerleğe uyguladığı ileri yönlü itiş 40 N, hava direnci 28 N\'dur. Bisiklete harekete karşı yönde etki eden öbür dirençlerin toplamı kaç N\'dur?',"o":['12 N','68 N','Sıfır','40 N'],"a":0,"e":'Hız sabit → net kuvvet sıfır: 40 − 28 − F = 0 → F = 12 N. "Sıfır" cevabı hareket ettiği için ileri yönde net kuvvet olmalı sanmaktan değil, öbür dirençleri yok saymaktan gelir; 68 N ise ileri ve geri kuvvetleri toplamaktır.'},
 {"s":'Masanın üstünde duran bir kitabı masanın yukarı doğru itmesi (normal kuvvet) atom düzeyinde hangi temel kuvvetten kaynaklanır?',"o":['Elektromanyetik kuvvet','Kütle çekim kuvveti','Güçlü çekirdek kuvveti','Zayıf çekirdek kuvveti'],"a":0,"e":'Kitabın ve masanın yüzeyindeki atomların elektronları birbirini elektriksel olarak iter; tüm temas kuvvetleri böyledir. Kütle çekim kitabı aşağı çeken kuvvettir (ağırlık); güçlü ve zayıf kuvvetlerin menzili çekirdekle sınırlıdır.'},
 {"s":'Bir halkaya aynı düzlemde beş kuvvet etki ediyor ve halka dengede. Kuvvetlerden kuzeye yönelmiş 12 N\'luk olanı kaldırılırsa halkaya etki eden net kuvvet ne olur?',"o":['12 N, güneye','12 N, kuzeye','Sıfır; öbür kuvvetler dengeyi korur','Kalan dört kuvvetin büyüklükleri bilinmeden bulunamaz'],"a":0,"e":'Dengede kalan dört kuvvetin net kuvveti, kaldırılan kuvvetin tam zıttı olmalıydı: 12 N güneye. Kuvvet kaldırılınca geriye bu kalır. Öbür kuvvetleri tek tek bilmeye gerek yoktur; "kuzeye" cevabı kaldırılan kuvvetin kendisini yazmaktır.'},
 {"tag":'bağlam',"s":'Körfez\'deki bir limanda bir tanker, aynı noktaya bağlı iki halatla iki römorkör tarafından çekiliyor. Her halattaki kuvvet 20 kN ve halatlar arasındaki açı 120°. Tankeri yerinde tutmak için üçüncü bir römorkörün uygulaması gereken kuvvet hangisidir?',"o":['20 kN; iki halatın tam ortasındaki doğrultuda, ters yöne','40 kN; iki halatın tam ortasındaki doğrultuda, ters yöne','20√3 ≈ 34,6 kN; iki halatın tam ortasındaki doğrultuda, ters yöne','Sıfır; iki halat kuvveti birbirini zaten götürür'],"a":0,"e":'Eşit büyüklükte iki kuvvet arasında 120° varsa paralelkenar iki eşkenar üçgene ayrılır; net kuvvet açıortay doğrultusunda ve her bir kuvvete eşit: 20 kN. Dengeleyici kuvvet bunun zıttı. 40 kN aynı yönlü toplamak, 20√3 ise açıyı 60° ile karıştırmaktır; kuvvetler ancak 180°\'de birbirini götürür.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Dünya ve Ay elektrikçe yaklaşık nötrdür: her birindeki artı ve eksi yük miktarları neredeyse eşittir.<br>İzmit Körfezi\'nde deniz seviyesini günde iki kez yükseltip alçaltan gelgiti Ay\'ın kütle çekimi oluşturur. Temel kuvvetlerin en zayıfı olan kütle çekimin Dünya-Ay ölçeğinde belirleyici olmasının en iyi açıklaması hangisidir?',"o":['Kütle çekim yalnız çeker ve kütleyle birikir; nötr cisimlerde elektriksel etkiler birbirini götürür','Kütle çekim, yeterince uzak mesafelerde temel kuvvetlerin en güçlüsü hâline gelir ve öbürlerini bastırır','Kütle çekim kuvveti mesafe arttıkça azalmaz; bu yüzden gök cisimleri arasında baskındır','Elektromanyetik kuvvet yalnız atomların içinde etki eder, atomların dışına hiç ulaşmaz'],"a":0,"e":'Kütle hep pozitif ve kütle çekim hep çekici olduğu için her kilogram katkı yapar; nötr gök cisimlerinde artı ve eksi yüklerin etkileri birbirini götürür. Kütle çekim hiçbir mesafede en güçlü olmaz; elektromanyetik kuvvetin menzili sonsuzdur (atomun dışına da ulaşır). Kütle çekim de mesafe arttıkça azalır; baskınlığı azalmamasından değil, birikmesinden gelir.'},
 {"open":True,"s":'Bir öğrenci "Sabit hızla giden bir otomobile hareket yönünde bir net kuvvet etki ediyor olmalı; yoksa otomobil durur" diyor. Bu iddiayı net kuvvet ve denge kavramlarıyla değerlendir.',"ans":'İddia yanlıştır. Hızı sabit olan otomobilin hareket durumu değişmiyor, yani net kuvvet sıfırdır (denge). Motorun sağladığı ve yolun tekerleklere uyguladığı ileri itiş, hava direnci ve yuvarlanma direnci gibi geri yönlü kuvvetlerin toplamına eşittir. Otomobilin motor kapatılınca durmasının nedeni net kuvvetin "bitmesi" değil, dirençlerin artık dengelenmemesi ve net kuvvetin harekete zıt yönde olmasıdır.',"e":'Net kuvvet sıfır = hareket durumu değişmez; ileri itiş = dirençler toplamı; motor kapanınca net kuvvet geri yönde. Eylemsizlik kavramına değinmek artı puan.'},
 {"open":True,"s":'Bir halka üç iple çekiliyor: 12 N batıya, 5 N güneye ve bilinmeyen F₃. Halka dengede. F₃\'ün büyüklüğünü ve yönünü bul. Sonra 5 N\'luk ip koparsa halkaya etki eden net kuvvet ne olur?',"ans":'Doğu ve kuzey +: bilinen kuvvetler (−12, −5). Denge için F₃ = (12, 5): büyüklük √(144 + 25) = √169 = 13 N, kuzeydoğu tarafına (12 N doğu, 5 N kuzey). 5 N\'luk ip koparsa kalan kuvvetler (−12, 0) + (12, 5) = (0, 5): net kuvvet 5 N kuzeye, yani kopan kuvvetin tam zıttı.',"e":'Bileşenlerle denge (ΣFx = 0, ΣFy = 0), 5-12-13 üçgeni ile 13 N ve yön; "kuvvet kaldırma" ilkesiyle 5 N kuzey beklenir.'}]

# ---------- test yapı kontrolleri ----------
strip=lambda h:re.sub(r'<[^>]+>','',h)
mc=[q for q in QUIZ_L if not q.get('open')]
assert len(mc)==12 and len(QUIZ_L)==14 and len(MINI_L)==3
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc+MINI_L)
longest=sum(1 for q in mc if len(strip(q['o'][0]))>=max(len(strip(o)) for o in q['o'][1:]))
assert longest<=4, longest
assert 'F = m·a' not in SEC and 'F=m·a' not in SEC
print('doğru seçeneğin en uzun (ya da eşit) olduğu ÇS sayısı:',longest)

MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- yardımcılar --- */
function fmtN(v){if(Number.isInteger(v))return String(v).replace('-','−');const r=Math.round(v*100)/100;if(Number.isInteger(r))return String(r).replace('-','−');return r.toString().replace('.',',').replace('-','−');}
function cl(v){return Math.abs(v)<1e-9?0:v;}
function arrow(svg,x1,y1,x2,y2,col,w,dash){const L=Math.hypot(x2-x1,y2-y1);if(L<1){svg.appendChild(el('circle',{cx:x1,cy:y1,r:5,fill:col}));return;}const ux=(x2-x1)/L,uy=(y2-y1)/L,hl=Math.min(14,L*0.5);const bx=x2-ux*hl,by=y2-uy*hl;svg.appendChild(el('line',{x1,y1,x2:bx,y2:by,stroke:col,'stroke-width':w||4,'stroke-linecap':'round','stroke-dasharray':dash||'none'}));svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(bx-uy*hl*0.5)+' '+(by+ux*hl*0.5)+' L'+(bx+uy*hl*0.5)+' '+(by-ux*hl*0.5)+' Z',fill:col}));}
function grid(svg,cx,cy,step,w,h){const ln=css('--line'),ink=css('--ink');for(let x=cx%step;x<=w;x+=step)svg.appendChild(el('line',{x1:x,y1:0,x2:x,y2:h,stroke:ln}));for(let y=cy%step;y<=h;y+=step)svg.appendChild(el('line',{x1:0,y1:y,x2:w,y2:y,stroke:ln}));svg.appendChild(el('line',{x1:0,y1:cy,x2:w,y2:cy,stroke:ink,'stroke-width':1.5}));svg.appendChild(el('line',{x1:cx,y1:0,x2:cx,y2:h,stroke:ink,'stroke-width':1.5}));svg.appendChild(el('text',{x:w-6,y:cy-8,'font-size':'16','text-anchor':'end',fill:ink},'doğu →'));svg.appendChild(el('text',{x:cx+6,y:18,'font-size':'16',fill:ink},'↑ kuzey'));}
function tx(svg,p,t,c,opt){const H=(opt&&opt.H)||400;const o=Object.assign({x:Math.max(6,Math.min(p[0],714)),y:Math.max(16,Math.min(p[1],H-6)),'font-size':(opt&&opt.fs)||'19','font-weight':'700',fill:c},opt&&opt.a?{'text-anchor':opt.a}:{});svg.appendChild(el('text',o,t));}
function side(x,y){x=cl(x);y=cl(y);if(!x&&!y)return 'yön yok (sıfır)';const ew=x>0?'doğu':x<0?'batı':'',ns=y>0?'kuzey':y<0?'güney':'';if(!ns)return ew+'ya';if(!ew)return ns+'e';return ns+ew+' tarafına';}
function exactMag(R2){const R=Math.sqrt(R2);if(R<1e-9)return '0';const n=Math.round(R2);if(Math.abs(R2-n)<1e-6){const q=Math.round(Math.sqrt(n));if(q*q===n)return String(q);for(const p of [3,2]){if(n%p===0){const k=Math.round(Math.sqrt(n/p));if(k*k*p===n)return (k===1?'':k)+'√'+p+' ≈ '+fmtN(R);}}return '√'+n+' ≈ '+fmtN(R);}if(Math.abs(R-Math.round(R))<1e-9)return String(Math.round(R));return '≈ '+fmtN(R);}

/* --- Dinamometre simülatörü --- */
const DMS=[{max:5,cm:3,div:0.1,lab:1,ad:'0–5 N'},{max:10,cm:1.5,div:0.2,lab:2,ad:'0–10 N'},{max:20,cm:0.75,div:0.5,lab:5,ad:'0–20 N'}];
const DMO=[['ataş kutusu',0.3],['elma',1.5],['telefon',2],['ders kitabı',4],['su şişesi',10],['gizemli cisim',3.4]];
let DM=[];
function drawDM(){const k=+$('#dmSel').value,D=DMS[k],pull=+$('#dmPull').value;$('#dmPullo').value=fmtN(pull);
  const Wt=Math.round(DM.reduce((a,i)=>a+DMO[i][1],0)*100)/100,F=Math.round((Wt+pull)*100)/100,over=F>D.max+1e-9;
  const xcm=Math.min(F,D.max)*D.cm+(over?0.7:0),PX=18,Y0=60,XS=130,XR=200;
  const ink=css('--ink'),i2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),bad=css('--bad'),ln=css('--line'),ok=css('--ok');
  const svg=$('#dmSvg');svg.innerHTML='';
  svg.appendChild(el('rect',{x:60,y:0,width:200,height:12,fill:ln}));
  /* cetvel */
  svg.appendChild(el('rect',{x:XR,y:Y0-14,width:62,height:15*PX+28,rx:6,fill:css('--paper'),stroke:ink,'stroke-width':1.5}));
  const nT=Math.round(D.max/D.div);for(let n=0;n<=nT;n++){const v=n*D.div,y=Y0+v*D.cm*PX,maj=Math.abs(v/D.lab-Math.round(v/D.lab))<1e-6,half=!maj&&Math.abs(v*2/D.lab-Math.round(v*2/D.lab))<1e-6;
    svg.appendChild(el('line',{x1:XR,y1:y,x2:XR+(maj?20:half?13:8),y2:y,stroke:ink,'stroke-width':maj?2:1}));if(maj)svg.appendChild(el('text',{x:XR+24,y:y+5,'font-size':'15',fill:ink},fmtN(Math.round(v*10)/10)));}
  svg.appendChild(el('text',{x:XR+31,y:Y0-20,'font-size':'14','text-anchor':'middle',fill:i2},'N'));
  /* yay */
  const yp=Y0+xcm*PX;let d='M'+XS+' 12 L'+XS+' 24';const nz=16,top=24,len=yp-12-top;for(let i=1;i<=nz;i++){d+=' L'+(XS+(i%2?14:-14))+' '+(top+len*(i-0.5)/nz);}d+=' L'+XS+' '+(yp-12)+' L'+XS+' '+yp;
  svg.appendChild(el('path',{d,fill:'none',stroke:over?bad:nv,'stroke-width':3,'stroke-linejoin':'round'}));
  svg.appendChild(el('line',{x1:XS,y1:yp,x2:XR+2,y2:yp,stroke:over?bad:ok,'stroke-width':3}));svg.appendChild(el('path',{d:'M'+(XR+2)+' '+yp+' l-10 -6 v12 Z',fill:over?bad:ok}));
  /* kanca ve yük */
  svg.appendChild(el('line',{x1:XS,y1:yp,x2:XS,y2:yp+12,stroke:ink,'stroke-width':2.5}));svg.appendChild(el('path',{d:'M'+XS+' '+(yp+12)+' q-8 6 0 12',fill:'none',stroke:ink,'stroke-width':2.5}));
  if(DM.length){const by=yp+24;svg.appendChild(el('rect',{x:XS-55,y:by,width:110,height:30,rx:6,fill:css('--sky'),stroke:nv}));
    svg.appendChild(el('text',{x:XS,y:by+20,'text-anchor':'middle','font-size':'14',fill:ink},DM.length===1?DMO[DM[0]][0]:DM.length+' cisim'));}
  if(pull>0){const py=yp+(DM.length?58:26);arrow(svg,XS,py,XS,Math.min(py+20+pull*2.4,405),gd,4);tx(svg,[XS+12,Math.min(py+26,398)],'el: '+fmtN(pull)+' N',gd,{H:410,fs:'15'});}
  /* grafik */
  const gx0=420,gx1=700,gy0=360,gy1=60,FX=f=>gx0+f*(gx1-gx0)/25,UY=u=>gy0-u*(gy0-gy1)/18;
  svg.appendChild(el('line',{x1:gx0,y1:gy0,x2:gx1,y2:gy0,stroke:ink}));svg.appendChild(el('line',{x1:gx0,y1:gy0,x2:gx0,y2:gy1-10,stroke:ink}));
  for(let f=0;f<=25;f+=5){svg.appendChild(el('line',{x1:FX(f),y1:gy0,x2:FX(f),y2:gy0+5,stroke:ink}));svg.appendChild(el('text',{x:FX(f),y:gy0+20,'text-anchor':'middle','font-size':'13',fill:i2},f));}
  for(let u=0;u<=15;u+=5){svg.appendChild(el('line',{x1:gx0-5,y1:UY(u),x2:gx1,y2:UY(u),stroke:ln}));svg.appendChild(el('text',{x:gx0-8,y:UY(u)+4,'text-anchor':'end','font-size':'13',fill:i2},u));}
  svg.appendChild(el('text',{x:gx0+4,y:gy1-16,'font-size':'13',fill:i2},'uzama (cm) ↑'));svg.appendChild(el('text',{x:gx1,y:gy0+36,'text-anchor':'end','font-size':'13',fill:i2},'kuvvet (N) →'));
  DMS.forEach((E,j)=>{const on=j===k;svg.appendChild(el('line',{x1:FX(0),y1:UY(0),x2:FX(E.max),y2:UY(15),stroke:on?nv:ln,'stroke-width':on?3:2}));
    if(on){svg.appendChild(el('line',{x1:FX(E.max),y1:UY(15),x2:FX(Math.min(25,E.max*1.25)),y2:UY(16.2),stroke:bad,'stroke-width':2,'stroke-dasharray':'5 4'}));svg.appendChild(el('text',{x:Math.min(FX(E.max)+4,620),y:UY(15)-8,'font-size':'13',fill:bad},'aralık sonu'));}});
  svg.appendChild(el('circle',{cx:FX(Math.min(F,25)),cy:UY(xcm),r:7,fill:over?bad:ok,stroke:css('--paper'),'stroke-width':2}));
  /* okuma */
  const r=Math.round(F/D.div)*D.div,rd=fmtN(Math.round(r*100)/100),exact=Math.abs(r-F)<1e-9;
  let h='Asılı yük '+fmtN(Wt)+' N'+(DM.length>1?' ('+DM.map(i=>DMO[i][0]).join(' + ')+')':'')+' · elle çekme '+fmtN(pull)+' N → <b>toplam kuvvet '+fmtN(F)+' N</b><br>';
  if(over)h+='<span style="color:var(--bad)"><b>Ölçüm aralığı aşıldı!</b> '+D.ad+'\'luk dinamometre en çok '+D.max+' N ölçer; yay esneklik sınırını geçebilir, kalıcı olarak uzar. Daha büyük aralıklı dinamometre seç.</span>';
  else{h+='Uzama '+fmtN(Math.round(xcm*100)/100)+' cm (1 N → '+fmtN(D.cm)+' cm) · okunan değer: <b>'+(exact?'':'≈ ')+rd+' N</b> (en küçük bölme '+fmtN(D.div)+' N)';
    if(!exact)h+='<br><span style="color:var(--ink2);font-size:15px">İbre iki çizgi arasında; en yakın çizgi okundu. Daha küçük bölmeli (daha duyarlı) bir dinamometre daha kesin sonuç verir.</span>';
    else if(F>0&&k>0&&F<=DMS[k-1].max)h+='<br><span style="color:var(--ink2);font-size:15px">Bu kuvvet '+DMS[k-1].ad+'\'luk dinamometrenin aralığında da; orada yay daha çok uzar, ölçüm daha duyarlı olur.</span>';}
  $('#dmOut').innerHTML=h;}
$('#dmSel').addEventListener('input',drawDM);$('#dmPull').addEventListener('input',drawDM);
$$('[data-dm]').forEach(b=>b.onclick=()=>{if(DM.length<6)DM.push(+b.dataset.dm);drawDM();});
$('#dmClear').onclick=()=>{DM=[];$('#dmPull').value=0;drawDM();};

/* --- Net kuvvet ve hareket durumu --- */
let HD={x:150,v:3,t:0,run:false,raf:0,last:0,trail:[],mark:0};
function hdNet(){return +$('#hdF1').value - +$('#hdF2').value;}
function hdStep(dt){const n=hdNet();HD.v=Math.max(-8,Math.min(8,HD.v+n/40*dt));HD.x=((HD.x+HD.v*30*dt)%720+720)%720;HD.t+=dt;while(HD.t>=HD.mark-1e-9){HD.trail.push(HD.x);if(HD.trail.length>12)HD.trail.shift();HD.mark+=0.5;}}
function drawHD(){const F1=+$('#hdF1').value,F2=+$('#hdF2').value,n=F1-F2;$('#hdF1o').value=F1;$('#hdF2o').value=F2;
  const svg=$('#hdSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),sk=css('--sky');
  svg.appendChild(el('rect',{x:0,y:150,width:720,height:26,fill:sk}));svg.appendChild(el('line',{x1:0,y1:150,x2:720,y2:150,stroke:ink,'stroke-width':1.5}));
  svg.appendChild(el('text',{x:8,y:170,'font-size':'13',fill:i2},'sürtünmesiz buz'));
  HD.trail.forEach((x,i)=>svg.appendChild(el('circle',{cx:x,cy:200,r:5,fill:i2,opacity:0.35+0.65*(i+1)/HD.trail.length})));
  svg.appendChild(el('text',{x:712,y:224,'font-size':'13','text-anchor':'end',fill:i2},'● = 0,5 s aralıklı konum'));
  [HD.x,HD.x-720,HD.x+720].forEach(cx=>{if(cx<-80||cx>800)return;svg.appendChild(el('rect',{x:cx-34,y:112,width:68,height:38,rx:6,fill:nv,opacity:.85}));
    if(F1>0)arrow(svg,cx+34,131,cx+34+F1*2.4,131,gd,4);if(F2>0)arrow(svg,cx-34,131,cx-34-F2*2.4,131,gd,4);
    if(n)arrow(svg,cx,72,cx+n*2.4,72,ok,5);});
  const cx=HD.x;if(F1>0)tx(svg,[Math.min(cx+40,640),108],'F₁ = '+F1+' N',gd,{H:230,fs:'15'});if(F2>0)tx(svg,[Math.max(cx-40,80),108],'F₂ = '+F2+' N',gd,{H:230,fs:'15',a:'end'});
  tx(svg,[cx+(n>0?8:n<0?-8:0),56],n?'net '+Math.abs(n)+' N':'net kuvvet = 0',ok,{H:230,fs:'16',a:n>0?'start':n<0?'end':'middle'});
  const v=Math.round(HD.v*10)/10,vs=Math.abs(v)<0.05?'0 (duruyor)':fmtN(Math.abs(v))+' m/s '+(v>0?'sağa':'sola');let vd;
  if(!n)vd=Math.abs(HD.v)<1e-9?'<b>Denge:</b> net kuvvet sıfır ve kızak duruyor: durmaya devam eder.':'<b>Denge:</b> net kuvvet sıfır ama kızak hareketli! Hızı sabit, izler eşit aralıklı.';
  else if(Math.abs(HD.v)<1e-9||n*HD.v>0)vd='Net kuvvet '+(n>0?'sağa':'sola')+(Math.abs(HD.v)<1e-9?': duran kızak o yönde harekete geçer.':', hareketle aynı yönde: hız <b>artıyor</b>, izler açılıyor.');
  else vd='Net kuvvet harekete zıt: hız <b>azalıyor</b>, izler sıklaşıyor. Hız sıfıra inince kızak geri dönüp ters yönde hızlanır.';
  $('#hdOut').innerHTML='t = '+fmtN(Math.round(HD.t*10)/10)+' s · hız: <b>'+vs+'</b> · net kuvvet: '+(n?Math.abs(n)+' N '+(n>0?'sağa':'sola'):'0')+'<br><span style="font-size:15px">'+vd+'</span>';}
function hdStop(){HD.run=false;cancelAnimationFrame(HD.raf);$('#hdGo').textContent='▶ Başlat';}
function hdReset(){hdStop();HD={x:150,v:+$('#hdV0').value,t:0,run:false,raf:0,last:0,trail:[],mark:0};hdStep(0);drawHD();}
function hdLoop(ts){if(!HD.run)return;const dt=Math.min(0.05,Math.max(0,(ts-HD.last)/1000));HD.last=ts;hdStep(dt);drawHD();if(HD.t>60){hdStop();return;}HD.raf=requestAnimationFrame(hdLoop);}
function hdAdvance(s){for(let i=0;i<s*20;i++)hdStep(0.05);drawHD();}
$('#hdGo').onclick=()=>{if(HD.run){hdStop();return;}if(!motionOn()){hdAdvance(1);return;}HD.run=true;$('#hdGo').textContent='⏸ Durdur';HD.last=performance.now();HD.raf=requestAnimationFrame(hdLoop);};
$('#hdStep').onclick=()=>{hdStop();hdAdvance(1);};
$('#hdReset').onclick=hdReset;$('#hdV0').addEventListener('input',hdReset);
['#hdF1','#hdF2'].forEach(s=>$(s).addEventListener('input',drawHD));

/* --- Net kuvvet hesaplayıcı --- */
const NKP=[{f:[[3,0],[4,90]],t:'3-4-5: dik iki kuvvetin net kuvveti 5 N; büyüklüklerin toplamı (7 N) değil.'},
 {f:[[8,0],[5,180],[3,180]],t:'Halat çekme: aynı doğrultuda işaretli toplam 8 − 5 − 3 = 0. Halat duruyorsa durur, kayıyorsa sabit hızla kayar.'},
 {f:[[6,90],[6,210],[6,330]],t:'Aralarında 120° olan üç eşit kuvvet: uç uca eşkenar üçgen, net kuvvet sıfır.'},
 {f:[[10,0],[10,60]],t:'Eşit iki kuvvet, aralarında 60°: net 10√3 ≈ 17,3 N, açıortay doğrultusunda (doğudan 30°).'},
 {f:[[8,270],[4,150],[4*Math.sqrt(3),60,'4√3']],t:'Asılı tabela: 8 N ağırlık; yatayla 30° ve 60° yapan iki ip (birbirine dik). Daha dik olan ip 4√3 ≈ 6,93 N, yatık ip 4 N çeker: net kuvvet sıfır.'},
 {f:[[6,0],[6,120]],t:'Görev: F₃\'ün büyüklüğünü ve yönünü seçerek net kuvveti sıfırla. İpucu: önce F₁ + F₂\'yi bul (eşit iki kuvvet, 120°).',task:1}];
let NK=[{m:6,a:0,l:null},{m:8,a:90,l:null},{m:0,a:0,l:null},{m:0,a:0,l:null}],NKT=null;
function nkC(f){const r=f.a*Math.PI/180;return [cl(f.m*Math.cos(r)),cl(f.m*Math.sin(r))];}
function cCode(c){const a=Math.abs(c);if(a<1e-9)return '0';if(Math.abs(a-1)<1e-9)return '1';if(Math.abs(a-0.5)<1e-9)return 'h';if(Math.abs(a-Math.SQRT1_2)<1e-9)return 'r2';return 'r3';}
function apx(v,s){s=s||'';return Math.abs(v-Math.round(v))<1e-9?s+Math.round(v):'≈ '+s+fmtN(v);}
function compStr(f,c){const code=cCode(c);if(code==='0'||!f.m)return '0';const s=c<0?'−':'+',v=Math.abs(f.m*c);if(code==='1')return s+(f.l||fmtN(f.m));if(f.l)return apx(v,s);if(code==='h')return s+fmtN(f.m/2);const k=f.m/2;return s+(k===1?'':fmtN(k))+(code==='r2'?'√2':'√3')+' ≈ '+s+fmtN(v);}
function nkDraw(){NK.forEach((f,i)=>{$('#nkm'+i+'o').value=f.l||fmtN(f.m);});
  const cs=NK.map(nkC),sx=cl(cs.reduce((a,c)=>a+c[0],0)),sy=cl(cs.reduce((a,c)=>a+c[1],0)),R2=sx*sx+sy*sy,zero=Math.sqrt(R2)<1e-9;
  const mode=$('#nkMode').value,eq=$('#nkEq').checked,cols=[css('--navy2'),css('--gold'),css('--tip'),css('--ink2')],ok=css('--ok'),bad=css('--bad');
  let pts=[[sx,sy]],acc=[0,0];cs.forEach(c=>{pts.push(c);acc=[acc[0]+c[0],acc[1]+c[1]];pts.push(acc.slice());});
  let mx=1,my=1;pts.forEach(p=>{mx=Math.max(mx,Math.abs(p[0]));my=Math.max(my,Math.abs(p[1]));});
  const s=Math.min(14,320/mx,170/my),g=s>=7?s:s*5,X=360,Y=200,P=(x,y)=>[X+x*s,Y-y*s];
  const svg=$('#nkSvg');svg.innerHTML='';grid(svg,X,Y,g,720,400);
  let cur=[0,0];NK.forEach((f,i)=>{if(!f.m)return;const c=cs[i];const A=mode==='p'?P(cur[0],cur[1]):P(0,0),B=mode==='p'?P(cur[0]+c[0],cur[1]+c[1]):P(c[0],c[1]);
    arrow(svg,A[0],A[1],B[0],B[1],cols[i],4);tx(svg,[(A[0]+B[0])/2+(c[1]>=0?8:-8)*(c[0]>=0?1:-1),(A[1]+B[1])/2-6],'F'+'₁₂₃₄'[i],cols[i],{fs:'17'});if(mode==='p')cur=[cur[0]+c[0],cur[1]+c[1]];});
  const O=P(0,0);if(!zero){const E=P(sx,sy);arrow(svg,O[0],O[1],E[0],E[1],ok,5,mode==='p'?'8 5':'none');tx(svg,[E[0]+8,E[1]+(sy>=0?-8:20)],'net',ok);
    if(eq){const Q=P(-sx,-sy);arrow(svg,O[0],O[1],Q[0],Q[1],bad,3,'6 4');tx(svg,[Q[0]+8,Q[1]+(sy<=0?-8:20)],'dengeleyici',bad,{fs:'15'});}}
  else{svg.appendChild(el('circle',{cx:O[0],cy:O[1],r:8,fill:ok}));tx(svg,[O[0]+12,O[1]+24],'net kuvvet = 0',ok);}
  let h=NK.map((f,i)=>f.m?'F'+'₁₂₃₄'[i]+' = '+(f.l||fmtN(f.m))+' N, '+f.a+'° → F<sub>x</sub> = '+compStr(f,Math.cos(f.a*Math.PI/180))+', F<sub>y</sub> = '+compStr(f,Math.sin(f.a*Math.PI/180)):'').filter(Boolean).join('<br>');
  const tot=NK.reduce((a,f)=>a+f.m,0);
  h+='<br><b>ΣF<sub>x</sub> = '+(sx?apx(Math.abs(sx),sx<0?'−':''):'0')+' N, ΣF<sub>y</sub> = '+(sy?apx(Math.abs(sy),sy<0?'−':''):'0')+' N</b>';
  if(zero)h+=' → <b style="color:var(--ok)">F<sub>net</sub> = 0: denge.</b> Duruyorsa durur, hareketliyse sabit hızla gider.'+(mode==='p'?' Uç uca oklar kapalı çokgen oluşturdu.':'');
  else{let dg=Math.atan2(sy,sx)*180/Math.PI;dg=(dg+360)%360;const near=[0,30,45,60,90,120,135,150,180,210,225,240,270,300,315,330].find(a=>Math.abs(a-dg)<1e-6);
    h+=' → <b>|F⃗<sub>net</sub>| = '+exactMag(R2)+' N</b>, '+side(sx,sy)+(near!=null&&near%90?' (doğudan '+near+'°)':'')+'<br><span style="font-size:15px;color:var(--ink2)">Büyüklükler toplamı '+fmtN(Math.round(tot*100)/100)+' N; net kuvvet '+(Math.abs(Math.sqrt(R2)-tot)<1e-6?'buna eşit: hepsi aynı yönde.':'bundan küçük: farklı yönlü bileşenler birbirini kısmen götürüyor.')+(eq?' Kırmızı kesikli ok dengeleyici kuvvet: '+exactMag(R2)+' N, '+side(-sx,-sy)+'.':'')+(g!==s?' (Izgara: 1 kare = 5 N)':' (Izgara: 1 kare = 1 N)')+'</span>';}
  if(NKT){h+='<br><span style="font-size:15px">'+NKT.t+'</span>';if(NKT.task&&zero&&NK[2].m)h+=' <b style="color:var(--ok)">✔ Görev tamam: F₃ = 6 N, 240°; F₁ + F₂\'nin tam zıttı.</b>';}
  $('#nkOut').innerHTML=h;}
for(let i=0;i<4;i++){$('#nkm'+i).addEventListener('input',()=>{NK[i].m=+$('#nkm'+i).value;NK[i].l=null;nkDraw();});$('#nka'+i).addEventListener('input',()=>{NK[i].a=+$('#nka'+i).value;nkDraw();});}
['#nkMode','#nkEq'].forEach(s=>$(s).addEventListener('input',nkDraw));$('#nkEq').addEventListener('change',nkDraw);
$$('[data-nk]').forEach(b=>b.onclick=()=>{const p=NKP[+b.dataset.nk];NKT=p;NK=[0,1,2,3].map(i=>{const f=p.f[i];return f?{m:f[0],a:f[1],l:f[2]||null}:{m:0,a:0,l:null};});
  NK.forEach((f,i)=>{$('#nkm'+i).value=f.m;$('#nka'+i).value=f.a;});if(p.task)$('#nkMode').value='p';nkDraw();});

/* --- Temel kuvvetler ölçek çubuğu --- */
const TKF=[{ad:'Güçlü çekirdek kuvveti',e:0,c:'--bad',k:'kuarklar; proton ve nötronlar',m:'≈ 10⁻¹⁵ m (çekirdek boyu)',y:'proton ve nötronları çekirdekte bir arada tutar',n:'atom çekirdeği; Güneş\'in ve nükleer santrallerin enerjisi',t:'gluon'},
 {ad:'Elektromanyetik kuvvet',e:-2,c:'--navy2',k:'elektrik yükleri',m:'sonsuz (uzaklıkla azalır)',y:'çeker de iter de (zıt yükler çeker, aynı yükler iter)',n:'atom ve molekül bağları, ışık, mıknatıs, sürtünme, gerilme, normal kuvvet',t:'foton'},
 {ad:'Zayıf çekirdek kuvveti',e:-6,c:'--tip',k:'kuarklar, elektron, nötrino',m:'≈ 10⁻¹⁸ m',y:'parçacığın türünü değiştirir (nötron → proton)',n:'beta bozunması, karbon-14 tarihleme, Güneş\'te füzyonun ilk adımı',t:'W ve Z bozonları'},
 {ad:'Kütle çekim kuvveti',e:-38,c:'--ok',k:'kütle',m:'sonsuz (uzaklıkla azalır)',y:'yalnız çeker',n:'ağırlık, gelgit, gezegen yörüngeleri, galaksiler',t:'graviton (öngörülüyor, gözlenmedi)'}];
const TKS=[{ad:'çekirdek (≈ 10⁻¹⁵ m)',d:[0,2],t:'Güçlü kuvvet, protonların elektriksel itmesini yenip çekirdeği tutar; zayıf kuvvet bozunmalarda devreye girer. Kütle çekim burada yok sayılacak kadar küçük.'},
 {ad:'atom ve molekül (≈ 10⁻¹⁰ m)',d:[1],t:'Güçlü ve zayıf kuvvetin menzili bitti. Elektronu çekirdeğe, atomları birbirine bağlayan elektromanyetik kuvvet: kimyanın kuvveti.'},
 {ad:'günlük yaşam (≈ 1 m)',d:[1,3],t:'İtme, gerilme, sürtünme, normal kuvvet: hepsi atomlar arası elektromanyetik. Ağırlık ise kütle çekim; Dünya devasa olduğu için hissedilir.'},
 {ad:'Dünya-Ay (≈ 4×10⁸ m)',d:[3],t:'Gök cisimleri elektrikçe yaklaşık nötr: elektriksel çekme ve itmeler birbirini götürür. Kütle hep pozitif, çekim hep toplanır: Ay\'ı yörüngede tutan, gelgiti yapan kütle çekim.'},
 {ad:'galaksi (≈ 10²¹ m)',d:[3],t:'Yıldızları galaksi içinde, galaksileri kümelerde tutan yalnız kütle çekim. Evrenin büyük ölçekli yapısı en zayıf kuvvetin eseri.'}];
let TK=1;
function supN(n){const m={'-':'⁻','0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹'};return '10'+String(n).split('').map(c=>m[c]).join('');}
function drawTK(){const sc=TKS[+$('#tkS').value];$('#tkSo').value=sc.ad;const svg=$('#tkSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line');
  const x0=40,x1=690,X=e=>x0+(e+40)*(x1-x0)/40,ay=262;
  svg.appendChild(el('line',{x1:x0,y1:ay,x2:x1,y2:ay,stroke:ink,'stroke-width':1.5}));
  for(let e=-40;e<=0;e+=1){const maj=e%5===0;svg.appendChild(el('line',{x1:X(e),y1:ay-(maj?7:3),x2:X(e),y2:ay+(maj?7:3),stroke:maj?ink:ln}));if(maj&&e%10===0)svg.appendChild(el('text',{x:X(e),y:ay+26,'text-anchor':'middle','font-size':'15',fill:i2},supN(e)));}
  svg.appendChild(el('text',{x:x0,y:314,'font-size':'13',fill:i2},'bağıl şiddet (logaritmik: her çentik 10 kat)'));
  TKF.forEach((f,i)=>{const y=14+i*60,dom=sc.d.includes(i),sel=i===TK,col=css(f.c);
    svg.appendChild(el('rect',{x:x0,y,width:Math.max(6,X(f.e)-x0),height:34,rx:5,fill:col,opacity:sel?0.95:0.55,stroke:dom?ink:'none','stroke-width':dom?3:0}));
    const lx=X(f.e)+8,inside=lx>560;svg.appendChild(el('text',{x:inside?X(f.e)-8:lx,y:y+23,'text-anchor':inside?'end':'start','font-size':'15','font-weight':sel?'700':'400',fill:inside?'#fff':ink},f.ad+' · '+(f.e?'≈ '+supN(f.e):'1')+(dom?'  ★':'')));});
  const f=TKF[TK],r=f.e+38;
  $('#tkOut').innerHTML='<b>'+f.ad+'</b>: kaynağı '+f.k+' · menzil '+f.m+' · '+f.y+' · belirleyici olduğu yerler: '+f.n+' · taşıyıcı parçacık: '+f.t+'<br>Kütle çekime göre '+(r?'yaklaşık <b>'+supN(r)+' kat</b> güçlü':'<b>kendisi</b> (en zayıf)')+(TK===2?' (zayıf kuvvetin değeri kaynağa göre 10⁻⁵ – 10⁻¹³ arası verilir)':'')+'.<br><span style="font-size:15px">Ölçek: <b>'+sc.ad+'</b> · ★ = bu ölçekte belirleyici. '+sc.t+'</span>';}
$$('[data-tk]').forEach(b=>b.onclick=()=>{TK=+b.dataset.tk;drawTK();});$('#tkS').addEventListener('input',drawTK);

/* --- Kuvvet dedektifi --- */
const KO=['Alan kuvveti · kütle çekim','Alan kuvveti · elektromanyetik','Temas kuvveti · elektromanyetik kökenli','Temas kuvveti · kütle çekim kökenli'];
const KT=['Güçlü çekirdek kuvveti','Elektromanyetik kuvvet','Zayıf çekirdek kuvveti','Kütle çekim kuvveti'];
const KDQ=[{s:'Olgun bir elma daldan kopup yere düşüyor. Elmayı aşağı çeken kuvvet?',o:KO,a:0,e:'Dünya elmayı aradaki boşluğa rağmen çeker: alan kuvveti, kütle çekim (ağırlık).'},
 {s:'Buzdolabı mıknatısı, birkaç milimetre uzaktaki bir ataşı dokunmadan kendine çekiyor.',o:KO,a:1,e:'Manyetik kuvvet temas gerektirmez: alan kuvveti. Manyetizma, elektromanyetik temel kuvvetin bir görünümüdür.'},
 {s:'Kuyudaki kovayı yukarı çeken ipin uyguladığı kuvvet (gerilme).',o:KO,a:2,e:'İp ancak kovaya bağlıyken çeker: temas. İpin gerilmesi, ip moleküllerinin birbirini elektriksel olarak tutmasından gelir.'},
 {s:'Masa, üstündeki kitabı yukarı doğru itiyor (normal kuvvet).',o:KO,a:2,e:'Kitap ve masanın yüzeyindeki elektronlar birbirini iter: temas kuvveti, elektromanyetik kökenli. "Kütle çekim kökenli temas kuvveti" diye bir şey yoktur.'},
 {s:'Saça sürtülen bir balon, duvara yaklaştırınca duvara yapışıp kalıyor.',o:KO,a:1,e:'Sürtünmeyle yüklenen balon, duvardaki yükleri etkileyip onları çeker: elektriksel alan kuvveti.'},
 {s:'İzmit Körfezi\'nde deniz seviyesi günde iki kez yükselip alçalıyor (gelgit).',o:KO,a:0,e:'Gelgiti Ay\'ın (ve Güneş\'in) kütle çekimi oluşturur; yüz binlerce kilometre uzaktan etki eden bir alan kuvveti.'},
 {s:'Bisiklet freninde balata jantı sıkıyor ve tekerlek yavaşlıyor (sürtünme).',o:KO,a:2,e:'Sürtünme, temas eden yüzeylerin atomları arasındaki elektromanyetik etkileşimlerden doğar.'},
 {s:'Atom çekirdeğinde birbirini elektriksel olarak iten protonlar çekirdekten fırlamıyor. Onları tutan kuvvet?',o:KT,a:0,e:'Güçlü çekirdek kuvveti, çekirdek boyutundaki uzaklıklarda elektriksel itmeden güçlüdür ve proton-nötronları bir arada tutar.'},
 {s:'Karbon-14 çekirdeğinde bir nötron protona dönüşüyor ve bir elektron fırlıyor (beta bozunması). Sorumlu kuvvet?',o:KT,a:2,e:'Parçacığın türünü değiştiren tek temel kuvvet zayıf çekirdek kuvvetidir. Arkeolojideki karbon-14 tarihlemesi bu bozunmaya dayanır.'},
 {s:'Elektronları atom çekirdeğinin çevresinde tutan kuvvet?',o:KT,a:1,e:'Eksi yüklü elektronlar ile artı yüklü çekirdek arasındaki elektriksel çekim: elektromanyetik kuvvet. Kimyasal bağların da kaynağı.'}];
let KD={i:0,s:0,log:[]};
function drawKD(){const box=$('#kdGame');if(KD.i>=KDQ.length){box.innerHTML='<div class="readout">Puan: '+KD.s+' / '+KDQ.length+'</div>'+KD.log.map(l=>'<div class="q '+(l.ok?'right':'wrong')+'"><div class="stem">'+l.q+'</div><div class="fb">'+(l.ok?'✔ ':'✘ Doğru: <b>'+l.d+'</b> · ')+l.e+'</div></div>').join('');return;}
  const q=KDQ[KD.i];box.innerHTML='<div class="readout">'+(KD.i+1)+' / '+KDQ.length+' · Puan '+KD.s+'</div><div class="q"><div class="stem">'+q.s+'</div><div class="ctrl">'+q.o.map((o,j)=>'<button class="btn alt" data-kd="'+j+'">'+o+'</button>').join('')+'</div><div class="fb" id="kdFb"></div></div>';
  box.querySelectorAll('[data-kd]').forEach(b=>b.onclick=()=>{const ok=+b.dataset.kd===q.a;if(ok)KD.s++;KD.log.push({q:q.s,ok,d:q.o[q.a],e:q.e});box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-kd]').forEach(x=>x.disabled=true);$('#kdFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğru: <b>'+q.o[q.a]+'</b>. ')+q.e+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="kdNext">Sonraki →</button>';$('#kdNext').onclick=()=>{KD.i++;drawKD();};});}
$('#kdReset').onclick=()=>{KD={i:0,s:0,log:[]};drawKD();};
function stopAll(){if(typeof HD!=='undefined'&&HD.run)hdStop();}
"""
build({'TITLE':'Fizik 9 · Hafta 5 · Kuvvet ve Doğadaki Temel Kuvvetler','CRUMB':'Fizik · Ünite 2 Kuvvet ve Hareket · Hafta 5','SUBTITLE':'Kuvvet ve ölçülmesi, temas ve alan kuvvetleri, dört temel kuvvet, net kuvvet ve denge','PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Ünite 2 · Hafta 5','KEY':'ah9-fiz-h05','PACKAGE':'Fizik 9 · Ünite 2 · Hafta 5 · Kuvvet ve doğadaki temel kuvvetler','PAKET':'fiz-h05','HAFTA':'5','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawDM();hdReset();nkDraw();drawTK();drawKD();'},'fiz-h05.html')
