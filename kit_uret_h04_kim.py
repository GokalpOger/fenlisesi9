import json
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# --- Köşegen (Aufbau) şeması: Python ile üretilen statik SVG ---
def kosegen_svg():
    import math
    X=lambda l:46+l*66
    Y=lambda n:26+(n-1)*36
    cells=[(n,l) for n in range(1,8) for l in range(0,4) if l<n and not (n>=6 and l>=3) and not (n==7 and l>=2)]
    out=['<svg viewBox="0 0 420 270" role="img" aria-label="Aufbau köşegen şeması" style="max-width:420px">']
    out.append('<defs><marker id="kgA" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--gold)"/></marker></defs>')
    for s_ in range(1,9):
        grp=sorted([c for c in cells if c[0]+c[1]==s_],key=lambda c:c[0])
        if not grp: continue
        (n0,l0),(n1,l1)=grp[0],grp[-1]
        dx,dy=-66,36
        k=math.hypot(dx,dy);ux,uy=dx/k,dy/k
        x0,y0=X(l0)-ux*26,Y(n0)-uy*26; x1,y1=X(l1)+ux*24,Y(n1)+uy*24
        out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="var(--gold)" stroke-width="2" marker-end="url(#kgA)" opacity=".9"/>')
    for n,l in cells:
        out.append(f'<rect x="{X(l)-15}" y="{Y(n)-11}" width="30" height="22" rx="5" fill="var(--paper)" stroke="var(--line)"/><text x="{X(l)}" y="{Y(n)+5}" text-anchor="middle" font-size="15" font-weight="600" fill="var(--ink)">{n}{"spdf"[l]}</text>')
    for i,t in enumerate(['Okları yukarıdan aşağıya,','her oku sağ üstten sol','alta doğru izle:','1s 2s 2p 3s 3p 4s','3d 4p 5s 4d 5p 6s','4f 5d 6p 7s …']):
        out.append(f'<text x="268" y="{150+i*17}" font-size="12" fill="var(--ink2)">{t}</text>')
    out.append('</svg>')
    return ''.join(out)
