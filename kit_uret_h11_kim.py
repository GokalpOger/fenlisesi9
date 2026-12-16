import json, re, html as _html
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
c2=lambda v:f'{v:.2f}'.replace('.',',')

# =====================================================================
# 1) Veri ve programatik doğrulama  (KİM.9.1.2, KİM.9.1.1 · Tema 1 bütünleştirme)
#    Tema 1 verileri Hafta 10 paketiyle aynıdır (tek kaynak, aynı sayılar):
#      kovalent yarıçap (pm, Cordero 2008), İE₁ (kJ/mol, NIST/CRC), Pauling elektronegatifliği,
#      iyon yarıçapı (pm, Shannon, 6 koordinasyon).
#    Bu haftanın problem verileri (etiket oranı, bekleme süresi, nitrat ölçümleri, sera ölçümleri)
#    kurgusaldır; her biri aşağıda assert ile iki kez hesaplanır.
#    Program dışı derinlik (doz ilkesi, LD50) yalnız t3'teki tek "Fen lisesi derinliği" kutusunda.
# =====================================================================
SYM20='H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca'.split()
Z=lambda s:SYM20.index(s)+1
ADI={'H':'Hidrojen','He':'Helyum','Li':'Lityum','Be':'Berilyum','B':'Bor','C':'Karbon','N':'Azot','O':'Oksijen','F':'Flor','Ne':'Neon',
     'Na':'Sodyum','Mg':'Magnezyum','Al':'Alüminyum','Si':'Silisyum','P':'Fosfor','S':'Kükürt','Cl':'Klor','Ar':'Argon','K':'Potasyum','Ca':'Kalsiyum'}
NOBLE=[0,2,10,18,36]
NOBN={2:'He',10:'Ne',18:'Ar',36:'Kr'}
def pos(z):
    P=next(p for p in range(1,5) if z<=NOBLE[p]);i=z-NOBLE[P-1]
    if P==1:return P,(1 if i==1 else 18)
    if i<=2:return P,i
    return P,i+10
assert pos(1)==(1,1) and pos(2)==(1,18) and pos(5)==(2,13) and pos(10)==(2,18) and pos(13)==(3,13) and pos(17)==(3,17) and pos(19)==(4,1) and pos(20)==(4,2)
VAL=lambda g:g if g<=2 else g-10
GN=lambda g:str(VAL(g))+'A'
RCOV={'H':31,'Li':128,'Be':96,'B':84,'C':76,'N':71,'O':66,'F':57,'Na':166,'Mg':141,'Al':121,'Si':111,'P':107,'S':105,'Cl':102,'K':203,'Ca':176}
IE1={'H':1312,'He':2372,'Li':520,'Be':899,'B':801,'C':1086,'N':1402,'O':1314,'F':1681,'Ne':2081,
     'Na':496,'Mg':738,'Al':578,'Si':787,'P':1012,'S':1000,'Cl':1251,'Ar':1521,'K':419,'Ca':590}
EN={'H':2.20,'Li':0.98,'Be':1.57,'B':2.04,'C':2.55,'N':3.04,'O':3.44,'F':3.98,'Na':0.93,'Mg':1.31,'Al':1.61,'Si':1.90,'P':2.19,'S':2.58,'Cl':3.16,'K':0.82,'Ca':1.00}
IR={'Li⁺':76,'Na⁺':102,'K⁺':138,'Mg²⁺':72,'Ca²⁺':100,'Al³⁺':54,'O²⁻':140,'S²⁻':184,'F⁻':133,'Cl⁻':181}
# Hafta 10 betiğindeki değerlerle birebir aynı mı? (iki kez: buradan ve kaynaktan)
_h10=open('kit_uret_h10_kim.py',encoding='utf-8').read()
for _nm,_d in (('RCOV',RCOV),('IE1',IE1),('EN',EN),('IR',IR)):
    _m=re.search(r'^'+_nm+r'=(\{.*?\})\s*$',_h10,re.M|re.S);assert _m and eval(_m.group(1))==_d,_nm
ORB=[('1s',2),('2s',2),('2p',6),('3s',2),('3p',6),('4s',2)]
SUPD=str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')
SUBD=str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉')
def cfg(z):
    out=[];r=z
    for o,c in ORB:
        if r<=0:break
        k=min(c,r);out.append((o,k));r-=k
    return out
cstr=lambda z:' '.join(o+str(k).translate(SUPD) for o,k in cfg(z))
def ksym(z):
    o,k=cfg(z)[-1];return (o[-1]=='s' and k in (1,2)) or (o[-1]=='p' and k in (3,6))
assert cstr(12)=='1s² 2s² 2p⁶ 3s²' and cstr(20)=='1s² 2s² 2p⁶ 3s² 3p⁶ 4s²' and cstr(8)=='1s² 2s² 2p⁴' and cstr(7)=='1s² 2s² 2p³'
def chg(n,sign):
    return (str(n).translate(SUPD) if n>1 else '')+sign
assert chg(1,'⁺')=='⁺' and chg(2,'⁻')=='²⁻' and chg(7,'⁻')=='⁷⁻'
def ion(s):
    """İlk 20 elementte kararlı iyon: metal (1A, 2A, 3A) verir, ametal (5A, 6A, 7A) alır."""
    z=Z(s);p,g=pos(z);v=VAL(g)
    if g in (1,2,13): return s+chg(v,'⁺'),z-v,'metal'
    if g in (15,16,17): return s+chg(8-v,'⁻'),z+8-v,'ametal'
    return None,None,None
for s_ in ['Na','Mg','Al','K','Ca','Li']: assert ion(s_)[1] in NOBN and ion(s_)[2]=='metal'
for s_ in ['N','O','F','S','Cl','P']: assert ion(s_)[1] in NOBN and ion(s_)[2]=='ametal'
assert ion('Al')[0]=='Al³⁺' and ion('Al')[1]==10 and ion('S')[0]=='S²⁻' and ion('S')[1]==18 and ion('Li')==('Li⁺',2,'metal')

def tok(m):
    k,*a=m.group(1).split(':')
    if k=='IE':return str(IE1[a[0]])
    if k=='R':return str(RCOV[a[0]])
    if k=='EN':return c2(EN[a[0]])
    if k=='IR':return str(IR[a[0]])
    if k=='CFG':return cstr(Z(a[0]))
    raise KeyError(m.group(1))
TK=lambda s:re.sub(r'«([^»]+)»',tok,s)
def TKall(x):
    if isinstance(x,str):return TK(x)
    if isinstance(x,list):return [TKall(v) for v in x]
    if isinstance(x,dict):return {k:TKall(v) for k,v in x.items()}
    return x

# --- bu haftanın problem verileri (kurgusal) ve iki kez hesap ---
ETIKET_SU_L,ETIKET_URUN_ML,KOVA_L,GOZ_ML=5,50,2,100        # t4 kart 1: "5 L suya 50 mL", 2 L kova, göz kararı 100 mL
URUN_ML=ETIKET_URUN_ML*KOVA_L/ETIKET_SU_L
assert URUN_ML==20 and ETIKET_URUN_ML/ETIKET_SU_L*KOVA_L==20 and GOZ_ML/URUN_ML==5 and GOZ_ML==5*URUN_ML
ILAC_GUN,BEKLE,HASAT=3,7,10                                    # t4 kart 2: 3 Haziran + 7 gün
assert ILAC_GUN+BEKLE==HASAT and HASAT-BEKLE==ILAC_GUN and HASAT<=30
NIT=[('Mart',18),('Nisan',26),('Mayıs',41),('Haziran',47)];NIT_SINIR=50   # t6 Fen lisesi 1
NIT_D=[b[1]-a[1] for a,b in zip(NIT,NIT[1:])]
assert NIT_D==[8,15,6] and max(NIT_D)==15 and NIT[2][1]-NIT[1][1]==15 and NIT_SINIR-NIT[-1][1]==3 and all(v<NIT_SINIR for _,v in NIT)
SERA=[(0,100),(2,50),(4,25)]                                   # test Q9: her 2 saatte yarıya
assert all(b[1]*2==a[1] for a,b in zip(SERA,SERA[1:])) and SERA[-1][1]/2==12.5 and 100/2**3==12.5 and 100-50*3<0

