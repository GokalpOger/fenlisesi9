import json, os, re, html as _html
from fractions import Fraction as Fr
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---------------- Statik sayı doğrusu (SVG) ----------------
def fmt(v):
    v=Fr(v).limit_denominator(1000)
    s=str(int(v)) if v.denominator==1 else ('%g'%float(v))
    return s.replace('.',',').replace('-','−')
def nlsvg(ivs,x0,x1,label):
    """ivs: [(lo, lo_kapalı, hi, hi_kapalı)], None = sonsuz."""
    W,H,L,Rr,y=320,62,20,20,26
    X=lambda x:L+(Fr(x)-x0)/(x1-x0)*(W-L-Rr)
    f=lambda v:'%.1f'%float(v)
    o=['<svg viewBox="0 0 %d %d" width="%d" style="max-width:100%%;height:auto;display:block;margin:8px 0" role="img" aria-label="%s">'%(W,H,W,label)]
    o.append('<line x1="%s" y1="%d" x2="%s" y2="%d" style="stroke:var(--ink);stroke-width:1.8"/>'%(f(X(x0)-12),y,f(X(x1)+12),y))
    for x in range(x0,x1+1):
        o.append('<line x1="%s" y1="%d" x2="%s" y2="%d" style="stroke:var(--ink);stroke-width:1.2"/>'%(f(X(x)),y-5,f(X(x)),y+5))
        o.append('<text x="%s" y="%d" text-anchor="middle" style="fill:var(--ink2);font-size:11px">%s</text>'%(f(X(x)),y+22,fmt(x)))
    for (lo,lc,hi,hc) in ivs:
        a=X(lo) if lo is not None else X(x0)-12; b=X(hi) if hi is not None else X(x1)+12
        o.append('<line x1="%s" y1="%d" x2="%s" y2="%d" style="stroke:var(--navy2);stroke-width:6;stroke-opacity:.8"/>'%(f(a),y,f(b),y))
        if lo is None: o.append('<polygon points="%s,%d %s,%d %s,%d" style="fill:var(--navy2)"/>'%(f(a-6),y,f(a+6),y-7,f(a+6),y+7))
        if hi is None: o.append('<polygon points="%s,%d %s,%d %s,%d" style="fill:var(--navy2)"/>'%(f(b+6),y,f(b-6),y-7,f(b-6),y+7))
        for (v,c) in ((lo,lc),(hi,hc)):
            if v is not None:
                o.append('<circle cx="%s" cy="%d" r="6" style="fill:%s;stroke:var(--navy2);stroke-width:2.5"/>'%(f(X(v)),y,'var(--navy2)' if c else 'var(--paper)'))
    o.append('</svg>')
    return ''.join(o)