# Madelung sırasını kontrol et (şemadaki metinle aynı olmalı)
_subs=sorted([(n,l) for n in range(1,8) for l in range(0,4) if l<n],key=lambda t:(t[0]+t[1],t[0]))
assert ' '.join(str(n)+'spdf'[l] for n,l in _subs[:16])=='1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s'

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Elektronlar hangi sırayla yerleşir?</h1>
  <p class="lead">Ortaokulda katmanları 2-8-8 diye doldurduk: sodyum 2-8-1, klor 2-8-7. Peki potasyumun 19. elektronu, 3. katman 18 elektron alabildiği hâlde neden 4. katmana gidiyor? Neden demir bazen 2, bazen 3 elektron veriyor ve paslandığında neden hep Fe³⁺ oluyor? Geçen hafta Bohr'un "enerji seviyeleri" ile modern modelin "orbital"ini tanıdık. Bu hafta iki fikri birleştirip atomun elektron adresini satır satır yazacağız: katman, alt kabuk, orbital.</p>
  <div class="card">
    <p><b>Üç adım:</b> Önce adres sistemi: her katmanda kaç alt kabuk, her alt kabukta kaç orbital, her orbitalde kaç elektron var; s, p, d orbitallerinin şekli. Sonra yerleşim kuralları: Aufbau (düşük enerjiden başla), Pauli (bir orbitalde en çok iki zıt spinli elektron), Hund (eş enerjili orbitallere önce tek tek). Son olarak bu kurallarla 1-36 arası bütün elementlerin dizilimi, küresel simetri, değerlik elektronu ve iyonların dizilimi. Bu dizilimler gelecek haftalarda periyodik tablonun "harita anahtarı" olacak.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Kocaeli'deki bir fabrikanın açık stok sahasında bekleyen çelik saclar birkaç yağmurdan sonra turuncu-kahverengi bir tabakayla kaplanır. Bu pasın içindeki demir neredeyse hep Fe³⁺ iyonudur. 26 elektronlu demir atomu neden tam üç elektron verdiğinde "durulur"? Cevap, elektronların 4s ve 3d alt kabuklarına nasıl yerleştiğinde: 3. sekmenin sonunda ve günlük yaşam örneklerinde.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 1 · Etkileşim → Atomdan Periyodik Tabloya)</div>Enerji düzeyi (katman), alt kabuk ve orbital kavramlarını ilişkilendirmek · s, p, d ve f alt kabuklarındaki orbital sayısını ve elektron kapasitesini belirlemek; s, p ve d orbitallerinin şekillerini tanımak · Aufbau ilkesi, Pauli ilkesi ve Hund kuralını kullanarak atom numarası 1-36 olan elementlerin elektron dizilimini yazmak ve orbital (kutu) diyagramını çizmek · küresel simetri özelliği gösteren dizilimleri ayırt etmek · değerlik elektronu sayısını dizilimden bulmak · anyon ve katyonların elektron dizilimini yazmak · fen lisesi derinliği: krom ve bakır istisnalarını, geçiş metali iyonlarında elektronların önce 4s'den ayrılmasını gerekçelendirmek.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: seviyeler ve orbital</b><p>Bohr: elektron yalnız belirli enerji seviyelerinde (n = 1, 2, 3, …) bulunur. Modern model: kesin yörünge yoktur; elektronun yaklaşık %90 olasılıkla bulunduğu bölgeye <b>orbital</b> denir. Bu hafta her seviyenin içinde farklı biçimli orbitaller olduğunu göreceğiz.</p></div>
    <div class="card"><b>Geçen haftadan: iyon ve izoelektronik</b><p>Yük = proton − elektron. Na⁺, Mg²⁺, F⁻, O²⁻ ve Ne'nin her birinde 10 elektron var (izoelektronik). Bu hafta "10 elektron" yerine "1s² 2s² 2p⁶" yazacağız: aynı elektron sayısı, aynı dizilim.</p></div>
    <div class="card"><b>Ortaokuldan: katman modeli</b><p>Katmanlara 2, 8, 8 elektron yerleştirdik: Ca 2-8-8-2. Bu model 20. elemente kadar iş görür, sonra bozulur: skandiyumun (Z = 21) yeni elektronu 4. katmana değil 3. katmana girer. Nedenini alt kabuklar açıklayacak.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Matematik H1 üslü ifadeler: n. katmanın kapasitesi 2n²; işlem önceliğinde önce üs, sonra çarpma: n = 3 için 2 · 3² = 18, (2 · 3)² = 36 değil. Fizik H3: spin bir yön bilgisidir; kutu diyagramındaki ↑ ve ↓ okları iki zıt "spin yönünü" gösterir.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Adres sistemi: katman → alt kabuk → orbital</h3>
  <p>Bir elektronun "adresi" üç basamaklıdır. <b>Katman</b> (enerji düzeyi, baş kuantum sayısı) n = 1, 2, 3, 4, … ile gösterilir; Bohr'un seviyeleridir. Her katman <b>alt kabuklara</b> ayrılır: n. katmanda tam n tane alt kabuk vardır ve harflerle adlandırılır: s, p, d, f. Her alt kabuk da belirli sayıda <b>orbitalden</b> oluşur; bir orbitale en çok iki elektron girer.</p>
  <table>
    <tr><th>Alt kabuk</th><th>Orbital sayısı</th><th>En çok elektron</th><th>İlk görüldüğü katman</th></tr>
    <tr><td><b>s</b></td><td>1</td><td>2</td><td>n = 1 (1s)</td></tr>
    <tr><td><b>p</b></td><td>3</td><td>6</td><td>n = 2 (2p)</td></tr>
    <tr><td><b>d</b></td><td>5</td><td>10</td><td>n = 3 (3d)</td></tr>
    <tr><td><b>f</b></td><td>7</td><td>14</td><td>n = 4 (4f)</td></tr>
  </table>
  <table>
    <tr><th>Katman (n)</th><th>Alt kabuklar</th><th>Orbital sayısı (n²)</th><th>Kapasite (2n²)</th></tr>
    <tr><td>1 (K)</td><td>1s</td><td>1</td><td>2</td></tr>
    <tr><td>2 (L)</td><td>2s 2p</td><td>1 + 3 = 4</td><td>8</td></tr>
    <tr><td>3 (M)</td><td>3s 3p 3d</td><td>1 + 3 + 5 = 9</td><td>18</td></tr>
    <tr><td>4 (N)</td><td>4s 4p 4d 4f</td><td>1 + 3 + 5 + 7 = 16</td><td>32</td></tr>
  </table>
  <div class="formula"><div class="m">n. katman: n alt kabuk · n² orbital · en çok 2n² elektron</div><div class="why">Orbital sayıları tek sayılardır (1, 3, 5, 7) ve toplamları tam kare verir: 1 + 3 + 5 = 9 = 3². Her orbital 2 elektron alır, kapasite 2n² olur.</div></div>
  <div class="box warn"><div class="t">Tuzak: "3. katman 8 elektron alır"</div>3. katmanın kapasitesi 18'dir (3s² 3p⁶ 3d¹⁰). Ortaokuldaki "2-8-8" kuralı, 3d alt kabuğunun 4s'den <em>sonra</em> dolmasından doğan bir görüntüdür: argonda (Z = 18) 3. katmanda 8 elektron vardır, ama 3d boştur. Potasyum ve kalsiyumun yeni elektronları 4s'ye gider; skandiyumdan (Z = 21) itibaren 3d dolmaya başlar ve 3. katman 18'e kadar çıkar.</div>

  <h3>3.2 Orbital kavramı ve orbitallerin şekilleri</h3>
  <p>Orbital, bir elektronun belirli bir enerjide bulunma olasılığının yüksek olduğu uzay bölgesidir; Bohr'un çemberi gibi bir <em>yol</em> değildir. Her orbitalin bir enerjisi, bir büyüklüğü ve bir şekli vardır. Şekil alt kabuk türüne, büyüklük katman numarasına bağlıdır: 3s, 2s'den, 2s de 1s'den büyüktür.</p>
  <ul>
    <li><b>s orbitali:</b> küre. Çekirdekten her yönde aynı uzaklıkta aynı olasılık; yönü yoktur. Her katmanda bir tane.</li>
    <li><b>p orbitalleri:</b> çekirdekte birleşen iki loblu "halter". Üç tanedir ve birbirine diktir: p<sub>x</sub>, p<sub>y</sub>, p<sub>z</sub>. Çekirdeğin bulunduğu noktada elektron bulunma olasılığı sıfırdır (düğüm noktası).</li>
    <li><b>d orbitalleri:</b> beş tane; dördü dört loblu "yonca", beşincisi (d<sub>z²</sub>) iki lob ve ortasında bir halkadan oluşur.</li>
    <li><b>f orbitalleri:</b> yedi tane; daha karmaşık çok loblu şekiller. 9. sınıfta yalnızca sayısını ve kapasitesini (7 orbital, 14 elektron) bilmek yeterlidir.</li>
  </ul>
  <div class="sim">
    <h3>Orbital şekilleri</h3>
    <div class="hint">Bir orbital seç, kaydırıcıyla eksen takımını döndür. Lobların renkleri dalga fonksiyonunun işaretini (fazını) gösterir; elektrik yükü değildir. 1s, 2s ve 3s'yi karşılaştır: şekil aynı, büyüklük farklı. "3 p birlikte" ile üç p orbitalinin nasıl birbirine dik durduğunu gör.</div>
    <div class="ctrl" id="osBtns"></div>
    <div class="ctrl"><label>Döndür <input type="range" id="osRot" min="0" max="360" value="35"><output id="osRo">35°</output></label></div>
    <div class="svgwrap"><svg id="osSvg" viewBox="0 0 640 330" role="img" aria-label="Orbital şekli"></svg></div>
    <div class="readout" id="osOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Alt kabuk türü şekli belirler (s küre, p halter, d yonca), katman numarası büyüklüğü belirler. Bir p alt kabuğundaki üç orbital aynı enerjilidir (eş enerjili); yalnızca uzaydaki yönleri farklıdır. Bu "eş enerjililik", birazdan göreceğimiz Hund kuralının neden gerektiğini açıklar: elektron aynı enerjideki üç kapıdan hangisine gireceğine karar vermek zorundadır.</div>

  <h3>3.3 Yerleşim kuralları: Aufbau, Pauli, Hund</h3>
  <div class="box def"><div class="t">1) Aufbau ilkesi (yapılanma)</div>Temel hâldeki atomda elektronlar orbitallere <b>en düşük enerjiliden başlayarak</b> yerleşir. Alt kabukların enerji sırası "n + l kuralı" ile bulunur: l değeri s için 0, p için 1, d için 2, f için 3'tür. n + l toplamı küçük olan önce dolar; eşitse n'si küçük olan önce dolar. Örnek: 4s için 4 + 0 = 4, 3d için 3 + 2 = 5 → <b>4s, 3d'den önce dolar.</b> 3d (3 + 2 = 5) ile 4p (4 + 1 = 5) eşit → n'si küçük olan 3d önce.</div>
  <div class="grid2">
    <div class="card"><b>Köşegen şema</b><div class="svgwrap">'''+kosegen_svg()+r'''</div></div>
    <div class="card"><b>Doldurma sırası (Z ≤ 36 için yeterli kısmı)</b><p style="font-size:20px">1s → 2s → 2p → 3s → 3p → <b>4s → 3d</b> → 4p</p><p>Kapasiteler: 2, 2, 6, 2, 6, 2, 10, 6 → toplam 36 (kripton). Sıranın kritik noktası 4s ile 3d'dir: K ve Ca'da 4s dolar, Sc'den Zn'ye 3d dolar, Ga'dan Kr'ye 4p dolar.</p></div>
  </div>
  <div class="box def"><div class="t">2) Pauli ilkesi (dışarlama)</div>Bir orbitalde <b>en çok iki elektron</b> bulunabilir ve bu iki elektronun spinleri <b>zıt</b> olmalıdır. Kutu diyagramında bir kutu bir orbitaldir; içine ↑↓ yazılır. ↑↑ yazmak Pauli ilkesine aykırıdır; bir kutuya üç ok koymak zaten imkânsızdır. (Spin, elektronun kendine özgü bir özelliğidir; "dönme" benzetmesiyle anlatılır ama gerçek bir dönme değildir.)</div>
  <div class="box def"><div class="t">3) Hund kuralı</div>Eş enerjili orbitallere (örneğin üç 2p orbitali) elektronlar önce <b>birer birer ve aynı spin yönünde</b> yerleşir; tüm orbitaller birer elektron aldıktan sonra eşleşme başlar. Neden? Aynı orbitaldeki iki elektron birbirini daha çok iter; ayrı orbitallere dağılmak toplam enerjiyi düşürür: aynı otobüste yabancıların önce boş çift koltuklara tek tek oturması gibi.</div>
  <table>
    <tr><th>Azot (7 e) için 2p³</th><th>Kutu diyagramı</th><th>Değerlendirme</th></tr>
    <tr><td>Doğru</td><td style="font-size:20px;white-space:nowrap">[↑] [↑] [↑]</td><td>Üç orbitale birer elektron, aynı spin: Hund'a uygun.</td></tr>
    <tr><td>Hund ihlali</td><td style="font-size:20px;white-space:nowrap">[↑↓] [↑] [&nbsp;&nbsp;]</td><td>Boş orbital varken eşleşme yapılmış.</td></tr>
    <tr><td>Hund ihlali</td><td style="font-size:20px;white-space:nowrap">[↑] [↓] [↑]</td><td>Tek elektronların spinleri paralel değil.</td></tr>
    <tr><td>Pauli ihlali</td><td style="font-size:20px;white-space:nowrap">[↑↑] [↑] [&nbsp;&nbsp;]</td><td>Aynı orbitalde aynı spinli iki elektron.</td></tr>
  </table>

  <h3>3.4 1-36 arası elektron dizilimi</h3>
  <p>Dizilim, doldurma sırasıyla yazılır; her alt kabuğun sağ üstüne içindeki elektron sayısı konur: ₁₁Na: 1s² 2s² 2p⁶ 3s¹. Üst sayıların toplamı elektron sayısına eşit olmalıdır (2 + 2 + 6 + 1 = 11). Her dizilimden sonra bu kontrolü yap.</p>
  <p><b>Soy gaz kısaltması:</b> İç kısım bir soy gazın dizilimiyle aynıysa köşeli parantezle kısaltılır: [He] = 1s², [Ne] = 1s² 2s² 2p⁶, [Ar] = 1s² 2s² 2p⁶ 3s² 3p⁶. Böylece ₁₁Na: [Ne] 3s¹, ₂₀Ca: [Ar] 4s², ₂₆Fe: [Ar] 4s² 3d⁶ yazılır. Kısaltmanın dışında kalan kısım, kimyasal davranışı belirleyen kısımdır.</p>
  <table>
    <tr><th>Element</th><th>Dizilim</th><th>Kısa yazım</th><th>Katman dağılımı</th></tr>
    <tr><td>₆C</td><td>1s² 2s² 2p²</td><td>[He] 2s² 2p²</td><td>2 · 4</td></tr>
    <tr><td>₁₅P</td><td>1s² 2s² 2p⁶ 3s² 3p³</td><td>[Ne] 3s² 3p³</td><td>2 · 8 · 5</td></tr>
    <tr><td>₁₉K</td><td>1s² 2s² 2p⁶ 3s² 3p⁶ 4s¹</td><td>[Ar] 4s¹</td><td>2 · 8 · 8 · 1</td></tr>
    <tr><td>₂₆Fe</td><td>1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d⁶</td><td>[Ar] 4s² 3d⁶</td><td>2 · 8 · 14 · 2</td></tr>
    <tr><td>₃₅Br</td><td>1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d¹⁰ 4p⁵</td><td>[Ar] 4s² 3d¹⁰ 4p⁵</td><td>2 · 8 · 18 · 7</td></tr>
  </table>
  <p style="font-size:15px;color:var(--ink2)">Not: Bazı kaynaklar dizilimi katman sırasıyla yazar ([Ar] 3d⁶ 4s²). İki yazım aynı dizilimi anlatır; bu pakette doldurma sırası kullanılır.</p>
  <div class="sim">
    <h3>Dizilim oluşturucu</h3>
    <div class="hint">Atom numarasını (Z) 1'den 36'ya kadar kaydır: elektronlar enerji merdivenindeki kutulara Aufbau, Pauli ve Hund kurallarıyla otomatik yerleşsin. Altın çerçeveli alt kabuk, en son elektron alan alt kabuktur. Yük kaydırıcısıyla iyon oluştur: katyonda elektronların hangi alt kabuktan ayrıldığına dikkat et (özellikle Fe, Cu, Zn).</div>
    <div class="ctrl">
      <button class="alt" id="dzPrev" aria-label="Bir önceki element">◀</button>
      <label>Z <input type="range" id="dzZ" min="1" max="36" value="8"><output id="dzZo">8</output></label>
      <button class="alt" id="dzNext" aria-label="Bir sonraki element">▶</button>
      <label>Yük <input type="range" id="dzQ" min="-3" max="3" value="0"><output id="dzQo">0</output></label>
    </div>
    <div class="svgwrap"><svg id="dzSvg" viewBox="0 0 560 330" role="img" aria-label="Orbital kutu diyagramı"></svg></div>
    <div class="readout" id="dzOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Elektronlar enerji merdiveninde aşağıdan yukarıya dolar; 4s basamağı 3d'den aşağıdadır, bu yüzden K ve Ca'da 3d boş kalır. p ve d alt kabuklarında önce her kutuya bir ↑ girer, sonra ↓'ler eşleşir (Hund). Kaydırıcıyı Z = 23 → 24 → 25 ve Z = 28 → 29 → 30 arasında gezdir: krom ve bakırda 4s'den bir elektronun 3d'ye "kaydığını" göreceksin. Yük kaydırıcısıyla Fe²⁺ ve Fe³⁺ yap: elektronlar 3d'den değil, önce 4s'den ayrılır.</div>

  <h3>3.5 Küresel simetri ve krom-bakır istisnaları</h3>
  <p>Bir alt kabuk <b>tam dolu</b> (s², p⁶, d¹⁰) ya da <b>yarı dolu</b> (s¹, p³, d⁵) ise elektron yoğunluğu uzayda her yöne eşit dağılır; buna <b>küresel simetri</b> denir. Örneğin p³'te üç p orbitalinin her birinde birer elektron vardır, hiçbir yön "ayrıcalıklı" değildir. Dizilimi küresel simetrik biten (son alt kabuğu s¹, s², p³, p⁶, d⁵ ya da d¹⁰ olan) atomlar, komşularına göre daha kararlıdır.</p>
  <table>
    <tr><th>Küresel simetrik</th><th>Küresel simetrik değil</th></tr>
    <tr><td>₁H 1s¹ · ₂He 1s² · ₇N …2p³ · ₁₀Ne …2p⁶ · ₁₂Mg …3s² · ₁₅P …3p³ · ₂₅Mn …3d⁵ · ₃₀Zn …3d¹⁰</td><td>₆C …2p² · ₈O …2p⁴ · ₉F …2p⁵ · ₁₆S …3p⁴ · ₂₆Fe …3d⁶ · ₂₁Sc …3d¹</td></tr>
  </table>
  <div class="box warn"><div class="t">Fen lisesi derinliği: Cr ve Cu istisnaları</div>Aufbau'ya göre krom (Z = 24) [Ar] 4s² 3d⁴ ve bakır (Z = 29) [Ar] 4s² 3d⁹ olmalıydı. Deneyler (spektroskopi, manyetik ölçümler) gerçek dizilimlerin farklı olduğunu gösterir:<br><b>₂₄Cr: [Ar] 4s¹ 3d⁵</b> &nbsp;·&nbsp; <b>₂₉Cu: [Ar] 4s¹ 3d¹⁰</b><br>4s ile 3d'nin enerjileri bu bölgede birbirine çok yakındır; bir elektronun 4s'den 3d'ye geçmesi iki alt kabuğu da yarı dolu ya da tam dolu yapar (küresel simetri) ve toplam enerjiyi düşürür. Kromun 6 eşleşmemiş elektronu vardır (4s¹ + 3d⁵): 1-36 arasındaki en yüksek sayı. Bu iki istisna kural değil, <em>deney sonucudur</em>: model, gözleme uyduğu kadar doğrudur.</div>

  <h3>3.6 Değerlik elektronu</h3>
  <p>Kimyasal tepkimelerde alınıp verilen ya da paylaşılan elektronlar, çekirdekten en uzaktaki, en dış katmandaki elektronlardır. Baş grup elementlerinde (s ve p alt kabuğu dolan elementler) <b>değerlik elektronu sayısı = en yüksek katman numarasındaki (en büyük n) elektronların sayısı</b>dır.</p>
  <table>
    <tr><th>Element</th><th>En dış katman</th><th>Değerlik e⁻</th><th>Tipik davranış</th></tr>
    <tr><td>₁₁Na [Ne] 3s¹</td><td>n = 3: 3s¹</td><td>1</td><td>1 e⁻ verir → Na⁺ ([Ne])</td></tr>
    <tr><td>₁₂Mg [Ne] 3s²</td><td>n = 3: 3s²</td><td>2</td><td>2 e⁻ verir → Mg²⁺</td></tr>
    <tr><td>₁₅P [Ne] 3s² 3p³</td><td>n = 3: 3s² 3p³</td><td>5</td><td>3 e⁻ alabilir ya da paylaşır</td></tr>
    <tr><td>₁₇Cl [Ne] 3s² 3p⁵</td><td>n = 3: 3s² 3p⁵</td><td>7</td><td>1 e⁻ alır → Cl⁻ ([Ar])</td></tr>
    <tr><td>₃₅Br [Ar] 4s² 3d¹⁰ 4p⁵</td><td>n = 4: 4s² 4p⁵</td><td>7</td><td>1 e⁻ alır → Br⁻ (3d¹⁰ sayılmaz!)</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: değerlik ≠ toplam elektron ≠ son alt kabuk</div>Kükürtte (₁₆S: [Ne] 3s² 3p⁴) değerlik elektronu 16 değil, 4 de değil (yalnız 3p⁴), <b>6</b>'dır (3s² + 3p⁴). Bromda dolu 3d¹⁰ iç katmandadır; değerliğe girmez. Geçiş metallerinde (Sc-Zn) ise 4s ve 3d elektronlarının ikisi de tepkimelere katılabilir; bu elementlerin değerliğini gelecek hafta grup numarasıyla birlikte ele alacağız.</div>

  <h3>3.7 İyonların elektron dizilimi</h3>
  <p><b>Anyon:</b> Alınan elektronlar Aufbau sırasıyla, kaldığı yerden eklenir. ₈O: 1s² 2s² 2p⁴ → O²⁻: 1s² 2s² 2p⁶ (= [Ne]). ₁₇Cl → Cl⁻: [Ne] 3s² 3p⁶ (= [Ar]).</p>
  <p><b>Katyon:</b> Elektronlar <b>en yüksek katmandan (en büyük n)</b> ayrılır; aynı katmanda önce p, sonra s. Baş grup için bu "son giren ilk çıkar" gibi görünür: Na⁺ = [Ne], Al³⁺ = [Ne]. Ama geçiş metallerinde öyle değildir.</p>
  <div class="formula"><div class="m">₂₆Fe [Ar] 4s² 3d⁶ → Fe²⁺ [Ar] 3d⁶ → Fe³⁺ [Ar] 3d⁵</div><div class="why">4s önce dolar ama önce boşalır. 3d dolmaya başladıktan sonra 4s elektronları çekirdekten daha uzakta, en dış katmandadır; ilk onlar ayrılır.</div></div>
  <div class="box def"><div class="t">Neden "önce dolar, önce boşalır"?</div>Aufbau sırası, boş bir atoma elektron eklerken hangi alt kabuğun daha düşük enerjili olduğunu söyler. 3d elektronları eklendikçe alt kabukların enerjileri değişir: geçiş metali atomlarında ve iyonlarında 3d, 4s'nin altına iner. Ayrıca 4s orbitali çekirdekten ortalama olarak daha uzaktadır (n = 4). Bu yüzden iyonlaşmada ilk ayrılan elektronlar 4s elektronlarıdır. Örnekler: Zn²⁺ [Ar] 3d¹⁰, Mn²⁺ [Ar] 3d⁵, Cu⁺ [Ar] 3d¹⁰, Cu²⁺ [Ar] 3d⁹.</div>
  <div class="box warn"><div class="t">Tuzak: Fe²⁺ = [Ar] 4s² 3d⁴ yazmak</div>Bu, "son giren ilk çıkar" mantığıdır ve yanlıştır. Doğrusu [Ar] 3d⁶. Kontrol: Fe²⁺'nın 24 elektronu var; [Ar] 3d⁶ = 18 + 6 = 24 ✓. Elektron sayısı iki yazımda da tutar; bu yüzden yalnız sayıya bakmak yetmez, <em>hangi alt kabuktan</em> sorusu sorulmalıdır.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Kocaeli'nin çeliği: pas neden Fe³⁺, galvaniz neden Zn²⁺?</h3>
    <p><b>Durum:</b> Kocaeli'deki otomotiv ve metal sanayisinde çelik saclar açıkta kalınca paslanır; araç gövdeleri ise çinkoyla kaplanarak (galvaniz) korunur. Pasın büyük kısmı Fe³⁺ içeren demir(III) oksittir.</p>
    <p><b>Kavramla bağ:</b> ₂₆Fe: [Ar] 4s² 3d⁶. Demir paslanırken önce 4s'deki iki elektronu verir: Fe²⁺ [Ar] 3d⁶. Nemli havada Fe²⁺ bir elektron daha vererek Fe³⁺ [Ar] 3d⁵ olur: 3d yarı dolu, küresel simetrik bir dizilim.</p>
    <p><b>Analiz:</b> Eşleşmemiş elektronlar: Fe 4, Fe²⁺ 4, Fe³⁺ 5 (beş d orbitaline birer elektron). Çinko ise ₃₀Zn: [Ar] 4s² 3d¹⁰; yalnız 4s elektronlarını vererek Zn²⁺ [Ar] 3d¹⁰ olur. Tam dolu 3d¹⁰'dan elektron koparmak çok zordur; çinkonun tek iyonu Zn²⁺'dır. Çinko demirden daha kolay elektron verdiği için önce kendisi tepkimeye girer ve alttaki demiri korur.</p>
    <p><b>Sonuç:</b> Bir metalin hangi iyonları oluşturduğu tesadüf değildir; dizilimdeki tam dolu ve yarı dolu alt kabuklar, iyonun nerede "durulacağını" belirler. Fabrikanın pas ve korozyon önlemleri bu dizilimlere dayanır.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfakta tuz: NaCl neden 1:1, MgCl₂ neden 1:2?</h3>
    <p><b>Durum:</b> Sofra tuzu sodyum klorürdür (NaCl). Deniz tuzunda ise az miktarda magnezyum klorür (MgCl₂) bulunur; tuza hafif acı tadı veren odur. Biri 1:1, öbürü 1:2 oranında birleşir.</p>
    <p><b>Kavramla bağ:</b> ₁₁Na: [Ne] 3s¹ → değerlik 1; tek elektronunu verince [Ne] dizilimine ulaşır (Na⁺). ₁₂Mg: [Ne] 3s² → değerlik 2; iki elektron verir (Mg²⁺, yine [Ne]). ₁₇Cl: [Ne] 3s² 3p⁵ → değerlik 7; bir elektron alınca 3p⁶ tamamlanır (Cl⁻, [Ar]).</p>
    <p><b>Hesap:</b> Bir Na bir elektron verir, bir Cl bir elektron alır → 1 : 1 → NaCl. Bir Mg iki elektron verir; her Cl yalnız bir elektron alabilir → iki Cl gerekir → MgCl₂. Yük denetimi: (+2) + 2 · (−1) = 0 ✓.</p>
    <p><b>Sonuç:</b> Mutfaktaki formüller değerlik elektronlarının hesabıdır. Bu hesabın tamamını Ünite 2'de iyonik bağ konusunda yapacağız; temeli bu haftanın dizilimleridir.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Telefonun hoparlöründeki mıknatıs: Hund kuralının sesi</h3>
    <p><b>Durum:</b> Telefonun hoparlöründe ve titreşim motorunda pirinç tanesi büyüklüğünde ama çok güçlü neodim mıknatıslar vardır (neodim, demir ve bor alaşımı).</p>
    <p><b>Kavramla bağ:</b> Bir atomun mıknatıslığa katkısı <b>eşleşmemiş elektronlarından</b> gelir; eşleşmiş ↑↓ çiftlerinin etkileri birbirini yok eder. Hund kuralı eş enerjili orbitallerde elektronları önce tek tek, aynı spinle yerleştirdiği için eşleşmemiş elektron sayısını en büyük yapar.</p>
    <p><b>Analiz:</b> Demirin 3d⁶ alt kabuğu: [↑↓][↑][↑][↑][↑] → 4 eşleşmemiş elektron. Hund kuralı olmasaydı elektronlar önce eşleşirdi: [↑↓][↑↓][↑↓][ ][ ] → 0 eşleşmemiş, yani demir mıknatıslanamazdı. Neodimin (Z = 60, bu haftanın 1-36 aralığının dışında) 4f alt kabuğunda 4 elektron vardır; f alt kabuğunun 7 orbitali olduğu için bu dört elektron da eşleşmemiştir. Not: eşleşmemiş elektron mıknatıslığın ön koşuludur ama tek başına yetmez; kalıcı mıknatıs için bu elektronların spinlerinin kristal içinde aynı yöne kilitlenmesi gerekir.</p>
    <p><b>Sonuç:</b> Kutu diyagramındaki küçük oklar soyut değil: telefonun sesi, d ve f orbitallerinde Hund kuralına göre dizilmiş eşleşmemiş elektronlardan doğan mıknatıslıkla üretilir.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Bisiklet gidonu ve çatal-bıçak: krom istisnasının parlaklığı</h3>
    <p><b>Durum:</b> Bisiklet gidonları, jantlar ve mutfak muslukları parlak krom kaplamayla korunur. Paslanmaz çelik çatal-bıçakta da kütlece en az %10,5 krom bulunur.</p>
    <p><b>Kavramla bağ:</b> ₂₄Cr Aufbau'ya göre [Ar] 4s² 3d⁴ olmalıydı; gerçek dizilim [Ar] 4s¹ 3d⁵'tir. İki alt kabuk da yarı dolu (küresel simetri), 6 eşleşmemiş elektron. Krom havada kolayca Cr³⁺ ([Ar] 3d³) içeren çok ince ve sıkı bir oksit tabakası (Cr₂O₃) oluşturur.</p>
    <p><b>Analiz:</b> Cr → Cr³⁺: önce 4s¹'deki elektron, sonra 3d⁵'ten iki elektron ayrılır → 3d³ (3 eşleşmemiş). Oluşan oksit tabakası saydam ve yüzeye sıkı tutunur; altındaki metale oksijen ve nemin ulaşmasını engeller. Yüzey çizilse bile krom yeniden oksitlenir ve "yara" kapanır. Demirin pası ise gevşek ve gözeneklidir; dökülür ve alttaki demiri açıkta bırakır.</p>
    <p><b>Sonuç:</b> Krom istisnası yalnızca bir sınav ayrıntısı değil; kromun kimyasının, dolayısıyla paslanmaz çeliğin, bu farklı dizilimle başladığını hatırlatır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Aufbau doldurma oyunu</h3>
    <div class="hint">Hedef tanecik için kutulara dokunarak elektron yerleştir. Bir kutuya her dokunuş sırayla ↑, ↑↓, ↓ ve boş yapar. Satır başındaki alt kabuk adına (1s, 2p, …) dokunursan o alt kabuğun bütün kutuları ↑↓ ile dolar, bir daha dokunursan boşalır. "Soy gaz kısaltmasını yerleştir" düğmesi [He], [Ne] ya da [Ar] kısmını hazır kurar; böylece yalnız son elektronları yerleştirirsin. Kutular enerji sırasıyla aşağıdan yukarıya dizilidir. "Kontrol et" dediğinde oyun hatanı adıyla söyler: eksik/fazla elektron, Aufbau, Hund, iyon ya da istisna hatası. 8 tur; çözümü göstermeden doğru yaptığın turlar puan kazandırır.</div>
    <div class="readout" id="agHead" style="display:block"></div>
    <div class="obwrap" id="agBoard"></div>
    <div class="ctrl"><button id="agCheck">Kontrol et</button><button class="alt" id="agCore">Soy gaz kısaltmasını yerleştir</button><button class="alt" id="agClear">Temizle</button><button class="alt" id="agShow">Çözümü göster</button><button class="alt" id="agNext">Sonraki →</button><button class="alt" id="agReset">Yeniden başla</button></div>
    <div class="readout" id="agOut" style="display:block">Kutulara tıklayarak başla.</div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Üç kuralın her birinin ayrı bir hata türünü yakaladığını: Aufbau "hangi alt kabuk önce", Pauli "bir kutuda en çok iki zıt ok", Hund "eş enerjili kutulara önce tek tek, aynı yönde". Toplam elektron sayısı doğru olduğu hâlde dizilim yanlış olabilir; özellikle Fe³⁺ ve Cr turlarında sayının tutması yetmez, elektronların <em>hangi</em> alt kabukta olduğu sorgulanır.</div>
  <div class="sim">
    <h3>Değerlik ve iyon dedektifi</h3>
    <div class="hint">Her turda bir tanecik ve bir soru gelir: değerlik elektronu sayısı, iyonun dizilimi ya da eşleşmemiş elektron sayısı. Önce tanecikteki elektron sayısını bul, dizilimi zihninde (ya da kâğıtta) yaz, sonra seç. Yanlış seçeneklerin her biri tipik bir hatadır; geri bildirim hangisi olduğunu söyler. 10 tur.</div>
    <div id="dvgame"></div>
    <div class="ctrl"><button id="dvReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Değerlik elektronunun "toplam elektron" ya da "son alt kabuk" olmadığını, en dış katmandaki (en büyük n) elektronların toplamı olduğunu; iyon dizilimlerinde anyonların Aufbau'yu sürdürdüğünü, geçiş metali katyonlarının ise önce 4s'yi boşalttığını. Eşleşmemiş elektron sayısı Hund kuralının doğrudan sonucudur.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Dizilim oluşturucuda Z'yi 18'den 21'e kadar artır: 19. ve 20. elektronlar neden 3d'ye değil 4s'ye girdi? 21. elektron nereye girdi? &nbsp; 2) Orbital şekillerinde 2p<sub>x</sub> ile 3d<sub>x²−y²</sub> orbitallerini karşılaştır: hangisinin lobları eksenler üzerinde, hangisininki eksenler arasındadır? 3d<sub>xy</sub>'ye bak. &nbsp; 3) Doldurma oyununda Fe³⁺ turunda [Ar] 4s² 3d³ yazarsan oyun hangi hatayı söylüyor? Elektron sayısı neden yine de doğru çıkıyor?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · ₁₅P atomunun elektron dizilimi, kutu diyagramı ve değerlik elektronu sayısı</h3>
    <ol class="steps">
      <li>15 elektronu doldurma sırasıyla yerleştir: 1s² 2s² 2p⁶ 3s² 3p³. Kontrol: 2 + 2 + 6 + 2 + 3 = 15 ✓.<div class="why">Her alt kabuk dolmadan sonrakine geçilmez (Aufbau); üst sayıların toplamı elektron sayısını vermeli.</div></li>
      <li>Kısa yazım: [Ne] 3s² 3p³. Kutu diyagramında 3p: [↑] [↑] [↑].<div class="why">Üç eş enerjili 3p orbitaline üç elektron birer birer, aynı spinle girer (Hund); 3 eşleşmemiş elektron.</div></li>
      <li>En yüksek katman n = 3: 3s² + 3p³ → <b>5 değerlik elektronu</b>. 3p³ yarı dolu olduğundan dizilim küresel simetriktir.<div class="why">Değerlik, son alt kabuktaki 3 elektron değil, en dış katmandaki tüm elektronlardır.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · ₂₀Ca için kısa yazım ve katman dağılımı</h3>
    <ol class="steps">
      <li>Dizilim: 1s² 2s² 2p⁶ 3s² 3p⁶ 4s². İlk 18 elektron argonun dizilimidir → kısa yazım <b>[Ar] 4s²</b>.<div class="why">Soy gaz kısaltması, iç (değişmeyen) kısmı tek sembolde toplar; dışarıda kalan kısım kimyayı belirler.</div></li>
      <li>Katmanlara göre topla: n = 1: 2 · n = 2: 2 + 6 = 8 · n = 3: 2 + 6 = 8 · n = 4: 2 → <b>2-8-8-2</b>.<div class="why">3. katmanda yalnız 8 elektron var, çünkü 3d henüz boş; 4s, 3d'den önce dolar.</div></li>
      <li>Değerlik: 2 → Ca, 2 elektron vererek Ca²⁺ ([Ar]) olur.<div class="why">Ca²⁺ ile Ar izoelektroniktir (18 e); geçen haftanın bilgisi burada dizilimle açıklanır.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Azotun 2p³ alt kabuğu için çizilen üç diyagramı değerlendir: (I) [↑][↑][↑] &nbsp; (II) [↑↓][↑][ ] &nbsp; (III) [↑↑][↑][ ]</h3>
    <ol class="steps">
      <li>(I): Üç orbitalde birer elektron, spinler paralel → <b>doğru</b> (temel hâl).<div class="why">Hund kuralı eş enerjili orbitallerde önce tek tek ve aynı yönde yerleşmeyi ister.</div></li>
      <li>(II): Boş bir orbital varken bir orbitalde eşleşme var → <b>Hund ihlali</b>. Elektron sayısı (3) doğru olsa da dizilim temel hâl değildir.<div class="why">Eşleşmiş elektronlar birbirini daha çok iter; boş orbital varken eşleşmek enerjiyi gereksiz yere artırır.</div></li>
      <li>(III): Bir orbitalde aynı spinli iki elektron → <b>Pauli ihlali</b>; böyle bir durum hiç oluşamaz (II ise uyarılmış bir hâl olarak oluşabilir).<div class="why">Pauli "olamaz", Hund "en düşük enerji bu değil" der: biri yasak, öbürü temel hâlin kuralı.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · ₂₆Fe, Fe²⁺ ve Fe³⁺ taneciklerinin dizilimleri ve eşleşmemiş elektron sayıları</h3>
    <ol class="steps">
      <li>Fe (26 e): [Ar] 4s² 3d⁶. 3d⁶ kutuları: [↑↓][↑][↑][↑][↑] → 4 eşleşmemiş.<div class="why">Beş d orbitaline önce beş ↑, altıncı elektron ilk kutuyla eşleşir (Hund).</div></li>
      <li>Fe²⁺ (24 e): elektronlar en yüksek katmandan, 4s'den ayrılır → [Ar] 3d⁶ → yine 4 eşleşmemiş.<div class="why">3d dolmaya başladıktan sonra 4s en dış katmandadır; "önce dolar, önce boşalır".</div></li>
      <li>Fe³⁺ (23 e): bir elektron daha, bu kez 3d'den → [Ar] 3d⁵ → [↑][↑][↑][↑][↑], <b>5 eşleşmemiş</b>, yarı dolu, küresel simetrik.<div class="why">3d⁶ → 3d⁵ geçişinde ayrılan elektron eşleşmiş olan elektrondur; kalan beşi birer birer durur. Pasın Fe³⁺ olmasının bir nedeni bu kararlı dizilimdir.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bakır istisnası: Cu, Cu⁺ ve Cu²⁺ dizilimleri; göztaşı çözeltisi neden mavidir?</h3>
    <ol class="steps">
      <li>Aufbau beklentisi: [Ar] 4s² 3d⁹. Gerçek: <b>[Ar] 4s¹ 3d¹⁰</b> (29 e ✓).<div class="why">Bir 4s elektronunun 3d'ye geçmesi 3d'yi tam dolu, 4s'yi yarı dolu yapar; iki alt kabuk da küresel simetrik olur ve enerji düşer.</div></li>
      <li>Cu⁺ (28 e): 4s¹ ayrılır → [Ar] 3d¹⁰ (eşleşmemiş 0). Cu²⁺ (27 e): bir elektron da 3d'den → [Ar] 3d⁹ (eşleşmemiş 1).<div class="why">Katyonda önce en dış katman (n = 4) boşalır, sonra 3d.</div></li>
      <li>Göztaşı (bakır(II) sülfat) çözeltisindeki Cu²⁺'nın 3d alt kabuğu tam dolu değildir (3d⁹); elektronlar 3d orbitalleri arasında görünür ışık soğurarak geçiş yapabilir ve çözelti renkli (mavi) görünür. 3d¹⁰ olan Cu⁺ ve Zn²⁺ bileşikleri ise genellikle renksizdir.<div class="why">Geçen haftanın "renk = enerji farkı" fikri: kısmen dolu d alt kabuğu, görünür ışık enerjisinde geçişlere izin verir; tam dolu alt kabukta elektronun geçebileceği boş yer yoktur.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Z ≤ 36 olan, temel hâlde 3 eşleşmemiş elektronu bulunan ve 4. katmanında elektron olan elementleri bul</h3>
    <ol class="steps">
      <li>3 eşleşmemiş elektron veren kısmen dolu alt kabuklar: p alt kabuğunda yalnız p³ (p⁴ → 2, p⁵ → 1); d alt kabuğunda d³ ve d⁷ (d⁷: [↑↓][↑↓][↑][↑][↑]).<div class="why">Eşleşmemiş sayısı: e ≤ orbital sayısı ise e; değilse 2 × orbital − e. p için 3 orbital, d için 5.</div></li>
      <li>4. katmanda elektron olması için Z ≥ 19 olmalı. Adaylar: 3d³ → ₂₃V [Ar] 4s² 3d³ · 3d⁷ → ₂₇Co [Ar] 4s² 3d⁷ · 4p³ → ₃₃As [Ar] 4s² 3d¹⁰ 4p³.<div class="why">₇N (2p³) ve ₁₅P (3p³) de 3 eşleşmemiş elektronludur ama 4. katmanları boştur; koşulu sağlamaz.</div></li>
      <li>Diğerlerini ele (örnekler): K 1, Ti 2, Cr 6, Mn 5, Fe 4, Ni 2, Cu 1, Ge 2, Se 2, Br 1 eşleşmemiş. Cevap: <b>V, Co, As</b>.<div class="why">"Eleme" stratejisi, istisnaları da (Cr: 4s¹ 3d⁵ → 6) hesaba katmayı garanti eder.</div></li>
    </ol></div>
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
    <div class="card"><b>Katman · alt kabuk · orbital</b>n. katmanda n alt kabuk, n² orbital, en çok 2n² elektron. s/p/d/f: 1/3/5/7 orbital, 2/6/10/14 elektron. s küre, p halter (p<sub>x</sub>, p<sub>y</sub>, p<sub>z</sub>), d yonca. Orbital = olasılık bölgesi, yörünge değil.</div>
    <div class="card"><b>Üç kural</b>Aufbau: düşük enerjiden başla (n + l; 4s → 3d → 4p). Pauli: bir orbitalde en çok 2 elektron, zıt spin. Hund: eş enerjili orbitallere önce tek tek ve aynı spinle, sonra eşleş.</div>
    <div class="card"><b>Dizilim ve küresel simetri</b>Soy gaz kısaltması: [He], [Ne], [Ar]. s¹ s² p³ p⁶ d⁵ d¹⁰ ile biten dizilimler küresel simetrik. Fen lisesi: Cr [Ar] 4s¹ 3d⁵, Cu [Ar] 4s¹ 3d¹⁰.</div>
    <div class="card"><b>Değerlik ve iyonlar</b>Baş grupta değerlik = en büyük n'deki elektronlar (S: 6, Br: 7). Anyon Aufbau ile ekler; katyon en büyük n'den verir: Fe²⁺ [Ar] 3d⁶, Fe³⁺ [Ar] 3d⁵, Zn²⁺ [Ar] 3d¹⁰.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>"2-8-8" kuralını her elemente uygulamak ve 3. katmanın kapasitesini 8 sanmak: kapasite 18'dir; 3d, 4s'den sonra dolar.</li>
    <li>3d'yi 4s'den önce doldurmak (Sc için [Ar] 3d³ yazmak) ya da n + l eşitliğinde n'si büyük olanı öne almak.</li>
    <li>Hund kuralında erken eşleştirme yapmak: 2p⁴ için [↑↓][↑↓][ ] değil [↑↓][↑][↑].</li>
    <li>Geçiş metali katyonlarında elektronu 3d'den çıkarmak: Fe²⁺ = [Ar] 4s² 3d⁴ değil, [Ar] 3d⁶.</li>
    <li>Değerlik elektronunu toplam elektronla ya da yalnız son alt kabukla karıştırmak: S için 16 ya da 4 değil, 6; Br'de 3d¹⁰ sayılmaz.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Önce <b>Ara Değerlendirme 1</b>: Kimya H1-H4 (kimya hayattır ve güvenlik, atom modelleri, atom altı parçacıklar ve izotoplar, elektron dizilimi) üzerine transfer gerektiren, daha zorlayıcı sorular. Ardından Hafta 5: <b>periyodik tabloda yer bulma</b>. Bu haftaki dizilimler orada bir harita anahtarına dönüşecek: en büyük n → periyot; son elektronun girdiği alt kabuk → blok (s, p, d, f); değerlik elektronları → grup. Hazırlık: K, Ca, Fe, Br ve Kr'nin kısa dizilimlerini yaz ve her birinde en büyük n'yi ve son alt kabuğu işaretle.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> <sup>39</sup><sub>19</sub>K⁺ ve <sup>40</sup><sub>20</sub>Ca²⁺ tanecikleri için hangi sayılar ortaktır?',"o":['Elektron sayısı ve nötron sayısı','Yalnız proton sayısı','Yalnız kütle numarası','Yalnız elektron sayısı'],"a":0,"e":'K⁺: 19 p, 39 − 19 = 20 n, 19 − 1 = 18 e. Ca²⁺: 20 p, 40 − 20 = 20 n, 20 − 2 = 18 e. Hem izoelektronik (18 e) hem izoton (20 n). Bu hafta 18 elektronun dizilimini [Ar] olarak yazacağız.'},
 {"s":'<span class="tag">2 hafta önce</span> Thomson\'un katot ışını deneylerinin atom modeline kattığı en önemli fikir hangisidir?',"o":['Atom bölünebilir; içinde negatif yüklü, çok hafif parçacıklar (elektronlar) vardır','Atomun kütlesi küçük bir çekirdekte toplanmıştır','Atomun büyük kısmı boşluktur','Elektronlar yalnız belirli enerji seviyelerinde bulunur'],"a":0,"e":'Katot ışınlarının her metalde aynı e/m oranıyla oluşması, elektronun bütün atomların ortak parçası olduğunu gösterdi; Dalton\'un "bölünemez atom"u yıkıldı. Çekirdek ve boşluk Rutherford\'un, enerji seviyeleri Bohr\'un katkısıdır.'},
 {"s":'<span class="tag">Matematik H1 köprüsü</span> Bir katmanın alabileceği en fazla elektron sayısı 2n² ile hesaplanır. n = 4 katmanı en çok kaç elektron alır?',"o":['32','64','16','8'],"a":0,"e":'İşlem önceliği: önce üs, sonra çarpma → 2 · 4² = 2 · 16 = 32. (2 · 4)² = 64 hesaplamak üssü yanlış terime uygulamaktır; 16 yalnız orbital sayısıdır (n²).'}]

