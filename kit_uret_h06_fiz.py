import json, math, re
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
R2,R3=math.sqrt(2),math.sqrt(3)
close=lambda a,b,t=1e-6:abs(a-b)<t
g=10   # bu paketteki tek g seçimi: Dünya yüzeyi için g = 10 m/s² (= 10 N/kg)

# ---------- sayısal doğrulamalar (metindeki her sayı burada yeniden hesaplanır) ----------
# Konu 3.2 ivme örnekleri: otobüs 15 m/s -> 0, 3 s ; bisiklet 0 -> 6 m/s, 4 s
assert (0-15)/3==-5 and 6/4==1.5
# Konu 3.3: 6 N / 2 kg = 3 ; 1200 kg, 3600 N -> 3 m/s² ; birim N/kg = m/s²
assert 6/2==3 and 3600/1200==3
# Konu 3.4 kitap 2 kg: G = N = 20 N ; top 0,5 kg -> 5 N
assert 2*g==20 and 0.5*g==5
# Konu 3.5: elmanın Dünya'yı çekmesi 1 N -> Dünya'nın ivmesi ≈ 1,7×10^-25 m/s²
assert 1.6e-25<1/6e24<1.7e-25
# Konu 3.6 tablo: 50 kg'lık öğrencinin ağırlığı
GT=[('Dünya (bu paketteki hesap değeri)',10,500),('Ekvator, deniz seviyesi',9.78,489),('Kuzey Kutbu',9.83,491.5),('Everest zirvesi',9.76,488),
    ('Uzay istasyonu yüksekliği (≈ 400 km)',8.7,435),('Ay',1.6,80),('Mars',3.7,185),('Jüpiter (bulut tepeleri)',24.8,1240)]
for _,gg,w in GT: assert close(50*gg,w)
assert round(9.81*(6371/6771)**2,1)==8.7 and round(8.7/9.8,2)==0.89     # uzay istasyonu: yüzeyin ≈ %89'u
assert round(9.8/1.6)==6 and round(3.7/9.8,2)==0.38 and round(24.8/9.8,1)==2.5
assert close(50*1.6/10,8)       # Ay'da baskül 50 kg'lık öğrenciye 8 "kg"
assert 5*g/5==g and 1*g/1==g                                            # serbest düşme: 5 kg ve 1 kg aynı ivme
# Günlük 1 otobüs: 15 m/s, 3 s -> 5 m/s² ; 60 kg -> 300 N ; ağırlık 600 N ; kaza 0,1 s -> 150 m/s², 9000 N = 15 kat
assert 15/3==5 and 60*5==300 and 60*g==600 and close(15/0.1,150) and close(60*15/0.1,9000) and close(9000/600,15)
# Günlük 2 bisiklet: 80 kg ; 120 − 40 = 80 N -> 1 m/s²
assert 120-40==80 and 80/80==1
# Günlük 3 deprem: zemin ivmesi 3 m/s² ; 25 kg TV -> 75 N ; 80 kg dolap -> 240 N
assert 25*3==75 and 80*3==240
# Günlük 4 liman vinci: 20 000 kg ; G = 200 000 N ; hızlanırken 0,5 m/s² -> 210 000 N ; yavaşlarken 190 000 N
MC=20000; assert MC*g==200000 and MC*(g+0.5)==210000 and MC*(g-0.5)==190000
# Çözümlü T1: 20 N / 5 kg = 4 ; 40 N -> 8 ; 10 kg -> 2
assert 20/5==4 and 40/5==8 and 20/10==2
# Çözümlü T2: 45 kg ; Dünya 450 N ; Ay 72 N ; baskül Ay'da 7,2 "kg"
assert 45*g==450 and close(45*1.6,72) and close(45*1.6/10,7.2)
# Çözümlü O1: 50 kg koli, itme 180 N, sürtünme 80 N -> 100 N -> 2 m/s²
assert 50*g==500 and 180-80==100 and 100/50==2
# Çözümlü O2: deney tablosu -> 4 kg ; ikinci araba ivmeler iki katı -> 2 kg ; birleşik 6 kg, 9 N -> 1,5 m/s²
FT=[(2,0.5),(4,1.0),(6,1.5),(8,2.0)]
assert all(close(F/a,4) for F,a in FT) and all(close(F/(2*a),2) for F,a in FT) and 9/(4+2)==1.5
# Çözümlü F1: asansör 60 kg, a = 1,5 -> 690 / 600 / 510 N ; baskül 69 / 60 / 51
assert 60*(g+1.5)==690 and 60*g==600 and 60*(g-1.5)==510
# Çözümlü F2: Kartepe kızak 20 kg, 80 N yatayla 60° -> yatay 40 N, düşey 40√3 ≈ 69,3 N ; a = 2 ; N = 200 − 40√3 ≈ 130,7 N
assert close(80*0.5,40) and close(80*R3/2,40*R3) and round(40*R3,1)==69.3 and 40/20==2 and round(20*g-40*R3,1)==130.7
# Test
assert 10/2==5                                                         # Q2
assert (1500-300)/400==3 and 1500/400==3.75 and 1800/400==4.5           # Q7
assert 8/2==4 and 8/4==2 and (8/2)/(8/4)==2                              # Q8
assert 50*(g+2)==600 and 50*g==500 and 50*(g-2)==400 and 50*2==100       # Q10
assert 24/(3+5)==3 and 5*3==15 and 3*3==9 and 24/3==8                    # Q11
assert 40*3==120 and 120/80==1.5 and 120/80/2==0.75                       # Q12
assert close(120*1.6,192) and 120*0.5==60 and 120*g==1200                # Açık 2
# MINI
assert 40-25==15
assert close(20*R3/2,10*R3) and round(10*R3,1)==17.3 and 20*0.5==10 and round(10*R2,1)==14.1
# Simülasyonlar
for v0 in (10,15,20):
    for b in (2,5,8): assert v0**2/(2*b)>0.6        # kemersiz yolcu her ayarda ön panele çarpar (göreli yol > 0,6 m)