# =====================================================================
# 2) Bölümler (8 sekme)
# =====================================================================
SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Kimyasal madde kullanımından doğan problemleri nasıl çözeriz?</h1>
  <p class="lead">Kimyasal maddeler suyu içilebilir yapar, ürünü hastalıktan korur, evi temizler. Aynı maddeler yanlış yerde, yanlış miktarda ya da yanlış biçimde kullanılınca problem doğar: kapalı banyoda sıkılan bir sprey gözleri yakar, fazla gübre kuyu suyuna karışır, yan yana konan iki şişe bir depoda yangın riski yaratır. Bu hafta bu problemleri bir bilim insanı gibi, adım adım çözeceğiz.</p>
  <div class="card"><p><b>Bu haftanın yolculuğu:</b> Hafta 1'de kimyanın ne olduğunu, tehlike simgelerini ve laboratuvar kurallarını öğrendik. Şimdi bu bilgileri ev, laboratuvar, sanayi ve tarımdaki problemlere uygulayacağız. Sonra Tema 1'i bir zincirle bütünleştireceğiz: atomun yapısından elementin davranışına ve güvenli kullanımına.</p></div>
  <div class="box life"><div class="t">Merak sorusu</div>Bir tarlayı ilaçlayan üretici, ürününü neden hemen toplayıp satamaz? Hesabı ve cevabı 4. sekmede.</div>
  <div class="card"><b>Program çıktıları</b>
    <ul>
      <li><b>KİM.9.1.2</b> Farklı ortamlarda kimyasal maddelerin kullanımından kaynaklanan problemleri çözebilme · a) problemleri yapılandırır; b) özetler; c) çözümü gözleme, mevcut bilgiye ya da veriye dayalı tahmin eder; ç) kimyasal madde kullanımı ve güvenlik temelinde akıl yürütür; d) çözüme ilişkin değerlendirmede bulunur.</li>
      <li><b>KİM.9.1.1</b> Kimya biliminin günlük hayata katkısına ilişkin bilimsel çıkarım yapabilme · a) evde kullanılan kimyasal ürünlerin niteliklerini gözlemler; b) verileri kaydeder; c) verileri yorumlayarak kimyanın günlük hayata katkısını değerlendirir.</li>
    </ul>
  </div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (Tema 1 · Kimya Hayattır II ve bütünleştirme)</div>Kimyasal madde kaynaklı bir problemi beş adımda çözmek · evde, laboratuvarda, sanayide ve tarımda tipik problemleri ve önlemlerini tanımak · uyumsuz maddeleri ayırarak depolamak · etiket ve veriyle tahmin yapmak, çözümü ölçütlerle değerlendirmek · ev ürünlerini gözlemleyip verileri kaydetmek · Tema 1 bilgileriyle bir elementin kimlik zincirini kurmak.</div>
  <div class="card"><b>Önerilen akış (2 ders saati, 80 dk)</b><p>1. ders: hatırlatma 7 dk · beş adım, ev ve laboratuvar 18 dk · sanayi, tarım ve problem kartı 15 dk.<br>2. ders: katkı ve kariyer 8 dk · Tema 1 zinciri 8 dk · etkileşim 12 dk · kendini sına 12 dk. Günlük yaşam ve çözümlü örnekler evde.</p></div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen hafta: periyodik özellikler</b><p>Atom yarıçapı periyotta sağa küçülür, grupta aşağı büyür; iyonlaşma enerjisi ve elektronegatiflik genel olarak ters yönde değişir. İE₁'deki küçük düzensizlikleri küresel simetri açıklar. Bu hafta bu bilgi Tema 1 zincirinin bir halkası olacak.</p></div>
    <div class="card"><b>2 hafta önce: iyonlar</b><p>İlk 20 elementte atomlar elektron vererek ya da alarak çoğunlukla en yakın soy gazın dizilimine ulaşır: metaller katyon, ametaller anyon oluşturur. İyon, atomundan farklı davranır; bu hafta bunun güvenlikle ilgisini göreceğiz.</p></div>
    <div class="card"><b>Hafta 1'den köprü: güvenlik</b><p>Tehlike simgeleri maddenin özelliğini, laboratuvar kuralları güvenli davranışı anlatır. En önemli kural: ürünleri birbirine karıştırmamak. Bu hafta bu bilgileri problem çözmekte kullanacağız.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Biyoloji: canlıların ortak özelliklerini incelerken gözlem formuna veri kaydedeceksin; 3.5'teki ürün gözlem tablosu aynı beceriyi ister.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Kimyasal problem çözmenin beş adımı</h3>
  <p><b>Bilgi:</b> Her madde, su ve sofra tuzu da dahil, bir <b>kimyasal maddedir</b>. Kimyasal madde kaynaklı problemler çoğunlukla maddenin kendisinden değil, yanlış yerde, yanlış miktarda ya da yanlış biçimde kullanılmasından doğar. Program bu problemleri beş adımda çözmemizi ister. Animasyondaki örnek: tıkalı bir lavaboya lavabo açıcı dökülmüş, su hâlâ birikiyor ve evde biri üzerine başka bir ürün dökmek istiyor.</p>
  <table>
    <tr><th>Adım</th><th>Sorulan soru</th></tr>
    <tr><td>1. Yapılandır</td><td>Ne oldu, nerede, hangi maddeyle? Ne biliniyor, ne bilinmiyor?</td></tr>
    <tr><td>2. Özetle</td><td>Problem tek cümleyle nedir?</td></tr>
    <tr><td>3. Tahmin et</td><td>Gözlem, etiket ve veri neyi öngörüyor?</td></tr>
    <tr><td>4. Güvenlik temelinde akıl yürüt</td><td>Kim ve ne korunmalı, risk nasıl azalır?</td></tr>
    <tr><td>5. Değerlendir</td><td>Çözüm işe yaradı mı, yeni bir risk doğdu mu?</td></tr>
  </table>
  <div class="box warn"><div class="t">Tuzak: tahmin etmeden çözüme atlamak</div>"Bir ürün işe yaramadıysa daha güçlüsünü dökerim" düşüncesi 3. ve 4. adımları atlar. Tahmin çözümden önce, değerlendirme çözümden sonra gelir.</div>

  <h3>3.2 Evde kimyasal madde kullanımı</h3>
  <p><b>Bilgi:</b> Evdeki kimyasal kazaların çoğu birkaç alışkanlıktan doğar. Hafta 1'deki en önemli kural, yani ürünleri birbirine karıştırmamak, burada da geçerlidir; tablo ona eklenen dört hatayı gösterir.</p>
  <table>
    <tr><th>Hata</th><th>Neden problem?</th><th>Önlem</th></tr>
    <tr><td>Ürünü içecek şişesine aktarmak</td><td>Etiket ve uyarılar kaybolur; ürün su ya da içecek sanılabilir.</td><td>Ürün kendi etiketli kabında kalır.</td></tr>
    <tr><td>Kapalı ortamda kullanmak</td><td>Buhar ve gaz birikir, solunur; göz ve solunum yolu tahriş olur.</td><td>Pencere açık, kısa süre.</td></tr>
    <tr><td>"Daha çok ürün, daha temiz"</td><td>Fazlası daha iyi temizlemez; kalıntı, buhar ve atık sudaki kirlilik artar.</td><td>Etiketteki miktar ölçülür.</td></tr>
    <tr><td>Çocukların erişebileceği yerde saklamak</td><td>Renkli şişe ve kapsüller içecek ya da şeker sanılabilir.</td><td>Yüksek ya da kilitli dolap.</td></tr>
  </table>
  <div class="box warn"><div class="t">Acil durumda</div>Zehirlenme şüphesinde <b>114</b> Ulusal Zehir Danışma Merkezi'ni (UZEM), hayati tehlikede <b>112</b>'yi ara. Ürünün kabını ya da etiketini yanında tut; kendi başına bir şey içirme ya da kusturma, uzmanın söylediğini yap.</div>
  <div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>Toksikolojinin eski bir ilkesi: "Zehri dozu belirler." Zehirlilik LD50 değeriyle karşılaştırılır: vücut kütlesinin kilogramı başına, deney grubunun yarısında ölüme yol açan doz (mg/kg). LD50 ne kadar küçükse madde o kadar zehirlidir. Bu yüzden bilim insanları "kimyasal mı?" diye değil, "hangi madde, ne kadar, nasıl?" diye sorar.</div>

  <h3>3.3 Laboratuvarda: depolama ve kaza</h3>
  <p><b>Bilgi:</b> Birbiriyle tehlikeli tepkimeye girebilen maddelere <b>uyumsuz maddeler</b> denir. Laboratuvarda maddeler alfabeye göre değil, uyumluluğa göre saklanır:</p>
  <ul>
    <li>Asitler ile bazlar ayrı dolaplarda durur; karşılaşırlarsa ısı açığa çıkar, sıçrama olur.</li>
    <li>Oksitleyiciler yanıcılardan uzak tutulur; oksitleyici yanmayı besler, küçük bir yangını büyütür.</li>
    <li>Çamaşır suyu gibi hipoklorit içeren maddeler asitlerden uzak tutulur; karşılaşırlarsa zehirli gaz çıkar.</li>
    <li>Her şişe etiketlidir; sıvı şişeler alt raflarda, sızıntı tepsisinde durur.</li>
  </ul>
  <p>Her kimyasal maddenin bir <b>güvenlik bilgi formu</b> (GBF) vardır: maddenin tehlikelerini, nasıl depolanacağını, hangi maddelerle uyumsuz olduğunu, sızıntıda ve ilk yardımda ne yapılacağını yazar. Bir sızıntıda önce ortamdan uzaklaşılır ve öğretmene haber verilir; madde GBF'ye göre, uygun donanımla temizlenir.</p>
  <div class="box def"><div class="t">Tehlikeyi erken tanımak: KBRN Tespit ve Teşhis Sistemi</div>Türk savaş gemilerini kimyasal, biyolojik, radyoaktif ve nükleer tehditlere karşı 7/24 koruma altına almak için geliştirilen bir sistemdir. Ölçekleri çok farklı olsa da gemi ile laboratuvar aynı ilkeyi paylaşır: tehlike tanınmadan problem yapılandırılamaz.</div>

  <h3>3.4 Sanayide ve tarımda</h3>
  <p><b>Bilgi:</b> Sanayide aynı problemler büyük ölçekte görülür: tonlarca maddenin depolanması, çalışanların korunması, atıkların çevreye zarar vermeden uzaklaştırılması. Çalışanlar <b>kişisel koruyucu donanım</b> (KKD: gözlük, eldiven, maske, iş elbisesi) kullanır; atık su arıtılmadan dereye ya da denize verilmez. Kocaeli gibi sanayinin yoğun olduğu illerde bu kurallar hayati önemdedir.</p>
  <p>Türkiye'de kimyasalların güvenli yönetimini Çevre, Şehircilik ve İklim Değişikliği Bakanlığının düzenlemeleri belirler: kimyasalların kaydı, sınıflandırılması ve etiketlenmesi, GBF hazırlanması, atıkların lisanslı tesislerde işlenmesi bu düzenlemelerle zorunludur (örneğin Kimyasalların Kaydı, Değerlendirilmesi, İzni ve Kısıtlanması Yönetmeliği, kısaca KKDİK).</p>
  <p><b>Tarımda</b> gübre ve tarım ilacı verimi artırır, ama fazlası toprağa, yeraltı suyuna ve dereye geçer. Kurallar etikettedir: doz aşılmaz; rüzgârlı havada ilaçlanmaz; ilaçlarken KKD kullanılır; son ilaçlama ile hasat arasında etikette yazan süre beklenir; boş ambalaj başka işte kullanılmaz, toplama noktasına verilir.</p>
  <div class="sim">
    <h3>Problem kartı: beş adımda çöz</h3>
    <div class="hint">Bir ortam seç ve durumu oku. Beş adımın her birinde en uygun seçeneğe dokun. Yanlış seçimde nedenini okur, yeniden seçersin; doğru seçim döngüde bir sonraki adıma geçirir.</div>
    <div class="ctrl" id="pkOrt"></div>
    <div class="svgwrap"><svg id="pkSvg" viewBox="0 0 400 184" role="img" aria-label="Beş adımlı problem çözme döngüsü: yapılandır, özetle, tahmin et, güvenlik, değerlendir"></svg></div>
    <div class="readout" id="pkDur"></div>
    <div class="ctrl" id="pkOpts"></div>
    <div class="readout" id="pkOut"></div>
    <div class="ctrl"><button class="alt" id="pkReset">↺ Sıfırla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Dört farklı ortamda aynı beş adımlı yolun işlediğini. Yanlış seçeneklerin çoğu ya bir adımı atlar (ölçmeden suçlamak, tahmin etmeden çözüme geçmek) ya da kanıtsız bir yargıdır.</div>

  <h3>3.5 Kimyanın katkısı: gözlem, kariyer ve kurumlar</h3>
  <p><b>Bilgi:</b> Kimyanın günlük hayata katkısını görmek için evdeki ürünleri gözlemleyip verileri bir tabloya kaydeder, sonra yorumlarız. <b>Gözlem</b> duyularla ya da ölçümle elde edilen veridir; <b>yorum</b> veriden çıkarılan sonuçtur. Ürünler tadılmaz, karıştırılmaz, koku yalnız yelpazeleyerek alınır; etiket de bir veri kaynağıdır.</p>
  <table>
    <tr><th>Ürün</th><th>Gözlem ve etiket verisi</th><th>Yorum: kimyanın katkısı</th></tr>
    <tr><td>Sirke</td><td>Renksiz ya da açık renkli sıvı, keskin koku; etikette tehlike simgesi yok.</td><td>Gıdada güvenle kullanılır; üretimde bileşimi denetlenir.</td></tr>
    <tr><td>Çamaşır suyu</td><td>Açık sarı sıvı; etikette aşındırıcı ve çevre simgeleri, "asitlerle karıştırmayın" uyarısı.</td><td>Mikropları öldürür, hijyen sağlar; etiket kurallarıyla kullanılır.</td></tr>
    <tr><td>El dezenfektanı</td><td>Jel; elde çabuk buharlaşır; etikette alev simgesi.</td><td>İçindeki alkol mikropları etkisiz kılar; yanıcıdır, ateşten uzak tutulur.</td></tr>
  </table>
  <div class="box def"><div class="t">Performans görevi önerisi: haber yazısı ya da kamu spotu</div>Evde iki ya da üç ürünü güvenle gözlemle, verileri tabloya kaydet, kısa bir haber yazısı ya da kamu spotu hazırla. Ölçütler: gözlem ortamı oluşturma, niteliklerdeki farkları ortaya çıkarma, bunları kimya bilimiyle ilişkilendirme, günlük hayata katkıyı değerlendirme.</div>
  <table>
    <tr><th>Kariyer örneği</th><th>Alanı ve katkısı</th></tr>
    <tr><td>Aziz Sancar</td><td>Tıp eğitiminden sonra moleküler biyoloji ve biyokimya alanında araştırmacı oldu. Hücrelerin morötesi ışığın DNA'da açtığı hasarı nasıl onardığını aydınlattı; DNA onarım mekanizmaları üzerine çalışmalarıyla 2015 Nobel Kimya Ödülü'nü iki bilim insanıyla paylaştı.</td></tr>
    <tr><td>Oktay Sinanoğlu</td><td>Kuramsal kimyacı; uzun yıllar Yale Üniversitesi'nde kimya profesörü olarak çalıştı. Çok elektronlu atom ve moleküllerde elektronların birbirini nasıl etkilediğini açıklayan kuramlar geliştirdi; Hafta 10'daki "elektronlar arası itme" bu problemin bir parçasıdır.</td></tr>
  </table>
  <div class="box life"><div class="t">Okuma parçası: Türk-İslam âlimleri ve deneysel kimya</div>Câbir bin Hayyân deneyi bilginin temeline koymuş; damıtma ve kristallendirme gibi yöntemleri kullandığı kabul edilir. Ebû Bekir er-Râzî maddeleri sınıflandırmış, laboratuvar araç gereçlerini tanımlamıştır. Bîrûnî birçok maddenin özgül ağırlığını ölçmüştür. Üçü de bugünkü gözlem, ölçüm ve sınıflandırma becerilerinin öncüleridir.</div>
  <p>Kimya teknolojisi merkezleri ve Ar-Ge kuruluşları da (programda örnek verilen İstanbul Kimya Teknoloji Merkezi, KTM gibi) yeni ürün ve süreçler geliştirerek günlük hayata ve ekonomiye katkı sağlar.</p>

  <h3>3.6 Tema 1 bütünleştirme: atomdan güvenli kullanıma</h3>
  <p><b>Bilgi:</b> Tema 1'de bir elementin kimliğini halka halka kurduk: atomun yapısı (Hafta 2–3) → elektron dizilimi (Hafta 4) → periyodik tablodaki yeri (Hafta 5–6) → periyodik özellikleri (Hafta 7, 8, 10) → kararlı iyonu (Hafta 9) → davranışı ve güvenli kullanımı (Hafta 1, 11). Her halka bir öncekinden çıkar.</p>
  <p>Son halka bu haftayla birleşir: <b>aynı element, farklı tanecik hâlinde farklı davranır.</b> Sodyum metali suyla şiddetli tepkime verir; sofra tuzundaki sodyum ise neonla izoelektronik Na⁺ iyonu hâlindedir ve yemekte kullanılır. Klor gazı zehirlidir; tuzdaki Cl⁻ iyonu argonla izoelektroniktir ve vücudumuzda da bulunur. Bir maddeyi güvenle kullanmak için önce hangi taneciklerden oluştuğunu bilmek gerekir.</p>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Yer temizleyicisi: göz kararı mı, etiket mi?</h3>
    <p><b>Durum:</b> Bir evde yer silinirken temizleyici kovaya göz kararı, yaklaşık @@GOZ@@ mL dökülüyor. Ev ağır kokuyor, yerde kaygan bir tabaka kalıyor. Etikette "@@ESU@@ L suya 1 kapak (@@EUR@@ mL)" yazıyor; kova @@KOVA@@ litrelik.</p>
    <p><b>Kavramla bağ:</b> "Daha çok ürün, daha temiz" yanılgısı (3.2). Etiketteki oran, ürünün işini yapması için yeterli miktardır.</p>
    <p><b>Analiz:</b> @@KOVA@@ litrelik kova için gereken ürün @@EUR@@ × @@KOVA@@ / @@ESU@@ = @@URUN@@ mL. Dökülen @@GOZ@@ mL bunun @@KAT@@ katı: fazlası kalıntı, koku ve atık suya karışan kirlilik olarak geri döner.</p>
    <p><b>Sonuç:</b> Ürün ölçü kabıyla, etiketteki oranda kullanılır; ortam havalandırılır.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Tarlada ilaçlama: hasat ne zaman?</h3>
    <p><b>Durum:</b> Bir üretici domatesleri @@ILAC@@ Haziran'da ilaçladı ve ürünü pazara erken yetiştirmek istiyor. İlacın etiketinde "son uygulama ile hasat arasında en az @@BEKLE@@ gün" yazıyor.</p>
    <p><b>Kavramla bağ:</b> Bitki üzerindeki ilaç kalıntısı zamanla azalır; bekleme süresi bu yüzden etikettedir (3.4).</p>
    <p><b>Analiz:</b> @@ILAC@@ + @@BEKLE@@ = @@HASAT@@: ürün en erken @@HASAT@@ Haziran'da hasat edilir. Ürünü yıkamak bekleme süresinin yerini tutmaz.</p>
    <p><b>Sonuç:</b> Etiketteki süre beklenir; ilaçlama rüzgârsız havada, KKD ile yapılır. Merak sorusunun cevabı budur: kalıntı azalmadan ürün sofraya gitmemelidir.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Deprem ve sanayi: 1999'da İzmit</h3>
    <p><b>Durum:</b> 17 Ağustos 1999 Marmara depreminde İzmit'teki rafineride büyük bir yangın çıktı. Kocaeli'de birçok sanayi tesisi yerleşim alanlarına yakındır.</p>
    <p><b>Kavramla bağ:</b> Yanıcı maddeler büyük miktarda depolandığında (3.3, 3.4) bir afet kimyasal bir problemi tetikleyebilir.</p>
    <p><b>Analiz:</b> Problem yapılandırılınca: kaynak tanklar ve borular, tetikleyici deprem, etkilenenler çalışanlar, çevrede yaşayanlar, hava ve deniz. Önlemler: depremde kendiliğinden kapanan vanalar, tanklar arası güvenli mesafe, acil durum planı ve tatbikat.</p>
    <p><b>Sonuç:</b> Sanayi bölgesine yakın yaşayanlar resmî duyuruları izler, duman ve kokudan uzak durur, gerekirse 112'yi arar.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Depo rafı: uyumsuzları ayır</h3>
    <div class="hint">Sekiz şişeyi dört dolaba yerleştir: şişeyi sürükleyip dolaba bırak ya da önce şişeye, sonra dolaba dokun. Tuz ruhu ve akü asidi asit; sud kostik (lavabo açıcı) ve amonyak baz; etil alkol ve aseton yanıcı; derişik hidrojen peroksit ve güherçile oksitleyicidir. Her yerleştirmede nedenini oku.</div>
    <div class="svgwrap"><svg id="dpSvg" viewBox="0 0 400 346" role="img" aria-label="Sekiz kimyasal şişe ve dört depo dolabı: asit, baz, yanıcı, oksitleyici"></svg></div>
    <div class="readout" id="dpOut"></div>
    <div class="ctrl"><button class="alt" id="dpReset">↺ Sıfırla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Maddelerin uyumluluğa göre saklandığını: asitler bazlardan, oksitleyiciler yanıcılardan ayrı durur. Yanlış dolap denemesindeki uyarı, iki madde karşılaşırsa ne olacağını söyler. Gerçek bir depoda bu bilgi GBF'den okunur.</div>
  <div class="sim">
    <h3>Tema 1 zinciri: atomdan davranışa</h3>
    <div class="hint">Bir element seç ve zincirin dört halkasını sırayla kur: her halkada üç seçenekten doğru olana dokun. Yanlış seçimde nedenini okursun. Son halkada komşu elementle Hafta 10 verisi karşılaştırılır: genel eğilimin istisnalarını hatırla.</div>
    <div class="ctrl" id="znEls"></div>
    <div class="svgwrap"><svg id="znSvg" viewBox="0 0 400 330" role="img" aria-label="Seçilen elementin kimlik zinciri: dizilim, yer, kararlı iyon, komşu karşılaştırması"></svg></div>
    <div class="ctrl" id="znOpts"></div>
    <div class="readout" id="znOut"></div>
    <div class="ctrl"><button class="alt" id="znReset">↺ Sıfırla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Tema 1'in halkalarının birbirinden çıktığını: proton sayısı dizilimi, dizilim yeri, yer ve dizilim kararlı iyonu ve periyodik özellikleri belirler. Metaller elektron verip önceki soy gazla, ametaller elektron alıp aynı periyottaki soy gazla izoelektronik olur. Mg ile Al, N ile O karşılaştırmalarında küresel simetri istisnası görülür.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Depo rafında aseton ya da etil alkolü oksitleyici dolabına koymayı denediğinde hangi uyarıyı aldın? Yanıcı ile oksitleyici neden ayrı durur? &nbsp; 2) Tema 1 zincirinde ₁₂Mg'nin son halkasında ne gördün? Bu sonuç genel eğilime uyuyor mu? &nbsp; 3) Konudaki problem kartında Sanayi senaryosunun "tahmin et" adımında doğru seçenek neydi? Kanıta dayalı tahmin ile kanıtsız suçlama arasındaki fark nedir?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Ocak yanındaki kolonya: problemi yapılandır ve özetle</h3>
    <ol class="steps">
      <li>Veriler: kolonya şişesi ocağın hemen yanındaki rafta; etikette alev simgesi var; ocak her gün yanıyor. Bilinmeyen: şişenin ne kadar ısındığı.<div class="why">Yapılandırma: madde, ortam, gözlem ve etiket verisi, bilinmeyen.</div></li>
      <li>Özet: "Yanıcı bir sıvı, ısı ve alev kaynağının yanında saklanıyor."<div class="why">Özet tek cümledir ve henüz çözüm içermez.</div></li>
      <li>Tahmin ve çözüm: ısınan şişeden çıkan buhar alevle karşılaşırsa tutuşabilir. Kolonya ocaktan uzak, serin, kapalı bir dolaba konur; ocak yanarken kullanılmaz.<div class="why">Alev simgesi yanıcı demektir (Hafta 1); tahmin etiket verisine dayanır.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · ₁₂Mg'nin kimlik zincirini kur</h3>
    <ol class="steps">
      <li>12 elektron: <b>«CFG:Mg»</b>.<div class="why">Orbitaller enerji sırasıyla dolar (Hafta 4).</div></li>
      <li>En yüksek katman 3 → <b>3. periyot</b>; değerlik elektronu 2 (3s²) → <b>2A</b>; metal.<div class="why">Periyot en yüksek katmandan, A grubu değerlik elektronu sayısından gelir (Hafta 5–6).</div></li>
      <li>2 elektron verir → <b>Mg²⁺</b> (10 e⁻, neonla izoelektronik). Komşusu ₁₁Na'ya göre atomu küçük («R:Mg» &lt; «R:Na» pm), İE₁'i büyük («IE:Mg» &gt; «IE:Na» kJ/mol).<div class="why">Aynı katman, bir proton fazla: değerlik elektronları daha güçlü çekilir (Hafta 9–10).</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Kurgusal laboratuvar vakası: asit ile baz yan yana</h3>
    <ol class="steps">
      <li>Raf düzenlemesinde sud kostik (bazik, aşındırıcı) ile akü asidi yan yana konmuş; asit şişesinin kapağı çatlak. Özet: "Uyumsuz iki madde, biri sızdırabilecek hâlde yan yana."<div class="why">Önce yapılandır ve özetle: hangi maddeler, hangi kusur.</div></li>
      <li>Tahmin: asit sızıp bazla karşılaşırsa ısı açığa çıkar, sıçrama olur; ikisi de aşındırıcı olduğu için cilt ve göz yanığı riski doğar.<div class="why">Tahmin uyumsuzluk bilgisine dayanır (3.3).</div></li>
      <li>Çözüm: öğretmen eldiven ve gözlükle çatlak şişeyi sızıntı tepsisine alır; asit ve baz ayrı dolaplara konur. Değerlendirme: raf düzeni GBF'ye uygun mu, her şişe etiketli ve tepside mi?<div class="why">Değerlendirme yalnız "sorun bitti mi?" değil, "yeniden olmasın diye düzen değişti mi?" sorusudur.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bahçede doz kararı</h3>
    <ol class="steps">
      <li>Durum: yapraklarda hastalık lekesi var; üretici ilacı etikettekinin iki katı dozda, rüzgârlı bir öğleden sonra, kuyunun yanında hazırlamak istiyor. Üç risk: aşırı doz, rüzgâr, su kaynağına yakınlık.<div class="why">Bir durumda birden çok problem olabilir; yapılandırma hepsini ayırır.</div></li>
      <li>Tahmin: fazla ilaç hastalığı daha iyi önlemez, fazlası toprak yoluyla kuyuya ulaşabilir; rüzgâr ilacı komşu alanlara ve uygulayana taşır.<div class="why">Kaynak → yol → alıcı modeli (3.4).</div></li>
      <li>Çözüm: etiket dozu, rüzgârsız saat, kuyudan uzakta hazırlık, KKD, hasat bekleme süresi. Değerlendirme: hastalık geriledi mi, kuyu ve komşu alanlar etkilendi mi?<div class="why">Çözüm hem amaca (hastalık) hem güvenliğe (su, insan) göre değerlendirilir.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Kuyu suyunda nitrat: veriye dayalı tahmin</h3>
    <p>Bir bahçe kuyusunda nitrat ölçümleri (mg/L): @@NIT@@. Gübreleme Nisan ve Mayıs'ta yapıldı. Bu problemde içme suyu için sınır değer @@NS@@ mg/L kabul edilsin.</p>
    <ol class="steps">
      <li>Artışlar: @@ND@@ mg/L; en büyüğü gübreleme döneminde (Nisan → Mayıs). Haziran değeri sınırın @@NFARK@@ mg/L altında.<div class="why">Önce veri okunur, sonra yorum yapılır.</div></li>
      <li>Tahmin: aynı gübreleme sürerse sınır aşılabilir. Ama dört ölçüm kesin yargı için azdır ve nitratın başka kaynakları da olabilir (hayvan gübresi, atık su).<div class="why">Veriye dayalı tahmin "olabilir" der; veriden fazlasını iddia etmez.</div></li>
      <li>Çözüm: gübre bitkinin ihtiyacı kadar, kuyu çevresinde gübresiz şerit, aylık ölçüm. Değerlendirme ölçütü: sonraki ölçümlerde artış durdu mu? Sınır aşılırsa su içme amaçlı kullanılmaz.<div class="why">Değerlendirmenin ölçütü önceden belirlenir; yoksa çözümün işe yarayıp yaramadığı bilinemez.</div></li>
    </ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · X²⁺ ve Y²⁻ iyonlarının ikisi de argonla izoelektronik: X ve Y'yi bul, karşılaştır</h3>
    <ol class="steps">
      <li>18 elektron: X²⁺ → 18 + 2 = 20 proton → <b>₂₀Ca</b>; Y²⁻ → 18 − 2 = 16 proton → <b>₁₆S</b>.<div class="why">Katyonda proton = elektron + yük; anyonda proton = elektron − yük.</div></li>
      <li>Ca: «CFG:Ca» → 4. periyot 2A, metal. S: «CFG:S» → 3. periyot 6A, ametal.<div class="why">Atomun dizilimi yeri verir; iyonun dizilimi değil.</div></li>
      <li>İyon yarıçapı S²⁻ «IR:S²⁻» &gt; Ca²⁺ «IR:Ca²⁺» pm. İE₁ S «IE:S» &gt; Ca «IE:Ca» kJ/mol; elektronegatiflik S «EN:S» &gt; Ca «EN:Ca»: S elektron çeker, Ca verir.<div class="why">Aynı 18 elektronu Ca 4 proton fazla çeker; davranış farkı metal ile ametal farkıdır.</div></li>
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
    <div class="card"><b>Beş adım</b>Yapılandır, özetle, tahmin et, güvenlik temelinde akıl yürüt, değerlendir. Problemlerin çoğu maddenin kendisinden değil, yanlış yer, miktar ya da biçimde kullanılmasından doğar.</div>
    <div class="card"><b>Dört ortam</b>Ev: kendi kabı, havalandırma, etiket miktarı, çocuklardan uzak. Laboratuvar: uyumsuzları ayır, GBF oku. Sanayi: KKD, arıtma, düzenlemeler. Tarım: doz, rüzgâr, hasat bekleme süresi, ambalaj.</div>
    <div class="card"><b>Kimyanın katkısı</b>Gözlem veridir, yorum veriden çıkan sonuçtur. Ürünlerin niteliklerini tabloya kaydet, kimyayla ilişkilendir. Kariyer örnekleri: Aziz Sancar, Oktay Sinanoğlu.</div>
    <div class="card"><b>Tema 1 zinciri</b>Dizilim → yer → periyodik özellikler → kararlı iyon → davranış. Aynı element atom ve iyon hâlinde farklı davranır; güvenli kullanım taneciği bilmekle başlar.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Bir ürün işe yaramayınca üstüne başka bir ürün eklemek. Önce tahmin et ve güvenliği düşün; gerekirse mekanik çözüm ya da uzman.</li>
    <li>"Daha çok ürün, daha temiz" sanmak. Etiketteki miktar yeterlidir; fazlası kalıntı ve kirliliktir.</li>
    <li>Laboratuvarda maddeleri alfabeye ya da boş yere göre dizmek. Uyumluluğa göre saklanır: asit ile baz, oksitleyici ile yanıcı ayrı.</li>
    <li>Ölçmeden suçlamak ya da az veriden kesin yargıya varmak. Tahmin "olabilir" der; ölçümle sınanır.</li>
    <li>Element ile iyonunu aynı sanmak. Metal sodyum suyla şiddetli tepkime verir; tuzdaki Na⁺ güvenlidir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Hafta 12: <b>Bağ oluşumuna giriş ve metalik bağ</b> (Tema 2, KİM.9.2.1): iki atom arasında itme ve çekme, net kuvvet; elektron denizi modeli, metalik bağ kuvveti. Bu haftaki zincirin son halkası, yani atomların davranışı, Tema 2'nin başlangıcıdır. AD-2 Hafta 12'den sonra; Hafta 5–12 konularını kapsar.</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
