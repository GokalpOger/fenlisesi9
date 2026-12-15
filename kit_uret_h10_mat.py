import json, os, re, html as _html
from fractions import Fraction as Fr
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---------------- Statik grafik (SVG) ----------------
def fmt(v):
    v=Fr(v).limit_denominator(1000)
    s=str(int(v)) if v.denominator==1 else ('%g'%float(v))
    return s.replace('.',',').replace('-','−')
STY={'ref':'stroke:var(--ink2);stroke-width:2;stroke-dasharray:6 5',
     'a':'stroke:var(--gold);stroke-width:2.5;stroke-dasharray:3 3',
     'b':'stroke:var(--ok);stroke-width:2.5;stroke-dasharray:3 3',
     'main':'stroke:var(--navy2);stroke-width:3.5;stroke-linecap:round'}
COL={'ref':'var(--ink2)','a':'var(--gold)','b':'var(--ok)','main':'var(--navy2)'}
def gsvg(lines,xr,yr,pts=(),label='Grafik',W=300,H=240):
    """lines: (x0,y0,x1,y1,tür,etiket,etiket_x,etiket_y)"""
    L,R,T,B=30,10,14,26
    X=lambda x:L+(Fr(x)-xr[0])/(xr[1]-xr[0])*(W-L-R)
    Y=lambda y:H-B-(Fr(y)-yr[0])/(yr[1]-yr[0])*(H-T-B)
    f=lambda v:'%.1f'%float(v)
    o=['<svg viewBox="0 0 %d %d" width="%d" style="max-width:100%%;height:auto;display:block;margin:8px 0" role="img" aria-label="%s">'%(W,H,W,label)]
    for x in range(xr[0],xr[1]+1):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--line);stroke-width:1"/>'%(f(X(x)),f(Y(yr[0])),f(X(x)),f(Y(yr[1]))))
        if x%2==0: o.append('<text x="%s" y="%s" text-anchor="middle" style="fill:var(--ink2);font-size:11px">%s</text>'%(f(X(x)),f(H-B+15),fmt(x)))
    for y in range(yr[0],yr[1]+1):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--line);stroke-width:1"/>'%(f(X(xr[0])),f(Y(y)),f(X(xr[1])),f(Y(y))))
        if y%2==0 and y!=0: o.append('<text x="%s" y="%s" text-anchor="end" style="fill:var(--ink2);font-size:11px">%s</text>'%(f(L-4),f(Y(y)+4),fmt(y)))
    o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--ink);stroke-width:1.6"/>'%(f(X(xr[0])),f(Y(0)),f(X(xr[1])),f(Y(0))))
    o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--ink);stroke-width:1.6"/>'%(f(X(0)),f(Y(yr[0])),f(X(0)),f(Y(yr[1]))))
    for (x0,y0,x1,y1,k,lab,lx,ly) in lines:
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="%s"/>'%(f(X(x0)),f(Y(y0)),f(X(x1)),f(Y(y1)),STY[k]))
        if lab: o.append('<text x="%s" y="%s" style="fill:%s;font-size:12px;font-weight:700;paint-order:stroke;stroke:var(--bg);stroke-width:3px">%s</text>'%(f(X(lx)),f(Y(ly)),COL[k],lab))
    for (x,y,lab) in pts:
        o.append('<circle cx="%s" cy="%s" r="4.5" style="fill:var(--gold);stroke:var(--paper);stroke-width:1.5"/>'%(f(X(x)),f(Y(y))))
        if lab: o.append('<text x="%s" y="%s" style="fill:var(--ink);font-size:11px;font-weight:700;paint-order:stroke;stroke:var(--bg);stroke-width:3px">%s</text>'%(f(X(x)+6),f(Y(y)+14),lab))
    o.append('</svg>')
    return ''.join(o)

