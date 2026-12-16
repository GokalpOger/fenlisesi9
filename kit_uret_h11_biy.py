import json, math, re as _re, html as _html
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
r5=lambda x:math.floor(x+0.5)                                              # JS Math.round ile aynı (yarımdan yukarı)

# ---- Sayı kontrolleri (metinde geçen her sayı burada yeniden hesaplanır; ikinci yol ile çapraz denetim) ----
_plan=[10,30,20,10,10]; assert sum(_plan)==80
# 3.3 örnek gözlem formu: fasulye fidesi, Gün 1 08.00'den Gün 3 20.00'ye (60 saat)
FAS_T=[0,12,24,36,48,60]; FAS_H=[52,58,63,70,75,82]
assert FAS_H[-1]-FAS_H[0]==30 and FAS_T[-1]==60
assert (FAS_H[-1]-FAS_H[0])/FAS_T[-1]==0.5 and 0.5*24==12                  # 0,5 mm/saat = 12 mm/gün
assert sum(b-a for a,b in zip(FAS_H,FAS_H[1:]))==30                       # ikinci yol: aralık farklarının toplamı
# 3.4 ölçek: göz sınırı 0,1 mm = 100 μm; 1 μm'lik bakteri bu sınırdan 100 kat küçük
assert 0.1*1000==100 and 100/1==100 and 1/1000==0.001
# Günlük yaşam 1: akvaryum balığı, 15 s'lik üç sayım
ILIK=[20,22,21]; SOG=[14,16,15]
assert sum(ILIK)/3==21 and 21*4==84 and sum(ILIK)*4/3==84                 # dakikada 84
assert sum(SOG)/3==15 and 15*4==60 and r5(100*(84-60)/84)==29             # dakikada 60, yaklaşık %29 az
# Çözümlü O1: ipek böceği tırtılı ve kontrol kutusu (g)
_yt,_yk=round(20.0-12.8,1),round(20.0-18.4,1); _ye=round(_yt-_yk,1)
assert (_yt,_yk,_ye)==(7.2,1.6,5.6) and round(_ye/2,1)==2.8 and round(1.9-1.2,1)==0.7
assert round(0.7/5.6*100,1)==12.5 and math.isclose((12.8-18.4)*-1,5.6)    # ikinci yol: iki kutunun son kütle farkı
# Çözümlü F2: ışık mikroskobu, gerçek boy = görüntü boyu / büyütme
assert math.isclose(8/400,0.02) and math.isclose(0.02*1000,20) and math.isclose(0.8/400*1000,2)
# Test S5: mısır fidesi (mm); en çok uzama Gün 1 20.00 → Gün 2 08.00 (8 mm)
MIS=[40,46,54,59,64]; _d=[b-a for a,b in zip(MIS,MIS[1:])]
assert _d==[6,8,5,5] and _d.index(max(_d))==1 and MIS.index(max(MIS))==4   # en büyük değer son ölçümde, en büyük artış 2. aralıkta
# Hatırlatma köprü: h(g) = 9g + 25
assert 9*3+25==52 and 9*3==27
# Test S12: 10 fidenin boyu 18-31 mm
assert 31-18==13
# Çözümlü F1: hamster 112 g → 115 g
assert 115-112==3

# ---- BTB tüpleri modeli (birim/saat): salyangoz solunumu +2, bitki solunumu +1, fotosentez (yalnız ışıkta) −3 ----
BTR={'s':2,'b':1,'f':3}
def bt_net(c,isik):            # c: 0 boş, 1 su veba otu, 2 salyangoz, 3 ikisi
    sn=c in(2,3); pl=c in(1,3)
    return (BTR['s'] if sn else 0)+(BTR['b'] if pl else 0)-(BTR['f'] if pl and isik else 0)
def bt_ad(x):
    return 'mavi' if x<=-4 else 'mavi-yeşil' if x<-1 else 'yeşil' if x<=1 else 'sarı-yeşil' if x<4 else 'sarı'
assert [bt_net(c,True) for c in range(4)]==[0,-2,2,0] and [bt_net(c,False) for c in range(4)]==[0,1,2,3]
assert bt_ad(6*bt_net(1,False))=='sarı'            # tahmin: karanlıkta su veba otu → sarı
assert bt_ad(6*bt_net(3,True))=='yeşil'            # gözlem 1: ışıkta ikisi birlikte → renk değişmez
assert bt_ad(6*bt_net(1,True))=='mavi' and bt_ad(6*bt_net(2,True))=='sarı' and bt_ad(6*bt_net(0,True))=='yeşil'
assert 4/bt_net(1,False)==4 and 4/bt_net(2,True)==2  # karanlıkta bitki 4. saatte, salyangoz 2. saatte tam sarı

# ---- Üç günlük gözlem (tere ve salyangoz) verisi ----
GSL=[0,6,12,24,30,36,48,54,60]
GLAB=['1. gün 08.00','1. gün 14.00','1. gün 20.00','2. gün 08.00','2. gün 14.00','2. gün 20.00','3. gün 08.00','3. gün 14.00','3. gün 20.00']
GTERE=[r5(10+0.4*t) for t in GSL]
GACI=[r5(0.4*t) for t in GSL]
GMAR=[0,0,0.5,3.5,3.5,4,7,7,7.5]
GDIS=[0,0,1,4,4,4,7,7,8]
GODA=[19,22,21,19,23,21,18,22,21]
GAKT=[0,0,1,0,0,1,0,0,1]       # 1: akşam gözleminde salyangoz etkin
assert GTERE==[10,12,15,20,22,24,29,32,34] and GACI==[0,2,5,10,12,14,19,22,24]
assert GTERE[-1]-GTERE[0]==24 and 24/60==0.4 and r5(0.4*24*10)/10==9.6   # 60 saatte 24 mm, 0,4 mm/saat
_gece=sum(GMAR[i+1]-GMAR[i] for i in range(8) if GLAB[i].endswith('20.00'))
_gun=sum(GMAR[i+1]-GMAR[i] for i in range(8) if not GLAB[i].endswith('20.00'))
assert (_gece,_gun)==(6.0,1.5) and _gece+_gun==GMAR[-1]-GMAR[0]==7.5     # marulun 6 / 7,5 cm²'si gece yenmiş
GF={'sl':GSL,'lab':GLAB,'tere':GTERE,'aci':GACI,'mar':GMAR,'dis':GDIS,'oda':GODA,'akt':GAKT}
GFEAT=['Beslenme','Boşaltım','Büyüme ve gelişme','Uyarılara tepki','Üreme','Enerji üretimi (solunum)']
GOK={'tere':[2,3],'sal':[0,1,3]}
GWHY={'tere':['Teredeki besin üretimi (fotosentez) gözle görülmez; ışıkta CO₂ tüketimi gibi bir etkiden çıkarılır: dolaylı.',
              'Bu kayıtta bitkinin attığı bir atık görülmedi.',
              'Boy 10 mm\'den 34 mm\'ye çıktı ve yeni yapraklar açıldı (cetvel): doğrudan.',
              'Fideler pencereye doğru eğildi (eğilme açısı arttı): ışığa tepki, doğrudan.',
              'Üç günde çiçek, tohum ya da yeni birey görülmedi; kaynaktan doğrulanır.',
              'Solunum gözle görülmez; karanlıkta CO₂ artışı gibi bir etkiden çıkarılır: dolaylı.'],
      'sal':['Marul yaprağı yendi (kareli kâğıtla ölçülen alan): doğrudan.',
             'Dışkı sayısı arttı: doğrudan.',
             'Üç günde ölçülebilir bir büyüme kaydedilmedi; tartmak için canlıyı rahatsız etmek de gerekirdi.',
             'Dokununca kabuğuna çekildi; gündüz kabuğunda, gece etkin: doğrudan.',
             'Üç günde yumurta ya da yavru görülmedi; kaynaktan doğrulanır.',
             'Solunum doğrudan görülmez; kapalı kapta kireç suyu ya da BTB ile CO₂ artışından çıkarılır: dolaylı.']}
assert len(GWHY['tere'])==len(GWHY['sal'])==len(GFEAT)==6

# ---- Gözlem notu ayıklayıcı ----
DDI=[{"t":"Tere fidesinin boyu 08.00'de 34 mm, 20.00'de 39 mm (cetvel).","c":0,"w":"cetvelle ölçülen boy artışı: büyüme, doğrudan."},
 {"t":"Salyangozun başına dokununca 2 saniye içinde kabuğuna çekildi (kronometre).","c":0,"w":"duyu ve kronometreyle görülen tepki: uyarılara tepki, doğrudan."},
 {"t":"Kapalı kavanozda bir gece kalan salyangozun yanındaki kireç suyu bulanıklaştı: salyangoz CO₂ veriyor.","c":1,"w":"solunum görülmez; CO₂'nin ölçülebilir etkisinden (bulanıklık) çıkarılır: enerji üretimi, dolaylı."},
 {"t":"Marul yaprağında yeni delikler ve salyangozun yanında üç dışkı tanesi görüldü.","c":0,"w":"gözle görülen yeme izi ve atık: beslenme ve boşaltım, doğrudan."},
 {"t":"Karanlıkta kapalı kavanozda bekleyen tere fidelerinin yanındaki kireç suyu bulanıklaştı: tere de solunum yapıyor.","c":1,"w":"bitkinin solunumu da yalnız etkisinden (CO₂ artışı) çıkarılabilir: dolaylı."},
 {"t":"Tere fidelerinde üç gün içinde ilk gerçek yapraklar açıldı.","c":0,"w":"yapı değişimi gözle görülür: gelişme, doğrudan."},
 {"t":"Salyangoz gündüz yalnız kalmaktan sıkıldığı için kabuğuna çekiliyor.","c":2,"w":"'sıkılmak' ölçülemez; canlıya insan duygusu yükleyen kanıtsız bir yorum."},
 {"t":"Fideler yarın da bugünkü hızla uzayacak.","c":2,"w":"henüz gerçekleşmemiş bir tahmin; gözlem değil, yarın ölçülerek sınanır."}]