assert [60*b for b in (2,5,8)]==[120,300,480]        # kemer / koltuk sırtı kuvveti
assert [round(math.sqrt(2*0.6*b),1) for b in (2,5,8)]==[1.5,2.4,3.1]   # çarpma anındaki göreli hız
assert 1.5*g==15 and 20*g==200 and (600-500)/50==2 and 80*g==800 and 240/80==3   # SCD senaryoları
assert 150/50==3 and 3*0.5==1.5 and 120/80==1.5 and 120/40==3 and 120/60==2      # etki-tepki hazır ayarları
assert all(close(F/2.5*2.5,F) for F in range(13))   # gizemli araba 2,5 kg

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Otobüs fren yapınca seni öne iten ne?</h1>
  <p class="lead">Geçen haftanın hazırlık sorusu: sabit hızla giden bir otobüste ayakta duran yolcuya etki eden net kuvvet <b>sıfırdır</b>; hız sabitse hareket durumu değişmiyor demektir. Otobüs aniden fren yapınca yolcu öne savrulur, ama yolcuyu öne <em>iten</em> bir kuvvet yoktur. Fren otobüsü yavaşlatır; yolcunun gövdesini yavaşlatan bir şey yoksa gövde eski hızıyla gitmeye devam eder. Otobüs yolcunun "altından" yavaşlar. Cisimlerin hareket durumunu koruma eğiliminin adı <b>eylemsizliktir</b>; bu, Newton'un birinci yasasıdır.</p>
  <div class="card">
    <p>Geçen hafta net kuvvetin sıfır olduğu durumu (denge) inceledik. Bu hafta Isaac Newton'un 1687'de yazdığı üç yasayla kuvvet ile hareketi birbirine bağlıyoruz: net kuvvet sıfırsa ne olur (<b>1. yasa</b>), sıfır değilse hareket <em>ne kadar</em> değişir (<b>2. yasa</b>, F = m·a), ve kuvvetler neden hep çiftler hâlinde ortaya çıkar (<b>3. yasa</b>, etki-tepki). Yasaları kullanmak için bir de araç öğreneceğiz: <b>serbest cisim diyagramı</b>. Son olarak gündelik dilde hep karıştırılan iki kavramı ayıracağız: <b>kütle</b> ve <b>ağırlık</b>.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Ay'da bir astronot kolayca zıplar, sırtındaki ağır yaşam destek ünitesini taşıyabilir: her şey "hafiftir". Ama Ay'ın yüzeyinde duran büyük bir kayayı yana doğru itip hızlandırmak, Dünya'dakiyle tam olarak aynı zordur. Ay'da "hafif" olan bir kaya, itmeye neden "ağır" gelir? Cevap, kütle ile ağırlığın farkında (3.6 ve Etkileşim sekmesi).</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Kuvvet ve Hareket)</div>Newton'un birinci yasasını (eylemsizlik) açıklamak ve ani fren, emniyet kemeri gibi olaylarla ilişkilendirmek · ivmeyi hızın birim zamandaki değişimi olarak tanımlamak · net kuvvet, kütle ve ivme arasındaki ilişkiyi (F⃗<sub>net</sub> = m·a⃗) deney verisi ve kuvvet–ivme grafiğiyle keşfetmek; birim analiziyle newtonu temel birimlerle yazmak · bir cisme etki eden kuvvetleri serbest cisim diyagramıyla göstermek ve ΣF = m·a ile sonuç çıkarmak · etki-tepki kuvvet çiftlerini tanımak ve dengeleyen kuvvetlerden ayırt etmek · kütle ile ağırlığı karşılaştırmak; ağırlığın g'ye bağlı olarak yerden yere değiştiğini açıklamak.</div>
  <div class="box warn"><div class="t">Bu paketteki g değeri</div>Bütün hesaplarda Dünya yüzeyi için <b>g = 10 m/s²</b> (= 10 N/kg) alınır. Gerçek ortalama değer yaklaşık 9,8 m/s²'dir ve yerden yere biraz değişir (3.6). Bir soru başka bir değer verirse o değer kullanılır.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: net kuvvet ve denge</b><p>Net kuvvet, kuvvetlerin vektörel toplamıdır. Net kuvvet sıfırsa cisim dengededir ve hareket durumu değişmez: duruyorsa durur, hareket ediyorsa sabit hızla gider. Bu ilkeye geçen hafta ad vermedik; bu hafta adı <b>Newton'un birinci yasası</b>. Net kuvvet sıfır değilse ne olur? Cevap ikinci yasada.</p></div>
    <div class="card"><b>2 hafta önce: vektörlerde işlemler</b><p>Açılı bir kuvvet dik bileşenlerine ayrılır; özel üçgenler (3-4-5, 45-45-90, 30-60-90) ile tam bulunur. Bu hafta iple çekilen bir kızakta kızağı ileri hızlandıranın yalnız <b>yatay bileşen</b> olduğunu göreceğiz. Newton yasaları her eksende ayrı ayrı uygulanır: ΣF<sub>x</sub> = m·a<sub>x</sub>, ΣF<sub>y</sub> = m·a<sub>y</sub>.</p></div>
    <div class="card"><b>4 hafta önce: ölçme ve birimler</b><p>Türetilmiş birimler temel birimlerin çarpım ve bölümleridir; boyut analizi bir formülün birimlerinin tutarlı olup olmadığını sınar. Bu hafta newtonun nereden geldiğini göreceğiz: 1 N = 1 kg·m/s². Kütle (kg) temel, kuvvet (N) türetilmiş bir büyüklüktür.</p></div>
    <div class="card"><b>Dersler arası köprü: Matematik H5 ve Fizik H3</b><p>Matematik H5: f(x) = ax + b doğrusal fonksiyonu. Kütle sabitken F = m·a, b = 0 olan bir doğrusal fonksiyondur: kuvvet–ivme grafiği orijinden geçen bir doğru ve <b>eğimi kütledir</b>. Fizik H3: bir vektörün pozitif bir sayıyla çarpımı aynı yönlü bir vektördür. Kütle pozitif bir skaler olduğu için m·a⃗, a⃗ ile aynı yöndedir: <b>ivme her zaman net kuvvetle aynı yöndedir</b>.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Newton'un birinci yasası: eylemsizlik</h3>
  <p>Gündelik deneyim bize yanlış bir şey söyler: bir kutuyu itmeyi bırakınca kutu durur; öyleyse "hareketin sürmesi için kuvvet gerekir". Antik çağda Aristoteles böyle düşünüyordu. <b>Galileo</b> bu düşünceyi bir düşünce deneyiyle yıktı: kutuyu durduran şey itmenin bitmesi değil, <b>sürtünmedir</b>. Yüzey kayganlaştıkça kutu daha uzağa gider; sürtünme hiç olmasaydı hızını kaybetmeden sonsuza dek giderdi. Newton bunu bir yasa olarak yazdı.</p>
  <div class="formula"><div class="m">F⃗<sub>net</sub> = 0⃗ &nbsp;⇔&nbsp; hareket durumu değişmez</div><div class="why">Duran cisim durmaya, hareket eden cisim aynı hızla ve aynı doğrultuda gitmeye devam eder. Geçen haftanın dengesi bu yasanın kendisidir.</div></div>
  <p>Cisimlerin hareket durumunu koruma eğilimine <b>eylemsizlik</b> denir. Eylemsizliğin ölçüsü <b>kütledir</b>: kütlesi büyük olan cismin hareket durumunu değiştirmek daha zordur. Boş bir market arabasını harekete geçirmek ve durdurmak kolaydır; dolu arabada ikisi de zorlaşır.</p>
  <ul>
    <li><b>Emniyet kemeri:</b> araç ani fren yaptığında yolcunun gövdesi eski hızıyla gitmeye devam eder; kemer gövdeye geriye doğru kuvvet uygulayarak onu araçla birlikte yavaşlatır.</li>
    <li><b>Halı silkelemek:</b> halı hızla hareket ettirilince toz taneleri yerinde kalmaya "çalışır" ve halıdan ayrılır.</li>
    <li><b>Ketçap şişesi:</b> aşağı doğru sallanan şişe aniden durdurulunca içindeki ketçap hareketine devam eder ve ağza doğru akar.</li>
    <li><b>Kartın üstündeki bozuk para:</b> bardağın üstündeki kart hızla fiskelenince para kartla birlikte gitmez, bardağın içine düşer.</li>
  </ul>
  <div class="box warn"><div class="t">Tuzaklar</div>1) "Eylemsizlik bir kuvvettir" yanlış: eylemsizlik cismin bir <em>özelliğidir</em>; uygulayanı yoktur, serbest cisim diyagramına çizilmez. &nbsp; 2) "Ani frende yolcuyu öne iten bir kuvvet vardır" yanlış: yolcu yalnızca eski hızını korur, araç yavaşlar. &nbsp; 3) "Kuvvet bitince cisim durur" yanlış: kuvvet bitince cisim, o anki hızıyla gitmeye devam eder; duruyorsa bunu sürtünme ya da başka bir kuvvet yapmıştır.</div>

  <h3>3.2 İvme: hız ne kadar hızlı değişiyor?</h3>
  <p>Net kuvvet sıfır değilse hareket durumu, yani hız değişir. Bu değişimin ölçüsü <b>ivmedir</b>: hızdaki değişimin, bu değişimin gerçekleştiği süreye oranı.</p>
  <div class="formula"><div class="m">a⃗ = Δv⃗ / Δt &nbsp;·&nbsp; birimi (m/s)/s = m/s²</div><div class="why">"3 m/s²" demek "hız her saniye 3 m/s değişiyor" demektir. Birim, H2'deki boyut analiziyle bulunur.</div></div>
  <ol class="steps">
    <li><b>Yavaşlama:</b> bir otobüs 15 m/s hızdan 3 s'de duruyor. a = (0 − 15) / 3 = −5 m/s²: büyüklüğü 5 m/s², yönü harekete zıt.<div class="why">İşaret, ileri yönü + seçtiğimiz için eksi çıktı: ivme harekete zıt yönde. Yavaşlayan bir aracın ivmesi geriye doğrudur.</div></li>
    <li><b>Hızlanma:</b> duran bir bisiklet 4 s'de 6 m/s hıza ulaşıyor. a = 6 / 4 = 1,5 m/s², hareket yönünde.</li>
  </ol>
  <div class="box def"><div class="t">İvme vektöreldir</div>İvme hızla aynı yöndeyse cisim hızlanır, hıza zıt yöndeyse yavaşlar. "İvme" kelimesi gündelik dildeki "hızlanma" ile aynı şey değildir: fren yapan bir arabanın da ivmesi vardır. Hareketin konum ve hız grafikleriyle ayrıntılı incelenmesi H7 ve H8'in konusu; bu hafta ivmeyi yalnızca tanım olarak kullanacağız.</div>
  <div class="sim">
    <h3>Ani fren: kemerli ve kemersiz yolcu</h3>
    <div class="hint">Bir otomobilin içini yandan görüyorsun (araç sağa gidiyor). Durumu (ani fren, ani kalkış, sabit hız), hızı ve hızın her saniyede ne kadar değiştiğini seç; kemeri tak ya da çıkar, sonra başlat. Görev: kemersiz yolcuyu öne iten bir kuvvet var mı? Yolcu arabaya göre neden öne kayıyor? Ani kalkışta yolcuyu kim hızlandırıyor? (Yolcu 60 kg; koltuk sürtünmesi ihmal ediliyor.)</div>
    <div class="ctrl">
      <label>Durum <select id="frMode" style="font:inherit;padding:6px;border-radius:8px"><option value="fren" selected>ani fren</option><option value="kalkis">ani kalkış</option><option value="sabit">sabit hız</option></select></label>
      <label>Başlangıç hızı <input type="range" id="frV0" min="10" max="20" step="5" value="15"><output id="frV0o">15</output> m/s</label>
    </div>
    <div class="ctrl">
      <label>Hız değişimi <select id="frB" style="font:inherit;padding:6px;border-radius:8px"><option value="2">yumuşak: her saniye 2 m/s</option><option value="5" selected>sert: her saniye 5 m/s</option><option value="8">çok sert: her saniye 8 m/s</option></select></label>
      <label><input type="checkbox" id="frBelt"> Emniyet kemeri takılı</label>
    </div>
    <div class="ctrl"><button id="frGo">▶ Başlat</button><button class="alt" id="frReset">Baştan al</button></div>
    <div class="svgwrap"><svg id="frSvg" viewBox="0 0 720 270" role="img" aria-label="Fren yapan otomobilde yolcu"></svg></div>
    <div class="readout" id="frOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Eylemsizliği: kemersiz yolcuya fren sırasında yatay bir kuvvet etki etmez, bu yüzden yere göre hızı değişmez; yavaşlayan araçtır. Yolcunun arabaya göre öne "kayması" bundandır, ön panele de bu hızla çarpar. Kemer, yolcuya geriye doğru F = m·a kadar kuvvet uygulayarak onu araçla birlikte yavaşlatır. Ani kalkışta yolcuyu hızlandıran kuvveti koltuk sırtı uygular; yolcu "geriye itilmez", geride kalmak üzereyken öne itilir.</div>

  <h3>3.3 Newton'un ikinci yasası: F = m·a</h3>
  <p>Hava rayında (neredeyse sürtünmesiz) bir arabayla deney yapalım. Arabaya uygulanan net kuvveti iki katına çıkarınca ivme de iki katına çıkar. Kuvveti aynı tutup arabanın üstüne kendi kütlesi kadar yük koyunca ivme yarıya iner. Yani ivme net kuvvetle <b>doğru</b>, kütleyle <b>ters</b> orantılıdır.</p>
  <div class="formula"><div class="m">F⃗<sub>net</sub> = m·a⃗ &nbsp;&nbsp;(a = F<sub>net</sub> / m)</div><div class="why">F, cisme etki eden kuvvetlerden biri değil, hepsinin <b>vektörel toplamıdır</b>. İvme her zaman net kuvvetle aynı yöndedir.</div></div>
  <div class="box def"><div class="t">Birim analizi: newton nereden geliyor?</div>F = m·a'nın birimleri: kg · m/s² = <b>kg·m/s²</b>. Bu türetilmiş birime <b>newton</b> denir: <b>1 N, 1 kg'lık bir cisme 1 m/s² ivme kazandıran net kuvvettir.</b> Ters yönden: a = F/m'nin birimi N/kg = (kg·m/s²)/kg = m/s². Örnek: 2 kg'lık bir cisme 6 N net kuvvet etki ederse a = 6 N / 2 kg = 3 N/kg = 3 m/s².</div>
  <div style="overflow-x:auto"><table>
    <tr><th>Değişiklik</th><th>İvmeye etkisi</th><th>Neden</th></tr>
    <tr><td>Kütle aynı, net kuvvet 2 katı</td><td>2 katı</td><td>a ∝ F (doğru orantı)</td></tr>
    <tr><td>Net kuvvet aynı, kütle 2 katı</td><td>yarısı</td><td>a ∝ 1/m (ters orantı)</td></tr>
    <tr><td>Net kuvvet 2 katı, kütle 2 katı</td><td>değişmez</td><td>oran aynı kalır</td></tr>
    <tr><td>Net kuvvet sıfır</td><td>sıfır</td><td>1. yasa: 2. yasanın özel durumu</td></tr>
  </table></div>
  <p><b>Grafikle düşünmek:</b> aynı arabayla farklı kuvvetler uygulayıp ölçülen ivmeleri grafiğe dökersek (düşey eksen F, yatay eksen a) noktalar <b>orijinden geçen bir doğru</b> üzerine dizilir. Doğrunun eğimi ΔF/Δa = m, yani <b>kütledir</b> (Matematik H5: f(x) = ax doğrusunda eğim a). Kütlesi büyük arabanın doğrusu daha diktir. Örnek: 1200 kg'lık bir otomobile 3600 N net kuvvet etki ederse a = 3600 / 1200 = 3 m/s².</p>
  <div class="box warn"><div class="t">Tuzaklar</div>1) F = m·a'ya uygulanan kuvvetlerden <em>birini</em> koymak: sürtünme ya da direnç varsa önce net kuvvet bulunur. &nbsp; 2) İvmeyi hareket yönünde sanmak: fren yapan arabanın ivmesi, net kuvvet gibi, harekete zıttır. &nbsp; 3) "Kuvvet hızla orantılıdır" sanmak: kuvvet hızı değil, hızın <em>değişimini</em> belirler. Sabit hızla giden cisimde net kuvvet sıfırdır.</div>
  <div class="sim">
    <h3>Kuvvet–ivme deneyi: kütleyi değiştir</h3>
    <div class="hint">Sürtünmesiz bir rayda araba var. Kütleyi seç, net kuvveti kaydır ve "Ölç ve grafiğe ekle" ile noktayı grafiğe koy (düşey eksen kuvvet, yatay eksen ivme). Aynı kütle için en az iki ölçüm yap: noktalar nasıl diziliyor, doğrunun eğimi neye eşit? Sonra başka bir kütle dene. Görev: kütlesi gizli "gizemli araba"nın kütlesini grafikten bul.</div>
    <div class="ctrl">
      <label>Araba <select id="faM" style="font:inherit;padding:6px;border-radius:8px"><option value="1">1 kg</option><option value="2" selected>2 kg</option><option value="4">4 kg</option><option value="x">gizemli araba</option></select></label>
      <label>Net kuvvet F <input type="range" id="faF" min="0" max="12" step="1" value="6"><output id="faFo">6</output> N</label>
    </div>
    <div class="ctrl"><button id="faAdd">Ölç ve grafiğe ekle</button><button class="alt" id="faAuto">Otomatik: F = 2, 4, 6, 8, 10 N</button><button class="alt" id="faClr">Grafiği temizle</button></div>
    <div class="svgwrap"><svg id="faSvg" viewBox="0 0 720 340" role="img" aria-label="Araba ve kuvvet-ivme grafiği"></svg></div>
    <div class="readout" id="faOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Kütle sabitken ivmenin net kuvvetle doğru orantılı olduğunu: kuvvet–ivme noktaları orijinden geçen bir doğru üzerindedir ve bu doğrunun eğimi (ΔF/Δa) cismin kütlesidir. Kütle büyüdükçe doğru dikleşir: aynı kuvvet daha küçük ivme verir. Kütleyi bilmediğimiz bir cismin kütlesini, kuvvet ve ivme ölçerek bulabiliriz; eylemsizliğin ölçüsü kütle böyle tanımlanır.</div>

  <h3>3.4 Serbest cisim diyagramı</h3>
  <p>Newton yasalarını kullanmanın ilk adımı, incelenen cismi çevresinden "ayırıp" ona etki eden bütün kuvvetleri oklarla göstermektir. Bu çizime <b>serbest cisim diyagramı</b> denir.</p>
  <ol class="steps">
    <li><b>Cismi seç</b> ve bir kutu ya da nokta olarak çiz.</li>
    <li><b>Alan kuvvetleri:</b> Dünya yakınındaki her cisme ağırlık (G = m·g) etki eder, aşağı doğru.</li>
    <li><b>Temas kuvvetleri:</b> cisme <em>değen</em> her şeyi tek tek bul: yüzey (normal kuvvet, sürtünme), ip (gerilme), el (itme, çekme), hava ya da su (direnç).<div class="why">Cisme hiçbir şey değmiyorsa (havadaki top) temas kuvveti de yoktur.</div></li>
    <li><b>Her kuvvetin uygulayanını söyle:</b> "Dünya → kitap", "masa → kitap". Uygulayanını söyleyemediğin bir kuvvet yoktur ("hareket kuvveti", "eylemsizlik kuvveti").</li>
    <li><b>Yalnız cisme etki edenleri çiz:</b> cismin başka cisimlere uyguladığı kuvvetler (örneğin kitabın masaya uyguladığı) başka cismin diyagramına aittir.</li>
    <li><b>Eksen seç ve yasayı uygula:</b> ΣF<sub>x</sub> = m·a<sub>x</sub>, ΣF<sub>y</sub> = m·a<sub>y</sub>.</li>
  </ol>
  <p><b>Örnekler:</b> masada duran 2 kg'lık kitap: ağırlık 20 N aşağı (Dünya → kitap), normal kuvvet 20 N yukarı (masa → kitap); ΣF = 0, a = 0. Dikey yukarı atılmış ve hâlâ yükselen 0,5 kg'lık top (hava direnci ihmal): <b>yalnız</b> ağırlık, 5 N aşağı. Top yukarı gittiği hâlde net kuvvet aşağıdır; bu yüzden yükselirken yavaşlar.</p>
  <div class="box warn"><div class="t">Tuzak: havadaki topa "elin kuvveti" çizmek</div>El topa ancak temas ettiği sürece kuvvet uygular (H5). Top elden çıktıktan sonra onu yukarı taşıyan bir kuvvet yoktur; yukarı gitmeye devam etmesi eylemsizliktir. Hareketin yönü ile net kuvvetin yönü aynı olmak zorunda değildir.</div>

  <h3>3.5 Newton'un üçüncü yasası: etki-tepki</h3>
  <p>Kuvvet bir etkileşimdir (H5): A cismi B cismine bir kuvvet uyguluyorsa, B cismi de A cismine aynı anda bir kuvvet uygular. Bu iki kuvvete <b>etki-tepki çifti</b> denir.</p>
  <div class="formula"><div class="m">F⃗<sub>A→B</sub> = −F⃗<sub>B→A</sub></div><div class="why">Eşit büyüklük, zıt yön, aynı doğrultu; aynı anda ortaya çıkar, aynı türdendir (ikisi de temas ya da ikisi de kütle çekim) ve <b>farklı cisimlere</b> etki eder.</div></div>
  <p><b>Neden birbirini götürmezler?</b> Net kuvvet <em>tek bir cisme</em> etki eden kuvvetlerle hesaplanır. Etki-tepki çiftinin kuvvetleri farklı cisimlere etki ettiği için aynı toplama hiç girmez.</p>
  <ul>
    <li><b>Yürümek:</b> ayak yeri geriye iter; yer ayağı ileri iter. Seni ileri götüren yerin kuvvetidir. Buzda yürüyememenin nedeni, yerin bu kuvveti yeterince uygulayamamasıdır.</li>
    <li><b>Roket:</b> roket sıcak gazları geriye doğru iter; gazlar roketi ileri iter. Roketin "itecek havaya" ihtiyacı yoktur; boşlukta da çalışır.</li>
    <li><b>Kürek çekmek:</b> kürek suyu geriye iter, su küreği (ve kayığı) ileri iter.</li>
    <li><b>Elma ve Dünya:</b> Dünya elmayı 1 N ile çekiyorsa elma da Dünya'yı 1 N ile çeker. Elmanın ivmesi 10 m/s², Dünya'nınki ise 1 N / 6×10<sup>24</sup> kg ≈ 1,7×10<sup>−25</sup> m/s²: kuvvetler eşit, ivmeler kütleyle ters orantılı.</li>
  </ul>
  <div style="overflow-x:auto"><table>
    <tr><th></th><th>Etki-tepki çifti</th><th>Dengeleyen kuvvetler</th></tr>
    <tr><td>Hangi cisme etki eder?</td><td>Farklı iki cisme</td><td>Aynı cisme</td></tr>
    <tr><td>Türleri</td><td>Hep aynı tür</td><td>Farklı olabilir (ağırlık ve normal kuvvet)</td></tr>
    <tr><td>Her zaman eşit mi?</td><td>Evet, her durumda</td><td>Yalnız dengede (hızlanan asansörde N ≠ G)</td></tr>
    <tr><td>Masadaki kitap örneği</td><td>Dünya → kitap ile kitap → Dünya; masa → kitap ile kitap → masa</td><td>Dünya → kitap (ağırlık) ile masa → kitap (normal kuvvet)</td></tr>
  </table></div>
  <div class="box warn"><div class="t">Tuzak: "Ağırlık ile normal kuvvet etki-tepkidir"</div>Masadaki kitaba etki eden ağırlık ve normal kuvvet eşit ve zıttır ama ikisi de <em>kitaba</em> etki eder ve türleri farklıdır (biri kütle çekim, biri temas). Ağırlığın tepkisi kitabın Dünya'yı çekmesidir; normal kuvvetin tepkisi kitabın masayı itmesidir.</div>

  <h3>3.6 Kütle ve ağırlık</h3>
  <div style="overflow-x:auto"><table>
    <tr><th></th><th>Kütle</th><th>Ağırlık</th></tr>
    <tr><td>Nedir?</td><td>Madde miktarı; eylemsizliğin ölçüsü</td><td>Bir gök cisminin (Dünya, Ay…) cisme uyguladığı kütle çekim kuvveti</td></tr>
    <tr><td>Skaler / vektörel</td><td>Skaler</td><td>Vektörel (yönü gök cisminin merkezine doğru)</td></tr>
    <tr><td>SI birimi</td><td>kilogram (kg)</td><td>newton (N)</td></tr>
    <tr><td>Ölçüm aracı</td><td>Eşit kollu terazi (kütleleri karşılaştırır)</td><td>Dinamometre (kuvvet ölçer)</td></tr>
    <tr><td>Yerden yere</td><td>Değişmez</td><td>g ile birlikte değişir</td></tr>
  </table></div>
  <div class="formula"><div class="m">G⃗ = m·g⃗ &nbsp;·&nbsp; bu pakette Dünya'da g = 10 N/kg = 10 m/s²</div><div class="why">g, 1 kg'a etki eden çekim kuvvetidir (N/kg). Aynı zamanda serbest düşme ivmesidir (m/s²); iki birim birbirine eşittir.</div></div>
  <p><b>g neden değişir?</b> g, gök cisminin kütlesine ve merkezine olan uzaklığa bağlıdır. Yükseldikçe merkezden uzaklaşırız ve g azalır. Dünya tam küre değildir, kutuplarda basıktır; ayrıca kendi ekseni çevresinde döner. Bu yüzden g kutupta en büyük, ekvatorda en küçüktür. Ay ve gezegenlerde ise bambaşkadır:</p>
  <div style="overflow-x:auto"><table>
    <tr><th>Yer</th><th>g (m/s²)</th><th>50 kg'lık öğrencinin ağırlığı</th></tr>
    %%GTABLE%%
  </table></div>
  <p style="font-size:14px;color:var(--ink2)">Ekvator, kutup, Everest, uzay istasyonu, Ay, Mars ve Jüpiter değerleri yaklaşık ölçüm değerleridir. İlk satır, bu paketteki hesaplarda kullanılan yuvarlatılmış değerdir.</p>
  <p>Öğrencinin kütlesi her satırda 50 kg'dır; değişen ağırlığıdır. <b>Banyo baskülü</b> aslında bir kuvvet ölçerdir: ölçtüğü kuvveti Dünya'nın g değerine bölerek ekranda "kg" gösterir. Ay'da aynı baskül 50 kg'lık öğrenciye 80 / 10 = 8 "kg" gösterir; yanılır. <b>Eşit kollu terazi</b> ise kütleleri karşılaştırdığı için Ay'da da 50 kg bulur (g sıfır olmadığı sürece).</p>
  <div class="box def"><div class="t">Neden bütün cisimler aynı ivmeyle düşer?</div>Hava direnci yoksa düşen cisme tek kuvvet etki eder: ağırlığı. İkinci yasa: a = G / m = m·g / m = g. 5 kg'lık topa 50 N, 1 kg'lık topa 10 N etki eder; ama ağır topun eylemsizliği de 5 kat büyüktür. İkisinin de ivmesi g'dir. 1971'de Apollo 15 astronotu Ay'da bir çekiç ile bir tüyü aynı anda bırakmış, havasız ortamda ikisi yere birlikte düşmüştü.</div>
  <div class="box warn"><div class="t">Tuzaklar</div>1) "Kilogram ağırlık birimidir" yanlış: kilogram kütle birimidir; ağırlık newton ile ölçülür. &nbsp; 2) "Ay'da kütle azalır" yanlış: azalan ağırlıktır; kütle (ve eylemsizlik) aynı kalır. Merak sorusundaki kayayı yana hızlandırmak bu yüzden Ay'da da aynı zordur. &nbsp; 3) "Uzayda g sıfırdır" yanlış: uzay istasyonunun yüksekliğinde g yüzeydekinin yaklaşık %89'udur. Astronotların ağırlıksız görünmesinin nedeni, istasyonla birlikte sürekli serbest düşmeleridir (yörüngede dolanmaları).</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Kocaeli'de şehir içi otobüs: ani fren ve tutamak</h3>
    <p><b>Durum:</b> Bir şehir içi otobüs 15 m/s hızla giderken önüne çıkan bir araç yüzünden sert fren yapıyor ve 3 s'de duruyor. Ayakta duran 60 kg'lık bir yolcu tutamağa tutunuyor.</p>
    <p><b>Kavramla bağ:</b> Yolcunun hareket durumunu değiştirmek (onu otobüsle birlikte yavaşlatmak) için yolcuya geriye doğru bir net kuvvet gerekir (1. ve 2. yasa). Bu kuvveti tutamak ve tabanın ayaklara uyguladığı sürtünme sağlar. Kuvvet yetmezse yolcu eski hızını korur ve öne savrulur.</p>
    <p><b>Hesap:</b> Otobüsün ivmesi a = 15 / 3 = 5 m/s² (geriye). Yolcunun da aynı ivmeyle yavaşlaması için gereken net kuvvet F = m·a = 60 · 5 = 300 N, geriye doğru. Bu, yolcunun ağırlığının (60 · 10 = 600 N) yarısı kadardır. Bir çarpışmada araç aynı hızdan 0,1 s'de durursa ivme 15 / 0,1 = 150 m/s², gereken kuvvet 60 · 150 = 9000 N olur: ağırlığın 15 katı.</p>
    <p><b>Sonuç:</b> Ayakta yolculukta tutunmak bir nezaket kuralı değil, fizik zorunluluğudur. Otomobillerde emniyet kemeri bu büyük kuvveti göğüs kafesi ve leğen kemiğine yayar; hava yastığı ise durma süresini uzatıp ivmeyi, dolayısıyla kuvveti küçültür.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · İzmit sahil yolunda bisiklet: yol seni ileri iter</h3>
    <p><b>Durum:</b> Bisiklet ve bisikletli birlikte 80 kg. Bisikletli kalkışta pedala basıyor; arka tekerlek yolu geriye doğru itiyor. Yolun tekerleğe uyguladığı ileri yönlü kuvvet 120 N, hava ve yuvarlanma dirençlerinin toplamı 40 N.</p>
    <p><b>Kavramla bağ:</b> Tekerlek yolu geriye iter (etki), yol da tekerleği aynı büyüklükte ileri iter (tepki, 3. yasa). Bisikleti hızlandıran bu dış kuvvettir; bisikletlinin pedala bastırması bisiklet-bisikletli sisteminin içindeki bir kuvvettir.</p>
    <p><b>Hesap:</b> İleri +: F<sub>net</sub> = 120 − 40 = 80 N. İvme a = 80 / 80 = 1 m/s²: hız her saniye 1 m/s artar. Hız arttıkça hava direnci de artar; direnç 120 N'a ulaşınca net kuvvet sıfır olur ve bisiklet sabit hızla gider (H5'teki denge).</p>
    <p><b>Sonuç:</b> Islak yaprakların ya da kumun üstünde kalkış zordur: tekerlek yolu itse de yol tekerleğe yeterli ileri kuvveti uygulayamaz, tekerlek boşa döner. Yürümek, koşmak ve araç kullanmak hep etki-tepkiye dayanır.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deprem anında eşyalar: eylemsizlik ve kütle</h3>
    <p><b>Durum:</b> Kocaeli'de bir evde güçlü bir deprem sırasında zemin yana doğru sarsılıyor. Bir anda zeminin yatay ivmesinin 3 m/s²'ye ulaştığını düşünelim. Sehpa üstünde 25 kg'lık bir televizyon, duvar kenarında 80 kg'lık dolu bir dolap var.</p>
    <p><b>Kavramla bağ:</b> Zemin ve ona bağlı mobilyalar hareket ederken üstteki eşyalar eylemsizlikleri yüzünden yerlerinde kalmaya "çalışır". Bir eşyanın zeminle birlikte hareket edebilmesi için ona F = m·a kadar yatay kuvvet uygulanmalıdır.</p>
    <p><b>Hesap:</b> Televizyon için 25 · 3 = 75 N, dolap için 80 · 3 = 240 N yatay kuvvet gerekir. Bu kuvvetleri yalnız sehpa ya da zeminle temas sağlayamazsa eşya kayar; uzun ve dar eşyalar devrilir.</p>
    <p><b>Sonuç:</b> Kütlesi büyük eşyalar daha büyük kuvvet ister; bu kuvveti güvenle sağlamanın yolu onları duvara kayış ya da L demiriyle sabitlemektir. Deprem hazırlığında "dolapları sabitle" önerisinin fiziği budur.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Körfez'de liman vinci: serbest cisim diyagramı iş başında</h3>
    <p><b>Durum:</b> Körfez'deki bir limanda vinç, 20 000 kg'lık dolu bir konteyneri gemiden kaldırıyor. Kaldırmaya başlarken konteyner 0,5 m/s² ivmeyle yukarı hızlanıyor, sonra sabit hızla yükseliyor, en sonda 0,5 m/s² ile yavaşlayarak duruyor.</p>
    <p><b>Kavramla bağ:</b> Konteynerin serbest cisim diyagramında iki kuvvet var: ağırlık (Dünya → konteyner, aşağı) ve halat gerilmesi (halat → konteyner, yukarı). Yukarı +: T − G = m·a.</p>
    <p><b>Hesap:</b> G = 20 000 · 10 = 200 000 N. Hızlanırken T = m(g + a) = 20 000 · 10,5 = 210 000 N; sabit hızda T = G = 200 000 N; yukarı çıkarken yavaşladığında (ivme aşağı) T = 20 000 · 9,5 = 190 000 N.</p>
    <p><b>Sonuç:</b> Halat ve vinç en çok kalkış anında zorlanır. Bu yüzden vinçler yükü yavaş yavaş, küçük ivmeyle kaldıracak şekilde çalıştırılır ve halatlar en büyük kuvvetin birkaç katını taşıyabilecek şekilde seçilir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Serbest cisim diyagramı kurucu</h3>
    <div class="hint">Bir durum seç ve açıklamayı oku. Aşağıdaki aday kuvvetlerden yalnız <b>incelenen cisme etki edenleri</b> seç; seçtiğin kuvvetler oklarla çizilir. Hazır olunca "Kontrol et": hangi kuvvetin yanlış ya da eksik olduğunu, nedeniyle birlikte görürsün. Doğru diyagramda net kuvvet ve ivme hesaplanır. (g = 10 m/s²; ok boyları büyüklük sırasını gösterir, ölçekli değildir.)</div>
    <div class="ctrl"><label>Durum <select id="scSel" style="font:inherit;padding:6px;border-radius:8px">%%SCOPTS%%</select></label></div>
    <p id="scDesc" style="font-size:15px"></p>
    <div class="ctrl" id="scBtns"></div>
    <div class="ctrl"><button id="scCheck">Kontrol et</button><button class="alt" id="scShow">Doğru diyagramı göster</button></div>
    <div class="svgwrap"><svg id="scSvg" viewBox="0 0 720 380" role="img" aria-label="Serbest cisim diyagramı"></svg></div>
    <div class="readout" id="scOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Serbest cisim diyagramının iki kuralını: her kuvvetin bir uygulayanı vardır ("hareket kuvveti", "eylemsizlik kuvveti" yoktur) ve yalnız incelenen cisme etki eden kuvvetler çizilir (etki-tepki çiftinin öbür üyesi başka cismin diyagramına aittir). Doğru diyagramdan ΣF = m·a ile ivme çıkar: yükselen topta hareket yukarı ama net kuvvet aşağı; hızlanan asansörde normal kuvvet ağırlıktan büyük; sabit hızlı arabada net kuvvet sıfır.</div>
  <div class="sim">
    <h3>Ay'da tartılma: kütle mi, ağırlık mı?</h3>
    <div class="hint">Bir yer seç ya da g kaydırıcısını serbestçe oynat; cismin kütlesini değiştir. Üç ölçüm aracını izle: dinamometre (kuvvet ölçer), eşit kollu terazi (kütleleri karşılaştırır) ve Dünya'ya göre ayarlı banyo baskülü. Görev: hangi araç her yerde aynı sonucu veriyor? Baskül Ay'da neden yanılıyor? g = 0 yapınca ne oluyor?</div>
    <div class="ctrl">
      <label>Yer <select id="agLoc" style="font:inherit;padding:6px;border-radius:8px">%%AGOPTS%%</select></label>
    </div>
    <div class="ctrl">
      <label>g <input type="range" id="agG" min="0" max="25" step="0.01" value="10"><output id="agGo">10</output> m/s²</label>
      <label>Kütle <input type="range" id="agM" min="1" max="100" step="1" value="50"><output id="agMo">50</output> kg</label>
    </div>
    <div class="svgwrap"><svg id="agSvg" viewBox="0 0 720 400" role="img" aria-label="Dinamometre, eşit kollu terazi, baskül ve farklı yerlerde ağırlık"></svg></div>
    <div class="readout" id="agOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Kütlenin yerden yere değişmediğini, ağırlığın ise G = m·g ile g'ye bağlı olarak değiştiğini. Dinamometre ağırlığı ölçer ve her yerde farklı değer gösterir; eşit kollu terazi kütleleri karşılaştırdığı için her yerde aynı sonucu verir. Baskül kuvvet ölçüp Dünya'nın g değerine böldüğü için başka yerlerde yanılır. Bir cismi yatayda hızlandırmak için gereken kuvvet (m·a) g'ye bağlı değildir: eylemsizlik kütlenin özelliğidir.</div>
  <div class="sim">
    <h3>Etki-tepki: birbirini iten kaykaycılar</h3>
    <div class="hint">Sürtünmesiz zeminde iki kaykaycı (ya da bir kaykaycı ve bir duvar) yüz yüze duruyor. Kütleleri ve itme kuvvetini ayarla, "İt!" düğmesine bas: itme 0,5 s sürer. Kuvvet oklarını (mavi) ve ivme oklarını (yeşil) karşılaştır. Görev: kütleler farklıyken kim daha büyük kuvvet alıyor? Kim daha hızlı uzaklaşıyor? Duvarı iten kaykaycı neden geriye gidiyor?</div>
    <div class="ctrl">
      <label>Soldaki <input type="range" id="etM1" min="20" max="100" step="5" value="50"><output id="etM1o">50</output> kg</label>
      <label>Sağdaki <input type="range" id="etM2" min="20" max="100" step="5" value="50"><output id="etM2o">50</output> kg</label>
    </div>
    <div class="ctrl">
      <label>İtme kuvveti <input type="range" id="etF" min="60" max="300" step="30" value="150"><output id="etFo">150</output> N</label>
      <label>Sağda <select id="etR" style="font:inherit;padding:6px;border-radius:8px"><option value="k" selected>kaykaycı</option><option value="d">duvar</option></select></label>
    </div>
    <div class="ctrl"><button id="etGo">▶ İt!</button><button class="alt" id="etReset">Baştan al</button><button class="alt" data-et="0">Eşit kütleler</button><button class="alt" data-et="1">80 kg ve 40 kg</button><button class="alt" data-et="2">Duvarı itmek</button></div>
    <div class="svgwrap"><svg id="etSvg" viewBox="0 0 720 240" role="img" aria-label="Birbirini iten iki kaykaycı"></svg></div>
    <div class="readout" id="etOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Etki-tepki kuvvetlerinin kütleler ne olursa olsun her zaman eşit büyüklükte ve zıt yönde olduğunu, ama farklı cisimlere etki ettikleri için birbirini götürmediklerini. Kuvvetler eşit, ivmeler ise kütleyle ters orantılıdır: hafif olan daha hızlı uzaklaşır (a₁/a₂ = m₂/m₁). Duvarı iten kaykaycıyı geriye götüren, duvarın ona uyguladığı tepki kuvvetidir.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Serbest cisim diyagramı kurucuda "Havaya atılmış, yükselen top" durumunda net kuvvet hangi yönde, top hangi yönde gidiyor? Bu bir çelişki mi? &nbsp; 2) Tartılma simülasyonunda kütleyi 50 kg yap ve Ay'ı seç: baskül kaç "kg", eşit kollu terazi kaç kg gösteriyor? Hangisi kütleyi doğru ölçüyor? &nbsp; 3) Etki-tepki simülasyonunda soldakini 100 kg, sağdakini 25 kg yap. Hangisine daha büyük kuvvet etki ediyor? Hangisi kaç kat daha büyük ivme kazanıyor?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Sürtünmesiz yatay bir zeminde duran 5 kg'lık bir kutuya 20 N'luk yatay net kuvvet etki ediyor. İvmesi kaç m/s²'dir? Kuvvet 40 N olsaydı? Kuvvet 20 N kalıp kutunun kütlesi 10 kg olsaydı?</h3>
    <ol class="steps"><li>a = F<sub>net</sub> / m = 20 N / 5 kg = 4 m/s², kuvvetle aynı yönde.<div class="why">Birim kontrolü: N/kg = (kg·m/s²)/kg = m/s². Birimler doğru çıkmıyorsa formül yanlış kullanılmıştır.</div></li><li>Kuvvet 2 katı (40 N): a = 40 / 5 = 8 m/s², ivme de 2 katı.<div class="why">Kütle sabitken ivme net kuvvetle doğru orantılıdır.</div></li><li>Kütle 2 katı (10 kg): a = 20 / 10 = 2 m/s², ivme yarısı.<div class="why">Kuvvet sabitken ivme kütleyle ters orantılıdır: eylemsizliği büyük olanın hareket durumu daha zor değişir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Kütlesi 45 kg olan bir öğrencinin Dünya'daki ve Ay'daki (g<sub>Ay</sub> = 1,6 m/s²) kütlesi ve ağırlığı nedir? Dünya'ya göre ayarlı bir banyo baskülü Ay'da kaç "kg" gösterir?</h3>
    <ol class="steps"><li>Kütle: Dünya'da da Ay'da da 45 kg.<div class="why">Kütle madde miktarıdır; öğrenci Ay'a gidince maddesi azalmaz.</div></li><li>Ağırlık: Dünya'da G = 45 · 10 = 450 N; Ay'da G = 45 · 1,6 = 72 N.<div class="why">G = m·g: değişen g'dir, dolayısıyla ağırlıktır.</div></li><li>Baskül 72 N ölçer ve Dünya'nın g değerine (10) böler: 72 / 10 = 7,2 "kg" gösterir.<div class="why">Baskül aslında kuvvet ölçer. Kütleyi doğru ölçen alet eşit kollu terazidir: Ay'da da 45 kg bulur.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Kocaeli'de bir depoda 50 kg'lık bir koli, yatay zeminde 180 N'luk yatay kuvvetle itiliyor. Zeminin koliye uyguladığı sürtünme kuvveti 80 N. Serbest cisim diyagramını çiz ve kolinin ivmesini bul.</h3>
    <ol class="steps"><li>Koliye etki eden kuvvetler: ağırlık G = 50 · 10 = 500 N (Dünya → koli, aşağı); normal kuvvet N (zemin → koli, yukarı); itme 180 N (el → koli, ileri); sürtünme 80 N (zemin → koli, geri).<div class="why">Dört kuvvetin dördünün de uygulayanı var. "Kolinin zemine uyguladığı kuvvet" zemine etki eder, bu diyagrama girmez.</div></li><li>Düşey: koli düşeyde hareket etmiyor, a<sub>y</sub> = 0 → N − 500 = 0 → N = 500 N.</li><li>Yatay (ileri +): F<sub>net</sub> = 180 − 80 = 100 N → a = 100 / 50 = 2 m/s², ileri.<div class="why">F = m·a'ya itme kuvvetini (180 N) koymak tipik hatadır: önce net kuvvet bulunur. 180 / 50 = 3,6 m/s² yanlış olurdu.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir laboratuvarda sürtünmesiz rayda bir arabaya farklı net kuvvetler uygulanıyor: F = 2, 4, 6, 8 N için ivmeler 0,5 · 1,0 · 1,5 · 2,0 m/s² ölçülüyor. Arabanın kütlesi nedir? Aynı kuvvetlerle ivmeleri iki katı ölçülen ikinci bir arabanın kütlesi nedir? İki araba birbirine bağlanıp 9 N ile çekilirse ivme ne olur?</h3>
    <ol class="steps"><li>Her satırda F / a = 2/0,5 = 4/1,0 = 6/1,5 = 8/2,0 = 4: oran sabit. Kuvvet–ivme grafiği orijinden geçen bir doğru, eğimi 4 kg: arabanın kütlesi 4 kg.<div class="why">Sabit oran = doğru orantı = orijinden geçen doğru (Matematik H5). Eğim ΔF/Δa kütleyi verir.</div></li><li>İkinci arabada aynı kuvvetle ivme iki katı: kütle yarı, 2 kg (örneğin 8 N / 4 m/s² = 2 kg).<div class="why">Grafikte ikinci arabanın doğrusu daha yatıktır: eğimi küçük, kütlesi küçük.</div></li><li>Birleşik araba: 4 + 2 = 6 kg; a = 9 / 6 = 1,5 m/s².<div class="why">Birlikte hareket eden cisimler tek bir cisim gibi düşünülebilir; kütleler toplanır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir AVM asansöründe 60 kg'lık bir kişi baskülün üstünde duruyor. Asansör (a) 1,5 m/s² ivmeyle yukarı hızlanırken, (b) sabit hızla çıkarken, (c) yukarı giderken 1,5 m/s² ile yavaşlarken baskül kişiye kaç N kuvvet uygular? Baskül kaç "kg" gösterir?</h3>
    <ol class="steps"><li>Kişinin serbest cisim diyagramı: ağırlık G = 60 · 10 = 600 N (aşağı) ve baskülün normal kuvveti N (yukarı). Yukarı +: N − G = m·a.<div class="why">Asansörün halatı kişiye değmez; kişiye etki eden yalnız bu iki kuvvettir.</div></li><li>(a) a = +1,5: N = 60 · (10 + 1,5) = 690 N → baskül 69 "kg". (b) a = 0: N = 600 N → 60 "kg". (c) İvme aşağı, a = −1,5: N = 60 · (10 − 1,5) = 510 N → 51 "kg".<div class="why">Yavaşlarken ivme hareket yönüne zıttır: asansör yukarı gidiyor ama ivmesi aşağıdır.</div></li><li>Baskülün gösterdiği, kişinin <b>ağırlığı değil</b> normal kuvvettir. Kişinin kütlesi (60 kg) ve ağırlığı (600 N) üç durumda da aynıdır.<div class="why">Kalkışta "ağırlaşmış", duruşta "hafiflemiş" hissetmemizin nedeni normal kuvvetin değişmesidir. Normal kuvvetin tepkisi kişinin baskülü itmesidir; ağırlığın tepkisi ise kişinin Dünya'yı çekmesidir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Kartepe'de karla kaplı düz bir alanda 20 kg'lık bir kızak, yatayla 60° açı yapan bir iple 80 N'luk kuvvetle çekiliyor. Sürtünmeyi ihmal et. Kızağın ivmesini ve karın kızağa uyguladığı normal kuvveti bul.</h3>
    <ol class="steps"><li>İp kuvvetini bileşenlerine ayır (30-60-90 üçgeni): yatayla 60° yapan kuvvetin yatay bileşeni hipotenüsün yarısı, 80 / 2 = 40 N; düşey bileşeni 40√3 ≈ 69,3 N (yukarı).<div class="why">H4: 60° açının komşusu olan kenar hipotenüsün yarısıdır, karşısındaki kenar yarısının √3 katıdır.</div></li><li>Yatay: kızağı hızlandıran yalnız yatay bileşendir: a = 40 / 20 = 2 m/s².<div class="why">80 / 20 = 4 m/s² yanlış: kuvvetin tamamı hareket doğrultusunda değil.</div></li><li>Düşey: kızak düşeyde hareket etmiyor: N + 40√3 − 200 = 0 → N = 200 − 40√3 ≈ 130,7 N.<div class="why">İp kızağı biraz yukarı çektiği için kar, kızağın ağırlığının tamamını taşımaz; normal kuvvet ağırlıktan (200 N) küçüktür. "Normal kuvvet hep ağırlığa eşittir" genelleme hatasıdır.</div></li></ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Aksi belirtilmedikçe g = 10 m/s². Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>1. yasa: eylemsizlik</b>F⃗<sub>net</sub> = 0 ise hareket durumu değişmez: duran durur, hareketli sabit hızla doğrusal gider. Eylemsizlik bir kuvvet değil, cismin özelliğidir; ölçüsü kütledir. Ani frende yolcuyu öne iten kuvvet yoktur.</div>
    <div class="card"><b>2. yasa: F = m·a</b>İvme a⃗ = Δv⃗/Δt (m/s²). F⃗<sub>net</sub> = m·a⃗: ivme net kuvvetle doğru, kütleyle ters orantılı ve net kuvvetle aynı yönde. 1 N = 1 kg·m/s². F–a grafiği orijinden geçen doğru, eğimi kütle.</div>
    <div class="card"><b>3. yasa: etki-tepki</b>F⃗<sub>A→B</sub> = −F⃗<sub>B→A</sub>: eşit, zıt, aynı türden, aynı anda; farklı cisimlere etki eder, birbirini götürmez. Yürüme, roket, kürek. Ağırlık ile normal kuvvet etki-tepki çifti değildir.</div>
    <div class="card"><b>Serbest cisim diyagramı, kütle ve ağırlık</b>Yalnız cisme etki eden, uygulayanı belli kuvvetler çizilir; ΣF<sub>x</sub> = m·a<sub>x</sub>, ΣF<sub>y</sub> = m·a<sub>y</sub>. Kütle (kg, skaler, değişmez) ≠ ağırlık (N, vektörel, G = m·g, g yerden yere değişir). Bu pakette g = 10 m/s².</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Etki-tepki çiftinin birbirini götürdüğünü sanmak ya da çifti aynı cisimde aramak: masadaki kitabın ağırlığı ile normal kuvvet etki-tepki değildir; ikisi de kitaba etki eder.</li>
    <li>Hareket yönünde mutlaka bir kuvvet olduğunu sanmak; serbest cisim diyagramına "hareket kuvveti", "eylemsizlik kuvveti" ya da top elden çıktıktan sonra "elin kuvveti" çizmek.</li>
    <li>F = m·a'da net kuvvet yerine uygulanan kuvvetlerden birini kullanmak (sürtünmeyi ya da ağırlığı unutmak), açılı kuvvetin tamamını hareket doğrultusunda saymak.</li>
    <li>Kütle ile ağırlığı karıştırmak: "kilogram ağırlık birimidir", "Ay'da kütle azalır", "baskül kütleyi her yerde doğru ölçer".</li>
    <li>İvmenin hız yönünde olduğunu sanmak (fren yapan aracın ivmesi harekete zıttır) ve ağır cisimlerin hava direnci yokken daha hızlı düştüğünü düşünmek.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta kuvvetin hızı nasıl <em>değiştirdiğini</em> öğrendik ve ivmeyi "hızın saniyedeki değişimi" diye tanımladık. Hafta 7: <b>Hareket: konum, yer değiştirme, hız, sürat</b>. Hareketin kendisini nasıl tarif ederiz? Referans noktası, konum, konum-zaman grafiği, ortalama ve anlık hız, sürat ile hızın farkı ve bir grafikten hareketin öyküsünü okumak. Hazırlık sorusu: İzmit'ten Gebze'ye giden bir otobüsün hız göstergesi yol boyunca sürekli değişiyor. Göstergede okunan değer ile "toplam yol / toplam süre" aynı şey mi? Bu yolculuğu tek bir grafikle nasıl anlatırdın?</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