FR=lambda a,b:'<span class="frac"><span>%s</span><span>%s</span></span>'%(a,b)
FIG_A=nlsvg([(None,False,-2,True)],-6,3,'Sayı doğrusunda x ≤ −2')
FIG_B=nlsvg([(2,False,6,True)],-1,8,'Sayı doğrusunda (2, 6] aralığı')
FIG_C=nlsvg([(None,False,-1,False),(3,True,None,False)],-4,6,'Sayı doğrusunda x &lt; −1 veya x ≥ 3')

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Doğrusal denklem ve eşitsizlikler: dengeyi koru, yönü izle</h1>
  <p class="lead">Dört haftadır doğruları, eğimleri ve V grafiklerini okuyorsun. Bu hafta o grafiklerin arkasındaki soruları cebirle cevaplayacağız: "Hangi x için iki taraf eşit?" (denklem) ve "Hangi x'ler için bir taraf daha büyük?" (eşitsizlik). Denklem bir terazidir: iki kefeye aynı işlemi yaptıkça denge bozulmaz. Eşitsizlik ise hangi kefenin ağır bastığını söyleyen bir terazidir: iki tarafı negatif bir sayıyla çarptığın anda ağır basan taraf değişir.</p>
  <div class="card">
    <p>Günlük hayatta sorduğumuz pek çok soru bu iki kalıba girer: "Kavanoz kaç gram?", "Şarj en az kaç dakikada %80 olur?", "Depodaki su en fazla kaç gün yeter?", "Hangi kargo firması hangi paketler için ucuz?" Cevap bazen tek bir sayıdır (denklem), çoğu zaman bir <b>aralıktır</b> (eşitsizlik). Bu hafta denklem çözmeyi bir strateji hâline getireceğiz, bir denklemin <b>tek</b>, <b>hiç</b> ya da <b>sonsuz çok</b> çözümü olabileceğini göreceğiz, eşitsizliklerde yönün ne zaman ve neden değiştiğini sayı doğrusunda kanıtlayacağız ve çözümleri 2. haftadaki aralık gösterimiyle yazacağız. Fen lisesi bölümünde içinde ikinci bir harf (parametre) bulunan denklemleri tartışacağız.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Mutfakta iki kefeli bir terazi var. Sol kefede 3 özdeş kavanoz ve 200 g'lık bir ağırlık, sağ kefede aynı kavanozlardan 1 tane ve 1 kg'lık bir ağırlık duruyor; terazi dengede. Bir kavanozun kütlesi kaç gramdır? Sol kefeye bir kavanoz daha koyarsan hangi kefe ağır basar? Terazi dengede olmasaydı da sol kefe ağır bassaydı, kavanozun kütlesi hakkında ne söyleyebilirdin? İlk soru bir denklem, son soru bir eşitsizlik. 3. sekmeyi bitirdiğinde kendin bulacaksın; tam çözüm 4. sekmede.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Nicelikler ve Değişimler)</div>Doğrusal denklemleri eşitliğin korunumu (terazi) ilkesiyle, denk denklemler kurarak çözmek; paydalı ve parantezli denklemlerde bir çözüm stratejisi izlemek ve çözümü kontrol etmek · ax + b = cx + d biçimindeki bir denklemin tek çözümlü, çözümsüz ya da her x için doğru (özdeşlik) olduğunu ayırt etmek · doğrusal eşitsizlikleri çözmek; negatif bir sayıyla çarpma ya da bölmede eşitsizliğin yön değiştirdiğini sayı doğrusunda gerekçelendirmek · çözüm kümesini sayı doğrusunda ve aralık gösterimiyle yazmak; çift taraflı eşitsizlikleri çözmek · "ve" / "veya" ile kurulan eşitsizlik sistemlerinin çözüm kümesini kesişim ve birleşim olarak bulmak · gerçek yaşam durumlarını denklem ya da eşitsizlikle modellemek · (fen lisesi) parametreli denklem ve eşitsizlikleri parametrenin değerine göre tartışmak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan (H7): tepe noktası bir denklemden gelir</b><p>f(x) = a|x − h| + k'nin tepe noktasını "içerinin sıfır olduğu x" diye bulduk: |x + 2| için x + 2 = 0 → x = −2. Bu, en basit doğrusal denklemdir. Bu hafta denklem çözmeyi sistemli hâle getiriyoruz. Mutlak değerli denklem ve eşitsizlikleri ise 9. haftada, bu haftanın araçlarıyla çözeceğiz.</p></div>
    <div class="card"><b>2 hafta önce (H6): kesişim = denklem, üstte kalan = eşitsizlik</b><p>İki doğrunun kesişimi f(x) = g(x) denkleminin çözümüdür; kesişimin sağında hangisinin üstte kaldığını sormak f(x) &gt; g(x) eşitsizliğini çözmektir. Paralel doğrular hiç kesişmez (çözüm yok), çakışık doğrular her noktada buluşur (her x çözüm). Bu üç durumu bu hafta cebirle göreceğiz.</p></div>
    <div class="card"><b>4 hafta önce (H4): özdeşlik mi, denklem mi?</b><p>2(x + 3) = 2x + 6 her x için doğrudur: bir özdeşlik. 2x + 3 = 7 yalnız x = 2 için doğrudur: bir denklem. Bu hafta bir denklemi düzenlerken 0 · x = 0 çıkarsa aslında bir özdeşlikle karşılaştığını anlayacaksın: çözüm kümesi bütün gerçek sayılar, ℝ.</p></div>
    <div class="card"><b>Dersler arası köprü: Fizik H8 düzgün doğrusal ve ivmeli hareket</b><p>Düzgün doğrusal harekette konum x = x<sub>0</sub> + v · t, sabit ivmeli harekette hız v = v<sub>0</sub> + a · t: ikisi de t'nin doğrusal ifadesi. "İki bisikletli ne zaman yan yana?" bir denklemdir: x<sub>1</sub>(t) = x<sub>2</sub>(t). "Hız ne zaman 10 m/s'yi aşar?" bir eşitsizliktir: 4 m/s hızla başlayıp 2 m/s² ivmeyle hızlanan bir bisikletli için 4 + 2t &gt; 10 → t &gt; 3 s.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Eşitlik, denklem ve çözüm: terazi ilkesi</h3>
  <p>İçinde bilinmeyen bulunan ve yalnız bazı değerler için doğru olan eşitliğe <b>denklem</b> denir. Denklemi doğru yapan değere <b>çözüm</b> (kök), bütün çözümlerin oluşturduğu kümeye <b>çözüm kümesi</b> denir. 2x + 3 = 11 yalnız x = 4 için doğrudur: çözüm kümesi {4}. Bu hafta yalnız <b>birinci dereceden</b> (doğrusal) denklemlerle çalışıyoruz: x'in kuvveti 1'dir; x², 1/x ya da |x| gibi terimler yoktur.</p>
  <div class="box def"><div class="t">Eşitliğin korunumu (terazi ilkesi)</div>a = b ise her c sayısı için a + c = b + c ve a − c = b − c; c ≠ 0 için a · c = b · c ve <span class="frac"><span>a</span><span>c</span></span> = <span class="frac"><span>b</span><span>c</span></span>. Bu işlemlerle bir denklemden elde edilen yeni denklemlere <b>denk denklemler</b> denir: çözüm kümeleri aynıdır.</div>
  <div class="formula"><div class="m">3x + 2 = x + 8 → 2x + 2 = 8 → 2x = 6 → x = 3</div><div class="why">Her adımda iki kefeden aynı şey çıkarıldı (bir x, sonra 2 birim) ya da iki kefe aynı sayıya (2) bölündü. Dört denklem denktir: dördünün de çözümü 3. Kontrol: 3 · 3 + 2 = 11 = 3 + 8 ✓.</div></div>
  <div class="box warn"><div class="t">Neden "c ≠ 0"?</div>İki tarafı 0 ile çarparsan her denklem 0 = 0 olur: 2x + 3 = 11'i 0'la çarpınca "x = 4" bilgisi kaybolur ve her x çözümmüş gibi görünür. Sıfıra bölmek ise tanımsızdır. Aynı nedenle, sıfır olup olmadığı bilinmeyen bir ifadeye (x'e ya da bir m parametresine) bölmek tehlikelidir; bunu 3.8'de göreceğiz.</div>
  <div class="sim">
    <h3>Terazi modeli: dengeyi koruyarak x'i yalnız bırak</h3>
    <div class="hint">Bir denklem seç. Mavi kutuların her biri x (hepsi aynı ağırlıkta), sarı daireler 1 birimlik ağırlıklardır. Önce "Kutunun ağırlığı (x)" kaydırıcısıyla x'i dene: terazi hangi değerde dengeye geliyor? Sonra işlem düğmeleriyle iki kefeyi sadeleştir ve bir kefede tek bir x bırak. Her yasal işlemden sonra kaydırıcıyı yeniden oynat: denge hâlâ aynı x'te mi? "Yalnız sol kefeden 1 birim çıkar" bir hiledir: dengeyi neyin bozduğunu görmek için dene, sonra "Geri al". Son iki denklemde x'ler eşit; ne olacağını tahmin et.</div>
    <div class="ctrl"><label>Denklem <select id="tzSel"></select></label></div>
    <div class="ctrl"><button id="tzX">İki kefeden birer x çıkar</button><button id="tz1">İki kefeden birer birim çıkar</button><button id="tzDiv">İki kefeyi ortak böle böl</button></div>
    <div class="ctrl"><button id="tzCheat" class="alt">Yalnız sol kefeden 1 birim çıkar</button><button id="tzUndo" class="alt">Geri al</button><button id="tzReset" class="alt">Baştan</button></div>
    <div class="ctrl"><label>Kutunun ağırlığı (x) <input type="range" id="tzT" min="0" max="6" step="1" value="0"><output id="tzTo">0</output></label></div>
    <div class="svgwrap"><svg id="tzSvg" viewBox="0 0 400 250" role="img" aria-label="İki kefeli terazi"></svg></div>
    <div class="readout" id="tzOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Denk denklemlerin aynı çözümü taşıdığını: iki kefeye aynı işlemi uyguladığında denklem sadeleşir ama teraziyi dengeleyen x değişmez; kaydırıcı her adımda aynı x'te dengeyi gösterir. Tek kefeye yapılan işlem (hile) dengeyi bozar ve artık başka bir denklemi çözersin. x'leri eşit denklemlerde x'ler çıkınca kefelerde yalnız sayılar kalır: 4 = 4 ise kutu ne kadar ağır olursa olsun terazi dengededir (her x çözüm), 3 = 5 ise hiçbir ağırlık dengeyi sağlamaz (çözüm yok). Modelin sınırı: terazide negatif ağırlık yoktur; −3 gibi sayılar için cebirin kurallarına güveniriz.</div>

  <h3>3.2 Çözüm stratejisi: beş adım</h3>
  <p>Denklem karmaşıklaştıkça bir sıra izlemek hem hızlandırır hem hatayı azaltır.</p>
  <ol class="steps">
    <li><b>Paydaları kaldır:</b> her terimi paydaların EKOK'uyla çarp.<div class="why">Kesirli terimler en sık hata kaynağıdır. İki taraftaki <em>her</em> terim çarpılmalı; paydası olmayan sayılar da.</div></li>
    <li><b>Parantezleri aç:</b> dağılma özelliğini kullan (H3).<div class="why">Parantezin önündeki eksi, içerideki her terimin işaretini değiştirir: −2(x − 2) = −2x + 4.</div></li>
    <li><b>Terimleri topla:</b> x'li terimler bir tarafa, sayılar öbür tarafa.<div class="why">Bir terimi karşıya "atmak", aslında iki taraftan aynı terimi çıkarmaktır; işaretin değişmesi buradan gelir.</div></li>
    <li><b>x'i yalnız bırak:</b> iki tarafı x'in katsayısına böl.<div class="why">Katsayı 0 değilse bu bölme serbesttir. Katsayı 0 çıkarsa 3.3'teki özel durumlardan biriyle karşılaşmışsındır.</div></li>
    <li><b>Kontrol et:</b> bulduğun değeri ilk denklemde yerine koy.<div class="why">Ara adımlardaki bir işaret hatasını yakalamanın en güvenli yolu budur.</div></li>
  </ol>
  <div class="formula"><div class="m">'''+FR('x + 1','2')+' − '+FR('x − 2','3')+r''' = 2 &nbsp;→&nbsp; 3(x + 1) − 2(x − 2) = 12 &nbsp;→&nbsp; 3x + 3 − 2x + 4 = 12 &nbsp;→&nbsp; x = 5</div><div class="why">EKOK(2, 3) = 6; sağdaki 2 de 6'yla çarpıldı. Kesir çizgisi bir parantezdir: −(x − 2)/3'ü 6'yla çarpınca −2(x − 2) = −2x + 4 olur, −2x − 4 değil. Kontrol: 6/2 − 3/3 = 3 − 1 = 2 ✓.</div></div>
  <p><b>İpucu: x'leri katsayısı büyük olan tarafta topla.</b> 5 − 2x = 3x − 10 denkleminde −2x'i sağa, −10'u sola taşı: 15 = 5x → x = 3. Negatif katsayıyla uğraşmazsın. Bu ipucu eşitsizliklerde daha da işe yarayacak.</p>
  <div class="box warn"><div class="t">Tuzak: payda kaldırırken yalnız kesirleri çarpmak</div><span class="frac"><span>x</span><span>2</span></span> + 1 = 4 denkleminde iki tarafı 2'yle çarpınca x + 2 = 8 → x = 6 olur. 1'i çarpmayı unutup x + 1 = 8 yazarsan x = 7 bulursun; kontrol: 7/2 + 1 = 4,5 ≠ 4. Çarpma, terazinin <b>bütün kefesine</b> uygulanır.</div>

  <h3>3.3 Kaç çözüm var? Tek, hiç ya da her x</h3>
  <p>Her doğrusal denklem düzenlenince ax + b = cx + d biçiminden <b>(a − c)x = d − b</b> biçimine gelir. Katsayı sıfır değilse iki tarafı bölebilir ve tek çözüm bulursun. Katsayı sıfırsa bölemezsin; geriye yalnız sayılardan oluşan bir eşitlik kalır ve o eşitliğin doğru ya da yanlış olması her şeyi belirler.</p>
  <table>
    <tr><th>Durum</th><th>Örnek</th><th>Düzenlenmiş</th><th>Çözüm kümesi</th><th>Grafik (H6)</th></tr>
    <tr><td>a ≠ c</td><td>3(x + 2) = 2x + 6</td><td>x = 0</td><td>{0}</td><td>doğrular tek noktada kesişir</td></tr>
    <tr><td>a = c, b = d</td><td>3(x + 2) = 3x + 6</td><td>0 · x = 0</td><td>ℝ (her x)</td><td>doğrular çakışıktır</td></tr>
    <tr><td>a = c, b ≠ d</td><td>3(x + 2) = 3x + 5</td><td>0 · x = −1</td><td>∅ (hiçbir x)</td><td>doğrular paraleldir</td></tr>
  </table>
  <div class="box warn"><div class="t">"0 · x = 0" ile "x = 0" aynı şey değil</div>0 · x = 0 her x için doğrudur: denklem aslında bir özdeşliktir (H4), çözüm kümesi ℝ. x = 0 ise tek çözümlü bir denklemin sonucudur: çözüm 0 sayısıdır ve küme boş değildir ({0}). Benzer şekilde 0 · x = 5 "x = 5" demek değildir; 0 · x her zaman 0'dır, 5 olamaz: <b>hiçbir x</b> çözüm değildir.</div>

  <h3>3.4 Eşitsizlik, çözüm kümesi ve yön değişimi</h3>
  <p>&lt;, ≤, &gt;, ≥ sembolleriyle kurulan ve bilinmeyen içeren ifadelere <b>eşitsizlik</b> denir. Bir eşitsizliğin çözümleri çoğunlukla sonsuz çoktur: 2x − 3 &lt; 7 için 4, 0, −100 ve 4,99 hep çözümdür. Bu yüzden çözüm kümesini sayı doğrusunda gölgeleyerek ve 2. haftadaki <b>aralık gösterimiyle</b> yazarız: 2x − 3 &lt; 7 → 2x &lt; 10 → x &lt; 5 → (−∞, 5).</p>
  <table>
    <tr><th>Eşitsizlik</th><th>Aralık</th><th>Sayı doğrusunda</th></tr>
    <tr><td>x &lt; 5</td><td>(−∞, 5)</td><td>5'te boş daire, sola doğru ok</td></tr>
    <tr><td>x ≤ 5</td><td>(−∞, 5]</td><td>5'te dolu daire, sola doğru ok</td></tr>
    <tr><td>x &gt; −2</td><td>(−2, ∞)</td><td>−2'de boş daire, sağa doğru ok</td></tr>
    <tr><td>x ≥ −2</td><td>[−2, ∞)</td><td>−2'de dolu daire, sağa doğru ok</td></tr>
  </table>
  <p><b>Hangi işlemler yönü korur?</b> Ekleme ve çıkarma eşitsizliği hiç bozmaz: 2 &lt; 5 ise 2 + 3 &lt; 5 + 3 ve 2 − 7 &lt; 5 − 7. Pozitif bir sayıyla çarpma ve bölme de bozmaz: 2 · 4 &lt; 5 · 4. Ama negatif bir sayıyla çarpınca: 2 &lt; 5 iken 2 · (−1) = −2 ve 5 · (−1) = −5 olur; sayı doğrusunda −2, −5'in <b>sağındadır</b>: −2 &gt; −5. Sıra ters döndü.</p>
  <div class="formula"><div class="m">a &lt; b ve c &gt; 0 ⇒ a · c &lt; b · c<br>a &lt; b ve c &lt; 0 ⇒ a · c &gt; b · c</div><div class="why">Negatif bir sayıyla çarpmak sayı doğrusunu 0'a göre aynada yansıtır (ve ölçekler): solda kalan sağa geçer. Bölme de bir çarpmadır (1/c ile); c &lt; 0 ise 1/c de negatiftir, kural aynıdır.</div></div>
  <ol class="steps">
    <li>4 − 3x ≥ 10 → <b>−3x ≥ 6</b>.<div class="why">İki taraftan 4 çıkarıldı: çıkarma yönü değiştirmez.</div></li>
    <li>−3x ≥ 6 → <b>x ≤ −2</b>.<div class="why">İki taraf −3'e bölündü: negatife bölünce ≥, ≤ olur.</div></li>
    <li>Çözüm kümesi <b>(−∞, −2]</b>.<div class="why">−2 dahil (≤): köşeli parantez ve dolu daire. Kontrol: x = −3 için 4 + 9 = 13 ≥ 10 ✓; x = 0 için 4 ≥ 10 ✗, 0 kümede değil ✓.</div></li>
  </ol>
  '''+FIG_A+r'''
  <p><b>İkinci yol:</b> x'leri katsayısı pozitif kalacak tarafa topla: 4 − 10 ≥ 3x → −6 ≥ 3x → −2 ≥ x. Aynı sonuç, yön değiştirmeden. "−2 ≥ x" ile "x ≤ −2" aynı şeydir: bir eşitsizliği sağdan sola okursan sembol de döner.</p>
  <div class="box warn"><div class="t">Tuzak: "negatif görünce çevir"</div>Yön yalnız iki taraf <b>negatif bir sayıyla çarpılınca ya da bölününce</b> değişir. 2x &lt; −8 → x &lt; −4: pozitif 2'ye bölündü; sağdaki −8 yönü etkilemez. x − 5 &gt; −3 → x &gt; 2: negatif bir sayı eklemek ya da çıkarmak da yönü değiştirmez. Sıfırla çarpma ise yasaktır: 2 &lt; 5'i 0'la çarparsan 0 &lt; 0 gibi yanlış bir ifade çıkar.</div>
  <div class="sim">
    <h3>Eşitsizlik yön değiştirici</h3>
    <div class="hint">a ve b kaydırıcılarıyla sayı doğrusunda iki nokta seç; üstte aralarındaki eşitsizlik yazılı. Bir işlem ve k sayısı seç, "Uygula" ile iki noktaya aynı işlemi yap: alt doğruda noktalar yeni yerlerine kayar. Kesikli çizgiler çaprazlanıyorsa sıra değişmiş demektir. k'yi pozitiften negatife geçir: ne değişiyor? Keşif listesindeki altı durumun hepsini dene; 0 ile çarpmayı ve 0'a bölmeyi de unutma.</div>
    <div class="ctrl">
      <label>a <input type="range" id="ydA" min="-5" max="5" step="1" value="2"><output id="ydAo">2</output></label>
      <label>b <input type="range" id="ydB" min="-5" max="5" step="1" value="5"><output id="ydBo">5</output></label>
    </div>
    <div class="ctrl">
      <label>İşlem <select id="ydOp"><option value="+">iki tarafa k ekle</option><option value="−">iki taraftan k çıkar</option><option value="×" selected>iki tarafı k ile çarp</option><option value="÷">iki tarafı k'ya böl</option></select></label>
      <label>k <input type="range" id="ydK" min="-4" max="4" step="1" value="-2"><output id="ydKo">−2</output></label>
      <button id="ydRun">Uygula</button>
    </div>
    <div class="svgwrap"><svg id="ydSvg" viewBox="0 0 400 240" role="img" aria-label="İşlemden önce ve sonra iki nokta"></svg></div>
    <div class="readout" id="ydOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Eşitsizliğin yönünün neden yalnız negatif çarpma ve bölmede değiştiğini. Ekleme ve çıkarma iki noktayı aynı yöne aynı kadar kaydırır; aralarındaki sıra korunur. Pozitifle çarpma ve bölme uzaklıkları büyütür ya da küçültür ama sırayı korur. Negatifle çarpma ve bölme sayı doğrusunu 0'a göre yansıtır: iki noktanın yolları çaprazlanır, soldaki sağa geçer ve sembol döner. 0 ile çarpma iki noktayı aynı yere toplar: kesin eşitsizlik eşitliğe dönüşür, bilgi kaybolur. 0'a bölme hiç yapılamaz. Bu yüzden −2x &gt; 6'yı −2'ye bölerken sembol de döner: x &lt; −3.</div>

  <h3>3.5 Çift taraflı eşitsizlikler</h3>
  <p>−3 ≤ 2x + 1 &lt; 7 ifadesi "2x + 1, −3 ile 7 arasındadır" demektir. Üç tarafa aynı işlemi uygularız:</p>
  <div class="formula"><div class="m">−3 ≤ 2x + 1 &lt; 7 → −4 ≤ 2x &lt; 6 → −2 ≤ x &lt; 3 → [−2, 3)</div><div class="why">Önce üç taraftan 1 çıkar, sonra üç tarafı 2'ye böl. Uçlar kendi sembollerini korur: −2 dahil, 3 dahil değil.</div></div>
  <p>Katsayı negatifse iki sembol birden döner, sonra yazım küçükten büyüğe düzeltilir: −1 &lt; 5 − 2x ≤ 9 → −6 &lt; −2x ≤ 4 → 3 &gt; x ≥ −2 → −2 ≤ x &lt; 3 → <b>[−2, 3)</b>. İlk örnekle aynı küme çıktı: bu iki eşitsizlik denktir. [−2, 3) içindeki tam sayılar −2, −1, 0, 1, 2: beş tane (3 dahil değil).</p>
  <div class="box warn"><div class="t">Tuzak: ters sıralı yazım</div>"3 &gt; x ≥ −2" ifadesini [3, −2) diye yazmak yanlıştır: aralık her zaman <b>küçük uçtan büyük uca</b> yazılır. Her ucun açık ya da kapalı olduğunu o ucun yanındaki sembol belirler: −2'nin yanında ≥ (köşeli parantez), 3'ün yanında &gt; (normal parantez).</div>

  <h3>3.6 Eşitsizlik sistemleri: "ve" kesişim, "veya" birleşim</h3>
  <p>Birden çok eşitsizliğin <b>aynı anda</b> sağlanması isteniyorsa ("ve") her birini ayrı çözer, çözüm kümelerinin <b>kesişimini</b> alırız. <b>En az birinin</b> sağlanması isteniyorsa ("veya") <b>birleşimini</b> alırız. 2. haftadaki aralık işlemleri burada geri dönüyor.</p>
  <ol class="steps">
    <li>2x − 1 &gt; 3 → 2x &gt; 4 → <b>x &gt; 2</b>.<div class="why">Birinci eşitsizlik tek başına: (2, ∞).</div></li>
    <li>x + 4 ≤ 10 → <b>x ≤ 6</b>.<div class="why">İkinci eşitsizlik tek başına: (−∞, 6].</div></li>
    <li>"ve": (2, ∞) ∩ (−∞, 6] = <b>(2, 6]</b>.<div class="why">İki ışının üst üste geldiği bölge. 2 dahil değil, 6 dahil. İçindeki tam sayılar 3, 4, 5, 6: dört tane.</div></li>
  </ol>
  '''+FIG_B+r'''
  <table>
    <tr><th>Sistem</th><th>Ayrı çözümler</th><th>Sonuç</th></tr>
    <tr><td>x &lt; 1 ve x &gt; 4</td><td>(−∞, 1) ; (4, ∞)</td><td>∅: ortak nokta yok</td></tr>
    <tr><td>x &lt; −1 veya x ≥ 3</td><td>(−∞, −1) ; [3, ∞)</td><td>(−∞, −1) ∪ [3, ∞)</td></tr>
    <tr><td>x ≤ 2 ve x ≥ 2</td><td>(−∞, 2] ; [2, ∞)</td><td>{2}: tek nokta</td></tr>
    <tr><td>x &lt; 3 veya x &gt; −1</td><td>(−∞, 3) ; (−1, ∞)</td><td>ℝ: her x</td></tr>
  </table>
  '''+FIG_C+r'''
  <div class="box warn"><div class="t">"ve" ile "veya"yı karıştırmak</div>x &lt; −1 <b>ve</b> x ≥ 3 aynı anda sağlanamaz: çözüm kümesi ∅. "veya" ile ise iki ayrı parça çıkar: (−∞, −1) ∪ [3, ∞). Bulduğun kümeyi bir sayı deneyerek kontrol et: x = 0 ne x &lt; −1'i ne de x ≥ 3'ü sağlar, kümede olmamalı.</div>

  <h3>3.7 "Her x için" ve "hiçbir x için" eşitsizlikler</h3>
  <p>Denklemde olduğu gibi eşitsizlikte de x'ler sadeleşebilir. O zaman geriye kalan sayı eşitsizliği doğruysa <b>her x</b> çözümdür, yanlışsa <b>hiçbir x</b> çözüm değildir.</p>
  <table>
    <tr><th>Eşitsizlik</th><th>Düzenlenmiş</th><th>Doğru mu?</th><th>Çözüm kümesi</th></tr>
    <tr><td>2(x + 1) &gt; 2x</td><td>2 &gt; 0</td><td>doğru</td><td>ℝ</td></tr>
    <tr><td>3x − 1 &lt; 3(x − 1)</td><td>−1 &lt; −3</td><td>yanlış</td><td>∅</td></tr>
    <tr><td>2x + 1 ≥ 2x + 1</td><td>0 ≥ 0</td><td>doğru</td><td>ℝ</td></tr>
    <tr><td>2x + 1 &gt; 2x + 1</td><td>0 &gt; 0</td><td>yanlış</td><td>∅</td></tr>
  </table>
  <p>Son iki satır, kesin (&gt;) ile kesin olmayan (≥) eşitsizlik arasındaki farkı gösteriyor: 0 ≥ 0 doğrudur ama 0 &gt; 0 yanlıştır. Grafikle: y = 2x + 2 ile y = 2x paralel doğrulardır ve birincisi her x'te ikincisinden 2 birim yukarıdadır (H6); bu yüzden 2(x + 1) &gt; 2x her x için doğrudur.</p>

  <h3>3.8 Fen lisesi: parametreli denklem ve eşitsizlikler</h3>
  <p>İçinde x'ten başka bir harf (m, a, k...) bulunan denklemlere <b>parametreli denklem</b> denir. Parametre sabit ama bilinmeyen bir sayıdır; cevap parametrenin değerine göre verilir. Strateji: denklemi <b>A · x = B</b> biçimine getir, sonra A = 0 ve A ≠ 0 durumlarını ayrı ayrı incele.</p>
  <div class="formula"><div class="m">(m − 3)x = m² − 9 = (m − 3)(m + 3)</div><div class="why">m ≠ 3: iki tarafı m − 3'e bölebilirsin → x = m + 3 (tek çözüm). m = 3: 0 · x = 0 → her x çözüm. H4'teki iki kare farkı burada işe yaradı.</div></div>
  <p>mx + 2 = 3x + m → (m − 3)x = m − 2. m = 3 iken 0 · x = 1: çözüm yok (y = 3x + 2 ile y = 3x + 3 paraleldir). m ≠ 3 iken x = <span class="frac"><span>m − 2</span><span>m − 3</span></span>; örneğin m = 5 için x = 3/2.</p>
  <p>Parametreli eşitsizlikte bölme yaparken parametreli ifadenin <b>işareti</b> de önemlidir. (m − 1)x &gt; 2(m − 1) için:</p>
  <table>
    <tr><th>Durum</th><th>İşlem</th><th>Çözüm kümesi</th></tr>
    <tr><td>m &gt; 1</td><td>pozitif m − 1'e böl: yön aynı</td><td>x &gt; 2 → (2, ∞)</td></tr>
    <tr><td>m &lt; 1</td><td>negatif m − 1'e böl: yön döner</td><td>x &lt; 2 → (−∞, 2)</td></tr>
    <tr><td>m = 1</td><td>bölme yapılamaz: 0 · x &gt; 0 → 0 &gt; 0</td><td>yanlış → ∅</td></tr>
  </table>
  <p><b>Çözümü verilen denklemde parametre.</b> 3x − a = ax + 1 denkleminin çözümü x = 2 ise x yerine 2 yaz: 6 − a = 2a + 1 → 5 = 3a → a = 5/3. Kontrol: 6 − 5/3 = 13/3 ve 2 · 5/3 + 1 = 13/3 ✓.</p>
  <div class="box warn"><div class="t">İşareti bilinmeyen bir ifadeye bölmek</div>(m − 1)x &gt; 2(m − 1)'i "iki tarafı m − 1'e böl, x &gt; 2" diye çözmek, m &lt; 1 durumunu (yön döner) ve m = 1 durumunu (bölme yapılamaz) atlamaktır. Önce durumları ayır, sonra böl.</div>

  <h3>3.9 Sık karışan noktalar</h3>
  <div class="grid2">
    <div class="card"><b>−2x &gt; 6 → x &gt; −3 mü?</b><p>Hayır. −2'ye bölünce yön döner: x &lt; −3. Kontrol: x = 0 için 0 &gt; 6 yanlış.</p></div>
    <div class="card"><b>2x &lt; −6 → x &gt; −3 mü?</b><p>Hayır. Pozitif 2'ye bölündü, yön aynı: x &lt; −3. Sağ tarafın negatif olması önemli değil.</p></div>
    <div class="card"><b>0 · x = 0 → x = 0 mı?</b><p>Hayır. Her x çözümdür: ℝ. 0 · x = 4 ise hiçbir x çözüm değildir: ∅.</p></div>
    <div class="card"><b>x &gt; 2 ve x ≤ 5 → [2, 5] mi?</b><p>Hayır: (2, 5]. 2 dahil değil; kesin eşitsizliğin ucu açıktır.</p></div>
  </div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Mutfak: iki kefeli terazi (merak sorusu)</h3>
    <p><b>Durum:</b> Sol kefede 3 özdeş kavanoz ve 200 g'lık bir ağırlık, sağ kefede 1 kavanoz ve 1 kg'lık bir ağırlık var; terazi dengede.</p>
    <p><b>Kavramla bağ:</b> Bir kavanozun kütlesi x gram olsun. Denge bir denklemdir: 3x + 200 = x + 1000. Ağır basan kefe ise bir eşitsizlik söyler.</p>
    <p><b>Hesap:</b> İki kefeden birer kavanoz çıkar: 2x + 200 = 1000. İki kefeden 200 g çıkar: 2x = 800. İki kefeyi ikiye böl: <b>x = 400 g</b>. Sol kefeye bir kavanoz daha eklenirse sol 4 · 400 + 200 = 1800 g, sağ 400 + 1000 = 1400 g: sol kefe 400 g ağır basar. Terazi dengede olmasaydı da sol kefe ağır bassaydı: 3x + 200 &gt; x + 1000 → 2x &gt; 800 → x &gt; 400.</p>
    <p><b>Sonuç:</b> Kavanoz 400 g'dır. Sol kefenin ağır basması "kavanoz 400 g'dan ağır" demektir; sağın ağır basması ise x &lt; 400 demektir ve kütle pozitif olduğu için bu durumda 0 &lt; x &lt; 400 olur: bir eşitsizlik sistemi. Terazi tek bir sayı değil, bir <b>aralık</b> söylemiş olur.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Telefon: gün sonunda en az %20 şarj</h3>
    <p><b>Durum:</b> Bir telefon sabah %100 şarjla evden çıkıyor. Ekran açıkken şarj saatte 12 puan, ekran kapalıyken (bekleme) saatte 2 puan azalıyor (yaklaşık, doğrusal kabul). Gün 16 saat sürüyor ve akşam şarjın en az %20 olması isteniyor.</p>
    <p><b>Kavramla bağ:</b> Ekranın açık kaldığı süre s saat olsun; kapalı süre 16 − s. Akşamki şarj 100 − 12s − 2(16 − s) ve bu değer en az 20 olmalı: bir eşitsizlik.</p>
    <p><b>Hesap:</b> 100 − 12s − 32 + 2s ≥ 20 → 68 − 10s ≥ 20 → −10s ≥ −48 → <b>s ≤ 4,8</b> saat. −10'a bölünce yön değişti. Süre negatif olamaz ve gün 16 saattir: 0 ≤ s ≤ 4,8. Kontrol: s = 4,8 için 100 − 57,6 − 22,4 = 20 ✓.</p>
    <p><b>Sonuç:</b> Ekran günde en fazla 4,8 saat, yani <b>4 saat 48 dakika</b> açık kalabilir. 4 saat ekran süresiyle akşam %28 şarj kalır (100 − 48 − 24); 6 saatte %8'e düşer (100 − 72 − 20). Ekran süresindeki her ek saat şarjı 12 − 2 = 10 puan daha fazla azaltır: eşitsizliğin katsayısı −10 buradan gelir.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deprem çantası: ağırlık sınırı</h3>
    <p><b>Durum:</b> Kocaeli'de bir aile deprem çantasını hazırlıyor. Çanta taşınabilir olsun diye toplam kütlenin en fazla 8 kg olmasına karar veriyorlar. Çanta ile el feneri, ilk yardım seti, düdük ve battaniye birlikte 3,5 kg. Her biri 1,5 kg olan 1,5 L'lik su şişelerinden en az 2 tane koymak istiyorlar.</p>
    <p><b>Kavramla bağ:</b> n su şişesi için iki koşul aynı anda sağlanmalı: 3,5 + 1,5n ≤ 8 <b>ve</b> n ≥ 2. Bir eşitsizlik sistemi; n bir doğal sayı.</p>
    <p><b>Hesap:</b> 1,5n ≤ 4,5 → n ≤ 3. Sistem: 2 ≤ n ≤ 3 → <b>n = 2 ya da n = 3</b>. 2 şişe konursa 3,5 + 3 = 6,5 kg olur ve 1,5 kg yer kalır; tanesi 0,4 kg olan konservelerden k tane için 0,4k ≤ 1,5 → k ≤ 3,75 → en fazla 3 konserve.</p>
    <p><b>Sonuç:</b> Çantaya 2 ya da 3 şişe su girer. Çözüm kümesi bir aralıktan (2 ≤ n ≤ 3) gelir ama n tam sayı olduğu için yalnız iki değer kalır. Gerçek durumlarda değişkenin anlamı (adet, süre, kütle) çözüm kümesini daraltır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Bisiklet: sahil yolunda yetişme</h3>
    <p><b>Durum:</b> İzmit sahilinde 30 km'lik düz bir bisiklet yolu var. Saat 09.00'da bir bisikletli yolun başından (0. km) saatte 20 km hızla, ikinci bir bisikletli aynı anda 6. km'den saatte 14 km hızla aynı yönde yola çıkıyor.</p>
    <p><b>Kavramla bağ:</b> t saat sonra konumlar x<sub>1</sub> = 20t ve x<sub>2</sub> = 6 + 14t (Fizik H8: düzgün doğrusal hareket). Yetişme anı bir denklem, öne geçmiş olma bir eşitsizlik, yolda kalma ikinci bir eşitsizlik.</p>
    <p><b>Hesap:</b> 20t = 6 + 14t → 6t = 6 → <b>t = 1</b> saat: 10.00'da, 20. km'de yan yana. Birincinin önde olması: 20t &gt; 6 + 14t → t &gt; 1. Yolun sonuna ulaşmaması: 20t ≤ 30 → t ≤ 1,5. Sistem: <b>1 &lt; t ≤ 1,5</b>.</p>
    <p><b>Sonuç:</b> Birinci bisikletli 10.00'da yetişir, 10.00 ile 10.30 arasında öndedir ve 10.30'da yolun sonuna varır; o anda ikinci bisikletli 6 + 21 = 27. km'dedir. "Ne zaman?" sorusu bir denklemle tek bir an, "Ne zamandan ne zamana?" sorusu bir eşitsizlik sistemiyle bir aralık verir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Sistem çözüm bölgesi gölgeleme</h3>
    <div class="hint">İki eşitsizliği a · x + b ? c biçiminde kur: kaydırıcılarla a, b, c'yi, menüyle ilişkiyi seç. Her eşitsizliğin çözümü kendi sayı doğrusunda gölgelenir (mavi ve sarı); en alttaki yeşil doğru, seçtiğin bağlaca göre kesişimi ("ve") ya da birleşimi ("veya") gösterir. Çözüm adımları altta: katsayı negatifse yön değişimi kırmızıyla işaretlenir. a = 0 seçmeyi de dene. Sonra görev menüsünden bir görev seç.</div>
    <div class="ctrl"><b style="color:var(--navy2)">1.</b>
      <label>a <input type="range" id="sgA1" min="-3" max="3" step="1" value="2"><output id="sgA1o">2</output></label>
      <label>b <input type="range" id="sgB1" min="-6" max="6" step="1" value="-1"><output id="sgB1o">−1</output></label>
      <label><select id="sgR1"><option value="&lt;">&lt;</option><option value="≤">≤</option><option value="&gt;" selected>&gt;</option><option value="≥">≥</option></select></label>
      <label>c <input type="range" id="sgC1" min="-10" max="10" step="1" value="3"><output id="sgC1o">3</output></label>
    </div>
    <div class="ctrl"><b style="color:var(--gold)">2.</b>
      <label>a <input type="range" id="sgA2" min="-3" max="3" step="1" value="1"><output id="sgA2o">1</output></label>
      <label>b <input type="range" id="sgB2" min="-6" max="6" step="1" value="4"><output id="sgB2o">4</output></label>
      <label><select id="sgR2"><option value="&lt;">&lt;</option><option value="≤" selected>≤</option><option value="&gt;">&gt;</option><option value="≥">≥</option></select></label>
      <label>c <input type="range" id="sgC2" min="-10" max="10" step="1" value="10"><output id="sgC2o">10</output></label>
    </div>
    <div class="ctrl"><label>Bağlaç <select id="sgJ"><option value="ve">ve (kesişim)</option><option value="veya">veya (birleşim)</option></select></label>
      <label>Görev <select id="sgTask" style="max-width:300px"><option value="0">Serbest keşif</option><option value="1">Çözüm kümesi [−2, 3) olsun</option><option value="2">"ve" ile boş küme (ikisi de tek başına çözümlü)</option><option value="3">"veya" ile ℝ (hiçbiri tek başına ℝ değil)</option><option value="4">"ve" ile tam 4 tam sayı</option><option value="5">Tek noktalı küme: {1}</option><option value="6">1. eşitsizlikte a &lt; 0 ve çözümü x ≤ 2</option></select></label></div>
    <div class="svgwrap"><svg id="sgSvg" viewBox="0 0 400 250" role="img" aria-label="Üç sayı doğrusunda çözüm kümeleri"></svg></div>
    <div class="readout" id="sgOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Bir eşitsizlik sisteminin çözümünün, tek tek çözümlerin küme işlemi olduğunu: "ve" iki gölgenin üst üste geldiği yer (kesişim), "veya" gölgelerden en az birinin bulunduğu yer (birleşim). Kesişim boş kalabilir, tek bir noktaya inebilir; birleşim iki ayrı parça olabilir ya da bütün doğruyu kaplayabilir. Uçlardaki boş ve dolu daireler, kesin (&lt;, &gt;) ve kesin olmayan (≤, ≥) eşitsizliklerden gelir ve kesişimde iki dairenin "ikisi de dolu" olması gerekir. a negatif seçildiğinde adımlarda yönün döndüğünü, a = 0'da ise gölgenin ya bütün doğruyu kapladığını ya da hiç görünmediğini (her x / hiçbir x) görürsün.</div>
  <div class="sim">
    <h3>Parametre kaşifi: hangi m için tek çözüm, hiç çözüm, her x?</h3>
    <div class="hint">Bir parametreli denklem ya da eşitsizlik seç ve m kaydırıcısını gezdir. Grafikte denklemin sol tarafı mavi, sağ tarafı sarı doğru olarak çizilir: çözüm, iki doğrunun kesiştiği noktanın x'idir; eşitsizlikte ise mavinin sarının üstünde (ya da altında) kaldığı x'ler x-ekseninde yeşil gölgelenir. Her denklemin bir ya da iki "özel" m değeri var: o değerlerde doğrular paralel ya da çakışık olur. Özel değerleri bul; sayaç bulduklarını sayar.</div>
    <div class="ctrl"><label>İfade <select id="pkSel" style="max-width:300px"></select></label></div>
    <div class="ctrl"><label>m <input type="range" id="pkM" min="-5" max="5" step="0.5" value="1"><output id="pkMo">1</output></label><button id="pkNext" class="alt">Sonraki ifade →</button></div>
    <div class="svgwrap"><svg id="pkSvg" viewBox="0 0 400 320" role="img" aria-label="Denklemin iki tarafının grafikleri"></svg></div>
    <div class="readout" id="pkOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Parametreli bir denklemin çözüm sayısının, iki tarafın grafiklerinin durumuna bağlı olduğunu (H6): eğimler farklıysa doğrular kesişir ve tek çözüm vardır; A = 0 olan özel m değerinde eğimler eşitlenir ve doğrular ya paralel (çözüm yok) ya da çakışık (her x çözüm) olur. Eşitsizliklerde A'nın işareti, mavinin sarıyı hangi tarafta geçtiğini belirler: A &gt; 0'da sağ tarafta, A &lt; 0'da sol tarafta üstte kalır; bu, negatife bölünce yön değişiminin grafikteki karşılığıdır. A = 0'da "&gt;" ile "≥" farkı ∅ ile ℝ farkına dönüşür.</div>
  <div class="sim">
    <h3>Hata avcısı: çözümdeki yanlış adımı bul</h3>
    <div class="hint">Her görevde bir çözüm adım adım yazılmış; adımlardan biri hatalı. Hatalı olduğunu düşündüğün adıma dokun. İlk denemede bulursan puan alırsın. Doğru bir adıma dokunursan yeşil yanar ve aramaya devam edersin. Hata bulunduğunda doğrusu ve nedeni gösterilir. Hatalar bu konunun en sık yapılan hatalarından seçildi.</div>
    <div id="haBox"></div>
    <div class="ctrl"><button id="haReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Doğru sonucu bilmenin yetmediğini, hatanın nerede doğduğunu görmenin önemini. Görevler beş hata ailesini yakalar: negatife bölerken yönü çevirmemek, pozitife bölerken gereksiz yere çevirmek, parantez ve kesir çizgisinin önündeki eksiyi dağıtmamak, aralığı ters sırayla ya da yanlış parantezle yazmak, 0 · x = 0 ile 0 · x = 3'ü yanlış yorumlamak. Hatalı adımdan sonraki satırların kendi içinde "doğru" göründüğüne dikkat et: hata bir kez yapılınca sonraki adımlar onu taşır. Bu yüzden kontrol (bir sayı yerine koymak) son adımda yapılır.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Terazi modelinde 3x + 2 = x + 8'i önce birim çıkararak, sonra x çıkararak iki farklı sırayla çöz. Adım sayısı ve sonuç değişiyor mu? &nbsp; 2) Sistem gölgelemede 1. eşitsizliği −2x + 1 ≥ −3 yap. Çözüm hangi yöne bakıyor? Sonra ilişkiyi "≤" yap: gölge ne oldu? &nbsp; 3) Parametre kaşifinde (m − 1)x &gt; 2(m − 1) ile mx + 1 ≥ x + m ifadelerinde m = 1'i seç. Biri ∅, öbürü ℝ veriyor. Farkı tek bir sembolle açıkla.</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · 4(x − 1) − (x + 5) = 2x − 3 denklemini çöz</h3>
    <ol class="steps"><li>Parantezleri aç: 4x − 4 − x − 5 = 2x − 3.<div class="why">4, parantezin içindeki her terimle çarpılır. Önünde eksi olan parantezde iki terimin de işareti değişir: −(x + 5) = −x − 5. Sık hata: −x + 5 yazmak.</div></li><li>Topla: <b>3x − 9 = 2x − 3</b>.<div class="why">4x − x = 3x ve −4 − 5 = −9.</div></li><li>İki taraftan 2x çıkar, iki tarafa 9 ekle: <b>x = 6</b>.<div class="why">x'ler katsayısı büyük olan sol tarafta toplandı; böylece katsayı pozitif kaldı.</div></li><li>Kontrol: 4 · 5 − 11 = 9 ve 2 · 6 − 3 = 9 ✓.<div class="why">İlk denklemde yerine koymak işaret hatalarını yakalar.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · 3 − 2x ≤ 11 + 2x eşitsizliğini çöz, aralıkla yaz</h3>
    <ol class="steps"><li>İki taraftan 2x ve 3 çıkar: <b>−4x ≤ 8</b>.<div class="why">Ekleme ve çıkarma yönü değiştirmez.</div></li><li>−4'e böl: <b>x ≥ −2</b>.<div class="why">Negatif bir sayıya bölündü: ≤, ≥ oldu.</div></li><li>Çözüm kümesi <b>[−2, ∞)</b>.<div class="why">−2 dahil: köşeli parantez, sayı doğrusunda dolu daire ve sağa ok.</div></li><li>İkinci yol ve kontrol: 3 − 11 ≤ 4x → −8 ≤ 4x → −2 ≤ x ✓. x = 0: 3 ≤ 11 ✓; x = −3: 9 ≤ 5 ✗.<div class="why">x'leri sağda toplayınca katsayı pozitif kalır ve yön hiç değişmez; aynı sonuca ulaşmak çözümü doğrular.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · '''+FR('x − 2','3')+' − '+FR('2x + 1','4')+r''' &lt; 1 eşitsizliğini çöz; en küçük tam sayı çözümü bul</h3>
    <ol class="steps"><li>EKOK(3, 4) = 12 ile çarp: <b>4(x − 2) − 3(2x + 1) &lt; 12</b>.<div class="why">12 pozitif: yön aynı kalır. Sağdaki 1 de 12'yle çarpıldı.</div></li><li>Parantezleri aç: 4x − 8 − 6x − 3 &lt; 12 → <b>−2x − 11 &lt; 12</b>.<div class="why">−3(2x + 1) = −6x − 3: eksi iki terime de dağılır.</div></li><li>−2x &lt; 23 → <b>x &gt; −23/2 = −11,5</b>.<div class="why">−2'ye bölündü: &lt;, &gt; oldu.</div></li><li>Çözüm kümesi (−23/2, ∞); en küçük tam sayı çözüm <b>−11</b>.<div class="why">−11,5'ten büyük ilk tam sayı −11; −12 kümede değil. Kontrol: x = −11 için −13/3 + 21/4 = 11/12 &lt; 1 ✓; x = −12 için −14/3 + 23/4 = 13/12 &gt; 1 ✗.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · 3x − 1 ≥ 2x − 4 ve 7 − 2x &gt; 1 sistemini çöz</h3>
    <ol class="steps"><li>Birinci: 3x − 2x ≥ −4 + 1 → <b>x ≥ −3</b>.<div class="why">Katsayı pozitif kaldı, yön değişmedi.</div></li><li>İkinci: −2x &gt; −6 → <b>x &lt; 3</b>.<div class="why">−2'ye bölündü: &gt;, &lt; oldu. Kontrol: x = 0 için 7 &gt; 1 ✓.</div></li><li>"ve": [−3, ∞) ∩ (−∞, 3) = <b>[−3, 3)</b>.<div class="why">−3 dahil (≥), 3 dahil değil (&lt;).</div></li><li>Tam sayılar −3, −2, −1, 0, 1, 2: <b>6 tane</b>, toplamları <b>−3</b>. Bağlaç "veya" olsaydı sonuç ℝ olurdu.<div class="why">−2 ile 2 birbirini götürür, −1 ile 1 de; geriye −3 + 0 kalır. "veya"da iki ışın zıt yönlere bakıp üst üste bindiği için bütün doğruyu kaplar.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · (a² − 9)x = a + 3 denklemini a'ya göre tartış</h3>
    <ol class="steps"><li>Katsayıyı çarpanlarına ayır: <b>(a − 3)(a + 3)x = a + 3</b>.<div class="why">İki kare farkı (H4). Katsayının sıfır olduğu değerler a = 3 ve a = −3.</div></li><li>a = 3: 0 · x = 6 → <b>çözüm yok (∅)</b>.<div class="why">Sol taraf her x için 0, sağ taraf 6.</div></li><li>a = −3: 0 · x = 0 → <b>her x çözüm (ℝ)</b>.<div class="why">Sağ taraf da sıfırlandı: denklem bir özdeşliğe dönüştü.</div></li><li>a ≠ ±3: x = <span class="frac"><span>a + 3</span><span>(a − 3)(a + 3)</span></span> = <b><span class="frac"><span>1</span><span>a − 3</span></span></b>.<div class="why">a + 3'ü sadeleştirmek ancak a ≠ −3 iken serbesttir. Kontrol a = 5: x = 1/2 ve (25 − 9) · 1/2 = 8 = 5 + 3 ✓.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · mx + 3 &gt; 2x + m eşitsizliği her x için sağlanıyorsa m kaçtır?</h3>
    <ol class="steps"><li>Düzenle: <b>(m − 2)x &gt; m − 3</b>.<div class="why">x'li terimler sola, sabitler sağa.</div></li><li>m &gt; 2 ise x &gt; <span class="frac"><span>m − 3</span><span>m − 2</span></span>; m &lt; 2 ise x &lt; <span class="frac"><span>m − 3</span><span>m − 2</span></span>.<div class="why">m − 2'nin işaretine göre yön korunur ya da döner. Her iki durumda çözüm kümesi bir ışındır, bütün doğru değil. Örnek m = 5: 3x &gt; 2 → x &gt; 2/3; m = 0: −2x &gt; −3 → x &lt; 3/2.</div></li><li>m = 2: 0 · x &gt; −1 → 0 &gt; −1 <b>doğru</b> → çözüm kümesi ℝ.<div class="why">x yok olunca geriye her zaman doğru bir sayı eşitsizliği kaldı.</div></li><li>Cevap: <b>m = 2</b>. Hiçbir x için sağlanmadığı bir m yoktur.<div class="why">"Hiçbir x" için x'in katsayısı 0 olmalı (m = 2) ve 0 &gt; m − 3 yanlış olmalıydı; ama m = 2'de 0 &gt; −1 doğrudur. İki koşul aynı anda sağlanamaz.</div></li></ol></div>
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
    <div class="card"><b>Denklem = terazi</b>İki tarafa aynı sayıyı ekle/çıkar, sıfır olmayan aynı sayıyla çarp/böl: denk denklem, aynı çözüm. Strateji: payda → parantez → topla → böl → kontrol. Kesir çizgisi ve parantez önündeki eksi her terime dağılır.</div>
    <div class="card"><b>Kaç çözüm?</b>(a − c)x = d − b. Katsayı ≠ 0: tek çözüm. 0 · x = 0: her x (ℝ, özdeşlik, çakışık doğrular). 0 · x = 5: hiçbir x (∅, paralel doğrular). Parametrede önce A = 0 ve A ≠ 0 durumlarını ayır.</div>
    <div class="card"><b>Eşitsizlik ve yön</b>Ekleme, çıkarma, pozitifle çarpma/bölme yönü korur. <b>Negatifle çarpma/bölme yönü çevirir</b> (sayı doğrusunda yansıma). Sağ tarafın negatif olması yönü etkilemez. Sıfırla çarpılmaz, sıfıra bölünmez.</div>
    <div class="card"><b>Aralık ve sistemler</b>&lt;, &gt; → açık uç ( ); ≤, ≥ → kapalı uç [ ]; ∞ her zaman açık. Aralık küçükten büyüğe yazılır. "ve" = kesişim (∅ ya da tek nokta olabilir), "veya" = birleşim (iki parça ya da ℝ olabilir).</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Negatif bir sayıya bölerken yönü çevirmemek: −2x &gt; 4 → x &gt; −2 değil, x &lt; −2.</li>
    <li>Gereksiz yere yön çevirmek: 2x &lt; −8 → x &lt; −4'tür; sağ tarafın negatif olması ya da negatif bir sayı eklemek yönü değiştirmez.</li>
    <li>Parantez ve kesir çizgisinin önündeki eksiyi ya da katsayıyı her terime dağıtmamak: 3(x − 4) = 3x − 12; −(x − 3) = −x + 3; payda kaldırırken sağ taraftaki sayıyı da çarpmak.</li>
    <li>Aralığı yanlış yazmak: kesin eşitsizlikte köşeli parantez kullanmak, 3 &gt; x ≥ −2'yi [3, −2) diye ters sırayla yazmak, "ve" ile "veya"yı karıştırmak.</li>
    <li>0 · x = 0'ı "x = 0", 0 · x = 3'ü "her x" diye okumak: ilki ℝ, ikincisi ∅ verir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div><b>Önce AD-2 · Ara Değerlendirme 2 (H5–8):</b> Ünite 2'nin ilk dört haftası birlikte sorulacak: doğrusal fonksiyon ve a, b'nin anlamı (H5), artan/azalan, eksen kesişimleri, iki doğrunun kesişimi, paralel ve dik doğrular (H6), mutlak değer fonksiyonu ve V grafiği (H7), doğrusal denklem ve eşitsizlikler (H8). Bu hafta kesişimleri ve "hangisi üstte" sorularını cebirle çözmeyi öğrendin; ara değerlendirmede grafik ile cebir birlikte gelecek. <b>Sonra 9. hafta · Mutlak değerli denklem ve eşitsizlikler:</b> |x − 3| &lt; 2 gibi ifadeleri uzaklıkla okuyup bu haftanın çift taraflı eşitsizliğine çevireceğiz (−2 &lt; x − 3 &lt; 2), |x − 3| &gt; 2 için "veya" ile iki parça bulacağız. Hazırlık: "3'e uzaklığı 2'den küçük olan sayılar" kümesini sayı doğrusunda gölgele ve bir çift taraflı eşitsizlikle yaz.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# ---------------- Aralıklı tekrar ----------------
MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> f(x) = −|x + 2| + 5 fonksiyonunun en büyük değeri ve bu değeri aldığı x hangisidir?","o":["5; x = −2","5; x = 2","−2; x = 5","En büyük değeri yoktur"],"a":0,"e":"a = −1 &lt; 0: grafik ters V, tepe noktası en yüksek nokta. Tepe, içerinin sıfır olduğu yerde: x + 2 = 0 → x = −2; o anda f = 5. \"x = 2\" işaret hatasıdır; \"−2; x = 5\" koordinatların yerini değiştirmektir; en büyük değeri olmayan, a &gt; 0 olan V'dir. Bu hafta: x + 2 = 0, en basit doğrusal denklem."},
 {"s":"<span class='tag'>2 hafta önce</span> f(x) = −2x + 8 doğrusal fonksiyonu için hangisi doğrudur?","o":["Azalandır ve x-eksenini (4, 0)'da keser","Azalandır ve x-eksenini (−4, 0)'da keser","Artandır ve x-eksenini (4, 0)'da keser","Azalandır ve x-eksenini (0, 8)'de keser"],"a":0,"e":"Eğim −2 &lt; 0: azalan. −2x + 8 = 0 → x = 4: (4, 0). (−4, 0) işaret hatasıdır; \"artan\" eğimin işaretini kaçırmaktır; (0, 8) y-ekseniyle kesişimdir. Bu hafta: grafiğin x-ekseninin üstünde kaldığı x'ler −2x + 8 &gt; 0 eşitsizliğinin çözümüdür: −2x &gt; −8 → x &lt; 4 (negatife bölünce yön değişir)."},
 {"s":"<span class='tag'>4 hafta önce</span> Aşağıdaki eşitliklerden hangisi her x gerçek sayısı için doğrudur (özdeşliktir)?","o":["(x − 3)² = x² − 6x + 9","(x − 3)² = x² − 9","(x + 3)(x − 3) = x² + 9","(x − 3)² = x² − 6x − 9"],"a":0,"e":"(x − 3)² = x² − 6x + 9 tam kare özdeşliğidir: her x için doğru. (x − 3)² = x² − 9 bir özdeşlik değil, bir denklemdir: −6x + 9 = −9 → yalnız x = 3 için doğru. (x + 3)(x − 3) = x² − 9'dur, x² + 9 değil (hiçbir x için doğru değil). Sabit terim (−3)² = +9'dur. Bu hafta: özdeşliğin çözüm kümesi ℝ'dir; bir denklemi düzenlerken 0 · x = 0 çıkması bunu gösterir."}]