QUIZ_L=[
 {"s":'3p alt kabuğu en fazla kaç elektron alabilir?',"o":['6','3','2','18'],"a":0,"e":'p alt kabuğunda 3 orbital vardır; her orbital en çok 2 elektron alır → 6. 3 orbital sayısıdır; 18 ise 3. katmanın toplam kapasitesidir (2n²).'},
 {"s":'₈O atomunun temel hâl elektron dizilimi hangisidir?',"o":['1s² 2s² 2p⁴','1s² 2s⁴ 2p²','1s² 2p⁶','1s² 2s² 2p⁶'],"a":0,"e":'8 elektron: 1s² (2) + 2s² (2) + 2p⁴ (4) = 8. s alt kabuğu en çok 2 elektron alır (2s⁴ olamaz); 2s atlanamaz; 1s² 2s² 2p⁶ 10 elektrondur (O²⁻ ya da Ne).'},
 {"s":'Pauli ilkesini ifade eden cümle hangisidir?',"o":['Bir orbitalde en fazla iki elektron bulunabilir ve bunların spinleri zıt olmalıdır','Eş enerjili orbitallere elektronlar önce birer birer ve aynı spinle yerleşir','Elektronlar orbitallere en düşük enerjiliden başlayarak yerleşir','Bir alt kabuk tam ya da yarı dolu olduğunda atom küresel simetrik olur'],"a":0,"e":'Pauli: kutu başına en çok ↑↓. İkinci seçenek Hund kuralı, üçüncüsü Aufbau ilkesi, dördüncüsü küresel simetri tanımıdır.'},
 {"s":'n = 3 katmanında bulunan alt kabuklar hangileridir?',"o":['3s, 3p ve 3d','Yalnız 3s ve 3p','3s, 3p, 3d ve 3f','3p, 3d ve 3f'],"a":0,"e":'n. katmanda n alt kabuk vardır: n = 3 → s, p, d. 3d, 4s\'den sonra dolduğu için argonda boş görünür ama 3. katmana aittir. f alt kabuğu ilk kez n = 4\'te görülür.'},
 {"s":'₆C atomunun temel hâl orbital diyagramı aşağıdakilerden hangisidir?',"o":['1s [↑↓] 2s [↑↓] 2p [↑] [↑] [ ]','1s [↑↓] 2s [↑] 2p [↑] [↑] [↑]','1s [↑↓] 2s [↑↑] 2p [↑] [↑] [ ]','1s [↑↓] 2s [↑↓] 2p [↑↓] [ ] [ ]'],"a":0,"e":"C: 1s² 2s² 2p², 6 elektron. Aufbau: 2s dolmadan 2p'ye geçilmez; ikinci diyagram bu kuralı çiğner (uyarılmış hâl). Pauli: bir orbitaldeki iki elektron zıt spinlidir; [↑↑] olamaz. Hund: eş enerjili 2p orbitallerine elektronlar önce birer birer, paralel spinle girer; [↑↓] [ ] [ ] Hund'a aykırıdır. Doğru diyagramda 2 eşleşmemiş elektron vardır."},
 {"s":'₂₁Sc atomunun temel hâl dizilimi hangisidir?',"o":['[Ar] 4s² 3d¹','[Ar] 3d³','[Ar] 4s² 4p¹','[Ar] 4s¹ 3d²'],"a":0,"e":'Aufbau: 4s (n + l = 4) 3d\'den (n + l = 5) önce dolar → [Ar] 4s² 3d¹. 3d³ yazmak 4s\'yi atlamaktır; 4p, 3d\'den sonra gelir (eşit n + l\'de küçük n önce); 4s¹ 3d² için bir neden yoktur (istisnalar yalnız Cr ve Cu).'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Körfez çevresindeki gübre fabrikalarında üretilen fosfatlı gübrelerin etkin elementi fosfordur (₁₅P).<br>Fosfor atomunun değerlik elektronu sayısı kaçtır?',"o":['5','15','3','2'],"a":0,"e":'₁₅P: [Ne] 3s² 3p³. En dış katman n = 3: 3s² + 3p³ = 5. 15 toplam elektron sayısıdır; 3 yalnız son alt kabuk (ya da eşleşmemiş elektron sayısı); 2 yalnız 3s\'dir.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Açıkta bekleyen çelikte oluşan pasın büyük kısmı demir(III) oksittir; içinde Fe³⁺ iyonları bulunur.<br>₂₆Fe³⁺ iyonunun elektron dizilimi hangisidir?',"o":['[Ar] 3d⁵','[Ar] 4s² 3d³','[Ar] 3d⁶','[Ar] 4s¹ 3d⁴'],"a":0,"e":'Fe: [Ar] 4s² 3d⁶. Katyon olurken elektronlar önce en dış katmandan (4s) ayrılır, üçüncü elektron 3d\'den: [Ar] 3d⁵ (23 e). [Ar] 4s² 3d³ "son giren ilk çıkar" hatasıdır; [Ar] 3d⁶ Fe²⁺\'dır.'},
 {"s":'Aşağıdaki atomlardan hangisinin elektron dizilimi küresel simetrik <b>değildir</b>?',"o":['₈O','₇N','₁₂Mg','₁₀Ne'],"a":0,"e":'O: …2p⁴, ne yarı dolu (p³) ne tam dolu (p⁶). N: 2p³ yarı dolu; Mg: 3s² tam dolu; Ne: 2p⁶ tam dolu → üçü de küresel simetrik.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Bisiklet gidonlarındaki parlak kaplama kromdur (₂₄Cr). Spektroskopik ölçümler, krom atomunun 4s alt kabuğunda yalnız bir elektron bulunduğunu gösterir.<br>Kromun temel hâl dizilimi ve bunun gerekçesi hangisidir?',"o":['[Ar] 4s¹ 3d⁵; 4s ve 3d alt kabuklarının ikisi de yarı dolu (küresel simetrik) olur ve enerji düşer','[Ar] 4s² 3d⁴; Aufbau ilkesine tam uyar','[Ar] 3d⁶; 4s elektronları her zaman 3d\'ye geçer','[Ar] 4s² 4p⁴; 3d, 4p\'den sonra dolar'],"a":0,"e":'Cr istisnası: 4s¹ 3d⁵ ile iki alt kabuk yarı dolu, 6 eşleşmemiş elektron. 4s² 3d⁴ yalnızca Aufbau beklentisidir, ölçüme uymaz; 3d⁶ yazmak istisnayı abartmaktır; 4p, 3d\'den sonra dolar.'},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Telefon hoparlörlerindeki güçlü mıknatısların temel bileşenlerinden biri demirdir. Bir atomun mıknatıslığa katkısı, eşleşmemiş elektron sayısıyla ilgilidir.<br>₂₄Cr, ₂₅Mn, ₂₆Fe ve ₂₇Co atomlarından hangisi temel hâlde en çok eşleşmemiş elektrona sahiptir?',"o":['₂₄Cr','₂₅Mn','₂₆Fe','₂₇Co'],"a":0,"e":'Cr [Ar] 4s¹ 3d⁵ → 1 + 5 = 6; Mn [Ar] 4s² 3d⁵ → 5; Fe 3d⁶ → 4; Co 3d⁷ → 3. Mn\'yi seçmek Cr istisnasını unutmaktır; Fe\'yi seçmek "mıknatıs = demir" çağrışımına kapılmaktır. Mıknatıslık için eşleşmemiş elektron gerekir ama tek başına yetmez.'},
 {"s":'₁₆S²⁻ iyonunun elektron dizilimi hangisidir?',"o":['[Ne] 3s² 3p⁶','[Ne] 3s² 3p²','[Ne] 3s² 3p⁴ 4s²','[Ne] 3s² 3p⁴'],"a":0,"e":"S: [Ne] 3s² 3p⁴ (16 e). S²⁻ iki elektron alır (18 e); gelen elektronlar yarı dolu 3p orbitallerine girer: [Ne] 3s² 3p⁶, argonun dizilimi. [Ne] 3s² 3p² iki elektron vermektir (S²⁺); [Ne] 3s² 3p⁴ 4s² gelen elektronları 3p dolmadan 4s'ye koymaktır; [Ne] 3s² 3p⁴ nötr atomdur."},
 {"open":True,"s":'"Potasyum ve kalsiyumda 4s alt kabuğu 3d\'den önce dolar; oysa Fe²⁺ iyonu oluşurken elektronlar önce 4s\'den ayrılır." Bu iki olguyu n + l kuralı ve katman (n) kavramıyla açıkla; Fe²⁺\'nın dizilimini yaz.',"ans":'Boş orbitallere elektron eklenirken n + l küçük olan önce dolar: 4s (4 + 0 = 4) < 3d (3 + 2 = 5), bu yüzden K ve Ca\'da 4s dolar. 3d elektronları eklendikten sonra geçiş metalinde 3d\'nin enerjisi 4s\'nin altına iner ve 4s elektronları en dış katmanda (n = 4) çekirdekten daha uzakta kalır; iyonlaşmada ilk onlar ayrılır. Fe: [Ar] 4s² 3d⁶ → Fe²⁺: [Ar] 3d⁶ (24 e).',"e":'n + l gerekçesi + "en dış katman önce boşalır" gerekçesi + doğru Fe²⁺ dizilimi beklenir.'},
 {"open":True,"s":'Bir öğrenci ₇N atomunun 2p elektronlarını [↑↓] [↑] [ ] diye göstermiştir. Hangi kural ihlal edilmiştir? Doğru diyagramı çiz; eşleşmemiş elektron sayısını ve dizilimin küresel simetrik olup olmadığını gerekçesiyle yaz.',"ans":'Hund kuralı ihlal edilmiştir: boş bir eş enerjili orbital varken eşleşme yapılmış. Doğrusu 2p: [↑] [↑] [↑] (spinler paralel). Eşleşmemiş elektron 3. Dizilim 1s² 2s² 2p³; 2p³ yarı dolu olduğundan küresel simetriktir. (Elektron sayısı doğru olsa da öğrencinin diyagramı temel hâli göstermez.)',"e":'Kural adı (Hund) + doğru diyagram + 3 eşleşmemiş + yarı dolu → küresel simetri gerekçesi beklenir.'}]
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