# g tablosu
SEC=SEC.replace('%%GTABLE%%','\n    '.join('<tr><td>%s</td><td>%s</td><td>%s N</td></tr>'%(ad,('%g'%gg).replace('.',','),('%g'%w).replace('.',',')) for ad,gg,w in GT))

# Serbest cisim diyagramı senaryoları (adlar JS ile ortak)
SCN=['Masada duran kitap','İple asılı lamba','Havaya atılmış, yükselen top','Sabit hızla itilen market arabası','Yukarı doğru hızlanan asansördeki kişi','Fren yapan bisiklet']
SEC=SEC.replace('%%SCOPTS%%',''.join('<option value="%d"%s>%s</option>'%(i,' selected' if i==0 else '',n) for i,n in enumerate(SCN)))
AGN=['Dünya yüzeyi (bu paketteki hesap değeri)','Ekvator, deniz seviyesi','Kuzey Kutbu','Everest zirvesi (≈ 8,8 km)','Uzay istasyonu yüksekliği (≈ 400 km)','Ay','Mars','Jüpiter (bulut tepeleri)']
AGG=[10,9.78,9.83,9.76,8.7,1.6,3.7,24.8]
assert AGG==[x[1] for x in GT]
SEC=SEC.replace('%%AGOPTS%%',''.join('<option value="%d"%s>%s</option>'%(i,' selected' if i==0 else '',n) for i,n in enumerate(AGN))+'<option value="-1">serbest (kaydırıcıyla)</option>')

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Bir sandığa aynı doğrultuda 25 N doğuya ve 40 N batıya iki kuvvet etki ediyor. Sandığa üçüncü bir kuvvet uygulanınca sandık dengede kalıyor. Üçüncü kuvvet hangisidir?',"o":['15 N, doğuya','15 N, batıya','65 N, doğuya','65 N, batıya'],"a":0,"e":"Doğu +: 25 − 40 = −15 N, yani ilk iki kuvvetin net kuvveti 15 N batıya. Denge için üçüncü kuvvet bunun tam zıttı: 15 N doğuya. Dengedeki sandık duruyorsa durur, kayıyorsa sabit hızla kayar; bu hafta bu ilkenin adını koyuyoruz: Newton'un birinci yasası (eylemsizlik)."},
 {"s":"<span class=\"tag\">2 hafta önce</span> Bir kızak, yatayla 30° açı yapan bir iple 20 N'luk kuvvetle çekiliyor. İpteki kuvvetin yatay bileşeni kaç N'dur?","o":['10√3 ≈ 17,3 N','10 N','20 N','10√2 ≈ 14,1 N'],"a":0,"e":"30-60-90 üçgeni: kuvvet yatayla 30° yapıyorsa düşey bileşen (30°'nin karşısındaki kenar) hipotenüsün yarısı, 10 N; yatay bileşen bunun √3 katı, 10√3 ≈ 17,3 N. 10 N düşey bileşendir; 10√2 ise 45° için geçerlidir. Bu hafta kızağı ileri hızlandıranın yalnız yatay bileşen olduğunu göreceğiz."},
 {"s":'<span class="tag">4 hafta önce</span> Hızın (m/s) zamana (s) bölünmesiyle elde edilen büyüklüğün SI birimi hangisidir?',"o":['m/s²','m','m·s','m/s'],"a":0,"e":"Birimler de sayılar gibi bölünür: (m/s) / s = m/(s·s) = m/s² (H2, boyut analizi). Bu, bu haftanın yeni büyüklüğü olan ivmenin birimidir; 1 N = 1 kg·m/s² ilişkisi de buradan gelir. m·s çarpma ile bölmeyi karıştırmak, m/s ise ikinci bölmeyi unutmaktır."}]