REP={'@@GOZ@@':str(GOZ_ML),'@@ESU@@':str(ETIKET_SU_L),'@@EUR@@':str(ETIKET_URUN_ML),'@@KOVA@@':str(KOVA_L),'@@URUN@@':str(int(URUN_ML)),
     '@@KAT@@':str(int(GOZ_ML/URUN_ML)),'@@ILAC@@':str(ILAC_GUN),'@@BEKLE@@':str(BEKLE),'@@HASAT@@':str(HASAT),
     '@@NIT@@':' · '.join(f'{a} {v}' for a,v in NIT),'@@NS@@':str(NIT_SINIR),'@@ND@@':', '.join('+'+str(d) for d in NIT_D),'@@NFARK@@':str(NIT_SINIR-NIT[-1][1])}
for k,v in REP.items(): SEC=SEC.replace(k,v)
assert '@@' not in SEC
SEC=TK(SEC)
assert 'Mart 18 · Nisan 26 · Mayıs 41 · Haziran 47' in SEC and '+8, +15, +6' in SEC and '= 20 mL' in SEC and '3 + 7 = 10' in SEC

# =====================================================================
# 3) Hatırlatma ve test
# =====================================================================
MINI_L=[
 {"s":"<span class=\"tag\">Geçen hafta</span> \"Aynı periyotta soldan sağa İE₁ her adımda artar.\" genellemesini aşağıdaki komşu element çiftlerinden hangisi çürütür?","o":["₁₅P ve ₁₆S","₁₄Si ve ₁₅P","₁₆S ve ₁₇Cl","₁₁Na ve ₁₂Mg"],"a":0,
  "e":"İE₁: P «IE:P» &gt; S «IE:S» kJ/mol. P'nin 3p³ dizilimi yarı dolu, küresel simetrik; S'de eşleşmiş 3p elektronlarından biri daha kolay kopar. Diğer çiftlerde sağa doğru artar: Si «IE:Si» &lt; P «IE:P», S «IE:S» &lt; Cl «IE:Cl», Na «IE:Na» &lt; Mg «IE:Mg»."},
 {"s":"<span class=\"tag\">2 hafta önce</span> ₃Li atomu kararlı iyonunu oluşturduğunda aşağıdakilerden hangisi gerçekleşir?","o":["1 elektron verir; Li⁺ helyumla izoelektroniktir","1 elektron alır; Li⁻ berilyumla izoelektroniktir","3 elektron verir; Li³⁺ hidrojenle izoelektroniktir","7 elektron alır; Li⁷⁻ neonla izoelektroniktir"],"a":0,
  "e":"Li: 1s² 2s¹, bir değerlik elektronu. Metaller elektron verir: Li⁺ iyonunda 2 elektron kalır, helyumun dizilimi (1s²). 7 elektron alıp neona ulaşmak ya da iç katmandan elektron vermek çok daha fazla enerji ister; Be nötr bir atomdur, soy gaz değildir."},
 {"s":"<span class=\"tag\">Hafta 1'den</span> Laboratuvarda etiketi silinmiş, renksiz bir sıvıyla dolu bir şişe buldun. En doğru davranış hangisidir?","o":["Şişeyi kullanmaz, öğretmene haber verir","Yelpazeleyerek koklayıp ne olduğunu anlar","Renksiz olduğu için su sayıp lavaboya döker","Üzerine \"su\" yazıp rafa geri koyar"],"a":0,
  "e":"Kimliği bilinmeyen madde kullanılmaz, dökülmez, tahminle etiketlenmez. Renk ve koku maddeyi tanıtmaz; renksiz pek çok tehlikeli sıvı vardır. Bu hafta: etiket, kimyasal güvenliğin ilk halkasıdır."}]

