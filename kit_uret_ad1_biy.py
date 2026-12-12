import json, math
from kit_build import build_ad, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---------- ikinci hesap: sayısal sonuçlar ----------
# S6: pilav, 200 hücre/mL, 30 dk'da bir bölünme, 2,5 saat
S6_dk=2.5*60; S6_n=S6_dk/30; S6_N=200*2**int(S6_n); S6_hata=200*2*int(S6_n)
assert S6_dk==150 and S6_n==5 and S6_N==6400 and S6_hata==2000 and 200*2**150!=S6_N

# S9: sınıflandırma tablosu mantığı (cins ⊂ familya ⊂ takım ⊂ sınıf)
T={'kurt':('Memeliler','Etçiller','Canidae','Canis'),'tilki':('Memeliler','Etçiller','Canidae','Vulpes'),
   'boz ayı':('Memeliler','Etçiller','Ursidae','Ursus'),'kızıl geyik':('Memeliler','Çift toynaklılar','Cervidae','Cervus')}
cins_fam={v[3]:v[2] for v in T.values()}; fam_tak={v[2]:v[1] for v in T.values()}
cakal_fam=cins_fam['Canis']; cakal_tak=fam_tak[cakal_fam]
assert cakal_fam=='Canidae' and cakal_tak=='Etçiller'
assert cakal_fam==T['tilki'][2]            # o0: tilkiyle aynı familya -> kesin
assert cakal_tak==T['boz ayı'][1]          # o3 ("boz ayıyla farklı takım") yanlış
# o1 (kurtla aynı tür) ve o2 (tilkiyle aynı cins: Canis != Vulpes) kesin değil/yanlış
assert T['tilki'][3]!='Canis'

# S10: grafik verisi (log10 N), antibiyotik 2. saatte, derişim sabit
G=[(0,3.0),(1,3.6),(2,4.2),(2.5,3.55),(3,2.9),(3.5,2.35),(4,2.0),(4.5,2.25),(5,2.6),(6,3.2),(7,3.8),(8,4.4),(9,5.0),(10,5.6)]
egim=(G[-1][1]-G[8][1])/(10-5)
assert abs(egim-0.6)<1e-9 and abs(10**egim-3.98)<0.01           # saatte ≈ 4 kat (2 bölünme)
assert abs(egim-(G[2][1]-G[0][1])/2)<1e-9                         # dirençliler aynı hızla çoğalıyor
assert min(G,key=lambda p:p[1])==(4,2.0)
# dip noktasındaki 10^2 hücrenin hepsi dirençli kabul edilirse t=0'da dirençli ≈ 10^(2-0.6*4)
dir0=10**(2.0-0.6*4); assert 0.3<dir0<1         # başlangıçta ≈ 1 dirençli hücre / 1000 hücre

def svg_s10():
    X=lambda t:44+t*29; Y=lambda v:208-(v-1)*34
    s=['<svg viewBox="0 0 352 248" role="img" aria-label="Bakteri sayısının zamanla değişimi grafiği" style="max-width:420px;font-family:inherit">']
    for v in range(1,7):
        s.append(f'<line x1="44" y1="{Y(v):.0f}" x2="{X(10):.0f}" y2="{Y(v):.0f}" style="stroke:var(--line);stroke-width:1"/>')
        s.append(f'<text x="38" y="{Y(v)+4:.0f}" text-anchor="end" font-size="12" style="fill:var(--ink)">10<tspan dy="-5" font-size="9">{v}</tspan></text>')
    for t in range(0,11,2):
        s.append(f'<text x="{X(t):.0f}" y="226" text-anchor="middle" font-size="12" style="fill:var(--ink)">{t}</text>')
    s.append(f'<line x1="44" y1="{Y(1):.0f}" x2="{X(10):.0f}" y2="{Y(1):.0f}" style="stroke:var(--ink);stroke-width:1.5"/>')
    s.append(f'<line x1="44" y1="{Y(1):.0f}" x2="44" y2="{Y(6.4):.0f}" style="stroke:var(--ink);stroke-width:1.5"/>')
    s.append(f'<line x1="{X(2):.0f}" y1="{Y(1):.0f}" x2="{X(2):.0f}" y2="{Y(6.2):.0f}" style="stroke:var(--gold);stroke-width:2;stroke-dasharray:5 4"/>')
    s.append(f'<text x="{X(2)+5:.0f}" y="{Y(5.6):.0f}" font-size="12" font-weight="700" style="fill:var(--gold)">antibiyotik eklendi (sonra sabit)</text>')
    pts=' '.join(f'{X(t):.1f},{Y(v):.1f}' for t,v in G)
    s.append(f'<polyline points="{pts}" style="fill:none;stroke:var(--navy2);stroke-width:3;stroke-linejoin:round"/>')
    for t,v in G:
        if t==int(t): s.append(f'<circle cx="{X(t):.1f}" cy="{Y(v):.1f}" r="3.2" style="fill:var(--navy2)"/>')
    s.append('<text x="196" y="244" text-anchor="middle" font-size="12" style="fill:var(--ink2)">zaman (saat)</text>')
    s.append('<text x="6" y="14" font-size="12" style="fill:var(--ink2)">hücre/mL (log ölçek)</text>')
    s.append('</svg>')
    return '<div class="svgwrap">'+''.join(s)+'</div>'