QUIZ_L=[
 {"tag":'bağlam',"s":"Kocaeli'de düz bir yolda sabit hızla giden bir şehir içi otobüsü aniden fren yapıyor ve ayakta duran bir yolcu öne doğru savruluyor. Bunun en iyi açıklaması hangisidir?","o":['Yolcunun gövdesi hareket durumunu korur, otobüs ise yavaşlar','Fren, yolcuya öne doğru bir kuvvet uygular','Fren anında yolcunun ağırlığı öne doğru yönelir','Otobüsün hızı, yolcuyu öne iten bir kuvvete dönüşür'],"a":0,"e":"Eylemsizlik: yolcunun gövdesine fren sırasında öne doğru bir kuvvet etki etmez; gövde eski hızıyla gitmeye devam ederken otobüs yavaşlar. Fren otobüse geriye doğru kuvvet uygular; ağırlık her zaman düşey aşağıdır; hız bir kuvvet değildir, kuvvete \"dönüşmez\"."},
 {"s":"Kütlesi 2 kg olan bir cisme 10 N'luk net kuvvet etki ediyor. Cismin ivmesi kaç m/s²'dir?","o":['5','20','0,2','12'],"a":0,"e":"a = F/m = 10 / 2 = 5 m/s². 20 kuvvet ile kütleyi çarpmak, 0,2 oranı ters kurmak, 12 ise toplamaktır."},
 {"s":"1 newton (N), SI temel birimleri cinsinden hangisine eşittir?","o":['kg·m/s²','kg·m/s','kg/(m·s²)','g·cm/s²'],"a":0,"e":"F = m·a → kg · m/s² = kg·m/s². kg·m/s ivme yerine hız kullanmaktır; kg/(m·s²) metreyi paydaya almaktır; g·cm/s² ise gram ve santimetre temel SI birimi olmadığı için newtondan 100 000 kat küçük bir birimdir."},
 {"s":"Dünya'dan Ay'a giden bir astronotun aşağıdaki niceliklerinden hangisi Ay'da da Dünya'dakiyle aynıdır?","o":['Kütlesi','Ağırlığı','Dinamometrede okunan değer','Banyo baskülünde okunan değer'],"a":0,"e":"Kütle madde miktarıdır, yerden yere değişmez. Ağırlık G = m·g ile g'ye bağlıdır ve Ay'da yaklaşık 6 kat küçülür; dinamometre ağırlığı ölçer; baskül de aslında kuvvet ölçtüğü için Ay'da daha küçük değer gösterir."},
 {"s":"Masanın üstünde duran bir kitaba Dünya 4 N'luk aşağı yönlü bir kuvvet (ağırlık) uyguluyor. Newton'un üçüncü yasasına göre bu kuvvetin tepkisi hangisidir?","o":["Kitabın Dünya'yı 4 N ile yukarı doğru çekmesi","Masanın, kitabın ağırlığını dengelemek için kitabı 4 N ile yukarı itmesi","Kitabın masayı 4 N ile aşağı doğru itmesi","Dünya'nın masayı aşağı doğru çekmesi"],"a":0,"e":"Etki \"Dünya → kitap\" ise tepki \"kitap → Dünya\"dır: aynı tür (kütle çekim), eşit büyüklük, zıt yön, başka cisim. Masanın normal kuvveti ağırlığı dengeler ama o da kitaba etki eder: etki-tepki değil, dengeleyen kuvvettir. Kitabın masayı itmesi normal kuvvetin tepkisidir."},
 {"s":"Dikey yukarı atılan bir top elden çıkmış ve hâlâ yükseliyor. Hava direnci ihmal edilirse topa etki eden kuvvet(ler) hangisidir?","o":['Yalnız ağırlık, aşağı doğru','Ağırlık aşağı, elin itme kuvveti yukarı','Yalnız atış kuvveti, yukarı doğru','Hiç kuvvet yok; top serbestçe hareket ediyor'],"a":0,"e":"Top elden çıktıktan sonra ona yalnız Dünya'nın çekimi etki eder. El ancak temas ettiği sürece kuvvet uygular; topun yukarı gitmeye devam etmesi eylemsizliktir. Net kuvvet aşağı olduğu için top yükselirken yavaşlar."},
 {"tag":'bağlam',"s":"Körfez kıyısındaki bir fabrikada 400 kg'lık bir yük arabası raylar üzerinde 1500 N'luk yatay kuvvetle çekiliyor. Raylar ve hava, harekete karşı toplam 300 N'luk direnç uyguluyor. Arabanın ivmesi kaç m/s²'dir?","o":['3','3,75','4,5','0,33'],"a":0,"e":"Önce net kuvvet: 1500 − 300 = 1200 N. a = 1200 / 400 = 3 m/s². 3,75 direnci yok saymak (1500/400), 4,5 direnci eklemek (1800/400), 0,33 ise oranı ters kurmaktır."},
 {"s":"Bir deneyde K ve L arabalarına farklı net kuvvetler uygulanıp ivmeleri ölçülüyor. Düşey ekseni net kuvvet (F), yatay ekseni ivme (a) olan grafikte iki arabanın doğrusu da orijinden geçiyor; K'nin doğrusu (2 m/s²; 8 N), L'nin doğrusu (4 m/s²; 8 N) noktasından geçiyor. Kütlelerin oranı m<sub>K</sub> / m<sub>L</sub> kaçtır?","o":['2','1/2','4','1'],"a":0,"e":"F–a grafiğinde eğim = F/a = kütle. m<sub>K</sub> = 8/2 = 4 kg, m<sub>L</sub> = 8/4 = 2 kg → oran 2. Aynı kuvvetle K'nin ivmesi daha küçük: kütlesi daha büyük. 1/2 eğimi a/F diye almaktır; 1 ise aynı kuvvete bakıp kütleleri eşit sanmaktır."},
 {"s":"<b>Bilgi:</b> g, ekvatorda yaklaşık 9,78 m/s², kutuplarda yaklaşık 9,83 m/s²'dir.<br>Ekvatorda bir paket hem eşit kollu teraziyle hem de dinamometreyle ölçülüyor; sonra aynı paket kutba götürülüp aynı araçlarla yeniden ölçülüyor. Kutuptaki ölçümler için hangisi doğrudur?","o":['Terazi aynı değeri, dinamometre biraz daha büyük değeri gösterir','İkisi de biraz daha büyük değer gösterir','Terazi biraz daha büyük, dinamometre aynı değeri gösterir','İkisi de aynı değeri gösterir, çünkü paketin hem kütlesi hem ağırlığı her yerde aynıdır'],"a":0,"e":"Kütle değişmez; eşit kollu terazi kütleleri karşılaştırdığı için aynı sonucu verir. Ağırlık G = m·g kutupta g büyük olduğu için biraz artar; dinamometre ağırlığı ölçer. Kutupta \"kütlenin arttığını\" düşünmek kütle ile ağırlığı karıştırmaktır."},
 {"tag":'bağlam',"s":"Kocaeli'de bir alışveriş merkezindeki asansörde 50 kg'lık bir kişi baskülün üstünde duruyor. Asansör yukarı doğru çıkmaya başlarken 2 m/s² ivmeyle hızlanıyor. Baskülün kişiye uyguladığı kuvvet kaç N'dur?","o":['600','500','400','100'],"a":0,"e":"Kişiye ağırlık (500 N, aşağı) ve baskülün normal kuvveti N (yukarı) etki eder. Yukarı +: N − 500 = 50 · 2 → N = 600 N. 500 ivmeyi yok saymak, 400 ivmenin yönünü ters almak, 100 ise yalnız m·a'yı yazmaktır."},
 {"s":"Sürtünmesiz yatay bir zeminde yan yana duran 3 kg'lık K ve 5 kg'lık L kutularından K'ye 24 N'luk yatay bir kuvvet uygulanıyor ve kutular birlikte hareket ediyor. K'nin L'ye uyguladığı kuvvet kaç N'dur?","o":['15','24','9','8'],"a":0,"e":"İki kutu birlikte: a = 24 / (3 + 5) = 3 m/s². L'yi bu ivmeyle hızlandıran tek yatay kuvvet K'nin itmesidir: F = 5 · 3 = 15 N. 24 N kuvvetin olduğu gibi aktarıldığını sanmak; 9 N K'ye etki eden net kuvvettir; 8 L'yi unutup 24/3 yazmaktır. (L de K'yi 15 N ile iter: K'ye etki eden net kuvvet 24 − 15 = 9 N.)"},
 {"tag":'bağlam',"s":"Bir buz pistinde kütleleri 40 kg ve 80 kg olan iki patenci yüz yüze durup birbirini itiyor. İtme süresince 40 kg'lık patencinin ivmesi 3 m/s²'dir. Sürtünme ihmal edildiğine göre hangisi doğrudur?","o":["Her birine 120 N etki eder; 80 kg'lığın ivmesi 1,5 m/s²","80 kg'lığa 240 N etki eder; 80 kg'lığın ivmesi 3 m/s²","40 kg'lığa 120 N, 80 kg'lığa 60 N etki eder; 80 kg'lığın ivmesi 0,75 m/s²","Her birine 120 N etki eder; 80 kg'lığın ivmesi de 3 m/s²"],"a":0,"e":"40 kg'lık patenciye etki eden kuvvet 40 · 3 = 120 N. Etki-tepki: 80 kg'lığa da 120 N (zıt yönde) etki eder; ivmesi 120 / 80 = 1,5 m/s². Kuvvetler eşit, ivmeler kütleyle ters orantılı. Ağır olana daha büyük ya da daha küçük kuvvet etki ettiğini sanmak üçüncü yasayı ihlal eder."},
 {"open":True,"s":"Bir öğrenci şöyle diyor: \"At arabayı ileri çekiyorsa, üçüncü yasaya göre araba da atı aynı büyüklükte geri çeker. Bu iki kuvvet birbirini götürür; öyleyse araba hiç hareket edemez.\" Bu akıl yürütmedeki hatayı açıkla; arabanın neden hareket edebildiğini serbest cisim diyagramı düşüncesiyle göster.","ans":"Etki-tepki kuvvetleri farklı cisimlere etki eder: atın arabayı çekmesi arabaya, arabanın atı çekmesi ata etki eder. Bir cismin hareketini yalnız o cisme etki eden kuvvetlerin net kuvveti belirler, bu yüzden bu iki kuvvet aynı toplamda yer almaz ve birbirini götürmez. Arabaya at ileri çekme kuvveti, yol ise geriye doğru direnç uygular; çekme dirençten büyükse arabanın net kuvveti ileridir ve araba hızlanır. At ise ayaklarıyla yeri geriye iter, yer de atı ileri iter (etki-tepki); bu kuvvet arabanın atı geri çekmesinden büyükse at da ileri hızlanır.","e":"Ölçüt: etki-tepkinin farklı cisimlere etki ettiği; net kuvvetin tek cisim için hesaplandığı; araba için çekme ve direnç karşılaştırması; at için yerin ileri yönlü tepki kuvveti. Diyagram çizilmesi artı puan."},
 {"open":True,"s":"Ay'da (g = 1,6 m/s²) bir astronot, kütlesi 120 kg olan bir sandıkla çalışıyor. (a) Sandığı yerden yavaşça (sabit hızla) kaldırmak için en az kaç N kuvvet gerekir? (b) Sandığı sürtünmesiz yatay bir rayda 0,5 m/s² ivmeyle hızlandırmak için kaç N net kuvvet gerekir? (c) Aynı işler Dünya'da yapılsaydı (a) ve (b)'nin cevapları nasıl değişirdi? Merak sorusundaki kayayla ilişkilendir.","ans":"(a) Sabit hızda net kuvvet sıfır: kaldırma kuvveti ağırlığa eşit, G = 120 · 1,6 = 192 N. (b) F = m·a = 120 · 0,5 = 60 N. (c) Dünya'da (a) 120 · 10 = 1200 N olur, yani ağırlık g ile birlikte değişir; (b) yine 60 N'dur, çünkü yatayda hızlandırmak için gereken kuvvet yalnız kütleye (eylemsizliğe) bağlıdır. Ay'da kaya \"hafiftir\" (ağırlığı küçük) ama yana itip hızlandırmak Dünya'daki kadar zordur (kütlesi aynı).","e":"Ölçüt: 192 N, 60 N, 1200 N ve 60 N değerleri; ağırlığın g'ye, eylemsizliğin kütleye bağlı olduğunun açıkça ayrılması."}]