QUIZ_L=[
 # --- temel (4) ---
 {"s":"Kimyasal madde kaynaklı bir problemde aşağıdakilerden hangisi <b>yapılandırma</b> adımına örnektir?","o":["Hangi maddenin nerede ve nasıl kullanıldığını, neyin bilinmediğini belirlemek","Uygulanan çözümün yeni bir risk doğurup doğurmadığını sonradan kontrol etmek","Etiket ve gözleme dayanarak olası nedeni önceden öngörmek","Problemi kısa ve tek bir cümleyle ifade etmek"],"a":0,
  "e":"Yapılandırma; maddeyi, ortamı, bilinenleri ve bilinmeyenleri ortaya koymaktır. Tek cümleye indirmek özetleme, olası nedeni öngörmek tahmin, yeni risk kontrolü değerlendirme adımıdır."},
 {"s":"Yer temizleyicisini boş bir su şişesine aktarmanın en önemli tehlikesi hangisidir?","o":["Etiket ve uyarılar kaybolur; ürün su sanılıp içilebilir","Ürün su şişesinin plastiğiyle tepkimeye girer ve şişe kendiliğinden patlar","Su şişesinde ürünün temizleme gücü zamanla tamamen kaybolur","Ürün bu şişede güneş görünce suya dönüşür ve işe yaramaz hâle gelir"],"a":0,
  "e":"Kendi kabından çıkan ürün, kimliğini ve uyarılarını gösteren etiketi kaybeder; içecek şişesinde su sanılıp içilebilir. Diğer seçenekler dayanaksızdır: sorun kabın kendisi değil, bilginin kaybolmasıdır."},
 {"s":"Laboratuvarda bir şişe devrildi; sıvı tezgâha yayıldı ve keskin bir koku çıktı. İlk yapılması gereken hangisidir?","o":["Ortamdan uzaklaşıp hemen öğretmene haber vermek","Sıvıyı kâğıt havluyla çıplak elle hızla silmek","Ne olduğunu anlamak için sıvıyı yakından koklamak","Sıvının üzerine bol su dökerek onu seyreltmek"],"a":0,
  "e":"Önce kişi korunur: ortamdan uzaklaşılır ve öğretmene haber verilir. Madde ancak GBF'ye göre, uygun donanımla temizlenir. Çıplak elle silmek, koklamak ya da bilinmeyen maddeye su dökmek yeni riskler doğurur."},
 {"s":"Aziz Sancar'ın 2015 Nobel Kimya Ödülü'nü paylaştığı çalışmalar hangi konudadır?","o":["DNA onarım mekanizmaları","Çok elektronlu atomların kuramı","Maddelerin özgül ağırlıklarının ölçülmesi","Damıtma ve kristallendirme yöntemleri"],"a":0,
  "e":"Aziz Sancar, hücrelerin morötesi ışığın DNA'da açtığı hasarı nasıl onardığını aydınlattı. Çok elektronlu atomların kuramı Oktay Sinanoğlu'nun, özgül ağırlık ölçümleri Bîrûnî'nin, damıtma ve kristallendirme Câbir bin Hayyân'ın adıyla anılır."},
 # --- orta (5) ---
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bir tarım ilacının etiketinde \"Boş ambalajı başka amaçla kullanmayın; toplama noktasına teslim edin.\" yazıyor. Bir üretici boş bidonu yıkayıp hayvanlarına su taşımak için kullanmak istiyor.<br>Bu durumla ilgili hangi akıl yürütme doğrudur?","o":["Bidonda ilaç kalıntısı kalabilir; taşınan su ve onu içen hayvanlar zarar görebilir","Bidon bir kez bol suyla yıkanınca ilaç tamamen gider, hiçbir sakıncası yoktur","Tarım ilaçları yalnız bitkileri etkiler, hayvanlara zarar vermez","Uyarı yalnız bidon satılmak istendiğinde geçerlidir"],"a":0,
  "e":"Yıkamak kalıntıyı tamamen gidermeyebilir; etiket bu yüzden ambalajın başka işte kullanılmasını yasaklar. Kaynak (bidon) → yol (su) → alıcı (hayvan) zinciri kurulmuş olur. Tarım ilaçları yalnız bitkileri etkilemez."},
 {"s":"Üç olay:<br>I. Evde kutusundan çıkarılıp başka bir kutuya konan tabletler yanlış ilaç sanılıp içiliyor.<br>II. Laboratuvarda etiketi silinen bir çözelti, su sanılarak deneyde kullanılıyor.<br>III. Bir fabrikada üzerinde içeriği yazmayan bir varil, atık sanılıp yanlış yere boşaltılıyor.<br>Üç problemin ortak özeti hangisidir?","o":["Maddenin kimliğini ve tehlikesini gösteren bilgi kaybolmuştur","Üç olayda da madde etikettekinden fazla kullanılmıştır","Üç olayda da kapalı ve havasız ortamda çalışılmıştır","Üç olayda da iki farklı kimyasal birbirine karıştırılmıştır"],"a":0,
  "e":"Özetleme, farklı ayrıntıların altındaki ortak problemi bulmaktır: üçünde de madde, kimliğini gösteren bilgiden (kutu, etiket, yazı) ayrılmıştır. Fazla kullanım, kapalı ortam ya da karıştırma bu olaylarda geçmez."},
 {"s":"Aşağıdaki element çiftlerinin hangisinde, birinci elementin kararlı iyonu ikinci elementin kararlı iyonuyla izoelektroniktir?","o":["₁₁Na ve ₉F","₁₁Na ve ₁₇Cl","₁₂Mg ve ₂₀Ca","₃Li ve ₉F"],"a":0,
  "e":"Na⁺: 11 − 1 = 10, F⁻: 9 + 1 = 10 elektron; ikisi de neonla izoelektronik. Cl⁻ 18, Ca²⁺ 18, Mg²⁺ 10, Li⁺ 2 elektronludur. Aynı periyotta ya da aynı grupta olmak izoelektronik olmayı sağlamaz."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Diş macunlarında florür (F⁻) iyonu bulunur; flor elementi ise çok zehirli ve aşındırıcı bir gazdır.<br>Bu farkı Tema 1 bilgisiyle en iyi açıklayan ifade hangisidir?","o":["F atomu 1 elektron alıp neonla izoelektronik F⁻ iyonuna dönüşür; iyonun davranışı atomunkinden farklıdır","F⁻ iyonunda F atomundan bir fazla proton vardır; bu yüzden iyon zararsızdır","F⁻ iyonunda 8 elektron vardır; bu yüzden iyon kararlı ve zararsızdır","Flor gazı ile florür aynı taneciklerden oluşur; fark yalnız renktedir"],"a":0,
  "e":"₉F: 1s² 2s² 2p⁵; bir elektron alınca 10 elektronlu, neonla izoelektronik F⁻ olur. Proton sayısı değişmez (9). Aynı element atom ve iyon hâlinde farklı davranır; güvenli kullanım taneciği bilmekle başlar."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bir serada ilaçlamadan sonra havadaki ilaç miktarı ölçülüyor (bağıl birim, havalandırma açık): 0. saat 100 · 2. saat 50 · 4. saat 25.<br>Bu veriye dayalı en geçerli tahmin hangisidir?","o":["Azalma aynı biçimde sürerse 6. saatte yaklaşık 12,5 birim beklenir","Her 2 saatte 50 birim azaldığı için 6. saatte miktar sıfır olur","Havalandırma tamamen kapatılsa bile miktar aynı hızla azalmayı sürdürür","Miktar 8. saatte yeniden artmaya başlar"],"a":0,
  "e":"Veride her 2 saatte miktar yarıya iniyor (100 → 50 → 25); aynı biçim sürerse 6. saatte 12,5. \"50 birim azalır\" yalnız ilk aralığa bakar ve 4. saat verisiyle çelişir. Havalandırma kapalıyken veri yok; 8. saatte artış için de dayanak yok."},
 # --- fen lisesi (3) ---
 {"s":"<b>Bilgi:</b> Bir okul laboratuvarında deneylerden kalan, metal iyonları içeren atık çözeltiler var. Önerilen çözümler:<br>I. Bol suyla seyreltip lavaboya dökmek.<br>II. Etiketli atık kabında toplayıp lisanslı bir firmaya teslim etmek.<br>III. Açık kapta bekletip suyun buharlaşmasını sağlamak.<br>İnsan sağlığı, çevre ve yasal düzenleme ölçütlerine göre hangileri uygundur?","o":["Yalnız II","I ve II","II ve III","I, II ve III"],"a":0,
  "e":"Seyreltmek maddeyi yok etmez; metal iyonları atık suyla çevreye ulaşır. Açık kapta bekletmek buhar ve kalıntı bırakır, atığı ortadan kaldırmaz. Atıkların lisanslı tesislerde işlenmesi düzenlemelerle zorunludur: yalnız II uygundur."},
 {"s":"Bir öğrenci ₈O için Tema 1 zincirini şöyle kurdu:<br>I. 1s² 2s² 2p⁴<br>II. 2. periyot 6A grubu<br>III. Kararlı iyonu O²⁺<br>IV. İE₁'i aynı periyottaki ₇N'ninkinden küçüktür<br>Bu zincirle ilgili hangisi doğrudur?","o":["Yalnız III hatalıdır; kararlı iyon O²⁻ olup neonla izoelektroniktir","III ve IV hatalıdır; O, N'nin sağında olduğu için İE₁'i daha büyüktür","Yalnız I hatalıdır; dizilim 1s² 2s² 2p⁶ olmalıdır","II ve III hatalıdır; O 2. periyot 4A grubundadır"],"a":0,
  "e":"O ametaldir, 2 elektron alır: O²⁻ (10 e⁻, Ne). IV doğrudur: İE₁ N «IE:N» &gt; O «IE:O» kJ/mol; N'nin 2p³ dizilimi küresel simetriktir. 1s² 2s² 2p⁶ iyonun dizilimidir, atomun değil; değerlik elektronu 6 olduğu için grup 6A'dır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bir şampuanın etiketinde \"Kimyasal içermez, %100 doğal\" yazıyor; içindekiler listesinde su, sodyum klorür ve sitrik asit var.<br>I. İddia yanlıştır; listedeki her madde bir kimyasal maddedir.<br>II. Ürün doğal kaynaklı olduğu için miktarı ne olursa olsun zararsızdır.<br>III. Ürünün güvenliği, etiketteki uyarılar ve kullanım biçimiyle değerlendirilmelidir.<br>Bu değerlendirmelerden hangileri bilimsel olarak doğrudur?","o":["I ve III","Yalnız I","I ve II","II ve III"],"a":0,
  "e":"Su da dahil her madde kimyasal maddedir; \"kimyasal içermez\" iddiası bilimsel değildir (I doğru). Problemler maddenin miktarından ve kullanım biçiminden doğar; doğal olmak zararsız olmak demek değildir (II yanlış, III doğru)."},
 # --- açık uçlu (2) ---
 {"open":True,"s":"<b>Durum:</b> Bir apartmanın kapalı otoparkında boya ve tiner kutuları duruyor; zaman zaman keskin koku geliyor ve kutuların yakınında bir elektrik panosu var.<br>(a) Problemi yapılandır: bilinenleri ve bilinmeyenleri yaz. (b) Problemi tek cümleyle özetle. (c) Olası riski etiket bilgisi ve gözleme dayanarak tahmin et. (d) Güvenlik temelinde iki çözüm öner. (e) Çözümlerini hangi ölçütlerle değerlendirirsin?",
  "ans":"(a) Bilinen: kapalı alan, yanıcı çözücü içeren boya ve tiner (etikette alev simgesi beklenir), koku (buhar), yakında elektrik panosu (kıvılcım kaynağı). Bilinmeyen: kutuların miktarı ve kapaklarının durumu, havalandırma. (b) Yanıcı buhar veren maddeler kapalı alanda bir kıvılcım kaynağının yanında depolanıyor. (c) Buhar birikir; kıvılcımla tutuşabilir, solunursa baş ağrısı ve tahriş yapabilir. (d) Kutular kapakları sıkı kapalı, iyi havalandırılan ve ısı/kıvılcım kaynaklarından uzak bir yere taşınır; gereksiz ve eski kutular belediyenin atık toplama sistemine verilir; ortam havalandırılır. (e) Ölçütler: koku ortadan kalktı mı, kutular kıvılcım kaynağından uzak mı, insan sağlığı ve çevre korundu mu, çözüm kalıcı mı. Puanlama: her alt madde 2 puan; etiket ve gözleme dayanmayan, kanıtsız yargılar puan almaz."},
 {"open":True,"s":"₁₇Cl için Tema 1 zincirini kur: (a) elektron dizilimi; (b) periyot ve grup; (c) kararlı iyonu ve izoelektronik olduğu soy gaz; (d) aynı gruptaki ₉F ile atom yarıçapını ve elektronegatifliği karşılaştır, nedenini yaz; (e) klorun metal mi ametal mi olduğunu ve bileşiklerinde elektron alma ya da verme eğilimini, klor gazı ile tuzdaki klorür iyonunun davranış farkıyla ilişkilendir.",
  "ans":"(a) «CFG:Cl». (b) 3. periyot 7A (değerlik elektronu 3s² 3p⁵ = 7). (c) 1 elektron alır: Cl⁻ (18 e⁻), argonla izoelektronik. (d) Yarıçap Cl «R:Cl» &gt; F «R:F» pm (Cl'de bir katman fazla); elektronegatiflik F «EN:F» &gt; Cl «EN:Cl» (F'de değerlik elektronları çekirdeğe daha yakın). (e) Klor ametaldir, elektron alma eğilimindedir. Klor gazı (atomlar iyonlaşmamış) zehirli ve tepkimeye yatkındır; tuzdaki Cl⁻ iyonu kararlı soy gaz dizilimindedir ve vücutta da bulunur. Puanlama: her alt madde 2 puan."}]