assert [x['c'] for x in DDI].count(0)==4 and [x['c'] for x in DDI].count(1)==2 and [x['c'] for x in DDI].count(2)==2

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <style>.ddq{padding:10px;margin:8px 0}.ddfb{font-size:14px;margin-top:4px}.ddfb.ok,.okc{color:var(--ok)}.ddfb.no{color:var(--bad)}.ftab td,.ftab th{font-size:14px;padding:4px 6px}.gcf{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center;margin:4px 0;font-size:15px}.gcf b{min-width:12em}.rout{display:block;font-size:15px}</style>
  <h1>Bir şeyin canlı olduğunu nereden anlarız?</h1>
  <p class="lead">Saksıya ekilen tere tohumu iki gün kıpırdamıyor gibi görünür, üçüncü gün toprağı yarıp çıkar. Bahçedeki salyangoz dokununca kabuğuna çekilir, marulda delik bırakır. Canlılığın bazı belirtilerini gözünle, cetvelle, kronometreyle görürsün; bazılarını ise ancak ölçülebilir bir etkisinden çıkarırsın. Tere solunum yapıyor mu? Salyangozun hücreleri nasıl? Bu hafta canlıları bir bilim insanı gibi gözlemleyip veriyi kaydetmeyi öğreniyoruz.</p>
  <div class="card"><b>Program çıktıları</b>
    <p><b>BİY.9.1.4</b> Çevresindeki canlıların özelliklerini bilimsel olarak gözlemleyebilme<br>a) Çevresindeki canlıların ortak özelliklerini gözlemleyerek tanımlar · b) Ortak özellikleri belirlemek üzere yaptığı gözlemlerden yararlanarak veri toplar ve topladığı verileri kaydeder. (c, virüsler: Hafta 12.)</p>
    <p class="sub">Anahtar kavramlar: prokaryot, ökaryot, beslenme çeşitleri. Programın önerdiği üç günlük gözlem performans görevinin şablonu 5. sekmede.</p>
  </div>
  <div class="card"><p><b>Plan (yaklaşık 80 dk, 2 ders saati):</b> Neden ve hatırlatma (10 dk) → konu (30 dk) → etkileşim: BTB tüpleri ve üç günlük gözlem (20 dk) → çözümlü örnekler (10 dk) → kendini sına (10 dk). Performans görevi okul dışında üç gün sürer.</p></div>
  <div class="box life"><div class="t">Merak sorusu</div>Kapalı bir tüpteki su bitkisinin solunum yaptığını, ona hiç dokunmadan nasıl gösterirsin? Cevap 3.5'te ve 5. sekmede.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri</div>Canlılığın ortak özelliklerini gruplamak · doğrudan ve dolaylı gözlemlenebilen özellikleri ayırmak · gözlem formu hazırlayıp veriyi düzenli kaydetmek · prokaryot ve ökaryot hücreyi, beslenme çeşitlerini gözlem kanıtıyla ilişkilendirmek.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen hafta: doğrula ve kaydet</b><p>Bir bilgi en az iki bağımsız güvenilir kaynakla sınanır; sonuç "doğrulandı", "çürütüldü" ya da "doğrulanamadı" diye kaydedilir. Bu hafta gözlemden yaptığın tahminleri aynı yolla doğrulayacaksın.</p></div>
    <div class="card"><b>2 hafta önce: bilimsel süreç</b><p>Gözlem, duyularla ya da araçla elde edilen veridir; hipotez sınanabilir bir açıklamadır; teori yeni kanıtla gözden geçirilebilir. Bu hafta gözlemin iki yüzünü ayırıyoruz: doğrudan görülen ve etkisinden çıkarılan.</p></div>
    <div class="card"><b>Hafta 1 ve 3-6'dan: hücre ve beslenme</b><p>Hafta 1'de ortak özellikleri tablo olarak gördük; Hafta 3-6'da bakteri, arke, protist, mantar, bitki ve hayvanları hücre tipi ve beslenmeyle tanıdık. Bu hafta hepsini "gözlemle nasıl anlarım?" sorusuyla birleştiriyoruz.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Matematik (Hafta 10): eşit aralıklarla eşit artan bir büyüklük doğrusal bir fonksiyonla gösterilir. Fide boyu tablonu grafiğe dökerken kullanacaksın.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Canlılığın ortak özellikleri</h3>
  <p>Programın saydığı ortak özellikler on birdir. Hiçbiri tek başına canlılık kanıtı değildir (tuz kristali de büyür); canlıda hepsi bir aradadır ve hücre temelinde yürür.</p>
  <table>
    <tr><th>Grup</th><th>Özellikler</th><th>Kısa anlam</th></tr>
    <tr><td><b>Yapı</b></td><td>Hücresel yapı, organizasyon</td><td>En az bir hücre; hücre → doku → organ → sistem → organizma</td></tr>
    <tr><td><b>Madde ve enerji</b></td><td>Beslenme, enerji üretimi ve tüketimi, metabolizma, boşaltım</td><td>Madde alma; besinden enerji elde etme (solunum) ve kullanma; yapım ve yıkım tepkimelerinin bütünü; atıkları uzaklaştırma</td></tr>
    <tr><td><b>Denge ve yanıt</b></td><td>Uyarılara tepki, homeostazi</td><td>Değişimi algılayıp yanıtlama; iç ortamı (sıcaklık, su, pH) dengede tutma</td></tr>
    <tr><td><b>Süreklilik</b></td><td>Büyüme ve gelişme, üreme, varyasyon ve adaptasyon</td><td>Kütle ya da hücre sayısının artması, yapının değişmesi; kendine benzer birey oluşturma; aynı türün bireyleri arasındaki kalıtsal farklar ve ortama uyum</td></tr>
  </table>

  <h3>3.2 Doğrudan ve dolaylı gözlemlenebilen özellikler</h3>
  <div class="box def"><div class="t">Tanımlar</div><b>Doğrudan gözlemlenebilen</b> özellik, duyularla ya da basit araçlarla (büyüteç, cetvel, terazi, termometre, kronometre) belirlenir. <b>Dolaylı gözlemlenebilen</b> özellik doğrudan görülemez; ölçülebilir bir etkisinden bilimsel çıkarımla tanımlanır ve güvenilir kaynaklarla doğrulanır.</div>
  <table>
    <tr><th>Özellik</th><th>Doğrudan: ne görürüm, ne ölçerim?</th><th>Dolaylı: hangi etkiden çıkarırım?</th></tr>
    <tr><td>Büyüme ve gelişme</td><td>Boy, kütle, yaprak sayısı; tırtılın pupaya dönüşmesi</td><td>Hücre sayısının arttığı</td></tr>
    <tr><td>Uyarılara tepki</td><td>Dokununca çekilme, ışığa doğru eğilme</td><td>Nasıl algılandığı</td></tr>
    <tr><td>Beslenme</td><td>Yeme, yaprakta yeme izi</td><td>Bitkinin besin üretmesi: ışıkta CO₂ tüketimi</td></tr>
    <tr><td>Boşaltım</td><td>Dışkı, idrar</td><td>Hücrede oluşan atıkların uzaklaştırılması</td></tr>
    <tr><td>Enerji üretimi, metabolizma</td><td>Hayvanda soluk alıp verme hareketleri</td><td>CO₂ çıkışı (kireç suyu bulanıklaşır), açığa çıkan ısı</td></tr>
    <tr><td>Homeostazi</td><td>Terleme, titreme</td><td>Ortam sıcaklığı değişirken vücut sıcaklığının sabit kalması</td></tr>
    <tr><td>Hücresel yapı, organizasyon</td><td>Yaprak, kök, bacak gibi organlar</td><td>Hücreler: mikroskop ya da güvenilir kaynak</td></tr>
    <tr><td>Üreme</td><td>Yumurta, yavru, tohum, tomurcuk</td><td>Gözlem süresinde görülmezse kaynaktan</td></tr>
    <tr><td>Varyasyon ve adaptasyon</td><td>Bireyler arasındaki boy, renk farkları</td><td>Farkın kalıtsal olduğu; uyumun nesiller boyu oluştuğu</td></tr>
  </table>
  <div class="box warn"><div class="t">Gözlem mi, bildiğin bilgi mi?</div>"Salyangoz hücrelerden oluşur" doğru bir bilgidir ama üç günlük formda doğrudan gözlem değildir. Formda "gördüm, ölçtüm" ile "buradan çıkarıyorum" ayrı yazılır; dolaylı bilgiye kaynağı eklenir.</div>
  <div class="sim">
    <h3>Doğrudan mı, dolaylı mı? Gözlem notlarını ayıkla</h3>
    <div class="hint">Bir öğrencinin tere ve salyangoz gözleminden sekiz not. Her not için seç: <b>Doğrudan</b> (duyu ya da basit araçla), <b>Dolaylı</b> (ölçülebilir etkiden çıkarım) ya da <b>Gözlem değil</b> (yorum, tahmin). <b>Bilgi:</b> Kireç suyu CO₂ ile bulanıklaşır.</div>
    <div id="ddList"></div>
    <div class="ctrl"><button id="ddReset" class="alt">↺ Sıfırla</button></div>
    <div class="readout rout" id="ddOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Aynı canlıda bazı özelliklerin (büyüme, tepki, yeme, dışkı) doğrudan, bazılarının (solunum) yalnız ölçülebilir etkisiyle gözlendiğini. Duygu yükleyen yorum ve gelecek tahmini gözlem değildir.</div>

  <h3>3.3 Gözlem formu ve veri kaydı</h3>
  <p>Gözlem formu, her gözlemin aynı biçimde yapılıp kaydedilmesini sağlayan araçtır. İyi bir formda şunlar bulunur:</p>
  <ul>
    <li><b>Kimlik:</b> canlının adı ve yeri, kullanılan araçlar ve birimler.</li>
    <li><b>Zaman:</b> tarih ve saat; üç gün boyunca aynı saatler (ör. 08.00, 14.00, 20.00).</li>
    <li><b>Ortam:</b> sıcaklık, ışık gibi koşullar.</li>
    <li><b>Veri:</b> nicel (ölçüm ve birim) ve nitel (renk, davranış); gerekirse ölçekli çizim ya da fotoğraf.</li>
    <li><b>Ayrı sütunlar:</b> gözlem bir sütunda, çıkarım ya da soru başka sütunda.</li>
    <li><b>Etik:</b> canlıya zarar verme, koparma; yerinde gözle, aldıysan geri bırak. Ölçemediğin saati boş bırakıp nedenini yaz.</li>
  </ul>
  <table>
    <tr><th>Gün, saat</th><th>Oda (°C)</th><th>Boy (mm)</th><th>Yaprak</th><th>Nitel gözlem</th></tr>
    <tr><td>1. gün 08.00</td><td>19</td><td>52</td><td>2</td><td>Gövde dik</td></tr>
    <tr><td>1. gün 20.00</td><td>21</td><td>58</td><td>2</td><td>Gövde pencereye eğik</td></tr>
    <tr><td>2. gün 08.00</td><td>19</td><td>63</td><td>2</td><td>Yapraklar koyu yeşil</td></tr>
    <tr><td>2. gün 20.00</td><td>22</td><td>70</td><td>3</td><td>Üçüncü yaprak açılıyor</td></tr>
    <tr><td>3. gün 08.00</td><td>18</td><td>75</td><td>3</td><td>Değişiklik yok</td></tr>
    <tr><td>3. gün 20.00</td><td>21</td><td>82</td><td>3</td><td>Gövde pencereye eğik</td></tr>
  </table>
  <p>Fasulye fidesi 60 saatte 52 mm'den 82 mm'ye uzamış: 30 mm ÷ 60 saat = <b>0,5 mm/saat</b>, yani günde yaklaşık 12 mm. Veriyi grafiğe dökmek eğilimi gösterir.</p>

  <h3>3.4 Hücresel yapı: prokaryot ve ökaryot</h3>
  <p>Bütün canlılar hücrelidir; hücre iki temel tiptedir. Grupları Hafta 3-6'da tanıdık; burada gözlem açısından toparlıyoruz.</p>
  <table>
    <tr><th>Özellik</th><th>Prokaryot</th><th>Ökaryot</th></tr>
    <tr><td>Zarla çevrili çekirdek</td><td>Yok; DNA sitoplazmada</td><td>Var</td></tr>
    <tr><td>Zarlı organeller</td><td>Yok</td><td>Var (ör. mitokondri; bitki ve alglerde kloroplast)</td></tr>
    <tr><td>Ribozom, hücre zarı, DNA</td><td>Var</td><td>Var</td></tr>
    <tr><td>Tipik boyut</td><td>Yaklaşık 1-5 μm</td><td>Yaklaşık 10-100 μm</td></tr>
    <tr><td>Gruplar</td><td>Bakteriler, arkeler</td><td>Protistler, mantarlar, bitkiler, hayvanlar</td></tr>
  </table>
  <p>Gözün ayırt edebildiği en küçük ayrıntı yaklaşık 0,1 mm (100 μm), 1 μm ise 0,001 mm'dir. Hücre tipini çıplak gözle göremezsin: mikroskopla incelersin ya da güvenilir kaynaktan doğrularsın.</p>
  <div class="box warn"><div class="t">Tuzak: tek hücreli = prokaryot değil</div>Amip ve öglena tek hücrelidir ama zarla çevrili çekirdekleri vardır: ökaryottur. Ölçüt hücre sayısı değil, çekirdek zarıdır.</div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>2022'de tanımlanan dev bakteri <i>Thiomargarita magnifica</i>, Karayipler'deki Guadeloupe mangrovlarında yaşar; hücresi ortalama 1 cm, en uzunları yaklaşık 2 cm'dir ve çıplak gözle görülür. DNA'sı "pepin" adı verilen zarlı keseciklerdedir. Yine de prokaryottur: çekirdek zarıyla çevrili bir çekirdeği yoktur. Bu bulgu, "prokaryot her zaman mikroskobiktir" genellemesinin sınırını gösterir.</div>

  <h3>3.5 Beslenme çeşitleri</h3>
  <p>Bütün canlılar beslenir; fark, organik besinin kaynağındadır.</p>
  <table>
    <tr><th>Beslenme çeşidi</th><th>Besin nereden?</th><th>Örnek</th></tr>
    <tr><td><b>Ototrof: fotosentetik</b></td><td>Işık enerjisiyle CO₂ ve sudan kendisi üretir</td><td>Bitkiler, algler, siyanobakteriler</td></tr>
    <tr><td><b>Ototrof: kemosentetik</b></td><td>Işık olmadan, inorganik maddelerin tepkimelerinden aldığı enerjiyle CO₂'den üretir</td><td>Nitrifikasyon bakterileri, bazı arkeler</td></tr>
    <tr><td><b>Heterotrof</b></td><td>Hazır organik besin alır: yiyerek (hayvanlar), çürükçül olarak ölü maddeyi dışarıda sindirip emerek (mantarlar, birçok bakteri) ya da parazit olarak canlı bir konaktan</td><td>Kedi, ekmek küfü, bit</td></tr>
    <tr><td><b>Miksotrof</b></td><td>Hem fotosentez yapar hem hazır besin alır</td><td>Öglena</td></tr>
  </table>
  <p><b>Bilgi:</b> Bromtimol mavisi (BTB) çözeltisi suda CO₂ arttıkça yeşilden sarıya, azaldıkça maviye döner. Kapalı bir tüpteki canlının CO₂ alışverişini, ona dokunmadan gösterir.</p>
  <div class="box warn"><div class="t">Bitkiler de solunum yapar</div>Ototroflar da gece gündüz solunum yapar. Işıkta fotosentezle tükettikleri CO₂ ürettiklerinden fazla olduğu için net CO₂ alırlar; karanlıkta yalnız solunum sürer ve CO₂ verirler.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşama geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamda canlılık gözlemi</h2>
  <div class="card"><h3>1 · Akvaryum balığının solungaç kapağı</h3>
    <p><b>Durum:</b> Bir öğrenci evdeki akvaryum balığının solungaç kapağının açılıp kapanmasını 15 saniye boyunca üç kez sayıyor: 20, 22, 21. Kışın ısıtıcı arızalanıp su soğuduğunda sayımlar 14, 16, 15.</p>
    <p><b>Kavramla bağ:</b> Sayım doğrudan gözlemdir; solunumun (enerji üretimi) hızı ise bu sayımdan dolaylı çıkarılır. Balık değişken vücut sıcaklıklıdır.</p>
    <p><b>Analiz:</b> Ilık suda ortalama 21; dakikada 21 × 4 = 84. Soğuk suda 15 × 4 = 60, yani yaklaşık %29 az. Üç sayımın ortalaması tek sayımın hatasını azaltır.</p>
    <p><b>Sonuç:</b> Soğuk suda solunum hareketleri yavaşlar. Su sıcaklığı bilerek değiştirilmez; ani değişim balığa zarar verir.</p></div>
  <div class="card"><h3>2 · Balkondaki fesleğen ışığa dönüyor</h3>
    <p><b>Durum:</b> Pencere önündeki fesleğen üç günde ışığa doğru eğiliyor. Bir öğrenci her sabah 08.00'de telefonla aynı yerden, aynı açıdan fotoğraf çekiyor.</p>
    <p><b>Kavramla bağ:</b> Uyarılara tepki doğrudan gözlemlenir; telefon kamerası ve açıölçer basit araçlardır.</p>
    <p><b>Analiz:</b> Aynı yer, aynı saat ve aynı açı fotoğrafları karşılaştırılabilir kılar; eğilme açısı fotoğraf üzerinde açıölçerle ölçülür. Saksı ters çevrilirse birkaç gün içinde yeniden ışığa yönelir. Tepkinin nasıl oluştuğu doğrudan görülmez; kaynaktan araştırılır.</p>
    <p><b>Sonuç:</b> Düzenli fotoğraf, ölçülebilir bir veri kaydıdır.</p></div>
  <div class="card"><h3>3 · Buzdolabındaki marul hâlâ canlı mı?</h3>
    <p><b>Durum:</b> Pazardan alınan marul yapraklarının bir kısmı buzdolabında, bir kısmı mutfak tezgâhında bekletiliyor. Tezgâhtakiler çok daha çabuk soluyor.</p>
    <p><b>Kavramla bağ:</b> Koparılmış yaprağın hücreleri bir süre canlı kalır: solunum ve metabolizma sürer. Bu, hücre düzeyinde dolaylı gözlenen bir canlılıktır.</p>
    <p><b>Analiz:</b> Hücreler solunumla depo besinlerini harcar ve su kaybeder. Soğukta metabolizma yavaşladığı için besin ve su daha yavaş tükenir. Kapalı bir kapta BTB ile CO₂ çıkışı ölçülebilir.</p>
    <p><b>Sonuç:</b> Canlılık organizma ve hücre düzeyinde ayrı düşünülür; soğuk saklama metabolizmayı yavaşlatır.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>BTB tüpleri: CO₂ kim veriyor, kim alıyor?</h3>
    <div class="hint">Tüpe ne konacağını ve ışığı seç, "▶ Başlat"a dokun ya da süreyi kaydır. Model: salyangoz solunumu +2, su veba otu solunumu +1, fotosentez (yalnız ışıkta) −3 birim/saat.</div>
    <div class="ctrl" id="btTup"></div>
    <div class="ctrl" id="btIs"></div>
    <div class="ctrl"><label>Süre <input type="range" id="btT" min="0" max="6" step="0.5" value="0"> <output id="btTo">0 saat</output></label></div>
    <div class="ctrl"><button id="btGo">▶ Başlat</button><button id="btRs" class="alt">↺ Sıfırla</button></div>
    <div class="svgwrap"><svg id="btSvg" viewBox="0 0 380 220" role="img" aria-label="BTB tüpü ve renk ölçeği"></svg></div>
    <div class="readout rout" id="btOut"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Solunumun ve fotosentezin doğrudan görülmeyip CO₂'nin ölçülebilir etkisiyle (renk) gözlendiğini. Renk net değişimi gösterir: değişmemesi solunum olmadığı anlamına gelmez. Hızlar temsilîdir.</div>
  <div class="sim">
    <h3>Üç günlük gözlem: tere ve salyangoz</h3>
    <div class="hint">"▶ Sonraki gözlem" zamanı bir sonraki gözlem saatine ilerletir; orada "📋 Kaydet" ile satırı forma yaz. Kısayol: "⏩ Hepsini kaydet". Sonra iki canlıda doğrudan gözlenen özellikleri işaretle ve "Değerlendir"e dokun.</div>
    <div class="ctrl"><button id="gcNext">▶ Sonraki gözlem</button><button id="gcRec">📋 Kaydet</button><button id="gcTouch" class="alt">👆 Salyangoza dokun</button><button id="gcAll" class="alt">⏩ Hepsini kaydet</button><button id="gcRs" class="alt">↺ Sıfırla</button></div>
    <div class="svgwrap"><svg id="gcSvg" viewBox="0 0 380 210" role="img" aria-label="Tere saksısı ve salyangoz kutusu"></svg></div>
    <div class="readout rout" id="gcOut"></div>
    <table class="ftab" id="gcTab"></table>
    <div id="gcFeat"></div>
    <div class="ctrl"><button id="gcEv">Değerlendir</button></div>
    <div class="readout rout" id="gcFb"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Düzenli saatlerde, birimleriyle tutulan kaydın iki canlıyı karşılaştırmayı sağladığını. Üç günde her özellik görülmez: görülmeyeni uydurma, "gözlenmedi" ya da "dolaylı, kaynakla doğrulanır" diye yaz.</div>
  <div class="box life"><div class="t">Performans görevi şablonu · Üç günlük gözlem</div>
    <p><b>Görev:</b> Çevrende en çok merak ettiğin iki farklı canlıyı seç. Üç gün boyunca her gün aynı üç saatte gözle, veriyi forma kaydet; sonra iki canlının ortak özelliklerini tanımlayan bir araştırma raporu yaz. Sabırlı ve kararlı ol: eksik kaydı uydurma, "ölçülemedi" diye not et.</p>
    <table>
      <tr><th>Gün, saat</th><th>Ortam (°C, ışık)</th><th>Ölçüm (araç, birim)</th><th>Doğrudan gözlem</th><th>Çıkarım ya da soru</th></tr>
      <tr><td>1. gün 08.00</td><td></td><td></td><td></td><td></td></tr>
      <tr><td>…</td><td></td><td></td><td></td><td></td></tr>
      <tr><td>3. gün 20.00</td><td></td><td></td><td></td><td></td></tr>
    </table>
    <ol class="steps">
      <li>Araştırma sorusu ve seçilen iki canlı</li>
      <li>Yöntem: gözlem saatleri, araçlar, ortam</li>
      <li>Veri tablosu ve bir grafik</li>
      <li>Ortak ve farklı özellikler (doğrudan gözlenenler, verisiyle)</li>
      <li>Dolaylı özellikler: tahmin, ölçülebilir etki, iki güvenilir kaynakla doğrulama</li>
      <li>Sonuç, sınırlılıklar ve kaynakça</li>
    </ol>
    <table>
      <tr><th>Ölçüt</th><th>4 puan</th><th>1 puan</th></tr>
      <tr><td>Veri toplama</td><td>Dokuz kaydın hepsi aynı saatlerde ve birimli</td><td>Kayıtlar eksik, birimsiz</td></tr>
      <tr><td>Gözlem ve çıkarım</td><td>Ayrı sütunlarda, doğru ayrılmış</td><td>Karışık</td></tr>
      <tr><td>Ortak özellikler</td><td>En az üç ortak özellik, veriyle gerekçeli</td><td>Veriye dayanmayan liste</td></tr>
      <tr><td>Dolaylı özellik</td><td>Tahmin, ölçülebilir etki ve iki kaynakla doğrulama</td><td>Kaynaksız iddia</td></tr>
      <tr><td>Etik ve güvenlik</td><td>Canlıya zarar yok, yerinde gözlem</td><td>Canlı rahatsız edildi</td></tr>
      <tr><td>Rapor</td><td>Düzenli, kaynakça eksiksiz</td><td>Kaynakça yok</td></tr>
    </table>
    <p class="sub">2 ve 3 puan ara düzeylerdir. Isırabilen, sokabilen ya da zehirli canlılara dokunma; gözlemden sonra ellerini yıka.</p>
  </div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) BTB tüplerinde "İkisi" ve "☀ Işık" seç, 6 saat çalıştır. Renk neden değişmiyor? Bu sonuç tüpte solunum olmadığını mı gösterir? &nbsp; 2) Üç günlük gözlemde dokuz kaydı al. Tere 60 saatte kaç mm uzadı; ortalama uzama hızı kaç mm/saat? &nbsp; 3) Kayıtlara göre salyangoz marulu çoğunlukla hangi saatler arasında yedi? Bu, gözlem saatlerini seçerken neden önemlidir? &nbsp; 4) Hangi ortak özellik iki canlıda da doğrudan gözlendi? Enerji üretimini ikisinde nasıl gösterirdin?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3>Temel · Bir gözlem formunda şu satır var: "Salı: fasulye büyümüş, yaprakları güzel, sanırım çok sulandığı için." Bu kaydı bilimsel bir kayda dönüştür.</h3>
    <ol class="steps"><li>Eksikler: saat ve ortam yok; ölçüm ve birim yok ("büyümüş" ne kadar?); "güzel" öznel; çıkarım gözlemle karışmış.<div class="why">Kayıt, başka birine aynı bilgiyi vermeli; öznel sözcük ölçülemez.</div></li>
    <li>Yeni kayıt: "2. gün, 08.00, oda 19 °C · boy 63 mm (cetvel), 2 yaprak, koyu yeşil, gövde dik." Çıkarım sütununa: "Sulama miktarı uzamayı etkiliyor mu?"<div class="why">Ölçüm birim ve araçla yazılır; tek gözlem neden-sonuç kanıtlamaz, bu yüzden çıkarım soru olarak kalır.</div></li></ol></div>
  <div class="card"><h3>Temel · Gölet suyu damlası mikroskopta: A hücresi yaklaşık 30 μm, zarla çevrili çekirdeği ve kloroplastları var. B hücresi yaklaşık 2 μm, çekirdeği yok, ortamdaki hazır organik maddeyi alıyor. Hücre tipini ve beslenme çeşidini belirle.</h3>
    <ol class="steps"><li>A: zarla çevrili çekirdek → ökaryot; kloroplast → fotosentetik ototrof olabilir (ör. bir alg).<div class="why">Hücre tipinin ölçütü çekirdek zarıdır; kloroplast besin üretmenin yapısal ipucudur.</div></li>
    <li>B: çekirdeksiz ve yaklaşık 2 μm → prokaryot; hazır besin alıyor → heterotrof.<div class="why">Boyut tek başına ölçüt değildir; çekirdeksizlikle birlikte prokaryotu gösterir.</div></li>
    <li>A'nın gerçekten fotosentez yaptığı, ışıkta CO₂ tüketimiyle (BTB) sınanır.<div class="why">Kloroplast görmek fotosentezi doğrudan göstermez; ölçülebilir etki gerekir.</div></li></ol></div>
  <div class="card"><h3>Orta · İpek böceği tırtılı dut yapraklı bir kutuda iki gün gözleniyor; ikinci bir kutuya tırtılsız yaprak konuyor. Terazi: tırtıllı kutuda yaprak 20,0 g → 12,8 g; tırtılsız kutuda 20,0 g → 18,4 g; tırtıl 1,2 g → 1,9 g. Tırtıl kaç g yaprak yedi; hangi özellikler doğrudan gözlendi?</h3>
    <ol class="steps"><li>Tırtılsız kutu kontroldür: yaprak kendiliğinden 20,0 − 18,4 = 1,6 g su kaybetti.<div class="why">Kontrol, yalnız tırtıla bağlı değişimi ayırır.</div></li>
    <li>Tırtıllı kutuda azalma 20,0 − 12,8 = 7,2 g; yenen ≈ 7,2 − 1,6 = 5,6 g, günde ≈ 2,8 g.<div class="why">Kuruma iki kutuda eşit kabul edilir ve toplam azalmadan çıkarılır.</div></li>
    <li>Tırtıl 0,7 g ağırlaştı: yediğinin yaklaşık %12,5'i vücuduna katıldı. Doğrudan gözlenen: beslenme, büyüme, boşaltım (dışkı).<div class="why">Kalan kütlenin dışkı ve solunumla gittiği dolaylı bir çıkarımdır; kaynakla doğrulanır.</div></li></ol></div>
  <div class="card"><h3>Orta · Bir öğrenci performans görevi için balkondaki domates fidesini ve kafesteki muhabbet kuşunu seçiyor. Büyüme, beslenme, uyarılara tepki ve enerji üretimi için gözlem planı yap.</h3>
    <ol class="steps"><li>Büyüme: fide boyu cetvelle, her gün aynı saatte. Kuşun üç günde ölçülebilir büyümesi beklenmez; "gözlenmedi" yazılır.<div class="why">Üç gün her özelliği görmeye yetmeyebilir; görülmeyeni uydurmak yerine not etmek bilimseldir.</div></li>
    <li>Beslenme: kuşun yem yemesi doğrudan; fidenin besin üretmesi dolaylı (ışıkta CO₂ tüketimi, kaynakla doğrulama).<div class="why">Ototrofun beslenmesi gözle görülmez; ölçülebilir etkisi aranır.</div></li>
    <li>Uyarılara tepki: kuş sese başını çevirir; fide pencereye eğilir. İkisinde de doğrudan.<div class="why">Ortak özelliği iki canlıda da doğrudan gözlemek raporun en güçlü kanıtıdır.</div></li>
    <li>Enerji üretimi: kuşta soluk alıp verme hareketleri sayılır, fidede karanlıkta CO₂ artışı ölçülür; ikisi de dolaylı kanıttır.<div class="why">Hücredeki enerji üretimi görülmez; hareket sayısı ve CO₂ onun etkileridir.</div></li></ol></div>
  <div class="card"><h3>Fen lisesi · Kurdele çiçeği ve hamster raporundan cümleler: (1) "Hamsterın kütlesi 3 günde 112 g'dan 115 g'a çıktı: büyüme." (2) "Kurdele çiçeği pencereye doğru eğildi: uyarılara tepki." (3) "İki canlı da hücrelerden oluşur." (4) "Kurdele çiçeği gece canlılık göstermez, çünkü hareket etmez." Değerlendir ve sonucu düzelt.</h3>
    <ol class="steps"><li>(1) Ölçüm doğrudan ama 3 g, yeme ve dışkıya bağlı günlük dalgalanma olabilir; "büyüme" için daha uzun süre, hep aynı saatte tartım gerekir.<div class="why">Çıkarım, verinin taşıyabileceğinden büyük olmamalı.</div></li>
    <li>(2) Doğru ve doğrudan; açıölçer ve aynı açıdan fotoğrafla desteklenir.<div class="why">Nicel kanıt yorumu güçlendirir.</div></li>
    <li>(3) Doğru ama doğrudan gözlem değil: dolaylı olduğu ve kaynağı yazılmalı.<div class="why">Bilinen bilgi gözlem yerine geçmez.</div></li>
    <li>(4) Kanıtsız ve yanlış: hareketsizlik canlılık yokluğu değildir; bitkide solunum gece de sürer.<div class="why">Gözlenmeyen özellik "yok" sayılmaz; dolaylı ölçümle sınanır.</div></li>
    <li>Sonuç: "Doğrudan gözlenen ortak özellik: uyarılara tepki. Hücresel yapı ikisinde de kaynakla doğrulandı."<div class="why">Ortak özellik tanımı hangi kanıta dayandığını söyler.</div></li></ol></div>
  <div class="card"><h3>Fen lisesi · <b>Bilgi:</b> Gerçek boy = görüntü boyu ÷ büyütme. 400 kez büyüten bir ışık mikroskobunda yoğurt örneğindeki çubuk biçimli hücreler 0,8 mm, yanak hücreleri 8 mm uzunluğunda görünüyor; yanak hücresinin ortasında koyu bir çekirdek seçiliyor. Hücre tiplerini değerlendir.</h3>
    <ol class="steps"><li>Yanak hücresi: 8 mm ÷ 400 = 0,02 mm = 20 μm. Çubuk hücre: 0,8 mm ÷ 400 = 0,002 mm = 2 μm.<div class="why">Birimi μm'ye çevirmek, tablodaki tipik boyutlarla karşılaştırmayı sağlar.</div></li>
    <li>Yanak hücresi: 20 μm ve çekirdek görülüyor → ökaryot.<div class="why">Çekirdeğin görülmesi ökaryotun belirleyici ölçütüdür.</div></li>
    <li>Çubuk hücre: 2 μm ve çekirdek seçilmiyor → büyük olasılıkla prokaryot (yoğurt bakterisi). Ama ışık mikroskobunda bu kadar küçük hücrenin içi seçilemez; sonuç kaynakla doğrulanır.<div class="why">"Görülmedi" ile "yok" aynı değildir; aracın sınırı çıkarıma yazılır.</div></li></ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Sonunda kaydet; değerlendirme öğretmenine iletilir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Ortak özellikler</b>On bir özellik dört grupta: yapı, madde ve enerji, denge ve yanıt, süreklilik. Hepsi bir arada ve hücre temelinde.</div>
    <div class="card"><b>Doğrudan ve dolaylı</b>Doğrudan: duyu ve basit araç (cetvel, terazi, termometre, kronometre). Dolaylı: ölçülebilir etki (CO₂, ısı, sabit vücut sıcaklığı) ve çıkarım, kaynakla doğrulama.</div>
    <div class="card"><b>Gözlem formu</b>Aynı saatler, birimli ölçüm, ortam koşulları, nitel not; gözlem ve çıkarım ayrı sütunda; ölçülemeyen boş ve gerekçeli; canlıya saygı.</div>
    <div class="card"><b>Hücre tipi ve beslenme</b>Prokaryot: çekirdek zarı yok (bakteri, arke). Ökaryot: çekirdek zarı ve zarlı organeller var. Ototrof (fotosentetik, kemosentetik), heterotrof (yiyerek, çürükçül, parazit), miksotrof.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Tek bir özelliği canlılık kanıtı saymak: tuz kristali de büyür; özellikler bir arada aranır.</li>
    <li>Bilinen bilgiyi gözlem sanmak: "hücrelerden oluşur" doğrudan gözlem değildir, kaynakla doğrulanan dolaylı bilgidir.</li>
    <li>Formu düzensiz doldurmak: farklı saatler, birimsiz sayılar, ölçülemeyen saati tahminle doldurmak, beklenmeyen veriyi silmek.</li>
    <li>Tek hücreliyi prokaryot sanmak: amip ve öglena tek hücreli ökaryottur.</li>
    <li>Bitkilerin solunum yapmadığını sanmak: ışıkta da solunum sürer; BTB'nin mavileşmesi yalnız net CO₂ tüketimini gösterir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div><b>Hafta 12 · Virüsler canlı mı?</b> Bu haftanın ortak özellikler listesini virüslere uygulayacağız: yapı ve genel çoğalma, bakteriyofajların antibiyotiklere alternatif tedavide kullanımı ve virüslerin canlı yaşamına olumlu katkıları (BİY.9.1.4 c). Ara değerlendirme AD-2 Hafta 12'den sonra, Hafta 5-12 (H5–H12) kapsamında.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> Bir öğrenci \"Salyangozlar en çok geceleri etkindir\" bilgisini tek bir forum yazısında buluyor; başka güvenilir bir kaynakta bulamıyor. Bu bilgiyi doğrulama tablosuna nasıl kaydetmelidir?","o":["\"Doğrulanamadı\" sonucu ve \"tek kaynak\" notuyla","\"Doğrulandı\" sonucuyla, çünkü bilgi bir kaynakta yazıyor","\"Çürütüldü\" sonucuyla, çünkü ikinci kaynak bulunamadı","Kaynağını yazmadan, kendi gözlemiymiş gibi"],"a":0,"e":"Tek kaynakla sınanamayan bilgi kesin gibi yazılmaz; \"doğrulanamadı\" sonucu ve \"tek kaynak\" notuyla kaydedilir. İkinci kaynağın bulunamaması bilgiyi çürütmez. Başkasının bilgisini kendi gözlemi gibi yazmak dürüstlüğe aykırıdır. Bu hafta kendi gözleminle sınayabilirsin."},
 {"s":"<span class='tag'>2 hafta önce</span> Hücre teorisi \"Bütün canlılar hücrelerden oluşur ve her hücre önceden var olan bir hücreden oluşur\" der. Bilimin doğasına göre bu teoriyle ilgili hangisi doğrudur?","o":["İncelenen bütün canlılarla desteklenmiştir; ona uymayan sağlam bir kanıt bulunursa gözden geçirilir","Yeterince kanıtlandığı için artık değişmez bir bilimsel kanuna dönüşmüştür","Yalnız mikroskopla görülebilen küçük canlılar için geçerli bir açıklamadır","Bir bilim insanının kişisel görüşüdür, bu nedenle gözlemle sınanamaz"],"a":0,"e":"Teori çok sayıda kanıtla desteklenen kapsamlı bir açıklamadır ve yeni kanıtla gözden geçirilebilir; kanıtlanınca kanuna dönüşmez. Hücre teorisi bütün canlılar için geçerlidir ve gözlemle sınanır: bu hafta \"hücresel yapı\" ortak özelliği olarak karşımıza çıkıyor."},
 {"s":"<span class='tag'>Köprü: Matematik</span> Bir tere fidesinin boyu üç gün boyunca h(g) = 9g + 25 kuralına uyuyor (g: gün, h: mm). Hangi yorum doğrudur?","o":["Fide her gün 9 mm uzar; gözlem başında (g = 0) boyu 25 mm'dir","Fide her gün 25 mm uzar; gözlem başında boyu 9 mm'dir","3. günün sonunda fidenin boyu 27 mm olur","Fidenin boyu her gün iki katına çıkar"],"a":0,"e":"Doğrusal fonksiyonda g'nin katsayısı (9) her gün eklenen miktar, sabit terim (25) başlangıç değeridir. 3. gün: 9 · 3 + 25 = 52 mm; 27 mm sabit terimi unutmaktır. İki katına çıkma doğrusal değil üstel büyümedir."}]