# ---------- test yapı kontrolleri ----------
strip=lambda h:re.sub(r'<[^>]+>','',h)
mc=[q for q in QUIZ_L if not q.get('open')]
assert len(mc)==12 and len(QUIZ_L)==14 and len(MINI_L)==3
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc+MINI_L)
longest=sum(1 for q in mc if len(strip(q['o'][0]))>=max(len(strip(o)) for o in q['o'][1:]))
assert longest<=4, longest
ALL=SEC+J(QUIZ_L)+J(MINI_L)
assert 'katsayı' not in ALL and 'μ' not in ALL           # sürtünme katsayısı H9'un konusu
QTXT=J(QUIZ_L)
assert 'konum-zaman' not in QTXT and 'hız-zaman' not in QTXT and 'konum–zaman' not in QTXT   # H7-H8 grafikleri teste girmez
assert 'Ali' not in ALL and 'Han' not in ALL.replace('Hangi','').replace('hangi','')
print('doğru seçeneğin en uzun (ya da eşit) olduğu ÇS sayısı:',longest)

MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- yardımcılar --- */
function fmtN(v){if(Number.isInteger(v))return String(v).replace('-','−');const r=Math.round(v*100)/100;if(Number.isInteger(r))return String(r).replace('-','−');return r.toString().replace('.',',').replace('-','−');}
function f1(v){return fmtN(Math.round(v*10)/10);}
function f2(v){return fmtN(Math.round(v*100)/100);}
function arrow(svg,x1,y1,x2,y2,col,w,dash){const L=Math.hypot(x2-x1,y2-y1);if(L<1){svg.appendChild(el('circle',{cx:x1,cy:y1,r:5,fill:col}));return;}const ux=(x2-x1)/L,uy=(y2-y1)/L,hl=Math.min(14,L*0.5);const bx=x2-ux*hl,by=y2-uy*hl;svg.appendChild(el('line',{x1,y1,x2:bx,y2:by,stroke:col,'stroke-width':w||4,'stroke-linecap':'round','stroke-dasharray':dash||'none'}));svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(bx-uy*hl*0.5)+' '+(by+ux*hl*0.5)+' L'+(bx+uy*hl*0.5)+' '+(by-ux*hl*0.5)+' Z',fill:col}));}
function tx(svg,p,t,c,opt){const H=(opt&&opt.H)||400;const o=Object.assign({x:Math.max(6,Math.min(p[0],714)),y:Math.max(16,Math.min(p[1],H-6)),'font-size':(opt&&opt.fs)||'17','font-weight':'700',fill:c},opt&&opt.a?{'text-anchor':opt.a}:{});svg.appendChild(el('text',o,t));}

/* --- Ani fren: eylemsizlik --- */
const FRM=60,FRD=0.6,FRPX=250;
let FR={run:false,raf:0};
function frStop(){FR.run=false;cancelAnimationFrame(FR.raf);$('#frGo').textContent='▶ Başlat';}
function frInit(){frStop();const mode=$('#frMode').value,b=+$('#frB').value,belt=$('#frBelt').checked,v0=mode==='kalkis'?0:+$('#frV0').value;$('#frV0o').value=$('#frV0').value;$('#frV0').disabled=mode==='kalkis';
  FR={mode,b,belt,v0,vc:v0,vp:v0,s:0,t:0,hit:false,hitRel:0,hitT:0,road:0,end:false,run:false,raf:0,last:0};frDraw();}