MINI_L=TKall(MINI_L);QUIZ_L=TKall(QUIZ_L)

# --- yapı denetimi ---
mc=[q for q in QUIZ_L if not q.get('open')]
assert len(QUIZ_L)==14 and len(mc)==12 and sum(1 for q in QUIZ_L if q.get('open'))==2 and len(MINI_L)==3
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc+MINI_L) and all(q.get('e') for q in mc+MINI_L)
assert all(q.get('ans') for q in QUIZ_L if q.get('open'))
plain_=lambda s:_html.unescape(re.sub(r'<[^>]+>','',s))
_longest=sum(1 for q in mc if all(len(plain_(q['o'][0]))>len(plain_(o)) for o in q['o'][1:]))
assert _longest<=4,('doğru seçenek en uzun',_longest)
# --- sayısal / olgusal cevapların yeniden hesaplanması (her biri iki yoldan) ---
_per3=[s for s in SYM20 if pos(Z(s))[0]==3]
_drops=[(a,b) for a,b in zip(_per3,_per3[1:]) if IE1[b]<IE1[a] and pos(Z(b))[1]!=18]
assert ('P','S') in _drops and ('Si','P') not in _drops and ('S','Cl') not in _drops and ('Na','Mg') not in _drops          # MINI 0
assert IE1['P']>IE1['S'] and ksym(Z('P')) and not ksym(Z('S'))
assert ion('Li')[0]=='Li⁺' and Z('Li')-1==2 and NOBN[ion('Li')[1]]=='He'                                                   # MINI 1
_q7=[('Na','F'),('Na','Cl'),('Mg','Ca'),('Li','F')]                                                                          # Q7
assert [ion(a)[1]==ion(b)[1] for a,b in _q7]==[True,False,False,False] and Z('Na')-1==Z('F')+1==10
assert ion('F')==('F⁻',10,'ametal') and Z('F')+1==10                                                                        # Q8
assert SERA[-1][1]/2==12.5 and 100*0.5**3==12.5                                                                              # Q9
assert cstr(8)=='1s² 2s² 2p⁴' and pos(8)==(2,16) and ion('O')[0]=='O²⁻' and NOBN[ion('O')[1]]=='Ne' and IE1['N']>IE1['O']  # Q11
assert cstr(17)=='1s² 2s² 2p⁶ 3s² 3p⁵' and pos(17)==(3,17) and ion('Cl')==('Cl⁻',18,'ametal') and RCOV['Cl']>RCOV['F'] and EN['F']>EN['Cl']  # açık 2
assert cstr(12)=='1s² 2s² 2p⁶ 3s²' and pos(12)==(3,2) and ion('Mg')[1]==10 and RCOV['Mg']<RCOV['Na'] and IE1['Mg']>IE1['Na']  # çözümlü T2
assert 18+2==Z('Ca') and 18-2==Z('S') and pos(20)==(4,2) and pos(16)==(3,16) and IR['S²⁻']>IR['Ca²⁺'] and IE1['S']>IE1['Ca'] and EN['S']>EN['Ca']  # çözümlü F2
# --- program sınırı: "Fen lisesi derinliği" kutusu tek; ona özgü terimler soru/mini/kit_ek'te yok ---
ALLQ=J(QUIZ_L)+J(MINI_L)
assert SEC.count('Fen lisesi derinliği (program dışı)')==1
for w in ['LD50','dozu belirler','mg/kg','Toksikoloji']: assert w not in ALLQ,w
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"