TB='style="max-width:520px"'

QUIZ_L=[
# ---------------- TEMEL ----------------
{"h":2,"lvl":"temel","tip":"hata bulma",
 "s":"Bir öğrenci okul gezisinde gördüğü iki çam ağacının adlarını <i>Pinus nigra</i> (karaçam) ve <i>Pinus sylvestris</i> (sarıçam) olarak not edip şöyle yorumluyor:<ol style=\"margin:6px 0 4px;padding-left:22px;font-weight:400\"><li>İki adın da ilk kelimesi (<i>Pinus</i>) cins adıdır.</li><li>Aynı cinsteki canlılar aynı familyada da yer alır.</li><li>Cins adları aynı olduğuna göre karaçam ile sarıçam aynı türdür.</li><li>Adlar italik yazılmış, cins adı büyük, tür belirteci küçük harfle başlamış; yazım kurallara uygundur.</li></ol>Öğrencinin hangi adımı hatalıdır?",
 "o":["3. adım: aynı cins adı aynı türü göstermez; tür belirteçleri (<i>nigra</i>, <i>sylvestris</i>) farklıdır",
      "2. adım: aynı cinsteki canlılar farklı familyalarda yer alabilir; kapsayıcılık yalnız aşağı doğru kesindir",
      "1. adım: iki kelimelik adda ilk kelime tür adı, ikinci kelime cins adıdır; <i>Pinus</i> tür adıdır",
      "4. adım: tür belirteci de cins adı gibi büyük harfle başlamalıdır; <i>Pinus Nigra</i> yazılmalıdır"],
 "a":0,"e":"Aynı cinsteki türler en yakın akrabalardır ama ayrı türlerdir (<i>Panthera leo</i> – <i>Panthera tigris</i> gibi). Çeldiriciler: 2. adım doğrudur; kapsayıcılık yukarı doğru kesindir (aynı cins → aynı familya), \"aynı takım → aynı familya\" hatasının tersine çevrilmiş hâli. 1. seçenek cins ile tür belirtecinin yerini karıştırır. 4. seçenek yazım kuralını bilmeyenin seçeneğidir; tür belirteci küçük harfle başlar."},
{"h":3,"lvl":"temel","tip":"yorumlama",
 "s":"Dört tek hücreli canlının bazı özellikleri tabloda verilmiştir (+ var, − yok).<table "+TB+"><tr><th>Canlı</th><th>Zarla çevrili çekirdek</th><th>Hücre duvarında peptidoglikan</th><th>DNA'ya bağlı histon</th></tr><tr><td>K</td><td>−</td><td>+</td><td>−</td></tr><tr><td>L</td><td>−</td><td>−</td><td>+</td></tr><tr><td>M</td><td>+</td><td>−</td><td>+</td></tr><tr><td>N</td><td>−</td><td>+</td><td>−</td></tr></table>Tabloya göre hangisi doğrudur?",
 "o":["K ile N aynı üst âlemdedir; L, ökaryotlara K'den daha yakın akrabadır",
      "K, L ve N prokaryot oldukları için aynı üst âlemdedir; M ise ökaryottur",
      "L ile M histon taşıdıkları için aynı üst âlemdedir; K ile N ayrı bir âlemdedir",
      "M prokaryottur, çünkü hücre duvarında peptidoglikan yoktur"],
 "a":0,"e":"Karar sırası: çekirdek var → Ökarya (M); yok + peptidoglikan → Bakteri (K, N); yok + peptidoglikan yok + histon → Arke (L). Arkeler, histon gibi moleküler özelliklerle ökaryotlara bakterilerden daha yakındır. Çeldiriciler: \"arke bir tür bakteridir\" hatası (K, L, N birlikte); histonu yalnız ökaryotlara özgü sanmak (L ve M aynı âlem); peptidoglikan yokluğunu prokaryotluk ölçütü sanmak (M'nin çekirdeği zarlıdır)."},
{"h":4,"lvl":"temel","tip":"transfer","tag":"bağlam",
 "s":"Bir öğrenci telefon kamerasına taktığı büyüteç merceğiyle gölet suyunu inceliyor. Gördüğü bir hücre sürekli biçim değiştiriyor, hücre zarından çıkıntılar uzatarak ilerliyor ve yoluna çıkan daha küçük bir hücreyi bu çıkıntılarla sarıp içine alıyor. Hücrenin içinde zarla çevrili bir çekirdek seçilebiliyor.<br>Bu canlı için hangisi doğrudur?",
 "o":["Kök ayaklı bir protisttir; yalancı ayakla hareket eder, besinini sarıp içine alır",
      "Sporlu bir protisttir; çevreye saldığı sporlarla yer değiştirir ve besin bulur",
      "Bir arkedir; hücre duvarı bulunmadığı için biçimini değiştirerek ilerleyebilir",
      "Silli bir protisttir; yüzeyindeki kısa uzantıları kürek gibi çırparak ilerler"],
 "a":0,"e":"Zarla çevrili çekirdek → ökaryot; biçim değiştiren çıkıntılar yalancı ayaktır (amip gibi kök ayaklılar) ve aynı çıkıntılarla besin sarılarak alınır. Çeldiriciler: \"sporlular sporla hareket eder\" hatası (sporluların hareket organeli yoktur); çekirdek zarını göz ardı edip prokaryot (arke) demek — üstelik çoğu arkenin de hücre duvarı vardır; sil ise sabit biçimli hücrede çok sayıda kısa, düzenli çırpan uzantıdır, biçim değiştiren çıkıntı değildir."},
# ---------------- ORTA ----------------
{"h":1,"lvl":"orta","tip":"yorumlama","tag":"bağlam",
 "s":"Bir öğrenci evde dört bardağa aynı miktarda süt koyuyor; bazılarına bir kaşık yoğurt ekleyip bardakları farklı sıcaklıklarda bekletiyor. Başlangıçta tüm bardaklarda pH 6,6'dır.<table "+TB+"><tr><th>Bardak</th><th>Eklenen</th><th>Sıcaklık</th><th>6 saat sonra pH</th></tr><tr><td>1</td><td>1 kaşık yoğurt</td><td>43 °C</td><td>4,6</td></tr><tr><td>2</td><td>—</td><td>43 °C</td><td>6,6</td></tr><tr><td>3</td><td>1 kaşık yoğurt</td><td>4 °C</td><td>6,5</td></tr><tr><td>4</td><td>—</td><td>4 °C</td><td>6,6</td></tr></table><b>Bilgi:</b> pH düştükçe ortam asitleşir.<br>Bu verilerle desteklenen sonuç hangisidir?",
 "o":["Asitleşmeye yoğurttaki canlılar yol açar; etkinlikleri 43 °C'de 4 °C'dekinden çok fazladır",
      "Sıcaklık tek başına sütü asitleştirir; yoğurt eklemek bu etkiyi yalnızca biraz hızlandırır",
      "Yoğurttaki canlılar 4 °C'de ölür; bu yüzden 3. bardakta asitleşme neredeyse hiç olmamıştır",
      "4. bardak gereksizdir, çünkü içinde hiçbir değişiklik olmamış ve sonuç bilgisi vermemiştir"],
 "a":0,"e":"Yalnız bir değişkeni farklı bardaklar karşılaştırılır: 1–2 (yalnız yoğurt farklı) asitleşmenin yoğurttaki canlılardan geldiğini, 1–3 (yalnız sıcaklık farklı) etkinliğin sıcaklığa bağlı olduğunu gösterir. Çeldiriciler: 2–4 karşılaştırmasında sıcaklık tek başına pH'ı değiştirmemiştir; 3. bardakta pH biraz düşmüştür, \"ölür\" demek verinin desteklemediği bir genellemedir (soğukta yalnız yavaşlar); 4. bardak kontrol grubudur, \"değişmedi\" bilgisi karşılaştırmanın kendisidir (kontrol grubunu gereksiz sayma hatası)."},
{"h":2,"lvl":"orta","tip":"transfer",
 "s":"<b>Bilgi:</b> Köstebek toprak altında yaşayan bir memelidir; kürek gibi geniş ön bacağında üst kol, ön kol, bilek ve parmak kemikleri bulunur. Danaburnu toprak kazan bir böcektir; onun da ön bacakları kürek gibi geniştir ama kemik içermez, dıştan sert bir kabukla desteklenir.<br>Bu iki canlının ön bacakları ve insan kolu için hangisi doğrudur?",
 "o":["Köstebek ve danaburnu ön bacakları analog, köstebek ön bacağı ile insan kolu homologdur",
      "Köstebek ve danaburnu ön bacakları homologdur; benzer biçimleri ortak bir atadan geldiklerini gösterir",
      "Köstebek ön bacağı ile insan kolu analogdur, çünkü biri kazmaya, öteki tutmaya yarar",
      "Köstebek ile danaburnu, ikisi de toprak kazdığı için aynı takımda sınıflandırılmalıdır"],
 "a":0,"e":"Homoloji kemik planına ve kökene, analoji yalnız işleve bakar: köstebek ve insan aynı kemik planını (memeli ön üyesi) taşır; danaburnunun bacağı aynı işi kemiksiz bir yapıyla görür (yakınsak evrim). Çeldiriciler: \"benzer görünen = akraba\" hatası; işlev farklı diye analog demek (analog için köken farklı olmalı); işlevi ölçüt alan yapay sınıflandırma."},
{"h":3,"lvl":"orta","tip":"hata bulma","tag":"bağlam",
 "s":"<b>Bilgi:</b> <i>Bacillus cereus</i> pirinçte bulunabilen ve endospor oluşturan bir bakteridir.<br>Pişirildikten sonra oda sıcaklığında bırakılan pilavla ilgili bir öğrencinin çözümü:<ol style=\"margin:6px 0 4px;padding-left:22px;font-weight:400\"><li>Pirinçteki <i>B. cereus</i> endosporları pişirme sıcaklığına (100 °C) dayanır.</li><li>Pilav ılıyınca sporlar çimlenir ve aktif hücrelere dönüşür.</li><li>Bir gramda 200 aktif hücre varsa ve hücreler 30 dakikada bir bölünürse, 2,5 saatte 150 / 30 = 5 bölünme olur; hücre sayısı 200 × 2 × 5 = 2 000 olur.</li><li>Bu yüzden pişmiş pilav uzun süre oda sıcaklığında bekletilmemeli, çabuk soğutulup buzdolabına konmalıdır.</li></ol>Bu çözümdeki hata ve doğrusu hangisidir?",
 "o":["3. adım: her bölünmede sayı iki katına çıkar; 200 × 2⁵ = 6 400 hücre olur",
      "1. adım: 100 °C endosporları da öldürür; pilavda canlı bakteri kalmaz",
      "2. adım: çimlenen her spor iki hücre verir; başlangıç sayısı önce iki katına çıkarılmalıdır",
      "3. adım: bölünme sayısı süreye eşittir; hesapta n = 150 alınmalıdır"],
 "a":0,"e":"Sayı her bölünmede ikiyle çarpılır: N = N₀ · 2ⁿ = 200 · 2⁵ = 6 400; öğrenci 2ⁿ yerine 2 · n hesaplamış. Çeldiriciler: endosporların 100 °C'ye dayandığını unutmak (121 °C basınçlı buhar gerekir); endosporu üreme sanmak (bir hücre bir spor, bir spor bir hücre; sayı artmaz); n'yi bölünme sayısı yerine süre sanmak."},
{"h":4,"lvl":"orta","tip":"çok adım","tag":"bağlam",
 "s":"<b>Bilgi:</b> Penisilin, hücre duvarındaki peptidoglikanın yapımını engelleyerek etki eder.<br>Kocaeli'deki bir atık su arıtma tesisinin oksijensiz çamur tankında biyogaz (metan) üretiliyor. Metan üretimi azalınca bir görevli, tanka penisilin eklemeyi öneriyor.<br>Penisilinin metanı üreten canlılara <b>doğrudan</b> etkisi için hangisi doğrudur?",
 "o":["Metanı arkeler üretir; peptidoglikanları olmadığı için penisilin onları doğrudan öldürmez",
      "Metanı bakteriler üretir; penisilin onları öldürür ve tanktaki metan üretimi tamamen durur",
      "Penisilin metan üreten canlıları dirençli hâle getirir; bu yüzden ilacın etkisi kısa sürer",
      "Metan üreten canlılar yalnız kaynar su gibi aşırı ortamlarda yaşar; tankta zaten bulunmazlar"],
 "a":0,"e":"İki adım: (1) metan üretimi yalnız arkelerde (metanojenler) görülür (H4); (2) penisilinin hedefi peptidoglikandır ve arkelerde yoktur (H3). Çeldiriciler: arkeyi \"bir tür bakteri\" saymak; \"antibiyotik direnç yaratır\" hatası (ilaç direnç oluşturmaz; üstelik burada hedef hiç yok); \"arkeler yalnız aşırı ortamda yaşar\" hatası (oksijensiz çamur, bataklık, işkembe metanojenlerin olağan ortamıdır)."},
{"h":1,"lvl":"orta","tip":"hata bulma",
 "s":"Bir öğrenci \"Mavi ışık, tere tohumlarının çimlenmesini hızlandırır.\" hipotezini sınıyor:<ol style=\"margin:6px 0 4px;padding-left:22px;font-weight:400\"><li>A grubu: 20 tohum, mavi LED altında, oda sıcaklığında (22 °C).</li><li>B grubu: 20 tohum, karanlık bir dolapta, kalorifer peteği yanında (28 °C).</li><li>Tohumların hepsi aynı paketten; aynı pamuk, her güne aynı miktarda su.</li><li>B grubu daha önce çimlendi; öğrenci \"mavi ışık çimlenmeyi yavaşlatır\" sonucuna varıyor.</li></ol>Bu çalışmadaki temel hata hangisidir?",
 "o":["Gruplar ışığın yanında sıcaklık bakımından da farklıdır; fark ışığa bağlanamaz",
      "Hipotez yalnızca bir tahmin olduğundan deneyle sınanamaz; önce bir teori kurulmalıydı",
      "Karanlıktaki grup kontrol grubu olamaz; iki grup da mavi ışık almalıydı",
      "Çimlenme süresi bağımsız değişkendir; deney boyunca sabit tutulmalıydı"],
 "a":0,"e":"Kontrollü deneyde yalnız bir değişken (ışık) farklı olmalıdır; burada sıcaklık da farklıdır, B'nin erken çimlenmesi sıcaklıktan olabilir. Çeldiriciler: \"hipotez = tahmin\" yanılgısı (hipotez sınanabilir, gerekçeli bir öneridir); kontrol grubunun işlevini yanlış anlamak (iki grup da mavi ışık alırsa karşılaştırma kalmaz); bağımsız ile bağımlı değişkeni karıştırmak (çimlenme süresi ölçülen, yani bağımlı değişkendir)."},
{"h":2,"lvl":"orta","tip":"yorumlama",
 "s":"Bazı memelilerin sınıflandırma birimleri tabloda verilmiştir. Çakal için yalnız cins adı bilinmektedir.<table "+TB+"><tr><th>Canlı</th><th>Takım</th><th>Familya</th><th>Cins</th></tr><tr><td>Kurt</td><td>Etçiller</td><td>Canidae</td><td><i>Canis</i></td></tr><tr><td>Tilki</td><td>Etçiller</td><td>Canidae</td><td><i>Vulpes</i></td></tr><tr><td>Boz ayı</td><td>Etçiller</td><td>Ursidae</td><td><i>Ursus</i></td></tr><tr><td>Kızıl geyik</td><td>Çift toynaklılar</td><td>Cervidae</td><td><i>Cervus</i></td></tr><tr><td>Çakal</td><td>?</td><td>?</td><td><i>Canis</i></td></tr></table>Tabloya göre çakal için hangisi <b>kesinlikle</b> söylenebilir?",
 "o":["Tilkiyle aynı familyada, boz ayıyla aynı takımdadır",
      "Kurtla aynı türdür",
      "Tilkiyle aynı cinstedir",
      "Boz ayıyla farklı familyada olduğu için farklı takımdadır"],
 "a":0,"e":"Kapsayıcılık yukarı doğru kesindir: çakal kurtla aynı cinste (<i>Canis</i>) → aynı familya (Canidae) → aynı takım (Etçiller). Tilki de Canidae'de, boz ayı da Etçiller takımındadır. Çeldiriciler: \"aynı cins = aynı tür\" hatası; aynı familyadan aynı cinse inmek (tilki <i>Vulpes</i>); farklı familyadan farklı takım çıkarmak (aşağıdan yukarı doğru farklılık kesin değildir)."},
# ---------------- FEN LİSESİ ----------------
{"h":3,"lvl":"fen","tip":"yorumlama",
 "s":"Bir bakteri kültürüne 2. saatte bir antibiyotik ekleniyor; antibiyotik derişimi deney sonuna kadar sabit tutuluyor. Grafikte 1 mL'deki canlı bakteri sayısı logaritmik ölçekte (her yatay çizgi 10 kat) verilmiştir."+svg_s10()+"Grafiğin en uygun yorumu hangisidir?",
 "o":["Düşüş duyarlı hücrelerin ölümünü, 4. saatten sonraki artış antibiyotiğe rağmen çoğalan dirençli hücreleri gösterir",
      "Antibiyotik, 4. saate kadar hayatta kalan hücrelerde direnç mutasyonları oluşturmuştur; artış bu yeni mutantlardan kaynaklanır",
      "4. saatten sonra hücreler endospor oluşturmuş, antibiyotiğe dayanıklı bu sporlarla çoğalmıştır",
      "Antibiyotik 4. saatte etkisini yitirmiştir; 10. saatteki hücreler başlangıçtakiler kadar antibiyotiğe duyarlıdır"],
 "a":0,"e":"Derişim sabitken sayı yeniden artıyorsa çoğalanlar antibiyotiğe rağmen bölünebilen dirençli hücrelerdir: direnç önceden, rastgele vardı; ilaç duyarlıları eleyerek dirençlileri seçti. Artışın eğimi (saatte ≈ 4 kat) 0–2. saatlerdekiyle aynıdır; dipteki ≈ 100 hücre geriye doğru hesaplanırsa başlangıçta 1 000 hücrede yalnız ≈ 1 dirençli hücre olduğu anlaşılır. Çeldiriciler: \"antibiyotik direnç yaratır\" hatası; endosporu üreme sanmak; soru kökündeki \"derişim sabit\" bilgisini göz ardı edip seçilimi görmemek."},
{"h":1,"lvl":"fen","tip":"çok adım",
 "s":"Bir araştırmacı şu hipotezi ileri sürüyor: \"Sıcaklığı 80 °C'nin üstünde olan ortamlarda yaşayan bütün prokaryotlar arkedir.\"<br>Aşağıdaki gözlemlerden hangisi bu hipotezi <b>yanlışlar</b>?",
 "o":["85 °C'lik bir kaplıcada çoğalan, hücre duvarında peptidoglikan bulunan bir prokaryotun bulunması",
      "95 °C'de yaşayan, peptidoglikansız ve histonlu yirmi yeni prokaryot türünün daha bulunması",
      "15 °C'lik okyanus suyunda yaşayan ve metan üretmeyen bir arke türünün bulunması",
      "Hipotezin yüzlerce gözlemle desteklenip yasaya dönüşmesi; böylece artık yanlışlanamaz hâle gelmesi"],
 "a":0,"e":"Genel bir önermeyi tek bir karşı örnek yanlışlar (H1); peptidoglikan varlığı canlının bakteri olduğunu gösterir (H3–H4), yani 80 °C üstünde yaşayan bir bakteri hipotezi çürütür. Çeldiriciler: destekleyici gözlem sayısını kanıt sanmak (yirmi arke hipotezi doğrulamaz, yalnız destekler); hipotezin tersini sınamak (\"bütün arkeler sıcakta yaşar\" denmedi; \"arkeler yalnız aşırı ortamda yaşar\" yanılgısı); bilimsel bilginin değişmez olduğunu sanmak (yasalar ve teoriler de yeni kanıtla düzeltilebilir)."},
{"h":4,"lvl":"fen","tip":"çok adım",
 "s":"<b>Bilgi:</b> Sıtmalı bir insanın kanında, alyuvar evresindeki parazitlerin bir kısmı gametositlere dönüşür. Bazı ilaçlar yalnız gametositleri öldürür; hastanın ateş nöbetlerini durdurmaz.<br>Böyle bir ilacın, alyuvar evresine etkili ilaçla birlikte bir bölgedeki tüm hastalara verilmesi, bölgedeki yeni vakaları neden azaltır?",
 "o":["Döllenme sivrisinekte olur; gametosit kalmayınca kan emen sivrisinekte yeni sporozoit oluşamaz",
      "Gametositler insan karaciğerinde döllenerek sporozoit oluşturur; ilaç insanda yeni sporozoit oluşumunu durdurur",
      "İlaç kana geçip kan emen sivrisinekleri öldürür; sıtmanın etkeni sivrisinek olduğundan hastalık yok olur",
      "Ateş nöbetlerini gametositlerin alyuvarları aynı anda patlatması başlatır; ilaç nöbetleri önleyerek bulaşmayı keser"],
 "a":0,"e":"İnsanda yalnız eşeysiz çoğalma ve gametosit oluşumu olur; eşeyli üreme (döllenme) dişi <i>Anopheles</i>'in midesinde gerçekleşir. Gametositler yok olunca sivrisinek enfekte olmaz, döngü insandan sivrisineğe geçişte kırılır. Çeldiriciler: konakları karıştırmak (eşeyli evreyi insana koymak); \"sıtmayı sivrisinek yapar\" hatası (sivrisinek vektördür, etken <i>Plasmodium</i>'dur); nöbet nedenini yanlış evreye bağlamak — nöbeti merozoitlerin alyuvarları patlatması başlatır, üstelik Bilgi ilacın nöbeti durdurmadığını söylüyor."},
{"h":4,"lvl":"fen","tip":"transfer",
 "s":"<b>Bilgi:</b> Afrika uyku hastalığının etkeni <i>Trypanosoma brucei</i>'dir. Çeçe sineği etkeni, hasta bir insanın ya da hayvanın kanını emerken alır; sonra ısırdığı başka bir insana bulaştırır. Etken kan sıvısında tek uzun kamçısını dalgalandırarak yüzer; hücresinde zarla çevrili çekirdek vardır.<br>Bu hastalıkla ilgili hangisi doğrudur?",
 "o":["Etken kamçılı bir protisttir, sinek yalnız taşıyıcıdır; peptidoglikanı olmadığından penisilin etkisizdir",
      "Etken sporlu bir protisttir, çünkü sıtma etkeni gibi kan emen bir böcekle taşınır",
      "Hastalığın etkeni çeçe sineğidir; sinekler yok edilirse hasta insanlar kendiliğinden iyileşir",
      "Etken bir bakteridir; kan sıvısında kamçıyla yüzdüğü için penisilinle kolayca tedavi edilir"],
 "a":0,"e":"Zarlı çekirdek → ökaryot; kamçıyla hareket → kamçılı protist; peptidoglikan yalnız bakterilerde bulunduğu için penisilinin hedefi yoktur. Sinek vektördür: sinekle mücadele yeni bulaşmayı azaltır ama hastadaki parazitleri yok etmez. Çeldiriciler: protist grubunu hareket yerine bulaşma yoluna göre belirlemek (\"sporlular\" hatası; sporluların hareket organeli yoktur); vektörü etken sanmak (\"sıtmayı sivrisinek yapar\" hatasının benzeri); kamçılı her hücreyi bakteri sayıp antibiyotik önermek (çekirdek zarı bilgisini göz ardı etmek)."},
# ---------------- AÇIK UÇLU ----------------
{"h":2,"lvl":"fen","tip":"çok adım","open":True,"tag":"bağlam",
 "s":"İzmit Körfezi'nin dibindeki oksijensiz çamurdan yeni bir tek hücreli izole ediliyor. Hücre çubuk biçimli ve çekirdeksiz; mikroskopta bilinen bir basil türüne (bakteri) çok benziyor. Kültürde metan gazı açığa çıkıyor.<br>(a) Bu canlının bakteri mi arke mi olduğuna mikroskop görüntüsüyle karar verilemez. Nedenini yapay ve doğal sınıflandırma kavramlarıyla açıkla.<br>(b) Kararı verdirecek en az iki laboratuvar bulgusu yaz; her bulgunun hangi sonucunun hangi üst âleme işaret ettiğini belirt.<br>(c) Biyolojik tür tanımı bu canlıya neden doğrudan uygulanamaz? Tür ayrımı nasıl yapılır?",
 "ans":"Toplam 10 puan. (a) 3 puan: Biçim ve büyüklük dış görünüşe dayanan (yapay) ölçütlerdir; bakteri ve arke mikroskopta aynı görünür (ikisi de prokaryot, kok/basil biçimleri ortak). Doğal sınıflandırma akrabalığa bakar; Woese'un ayrımı rRNA dizisi gibi moleküler kanıta dayanır. (Yalnız 'mikroskop yetmez' deyip gerekçe yoksa 1 puan.) (b) 4 puan, her doğru bulgu-yorum çifti 2 puan: hücre duvarında peptidoglikan var → bakteri, yok → arke; DNA'ya bağlı histon var → arke; zar lipitleri eter bağlı → arke, ester → bakteri; 16S rRNA dizisi arkelerle benzer → arke; streptomisine duyarsız → arke. Metan üretimi yalnız arkelerde görüldüğü için güçlü ipucu olarak kabul edilir (yalnız metanı yazıp başka bulgu vermeyen 2 puan alır). 'Sıcakta yaşıyor/aşırı ortam' bulgu olarak kabul edilmez. (c) 3 puan: Tanım doğal koşullarda çiftleşip verimli döl vermeye dayanır; prokaryotlar eşeysiz (ikiye bölünerek) ürediği için çiftleşme ölçütü işlemez (2 puan). Tür ayrımı 16S rRNA geni benzerliği (yaklaşık %97-98 eşik) ve biyokimyasal özelliklerle yapılır (1 puan). Beklenen sonuç: büyük olasılıkla metanojen bir arke."},
{"h":1,"lvl":"fen","tip":"transfer","open":True,"tag":"bağlam",
 "s":"Bir öğrenci \"Mutfaktaki kesme tahtasını sirkeyle silmek, üzerindeki bakteri sayısını azaltır.\" iddiasını sınamak istiyor. Elinde steril pamuklu çubuklar, besiyerli petri kapları ve 37 °C'ye ayarlı bir etüv var.<br><b>Bilgi:</b> Petri kabında gözle görülen her koloni (nokta), başlangıçta tek bir bakteriden çoğalmıştır; koloniler sayılarak yüzeydeki bakteri sayısı karşılaştırılabilir.<br>(a) Sınanabilir bir hipotez yaz.<br>(b) Bağımsız ve bağımlı değişkeni, en az üç sabit tutulacak değişkeni ve kontrol grubunu belirt.<br>(c) Sonuç hipotezi desteklemezse ne yapmalısın? Tek deney yeterli midir?<br>(d) Sirkeyle silinen bölgeden alınan örnekte bile birkaç koloni çıkıyor. Endospor kavramını kullanarak olası bir açıklama yap.",
 "ans":"Toplam 10 puan. (a) 2 puan: Sınanabilir, ölçülebilir ve yönü belli bir önerme; ör. 'Sirkeyle silinen tahta bölgesinden alınan örnekte, suyla silinen bölgeye göre daha az koloni oluşur.' (Soru cümlesi ya da ölçülemeyen ifade: 0.) (b) 4 puan: bağımsız değişken: silme sıvısı (sirke / su / hiç silmeme) 1 puan; bağımlı değişken: petri kabındaki koloni sayısı 1 puan; sabitler (en az üçü, 1 puan): tahtanın aynı bölgesi/aynı büyüklükte alan, silme süresi ve sayısı, örnek alma biçimi, besiyeri, etüv sıcaklığı ve bekleme süresi; kontrol grubu 1 puan: suyla silinen ya da hiç silinmeyen bölge (her koşul için birden çok petri kabı/tekrar). (c) 2 puan: Hipotez reddedilir ya da yeniden düzenlenir (ör. sirke derişimi/süre değiştirilir); sonuç gizlenmez, olduğu gibi raporlanır (dürüstlük). Tek deney yetmez; deney tekrarlanmalı, başkalarınca da tekrarlanabilir olmalı. (d) 2 puan: Bazı bakteriler endospor oluşturur; endospor olumsuz koşullara (asit, kuruma, ısı) dayanıklı, uyku hâlindeki yapıdır ve sirke onu öldürmeyebilir; besiyerinde uygun koşulda çimlenip aktif hücreye döner, bölünerek koloni oluşturur. 'Spor ürer/çoğalır' ifadesi puan kırdırır (endospor üreme değildir). Silmenin her bölgeye ulaşmaması ya da dirençli hücreler de ek açıklama olarak kabul edilir."},
]

