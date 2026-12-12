import json
from kit_build import build_ad, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)

# ---------- statik SVG yardımcıları (id yok: "cevaplarına bak" ekranında soru gövdesi ikinci kez basılır) ----------
def arrow(x1,y1,x2,y2,col,w=3.5,head=11):
    import math
    dx,dy=x2-x1,y2-y1;L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
    bx,by=x2-ux*head,y2-uy*head;px,py=-uy*head*0.5,ux*head*0.5
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" style="stroke:{col};stroke-width:{w};stroke-linecap:round"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" style="fill:{col}"/>')
def txt(x,y,s,col='var(--ink)',size=16,anchor='middle',bold=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="fill:{col};font-size:{size}px;font-family:inherit{";font-weight:700" if bold else ""}">{s}</text>'

def svg_grid():
    C=28;X0,Y0=18,16;NX,NY=13,5
    gx=lambda x:X0+x*C; gy=lambda y:Y0+(NY-y)*C
    p=[]
    for i in range(NX+1):p.append(f'<line x1="{gx(i)}" y1="{gy(0)}" x2="{gx(i)}" y2="{gy(NY)}" style="stroke:var(--line);stroke-width:1"/>')
    for j in range(NY+1):p.append(f'<line x1="{gx(0)}" y1="{gy(j)}" x2="{gx(NX)}" y2="{gy(j)}" style="stroke:var(--line);stroke-width:1"/>')
    V=[('a⃗',(1,1),(4,3),'var(--navy2)'),('b⃗',(7,1),(6,4),'var(--gold)'),('c⃗',(12,1),(10,3),'var(--ok)')]
    for name,(x1,y1),(x2,y2),col in V:
        p.append(f'<circle cx="{gx(x1)}" cy="{gy(y1)}" r="3.5" style="fill:{col}"/>')
        p.append(arrow(gx(x1),gy(y1),gx(x2),gy(y2),col))
    for (lx,ly,ch,col) in [(gx(2.2),gy(2.6),'a','var(--navy2)'),(gx(7.15),gy(3.0),'b','var(--gold)'),(gx(11.45),gy(2.55),'c','var(--ok)')]:
        p.append(txt(lx,ly,ch,col,20,bold=True)); p.append(arrow(lx-6,ly-17,lx+7,ly-17,col,w=1.6,head=5))
    # yön gülü
    p.append(arrow(gx(13)+10,gy(5)+40,gx(13)+10,gy(5)+12,'var(--ink2)',w=2,head=7))
    p.append(txt(gx(13)+10,gy(5)+8,'K','var(--ink2)',12))
    return ('<div class="svgwrap" style="max-width:420px;margin:8px 0"><svg viewBox="0 0 420 180" role="img" '
            'aria-label="Kareli ızgarada üç vektör: a 3 birim doğu 2 birim kuzey; b 1 birim batı 3 birim kuzey; c 2 birim batı 2 birim kuzey">'
            +''.join(p)+'</svg></div>')

def svg_drone():
    p=[]
    # kıyı / hedef çizgisi
    p.append('<line x1="150" y1="150" x2="150" y2="30" style="stroke:var(--ink2);stroke-width:2;stroke-dasharray:6 5"/>')
    p.append(txt(160,40,'istenen yol: kuzey','var(--ink2)',13,'start'))
    p.append('<circle cx="150" cy="150" r="5" style="fill:var(--navy2)"/>')
    p.append(txt(150,172,'drone','var(--ink)',13))
    p.append(arrow(30,95,110,95,'var(--gold)',w=4))
    p.append(txt(70,84,'rüzgâr 6 m/s','var(--gold)',13))
    # pusula
    p.append(arrow(315,90,315,50,'var(--ink2)',w=2,head=7)); p.append(txt(315,44,'K','var(--ink2)',12))
    p.append(arrow(315,90,345,90,'var(--ink2)',w=2,head=7)); p.append(txt(355,94,'D','var(--ink2)',12))
    return ('<div class="svgwrap" style="max-width:380px;margin:8px 0"><svg viewBox="0 0 370 180" role="img" '
            'aria-label="Drone başlangıç noktası; istenen yol tam kuzeye; rüzgâr doğuya 6 m/s">'+''.join(p)+'</svg></div>')

TEL_TABLE=('<table style="max-width:420px"><tr><th>Özellik</th><th>Değer</th></tr>'
 '<tr><td>Ekran köşegeni</td><td>6,1 inç</td></tr><tr><td>Kütle</td><td>172 g</td></tr>'
 '<tr><td>Pil kapasitesi</td><td>4 000 mAh</td></tr><tr><td>İşlemci frekansı</td><td>3,2 GHz</td></tr>'
 '<tr><td>Hızlı şarj akımı</td><td>3 A</td></tr><tr><td>Çalışma sıcaklığı</td><td>0 – 35 °C</td></tr></table>')

KURYE_TABLE=('<table style="max-width:420px"><tr><th>Zaman t (s)</th><th>0</th><th>100</th><th>250</th><th>400</th></tr>'
 '<tr><td>Konum x (m)</td><td>0</td><td>+600</td><td>−300</td><td>−200</td></tr></table>')

OL=lambda *items:'<ol style="margin:6px 0;padding-left:22px;font-weight:400">'+''.join(f'<li>{i}</li>' for i in items)+'</ol>'

QUIZ_L=[
# ---------------- TEMEL ----------------
{"s":'<b>Bilgi:</b> Mikrodalga fırında <i>magnetron</i> denen parça, elektrik enerjisini elektromanyetik dalgaya dönüştürür. Bu dalgalar yemekteki su moleküllerini hızla titreştirir; moleküllerin enerjisi artar ve yemek ısınır, ısı yemeğin içine iletimle yayılır.<br>Mikrodalga fırının yemeği ısıtma işlevini açıklamak için birlikte gereken iki alt dal hangisidir?',
 "o":['Elektrik ve manyetizma ile termodinamik','Yalnız termodinamik; çünkü sonuç ısınmadır','Nükleer fizik ile optik; çünkü cihaz "ışınım" yapar','Akustik ile mekanik; çünkü moleküller titreşir'],"a":0,
 "e":'Dalganın üretilmesi ve yayılması elektrik ve manyetizmanın, enerjinin ısıya dönüşüp yemeğe yayılması termodinamiğin konusudur. "Yalnız termodinamik" bir teknolojiyi tek alt dala kilitleme hatasıdır. "Işınım" her zaman radyoaktivite demek değildir; mikrodalga elektromanyetik dalgadır, çekirdekle ilgisi yoktur. Her titreşim ses değildir; burada ses üretilmiyor.',
 "h":1,"lvl":'temel',"tip":'transfer',"tag":'bağlam'},
{"s":'Bir öğrenci vektörlerle ilgili şu notları almış:'+OL('Eşit vektörlerin büyüklüğü, doğrultusu ve yönü aynıdır; başlangıç noktaları farklı olabilir.','Zıt vektörlerin büyüklüğü ve doğrultusu aynı, yönleri terstir.','Doğu ile batı farklı doğrultulardır.','−a⃗ vektörünün büyüklüğü a⃗ vektörünün büyüklüğüne eşittir.')+'Hangi not yanlıştır ve neden?',
 "o":['III; doğu ve batı aynı doğrultunun (doğu-batı) iki zıt yönüdür','I; başlangıç noktaları farklı olan vektörler eşit olamaz','IV; −a⃗ vektörünün büyüklüğü negatiftir','II; zıt vektörlerin doğrultuları da birbirinin tersidir'],"a":0,
 "e":'Yatay doğu-batı çizgisi tek bir doğrultudur; doğu ve batı bu doğrultu üzerindeki iki yöndür. I doğrudur: vektör paralel taşınınca değişmez. IV doğrudur: büyüklük asla negatif olmaz, eksi işareti yalnız yönü çevirir. II doğrudur; "doğrultu tersi" ifadesi doğrultu ile yönü karıştırma hatasıdır.',
 "h":3,"lvl":'temel',"tip":'hata bulma'},
{"s":'Bir telefonun teknik özellik tablosu aşağıdadır.'+TEL_TABLE+'Tablodaki hangi özellik hem bir SI temel büyüklüğüdür hem de SI temel birimiyle verilmiştir?',
 "o":['Hızlı şarj akımı','Kütle','Çalışma sıcaklığı','Pil kapasitesi'],"a":0,
 "e":'Elektrik akımı temel büyüklüktür ve amper (A) temel birimidir. Kütle temel büyüklüktür ama temel birimi gram değil kilogramdır. Sıcaklık temel büyüklüktür ama SI temel birimi kelvindir, °C değil. mAh birimi "A" içerse de pil kapasitesi akım × zamandır (elektrik yükü), türetilmiş bir büyüklüktür. Ekran köşegeni uzunluktur ama inç SI birimi değildir.',
 "h":2,"lvl":'temel',"tip":'yorumlama',"tag":'bağlam'},
# ---------------- ORTA ----------------
{"s":'<b>Bilgi:</b> "1 mm yağış", düz ve su geçirmez bir yüzeyde suyun 1 mm yüksekliğinde birikmesi demektir; 1 L = 1 dm³.<br>İzmit\'te bir sağanakta 12 mm yağış ölçüldü. Bir balkonda duran, ağzı 40 cm × 50 cm olan dik kenarlı boş bir kasaya bu yağışta kaç litre su birikir?',
 "o":['2,4 L','24 L','0,024 L','2400 L'],"a":0,
 "e":'Alan 0,40 m × 0,50 m = 0,20 m²; yükseklik 12 mm = 0,012 m; hacim 0,20 × 0,012 = 2,4 × 10⁻³ m³ = 2,4 dm³ = 2,4 L. 24 L, 12 mm\'yi 0,12 m sanmaktan (mm ile cm\'yi karıştırmak) gelir. 0,024 L, 1 m³ = 10 dm³ sanıp hacimde üssü katlamamaktan gelir. 2400 L, 2400 cm³ bulup 1 L = 1 cm³ sanmaktan gelir.',
 "h":2,"lvl":'orta',"tip":'çok adım',"tag":'bağlam'},
{"s":'Düz bir sahil yolunda giden bir bisikletli kuryenin konumu tabloda verilmiştir (doğu yönü +, başlangıç noktası 0).'+KURYE_TABLE+'Kuryenin 0–400 s aralığındaki ortalama sürati ve ortalama hızı sırasıyla nedir?',
 "o":['4 m/s ve 0,5 m/s batıya','0,5 m/s ve 0,5 m/s batıya','4 m/s ve 0,5 m/s doğuya','≈ 4,2 m/s ve 0,5 m/s batıya'],"a":0,
 "e":'Yol: 600 + 900 + 100 = 1600 m; ortalama sürat = 1600 / 400 = 4 m/s. Yer değiştirme: −200 − 0 = −200 m, yani 200 m batıya; ortalama hız = 200 / 400 = 0,5 m/s batıya. "0,5 m/s" sürat cevabı yolu yer değiştirme sanmaktır. "Doğuya" eksi işaretinin yön bilgisini yanlış okumaktır. ≈ 4,2 m/s, bölüm süratlerinin (6, 6 ve ≈ 0,67 m/s) aritmetik ortalamasıdır; süreler eşit olmadığı için yanlıştır.',
 "h":3,"lvl":'orta',"tip":'yorumlama',"tag":'bağlam'},
{"s":'Kuzeye 8 m/s hızla giden bir bisikletli kavşakta dönüp doğuya 6 m/s hızla gitmeye başlıyor. Bir öğrencinin hız değişimi çözümü şöyle (doğu ve kuzey +):'+OL('Δv⃗ = v⃗<sub>ilk</sub> − v⃗<sub>son</sub>','v⃗<sub>ilk</sub> = (0, 8), v⃗<sub>son</sub> = (6, 0) → Δv⃗ = (−6, 8)','|Δv⃗| = √(36 + 64) = 10 m/s','(−6, 8): batı ve kuzey → yön kuzeybatı tarafı')+'Bu çözüm için hangisi doğrudur?',
 "o":['1. adım hatalı: değişim "son − ilk" alınmalı; doğru sonuç 10 m/s güneydoğu tarafına','3. adım hatalı: büyüklük 8 − 6 = 2 m/s olmalı','4. adım hatalı: (−6, 8) vektörü güneydoğu tarafını gösterir','Hata yok: hız değişiminin yönü, "ilk − son" ya da "son − ilk" alınmasına bağlı değildir'],"a":0,
 "e":'Değişim daima son − ilk: (6, 0) − (0, 8) = (6, −8) → 10 m/s, doğu ve güney bileşenli, yani güneydoğu tarafı. Öğrencinin sırayı ters alması vektörü tam ters çevirdi. "8 − 6 = 2" büyüklükleri çıkarma hatasıdır; dik hızlarda büyüklükler doğrudan çıkarılmaz. (−6, 8) gerçekten kuzeybatıyı gösterir; 4. adımda okuma hatası yok. Sıranın önemsiz olduğu iddiası, a⃗ − b⃗ = −(b⃗ − a⃗) gerçeğini gözden kaçırır.',
 "h":4,"lvl":'orta',"tip":'hata bulma'},
{"s":'Bir öğrenci kâğıttan helikopter yapıp "Kanadı uzun olan helikopter daha yavaş düşer" hipotezini sınıyor. A modeli: kanat 6 cm, altında 1 ataç. B modeli: kanat 10 cm, altında 3 ataç. İkisini de 2 m yükseklikten beşer kez bırakıyor ve ortalama düşme sürelerini A için 1,9 s, B için 1,6 s buluyor. Sonuç olarak "Uzun kanat helikopteri daha hızlı düşürür" yazıyor. Bu sonuç neden güvenilir değildir?',
 "o":['Kanat uzunluğu ile ataç sayısını aynı anda değiştirdi; farkın hangi değişkenden geldiği ayrılamaz','Kütle düşme süresini hiçbir koşulda etkilemez; asıl hata yalnız 2 m yükseklik seçilmesidir','"Hipotezim yanlış" diyebilmek için sonucun önce bir teori hâline gelmesi gerekir','Sonuç hipotezi desteklemediği için deney yanlış yapılmıştır; doğru bir deney hipotezi doğrular'],"a":0,
 "e":'Model sınamada sonucu etkileyebilecek değişkenler tek tek ayrılır: kanat uzunluğu değiştirilirken ataç sayısı (kütle) sabit tutulmalıydı. "Kütle hiç etkilemez" Galileo sonucunun aşırı genellemesidir; bu sonuç hava direnci ihmal edilebildiğinde geçerlidir, kâğıt helikopterde hava direnci belirleyicidir. Teori tek deneyden doğmaz ve "tahmin" değildir. Bir deneyin amacı hipotezi doğrulamak değil sınamaktır; hipotezi çürüten sonuç da değerlidir.',
 "h":1,"lvl":'orta',"tip":'hata bulma'},
{"s":'Aynı doğrultudaki a⃗ ve b⃗ vektörlerinden a⃗ 4 birim doğuya, b⃗ 6 birim batıya yönelmiştir. 2a⃗ − ½b⃗ vektörü nedir?',
 "o":['11 birim doğuya','5 birim doğuya','11 birim batıya','14 birim doğuya'],"a":0,
 "e":'Doğu +: a⃗ = +4, b⃗ = −6. 2a⃗ = +8; ½b⃗ = −3; 2a⃗ − ½b⃗ = 8 − (−3) = +11 → 11 birim doğuya. 5 birim doğu, −½b⃗\'yi "3 birim batı" sanıp 8\'den çıkarmaktır (oysa −½b⃗ doğuya yönelir). 11 birim batı, işlemi ½b⃗ − 2a⃗ olarak ters kurmaktır. 14 birim doğu, ½ katsayısını unutmaktır.',
 "h":3,"lvl":'orta',"tip":'çok adım'},
{"s":'<b>Bilgi:</b> Bisiklet hız sensörü tekerleğin kaç tur döndüğünü sayar; alınan yolu, tur sayısını kullanıcının girdiği tekerlek çevresi ile çarparak hesaplar.<br>Bir bisikletli, tekerleğinin çevresi 2,00 m olduğu hâlde sensöre yanlışlıkla 2,10 m giriyor. Bu sensörün gösterdiği yol ölçümleri için hangisi doğrudur?',
 "o":['Hepsi gerçek değerden yaklaşık %5 fazla çıkar; bu sistematik hatadır ve ölçümün doğruluğunu bozar','Hepsi gerçek değerden yaklaşık %5 az çıkar; bu sistematik hatadır ve doğruluğu bozar','Bu rastgele hatadır; çok sayıda sürüşün ortalaması alınınca kaybolur','Bu sistematik hatadır ve ölçümlerin hassasiyetini bozar, doğruluğunu etkilemez'],"a":0,
 "e":'Her tur için 2,10 m sayılıyor, gerçekte 2,00 m gidiliyor: 2,10 / 2,00 = 1,05, yani her ölçüm %5 fazla. Hata hep aynı yönde ve aynı oranda olduğu için sistematiktir; gerçek değere yakınlığı (doğruluğu) bozar. Ölçümler kendi aralarında tutarlı kaldığından hassasiyet bozulmaz. "Az çıkar" hatanın yönünü ters bulmaktır. Sistematik hata ortalama alarak giderilmez; çaresi kalibrasyondur (doğru çevreyi girmek).',
 "h":2,"lvl":'orta',"tip":'transfer',"tag":'bağlam'},
# ---------------- FEN LİSESİ ----------------
{"s":'<b>Bilgi:</b> Bir drone\'un yere göre hızı, havaya göre hızı ile rüzgârın yere göre hızının vektörel toplamıdır.<br>Körfez kıyısında havaya göre 10 m/s süratle uçabilen bir drone, yere göre tam kuzeye gitmek istiyor. Rüzgâr batıdan doğuya doğru 6 m/s hızla esiyor.'+svg_drone()+'Drone\'un burnunu hangi tarafa çevirmesi gerekir ve yere göre sürati kaç m/s olur?',
 "o":['Kuzeybatı tarafına (6 birim batı, 8 birim kuzey oranında); 8 m/s','Tam kuzeye; 10 m/s','Kuzeybatı tarafına; √(10² + 6²) ≈ 11,7 m/s','Kuzeydoğu tarafına (6 birim doğu, 8 birim kuzey oranında); 8 m/s'],"a":0,
 "e":'Yere göre hızın doğu bileşeni sıfır olmalı: havaya göre hızın doğu bileşeni rüzgârı götürmeli, yani −6 m/s (batı). Havaya göre hızın büyüklüğü 10 m/s olduğundan kuzey bileşeni √(10² − 6²) = 8 m/s (6-8-10, 3-4-5\'in iki katı). Yere göre hız: (−6 + 6, 8) = (0, 8) → 8 m/s kuzey. "Tam kuzey; 10 m/s" rüzgârı yok saymaktır; drone kuzeydoğuya sürüklenir. ≈ 11,7 m/s, 10 m/s\'yi dik kenar sanıp hipotenüsü yanlış yerde almaktır. Kuzeydoğu, bileşen işaretini ters almaktır; rüzgârın sürüklenmesini ikiye katlar.',
 "h":4,"lvl":'fen',"tip":'transfer',"tag":'bağlam'},
{"s":'Kareli ızgarada a⃗, b⃗ ve c⃗ vektörleri gösterilmiştir (1 kare kenarı = 1 birim; yukarı kuzey, sağ doğu).'+svg_grid()+'a⃗ + b⃗ − c⃗ vektörünün büyüklüğü kaç birimdir?',
 "o":['5','7','≈ 9,2','≈ 3,9'],"a":0,
 "e":'Bileşenler: a⃗ = (3, 2), b⃗ = (−1, 3), c⃗ = (−2, 2). a⃗ + b⃗ − c⃗ = (3 − 1 + 2, 2 + 3 − 2) = (4, 3) → √(16 + 9) = 5. 7, c⃗\'yi çıkarmak yerine eklemekten gelir: (0, 7). ≈ 9,2, bileşen işaretlerini atıp hepsini toplamaktır: (6, 7) → √85. ≈ 3,9, bileşen yerine büyüklüklerle işlem yapmaktır: |a⃗| + |b⃗| − |c⃗| ≈ 3,61 + 3,16 − 2,83.',
 "h":4,"lvl":'fen',"tip":'yorumlama'},
{"s":'Kütlesi 0,2490 kg, hacmi 32 cm³ olan bir metal bloğun yoğunluğunu bulan bir öğrencinin çözümü:'+OL('0,2490 kg = 249,0 g','ρ = 249,0 g / 32 cm³ = 7,78125 g/cm³','1 g = 10⁻³ kg ve 1 cm³ = 10⁻⁶ m³ olduğundan ρ = 7,78125 × 10³ kg/m³','Verilerden en çok anlamlı basamaklı olan 0,2490 (4 anlamlı basamak) olduğu için sonuç: 7,781 × 10³ kg/m³')+'Çözümdeki hata ve doğru sonuç hangisidir?',
 "o":['4. adım: bölmede sonuç en az anlamlı basamaklı veri (32 → 2 basamak) kadar yazılır; 7,8 × 10³ kg/m³','3. adım: 1 cm³ = 10⁻² m³ alınmalıydı; sonuç ≈ 0,78 kg/m³','1. adım: 0,2490 kg = 24,90 g olmalıydı; sonuç ≈ 0,78 g/cm³','2. adım: yoğunluk hacim / kütle olarak hesaplanmalıydı; sonuç ≈ 0,13 cm³/g'],"a":0,
 "e":'Çarpma ve bölmede sonuç, en az anlamlı basamaklı veri kadar basamakla yazılır: 32 cm³ iki anlamlı basamaklıdır → 7,8 × 10³ kg/m³. Öğrenci kuralı "en çok" diye ters uygulamış. 1–3. adımlar doğrudur: 1 kg = 1000 g; 1 cm³ = (10⁻² m)³ = 10⁻⁶ m³. "10⁻²" hacimde üssü katlamama hatası, "24,90 g" ön ek hatası, "hacim/kütle" tanımı ters çevirmedir.',
 "h":2,"lvl":'fen',"tip":'hata bulma'},
{"s":'<b>Bilgi:</b> 17. yüzyılda önerilen bir deney fikrinde, aralarında 1,5 km bulunan iki tepeye fenerli iki kişi yerleşir. Birincisi fenerinin kapağını açar; ikincisi ışığı görür görmez kendi fenerini açar; birincisi ışığın dönüşüne kadar geçen süreyi ölçer. Işık hızı 3 × 10⁸ m/s, insanın tepki süresi yaklaşık 0,2 s\'dir.<br>Bu deneyin ışık hızını ölçememesinin nedeni için en doğru açıklama hangisidir?',
 "o":['Işığın gidiş-dönüş süresi yaklaşık 10⁻⁵ s, tepki süresinden yaklaşık 20 000 kat kısadır; ölçülen süre aslında tepki süresidir, yöntem değişmeden ölçüm yapılamaz','Işığın gidiş-dönüş süresi yaklaşık 10⁻⁵ s\'dir; tepeler birbirine daha yakın seçilirse ölçüm başarılı olur','Ölçülen süre çok küçük çıkacağı için deney, ışığın sonsuz hızlı olduğunu kanıtlar','Tepki süresi rastgele bir hatadır; deney çok kez tekrarlanıp ortalama alınırsa ışık hızı bulunur'],"a":0,
 "e":'Gidiş-dönüş yolu 2 × 1,5 km = 3,0 × 10³ m; süre = 3,0 × 10³ / 3 × 10⁸ = 1 × 10⁻⁵ s. 0,2 s / 10⁻⁵ s = 2 × 10⁴. Ölçülen ≈ 0,4 s (iki kişinin tepkisi) ışıkla değil insanla ilgilidir; daha hızlı bir zamanlama yöntemi ya da çok daha uzun bir yol gerekir. Tepeleri yaklaştırmak süreyi daha da kısaltır; ters yöndedir. "Ölçülemedi, öyleyse sonsuz" ölçmeden yargılamaktır; deney yalnız bir alt sınır verir. Tepki süresi her denemede aynı yönde ekleyen (sistematik) bir gecikmedir; ortalama almak onu gidermez.',
 "h":1,"lvl":'fen',"tip":'çok adım'},
# ---------------- AÇIK UÇLU ----------------
{"open":True,"s":'Bir öğrenci evden çıkıp mahallede tur atıyor ve yine eve dönüyor. Telefonundaki yürüyüş uygulaması şunu gösteriyor: <b>Mesafe 3,6 km · Süre 45 dk · Ortalama hız 4,8 km/sa</b>.<br>a) Uygulamanın "ortalama hız" diye gösterdiği değer fizikte hangi niceliktir? Öğrencinin bu yürüyüşteki gerçek ortalama hızı nedir? Gerekçelendir.<br>b) 4,8 km/sa değerini m/s birimine çevir ve anlamlı basamak kuralına uygun yaz.<br>c) Uygulamanın gösterdiği değer skaler mi, vektörel mi? Bir cümleyle gerekçelendir.',
 "ans":'Toplam 6 puan. a) (3 puan) Gösterilen değer ortalama SÜRATTİR: toplam yol / toplam süre = 3,6 km / 0,75 sa = 4,8 km/sa (1 puan; hesabın gösterilmesi beklenir). Başlangıç ve bitiş noktası aynı olduğundan yer değiştirme sıfırdır, ortalama hız = yer değiştirme / süre = 0 (2 puan; "yön belirtilmemiş, yol kullanılmış" gerekçesi şart). b) (2 puan) 4,8 / 3,6 = 1,33… m/s; veriler iki anlamlı basamaklı olduğundan 1,3 m/s (çeviri 1 puan, yazım 1 puan; 1,33 ya da 1,333 yazan 1 puan alır; 3,6 ile çarpıp 17,28 bulan 0 puan). c) (1 puan) Skalerdir: yön bilgisi içermez ve yer değiştirmeyi değil alınan yolu kullanır. Sık hata: "km/sa birimi olduğu için vektörel" → 0 puan (skaler/vektörel ayrımı birime değil yön bilgisine bağlıdır).',
 "h":3,"lvl":'fen',"tip":'çok adım'},
{"open":True,"s":'Bir öğrenci mutfakta, "Tencerenin kapağı kapalıyken su daha kısa sürede kaynar" iddiasını sınamak istiyor.<br>a) Bu iddiayı sınayacak bir deney tasarla: değiştireceğin değişkeni, ölçeceğin değişkeni ve sabit tutman gereken en az üç değişkeni yaz.<br>b) Hangi ölçüm aletlerini ve hangi birimleri kullanırsın? Ölçüm hatasını azaltmak için ne yaparsın?<br>c) Sonucu açıklamak için fiziğin hangi alt dalına başvurursun?',
 "ans":'Toplam 6 puan. a) (3 puan) Bağımsız değişken: kapağın açık/kapalı olması (1). Bağımlı değişken: suyun kaynamaya başlama süresi (1). Kontrol değişkenleri — en az üçü (1): aynı tencere, aynı su miktarı (kütle/hacim), aynı başlangıç sıcaklığı, aynı ocak ve aynı ocak ayarı, aynı "kaynama" ölçütü (ör. sürekli kabarcık ya da termometrede sabit değer). b) (2 puan) Alet ve birim: kronometre (s), termometre (°C ya da K), dereceli kap ya da terazi (mL / g, kg) (1). Hata azaltma: her durumu en az 3–5 kez tekrarlayıp ortalama almak (rastgele hata), termometrenin kalibrasyonunu kontrol etmek ya da aynı aletleri kullanmak (sistematik hata), süreyi aletin hassasiyetine uygun yazmak (1). c) (1 puan) Termodinamik (ısı aktarımı, buharlaşmayla enerji kaybı). Kapak kapalıyken buharla kaçan enerji azalır, beklenen sonuç: kapalı tencerede süre kısalır. İki değişkeni birden değiştiren (ör. kapakla birlikte su miktarını da değiştiren) tasarım a) bölümünden en çok 1 puan alır.',
 "h":1,"lvl":'fen',"tip":'transfer'},
]

KAPSAM=[{"h":1,"konu":'Fizik bilimi ve kariyer keşfi',"dosya":'fiz-h01.html',"key":'ah9-fiz-h01'},
        {"h":2,"konu":'Ölçme, birimler, hata',"dosya":'fiz-h02.html',"key":'ah9-fiz-h02'},
        {"h":3,"konu":'Skaler ve vektörel nicelikler',"dosya":'fiz-h03.html',"key":'ah9-fiz-h03'},
        {"h":4,"konu":'Vektörlerde işlemler',"dosya":'fiz-h04.html',"key":'ah9-fiz-h04'}]

build_ad({'TITLE':'Fizik 9 · Ara Değerlendirme 1 (H1–4)','CRUMB':'Fizik · Ara Değerlendirme 1',
 'SUBTITLE':'Ünite 1 Fizik Bilimi ve Kariyer Keşfi · Ünite 2 Kuvvet ve Hareket girişi (vektörler)',
 'LEAD':'Bu sınav ilk dört haftada öğrendiklerini yeni durumlarda kullanabilmeni ölçer: fiziğin yöntemini bir deneye uygulamak, ölçüm ve birimlerle doğru konuşmak, skaler ile vektörel nicelikleri ayırmak ve vektörleri toplayıp çıkarmak. Sorular haftalık testlerdeki sorulardan farklıdır; tablo, şekil ve bir öğrencinin çözümündeki hatayı bulma gibi biçimler içerir.',
 'PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Ara Değerlendirme 1','KEY':'ah9-fiz-ad1','PAKET':'fiz-ad1',
 'HAFTA':'4','SURE':'40','DERS':'Fizik','PACKAGE':'Fizik 9 · Ara Değerlendirme 1 · H1–4',
 'KAPSAM':J(KAPSAM),'QUIZ':'const QUIZ='+J(QUIZ_L)+';','SIMJS':'','INIT':''},'fiz-ad1.html')
