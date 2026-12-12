import json, math, re as _re
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
r5=lambda x:math.floor(x+0.5)                                              # JS Math.round ile aynı (yarımdan yukarı)

# ---- Sayısal kontroller (metinde geçen her hesap burada yeniden yapılır) ----
# Köprü: Fizik H2 birimler, Mat H1 üslü/köklü
assert 10**4==10000 and 100*10**4==10**6                                   # 1 ha = 10⁴ m²; 1 km² = 100 ha = 10⁶ m²
assert 2**10==1024 and round(0.1**0.25,3)==0.562 and math.isclose(16**0.25,2)
# Günlük 1: Kartepe orman yolu
assert 2000*10==20000 and 20000/10**4==2 and math.isclose(2/400*100,0.5)  # yol 2 km × 10 m = 2 ha = %0,5
assert 2000*(2*100)==400000 and 400000/10**4==40 and math.isclose(40/400*100,10)   # kenar şeridi 40 ha = %10
# Günlük 4: ikiye katlanan istilacı bitki
assert 2**2==4 and 2**8==256 and 2**8//2**2==64 and 2**6==64
# Çözümlü orta 1: kenar etkisi
assert (1000-200)**2==640000 and 640000/1e4==64                           # iç alan 64 ha
assert (1000-20)/2==490 and 2*1000*490/1e4==98 and math.isclose(100-98,2) # yol sonrası alan 98 ha (%2 kayıp)
assert (1000-200)*(490-200)==232000 and math.isclose(2*232000/1e4,46.4)    # iç alan 2 × 23,2 = 46,4 ha
assert math.isclose(64-46.4,17.6) and math.isclose((64-46.4)/64*100,27.5)  # iç alan kaybı %27,5
# Çözümlü orta 2: biyolojik birikim (örnek değerler, her basamakta 10 kat)
_bb=[0.01*10**k for k in range(4)]
assert [round(x,2) for x in _bb]==[0.01,0.1,1.0,10.0] and [x>0.5 for x in _bb]==[False,False,True,True] and round(10/0.01)==1000
# Çözümlü fen 1: tür-alan ilişkisi S = c·A^z, z = 0,25
assert r5(100*0.1**0.25)==56 and r5(100-100*0.1**0.25)==44
assert math.isclose(0.5**(1/0.25),1/16) and math.isclose((1-1/16)*100,93.75)
# Çözümlü fen 2: üçe katlanan istilacı, yılda 50 m² temizleme
def erken(k,C,T,yil=30):
    A=k**(T-1)                                                             # T. yılın başındaki alan (1. yıl 1 m²)
    for _ in range(yil):
        A=k*A-C
        if A<=0: return True
    return False
assert [3**(t-1) for t in range(1,6)]==[1,3,9,27,81]
assert erken(3,50,3) and not erken(3,50,4) and 3*9-50<0 and 3*27-50==31 and 3*31-50==43 and 3*43-50==79
assert 3*25-50==25                                                         # eşik: A < 25
# Test fen 1: 120 tür, alan 81'de 1'e → 40 tür
assert math.isclose(81**0.25,3) and r5(120/81**0.25)==40 and r5(120/81)==1 and 120*0.25==30 and 120-30==90
# Test fen 2: sıcak nokta ölçütleri
_hs={'K':(2600,80),'L':(4000,35),'M':(1200,90),'N':(1500,70)}
assert [k for k,(e,l) in _hs.items() if e>=1500 and l>=70]==['K','N']
# Test fen 3: ikiye katlanan istilacı, yılda 30 m² temizleme
assert [2**(t-1) for t in range(1,7)]==[1,2,4,8,16,32]
assert erken(2,30,5) and not erken(2,30,6) and 2*16-30==2 and 2*32-30==34 and 2*34-30==38