# ---------- biçim denetimleri ----------
mc=[q for q in QUIZ_L if not q.get('open')]; op=[q for q in QUIZ_L if q.get('open')]
assert len(QUIZ_L)==15 and len(mc)==13 and len(op)==2
from collections import Counter
assert Counter(q['lvl'] for q in mc)=={'temel':3,'orta':6,'fen':4}
assert all(q['lvl']=='fen' for q in op) and QUIZ_L[-2:]==op
order={'temel':0,'orta':1,'fen':2}; assert [order[q['lvl']] for q in mc]==sorted(order[q['lvl']] for q in mc)
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc)
tc=Counter(q['tip'] for q in mc); assert all(tc[t]>=3 for t in ['transfer','çok adım','yorumlama','hata bulma']),tc
hc=Counter(q['h'] for q in mc); assert set(hc)=={1,2,3,4} and max(hc.values())-min(hc.values())<=1,hc
assert sum(1 for q in mc if q.get('tag')=='bağlam')>=3
import re as _re
_L=lambda s:len(_re.sub('<[^>]+>','',s))
_uzun=[i+1 for i,q in enumerate(mc) if _L(q['o'][0])>max(_L(x) for x in q['o'][1:])]
assert len(_uzun)<=4,('doğru seçenek en uzun',_uzun)
assert all(_L(q['o'][0])<=1.30*max(_L(x) for x in q['o'][1:]) for q in mc),'doğru seçenek >%30 uzun'
print('doğru seçeneğin en uzun olduğu ÇS:',_uzun)
assert '6 400' in mc[5]['o'][0] and '2 000' in mc[5]['s']
print('ÇS hafta',dict(sorted(hc.items())),'tip',dict(tc),'bağlam',sum(1 for q in mc if q.get('tag')))