# =====================================================================
# 4) Simülasyon verileri
# =====================================================================
# Problem kartı: 4 ortam × 5 adım × 3 seçenek (ilk seçenek doğru; gösterim sırası JS'de karışır)
PK=[
 {'ad':'Ev','d':'Penceresiz bir banyoda küf spreyi sıkılırken gözler yandı ve öksürük başladı.','st':[
   {'q':'Durumu nasıl yapılandırırsın?','o':[
     ['Ürün küf spreyi, ortam penceresiz banyo, belirti göz yanması ve öksürük; bilinmeyen: etken madde.','Doğru: madde, ortam, gözlem ve bilinmeyen birlikte yazıldı.'],
     ['Banyo çok kirliydi, bu yüzden sprey işe yaramadı.','Bu bir yargı; madde, ortam ve belirtiler yazılmadı.'],
     ['Spreyin markası kötü, başka marka alınmalı.','Kanıtsız bir sonuç; problem henüz yapılandırılmadı.']]},
   {'q':'Problemi tek cümleyle özetle.','o':[
     ['Kapalı bir ortamda kullanılan spreyin buharı solunuyor.','Doğru: problemin özü tek cümlede.'],
     ['Banyoda küf var.','Bu problemin nedeni değil, spreyin kullanılma nedeni.'],
     ['Sprey çok pahalı.','Güvenlikle ilgisi yok.']]},
   {'q':'Gözleme ve etikete dayanarak ne tahmin edersin?','o':[
     ['Etiketteki "iyi havalandırılan yerde kullanın" uyarısına uyulmamış; buhar birikmiş olabilir.','Doğru: tahmin etiket ve gözleme dayanıyor.'],
     ['Göz yanması küften kaynaklanır, spreyle ilgisi yoktur.','Dayanaksız: belirtiler sprey sıkılırken başladı.'],
     ['Sprey bozulmuş olmalı.','Bu tahmini destekleyen bir veri yok.']]},
   {'q':'Güvenlik temelinde ne yaparsın?','o':[
     ['Banyodan çık, temiz havaya geç, gözleri bol suyla yıka; geçmezse 114\'ü ara.','Doğru: önce kişi korunur.'],
     ['Pencere yok, kapıyı da kapat ve işi çabuk bitir.','Buhar daha çok birikir; risk artar.'],
     ['Spreyi suyla karıştır, daha az koksun.','Ürün etiket dışında karıştırılmaz.']]},
   {'q':'Çözümü nasıl değerlendirirsin?','o':[
     ['Belirtiler geçti mi? Sonraki kullanımda kapı açık, aspiratör çalışıyor, kısa süre ve eldiven.','Doğru: hem sonuç hem tekrarını önleme değerlendirildi.'],
     ['Bir şey olmadı sayılır, aynı şekilde devam edilir.','Değerlendirme yapılmadı; problem tekrar eder.'],
     ['Bir dahaki sefere spreyin iki katı kullanılır, iş çabuk biter.','Fazla ürün buharı artırır.']]}]},
 {'ad':'Laboratuvar','d':'Deney sonunda lavabonun yanında etiketsiz iki beher kaldı; içlerindeki sıvılar renksiz.','st':[
   {'q':'Durumu nasıl yapılandırırsın?','o':[
     ['İki beherdeki maddeler bilinmiyor; deneyde kullanılan maddeler föyde yazılı; etiketli atık kapları var.','Doğru: bilinen ve bilinmeyen ayrıldı.'],
     ['Renksiz oldukları için ikisi de sudur.','Renk maddeyi tanıtmaz; bu bir varsayım.'],
     ['Beherler başka bir sınıfa aittir.','Problemin kimyasal kısmı yapılandırılmadı.']]},
   {'q':'Problemi tek cümleyle özetle.','o':[
     ['Kimliği belirsiz iki atık güvenle nereye konacak?','Doğru: problemin özü bu.'],
     ['Lavabo dağınık.','Güvenlik problemi bu değil.'],
     ['Deney uzun sürdü.','Problemle ilgisi yok.']]},
   {'q':'Bilgiye dayanarak ne tahmin edersin?','o':[
     ['Föydeki madde listesi beherlerde ne olabileceğini daraltır, ama kesin kimliği vermez.','Doğru: tahmin bilgiyle daraltılır ama kesinlik iddia edilmez.'],
     ['Koklayınca ne oldukları kesin anlaşılır.','Koku maddeyi güvenle tanıtmaz; koklamak risklidir.'],
     ['İki beher karıştırılırsa ne oldukları görülür.','Bilinmeyen maddeler asla karıştırılmaz.']]},
   {'q':'Güvenlik temelinde ne yaparsın?','o':[
     ['Beherlere dokunmadan öğretmene haber ver; atıklar onun yönlendirmesiyle etiketli kaplara konur.','Doğru.'],
     ['Bol suyla lavaboya dök.','Bilinmeyen madde lavaboya dökülmez.'],
     ['İkisini tek bir kaba boşalt.','Bilinmeyen iki madde karıştırılmaz.']]},
   {'q':'Çözümü nasıl değerlendirirsin?','o':[
     ['Bundan sonra her beher deney sırasında etiketlenecek; kural tutuyor mu, izlenir.','Doğru: değerlendirme yeni kurala ve izlemeye bağlandı.'],
     ['Beherler gitti, iş bitti.','Problem tekrar edebilir; ders çıkarılmadı.'],
     ['Etiket gereksiz, dikkatli olmak yeter.','Etiket, kimyasal güvenliğin ilk halkasıdır.']]}]},
 {'ad':'Sanayi','d':'Bir fabrikanın atık su çıkışının aşağısındaki derede ölü balıklar görülüyor.','st':[
   {'q':'Durumu nasıl yapılandırırsın?','o':[
     ['Ne zaman başladı, derenin hangi kesiminde, atık su ne içeriyor, başka kaynak var mı?','Doğru: yer, zaman, olası kaynaklar ve bilinmeyenler.'],
     ['Balıklar her yıl ölür, olağandır.','Veri olmadan genelleme.'],
     ['Fabrika hemen kapatılmalı.','Bu bir çözüm önerisi; problem henüz yapılandırılmadı.']]},
   {'q':'Problemi tek cümleyle özetle.','o':[
     ['Derenin atık su çıkışından sonraki kesiminde canlılar zarar görüyor.','Doğru.'],
     ['Derede balık var.','Problem bu değil.'],
     ['Fabrika büyük.','Problemle doğrudan ilgisi yok.']]},
   {'q':'Gözleme dayanarak ne tahmin edersin?','o':[
     ['Ölümler çıkışın aşağısında yoğunsa atık su olası nedendir; su ölçümüyle sınanmalı.','Doğru: kanıta dayalı tahmin, sınama önerisiyle.'],
     ['Ölçmeye gerek yok, fabrika kesin suçludur.','Kanıtsız suçlama; tahmin ölçümle sınanmadan yargı olmaz.'],
     ['Balıkları kuşlar öldürmüştür.','Gözlemle desteklenmiyor.']]},
   {'q':'Güvenlik temelinde ne yaparsın?','o':[
     ['Dereye girilmez, balık tutulmaz; yetkili kurum bilgilendirilir, ölçüm yapılır.','Doğru: insanlar korunur, yetkili ölçer.'],
     ['Ölü balıklar toplanıp yenir.','Kirlenmiş olabilir; tehlikeli.'],
     ['Dereye kireç dökülerek su temizlenir.','Bilinmeyen kirliliğe rastgele madde eklenmez.']]},
   {'q':'Çözümü nasıl değerlendirirsin?','o':[
     ['Arıtma düzeltildikten sonra ölçümler ve canlı gözlemi tekrarlanır.','Doğru: ölçütlü değerlendirme.'],
     ['Bir süre balık görülmezse sorun bitmiştir.','Balık görülmemesi sorunun bittiğini göstermez.'],
     ['Haber unutulunca sorun çözülmüş olur.','Değerlendirme veriye dayanır.']]}]},
 {'ad':'Tarım','d':'Bir bahçede öğle saatinde ilaçlama yapıldı; ertesi gün komşu kovanlarda ölü arılar bulundu.','st':[
   {'q':'Durumu nasıl yapılandırırsın?','o':[
     ['Hangi ilaç, hangi saatte, rüzgârda mı uygulandı; etikette arılarla ilgili uyarı var mı?','Doğru.'],
     ['Arılar zaten kışın ölür.','Olay ilaçlamanın ertesi günü oldu; bu genelleme dayanaksız.'],
     ['Arıcı kovanları başka yere taşımalı.','Çözüm önerisi; problem henüz yapılandırılmadı.']]},
   {'q':'Problemi tek cümleyle özetle.','o':[
     ['İlaçlamanın zamanı ve biçimi arıları etkilemiş olabilir.','Doğru.'],
     ['Bahçede hastalık var.','İlaçlamanın nedeni, problemin kendisi değil.'],
     ['Arılar bahçeyi seviyor.','Problemle ilgisi yok.']]},
   {'q':'Etikete dayanarak ne tahmin edersin?','o':[
     ['Etikette "arıların uçtuğu saatlerde uygulamayın" yazıyorsa öğle uygulaması arıları etkilemiş olabilir.','Doğru: tahmin etiket verisine dayanıyor.'],
     ['İlaç arılara etki etmez.','Etiketi okumadan verilen yargı.'],
     ['Ölümlerin nedeni kesin olarak hava sıcaklığıdır.','Veri yok; kesinlik iddiası dayanaksız.']]},
   {'q':'Güvenlik temelinde ne yaparsın?','o':[
     ['Sonraki uygulama akşam, rüzgârsız havada, etiket dozunda; arıcıya önceden haber verilir.','Doğru.'],
     ['Daha az ilaçlamak için dozu artırıp bir kerede bitirmek.','Fazla doz zararı büyütür.'],
     ['İlacı başka bir ilaçla karıştırıp etkisini artırmak.','Etiket dışı karıştırma yapılmaz.']]},
   {'q':'Çözümü nasıl değerlendirirsin?','o':[
     ['Sonraki uygulamalardan sonra arı kayıpları ve bitki sağlığı izlenir.','Doğru: iki ölçüt birlikte.'],
     ['Arıcı şikâyet etmezse sorun yoktur.','Değerlendirme veriye dayanır.'],
     ['Bitkiler iyileştiyse arılar önemli değildir.','Çözüm yalnız amaca göre değil, güvenliğe göre de değerlendirilir.']]}]}]
for P_ in PK:
    assert len(P_['st'])==5 and all(len(S_['o'])==3 and len({o[0] for o in S_['o']})==3 for S_ in P_['st'])
    assert all(S_['o'][0][1].startswith('Doğru') and not any(o[1].startswith('Doğru') for o in S_['o'][1:]) for S_ in P_['st'])
PKORD=[[1,0,2],[2,1,0],[0,2,1],[1,2,0],[2,0,1]]
assert all(sorted(o)==[0,1,2] for o in PKORD) and [o.index(0) for o in PKORD]==[1,2,0,2,1]   # doğru seçenek hep aynı yerde değil

# Depo rafı: 8 şişe, 4 dolap (0 asit, 1 baz, 2 yanıcı, 3 oksitleyici)
DPC=['Asit','Baz','Yanıcı','Oksitleyici']
DPB=[{'n':'Tuz ruhu','f':'HCl çöz.','c':0},{'n':'Etil alkol','f':'C₂H₅OH','c':2},{'n':'Sud kostik','f':'NaOH','c':1},{'n':'H₂O₂','f':'derişik','c':3},
     {'n':'Aseton','f':'çözücü','c':2},{'n':'Akü asidi','f':'H₂SO₄ çöz.','c':0},{'n':'Güherçile','f':'KNO₃','c':3},{'n':'Amonyak','f':'NH₃ çöz.','c':1}]
assert sorted(b['c'] for b in DPB)==[0,0,1,1,2,2,3,3] and [b['c'] for b in DPB[:4]]!=[0,1,2,3]
DPOK=['Asitler bazlardan ayrı durur: karşılaşırlarsa ısı açığa çıkar, sıçrama olur.','Bazlar asitlerden ayrı durur; ikisi de aşındırıcıdır.',
      'Yanıcılar oksitleyicilerden ve ısı kaynaklarından uzak, serin yerde durur.','Oksitleyiciler yanıcılardan uzak durur: yanmayı besler, yangını büyütür.']
DPX={'01':'Asit ile baz aynı dolapta karşılaşırsa ısı açığa çıkar, sıçrama olur.','23':'Yanıcı ile oksitleyici yan yana durursa küçük bir kıvılcım büyük bir yangına dönüşebilir.',
     'x':'Her sınıf kendi dolabında saklanır; hangi maddelerle uyumsuz olduğu GBF\'de yazar.'}
DPNE=['bir asittir','bir bazdır','yanıcı bir maddedir','bir oksitleyicidir']
DP={'b':DPB,'cab':DPC,'ok':DPOK,'x':DPX,'ne':DPNE}
assert len(''.join(DPC[3]))<=11 and all(len(b['n'])<=10 and len(b['f'])<=10 for b in DPB)