# Habitat parçalanması simülasyonu (JS ile aynı model): metindeki sayıları doğrula
HB_ROADS=[[],[10],[6,13],[4,9,15]]
def hb_grid(L,R):
    rows=20-2*(L//10)
    return [[r<rows and c not in HB_ROADS[R] for c in range(20)] for r in range(20)]
def hb_in(H,d,r,c):
    return all(0<=x<20 and 0<=y<20 and H[x][y] for x in range(r-d,r+d+1) for y in range(c-d,c+d+1))
def hb_model(L,R,d,cor):
    H=hb_grid(L,R);cid=[[-1]*20 for _ in range(20)];n=0
    for r in range(20):
        for c in range(20):
            if H[r][c] and cid[r][c]<0:
                st=[(r,c)];cid[r][c]=n
                while st:
                    a,b=st.pop()
                    for x,y in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                        if 0<=x<20 and 0<=y<20 and H[x][y] and cid[x][y]<0: cid[x][y]=n;st.append((x,y))
                n+=1
    ints=[0]*n;A=0
    for r in range(20):
        for c in range(20):
            if H[r][c]:
                A+=1
                if hb_in(H,d,r,c): ints[cid[r][c]]+=1
    F=hb_grid(0,0);fi=sum(1 for r in range(20) for c in range(20) if hb_in(F,d,r,c))
    Ie=sum(ints) if cor else max(ints+[0])
    return dict(A=A/4,n=n,tot=sum(ints)/4,big=max(ints+[0])/4,SG=60*(A/400)**0.25,SI=40*(Ie/fi)**0.25)
_m=hb_model(0,0,1,False); assert _m['A']==100 and _m['tot']==81 and r5(_m['SG'])==60 and r5(_m['SI'])==40
_m=hb_model(0,1,1,False); assert _m['A']==95 and _m['n']==2 and _m['big']==36 and _m['tot']==67.5 and r5(_m['SG'])==59 and r5(_m['SI'])==33
_m=hb_model(0,1,1,True);  assert r5(_m['SI'])==38
_m=hb_model(90,0,1,False); assert _m['A']==10 and _m['tot']==0 and r5(_m['SG'])==34 and r5(_m['SI'])==0
_m=hb_model(90,0,0,False); assert r5(_m['SI'])==22
# İstilacı tür yayılımı simülasyonu (JS ile aynı model)
def inv(r,T,enemy,C=30,K=1000,yil=20):
    A=1.0;tot=0;gone=None;out=[A]
    for t in range(1,yil+1):
        A=A+r*A*(1-A/K)-(0.4*A if enemy else 0)
        if t>=T:
            rm=min(A,C);A-=rm;tot+=rm
            if A<=1e-9 and gone is None: gone=t;A=0
        out.append(A)
    return out,tot,gone
assert all(inv(0.8,T,False)[2] for T in range(1,8)) and not inv(0.8,8,False)[2]   # %80: 7. yıla kadar söner, 8. yılda sönmez
assert r5(inv(0.8,3,False)[1])==6 and r5(inv(0.8,7,False)[1])==106 and inv(0.8,7,False)[2]==10
assert r5(inv(0.8,99,False)[0][7])==59 and r5(inv(0.8,99,False)[0][20])==1000
assert r5(inv(0.8,99,True)[0][20])==355 and inv(0.8,14,True)[2] and not inv(0.8,15,True)[2]
assert [max(T for T in range(1,16) if inv(r,T,False)[2]) for r in (0.5,1.0)]==[11,5]
# Koruma kararı (bütçe) oyunu: azalan getirili model
BTW=[[.35,.2,.2,.15,.1],[.3,.4,.15,0,.15],[.2,.1,.2,.4,.1]]
def bt(b): return [100*sum(w[j]*math.sqrt(b[j]/100) for j in range(5))/math.sqrt(sum(x*x for x in w)) for w in BTW]
_eq=bt([20]*5)
for k in range(5):
    _b=[0]*5;_b[k]=100
    assert all(e>s for e,s in zip(_eq,bt(_b)))                             # eşit dağılım, her "hepsi tek seçeneğe" dağılımını üç göstergede de geçer
assert [r5(x) for x in _eq]==[92,82,88] and [r5(x) for x in bt([0,0,0,100,0])]==[31,0,78] and [r5(x) for x in bt([100,0,0,0,0])]==[72,55,39]

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Bir tür yok olursa ne olur?</h1>
  <p class="lead">1980'lerin sonunda Karadeniz'de hamsi avı birkaç yıl içinde çöktü. Bunun tek nedeni ağlar değildi: gemilerin balast suyuyla Atlas Okyanusu'ndan taşınmış, avuç içi büyüklüğünde, saydam bir <b>taraklı medüza</b> Karadeniz'i doldurmuş, hamsinin besinini ve yumurtalarını yiyordu. 2021 baharında Marmara Denizi ve İzmit Körfezi müsilajla kaplandı. Kartepe'nin ormanları yağmur suyunu tutar, Sapanca Gölü çevresindeki şehirlere su verir; ama yollar, yapılaşma ve kirlilik bu ortamları her yıl biraz daha daraltır. Geçen hafta biyoçeşitliliği tanımladık ve ölçtük. Bu hafta soruyoruz: biyoçeşitlilik bize ne kazandırır, neden azalıyor ve nasıl korunur?</p>
  <div class="card">
    <p><b>Plan:</b> Önce biyoçeşitliliğin değerini, doğanın bize sunduğu <b>ekosistem hizmetleri</b> (sağlayıcı, düzenleyici, kültürel, destekleyici) üzerinden görüyoruz. Ardından Türkiye'nin neden üç <b>biyoçeşitlilik sıcak noktasının</b> kesiştiği bir ülke olduğunu ve Marmara ile Kocaeli'nin yaşam alanlarını (İzmit Körfezi, Sapanca Gölü, Kartepe ormanları) inceliyoruz. Üçüncü adımda biyoçeşitliliği azaltan beş tehdidi tanıyoruz: habitat kaybı ve parçalanma, aşırı kullanım, kirlilik, istilacı türler ve iklim değişikliği. Son olarak <b>yerinde</b> ve <b>yer dışı</b> koruma yaklaşımlarını karşılaştırıyoruz. Fen lisesi derinliği olarak: tür-alan ilişkisi, kenar etkisi hesabı, sıcak nokta ölçütleri ve istilacı türlerde erken müdahalenin üslü mantığı.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Bir ormanın yalnız %2'sini kaplayan bir yol, ormanın iç kesimlerinde yaşayan türlerin yaşam alanını neden dörtte birden fazla küçültebilir? İkinci soru: dünyada milyonlarca tohum soğuk depolarda saklanıyorsa milli parklara neden hâlâ ihtiyaç var? Cevaplar 3. ve 6. sekmede.</div>
  <div class="box warn"><div class="t">Doğada sorumlu gözlem</div>Gözlem yaparken bitki koparılmaz, hayvan yuvasından alınmaz, yaban hayvanı beslenmez; korunan alanlarda patikaların dışına çıkılmaz. Evdeki akvaryum balıkları, kaplumbağalar ya da bitkiler hiçbir zaman göle, dereye ya da doğaya bırakılmaz: istilacı türlerin önemli bir giriş yolu budur. Doğada tanımadığın bir canlıyı (ör. kıyıya vurmuş zehirli bir balık) eline alma.</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Tema 2 · Organizasyon → biyoçeşitliliğin önemi ve korunması)</div>Biyoçeşitliliğin insan ve ekosistemler için önemini ekosistem hizmeti türleriyle (sağlayıcı, düzenleyici, kültürel, destekleyici) örnekleyerek açıklamak · Türkiye'nin biyoçeşitlilik bakımından zengin olmasının nedenlerini ve biyoçeşitlilik sıcak noktası kavramını açıklamak · Marmara ve Kocaeli'deki deniz, göl ve orman yaşam alanlarını tanımak · biyoçeşitliliği tehdit eden etkenleri (habitat kaybı ve parçalanma, aşırı kullanım, kirlilik, istilacı türler, iklim değişikliği) örneklerle açıklamak · istilacı türlerin yayılma mekanizmasını yorumlamak · yerinde ve yer dışı koruma yaklaşımlarını örnekleriyle karşılaştırmak ve birbirini nasıl tamamladığını tartışmak · (fen lisesi) tür-alan ilişkisini (S = c·A<sup>z</sup>), kenar etkisini, sıcak nokta ölçütlerini ve erken müdahalenin önemini nicel olarak yorumlamak.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: biyoçeşitliliğin üç düzeyi</b><p>Genetik (aynı türün bireyleri arası farklar), tür (zenginlik + eşitlik) ve ekosistem çeşitliliği. Endemik tür doğal olarak yalnız belirli bir bölgede yaşar; endemik ≠ nadir. Bu hafta soru değişiyor: bu çeşitlilik neden değerli ve neden azalıyor? Eşitliği düşük bir alanda az bireyli türler küçük bir bozulmayla kolayca kaybolur.</p></div>
    <div class="card"><b>2 hafta önce: Kocaeli'nin hayvanları</b><p>Körfez'de hamsi, istavrit, midye, ay denizanası, yunus; Sapanca'da sazan, sülük, su kuşları; Kartepe'de kara kaplumbağası, ağaçkakan, yaban domuzu. Ay denizanası bir sölenterdir: sokucu hücreleri (knidosit) vardır. Bu hafta göreceğimiz taraklı medüza ise ayrı bir şubededir ve sokucu hücresi yoktur.</p></div>
    <div class="card"><b>4 hafta önce: fitoplankton ve müsilaj</b><p>Diatomlar gibi alg protistleri denizin üreticileridir. Evsel ve sanayi atıklarıyla gelen fazla azot ve fosfor (ötrofikasyon) sıcak ve durgun suyla birleşince fitoplankton aşırı çoğalır; 2021'deki müsilaj böyle oluştu. Bu hafta aynı zinciri bir biyoçeşitlilik tehdidi olarak, kirlilik başlığı altında ele alacağız.</p></div>
    <div class="card"><b>Dersler arası köprü</b><p>Fizik H2 birimler: 1 hektar (ha) = 100 m × 100 m = 10⁴ m²; 1 km² = 100 ha. Matematik H1 üslü ve köklü gösterimler: her yıl ikiye katlanan bir istilacı bitki 10 yılda 2¹⁰ = 1024 katına çıkar. Tür-alan ilişkisindeki A<sup>0,25</sup> ifadesi bir dördüncü köktür: 0,1<sup>0,25</sup> = ⁴√0,1 ≈ 0,562; 16<sup>0,25</sup> = 2.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Biyoçeşitlilik neden önemlidir? Ekosistem hizmetleri</h3>
  <p>İnsanlar besinini, suyunu, ilacının bir bölümünü ve soluduğu havanın temizliğini canlılardan ve onların oluşturduğu ekosistemlerden alır. Ekosistemlerin insanlara sağladığı bu yararlara <b>ekosistem hizmetleri</b> denir. Uluslararası değerlendirmelerde (ör. 2005'te yayımlanan Binyıl Ekosistem Değerlendirmesi) dört grupta toplanır:</p>
  <table>
    <tr><th>Hizmet</th><th>Anlamı</th><th>Örnekler (Kocaeli ve çevresi)</th></tr>
    <tr><td><b>Sağlayıcı</b></td><td>Ekosistemden doğrudan elde edilen ürünler</td><td>Karadeniz ve Marmara'dan balık (hamsi, istavrit); Sapanca Gölü'nden içme ve kullanma suyu; ormandan kereste, kestane; ilaç hammaddeleri ve genetik kaynaklar</td></tr>
    <tr><td><b>Düzenleyici</b></td><td>Ekosistem süreçlerinin çevreyi düzenlemesi</td><td>Kartepe ormanlarının yağmur suyunu tutup yavaş salması, toprağı tutarak sel, heyelan ve erozyonu azaltması; ağaçların karbon tutması; midyelerin suyu süzmesi; sulak alanların taşkın suyunu depolaması</td></tr>
    <tr><td><b>Kültürel</b></td><td>Ekosistemlerin sağladığı manevi ve eğitsel yararlar</td><td>Kartepe'de doğa yürüyüşü ve kayak, Sapanca kıyısında dinlenme, kuş gözlemi, doğa fotoğrafçılığı, okul gezileri</td></tr>
    <tr><td><b>Destekleyici</b></td><td>Öteki hizmetlerin üzerine kurulduğu temel süreçler</td><td>Fotosentezle birincil üretim (fitoplankton, bitkiler), ayrıştırıcıların toprak oluşturması ve madde döngüsü</td></tr>
  </table>
  <div class="grid2">
    <div class="card"><b>Doğrudan değer: besin ve ilaç</b><p>İnsanın tükettiği besinlerin neredeyse tamamı canlılardan gelir. Pek çok ilaç doğadaki bir maddenin incelenmesiyle geliştirildi: söğüt kabuğundaki salisilik bileşikler aspirinin geliştirilmesine yol açtı; ilk antibiyotik penisilin bir küf mantarından elde edildi (H5). Henüz incelenmemiş bir türün yok olması, belki hiç öğrenemeyeceğimiz bir ilacın kaybıdır.</p></div>
    <div class="card"><b>Tarımın sigortası: genetik çeşitlilik</b><p>Güneydoğu Anadolu, buğday, mercimek ve nohut gibi bitkilerin ilk kültüre alındığı Bereketli Hilal'in bir parçasıdır; bu bitkilerin yabani akrabaları hâlâ Anadolu'da yaşar. Yabani akrabalar ve yerel çeşitler hastalığa, kuraklığa ya da tuzluluğa dayanıklılık genleri taşıyabilir. Geçen haftanın Gros Michel muzu, genetik çeşitliliği düşük bir ürünün tek bir hastalıkla nasıl çökebileceğini göstermişti.</p></div>
    <div class="card"><b>Dayanıklı ekosistemler</b><p>Aynı işi yapan birden çok türün bulunduğu ekosistemlerde, bir tür azaldığında işi bir başkası üstlenebilir; bu yüzden çeşitliliği yüksek ekosistemler kuraklık, hastalık ya da kirlilik gibi bozulmalara karşı genellikle daha dayanıklıdır ve daha hızlı toparlanır. Tek türden oluşan bir ağaç plantasyonunda bir zararlı bütün ağaçlara yayılabilir.</p></div>
    <div class="card"><b>Etik ve kültürel değer</b><p>Her türün milyonlarca yıllık bir evrim tarihinin ürünü olduğu, yaşama hakkının insana yararından bağımsız olduğu da savunulur. Doğa manzaraları, yerel türler ve geleneksel tarım çeşitleri kültürel mirasın da bir parçasıdır.</p></div>
  </div>
  <div class="box warn"><div class="t">Tuzak: "Ekosistem hizmeti = doğadan aldığımız ürünler"</div>Ürünler yalnız sağlayıcı hizmetlerdir. Ormanın seli önlemesi, midyenin suyu süzmesi, ayrıştırıcıların toprağı oluşturması gibi "görünmeyen" hizmetler çoğunlukla fark edilmez; ama bunları yapay yollarla (baraj, arıtma tesisi, gübre) sağlamak çok pahalıdır ya da imkânsızdır.</div>

  <h3>3.2 Türkiye neden zengin? Biyoçeşitlilik sıcak noktaları</h3>
  <p>Türkiye'de yaklaşık 12 000 bitki taksonu bulunur ve bunların yaklaşık üçte biri endemiktir (H7). Bu zenginliğin başlıca nedenleri:</p>
  <ul>
    <li><b>Üç bitki coğrafyası bölgesinin kesişmesi:</b> Avrupa-Sibirya (Karadeniz ve Kocaeli'nin nemli ormanları), Akdeniz ve İran-Turan (İç ve Doğu Anadolu'nun bozkırları).</li>
    <li><b>Engebeli yüzey ve iklim çeşitliliği:</b> Kısa mesafede deniz kıyısından yüksek dağlara, nemli ormandan kurak bozkıra geçilir; dağlar ve vadiler popülasyonları birbirinden yalıtır ve endemizmi artırır.</li>
    <li><b>Buzul dönemlerinde sığınak:</b> Buzul dönemlerinde Avrupa'nın büyük bölümü buzla ve soğuk bozkırla kaplıyken Anadolu pek çok tür için daha ılıman bir sığınak oldu.</li>
    <li><b>Kıtalar arasında köprü:</b> Avrupa, Asya ve Afrika'nın türleri burada buluşur; Türkiye, leylekler ve yırtıcı kuşlar gibi göçmen kuşların önemli göç yolları üzerindedir; İstanbul Boğazı bu yolların en bilinen geçiş noktalarındandır.</li>
  </ul>
  <p><b>Biyoçeşitlilik sıcak noktası</b> (İngilizce <em>hotspot</em>), endemik türler bakımından çok zengin olduğu hâlde özgün yaşam alanlarının büyük bölümünü kaybetmiş, bu yüzden korumada öncelik verilmesi gereken bölgedir. Yani "sıcak" kelimesi sıcaklığı değil, hem zenginliği hem de tehdidi anlatır. Dünyada belirlenen sıcak noktalardan üçü Türkiye'de kesişir: <b>Akdeniz Havzası</b>, <b>Kafkasya</b> (Doğu Karadeniz ve Kuzeydoğu Anadolu) ve <b>İran-Anadolu</b> (İç ve Doğu Anadolu).</p>
  <div class="box def"><div class="t">Fen lisesi derinliği: sıcak nokta ölçütleri</div>Bir bölgenin sıcak nokta sayılması için iki ölçüt <b>birlikte</b> aranır: (1) en az 1500 endemik damarlı bitki türü barındırması (zenginlik ve özgünlük), (2) özgün bitki örtüsünün en az %70'ini kaybetmiş olması (tehdit). Çok zengin ama bozulmamış bir bölge ya da çok bozulmuş ama endemik türü az bir bölge sıcak nokta sayılmaz. Sıcak noktalar karaların küçük bir bölümünü kaplar ama endemik bitki türlerinin büyük bir bölümünü barındırır; sınırlı koruma bütçesinin buraya yönlendirilmesi bu yüzden etkilidir.</div>

  <h3>3.3 Marmara ve Kocaeli'nin yaşam alanları</h3>
  <p>Kocaeli küçük bir alanda deniz, göl, dere, orman ve çayırı bir araya getirir (H7'deki ekosistem çeşitliliği). Aynı alan Türkiye'nin en yoğun sanayi ve ulaşım bölgelerinden biridir; bu yüzden koruma ile kalkınma arasındaki dengeyi incelemek için iyi bir örnektir.</p>
  <table>
    <tr><th>Yaşam alanı</th><th>Özellikleri ve canlıları</th><th>Başlıca baskılar</th></tr>
    <tr><td><b>İzmit Körfezi ve Marmara Denizi</b></td><td>Yarı kapalı bir körfez. Marmara iki katmanlıdır: üstte Karadeniz'den gelen daha az tuzlu su, altta Akdeniz'den gelen daha tuzlu su; alt katmanda oksijen azdır. Hamsi, istavrit, midye, ay denizanası, martı, karabatak, yunus.</td><td>Sanayi ve evsel atık sular, liman ve gemi trafiği, ötrofikasyon ve müsilaj, istilacı türler, aşırı avlanma</td></tr>
    <tr><td><b>Sapanca Gölü</b></td><td>Kocaeli-Sakarya sınırında, Kuzey Anadolu Fay Hattı üzerinde oluşmuş bir tatlı su gölü; çevresindeki yerleşimlerin önemli bir içme ve kullanma suyu kaynağı. Sazan gibi balıklar, kurbağalar, su kuşları.</td><td>Kıyı yapılaşması, yol ve yerleşimlerden gelen kirleticiler, tarım ilaçları ve gübre, kuraklık yıllarında su çekiminin artması</td></tr>
    <tr><td><b>Kartepe ve Samanlı Dağları ormanları</b></td><td>Kuzey Anadolu'nun nemli yaprak döken ormanlarının bir parçası: doğu kayını, gürgen, meşe, kestane. Ağaçkakan, yaban domuzu, kızıl tilki, kara kaplumbağası, sayısız böcek ve mantar.</td><td>Yol ve yapılaşmayla parçalanma, orman yangınları, kestane dal kanseri gibi dışarıdan gelmiş hastalıklar, iklim değişikliği</td></tr>
    <tr><td><b>Dereler, kıyılar ve kuzey ormanları</b></td><td>Karadeniz kıyısındaki kumsallar ve kıyı ormanları, Körfez'e ve Sapanca'ya dökülen dereler.</td><td>Kum ve çakıl alımı, dere yataklarının daraltılması, atıklar</td></tr>
  </table>
  <p>İzmit Körfezi 1970'ler ile 1990'lar arasında sanayi ve evsel atık suların arıtılmadan verilmesi yüzünden ağır biçimde kirlendi; 1999 depreminde İzmit'teki rafineride çıkan yangın ve denize karışan petrol de Körfez'i etkiledi. Sonraki yıllarda atık su arıtma tesislerinin kurulması ve denetimlerin artmasıyla su kalitesinde iyileşme bildirildi; yunusların Körfez'de daha sık görülmesi bu iyileşmenin işaretlerinden biri sayılır. Ancak dip çamurunda birikmiş kirleticiler, 2021'deki müsilaj ve süren baskılar Körfez'in hâlâ hassas olduğunu gösterir.</p>
  <p style="font-size:14px;color:var(--ink2)">Not: Bu bölümdeki Kocaeli bilgileri genel niteliktedir. Güncel su kalitesi ölçümleri ve korunan alanların listesi resmî izleme raporlarından ve Doğa Koruma ve Milli Parklar kayıtlarından öğrenilebilir.</p>

  <h3>3.4 Biyoçeşitliliği tehdit eden etkenler</h3>
  <p>Uluslararası değerlendirmeler biyoçeşitlilik kaybının doğrudan nedenlerini beş başlıkta toplar. Çoğu zaman birkaçı aynı anda etkilidir.</p>
  <div class="grid2">
    <div class="card"><b>1. Habitat kaybı ve parçalanma</b><p>Ormanların, sulak alanların ve çayırların tarla, yerleşim, sanayi ve yola dönüşmesi. Karalarda en büyük tehdittir. Kalan yaşam alanı da yollarla küçük <b>parçalara</b> bölünür: küçük parçalar büyük gövdeli ya da geniş alan isteyen türleri barındıramaz, parçalar arasında geçemeyen popülasyonlar küçülür ve genetik çeşitliliklerini yitirir; yollarda hayvanlar ezilir.</p></div>
    <div class="card"><b>2. Aşırı kullanım</b><p>Bir türün kendini yenileyebileceğinden hızlı avlanması ya da toplanması. Balıkların üreme dönemlerinde av yasakları ve en küçük av boyları bu yüzden belirlenir: üreyemeden avlanan küçük balıklar (ör. lüferin küçük boyları) popülasyonun geleceğini götürür. Doğadan aşırı soğan, çiçek ve şifalı bitki toplanması da bu başlığa girer.</p></div>
    <div class="card"><b>3. Kirlilik</b><p>Fazla azot ve fosfor <b>ötrofikasyona</b> yol açar: alg patlaması → ölen algleri ayrıştıran bakterilerin oksijeni tüketmesi → dipte oksijensizlik → balık ve dip canlılarının ölümü. Ağır metaller (ör. cıva) gibi vücuttan kolay atılmayan kirleticiler besin zincirinin üst basamaklarında birikir (<b>biyolojik birikim</b>). Plastikler deniz canlılarını dolar ya da yutulur.</p></div>
    <div class="card"><b>4. İstilacı türler</b><p>İnsan eliyle doğal yayılış alanının dışına taşınan, yeni ortamında hızla çoğalıp yerli türlere ve ekosisteme zarar veren türler (3.5'te ayrıntı).</p></div>
    <div class="card"><b>5. İklim değişikliği</b><p>Sıcaklık ve yağış düzeni değiştikçe türlerin yaşayabildiği alanlar kuzeye ya da daha yükseğe kayar. Dağlarda yukarı kayan türlerin alanı küçülür; zirveye ulaşan türün gidecek yeri kalmaz. Isınan deniz suyu, Akdeniz kökenli türlerin Marmara'ya yayılmasını kolaylaştırır ve ötrofikasyonla birleşince müsilaj riskini artırır.</p></div>
  </div>
  <div class="box def"><div class="t">Kenar etkisi</div>Bir ormanın kenarında ışık, rüzgâr, sıcaklık ve nem iç kesimden farklıdır; gürültü, yırtıcılar ve istilacı bitkiler de kenardan içeri sızar. Bu farkın içeri doğru uzandığı şeride <b>kenar</b> denir; etkiye ve türe göre birkaç on metreden birkaç yüz metreye kadar uzanabilir. Gölgeli, nemli ve sakin ortam isteyen <b>orman içi türleri</b> yalnız kenar şeridinin içinde kalan <b>iç habitatta</b> yaşayabilir. Ormanı ortadan bölen dar bir yol, çok az alan kaplasa da iki yeni kenar oluşturur ve iç habitatı büyük ölçüde küçültür.</div>
  <div class="sim">
    <h3>Tehdit senaryosu: habitat kaybı ve parçalanma</h3>
    <div class="hint">Harita 100 hektarlık bir ormanı gösterir; her kare 50 m × 50 m'dir (0,25 ha). Koyu yeşil kareler iç habitat, açık yeşil kareler kenar şerididir. "Habitat kaybı" kaydırıcısı ormanı alttan yerleşim ve tarlaya (bej) çevirir; "Yol sayısı" ormanı dikey yollarla (gri) böler; "Kenar etkisi" kenar şeridinin derinliğini değiştirir. "Ekolojik köprü" kutusu yolların üstüne yaban hayvanlarının geçebileceği köprüler ekler. Modelde ormanda 100 tür vardır: 60 genel tür (kenarda da yaşayabilir) ve 40 orman içi türü (yalnız iç habitatta yaşar, parçalar arasında köprü olmadan geçemez). Tür sayıları uzun vadede beklenen değerlerdir; model basitleştirilmiştir.</div>
    <div class="ctrl" id="hbBtns"></div>
    <div class="ctrl">
      <label>Habitat kaybı <input type="range" id="hbL" min="0" max="90" step="10" value="0"><output id="hbLo">0</output> %</label>
      <label>Yol sayısı <input type="range" id="hbR" min="0" max="3" step="1" value="1"><output id="hbRo">1</output></label>
      <label>Kenar etkisi <input type="range" id="hbE" min="0" max="2" step="1" value="1"><output id="hbEo">50</output> m</label>
    </div>
    <div class="ctrl"><label><input type="checkbox" id="hbC"> Ekolojik köprü (koridor)</label><label><input type="checkbox" id="hbF"> Fen lisesi: tür-alan formülü</label></div>
    <div class="svgwrap"><svg id="hbSvg" viewBox="0 0 420 470" role="img" aria-label="Orman haritası ve tür sayıları" style="max-width:560px;margin:auto"></svg></div>
    <div class="readout" id="hbOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Alan kaybı ile tür kaybının aynı şey olmadığını. Ortadan geçen tek bir yol ormanın yalnız %5'ini alır ve genel türlerde neredeyse kayıp olmaz (60 → 59); ama orman iki parçaya bölünür, iç habitat 81 ha'dan 67,5 ha'ya iner ve en büyük parçada yalnız 36 ha iç habitat kalır: orman içi türleri 40'tan yaklaşık 33'e düşer. Ekolojik köprü parçaları bağlayınca bu sayı 38'e çıkar. Habitat kaybı %90'a çıktığında genel türlerin yaklaşık %44'ü kaybolur (60 → 34) ve 50 m'lik kenar etkisiyle iç habitat tamamen yok olur: orman içi türlerin hiçbiri kalmaz. Kenar etkisini 0 yaparsan aynı alanda 22 orman içi türü kalır; kenar etkisi, parçalanmanın asıl bedelidir.</div>
  <div class="box def"><div class="t">Fen lisesi derinliği: tür-alan ilişkisi</div>Ekologlar, büyük alanların daha çok tür barındırdığını ve ilişkinin yaklaşık <b>S = c·A<sup>z</sup></b> biçiminde olduğunu gözlemlemiştir (S: tür sayısı, A: alan, c ve z: sabitler; z çoğu kara habitatı için yaklaşık 0,15-0,35). z = 0,25 alınırsa alan 10'da 1'e indiğinde kalan tür oranı 0,1<sup>0,25</sup> = ⁴√0,1 ≈ 0,56'dır: türlerin yaklaşık %44'ü kaybolur. Türlerin yarısını kaybetmek için alanın 16'da 1'e inmesi gerekir, çünkü (1/16)<sup>0,25</sup> = 1/2. İlişki doğrusal değildir: alanın ilk kaybı az tür götürüyor gibi görünür, ama kalan alan küçüldükçe her kayıp daha pahalıya patlar. Türler alan küçüldükten hemen sonra değil, yıllar içinde kaybolur; bu gecikmeli kayba "yok olma borcu" denir.</div>

  <h3>3.5 İstilacı türler</h3>
  <p>Bir türün insan eliyle (gemi balast suyu, kanallar, ticaret, akvaryum ve bahçe bitkilerinin doğaya bırakılması) yeni bir bölgeye taşınması tek başına sorun değildir: domates, patates ve mısır da Amerika kökenlidir ama doğada yayılıp yerli türleri baskılamaz. Bir yabancı tür <b>istilacı</b> olduğunda şu özellikler bir aradadır: yeni ortamında onu yiyen ya da hastalandıran <b>doğal düşmanları yoktur</b>, hızlı çoğalır ve geniş bir besin yelpazesini kullanır; yerli türlerle besin ve alan için yarışır, onları avlar ya da onlara hastalık taşır.</p>
  <table>
    <tr><th>Tür</th><th>Nereden, nasıl?</th><th>Etkisi</th></tr>
    <tr><td><b>Taraklı medüza</b> (<em>Mnemiopsis leidyi</em>)</td><td>Atlas Okyanusu'nun batı kıyıları; 1980'lerde gemilerin balast suyuyla Karadeniz'e, sonra Marmara'ya ve Hazar Denizi'ne</td><td>Zooplanktonu, balık yumurtalarını ve larvalarını yiyerek hamsiyle yarıştı ve onun yavrularını tüketti; 1980'lerin sonunda aşırı avlanma ve ötrofikasyonla birlikte hamsi avının çöküşüne katkı yaptı. Sölenter değildir, sokucu hücresi yoktur.</td></tr>
    <tr><td><b>Rapana</b> (<em>Rapana venosa</em>)</td><td>Doğu Asya kıyıları; 1940'larda gemilerle Karadeniz'e</td><td>Midye ve öteki çift kabuklularla beslenen bir deniz salyangozu (yumuşakça); yerli kabuklu popülasyonlarını azalttı. Bugün avlanıp ihraç ediliyor.</td></tr>
    <tr><td><b>Aslan balığı</b> ve <b>balon balığı</b> (<em>Lagocephalus sceleratus</em>)</td><td>Kızıldeniz; Süveyş Kanalı yoluyla Akdeniz'e</td><td>Akdeniz kıyılarımızda hızla yayıldılar. Aslan balığı yerli küçük balıkları avlar; balon balığı ağlara ve balıklara zarar verir ve zehirlidir, yenmez.</td></tr>
    <tr><td><b>Gümüşi havuz balığı</b> (<em>Carassius gibelio</em>)</td><td>Balık aşılamaları sırasında yanlışlıkla taşınma</td><td>Türkiye iç sularının birçoğuna yayıldı; yerli balıklarla besin ve üreme alanı için yarışır.</td></tr>
    <tr><td><b>Kestane dal kanseri</b> (<em>Cryphonectria parasitica</em>, bir mantar)</td><td>Doğu Asya kökenli; fidan ve odun ticaretiyle</td><td>20. yüzyılın başında Kuzey Amerika'nın kestane ormanlarını neredeyse yok etti; Türkiye'nin kestane ormanlarında da görülür.</td></tr>
  </table>
  <p>Karadeniz'deki öykünün devamı istilacı türlerin dinamiğini gösterir: 1990'ların sonunda yine balast suyuyla gelen başka bir taraklı medüza türü (<em>Beroe ovata</em>), yalnız taraklı medüzalarla beslenir. Onun gelişinden sonra <em>Mnemiopsis</em> azaldı ve hamsi popülasyonu kısmen toparlandı. Ancak bilerek başka bir yabancı tür salarak istilacıyla mücadele etmek (biyolojik mücadele) ancak çok dikkatli araştırmalardan sonra yapılabilir; salınan tür de istilacı olabilir.</p>
  <div class="box warn"><div class="t">Tuzak: "Dışarıdan gelen her tür istilacıdır" ve "istilacı tür zehirli ya da yırtıcıdır"</div>Yabancı türlerin çoğu yeni ortamında tutunamaz ya da zarar vermeden yaşar; istilacılık türün kendisinden değil, yeni ortamda doğal düşmanının olmaması ve hızlı çoğalmasından gelir. Taraklı medüza ne zehirlidir ne de yetişkin balık avlar: zarar, besin ağının tabanını (zooplankton) ve balık yavrularını tüketmesinden doğar.</div>

  <h3>3.6 Koruma yaklaşımları: yerinde ve yer dışı</h3>
  <div class="grid2">
    <div class="card"><b>Yerinde (in situ) koruma</b><p>Türün kendi doğal yaşam alanında, ekosistemiyle birlikte korunması: milli parklar (Marmara'da Kuşcenneti, Uludağ, İğneada Longoz Ormanları gibi), tabiat parkları, tabiat koruma alanları, yaban hayatı geliştirme sahaları, sulak alan ve deniz koruma alanları, av dönemi yasakları ve en küçük av boyları, ekolojik köprü ve koridorlar, bozulmuş alanların yeniden ağaçlandırılması ve onarılması. Deniz kaplumbağası <em>Caretta caretta</em>'nın yumurtladığı kumsallarda (ör. Dalyan İztuzu) gece ışığının ve araç girişinin sınırlanması da yerinde korumadır.</p></div>
    <div class="card"><b>Yer dışı (ex situ) koruma</b><p>Türün ya da genetik malzemesinin doğal yaşam alanının dışında korunması: tohum gen bankaları (Ankara'daki Türkiye Tohum Gen Bankası; Norveç'teki Svalbard Küresel Tohum Deposu), botanik bahçeleri, hayvanat bahçeleri ve üretme istasyonları, sperm, yumurta ve doku örneklerinin dondurularak saklanması. Birecik'te kelaynaklar bir üretme istasyonunda korunup çoğaltılır; doğada tükenmiş türler ancak yer dışında yaşatılabilir ve sonra doğaya yeniden kazandırılabilir.</p></div>
  </div>
  <table>
    <tr><th></th><th>Yerinde koruma</th><th>Yer dışı koruma</th></tr>
    <tr><td>Neyi korur?</td><td>Türü, popülasyonu, türler arası ilişkileri ve ekosistem hizmetlerini birlikte</td><td>Türün bireylerini ya da genetik malzemesini</td></tr>
    <tr><td>Evrim ve uyum</td><td>Popülasyon doğal seçilimle değişen koşullara uyum sağlamayı sürdürür</td><td>Yapay koşullarda uyum sürmez; küçük popülasyonlarda genetik çeşitlilik azalabilir</td></tr>
    <tr><td>Ne zaman öne çıkar?</td><td>Her zaman temel yaklaşımdır</td><td>Popülasyon çok küçüldüğünde, yaşam alanı yok olduğunda ya da felaketlere karşı yedek olarak</td></tr>
    <tr><td>Sınırlılık</td><td>Yaşam alanı hızla yok oluyorsa tek başına yetmeyebilir</td><td>Ekosistem hizmetlerini sağlayamaz; doğaya geri salınan bireyler yaban koşullarına zor uyum sağlayabilir</td></tr>
  </table>
  <p>İki yaklaşım birbirinin rakibi değil, tamamlayıcısıdır: kelaynak örneğinde üretme istasyonunda çoğaltılan kuşlar, ancak doğada beslenebilecekleri ve üreyebilecekleri bir alan korunursa geleceğe taşınabilir. Uluslararası düzeyde Türkiye'nin de taraf olduğu <b>Biyolojik Çeşitlilik Sözleşmesi</b> (1992), sulak alanları koruyan <b>Ramsar Sözleşmesi</b> ve nesli tehlikedeki türlerin ticaretini düzenleyen <b>CITES</b> gibi anlaşmalar vardır. Türlerin tehlike durumu Uluslararası Doğa Koruma Birliği'nin (IUCN) <b>Kırmızı Liste</b>'sinde izlenir: düşük endişe, tehdide yakın, hassas, tehlikede, kritik, doğada tükenmiş, tükenmiş.</p>
  <div class="box life"><div class="t">Bireysel olarak ne yapılabilir?</div>Akvaryum canlılarını ve bahçe bitkilerini doğaya bırakmamak; avlanma ve toplama kurallarına uymak, küçük boy balık satın almamak; atığı azaltmak, plastiği doğaya bırakmamak; korunan alanlarda patikada kalmak; telefonla yapılan doğa gözlemlerini vatandaş bilimi projelerine bildirmek (4. sekme).</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · Kartepe'de bisiklet: orman yolu ne kadar yer kaplar?</h3>
    <p><b>Durum:</b> Kartepe'de bisiklet süren biri, 400 hektarlık bir orman parçasının ortasından geçen yeni açılmış 2 km uzunluğunda, 10 m genişliğinde bir yol görüyor. Yol kenarında ezilmiş bir kara kaplumbağası dikkatini çekiyor. "Yol ormanın çok küçük bir kısmını kaplıyor, ne zararı olabilir ki?" diye düşünüyor (sayılar örnek amaçlıdır).</p>
    <p><b>Kavramla bağ:</b> Habitat parçalanması ve kenar etkisi: yol, kapladığı alandan çok daha geniş bir şeritte orman koşullarını değiştirir.</p>
    <p><b>Hesap:</b> Yolun alanı 2000 m × 10 m = 20 000 m² = 2 ha (1 ha = 10⁴ m²); ormanın 2 / 400 = %0,5'i. Kenar etkisinin yolun iki yanında 100'er metre içeri uzandığı kabul edilirse etkilenen şerit 2000 m × 200 m = 400 000 m² = 40 ha, yani ormanın %10'u: yolun kendi alanının 20 katı. Ayrıca yol ormanı iki parçaya ayırır; kara kaplumbağası, kirpi ve yaban domuzu gibi yolu geçmek zorunda kalan hayvanlar ezilme tehlikesiyle karşılaşır.</p>
    <p><b>Sonuç:</b> Bir yolun etkisi yalnız asfaltın alanıyla ölçülmez. Yol güzergâhları mümkünse ormanın kenarından geçirilir; zorunlu durumlarda hayvanların geçebileceği alt geçitler ve ekolojik köprüler yapılır, hız sınırları ve uyarı levhalarıyla ezilmeler azaltılır.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Mutfakta hamsi: bir medüza bir balığı nasıl etkiledi?</h3>
    <p><b>Durum:</b> Kışın mutfakta hamsi pişiriliyor. Evdeki büyükler, 1980'lerin sonunda hamsinin birden çok azaldığı, fiyatının yükseldiği yılları anlatıyor; o yıllarda denizin "jöle gibi medüzalarla dolduğunu" hatırlıyorlar.</p>
    <p><b>Kavramla bağ:</b> İstilacı tür mekanizması: doğal düşmanı olmayan, hızlı çoğalan bir türün besin ağına girmesi.</p>
    <p><b>Analiz:</b> Taraklı medüza (<em>Mnemiopsis leidyi</em>) gemilerin balast suyuyla Karadeniz'e taşındı. Yeni ortamında onu yiyen bir canlı yoktu; besin bol, ortam elverişliydi. Hamsinin de besini olan zooplanktonu ve hamsinin yumurta ve larvalarını yiyerek iki yönden etki etti: hamsi hem aç kaldı hem yavrularını yitirdi. Aynı yıllarda aşırı avlanma ve ötrofikasyon da sürüyordu; çöküş bu etkenlerin birleşmesiyle oldu. 1990'ların sonunda gelen ve yalnız taraklı medüzalarla beslenen <em>Beroe ovata</em>, <em>Mnemiopsis</em>'i azalttı ve hamsi kısmen toparlandı. Taraklı medüza bir sölenter değildir: sokucu hücresi yoktur, insanı yakmaz (H6).</p>
    <p><b>Sonuç:</b> Bir istilacı türün zararı, besin ağında hangi halkayı tükettiğine bağlıdır. Gemilerin balast suyunu açık denizde değiştirmesi ya da arıtması bu yüzden uluslararası kurallara bağlanmıştır. Sofradaki hamsi bir sağlayıcı ekosistem hizmetidir ve sağlıklı bir besin ağına bağlıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Körfez'de sanayi, deprem ve iyileşme</h3>
    <p><b>Durum:</b> İzmit sahilinde yürüyüş yapan biri Körfez'de yüzen yunusları telefonuyla çekiyor. Yanındaki yaşlı bir balıkçı, 1990'larda Körfez'in kokudan yanından geçilmez hâlde olduğunu, 1999 depreminde rafineride çıkan yangını ve denize yayılan petrolü anlatıyor.</p>
    <p><b>Kavramla bağ:</b> Kirlilik ve ötrofikasyon; ekosistemin kirlilik kaynağı kesilince toparlanabilmesi.</p>
    <p><b>Analiz:</b> Arıtılmadan verilen evsel ve sanayi atık suları Körfez'e hem zehirli maddeler hem fazla azot ve fosfor taşıyordu. Fazla besin alg patlamasına, ölen alglerin ayrıştırılması dipte oksijenin tükenmesine yol açar; oksijensiz dipte balıklar ve dip canlıları yaşayamaz. Vücuttan atılamayan ağır metaller besin zincirinde yukarı doğru birikir: en çok, zincirin tepesindeki yunus ve karabatak gibi canlılar etkilenir. Atık su arıtma tesisleri kurulup denetimler artınca kirletici girişi azaldı ve su kalitesinde iyileşme bildirildi; yunusların daha sık görülmesi bu iyileşmenin işaretlerinden biridir. Ancak dip çamurunda yıllarca birikmiş kirleticiler ve 2021 müsilajı, iyileşmenin kalıcı olmadığını gösterir.</p>
    <p><b>Sonuç:</b> Kirlilikle mücadelede en etkili yol, kirleticiyi kaynağında durdurmaktır: ileri arıtma (azot ve fosfor giderimi), sanayi atıklarının denetimi ve depreme dayanıklı tesisler. Ekosistemler kaynak kesilince toparlanabilir ama bu yıllar sürer.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Telefonla vatandaş bilimi: erken fark edilen istilacı</h3>
    <p><b>Durum:</b> Sapanca kıyısında yürüyen bir öğrenci daha önce görmediği bir su bitkisinin küçük bir öbeğini telefonuyla fotoğraflayıp bir doğa gözlem uygulamasına konumuyla birlikte yüklüyor. Uzmanlar bitkinin istilacı bir tür olabileceğini belirtip yetkililere bildiriyor (senaryo ve sayılar örnek amaçlıdır).</p>
    <p><b>Kavramla bağ:</b> İstilacı türlerin üslü (katlanarak) yayılması ve erken tespit.</p>
    <p><b>Hesap:</b> Bitkinin kapladığı alan her yıl ikiye katlansın ve 0. yılda 1 m² olsun. 2. yılda 2² = 4 m², 8. yılda 2⁸ = 256 m² olur. 2. yılda fark edilip temizlenirse 4 m², 8. yılda fark edilirse 256 m² temizlemek gerekir: 256 / 4 = 64 = 2⁶ kat daha fazla iş (Matematik H1). Üstelik büyük bir öbek tohum ve parçalarla yeni yerlere de sıçramış olabilir.</p>
    <p><b>Sonuç:</b> İstilacı türlerle mücadelede en ucuz ve en başarılı yol erken tespit ve hızlı müdahaledir. Telefonla yapılan binlerce gözlem, uzmanların tek başına göremeyeceği değişiklikleri yakalayabilir. Tanımadığın bitkiyi kendin söküp başka yere taşıma; gözlemini bildir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>İstilacı tür yayılımı</h3>
    <div class="hint">1000 hektarlık bir göle, limanın yakınından (sol kenar) 1 hektarlık bir istilacı tür öbeği giriyor. Turuncu kareler istila edilen alanı gösterir; alttaki grafik yıllara göre istila edilen alanı çizer. "Üreme hızı" türün boş alanda yıllık artışıdır. "Temizleme ekibi" kutusu işaretliyse ekip seçilen yıldan itibaren her yıl 30 ha temizler. "Doğal düşmanı var" kutusu, türü yiyen bir canlının ortamda bulunduğu durumu gösterir. "Yıl +1" ile yıl yıl ilerle ya da "Oynat" ile 20 yılı izle. Model basitleştirilmiştir; sayılar temsilidir.</div>
    <div class="ctrl">
      <label>Üreme hızı <input type="range" id="isR" min="50" max="100" step="10" value="80"><output id="isRo">80</output> %/yıl</label>
      <label><input type="checkbox" id="isTeam" checked> Temizleme ekibi</label>
      <label>başlama yılı <input type="range" id="isT" min="1" max="15" step="1" value="8"><output id="isTo">8</output></label>
      <label><input type="checkbox" id="isEn"> Doğal düşmanı var</label>
    </div>
    <div class="ctrl"><button id="isStep">Yıl +1</button><button id="isPlay" class="alt">▶ Oynat</button><button id="isBack" class="alt">Baştan</button></div>
    <div class="svgwrap"><svg id="isSvg" viewBox="0 0 420 420" role="img" aria-label="Göl haritası ve istila grafiği" style="max-width:560px;margin:auto"></svg></div>
    <div class="readout" id="isOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>İstilacı bir türün başta "zararsız" görünecek kadar yavaş, sonra katlanarak yayıldığını: %80 üreme hızıyla 7. yılda yalnız yaklaşık 59 ha olan istila, ekip yoksa 20. yılda gölün tamamını kaplar. Aynı ekip (yılda 30 ha) 7. yıla kadar işe başlarsa istilayı tamamen söndürür; 3. yılda başlarsa toplam yalnız yaklaşık 6 ha, 7. yılda başlarsa yaklaşık 106 ha temizler. 8. yılda başlarsa ekip hiç yetişemez: alan her yıl ekibin temizlediğinden fazla büyür. Doğal düşman bulunan ortamda yayılma yavaşlar ve sınırlanır (ekipsiz 20. yılda gölün yaklaşık %36'sı); bu yüzden istilacı türler doğal düşmanlarının bulunmadığı yeni ortamlarda patlar. Üreme hızı arttıkça müdahale için kalan süre kısalır: %50'de 11. yıl, %100'de 5. yıl son fırsattır.</div>
  <div class="sim">
    <h3>Koruma kararı: bütçeyi dağıt</h3>
    <div class="hint">İl çevre kurulunda olduğunu düşün: 100 birimlik koruma bütçesini beş seçenek arasında 10'ar birimlik adımlarla dağıt. Toplam 100'ü geçemez; bir kaydırıcı sınıra gelince durur. Üç gösterge (0-100) kararının etkisini gösterir. Modelde her seçeneğe eklenen her yeni bütçe birimi bir öncekinden daha az katkı yapar (azalan getiri). Hazır düğmeleri dene, sonra kendi dağılımını kur. Puanlar karşılaştırma içindir; gerçek kararlar bilimsel izleme verilerine dayanır.</div>
    <div class="ctrl" id="btBtns"></div>
    <div id="btSl"></div>
    <div class="svgwrap"><svg id="btSvg" viewBox="0 0 420 130" role="img" aria-label="Koruma göstergeleri" style="max-width:560px;margin:auto"></svg></div>
    <div class="readout" id="btOut" style="display:block;font-size:15px"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Tek bir yaklaşımın bütün tehditleri karşılayamadığını. Bütün bütçe tohum bankasına verilirse genetik yedek güçlü olur (geleceğe güvence 78) ama ekosistem hizmetleri hiç korunmaz (0) ve türlerin korunması 31'de kalır: tohum bankası ormanın suyu tutmasını ya da gölün içme suyu vermesini sağlayamaz. Bütün bütçe orman koruma alanına verilirse türlerin korunması 72'ye çıkar ama kirlilik ve istilacı türler karşılıksız kalır. Eşit dağılım üç göstergede de bu uç seçimlerin hepsinden yüksektir (92, 82, 88): yerinde koruma temel, yer dışı koruma yedek, önleme ve eğitim ise ikisinin tamamlayıcısıdır.</div>
  <div class="sim">
    <h3>Sınıflandırma kartları</h3>
    <div class="hint">İki tur var: "Koruma yaklaşımı" turunda her önlemin yerinde mi yer dışı mı olduğuna, "Ekosistem hizmeti" turunda her örneğin hangi hizmet türüne girdiğine karar ver. Her kartta geri bildirim, kararı belirleyen ölçütü gösterir.</div>
    <div class="ctrl" id="kcMode"></div>
    <div id="kcBox"></div>
    <div class="ctrl"><button id="kcReset" class="alt">Yeniden başla</button></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Yerinde ile yer dışı korumayı ayıran ölçütün yöntemin adı değil, korumanın <b>nerede</b> yapıldığı olduğunu: tür kendi doğal yaşam alanında mı (milli park, av yasağı, ekolojik köprü), yoksa onun dışında mı (tohum bankası, botanik bahçesi, üretme istasyonu, dondurulmuş doku) korunuyor? Ekosistem hizmetlerinde ise ürün (sağlayıcı), süreç (düzenleyici), deneyim (kültürel) ve temel (destekleyici) ayrımını.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Habitat simülasyonunda (3. sekme) kenar etkisi 50 m iken yol sayısını 0'dan 3'e çıkar. Orman alanı ve orman içi tür sayısı yüzde kaç değişiyor? Sonra köprüleri aç. &nbsp; 2) İstilacı tür simülasyonunda üreme hızı %80 iken ekibi 7. ve 8. yılda başlat. Neden bir yıllık fark sonucu tamamen değiştiriyor? Doğal düşman kutusunu açınca 8. yıl yeterli oluyor mu? &nbsp; 3) Bütçe oyununda bütün bütçeyi önce tohum bankasına, sonra orman koruma alanına ver. Hangi göstergeler sıfıra yaklaşıyor ve neden? &nbsp; 4) Sınıflandırma kartlarında "doğada tükenmiş bir türün hayvanat bahçesinde yaşatılması" kartı için yerinde koruma neden mümkün değildir?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Aşağıdaki durumları ekosistem hizmeti türüne göre sınıflandır. (1) Sapanca Gölü'nden çevredeki şehirlere içme suyu sağlanması. (2) Kartepe yamaçlarında ağaç köklerinin toprağı tutarak sağanakta sel ve heyelan riskini azaltması. (3) Bir okul gezisinde Körfez kıyısında kuş gözlemi yapılması. (4) Orman tabanında mantar ve bakterilerin dökülen yaprakları ayrıştırarak toprağa besin kazandırması.</h3>
    <ol class="steps"><li>(1) <b>Sağlayıcı</b> hizmet: ekosistemden doğrudan elde edilen bir ürün (su).<div class="why">Soru: "Doğadan alınıp kullanılan bir şey var mı?" Varsa sağlayıcıdır: balık, su, odun, ilaç hammaddesi.</div></li><li>(2) <b>Düzenleyici</b> hizmet: bir ekosistem süreci çevre koşullarını (su akışı, toprak) düzenliyor.<div class="why">Bu hizmet ancak orman yok olunca fark edilir: kesilen yamaçta sağanaktan sonra sel ve heyelan olur.</div></li><li>(3) <b>Kültürel</b> hizmet: eğitsel ve manevi bir yarar; doğadan bir şey alınmıyor.</li><li>(4) <b>Destekleyici</b> hizmet: toprak oluşumu ve madde döngüsü öteki hizmetlerin temelidir.<div class="why">Destekleyici hizmetler doğrudan kullanılmaz; ama ormanın büyümesi (sağlayıcı) ve toprağı tutması (düzenleyici) bunlara bağlıdır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Dört koruma önlemi veriliyor: (A) bir ormanın milli park ilan edilmesi, (B) nadir bir bitkinin tohumlarının tohum gen bankasında saklanması, (C) kelaynakların bir üretme istasyonunda korunup çoğaltılması, (D) balıkların üreme döneminde av yasağı uygulanması. (a) Hangileri yerinde, hangileri yer dışı korumadır? (b) Neden yer dışı koruma tek başına yeterli değildir?</h3>
    <ol class="steps"><li>(a) <b>Yerinde:</b> A ve D (tür kendi doğal yaşam alanında korunuyor). <b>Yer dışı:</b> B ve C (tür ya da tohumu doğal ortamının dışında tutuluyor).<div class="why">Ölçüt yöntem değil yerdir. Av yasağı bir "yasak" olsa da balık kendi denizinde korunur: yerinde.</div></li><li>(b) Tohum bankası ve üretme istasyonu bireyleri ya da genleri saklar, ama ekosistemi ve onun hizmetlerini (su, toprak, tozlaşma, besin ağı) koruyamaz. Saklanan türün geri döneceği bir yaşam alanı da kalmalıdır; yapay ortamda popülasyon değişen koşullara uyum sağlayamaz.<div class="why">Bu yüzden iki yaklaşım birlikte kullanılır: yer dışı koruma, yerinde korumanın yedeğidir.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Kenarları 1 km olan kare biçimli bir orman parçası var. Kenar etkisinin kenarlardan 100 m içeri uzandığı kabul ediliyor (değerler örnek amaçlıdır). (a) Ormanın alanını ve iç habitat alanını hektar olarak bul. (b) Ormanın tam ortasından, bir kenara paralel 20 m genişliğinde bir yol geçirilirse ormanın alanı ve iç habitatı ne olur? (c) Orman içi bir türün yaşamak için en az 30 ha kesintisiz iç habitata ihtiyacı varsa yol bu türü nasıl etkiler?</h3>
    <ol class="steps"><li>(a) Alan: 1000 m × 1000 m = 10⁶ m² = <b>100 ha</b>. İç habitat: her kenardan 100 m çıkarılır: (1000 − 200)² = 640 000 m² = <b>64 ha</b>.<div class="why">1 ha = 10⁴ m² (Fizik H2). Kenar şeridi ormanın %36'sını kaplar.</div></li><li>(b) Yol iki parça bırakır: her biri 1000 m × 490 m; toplam alan 2 × 49 = <b>98 ha</b> (yalnız %2 kayıp). Her parçanın iç habitatı (1000 − 200) × (490 − 200) = 800 × 290 = 232 000 m² = 23,2 ha; toplam <b>46,4 ha</b>. İç habitat 64 − 46,4 = 17,6 ha azaldı: 17,6 / 64 = <b>%27,5</b>.<div class="why">Yol yalnız kendi alanını değil, iki yanında yeni oluşan 100'er metrelik kenar şeritlerini de iç habitattan alır. Merak sorusunun cevabı budur.</div></li><li>(c) Önce 64 ha kesintisiz iç habitat vardı; şimdi en büyük parça 23,2 ha. 30 ha isteyen tür hiçbir parçada yaşayamaz: ormanın %98'i dururken tür bu ormandan kaybolabilir.<div class="why">Ekolojik köprü parçaları bağlayarak hayvanların iki parçayı birlikte kullanmasını sağlayabilir; ama yolun gürültü ve ışık etkisini tamamen gideremez.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir kıyıda denize karışan, vücuttan kolay atılmayan bir ağır metal kirleticisi besin zincirinde izleniyor. Bu örnekte kirleticinin derişimi her basamakta yaklaşık 10 kat artıyor (değerler örnek amaçlıdır). Zincir: fitoplankton (0,01 mg/kg) → zooplankton → küçük balık → yunus. (a) Her basamaktaki derişimi bul. (b) Güvenli sınır 0,5 mg/kg kabul edilirse hangi canlılar sınırı aşar? (c) Enerji basamaklarda azalırken kirletici neden artar?</h3>
    <ol class="steps"><li>(a) Zooplankton 0,01 × 10 = 0,1; küçük balık 0,1 × 10 = 1; yunus 1 × 10 = <b>10 mg/kg</b>. Yunustaki derişim fitoplanktondakinin 1000 katıdır.</li><li>(b) Küçük balık (1 mg/kg) ve yunus (10 mg/kg) sınırı aşar; fitoplankton ve zooplankton aşmaz.<div class="why">Kirliliğin en çok zincirin tepesindeki canlılarda (yunus, karabatak, büyük yırtıcı balıklar ve onları yiyen insan) zarar vermesinin nedeni budur.</div></li><li>(c) Bir canlı ömrü boyunca çok sayıda av yer. Avdaki enerjinin büyük bölümü solunumla harcanır ve basamaktan basamağa yalnız küçük bir kısmı aktarılır; ama vücuttan atılamayan kirletici harcanmaz, yağ ve dokularda birikir. Bu olaya <b>biyolojik birikim</b> denir.<div class="why">Enerji piramidi tabandan tepeye daralır; kirletici derişimi ise tabandan tepeye artar. İki olgu çelişmez, ikisinin nedeni de aynıdır: bir avcı çok sayıda av yer.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Tür-alan ilişkisi S = c·A<sup>z</sup> ile verilir; z = 0,25 alınacak. 100 tür barındıran bir orman var. (a) Ormanın alanı 10'da 1'ine inerse uzun vadede yaklaşık kaç tür kalır? (b) Türlerin yarısının kaybolması için alan kaçta birine inmelidir? (c) Bu sonuçlar koruma kararları için ne anlatır?</h3>
    <ol class="steps"><li>(a) S₂ / S₁ = (A₂ / A₁)<sup>0,25</sup> = 0,1<sup>0,25</sup> = ⁴√0,1 ≈ 0,562. Kalan tür ≈ 100 × 0,562 ≈ <b>56</b>; yaklaşık %44 kayıp.<div class="why">c sabiti oranlamada sadeleşir; yalnız z gerekir. 0,1<sup>0,25</sup> bir dördüncü köktür (Matematik H1): 0,562⁴ ≈ 0,1.</div></li><li>(b) (A₂ / A₁)<sup>0,25</sup> = 1/2 ⇒ A₂ / A₁ = (1/2)⁴ = <b>1/16</b>: alanın yaklaşık %93,75'i yok olmalıdır.<div class="why">Sık yapılan hata doğrusal düşünmektir: "alanın yarısı gidince türlerin yarısı gider". Oysa alan yarıya inince kalan tür oranı 0,5<sup>0,25</sup> ≈ 0,84'tür.</div></li><li>(c) İlk alan kayıpları az tür götürür gibi görünür; bu yanıltıcıdır. Kalan alan küçüldükçe her yeni kayıp daha çok tür götürür. Türler de alan kaybından hemen sonra değil, yıllar içinde kaybolur (yok olma borcu).<div class="why">Bu yüzden büyük ve bağlantılı koruma alanları, aynı toplam alandaki küçük ve dağınık alanlardan genellikle daha çok türü korur.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir gölde istilacı bir su bitkisi fark ediliyor. Bitkinin kapladığı alan 1. yılın başında 1 m² ve her yıl 3 katına çıkıyor. Bir temizleme ekibi işe başladığı yıldan itibaren her yıl, alan büyüdükten sonra 50 m² temizleyebiliyor (değerler örnek amaçlıdır). (a) Ekip en geç hangi yıl başlarsa istila söndürülür? (b) Bir yıl geç kalınırsa ne olur?</h3>
    <ol class="steps"><li>Yıl başlarındaki alanlar (ekip yokken): 1, 3, 9, 27, 81 m² (1.-5. yıl). Ekip başladığı yıl alan A ise yıl sonunda 3A − 50 olur. Alanın azalması için 3A − 50 &lt; A, yani <b>A &lt; 25 m²</b> gerekir.<div class="why">Büyüme alanla orantılıdır, temizleme sabittir. Küçük alanda temizleme büyümeyi yener; eşikten sonra büyüme temizlemeyi yener.</div></li><li>(a) 3. yılın başında A = 9 &lt; 25: 3 × 9 − 50 &lt; 0, istila o yıl söner. En geç <b>3. yıl</b>.</li><li>(b) 4. yılın başında A = 27 &gt; 25: 3 × 27 − 50 = 31; sonra 3 × 31 − 50 = 43, 3 × 43 − 50 = 79… Alan her yıl büyür; aynı ekip artık istilayı yalnız yavaşlatabilir.<div class="why">Bir yıllık gecikme işi "bir yıl daha uzun" değil, "imkânsız" yapabilir. Erken tespitin (4. sekmedeki vatandaş bilimi) değeri buradan gelir.</div></li></ol></div>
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
    <div class="card"><b>Neden önemli? Ekosistem hizmetleri</b>Sağlayıcı (su, balık, odun, ilaç hammaddesi), düzenleyici (sel ve erozyon kontrolü, su arıtma, iklim düzenleme), kültürel (doğa yürüyüşü, eğitim, manzara), destekleyici (birincil üretim, toprak oluşumu, madde döngüsü). Genetik çeşitlilik tarımın sigortası; çeşitli ekosistemler bozulmalara daha dayanıklı.</div>
    <div class="card"><b>Türkiye ve Kocaeli</b>Üç bitki coğrafyası bölgesi, engebeli yüzey, buzul dönemi sığınağı, kıtalar arası köprü ve göç yolları. Üç sıcak nokta kesişir: Akdeniz Havzası, Kafkasya, İran-Anadolu. Sıcak nokta = endemik zenginlik (≥ 1500 endemik bitki) + büyük habitat kaybı (≥ %70). Kocaeli: İzmit Körfezi, Sapanca Gölü, Kartepe ormanları, dereler.</div>
    <div class="card"><b>Tehditler</b>Habitat kaybı ve parçalanma (kenar etkisi; S = c·A<sup>z</sup>), aşırı kullanım (av yasağı, en küçük av boyu), kirlilik (ötrofikasyon zinciri, biyolojik birikim), istilacı türler (doğal düşman yok + hızlı üreme; taraklı medüza, rapana, aslan ve balon balığı), iklim değişikliği (türler kuzeye ve yukarı kayar).</div>
    <div class="card"><b>Koruma</b>Yerinde: milli park, tabiat parkı, koruma alanları, av yasakları, ekolojik köprü, habitat onarımı; tür ekosistemiyle birlikte korunur, evrimi sürer. Yer dışı: tohum gen bankası, botanik bahçesi, hayvanat bahçesi ve üretme istasyonu, dondurulmuş doku; genetik yedek. İkisi birbirini tamamlar (kelaynak). İstilacılarda erken tespit ve hızlı müdahale.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Ekosistem hizmetini yalnız doğadan alınan ürün sanmak: ormanın seli önlemesi ya da midyenin suyu süzmesi de hizmettir (düzenleyici); toprak oluşumu destekleyici hizmettir.</li>
    <li>"Sıcak nokta"yı sıcak iklimli ya da en çok türün bulunduğu yer sanmak: ölçüt hem endemik zenginlik hem büyük habitat kaybıdır; ikisi birlikte aranır.</li>
    <li>Alan kaybı ile tür kaybını doğrusal sanmak: dar bir yol az alan kaplar ama kenar etkisiyle iç habitatı çok küçültür; tür-alan ilişkisi üslüdür (alan yarıya inince türlerin yarısı gitmez, 1/16'ya inince gider).</li>
    <li>Dışarıdan gelen her türü istilacı ya da istilacı türü mutlaka zehirli ve yırtıcı sanmak: istilacılığın nedeni yeni ortamda doğal düşmanın olmaması ve hızlı üremedir; taraklı medüza zarar verdiği hâlde sokucu hücresi bile olmayan bir canlıdır.</li>
    <li>Yerinde ile yer dışı korumayı yöntemin adına göre ayırmak ya da yer dışını tek başına yeterli sanmak: ölçüt korumanın nerede yapıldığıdır; tohum bankası ekosistem hizmetlerini koruyamaz, yerinde koruma temeldir.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div><b>Ara Değerlendirme 2 (H5-8):</b> Bu hafta "Yaşam" ünitesinin canlılar dünyası bölümünü tamamladık. AD-2; mantarlar ve bitkiler âlemi (H5), hayvanlar âlemi (H6), virüsler ve biyoçeşitlilik kavramı (H7) ile biyoçeşitliliğin önemi ve korunmasını (H8) kapsar. Çalışırken dört haftanın "Sık yapılan 5 hata" listelerini yan yana koy; sorular yeni bağlamlarda, birden çok haftayı birleştirerek gelecek (ör. bir istilacı türün hangi şubeden olduğu, ya da bir mantar hastalığının bir ormanın ekosistem hizmetlerini nasıl etkilediği).<br><b>Hafta 9 · Canlıların temel bileşenleri: inorganik moleküller:</b> Bu hafta Sapanca Gölü'nü bir içme suyu kaynağı, Körfez'i ise kirlenen bir deniz olarak gördük. Gelecek hafta ölçeği küçültüp canlıların kendisine bakacağız: bir hücrenin büyük bölümünü oluşturan su ve mineraller neden yaşam için vazgeçilmezdir?</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''

MINI_L=[
 {"s":"<span class='tag'>Geçen hafta</span> Sapanca kıyısında iki alanda aynı büyüklükte çerçevelerle bitki sayılıyor. İkisinde de 6 tür var; A alanında bireyler türlere yaklaşık eşit dağılmış, B alanında ise bireylerin %90'ı tek bir türe ait. Hangisi doğrudur?","o":["Tür zenginlikleri eşittir; eşitliği yüksek olan A alanının tür çeşitliliği daha yüksektir","Tür sayıları eşit olduğu için iki alanın tür çeşitliliği de birbirine eşittir","B alanında baskın tür çok kalabalık olduğu için B alanının çeşitliliği daha yüksektir","İki alan aynı türleri içeriyorsa aradaki fark genetik çeşitliliği gösterir"],"a":0,"e":"Tür çeşitliliği zenginlik (tür sayısı) ve eşitlikten (bireylerin dağılımı) oluşur (H7). Zenginlik eşit, eşitlik A'da yüksek: A daha çeşitlidir. Genetik çeşitlilik aynı türün bireyleri arasındaki farktır. Bu hafta: B'deki az bireyli beş tür küçük bir bozulmayla (ör. kıyı dolgusu) kolayca kaybolabilir."},
 {"s":"<span class='tag'>2 hafta önce</span> Karadeniz'e gemilerle taşınan rapana, midye gibi kabuklularla beslenen bir deniz salyangozudur. Rapana ile midye hangi şubededir?","o":["İkisi de yumuşakçalar şubesindedir: rapana karından bacaklı, midye çift kabuklu","Rapana derisi dikenliler, midye ise yumuşakçalar şubesindedir","İkisinin de sert bir kabuğu olduğu için ikisi de eklem bacaklılar şubesindedir","Rapana sölenterler, midye ise süngerler şubesinde yer alan bir hayvandır"],"a":0,"e":"Manto, kabuk ve kaslı ayak yumuşakçaların özellikleridir (H6): salyangozlar karından bacaklı, midye çift kabuklu sınıftadır. Eklem bacaklıların kitin dış iskeleti ve eklemli üyeleri vardır; kabuk tek başına şube belirtmez. Bu hafta: rapana Karadeniz'de istilacı bir türdür."},
 {"s":"<span class='tag'>4 hafta önce</span> 2021 baharında Marmara Denizi'nde ve İzmit Körfezi'nde görülen müsilajla (deniz salyası) ilgili hangisi doğrudur?","o":["Fazla azot ve fosforla beslenen fitoplanktonun aşırı çoğalıp salgıladığı maddelerden oluşur","Denize karışan petrolün güneşte koyulaşmasıyla oluşur, canlılarla bir ilgisi yoktur","Sıtma etkeni gibi parazit protistlerin balıkları enfekte etmesiyle oluşan bir hastalıktır","Arkelerin deniz suyunda metan gazı üretmesiyle oluşan köpüklü ve zararsız bir tabakadır"],"a":0,"e":"Müsilaj, fitoplanktonun (özellikle diatomlar) fazla besin tuzu, sıcak ve durgun suyla aşırı çoğalıp salgıladığı organik maddelerin oluşturduğu jölemsi kütledir (H4). Sorun alglerin kendisi değil ötrofikasyondur. Bu hafta: ötrofikasyon, biyoçeşitliliği tehdit eden kirlilik başlığındadır."}]

QUIZ_L=[
 {"s":"Kartepe'de doğa yürüyüşü yapılması, kuş gözlemi ve ormanın manzarasının verdiği dinginlik, ekosistem hizmetlerinin hangi türüne örnektir?","o":["Kültürel hizmet","Sağlayıcı hizmet","Düzenleyici hizmet","Destekleyici hizmet"],"a":0,"e":"Ekosistemden bir ürün alınmadan elde edilen eğitsel, manevi ve estetik yararlar kültürel hizmettir. Sağlayıcı hizmet ürünleri (su, balık, odun), düzenleyici hizmet çevreyi düzenleyen süreçleri (sel kontrolü, su arıtma), destekleyici hizmet temel süreçleri (birincil üretim, toprak oluşumu) kapsar."},
 {"s":"Aşağıdakilerden hangisi yer dışı (ex situ) koruma örneğidir?","o":["Nadir bir bitkinin tohumlarının tohum gen bankasında saklanması","Bir ormanın milli park ilan edilerek koruma altına alınması","Bir gölde balıkların üreme döneminde avlanmanın yasaklanması","Kaplumbağaların yumurtladığı kumsalda gece ışıklarının sınırlanması"],"a":0,"e":"Tohum gen bankası, türün genetik malzemesini doğal yaşam alanının dışında saklar: yer dışı koruma. Milli park, av yasağı ve yuva kumsalının korunması türü kendi doğal ortamında korur: yerinde koruma."},
 {"s":"İstilacı tür için hangi tanım doğrudur?","o":["İnsan etkisiyle doğal yayılış alanı dışına taşınıp yeni yerinde hızla çoğalan, yerli türlere zarar veren tür","Doğal olarak yalnız belirli bir bölgede yaşayan, dünyanın başka hiçbir yerinde doğal olarak bulunmayan her tür","Bir bölgeye insanlar tarafından dışarıdan getirilmiş olan, tarım bitkileri de dahil istisnasız her bir tür","Sayısı çok azaldığı için yok olma tehlikesi altında olan ve Kırmızı Liste'de yer alan her tür"],"a":0,"e":"İstilacı tür yabancı bir türdür ama her yabancı tür istilacı değildir: domates ve patates de dışarıdan gelmiştir ama doğada yayılıp yerli türleri baskılamaz. Yalnız belirli bir bölgede doğal olarak yaşayan tür endemiktir; sayısı azalmış tür tehlike altındaki türdür."},
 {"s":"Biyoçeşitlilik sıcak noktası (hotspot) kavramı aşağıdakilerden hangisini anlatır?","o":["Endemik türlerce çok zengin olduğu hâlde özgün yaşam alanlarının büyük bölümü yok olmuş, korunmasına öncelik verilmesi gereken bölge","Yıllık ortalama sıcaklığı en yüksek olan ve bu yüzden tür sayısının da en fazla olduğu tropikal bölge","İklim değişikliği nedeniyle sıcaklığın dünyada en hızlı arttığı ve türlerin oradan göç ettiği bölge","Hiç insan etkisi görmemiş, bozulmamış doğal yaşam alanlarının dünyada en geniş olduğu bölge"],"a":0,"e":"Sıcak nokta için iki ölçüt birlikte aranır: endemik tür zenginliği ve büyük habitat kaybı (tehdit). 'Sıcak' sözcüğü sıcaklığı anlatmaz. Bozulmamış bir bölge ne kadar zengin olursa olsun sıcak nokta sayılmaz. Türkiye'de Akdeniz Havzası, Kafkasya ve İran-Anadolu sıcak noktaları kesişir."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Taraklı medüza (<i>Mnemiopsis leidyi</i>) Atlas Okyanusu'nun batı kıyılarında doğal olarak yaşar; zooplanktonla, balık yumurtaları ve larvalarıyla beslenir. 1980'lerde gemilerin balast suyuyla Karadeniz'e taşındı ve birkaç yıl içinde çok çoğaldı; aynı dönemde Karadeniz'de hamsi avı çöktü.<br>Bu türün Karadeniz'de bu kadar çoğalmasının ve hamsiyi etkilemesinin en iyi açıklaması hangisidir?","o":["Yeni ortamında onu yiyen bir doğal düşmanı yoktu; hamsinin besinini ve yumurta ile larvalarını tüketti","Sokucu hücreleriyle (knidosit) ergin hamsileri avlayarak hamsi popülasyonunu doğrudan yok etti","Karadeniz'e özgü endemik bir tür olduğu için bu denizin koşullarına diğer türlerden daha iyi uyum sağlamıştı","Hamsiyle hiçbir besin ortaklığı yoktu; hamsi avındaki çöküş yalnız tesadüfi bir zaman çakışmasıydı"],"a":0,"e":"İstilacı türlerin patlamasının temel nedeni yeni ortamda doğal düşmanın olmamasıdır. Taraklı medüza, hamsinin de besini olan zooplanktonu ve hamsinin yavrularını yiyerek etki etti (aşırı avlanma ve ötrofikasyon da çöküşe katkı yaptı). Taraklılarda knidosit yoktur ve ergin balık avlamaz; tür Karadeniz'e dışarıdan gelmiştir, endemik değildir."},
 {"tag":"bağlam","s":"Kartepe'de geniş bir ormanın ortasından yeni bir yol geçiriliyor. Yol ormanın alanının yalnız yaklaşık %2'sini kaplıyor; ancak birkaç yıl sonra gölgeli ve nemli iç kesimlerde yaşayan bazı türlerin belirgin biçimde azaldığı gözleniyor. Bunun en iyi açıklaması hangisidir?","o":["Yol ormanı parçalara ayırdı; kenar etkisiyle iç habitat küçüldü ve popülasyonlar küçük parçalara bölündü","Yolun kapladığı %2'lik alan, iç kesimdeki bu türlerin ormanda yaşayabildiği tek yerdi","Bu türler azalmadı; yalnız yolun yakınına taşınarak gözlenmeleri daha kolay hâle geldi","Alan kaybı yalnız %2 olduğuna göre tür kaybı da en fazla %2 olabilir; gözlenen azalma bir ölçüm hatasından kaynaklanır"],"a":0,"e":"Yol iki yeni kenar oluşturur: ışık, rüzgâr, gürültü ve kuruma iç kesime doğru uzanır, iç habitat yolun alanından çok daha fazla küçülür; parçalar arasında geçemeyen popülasyonlar da küçülür. İç kesim türleri tanım gereği yol hattında değil ormanın içinde yaşar; alan kaybı ile tür kaybı doğrusal ilişkili değildir."},
 {"tag":"bağlam","s":"Bir göle arıtılmamış evsel atık su ve çevredeki tarlalardan gübre karışıyor. Aşağıdakilerden hangisi göldeki olayların doğru sırasını verir?","o":["Azot ve fosfor artar → algler aşırı çoğalır → ölen algleri ayrıştıran bakteriler oksijeni tüketir → dipte oksijen azalır, balıklar ölür","Azot ve fosfor artar → balıklar bu maddelerle doğrudan zehirlenip ölür → algler ölü balıklarla beslenip çoğalır → oksijen artar","Azot ve fosfor artar → algler fotosentezle çok fazla oksijen üretir → oksijen fazlalığından balıklar ölür → bakteriler azalır","Önce dipte oksijen azalır → bunun üzerine azot ve fosfor artar → algler çoğalır → balıklar ölür → oksijen yeniden artar"],"a":0,"e":"Ötrofikasyon zinciri: fazla besin tuzu → alg patlaması → algler ölünce ayrıştırıcı bakterilerin oksijen tüketmesi → dipte oksijensizlik → balık ve dip canlılarının ölümü. Algler beslenmek için ölü balığa ihtiyaç duymaz; sorun oksijen fazlalığı değil eksikliğidir; zincir besin girişiyle başlar."},
 {"s":"Aşağıdaki koruma önlemleri veriliyor:<br>I. Göç kuşlarının konakladığı bir sulak alanın koruma alanı ilan edilmesi<br>II. Nadir bir orkidenin botanik bahçesinde çoğaltılması<br>III. Ormanı bölen bir yolun üstüne yaban hayvanları için ekolojik köprü yapılması<br>IV. Nesli tehlikedeki bir balık türünün sperm örneklerinin dondurularak saklanması<br>Bunlardan hangileri yer dışı korumadır?","o":["II ve IV","I ve III","Yalnız II","I, II, III ve IV"],"a":0,"e":"Botanik bahçesi ve dondurulmuş sperm, türü ya da genetik malzemesini doğal yaşam alanının dışında korur: yer dışı (II, IV). Sulak alan koruması ve ekolojik köprü türü kendi yaşam alanında korur: yerinde (I, III). Ekolojik köprü bir yapı olsa da hayvanlar onu kendi ormanlarında kullanır."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bir dağda yükseldikçe hava serinler; dağın üst kesimlerindeki alan, alt kesimlerdeki alandan küçüktür.<br>Kartepe'nin serin üst kesimlerinde yaşayan bir böcek türünün yaşam alanının, iklim ısındıkça her on yılda biraz daha yukarı kaydığı gözleniyor. Bu tür için en olası sonuç hangisidir?","o":["Yaşam alanı yukarı kaydıkça küçülür; zirveye ulaşınca gidecek yer kalmaz ve yerel olarak yok olma riski artar","Tür yukarı çıktıkça daha geniş bir yaşam alanına ulaşır ve popülasyonu zamanla büyümeye başlar","Isınma yalnız havanın sıcaklığını değiştirir; türün dağdaki yaşam alanının yeri de büyüklüğü de hiç değişmeden aynı kalır","Böcek ısınmaya uyum için kısa sürede değişken vücut sıcaklıklıdan sabit vücut sıcaklıklıya dönüşür"],"a":0,"e":"Serin koşullara bağlı türler ısınmayla yukarı kayar; dağ yukarı doğru daraldığı için alanları küçülür, zirvede gidecek yer kalmaz. Yaşam alanının yeri değişir; bir böcek kısa sürede sabit vücut sıcaklıklı hâle gelemez (H6: bu, uzun evrimsel süreçlerin ve farklı bir vücut yapısının ürünüdür)."},
 {"tag":"bağlam","s":"<b>Bilgi:</b> Bir bölgedeki tür sayısı S ile alan A arasında yaklaşık S = c·A<sup>z</sup> ilişkisi vardır; bu soruda z = 0,25 alınacak.<br>Bir kıyı ormanında 120 tür (bitki, böcek ve kuş) sayılıyor. Yapılaşma nedeniyle ormanın alanı 81'de 1'ine inerse uzun vadede yaklaşık kaç tür kalması beklenir? (Değerler örnek amaçlıdır.)","o":["40","30","90","1 ya da 2"],"a":0,"e":"S₂ / S₁ = (1/81)<sup>0,25</sup> = 1 / ⁴√81 = 1/3; 120 / 3 = 40 tür. 1-2 tür doğrusal düşünmenin (120 / 81) sonucudur; 30 = 120 × 0,25 ve 90 = 120 − 30, z'yi bir oran gibi kullanmaktan gelir."},
 {"s":"<b>Bilgi:</b> Bir bölgenin biyoçeşitlilik sıcak noktası sayılması için iki ölçüt birlikte aranır: en az 1500 endemik damarlı bitki türü barındırması ve özgün bitki örtüsünün en az %70'ini kaybetmiş olması.<br>Dört bölge için veriler: K: 2600 endemik bitki, %80 kayıp · L: 4000 endemik bitki, %35 kayıp · M: 1200 endemik bitki, %90 kayıp · N: 1500 endemik bitki, %70 kayıp.<br>Hangi bölgeler sıcak noktadır?","o":["K ve N","Yalnız K","K, L ve N","K, M ve N"],"a":0,"e":"K (2600 ≥ 1500, %80 ≥ %70) ve N (1500 ≥ 1500, %70 ≥ %70; 'en az' sınır değeri kapsar) iki ölçütü de sağlar. L çok zengin ama yaşam alanının çoğu duruyor; M çok bozulmuş ama endemik türü 1500'ün altında. İki ölçütten biri yetmez."},
 {"s":"<b>Bilgi:</b> Bir derede istilacı bir bitkinin kapladığı alan yıl başlarında şöyledir: 1. yıl 1 m², 2. yıl 2 m², 3. yıl 4 m², 4. yıl 8 m², 5. yıl 16 m², 6. yıl 32 m². Bir temizleme ekibi işe başladığı yıldan itibaren her yıl, alan ikiye katlandıktan sonra 30 m² temizleyebiliyor.<br>Hangi yargı doğrudur?","o":["En geç 5. yılda başlanırsa istila söndürülür; 6. yılda başlanırsa alan her yıl büyümeyi sürdürür","Ekip her yıl 30 m² temizleyebildiği için 6. yılda başlansa da istila birkaç yıl içinde kesinlikle söndürülür","Alan her yıl ikiye katlandığından ekip hangi yıl başlarsa başlasın istila hiçbir zaman söndürülemez","Yalnız 1. yılda başlanırsa söndürülür; 2. yıldan sonra ekip büyüyen alana hiçbir zaman yetişemez"],"a":0,"e":"Başlangıç alanı A ise yıl sonunda 2A − 30 olur; alanın azalması için 2A − 30 < A, yani A < 30 gerekir. 5. yıl: 2 × 16 − 30 = 2, ertesi yıl 2 × 2 − 30 < 0: söner. 6. yıl: 2 × 32 − 30 = 34, sonra 38, 46…: büyür. Erken müdahale söndürür; tek yıllık gecikme işi imkânsız kılar."},
 {"open":True,"s":"İzmit Körfezi, Sapanca Gölü ya da Kartepe ormanlarından birini seç. (a) Bu ortamın sunduğu iki ekosistem hizmetini türleriyle birlikte yaz. (b) Bu ortamı etkileyen iki tehdidi ve biyoçeşitliliği nasıl azalttıklarını açıkla. (c) Her tehdit için bir koruma önlemi öner ve önlemin yerinde mi yer dışı mı olduğunu belirt.","ans":"Örnek (Sapanca Gölü): (a) Çevredeki yerleşimlere içme ve kullanma suyu sağlaması (sağlayıcı); kıyıda dinlenme, kuş gözlemi ve eğitim gezileri (kültürel); ayrıca kıyı bitkilerinin ve göldeki canlıların suyu temizlemeye katkısı (düzenleyici). (b) Kirlilik: evsel atık su ve tarlalardan gelen gübre ötrofikasyona yol açar; alg patlaması, ölen alglerin ayrıştırılmasıyla dipte oksijen azalması ve balık ölümleri. Habitat kaybı: kıyı yapılaşması ve yollar kıyı bitki örtüsünü ve kuşların beslenme-üreme alanlarını yok eder. (İstilacı türler, kuraklıkta su seviyesinin düşmesi de kabul.) (c) Atık su arıtma ve gübre kullanımının sınırlanması, kıyı şeridinin koruma alanı ilan edilmesi ve yapılaşmanın sınırlanması: yerinde. Göldeki nadir bir türden üretme ya da tohum/doku saklama: yer dışı (yedek). Körfez için: atık su ve sanayi denetimi, balast suyu kuralları, av yasakları; Kartepe için: koruma alanı, ekolojik köprü, yangın önlemleri; tohum bankası yer dışı örnek.","e":"İki doğru adlandırılmış ekosistem hizmeti + iki tehdidin biyoçeşitliliği azaltma mekanizması + her tehdide uygun, yerinde/yer dışı olarak doğru sınıflandırılmış bir önlem beklenir."},
 {"open":True,"s":"Bir arkadaşın \"Tohum bankaları ve hayvanat bahçeleri varken milli parklara ve koruma alanlarına gerek yok\" diyor. (a) Yerinde ve yer dışı korumanın birer üstün yanını ve birer sınırlılığını yaz. (b) Kelaynak ya da başka bir örnekle iki yaklaşımın birlikte nasıl kullanıldığını açıkla. (c) İfadeyi ekosistem hizmetleri açısından değerlendir.","ans":"(a) Yerinde koruma: türü ekosistemiyle ve türler arası ilişkileriyle birlikte korur, popülasyon doğal seçilimle uyum sağlamayı sürdürür; sınırlılığı, yaşam alanı hızla yok oluyorsa ya da popülasyon çok küçüldüyse tek başına yetmeyebilmesidir. Yer dışı koruma: çok küçülmüş popülasyonlara ve felaketlere karşı genetik yedek sağlar, doğada tükenmiş türleri yaşatabilir; sınırlılığı, ekosistemi ve hizmetlerini koruyamaması, yapay ortamda uyumun sürmemesi, küçük popülasyonlarda genetik çeşitliliğin azalabilmesi ve doğaya salınan bireylerin uyum sorunudur. (b) Kelaynak: Birecik'te üretme istasyonunda korunup çoğaltılır (yer dışı); ama kuşların beslenip üreyebileceği doğal alanlar korunmadan kalıcı bir yaban popülasyonu kurulamaz (yerinde). Benzer biçimde tohum bankasındaki tohumların ekileceği doğal alanlar gerekir. (c) İfade yanlıştır: tohum bankası ormanın suyu tutmasını, selin önlenmesini, gölün içme suyu vermesini, tozlaşmayı ya da besin ağını sağlayamaz; ekosistem hizmetleri yalnız yerinde korunan ekosistemlerden gelir. İki yaklaşım birbirini tamamlar; temel olan yerinde korumadır.","e":"Her yaklaşım için birer üstünlük ve sınırlılık + iki yaklaşımın birlikte kullanıldığı bir örnek + ekosistem hizmetlerinin yalnız yerinde korunabileceği gerekçesiyle ifadenin reddedilmesi beklenir."}]

# ---- Test yapısı kontrolleri ----
_mc=[q for q in QUIZ_L if not q.get('open')]
assert len(QUIZ_L)==14 and len(_mc)==12 and len(QUIZ_L)-len(_mc)==2
assert all(q['a']==0 for q in _mc) and all(len(q['o'])==4 and len(set(q['o']))==4 for q in _mc)
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
_plain=lambda h:_re.sub('<[^>]+>','',h)
_longest=[i for i,q in enumerate(_mc) if len(_plain(q['o'][0]))>=max(len(_plain(o)) for o in q['o'][1:])]
assert len(_longest)<=4, ('doğru seçenek en uzun', _longest)
assert len(MINI_L)==3 and all(m['a']==0 for m in MINI_L) and all(len(set(m['o']))==4 for m in MINI_L)
# H9 (inorganik moleküller, su) içeriği teste, hatırlatmaya ve konu anlatımına girmesin
_all=(SEC+J(QUIZ_L)+J(MINI_L)).lower()
for w in ['hidrojen bağ','öz ısı','kohezyon','adezyon','tampon','polarlık','polar molekül','asit-baz','mineral eksikliği']:
    assert w not in _all, w
assert not _re.search(r'\bph\b',_all)
# kişi ve okul adı yok
for w in ['ali han','lisesi öğrencisi']:
    assert w not in _all, w
MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* ortak */
function tx(svg,x,y,t,o){const a=Object.assign({x,y,'text-anchor':'middle','font-size':'11',fill:css('--ink2')},o||{});svg.appendChild(el('text',a,t));}
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
const dc=(v,d)=>v.toFixed(d).replace('.',',');
const ha=v=>v.toLocaleString('tr-TR',{maximumFractionDigits:2});
/* --- Habitat kaybı ve parçalanma --- */
const HB_ROADS=[[],[10],[6,13],[4,9,15]];
const HBP=[['Bozulmamış orman',0,0,1,false],['Ortadan bir yol',0,1,1,false],['Yol + ekolojik köprü',0,1,1,true],['Yerleşim %50 + iki yol',50,2,1,false]];
function hbGrid(L,R){const rows=20-2*(L/10),rc=HB_ROADS[R],H=[];for(let r=0;r<20;r++){const row=[];for(let c=0;c<20;c++)row.push(r<rows&&!rc.includes(c));H.push(row);}return H;}
function hbIn(H,d,r,c){for(let x=r-d;x<=r+d;x++)for(let y=c-d;y<=c+d;y++){if(x<0||y<0||x>19||y>19||!H[x][y])return false;}return true;}
function hbModel(L,R,d,cor){const H=hbGrid(L,R),id=H.map(r=>r.map(()=>-1));let n=0;
  for(let r=0;r<20;r++)for(let c=0;c<20;c++)if(H[r][c]&&id[r][c]<0){const st=[[r,c]];id[r][c]=n;
    while(st.length){const p=st.pop();[[1,0],[-1,0],[0,1],[0,-1]].forEach(q=>{const x=p[0]+q[0],y=p[1]+q[1];if(x>=0&&y>=0&&x<20&&y<20&&H[x][y]&&id[x][y]<0){id[x][y]=n;st.push([x,y]);}});}n++;}
  const ints=new Array(n).fill(0),inn=H.map(r=>r.map(()=>false));let A=0;
  for(let r=0;r<20;r++)for(let c=0;c<20;c++)if(H[r][c]){A++;if(hbIn(H,d,r,c)){ints[id[r][c]]++;inn[r][c]=true;}}
  const F=hbGrid(0,0);let fi=0;for(let r=0;r<20;r++)for(let c=0;c<20;c++)if(hbIn(F,d,r,c))fi++;
  const tot=ints.reduce((a,b)=>a+b,0),big=n?Math.max(...ints):0,Ie=cor?tot:big;
  return {H,inn,A,n,tot,big,fi,SG:60*Math.pow(A/400,0.25),SI:40*Math.pow(Ie/fi,0.25)};}
function hbBtns(){const b=$('#hbBtns');b.innerHTML=HBP.map((p,i)=>'<button class="alt" data-i="'+i+'">'+p[0]+'</button>').join('');
  b.querySelectorAll('button').forEach(x=>x.onclick=()=>{const p=HBP[+x.dataset.i];$('#hbL').value=p[1];$('#hbR').value=p[2];$('#hbE').value=p[3];$('#hbC').checked=p[4];drawHB();});}
function drawHB(){const L=+$('#hbL').value,R=+$('#hbR').value,d=+$('#hbE').value,cor=$('#hbC').checked;
  $('#hbLo').value=L;$('#hbRo').value=R;$('#hbEo').value=d*50;
  const m=hbModel(L,R,d,cor),svg=$('#hbSvg');svg.innerHTML='';const ink=css('--ink'),x0=30,y0=8,s=18;
  for(let r=0;r<20;r++)for(let c=0;c<20;c++){let f;if(m.H[r][c])f=m.inn[r][c]?'#1f6f3f':'#9ccc7a';else f=HB_ROADS[R].includes(c)&&r<20-2*(L/10)?'#5b5f66':'#e6d6ad';
    svg.appendChild(el('rect',{x:x0+c*s,y:y0+r*s,width:s,height:s,fill:f,stroke:'#ffffff','stroke-width':0.4}));}
  const rows=20-2*(L/10);
  if(cor&&R>0&&rows>0){const yr=[Math.floor(rows/3),Math.floor(2*rows/3)].filter((v,i,a)=>a.indexOf(v)===i);
    HB_ROADS[R].forEach(c=>yr.forEach(r=>{svg.appendChild(el('rect',{x:x0+c*s-3,y:y0+r*s,width:s+6,height:s,fill:'#3a9a5a',stroke:ink,'stroke-width':1.2,rx:3}));}));}
  if(rows<20)tx(svg,x0+180,y0+rows*s+(20-rows)*s/2+4,'yerleşim ve tarla',{fill:'#6b5a2e','font-size':'12'});
  const ly=384;[['#1f6f3f','iç habitat'],['#9ccc7a','kenar'],['#5b5f66','yol'],['#e6d6ad','yerleşim, tarla']].forEach((p,k)=>{svg.appendChild(el('rect',{x:30+k*92,y:ly-9,width:11,height:11,fill:p[0]}));tx(svg,45+k*92,ly,p[1],{'text-anchor':'start',fill:ink,'font-size':'11'});});
  if(cor&&R>0){svg.appendChild(el('rect',{x:30,y:ly+5,width:11,height:8,fill:'#3a9a5a',stroke:ink}));tx(svg,45,ly+13,'ekolojik köprü',{'text-anchor':'start',fill:ink,'font-size':'11'});}
  const g=Math.round(m.SG),i=Math.round(m.SI);
  [[60,g,'genel türler',css('--navy2'),412],[40,i,'orman içi türleri','#1f6f3f',446]].forEach(b=>{const w=300;svg.appendChild(el('rect',{x:110,y:b[4]-12,width:w,height:16,fill:'none',stroke:css('--line')}));
    svg.appendChild(el('rect',{x:110,y:b[4]-12,width:w*b[1]/b[0],height:16,fill:b[3]}));tx(svg,104,b[4]+1,b[2],{'text-anchor':'end',fill:ink,'font-size':'11'});tx(svg,b[1]/b[0]>0.8?106+w*b[1]/b[0]:114+w*b[1]/b[0],b[4]+1,b[1]+' / '+b[0],{'text-anchor':b[1]/b[0]>0.8?'end':'start',fill:b[1]/b[0]>0.8?'#ffffff':ink,'font-size':'11','font-weight':'700'});});
  let h='Orman: <b>'+ha(m.A/4)+' ha</b> / 100 ha · '+m.n+' parça · iç habitat toplam '+ha(m.tot/4)+' ha, en büyük parçada '+ha(m.big/4)+' ha';
  h+='<br>Uzun vadede beklenen tür sayısı: genel <b>'+g+'</b> / 60 · orman içi <b>'+i+'</b> / 40 · toplam <b>'+(g+i)+'</b> / 100';
  if(m.tot===0&&m.A>0)h+='<br><span style="color:var(--bad)">İç habitat kalmadı: ormanın her yeri kenar etkisi altında.</span>';
  else if(m.n>1&&!cor)h+='<br>Orman içi türleri parçalar arasında geçemiyor: yalnız en büyük parçanın iç alanını kullanabiliyorlar. Köprüleri açmayı dene.';
  else if(m.n>1&&cor)h+='<br><span style="color:var(--ok)">Ekolojik köprüler parçaları bağladı: orman içi türleri bütün iç alanı kullanabiliyor.</span>';
  if($('#hbF').checked)h+='<br><span style="color:var(--ink2)">S = c·A<sup>z</sup>, z = 0,25 · genel: 60 × ('+ha(m.A/4)+' / 100)<sup>0,25</sup> = '+dc(m.SG,1)+' · orman içi: 40 × ('+ha((cor?m.tot:m.big)/4)+' / '+ha(m.fi/4)+')<sup>0,25</sup> = '+dc(m.SI,1)+'</span>';
  $('#hbOut').innerHTML=h;}
['#hbL','#hbR','#hbE'].forEach(s=>$(s).addEventListener('input',drawHB));['#hbC','#hbF'].forEach(s=>$(s).addEventListener('change',drawHB));
/* --- İstilacı tür yayılımı --- */
const IS={y:0,timer:null,order:null};
function isOrder(){const R=rng(2024),a=[];for(let r=0;r<20;r++)for(let c=0;c<20;c++)a.push([r,c,Math.hypot(r-9.5,c)+R()*2.5]);a.sort((p,q)=>p[2]-q[2]);return a;}
function isSeries(){const r=+$('#isR').value/100,T=$('#isTeam').checked?+$('#isT').value:99,en=$('#isEn').checked,K=1000,C=30;let A=1,tot=0,gone=null;const out=[{A:1,tot:0}];
  for(let t=1;t<=20;t++){A=A+r*A*(1-A/K)-(en?0.4*A:0);if(t>=T){const rm=Math.min(A,C);A-=rm;tot+=rm;if(A<=1e-9&&gone===null){gone=t;A=0;}}out.push({A,tot});}
  return {out,gone,T};}
function isStop(){if(IS.timer){clearInterval(IS.timer);IS.timer=null;}const b=$('#isPlay');if(b)b.textContent='▶ Oynat';}
function drawIS(){$('#isRo').value=$('#isR').value;$('#isTo').value=$('#isT').value;$('#isT').disabled=!$('#isTeam').checked;
  if(!IS.order)IS.order=isOrder();const S=isSeries(),y=IS.y,cur=S.out[y],svg=$('#isSvg');svg.innerHTML='';
  const ink=css('--ink'),ink2=css('--ink2'),gd=css('--gold'),nv=css('--navy2'),x0=70,y0=8,s=14;
  svg.appendChild(el('rect',{x:x0-4,y:y0-4,width:20*s+8,height:20*s+8,rx:14,fill:'#bfe3ea',stroke:nv,'stroke-width':2}));
  const nInv=Math.min(400,Math.round(cur.A/2.5));
  for(let k=0;k<nInv;k++){const p=IS.order[k];svg.appendChild(el('rect',{x:x0+p[1]*s+0.5,y:y0+p[0]*s+0.5,width:s-1,height:s-1,rx:2,fill:gd}));}
  svg.appendChild(el('rect',{x:x0-30,y:y0+9*s,width:24,height:2*s,fill:'#8a8f98'}));tx(svg,x0-18,y0+9*s-4,'liman',{fill:ink,'font-size':'10'});
  const cx=t=>40+t*18,cy=a=>400-a/1000*80;
  svg.appendChild(el('line',{x1:40,y1:400,x2:400,y2:400,stroke:ink}));svg.appendChild(el('line',{x1:40,y1:318,x2:40,y2:400,stroke:ink}));
  [0,5,10,15,20].forEach(t=>tx(svg,cx(t),413,String(t),{'font-size':'10'}));[0,500,1000].forEach(a=>tx(svg,36,cy(a)+4,String(a),{'text-anchor':'end','font-size':'9'}));
  tx(svg,404,396,'yıl',{'text-anchor':'end','font-size':'10'});tx(svg,44,314,'istila edilen alan (ha)',{'text-anchor':'start','font-size':'10'});
  if(S.T<=20){svg.appendChild(el('line',{x1:cx(S.T),y1:318,x2:cx(S.T),y2:400,stroke:css('--ok'),'stroke-dasharray':'4 3'}));tx(svg,cx(S.T)+3,328,'ekip',{'text-anchor':'start',fill:css('--ok'),'font-size':'10'});}
  let d='';S.out.forEach((o,t)=>d+=(t?' L':'M')+cx(t)+' '+cy(o.A));svg.appendChild(el('path',{d,fill:'none',stroke:css('--line'),'stroke-width':1.5,'stroke-dasharray':'3 3'}));
  d='';for(let t=0;t<=y;t++)d+=(t?' L':'M')+cx(t)+' '+cy(S.out[t].A);svg.appendChild(el('path',{d,fill:'none',stroke:gd,'stroke-width':2.5}));
  svg.appendChild(el('circle',{cx:cx(y),cy:cy(cur.A),r:4,fill:gd}));
  let h='<b>Yıl '+y+'</b> · istila edilen alan ≈ <b>'+(cur.A<10&&cur.A>0?dc(cur.A,1):Math.round(cur.A))+' ha</b> (göl alanının %'+dc(cur.A/10,1)+' kadarı) · ekibin şimdiye kadar temizlediği toplam alan: '+Math.round(cur.tot)+' ha';
  if(S.gone!==null&&y>=S.gone)h+='<br><span style="color:var(--ok)">İstila '+S.gone+'. yılda tamamen söndürüldü.</span>';
  else if(y===20){const e=S.out[20].A;h+='<br>'+(S.T>20?'Müdahale yapılmadı.':'<span style="color:var(--bad)">Ekip yetişemedi: tür her yıl ekibin temizlediğinden fazla büyüdü.</span>')+' 20. yılda göl alanının %'+dc(e/10,1)+' kadarı istila altında.';}
  else if(y===0)h+='<br>Limanın yakınında 1 ha\'lık ilk öbek görüldü. "Yıl +1" ya da "Oynat" ile ilerle.';
  $('#isOut').innerHTML=h;}
$('#isStep').onclick=()=>{isStop();if(IS.y<20){IS.y++;drawIS();}};
$('#isBack').onclick=()=>{isStop();IS.y=0;drawIS();};
$('#isPlay').onclick=()=>{if(IS.timer){isStop();return;}if(IS.y>=20)IS.y=0;if(!motionOn()){IS.y=20;drawIS();return;}$('#isPlay').textContent='⏸ Durdur';
  IS.timer=setInterval(()=>{if(IS.y>=20){isStop();return;}IS.y++;drawIS();},400);};
['#isR','#isT'].forEach(s=>$(s).addEventListener('input',drawIS));['#isTeam','#isEn'].forEach(s=>$(s).addEventListener('change',drawIS));
/* --- Koruma kararı: bütçe --- */
const BT=[['Kartepe ormanı: koruma alanı ve ekolojik köprüler','yerinde','habitat kaybı ve parçalanma'],
 ['Sapanca havzası: atık su arıtma ve kıyı koruma','yerinde','kirlilik'],
 ['Körfez ve limanlar: istilacı tür erken uyarı, balast suyu denetimi','önleme','istilacı türler'],
 ['Tohum gen bankası ve üretme istasyonu','yer dışı','genetik kayıp (yangın, salgın, iklim değişikliğine karşı yedek)'],
 ['Halk eğitimi ve vatandaş bilimi','destek','farkındalık ve izleme']];
const BTW=[[.35,.2,.2,.15,.1],[.3,.4,.15,0,.15],[.2,.1,.2,.4,.1]],BTN=['Türlerin korunması','Ekosistem hizmetleri','Geleceğe güvence'];
const BTP=[['Eşit dağıt',[20,20,20,20,20]],['Hepsi tohum bankasına',[0,0,0,100,0]],['Hepsi orman koruma alanına',[100,0,0,0,0]],['Sıfırla',[0,0,0,0,0]]];
function btSum(){let s=0;for(let j=0;j<5;j++)s+=+$('#bt'+j).value;return s;}
function btInit(){$('#btSl').innerHTML=BT.map((b,j)=>'<div class="ctrl"><label style="flex-wrap:wrap">'+b[0]+' <span style="color:var(--ink2);font-size:12px">('+b[1]+')</span> <input type="range" id="bt'+j+'" min="0" max="100" step="10" value="20"><output id="bt'+j+'o">20</output></label></div>').join('');
  for(let j=0;j<5;j++)$('#bt'+j).addEventListener('input',e=>{const s=btSum();if(s>100)e.target.value=+e.target.value-(s-100);drawBT();});
  $('#btBtns').innerHTML=BTP.map((p,i)=>'<button class="alt" data-i="'+i+'">'+p[0]+'</button>').join('');
  $('#btBtns').querySelectorAll('button').forEach(x=>x.onclick=()=>{BTP[+x.dataset.i][1].forEach((v,j)=>$('#bt'+j).value=v);drawBT();});drawBT();}
function drawBT(){const b=[0,1,2,3,4].map(j=>+$('#bt'+j).value);b.forEach((v,j)=>$('#bt'+j+'o').value=v);const sum=b.reduce((a,c)=>a+c,0);
  const ind=BTW.map(w=>100*w.reduce((a,x,j)=>a+x*Math.sqrt(b[j]/100),0)/Math.sqrt(w.reduce((a,x)=>a+x*x,0)));
  const svg=$('#btSvg');svg.innerHTML='';const ink=css('--ink'),cols=[css('--navy2'),'#1f6f3f',css('--gold')];
  ind.forEach((v,k)=>{const y=18+k*36;tx(svg,4,y+4,BTN[k],{'text-anchor':'start',fill:ink,'font-size':'12'});svg.appendChild(el('rect',{x:150,y:y-9,width:250,height:18,fill:'none',stroke:css('--line')}));
    svg.appendChild(el('rect',{x:150,y:y-9,width:250*v/100,height:18,fill:cols[k]}));tx(svg,v>85?396:154+250*v/100,y+4,String(Math.round(v)),{'text-anchor':v>85?'end':'start',fill:v>85?'#ffffff':ink,'font-size':'12','font-weight':'700'});});
  let h='Harcanan: <b>'+sum+'</b> / 100'+(sum<100?' · kalan '+(100-sum)+' birim':'')+' · yerinde '+(b[0]+b[1])+' · yer dışı '+b[3]+' · önleme '+b[2]+' · destek '+b[4];
  h+='<br>Ortalama puan: <b>'+Math.round((ind[0]+ind[1]+ind[2])/3)+'</b>';
  const z=BT.filter((x,j)=>b[j]===0).map(x=>x[2]);
  if(sum===0)h+='<br>Bütçeyi dağıtmaya başla.';
  else{if(z.length)h+='<br><span style="color:var(--bad)">Karşılıksız kalan: '+z.join('; ')+'.</span>';
    if(b[0]+b[1]===0)h+='<br>Yerinde koruma yok: tohum bankası ormanın suyu tutmasını ya da gölün içme suyu vermesini sağlayamaz.';
    else if(b[3]===0)h+='<br>Yer dışı yedek yok: bir yangın ya da salgında nadir türlerin genetik yedeği kalmaz.';
    if(!z.length&&sum===100)h+='<br><span style="color:var(--ok)">Her tehdide bir karşılık ayrıldı.</span>';}
  $('#btOut').innerHTML=h;}
/* --- Sınıflandırma kartları --- */
const KCM=[{n:'Koruma yaklaşımı',c:['Yerinde','Yer dışı'],q:[
 ['Bir ormanın milli park ilan edilmesi',0,'Tür kendi doğal yaşam alanında, ekosistemiyle birlikte korunur.'],
 ['Nadir bir bitkinin tohumlarının tohum gen bankasında kurutulup soğukta saklanması',1,'Tohum, türün doğal ortamının dışında saklanır: genetik yedek.'],
 ['Kelaynakların bir üretme istasyonunda korunup çoğaltılması',1,'Kuşlar denetimli bir ortamda çoğaltılır; amaç doğal popülasyonu desteklemektir.'],
 ['Deniz kaplumbağalarının yumurtladığı kumsalda gece ışıklandırmanın ve araç girişinin yasaklanması',0,'Kaplumbağalar kendi yuva kumsallarında korunur.'],
 ['Yok olma tehlikesindeki bir orkidenin botanik bahçesinde yetiştirilmesi',1,'Bitki doğal yaşam alanının dışında yetiştirilir.'],
 ['Balıkların üreme döneminde av yasağı ve en küçük av boyu uygulanması',0,'Balıklar kendi denizlerinde korunur; bir "yasak" da yerinde korumadır.'],
 ['Ormanı bölen bir yolun üstüne yaban hayvanları için ekolojik köprü yapılması',0,'Köprü bir yapıdır ama hayvanlar onu kendi ormanlarında kullanır: parçaları bağlayan yerinde önlem.'],
 ['Nesli tehlikedeki bir hayvanın sperm ve doku örneklerinin dondurularak saklanması',1,'Genetik malzeme doğal ortamın dışında, bir bankada saklanır.'],
 ['Göç kuşlarının konakladığı bir sulak alanın koruma altına alınması',0,'Kuşların beslenme ve dinlenme alanı yerinde korunur.'],
 ['Doğada tükenmiş bir türün hayvanat bahçelerinde yaşatılıp çoğaltılması',1,'Doğada tükenmiş bir tür yalnız yer dışında yaşayabilir; yeniden doğaya kazandırma bu sayede mümkün olabilir.']]},
 {n:'Ekosistem hizmeti',c:['Sağlayıcı','Düzenleyici','Kültürel','Destekleyici'],q:[
 ['Sapanca Gölü\'nden çevredeki şehirlere içme ve kullanma suyu sağlanması',0,'Ekosistemden doğrudan alınan bir ürün: su.'],
 ['Karadeniz\'de avlanan hamsi',0,'Ekosistemden doğrudan alınan bir ürün: besin.'],
 ['Söğüt kabuğundaki maddelerin aspirinin geliştirilmesine yol açması',0,'İlaç hammaddeleri ve genetik kaynaklar sağlayıcı hizmettir.'],
 ['Kartepe yamaçlarında ağaç köklerinin toprağı tutup heyelan ve seli azaltması',1,'Bir ekosistem süreci çevre koşullarını düzenliyor.'],
 ['Midyelerin suyu süzerek içindeki parçacıkları azaltması',1,'Suyun temizlenmesi düzenleyici bir hizmettir.'],
 ['Ormanların karbondioksiti tutarak iklimin düzenlenmesine katkı yapması',1,'İklim düzenleme bir düzenleyici hizmettir.'],
 ['Körfez kıyısında kuş gözlemi ve doğa fotoğrafçılığı',2,'Ürün alınmadan elde edilen eğitsel ve estetik yarar.'],
 ['Kartepe\'de doğa yürüyüşü ve manzaranın verdiği dinginlik',2,'Manevi ve estetik yarar: kültürel hizmet.'],
 ['Ayrıştırıcıların dökülen yaprakları çürütüp toprağa besin kazandırması',3,'Toprak oluşumu ve madde döngüsü öteki hizmetlerin temelidir.'],
 ['Fitoplanktonun fotosentezle denizdeki besin ağının tabanını oluşturması',3,'Birincil üretim, öteki bütün hizmetlerin dayandığı destekleyici süreçtir.']]}];
let KC={m:0,i:0,s:0};
function drawKC(){$('#kcMode').innerHTML=KCM.map((m,i)=>'<button class="'+(i===KC.m?'':'alt')+'" data-m="'+i+'">'+m.n+'</button>').join('');
  $('#kcMode').querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{KC={m:+b.dataset.m,i:0,s:0};drawKC();});
  const M=KCM[KC.m],box=$('#kcBox');if(KC.i>=M.q.length){box.innerHTML='<div class="readout">'+M.n+' turu bitti · Puan: '+KC.s+' / '+M.q.length+'</div>';return;}const q=M.q[KC.i];
  box.innerHTML='<div class="readout">'+(KC.i+1)+' / '+M.q.length+' · Puan '+KC.s+'</div><div class="q"><div class="stem">'+q[0]+'</div><div class="ctrl">'+M.c.map((c,k)=>'<button class="btn alt" data-v="'+k+'">'+c+'</button>').join('')+'</div><div class="fb" id="kcFb"></div></div>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const ok=+b.dataset.v===q[1];if(ok)KC.s++;box.querySelector('.q').classList.add(ok?'right':'wrong');box.querySelectorAll('[data-v]').forEach(x=>x.disabled=true);
    $('#kcFb').innerHTML=(ok?'✔ Doğru. ':'✘ Doğru cevap: '+M.c[q[1]]+'. ')+q[2]+' <button class="btn" style="margin-left:8px;min-height:32px;padding:4px 10px" id="kcNext">Sonraki →</button>';$('#kcNext').onclick=()=>{KC.i++;drawKC();};});}
$('#kcReset').onclick=()=>{KC={m:KC.m,i:0,s:0};drawKC();};
$('#themeBtn').addEventListener('click',()=>{drawHB();drawIS();drawBT();});
function stopAll(){isStop();}
"""
build({'TITLE':'Biyoloji 9 · Hafta 8 · Biyoçeşitliliğin Önemi ve Korunması','CRUMB':'Biyoloji · Ünite 2 Organizasyon · Hafta 8','SUBTITLE':'Ekosistem hizmetleri; Türkiye\'nin sıcak noktaları ve Kocaeli\'nin yaşam alanları; habitat kaybı, kirlilik, istilacı türler ve iklim; yerinde ve yer dışı koruma','PALETTE':PALETTES['biy'],'FOOT':'Fen Lisesi 9 · Biyoloji · Ünite 2 · Hafta 8','KEY':'ah9-biy-h08','PACKAGE':'Biyoloji 9 · Ünite 2 · Hafta 8 · Biyoçeşitliliğin önemi ve korunması','PAKET':'biy-h08','HAFTA':'8','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'hbBtns();drawHB();drawIS();btInit();drawKC();'},'biy-h08.html')