SIM=r"""
/* --- yardımcılar --- */
let TIMERS=[];function later(fn,ms){const t=setTimeout(fn,ms);TIMERS.push(t);return t;}
function stopAll(){TIMERS.forEach(clearTimeout);TIMERS=[];}
(function(){const st=document.createElement('style');st.textContent='.obwrap{display:flex;flex-direction:column-reverse;gap:4px;padding:10px;background:var(--bg);border-radius:8px;margin:8px 0}.obrow{display:flex;align-items:center;gap:6px;flex-wrap:wrap}.obrow b{width:34px;font-variant-numeric:tabular-nums;color:var(--navy)}.obx{width:40px;height:40px;border:2px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);font:inherit;font-size:19px;line-height:1;cursor:pointer;padding:0}.obx.f{border-color:var(--navy2);background:var(--sky)}.obx:disabled{cursor:default}.obrow .cap{font-size:12px;color:var(--ink2);margin-left:4px}.obl{width:44px;height:40px;border:2px dashed var(--navy2);border-radius:6px;background:var(--bg);color:var(--navy);font:inherit;font-weight:700;cursor:pointer;padding:0}.obl:disabled{cursor:default;border-style:solid;border-color:var(--line)}';document.head.appendChild(st);})();
const SUP={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','+':'⁺','-':'⁻'};
const sup=s=>String(s).split('').map(c=>SUP[c]||c).join('');
const SUB={'0':'₀','1':'₁','2':'₂','3':'₃','4':'₄','5':'₅','6':'₆','7':'₇','8':'₈','9':'₉'};
const sub=s=>String(s).split('').map(c=>SUB[c]||c).join('');
/* Aufbau sırası (Z ≤ 36): [ad, n, l] */
const SUBS=[['1s',1,0],['2s',2,0],['2p',2,1],['3s',3,0],['3p',3,1],['4s',4,0],['3d',3,2],['4p',4,1]];
const CAPL=[2,6,10,14],ORB=[1,3,5,7];
const SYM=['','H','He','Li','Be','B','C','N','O','F','Ne','Na','Mg','Al','Si','P','S','Cl','Ar','K','Ca','Sc','Ti','V','Cr','Mn','Fe','Co','Ni','Cu','Zn','Ga','Ge','As','Se','Br','Kr'];
const ADI=['','Hidrojen','Helyum','Lityum','Berilyum','Bor','Karbon','Azot','Oksijen','Flor','Neon','Sodyum','Magnezyum','Alüminyum','Silisyum','Fosfor','Kükürt','Klor','Argon','Potasyum','Kalsiyum','Skandiyum','Titanyum','Vanadyum','Krom','Mangan','Demir','Kobalt','Nikel','Bakır','Çinko','Galyum','Germanyum','Arsenik','Selenyum','Brom','Kripton'];
function aufbau(e){const c=SUBS.map(()=>0);let left=e;for(let i=0;i<SUBS.length&&left>0;i++){const k=Math.min(CAPL[SUBS[i][2]],left);c[i]=k;left-=k;}return c;}
function confZ(Z){const c=aufbau(Z);if(Z===24){c[5]=1;c[6]=5;}if(Z===29){c[5]=1;c[6]=10;}return c;}
function ionConf(Z,q){const c=confZ(Z);if(q>0){for(let k=0;k<q;k++){let b=-1;for(let i=0;i<SUBS.length;i++)if(c[i]>0&&(b<0||SUBS[i][1]>SUBS[b][1]||(SUBS[i][1]===SUBS[b][1]&&SUBS[i][2]>SUBS[b][2])))b=i;if(b<0)break;c[b]--;}}
  else if(q<0){let add=-q;for(let i=0;i<SUBS.length&&add>0;i++){const k=Math.min(CAPL[SUBS[i][2]]-c[i],add);c[i]+=k;add-=k;}}return c;}
const total=c=>c.reduce((a,b)=>a+b,0);
function unpaired(c){return c.reduce((a,e,i)=>{const o=ORB[SUBS[i][2]];return a+(e<=o?e:2*o-e);},0);}
function spherical(c){return c.every((e,i)=>e===0||e===CAPL[SUBS[i][2]]||e===CAPL[SUBS[i][2]]/2);}
function fmtConf(c,html){const parts=[];c.forEach((e,i)=>{if(e)parts.push(html?SUBS[i][0]+'<sup>'+e+'</sup>':SUBS[i][0]+sup(e));});return parts.join(' ')||'(elektron yok)';}
function shortConf(c,html){const cores=[[5,'[Ar]',18],[3,'[Ne]',10],[1,'[He]',2]];for(const [m,lab,ne] of cores){let ok=true;for(let i=0;i<m;i++)if(c[i]!==CAPL[SUBS[i][2]])ok=false;const rest=c.slice(m).reduce((a,b)=>a+b,0);if(ok&&rest>0){const r=c.map((e,i)=>i<m?0:e);return lab+' '+fmtConf(r,html);}if(ok&&rest===0&&m>1)return lab;}return fmtConf(c,html);}
function boxFill(l,e){const o=ORB[l],b=new Array(o).fill('');for(let j=0;j<o;j++)if(e>j)b[j]='↑';for(let j=0;j<o;j++)if(e>o+j)b[j]='↑↓';return b;}
function shellDist(c){const d=[0,0,0,0];c.forEach((e,i)=>{d[SUBS[i][1]-1]+=e;});while(d.length&&d[d.length-1]===0)d.pop();return d;}
/* --- Orbital şekilleri --- */
const OSL=[['1s','1s',''],['2s','2s',''],['3s','3s',''],['px','2p','x'],['py','2p','y'],['pz','2p','z'],['pall','3 p birlikte',''],['dxy','3d','xy'],['dxz','3d','xz'],['dyz','3d','yz'],['dx2','3d','x²−y²'],['dz2','3d','z²']];
const OSD={'1s':'<b>1s:</b> küresel; yönü yok. En küçük s orbitali: elektron çekirdeğe en yakın, en düşük enerjide.','2s':'<b>2s:</b> yine küre ama 1s\'den büyük. İçinde, elektron bulunma olasılığının sıfır olduğu küresel bir düğüm yüzeyi (kesikli çizgi) vardır.','3s':'<b>3s:</b> daha da büyük küre; iki küresel düğüm yüzeyi. Katman numarası arttıkça orbital büyür, enerji artar.','px':'<b>2p<sub>x</sub>:</b> x ekseni boyunca iki lob; çekirdekte elektron bulunma olasılığı sıfır (düğüm). Renkler dalga fonksiyonunun işaretidir, yük değil.','py':'<b>2p<sub>y</sub>:</b> p<sub>x</sub> ile aynı şekil ve aynı enerji; yalnızca y ekseni boyunca yönelmiş.','pz':'<b>2p<sub>z</sub>:</b> z ekseni boyunca. Üç p orbitali eş enerjilidir; Hund kuralı bu üç kutu için geçerlidir.','pall':'<b>Üç p orbitali birlikte:</b> birbirine dik üç halter. p³ ya da p⁶ dizilimde her yönde eşit elektron yoğunluğu → küresel simetri.','dxy':'<b>3d<sub>xy</sub>:</b> dört lob, x ve y eksenlerinin <em>arasında</em> (45°), xy düzleminde.','dxz':'<b>3d<sub>xz</sub>:</b> dört lob, x ve z eksenleri arasında, xz düzleminde.','dyz':'<b>3d<sub>yz</sub>:</b> dört lob, y ve z eksenleri arasında, yz düzleminde.','dx2':'<b>3d<sub>x²−y²</sub>:</b> dört lob, doğrudan x ve y eksenleri <em>üzerinde</em>. Beş d orbitali eş enerjilidir (serbest atomda).','dz2':'<b>3d<sub>z²</sub>:</b> z ekseni boyunca iki büyük lob ve xy düzleminde bir halka. Şekli farklı görünse de diğer dört d orbitaliyle aynı enerjidedir.'};
let OS={sel:'px',rot:35};
OSL.forEach(([k,lab,sb])=>{const b=document.createElement('button');b.className='alt';b.dataset.os=k;b.innerHTML=lab+(sb?'<sub>'+sb+'</sub>':'');b.onclick=()=>{OS.sel=k;drawOS();};$('#osBtns').appendChild(b);});
function osLobes(k){const r2=Math.SQRT1_2,L=[];const lobe=(u,len,R,ph)=>L.push({u,len,R,ph});
  if(k==='px'||k==='pall'){lobe([1,0,0],.95,.34,0);lobe([-1,0,0],.95,.34,1);}
  if(k==='py'||k==='pall'){lobe([0,1,0],.95,.34,0);lobe([0,-1,0],.95,.34,1);}
  if(k==='pz'||k==='pall'){lobe([0,0,1],.95,.34,0);lobe([0,0,-1],.95,.34,1);}
  if(k==='dxy'){lobe([r2,r2,0],.85,.26,0);lobe([-r2,-r2,0],.85,.26,0);lobe([r2,-r2,0],.85,.26,1);lobe([-r2,r2,0],.85,.26,1);}
  if(k==='dxz'){lobe([r2,0,r2],.85,.26,0);lobe([-r2,0,-r2],.85,.26,0);lobe([r2,0,-r2],.85,.26,1);lobe([-r2,0,r2],.85,.26,1);}
  if(k==='dyz'){lobe([0,r2,r2],.85,.26,0);lobe([0,-r2,-r2],.85,.26,0);lobe([0,r2,-r2],.85,.26,1);lobe([0,-r2,r2],.85,.26,1);}
  if(k==='dx2'){lobe([1,0,0],.85,.26,0);lobe([-1,0,0],.85,.26,0);lobe([0,1,0],.85,.26,1);lobe([0,-1,0],.85,.26,1);}
  if(k==='dz2'){lobe([0,0,1],.95,.3,0);lobe([0,0,-1],.95,.3,0);}
  return L;}
function drawOS(){const svg=$('#osSvg');svg.innerHTML='';const ink=css('--ink'),ink2=css('--ink2'),c0=css('--navy2'),c1=css('--gold'),ln=css('--line');const cx=230,cy=170,S=140;$('#osRo').value=OS.rot+'°';
  $$('[data-os]').forEach(b=>b.classList.toggle('alt',b.dataset.os!==OS.sel));
  const a=OS.rot*Math.PI/180,e=0.38;
  const P=v=>{const x=v[0]*Math.cos(a)-v[1]*Math.sin(a),y=v[0]*Math.sin(a)+v[1]*Math.cos(a),z=v[2];return {X:cx+S*x,Y:cy-S*(z*Math.cos(e)+y*Math.sin(e)),D:y*Math.cos(e)-z*Math.sin(e)};};
  const axes=[[[1.15,0,0],'x'],[[0,1.15,0],'y'],[[0,0,1.05],'z']];
  const drawAxes=front=>axes.forEach(([v,lab])=>{const p1=P(v),p0=P(v.map(t=>-t));const o=P([0,0,0]);[[p0,o],[o,p1]].forEach(([A,B])=>{const mid=(A.D+B.D)/2;if((mid<0)===front)svg.appendChild(el('line',{x1:A.X,y1:A.Y,x2:B.X,y2:B.Y,stroke:ink2,'stroke-width':1.3,'stroke-dasharray':front?'none':'4 3'}));});if(front)svg.appendChild(el('text',{x:p1.X+6,y:p1.Y+4,'font-size':'15','font-weight':'700',fill:ink},lab));});
  drawAxes(false);
  const k=OS.sel;
  if(k==='1s'||k==='2s'||k==='3s'){const R={'1s':.32,'2s':.58,'3s':.85}[k];const id='osg'+k;const df=el('defs',{});const g=el('radialGradient',{id});g.appendChild(el('stop',{offset:'0%','stop-color':c0,'stop-opacity':.85}));g.appendChild(el('stop',{offset:'100%','stop-color':c0,'stop-opacity':.18}));df.appendChild(g);svg.appendChild(df);
    svg.appendChild(el('circle',{cx,cy,r:S*R,fill:'url(#'+id+')',stroke:c0,'stroke-width':1.5}));
    if(k!=='1s')svg.appendChild(el('circle',{cx,cy,r:S*R*0.42,fill:'none',stroke:ink,'stroke-width':1.2,'stroke-dasharray':'5 4'}));
    if(k==='3s')svg.appendChild(el('circle',{cx,cy,r:S*R*0.72,fill:'none',stroke:ink,'stroke-width':1.2,'stroke-dasharray':'5 4'}));}
  else{const L=osLobes(k).map(l=>({...l,d:P(l.u.map(t=>t*l.len*0.5)).D}));
    const ring=k==='dz2'?Array.from({length:36},(_,i)=>{const t=i/36*2*Math.PI;return [0.42*Math.cos(t),0.42*Math.sin(t),0];}):[];
    const items=L.map(l=>({type:'lobe',l,d:l.d})).concat(ring.map(v=>({type:'ring',v,d:P(v).D})));
    items.sort((A,B)=>B.d-A.d);
    items.forEach(it=>{if(it.type==='ring'){const p=P(it.v);svg.appendChild(el('circle',{cx:p.X,cy:p.Y,r:S*0.1,fill:c1,opacity:.55}));return;}
      const l=it.l,g=el('g',{opacity:.78});for(let t=0.06;t<=0.97;t+=0.045){const p=P(l.u.map(q=>q*l.len*t));const r=l.R*Math.pow(Math.sin(Math.PI*t),0.65);g.appendChild(el('circle',{cx:p.X,cy:p.Y,r:S*r,fill:l.ph?c1:c0}));}svg.appendChild(g);});}
  svg.appendChild(el('circle',{cx:P([0,0,0]).X,cy:P([0,0,0]).Y,r:4,fill:css('--bad')}));
  drawAxes(true);
  /* bilgi paneli */
  const lo=OSL.find(o=>o[0]===k);const fam=k.startsWith('d')?'d':k.startsWith('p')?'p':'s';
  {const tt=el('text',{x:450,y:40,'font-size':'22','font-weight':'700',fill:ink},lo[1]);if(lo[2]){const ts=el('tspan',{'font-size':'14',dy:'6'},lo[2]);tt.appendChild(ts);}svg.appendChild(tt);}
  const info={s:['Şekil: küre','Alt kabukta 1 orbital','En çok 2 elektron'],p:['Şekil: iki loblu halter','Alt kabukta 3 orbital','En çok 6 elektron','px, py, pz eş enerjili'],d:['Şekil: dört loblu yonca','(dz²: iki lob + halka)','Alt kabukta 5 orbital','En çok 10 elektron']}[fam];
  info.forEach((t,i)=>svg.appendChild(el('text',{x:450,y:72+i*22,'font-size':'14',fill:ink2},t)));
  if(fam!=='s'){svg.appendChild(el('circle',{cx:456,cy:180+info.length*6,r:7,fill:c0}));svg.appendChild(el('text',{x:468,y:185+info.length*6,'font-size':'13',fill:ink2},'faz +'));svg.appendChild(el('circle',{cx:526,cy:180+info.length*6,r:7,fill:c1}));svg.appendChild(el('text',{x:538,y:185+info.length*6,'font-size':'13',fill:ink2},'faz −'));}
  else svg.appendChild(el('text',{x:450,y:190,'font-size':'13',fill:ink2},'kesikli: düğüm yüzeyi'));
  svg.appendChild(el('text',{x:450,y:300,'font-size':'12',fill:ink2},'kırmızı nokta: çekirdek'));
  $('#osOut').innerHTML=OSD[k];}
$('#osRot').addEventListener('input',e=>{OS.rot=+e.target.value;drawOS();});
/* --- Dizilim oluşturucu --- */
function dzLimits(){const Z=+$('#dzZ').value;const q=$('#dzQ');q.min=Math.max(-3,Z-36);q.max=Math.min(3,Z);if(+q.value>+q.max)q.value=q.max;if(+q.value<+q.min)q.value=q.min;}
function drawDZ(){dzLimits();const Z=+$('#dzZ').value,q=+$('#dzQ').value;$('#dzZo').value=Z;$('#dzQo').value=(q>0?'+':'')+q;const c=ionConf(Z,q),E=Z-q;const svg=$('#dzSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),ln=css('--line'),pp=css('--paper');
  const X=[95,200,328],bw=36,bh=30;const Y=i=>298-i*36;
  svg.appendChild(el('line',{x1:28,y1:312,x2:28,y2:30,stroke:ink2,'stroke-width':1.5}));svg.appendChild(el('path',{d:'M22,38 L28,24 L34,38 Z',fill:ink2}));svg.appendChild(el('text',{x:16,y:180,'font-size':'12',fill:ink2,transform:'rotate(-90 16 180)','text-anchor':'middle'},'enerji'));
  let last=-1;c.forEach((e,i)=>{if(e)last=i;});
  SUBS.forEach((s,i)=>{const l=s[2],o=ORB[l],x0=X[l],y=Y(i);const b=boxFill(l,c[i]);
    svg.appendChild(el('text',{x:x0-8,y:y+6,'text-anchor':'end','font-size':'14','font-weight':'700',fill:c[i]?ink:ink2},s[0]));
    for(let j=0;j<o;j++){const x=x0+j*(bw+3);svg.appendChild(el('rect',{x,y:y-bh/2,width:bw,height:bh,rx:4,fill:pp,stroke:i===last?gd:(c[i]?nv:ln),'stroke-width':i===last?3:1.5}));
      if(b[j].includes('↑'))svg.appendChild(el('text',{x:x+(b[j]==='↑↓'?11:18),y:y+7,'text-anchor':'middle','font-size':'20',fill:nv},'↑'));
      if(b[j]==='↑↓')svg.appendChild(el('text',{x:x+25,y:y+7,'text-anchor':'middle','font-size':'20',fill:nv},'↓'));}
    svg.appendChild(el('text',{x:x0+o*(bw+3)+4,y:y+5,'font-size':'11',fill:ink2},c[i]?sup(c[i])+'/'+CAPL[l]:''));});
  const qs=q===0?'':sup((Math.abs(q)>1?Math.abs(q):'')+(q>0?'+':'-'));
  svg.appendChild(el('text',{x:44,y:44,'font-size':'30','font-weight':'700',fill:ink},sub(Z)+SYM[Z]+qs));
  svg.appendChild(el('text',{x:44,y:66,'font-size':'12',fill:ink2},ADI[Z]+' · '+Z+' p · '+E+' e⁻'));
  const sd=shellDist(c),up=unpaired(c);
  let msg='<b>'+sub(Z)+SYM[Z]+qs+'</b> ('+ADI[Z]+(q?', '+(q>0?'katyon':'anyon'):'')+', '+E+' elektron)<br>Dizilim: '+fmtConf(c,true)+'<br>Kısa yazım: <b>'+shortConf(c,true)+'</b> · Katman dağılımı: '+sd.join('-')+' · Eşleşmemiş elektron: <b>'+up+'</b>';
  msg+='<br>Küresel simetri: '+(E===0?'—':spherical(c)?'<span style="color:var(--ok)"><b>var</b> (tüm alt kabuklar tam ya da yarı dolu)</span>':'yok (en az bir alt kabuk ne tam ne yarı dolu)');
  if(q===0){const nmax=Math.max(...SUBS.map((s,i)=>c[i]?s[1]:0));const ve=c.reduce((a,e,i)=>a+(SUBS[i][1]===nmax?e:0),0);
    if(Z>=21&&Z<=30)msg+='<br>Değerlik: geçiş metali (d bloğu). En dış katman n = '+nmax+'\'te '+ve+' elektron; 4s ve 3d elektronlarının ikisi de tepkimeye katılabilir (ayrıntı H5).';
    else msg+='<br>Değerlik elektronu: en büyük n = '+nmax+' → <b>'+ve+'</b>'+(Z>=31?' (dolu 3d¹⁰ iç katmandadır, sayılmaz)':'')+'.';}
  if(q===0&&(Z===24||Z===29))msg+='<br><span style="color:var(--gold)"><b>İstisna (fen lisesi):</b> Aufbau beklentisi '+shortConf(aufbau(Z),true)+'; gerçek dizilimde bir 4s elektronu 3d\'ye geçer → 4s¹ ve 3d'+(Z===24?'⁵ (ikisi de yarı dolu)':'¹⁰ (tam dolu)')+'.</span>';
  if(q>0){const n=confZ(Z);const rem=SUBS.map((s,i)=>n[i]-c[i]).map((d,i)=>d?SUBS[i][0]+'\'den '+d:'').filter(Boolean).join(', ');msg+='<br>Ayrılan elektronlar: '+rem+'. Katyon en büyük n\'den başlayarak elektron verir'+(Z>=21&&Z<=30?': 3d değil, <b>önce 4s</b> boşalır.':'.');}
  if(q<0)msg+='<br>Alınan elektronlar Aufbau sırasıyla eklendi.';
  if(q!==0&&{2:'He',10:'Ne',18:'Ar',36:'Kr'}[E])msg+='<br><span style="color:var(--ok)">'+E+' elektron: <b>'+{2:'He',10:'Ne',18:'Ar',36:'Kr'}[E]+'</b> ile izoelektronik.</span>';
  $('#dzOut').innerHTML=msg;}
$('#dzZ').addEventListener('input',drawDZ);$('#dzQ').addEventListener('input',drawDZ);
$('#dzPrev').onclick=()=>{const z=$('#dzZ');z.value=Math.max(1,+z.value-1);drawDZ();};$('#dzNext').onclick=()=>{const z=$('#dzZ');z.value=Math.min(36,+z.value+1);drawDZ();};
/* --- Aufbau doldurma oyunu --- */
const AGT=[{z:6,q:0},{z:8,q:0},{z:11,q:0},{z:15,q:0},{z:19,q:0},{z:26,q:0},{z:26,q:3},{z:24,q:0}];
let AG={i:0,s:0,shown:false,solved:false,tries:0,b:null};
const CYC={'':'↑','↑':'↑↓','↑↓':'↓','↓':''};
const nE=v=>v==='↑↓'?2:v?1:0;
function agEmpty(){return SUBS.map(s=>new Array(ORB[s[2]]).fill(''));}
function agLabel(t){return sub(t.z)+SYM[t.z]+(t.q?sup((t.q>1?t.q:'')+'+'):'');}
function drawAG(){const head=$('#agHead'),board=$('#agBoard');if(AG.i>=AGT.length){head.innerHTML='Oyun bitti. Puan: <b>'+AG.s+' / '+AGT.length+'</b>';board.innerHTML='';$('#agOut').textContent='"Yeniden başla" ile tekrar oyna.';return;}
  if(!AG.b)AG.b=agEmpty();const t=AGT[AG.i];const E=t.z-t.q;
  head.innerHTML='Tur '+(AG.i+1)+' / '+AGT.length+' · Puan '+AG.s+' · Hedef: <b style="font-size:22px">'+agLabel(t)+'</b> ('+ADI[t.z]+(t.q?' iyonu':'')+') → <b>'+E+'</b> elektron yerleştir'+(t.z===24?' <span style="color:var(--gold)">(fen lisesi)</span>':'')+' · yerleştirilen: '+AG.b.reduce((a,r)=>a+r.reduce((x,v)=>x+nE(v),0),0);
  board.innerHTML='';SUBS.forEach((s,i)=>{const row=document.createElement('div');row.className='obrow';row.innerHTML='<button type="button" class="obl" aria-label="'+s[0]+' alt kabuğunu doldur ya da boşalt">'+s[0]+'</button>';const lb=row.firstChild;lb.disabled=AG.solved;lb.onclick=()=>{const full=AG.b[i].every(v=>v==='↑↓');AG.b[i]=AG.b[i].map(()=>full?'':'↑↓');drawAG();};AG.b[i].forEach((v,j)=>{const bt=document.createElement('button');bt.className='obx'+(v?' f':'');bt.textContent=v||' ';bt.setAttribute('aria-label',s[0]+' orbital '+(j+1)+': '+(v||'boş'));bt.disabled=AG.solved;bt.onclick=()=>{AG.b[i][j]=CYC[AG.b[i][j]];drawAG();};row.appendChild(bt);});const cp=document.createElement('span');cp.className='cap';cp.textContent='≤ '+CAPL[s[2]];row.appendChild(cp);board.appendChild(row);});}
function agCheck(){if(AG.solved||AG.i>=AGT.length)return;const t=AGT[AG.i],E=t.z-t.q,tgt=ionConf(t.z,t.q);const cnt=AG.b.map(r=>r.reduce((a,v)=>a+nE(v),0));const tot=total(cnt);AG.tries++;let m='';
  const eq=(a,b)=>a.every((v,i)=>v===b[i]);
  if(tot!==E){m='✘ '+tot+' elektron yerleştirdin; '+agLabel(t)+' için <b>'+E+'</b> gerekir.'+(t.q>0?' Katyon: nötr atomun '+t.z+' elektronundan '+t.q+' tanesi eksik.':'');}
  else if(!eq(cnt,tgt)){
    if(t.q===0&&(t.z===24||t.z===29)&&eq(cnt,aufbau(E)))m='✘ Aufbau\'ya göre mantıklı, ama ölçümler farklı: '+ADI[t.z]+' bir <b>istisnadır</b>. Bir 4s elektronunu 3d\'ye taşı: 3d yarı dolu (d⁵) olunca daha kararlı.';
    else if(t.q>0&&eq(cnt,aufbau(E)))m='✘ Elektron sayısı doğru ama elektronları yanlış yerden çıkardın ("son giren ilk çıkar"). Katyonda elektronlar <b>en büyük n</b>\'den, yani önce <b>4s</b>\'den ayrılır; sonra 3d.';
    else{let msg2='';for(let i=0;i<SUBS.length&&!msg2;i++){if(cnt[i]<CAPL[SUBS[i][2]]){for(let j=i+1;j<SUBS.length;j++)if(cnt[j]>0&&!(t.z===24||t.z===29||t.q>0)){msg2='✘ <b>Aufbau ihlali:</b> '+SUBS[i][0]+' dolmadan '+SUBS[j][0]+'\'ye elektron koydun. Sıra: 1s 2s 2p 3s 3p 4s 3d 4p.';break;}}}
      m=msg2||'✘ Alt kabuklardaki elektron sayıları hedefle uyuşmuyor. Önce nötr atomun dizilimini yaz'+(t.q>0?', sonra en dış katmandan elektron çıkar':'')+'.';}}
  else{let h='';SUBS.forEach((s,i)=>{if(h)return;const o=ORB[s[2]];if(o===1)return;const e=cnt[i];const singles=AG.b[i].filter(v=>v==='↑'||v==='↓');const want=e<=o?e:2*o-e;if(singles.length!==want)h='✘ <b>Hund ihlali</b> ('+s[0]+'): boş orbital varken eşleştirme yaptın. Eş enerjili kutulara önce birer elektron koy.';else if(singles.length>1&&!singles.every(v=>v===singles[0]))h='✘ <b>Hund ihlali</b> ('+s[0]+'): tek elektronlar aynı spin yönünde (hepsi ↑) olmalı.';});
    if(h)m=h;else{AG.solved=true;if(!AG.shown)AG.s++;m='✔ <b>Doğru!</b> '+shortConf(tgt,true)+' · eşleşmemiş elektron: '+unpaired(tgt)+(AG.shown?' (çözüm gösterildiği için puan yok)':'')+(t.q>0?' · 4s önce boşaldı.':'')+(t.z===24?' · Cr istisnası: iki alt kabuk da yarı dolu.':'');}}
  $('#agOut').innerHTML=m;drawAG();}
function agShow(){if(AG.i>=AGT.length)return;const t=AGT[AG.i],tgt=ionConf(t.z,t.q);AG.shown=true;AG.b=SUBS.map((s,i)=>boxFill(s[2],tgt[i]));drawAG();$('#agOut').innerHTML='Çözüm: <b>'+shortConf(tgt,true)+'</b>. İncele, sonra "Sonraki →" ile devam et (bu tur puan getirmez).';}
$('#agCheck').onclick=agCheck;$('#agClear').onclick=()=>{if(AG.solved)return;AG.b=agEmpty();drawAG();$('#agOut').textContent='Temizlendi.';};
$('#agShow').onclick=agShow;
$('#agCore').onclick=()=>{if(AG.solved||AG.i>=AGT.length)return;const t=AGT[AG.i],E=t.z-t.q;const c=[[5,'[Ar]',18],[3,'[Ne]',10],[1,'[He]',2]].find(x=>E>x[2]);if(!c){$('#agOut').textContent='Bu taneciğin soy gaz kısaltması yok; kutuları kendin doldur.';return;}
  if(!AG.b)AG.b=agEmpty();for(let i=0;i<c[0];i++)AG.b[i]=AG.b[i].map(()=>'↑↓');drawAG();$('#agOut').innerHTML='<b>'+c[1]+'</b> kısmı yerleşti: '+fmtConf(aufbau(c[2]),true)+' ('+c[2]+' elektron). Kalan <b>'+(E-c[2])+'</b> elektronu sen yerleştir.';};$('#agNext').onclick=()=>{if(AG.i>=AGT.length)return;AG.i++;AG.b=null;AG.shown=false;AG.solved=false;AG.tries=0;drawAG();$('#agOut').textContent='Yeni hedef. Kutulara tıklayarak yerleştir.';};
$('#agReset').onclick=()=>{AG={i:0,s:0,shown:false,solved:false,tries:0,b:null};drawAG();$('#agOut').textContent='Kutulara tıklayarak başla.';};
/* --- Değerlik ve iyon dedektifi --- */
const DV=[
 ['₁₂Mg atomunun değerlik elektronu sayısı kaçtır?',['12','2','8','10'],1,'[Ne] 3s²: en dış katman n = 3\'te 2 elektron. 12 toplam elektron; 8 ve 10 iç katman sayılarıdır.'],
 ['₁₇Cl atomunun değerlik elektronu sayısı kaçtır?',['5','17','7','1'],2,'[Ne] 3s² 3p⁵: 2 + 5 = 7. 5 yalnız 3p; 1 eşleşmemiş elektron sayısıdır.'],
 ['₃₅Br atomunun değerlik elektronu sayısı kaçtır?',['17','7','5','25'],1,'[Ar] 4s² 3d¹⁰ 4p⁵: n = 4\'te 2 + 5 = 7. Dolu 3d¹⁰ iç katmandadır; 17 onu yanlışlıkla saymaktır.'],
 ['₃₂Ge atomunun değerlik elektronu sayısı kaçtır?',['2','14','32','4'],3,'[Ar] 4s² 3d¹⁰ 4p²: n = 4\'te 2 + 2 = 4. 2 yalnız 4s ya da yalnız 4p; 14, 3d\'yi de saymaktır.'],
 ['₂₆Fe²⁺ iyonunun dizilimi hangisidir?',['[Ar] 4s² 3d⁴','[Ar] 3d⁶','[Ar] 4s¹ 3d⁵','[Ar] 4s² 3d⁶'],1,'Fe [Ar] 4s² 3d⁶ → iki elektron 4s\'den ayrılır → [Ar] 3d⁶. 4s² 3d⁴ "son giren ilk çıkar" hatası; 4s² 3d⁶ nötr atomdur.'],
 ['₃₀Zn²⁺ iyonunun dizilimi hangisidir?',['[Ar] 3d¹⁰','[Ar] 4s² 3d⁸','[Ar] 4s² 3d¹⁰','[Ar] 4s¹ 3d⁹'],0,'Zn [Ar] 4s² 3d¹⁰ → 4s² ayrılır → [Ar] 3d¹⁰ (tam dolu, küresel simetrik). Çinkonun tek yaygın iyonu budur.'],
 ['₈O²⁻ iyonunun dizilimi hangisidir?',['1s² 2s² 2p⁴','1s² 2s² 2p²','1s² 2s² 2p⁶','1s² 2s² 2p⁶ 3s²'],2,'Anyon: 8 + 2 = 10 elektron, Aufbau ile eklenir → 1s² 2s² 2p⁶ = [Ne]. 2p² elektron çıkarmaktır (katyon gibi düşünmek).'],
 ['₂₀Ca²⁺ iyonunun dizilimi hangisidir?',['[Ar] 4s²','1s² 2s² 2p⁶ 3s² 3p⁶','[Ar] 3d²','1s² 2s² 2p⁶ 3s² 3p⁴'],1,'Ca [Ar] 4s² → 4s² ayrılır → [Ar] = 1s² 2s² 2p⁶ 3s² 3p⁶ (18 e). 3p⁴ elektronları 3p\'den almaktır.'],
 ['₇N atomunda temel hâlde kaç eşleşmemiş elektron vardır?',['1','3','5','0'],1,'2p³: [↑][↑][↑] → 3 (Hund). 5 değerlik elektronu sayısıdır; 1, Hund\'u unutup eşleştirmektir.'],
 ['₂₅Mn²⁺ iyonunda kaç eşleşmemiş elektron vardır?',['5','3','7','4'],0,'Mn [Ar] 4s² 3d⁵ → Mn²⁺ [Ar] 3d⁵ → beş d orbitalinde birer elektron: 5. 3, elektronları 3d\'den çıkarmanın sonucudur (4s² 3d³).']];
let DG={i:0,s:0};
function drawDV(){const box=$('#dvgame');if(DG.i>=DV.length){box.innerHTML='<div class="readout">Puan: '+DG.s+' / '+DV.length+(DG.s>=8?'. Harika, dizilimler oturmuş.':DG.s>=5?'. İyi; yanlışların geri bildirimlerini yeniden oku.':'. 3.6 ve 3.7\'yi yeniden çalış.')+'</div>';return;}const q=DV[DG.i];
  box.innerHTML='<div class="readout">'+(DG.i+1)+' / '+DV.length+' · Puan '+DG.s+'</div><div class="q"><div class="stem" style="font-size:19px">'+q[0]+'</div><div class="ctrl">'+q[1].map((b,j)=>'<button class="btn alt" data-dv="'+j+'">'+b+'</button>').join('')+'</div><div class="fb" id="dvFb"></div></div>';
  box.querySelectorAll('[data-dv]').forEach(b=>b.onclick=()=>{const ok=+b.dataset.dv===q[2];if(ok)DG.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-dv]').forEach(x=>x.disabled=true);$('#dvFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğru cevap: <b>'+q[1][q[2]]+'</b>. ')+q[3]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="dvNext">Sonraki →</button>';$('#dvNext').onclick=()=>{DG.i++;drawDV();};});}
$('#dvReset').onclick=()=>{DG={i:0,s:0};drawDV();};
"""

build({'TITLE':'Kimya 9 · Hafta 4 · Orbitaller ve Elektron Dizilimi','CRUMB':'Kimya · Ünite 1 Etkileşim · Atomdan Periyodik Tabloya · Hafta 4','SUBTITLE':'Katman, alt kabuk ve orbital; Aufbau, Pauli, Hund; 1-36 dizilim, değerlik ve iyonlar','PALETTE':PALETTES['kim'],'FOOT':'Fen Lisesi 9 · Kimya · Ünite 1 · Hafta 4','KEY':'ah9-kim-h04','PACKAGE':'Kimya 9 · Ünite 1 · Hafta 4 · Orbitaller ve elektron dizilimi','PAKET':'kim-h04','HAFTA':'4','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'drawOS();drawDZ();drawAG();drawDV();'},'kim-h04.html')