KAPSAM=[{'h':1,'konu':'Yaşam · bilimin doğası','dosya':'biy-h01.html','key':'ah9-biy-h01'},
        {'h':2,'konu':'Canlıların sınıflandırılması','dosya':'biy-h02.html','key':'ah9-biy-h02'},
        {'h':3,'konu':'Üç üst âlem ve bakteriler','dosya':'biy-h03.html','key':'ah9-biy-h03'},
        {'h':4,'konu':'Arkeler ve protistler','dosya':'biy-h04.html','key':'ah9-biy-h04'}]

build_ad({'TITLE':'Biyoloji 9 · Ara Değerlendirme 1 (H1–4)',
 'CRUMB':'Biyoloji · Ara Değerlendirme 1',
 'SUBTITLE':'Yaşam ve Organizasyon: bilimin doğası, sınıflandırma, bakteriler, arkeler ve protistler',
 'LEAD':'Bu sınav ilk dört haftada öğrendiklerini yeni durumlarda kullanabildiğini ölçer: bir deneyin doğru sonucunu seçmek, bir canlıyı ayırt edici özelliklerinden üst âlemine ve grubuna yerleştirmek, bir tablo ya da grafiği yorumlamak ve bir çözümdeki kavram yanılgısını bulmak. Ezber değil, gerekçe önemli.',
 'PALETTE':PALETTES['biy'],
 'FOOT':'Fen Lisesi 9 · Biyoloji · Ara Değerlendirme 1',
 'KEY':'ah9-biy-ad1','PAKET':'biy-ad1','HAFTA':'4','SURE':'40','DERS':'Biyoloji',
 'PACKAGE':'Biyoloji 9 · Ara Değerlendirme 1 · H1–4',
 'KAPSAM':J(KAPSAM),
 'QUIZ':'const QUIZ='+J(QUIZ_L)+';',
 'SIMJS':'','INIT':''},'biy-ad1.html')