function frAcc(){if(FR.mode==='fren')return FR.vc>1e-9?-FR.b:0;if(FR.mode==='kalkis')return FR.t<3-1e-9?FR.b:0;return 0;}
function frStep(dt){if(FR.end)return;const vo=FR.vc;let vc=vo+frAcc()*dt;if(vc<1e-9)vc=0;
  if(FR.mode==='fren'&&!FR.belt&&!FR.hit){FR.s+=(FR.vp-(vo+vc)/2)*dt;if(FR.s>=FRD){FR.s=FRD;FR.hit=true;FR.hitRel=FR.vp-vc;FR.hitT=FR.t+dt;FR.vp=vc;}}else FR.vp=vc;
  FR.vc=vc;FR.road+=vc*dt;FR.t+=dt;
  if(FR.mode==='fren'?(vc===0&&(FR.belt||FR.hit)):FR.t>=3-1e-9)FR.end=true;}
function frRunAll(){let n=0;while(!FR.end&&n<4000){frStep(0.01);n++;}}
function frLoop(ts){if(!FR.run)return;let dt=Math.min(0.05,Math.max(0,(ts-FR.last)/1000));FR.last=ts;while(dt>1e-9&&!FR.end){const h=Math.min(0.01,dt);frStep(h);dt-=h;}frDraw();if(FR.end){frStop();return;}FR.raf=requestAnimationFrame(frLoop);}
function frDraw(){const svg=$('#frSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),ln=css('--line'),sk=css('--sky'),pp=css('--paper');
  svg.appendChild(el('rect',{x:0,y:226,width:720,height:44,fill:ln}));
  const off=((FR.road*60)%120+120)%120;for(let x=-off;x<720;x+=120)svg.appendChild(el('rect',{x,y:245,width:60,height:6,fill:pp}));
  svg.appendChild(el('path',{d:'M110 214 L110 130 Q118 84 190 76 L470 76 Q520 80 566 134 L612 142 Q628 146 628 164 L628 214 Z',fill:sk,stroke:nv,'stroke-width':3}));
  [196,540].forEach(x=>{svg.appendChild(el('circle',{cx:x,cy:218,r:22,fill:ink}));svg.appendChild(el('circle',{cx:x,cy:218,r:8,fill:pp}));});
  svg.appendChild(el('rect',{x:262,y:104,width:16,height:96,rx:5,fill:i2}));svg.appendChild(el('rect',{x:262,y:184,width:84,height:16,rx:5,fill:i2}));
  const dx=280+30+FRD*FRPX;svg.appendChild(el('rect',{x:dx,y:118,width:22,height:82,rx:6,fill:i2}));svg.appendChild(el('text',{x:dx+11,y:112,'text-anchor':'middle','font-size':'12',fill:i2},'ön panel'));
  const px=280+FR.s*FRPX,pc=FR.hit?bad:nv;
  svg.appendChild(el('rect',{x:px,y:124,width:30,height:60,rx:10,fill:pc}));svg.appendChild(el('circle',{cx:px+15,cy:108,r:15,fill:pc}));svg.appendChild(el('rect',{x:px+14,y:172,width:64,height:13,rx:6,fill:pc}));
  if(FR.belt)svg.appendChild(el('line',{x1:px+3,y1:128,x2:px+28,y2:180,stroke:gd,'stroke-width':5,'stroke-linecap':'round'}));
  const a=frAcc();
  if(a){arrow(svg,420,44,420+Math.sign(a)*(30+FR.b*10),44,ok,4);tx(svg,[420+Math.sign(a)*(38+FR.b*10),50],'arabanın ivmesi '+FR.b+' m/s²',ok,{H:270,fs:'14',a:a<0?'end':'start'});}
  if(FR.mode==='fren'&&a&&FR.belt){arrow(svg,px+15,150,px+15-(26+FR.b*8),150,gd,4);tx(svg,[14,24],'kemer → yolcu: '+FRM*FR.b+' N, geriye',gd,{H:270,fs:'15'});}
  else if(FR.mode==='fren'&&a&&!FR.hit)tx(svg,[14,24],'yolcuya yatay kuvvet yok: hızını korur',ink,{H:270,fs:'15'});
  if(FR.mode==='kalkis'&&a){arrow(svg,px-2,150,px+28+FR.b*6,150,gd,4);tx(svg,[14,24],'koltuk sırtı → yolcu: '+FRM*FR.b+' N, ileri',gd,{H:270,fs:'15'});}
  if(FR.hit)tx(svg,[dx-6,70],'ÇARPMA!',bad,{H:270,fs:'16',a:'end'});
  tx(svg,[706,24],'t = '+f2(FR.t)+' s',i2,{H:270,fs:'14',a:'end'});
  let h='t = '+f2(FR.t)+' s · araba (yere göre): <b>'+f1(FR.vc)+' m/s</b> · yolcu (yere göre): <b>'+f1(FR.vp)+' m/s</b> · yolcunun koltuktan öne kayması: '+Math.round(FR.s*100)+' cm<br><span style="font-size:15px">';
  if(FR.mode==='sabit')h+='Araba sabit hızla gidiyor: araba da yolcu da dengede (net kuvvet sıfır). Yolcu yerinde kalır, kemer gerilmez. Sabit hızlı araçta hareketi hissetmeyiz.';
  else if(FR.mode==='kalkis')h+='Araba her saniye '+FR.b+' m/s hızlanıyor. Yolcunun da aynı ivmeyle hızlanması için ona ileri doğru F = m·a = 60 · '+FR.b+' = '+FRM*FR.b+' N gerekir; bu kuvveti koltuk sırtı uygular. Yolcu "geriye itilmez": geride kalmak üzereyken koltuk onu ileri iter.';
  else if(FR.belt)h+=(FR.end?'Araba durdu; kemer yolcuyu araçla birlikte durdurdu. ':'')+'Kemer yolcuya geriye doğru F = m·a = 60 · '+FR.b+' = '+FRM*FR.b+' N uygular; yolcu araçla birlikte yavaşlar.';
  else if(FR.hit)h+='<b style="color:var(--bad)">Yolcu ön panele arabaya göre ≈ '+f1(FR.hitRel)+' m/s hızla çarptı</b> (t ≈ '+f2(FR.hitT)+' s). Onu öne iten bir kuvvet yoktu: araba yavaşlarken yolcu yere göre '+f1(FR.v0)+' m/s hızını korudu. Kemersiz yolcuyu, çarptığı yüzey çok kısa sürede ve çok büyük kuvvetle durdurur.';
  else h+='Yolcuya yatay kuvvet etki etmiyor (koltuk sürtünmesi ihmal): yolcu yere göre '+f1(FR.v0)+' m/s hızını koruyor, araba yavaşlıyor. Yolcu öne "savrulmuyor"; araba onun altından geri kalıyor.';
  $('#frOut').innerHTML=h+'</span>';}
$('#frGo').onclick=()=>{if(FR.run){frStop();return;}if(FR.end)frInit();if(!motionOn()){frRunAll();frDraw();return;}FR.run=true;$('#frGo').textContent='⏸ Durdur';FR.last=performance.now();FR.raf=requestAnimationFrame(frLoop);};
$('#frReset').onclick=frInit;
['#frMode','#frV0','#frB','#frBelt'].forEach(s=>$(s).addEventListener('change',frInit));$('#frV0').addEventListener('input',frInit);

/* --- Kuvvet–ivme deneyi --- */
const FAK={'1':{m:1,c:'--navy2',ad:'1 kg'},'2':{m:2,c:'--gold',ad:'2 kg'},'4':{m:4,c:'--ok',ad:'4 kg'},'x':{m:2.5,c:'--bad',ad:'gizemli araba'}};
let FA=[];
function faAddPt(k,F){if(!FA.some(p=>p.k===k&&p.F===F))FA.push({k,F,a:F/FAK[k].m});}
function faDraw(){const k=$('#faM').value,K=FAK[k],m=K.m,F=+$('#faF').value,a=F/m,col=css(K.c);$('#faFo').value=F;
  const svg=$('#faSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),gd=css('--gold'),ok=css('--ok');
  svg.appendChild(el('rect',{x:10,y:206,width:340,height:8,rx:4,fill:ln}));svg.appendChild(el('text',{x:12,y:236,'font-size':'13',fill:i2},'sürtünmesiz ray'));
  const w=60+m*16,cx=24;svg.appendChild(el('rect',{x:cx,y:150,width:w,height:44,rx:6,fill:col,opacity:.88}));
  [cx+14,cx+w-14].forEach(x=>svg.appendChild(el('circle',{cx:x,cy:199,r:7,fill:ink})));
  svg.appendChild(el('text',{x:cx+w/2,y:178,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:'#fff'},k==='x'?'? kg':K.ad));
  if(F>0){arrow(svg,cx+w,172,cx+w+F*9,172,gd,4);tx(svg,[cx+w+6,160],'F = '+F+' N',gd,{H:340,fs:'15'});}
  if(a>0)arrow(svg,cx,118,cx+Math.min(a,12)*16,118,ok,4);
  tx(svg,[cx,104],'a = '+f2(a)+' m/s²',ok,{H:340,fs:'15'});
  const gx0=410,gx1=700,gy0=290,gy1=30,AX=v=>gx0+v*(gx1-gx0)/12,FY=v=>gy0-v*(gy0-gy1)/12;
  for(let v=0;v<=12;v+=2){svg.appendChild(el('line',{x1:AX(v),y1:gy0,x2:AX(v),y2:gy1,stroke:ln}));svg.appendChild(el('line',{x1:gx0,y1:FY(v),x2:gx1,y2:FY(v),stroke:ln}));
    svg.appendChild(el('text',{x:AX(v),y:gy0+16,'text-anchor':'middle','font-size':'12',fill:i2},v));svg.appendChild(el('text',{x:gx0-6,y:FY(v)+4,'text-anchor':'end','font-size':'12',fill:i2},v));}
  svg.appendChild(el('line',{x1:gx0,y1:gy0,x2:gx1,y2:gy0,stroke:ink,'stroke-width':1.5}));svg.appendChild(el('line',{x1:gx0,y1:gy0,x2:gx0,y2:gy1-8,stroke:ink,'stroke-width':1.5}));
  svg.appendChild(el('text',{x:gx0+4,y:gy1-12,'font-size':'13',fill:i2},'net kuvvet F (N) ↑'));svg.appendChild(el('text',{x:gx1,y:gy0+32,'text-anchor':'end','font-size':'13',fill:i2},'ivme a (m/s²) →'));
  const lines=[];
  Object.keys(FAK).forEach((gk,j)=>{const P=FA.filter(p=>p.k===gk),c=css(FAK[gk].c),mm=FAK[gk].m;
    svg.appendChild(el('circle',{cx:20+j*84,cy:290,r:6,fill:c}));svg.appendChild(el('text',{x:30+j*84,y:295,'font-size':'13',fill:ink},gk==='x'?'gizemli':FAK[gk].ad));
    const Q=P.filter(p=>p.F>0);if(Q.length>=2){svg.appendChild(el('line',{x1:AX(0),y1:FY(0),x2:AX(Math.min(12,12/mm)),y2:FY(Math.min(12,12*mm)),stroke:c,'stroke-width':2,'stroke-dasharray':'6 4'}));
      const s=Q.slice().sort((u,v)=>u.a-v.a),p1=s[0],p2=s[s.length-1],sl=(p2.F-p1.F)/(p2.a-p1.a);
      lines.push((gk==='x'?'Gizemli araba':FAK[gk].ad)+': eğim = ΔF/Δa = ('+p2.F+' − '+p1.F+') / ('+f2(p2.a)+' − '+f2(p1.a)+') = <b>'+f2(sl)+' kg</b>'+(gk==='x'?' → gizemli arabanın kütlesi '+f2(sl)+' kg!':' = kütle'));}
    P.forEach(p=>svg.appendChild(el('circle',{cx:AX(p.a),cy:FY(p.F),r:6,fill:c})));});
  svg.appendChild(el('circle',{cx:AX(a),cy:FY(F),r:9,fill:'none',stroke:col,'stroke-width':2.5}));
  let h=(k==='x'?'Gizemli araba (kütle gizli)':'Kütle m = '+m+' kg')+' · net kuvvet F = '+F+' N → <b>a = '+(k==='x'?f2(a):'F/m = '+F+'/'+m+' = '+f2(a))+' m/s²</b>'+(F?' (hız her saniye '+f2(a)+' m/s artar)':' (net kuvvet sıfır → ivme sıfır: 1. yasa)');
  h+='<br><span style="font-size:15px">'+(lines.length?lines.join('<br>'):'Aynı kütle için en az iki ölçüm ekle (F &gt; 0): noktalar orijinden geçen bir doğru üzerinde mi?')+(lines.length>=2?'<br>Kütle büyüdükçe doğru dikleşiyor: aynı kuvvet daha küçük ivme veriyor.':'')+'</span>';
  $('#faOut').innerHTML=h;}
$('#faM').addEventListener('input',faDraw);$('#faM').addEventListener('change',faDraw);$('#faF').addEventListener('input',faDraw);
$('#faAdd').onclick=()=>{faAddPt($('#faM').value,+$('#faF').value);faDraw();};
$('#faAuto').onclick=()=>{const k=$('#faM').value;[2,4,6,8,10].forEach(F=>faAddPt(k,F));faDraw();};
$('#faClr').onclick=()=>{FA=[];faDraw();};

/* --- Serbest cisim diyagramı kurucu --- */
const SCS=[
 {ad:'Masada duran kitap',d:'2 kg\'lık bir kitap yatay bir masanın üstünde duruyor. İncelenen cisim: kitap.',sh:'masa',m:2,res:'ΣF = 20 − 20 = 0 → a = 0: kitap durmaya devam eder (1. yasa). Ağırlık ile normal kuvvet eşit ve zıt, ama etki-tepki çifti DEĞİL: ikisi de kitaba etki ediyor.',
  f:[{ad:'Ağırlık (Dünya → kitap)',k:'G = 20 N',a:270,v:20,ok:1,w:'Dünya kitabı her zaman çeker: G = 2 · 10 = 20 N.'},
     {ad:'Normal kuvvet (masa → kitap)',k:'N = 20 N',a:90,v:20,ok:1,w:'Masa, değdiği kitabı yukarı iter.'},
     {ad:'Kitabın masaya uyguladığı kuvvet',k:'kitap → masa',a:270,v:20,ok:0,w:'Bu kuvvet masaya etki eder, kitaba değil; masanın diyagramına girer.'},
     {ad:'Kitabın Dünya\'yı çekmesi',k:'kitap → Dünya',a:90,v:20,ok:0,w:'Ağırlığın tepkisidir ve Dünya\'ya etki eder.'},
     {ad:'"Durma kuvveti"',k:'durma?',a:180,v:10,ok:0,w:'Böyle bir kuvvet yok: duran cismin durmaya devam etmesi için kuvvet gerekmez (eylemsizlik).'}]},
 {ad:'İple asılı lamba',d:'1,5 kg\'lık bir lamba, tavana bağlı bir ipin ucunda hareketsiz asılı. İncelenen cisim: lamba.',sh:'ip',m:1.5,res:'ΣF = 15 − 15 = 0 → lamba dengede. İpteki gerilme kuvveti lambanın ağırlığına eşit.',
  f:[{ad:'Ağırlık (Dünya → lamba)',k:'G = 15 N',a:270,v:15,ok:1,w:'G = 1,5 · 10 = 15 N.'},
     {ad:'Gerilme kuvveti (ip → lamba)',k:'T = 15 N',a:90,v:15,ok:1,w:'İp, bağlı olduğu lambayı yukarı çeker.'},
     {ad:'Tavanın ipi çekmesi',k:'tavan → ip',a:90,v:15,ok:0,w:'Tavan ipe değer, lambaya değil: bu kuvvet ipin diyagramına girer.'},
     {ad:'Lambanın ipi aşağı çekmesi',k:'lamba → ip',a:270,v:15,ok:0,w:'İpin lambaya uyguladığı kuvvetin tepkisidir; ipe etki eder.'},
     {ad:'Normal kuvvet (tavan → lamba)',k:'N?',a:270,v:8,ok:0,w:'Lamba tavana değmiyor; aradaki bağlantı ip.'}]},
 {ad:'Havaya atılmış, yükselen top',d:'0,5 kg\'lık bir top dikey yukarı atıldı; elden çıktı ve hâlâ yükseliyor. Hava direncini ihmal et. İncelenen cisim: top.',sh:'top',m:0.5,res:'ΣF = 5 N aşağı → a = 5 / 0,5 = 10 m/s² aşağı. İvme hıza zıt: top yükselirken yavaşlar, tepede bir an durur, sonra düşer. Hareket yukarı, net kuvvet aşağı: çelişki yok.',
  f:[{ad:'Ağırlık (Dünya → top)',k:'G = 5 N',a:270,v:5,ok:1,w:'Top havadayken de Dünya onu çeker: 0,5 · 10 = 5 N.'},
     {ad:'Elin itme kuvveti (yukarı)',k:'el?',a:90,v:8,ok:0,w:'El topa ancak değerken kuvvet uygular. Top elden çıktı; bu kuvvet artık yok.'},
     {ad:'"Hareket kuvveti" (yukarı)',k:'hareket?',a:90,v:6,ok:0,w:'Cisim kuvvet "taşımaz". Yukarı gitmesi eylemsizlik: elden çıkarken kazandığı hızı ağırlık giderek azaltır.'},
     {ad:'Normal kuvvet (yukarı)',k:'N?',a:90,v:5,ok:0,w:'Topa değen bir yüzey yok.'}]},
 {ad:'Sabit hızla itilen market arabası',d:'20 kg\'lık bir market arabası düz zeminde 30 N\'luk yatay itmeyle sağa doğru sabit hızla gidiyor; zemin ve hava toplam 30 N direnç uyguluyor. İncelenen cisim: araba.',sh:'market',m:20,res:'Yatay: 30 − 30 = 0; düşey: 200 − 200 = 0 → a = 0. Sabit hız = denge (1. yasa): araba hareket ediyor ama net kuvvet sıfır.',
  f:[{ad:'Ağırlık (Dünya → araba)',k:'G = 200 N',a:270,v:200,ok:1,w:'G = 20 · 10 = 200 N.'},
     {ad:'Normal kuvvet (zemin → araba)',k:'N = 200 N',a:90,v:200,ok:1,w:'Zemin arabayı tekerleklerinden yukarı iter.'},
     {ad:'İtme (el → araba)',k:'F = 30 N',a:0,v:30,ok:1,w:'El arabaya değiyor ve onu ileri itiyor.'},
     {ad:'Sürtünme ve dirençler (zemin, hava → araba)',k:'f = 30 N',a:180,v:30,ok:1,w:'Harekete karşı yönde; hız sabit olduğu için itmeye eşit.'},
     {ad:'"Hız kuvveti" (hareket yönünde ek kuvvet)',k:'hız?',a:0,v:15,ok:0,w:'Sabit hızı korumak için hareket yönünde net kuvvet gerekmez; hızı koruyan eylemsizliktir.'}]},
 {ad:'Yukarı doğru hızlanan asansördeki kişi',d:'50 kg\'lık bir kişi asansörün tabanında duruyor; asansör yukarı doğru 2 m/s² ivmeyle hızlanıyor. İncelenen cisim: kişi.',sh:'asansor',m:50,res:'ΣF = 600 − 500 = 100 N yukarı → a = 100 / 50 = 2 m/s² yukarı. Normal kuvvet ağırlıktan büyük: kişi kendini ağır hisseder, baskül 60 "kg" gösterir. Ağırlık değişmedi!',
  f:[{ad:'Ağırlık (Dünya → kişi)',k:'G = 500 N',a:270,v:500,ok:1,w:'G = 50 · 10 = 500 N; asansörün hareketi ağırlığı değiştirmez.'},
     {ad:'Normal kuvvet (taban → kişi)',k:'N = 600 N',a:90,v:600,ok:1,w:'Kişiyi yukarı hızlandıracak kadar büyük: N − G = m·a → N = 600 N.'},
     {ad:'Halatın çekme kuvveti',k:'halat?',a:90,v:300,ok:0,w:'Halat asansör kabinine bağlıdır, kişiye değmez. Kabin kişiye tabanı aracılığıyla etki eder (normal kuvvet).'},
     {ad:'Kişinin tabana uyguladığı kuvvet',k:'kişi → taban',a:270,v:600,ok:0,w:'Normal kuvvetin tepkisidir; tabana etki eder.'}]},
 {ad:'Fren yapan bisiklet',d:'Bisiklet ve bisikletli birlikte 80 kg; düz yolda sağa giderken fren yapılıyor, pedal çevrilmiyor. Yolun tekerleklere uyguladığı sürtünme 240 N; hava direncini ihmal et. İncelenen cisim: bisiklet + bisikletli.',sh:'bisiklet',m:80,res:'ΣF = 240 N sola (harekete zıt) → a = 240 / 80 = 3 m/s² sola. Bisiklet sağa gidiyor ama ivmesi sola: yavaşlıyor.',
  f:[{ad:'Ağırlık (Dünya → bisiklet + bisikletli)',k:'G = 800 N',a:270,v:800,ok:1,w:'G = 80 · 10 = 800 N.'},
     {ad:'Normal kuvvet (yol → tekerlekler)',k:'N = 800 N',a:90,v:800,ok:1,w:'Düşeyde hareket yok: N = G.'},
     {ad:'Sürtünme (yol → tekerlekler)',k:'f = 240 N',a:180,v:240,ok:1,w:'Frenlenen tekerleklere yol harekete zıt yönde sürtünme uygular.'},
     {ad:'"Eylemsizlik kuvveti" (ileri)',k:'eylemsizlik?',a:0,v:120,ok:0,w:'Eylemsizlik bir kuvvet değil, cismin özelliğidir; uygulayanı yoktur.'},
     {ad:'Pedal kuvveti (ileri)',k:'pedal?',a:0,v:100,ok:0,w:'Pedal çevrilmiyor; üstelik bisikletlinin pedala kuvveti sistemin içinde kalır, sistemi hızlandıramaz.'}]}];
let SC={i:0,sel:new Set(),chk:false};
function scLoad(i){SC={i,sel:new Set(),chk:false};const S=SCS[i];$('#scDesc').innerHTML='<b>'+S.ad+':</b> '+S.d;
  $('#scBtns').innerHTML=S.f.map((f,j)=>'<button class="alt" data-scf="'+j+'">'+f.ad+'</button>').join('');
  $$('#scBtns [data-scf]').forEach(b=>b.onclick=()=>{const j=+b.dataset.scf;if(SC.sel.has(j))SC.sel.delete(j);else SC.sel.add(j);b.classList.toggle('alt',!SC.sel.has(j));SC.chk=false;scDraw();});
  scDraw();}
function scShape(svg,sh){const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),sk=css('--sky'),nv=css('--navy2'),pp=css('--paper');
  const R=(x,y,w,h,f,o)=>svg.appendChild(el('rect',Object.assign({x,y,width:w,height:h,rx:4,fill:f},o||{})));
  if(sh==='masa'){R(220,232,280,12,i2);R(236,244,10,90,i2);R(474,244,10,90,i2);R(320,200,80,32,sk,{stroke:nv,'stroke-width':2});return [360,216];}
  if(sh==='ip'){R(200,8,320,10,i2);svg.appendChild(el('line',{x1:360,y1:18,x2:360,y2:176,stroke:ink,'stroke-width':2}));svg.appendChild(el('path',{d:'M335 176 L385 176 L400 212 L320 212 Z',fill:sk,stroke:nv,'stroke-width':2}));return [360,196];}
  if(sh==='top'){svg.appendChild(el('line',{x1:360,y1:350,x2:360,y2:250,stroke:ln,'stroke-width':2,'stroke-dasharray':'4 6'}));svg.appendChild(el('circle',{cx:360,cy:216,r:22,fill:sk,stroke:nv,'stroke-width':2}));
    arrow(svg,470,250,470,170,i2,2,'5 4');svg.appendChild(el('text',{x:480,y:214,'font-size':'13',fill:i2},'hareket yönü'));return [360,216];}
  if(sh==='market'){R(150,262,420,6,i2);R(300,190,120,52,sk,{stroke:nv,'stroke-width':2});[318,402].forEach(x=>svg.appendChild(el('circle',{cx:x,cy:252,r:9,fill:ink})));
    arrow(svg,470,330,560,330,i2,2,'5 4');svg.appendChild(el('text',{x:470,y:352,'font-size':'13',fill:i2},'hareket yönü (sabit hız)'));return [360,216];}
  if(sh==='asansor'){svg.appendChild(el('line',{x1:360,y1:0,x2:360,y2:40,stroke:ink,'stroke-width':3}));R(270,40,180,310,'none',{stroke:i2,'stroke-width':3});R(270,340,180,10,i2);
    R(342,180,36,120,sk,{stroke:nv,'stroke-width':2});svg.appendChild(el('circle',{cx:360,cy:164,r:15,fill:sk,stroke:nv,'stroke-width':2}));
    arrow(svg,500,250,500,180,i2,2,'5 4');svg.appendChild(el('text',{x:510,y:220,'font-size':'13',fill:i2},'a = 2 m/s²'));return [360,240];}
  if(sh==='bisiklet'){R(120,286,480,6,i2);[300,420].forEach(x=>svg.appendChild(el('circle',{cx:x,cy:250,r:34,fill:'none',stroke:ink,'stroke-width':3})));
    svg.appendChild(el('path',{d:'M300 250 L345 200 L410 200 L420 250 M345 200 L330 180 M410 200 L405 176',fill:'none',stroke:nv,'stroke-width':4}));
    svg.appendChild(el('circle',{cx:338,cy:150,r:14,fill:sk,stroke:nv,'stroke-width':2}));svg.appendChild(el('line',{x1:338,y1:164,x2:330,y2:192,stroke:nv,'stroke-width':6}));
    arrow(svg,480,340,570,340,i2,2,'5 4');svg.appendChild(el('text',{x:480,y:362,'font-size':'13',fill:i2},'hareket yönü (fren)'));return [360,216];}
  return [360,200];}
function scDraw(){const S=SCS[SC.i],svg=$('#scSvg');svg.innerHTML='';const C=scShape(svg,S.sh),nv=css('--navy2'),ok=css('--ok'),bad=css('--bad');
  const mx=Math.max(...S.f.map(f=>f.v)),cnt={},idx={};
  const sel=[...SC.sel].sort((a,b)=>a-b);sel.forEach(j=>{const a=S.f[j].a;cnt[a]=(cnt[a]||0)+1;});
  sel.forEach(j=>{const f=S.f[j],r=f.a*Math.PI/180,ux=Math.cos(r),uy=-Math.sin(r),n=cnt[f.a],i=idx[f.a]=(idx[f.a]||0)+1;const o=(i-1-(n-1)/2)*18,ox=-uy*o,oy=ux*o;
    const L=34+86*f.v/mx,x1=C[0]+ox,y1=C[1]+oy,x2=x1+ux*L,y2=y1+uy*L,col=SC.chk?(f.ok?ok:bad):nv;arrow(svg,x1,y1,x2,y2,col,4);
    tx(svg,[x2+(ux>0.5?8:ux<-0.5?-8:10),y2+(uy>0.5?18:uy<-0.5?-6:-6)],f.k,col,{H:380,fs:'14',a:ux<-0.5?'end':'start'});});
  svg.appendChild(el('circle',{cx:C[0],cy:C[1],r:4,fill:css('--ink')}));
  const all=S.f.every((f,j)=>!!f.ok===SC.sel.has(j));let h;
  if(!SC.chk)h='Seçili kuvvet: '+SC.sel.size+'. Diyagram hazır olunca "Kontrol et".';
  else{h=S.f.map((f,j)=>{const s=SC.sel.has(j);if(s&&f.ok)return '✔ '+f.ad;if(s&&!f.ok)return '<span style="color:var(--bad)">✘ '+f.ad+': '+f.w+'</span>';if(!s&&f.ok)return '<span style="color:var(--bad)">◯ Eksik: '+f.ad+'. '+f.w+'</span>';return '';}).filter(Boolean).join('<br>');
    if(all){let sx=0,sy=0;S.f.forEach(f=>{if(f.ok){sx+=f.v*Math.cos(f.a*Math.PI/180);sy+=f.v*Math.sin(f.a*Math.PI/180);}});sx=Math.abs(sx)<1e-9?0:sx;sy=Math.abs(sy)<1e-9?0:sy;
      if(sx||sy){const L=Math.hypot(sx,sy),Ln=60;arrow(svg,C[0]+230,C[1],C[0]+230+sx/L*Ln,C[1]-sy/L*Ln,ok,5,'7 4');tx(svg,[C[0]+238,C[1]+(sy>0?40:-40)],'net '+f1(L)+' N',ok,{H:380,fs:'15'});}
      else tx(svg,[C[0]+200,C[1]-30],'net = 0',ok,{H:380,fs:'15'});
      h='<b style="color:var(--ok)">Diyagram doğru!</b> '+S.res+'<br><span style="font-size:15px">'+h+'</span>';}
    else h='<span style="font-size:15px">'+h+'</span>';}
  $('#scOut').innerHTML=h;}
$('#scSel').addEventListener('input',()=>scLoad(+$('#scSel').value));$('#scSel').addEventListener('change',()=>{if(+$('#scSel').value!==SC.i)scLoad(+$('#scSel').value);});
$('#scCheck').onclick=()=>{SC.chk=true;scDraw();};
$('#scShow').onclick=()=>{const S=SCS[SC.i];SC.sel=new Set();S.f.forEach((f,j)=>{if(f.ok)SC.sel.add(j);});$$('#scBtns [data-scf]').forEach(b=>b.classList.toggle('alt',!SC.sel.has(+b.dataset.scf)));SC.chk=true;scDraw();};

/* --- Ay'da tartılma --- */
const AGP=[{k:'Dünya (hesap)',g:10,n:'Gerçek ortalama değer ≈ 9,8 m/s²; bu pakette hesap kolaylığı için 10 alıyoruz.'},
 {k:'Ekvator',g:9.78,n:'Ekvatorda g en küçük: Dünya\'nın merkezinden en uzak noktadasın ve Dünya\'nın dönmesinin etkisi en büyük.'},
 {k:'Kutup',g:9.83,n:'Kutupta g en büyük: Dünya kutuplarda basık, merkeze daha yakınsın.'},
 {k:'Everest',g:9.76,n:'Yükseldikçe merkezden uzaklaşırsın, g azalır; ama 8,8 km, Dünya\'nın yaklaşık 6400 km\'lik yarıçapının yanında küçük.'},
 {k:'Uzay ist.',g:8.7,n:'Bu yükseklikte g hâlâ yüzeydekinin yaklaşık %89\'u. Astronotlar istasyonla birlikte sürekli serbest düştükleri (yörüngede dolandıkları) için ağırlıksız görünür; g sıfır değildir.'},
 {k:'Ay',g:1.6,n:'Ay\'ın kütlesi Dünya\'nınkinin yaklaşık 1/81\'i; yüzeyinde g, Dünya\'dakinin yaklaşık 1/6\'sı.'},
 {k:'Mars',g:3.7,n:'Mars\'ta g, Dünya\'dakinin yaklaşık 0,38 katı.'},
 {k:'Jüpiter',g:24.8,n:'Jüpiter\'in katı bir yüzeyi yok; değer bulut tepeleri için. Aynı kütle burada yaklaşık 2,5 kat ağır.'}];
function agDraw(){const li=+$('#agLoc').value;let g=+$('#agG').value;if(li>=0){g=AGP[li].g;$('#agG').value=g;}$('#agGo').value=fmtN(g);const m=+$('#agM').value;$('#agMo').value=m;const W=m*g;
  const svg=$('#agSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),sk=css('--sky'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),pp=css('--paper'),bad=css('--bad');
  /* dinamometre */
  svg.appendChild(el('rect',{x:60,y:6,width:100,height:8,fill:i2}));const sl=24+Math.min(W,2500)/2500*112;let d='M110 14 L110 22';for(let i=1;i<=12;i++)d+=' L'+(110+(i%2?12:-12))+' '+(22+sl*(i-0.5)/12);d+=' L110 '+(22+sl)+' L110 '+(30+sl);
  svg.appendChild(el('path',{d,fill:'none',stroke:nv,'stroke-width':3,'stroke-linejoin':'round'}));svg.appendChild(el('rect',{x:80,y:30+sl,width:60,height:30,rx:5,fill:sk,stroke:nv}));
  svg.appendChild(el('text',{x:110,y:50+sl,'text-anchor':'middle','font-size':'13',fill:ink},m+' kg'));
  svg.appendChild(el('text',{x:110,y:196,'text-anchor':'middle','font-size':'13',fill:i2},'dinamometre'));svg.appendChild(el('text',{x:110,y:214,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:gd},f1(W)+' N'));
  /* eşit kollu terazi */
  svg.appendChild(el('line',{x1:360,y1:56,x2:360,y2:170,stroke:i2,'stroke-width':4}));svg.appendChild(el('rect',{x:320,y:170,width:80,height:8,rx:3,fill:i2}));
  svg.appendChild(el('line',{x1:270,y1:56,x2:450,y2:56,stroke:ink,'stroke-width':4}));svg.appendChild(el('path',{d:'M352 50 L368 50 L360 62 Z',fill:ink}));
  [[285,'cisim'],[435,'kütle takımı']].forEach(([x,t])=>{svg.appendChild(el('line',{x1:x-22,y1:120,x2:x,y2:56,stroke:i2}));svg.appendChild(el('line',{x1:x+22,y1:120,x2:x,y2:56,stroke:i2}));
    svg.appendChild(el('path',{d:'M'+(x-30)+' 120 Q'+x+' 138 '+(x+30)+' 120 Z',fill:ln,stroke:i2}));svg.appendChild(el('rect',{x:x-20,y:96,width:40,height:22,rx:4,fill:t==='cisim'?sk:css('--gold2'),stroke:t==='cisim'?nv:gd}));
    svg.appendChild(el('text',{x,y:112,'text-anchor':'middle','font-size':'12',fill:ink},m+' kg'));});
  svg.appendChild(el('text',{x:360,y:196,'text-anchor':'middle','font-size':'13',fill:i2},'eşit kollu terazi'));svg.appendChild(el('text',{x:360,y:214,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:g>0?ok:bad},g>0?'dengede: '+m+' kg':'ölçemez (g = 0)'));
  /* baskül */
  svg.appendChild(el('rect',{x:560,y:60,width:80,height:30,rx:5,fill:ink}));svg.appendChild(el('text',{x:600,y:81,'text-anchor':'middle','font-size':'16','font-weight':'700',fill:'#7CFC9A'},f1(W/10)+' kg'));
  svg.appendChild(el('rect',{x:575,y:110,width:50,height:44,rx:5,fill:sk,stroke:nv}));svg.appendChild(el('text',{x:600,y:137,'text-anchor':'middle','font-size':'12',fill:ink},m+' kg'));
  svg.appendChild(el('rect',{x:540,y:154,width:120,height:16,rx:5,fill:i2}));
  svg.appendChild(el('text',{x:600,y:196,'text-anchor':'middle','font-size':'13',fill:i2},'baskül (Dünya ayarlı)'));svg.appendChild(el('text',{x:600,y:214,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:Math.abs(g-10)<1e-9?ok:bad},Math.abs(g-10)<1e-9?'doğru':'yanılıyor'));
  /* farklı yerlerde ağırlık */
  svg.appendChild(el('text',{x:10,y:240,'font-size':'13',fill:i2},'Aynı '+m+' kg\'lık cismin ağırlığı (kütle her yerde '+m+' kg):'));
  AGP.forEach((p,i)=>{const y=250+i*18,cur=Math.abs(p.g-g)<1e-9,L=Math.max(2,p.g/24.8*470);
    svg.appendChild(el('text',{x:96,y:y+13,'text-anchor':'end','font-size':'13','font-weight':cur?'700':'400',fill:ink},p.k));
    svg.appendChild(el('rect',{x:104,y:y+2,width:L,height:13,rx:3,fill:cur?gd:nv,opacity:cur?1:.45}));
    svg.appendChild(el('text',{x:110+L,y:y+13,'font-size':'12',fill:ink},f1(m*p.g)+' N'));});
  let h='<b>Kütle '+m+' kg</b> (yerden yere değişmez) · g = '+fmtN(g)+' m/s² · <b>ağırlık G = m·g = '+m+' · '+fmtN(g)+' = '+f1(W)+' N</b>';
  h+='<br><span style="font-size:15px">Baskül kuvvet ölçüp Dünya\'nın g değerine (10) böler: '+f1(W/10)+' "kg" gösterir'+(Math.abs(g-10)<1e-9?' (Dünya\'da doğru).':' (yanlış: gerçek kütle '+m+' kg).')+' Eşit kollu terazi kütleleri karşılaştırır: '+(g>0?m+' kg, her yerde aynı.':'g = 0 iken kefeler ağırlıksız, terazi hiçbir şeyi ölçemez.');
  h+='<br>Bu cismi sürtünmesiz yatay zeminde 2 m/s² ile hızlandırmak için gereken net kuvvet: m·a = '+m+' · 2 = <b>'+(2*m)+' N</b>; g\'ye bağlı değil, Ay\'da da aynı (eylemsizlik kütleye bağlı).';
  if(li>=0)h+='<br>'+AGP[li].n;else if(g===0)h+='<br>g = 0: ağırlık yok, ama kütle ve eylemsizlik duruyor; cismi itmek yine kuvvet ister.';
  $('#agOut').innerHTML=h+'</span>';}
$('#agLoc').addEventListener('input',agDraw);$('#agLoc').addEventListener('change',agDraw);
$('#agG').addEventListener('input',()=>{$('#agLoc').value='-1';agDraw();});$('#agM').addEventListener('input',agDraw);

/* --- Etki-tepki: kaykaycılar --- */
let ET={run:false,raf:0};
function etStop(){ET.run=false;cancelAnimationFrame(ET.raf);$('#etGo').textContent='▶ İt!';}
function etInit(){etStop();const m1=+$('#etM1').value,m2=+$('#etM2').value,F=+$('#etF').value,wall=$('#etR').value==='d';
  $('#etM1o').value=m1;$('#etM2o').value=m2;$('#etFo').value=F;$('#etM2').disabled=wall;
  ET={m1,m2,F,wall,a1:F/m1,a2:wall?0:F/m2,t:0,s1:0,s2:0,v1:0,v2:0,run:false,raf:0,last:0,end:false};etDraw();}
function etStep(dt){while(dt>1e-12){const push=ET.t<0.5-1e-9,h=push?Math.min(dt,0.5-ET.t):dt,a1=push?ET.a1:0,a2=push?ET.a2:0;
  ET.s1+=ET.v1*h+0.5*a1*h*h;ET.v1+=a1*h;ET.s2+=ET.v2*h+0.5*a2*h*h;ET.v2+=a2*h;ET.t+=h;dt-=h;}
  if(ET.t>=3-1e-9||330-ET.s1*60<40||(!ET.wall&&400+ET.s2*60>680))ET.end=true;}
function etLoop(ts){if(!ET.run)return;const dt=Math.min(0.05,Math.max(0,(ts-ET.last)/1000));ET.last=ts;etStep(dt);etDraw();if(ET.end){etStop();return;}ET.raf=requestAnimationFrame(etLoop);}
function etSk(svg,x,m,dir,lab,push){const ink=css('--ink'),nv=css('--navy2'),sk=css('--sky');const bw=14+m*0.2;
  svg.appendChild(el('rect',{x:x-32,y:184,width:64,height:7,rx:3,fill:ink}));[x-22,x+22].forEach(c=>svg.appendChild(el('circle',{cx:c,cy:196,r:5,fill:ink})));
  svg.appendChild(el('rect',{x:x-bw/2,y:112,width:bw,height:72,rx:8,fill:nv}));svg.appendChild(el('circle',{cx:x,cy:98,r:13,fill:nv}));
  if(push)svg.appendChild(el('line',{x1:x+dir*bw/2,y1:128,x2:x+dir*35,y2:128,stroke:nv,'stroke-width':6,'stroke-linecap':'round'}));
  svg.appendChild(el('text',{x,y:224,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:ink},lab));}
function etDraw(){const svg=$('#etSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),gd=css('--gold'),ok=css('--ok');
  svg.appendChild(el('rect',{x:0,y:201,width:720,height:39,fill:ln}));svg.appendChild(el('text',{x:8,y:22,'font-size':'13',fill:i2},'sürtünmesiz zemin'));
  const x1=330-ET.s1*60,x2=400+ET.s2*60,push=ET.t<0.5-1e-9;
  etSk(svg,x1,ET.m1,1,ET.m1+' kg',push);
  if(ET.wall){svg.appendChild(el('rect',{x:365,y:40,width:40,height:161,fill:i2}));for(let y=50;y<200;y+=20)svg.appendChild(el('line',{x1:365,y1:y,x2:405,y2:y+12,stroke:ln}));svg.appendChild(el('text',{x:385,y:34,'text-anchor':'middle','font-size':'13',fill:i2},'duvar'));}
  else etSk(svg,x2,ET.m2,-1,ET.m2+' kg',push);
  if(push){const L=ET.F*0.32;arrow(svg,x1,146,x1-L,146,gd,4);tx(svg,[x1-L-4,140],ET.F+' N',gd,{H:240,fs:'14',a:'end'});
    if(ET.wall){arrow(svg,385,100,385+L,100,gd,4);tx(svg,[392+L,94],ET.F+' N',gd,{H:240,fs:'14'});}else{arrow(svg,x2,146,x2+L,146,gd,4);tx(svg,[x2+L+4,140],ET.F+' N',gd,{H:240,fs:'14'});}
    arrow(svg,x1,62,x1-Math.min(150,ET.a1*14),62,ok,4);tx(svg,[x1-8,52],'a = '+f2(ET.a1)+' m/s²',ok,{H:240,fs:'14',a:'end'});
    if(!ET.wall){arrow(svg,x2,62,x2+Math.min(150,ET.a2*14),62,ok,4);tx(svg,[x2+8,52],'a = '+f2(ET.a2)+' m/s²',ok,{H:240,fs:'14'});}}
  else{tx(svg,[x1,70],'v = '+f2(ET.v1)+' m/s ←',ink,{H:240,fs:'14',a:'middle'});if(!ET.wall)tx(svg,[x2,70],'→ v = '+f2(ET.v2)+' m/s',ink,{H:240,fs:'14',a:'middle'});}
  tx(svg,[706,22],'t = '+f2(ET.t)+' s',i2,{H:240,fs:'13',a:'end'});
  let h='İtme süresince (0,5 s): soldakine <b>'+ET.F+' N sola</b>, '+(ET.wall?'duvara':'sağdakine')+' <b>'+ET.F+' N sağa</b> (etki-tepki: eşit büyüklük, zıt yön, farklı cisimler).<br><span style="font-size:15px">Soldaki: a = F/m = '+ET.F+'/'+ET.m1+' = '+f2(ET.a1)+' m/s² → itme bitince hızı '+f2(ET.a1*0.5)+' m/s. ';
  if(ET.wall)h+='Duvar Dünya\'ya bağlı; Dünya ile birlikte kütlesi çok büyük olduğundan ivmesi ölçülemeyecek kadar küçük. Kaykaycıyı geriye götüren, duvarın ona uyguladığı tepki kuvveti.';
  else h+='Sağdaki: a = '+ET.F+'/'+ET.m2+' = '+f2(ET.a2)+' m/s² → hızı '+f2(ET.a2*0.5)+' m/s. İvmeler oranı a₁/a₂ = '+f2(ET.a1/ET.a2)+' = m₂/m₁ = '+ET.m2+'/'+ET.m1+'. '+(ET.m1===ET.m2?'Kütleler eşit: ivmeler de eşit.':'Kuvvetler eşit; hafif olan daha büyük ivme kazanıyor.');
  $('#etOut').innerHTML=h+'</span>';}
$('#etGo').onclick=()=>{if(ET.run){etStop();return;}if(ET.t>0)etInit();if(!motionOn()){etStep(2);etDraw();return;}ET.run=true;$('#etGo').textContent='⏸ Durdur';ET.last=performance.now();ET.raf=requestAnimationFrame(etLoop);};
$('#etReset').onclick=etInit;
['#etM1','#etM2','#etF'].forEach(s=>$(s).addEventListener('input',etInit));$('#etR').addEventListener('change',etInit);$('#etR').addEventListener('input',etInit);
const ETP=[{m1:50,m2:50,F:150,r:'k'},{m1:80,m2:40,F:120,r:'k'},{m1:60,m2:50,F:120,r:'d'}];
$$('[data-et]').forEach(b=>b.onclick=()=>{const p=ETP[+b.dataset.et];$('#etM1').value=p.m1;$('#etM2').value=p.m2;$('#etF').value=p.F;$('#etR').value=p.r;etInit();});
function stopAll(){if(typeof FR!=='undefined'&&FR.run)frStop();if(typeof ET!=='undefined'&&ET.run)etStop();}
"""
# JS içindeki senaryo adları ve g değerleri Python listeleriyle aynı olmalı
for n in SCN: assert "ad:'"+n+"'" in SIM, n
for k in ['Dünya (hesap)','Ekvator','Kutup','Everest','Uzay ist.','Ay','Mars','Jüpiter']: assert "k:'"+k+"'" in SIM
assert re.findall(r",g:([\d.]+)",SIM)==[('%g'%x) for x in AGG]
build({'TITLE':"Fizik 9 · Hafta 6 · Newton'un Hareket Yasaları",'CRUMB':'Fizik · Ünite 2 Kuvvet ve Hareket · Hafta 6','SUBTITLE':'Eylemsizlik, F = m·a, etki-tepki, serbest cisim diyagramı, kütle ve ağırlık','PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Ünite 2 · Hafta 6','KEY':'ah9-fiz-h06','PACKAGE':"Fizik 9 · Ünite 2 · Hafta 6 · Newton\\'un hareket yasaları",'PAKET':'fiz-h06','HAFTA':'6','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'frInit();faDraw();scLoad(0);agDraw();etInit();'},'fiz-h06.html')