QUIZ_L=[
 {"s":"Bir öğrenci saksıdaki sardunyayı üç gün gözlüyor. Aşağıdakilerden hangisini çıplak gözle ya da basit bir araçla doğrudan gözlemleyebilir?","o":["Üç gün içinde yeni bir yaprağın açılmasını","Yaprak hücrelerinde zarla çevrili çekirdek bulunmasını","Bitkinin karanlıkta çevresine CO₂ vermesini","Hücrelerinde yapım ve yıkım tepkimelerinin sürmesini"],"a":0,"e":"Yeni yaprak gözle görülür (büyüme ve gelişme). Çekirdek mikroskop ya da kaynak, CO₂ verme ölçülebilir bir etki, metabolizma tepkimeleri çıkarım gerektirir: dolaylıdır."},
 {"s":"Bağırsakta yaşayan bir bakteri (<i>E. coli</i>) ile insan karaciğer hücresinin ikisinde de bulunan yapı hangisidir?","o":["Ribozom","Zarla çevrili çekirdek","Mitokondri","Kloroplast"],"a":0,"e":"Ribozom, hücre zarı ve DNA her iki hücre tipinde de vardır. Zarla çevrili çekirdek ve mitokondri yalnız ökaryotta; kloroplast yalnız bitki ve alg hücrelerinde bulunur."},
 {"s":"Üç günlük bir gözlemde verilerin birbiriyle karşılaştırılabilir olması için en önemli kural hangisidir?","o":["Ölçümlerin her gün aynı saatlerde ve aynı araçla yapılması","Her kayıtta canlıyla ilgili duygu ve beğenilerin ayrıntılı anlatılması","Beklentiye uymayan ölçümlerin karışıklık yaratmaması için tablodan çıkarılması","Ölçülemeyen saatlerin bir önceki günün aynı saatindeki değerle doldurulması"],"a":0,"e":"Aynı saat ve aynı araç, farkın canlıdan mı ölçümden mi geldiğini ayırmayı sağlar. Duygular ölçülemez; veriyi silmek çarpıtma, tahminle doldurmak uydurmadır."},
 {"s":"Heterotrof beslenmeyle ilgili hangisi doğrudur?","o":["Hazır organik besin alınır; yiyerek, emerek ya da konaktan","Işık enerjisiyle CO₂ ve sudan kendi organik besinini üretir","Yalnız hayvanlar âleminde görülen bir beslenme çeşididir","Hazır besin alan canlının solunum yapmasına gerek kalmaz"],"a":0,"e":"Heterotrof hazır organik besin alır: hayvanlar yiyerek, mantarlar ve birçok bakteri çürükçül olarak emerek, parazitler canlı bir konaktan. Mantarlar ve birçok bakteri de heterotroftur; besin üretmek ototrofun özelliğidir; her canlı solunum yapar."},
 {"tag":"bağlam","s":"Bir mısır fidesinin boyu (mm) cetvelle ölçülüyor: 1. gün 08.00: 40 · 20.00: 46 · 2. gün 08.00: 54 · 20.00: 59 · 3. gün 08.00: 64. Fide hangi 12 saatlik aralıkta en çok uzamıştır?","o":["1. gün 20.00 ile 2. gün 08.00 arası","2. gün 20.00 ile 3. gün 08.00 arası","1. gün 08.00 ile 20.00 arası","2. gün 08.00 ile 2. gün 20.00 arası"],"a":0,"e":"Aralık farkları: 6, 8, 5, 5 mm. En çok uzama 1. gün 20.00 ile 2. gün 08.00 arasında (8 mm). En büyük ölçüm (64 mm) son kayıttır ama uzama miktarı değildir: hız farkla bulunur."},
 {"tag":"bağlam","s":"Kapalı bir tüpe bir canlı ve yeşil BTB çözeltisi konuyor; tüp aydınlıkta bekletiliyor. 4 saat sonra çözelti sarı oluyor. Bu sonuç tek başına hangisini gösterir?","o":["Canlının o koşulda ürettiği CO₂'nin tükettiğinden fazla olduğunu","Canlının kesinlikle heterotrof beslenen bir canlı olduğunu","Canlının ışıkta bile hiçbir koşulda fotosentez yapamayan bir canlı olduğunu","Canlının hücresinde zarla çevrili çekirdek bulunmadığını"],"a":0,"e":"Sarıya dönüş net CO₂ artışını gösterir. Işık zayıfsa bir bitki de net CO₂ verebilir; bu yüzden heterotrofluk ya da fotosentez yapamama kesinleşmez. Renk hücre tipi hakkında bilgi vermez."},
 {"s":"Bir öğrenci \"Tek hücreli canlıların hepsi prokaryottur\" diyor. Bu iddiayı çürütmek için en uygun kanıt hangisidir?","o":["Tek hücreli maya hücresinde zarla çevrili çekirdek bulunması","Bakteri hücrelerinde zarla çevrili çekirdek bulunmaması","Bitkilerin ve hayvanların çok hücreli canlılar olması","Arkelerin de bakteriler gibi tek hücreli canlılar olması"],"a":0,"e":"Bir genellemeyi çürütmek için ona uymayan tek bir sağlam örnek yeter: maya tek hücrelidir ama çekirdek zarı vardır, ökaryottur. Öteki seçenekler iddiayla çelişmez."},
 {"s":"Bir öğrenci bir canlının homeostazi gösterdiğini dolaylı gözlemle ortaya koymak istiyor. En uygun ölçüm planı hangisidir?","o":["Ortam sıcaklığı değişirken vücut sıcaklığını düzenli ölçüp karşılaştırmak","Canlının bir saat boyunca kaç kez yer değiştirdiğini sayıp gözlem formuna kaydetmek","Canlının boyunu üç gün boyunca her gün aynı saatte cetvelle ölçmek","Canlının bir öğünde yediği besinin kütlesini terazide bir kez tartmak"],"a":0,"e":"Homeostazi iç ortamın dengede tutulmasıdır; ortam değişirken iç değerin (vücut sıcaklığı) sabit kalması onun ölçülebilir etkisidir. Öteki ölçümler hareket, büyüme ve beslenmeyle ilgilidir."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Küsküt (<i>Cuscuta</i>), klorofil taşımayan, sarı-turuncu ipliksi gövdesiyle başka bitkilere sarılan ve emeçleriyle onların iletim borularından besin alan bir bitkidir.<br>Bir bağda asmalara sarılmış küsküt görülüyor. Küskütün beslenme çeşidi ve bunu destekleyen gözlem hangisidir?","o":["Parazit heterotrof: yeşil değil, canlı konağa emeçlerle bağlı","Fotosentetik ototrof: bir bitkidir ve bütün bitkiler fotosentez yapar","Çürükçül heterotrof: ölü bitki kalıntılarını dışarıda sindirip emer","Kemosentetik ototrof: ışık kullanmadan kendi besinini üretir"],"a":0,"e":"Klorofil yok, besin canlı bir konaktan alınıyor: parazit heterotrof. \"Bitki = ototrof\" genellemesi bu örnekte geçersizdir. Konak canlıdır, bu yüzden çürükçül değildir."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Kireç suyu CO₂ ile bulanıklaşır.<br>Bir öğrenci iki kapalı kavanoza eşit miktarda nemli bahçe toprağı koyuyor; birindeki toprağı önceden fırında bir saat ısıtıp soğutuyor. Her kavanoza açık bir kap kireç suyu yerleştiriyor. İki gün sonra yalnız ısıtılmamış topraklı kavanozdaki kireç suyu bulanık. En uygun sonuç hangisidir?","o":["Toprakta gözle görülmeyen, solunum yapan canlılar vardır; ısıtma onları öldürmüştür","Toprağın kendisi canlıdır, çünkü bir kavanozda CO₂ üretmiştir","Isıtılmış kavanozda hiç canlı bulunmadığı için deney geçersizdir","Bahçe toprağındaki canlıların hepsinin prokaryot olduğu kanıtlanmıştır"],"a":0,"e":"Isıtılmış toprak kontrol grubudur; fark, canlıların solunumuyla açıklanır. Toprak bir ortamdır, canlı değildir. Kontrol grubunun boş çıkması deneyi geçersiz kılmaz, tersine gerekir. Hücre tipi bu düzenekle belirlenemez."},
 {"s":"Üç canlı için gözlem verileri: K: tek hücreli, zarla çevrili çekirdekli; ışıkta fotosentez yapar, karanlıkta ortamdaki organik maddeyi alarak yaşar. L: çekirdeksiz; karanlık toprakta, amonyak gibi maddelerin tepkimelerinden aldığı enerjiyle CO₂'den organik madde üretir. M: çok hücreli, kloroplastı yok; besinini yutup vücudunda sindirir. Hangi eşleştirme doğrudur?","o":["K: ökaryot, miksotrof · L: prokaryot, kemosentetik ototrof · M: ökaryot, heterotrof","K: prokaryot, fotosentetik ototrof · L: prokaryot, heterotrof · M: ökaryot, heterotrof","K: ökaryot, heterotrof · L: ökaryot, kemosentetik ototrof · M: ökaryot, çürükçül heterotrof","K: ökaryot, miksotrof · L: prokaryot, fotosentetik ototrof · M: prokaryot, heterotrof"],"a":0,"e":"K çekirdek zarlı (ökaryot), hem üretir hem hazır alır (miksotrof). L çekirdeksiz (prokaryot), ışıksız kimyasal enerjiyle üretir (kemosentetik ototrof). M çok hücreli ve yutarak beslenir (ökaryot heterotrof)."},
 {"tag":"bağlam","s":"Aynı paketten alınan tere tohumları aynı saksıya ekiliyor. 3. günün sonunda 10 fidenin boyları 18 ile 31 mm arasında. Bu veriden hangi sonuç çıkarılabilir?","o":["Boy farkı doğrudan gözlenmiştir; farkın kalıtsal mı ortamdan mı olduğu bu veriyle ayırt edilemez","Farkın tamamı kalıtsaldır, çünkü tohumların hepsi aynı paketten alınmıştır","Kısa kalan fideler büyüme özelliği göstermediği için cansız sayılmalıdır","Fideler aynı türden olduğundan bu fark yalnız ölçüm hatasından kaynaklanır"],"a":0,"e":"Bireyler arası fark cetvelle doğrudan görülür. Varyasyon kalıtsal farktır; ama aynı saksıdaki konum, ışık ya da su farkı da boyu etkiler: ayırmak için kontrollü deney gerekir. Kısa fide de büyümüştür; 13 mm'lik fark cetvelin hatasından çok büyüktür."},
 {"open":True,"s":"Performans görevine hazırlık: Çevrenden iki canlı seç. (a) Her biri için üç gün boyunca doğrudan gözleyebileceğin iki özelliği, kullanacağın aracı ve birimi yaz. (b) Dolaylı gözlemlenebilen bir özellik için tahminini ve onu sınayacak ölçülebilir bir etkiyi yaz. (c) Gözlem sırasında uyacağın iki etik kuralı yaz.","ans":"Örnek: Saksıdaki fesleğen ve bahçedeki karıncalar. (a) Fesleğen: boy (cetvel, mm), ışığa eğilme (açıölçer, derece). Karınca: yuvadan bir dakikada çıkan karınca sayısı (kronometre, sayı/dk), şeker parçasına ulaşma süresi (kronometre, s). (b) Tahmin: fesleğen solunum yapar; karanlıkta kapalı bir düzenekte kireç suyu bulanıklaşır ya da BTB sarıya döner; sonuç iki güvenilir kaynakla doğrulanır. (c) Bitkiyi koparmamak, yuvayı bozmamak; gözlemden sonra elleri yıkamak.","e":"Ölçütler: her özellik için uygun araç ve birim; doğrudan ile dolaylının doğru ayrılması; ölçülebilir etkinin somut olması; etik kuralların canlıya saygıya dayanması."},
 {"open":True,"s":"Bir arkadaşın \"Kuru fasulye tohumları cansızdır, çünkü üç gün izlesek de hiçbir değişiklik göstermez\" diyor. <b>Bilgi:</b> Kuru tohumda metabolizma çok yavaştır; tohum su alınca hızlanır ve çimlenme başlar. (a) Bu çıkarımdaki hatayı doğrudan ve dolaylı gözlem kavramlarıyla açıkla. (b) Tohumların canlılığını dolaylı olarak sınayan, kontrol gruplu bir düzenek tasarla: gruplar, ölçülecek etki, araç ve beklenen sonuç.","ans":"(a) Değişiklik görülmemesi canlılık özelliği olmadığını göstermez; yavaş metabolizma doğrudan görülmez, ölçülebilir etkisiyle (CO₂, ısı) sınanmalıdır. (b) Grup A: ıslatılıp çimlenmeye bırakılan tohumlar; grup B (kontrol): haşlanıp soğutulan aynı sayıda tohum. Her grup kapalı bir kavanozda, yanında kireç suyu (ya da termos içinde termometre). Beklenen: A'da kireç suyu bulanıklaşır ya da sıcaklık artar, B'de belirgin değişim olmaz. Sonuç: canlı tohumlar solunum yapar.","e":"Ölçütler: \"gözlenmedi\" ile \"yok\" ayrımı; kontrol grubunun tek farkının canlılık olması; ölçülebilir etkinin ve aracın belirtilmesi; beklenen sonucun karşılaştırmalı yazılması."}]

# ---------------- Test yapısı kontrolleri ----------------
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
# test sayıları: S5 seçenekleri ve açıklaması veriyle aynı
assert '8 mm' in QUIZ_L[4]['e'] and '6, 8, 5, 5' in QUIZ_L[4]['e'] and '13 mm' in QUIZ_L[11]['e']
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# ---- kit_ek içerikleri (Dur ve dene, tahmin, tekrar) de denetime girer ----
EK=json.load(open('kit_ek/biy-h11.json',encoding='utf-8'))
_ekq=J(EK.get('kontrol',[]))+J(EK.get('tahmin',[]))+J(EK.get('tekrar',[]))
# "Fen lisesi derinliği (program dışı)" kutusuna özgü terimler teste, mini sorulara, Dur ve dene ve tekrar kartlarına girmesin
_qm=(J(QUIZ_L)+J(MINI_L)+_ekq).lower()
for w in ['thiomargarita','pepin','guadeloupe','mangrov','2 cm']:
    assert w not in _qm, w
# Üst sınıf ve program dışı içerik yok (bağışıklık 11. sınıf; bitki hormonları; ATP ayrıntısı)
for w in ['bağışıklık','antikor','oksin','auksin','hormon','atp','tilakoid','peptidoglikan']:
    assert w not in (SEC+J(QUIZ_L)+J(MINI_L)+_ekq).lower(), w
# Önceki haftaların çok kullanılan kalıpları tekrar edilmesin (bakteri bölünme hesabı, antibiyotik-virüs, arke-bakteri farkı)
for w in ['ikiye bölün','antibiyotik','histon','2ⁿ','2^']:
    assert w not in (J(QUIZ_L)+J(MINI_L)+_ekq).lower(), w
# Test seçenekleri ile tekrar kartları ve Dur ve dene arasında aynı metin yok
_tk=[_plain(k['on']+' '+k['arka']).lower() for k in EK['tekrar']]+[_plain(q['s']).lower() for q in EK['kontrol']]
for q in _mc:
    assert not any(_plain(q['o'][0]).lower() in t for t in _tk), q['o'][0]
for q in EK['kontrol']:
    assert q['a']==0 and len(set(q['o']))==4
assert not any(_plain(q['s'])[:60] in _plain(J(QUIZ_L)) for q in EK['kontrol'])
# uzun tire yok
for blk in [SEC,J(QUIZ_L),J(MINI_L),_ekq,J(DDI),J(GWHY)]:
    assert '—' not in blk

SIM=r"""
/* ortak */
function tx(svg,x,y,t,o){const a=Object.assign({x,y,'text-anchor':'middle','font-size':'14',fill:css('--ink')},o||{});svg.appendChild(el('text',a,t));}
function hx(c){c=(c||'').trim();if(c[0]==='#'){if(c.length===4)c='#'+c[1]+c[1]+c[2]+c[2]+c[3]+c[3];return [1,3,5].map(i=>parseInt(c.slice(i,i+2),16));}const m=c.match(/\d+/g);return m?m.slice(0,3).map(Number):[128,128,128];}
function mix(a,b,u){const A=hx(a),B=hx(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*u)).join(',')+')';}
const f1=x=>String(Math.round(x*10)/10).replace('.',',');
/* --- Gözlem notu ayıklayıcı --- */
const DDC=['Doğrudan','Dolaylı','Gözlem değil'],DDI=__DDI__;let DD=[];
function ddInit(){$('#ddReset').onclick=ddDraw;ddDraw();}
function ddDraw(){DD=DDI.map(()=>null);$('#ddList').innerHTML=DDI.map((x,i)=>'<div class="q ddq"><div>'+(i+1)+') '+x.t+'</div><div class="ctrl" id="dds'+i+'"></div><div class="ddfb" id="ddf'+i+'"></div></div>').join('');
  DDI.forEach((x,i)=>k5seg($('#dds'+i),DDC,-1,k=>{DD[i]=k;ddFb(i);}));ddSum();}
function ddFb(i){const x=DDI[i],ok=DD[i]===x.c,f=$('#ddf'+i);f.className='ddfb '+(ok?'ok':'no');f.innerHTML=(ok?'✔ Doğru: ':'✘ Bu not <b>'+DDC[x.c]+'</b>: ')+x.w;ddSum();}
function ddSum(){const n=DD.filter(v=>v!==null).length,ok=DD.filter((v,i)=>v===DDI[i].c).length;
  $('#ddOut').innerHTML='Sınıflanan: <b>'+n+' / '+DDI.length+'</b> · doğru: <b>'+ok+'</b>'+(ok===DDI.length?' · <span class="okc">Tamam: doğrudan gözlem duyu ve basit araçla, dolaylı gözlem ölçülebilir etkiden çıkarımla yapılır.</span>':'');}
/* --- BTB tüpleri --- */
const BTR=__BTR__,BTN=['Boş','Su veba otu','Salyangoz','İkisi'];
let BT={c:1,l:0,t:0,run:false,raf:0,last:0};
function btNet(){const sn=BT.c===2||BT.c===3,pl=BT.c===1||BT.c===3,r=(sn?BTR.s:0)+(pl?BTR.b:0),f=(pl&&BT.l===0)?BTR.f:0;return {r,f,n:r-f,sn,pl};}
function btCol(x){const g=css('--ok');return x<=0?mix(g,css('--def'),Math.min(1,-x/4)):mix(g,css('--warn'),Math.min(1,x/4));}
function btName(x){return x<=-4?'mavi':x<-1?'mavi-yeşil':x<=1?'yeşil':x<4?'sarı-yeşil':'sarı';}
function btInit(){k5seg($('#btTup'),BTN,BT.c,i=>{BT.c=i;btNew();});k5seg($('#btIs'),['☀ Işık','☾ Karanlık'],BT.l,i=>{BT.l=i;btNew();});
  $('#btT').addEventListener('input',()=>{btStop();BT.t=+$('#btT').value;btDraw();});
  $('#btGo').onclick=()=>{if(BT.run){btStop();return;}if(BT.t>=6)BT.t=0;if(!motionOn()){BT.t=6;btDraw();return;}BT.run=true;$('#btGo').textContent='⏸ Durdur';BT.last=performance.now();BT.raf=requestAnimationFrame(btLoop);};
  $('#btRs').onclick=()=>{btStop();BT={c:1,l:0,t:0,run:false,raf:0,last:0};btInit();};btDraw();}
function btNew(){btStop();BT.t=0;btDraw();}
function btStop(){BT.run=false;cancelAnimationFrame(BT.raf);$('#btGo').textContent='▶ Başlat';}
function btLoop(ts){if(!BT.run)return;const dt=Math.min(0.05,Math.max(0,(ts-BT.last)/1000));BT.last=ts;BT.t=Math.min(6,BT.t+dt*1.2);btDraw();if(BT.t>=6){btStop();return;}BT.raf=requestAnimationFrame(btLoop);}
function btDraw(){const N=btNet(),x=N.n*BT.t,svg=$('#btSvg');svg.innerHTML='';$('#btT').value=BT.t;$('#btTo').value=f1(BT.t)+' saat';
  const ink=css('--ink'),ink2=css('--ink2');
  if(BT.l===0){svg.appendChild(el('circle',{cx:28,cy:30,r:14,fill:css('--gold')}));tx(svg,28,66,'ışık',{'font-size':'14'});}
  else{svg.appendChild(el('path',{d:'M34 16 A14 14 0 1 0 34 44 A11 11 0 1 1 34 16 Z',fill:ink2}));tx(svg,28,66,'karanlık',{'font-size':'14'});}
  svg.appendChild(el('rect',{x:72,y:66,width:86,height:132,rx:18,fill:btCol(x)}));
  svg.appendChild(el('rect',{x:68,y:20,width:94,height:182,rx:22,fill:'none',stroke:ink2,'stroke-width':3}));
  svg.appendChild(el('rect',{x:62,y:12,width:106,height:12,rx:4,fill:ink2}));
  if(N.pl){svg.appendChild(el('path',{d:'M105 196 C102 160 110 130 104 92',fill:'none',stroke:css('--navy'),'stroke-width':4}));
    [[104,170,-1],[106,146,1],[104,122,-1],[105,100,1]].forEach(p=>svg.appendChild(el('ellipse',{cx:p[0]+p[2]*12,cy:p[1],rx:12,ry:5,fill:css('--navy'),transform:'rotate('+(p[2]*-25)+' '+(p[0]+p[2]*12)+' '+p[1]+')'})));}
  if(N.sn){svg.appendChild(el('ellipse',{cx:132,cy:188,rx:20,ry:7,fill:css('--gold')}));svg.appendChild(el('circle',{cx:136,cy:176,r:11,fill:css('--gold2'),stroke:css('--gold'),'stroke-width':3}));}
  const X0=190,W=176,mk=X0+W*(Math.max(-6,Math.min(6,x))+6)/12;
  [-6,-3,0,3,6].forEach((v,k)=>svg.appendChild(el('rect',{x:X0+k*W/5,y:118,width:W/5,height:22,fill:btCol(v)})));
  svg.appendChild(el('path',{d:'M'+mk+' 114 l-7 -11 h14 Z',fill:ink}));
  tx(svg,X0+W*0.1,160,'mavi');tx(svg,X0+W*0.5,160,'yeşil');tx(svg,X0+W*0.9,160,'sarı');
  tx(svg,X0+W/2,186,'CO₂ az  ←  →  CO₂ çok',{fill:ink2,'font-size':'13'});
  tx(svg,X0+W/2,34,'Süre: '+f1(BT.t)+' / 6 saat',{'font-size':'15','font-weight':'700'});
  tx(svg,X0+W/2,62,'Solunum +'+N.r+'  Fotosentez −'+N.f,{fill:ink2});
  tx(svg,X0+W/2,86,'Net: '+(N.n>0?'+':'')+N.n+' birim/saat',{fill:ink2});
  let s=BTN[BT.c]+' · '+(BT.l===0?'ışık':'karanlık')+' · '+f1(BT.t)+' saat · renk <b>'+btName(x)+'</b>.';
  if(BT.c===0)s+=' Kontrol tüpü: canlı yok, CO₂ değişmez.';
  else if(N.n>0)s+=' Verilen CO₂ tüketilenden fazla: çözelti sarıya gider.';
  else if(N.n<0)s+=' Fotosentezle tüketilen CO₂ solunumla verilenden fazla: çözelti maviye gider.';
  else s+=' Verilen ve tüketilen CO₂ eşit: renk değişmez, ama solunum sürüyor.';
  $('#btOut').innerHTML=s;}
/* --- Üç günlük gözlem --- */
const GF=__GF__,GFEAT=__GFEAT__,GOK=__GOK__,GWHY=__GWHY__;
let GC={i:0,t:0,run:false,raf:0,last:0,rec:[],tch:{},tu:0};
function gcInit(){GC={i:0,t:0,run:false,raf:0,last:0,rec:GF.sl.map(()=>false),tch:{},tu:0};
  $('#gcNext').onclick=gcNext;$('#gcRec').onclick=()=>{if(GC.run||GC.t!==GF.sl[GC.i])return;GC.rec[GC.i]=true;gcDraw();};
  $('#gcTouch').onclick=()=>{if(GC.run)return;GC.tch[GC.i]=1;GC.tu=performance.now()+1500;gcDraw();setTimeout(gcDraw,1600);};
  $('#gcAll').onclick=()=>{gcStop();GC.rec=GF.sl.map(()=>true);GC.i=GF.sl.length-1;GC.t=GF.sl[GC.i];gcDraw();};
  $('#gcRs').onclick=()=>{gcStop();gcInit();};$('#gcEv').onclick=gcEval;
  $('#gcFeat').innerHTML='<p class="sub">Doğrudan gözlenen özellikleri işaretle:</p>'+GFEAT.map((f,k)=>'<div class="gcf"><b>'+f+'</b><label><input type="checkbox" id="gct'+k+'"> Tere</label><label><input type="checkbox" id="gcs'+k+'"> Salyangoz</label></div>').join('');
  $('#gcFb').innerHTML='';gcDraw();}
function gcStop(){GC.run=false;cancelAnimationFrame(GC.raf);}
function gcNext(){if(GC.run||GC.i>=GF.sl.length-1)return;const goal=GF.sl[GC.i+1];if(!motionOn()){GC.i++;GC.t=goal;gcDraw();return;}
  GC.run=true;GC.last=performance.now();const lp=ts=>{if(!GC.run)return;const dt=Math.min(0.05,Math.max(0,(ts-GC.last)/1000));GC.last=ts;GC.t=Math.min(goal,GC.t+dt*7);
    if(GC.t>=goal){GC.run=false;GC.i++;GC.t=goal;gcDraw();return;}gcDraw();GC.raf=requestAnimationFrame(lp);};GC.raf=requestAnimationFrame(lp);}
function gcAt(a){const s=GF.sl,t=GC.t;let k=0;while(k<s.length-2&&t>s[k+1])k++;const u=Math.max(0,Math.min(1,(t-s[k])/(s[k+1]-s[k])));return a[k]+(a[k+1]-a[k])*u;}
function gcDraw(){const svg=$('#gcSvg');svg.innerHTML='';const t=GC.t,hr=(8+t)%24,day=hr>=8&&hr<20,ink=css('--ink'),ink2=css('--ink2'),nv=css('--navy');
  svg.appendChild(el('rect',{x:0,y:0,width:380,height:210,fill:day?css('--sky'):css('--line')}));
  if(day)svg.appendChild(el('circle',{cx:22,cy:24,r:12,fill:css('--gold')}));else svg.appendChild(el('path',{d:'M26 12 A12 12 0 1 0 26 36 A9 9 0 1 1 26 12 Z',fill:ink2}));
  const gun=Math.floor(t/24)+1,sa=Math.round(hr*10)/10,hh=Math.floor(sa),mm=Math.round((sa-hh)*60);
  tx(svg,190,24,gun+'. gün · '+String(hh).padStart(2,'0')+'.'+String(mm).padStart(2,'0')+' · oda '+Math.round(gcAt(GF.oda))+' °C',{'font-size':'15','font-weight':'700'});
  /* tere saksısı ve cetvel */
  const h=gcAt(GF.tere),a=gcAt(GF.aci)*Math.PI/180,py=176,sc=3;
  svg.appendChild(el('path',{d:'M40 '+py+' h90 l-10 28 h-70 Z',fill:css('--gold')}));
  [55,70,85,100,115].forEach((x0,k)=>{const L=h*sc*(0.92+0.04*(k%3)),x1=x0-L*Math.sin(a),y1=py-L*Math.cos(a);
    svg.appendChild(el('line',{x1:x0,y1:py,x2:x1,y2:y1,stroke:css('--ok'),'stroke-width':2.5}));svg.appendChild(el('ellipse',{cx:x1-4,cy:y1,rx:6,ry:3.5,fill:css('--ok')}));svg.appendChild(el('ellipse',{cx:x1+4,cy:y1,rx:6,ry:3.5,fill:css('--ok')}));});
  svg.appendChild(el('line',{x1:142,y1:py,x2:142,y2:py-120,stroke:ink2,'stroke-width':2}));
  [0,10,20,30,40].forEach(v=>{const y=py-v*sc;svg.appendChild(el('line',{x1:142,y1:y,x2:150,y2:y,stroke:ink2}));if(v%20===0)tx(svg,166,y+5,String(v),{'font-size':'13',fill:ink2});});
  tx(svg,84,py-130,'← pencere',{'font-size':'13',fill:ink2});
  /* salyangoz kutusu */
  svg.appendChild(el('rect',{x:196,y:60,width:176,height:140,rx:8,fill:css('--paper'),stroke:ink2}));
  svg.appendChild(el('ellipse',{cx:250,cy:150,rx:42,ry:28,fill:css('--ok')}));
  const mar=gcAt(GF.mar),dis=Math.round(gcAt(GF.dis));
  for(let k=0;k<Math.round(mar*2);k++)svg.appendChild(el('circle',{cx:226+(k%4)*15,cy:138+Math.floor(k/4)*14,r:5,fill:css('--paper')}));
  for(let k=0;k<dis;k++)svg.appendChild(el('circle',{cx:310+(k%4)*10,cy:186-Math.floor(k/4)*9,r:3,fill:ink}));
  const akt=!day,tch=performance.now()<GC.tu,sx=akt&&!tch?300-30*Math.sin(t):334,cek=tch||!akt;
  if(!cek)svg.appendChild(el('ellipse',{cx:sx,cy:110,rx:22,ry:7,fill:css('--gold')}));
  svg.appendChild(el('circle',{cx:sx+(cek?0:6),cy:cek?108:98,r:12,fill:css('--gold2'),stroke:css('--gold'),'stroke-width':3}));
  tx(svg,284,80,tch?'kabuğuna çekildi':(akt?'salyangoz etkin':'salyangoz kabuğunda'),{'font-size':'13',fill:ink2});
  /* okuma ve form */
  const atS=!GC.run&&t===GF.sl[GC.i];let o='Tere boyu ≈ <b>'+Math.round(h)+' mm</b> · eğilme ≈ '+Math.round(gcAt(GF.aci))+'° · yenen marul ≈ '+f1(mar)+' cm² · dışkı '+dis;
  o+=atS?(GC.rec[GC.i]?'<br>Bu gözlem kaydedildi.':'<br>Gözlem saati: "📋 Kaydet" ile forma yaz.'):'<br>Zaman ilerliyor…';
  $('#gcOut').innerHTML=o;$('#gcRec').disabled=!atS||GC.rec[GC.i];
  let tb='<tr><th>Gün, saat</th><th>°C</th><th>Tere (mm)</th><th>Eğilme (°)</th><th>Yenen marul (cm²)</th><th>Dışkı</th><th>Not</th></tr>';
  GF.sl.forEach((s,k)=>{if(!GC.rec[k])return;const nt=(GF.akt[k]?'salyangoz etkin':'salyangoz kabuğunda')+(GC.tch[k]?'; dokununca kabuğa çekildi':'');
    tb+='<tr><td>'+GF.lab[k]+'</td><td>'+GF.oda[k]+'</td><td>'+GF.tere[k]+'</td><td>'+GF.aci[k]+'</td><td>'+f1(GF.mar[k])+'</td><td>'+GF.dis[k]+'</td><td>'+nt+'</td></tr>';});
  $('#gcTab').innerHTML=tb+'<tr><td colspan="7">Kayıt: '+GC.rec.filter(Boolean).length+' / 9</td></tr>';}
function gcEval(){let ok=0,h='';const rows=[];
  GFEAT.forEach((f,k)=>{[['tere','Tere','gct'],['sal','Salyangoz','gcs']].forEach(o=>{const want=GOK[o[0]].includes(k),got=$('#'+o[2]+k).checked;if(want===got)ok++;
    if(want||got)rows.push('<li>'+(want===got?'✔ ':'✘ ')+'<b>'+o[1]+' · '+f+'</b>: '+(want?'':'doğrudan gözlenmedi. ')+GWHY[o[0]][k]+'</li>');});});
  const n=GC.rec.filter(Boolean).length;
  h='Doğru işaret: <b>'+ok+' / 12</b>'+(n<9?' · forma '+n+' / 9 kayıt girdin; kanıt için hepsini kaydet.':'');
  if(ok===12)h+=' · <span class="okc">İki canlıda da doğrudan gözlenen ortak özellik: uyarılara tepki. Beslenme salyangozda doğrudan, terede dolaylı.</span>';
  $('#gcFb').innerHTML=h+(rows.length?'<ul>'+rows.join('')+'</ul>':'<br>Hiçbir kutu işaretlenmedi.');}
$('#themeBtn').addEventListener('click',()=>{btDraw();gcDraw();});
function stopAll(){if(BT.run)btStop();if(GC.run){gcStop();GC.t=GF.sl[GC.i];gcDraw();}}
""".replace('__DDI__',J(DDI)).replace('__BTR__',J(BTR)).replace('__GF__',J(GF)).replace('__GFEAT__',J(GFEAT)).replace('__GOK__',J(GOK)).replace('__GWHY__',J(GWHY))

# ---------------- Yapı denetimleri ----------------
CODES=['BİY.9.1.4']
CRUMB='Biyoloji · Tema 1 Yaşam · Hafta 11 · '+', '.join(CODES)
t1=SEC.split('id="t1"')[1].split('id="t2"')[0]
assert all(c in CRUMB and c in t1 for c in CODES) and 'Program çıktıları' in t1
for bad in ['Ali Han','{{']: assert bad not in SEC+MINI+QUIZ+SIM
assert SEC.count('class="sim"')==3 and SEC.count('Bu simülasyon neyi gösteriyor?')==3 and SEC.count('class="hint"')==3
assert SEC.count('↺ Sıfırla')==3
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2 and t3.count('<b>Bilgi:</b>')>=1
assert SEC.count('Fen lisesi derinliği (program dışı)')==1 and 'Performans görevi şablonu' in t5
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==3 and t4.count('<b>Sonuç:</b>')==3 and t4.count('<b>Analiz:</b>')==3
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and 'H5–H12' in t8 and 'Hafta 12' in t8 and t8.count('class="card"')==4
assert 'requestAnimationFrame' in SIM and 'k5seg' in SIM and 'setInterval' not in SIM
# Metindeki sayılar betikteki hesaplarla aynı
for s in ['0,5 mm/saat','günde yaklaşık 12 mm','30 mm ÷ 60 saat','21 × 4 = 84','15 × 4 = 60','%29','20,0 − 18,4 = 1,6','7,2 − 1,6 = 5,6','≈ 2,8 g','%12,5','0,02 mm = 20 μm','0,002 mm = 2 μm','0,1 mm (100 μm)','0,001 mm']:
    assert s in SEC, s
print('why:',t6.count('class="why"'))
# HTML metninde çıplak "<" kalmasın (etiket dışı)
for blk in [SEC]+[q["s"] for q in QUIZ_L+MINI_L]+[o for q in _mc+MINI_L for o in q["o"]]+[q["e"] for q in QUIZ_L+MINI_L]:
    assert not _re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]

OUT='biy-h11.html'
build({'TITLE':'Biyoloji 9 · Hafta 11 · Canlıların Ortak Özellikleri: Gözlem ve Veri Kaydı','CRUMB':CRUMB,'SUBTITLE':'Doğrudan ve dolaylı gözlemlenebilen canlılık özellikleri, gözlem formu ve veri kaydı, prokaryot ve ökaryot, beslenme çeşitleri; üç günlük gözlem görevi','PALETTE':PALETTES['biy'],'FOOT':'Fen Lisesi 9 · Biyoloji · Tema 1 · Hafta 11','KEY':'ah9-biy-h11','PACKAGE':'Biyoloji 9 · Tema 1 · Hafta 11 · Canlıların ortak özellikleri: gözlem ve veri kaydı','PAKET':'biy-h11','HAFTA':'11','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'ddInit();btInit();gcInit();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024