# Tema 1 zinciri: 10 element × 4 halka (seçenekler veriden üretilir; ilk seçenek doğru)
ZORD=['N','O','F','Na','Mg','Al','S','Cl','K','Ca']
ZNB={'N':'O','O':'F','F':'O','Na':'Mg','Mg':'Al','Al':'Si','S':'Cl','Cl':'S','K':'Ca','Ca':'K'}
def zlinks(s):
    z=Z(s);p,g=pos(z);v=VAL(g);io,ne,kind=ion(s);last_o,last_k=cfg(z)[-1]
    # 1) dizilim
    d2=('1s² 2s² 2p⁶ 3s² 3p⁶ 3d'+str(z-18).translate(SUPD)) if z>18 else cstr(z+1)
    L1={'t':'Elektron dizilimi','o':[cstr(z),cstr(z-1),d2],
        'x':['',f'Bu dizilimde {z-1} elektron var; nötr atomda elektron sayısı proton sayısına ({z}) eşittir.',
             ('4s orbitali 3d\'den önce dolar (Hafta 4).' if z>18 else f'Bu dizilimde {z+1} elektron var; nötr atomda {z} elektron olmalı.')],
        'ok':f'{z} elektron, orbitaller enerji sırasıyla doldu.'}
    # 2) yer
    wp=p+1 if p<4 else p-1
    wg=(str(last_k)+'A') if last_o.endswith('p') else (str(p)+'A')
    assert wg!=GN(g)
    L2={'t':'Periyodik tablodaki yeri','o':[f'{p}. periyot · {GN(g)} grubu',f'{wp}. periyot · {GN(g)} grubu',f'{p}. periyot · {wg} grubu'],
        'x':['',f'Periyot, en yüksek katman numarasıdır: {p}.',
             (f'Grup, değerlik elektronu sayısıdır (ns + np = {v}), yalnız p elektronları değil.' if last_o.endswith('p') else f'Periyot numarası grubu vermez; değerlik elektronu sayısı {v}.')],
        'ok':f'En yüksek katman {p}, değerlik elektronu {v}.'}
    # 3) kararlı iyon
    n=abs(int(re.sub(r'\D','',io.translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹','0123456789'))) or 1))
    if kind=='metal':
        prev=NOBN[z-v];nxt=NOBN[next(x for x in NOBLE if x>z)]
        o3=[f'{io} · {prev} ile izoelektronik',f'{s}{chg(v,"⁻")} · {nxt} ile izoelektronik',f'{s}{chg(8-v,"⁻")} · {nxt} ile izoelektronik']
        x3=['','Metaller elektron verir, katyon oluşturur.',f'{8-v} elektron almak, {v} elektron vermekten çok daha zordur.']
    else:
        nxt=NOBN[z+8-v];prev=NOBN[max(x for x in NOBLE if x<z)]
        o3=[f'{io} · {nxt} ile izoelektronik',f'{s}{chg(8-v,"⁺")} · {prev} ile izoelektronik',f'{s}{chg(v,"⁺")} · {prev} ile izoelektronik']
        x3=['','Ametaller elektron alır, anyon oluşturur.',f'{v} elektron vermek çok enerji ister; {8-v} elektron almak yeter.']
    assert n==(v if kind=='metal' else 8-v)
    L3={'t':'Kararlı iyonu','o':o3,'x':x3,'ok':('Metal: elektron verir.' if kind=='metal' else 'Ametal: elektron alır.')+f' {ne} elektron, {NOBN[ne]} dizilimi.'}
    # 4) komşu karşılaştırması (Hafta 10 verisi)
    b=ZNB[s];assert pos(Z(b))[0]==p and b in RCOV
    op='>' if IE1[s]>IE1[b] else '<';rop='<' if op=='>' else '>'
    wr='<' if RCOV[s]>RCOV[b] else '>'
    exc=(op=='>')!=(Z(s)>Z(b))            # periyotta sağdaki daha büyük beklenir; değilse istisna
    L4={'t':f'Komşusu {b} ile karşılaştır (Hafta 10)','o':[f'İE₁: {s} {op} {b}',f'İE₁: {s} {rop} {b}',f'Yarıçap: {s} {wr} {b}'],
        'x':['',('Genel eğilim bunu söyler, ama veri tersini gösterir: küresel simetri istisnası.' if exc else f'Veri: İE₁ {s} {IE1[s]}, {b} {IE1[b]} kJ/mol.'),
             f'Veri: yarıçap {s} {RCOV[s]}, {b} {RCOV[b]} pm; ifade ters.'],
        'ok':f'İE₁ {IE1[s]} {op} {IE1[b]} kJ/mol'+(' (küresel simetri istisnası).' if exc else '.')}
    for L_ in (L1,L2,L3,L4): assert len(set(L_['o']))==3
    return {'z':z,'ad':ADI[s],'sub':str(z).translate(SUBD),'kind':kind,'L':[L1,L2,L3,L4]}
ZN={s:zlinks(s) for s in ZORD}
assert [s for s in ZORD if 'istisna' in ZN[s]['L'][3]['ok']]==['N','Mg']     # yalnız N > O ve Mg > Al ters
assert ZN['Mg']['L'][3]['o'][0]=='İE₁: Mg > Al' and ZN['Na']['L'][2]['o'][0]=='Na⁺ · Ne ile izoelektronik' and ZN['Cl']['L'][2]['o'][0]=='Cl⁻ · Ar ile izoelektronik'
assert ZN['K']['L'][0]['o'][2]=='1s² 2s² 2p⁶ 3s² 3p⁶ 3d¹' and ZN['Ca']['L'][1]['o'][0]=='4. periyot · 2A grubu'

# =====================================================================
# 5) Simülasyon kodu
# =====================================================================
SIM=r"""
/* --- ortak: zaman damgalı, sınırlı dt'li tween --- */
function k11tween(dur,draw,done){const h={raf:0};if(!motionOn()){draw(1);if(done)done();return h;}let last=null,t=0;
  const f=ts=>{if(last===null)last=ts;const dt=Math.min(0.05,Math.max(0,(ts-last)/1000));last=ts;t+=dt;const p=Math.min(1,t/dur);draw(p);if(p<1)h.raf=requestAnimationFrame(f);else{h.raf=0;if(done)done();}};
  h.raf=requestAnimationFrame(f);return h;}
let pkH={raf:0},dpH={raf:0},znH={raf:0};
function stopAll(){[pkH,dpH,znH].forEach(h=>{cancelAnimationFrame(h.raf);h.raf=0;});}
const k11ease=p=>p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
/* --- Problem kartı (3.4) --- */
const PK=__PK__,PKORD=__PKORD__;
const PKN=['Yapılandır','Özetle','Tahmin et','Güvenlik','Değerlendir'];
const PKP=[[200,30],[340,86],[290,154],[110,154],[60,86]];
let PKS={o:0,s:0,w:0,fb:''};
function pkDraw(dot){const svg=$('#pkSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ln=css('--line'),ink=css('--ink'),pp=css('--paper'),ok=css('--ok');
  for(let i=0;i<5;i++){const a=PKP[i],b=PKP[(i+1)%5],d=i<PKS.s;svg.appendChild(el('line',{x1:a[0],y1:a[1],x2:b[0],y2:b[1],stroke:d?nv:ln,'stroke-width':d?3:2,'stroke-dasharray':i===4?'6 5':''}));}
  PKP.forEach((p,i)=>{const dn=i<PKS.s,cur=i===PKS.s;svg.appendChild(el('rect',{x:p[0]-56,y:p[1]-17,width:112,height:34,rx:9,fill:dn?nv:pp,stroke:cur?gd:nv,'stroke-width':cur?3:1.5}));
    svg.appendChild(el('text',{x:p[0],y:p[1]+5,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:dn?pp:ink},(i+1)+'. '+PKN[i]));});
  const c=PKS.s>=5;svg.appendChild(el('text',{x:200,y:100,'text-anchor':'middle','font-size':'15','font-weight':'700',fill:c?ok:ink},c?'Çözüldü ✔':PK[PKS.o].ad));
  if(dot)svg.appendChild(el('circle',{cx:dot[0],cy:dot[1],r:7,fill:gd}));}
function pkRender(){const P=PK[PKS.o],s=PKS.s;pkDraw(null);
  let d='<b>Durum:</b> '+P.d;if(s<5)d+='<br><b>Adım '+(s+1)+'/5 · '+PKN[s]+':</b> '+P.st[s].q;$('#pkDur').innerHTML=d;
  const box=$('#pkOpts');box.innerHTML='';
  if(s<5)PKORD[s].forEach(k=>{const b=document.createElement('button');b.type='button';b.className='alt';b.textContent=P.st[s].o[k][0];b.onclick=()=>pkPick(k);box.appendChild(b);});
  $('#pkOut').innerHTML=(PKS.fb||'Bir seçeneğe dokun.')+(s>=5?'<br><b>Döngü tamam.</b> Hatalı seçim: '+PKS.w+'. Başka bir ortamı dene.':'')+'<span id="pkRes" data-o="'+PKS.o+'" data-s="'+s+'" data-w="'+PKS.w+'"></span>';}
function pkPick(k){const P=PK[PKS.o],s=PKS.s;if(s>=5)return;const O=P.st[s].o[k];
  if(k===0){PKS.fb='✔ '+O[1];PKS.s++;const a=PKP[s],b=PKP[(s+1)%5];cancelAnimationFrame(pkH.raf);pkRender();
    pkH=k11tween(0.6,p=>{const e=k11ease(p);pkDraw(p<1?[a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e]:null);});}
  else{PKS.w++;PKS.fb='✘ '+O[1]+' Yeniden seç.';pkRender();}}
function pkInit(){k5seg($('#pkOrt'),PK.map(p=>p.ad),0,i=>{cancelAnimationFrame(pkH.raf);PKS={o:i,s:0,w:0,fb:''};pkRender();});
  $('#pkReset').onclick=()=>{cancelAnimationFrame(pkH.raf);PKS={o:PKS.o,s:0,w:0,fb:''};pkRender();};pkRender();}
/* --- Depo rafı (Etkileşim) --- */
const DP=__DP__;
const DPW=92,DPH=54,DPCY=146,DPCH=196;
const dpHome=i=>[4+(i%4)*99,6+Math.floor(i/4)*64];
const dpCabX=c=>3+c*99;
const dpSlot=(c,k)=>[dpCabX(c)+1,DPCY+46+k*70];
let DPS={pl:{},sel:-1,w:0,fb:'',drag:null};
function dpPos(i,ov){if(ov&&ov.i===i)return [ov.x,ov.y];const p=DPS.pl[i];return p?dpSlot(p.c,p.k):dpHome(i);}
function dpDraw(ov){const svg=$('#dpSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ln=css('--line'),ink=css('--ink'),ink2=css('--ink2'),pp=css('--paper'),sky=css('--sky'),bg=css('--bg');
  DP.cab.forEach((t,c)=>{const x=dpCabX(c),hl=DPS.sel>=0;const r=el('rect',{x,y:DPCY,width:94,height:DPCH,rx:8,fill:bg,stroke:hl?gd:nv,'stroke-width':hl?2.5:1.5,'stroke-dasharray':hl?'6 4':''});
    r.addEventListener('click',()=>{if(DPS.sel>=0)dpTry(DPS.sel,c,dpHome(DPS.sel));});svg.appendChild(r);
    svg.appendChild(el('text',{x:x+47,y:DPCY+26,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:ink,'pointer-events':'none'},t));});
  svg.appendChild(el('line',{x1:0,y1:DPCY-8,x2:400,y2:DPCY-8,stroke:ln,'stroke-width':1.5,'stroke-dasharray':'4 4'}));
  DP.b.forEach((b,i)=>{if(ov&&ov.i===i)return;dpBottle(svg,i,dpPos(i,ov));});
  if(ov)dpBottle(svg,ov.i,[ov.x,ov.y]);}
function dpBottle(svg,i,p){const b=DP.b[i],pl=!!DPS.pl[i],sel=DPS.sel===i;const nv=css('--navy2'),gd=css('--gold'),ink=css('--ink'),ink2=css('--ink2'),pp=css('--paper'),sky=css('--sky');
  const g=el('g',{transform:'translate('+p[0]+','+p[1]+')','data-i':i});
  g.appendChild(el('rect',{x:0,y:0,width:DPW,height:DPH,rx:9,fill:pl?sky:pp,stroke:sel?gd:nv,'stroke-width':sel?3.5:1.5}));
  g.appendChild(el('text',{x:DPW/2,y:22,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:ink,'pointer-events':'none'},b.n));
  g.appendChild(el('text',{x:DPW/2,y:42,'text-anchor':'middle','font-size':'13',fill:ink2,'pointer-events':'none'},b.f));
  svg.appendChild(g);if(!pl)dpBind(svg,g,i);}
function dpBind(svg,g,i){let st=null;
  g.addEventListener('pointerdown',e=>{st={x:e.clientX,y:e.clientY,m:false};});
  g.addEventListener('pointermove',e=>{if(st&&!st.m&&Math.hypot(e.clientX-st.x,e.clientY-st.y)>6)st.m=true;});
  k5drag(svg,g,q=>{if(!st||!st.m)return;DPS.drag={i,x:q.x-DPW/2,y:q.y-DPH/2};g.setAttribute('transform','translate('+DPS.drag.x+','+DPS.drag.y+')');});
  g.addEventListener('pointerup',()=>{const d=DPS.drag;if(st&&st.m&&d&&d.i===i){DPS.drag=null;const cx=d.x+DPW/2,cy=d.y+DPH/2,c=Math.floor((cx-3)/99);
      if(cy>DPCY-10&&c>=0&&c<4)dpTry(i,c,[d.x,d.y]);else dpFly(i,[d.x,d.y],dpHome(i));}
    else{DPS.sel=DPS.sel===i?-1:i;DPS.fb=DPS.sel>=0?'<b>'+DP.b[i].n+'</b> seçildi: şimdi bir dolaba dokun.':'';dpDraw();dpText();}st=null;});}
function dpFly(i,a,b,done){cancelAnimationFrame(dpH.raf);dpH=k11tween(0.4,p=>{const e=k11ease(p);if(p<1)dpDraw({i,x:a[0]+(b[0]-a[0])*e,y:a[1]+(b[1]-a[1])*e});else{dpDraw();if(done)done();}});}
function dpTry(i,c,from){if(DPS.pl[i])return;const b=DP.b[i];DPS.sel=-1;
  if(b.c===c){const k=Object.values(DPS.pl).filter(p=>p.c===c).length;DPS.pl[i]={c,k};DPS.fb='✔ <b>'+b.n+'</b> → '+DP.cab[c]+' dolabı. '+DP.ok[c];dpText();dpFly(i,from,dpSlot(c,k));}
  else{DPS.w++;const key=[b.c,c].sort().join('');const why=DP.x[key]||DP.x.x;DPS.fb='✘ <b>'+b.n+'</b> buraya konmaz: '+why+' '+b.n+' '+DP.ne[b.c]+'.';dpText();dpFly(i,from,dpHome(i));}}
function dpText(){const n=Object.keys(DPS.pl).length;let m=DPS.fb||'Bir şişe seç ya da sürükle.';
  if(n===8)m+='<br><b>Depo güvenli: 8/8.</b> Hatalı deneme: '+DPS.w+'. Asitler bazlardan, oksitleyiciler yanıcılardan ayrı.';else m+='<br>Yerleşen: '+n+'/8';
  $('#dpOut').innerHTML=m+'<span id="dpRes" data-n="'+n+'" data-w="'+DPS.w+'"></span>';}
function dpInit(){$('#dpReset').onclick=()=>{cancelAnimationFrame(dpH.raf);DPS={pl:{},sel:-1,w:0,fb:'',drag:null};dpDraw();dpText();};dpDraw();dpText();}
/* --- Tema 1 zinciri (Etkileşim) --- */
const ZN=__ZN__,ZORD=__ZORD__,ZNORD=[[2,0,1],[0,2,1],[1,2,0],[2,1,0]];
let ZNS={e:'Na',k:0,w:0,fb:'',an:-1,ap:1};
function znDraw(){const svg=$('#znSvg');svg.innerHTML='';const D=ZN[ZNS.e];const nv=css('--navy2'),gd=css('--gold'),ln=css('--line'),ink=css('--ink'),ink2=css('--ink2'),pp=css('--paper'),sky=css('--sky');
  svg.appendChild(el('rect',{x:120,y:4,width:160,height:56,rx:10,fill:pp,stroke:nv,'stroke-width':2}));
  svg.appendChild(el('text',{x:200,y:32,'text-anchor':'middle','font-size':'22','font-weight':'700',fill:ink},D.sub+ZNS.e));
  svg.appendChild(el('text',{x:200,y:52,'text-anchor':'middle','font-size':'13',fill:ink2},D.ad+' · '+(D.kind==='metal'?'metal':'ametal')));
  D.L.forEach((L,j)=>{const y=74+j*64,done=j<ZNS.k,cur=j===ZNS.k;
    svg.appendChild(el('line',{x1:200,y1:y-14,x2:200,y2:y,stroke:j<=ZNS.k?nv:ln,'stroke-width':2.5}));
    svg.appendChild(el('rect',{x:10,y,width:380,height:52,rx:9,fill:pp,stroke:cur?gd:(done?nv:ln),'stroke-width':cur?3:1.5}));
    if(done){const w=j===ZNS.an?380*ZNS.ap:380;svg.appendChild(el('rect',{x:10,y,width:w,height:52,rx:9,fill:sky}));}
    svg.appendChild(el('text',{x:22,y:y+19,'font-size':'14',fill:ink2},(j+1)+' · '+L.t));
    svg.appendChild(el('text',{x:22,y:y+42,'font-size':'16','font-weight':'700',fill:done?ink:ink2},done?L.o[0]:(cur?'? (aşağıdan seç)':'?')));});}
function znRender(){znDraw();const D=ZN[ZNS.e],k=ZNS.k,box=$('#znOpts');box.innerHTML='';
  if(k<4)ZNORD[k].forEach(i=>{const b=document.createElement('button');b.type='button';b.className='alt';b.textContent=D.L[k].o[i];b.onclick=()=>znPick(i);box.appendChild(b);});
  let m=ZNS.fb||'Halka 1: doğru dizilime dokun.';if(k>=4)m+='<br><b>Zincir tamam.</b> Hatalı seçim: '+ZNS.w+'. '+(D.kind==='metal'?'Metal: bileşiklerinde elektron verir, katyon olarak bulunur.':'Ametal: bileşiklerinde elektron alır ya da çeker.');
  $('#znOut').innerHTML=m+'<span id="znRes" data-e="'+ZNS.e+'" data-k="'+k+'" data-w="'+ZNS.w+'"></span>';}
function znPick(i){const D=ZN[ZNS.e],k=ZNS.k;if(k>=4)return;const L=D.L[k];
  if(i===0){ZNS.fb='✔ '+L.ok;ZNS.k++;ZNS.an=k;ZNS.ap=0;cancelAnimationFrame(znH.raf);znRender();znH=k11tween(0.5,p=>{ZNS.ap=k11ease(p);znDraw();});}
  else{ZNS.w++;ZNS.fb='✘ '+L.x[i]+' Yeniden seç.';znRender();}}
function znInit(){k5seg($('#znEls'),ZORD.map(s=>ZN[s].sub+s),ZORD.indexOf('Na'),i=>{cancelAnimationFrame(znH.raf);ZNS={e:ZORD[i],k:0,w:0,fb:'',an:-1,ap:1};znRender();});
  $('#znReset').onclick=()=>{cancelAnimationFrame(znH.raf);ZNS={e:ZNS.e,k:0,w:0,fb:'',an:-1,ap:1};znRender();};znRender();}
"""
SIM=(SIM.replace('__PK__',J(PK)).replace('__PKORD__',J(PKORD)).replace('__DP__',J(DP)).replace('__ZN__',J(ZN)).replace('__ZORD__',J(ZORD)))
assert '__' not in SIM.replace('__proto__','')
assert not re.search(r'^(?:const|let|function)\s+(fmt|plain|el|css|go|tick|save|state|body|bar|h|S|KEY|TABS|grade|report|flush|shuf|makeQ|NS|MINI|QUIZ|box|curTab|renderMini|renderQuiz|lockQuiz|markDone|syncProgress|buildReport|applyTheme|applyMotion|motionOn)\b',SIM,re.M)
assert 'setInterval' not in SIM and SIM.count('requestAnimationFrame(')>=2 and 'k5drag(' in SIM and SIM.count('k5seg(')==2
assert re.search(r'Math\.min\(0\.05',SIM)          # sınırlı dt
# Simülasyon etkileşim sayısı: doğru çözüm < 60 dokunuş
assert 5*len(PK)<60 and 2*len(DPB)<60 and 4*len(ZORD)<60

# =====================================================================
# 6) Yapı denetimleri ve üretim
# =====================================================================
for bad in ['Ali Han','{{','«','»','—']: assert bad not in SEC+MINI+QUIZ+SIM,bad
assert SEC.count('class="sim"')==3 and SEC.count('Bu simülasyon neyi gösteriyor?')==3 and SEC.count('class="hint"')==3 and SEC.count('↺ Sıfırla')==3
t3=SEC.split('id="t3"')[1].split('id="t4"')[0]; t5=SEC.split('id="t5"')[1].split('id="t6"')[0]
assert t3.count('class="sim"')>=1 and t5.count('class="sim"')>=2 and t3.count('<b>Bilgi:</b>')>=5
assert [m for m in re.findall(r'<h3>(3\.\d) ',t3)]==['3.1','3.2','3.3','3.4','3.5','3.6']
t1=SEC.split('id="t1"')[1].split('id="t2"')[0]
CRUMB='Kimya · Tema 1 Etkileşim · Hafta 11 · KİM.9.1.2, KİM.9.1.1'
for code in ['KİM.9.1.2','KİM.9.1.1']: assert code in CRUMB and code in t1 and 'Program çıktıları' in t1
t6=SEC.split('id="t6"')[1].split('id="t7"')[0]; assert t6.count('Temel ·')==2 and t6.count('Orta ·')==2 and t6.count('Fen lisesi ·')==2 and t6.count('class="why"')>=12
t4=SEC.split('id="t4"')[1].split('id="t5"')[0]; assert t4.count('<b>Durum:</b>')==3 and t4.count('<b>Kavramla bağ:</b>')==3 and t4.count('<b>Analiz:</b>')==3 and t4.count('<b>Sonuç:</b>')==3
t8=SEC.split('id="t8"')[1]; assert t8.count('<li>')==5 and 'AD-2' in t8 and 'Hafta 12' in t8 and '5–12' in t8 and 'KİM.9.2.1' in t8 and 'metalik bağ' in t8
assert t8.split('class="summary"')[1].split('</div>\n  </div>')[0].count('<div class="card">')==4
assert all(q['s'].startswith('<span class="tag">') for q in MINI_L)
assert 'Ünite' not in SEC+MINI+QUIZ
# gerçek kişiler yalnız program örnekleri; kişi/okul adı yok
for w in ['Paracelsus','Lisesi','Okulu']: assert w not in SEC+MINI+QUIZ,w
for blk in [SEC]+[q['s'] for q in QUIZ_L+MINI_L]+[o for q in mc+MINI_L for o in q['o']]+[q.get('e','')+q.get('ans','') for q in QUIZ_L+MINI_L]:
    assert not re.search(r'<(?![a-zA-Z/!])',blk), blk[:80]
# metindeki 3-4 basamaklı her sayı veri sözlüğünden ya da izinli listeden mi?
_nums={str(v) for v in IE1.values()}|{str(v) for v in RCOV.values()}|{str(v) for v in IR.values()}
_txt=_html.unescape(re.sub(r'<[^>]+>',' ',SEC+J(QUIZ_L)+J(MINI_L)))
_stray={n for n in re.findall(r'(?<![\d,.⁰-⁹₀-₉])(\d{3,5})(?![\d,])',_txt) if n not in _nums}
assert _stray<={'100','112','114','1999','2015'},_stray

OUT='kim-h11.html'
build({'TITLE':'Kimya 9 · Hafta 11 · Kimya Hayattır II: Kimyasal Madde Kaynaklı Problemleri Çözme ve Tema 1 Bütünleştirme','CRUMB':CRUMB,
       'SUBTITLE':'Evde, laboratuvarda, sanayide ve tarımda problem çözmenin beş adımı, uyumsuz maddeler, kimyanın katkısı ve atomdan güvenli kullanıma Tema 1 zinciri',
       'PALETTE':PALETTES['kim'],'FOOT':'Fen Lisesi 9 · Kimya · Tema 1 · Hafta 11','KEY':'ah9-kim-h11',
       'PACKAGE':'Kimya 9 · Tema 1 · Hafta 11 · Kimya Hayattır II: problem çözme ve Tema 1 bütünleştirme','PAKET':'kim-h11','HAFTA':'11',
       'SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'pkInit();dpInit();znInit();'},OUT)
html=open(OUT,encoding='utf-8').read()
assert '{{' not in html and len(html.encode('utf-8'))<=400*1024 and 'ah9-kim-h11' in html and "PAKET='kim-h11', HAFTA=11" in html
# kit_ek ile çapraz denetim: kontrol/tahmin/tekrar/hesap test sorularını tekrar etmiyor, program dışı terim yok
import os
_ek=os.path.join('kit_ek','kim-h11.json')
if os.path.exists(_ek):
    EK=json.load(open(_ek,encoding='utf-8'));_ekt=J(EK)
    assert '—' not in _ekt
    for w in ['LD50','dozu belirler','mg/kg']: assert w not in J(EK.get('kontrol',[]))+J(EK.get('tahmin',[]))+J(EK.get('tekrar',[])),w
    _stems={plain_(q['s'])[:60] for q in QUIZ_L}
    for q in EK.get('kontrol',[])+EK.get('tahmin',[]): assert plain_(q['s'])[:60] not in _stems
    assert [h['cevap'] for h in EK.get('hesap',[])]==[URUN_ML,HASAT]
    for k_ in EK.get('tekrar',[]):
        for q in mc: assert plain_(q['o'][0]) not in plain_(k_['arka']),(k_['on'],q['o'][0])
print('doğru seçenek en uzun:',_longest,'· bağlam:',sum(1 for q in QUIZ_L if q.get('tag')=='bağlam'),'· boyut:',len(html.encode('utf-8')))