# ---------------- Test ----------------
Q3SVG=nlsvg([(-2,False,4,True)],-4,6,'Sayı doğrusunda (−2, 4] aralığı')
QUIZ_L=[
 {"s":"3(x − 2) + 4 = x + 8 denkleminin çözümü hangisidir?","o":["x = 5","x = 3","x = 2,5","x = 7"],"a":0,"e":"3x − 6 + 4 = x + 8 → 3x − 2 = x + 8 → 2x = 10 → x = 5. Kontrol: 3 · 3 + 4 = 13 = 5 + 8 ✓. x = 3, 3'ü yalnız x ile çarpmaktır (3x − 2 + 4); x = 2,5, x'i karşıya işaretini değiştirmeden geçirmektir (4x = 10); x = 7 ise +4'ü unutmaktır (3x − 6 = x + 8)."},
 {"s":"−2x + 5 &gt; 11 eşitsizliğinin çözüm kümesi hangisidir?","o":["(−∞, −3)","(−3, ∞)","(−∞, −3]","(−∞, 3)"],"a":0,"e":"−2x &gt; 6 → −2'ye bölünce yön döner: x &lt; −3 → (−∞, −3). (−3, ∞) yönü çevirmemektir; (−∞, −3] kesin eşitsizlikte −3'ü dahil etmektir; (−∞, 3) bölmede işareti kaybetmektir. Kontrol: x = −4 için 13 &gt; 11 ✓."},
 {"s":"Aşağıda sayı doğrusunda gösterilen küme (−2 dahil değil, 4 dahil; yani (−2, 4] aralığı) hangi eşitsizlik sisteminin çözüm kümesidir?"+Q3SVG,"o":["x + 3 &gt; 1 ve 2x ≤ 8","x + 3 ≥ 1 ve 2x &lt; 8","x + 3 &gt; 1 veya 2x ≤ 8","x − 3 &gt; 1 ve 2x ≤ 8"],"a":0,"e":"x + 3 &gt; 1 → x &gt; −2; 2x ≤ 8 → x ≤ 4; \"ve\": (−2, 4] ✓. İkinci seçenek [−2, 4) verir: uçların açık/kapalı oluşu ters. \"veya\" birleşim alır: (−2, ∞) ∪ (−∞, 4] = ℝ. x − 3 &gt; 1 → x &gt; 4 ve x ≤ 4: ortak nokta yok, ∅."},
 {"tag":"bağlam","s":"Bir telefon %20 şarjla prize takılıyor ve şarj dakikada 2 puan artıyor (doğrusal kabul ediliyor). Şarjın en az %80 olması için telefon prizde ne kadar kalmalıdır?","o":["En az 30 dakika","En az 40 dakika","En fazla 30 dakika","En az 50 dakika"],"a":0,"e":"20 + 2t ≥ 80 → 2t ≥ 60 → t ≥ 30 dakika. 40 dakika, başlangıçtaki %20'yi unutup 80'i 2'ye bölmektir; \"en fazla\" yönü ters okumaktır; 50 dakika, 20'yi karşıya geçirirken işaret hatası yapmaktır (2t ≥ 100)."},
 {"s":"Aşağıdaki denklemin çözümü hangisidir? "+FR('x − 1','3')+" − "+FR('x − 3','4')+" = 1","o":["x = 7","x = 25","x = −4","x = 10"],"a":0,"e":"12 ile çarp: 4(x − 1) − 3(x − 3) = 12 → 4x − 4 − 3x + 9 = 12 → x + 5 = 12 → x = 7. Kontrol: 6/3 − 4/4 = 2 − 1 = 1 ✓. 25, −3(x − 3)'ü −3x − 9 yazmaktır; −4, sağdaki 1'i 12'yle çarpmayı unutmaktır; 10 ise payları parantezsiz çarpmaktır (4x − 1 − 3x + 3)."},
 {"s":"Aşağıdaki denklemlerden hangisinin çözüm kümesi boş kümedir?","o":["2(x + 3) = 2x + 5","2(x + 3) = 2x + 6","2(x + 3) = 3x + 6","2(x + 3) = 0"],"a":0,"e":"2x + 6 = 2x + 5 → 0 · x = −1: hiçbir x için doğru değil, ∅. 2(x + 3) = 2x + 6 her x için doğru (ℝ). 2(x + 3) = 3x + 6 → x = 0: çözüm var, {0}; \"x = 0\" boş küme demek değildir. 2(x + 3) = 0 → x = −3."},
 {"tag":"bağlam","s":"İzmit'teki bir dükkân için iki kargo firması karşılaştırılıyor. A firması gönderi başına 40 TL sabit ücret ile kilogram başına 6 TL, B firması yalnız kilogram başına 10 TL alıyor. B firması hangi paketler için A'dan daha ucuzdur?","o":["10 kg'dan hafif paketlerde","10 kg'dan ağır paketlerde","4 kg'dan hafif paketlerde","2,5 kg'dan hafif paketlerde"],"a":0,"e":"10m &lt; 40 + 6m → 4m &lt; 40 → m &lt; 10 kg. Kontrol: 5 kg için B 50 TL, A 70 TL ✓. \"Ağır paketlerde\" yönü ters okumaktır (10 kg'dan sonra A ucuz); 4 kg, 40'ı yalnız 10'a bölmektir; 2,5 kg, 6m'yi karşıya işaret değiştirmeden geçirmektir (16m &lt; 40)."},
 {"tag":"bağlam","s":"Kartepe yolunda bir gün hava sıcaklığının yükseklikle T(h) = 15 − 6h kuralına göre değiştiği varsayılıyor (T: °C, h: deniz seviyesinden yükseklik, km). Sıcaklığın 6 °C ile 9 °C arasında (uçlar dahil) olduğu yükseklikler hangisidir?","o":["1 km ≤ h ≤ 1,5 km","−1,5 km ≤ h ≤ −1 km","h ≤ 1 km ya da h ≥ 1,5 km","1,5 km ≤ h ≤ 1 km; çözüm yoktur"],"a":0,"e":"6 ≤ 15 − 6h ≤ 9 → −9 ≤ −6h ≤ −6 → −6'ya bölünce iki yön de döner: 1,5 ≥ h ≥ 1 → 1 ≤ h ≤ 1,5 km. Kontrol: h = 1 için 9 °C, h = 1,5 için 6 °C ✓. Negatif yükseklikler bölmede işareti kaybetmektir; \"ya da\" iki parçası aralığın dışını almaktır; \"1,5 ≤ h ≤ 1\" ise yönleri çevirip yazımı küçükten büyüğe düzeltmemektir."},
 {"tag":"bağlam","s":"Kocaeli'de bir mahallenin deprem toplanma alanındaki su deposunda 2400 L su var ve günde 150 L kullanılıyor. Depoda her zaman en az 600 L yedek su kalması isteniyor. Bu koşulla su kaç gün kullanılabilir?","o":["En fazla 12 gün","En az 12 gün","En fazla 16 gün","En fazla 20 gün"],"a":0,"e":"2400 − 150t ≥ 600 → −150t ≥ −1800 → −150'ye bölünce yön döner: t ≤ 12 gün. \"En az\" yönü çevirmemektir; 16 gün, yedeği unutup 2400'ü 150'ye bölmektir; 20 gün, 600'ü karşıya işaret hatasıyla geçirmektir (3000 / 150)."},
 {"s":"(m − 2)x = m² − 4 denklemi için aşağıdakilerden hangisi doğrudur?","o":["m = 2 için çözüm kümesi ℝ'dir","m = 2 için çözüm kümesi boş kümedir","m = −2 için çözüm kümesi boş kümedir","Her m için tek çözüm vardır: x = m + 2"],"a":0,"e":"m = 2: 0 · x = 0 → her x çözüm, ℝ (boş küme değil). m = −2: −4x = 0 → x = 0, tek çözüm var. m ≠ 2 için x = (m − 2)(m + 2)/(m − 2) = m + 2; ama m = 2'de bölme yapılamaz, bu yüzden \"her m için tek çözüm\" yanlıştır."},
 {"s":"a &lt; 0 olmak üzere ax − 3a &gt; 0 eşitsizliğinin çözüm kümesi hangisidir?","o":["(−∞, 3)","(3, ∞)","(−∞, −3)","(−3, ∞)"],"a":0,"e":"ax &gt; 3a; a negatif olduğu için a'ya bölünce yön döner: x &lt; 3. Kontrol a = −1: −x + 3 &gt; 0 → x &lt; 3 ✓. (3, ∞) yönü çevirmemektir; −3'lü seçenekler 3a / a'yı −3 sanmaktır."},
 {"s":"Kaç tane x tam sayısı hem 5 − 2x &lt; 11 hem de 3x − 4 ≤ 2x + 3 eşitsizliğini sağlar?","o":["10","11","9","Sonsuz sayıda"],"a":0,"e":"5 − 2x &lt; 11 → −2x &lt; 6 → x &gt; −3; 3x − 4 ≤ 2x + 3 → x ≤ 7. Kesişim (−3, 7]: tam sayılar −2, −1, ..., 7 → 10 tane. 11, −3'ü de saymaktır (açık uç); 9, 7'yi saymamaktır (kapalı uç); \"sonsuz\", ilk eşitsizlikte yönü çevirmeyip x &lt; −3 bulmaktır."},
 {"open":True,"s":"2(3 − x) ≥ x − 9 eşitsizliği veriliyor. a) Eşitsizliği çöz; negatif bir sayıya böldüğün adımı belirt. b) Çözüm kümesini aralık gösterimiyle yaz ve sayı doğrusunda nasıl gösterileceğini (uç noktası dolu mu boş mu, gölge hangi yönde) açıkla. c) x'li terimleri sağ tarafta toplayarak ikinci bir yoldan çöz ve aynı sonucu bulduğunu göster. d) Çözüm kümesindeki en büyük tam sayıyı yaz; bu sayı ve x = 6 için eşitsizliği kontrol et.","ans":"a) 6 − 2x ≥ x − 9 → −3x ≥ −15 → −3'e bölünce yön döner: x ≤ 5. b) (−∞, 5]; 5'te dolu daire, gölge sola doğru (ok). c) 6 + 9 ≥ x + 2x → 15 ≥ 3x → 5 ≥ x (pozitif 3'e bölündü, yön aynı): x ≤ 5. d) En büyük tam sayı 5: 2(3 − 5) = −4 ≥ 5 − 9 = −4 ✓ (eşitlik, ≥ sağlanır). x = 6: 2(−3) = −6 ≥ −3 yanlış; 6 kümede değil ✓.","e":"Dağılma + negatife bölmede yön değişimi + (−∞, 5] ve dolu uç + pozitif katsayılı ikinci yol + uç noktada eşitlik kontrolü beklenir."},
 {"open":True,"s":"mx − 4 = 2x + m denklemi veriliyor (m bir gerçek sayı). a) Denklemi (…) · x = (…) biçimine getir. b) m'nin hangi değerinde denklemin çözümü yoktur? Gerekçelendir. c) m ≠ 2 için çözümü m cinsinden yaz. d) Çözümü x = 3 olan m değerini bul ve yerine koyarak doğrula. e) Denklemi her x için sağlayan bir m değeri var mıdır? Açıkla.","ans":"a) (m − 2)x = m + 4. b) m = 2: 0 · x = 6; sol taraf her x için 0 olduğundan hiçbir x sağlamaz, ∅. c) x = (m + 4)/(m − 2). d) 3m − 4 = 6 + m → 2m = 10 → m = 5; kontrol: 5 · 3 − 4 = 11 = 2 · 3 + 5 ✓ ve (5 + 4)/(5 − 2) = 3 ✓. e) Her x için sağlanması için 0 · x = 0 gerekir: m − 2 = 0 ve m + 4 = 0 aynı anda olmalı; m = 2 ve m = −4 birlikte olamaz, böyle bir m yoktur.","e":"A · x = B biçimi + A = 0 durumunda B ≠ 0 → ∅ + m ≠ 2 için bölme + x = 3'ü yerine koyup m = 5 + 'her x' için A = 0 ve B = 0'ın aynı anda gerektiği beklenir."}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# ---------------- Simülasyon verileri ----------------
TZP=[[3,2,1,8],[2,5,4,1],[4,3,1,9],[5,1,2,10],[3,6,5,2],[6,4,2,8],[2,4,2,4],[2,3,2,5]]
TZSOL=[]
for (a,b,c,d) in TZP:
    if a!=c:
        x=Fr(d-b,a-c); assert x.denominator==1 and 1<=x<=6; TZSOL.append(int(x))
        assert a*x+b==c*x+d
    else: TZSOL.append('R' if b==d else 'E')
assert TZSOL==[3,2,2,3,2,1,'R','E']
assert max(a+b for (a,b,c,d) in TZP)<=12 and max(c+d for (a,b,c,d) in TZP)<=12

# Parametre kaşifi ön ayarları (sol: p1·x + q1, sağ: p2·x + q2) – JS tarafında aynı formüller
def pk_eval(i,m):
    m=Fr(m)
    P=[(m,2,3,m,'='),(m-3,0,0,m*m-9,'='),(m*m-4,0,0,m+2,'='),(m-1,0,0,2*(m-1),'>'),(m,1,1,m,'≥')][i]
    p1,q1,p2,q2,rel=P; return p1-p2,q2-q1,rel
PK_SPEC=[[3],[3],[2,-2],[1],[1]]
for i,sp in enumerate(PK_SPEC):
    for k in range(-10,11):
        m=Fr(k,2); A,B,rel=pk_eval(i,m)
        assert (A==0)==(m in sp), (i,m)
assert pk_eval(0,3)==(0,1,'=') and pk_eval(1,3)==(0,0,'=') and pk_eval(2,2)==(0,4,'=') and pk_eval(2,-2)==(0,0,'=')
assert pk_eval(3,1)[:2]==(0,0) and pk_eval(4,1)[:2]==(0,0)
for k in range(-10,11):
    m=Fr(k,2)
    if m!=3: A,B,_=pk_eval(1,m); assert B/A==m+3
    if m not in (2,-2): A,B,_=pk_eval(2,m); assert B/A==1/(m-2)
    if m!=1:
        A,B,_=pk_eval(3,m); assert B/A==2
        A,B,_=pk_eval(4,m); assert B/A==1
A,B,_=pk_eval(0,1); assert B/A==Fr(1,2)
A,B,_=pk_eval(0,5); assert B/A==Fr(3,2)

# Hata avcısı
HA=[
 {"p":"5 − 2x &gt; 9 eşitsizliğini çöz.","s":["5'i karşıya geçir: −2x &gt; 9 − 5, yani −2x &gt; 4","İki tarafı −2'ye böl: x &gt; −2","Çözüm kümesi: (−2, ∞)"],"w":1,"fix":"x &lt; −2 → (−∞, −2)","e":"Negatif bir sayıya bölerken eşitsizliğin yönü çevrilmelidir. Kontrol: x = 0 için 5 &gt; 9 yanlış; oysa 0, (−2, ∞) kümesinde."},
 {"p":"3(x − 4) = 2x + 1 denklemini çöz.","s":["Parantezi aç: 3x − 4 = 2x + 1","x'leri sola, sayıları sağa topla: 3x − 2x = 1 + 4","x = 5"],"w":0,"fix":"3x − 12 = 2x + 1 → x = 13","e":"3, parantezin içindeki her terimle çarpılır: 3 · (−4) = −12. Kontrol: x = 5 için 3 · 1 = 3 ama 2 · 5 + 1 = 11; eşit değil."},
 {"p":"(x + 1)/2 − (x − 3)/4 = 2 denklemini çöz.","s":["Her terimi 4 ile çarp: 2(x + 1) − x − 3 = 8","Parantezi aç: 2x + 2 − x − 3 = 8","x − 1 = 8 → x = 9"],"w":0,"fix":"2(x + 1) − (x − 3) = 8 → 2x + 2 − x + 3 = 8 → x = 3","e":"Kesir çizgisi bir parantez gibidir: önündeki eksi payın tamamına dağılır, −(x − 3) = −x + 3. Kontrol: x = 9 için 5 − 1,5 = 3,5 ≠ 2; x = 3 için 2 − 0 = 2 ✓."},
 {"p":"−3x ≤ 12 eşitsizliğini çöz.","s":["İki tarafı −3'e bölmek gerekiyor","x ≤ −4","Çözüm kümesi: (−∞, −4]"],"w":1,"fix":"x ≥ −4 → [−4, ∞)","e":"−3 negatif olduğu için bölünce ≤, ≥ olur. Kontrol: x = 0 için 0 ≤ 12 doğru ama 0, (−∞, −4] kümesinde değil."},
 {"p":"2x + 3 &lt; −5 eşitsizliğini çöz.","s":["İki taraftan 3 çıkar: 2x &lt; −8","Sağ taraf negatif olduğu için yönü çevirip 2'ye böl: x &gt; −4","Çözüm kümesi: (−4, ∞)"],"w":1,"fix":"x &lt; −4 → (−∞, −4)","e":"Yön yalnız negatif bir sayıyla çarpınca ya da bölünce değişir. Burada pozitif 2'ye bölündü; sağ tarafın negatif olması yönü etkilemez. Kontrol: x = 0 için 3 &lt; −5 yanlış."},
 {"p":"−1 ≤ 3 − 2x &lt; 7 eşitsizliğini çöz.","s":["Üç taraftan 3 çıkar: −4 ≤ −2x &lt; 4","Üç tarafı −2'ye böl, iki yönü de çevir: 2 ≥ x &gt; −2","Çözüm kümesi: [2, −2)"],"w":2,"fix":"−2 &lt; x ≤ 2 → (−2, 2]","e":"Aralık küçük uçtan büyük uca yazılır; her ucun açık ya da kapalı oluşu kendi yanındaki sembolden gelir: −2'nin yanında &gt; (açık), 2'nin yanında ≥ (kapalı)."},
 {"p":"2x − 1 &gt; 1 ve x + 2 ≤ 6 sistemini çöz.","s":["Birinci: 2x &gt; 2 → x &gt; 1","İkinci: x ≤ 4","Çözüm kümesi: [1, 4]"],"w":2,"fix":"(1, 4]","e":"x &gt; 1'de 1 dahil değildir: sol uç açık parantezle yazılır. Kontrol: x = 1 için 2 · 1 − 1 = 1 &gt; 1 yanlış."},
 {"p":"4x + 6 = 2(2x + 3) denklemini çöz.","s":["Parantezi aç: 4x + 6 = 4x + 6","x'leri ve sayıları topla: 0 · x = 0","Çözüm: x = 0"],"w":2,"fix":"0 · x = 0 her x için doğru: çözüm kümesi ℝ","e":"0 · x = 0, \"x sıfırdır\" demek değildir; x yerine hangi sayı konursa konsun doğrudur. Kontrol: x = 5 için 26 = 26."},
 {"p":"2(x + 1) = 2x + 5 denklemini çöz.","s":["Parantezi aç: 2x + 2 = 2x + 5","x'leri ve sayıları topla: 0 · x = 3","Her x için doğru: çözüm kümesi ℝ"],"w":2,"fix":"0 · x = 3 hiçbir x için doğru değil: çözüm kümesi ∅","e":"0 · x her zaman 0'dır; 3 olamaz. Grafikte y = 2x + 2 ile y = 2x + 5 paralel doğrulardır (H6): hiç kesişmezler."}]
for q in HA: assert 0<=q["w"]<len(q["s"])
assert [q["w"] for q in HA]!=[len(q["s"])-1 for q in HA]

SIM=r"""
/* --- yardımcılar --- */
document.head.insertAdjacentHTML('beforeend','<style>.svgwrap svg text{paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}.haStep{display:block;width:100%;text-align:left;margin:6px 0;padding:9px 12px;border:1.5px solid var(--line);border-radius:8px;background:var(--paper);color:var(--ink);font:inherit;font-size:16px;cursor:pointer}.haStep.ok{border-color:var(--ok);background:var(--ok2)}.haStep.bad{border-color:var(--bad);background:var(--bad2)}.sim select{font:inherit;padding:6px;border-radius:8px;max-width:100%}</style>');
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b];}return a;}
function fmtN(v){if(v==null||!isFinite(v))return 'tanımsız';let r=Math.round(v*1000)/1000;if(Object.is(r,-0))r=0;return String(r).replace('.',',').replace('-','−');}
function fracS(n,d){if(d<0){n=-n;d=-d;}const g=gcd(n,d)||1;n/=g;d/=g;return d===1?fmtN(n):(n<0?'−':'')+Math.abs(n)+'/'+d;}
function toFr(v){if(!isFinite(v))return fmtN(v);for(let d=1;d<=64;d++){const n=Math.round(v*d);if(Math.abs(n/d-v)<1e-9)return fracS(n,d);}return fmtN(v);}
function numS(v){return Math.abs(v*4-Math.round(v*4))<1e-9?fmtN(v):toFr(v);}
function lin(a,b,v){v=v||'x';let s='';
  if(Math.abs(a)>1e-12){const A=numS(Math.abs(a));s=(a<0?'−':'')+(A==='1'?'':A.indexOf('/')>=0?'('+A+')':A)+v;}
  if(Math.abs(b)>1e-12||!s){const B=numS(Math.abs(b));s=s?s+(b<0?' − ':' + ')+B:(b<0?'−':'')+B;}
  return s;}
const relH=r=>r==='<'?'&lt;':r==='>'?'&gt;':r;
const FLIP={'<':'>','>':'<','≤':'≥','≥':'≤'};
function relT(l,r,rel){return rel==='<'?l<r-1e-12:rel==='>'?l>r+1e-12:rel==='≤'?l<=r+1e-12:rel==='≥'?l>=r-1e-12:Math.abs(l-r)<1e-12;}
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
function dot(P,x,y,col,r,lab,dx,dy){if(!P.inX(x)||!P.inY(y))return;P.svg.appendChild(el('circle',{cx:P.X(x),cy:P.Y(y),r:r||6,fill:col,stroke:'#fff','stroke-width':2}));
  if(lab)P.svg.appendChild(el('text',{x:P.X(x)+(dx==null?9:dx),y:P.Y(y)+(dy==null?-8:dy),'text-anchor':dx<0?'end':'start','font-size':'13','font-weight':'700',fill:col},lab));}
function path(P,pts,at){P.g.appendChild(el('path',Object.assign({d:pts.map((q,i)=>(i?'L':'M')+P.X(q[0]).toFixed(1)+' '+P.Y(q[1]).toFixed(1)).join(' '),fill:'none'},at)));}
/* sayı doğrusu: X fonksiyonu döner */
function nl(svg,x0,x1,y,tick,lab){const W=400,L=20,Rr=20,X=x=>L+(x-x0)/(x1-x0)*(W-L-Rr);const ink=css('--ink'),ink2=css('--ink2');
  svg.appendChild(el('line',{x1:X(x0)-10,y1:y,x2:X(x1)+10,y2:y,stroke:ink,'stroke-width':1.8}));
  for(let x=x0;x<=x1+1e-9;x+=tick){const big=Math.abs(Math.round(x/lab)*lab-x)<1e-9;svg.appendChild(el('line',{x1:X(x),y1:y-(big?7:4),x2:X(x),y2:y+(big?7:4),stroke:ink,'stroke-width':big?1.6:1}));
    if(big)svg.appendChild(el('text',{x:X(x),y:y+21,'text-anchor':'middle','font-size':'11',fill:Math.abs(x)<1e-9?ink:ink2,'font-weight':Math.abs(x)<1e-9?'700':'400'},fmtN(x)));}
  return X;}
/* aralıklar: {lo,hi,lc,hc} */
function ivEmpty(v){return v.lo>v.hi+1e-12||(eqN(v.lo,v.hi)&&!(v.lc&&v.hc));}
function interI(p,q){const lo=Math.max(p.lo,q.lo),hi=Math.min(p.hi,q.hi);
  const lc=(eqN(p.lo,lo)?p.lc:true)&&(eqN(q.lo,lo)?q.lc:true),hc=(eqN(p.hi,hi)?p.hc:true)&&(eqN(q.hi,hi)?q.hc:true);
  const r={lo,hi,lc:isFinite(lo)&&lc,hc:isFinite(hi)&&hc};return ivEmpty(r)?null:r;}
function normS(S){const s=S.filter(v=>!ivEmpty(v)).map(v=>Object.assign({},v)).sort((p,q)=>p.lo===q.lo?(q.lc-p.lc):(p.lo<q.lo?-1:1));const o=[];
  s.forEach(v=>{const L=o[o.length-1];
    if(L&&(v.lo<L.hi-1e-12||(eqN(v.lo,L.hi)&&(v.lc||L.hc)))){if(eqN(v.lo,L.lo))L.lc=L.lc||v.lc;
      if(v.hi>L.hi+1e-12){L.hi=v.hi;L.hc=v.hc;}else if(eqN(v.hi,L.hi))L.hc=L.hc||v.hc;}
    else o.push(v);});return o;}
function interS(A,B){const o=[];A.forEach(p=>B.forEach(q=>{const r=interI(p,q);if(r)o.push(r);}));return normS(o);}
const unionS=(A,B)=>normS(A.concat(B));
const isR=S=>S.length===1&&S[0].lo===-Infinity&&S[0].hi===Infinity;
function setStr(S){if(!S.length)return '∅';if(isR(S))return 'ℝ';
  return S.map(v=>{if(eqN(v.lo,v.hi))return '{'+toFr(v.lo)+'}';const a=isFinite(v.lo)?toFr(v.lo):'−∞',b=isFinite(v.hi)?toFr(v.hi):'∞';
    return (v.lc?'[':'(')+a+((a+b).indexOf(',')>=0?'; ':', ')+b+(v.hc?']':')');}).join(' ∪ ');}
function intList(S){let out=[];for(const v of S){if(!isFinite(v.lo)||!isFinite(v.hi))return null;
  const a=v.lc?Math.ceil(v.lo-1e-9):Math.floor(v.lo+1e-9)+1,b=v.hc?Math.floor(v.hi+1e-9):Math.ceil(v.hi-1e-9)-1;for(let k=a;k<=b;k++)out.push(k);}return out;}
/* a·x + b rel c çözümü */
function ineqSol(a,b,rel,c){const R0={lo:-Infinity,hi:Infinity,lc:false,hc:false};let st=lin(a,b)+' '+relH(rel)+' '+numS(c);
  if(Math.abs(a)<1e-12){const ok=relT(b,c,rel);st+=' → x kalmadı: '+numS(b)+' '+relH(rel)+' '+numS(c)+(ok?' doğru → <b>her x</b> (ℝ)':' yanlış → <b>hiçbir x</b> (∅)');return {set:ok?[R0]:[],st};}
  const rhs=c-b;if(Math.abs(b)>1e-12)st+=' → '+lin(a,0)+' '+relH(rel)+' '+numS(rhs);
  const r2=a<0?FLIP[rel]:rel,t=rhs/a;
  if(!eqN(a,1))st+=' → x '+relH(r2)+' '+toFr(t)+(a<0?' <span style="color:var(--bad)">(negatif sayıya bölündü: yön değişti)</span>':'');
  const iv=r2==='<'?{lo:-Infinity,hi:t,lc:false,hc:false}:r2==='≤'?{lo:-Infinity,hi:t,lc:false,hc:true}:r2==='>'?{lo:t,hi:Infinity,lc:false,hc:false}:{lo:t,hi:Infinity,lc:true,hc:false};
  return {set:[iv],st};}
/* sayı doğrusunda küme çiz */
function drawSet(svg,X,y,S,col,x0,x1){const bg=css('--paper');
  S.forEach(v=>{const a=isFinite(v.lo)?X(v.lo):X(x0)-10,b=isFinite(v.hi)?X(v.hi):X(x1)+10;
    if(b-a>0.5)svg.appendChild(el('line',{x1:a,y1:y,x2:b,y2:y,stroke:col,'stroke-width':7,'stroke-opacity':.85,'stroke-linecap':'butt'}));
    if(!isFinite(v.lo))svg.appendChild(el('polygon',{points:(a-7)+','+y+' '+(a+5)+','+(y-8)+' '+(a+5)+','+(y+8),fill:col}));
    if(!isFinite(v.hi))svg.appendChild(el('polygon',{points:(b+7)+','+y+' '+(b-5)+','+(y-8)+' '+(b-5)+','+(y+8),fill:col}));
    [[v.lo,v.lc],[v.hi,v.hc]].forEach(([p,cl])=>{if(isFinite(p))svg.appendChild(el('circle',{cx:X(p),cy:y,r:6.5,fill:cl?col:bg,stroke:col,'stroke-width':2.5}));});});}

/* --- Terazi modeli --- */
const TZP=__TZ__;
let TZ={a:0,b:0,c:0,d:0,hist:[],log:[],cheat:false,msg:''};
function tzSide(a,b){const p=[];if(a)p.push((a===1?'':a)+'x');if(b)p.push(String(b));return p.length?p.join(' + '):'0';}
const tzEq=s=>tzSide(s.a,s.b)+' = '+tzSide(s.c,s.d);
const DAT={2:"'ye",3:"'e",4:"'e",5:"'e",6:"'ya"};
function tzInit(){$('#tzSel').innerHTML=TZP.map((q,i)=>'<option value="'+i+'">'+tzEq({a:q[0],b:q[1],c:q[2],d:q[3]})+'</option>').join('');tzLoad();}
function tzLoad(){const q=TZP[+$('#tzSel').value];Object.assign(TZ,{a:q[0],b:q[1],c:q[2],d:q[3],hist:[],cheat:false,msg:''});TZ.log=[tzEq(TZ)];tzDraw();}
function tzPush(){TZ.hist.push({a:TZ.a,b:TZ.b,c:TZ.c,d:TZ.d,cheat:TZ.cheat,log:TZ.log.slice()});}
function tzOp(k){const s=TZ;let m='',ch=false;
  if(k==='x'){if(s.a>0&&s.c>0){tzPush();s.a--;s.c--;ch=true;m='İki kefeden birer x çıkarıldı: denge korunur.';}else m='Kefelerden birinde x kalmadı: bu işlem yapılamaz.';}
  else if(k==='1'){if(s.b>0&&s.d>0){tzPush();s.b--;s.d--;ch=true;m='İki kefeden birer birim çıkarıldı: denge korunur.';}else m='Kefelerden birinde birim ağırlık kalmadı.';}
  else if(k==='div'){const g=[s.a,s.b,s.c,s.d].reduce((p,v)=>gcd(p,v),0);
    if(g>1){tzPush();s.a/=g;s.b/=g;s.c/=g;s.d/=g;ch=true;m='İki kefe '+g+(DAT[g]||"'e")+' bölündü: her kefede her şeyin 1/'+g+'\'i kaldı.';}
    else m='Kefelerdeki sayıların (x sayıları ve birimler) 1\'den büyük ortak böleni yok.';}
  else if(k==='cheat'){if(s.b>0){tzPush();s.b--;s.cheat=true;ch=true;m='<span style="color:var(--bad)">Yalnız sol kefeden 1 birim çıkarıldı: bu yeni denklem eskisine denk değil.</span> Kaydırıcıyla dene: denge artık başka bir x\'te (ya da hiçbir x\'te).';}else m='Sol kefede birim ağırlık yok.';}
  if(ch)s.log.push(tzEq(s));s.msg=m;tzDraw();}
function tzUndo(){const h0=TZ.hist.pop();if(!h0){TZ.msg='Geri alınacak adım yok.';tzDraw();return;}Object.assign(TZ,h0);TZ.msg='Son adım geri alındı.';tzDraw();}
function tzDraw(){const s=TZ,t=+$('#tzT').value;$('#tzTo').value=t;
  const Lw=s.a*t+s.b,Rw=s.c*t+s.d,diff=Lw-Rw,ang=-Math.max(-12,Math.min(12,diff*2.5))*Math.PI/180;
  const svg=$('#tzSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold');
  const px=200,py=62,hl=135;
  svg.appendChild(el('polygon',{points:px+','+py+' 184,236 216,236',fill:css('--line'),stroke:ink2,'stroke-width':1.5}));
  svg.appendChild(el('line',{x1:150,y1:238,x2:250,y2:238,stroke:ink2,'stroke-width':3,'stroke-linecap':'round'}));
  const ex=[px-hl*Math.cos(ang),px+hl*Math.cos(ang)],ey=[py-hl*Math.sin(ang),py+hl*Math.sin(ang)];
  svg.appendChild(el('line',{x1:ex[0],y1:ey[0],x2:ex[1],y2:ey[1],stroke:ink,'stroke-width':6,'stroke-linecap':'round'}));
  svg.appendChild(el('circle',{cx:px,cy:py,r:6,fill:gd,stroke:ink,'stroke-width':1.5}));
  [[s.a,s.b,Lw,'Sol'],[s.c,s.d,Rw,'Sağ']].forEach(([nx,nu,w,lab],i)=>{const cx=ex[i],top=ey[i],pyy=top+78;
    svg.appendChild(el('line',{x1:cx,y1:top,x2:cx-56,y2:pyy,stroke:ink2,'stroke-width':1.2}));
    svg.appendChild(el('line',{x1:cx,y1:top,x2:cx+56,y2:pyy,stroke:ink2,'stroke-width':1.2}));
    svg.appendChild(el('path',{d:'M'+(cx-60)+' '+pyy+' Q'+cx+' '+(pyy+18)+' '+(cx+60)+' '+pyy+' Z',fill:css('--sky'),stroke:ink,'stroke-width':2}));
    const items=[];for(let k=0;k<nx;k++)items.push('x');for(let k=0;k<nu;k++)items.push('1');
    const per=6,iw=19;items.forEach((it,k)=>{const r=Math.floor(k/per),c=k%per,n=Math.min(per,items.length-r*per),x=cx-(n*iw)/2+c*iw+iw/2,y=pyy-11-r*20;
      if(it==='x'){svg.appendChild(el('rect',{x:x-8.5,y:y-8.5,width:17,height:17,rx:3,fill:nv}));svg.appendChild(el('text',{x:x,y:y+4.5,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:'#fff',style:'stroke:none'},'x'));}
      else{svg.appendChild(el('circle',{cx:x,cy:y,r:8,fill:gd}));svg.appendChild(el('text',{x:x,y:y+4,'text-anchor':'middle','font-size':'11','font-weight':'700',fill:'#fff',style:'stroke:none'},'1'));}});
    svg.appendChild(el('text',{x:cx,y:pyy+32,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ink},lab+': '+w));});
  let h='<b style="font-size:20px">'+tzEq(s)+'</b>'+(s.cheat?' <span style="color:var(--bad)">(hileli adım var)</span>':'')+'<br>';
  h+='x = '+t+' için sol kefe '+Lw+', sağ kefe '+Rw+' → '+(diff===0?'<b style="color:var(--ok)">denge</b>':diff>0?'sol kefe ağır basar':'sağ kefe ağır basar')+'<br>';
  if(s.msg)h+=s.msg+'<br>';
  const q=TZP[+$('#tzSel').value],v=(s.a===1&&s.b===0&&s.c===0)?s.d:(s.c===1&&s.d===0&&s.a===0)?s.b:null;
  if(v!==null){const L0=q[0]*v+q[1],R0=q[2]*v+q[3];h+='<b style="color:var(--ok)">x yalnız kaldı: x = '+v+'.</b> İlk denklemde kontrol: '+tzSide(q[0],q[1])+' → '+L0+', '+tzSide(q[2],q[3])+' → '+R0+(L0===R0?' ✓':' ✗ <span style="color:var(--bad)">Eşit değil: hileli adım çözümü değiştirdi.</span>')+'<br>';}
  else if(s.a===0&&s.c===0)h+=(s.b===s.d?'<b style="color:var(--ok)">Kefelerde yalnız aynı sayılar kaldı ('+s.b+' = '+s.d+'): kutu ne kadar ağır olursa olsun denge.</b> Her x çözüm: denklem bir özdeşlik.':'<b style="color:var(--bad)">Kefelerde yalnız sayılar kaldı ve eşit değil ('+s.b+' ≠ '+s.d+'): hiçbir x dengeyi sağlamaz.</b> Çözüm kümesi ∅.')+'<br>';
  else if(s.a===s.c)h+='İki kefede eşit sayıda x var: x\'leri çıkarınca ne kalacak?<br>';
  h+='<span style="font-size:15px">Adımlar: '+s.log.join(' → ')+'</span>';
  $('#tzOut').innerHTML=h;}
$('#tzSel').addEventListener('change',tzLoad);$('#tzT').addEventListener('input',tzDraw);
$('#tzX').onclick=()=>tzOp('x');$('#tz1').onclick=()=>tzOp('1');$('#tzDiv').onclick=()=>tzOp('div');$('#tzCheat').onclick=()=>tzOp('cheat');$('#tzUndo').onclick=tzUndo;$('#tzReset').onclick=tzLoad;

/* --- Eşitsizlik yön değiştirici --- */
let YD={p:1,raf:null,seen:{}};
const YDK=[['add','ekleme/çıkarma'],['mulpos','pozitifle çarpma'],['divpos','pozitife bölme'],['mulneg','negatifle çarpma'],['divneg','negatife bölme'],['mul0','0 ile çarpma']];
const ydF=(v,op,k)=>op==='+'?v+k:op==='−'?v-k:op==='×'?v*k:(k===0?NaN:v/k);
const relOf=(u,v)=>eqN(u,v)?'=':u<v?'<':'>';
function ydVal(v,op,k){return op==='÷'?fracS(v,k):fmtN(ydF(v,op,k));}
function ydDraw(){const a=+$('#ydA').value,b=+$('#ydB').value,op=$('#ydOp').value,k=+$('#ydK').value;
  $('#ydAo').value=fmtN(a);$('#ydBo').value=fmtN(b);$('#ydKo').value=fmtN(k);
  const fa=ydF(a,op,k),fb=ydF(b,op,k),und=!isFinite(fa),p=und?0:YD.p;
  const ca=a+((und?a:fa)-a)*p,cb=b+((und?b:fb)-b)*p;
  const M=Math.max(...[a,b,fa,fb].filter(isFinite).map(Math.abs));const R0=M<=7?8:M<=11?12:M<=15?16:20,lab=R0===8?2:R0===12?3:R0===16?4:5;
  const svg=$('#ydSvg');svg.innerHTML='';const nv=css('--navy2'),bad=css('--bad'),ink=css('--ink'),ink2=css('--ink2');
  const X1=nl(svg,-R0,R0,72,1,lab),X2=nl(svg,-R0,R0,180,1,lab);
  svg.appendChild(el('text',{x:4,y:50,'font-size':'12','font-weight':'700',fill:ink2},'Önce'));svg.appendChild(el('text',{x:4,y:158,'font-size':'12','font-weight':'700',fill:ink2},'Sonra'));
  [[a,ca,nv],[b,cb,bad]].forEach(([u,cu,col])=>svg.appendChild(el('line',{x1:X1(u),y1:72,x2:X2(cu),y2:180,stroke:col,'stroke-width':1.8,'stroke-dasharray':'5 4'})));
  const lbl=(X,y,u,col,t,up)=>{svg.appendChild(el('circle',{cx:X(u),cy:y,r:7,fill:col,stroke:'#fff','stroke-width':2}));svg.appendChild(el('text',{x:X(u),y:up?y-13:y+36,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:col},t));};
  lbl(X1,72,a,nv,'a',true);lbl(X1,72,b,bad,'b',eqN(a,b)?false:true);lbl(X2,180,ca,nv,"a'",true);lbl(X2,180,cb,bad,"b'",eqN(ca,cb)?false:true);
  const top=fmtN(a)+' '+relOf(a,b)+' '+fmtN(b);svg.appendChild(el('text',{x:200,y:22,'text-anchor':'middle','font-size':'16','font-weight':'700',fill:ink},top));
  const kS='k = '+fmtN(k);
  if(und)svg.appendChild(el('text',{x:200,y:232,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:bad},'0\'a bölme tanımsız'));
  else if(p>=1)svg.appendChild(el('text',{x:200,y:232,'text-anchor':'middle','font-size':'16','font-weight':'700',fill:relOf(a,b)===relOf(fa,fb)?css('--ok'):bad},ydVal(a,op,k)+' '+relOf(fa,fb)+' '+ydVal(b,op,k)));
  const opS=op==='+'?'iki tarafa '+kS+' eklendi':op==='−'?'iki taraftan '+kS+' çıkarıldı':op==='×'?'iki taraf '+kS+' ile çarpıldı':'iki taraf '+kS+' sayısına bölündü';
  let h='Başlangıç: <b>'+fmtN(a)+' '+relH(relOf(a,b))+' '+fmtN(b)+'</b> · İşlem: '+opS+'<br>';
  const key=op==='+'||op==='−'?'add':op==='×'?(k>0?'mulpos':k<0?'mulneg':'mul0'):(k>0?'divpos':k<0?'divneg':null);
  if(und)h+='<b style="color:var(--bad)">0\'a bölme tanımsızdır:</b> bu işlem hiç yapılamaz.';
  else{const r1=relOf(a,b),r2=relOf(fa,fb);h+='Sonuç: <b>'+ydVal(a,op,k)+' '+relH(r2)+' '+ydVal(b,op,k)+'</b> → ';
    if(r1==='=')h+='a = b: eşitlik her işlemde korunur.';
    else if(r2==='=')h+='<b style="color:var(--bad)">İki taraf da 0 oldu.</b> Kesin eşitsizlik eşitliğe dönüştü: 0 ile çarpma bilgiyi siler, bu yüzden yasaktır.';
    else if(r1===r2)h+='<b style="color:var(--ok)">Yön korundu.</b> '+(key==='add'?'Ekleme/çıkarma iki noktayı aynı yöne aynı kadar kaydırır.':'Pozitif sayı uzaklıkları değiştirir ama sırayı korur.');
    else h+='<b style="color:var(--bad)">Yön değişti!</b> Negatif sayıyla çarpma/bölme sayı doğrusunu 0\'a göre yansıtır: soldaki sağa geçer.';
    if(key&&p>=1)YD.seen[key]=1;}
  h+='<br><span style="font-size:15px">Keşif listesi: '+YDK.map(([q,t])=>(YD.seen[q]?'✔ ':'○ ')+t).join(' · ')+' ('+Object.keys(YD.seen).length+'/6)</span>';
  $('#ydOut').innerHTML=h;}
function ydRun(){if(YD.raf){cancelAnimationFrame(YD.raf);YD.raf=null;}
  if(!motionOn()){YD.p=1;ydDraw();return;}
  const t0=performance.now();const step=now=>{YD.p=Math.min(1,(now-t0)/1600);ydDraw();if(YD.p<1)YD.raf=requestAnimationFrame(step);else YD.raf=null;};YD.p=0;YD.raf=requestAnimationFrame(step);}
['#ydA','#ydB','#ydK'].forEach(s=>$(s).addEventListener('input',()=>{YD.p=1;ydDraw();}));$('#ydOp').addEventListener('change',()=>{YD.p=1;ydDraw();});$('#ydRun').onclick=ydRun;

/* --- Sistem çözüm bölgesi gölgeleme --- */
const SGT=[null,
 {ok:(r,j)=>j==='ve'&&r.length===1&&eqN(r[0].lo,-2)&&r[0].lc&&eqN(r[0].hi,3)&&!r[0].hc,h:'İpucu: x ≥ −2 ve x &lt; 3 gerekiyor. Örneğin 1. eşitsizlik x + 2 ≥ 0, 2. eşitsizlik 2x &lt; 6. Katsayıyı negatif seçersen ilişkiyi ters seçmeyi unutma.'},
 {ok:(r,j,s1,s2)=>j==='ve'&&s1.length&&s2.length&&!r.length,h:'İpucu: iki gölge birbirinden uzaklaşsın: x &lt; 1 ve x &gt; 4 gibi.'},
 {ok:(r,j,s1,s2)=>j==='veya'&&isR(r)&&!isR(s1)&&!isR(s2),h:'İpucu: iki gölge zıt yönlere baksın ve üst üste binsin: x &lt; 3 veya x ≥ −1 gibi.'},
 {ok:(r,j)=>{const L=intList(r);return j==='ve'&&L&&L.length===4;},h:'İpucu: (1, 5] aralığında 2, 3, 4, 5 vardır. Uçların açık ya da kapalı olmasına dikkat et.'},
 {ok:r=>r.length===1&&eqN(r[0].lo,1)&&eqN(r[0].hi,1),h:'İpucu: x ≤ 1 ve x ≥ 1. İki uç da kapalı (≤, ≥) olmalı; biri açık olursa küme boşalır.'},
 {ok:(r,j,s1,s2,a1)=>a1<0&&s1.length===1&&s1[0].lo===-Infinity&&eqN(s1[0].hi,2)&&s1[0].hc,h:'İpucu: −2x ≥ −4 gibi: negatife bölünce ≥, ≤ olur. Yani ilişkiyi "≥" seçmelisin.'}];
function sgDraw(){const g=id=>+$(id).value;const a1=g('#sgA1'),b1=g('#sgB1'),c1=g('#sgC1'),a2=g('#sgA2'),b2=g('#sgB2'),c2=g('#sgC2'),r1=$('#sgR1').value,r2=$('#sgR2').value,j=$('#sgJ').value;
  [['#sgA1',a1],['#sgB1',b1],['#sgC1',c1],['#sgA2',a2],['#sgB2',b2],['#sgC2',c2]].forEach(([s,v])=>$(s+'o').value=fmtN(v));
  const S1=ineqSol(a1,b1,r1,c1),S2=ineqSol(a2,b2,r2,c2),res=j==='ve'?interS(S1.set,S2.set):unionS(S1.set,S2.set);
  const ends=[];[S1.set,S2.set].forEach(S=>S.forEach(v=>{if(isFinite(v.lo))ends.push(Math.abs(v.lo));if(isFinite(v.hi))ends.push(Math.abs(v.hi));}));
  const M=ends.length?Math.max(...ends):0,R0=M<=7?8:M<=11?12:M<=15?16:20,lab=R0===8?2:R0===12?3:R0===16?4:5;
  const svg=$('#sgSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),ink=css('--ink');
  const rows=[[42,S1.set,nv,'1) '+lin(a1,b1)+' '+r1+' '+fmtN(c1)],[118,S2.set,gd,'2) '+lin(a2,b2)+' '+r2+' '+fmtN(c2)],[204,res,ok,(j==='ve'?'1 ve 2 (kesişim): ':'1 veya 2 (birleşim): ')+setStr(res)]];
  rows.forEach(([y,S,col,t])=>{const X=nl(svg,-R0,R0,y,1,lab);drawSet(svg,X,y,S,col,-R0,R0);svg.appendChild(el('text',{x:6,y:y-16,'font-size':'13','font-weight':'700',fill:col},t));});
  svg.appendChild(el('line',{x1:10,y1:160,x2:390,y2:160,stroke:css('--line'),'stroke-width':1.5,'stroke-dasharray':'4 4'}));
  let h='1) '+S1.st+' → <b>'+setStr(S1.set)+'</b><br>2) '+S2.st+' → <b>'+setStr(S2.set)+'</b><br>';
  h+=(j==='ve'?'"ve": iki kümenin kesişimi':'"veya": iki kümenin birleşimi')+' → <b style="font-size:20px">'+setStr(res)+'</b>';
  const L=intList(res);if(res.length)h+='<br>Tam sayı çözümleri: '+(L===null?'sonsuz çok':L.length===0?'yok':L.length<=12?L.map(fmtN).join(', ')+' ('+L.length+' tane)':L.length+' tane');
  if(!res.length&&S1.set.length&&S2.set.length&&j==='ve')h+='<br>İki eşitsizlik de tek başına çözümlü ama ortak çözüm yok.';
  const ti=+$('#sgTask').value;if(ti){const okT=SGT[ti].ok(res,j,S1.set,S2.set,a1);h+='<div style="margin-top:8px;padding:6px 8px;border-radius:6px;background:var('+(okT?'--ok2':'--gold2')+')">'+(okT?'<b style="color:var(--ok)">✔ Görev tamamlandı!</b> Başka bir görev seç.':SGT[ti].h)+'</div>';}
  $('#sgOut').innerHTML=h;}
['#sgA1','#sgB1','#sgC1','#sgA2','#sgB2','#sgC2'].forEach(s=>$(s).addEventListener('input',sgDraw));['#sgR1','#sgR2','#sgJ','#sgTask'].forEach(s=>$(s).addEventListener('change',sgDraw));

/* --- Parametre kaşifi --- */
const PK=[
 {t:'mx + 2 = 3x + m',g:'(m − 3)x = m − 2',f:m=>[m,2,3,m],rel:'=',sp:[3]},
 {t:'(m − 3)x = m² − 9',g:'(m − 3)x = (m − 3)(m + 3)',f:m=>[m-3,0,0,m*m-9],rel:'=',sp:[3]},
 {t:'(m² − 4)x = m + 2',g:'(m − 2)(m + 2)x = m + 2',f:m=>[m*m-4,0,0,m+2],rel:'=',sp:[2,-2]},
 {t:'(m − 1)x > 2(m − 1)',g:'(m − 1)x > 2(m − 1)',f:m=>[m-1,0,0,2*(m-1)],rel:'>',sp:[1]},
 {t:'mx + 1 ≥ x + m',g:'(m − 1)x ≥ m − 1',f:m=>[m,1,1,m],rel:'≥',sp:[1]}];
let PKS={i:0,found:PK.map(()=>({}))};
const escT=t=>t.replace(/</g,'&lt;').replace(/>/g,'&gt;');
function pkLoad(){$('#pkSel').innerHTML=PK.map((q,i)=>'<option value="'+i+'">'+escT(q.t)+'</option>').join('');$('#pkSel').value=PKS.i;pkDraw();}
function pkDraw(){PKS.i=+$('#pkSel').value;const q=PK[PKS.i],m=+$('#pkM').value;$('#pkMo').value=fmtN(m);
  const [p1,q1,p2,q2]=q.f(m),A=p1-p2,B=q2-q1;
  q.sp.forEach(s=>{if(eqN(s,m))PKS.found[PKS.i][s]=1;});
  const ys=[q1,q2,p1*-6+q1,p1*6+q1,p2*-6+q2,p2*6+q2,0].map(v=>Math.max(-30,Math.min(30,v)));const RY=rng(ys,8);
  const P=plot($('#pkSvg'),{H:320,x0:-6,x1:6,y0:RY.lo,y1:RY.hi,sx:1,sy:RY.s,lx:2,xl:'x',yl:'y'});
  const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),ink=css('--ink');
  path(P,[[-6,p1*-6+q1],[6,p1*6+q1]],{stroke:nv,'stroke-width':3.5});
  path(P,[[-6,p2*-6+q2],[6,p2*6+q2]],{stroke:gd,'stroke-width':3,'stroke-dasharray':eqN(A,0)&&eqN(B,0)?'9 7':'none'});
  P.svg.appendChild(el('text',{x:52,y:42,'font-size':'13','font-weight':'700',fill:nv},'sol: y = '+lin(p1,q1)));
  P.svg.appendChild(el('text',{x:52,y:60,'font-size':'13','font-weight':'700',fill:gd},'sağ: y = '+lin(p2,q2)));
  const subst=lin(p1,q1)+' '+relH(q.rel)+' '+lin(p2,q2);
  let h='m = '+fmtN(m)+': <b>'+subst+'</b><br>Düzenle: '+escT(q.g)+' → <b>'+numS(A)+' · x '+relH(q.rel)+' '+numS(B)+'</b><br>';
  if(q.rel==='='){
    if(!eqN(A,0)){const xs=B/A,ys0=p1*xs+q1;if(P.inX(xs)){P.g.appendChild(el('line',{x1:P.X(xs),y1:P.Y(Math.max(RY.lo,Math.min(RY.hi,ys0))),x2:P.X(xs),y2:P.Y(0),stroke:bad,'stroke-width':1.5,'stroke-dasharray':'4 4'}));dot(P,xs,ys0,ink,6,'',0,0);dot(P,xs,0,bad,6,'x = '+toFr(xs),8,20);}
      h+='<b style="color:var(--ok)">Tek çözüm:</b> x = '+numS(B)+' / '+numS(A)+' = <b>'+toFr(xs)+'</b> (doğrular tek noktada kesişiyor)';}
    else if(eqN(B,0))h+='<b style="color:var(--ok)">Her x çözüm (ℝ):</b> 0 · x = 0. Doğrular çakışık: iki taraf aynı ifade oldu.';
    else h+='<b style="color:var(--bad)">Çözüm yok (∅):</b> 0 · x = '+numS(B)+'. Doğrular paralel: eğimler eşit, kesişme yok.';}
  else{const S=ineqSol(A,0,q.rel,B).set;const X=P.X,y=P.Y(0);
    S.forEach(v=>{const lo=Math.max(-6,v.lo),hi=Math.min(6,v.hi);if(hi>lo)P.g.appendChild(el('line',{x1:X(lo),y1:y,x2:X(hi),y2:y,stroke:ok,'stroke-width':8,'stroke-opacity':.75}));
      [[v.lo,v.lc],[v.hi,v.hc]].forEach(([e,c])=>{if(isFinite(e)&&P.inX(e))P.svg.appendChild(el('circle',{cx:X(e),cy:y,r:6.5,fill:c?ok:css('--paper'),stroke:ok,'stroke-width':2.5}));});});
    if(eqN(A,0))h+=(S.length?'<b style="color:var(--ok)">Her x çözüm (ℝ):</b> 0 '+relH(q.rel)+' '+numS(B)+' doğru.':'<b style="color:var(--bad)">Hiçbir x çözüm değil (∅):</b> 0 '+relH(q.rel)+' '+numS(B)+' yanlış.')+' Doğrular '+(eqN(B,0)?'çakışık':'paralel')+'.';
    else h+=(A>0?'A = '+numS(A)+' &gt; 0: bölünce yön <b>korunur</b>':'A = '+numS(A)+' &lt; 0: bölünce yön <b>döner</b>')+' → <b>'+setStr(S)+'</b> (mavi doğrunun sarının '+(q.rel==='>'||q.rel==='≥'?'üstünde':'altında')+' kaldığı x\'ler)';}
  const n=Object.keys(PKS.found[PKS.i]).length;h+='<br><span style="font-size:15px">Bu ifadede '+q.sp.length+' özel m değeri var; bulduğun: '+(n?Object.keys(PKS.found[PKS.i]).map(v=>'m = '+fmtN(+v)).join(', '):'henüz yok')+' ('+n+'/'+q.sp.length+')</span>';
  if(n===q.sp.length)h+=' <b style="color:var(--ok)">✔ Hepsi bulundu!</b>';
  $('#pkOut').innerHTML=h;}
$('#pkSel').addEventListener('change',pkDraw);$('#pkM').addEventListener('input',pkDraw);$('#pkNext').onclick=()=>{$('#pkSel').value=(PKS.i+1)%PK.length;pkDraw();};

/* --- Hata avcısı --- */
const HA=__HA__;
let HS={i:0,s:0,tries:0,found:false};
function haDraw(){const box=$('#haBox');
  if(HS.i>=HA.length){box.innerHTML='<div class="readout">Puan: '+HS.s+' / '+HA.length+'</div><p>Kontrol listesi: negatife bölünce yön döner, pozitife bölünce dönmez · eksi ve katsayı parantezin her terimine dağılır · kesir çizgisi bir parantezdir · aralık küçükten büyüğe, uçlar sembole göre · 0 · x = 0 → ℝ, 0 · x = 3 → ∅.</p>';return;}
  const q=HA[HS.i];HS.found=false;HS.tries=0;
  box.innerHTML='<div class="readout">'+(HS.i+1)+' / '+HA.length+' · Puan '+HS.s+'</div><p><b>'+q.p+'</b></p><p style="font-size:15px;margin:4px 0">Hatalı adıma dokun:</p>'+q.s.map((t,j)=>'<button class="haStep" data-j="'+j+'">'+(j+1)+') '+t+'</button>').join('')+'<div id="haFb" style="margin-top:8px"></div>';
  box.querySelectorAll('.haStep').forEach(b=>b.onclick=()=>haPick(+b.dataset.j,b));}
function haPick(j,b){if(HS.found)return;const q=HA[HS.i];HS.tries++;
  if(j===q.w){HS.found=true;if(HS.tries===1)HS.s++;b.classList.add('bad');$$('#haBox .haStep').forEach(x=>x.disabled=true);
    $('#haFb').innerHTML='<div class="readout" style="display:block">'+(HS.tries===1?'✔ Buldun! ':'✔ Buldun (ilk denemede değil, puan yok). ')+'Hatalı adım: '+(j+1)+'. '+q.e+'<br>Doğrusu: <b>'+q.fix+'</b></div><div class="ctrl"><button class="btn" id="haNext">Sonraki →</button></div>';$('#haNext').onclick=()=>{HS.i++;haDraw();};}
  else{b.classList.add('ok');b.disabled=true;$('#haFb').innerHTML=j<q.w?'<span style="color:var(--ok)">Bu adım doğru.</span> Aramaya devam et.':'<span style="color:var(--ok)">Bu adım, bir önceki satırdan doğru çıkarılmış.</span> Hata daha yukarıda.';}}
$('#haReset').onclick=()=>{HS={i:0,s:0,tries:0,found:false};haDraw();};
function stopAll(){if(YD.raf){cancelAnimationFrame(YD.raf);YD.raf=null;YD.p=1;ydDraw();}}
""".replace('__TZ__',J(TZP)).replace('__HA__',J(HA))

# ---------------- Sayısal doğrulamalar ----------------
OPS={'<':lambda l,r:l<r,'≤':lambda l,r:l<=r,'>':lambda l,r:l>r,'≥':lambda l,r:l>=r,'=':lambda l,r:l==r}
FL={'<':'>','>':'<','≤':'≥','≥':'≤'}
def isol(a,b,rel,c):
    """a·x + b rel c → 'R' | 'E' | (lo, lc, hi, hc) (None = sonsuz)"""
    a,b,c=Fr(a),Fr(b),Fr(c)
    if a==0: return 'R' if OPS[rel](b,c) else 'E'
    t=(c-b)/a; r=rel if a>0 else FL[rel]
    iv={'<':(None,False,t,False),'≤':(None,False,t,True),'>':(t,False,None,False),'≥':(t,True,None,False)}[r]
    for k in range(-200,201):   # örnekleyerek çözücüyü sına
        x=Fr(k,8); inside=(iv[0] is None or x>iv[0] or (x==iv[0] and iv[1])) and (iv[2] is None or x<iv[2] or (x==iv[2] and iv[3]))
        assert OPS[rel](a*x+b,c)==inside
    return iv
def lsolve(a,b,c,d):
    """ax + b = cx + d"""
    a,b,c,d=map(Fr,(a,b,c,d))
    if a!=c: return (d-b)/(a-c)
    return 'R' if b==d else 'E'
def inset(x,ivs):
    return any((lo is None or x>lo or (x==lo and lc)) and (hi is None or x<hi or (x==hi and hc)) for (lo,lc,hi,hc) in ivs)
def ints(lo,lc,hi,hc): return [k for k in range(-100,101) if inset(Fr(k),[(lo,lc,hi,hc)])]
# 3.1-3.2
assert lsolve(2,3,0,11)==4 and lsolve(3,2,1,8)==3 and 3*3+2==11==3+8
x=5; assert Fr(x+1,2)-Fr(x-2,3)==2 and 3*(x+1)-2*(x-2)==12
assert lsolve(-2,5,3,-10)==3 and lsolve(Fr(1,2),1,0,4)==6 and Fr(7,2)+1==Fr(9,2)
# 3.3
assert lsolve(3,6,2,6)==0 and lsolve(3,6,3,6)=='R' and lsolve(3,6,3,5)=='E'
# 3.4
assert isol(2,-3,'<',7)==(None,False,5,False) and isol(-3,4,'≥',10)==(None,False,-2,True) and isol(0,-6,'≥',0)=='E'
assert isol(3,0,'≤',-6)==(None,False,-2,True)   # ikinci yol: −6 ≥ 3x ⇔ x ≤ −2
assert 4+9>=10 and not 4>=10 and isol(2,0,'<',-8)==(None,False,-4,False) and isol(1,-5,'>',-3)==(2,False,None,False)
assert isol(-2,0,'>',6)==(None,False,-3,False) and isol(2,0,'<',-6)==(None,False,-3,False)
# 3.5 çift taraflı
S1=[x for x in [Fr(k,4) for k in range(-40,41)] if -3<=2*x+1<7]; S2=[x for x in [Fr(k,4) for k in range(-40,41)] if -1<5-2*x<=9]
assert S1==S2 and min(S1)==-2 and max(S1)<3 and Fr(11,4) in S1 and 3 not in S1
assert [k for k in range(-10,11) if -3<=2*k+1<7]==[-2,-1,0,1,2]
# 3.6 sistemler
assert isol(2,-1,'>',3)==(2,False,None,False) and isol(1,4,'≤',10)==(None,False,6,True) and ints(2,False,6,True)==[3,4,5,6]
assert [k for k in range(-20,21) if k<1 and k>4]==[] and [k for k in range(-5,6) if k<=2 and k>=2]==[2]
assert not (0<-1 or 0>=3) and all(x<3 or x>-1 for x in range(-20,21))
# 3.7
for x in [Fr(k,3) for k in range(-30,31)]:
    assert 2*(x+1)>2*x and not 3*x-1<3*(x-1) and 2*x+1>=2*x+1 and not 2*x+1>2*x+1
# 3.8 parametre
for k in range(-20,21):
    m=Fr(k,2)
    r=lsolve(m-3,0,0,m*m-9); assert r==('R' if m==3 else m+3)
    r=lsolve(m,2,3,m); assert r==('E' if m==3 else (m-2)/(m-3))
    iv=isol(m-1,0,'>',2*(m-1)); assert iv==('E' if m==1 else (2,False,None,False) if m>1 else (None,False,2,False))
assert lsolve(5,2,3,5)==Fr(3,2)
a=Fr(5,3); assert 6-a==2*a+1==Fr(13,3)
# Günlük yaşam
assert lsolve(3,200,1,1000)==400 and 4*400+200==1800 and 400+1000==1400 and 1800-1400==400
assert isol(2,0,'>',800)==(400,False,None,False)
s=lambda s_:100-12*s_-2*(16-s_)
assert s(Fr(24,5))==20 and isol(-10,68,'≥',20)==(None,False,Fr(24,5),True) and s(4)==28 and s(6)==8 and 100-72-20==8 and 100-48-24==28 and Fr(24,5)*60==288 and 288==4*60+48
assert [n for n in range(0,10) if Fr(7,2)+Fr(3,2)*n<=8 and n>=2]==[2,3] and Fr(7,2)+3==Fr(13,2) and 8-Fr(13,2)==Fr(3,2)
assert [k for k in range(0,10) if Fr(2,5)*k<=Fr(3,2)]==[0,1,2,3]
assert lsolve(20,0,14,6)==1 and 20*1==20 and isol(6,0,'>',6)==(1,False,None,False) and isol(20,0,'≤',30)==(None,False,Fr(3,2),True) and 6+14*Fr(3,2)==27
# Çözümlü
assert lsolve(3,-9,2,-3)==6 and 4*(6-1)-(6+5)==9==2*6-3
assert isol(-4,3,'≤',11)==(-2,True,None,False) and 3<=11 and not 9<=5
f=lambda x:Fr(x-2,3)-Fr(2*x+1,4)
assert isol(-2,-11,'<',12)==(Fr(-23,2),False,None,False) and f(-11)==Fr(11,12) and f(-11)<1 and f(-12)==Fr(13,12) and not f(-12)<1
assert all((f(x)<1)==(x>Fr(-23,2)) for x in [Fr(k,4) for k in range(-80,40)])
assert isol(1,-1,'≥',-4)==(-3,True,None,False) and isol(-2,7,'>',1)==(None,False,3,False) and ints(-3,True,3,False)==[-3,-2,-1,0,1,2] and sum(ints(-3,True,3,False))==-3
for k in range(-12,13):
    aa=Fr(k,2); r=lsolve(aa*aa-9,0,0,aa+3)
    assert r==('E' if aa==3 else 'R' if aa==-3 else 1/(aa-3))
assert (25-9)*Fr(1,2)==8
for k in range(-12,13):
    m=Fr(k,2); iv=isol(m-2,0,'>',m-3)
    assert (iv=='R')==(m==2) and iv!='E'
assert isol(3,0,'>',2)==(Fr(2,3),False,None,False) and isol(-2,0,'>',-3)==(None,False,Fr(3,2),False)
# Mini
assert -abs(-2+2)+5==5 and all(-abs(x+2)+5<=5 for x in range(-10,10))
assert lsolve(-2,8,0,0)==4 and isol(-2,8,'>',0)==(None,False,4,False)
for x in range(-5,6): assert (x-3)**2==x*x-6*x+9 and (x+3)*(x-3)!=x*x+9
assert [x for x in range(-10,11) if (x-3)**2==x*x-9]==[3] and [x for x in range(-10,11) if (x-3)**2==x*x-6*x-9]==[]
# Test
assert lsolve(3,-2,1,8)==5 and lsolve(3,2,1,8)==3 and Fr(10,4)==Fr(5,2) and lsolve(3,-6,1,8)==7
assert isol(-2,5,'>',11)==(None,False,-3,False) and -2*(-4)+5==13
assert isol(1,3,'>',1)==(-2,False,None,False) and isol(2,0,'≤',8)==(None,False,4,True) and isol(1,-3,'>',1)==(4,False,None,False)
assert isol(1,3,'≥',1)==(-2,True,None,False) and isol(2,0,'<',8)==(None,False,4,False)
assert isol(2,20,'≥',80)==(30,True,None,False) and Fr(80,2)==40 and Fr(100,2)==50
x=7; assert Fr(x-1,3)-Fr(x-3,4)==1 and lsolve(1,-13,0,12)==25 and lsolve(1,5,0,1)==-4 and lsolve(1,2,0,12)==10
assert 4*x-4-3*x+9==12
assert lsolve(2,6,2,5)=='E' and lsolve(2,6,2,6)=='R' and lsolve(2,6,3,6)==0 and lsolve(2,6,0,0)==-3
assert isol(4,0,'<',40)==(None,False,10,False) and 10*5==50 and 40+6*5==70 and Fr(40,10)==4 and Fr(40,16)==Fr(5,2)
H=[h for h in [Fr(k,20) for k in range(-60,61)] if 6<=15-6*h<=9]; assert min(H)==1 and max(H)==Fr(3,2) and 15-6==9 and 15-6*Fr(3,2)==6
assert isol(-150,2400,'≥',600)==(None,False,12,True) and Fr(2400,150)==16 and Fr(3000,150)==20
assert lsolve(0,0,0,0)=='R' and lsolve(-4,0,0,0)==0
for k in range(-8,9):
    if k==0: continue
    a_=Fr(k,2); iv=isol(a_,-3*a_,'>',0)
    assert iv==((None,False,3,False) if a_<0 else (3,False,None,False))
assert isol(-2,5,'<',11)==(-3,False,None,False) and isol(1,-4,'≤',3)==(None,False,7,True)
assert [k for k in range(-50,51) if 5-2*k<11 and 3*k-4<=2*k+3]==list(range(-2,8)) and len(range(-2,8))==10
assert isol(2,0,'<',6)==(None,False,3,False) and len([k for k in range(-50,51) if k<-3 and k<=7])==47  # yön çevrilmezse x < −3: sınırsız
# Açık uçlu
assert isol(-3,6,'≥',-9)==(None,False,5,True) and 2*(3-5)==-4==5-9 and not 2*(3-6)>=6-9
assert lsolve(5,-4,2,5)==3 and 5*3-4==11==2*3+5 and Fr(5+4,5-2)==3
for k in range(-12,13):
    m=Fr(k,2); r=lsolve(m,-4,2,m)
    assert r==('E' if m==2 else (m+4)/(m-2))
# Hata avcısı
assert isol(-2,5,'>',9)==(None,False,-2,False) and lsolve(3,-12,2,1)==13 and 3*(5-4)!=2*5+1
x=3; assert Fr(x+1,2)-Fr(x-3,4)==2 and Fr(9+1,2)-Fr(9-3,4)!=2
assert isol(-3,0,'≤',12)==(-4,True,None,False) and isol(2,3,'<',-5)==(None,False,-4,False)
S=[x for x in [Fr(k,4) for k in range(-40,41)] if -1<=3-2*x<7]; assert min(S)>-2 and max(S)==2 and Fr(-7,4) in S and -2 not in S
assert isol(2,-1,'>',1)==(1,False,None,False) and isol(1,2,'≤',6)==(None,False,4,True) and not 2*1-1>1
assert lsolve(4,6,4,6)=='R' and 4*5+6==26==2*(2*5+3) and lsolve(2,2,2,5)=='E'
# Simülasyon başlangıçları: sistem 2x − 1 > 3 ve x + 4 ≤ 10 → (2, 6]
assert isol(2,-1,'>',3)==(2,False,None,False) and isol(1,4,'≤',10)==(None,False,6,True)
# Görev örnek çözümleri
assert isol(1,2,'≥',0)==(-2,True,None,False) and isol(2,0,'<',6)==(None,False,3,False)
assert ints(1,False,5,True)==[2,3,4,5] and isol(-2,0,'≥',-4)==(None,False,2,True)

# ---------------- Yapı denetimleri ----------------
mc=[q for q in QUIZ_L if not q.get("open")]
assert len(QUIZ_L)==14 and len(mc)==12 and sum(1 for q in QUIZ_L if q.get("open"))==2
assert sum(1 for q in QUIZ_L if q.get("tag")=="bağlam")>=3
assert all(q["a"]==0 and len(q["o"])==4 and len(set(q["o"]))==4 for q in mc+MINI_L) and len(MINI_L)==3
plain=lambda s:_html.unescape(re.sub(r'<[^>]+>','',s))
longest=sum(1 for q in mc if all(len(plain(q["o"][0]))>len(plain(o)) for o in q["o"][1:]))
assert longest<=4, longest
print('Doğru seçeneğin en uzun olduğu soru sayısı:',longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get("tag")=="bağlam"))
for bad in ['Ali Han','{{']: assert bad not in SEC+MINI+QUIZ+SIM
# H9 (mutlak değerli denklem/eşitsizlik) teste girmez
assert all('|' not in json.dumps(q,ensure_ascii=False) for q in QUIZ_L)
assert SEC.count('class="sim"')==5 and SEC.count('Bu simülasyon neyi gösteriyor?')==5 and SEC.count('class="hint"')==5
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==4 and t4.count('<b>Sonuç:</b>')==4
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and '9. hafta' in t8
# HTML metninde çıplak "<" kalmasın (etiket dışı)
for blk in [SEC]+[q["s"] for q in QUIZ_L]+[o for q in mc for o in q["o"]]+[q["e"] for q in QUIZ_L]+[h["p"] for h in HA]+[s_ for h in HA for s_ in h["s"]]:
    assert not re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]

OUT='mat-h08.html'
build({'TITLE':'Matematik 9 · Hafta 8 · Doğrusal Denklem ve Eşitsizlikler','CRUMB':'Matematik · Ünite 2 Nicelikler ve Değişimler · Hafta 8','SUBTITLE':'Terazi ilkesi, çözüm sayısı, eşitsizlikte yön değişimi, aralık gösterimi ve sistemler','PALETTE':PALETTES['mat'],'FOOT':'Fen Lisesi 9 · Matematik · Ünite 2 · Hafta 8','KEY':'ah9-mat-h08','PACKAGE':'Matematik 9 · Ünite 2 · Hafta 8 · Doğrusal denklem ve eşitsizlikler','PAKET':'mat-h08','HAFTA':'8','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'tzInit();ydDraw();sgDraw();pkLoad();haDraw();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