FR=lambda a,b:'<span class="frac"><span>%s</span><span>%s</span></span>'%(a,b)
FIG_REF=gsvg([(-4,-4,4,4,'main','y = x',Fr(3,2),Fr(-1,2))],(-4,4),(-4,4),pts=[(-2,-2,'(−2, −2)'),(0,0,''),(3,3,'(3, 3)')],label='Referans fonksiyon y = x')
FIG_STEP=gsvg([(-4,-4,4,4,'ref','y = x',-4,Fr(-7,2)),(-2,-4,2,4,'a','2x',Fr(-17,10),Fr(7,2)),(0,-4,4,4,'b','2(x − 2)',Fr(41,20),Fr(-7,2)),(Fr(-1,2),-4,Fr(7,2),4,'main','2(x − 2) + 1',Fr(1,4),Fr(5,2))],(-4,4),(-4,4),pts=[(2,1,'(2, 1)')],label='y = x, y = 2x, y = 2(x − 2) ve y = 2(x − 2) + 1')

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Bir doğrudan bütün doğrulara: referans fonksiyon f(x) = x</h1>
  <p class="lead">8. sınıftan beri doğru grafikleri çiziyorsun; 5. ve 6. haftada f(x) = ax + b'nin eğimini, eksen kesişimlerini ve artan-azalan davranışını okudun. Bu hafta bütün bu doğruları tek bir "ana doğrunun", <b>f(x) = x</b> referans fonksiyonunun kopyaları olarak göreceğiz: onu dikey olarak uzatıp sıkıştırarak, x eksenine göre yansıtarak ve öteleyerek her doğrusal fonksiyonu elde edebiliriz. 7. haftada |x|'in V'sini nasıl taşıdıysak aynı mantık.</p>
  <div class="card">
    <p>Bir fonksiyonun <b>nitel özellikleri</b>, onun sayıları değil davranışı hakkında söylediklerimizdir: nerede tanımlı, hangi değerleri alıyor, nerede pozitif, artıyor mu, en büyük ve en küçük değeri var mı, farklı girdilere farklı çıktılar veriyor mu? Bu hafta bu soruları önce f(x) = x için cevaplayacak, sonra g(x) = a · f(x − r) + k biçimindeki her fonksiyona taşıyacağız. Bazı cevapları grafikte <b>doğrulayacak</b>, en önemlilerini ise geçen haftanın "her" ve "bazı" diliyle yazıp cebirle <b>ispatlayacağız</b>: "Her a &gt; 0 için g artandır" gibi. Son olarak, bir kısmı sabit bir kısmı doğrusal olan <b>parçalı</b> bir fonksiyonla, ısıtılan buzun sıcaklığıyla, bu özelliklerin gerçek bir veride ne anlattığını göreceğiz.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Mutfakta derin dondurucudan çıkmış −20 °C'deki buz, bir tencerede sabit ateşte ısıtılıyor ve sıcaklık her dakika ölçülüyor. Termometre önce düzenli olarak yükseliyor, 0 °C'ye gelince uzun bir süre hiç kıpırdamıyor, sonra yine düzenli olarak ama öncekinden daha yavaş yükseliyor. Bu sıcaklık–zaman grafiğini tek bir ax + b ile yazabilir misin? Her parçası y = x doğrusunun hangi dönüşümü? Termometre 0 °C'yi gösteriyorsa buzun ısıtılmaya başlamasından bu yana kaç dakika geçtiğini kesin olarak söyleyebilir misin? 3. sekmeyi bitirdiğinde kendin bulacaksın; tam çözüm 4. sekmede.</div>
  <div class="box def"><div class="t">Program çıktıları</div><b>MAT.9.2.1</b> Gerçek sayılarda f(x) = x şeklinde tanımlı doğrusal referans fonksiyonun nitel özellikleri ile bu fonksiyondan türetilen g(x) = a · f(x ± r) ± k (a, r, k ∈ ℝ, a ≠ 0) doğrusal fonksiyonların nitel özelliklerine ilişkin matematiksel muhakeme yapabilme<p style="margin:6px 0 0;font-size:15px">Bu hafta öne çıkan adımlar: referans fonksiyonun nitel özelliklerini temsillerle belirleme · referans fonksiyonu grafik ve cebirsel işlemlerle diğer doğrusal fonksiyonlara dönüştürme · grafik ve cebirsel temsil arasındaki ilişkiyi ifade etme · önermeleri sözel ve sembolik dille sunma, grafikle doğrulama ya da cebirle ispatlama · doğrulama ve ispat yöntemlerinin kullanışlılığını değerlendirme.</p></div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (Tema 2 · Nicelikler ve Değişimler · 6 ders saati)</div>f(x) = x referans fonksiyonunun tanım kümesini, görüntü kümesini, işaretini, artanlığını, en büyük-en küçük değerini, sıfırını ve bire birliğini tablo, grafik ve cebirle belirlemek · a ile dikey uzama, sıkışma ve x eksenine göre yansımayı; r ile yatay, k ile dikey ötelemeyi grafikte ve cebirde göstermek · g(x) = a(x − r) + k biçimini ax + b biçimine getirmek ve tersini yapmak · a = 0 durumunu sabit fonksiyon olarak ayrı ele almak · sıfırı x = −b/a ile bulup işaret tablosu yapmak · "her a &gt; 0 için g artandır" ve "a ≠ 0 iken g bire birdir" önermelerini ispatlamak · kapalı, açık ve yarı açık aralıklarda en büyük ve en küçük değeri bulmak, açık aralıkta neden olmayabileceğini açıklamak · parçalı gösterimli bir fonksiyonun (ısıtılan buz) nitel özelliklerini yorumlamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan (H9): "her", "bazı" ve karşı örnek</b><p>"Her" ile başlayan bir önerme, birkaç örnekte doğru çıkmasıyla kanıtlanmış olmaz; tek bir karşı örnek onu çürütür. "Bazı" ile başlayan bir önerme için tek bir örnek yeter. "x₁ &lt; x₂ ise g(x₁) &lt; g(x₂)" gibi "ise" ile kurulan önermeleri de geçen hafta gördün. Bu hafta "Her a &gt; 0 için g artandır" önermesini bu dille yazıp örnekle değil, <b>keyfî</b> x₁ ve x₂ ile ispatlayacağız.</p></div>
    <div class="card"><b>2 hafta önce (H8): eşitsizlik ve aralık</b><p>−2x + 6 &gt; 0 → −2x &gt; −6 → x &lt; 3: negatif bir sayıya bölünce yön döner. Çözüm kümesi (−∞, 3). Kapalı uç [ ], açık uç ( ): 3 dahil değil. Bu hafta bir fonksiyonun pozitif olduğu bölgeyi (işaret tablosu) ve en büyük değeri ararken bu iki aracı kullanacağız. Açık bir uç, "o sayıya yaklaşılır ama ulaşılmaz" demektir.</p></div>
    <div class="card"><b>3 hafta önce (H7): V'yi taşımak</b><p>f(x) = a|x − h| + k'de h yatay, k dikey öteleme yapar; |x − 2| 2 birim sağa, |x + 2| 2 birim sola kayar; a &lt; 0 V'yi ters çevirir. Bu hafta aynı üç işlemi |x| yerine x'e uygulayacağız: g(x) = a(x − r) + k. Fark şu: V'nin bir tepe noktası vardı; doğrunun yok, bu yüzden yatay ve dikey öteleme bazen aynı sonucu verir.</p></div>
    <div class="card"><b>4 hafta önce (H6): artan, azalan, sıfır</b><p>f(x) = ax + b için f(x₂) − f(x₁) = a(x₂ − x₁): x₁ &lt; x₂ iken farkın işareti a'nın işaretidir. a &gt; 0 artan, a &lt; 0 azalan, a = 0 sabit. Sıfır: ax + b = 0 → x = −b/a. Bu hafta bu hesabı bir <b>ispat</b> olarak yazacak, yanına bire birliği ve aralıkta en büyük-en küçük değeri ekleyeceğiz.</p></div>
  </div>
  <div class="card"><b>Dersler arası köprü: fen bilimlerinde hal değişimi</b><p>Ortaokul fen bilimleri derslerinden: saf bir madde erirken ya da kaynarken sıcaklığı sabit kalır; bu sırada verilen ısı maddenin sıcaklığını artırmaz, hâlini değiştirir. Isınma grafiğinde bu, <b>yatay bir parça</b> olarak görünür. Bu hafta o yatay parçayı matematik diliyle okuyacağız: bir sabit fonksiyon parçası.</p></div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Referans fonksiyon f(x) = x</h3>
  <p>Her gerçek sayıyı kendisine götüren fonksiyon f(x) = x'tir: girdi ne ise çıktı da odur. 8. sınıftan tanıdığın y = x doğrusu onun grafiğidir; orijinden geçer ve birinci ile üçüncü bölgeyi ikiye böler. Bütün doğrusal fonksiyonları bu "en yalın" doğrudan türettiğimiz için ona <b>doğrusal referans fonksiyon</b> diyoruz.</p>
  <table>
    <tr><th>x</th><td>−2</td><td>−1</td><td>0</td><td>1</td><td>2</td><td>3</td></tr>
    <tr><th>f(x) = x</th><td>−2</td><td>−1</td><td>0</td><td>1</td><td>2</td><td>3</td></tr>
  </table>
  '''+FIG_REF+r'''
  <table>
    <tr><th>Nitel özellik</th><th>f(x) = x için</th><th>Hangi temsilden okunur?</th></tr>
    <tr><td>Tanım kümesi</td><td>ℝ: her gerçek sayı girdi olabilir</td><td>Cebir: x yerine her sayı yazılabilir</td></tr>
    <tr><td>Görüntü kümesi</td><td>ℝ: her y sayısı, x = y girdisinin çıktısıdır</td><td>Grafik: her yatay doğru, grafiği keser</td></tr>
    <tr><td>İşaret</td><td>x &lt; 0 iken negatif, x = 0 iken 0, x &gt; 0 iken pozitif</td><td>Grafik: x ekseninin altı/üstü</td></tr>
    <tr><td>Artanlık</td><td>ℝ'de artan: x₁ &lt; x₂ ⇒ f(x₁) &lt; f(x₂)</td><td>Tablo: x büyüdükçe f(x) büyür</td></tr>
    <tr><td>En büyük / en küçük değer</td><td>ℝ'de yok: her değerden büyüğü ve küçüğü var</td><td>Grafik: iki ucu da sınırsız gider</td></tr>
    <tr><td>Sıfır</td><td>x = 0 (tek sıfır)</td><td>Cebir: x = 0 denklemi</td></tr>
    <tr><td>Bire birlik</td><td>Bire bir: farklı girdiler farklı çıktılar verir</td><td>Cebir: f(x₁) = f(x₂) ⇒ x₁ = x₂</td></tr>
  </table>
  <div class="box def"><div class="t">Sabit hız: eğim 1</div>x 1 artınca f(x) de tam 1 artar: eğim 1'dir. Grafik x ekseniyle 45°'lik açı yapar; çünkü yatayda ve dikeyde eşit yol alınır. Bu haftanın bütün dönüşümleri bu eğimi ve bu doğrunun yerini değiştirmekten ibarettir.</div>

  <h3>3.2 Üç işlem: a ile uzat-yansıt, r ile yatay, k ile dikey ötele</h3>
  <p>Programdaki biçim g(x) = a · f(x ± r) ± k'dir. İşaretleri tek bir kurala bağlamak için bu hafta onu <b>g(x) = a · f(x − r) + k</b> diye yazacağız; r ve k negatif de olabilir: f(x + 3) için r = −3, "− 2" için k = −2. f(x) = x olduğundan f(x − r) = x − r ve</p>
  <div class="formula"><div class="m">g(x) = a · f(x − r) + k = a(x − r) + k</div><div class="why">f'nin içine x yerine x − r konur, çıkan değer a ile çarpılır, sonuca k eklenir. Bu sıra önemlidir: k, çarpmadan <em>sonra</em> eklenir.</div></div>
  <table>
    <tr><th>İşlem</th><th>Örnek</th><th>Grafiğe etkisi</th></tr>
    <tr><td>a · f(x), a &gt; 1</td><td>2x, 3x</td><td>dikey <b>uzama</b>: her noktanın ordinatı a katına çıkar, doğru dikleşir</td></tr>
    <tr><td>a · f(x), 0 &lt; a &lt; 1</td><td>0,5x</td><td>dikey <b>sıkışma</b>: doğru yatıklaşır</td></tr>
    <tr><td>a · f(x), a &lt; 0</td><td>−x, −2x</td><td>x eksenine göre <b>yansıma</b> (|a| ≠ 1 ise ayrıca uzama ya da sıkışma)</td></tr>
    <tr><td>f(x − r), r &gt; 0</td><td>x − 3</td><td>r birim <b>sağa</b> öteleme</td></tr>
    <tr><td>f(x + r), r &gt; 0</td><td>x + 3</td><td>r birim <b>sola</b> öteleme</td></tr>
    <tr><td>f(x) + k</td><td>x + 2 · x − 2</td><td>k &gt; 0 ise k birim <b>yukarı</b>, k &lt; 0 ise |k| birim <b>aşağı</b> öteleme</td></tr>
  </table>
  <p>Aşağıdaki grafikte y = x (kesikli) önce 2 kat dikey uzatılıyor (y = 2x), sonra 2 birim sağa ötelenip (y = 2(x − 2)) 1 birim yukarı kaydırılıyor: g(x) = 2(x − 2) + 1.</p>
  '''+FIG_STEP+r'''
  <div class="box def"><div class="t">Referans noktası: O(0, 0) → (r, k)</div>Referans doğrunun orijindeki noktası, uzatma ve yansımada yerinde kalır (0'ın a katı 0'dır), yatay ötelemeyle (r, 0)'a, dikey ötelemeyle <b>(r, k)</b>'ye gider. Bu yüzden g(x) = a(x − r) + k'nin grafiği <b>(r, k) noktasından geçen ve eğimi a olan doğrudur</b>. Yukarıda (2, 1) noktası: g(2) = 2 · 0 + 1 = 1 ✓.</div>
  <div class="box warn"><div class="t">Tuzak: "eksi görünce sola"</div>g(x) = x − 3'ün grafiği 3 birim <b>sağa</b> kayar. Neden? Referansta 0 çıktısını veren girdi 0'dı; g'de 0 çıktısını veren girdi x − 3 = 0 → x = 3'tür. Aynı çıktıya 3 birim sağda ulaşılıyor. H7'deki |x − 2|'nin 2 birim sağa kaymasıyla aynı neden.</div>
  <div class="sim">
    <h3>Dönüşüm tezgâhı: a, r, k</h3>
    <div class="hint">a, r ve k kaydırıcılarıyla g(x) = a · f(x − r) + k fonksiyonunu kur. Kesikli gri doğru referans y = x, kalın mavi doğru g'dir. Sarı nokta, referansın O(0, 0) noktasının gittiği yerdir: (r, k). "Ara adımları göster" kutusu önce y = a · x'i (sarı kesikli), sonra y = a(x − r)'yi (yeşil kesikli) çizer. Altta g'nin ax + b biçimi, sıfırı ve artan/azalan olduğu yazılır. a'yı 0'dan geçir: ne oluyor? Sonra görev menüsünden bir görev seç.</div>
    <div class="ctrl">
      <label>a <input type="range" id="dtA" min="-3" max="3" step="0.5" value="2"><output id="dtAo">2</output></label>
      <label>r <input type="range" id="dtR" min="-5" max="5" step="0.5" value="1"><output id="dtRo">1</output></label>
      <label>k <input type="range" id="dtK" min="-5" max="5" step="0.5" value="1"><output id="dtKo">1</output></label>
    </div>
    <div class="ctrl"><label><input type="checkbox" id="dtStep"> Ara adımları göster</label>
      <label>Görev <select id="dtTask" style="max-width:300px"><option value="0">Serbest keşif</option><option value="1">y = 2x − 4 doğrusunu elde et</option><option value="2">Azalan olsun, sıfırı x = 3 olsun</option><option value="3">(0, 3) ve (2, −1) noktalarından geçsin</option><option value="4">Yalnız yatay öteleme ile y = x + 3 (a = 1, k = 0)</option><option value="5">Yalnız dikey öteleme ile y = x + 3 (a = 1, r = 0)</option><option value="6">Sabit fonksiyon g(x) = 2</option></select></label></div>
    <div class="svgwrap"><svg id="dtSvg" viewBox="0 0 400 360" role="img" aria-label="Referans doğru ve dönüştürülmüş doğrusal fonksiyon"></svg></div>
    <div class="readout" id="dtOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Her doğrusal fonksiyonun y = x'ten üç işlemle elde edildiğini: a eğimi belirler (|a| &gt; 1 uzama, |a| &lt; 1 sıkışma, a &lt; 0 x eksenine göre yansıma), r ve k doğruyu öteler ve referansın orijini (r, k) noktasına taşınır. Doğru için yatay ve dikey ötelemenin birbirinin yerine geçebildiğini de görürsün: y = x + 3'ü 3 birim sola ya da 3 birim yukarı öteleyerek elde edebilirsin; doğru üzerindeki <em>her</em> nokta bir (r, k) seçimi olabilir. a = 0 olunca doğru yatay hâle gelir: bu sabit fonksiyondur ve programdaki a ≠ 0 şartı yüzünden referans dönüşümü sayılmaz.</div>

  <h3>3.3 a(x − r) + k ↔ ax + b</h3>
  <p><b>Dönüşüm biçiminden ax + b'ye:</b> parantezi aç (H3: dağılma). a, parantezin <em>iki</em> terimiyle de çarpılır:</p>
  <div class="formula"><div class="m">a(x − r) + k = ax + (k − a · r) &nbsp;→&nbsp; eğim a, sabit terim b = k − ar</div><div class="why">Örnek: −3(x + 2) + 4 = −3x − 6 + 4 = −3x − 2. Burada r = −2: b = 4 − (−3)(−2) = 4 − 6 = −2 ✓. Sık hata: 2(x − 3) + 1'i 2x − 3 + 1 = 2x − 2 diye açmak; doğrusu 2x − 6 + 1 = 2x − 5.</div></div>
  <p><b>ax + b'den dönüşüm biçimine:</b> a bellidir (eğim). r ve k için grafik üzerinde herhangi bir nokta seçmek yeter, çünkü g'nin grafiği (r, k)'den geçer. g(x) = 2x − 6 için:</p>
  <ul>
    <li>Nokta (0, −6): g(x) = 2 · f(x) − 6 → referans 2 kat uzatılıp <b>6 birim aşağı</b> ötelenir.</li>
    <li>Nokta (3, 0): g(x) = 2 · f(x − 3) → referans 2 kat uzatılıp <b>3 birim sağa</b> ötelenir.</li>
    <li>Nokta (4, 2): g(x) = 2 · f(x − 4) + 2 → 4 birim sağa ve 2 birim yukarı. Açınca yine 2x − 8 + 2 = 2x − 6.</li>
  </ul>
  <div class="box warn"><div class="t">Doğruda yatay öteleme ile dikey öteleme</div>y = x için "3 birim sağa" ile "3 birim aşağı" aynı doğruyu verir: f(x − 3) = x − 3 = f(x) − 3. Genel olarak a(x − r) = ax − ar olduğu için r birim sağa öteleme, ar birim aşağı ötelemeyle aynı sonucu verir. Bu yüzden bir doğrunun dönüşüm biçimi tek değildir; ama <b>a</b> her yazılışta aynıdır ve ax + b biçimi tektir. V grafiğinde (H7) bu olmaz: tepe noktası yatay ve dikey ötelemeyi ayırt eder.</div>

  <h3>3.4 a = 0: sabit fonksiyon</h3>
  <p>g(x) = a(x − r) + k'de a = 0 seçilirse her x için g(x) = k olur: <b>sabit fonksiyon</b>. Grafiği yatay bir doğrudur. Program, dönüşümlerde a ≠ 0 şartını koyar; çünkü 0 ile çarpmak referansın bütün bilgisini siler (H8: sıfırla çarpma bilgi kaybettirir). Bu yüzden sabit fonksiyonu ayrı bir fonksiyon olarak ele alırız.</p>
  <table>
    <tr><th>Nitel özellik</th><th>g(x) = k (sabit)</th><th>g(x) = a(x − r) + k, a ≠ 0</th></tr>
    <tr><td>Görüntü kümesi</td><td>{k}: tek bir değer</td><td>ℝ</td></tr>
    <tr><td>Artan / azalan</td><td>ikisi de değil</td><td>a &gt; 0 artan, a &lt; 0 azalan</td></tr>
    <tr><td>Sıfır</td><td>k ≠ 0 ise yok; k = 0 ise her x</td><td>tek sıfır: x = −b/a</td></tr>
    <tr><td>Bire bir</td><td>değil: g(1) = g(5) = k</td><td>bire bir</td></tr>
    <tr><td>En büyük / en küçük</td><td>ikisi de k (her noktada)</td><td>ℝ'de yok</td></tr>
  </table>

  <h3>3.5 Sıfır ve işaret tablosu</h3>
  <p>g(x) = ax + b (a ≠ 0) fonksiyonunun <b>sıfırı</b>, g(x) = 0 yapan x'tir: ax + b = 0 → <b>x = −b/a</b>. Grafik x eksenini (−b/a, 0)'da keser. Doğrusal fonksiyon işaretini yalnız bu noktada değiştirir; sıfırın bir yanında pozitif, öbür yanında negatiftir. Hangi yanın pozitif olduğunu a'nın işareti söyler: <b>sıfırın sağında g, a ile aynı işaretlidir.</b></p>
  <div class="grid2">
    <div class="card"><b>g(x) = 2x − 6 (a = 2 &gt; 0)</b><p>Sıfır: x = 6/2 = 3.</p><table><tr><th>x</th><td>−∞</td><td></td><td>3</td><td></td><td>+∞</td></tr><tr><th>g(x)</th><td></td><td>−</td><td>0</td><td>+</td><td></td></tr></table><p>Kontrol: g(0) = −6 &lt; 0, g(5) = 4 &gt; 0 ✓.</p></div>
    <div class="card"><b>h(x) = −3x + 6 (a = −3 &lt; 0)</b><p>Sıfır: x = −6/(−3) = 2.</p><table><tr><th>x</th><td>−∞</td><td></td><td>2</td><td></td><td>+∞</td></tr><tr><th>h(x)</th><td></td><td>+</td><td>0</td><td>−</td><td></td></tr></table><p>Kontrol: h(0) = 6 &gt; 0, h(3) = −3 &lt; 0 ✓.</p></div>
  </div>
  <p>İşaret tablosu H8'deki eşitsizlikleri tek bakışta çözer: 2x − 6 ≥ 0 ⇔ x ∈ [3, ∞) ve −3x + 6 &lt; 0 ⇔ x ∈ (2, ∞). Dönüşüm biçiminde sıfır da kolay okunur: a(x − r) + k = 0 → x = r − k/a. g(x) = 2(x − 1) − 4 için x = 1 + 2 = 3.</p>
  <div class="sim">
    <h3>İşaret tablosu oluşturucu</h3>
    <div class="hint">a ve b kaydırıcılarıyla g(x) = ax + b'yi kur. Grafiğin x ekseninin üstünde kalan kısmı yeşil, altında kalan kısmı kırmızı boyanır; x ekseni üzerindeki şerit aynı renklerle işareti gösterir. Altta işaret tablosu kendiliğinden oluşur. "Deneme noktası" kaydırıcısıyla bir x seç ve g(x)'in işaretinin tabloyla uyuştuğunu kontrol et. Eşitsizlik menüsünden bir eşitsizlik seç: çözüm kümesi tablodan okunur. a'yı negatife geçir: tablo nasıl değişiyor? a = 0'ı da dene.</div>
    <div class="ctrl">
      <label>a <input type="range" id="isA" min="-3" max="3" step="0.5" value="-2"><output id="isAo">−2</output></label>
      <label>b <input type="range" id="isB" min="-6" max="6" step="1" value="6"><output id="isBo">6</output></label>
    </div>
    <div class="ctrl">
      <label>Deneme noktası x <input type="range" id="isX" min="-8" max="8" step="0.5" value="0"><output id="isXo">0</output></label>
      <label>Eşitsizlik <select id="isRel"><option value="&gt;">g(x) &gt; 0</option><option value="≥">g(x) ≥ 0</option><option value="&lt;">g(x) &lt; 0</option><option value="≤">g(x) ≤ 0</option></select></label>
    </div>
    <div class="svgwrap"><svg id="isSvg" viewBox="0 0 400 320" role="img" aria-label="Doğrusal fonksiyonun grafiği ve işaret bölgeleri"></svg></div>
    <div class="readout" id="isOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Doğrusal bir fonksiyonun işaretinin yalnız sıfırında değiştiğini ve hangi tarafın pozitif olduğunu a'nın işaretinin belirlediğini: a &gt; 0'da tablo "−, 0, +", a &lt; 0'da "+, 0, −" olur. b değiştikçe sıfır x = −b/a kayar ama tablonun düzeni değişmez. a = 0'da sıfır kaybolur (ya da k = 0 ise her x sıfır olur) ve fonksiyon her yerde aynı işaretlidir. Eşitsizlik menüsü, H8'de cebirle çözdüğün eşitsizliklerin tablodan doğrudan okunabildiğini gösterir; ≥ ve ≤'de sıfır da çözüm kümesine girer.</div>

  <h3>3.6 Artanlık: bir önerme ve ispatı</h3>
  <p>H6'daki tanımı önerme diliyle yazalım: g bir aralıkta <b>artandır</b> demek, o aralıktaki <b>her</b> x₁, x₂ için "x₁ &lt; x₂ ⇒ g(x₁) &lt; g(x₂)" önermesinin doğru olması demektir. Azalan için sonuç g(x₁) &gt; g(x₂) olur.</p>
  <div class="box def"><div class="t">Önerme</div>Her a &gt; 0 ve her r, k gerçek sayısı için g(x) = a(x − r) + k fonksiyonu ℝ'de artandır.<br>Sembolik olarak: a &gt; 0 ve x₁ &lt; x₂ ⇒ g(x₁) &lt; g(x₂).</div>
  <ol class="steps">
    <li>x₁ ve x₂, x₁ &lt; x₂ olan <b>keyfî</b> iki gerçek sayı olsun.<div class="why">Belirli sayılar (1 ve 2 gibi) seçseydik yalnız o çifti göstermiş olurduk. Harflerle yapılan her adım, bütün çiftler için aynı anda geçerlidir: "her" niceleyicisini böyle karşılarız.</div></li>
    <li>İki taraftan r çıkar: <b>x₁ − r &lt; x₂ − r</b>.<div class="why">Bir sayı çıkarmak eşitsizliğin yönünü değiştirmez (H8).</div></li>
    <li>İki tarafı a ile çarp: <b>a(x₁ − r) &lt; a(x₂ − r)</b>.<div class="why">a &gt; 0 varsayımı tam burada kullanıldı: pozitif bir sayıyla çarpmak yönü korur. a negatif olsaydı yön dönerdi.</div></li>
    <li>İki tarafa k ekle: a(x₁ − r) + k &lt; a(x₂ − r) + k, yani <b>g(x₁) &lt; g(x₂)</b>. ∎<div class="why">Ekleme yönü korur. x₁ &lt; x₂ olan her çift için g(x₁) &lt; g(x₂) gösterildi: g artandır.</div></li>
  </ol>
  <p><b>İkinci yol (fark):</b> g(x₂) − g(x₁) = a(x₂ − r) − a(x₁ − r) = a(x₂ − x₁). a &gt; 0 ve x₂ − x₁ &gt; 0 olduğundan çarpım pozitiftir: g(x₂) &gt; g(x₁). Bu fark eğimin anlamıdır: x, Δx kadar artınca g, a · Δx kadar artar (H5). r ve k farkta sadeleşir: <b>ötelemeler artanlığı değiştirmez</b>, yalnız a'nın işareti belirler.</p>
  <p><b>a &lt; 0 ise:</b> 3. adımda yön döner ve g(x₁) &gt; g(x₂) çıkar: g <b>azalandır</b>. <b>a = 0 ise</b> g(x₁) = g(x₂) = k: sabit fonksiyon ne artan ne azalandır.</p>
  <div class="box warn"><div class="t">Doğrulamak mı, ispatlamak mı?</div>Dönüşüm tezgâhında a &gt; 0 için doğrunun hep yükseldiğini görmek bir <b>grafik doğrulamadır</b>: hızlıdır, fikir verir; ama yalnız denediğin a değerleri ve ekrana sığan x'ler için. Tabloda g(1) &lt; g(2) &lt; g(3) görmek de öyle: üç çift, sonsuz çok çiftin yerini tutmaz. Cebirsel ispat keyfî a &gt; 0, r, k, x₁, x₂ ile yapıldığı için sonsuz çok durumu birden kapsar. Öte yandan "Her doğrusal fonksiyon artandır" gibi yanlış bir önermeyi çürütmek için tek bir grafik ya da örnek yeter: g(x) = −x'te g(0) = 0 &gt; −1 = g(1).</div>

  <h3>3.7 Bire birlik ve ispatı</h3>
  <p>Bir fonksiyon <b>bire bir</b>dir: farklı girdiler her zaman farklı çıktılar verir. Denk bir söyleyiş ispat için daha kullanışlıdır: <b>g(x₁) = g(x₂) ⇒ x₁ = x₂</b>. Yani bir çıktıyı görünce onun hangi girdiden geldiğini tek türlü söyleyebiliriz. Grafikte: her yatay doğru grafiği <b>en fazla bir</b> noktada keser.</p>
  <div class="box def"><div class="t">Önerme</div>a ≠ 0 ise g(x) = a(x − r) + k fonksiyonu bire birdir: g(x₁) = g(x₂) ⇒ x₁ = x₂.</div>
  <ol class="steps">
    <li>g(x₁) = g(x₂) olsun: <b>a(x₁ − r) + k = a(x₂ − r) + k</b>.<div class="why">İspat, "ise"nin sol tarafını varsayarak başlar; sağ tarafa ulaşmayı hedefler.</div></li>
    <li>İki taraftan k çıkar: <b>a(x₁ − r) = a(x₂ − r)</b>.<div class="why">Eşitliğin korunumu (H8, terazi).</div></li>
    <li>İki tarafı a'ya böl: <b>x₁ − r = x₂ − r</b>.<div class="why">a ≠ 0 varsayımı burada kullanıldı: sıfıra bölünemez. a = 0 olsaydı bu adım yapılamazdı.</div></li>
    <li>İki tarafa r ekle: <b>x₁ = x₂</b>. ∎<div class="why">Aynı çıktıyı veren iki girdi aslında aynı girdidir.</div></li>
  </ol>
  <p><b>Sabit fonksiyon bire bir değildir.</b> "Bire birdir" bir "her" önermesidir; tek karşı örnek çürütür: g(x) = 4 için g(1) = g(7) = 4 ama 1 ≠ 7. <b>Artan ya da azalan her fonksiyon bire birdir:</b> x₁ ≠ x₂ ise biri ötekinden küçüktür ve artan fonksiyonda değerleri de farklıdır. Bu da bire birliğin ikinci bir ispatıdır.</p>

  <h3>3.8 En büyük ve en küçük değer: uçlara bak</h3>
  <div class="box def"><div class="t">Tanım (H9 dili ile)</div>g'nin bir A kümesindeki <b>en büyük değeri</b> (maksimum) M'dir ⇔ A'daki <b>her</b> x için g(x) ≤ M ve A'daki <b>bazı</b> c için g(c) = M. O zaman (c, M) bir <b>maksimum noktası</b>dır. <b>En küçük değer</b> (minimum) m için: her x için g(x) ≥ m ve bazı c için g(c) = m.</div>
  <p><b>ℝ'de:</b> a ≠ 0 ise g'nin en büyük ve en küçük değeri yoktur. Örneğin g(x) = 2x + 1 için hangi M'yi söylersen söyle, x = M seçince g(M) = 2M + 1 olur ve M &gt; −1 için bu M'den büyüktür; M ≤ −1 için de x = 0 seçmek yeter: g(0) = 1 &gt; M. Hiçbir sayı "her x için g(x) ≤ M" şartını sağlamaz.</p>
  <p><b>Kapalı aralıkta [p, q]:</b> doğrusal fonksiyon tek yönde hareket ettiği için en büyük ve en küçük değer <b>uç noktalardadır</b>. Artan ise en küçük g(p), en büyük g(q); azalan ise tersi.</p>
  <p><b>Açık aralıkta (p, q):</b> a ≠ 0 ise en büyük ve en küçük değer <b>yoktur</b>. Artan bir g için neden en büyük değer olmadığını düşünelim: aralıktan hangi c'yi seçersen seç, c &lt; q'dur. d = (c + q)/2 sayısı da aralıktadır ve c &lt; d olduğu için g(c) &lt; g(d). Yani g(c) en büyük değer olamaz. Değerler g(q)'ya istediğin kadar yaklaşır ama q aralıkta olmadığı için g(q) değeri hiç alınmaz.</p>
  <table>
    <tr><th>g(x) = 2x + 1 (artan)</th><th>Görüntü kümesi</th><th>En küçük</th><th>En büyük</th></tr>
    <tr><td>x ∈ [0, 3]</td><td>[1, 7]</td><td>1 (x = 0'da)</td><td>7 (x = 3'te)</td></tr>
    <tr><td>x ∈ (0, 3)</td><td>(1, 7)</td><td>yok</td><td>yok</td></tr>
    <tr><td>x ∈ [0, 3)</td><td>[1, 7)</td><td>1 (x = 0'da)</td><td>yok</td></tr>
    <tr><td>x ∈ (0, 3]</td><td>(1, 7]</td><td>yok</td><td>7 (x = 3'te)</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: açık uçtaki değeri en büyük saymak</div>x ∈ [0, 3) için "en büyük değer 7" demek yanlıştır: 7 değeri yalnız x = 3'te alınır ve 3 aralıkta değildir. 6,9; 6,99; 6,999 hepsi alınır ama hiçbiri en büyük değildir. Azalan fonksiyonda dikkat: h(x) = −x + 5, x ∈ [0, 3) için en büyük değer h(0) = 5'tir (kapalı uç); en küçük değer yoktur (2'ye yaklaşır). Hangi ucun hangi değeri verdiğini a'nın işareti belirler. Sabit fonksiyonda ise açık aralıkta bile en büyük = en küçük = k'dir: her nokta hem maksimum hem minimum noktasıdır.</div>

  <h3>3.9 Parçalı gösterimli fonksiyon: ısıtılan buz</h3>
  <p>Merak sorusundaki buzun ölçümleri aşağıda (sabit güçle ısıtma; ısı kaybı yok sayılmış, idealleştirilmiş örnek veri):</p>
  <table>
    <tr><th>t (dk)</th><td>0</td><td>5</td><td>15</td><td>30</td><td>45</td><td>55</td><td>65</td><td>75</td></tr>
    <tr><th>T (°C)</th><td>−20</td><td>0</td><td>0</td><td>0</td><td>0</td><td>20</td><td>40</td><td>60</td></tr>
  </table>
  <p>Grafik üç doğru parçasından oluşur; her biri kendi zaman aralığında bir doğrusal (ya da sabit) fonksiyondur. Böyle fonksiyonları <b>parçalı</b> yazarız:</p>
  <div class="formula"><div class="m" style="font-size:17px"><span class="pw"><span>T(t) =</span><span class="br">{</span><span class="cs"><span>4 · f(t − 5), &nbsp; 0 ≤ t ≤ 5</span><span>0, &nbsp; 5 &lt; t ≤ 45</span><span>2 · f(t − 45), &nbsp; 45 &lt; t ≤ 75</span></span></span></div><div class="why">1. parça: eğim (0 − (−20))/5 = 4; (5, 0) noktasından geçer: 4(t − 5) = 4t − 20. 2. parça sabit fonksiyon. 3. parça: eğim (60 − 0)/30 = 2; (45, 0)'dan geçer: 2(t − 45). Parçalar 5. ve 45. dakikada aynı değeri (0) verir; grafik kopmaz.</div></div>
  <ul>
    <li><b>Tanım kümesi</b> [0, 75], <b>görüntü kümesi</b> [−20, 60].</li>
    <li><b>Artanlık:</b> [0, 5] ve [45, 75]'te artan, [5, 45]'te sabit. Bütün tanım kümesinde "artan" değildir ama hiçbir yerde azalmaz.</li>
    <li><b>En küçük değer</b> −20 (t = 0'da), <b>en büyük değer</b> 60 (t = 75'te): kapalı aralığın uçları.</li>
    <li><b>Sıfırlar:</b> [5, 45] aralığındaki her t. Doğrusal (a ≠ 0) fonksiyonun tek sıfırı vardı; sabit parça yüzünden burada sonsuz çok sıfır var.</li>
    <li><b>Bire bir değildir:</b> T(10) = T(30) = 0. Termometre 0 °C gösterdiğinde zamanı tek türlü bulamayız. 20 °C gösterdiğinde ise bulabiliriz: yalnız t = 55.</li>
    <li><b>Eğimlerin anlamı:</b> buz dakikada 4 °C, su dakikada 2 °C ısınıyor. Aynı ısı verildiği hâlde buzun iki kat hızlı ısınması, buzun öz ısısının suyunkinin yaklaşık yarısı olmasından gelir (fen bilimleri).</li>
  </ul>
  <p>Parçalı fonksiyonlarla tarifeler ve modelleme problemlerinde 12. haftada yeniden çalışacağız.</p>

  <h3>3.10 Sık karışan noktalar</h3>
  <div class="grid2">
    <div class="card"><b>f(x + 2) grafiği sağa mı kayar?</b><p>Hayır, 2 birim sola. 0 çıktısı x + 2 = 0 → x = −2'de alınır.</p></div>
    <div class="card"><b>3(x − 1) + 2 = 3x + 1 mi?</b><p>Hayır: 3x − 3 + 2 = 3x − 1. a, parantezin iki terimiyle de çarpılır.</p></div>
    <div class="card"><b>[0, 3) aralığında 2x + 1'in en büyük değeri 7 mi?</b><p>Hayır, en büyük değeri yok. 7, aralıkta olmayan x = 3'te alınır.</p></div>
    <div class="card"><b>g(1) &lt; g(2) &lt; g(3) ise g artan mıdır?</b><p>Bu bir ispat değil, yalnız destekleyen örneklerdir. Doğrusal g için artanlık a &gt; 0 ile ispatlanır.</p></div>
  </div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Mutfak: tencerede ısıtılan buz (merak sorusu)</h3>
    <p><b>Durum:</b> −20 °C'deki buz sabit ateşte ısıtılıyor; termometre 5. dakikada 0 °C'yi gösteriyor, 45. dakikaya kadar 0 °C'de kalıyor, sonra yükselip 75. dakikada 60 °C oluyor (idealleştirilmiş örnek veri).</p>
    <p><b>Kavramla bağ:</b> Sıcaklık zamanın parçalı bir fonksiyonu. Her parça referans fonksiyonun bir dönüşümü ya da sabit fonksiyon; nitel özellikler grafikten okunur.</p>
    <p><b>Hesap:</b> 1. parça: eğim 20/5 = 4 → T = 4(t − 5) = 4t − 20. 3. parça: eğim 60/30 = 2 → T = 2(t − 45). Sıcaklığın 30 °C olduğu an: 30 °C değeri yalnız 3. parçada alınır; 2(t − 45) = 30 → t − 45 = 15 → <b>t = 60 dk</b>. Sıcaklığın 0 °C olduğu anlar: [5, 45] aralığının tamamı.</p>
    <p><b>Sonuç:</b> Grafik tek bir ax + b ile yazılamaz; üç parçalı bir fonksiyondur. Termometre 0 °C gösteriyorsa geçen süreyi kesin söyleyemeyiz (5 ile 45 dakika arası her an olabilir): fonksiyon bire bir değildir. 30 °C gösteriyorsa söyleyebiliriz: 60. dakika. En küçük sıcaklık −20 °C, en büyüğü 60 °C; ikisi de kapalı aralığın uçlarında.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Telefon: gecikmeli başlayan şarj</h3>
    <p><b>Durum:</b> Saat 21.00'den itibaren geçen süre t (dakika) olsun. Bir telefon t = 10'da %20 şarjdayken prize takılıyor, şarj dakikada 3 puan artıyor (yaklaşık, doğrusal kabul) ve t = 30'da prizden çıkarılıyor.</p>
    <p><b>Kavramla bağ:</b> Şarj S(t) = 3(t − 10) + 20 = 3 · f(t − 10) + 20. r = 10 "ne zaman başladı", k = 20 "o andaki değer", a = 3 "dakikadaki artış". Tanım kümesi kapalı aralık [10, 30].</p>
    <p><b>Hesap:</b> S artan (a = 3 &gt; 0), bu yüzden en küçük değer S(10) = 20, en büyük değer S(30) = 3 · 20 + 20 = <b>80</b>; görüntü kümesi [20, 80]. ax + b biçimi S(t) = 3t − 10'dur. Priz takılı kalsaydı %100 için 3(t − 10) + 20 = 100 → t − 10 = 80/3 ≈ 26,7 → yaklaşık 36,7. dakikada (21.36'yı 40 saniye geçe) dolardı.</p>
    <p><b>Sonuç:</b> Dönüşüm biçimi bağlamda daha anlamlıdır: "10. dakikada %20'den başlayıp dakikada 3 puan". ax + b biçimindeki −10 ise t = 0'daki "şarjı" gösterir; t = 0 tanım kümesinde olmadığı için bağlamda bir anlamı yoktur. Model tanım kümesinin dışında kullanılmaz.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Bisiklet: sahil yolunda geç kalkış</h3>
    <p><b>Durum:</b> İzmit sahilindeki 30 km'lik bisiklet yolunda bir bisikletli saat 09.00'da 2. km'den saatte 16 km hızla yola çıkıyor ve yolun sonuna kadar gidiyor. Ertesi gün aynı yolculuğu bir saat geç, 10.00'da yapıyor.</p>
    <p><b>Kavramla bağ:</b> t günün saati olmak üzere konum x(t) = 16(t − 9) + 2 = 16 · f(t − 9) + 2. Bir saat geç kalkış, grafiği <b>1 birim sağa</b> öteler: x(t) = 16(t − 10) + 2.</p>
    <p><b>Hesap:</b> Yolun sonu: 16(t − 9) + 2 = 30 → t − 9 = 28/16 = 1,75 → <b>t = 10,75</b>, yani 10.45. Tanım kümesi [9; 10,75], görüntü kümesi [2, 30]. İkinci gün varış 11.45. ax + b biçiminde x(t) = 16t − 142.</p>
    <p><b>Sonuç:</b> Fonksiyon artan ve bire birdir: bisikletli yoldaki her konumdan yalnız bir kez geçer; konumu bilen, saati tek türlü bulur. "Bir saat geç" = sağa öteleme, "1 km ileriden başla" = yukarı öteleme. −142 sayısı ise "saat 0'daki konum" gibi anlamsız bir değerdir: r ve k bağlamı daha iyi anlatır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Deprem çantası: el fenerinin pili</h3>
    <p><b>Durum:</b> Kocaeli'de bir ailenin deprem çantasındaki şarjlı el feneri tam dolu (%100) iken açılıyor ve pil saatte 8 puan azalıyor (yaklaşık, doğrusal kabul).</p>
    <p><b>Kavramla bağ:</b> Pil B(t) = −8t + 100 = −8 · f(t) + 100: referans 8 kat uzatılıp x eksenine göre yansıtılmış ve 100 birim yukarı ötelenmiş. a &lt; 0: azalan. Sıfır, pilin bittiği an; işaret, pilin kaldığı süre.</p>
    <p><b>Hesap:</b> Sıfır: −8t + 100 = 0 → t = 12,5 sa (12 saat 30 dakika). İşaret: t &lt; 12,5 iken B &gt; 0. Pilin en az %20 kalması için −8t + 100 ≥ 20 → t ≤ 10 sa. Fener açıldıktan sonraki anlarda, yani t ∈ (0; 12,5] için pil hiç %100 olmaz; %99,9, %99,99 olur: bu aralıkta en büyük değer <b>yoktur</b>, en küçük değer B(12,5) = 0'dır.</p>
    <p><b>Sonuç:</b> Fener 12,5 saat yanar; %20 yedek bırakmak isteyen aile onu en çok 10 saat kullanır. Açık aralığın anlamı da burada görünür: "açıldıktan sonra" demek t = 0'ı dışarıda bırakır, bu yüzden %100 değeri alınmaz ama ona istenildiği kadar yakın değerler alınır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Aralıkta en büyük ve en küçük değer bulucu</h3>
    <div class="hint">a ve b ile g(x) = ax + b'yi, p ve q ile aralığı seç; uç menülerinden her ucun kapalı [ ] mı açık ( ) mı olduğunu belirle. Kalın parça fonksiyonun aralıktaki kısmıdır; dolu daire uç aralıkta, boş daire uç aralıkta değil demektir. Soldaki yeşil şerit görüntü kümesini gösterir. Bir ucu açık yap ve "Açık uca yaklaş" düğmesine bas: x o uca yaklaştıkça g(x) nasıl değişiyor? a'yı negatif yap: en büyük değer hangi uca geçti? a = 0'ı da dene.</div>
    <div class="ctrl">
      <label>a <input type="range" id="mmA" min="-3" max="3" step="0.5" value="2"><output id="mmAo">2</output></label>
      <label>b <input type="range" id="mmB" min="-6" max="6" step="1" value="1"><output id="mmBo">1</output></label>
    </div>
    <div class="ctrl">
      <label>Sol uç <select id="mmL"><option value="[">[ kapalı</option><option value="(">( açık</option></select></label>
      <label>p <input type="range" id="mmP" min="-6" max="6" step="1" value="0"><output id="mmPo">0</output></label>
      <label>q <input type="range" id="mmQ" min="-6" max="6" step="1" value="3"><output id="mmQo">3</output></label>
      <label>Sağ uç <select id="mmR"><option value=")">) açık</option><option value="]">] kapalı</option></select></label>
      <button id="mmRun">Açık uca yaklaş</button>
    </div>
    <div class="svgwrap"><svg id="mmSvg" viewBox="0 0 400 330" role="img" aria-label="Aralıkta doğrusal fonksiyonun grafiği ve görüntü kümesi"></svg></div>
    <div class="readout" id="mmOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Doğrusal bir fonksiyonun aralıktaki en büyük ve en küçük değerinin yalnız uçlarda aranacağını; artan fonksiyonda en büyük değerin sağ uçta, azalanda sol uçta olduğunu. Uç kapalıysa değer alınır ve en büyük (ya da en küçük) değer odur; uç açıksa değerler o uca ait sayıya istenildiği kadar yaklaşır ama onu hiç almaz: o tarafta en büyük (en küçük) değer yoktur. Görüntü kümesinin uçları da aynı biçimde açık ya da kapalıdır. Sabit fonksiyon (a = 0) tek istisnadır: açık aralıkta bile en büyük ve en küçük değer aynı sayıdır.</div>
  <div class="sim">
    <h3>Önerme sınayıcı: karşı örnek avcısı</h3>
    <div class="hint">Her görevde bir fonksiyon hakkında bir "her" önermesi var. x₁ ve x₂ kaydırıcılarıyla grafikte iki nokta seç; altta bu çiftin önermeyi desteklediği ya da önermeye <b>karşı örnek</b> olduğu yazar. Karşı örnek ararken grafiğe bak: hangi çiftler önermeyi bozar? Kararını ver: "Önerme doğru" ya da "Önerme yanlış". Doğru bir önerme için kaç çift denersen dene karşı örnek bulamazsın; ama denemeler ispat değildir, ispat karar verdikten sonra gösterilir.</div>
    <div class="ctrl"><label>Önerme <select id="psSel" style="max-width:300px"></select></label></div>
    <div class="ctrl">
      <label>x₁ <input type="range" id="psX1" min="-5" max="5" step="0.5" value="-1"><output id="psX1o">−1</output></label>
      <label>x₂ <input type="range" id="psX2" min="-5" max="5" step="0.5" value="2"><output id="psX2o">2</output></label>
    </div>
    <div class="ctrl"><button id="psT">Önerme doğru</button><button id="psF">Önerme yanlış</button><button id="psNext" class="alt">Sonraki önerme →</button></div>
    <div class="svgwrap"><svg id="psSvg" viewBox="0 0 400 320" role="img" aria-label="Fonksiyon grafiği ve seçilen iki nokta"></svg></div>
    <div class="readout" id="psOut" style="display:block"></div>
    <div id="psFb"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>"Her" önermesi ile örnek arasındaki ilişkiyi: yanlış bir "her" önermesini çürütmek için tek bir karşı örnek yeter (azalan bir fonksiyonda herhangi iki farklı nokta, sabit fonksiyonda herhangi iki farklı girdi); doğru bir önerme için ise sonsuz çok çift denesen de bu bir ispat olmaz, ispat keyfî x₁, x₂ ile yapılır. Önermelerin bir kısmı artanlık ve azalanlık, bir kısmı bire birlik, bir kısmı da iki grafiğin konumu hakkındadır; hepsinin doğruluğu a'nın işaretine ya da a'nın sıfır olup olmamasına bağlıdır.</div>
  <div class="sim">
    <h3>Isıtılan buz: parçalı grafik</h3>
    <div class="hint">t kaydırıcısıyla zamanı değiştir ya da "Isıt" düğmesiyle zamanı akıt. Grafik üç renkli parçadan oluşur: buzun ısınması (mavi), erime (sarı, sabit), suyun ısınması (yeşil). Altta o anki parça, parçanın referans dönüşümü olarak formülü ve sıcaklık yazılır. Isıtıcı gücünü yarıya indir: hangi parça uzadı, hangi eğimler değişti, en büyük değer değişti mi? Termometrenin 0 °C gösterdiği bütün anları bul.</div>
    <div class="ctrl"><label>Veri <select id="bzSel"><option value="0">Isıtıcı gücü P</option><option value="1">Isıtıcı gücü P/2</option></select></label><button id="bzRun">Isıt ▶</button></div>
    <div class="ctrl"><label>t (dk) <input type="range" id="bzT" min="0" max="75" step="0.5" value="0"><output id="bzTo">0</output></label></div>
    <div class="svgwrap"><svg id="bzSvg" viewBox="0 0 400 320" role="img" aria-label="Isıtılan buzun sıcaklık-zaman grafiği"></svg></div>
    <div class="readout" id="bzOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Gerçek bir sürecin tek bir doğruyla değil, zaman aralıklarına bölünmüş doğrusal ve sabit parçalarla modellenebildiğini. Her doğrusal parça referans fonksiyonun bir dönüşümüdür: eğim (a) ısınma hızını, yatay öteleme (r) parçanın başladığı anı gösterir. Sabit parça, fonksiyonun bire bir olmamasının ve sonsuz çok sıfırının nedenidir. Güç yarıya inince eğimler yarıya iner, erime süresi iki katına çıkar; ama kapalı tanım kümesinin uçlarındaki en küçük (−20 °C) ve en büyük (60 °C) değer aynı kalır.</div>
  <div class="box life"><div class="t">Fen lisesi zenginleştirme etkinliği (*): elektronik tablo</div>Programın Tema 2 için fen liselerinde zorunlu tuttuğu elektronik tablo etkinliği. Bir elektronik tabloda H1, H2, H3 hücrelerine a, r ve k değerlerini yaz. A sütununa A2'den başlayarak −5, −4, ..., 5 girdilerini, B2'ye referans için <kbd>=A2</kbd>, C2'ye <kbd>=$H$1*(A2-$H$2)+$H$3</kbd>, D3'e art arda iki değerin farkı için <kbd>=C3-C2</kbd> yaz ve formülleri aşağı doğru kopyala. B ve C sütunlarını aynı grafikte çiz. 1) D sütunu neden hep aynı sayıyı gösteriyor ve bu sayı a ile nasıl ilişkili? 2) H1'i negatif yap: D sütunu ve grafik ne söylüyor? 3) C sütunu hiç değişmeyecek biçimde H2 ve H3'ü birlikte değiştir (ipucu: 3.3). 4) Tablonun gösterdiği artanlık neden bir ispat değildir? Not: Türkçe ayarlı tablolarda ondalık ayırıcı virgüldür.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Dönüşüm tezgâhında a = 1, r = 2, k = 2 seç. Doğru y = x ile çakıştı mı? Neden? &nbsp; 2) En büyük-en küçük değer bulucuda a = −1, b = 2, [−2, 4) aralığını kur. En büyük değer hangi uçta, en küçük değer neden yok? &nbsp; 3) Buz grafiğinde güç P/2 iken termometrenin 20 °C gösterdiği anı bul ve 3. parçanın formülüyle doğrula.</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · g(x) = −'''+FR('1','2')+r''' · f(x + 4) + 3 fonksiyonunu inceleyelim</h3>
    <ol class="steps"><li>Dönüşümler: <b>0,5 kat dikey sıkışma ve x eksenine göre yansıma</b>, <b>4 birim sola</b>, <b>3 birim yukarı</b>.<div class="why">|a| = 1/2 &lt; 1 sıkışma, a &lt; 0 yansıma; f(x + 4)'te r = −4: sola; +3 yukarı.</div></li><li>ax + b biçimi: −0,5(x + 4) + 3 = −0,5x − 2 + 3 = <b>−0,5x + 1</b>.<div class="why">−0,5 parantezin iki terimiyle de çarpıldı: −0,5 · 4 = −2.</div></li><li>Sıfır: −0,5x + 1 = 0 → <b>x = 2</b>; y eksenini (0, 1)'de keser; a &lt; 0: <b>azalan</b>.<div class="why">x = −b/a = −1/(−0,5) = 2. Kontrol: g(2) = −0,5 · 6 + 3 = 0 ✓.</div></li><li>Referans noktası O(0, 0) → <b>(−4, 3)</b>: g(−4) = −0,5 · 0 + 3 = 3 ✓.<div class="why">(r, k) = (−4, 3). Grafiği çizmek için (−4, 3) ve (2, 0) noktaları yeter.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · g(x) = 3(x − 1) − 9 için işaret tablosu ve g(x) ≥ 0'ın çözümü</h3>
    <ol class="steps"><li>ax + b biçimi: 3x − 3 − 9 = <b>3x − 12</b>.<div class="why">Sıfırı ve işareti bu biçimde okumak kolay.</div></li><li>Sıfır: 3x − 12 = 0 → <b>x = 4</b>.<div class="why">x = −b/a = 12/3. Dönüşüm biçiminden de: x = r − k/a = 1 − (−9)/3 = 4.</div></li><li>a = 3 &gt; 0: sıfırın solunda <b>−</b>, sağında <b>+</b>.<div class="why">Sıfırın sağında g, a ile aynı işaretlidir. Kontrol: g(0) = −12 &lt; 0, g(5) = 3 &gt; 0 ✓.</div></li><li>g(x) ≥ 0 ⇔ <b>x ∈ [4, ∞)</b>.<div class="why">"≥" olduğu için sıfır da dahil: köşeli parantez. H8 yoluyla: 3x − 12 ≥ 0 → x ≥ 4 ✓.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · (−1, −5) ve (2, 4) noktalarından geçen doğrusal fonksiyonu iki farklı a(x − r) + k biçiminde yaz</h3>
    <ol class="steps"><li>Eğim: a = (4 − (−5)) / (2 − (−1)) = 9/3 = <b>3</b>.<div class="why">a, her yazılışta aynı olan tek sayıdır: eğim.</div></li><li>(r, k) = (2, 4) seç: <b>g(x) = 3(x − 2) + 4</b>.<div class="why">g'nin grafiği (r, k)'den geçer; grafiğin üzerindeki her nokta bir (r, k) seçimi olabilir.</div></li><li>(r, k) = (−1, −5) seç: <b>g(x) = 3(x + 1) − 5</b>.<div class="why">r = −1 olduğu için x − (−1) = x + 1: bu kez 1 birim sola, 5 birim aşağı.</div></li><li>İkisi de <b>3x − 2</b>: 3x − 6 + 4 = 3x + 3 − 5 ✓.<div class="why">Doğruda yatay öteleme dikey ötelemeyle değiş tokuş edilebilir; ax + b biçimi ise tektir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · g(x) = 4 − 2x için [−1, 3], [−1, 3) ve (−1, 3) aralıklarında en büyük ve en küçük değer</h3>
    <ol class="steps"><li>a = −2 &lt; 0: <b>azalan</b>. En büyük değer sol uçta, en küçük değer sağ uçta aranır.<div class="why">Azalan fonksiyonda x büyüdükçe değer küçülür. Dönüşüm biçimi: 4 − 2x = −2(x − 2).</div></li><li>Uçlar: g(−1) = 6, g(3) = −2.<div class="why">4 − 2(−1) = 6 ve 4 − 6 = −2.</div></li><li>[−1, 3]: en büyük <b>6</b>, en küçük <b>−2</b>, görüntü [−2, 6]. [−1, 3): en büyük <b>6</b>, en küçük <b>yok</b>, görüntü (−2, 6].<div class="why">3 dahil değilse −2 değeri alınmaz; değerler −2'ye yaklaşır ama ulaşamaz.</div></li><li>(−1, 3): en büyük de en küçük de <b>yok</b>, görüntü (−2, 6).<div class="why">Görüntü kümesinin uçları, aralığın uçlarıyla çapraz eşleşti: azalan fonksiyonda sol uç (x = −1) üst sınırı, sağ uç alt sınırı verir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · İspat: a &lt; 0 ise g(x) = a(x − r) + k azalandır ve bire birdir</h3>
    <ol class="steps"><li>Keyfî x₁ &lt; x₂ al: x₁ − r &lt; x₂ − r.<div class="why">Keyfî seçim "her" niceleyicisini karşılar; r çıkarmak yönü korur.</div></li><li>a &lt; 0 ile çarp: <b>a(x₁ − r) &gt; a(x₂ − r)</b>; k ekle: <b>g(x₁) &gt; g(x₂)</b>. g azalandır.<div class="why">Negatif bir sayıyla çarpınca yön döner (H8): a &lt; 0 varsayımı bu adımda kullanıldı.</div></li><li>Bire birlik: x₁ ≠ x₂ ise biri küçüktür, diyelim x₁ &lt; x₂; 2. adımdan g(x₁) &gt; g(x₂), yani <b>g(x₁) ≠ g(x₂)</b>.<div class="why">"Farklı girdiler farklı çıktılar verir" tanımı doğrudan sağlandı. Azalanlık bire birliği getirir.</div></li><li>Varsayım gerekli mi? a = 0 için g(x) = k: g(0) = g(1) = k olduğundan önerme çöker.<div class="why">Bir varsayımın gerekli olduğunu göstermek için onsuz bir karşı örnek vermek yeter. İspatta kullanılmayan bir varsayım varsa önerme daha genel yazılabilir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · g(x) = a(x − 1) + k fonksiyonunun [−1, 3] aralığındaki görüntü kümesi [−2, 6] ise a ve k nedir?</h3>
    <ol class="steps"><li>Kapalı aralıkta değerler uçlarda: görüntü kümesinin uçları g(−1) ve g(3)'tür.<div class="why">Doğrusal fonksiyon tek yönde hareket eder; en küçük ve en büyük değer uçlardadır.</div></li><li>a &gt; 0 (artan): g(−1) = −2a + k = −2 ve g(3) = 2a + k = 6. Toplayınca 2k = 4 → k = 2, a = <b>2</b>.<div class="why">İki denklemi toplamak a'yı yok eder. Kontrol: g(−1) = −4 + 2 = −2 ✓, g(3) = 4 + 2 = 6 ✓.</div></li><li>a &lt; 0 (azalan): g(−1) = 6 ve g(3) = −2 → −2a + k = 6, 2a + k = −2 → k = 2, a = <b>−2</b>.<div class="why">Azalanda uçlar yer değiştirir. Kontrol: g(−1) = 4 + 2 = 6 ✓, g(3) = −4 + 2 = −2 ✓.</div></li><li>Cevap: <b>(a, k) = (2, 2)</b> ya da <b>(−2, 2)</b>. a = 0 olamaz: görüntü tek sayı olurdu.<div class="why">k = g(1) = 2'dir ve 1, aralığın orta noktasıdır; −2 ile 6'nın ortası da 2'dir. Doğrusal fonksiyon orta noktayı orta değere götürür.</div></li></ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Bütün sorularda f(x) = x referans fonksiyondur. Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Referans ve dönüşümler</b>f(x) = x: tanım ve görüntü kümesi ℝ, artan, bire bir, tek sıfır 0, ℝ'de en büyük/en küçük yok. g(x) = a · f(x − r) + k = a(x − r) + k: |a| &gt; 1 uzama, |a| &lt; 1 sıkışma, a &lt; 0 x eksenine göre yansıma; x − r sağa, x + r sola; +k yukarı. O(0, 0) → (r, k). a = 0: sabit fonksiyon, ayrı ele alınır.</div>
    <div class="card"><b>İki biçim, sıfır, işaret</b>a(x − r) + k = ax + (k − ar). Ters yönde: eğim a, (r, k) grafikteki herhangi bir nokta. Sıfır x = −b/a = r − k/a. İşaret yalnız sıfırda değişir; sıfırın sağında g, a ile aynı işaretlidir.</div>
    <div class="card"><b>İspatlar</b>a &gt; 0, x₁ &lt; x₂ ⇒ x₁ − r &lt; x₂ − r ⇒ a(x₁ − r) &lt; a(x₂ − r) ⇒ g(x₁) &lt; g(x₂): artan. a &lt; 0'da yön döner: azalan. g(x₁) = g(x₂) ⇒ (a ≠ 0 ile böl) x₁ = x₂: bire bir. Örnekler destekler, ispat keyfî x₁, x₂ ile yapılır; tek karşı örnek bir "her" önermesini çürütür.</div>
    <div class="card"><b>En büyük-en küçük ve parçalı</b>ℝ'de yok. [p, q]'da uçlarda: artan → g(p) en küçük, g(q) en büyük; azalan → tersi. Açık uçtaki değer alınmaz: o tarafta en büyük/en küçük yok. Parçalı fonksiyonda her parça kendi aralığında okunur; sabit parça bire birliği bozar (buz: T(10) = T(30) = 0).</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Yatay ötelemenin yönünü ters okumak: f(x − 3) 3 birim sağa, f(x + 3) 3 birim sola öteler; "eksi görünce sola" yanlıştır.</li>
    <li>a(x − r) + k'yi açarken a'yı yalnız x ile çarpmak: 2(x − 3) + 1 = 2x − 5'tir, 2x − 2 değil. k'yi çarpmadan önce eklemek de aynı hatadır.</li>
    <li>Açık uçtaki değeri en büyük ya da en küçük saymak: [0, 3)'te 2x + 1'in en büyük değeri yoktur; 7 alınmaz. Azalan fonksiyonda hangi ucun en büyük değeri verdiğini karıştırmak.</li>
    <li>Birkaç örnekle "her" önermesini kanıtlanmış saymak: g(1) &lt; g(2) &lt; g(3) artanlığın ispatı değildir; ispat keyfî x₁ &lt; x₂ ile yapılır.</li>
    <li>a = 0 durumunu unutmak: sabit fonksiyon artan da azalan da değildir, bire bir değildir; a &lt; 0 iken işaret tablosunu a &gt; 0'daki gibi "−, 0, +" yazmak.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div><b>Hafta 11 · Mutlak değerli denklem ve eşitsizlikler:</b> |f(x)| = g(x), |f(x)| ≤ g(x), |f(x)| &lt; k, |f(x)| &gt; k biçimlerini hem grafikle hem cebirle çözeceğiz. Bu haftanın araçları orada iş başında: bir doğrusal fonksiyonun sıfırı ve işaret tablosu, |f(x)|'in hangi bölgede f(x), hangi bölgede −f(x) olduğunu söyler; iki grafiğin hangisinin üstte kaldığını okumak eşitsizliğin çözüm kümesini verir. Hazırlık: g(x) = 2x − 4'ün işaret tablosunu yap ve |2x − 4|'ü parçalı olarak yaz. Tema 2'nin ara değerlendirmesi AD-2, 12. haftadan sonra gelecek ve 5–12. haftaları kapsayacak.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# ---------------- Aralıklı tekrar ----------------
MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> \"Her x gerçek sayısı için 2x &gt; x\" önermesi için hangisi doğrudur?","o":["Yanlıştır; x = −1 için −2 &gt; −1 sağlanmaz, bu bir karşı örnektir","Doğrudur; x = 3 için 6 &gt; 3 sağlanır","Doğrudur; çünkü 2 &gt; 1 olduğundan 2x her zaman x'ten büyüktür","Yanlıştır; çünkü x = 3 için 6 &gt; 3 sağlanır"],"a":0,"e":"Bir \"her\" önermesi tek karşı örnekle çürür: x = −1 için −2 &gt; −1 yanlıştır (x = 0 için de 0 &gt; 0 yanlış). Bir örnek (x = 3) \"her\"i kanıtlamaz; \"2 &gt; 1\" gerekçesi x negatifken çöker: x &lt; 0 iken 2x, x'ten küçüktür. Son seçenek, önermeyi destekleyen bir örneği karşı örnek sanmaktır. Bu hafta: \"her a &gt; 0 için g artandır\" önermesini örnekle değil, keyfî x₁ &lt; x₂ ile ispatlayacağız."},
 {"s":"<span class='tag'>2 hafta önce</span> −2x + 6 &gt; 0 eşitsizliğinin çözüm kümesi hangisidir?","o":["(−∞, 3)","(3, ∞)","(−∞, −3)","(−∞, 3]"],"a":0,"e":"−2x &gt; −6; negatif −2'ye bölünce yön döner: x &lt; 3 → (−∞, 3). (3, ∞) yönü çevirmemektir; (−∞, −3) bölmede işaret hatasıdır; (−∞, 3] kesin eşitsizlikte 3'ü dahil etmektir. Bu hafta: g(x) = −2x + 6'nın işaret tablosunda sıfır 3'tür ve a &lt; 0 olduğu için sıfırın solu pozitiftir; aynı sonuç tablodan okunur."},
 {"s":"<span class='tag'>3 hafta önce</span> f(x) = |x + 3| − 2 fonksiyonunun grafiği, y = |x| grafiğinden hangi ötelemelerle elde edilir?","o":["3 birim sola ve 2 birim aşağı","3 birim sağa ve 2 birim aşağı","3 birim sola ve 2 birim yukarı","2 birim sola ve 3 birim aşağı"],"a":0,"e":"Tepe noktası, içerinin sıfır olduğu x + 3 = 0 → x = −3'te ve y = −2'de: (−3, −2). Yani 3 birim sola, 2 birim aşağı. \"3 birim sağa\" eksi görünce sola, artı görünce sağa sanmaktır; \"yukarı\" k'nin işaretini kaçırmaktır; son seçenek iki sayının görevini karıştırmaktır. Bu hafta aynı kurallar f(x) = x için: g(x) = (x + 3) − 2 = x + 1."}]

# ---------------- Test ----------------
QUIZ_L=[
 {"s":'f(x) = x olmak üzere g(x) = −2 · f(x + 1) + 4 fonksiyonunun grafiği için hangisi doğrudur?',"o":["(−1, 4) noktasından geçer ve eğimi −2'dir","(1, 4) noktasından geçer ve eğimi −2'dir","(−1, 4) noktasından geçer ve eğimi 2'dir","(4, −1) noktasından geçer ve eğimi −2'dir"],"a":0,"e":"g(x) = a · f(x − r) + k biçiminde a = −2, r = −1 (x + 1 = x − (−1)), k = 4. Referansın O(0, 0) noktası (r, k) = (−1, 4) noktasına gider; eğim a = −2. Kontrol: g(x) = −2(x + 1) + 4 = −2x + 2 ve g(−1) = 2 + 2 = 4 ✓. (1, 4), f(x + 1)'i sağa öteleme sanmaktır; eğim 2, yansımayı (eksi işaretini) unutmaktır; (4, −1) koordinatların yerini değiştirmektir."},
 {"s":"f(x) = x fonksiyonunun grafiği önce x eksenine göre yansıtılıp sonra 2 birim yukarı ötelenirse hangi fonksiyonun grafiği elde edilir?","o":["g(x) = −x + 2","g(x) = −x − 2","g(x) = x − 2","g(x) = −2x"],"a":0,"e":"x eksenine göre yansıma: a = −1, y = −x. 2 birim yukarı: +2. Sonuç g(x) = −x + 2. −x − 2 ötelemeyi aşağı yapmaktır; x − 2 yansımayı unutup ötelemeyi ters yapmaktır; −2x ise ötelemeyi katsayı sanmaktır (bu, 2 kat uzama ve yansımadır)."},
 {"s":"g(x) = −3x + 6 fonksiyonunun işareti için hangisi doğrudur?","o":["x &lt; 2 için pozitif, x &gt; 2 için negatif","x &lt; 2 için negatif, x &gt; 2 için pozitif","x &lt; −2 için pozitif, x &gt; −2 için negatif","Her x için negatif"],"a":0,"e":"Sıfır: −3x + 6 = 0 → x = 2. a = −3 &lt; 0 olduğundan sıfırın sağında negatif, solunda pozitif. Kontrol: g(0) = 6 &gt; 0, g(3) = −3 &lt; 0. İkinci seçenek a'nın işaretini hesaba katmamaktır; −2, sıfırı x = b/a diye işaret hatasıyla bulmaktır; \"her x için negatif\" a'nın negatif olmasını değerlerin negatif olması sanmaktır."},
 {"tag":"bağlam","s":"İzmit sahilindeki bir bisiklet kiralama noktası, t saatlik kiralama için U(t) = 15t + 20 TL ücret alıyor; kiralama en az 1, en çok 6 saat yapılabiliyor (t ∈ [1, 6]). Ödenebilecek en az ve en çok ücret hangisidir?","o":["En az 35 TL, en çok 110 TL","En az 20 TL, en çok 110 TL","En az 35 TL, en çok ücret yoktur","En az 15 TL, en çok 90 TL"],"a":0,"e":"U artan (a = 15 &gt; 0) ve aralık kapalı: en az U(1) = 35 TL, en çok U(6) = 90 + 20 = 110 TL. 20 TL, tanım kümesinde olmayan t = 0'ı kullanmaktır; \"en çok yoktur\" kapalı ucu açık sanmaktır; 15 ve 90 TL sabit ücreti (20) unutmaktır."},
 {"s":"Grafiği, f(x) = x grafiğinin 3 birim sola ve 2 birim aşağı ötelenmesiyle elde edilen fonksiyon hangisidir?","o":["g(x) = x + 1","g(x) = x − 5","g(x) = x + 5","g(x) = x − 1"],"a":0,"e":"3 birim sola: f(x + 3) = x + 3; 2 birim aşağı: x + 3 − 2 = x + 1. x − 5, sola yerine sağa ötelemektir (x − 3 − 2); x + 5, aşağı yerine yukarı ötelemektir; x − 1 ise iki yönü de ters almaktır (x − 3 + 2). Not: sonuç y = x'in 1 birim yukarı ötelenmişiyle aynıdır; doğruda yatay ve dikey öteleme birbirinin yerine geçebilir."},
 {"s":"g(x) = −2x + 5 fonksiyonunun (−1, 3] aralığındaki en büyük ve en küçük değeri için hangisi doğrudur?","o":["En küçük değer −1; en büyük değer yoktur","En küçük değer −1; en büyük değer 7","En büyük değer 7; en küçük değer yoktur","En küçük ve en büyük değeri yoktur"],"a":0,"e":"a = −2 &lt; 0: azalan; en büyük değer sol uçta, en küçük sağ uçta aranır. Sağ uç 3 kapalı: g(3) = −1 en küçük değer. Sol uç −1 açık: değerler g(−1) = 7'ye yaklaşır ama 7 alınmaz, en büyük değer yok. \"En büyük 7\" açık ucu kapalı saymaktır; üçüncü seçenek artan fonksiyon gibi düşünüp uçları karıştırmaktır; son seçenek kapalı ucu da açık saymaktır."},
 {"s":"Aşağıdaki fonksiyonlardan hangisi bire bir <b>değildir</b>?","o":["p(x) = 3(x − 1) − 3x","q(x) = −(x + 4)","r(x) = 0,5x","s(x) = 2 − 3(x − 1)"],"a":0,"e":"p(x) = 3x − 3 − 3x = −3: sabit fonksiyon; p(0) = p(1) = −3 ama 0 ≠ 1, bire bir değil. q(x) = −x − 4 (a = −1), r(x) = 0,5x (a = 0,5), s(x) = 5 − 3x (a = −3): a ≠ 0 olan doğrusal fonksiyonlar bire birdir. Önce sadeleştirmeden karar vermek hatalıdır: p'nin içinde x göründüğü hâlde x'ler birbirini götürür."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> −20 °C'deki buzun sabit ateşte ısıtılmasında sıcaklık (°C), dakika cinsinden t zamanına bağlı olarak T(t) = 4t − 20 (0 ≤ t ≤ 5), T(t) = 0 (5 &lt; t ≤ 45), T(t) = 2(t − 45) (45 &lt; t ≤ 75) parçalı fonksiyonuyla modelleniyor. Sıcaklık hangi anda 30 °C olur?","o":["60. dakikada","12,5. dakikada","15. dakikada","75. dakikada"],"a":0,"e":"30 °C yalnız 3. parçada alınır (1. parçanın değerleri −20 ile 0 arasında): 2(t − 45) = 30 → t − 45 = 15 → t = 60. 12,5, 1. parçanın formülünü tanım aralığına bakmadan kullanmaktır (4t − 20 = 30); 15, ötelemeyi unutmaktır (2t = 30); 75, 2 katsayısını unutmaktır (t − 45 = 30)."},
 {"tag":"bağlam","s":"Mutfak termometrelerinde görülen Fahrenheit ölçeği ile Celsius ölçeği arasında F(C) = 1,8C + 32 ilişkisi vardır. F'nin grafiği f(C) = C grafiğinden hangi dönüşümlerle elde edilir?","o":["1,8 kat dikey uzama, ardından 32 birim yukarı öteleme","1,8 kat dikey sıkışma, ardından 32 birim yukarı öteleme","32 birim yukarı öteleme, ardından 1,8 kat dikey uzama","1,8 kat dikey uzama, ardından 32 birim sola öteleme"],"a":0,"e":"F(C) = 1,8 · f(C) + 32: a = 1,8 &gt; 1 dikey uzama, sonra +32 yukarı. Sıkışma için 0 &lt; a &lt; 1 gerekirdi. Önce 32 yukarı sonra uzatmak 1,8(C + 32) = 1,8C + 57,6 verir: k, çarpmadan sonra eklenir. 32 birim sola öteleme de 1,8(C + 32) verir; aynı yanlış sonuç."},
 {"s":"Grafiği (1, 4) ve (3, −2) noktalarından geçen g fonksiyonu g(x) = a · f(x − r) + 1 biçiminde yazılıyor. a + r kaçtır?","o":["−1","5","−5","−2/3"],"a":0,"e":"Eğim a = (−2 − 4)/(3 − 1) = −3; g(x) = −3x + 7. −3(x − r) + 1 = −3x + 3r + 1 = −3x + 7 → 3r = 6 → r = 2. a + r = −3 + 2 = −1. Kontrol: g(1) = −3(−1) + 1 = 4 ✓. 5, eğimin işaretini kaybedip a = 3 almaktır; −5, −3(x − r)'yi −3x − 3r diye açıp r = −2 bulmaktır; −2/3 ise k = 1'i unutup 3r = 7 yazmaktır."},
 {"s":"\"Her a &gt; 0 için g(x) = a(x − r) + k fonksiyonu artandır\" önermesinin ispatında aşağıdaki adımlardan hangisi doğrudur?","o":["Keyfî x₁ &lt; x₂ için x₁ − r &lt; x₂ − r; a &gt; 0 ile çarpınca a(x₁ − r) &lt; a(x₂ − r) olur","g(1) &lt; g(2) olduğunu göstermek yeterlidir; bir örnek bütün x'ler için geçerlidir","x₁ &lt; x₂ ise a &gt; 0 ile çarpınca yön döner ve a(x₁ − r) &gt; a(x₂ − r) olur","g(x₁) = g(x₂) ise x₁ = x₂ olduğunu göstermek artanlığı kanıtlar"],"a":0,"e":"İspat keyfî x₁ &lt; x₂ ile başlar; r çıkarmak ve pozitif a ile çarpmak yönü korur, k eklemek de korur. Bir örnek (g(1) &lt; g(2)) \"her\" önermesini kanıtlamaz. Pozitif sayıyla çarpınca yön dönmez; dönseydi g azalan çıkardı. Son seçenek bire birliğin ispatıdır; bire bir olmak artan olmayı göstermez (azalan fonksiyonlar da bire birdir)."},
 {"s":"g(x) = −2x + m fonksiyonunun [1, 4] aralığındaki en büyük değeri 5'tir. Bu aralıktaki en küçük değeri kaçtır?","o":["−1","11","−3","En küçük değeri yoktur"],"a":0,"e":"a = −2 &lt; 0: azalan; en büyük değer sol uçta: g(1) = −2 + m = 5 → m = 7. En küçük değer sağ uçta: g(4) = −8 + 7 = −1. 11, fonksiyonu artan sanıp en büyük değeri x = 4'e koymaktır (m = 13, g(1) = 11); −3, m'yi en büyük değere eşit alıp m = 5 yazmaktır (g(4) = −3); aralık kapalı olduğu için en küçük değer vardır."},
 {"open":True,"s":"g(x) = −2 · f(x + 1) + 3 fonksiyonu veriliyor. a) g'yi ax + b biçiminde yaz ve grafiğin y = x'ten hangi dönüşümlerle elde edildiğini sırasıyla açıkla. b) g'nin sıfırını bul ve işaret tablosunu yap. c) g'nin azalan olduğunu keyfî x₁ &lt; x₂ ile ispatla. d) g'nin bire bir olduğunu ispatla. e) [−2, 2) aralığında g'nin en büyük ve en küçük değerini bul ya da neden olmadığını açıkla.","ans":"a) −2(x + 1) + 3 = −2x + 1. 2 kat dikey uzama ve x eksenine göre yansıma, 1 birim sola, 3 birim yukarı öteleme; O(0, 0) → (−1, 3). b) −2x + 1 = 0 → x = 1/2; a = −2 &lt; 0: x &lt; 1/2 için pozitif, x = 1/2'de 0, x &gt; 1/2 için negatif. c) x₁ &lt; x₂ ⇒ x₁ + 1 &lt; x₂ + 1 ⇒ (−2 ile çarp, yön döner) −2(x₁ + 1) &gt; −2(x₂ + 1) ⇒ (+3) g(x₁) &gt; g(x₂). d) g(x₁) = g(x₂) ⇒ −2(x₁ + 1) = −2(x₂ + 1) ⇒ (−2 ≠ 0'a böl) x₁ + 1 = x₂ + 1 ⇒ x₁ = x₂. e) Azalan: en büyük değer sol uçta g(−2) = 5 (−2 dahil); sağ uç 2 açık: değerler g(2) = −3'e yaklaşır ama ulaşmaz, en küçük değer yok. Görüntü kümesi (−3, 5].","e":"Dağılma ve dönüşüm sırası + sıfır x = 1/2 ve a &lt; 0'a göre tablo + negatifle çarpmada yön değişimiyle azalanlık ispatı + a ≠ 0'a bölmeyle bire birlik ispatı + açık uçta en küçük değerin olmadığının gerekçesi beklenir."},
 {"open":True,"s":"<b>Bilgi:</b> Isıtıcı gücü yarıya indirilince buzun sıcaklığı (°C) T(t) = 2t − 20 (0 ≤ t ≤ 10), T(t) = 0 (10 &lt; t ≤ 90), T(t) = t − 90 (90 &lt; t ≤ 150) parçalı fonksiyonuyla modelleniyor (t dakika). a) 1. ve 3. parçayı a · f(t − r) + k biçiminde yaz; a ve r'nin bağlamdaki anlamını açıkla. b) Tanım kümesini, görüntü kümesini, en küçük ve en büyük değeri yaz. c) T bire bir midir? Bir karşı örnekle ya da gerekçeyle açıkla. d) Sıcaklığın 25 °C olduğu anı bul. e) Sıcaklığın negatif olduğu zaman aralığını yaz.","ans":"a) 1. parça 2 · f(t − 10) (a = 2 °C/dk buzun ısınma hızı, r = 10: 0 °C'ye ulaşılan an); 3. parça f(t − 90) (a = 1 °C/dk suyun ısınma hızı, r = 90: erimenin bittiği an). b) Tanım kümesi [0, 150], görüntü kümesi [−20, 60]; en küçük −20 (t = 0), en büyük 60 (t = 150). c) Bire bir değildir: T(20) = T(50) = 0 ama 20 ≠ 50 (sabit parça). d) 25 °C yalnız 3. parçada: t − 90 = 25 → t = 115 dk. e) 2t − 20 &lt; 0 → t &lt; 10: [0, 10) aralığında negatif.","e":"Parçaların dönüşüm biçimi ve a, r'nin anlamı + kapalı tanım kümesinde uç değerler + sabit parçadan karşı örnek + doğru parçada denklem çözümü + işaret aralığında 0 ≤ t ve 10'un dahil olmaması beklenir."}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# ---------------- Simülasyon verileri ----------------
# Önerme sınayıcı: g(x) = a·x + b
PS=[
 {"t":"g(x) = 2x − 1 artandır: her x₁ &lt; x₂ için g(x₁) &lt; g(x₂).","a":2,"b":-1,"ty":"inc","tr":True,"pf":"x₁ &lt; x₂ ⇒ 2x₁ &lt; 2x₂ (pozitif 2 ile çarpma yönü korur) ⇒ 2x₁ − 1 &lt; 2x₂ − 1, yani g(x₁) &lt; g(x₂)."},
 {"t":"g(x) = −x + 3 artandır: her x₁ &lt; x₂ için g(x₁) &lt; g(x₂).","a":-1,"b":3,"ty":"inc","tr":False,"ex":"x₁ = 0 &lt; x₂ = 1 için g(0) = 3 &gt; g(1) = 2. Aslında her çift karşı örnektir: g azalandır (a = −1 &lt; 0)."},
 {"t":"g(x) = 4 bire birdir: g(x₁) = g(x₂) ise x₁ = x₂.","a":0,"b":4,"ty":"inj","tr":False,"ex":"g(1) = g(3) = 4 ama 1 ≠ 3. Sabit fonksiyonda farklı her iki girdi bir karşı örnektir."},
 {"t":"g(x) = 0,5(x − 2) + 1 bire birdir: g(x₁) = g(x₂) ise x₁ = x₂.","a":0.5,"b":0,"ty":"inj","tr":True,"pf":"0,5(x₁ − 2) + 1 = 0,5(x₂ − 2) + 1 ⇒ 0,5(x₁ − 2) = 0,5(x₂ − 2) ⇒ (0,5 ≠ 0'a böl) x₁ − 2 = x₂ − 2 ⇒ x₁ = x₂."},
 {"t":"g(x) = −3(x + 1) azalandır: her x₁ &lt; x₂ için g(x₁) &gt; g(x₂).","a":-3,"b":-3,"ty":"dec","tr":True,"pf":"x₁ &lt; x₂ ⇒ x₁ + 1 &lt; x₂ + 1 ⇒ (negatif −3 ile çarp, yön döner) −3(x₁ + 1) &gt; −3(x₂ + 1), yani g(x₁) &gt; g(x₂)."},
 {"t":"Her x için 2x &gt; x: g(x) = 2x'in grafiği her yerde y = x'in üstündedir.","a":2,"b":0,"ty":"above","tr":False,"ex":"x = −1 için 2 · (−1) = −2 &lt; −1. x ≤ 0 olan her x bir karşı örnektir (x = 0'da ikisi eşit)."},
 {"t":"Her x için x + 2 &gt; x: g(x) = x + 2'nin grafiği her yerde y = x'in üstündedir.","a":1,"b":2,"ty":"above","tr":True,"pf":"(x + 2) − x = 2 &gt; 0 her x için doğrudur: g'nin grafiği y = x'in her yerde 2 birim yukarısındadır (2 birim yukarı öteleme)."}]
# Buz verisi: parçalar (t0, t1, a, r, k) → T = a(t − r) + k
BZ=[{"ad":"P","end":75,"sx":5,"pc":[[0,5,4,5,0],[5,45,0,0,0],[45,75,2,45,0]]},
    {"ad":"P/2","end":150,"sx":10,"pc":[[0,10,2,10,0],[10,90,0,0,0],[90,150,1,90,0]]}]

SIM=r"""
/* --- yardımcılar --- */
document.head.insertAdjacentHTML('beforeend','<style>.svgwrap svg text{paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}.pw{display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap}.pw .br{font-size:2.4em;line-height:1;font-weight:200}.pw .cs{display:inline-flex;flex-direction:column;gap:2px}.sim select{font:inherit;padding:6px;border-radius:8px;max-width:100%}.sgT{border-collapse:collapse;width:auto;margin:6px 0;font-size:16px;display:table}.sgT th,.sgT td{border:1px solid var(--line);padding:4px 9px;text-align:center}</style>');
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b];}return a;}
function fmtN(v){if(v==null||!isFinite(v))return 'tanımsız';let r=Math.round(v*1000)/1000;if(Object.is(r,-0))r=0;return String(r).replace('.',',').replace('-','−');}
function fmtD(v,d){let s=v.toFixed(d);if(s.indexOf('.')>=0)s=s.replace(/0+$/,'').replace(/\.$/,'');if(s==='-0')s='0';return s.replace('.',',').replace('-','−');}
function fracS(n,d){if(d<0){n=-n;d=-d;}const g=gcd(n,d)||1;n/=g;d/=g;return d===1?fmtN(n):(n<0?'−':'')+Math.abs(n)+'/'+d;}
function toFr(v){if(!isFinite(v))return fmtN(v);for(let d=1;d<=64;d++){const n=Math.round(v*d);if(Math.abs(n/d-v)<1e-9)return fracS(n,d);}return fmtN(v);}
function numS(v){return Math.abs(v*4-Math.round(v*4))<1e-9?fmtN(v):toFr(v);}
function lin(a,b,v){v=v||'x';let s='';
  if(Math.abs(a)>1e-12){const A=numS(Math.abs(a));s=(a<0?'−':'')+(A==='1'?'':A.indexOf('/')>=0?'('+A+')':A)+v;}
  if(Math.abs(b)>1e-12||!s){const B=numS(Math.abs(b));s=s?s+(b<0?' − ':' + ')+B:(b<0?'−':'')+B;}
  return s;}
const eqN=(u,v)=>u===v||Math.abs(u-v)<1e-12;
function nice(r,n){const c=[1,2,2.5,5];let p=Math.pow(10,Math.floor(Math.log10(r/n)));for(let k=0;k<30;k++){for(const m of c){if(r/(m*p)<=n+1e-9)return m*p;}p*=10;}return p;}
function rng(vals,n){let lo=Math.min(...vals),hi=Math.max(...vals);if(hi-lo<1e-9){lo-=1;hi+=1;}const s=nice(hi-lo,n||8);
  let L=Math.floor(lo/s+1e-9)*s,H=Math.ceil(hi/s-1e-9)*s;if(H-hi<0.2*s)H+=s;if(lo!==0&&lo-L<0.2*s)L-=s;return {lo:L,hi:H,s};}
function plot(svg,o){svg.innerHTML='';const W=o.W||400,H=o.H||330,L=44,R=12,B=34;
  const T=o.yl?26:12;const X=x=>L+(x-o.x0)/(o.x1-o.x0)*(W-L-R),Y=y=>H-B-(y-o.y0)/(o.y1-o.y0)*(H-T-B);
  const ln=css('--line'),ink2=css('--ink2'),ink=css('--ink');
  const cid=svg.id+'Cp',defs=el('defs',{}),cp=el('clipPath',{id:cid});cp.appendChild(el('rect',{x:L,y:T,width:W-L-R,height:H-T-B}));defs.appendChild(cp);svg.appendChild(defs);
  const nx=Math.round((o.x1-o.x0)/o.sx),ny=Math.round((o.y1-o.y0)/o.sy);
  for(let i=0;i<=nx;i++){const x=o.x0+i*o.sx;svg.appendChild(el('line',{x1:X(x),y1:Y(o.y0),x2:X(x),y2:Y(o.y1),stroke:ln,'stroke-width':1}));if(!o.lx||i%o.lx===0)svg.appendChild(el('text',{x:X(x),y:H-B+15,'text-anchor':'middle','font-size':'11',fill:ink2},fmtN(x)));}
  for(let i=0;i<=ny;i++){const y=o.y0+i*o.sy;svg.appendChild(el('line',{x1:X(o.x0),y1:Y(y),x2:X(o.x1),y2:Y(y),stroke:ln,'stroke-width':1}));if(!o.ly||i%o.ly===0)svg.appendChild(el('text',{x:L-5,y:Y(y)+4,'text-anchor':'end','font-size':'11',fill:ink2},fmtN(y)));}
  if(o.y0<=0&&o.y1>=0)svg.appendChild(el('line',{x1:X(o.x0),y1:Y(0),x2:X(o.x1),y2:Y(0),stroke:ink,'stroke-width':1.6}));
  if(o.x0<=0&&o.x1>=0)svg.appendChild(el('line',{x1:X(0),y1:Y(o.y0),x2:X(0),y2:Y(o.y1),stroke:ink,'stroke-width':1.6}));
  if(o.xl)svg.appendChild(el('text',{x:W-R,y:H-3,'text-anchor':'end','font-size':'12','font-weight':'700',fill:ink},o.xl));
  if(o.yl)svg.appendChild(el('text',{x:4,y:4,'font-size':'12','font-weight':'700',fill:ink,'dominant-baseline':'hanging'},o.yl));
  const g=el('g',{'clip-path':'url(#'+cid+')'});svg.appendChild(g);
  return {X,Y,g,svg,o,inX:x=>x>=o.x0-1e-9&&x<=o.x1+1e-9,inY:y=>y>=o.y0-1e-9&&y<=o.y1+1e-9};}
function dot(P,x,y,col,r,lab,dx,dy,open){if(!P.inX(x)||!P.inY(y))return;P.svg.appendChild(el('circle',{cx:P.X(x),cy:P.Y(y),r:r||6,fill:open?css('--paper'):col,stroke:open?col:'#fff','stroke-width':open?2.5:2}));
  if(lab)P.svg.appendChild(el('text',{x:P.X(x)+(dx==null?9:dx),y:P.Y(y)+(dy==null?-8:dy),'text-anchor':dx<0?'end':'start','font-size':'13','font-weight':'700',fill:col},lab));}
function path(P,pts,at){P.g.appendChild(el('path',Object.assign({d:pts.map((q,i)=>(i?'L':'M')+P.X(q[0]).toFixed(1)+' '+P.Y(q[1]).toFixed(1)).join(' '),fill:'none'},at)));}
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
/* g(x) = a·f(x − r) + k yazımları */
function inS(r,v){return Math.abs(r)<1e-12?v:v+(r>0?' − ':' + ')+numS(Math.abs(r));}
function kS(k){return Math.abs(k)<1e-12?'':(k>0?' + ':' − ')+numS(Math.abs(k));}
function fS(a,r,k,v,nm){v=v||'x';nm=nm||'g';if(eqN(a,0))return nm+'('+v+') = '+numS(k);const ap=eqN(a,1)?'':eqN(a,-1)?'−':numS(a)+' · ';return nm+'('+v+') = '+ap+'f('+inS(r,v)+')'+kS(k);}
function eS(a,r,k,v){v=v||'x';if(Math.abs(r)<1e-12)return lin(a,k,v);const ap=eqN(a,1)?'':eqN(a,-1)?'−':numS(a);return ap+'('+inS(r,v)+')'+kS(k);}

/* --- Dönüşüm tezgâhı --- */
const DTT=[null,
 {ok:(a,b)=>eqN(a,2)&&eqN(b,-4),h:'İpucu: a eğimdir, a = 2. Sabit terim k − 2r = −4 olmalı: örneğin r = 2, k = 0 ya da r = 0, k = −4.'},
 {ok:(a,b)=>a<0&&eqN(-b/a,3),h:'İpucu: a negatif olmalı. Sıfır x = r − k/a; en kolayı k = 0 ve r = 3.'},
 {ok:(a,b)=>eqN(a,-2)&&eqN(b,3),h:'İpucu: eğim (−1 − 3)/(2 − 0) = −2. (r, k) olarak doğrunun bir noktasını seç: (0, 3) ya da (2, −1).'},
 {ok:(a,b,r,k)=>eqN(a,1)&&eqN(k,0)&&eqN(b,3),h:'İpucu: x + 3 = x − (−3): r = −3, yani 3 birim sola.'},
 {ok:(a,b,r,k)=>eqN(a,1)&&eqN(r,0)&&eqN(b,3),h:'İpucu: k = 3, yani 3 birim yukarı. Bir önceki görevle aynı doğru!'},
 {ok:(a,b)=>eqN(a,0)&&eqN(b,2),h:'İpucu: a = 0 seç; o zaman g(x) = k olur.'}];
function dtDraw(){const a=+$('#dtA').value,r=+$('#dtR').value,k=+$('#dtK').value,st=$('#dtStep').checked;
  $('#dtAo').value=fmtN(a);$('#dtRo').value=fmtN(r);$('#dtKo').value=fmtN(k);
  const b=k-a*r;
  const P=plot($('#dtSvg'),{H:360,x0:-8,x1:8,y0:-8,y1:8,sx:1,sy:1,lx:2,ly:2,xl:'x',yl:'y'});
  const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),ink2=css('--ink2'),bad=css('--bad');
  path(P,[[-8,-8],[8,8]],{stroke:ink2,'stroke-width':2,'stroke-dasharray':'6 5'});
  if(st&&!eqN(a,0)){path(P,[[-8,-8*a],[8,8*a]],{stroke:gd,'stroke-width':2.2,'stroke-dasharray':'3 4'});path(P,[[-8,a*(-8-r)],[8,a*(8-r)]],{stroke:ok,'stroke-width':2.2,'stroke-dasharray':'3 4'});}
  path(P,[[-8,a*-8+b],[8,a*8+b]],{stroke:nv,'stroke-width':4});
  if(!eqN(a,0)){const z=-b/a;dot(P,z,0,bad,5.5,'',0,0);}
  dot(P,0,0,ink2,4,'',0,0);dot(P,r,k,gd,6.5,'('+numS(r)+', '+numS(k)+')',9,-9);
  P.svg.appendChild(el('text',{x:52,y:44,'font-size':'13','font-weight':'700',fill:nv},fS(a,r,k)));
  P.svg.appendChild(el('text',{x:52,y:62,'font-size':'12','font-weight':'700',fill:ink2},'kesikli: y = x (referans)'));
  let h='<b style="font-size:19px">'+fS(a,r,k)+'</b>'+(eqN(a,0)?'':'<br>= '+eS(a,r,k)+' = <b>'+lin(a,b)+'</b>')+'<br>';
  const s=[];
  if(eqN(a,0))s.push('<span style="color:var(--bad)">a = 0: g(x) = '+numS(k)+' sabit fonksiyon.</span> Grafik yatay bir doğru; programdaki a ≠ 0 şartı yüzünden bu bir referans dönüşümü sayılmaz, ayrı bir fonksiyon olarak ele alınır.');
  else{const A=Math.abs(a);
    s.push((A>1?'|a| = '+numS(A)+' &gt; 1: dikey <b>uzama</b> (doğru dikleşir)':A<1?'|a| = '+numS(A)+' &lt; 1: dikey <b>sıkışma</b> (doğru yatıklaşır)':'|a| = 1: uzama ya da sıkışma yok')+(a<0?' ve a &lt; 0: x eksenine göre <b>yansıma</b>':''));
    s.push(eqN(r,0)?'r = 0: yatay öteleme yok':r>0?'f(x − '+numS(r)+'): '+numS(r)+' birim <b>sağa</b>':'f(x + '+numS(-r)+'): '+numS(-r)+' birim <b>sola</b>');
    s.push(eqN(k,0)?'k = 0: dikey öteleme yok':k>0?numS(k)+' birim <b>yukarı</b>':numS(-k)+' birim <b>aşağı</b>');}
  h+='Dönüşümler: '+s.map((t,i)=>(s.length>1?(i+1)+') ':'')+t).join(' · ')+'<br>';
  if(!eqN(a,0)){const z=-b/a;
    h+='O(0, 0) → <b>('+numS(r)+', '+numS(k)+')</b> · '+(a>0?'<b style="color:var(--ok)">artan</b>':'<b style="color:var(--bad)">azalan</b>')+' · sıfır x = −b/a = <b>'+numS(z)+'</b> · bire bir · görüntü kümesi ℝ<br>';
    h+='<span style="font-size:15px">Aynı doğruyu veren başka seçimler: yalnız dikey öteleme (r = 0, k = '+numS(b)+') · yalnız yatay öteleme (k = 0, r = '+numS(z)+')</span>';}
  else h+='Sabit fonksiyon: ne artan ne azalan · '+(eqN(b,0)?'her x bir sıfır':'sıfırı yok')+' · bire bir değil · görüntü kümesi {'+numS(b)+'}';
  const ti=+$('#dtTask').value;if(ti){const okT=DTT[ti].ok(a,b,r,k);h+='<div style="margin-top:8px;padding:6px 8px;border-radius:6px;background:var('+(okT?'--ok2':'--gold2')+')">'+(okT?'<b style="color:var(--ok)">✔ Görev tamamlandı!</b>'+(ti===6?' Ama dikkat: a = 0 olduğu için bu bir referans dönüşümü değil, sabit fonksiyon.':' Başka bir görev seç.'):DTT[ti].h)+'</div>';}
  $('#dtOut').innerHTML=h;}
['#dtA','#dtR','#dtK'].forEach(s=>$(s).addEventListener('input',dtDraw));['#dtStep','#dtTask'].forEach(s=>$(s).addEventListener('change',dtDraw));

/* --- İşaret tablosu oluşturucu --- */
function sgTbl(rows){return '<table class="sgT">'+rows.map((r,i)=>'<tr>'+r.map((c,j)=>j===0?'<th>'+c+'</th>':'<td'+(i===1&&(c==='+'||c==='−')?' style="font-weight:700;color:var('+(c==='+'?'--ok':'--bad')+')"':'')+'>'+c+'</td>').join('')+'</tr>').join('')+'</table>';}
function isDraw(){const a=+$('#isA').value,b=+$('#isB').value,x0=+$('#isX').value,rel=$('#isRel').value;
  $('#isAo').value=fmtN(a);$('#isBo').value=fmtN(b);$('#isXo').value=fmtN(x0);
  const g=x=>a*x+b;
  const P=plot($('#isSvg'),{H:320,x0:-8,x1:8,y0:-10,y1:10,sx:1,sy:2,lx:2,ly:1,xl:'x',yl:'y'});
  const ok=css('--ok'),bad=css('--bad'),nv=css('--navy2'),ink=css('--ink'),ink2=css('--ink2');
  const z=eqN(a,0)?null:-b/a,zc=z===null?null:clamp(z,-8,8);
  const segs=z===null?[[-8,8]]:[[-8,zc],[zc,8]];
  segs.forEach(([u,v])=>{if(v-u<1e-9)return;const m=g((u+v)/2),col=eqN(m,0)?ink2:m>0?ok:bad;
    path(P,[[u,g(u)],[v,g(v)]],{stroke:col,'stroke-width':4});
    if(!eqN(m,0))P.g.appendChild(el('line',{x1:P.X(u),y1:P.Y(0),x2:P.X(v),y2:P.Y(0),stroke:col,'stroke-width':8,'stroke-opacity':.45}));});
  if(z!==null)dot(P,z,0,ink,6,'x = '+numS(z),8,20);
  const y0=g(x0);P.g.appendChild(el('line',{x1:P.X(x0),y1:P.Y(0),x2:P.X(x0),y2:P.Y(clamp(y0,-10,10)),stroke:nv,'stroke-width':1.8,'stroke-dasharray':'4 4'}));dot(P,x0,y0,nv,6,'',0,0);
  P.svg.appendChild(el('text',{x:52,y:44,'font-size':'13','font-weight':'700',fill:nv},'g(x) = '+lin(a,b)));
  let h='<b>g(x) = '+lin(a,b)+'</b><br>';let tb,sol;
  if(z===null){const sg=b>0?'+':b<0?'−':'0';tb=sgTbl([['x','−∞','','+∞'],['g(x)','',sg,'']]);
    h+='a = 0: sabit fonksiyon; '+(eqN(b,0)?'her x için g(x) = 0 (her x bir sıfır)':'sıfırı yok, her x için '+(b>0?'pozitif':'negatif'))+'.<br>';
    const holds=rel==='&gt;'?b>0:rel==='≥'?b>=0:rel==='&lt;'?b<0:b<=0;sol=holds?'ℝ':'∅';}
  else{const L=a>0?'−':'+',R=a>0?'+':'−',zs=numS(z);tb=sgTbl([['x','−∞','',zs,'','+∞'],['g(x)','',L,'0',R,'']]);
    h+='Sıfır: '+lin(a,b)+' = 0 → x = −b/a = −('+numS(b)+')/('+numS(a)+') = <b>'+zs+'</b> · a '+(a>0?'&gt;':'&lt;')+' 0: sıfırın sağında <b>'+(a>0?'pozitif':'negatif')+'</b>, solunda '+(a>0?'negatif':'pozitif')+'.<br>';
    const right=(rel==='&gt;'||rel==='≥')===(a>0),cl=(rel==='≥'||rel==='≤');
    sol=right?(cl?'[':'(')+zs+', ∞)':'(−∞, '+zs+(cl?']':')');}
  h+=tb;
  const sgn=eqN(y0,0)?'0':y0>0?'pozitif':'negatif';
  h+='Deneme: x = '+fmtN(x0)+' → g('+fmtN(x0)+') = '+numS(y0)+' → <b>'+sgn+'</b> ✓ tabloyla uyumlu<br>';
  h+='g(x) '+rel+' 0 çözüm kümesi (tablodan): <b>'+sol+'</b>';
  $('#isOut').innerHTML=h;}
['#isA','#isB','#isX'].forEach(s=>$(s).addEventListener('input',isDraw));$('#isRel').addEventListener('change',isDraw);

/* --- Aralıkta en büyük / en küçük --- */
let MM={tm:null,list:[],px:null,end:null};
function mmStop(){if(MM.tm){clearTimeout(MM.tm);MM.tm=null;}}
function mmFix(e){mmStop();let p=+$('#mmP').value,q=+$('#mmQ').value;
  if(p>=q){if(e&&e.target&&e.target.id==='mmP'){q=p+1;if(q>6){q=6;p=5;}}else{p=q-1;if(p<-6){p=-6;q=-5;}}$('#mmP').value=p;$('#mmQ').value=q;}
  MM.list=[];MM.px=null;MM.end=null;mmDraw();}
function mmDraw(){const a=+$('#mmA').value,b=+$('#mmB').value,p=+$('#mmP').value,q=+$('#mmQ').value,lc=$('#mmL').value==='[',rc=$('#mmR').value===']';
  $('#mmAo').value=fmtN(a);$('#mmBo').value=fmtN(b);$('#mmPo').value=fmtN(p);$('#mmQo').value=fmtN(q);
  const g=x=>a*x+b,gp=g(p),gq=g(q);
  const RY=rng([gp,gq,0],8);
  const P=plot($('#mmSvg'),{H:330,x0:-8,x1:8,y0:RY.lo,y1:RY.hi,sx:1,sy:RY.s,lx:2,xl:'x',yl:'y'});
  const nv=css('--navy2'),ok=css('--ok'),ink2=css('--ink2'),gd=css('--gold');
  path(P,[[-8,g(-8)],[8,g(8)]],{stroke:ink2,'stroke-width':1.5,'stroke-opacity':.55});
  path(P,[[p,gp],[q,gq]],{stroke:nv,'stroke-width':5,'stroke-linecap':'butt'});
  [[p,gp],[q,gq]].forEach(([x,y])=>P.g.appendChild(el('line',{x1:P.X(-8),y1:P.Y(y),x2:P.X(x),y2:P.Y(y),stroke:ink2,'stroke-width':1.2,'stroke-dasharray':'4 4'})));
  /* görüntü kümesi şeridi (solda) */
  let lo,hi,loC,hiC;if(a>0){lo=gp;loC=lc;hi=gq;hiC=rc;}else if(a<0){lo=gq;loC=rc;hi=gp;hiC=lc;}else{lo=hi=b;loC=hiC=true;}
  const bx=P.X(-8)+8;P.svg.appendChild(el('line',{x1:bx,y1:P.Y(lo),x2:bx,y2:P.Y(hi),stroke:ok,'stroke-width':7,'stroke-opacity':.8}));
  [[lo,loC],[hi,hiC]].forEach(([y,c])=>P.svg.appendChild(el('circle',{cx:bx,cy:P.Y(y),r:5.5,fill:c?ok:css('--paper'),stroke:ok,'stroke-width':2.5})));
  dot(P,p,gp,nv,6.5,'',0,0,!lc);dot(P,q,gq,nv,6.5,'',0,0,!rc);
  if(MM.px!==null)dot(P,MM.px,g(MM.px),gd,6,'',0,0);
  const iv=(lc?'[':'(')+fmtN(p)+', '+fmtN(q)+(rc?']':')');
  let h='<b>g(x) = '+lin(a,b)+'</b>, x ∈ <b>'+iv+'</b><br>';
  if(eqN(a,0)){h+='a = 0: sabit fonksiyon. Aralıktaki her x için g(x) = '+numS(b)+'.<br>Görüntü kümesi <b>{'+numS(b)+'}</b> · en büyük = en küçük = <b>'+numS(b)+'</b> (uçlar açık olsa bile).';}
  else{h+=(a>0?'a &gt; 0: <b>artan</b> → en küçük değer sol uçta, en büyük değer sağ uçta aranır.':'a &lt; 0: <b>azalan</b> → en büyük değer sol uçta, en küçük değer sağ uçta aranır.')+'<br>';
    h+='Uç değerleri: g('+fmtN(p)+') = '+numS(gp)+(lc?'':' (alınmaz)')+' · g('+fmtN(q)+') = '+numS(gq)+(rc?'':' (alınmaz)')+'<br>';
    h+='Görüntü kümesi: <b>'+(loC?'[':'(')+numS(lo)+', '+numS(hi)+(hiC?']':')')+'</b><br>';
    const mx=hiC?'<b>'+numS(hi)+'</b> (x = '+fmtN(a>0?q:p)+' iken)':'<b>yok</b>: değerler '+numS(hi)+' sayısına yaklaşır ama ulaşmaz';
    const mn=loC?'<b>'+numS(lo)+'</b> (x = '+fmtN(a>0?p:q)+' iken)':'<b>yok</b>: değerler '+numS(lo)+' sayısına yaklaşır ama ulaşmaz';
    h+='En büyük değer: '+mx+'<br>En küçük değer: '+mn;}
  if(MM.list.length){h+='<div style="margin-top:6px;font-size:15px">'+MM.list.map(x=>'x = '+fmtD(x,4)+' → g(x) = '+fmtD(g(x),4)).join('<br>')+'</div>';
    if(!MM.tm&&MM.end!==null){const tgt=MM.end==='q'?q:p,gv=g(tgt),up=(MM.end==='q')===(a>0);
      h+=eqN(a,0)?'<div>Sabit fonksiyonda yaklaşmak bir şey değiştirmez: hep '+numS(b)+'.</div>':'<div style="margin-top:4px">Her adımda g(x), '+numS(gv)+' değerine biraz daha yaklaşıyor ama ona eşit olmuyor; çünkü x = '+fmtN(tgt)+' aralıkta değil. Hangi x\'i seçersen seç, x ile '+fmtN(tgt)+' arasındaki orta nokta daha '+(up?'büyük':'küçük')+' bir değer verir: bu uçta <b>en '+(up?'büyük':'küçük')+' değer yok</b>.</div>';}}
  $('#mmOut').innerHTML=h;}
function mmRun(){mmStop();const p=+$('#mmP').value,q=+$('#mmQ').value,lc=$('#mmL').value==='[',rc=$('#mmR').value===']';
  MM.list=[];MM.px=null;MM.end=null;
  if(lc&&rc){mmDraw();$('#mmOut').innerHTML+='<div style="margin-top:6px">İki uç da kapalı: uç değerler aralıkta, yaklaşmaya gerek yok. Bir ucu açık yap.</div>';return;}
  MM.end=!rc?'q':'p';const d=[(q-p)/2,0.1,0.01,0.001,0.0001],xs=d.map(t=>MM.end==='q'?q-t:p+t);
  if(!motionOn()){MM.list=xs;MM.px=xs[xs.length-1];mmDraw();return;}
  let i=0;const step=()=>{MM.list.push(xs[i]);MM.px=xs[i];i++;MM.tm=i<xs.length?setTimeout(step,650):null;mmDraw();};step();}
['#mmA','#mmB'].forEach(s=>$(s).addEventListener('input',()=>{mmStop();MM.list=[];MM.px=null;MM.end=null;mmDraw();}));
['#mmP','#mmQ'].forEach(s=>$(s).addEventListener('input',mmFix));['#mmL','#mmR'].forEach(s=>$(s).addEventListener('change',mmFix));$('#mmRun').onclick=mmRun;

/* --- Önerme sınayıcı --- */
const PS=__PS__;
let PSS={i:0,score:0,done:{},cx:false};
function psLoad(){$('#psSel').innerHTML=PS.map((q,i)=>'<option value="'+i+'">'+(i+1)+') '+q.t.replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/</g,'&lt;').replace(/>/g,'&gt;')+'</option>').join('');$('#psSel').value=PSS.i;PSS.cx=false;$('#psFb').innerHTML='';psDraw();}
function psDraw(){PSS.i=+$('#psSel').value;const q=PS[PSS.i],x1=+$('#psX1').value,x2=+$('#psX2').value;$('#psX1o').value=fmtN(x1);$('#psX2o').value=fmtN(x2);
  const one=q.ty==='above';$('#psX2').disabled=one;
  const g=x=>q.a*x+q.b;const RY=rng([g(-6),g(6),-6,6].map(v=>clamp(v,-20,20)),8);
  const P=plot($('#psSvg'),{H:320,x0:-6,x1:6,y0:RY.lo,y1:RY.hi,sx:1,sy:RY.s,lx:2,xl:'x',yl:'y'});
  const nv=css('--navy2'),gd=css('--gold'),ink2=css('--ink2'),bad=css('--bad'),ok=css('--ok');
  if(one)path(P,[[-6,-6],[6,6]],{stroke:ink2,'stroke-width':2,'stroke-dasharray':'6 5'});
  path(P,[[-6,g(-6)],[6,g(6)]],{stroke:nv,'stroke-width':3.5});
  const pts=one?[[x1,nv,'x₁']]:[[x1,nv,'x₁'],[x2,gd,'x₂']];
  pts.forEach(([x,c,l])=>{P.g.appendChild(el('line',{x1:P.X(x),y1:P.Y(0),x2:P.X(x),y2:P.Y(clamp(g(x),RY.lo,RY.hi)),stroke:c,'stroke-width':1.6,'stroke-dasharray':'4 4'}));dot(P,x,g(x),c,6.5,'',0,0);dot(P,x,0,c,4,l,-4,22);});
  if(one)dot(P,x1,x1,ink2,5,'',0,0);
  let h='<b>'+q.t+'</b><br>',cx=false;
  if(q.ty==='above'){const d=g(x1)-x1;h+='x = '+fmtN(x1)+': g(x) = '+numS(g(x1))+', x = '+fmtN(x1)+' → ';cx=!(d>1e-12);
    h+=cx?'<b style="color:var(--bad)">Karşı örnek!</b> '+numS(g(x1))+(eqN(d,0)?' = ':' &lt; ')+fmtN(x1)+'.':'<span style="color:var(--ok)">Bu x önermeyi destekliyor</span> ('+numS(g(x1))+' &gt; '+fmtN(x1)+'); ama bir örnek ispat değildir.';}
  else if(eqN(x1,x2))h+='x₁ ile x₂ aynı: önermeyi sınamak için iki <b>farklı</b> girdi seç.';
  else if(q.ty==='inj'){const e=eqN(g(x1),g(x2));cx=e;h+='g('+fmtN(x1)+') = '+numS(g(x1))+', g('+fmtN(x2)+') = '+numS(g(x2))+' → ';
    h+=e?'<b style="color:var(--bad)">Karşı örnek!</b> Farklı iki girdi aynı çıktıyı verdi.':'<span style="color:var(--ok)">Farklı girdiler farklı çıktılar verdi</span>: bu çift önermeyi destekliyor; ama bir çift ispat değildir.';}
  else{const lo=Math.min(x1,x2),hi=Math.max(x1,x2),gl=g(lo),gh=g(hi),good=q.ty==='inc'?gl<gh-1e-12:gl>gh+1e-12;cx=!good;
    h+=fmtN(lo)+' &lt; '+fmtN(hi)+' ve g('+fmtN(lo)+') = '+numS(gl)+', g('+fmtN(hi)+') = '+numS(gh)+' → ';
    h+=good?'<span style="color:var(--ok)">Bu çift önermeyi destekliyor</span>; ama bir çift ispat değildir.':'<b style="color:var(--bad)">Karşı örnek!</b> Küçük girdi '+(q.ty==='inc'?'küçük':'büyük')+' çıktı vermedi.';}
  if(cx)PSS.cx=true;
  const n=Object.keys(PSS.done).length;h+='<br><span style="font-size:15px">Puan: '+PSS.score+' / '+PS.length+' · karar verilen önerme: '+n+(n===PS.length?' <b style="color:var(--ok)">✔ Hepsi tamam</b>':'')+'</span>';
  $('#psOut').innerHTML=h;}
function psVerdict(v){const q=PS[PSS.i],right=(v===q.tr);let first=false;if(!(PSS.i in PSS.done)){PSS.done[PSS.i]=right;if(right)PSS.score++;first=true;}
  let h;if(right)h='<b style="color:var(--ok)">✔ Doğru karar'+(first?'':' (puan ilk kararda verilir)')+'.</b> '+(q.tr?'Denediğin çiftler yalnız destekler; önermenin ispatı: '+q.pf:'Tek bir karşı örnek önermeyi çürütmeye yeter: '+q.ex+(PSS.cx?' Sen de bir karşı örnek buldun.':''));
  else h='<b style="color:var(--bad)">✘ Bu karar yanlış.</b> '+(q.tr?'Bu önerme doğru: hiçbir çift karşı örnek olamaz. İspat: '+q.pf:'Bu önerme yanlış. '+q.ex+(PSS.cx?'':' Kaydırıcılarla bu karşı örneği kur.'));
  $('#psFb').innerHTML='<div class="readout" style="display:block">'+h+'</div>';psDraw();}
$('#psSel').addEventListener('change',()=>{PSS.cx=false;$('#psFb').innerHTML='';psDraw();});['#psX1','#psX2'].forEach(s=>$(s).addEventListener('input',psDraw));
$('#psT').onclick=()=>psVerdict(true);$('#psF').onclick=()=>psVerdict(false);$('#psNext').onclick=()=>{$('#psSel').value=(PSS.i+1)%PS.length;PSS.cx=false;$('#psFb').innerHTML='';psDraw();};

/* --- Isıtılan buz --- */
const BZ=__BZ__;
const BZD=['buz ısınıyor','buz eriyor: sıcaklık sabit','su ısınıyor'];
let BZS={raf:null};
function bzStop(){if(BZS.raf){cancelAnimationFrame(BZS.raf);BZS.raf=null;$('#bzRun').textContent='Isıt ▶';}}
function bzPiece(D,t){for(let i=0;i<D.pc.length;i++){const c=D.pc[i];if(i===0?t<=c[1]+1e-9:(t>c[0]+1e-9&&t<=c[1]+1e-9))return i;}return D.pc.length-1;}
const bzT=(c,t)=>c[2]*(t-c[3])+c[4];
function bzLoad(){bzStop();const D=BZ[+$('#bzSel').value];$('#bzT').max=D.end;$('#bzT').value=0;bzDraw();}
function bzDraw(){const D=BZ[+$('#bzSel').value],t=+$('#bzT').value;$('#bzTo').value=fmtN(t);
  const P=plot($('#bzSvg'),{H:320,x0:0,x1:D.end,y0:-30,y1:70,sx:D.sx,sy:10,lx:3,ly:1,xl:'t (dk)',yl:'T (°C)'});
  const cols=[css('--navy2'),css('--gold'),css('--ok')],ink=css('--ink'),ink2=css('--ink2');
  D.pc.forEach((c,i)=>path(P,[[c[0],bzT(c,c[0])],[c[1],bzT(c,c[1])]],{stroke:cols[i],'stroke-width':4.5,'stroke-linecap':'round'}));
  const i=bzPiece(D,t),c=D.pc[i],T=bzT(c,t);
  P.g.appendChild(el('line',{x1:P.X(t),y1:P.Y(-30),x2:P.X(t),y2:P.Y(T),stroke:ink2,'stroke-width':1.3,'stroke-dasharray':'4 4'}));
  dot(P,t,T,cols[i],7,fmtN(T)+' °C',t>D.end*0.7?-10:10,-10);
  const iv=i===0?'0 ≤ t ≤ '+c[1]:c[0]+' &lt; t ≤ '+c[1];
  const form=c[2]===0?'T(t) = 0 (sabit fonksiyon)':fS(c[2],c[3],c[4],'t','T')+' = '+lin(c[2],c[4]-c[2]*c[3],'t');
  let h='t = '+fmtN(t)+' dk · <b>'+(i+1)+'. parça</b> ('+iv+'): '+form+'<br>';
  h+='T('+fmtN(t)+') = <b>'+numS(T)+' °C</b> · '+BZD[i]+(c[2]?' · ısınma hızı (eğim) '+numS(c[2])+' °C/dk':' · eğim 0')+'<br>';
  const p1=D.pc[0],p3=D.pc[2];
  h+='<span style="font-size:15px">Tanım kümesi [0, '+D.end+'] · görüntü kümesi [−20, 60] · en küçük −20 (t = 0) · en büyük 60 (t = '+D.end+') · sıfırlar: ['+p1[1]+', '+p3[0]+'] aralığındaki her t · bire bir değil: T('+(p1[1]+10)+') = T('+(p1[1]+30)+') = 0 · artan parçalar [0, '+p1[1]+'] ve ['+p3[0]+', '+D.end+'], sabit parça ('+p1[1]+', '+p3[0]+']</span>';
  $('#bzOut').innerHTML=h;}
function bzRun(){if(BZS.raf){bzStop();return;}const D=BZ[+$('#bzSel').value];let t0=+$('#bzT').value;if(t0>=D.end-1e-9)t0=0;
  if(!motionOn()){$('#bzT').value=D.end;bzDraw();return;}
  $('#bzRun').textContent='Durdur ⏸';const s0=performance.now(),dur=7000*(D.end-t0)/D.end;
  const step=now=>{const f=Math.min(1,(now-s0)/dur);$('#bzT').value=Math.round((t0+(D.end-t0)*f)*2)/2;bzDraw();if(f<1)BZS.raf=requestAnimationFrame(step);else{BZS.raf=null;$('#bzRun').textContent='Isıt ▶';}};BZS.raf=requestAnimationFrame(step);}
$('#bzSel').addEventListener('change',bzLoad);$('#bzT').addEventListener('input',()=>{bzStop();bzDraw();});$('#bzRun').onclick=bzRun;
function stopAll(){mmStop();bzStop();if(MM.end!==null&&MM.list.length)mmDraw();}
""".replace('__PS__',J(PS)).replace('__BZ__',J(BZ))

# ---------------- Sayısal doğrulamalar ----------------
def tr(a,r,k):
    """g(x) = a(x − r) + k → (eğim, sabit terim)"""
    a,r,k=Fr(a),Fr(r),Fr(k); return (a,k-a*r)
def ev(ab,x): return ab[0]*Fr(x)+ab[1]
def zero(ab): return -ab[1]/ab[0]
def mm(ab,p,lc,q,rc):
    """aralıkta (en küçük, en büyük, görüntü) ; None = yok"""
    a=ab[0]; gp,gq=ev(ab,p),ev(ab,q)
    if a==0: return (gp,gp,('{',gp))
    lo,loC,hi,hiC=(gp,lc,gq,rc) if a>0 else (gq,rc,gp,lc)
    # örnekleyerek denetle
    xs=[Fr(p)+(Fr(q)-Fr(p))*Fr(i,400) for i in range(401)]
    xs=[x for x in xs if (x>p or (x==p and lc)) and (x<q or (x==q and rc))]
    vals=[ev(ab,x) for x in xs]
    assert min(vals)>=lo and max(vals)<=hi
    if loC: assert min(vals)==lo
    else: assert min(vals)>lo
    if hiC: assert max(vals)==hi
    else: assert max(vals)<hi
    return (lo if loC else None, hi if hiC else None, (loC,lo,hi,hiC))
def inc_check(ab):
    xs=[Fr(k,3) for k in range(-30,31)]
    return all(ev(ab,x1)<ev(ab,x2) for x1 in xs for x2 in xs if x1<x2)
def dec_check(ab):
    xs=[Fr(k,3) for k in range(-30,31)]
    return all(ev(ab,x1)>ev(ab,x2) for x1 in xs for x2 in xs if x1<x2)
def inj_check(ab):
    xs=[Fr(k,3) for k in range(-30,31)]
    return all(ev(ab,x1)!=ev(ab,x2) for x1 in xs for x2 in xs if x1!=x2)
# 3.1 referans
REF=(Fr(1),Fr(0)); assert inc_check(REF) and inj_check(REF) and zero(REF)==0
# Genel ispatların örneklemeyle denetimi: a>0 artan, a<0 azalan, a≠0 bire bir, a=0 değil
for a2 in range(-6,7):
    for r2 in range(-3,4):
        for k2 in (-2,0,3):
            ab=tr(Fr(a2,2),r2,k2)
            if a2>0: assert inc_check(ab) and inj_check(ab)
            if a2<0: assert dec_check(ab) and inj_check(ab)
            if a2==0: assert not inj_check(ab) and not inc_check(ab) and not dec_check(ab)
            if a2!=0: assert zero(ab)==r2-Fr(k2)/Fr(a2,2)   # x = r − k/a
            assert ev(ab,r2)==k2   # O(0,0) → (r, k)
# 3.2 şekil: 2(x − 2) + 1
assert tr(2,2,1)==(2,-3) and ev(tr(2,2,1),2)==1 and ev(tr(2,2,0),2)==0
# 3.3 açılımlar
assert tr(-3,-2,4)==(-3,-2) and tr(2,3,1)==(2,-5)
for (r_,k_) in [(0,-6),(3,0),(4,2)]: assert tr(2,r_,k_)==(2,-6)
for x in range(-5,6): assert tr(1,3,0)==tr(1,0,-3)   # 3 sağa = 3 aşağı
# 3.5 işaret
assert zero((Fr(2),Fr(-6)))==3 and ev((2,-6),0)==-6 and ev((2,-6),5)==4
assert zero((Fr(-3),Fr(6)))==2 and ev((-3,6),0)==6 and ev((-3,6),3)==-3
assert zero(tr(2,1,-4))==3
# 3.8 en büyük-en küçük: 2x + 1
G=(Fr(2),Fr(1))
assert mm(G,0,True,3,True)[:2]==(1,7) and mm(G,0,False,3,False)[:2]==(None,None)
assert mm(G,0,True,3,False)[:2]==(1,None) and mm(G,0,False,3,True)[:2]==(None,7)
assert mm((Fr(-1),Fr(5)),0,True,3,False)[:2]==(None,5) and ev((-1,5),3)==2
for M in [Fr(k,2) for k in range(-10,11)]:   # ℝ'de en büyük değer yok
    assert (2*M+1>M) if M>-1 else (ev(G,0)>M)
# 3.9 buz
def T1(t):
    t=Fr(t)
    if t<=5: return 4*t-20
    if t<=45: return Fr(0)
    return 2*(t-45)
assert [T1(t) for t in (0,5,15,30,45,55,65,75)]==[-20,0,0,0,0,20,40,60]
assert 4*(Fr(5)-5)==0 and tr(4,5,0)==(4,-20) and tr(2,45,0)==(2,-90)
assert Fr(20,5)==4 and Fr(60,30)==2 and T1(10)==T1(30)==0 and [t for t in range(0,76) if T1(t)==20]==[55]
assert min(T1(Fr(k,2)) for k in range(0,151))==-20 and max(T1(Fr(k,2)) for k in range(0,151))==60
assert abs(334/2.09/4-40)<0.5 and abs(4.18/2.09-2)<0.05   # erime ≈ 40 dk; buz ≈ 2 kat hızlı (öz ısılar ≈ 2,09 ve 4,18 J/(g·°C), erime ısısı ≈ 334 J/g)
def T2(t):
    t=Fr(t)
    if t<=10: return 2*t-20
    if t<=90: return Fr(0)
    return t-90
assert T2(0)==-20 and T2(10)==0 and T2(90)==0 and T2(150)==60 and T2(115)==25 and T2(20)==T2(50)==0
assert [t for t in range(0,151) if T2(t)<0]==list(range(0,10)) and [t for t in range(0,151) if T2(t)==20]==[110]
# Günlük yaşam
assert [t for t in range(0,76) if T1(t)==30]==[60] and 4*Fr(25,2)-20==30
S=tr(3,10,20); assert S==(3,-10) and ev(S,10)==20 and ev(S,30)==80 and 10+Fr(80,3)==Fr(110,3) and Fr(110,3)-36==Fr(2,3)
X=tr(16,9,2); assert X==(16,-142) and ev(X,Fr(43,4))==30 and Fr(28,16)==Fr(7,4) and ev(tr(16,10,2),Fr(47,4))==30
B=(Fr(-8),Fr(100)); assert zero(B)==Fr(25,2) and mm(B,0,False,Fr(25,2),True)[:2]==(0,None) and ev(B,10)==20
# Çözümlü
g1=tr(Fr(-1,2),-4,3); assert g1==(Fr(-1,2),1) and zero(g1)==2 and ev(g1,-4)==3
g2=tr(3,1,-9); assert g2==(3,-12) and zero(g2)==4 and ev(g2,0)==-12 and ev(g2,5)==3 and 1-Fr(-9,3)==4
a3=Fr(4-(-5),2-(-1)); assert a3==3 and tr(3,2,4)==tr(3,-1,-5)==(3,-2)
g4=tr(-2,2,0); assert g4==(-2,4) and ev(g4,-1)==6 and ev(g4,3)==-2
assert mm(g4,-1,True,3,True)[:2]==(-2,6) and mm(g4,-1,True,3,False)[:2]==(None,6) and mm(g4,-1,False,3,False)[:2]==(None,None)
for (aa,kk) in [(2,2),(-2,2)]:
    ab=tr(aa,1,kk); assert sorted([ev(ab,-1),ev(ab,3)])==[-2,6]
sols=[(aa,kk) for aa in [Fr(k,2) for k in range(-12,13)] for kk in range(-10,11) if aa!=0 and sorted([ev(tr(aa,1,kk),-1),ev(tr(aa,1,kk),3)])==[-2,6]]
assert sols==[(-2,2),(2,2)]
# Mini
assert not all(2*x>x for x in range(-5,6)) and not 2*(-1)>-1 and 6>3
assert [x for x in [Fr(k,2) for k in range(-20,21)] if -2*x+6>0]==[x for x in [Fr(k,2) for k in range(-20,21)] if x<3]
assert -3+3==0 and abs(-3+3)-2==-2 and tr(1,-3,-2)==(1,1)
# Test
assert tr(2,3,1)==(2,-5) and (2,-5) not in [(2,-2),(2,7),(2,-7)] and tr(2,0,0)==(2,0)
assert tr(-1,0,2)==(-1,2)
assert zero((Fr(-3),Fr(6)))==2 and ev((-3,6),0)>0 and ev((-3,6),3)<0 and Fr(6,-3)==-2
U=(Fr(15),Fr(20)); assert mm(U,1,True,6,True)[:2]==(35,110) and ev(U,0)==20 and 15*6==90
assert tr(1,-3,-2)==(1,1) and tr(1,3,-2)==(1,-5) and tr(1,-3,2)==(1,5) and tr(1,3,2)==(1,-1)
q6=(Fr(-2),Fr(5)); assert ev(q6,-1)==7 and ev(q6,3)==-1 and mm(q6,-1,False,3,True)[:2]==(-1,None)
P_=(Fr(3)-3,Fr(-3)); assert P_==(0,-3) and tr(-1,-4,0)==(-1,-4) and tr(Fr(1,2),0,0)==(Fr(1,2),0) and tr(-3,1,2)==(-3,5)
assert not inj_check(P_) and all(inj_check(v) for v in [(Fr(-1),Fr(-4)),(Fr(1,2),Fr(0)),(Fr(-3),Fr(5))])
assert [t for t in [Fr(k,2) for k in range(0,151)] if T1(t)==30]==[60] and Fr(50,4)==Fr(25,2) and Fr(30,2)+0==15 and 30+45==75 and T1(75)==60!=30 and T1(15)==0
F=(Fr(9,5),Fr(32)); assert tr(Fr(9,5),0,32)==F and (Fr(9,5),Fr(9,5)*32)==(Fr(9,5),Fr(288,5)) and Fr(288,5)==Fr(576,10)
a10=Fr(-2-4,3-1); assert a10==-3; b10=4-a10*1; assert b10==7
r10=[r for r in [Fr(k,3) for k in range(-30,31)] if tr(a10,r,1)==(a10,b10)]; assert r10==[2] and a10+r10[0]==-1
assert 3+2==5 and -3+(-2)==-5 and -3+Fr(7,3)==Fr(-2,3) and ev(tr(-3,2,1),1)==4 and ev(tr(-3,2,1),3)==-2
for m in range(-20,21):
    ab=(Fr(-2),Fr(m))
    if mm(ab,1,True,4,True)[1]==5: assert m==7 and mm(ab,1,True,4,True)[0]==-1
assert ev((-2,13),4)==5 and ev((-2,13),1)==11 and ev((-2,5),4)==-3
# Açık uçlu
o1=tr(-2,-1,3); assert o1==(-2,1) and zero(o1)==Fr(1,2) and ev(o1,-1)==3 and dec_check(o1) and inj_check(o1)
assert mm(o1,-2,True,2,False)[:2]==(None,5) and ev(o1,2)==-3
assert tr(2,10,0)==(2,-20) and tr(1,90,0)==(1,-90)
# Önerme sınayıcı verileri
for q in PS:
    ab=(Fr(q["a"]).limit_denominator(100),Fr(q["b"]))
    truth={'inc':inc_check,'dec':dec_check,'inj':inj_check}.get(q["ty"])
    if truth: assert truth(ab)==q["tr"], q["t"]
    else: assert all(ev(ab,x)>x for x in [Fr(k,3) for k in range(-30,31)])==q["tr"]
    assert ("pf" in q)==q["tr"] and ("ex" in q)==(not q["tr"])
assert tr(Fr(1,2),2,1)==(Fr(1,2),0) and tr(-3,-1,0)==(-3,-3)
assert ev((Fr(-1),Fr(3)),0)==3 and ev((Fr(-1),Fr(3)),1)==2 and 2*(-1)==-2
# Dönüşüm tezgâhı görevleri: sürgü adımlarıyla (a: 0,5; r, k: 0,5) ulaşılabilir çözüm var mı?
grid=[Fr(k,2) for k in range(-10,11)]; agrid=[Fr(k,2) for k in range(-6,7)]
def reach(f): return any(f(a,*tr(a,r,k)[1:],r,k) for a in agrid for r in grid for k in grid)
assert reach(lambda a,b,r,k:a==2 and b==-4)
assert reach(lambda a,b,r,k:a<0 and -b/a==3)
assert reach(lambda a,b,r,k:a==-2 and b==3)
assert reach(lambda a,b,r,k:a==1 and k==0 and b==3)
assert reach(lambda a,b,r,k:a==1 and r==0 and b==3)
assert reach(lambda a,b,r,k:a==0 and b==2)
assert tr(2,1,1)==(2,-1) and tr(1,2,2)==(1,0)   # başlangıç ve gözlem sorusu 1
assert mm((Fr(-1),Fr(2)),-2,True,4,False)[:2]==(None,4)   # gözlem sorusu 2
# Buz verisi (JS) Python ile aynı
for D,TT in zip(BZ,(T1,T2)):
    for (t0,t1,a_,r_,k_) in D["pc"]:
        for t in (t0,t1,Fr(t0+t1,2)): assert a_*(Fr(t)-r_)+k_==TT(t)   # parçalar uçlarda birleşir (sürekli)

# ---------------- Yapı denetimleri ----------------
mc=[q for q in QUIZ_L if not q.get("open")]
assert len(QUIZ_L)==14 and len(mc)==12 and sum(1 for q in QUIZ_L if q.get("open"))==2
assert sum(1 for q in QUIZ_L if q.get("tag")=="bağlam")>=3
assert all(q["a"]==0 and len(q["o"])==4 and len(set(q["o"]))==4 for q in mc+MINI_L) and len(MINI_L)==3
assert all(q.get("e") for q in QUIZ_L+MINI_L) and all(q.get("ans") for q in QUIZ_L if q.get("open"))
plain=lambda s:_html.unescape(re.sub(r'<[^>]+>','',s))
longest=sum(1 for q in mc if all(len(plain(q["o"][0]))>len(plain(o)) for o in q["o"][1:]))
assert longest<=4, longest
print('Doğru seçeneğin en uzun olduğu soru sayısı:',longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get("tag")=="bağlam"))
ALL=SEC+MINI+QUIZ+SIM
for bad in ['Ali Han','{{']: assert bad not in ALL
# Program sınırı: örtenlik, teklik-çiftlik, bileşke, ters fonksiyon işlenmez; H11 (mutlak değerli denklem) teste girmez
for bad in ['örten','Örten','çift fonksiyon','tek fonksiyon','teklik','çiftlik','bileşke','ters fonksiyon','Fen lisesi derinliği']: assert bad not in ALL, bad
assert all('|' not in json.dumps(q,ensure_ascii=False) for q in QUIZ_L)
assert SEC.count('class="sim"')==5 and SEC.count('Bu simülasyon neyi gösteriyor?')==5 and SEC.count('class="hint"')==5
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and 'Hafta 11' in t8 and '5–12' in t8
t1=SEC.split('id="t1"')[1].split('id="t2"')[0]
CODES=['MAT.9.2.1']
CRUMB='Matematik · Tema 2 Nicelikler ve Değişimler · Hafta 10 · '+', '.join(CODES)
assert all(c in CRUMB and c in t1 for c in CODES) and 'Program çıktıları' in t1
# HTML metninde çıplak "<" kalmasın (etiket dışı)
for blk in [SEC]+[q["s"] for q in QUIZ_L+MINI_L]+[o for q in mc+MINI_L for o in q["o"]]+[q["e"] for q in QUIZ_L+MINI_L]+[q.get("ans","") for q in QUIZ_L]+[p["t"] for p in PS]+[p.get("pf","")+p.get("ex","") for p in PS]:
    assert not re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]

OUT='mat-h10.html'
build({'TITLE':'Matematik 9 · Hafta 10 · Doğrusal Referans Fonksiyon ve Dönüşümler','CRUMB':CRUMB,'SUBTITLE':'f(x) = x, g(x) = a · f(x − r) + k, işaret tablosu, artanlık ve bire birlik ispatı, aralıkta en büyük-en küçük değer','PALETTE':PALETTES['mat'],'FOOT':'Fen Lisesi 9 · Matematik · Tema 2 · Hafta 10 · MAT.9.2.1','KEY':'ah9-mat-h10','PACKAGE':'Matematik 9 · Tema 2 · Hafta 10 · Doğrusal referans fonksiyon ve dönüşümler','PAKET':'mat-h10','HAFTA':'10','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'dtDraw();isDraw();mmDraw();psLoad();bzLoad();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
