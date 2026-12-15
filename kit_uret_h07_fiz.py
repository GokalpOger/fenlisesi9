import json, math, re
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
close=lambda a,b,t=1e-6:abs(a-b)<t
# Bu pakette g gerekmiyor (yalnız kinematik). Hatırlatmadaki H6 sorusu da g kullanmıyor.

# ---------- sayısal doğrulamalar (metindeki her sayı burada yeniden hesaplanır) ----------
# Neden: merak sorusu; tepe yolu 3 km, çıkış 10 km/sa, iniş 30 km/sa
assert close(3/10,0.3) and close(3/30,0.1) and close(6/(3/10+3/30),15) and (10+30)/2==20
assert close(3/10*60,18) and close(3/30*60,6) and close((3/10+3/30)*60,24)
# 3.2 bisikletli: −200 → +600 → +400
assert 600-(-200)==800 and 600-400==200 and 400-(-200)==600 and 800+200==1000
assert (400+200)-(-200+200)==600 and 600+200==800                              # referans 200 m batıya: konumlar 0, 800, 600
# 3.3 Şekil A: 0–8 s −20 → +20 ; 8–12 s durur ; 12–16 s +20 → 0
FA=[(0,-20),(8,20),(12,20),(16,0)]
sl=lambda p,q:(q[1]-p[1])/(q[0]-p[0])
assert sl(FA[0],FA[1])==5 and sl(FA[1],FA[2])==0 and sl(FA[2],FA[3])==-5
assert -20+5*4==0                                             # t = 4 s'de dükkânın önünden geçer
# 3.4 Şekil A bütünü: Δx = 20 m, yol = 60 m, 16 s
assert 0-(-20)==20 and 40+20==60 and 20/16==1.25 and 60/16==3.75
assert 5*3.6==18 and 15*3.6==54 and close(3.75*3.6,13.5)
# 3.6 Şekil B: K 3t ; L 30 + t ; M 60 − 3t
assert 3*15==30+15==45 and 3*10==60-3*10==30 and 30+7.5==60-3*7.5==37.5
# 3.7 eşit süre: 15 dk + 15 dk -> 2,5 + 7,5 = 10 km, 0,5 sa -> 20 km/sa ; eşit yol formülü
assert close(10*0.25,2.5) and close(30*0.25,7.5) and close(10/0.5,20) and close(2*10*30/(10+30),15)
# Günlük 1 otobüs: 45 km, 1 sa 15 dk ; kuş uçuşu 40 km
assert 45/1.25==36 and 36/3.6==10 and 40/1.25==32
# Günlük 2 ortalama hız koridoru: 12 km, 6 dk ; sınır 100 km/sa
assert close(12/(6/60),120) and close(12/100*60,7.2) and close(0.2*60,12) and close(120/3.6,33.3333333)
# Günlük 3 bisiklet uygulaması: 6 km 20 dk, 6 km 30 dk
assert close(6/(20/60),18) and close(6/(30/60),12) and close(12/(50/60),14.4) and close(14.4/3.6,4) and (18+12)/2==15
# Günlük 4 deprem: P 6 km/s, S 3,5 km/s, fark 10 s -> 84 km
assert close(10/(1/3.5-1/6),84) and 84/6==14 and 84/3.5==24
# Çözümlü T1: +30 → +80 → −20
assert -20-30==-50 and 50+100==150 and (-20-30)-(30-30)==-50
# Çözümlü T2: 0–5 s 0→15 ; 5–7 s durur ; 7–10 s 15→3
assert 15/5==3 and (3-15)/3==-4 and 15+12==27 and 3/10==0.3 and 27/10==2.7
# Çözümlü O1: Kartepe 6 km 12 km/sa, 6 km 36 km/sa
assert close(6/12*60,30) and close(6/36*60,10) and close(12/(40/60),18) and (12+36)/2==24
# Çözümlü O2: A 20 m/s x=0'dan, B 10 m/s x=300'den karşıya
assert 20*10==300-10*10==200 and 300/(20+10)==10
assert abs(300-30*5)==150 and abs(300-30*15)==150 and 20*5==100 and 300-10*5==250 and 20*15==300 and 300-10*15==150
# Çözümlü F1: ilk yarı v, ikinci yarı 3v, ortalama 30 -> v = 20 ; süre yarıları -> 15
v=20; assert close(2*v*3*v/(v+3*v),30) and (15+45)/2==30
d=6; assert close(2*d/60,d/30)                               # ilk yarı 30 km/sa ise ortalama 60 olamaz
# Çözümlü F2: eğri x = t²/2 (öğrenciye formül verilmiyor) ; teğet t = 4: (2,0)-(6,16)
xc=lambda t:t*t/2
assert xc(2)==2 and xc(4)==8 and xc(6)==18 and (16-0)/(6-2)==4 and 8/4==2 and (18-8)/2==5
assert 0+4*(4-2)==8                                           # teğet (4, 8)'den geçer
# Test
assert -10-40-0==-50 and (70-40)+(70-(-10))==110                                # Q2
assert (-10-20)/5==-6 and round(5/(-30),2)==-0.17                               # Q5
assert 800/160==5                                                               # Q6
assert close(6/20+6/30,0.5) and close(12/0.5,24) and (20+30)/2==25 and close(12/30,0.4)   # Q7
assert 4*10==20+2*10==40                                                        # Q8
assert close(2*30*60/(30+60),40) and close(80/3,26.6666667)                     # Q10
assert 8+16==24 and 24/8==3 and -8/8==-1 and 24/6==4 and round(-8/6,2)==-1.33   # Q11
assert close(5/(1/3.5-1/6),42) and 5*(6-3.5)==12.5 and 5*6==30 and 5*3.5==17.5   # Q12
assert 120/60+120/40==5 and 240/5==48 and (60+40)/2==50                         # Açık 1
assert 400/200==2 and (100-400)/100==-3 and 400+300==700 and 700/400==1.75 and 100/400==0.25   # Açık 2
# MINI
assert 12/4==3 and 12*4==48 and 12+4==16
assert 7-3==4 and 7+3==10
# Simülasyonlar
kx=lambda t:1.5*t*t if t<=4 else (24+12*(t-4) if t<=7 else 60+12*(t-7)-2*(t-7)**2)
assert kx(4)==24 and kx(7)==60 and kx(10)==78 and kx(2)==6 and kx(6)==48 and (48-6)/(6-2)==10.5 and 3*2*3.6==21.6
assert -10+2.5*(2+2+0-4)==-10                                              # Görev 1
assert 2.5*(3+3-3-3)==0 and 2.5*(3+3+3+3)==30                               # Görev 2 örnek çözüm
assert 2.5*(4+0-2+2)==10 and 2.5*(4+0+2+2)==20                              # Görev 3 örnek çözüm
assert close(6/10*60,36) and close(6/30*60,12) and close(12/(48/60),15)     # ortalama sürat simülasyonu varsayılanı
assert 400*2==800 and 300+400==700 and math.hypot(300,400)==500             # yol/yer değiştirme hazır ayarları

# ---------- statik grafikler (SVG) ----------
def fm(v):
    v=round(v,6)
    s=('%d'%round(v)) if abs(v-round(v))<1e-9 else ('%g'%v)
    return s.replace('.',',').replace('-','−')
def gsvg(xr,yr,sx,sy,xl,yl,segs=(),curves=(),pts=(),texts=(),label='Konum-zaman grafiği',W=320,H=220,lx=1,ly=1):
    L,R,T,B=44,14,24,32
    X=lambda x:L+(x-xr[0])/(xr[1]-xr[0])*(W-L-R)
    Y=lambda y:H-B-(y-yr[0])/(yr[1]-yr[0])*(H-T-B)
    f=lambda v:'%.1f'%v
    o=['<svg viewBox="0 0 %d %d" width="%d" style="max-width:100%%;height:auto;display:block;margin:8px 0" role="img" aria-label="%s">'%(W,H,W,label)]
    nx=round((xr[1]-xr[0])/sx); ny=round((yr[1]-yr[0])/sy)
    for i in range(nx+1):
        x=xr[0]+i*sx
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--line);stroke-width:1"/>'%(f(X(x)),f(Y(yr[0])),f(X(x)),f(Y(yr[1]))))
        if i%lx==0: o.append('<text x="%s" y="%s" text-anchor="middle" style="fill:var(--ink2);font-size:11px">%s</text>'%(f(X(x)),f(H-B+15),fm(x)))
    for i in range(ny+1):
        y=yr[0]+i*sy
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--line);stroke-width:1"/>'%(f(X(xr[0])),f(Y(y)),f(X(xr[1])),f(Y(y))))
        if i%ly==0: o.append('<text x="%s" y="%s" text-anchor="end" style="fill:var(--ink2);font-size:11px">%s</text>'%(f(L-5),f(Y(y)+4),fm(y)))
    y0=Y(0) if yr[0]<=0<=yr[1] else Y(yr[0])
    o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--ink);stroke-width:1.6"/>'%(f(X(xr[0])),f(y0),f(X(xr[1])),f(y0)))
    o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:var(--ink);stroke-width:1.6"/>'%(f(X(xr[0])),f(Y(yr[0])),f(X(xr[0])),f(Y(yr[1]))))
    o.append('<text x="%d" y="%d" text-anchor="end" style="fill:var(--ink);font-size:12px;font-weight:700">%s</text>'%(W-R,H-3,xl))
    o.append('<text x="4" y="13" style="fill:var(--ink);font-size:12px;font-weight:700">%s</text>'%yl)
    for s in segs:
        x0,y0_,x1,y1=s[:4]; col=s[4] if len(s)>4 else 'var(--navy2)'; dash=s[5] if len(s)>5 else ''
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" style="stroke:%s;stroke-width:3.5;stroke-linecap:round%s"/>'%(f(X(x0)),f(Y(y0_)),f(X(x1)),f(Y(y1)),col,(';stroke-dasharray:'+dash) if dash else ''))
    for c in curves:
        P,col=c[0],c[1]
        o.append('<polyline points="%s" style="fill:none;stroke:%s;stroke-width:3.5;stroke-linejoin:round"/>'%(' '.join(f(X(x))+','+f(Y(y)) for x,y in P),col))
    for p in pts:
        o.append('<circle cx="%s" cy="%s" r="5" style="fill:%s;stroke:#fff;stroke-width:2"/>'%(f(X(p[0])),f(Y(p[1])),p[2] if len(p)>2 else 'var(--gold)'))
    for t in texts:
        x,y,s=t[:3]; col=t[3] if len(t)>3 else 'var(--ink)'; a=t[4] if len(t)>4 else 'middle'
        o.append('<text x="%s" y="%s" text-anchor="%s" style="fill:%s;font-size:12px;font-weight:700">%s</text>'%(f(X(x)),f(Y(y)),a,col,s))
    o.append('</svg>')
    return ''.join(o)
NV,GD,OK,BD='var(--navy2)','var(--gold)','var(--ok)','var(--bad)'
FIGA=gsvg((0,16),(-20,20),2,10,'t (s)','x (m)',segs=[(0,-20,8,20),(8,20,12,20),(12,20,16,0)],pts=[(4,0)],
          texts=[(3.2,4,'A',NV),(10,23,'B',NV),(14.6,13,'C',NV),(4.3,-5,'dükkânın önü','var(--gold)','start')],label='Bisikletlinin konum-zaman grafiği',W=340)
FIGB=gsvg((0,20),(0,60),5,10,'t (s)','x (m)',segs=[(0,0,20,60,NV),(0,30,20,50,GD),(0,60,20,0,'var(--ink2)')],pts=[(15,45,OK),(10,30,OK),(7.5,37.5,OK)],
          texts=[(19,63,'K',NV),(19,47,'L',GD),(19,7,'M','var(--ink2)')],label='K, L ve M araçlarının konum-zaman grafiği',W=340)
T2SVG=gsvg((0,10),(0,15),1,3,'t (s)','x (m)',segs=[(0,0,5,15),(5,15,7,15),(7,15,10,3)],label='Yürüyüşçünün konum-zaman grafiği')
O2SVG=gsvg((0,15),(0,300),5,50,'t (s)','x (m)',segs=[(0,0,15,300,NV),(0,300,15,150,GD)],pts=[(10,200,OK)],texts=[(14,276,'A',NV),(14,170,'B',GD)],label='A ve B araçlarının konum-zaman grafiği')
F2SVG=gsvg((0,6),(0,18),1,2,'t (s)','x (m)',curves=[([(i/10,(i/10)**2/2) for i in range(61)],NV)],segs=[(2,0,6,16,OK,'6 4'),(0,0,4,8,GD,'2 0')],pts=[(4,8,OK),(0,0,GD)],
          texts=[(5.3,10.2,'teğet',OK),(2.6,6.6,'kiriş',GD)],ly=2,label='Hızlanan arabanın konum-zaman grafiği, kiriş ve teğet')
Q5SVG=gsvg((0,5),(-10,20),1,5,'t (s)','x (m)',segs=[(0,20,5,-10)],ly=2,label='Konum-zaman grafiği: 20 m\'den −10 m\'ye doğru')
Q8SVG=gsvg((0,12),(0,48),2,8,'t (s)','x (m)',segs=[(0,0,12,48,NV),(0,20,12,44,GD)],pts=[(10,40,OK)],texts=[(11.4,49,'K',NV),(11.4,38,'L',GD)],label='K ve L doğrularının kesiştiği konum-zaman grafiği')
Q9SVG=gsvg((0,5),(0,10),1,2,'t (s)','x (m)',curves=[([(i/10,0.4*(i/10)**2) for i in range(51)],NV)],label='Giderek dikleşen konum-zaman eğrisi')
Q11SVG=gsvg((0,8),(-8,8),1,4,'t (s)','x (m)',segs=[(0,0,2,8),(2,8,4,8),(4,8,8,-8)],label='Üç bölümlü konum-zaman grafiği')
O14SVG=gsvg((0,400),(0,400),100,100,'t (s)','x (m)',segs=[(0,0,200,400),(200,400,300,400),(300,400,400,100)],label='Yürüyüşün konum-zaman grafiği',W=330)

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Hız göstergesi ne söyler, ortalama ne söyler?</h1>
  <p class="lead">Geçen haftanın hazırlık sorusu: İzmit'ten Gebze'ye giden bir otobüsün hız göstergesi yol boyunca sürekli değişir; durakta 0'a iner, açık yolda 70 km/sa'e çıkar. Göstergede okunan değer <b>o anki</b> süratidir (anlık sürat). "Toplam yol / toplam süre" ise yolculuğun tamamını tek bir sayıyla özetler: <b>ortalama sürat</b>. İkisi aynı şey değildir. Bu yolculuğu tek bir grafikle anlatmanın yolu da bu haftanın konusu: <b>konum-zaman grafiği</b>.</p>
  <div class="card">
    <p>H6'da kuvvetin hızı nasıl <em>değiştirdiğini</em> öğrendik. Bu hafta bir adım geri çekilip hareketin kendisini tarif ediyoruz: bir cismin <b>nerede</b> olduğunu (konum), <b>nereden nereye</b> gittiğini (yer değiştirme), <b>ne kadar yol</b> aldığını ve bunu <b>ne kadar hızlı</b> yaptığını (hız ve sürat). Hepsinin başlangıcı aynı sorudur: "Neye göre?" Bu yüzden önce bir <b>referans noktası</b> seçeceğiz.</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Bir bisikletli Kartepe yolunda 3 km'lik bir yokuşu 10 km/sa süratle çıkıyor, aynı yoldan 30 km/sa süratle iniyor. Bütün yolculuktaki ortalama sürati kaçtır? Aklına ilk gelen 20 km/sa ise acele etme: cevap 20 değil (3.7 ve Etkileşim sekmesi).</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Kuvvet ve Hareket)</div>Hareketin bir referans noktasına göre tanımlandığını açıklamak · bir doğru üzerinde konumu işaretli bir sayıyla göstermek; yer değiştirmeyi Δx = x<sub>son</sub> − x<sub>ilk</sub> olarak hesaplamak ve alınan yoldan ayırt etmek · konum-zaman grafiği çizmek ve grafikten hareketin öyküsünü okumak (başlangıç, yön, durma, geri dönme, karşılaşma) · ortalama hızı Δx/Δt olarak, ortalama sürati alınan yol/süre olarak hesaplamak; grafikte ortalama hızı kirişin eğimiyle ilişkilendirmek · anlık hızı teğetin eğimi olarak sezgisel yorumlamak; hızın vektörel, süratin skaler olduğunu kullanmak · ortalama süratin hızların aritmetik ortalaması olmadığını göstermek.</div>
  <div class="box warn"><div class="t">Bu haftanın sınırları</div>Hareketi tek bir doğru boyunca (doğrusal) inceliyoruz; yalnız 2. Etkileşim simülasyonunda düzlemde yol ve yer değiştirme var (H3-H4 vektörleri). Hız-zaman grafiği, ivmeli hareketin denklemleri ve grafik altındaki alan Hafta 8'in konusu; bu hafta eğri grafiklere yalnızca nitel (yorum düzeyinde) bakıyoruz.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: ivme ve Newton yasaları</b><p>Net kuvvet hızı değil, hızın <em>değişimini</em> belirler: a⃗ = Δv⃗/Δt ve F⃗<sub>net</sub> = m·a⃗. Hız sabitse net kuvvet sıfırdır. Bu hafta hızın kendisini tanımlıyoruz: konumdaki değişimin süreye oranı. İki tanımın biçimi aynı: biri konumun, öteki hızın değişim oranı.</p></div>
    <div class="card"><b>2 hafta önce: denge</b><p>Net kuvvet sıfırsa cisim ya durur ya da sabit hızla doğrusal gider. Bu hafta bu iki durumun grafikteki "imzasını" göreceğiz: duran cismin konum-zaman grafiği <b>yatay</b> bir doğru, sabit hızla gidenin grafiği <b>eğik</b> bir doğrudur.</p></div>
    <div class="card"><b>4 hafta önce: skaler ve vektörel nicelikler</b><p>Alınan yol ve sürat skalerdir; yer değiştirme ve hız vektöreldir. Aynı doğrultudaki vektörleri sayı doğrusundaki gibi işaretle toplarız: doğu +, batı −. Bu hafta konumu, yer değiştirmeyi ve hızı bu işaretlerle yazacağız ve hepsini bir grafikte birleştireceğiz.</p></div>
    <div class="card"><b>Dersler arası köprü: Matematik H5-H6-H7</b><p>Matematik H5-H6: doğrusal fonksiyonda eğim a = Δy/Δx. Konum-zaman grafiğinde eğim Δx/Δt, yani <b>hızdır</b>. İki doğrunun kesiştiği nokta (Mat H6) iki aracın <b>aynı anda aynı konumda</b> olduğu andır. Matematik H7 (bu hafta): |x| bir uzaklıktır; yer değiştirmenin büyüklüğü |Δx| = |x<sub>son</sub> − x<sub>ilk</sub>| de iki konum arasındaki uzaklıktır.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Hareket ve referans noktası</h3>
  <p>Kocaeli'de giden bir otobüste koltuğunda oturan yolcu hareket ediyor mu? Otobüsün şoförüne göre hayır: yolcu ile şoför arasındaki uzaklık değişmiyor. Durakta bekleyen birine göre evet: yolcu duraktan uzaklaşıyor. İki cevap da doğrudur, çünkü <b>hareket görelidir</b>: bir cismin hareketli mi durgun mu olduğu, neye göre baktığımıza bağlıdır.</p>
  <div class="formula"><div class="m">Hareket: bir cismin konumunun, seçilen bir referans noktasına göre zamanla değişmesi</div><div class="why">Referans noktası (gözlem noktası) keyfî seçilir; ama bir kez seçildikten sonra bütün ölçümler ona göre yapılır.</div></div>
  <p>Bir doğru boyunca hareketi tarif etmek için üç şey seçeriz: bir <b>referans noktası</b> (x = 0), bir <b>pozitif yön</b> (örneğin doğu) ve bir <b>birim</b> (metre). Bu, matematikteki sayı doğrusunun ta kendisidir. Örneğin İzmit sahil yolunda bir dükkânı referans, doğuyu + seçersek dükkânın 200 m batısındaki bisikletlinin konumu x = −200 m olur.</p>
  <div class="box warn"><div class="t">Tuzak: "Duran cisim her yerden bakınca durur"</div>Yerde duran bir ağaç, otobüsteki yolcuya göre geriye doğru hareket eder. "Durgun" ve "hareketli" sözcükleri referans söylenmeden eksiktir. Bu pakette aksi söylenmedikçe referans yerdir (yol, Dünya yüzeyi).</div>

  <h3>3.2 Konum, yer değiştirme ve alınan yol</h3>
  <p><b>Konum</b> (x), cismin referans noktasına göre nerede olduğunu söyler; tek doğrultuda işaretli bir sayıyla yazılır: işaret yönü, mutlak değer uzaklığı verir. <b>Yer değiştirme</b> ise ilk konumdan son konuma çizilen oktur:</p>
  <div class="formula"><div class="m">Δx = x<sub>son</sub> − x<sub>ilk</sub></div><div class="why">Δ (delta) "son eksi ilk" demektir. Sonuç pozitifse yer değiştirme + yönde, negatifse − yöndedir. Yer değiştirme vektöreldir; arada izlenen yola bakmaz.</div></div>
  <p><b>Alınan yol</b> (uzaklık) ise izlenen yolun toplam uzunluğudur; skalerdir, hiçbir zaman negatif olmaz ve parçaları toplanarak bulunur.</p>
  <ol class="steps">
    <li>Bir bisikletli x = −200 m'den x = +600 m'ye gidiyor, sonra geri dönüp x = +400 m'de duruyor.</li>
    <li>Yer değiştirme: Δx = (+400) − (−200) = <b>+600 m</b> (doğuya 600 m).<div class="why">Yalnız ilk ve son konum önemli; geri dönüş yer değiştirmeye "görünmez".</div></li>
    <li>Alınan yol: gidişte 800 m, dönüşte 200 m; toplam <b>1000 m</b>.<div class="why">Yol ≥ |Δx| her zaman doğrudur. Eşitlik ancak cisim hiç yön değiştirmeden gittiyse sağlanır.</div></li>
    <li>Referansı bisikletlinin başladığı yere kaydıralım: konumlar 0 → +800 m → +600 m olur. Konumlar değişti, ama Δx yine +600 m, yol yine 1000 m.<div class="why">Konum referansa bağlıdır; yer değiştirme ve yol bağlı değildir (iki konumun farkı, kaydırmadan etkilenmez).</div></li>
  </ol>
  <div style="overflow-x:auto"><table>
    <tr><th></th><th>Konum</th><th>Yer değiştirme</th><th>Alınan yol</th></tr>
    <tr><td>Skaler / vektörel</td><td>Vektörel</td><td>Vektörel</td><td>Skaler</td></tr>
    <tr><td>Tek doğrultuda gösterim</td><td>x (işaretli)</td><td>Δx (işaretli)</td><td>hep ≥ 0</td></tr>
    <tr><td>Referans noktasına bağlı mı?</td><td>Evet</td><td>Hayır</td><td>Hayır</td></tr>
    <tr><td>İzlenen yola bağlı mı?</td><td>—</td><td>Hayır (yalnız ilk ve son konum)</td><td>Evet</td></tr>
  </table></div>

  <h3>3.3 Konum-zaman grafiği</h3>
  <p>Bir hareketi her an için "nerede?" sorusunun cevabıyla kaydedersek konum-zaman grafiğini elde ederiz: yatay eksende zaman (t), düşey eksende konum (x). Aşağıdaki grafik, referans olarak bir dükkânı ve doğuyu + seçen bir gözlemcinin kaydettiği bir bisikletliyi anlatıyor.</p>
  %%FIGA%%
  <ol class="steps">
    <li><b>A (0–8 s):</b> bisikletli x = −20 m'den başlıyor; grafik yükseliyor, yani konum artıyor: <b>+x yönünde</b> (doğuya) gidiyor. Her 8 s'de 40 m, yani her saniye 5 m.<div class="why">t = 4 s'de grafik t eksenini kesiyor: bisikletli bu anda dükkânın (referansın) önünden <b>geçiyor</b>; durmuyor.</div></li>
    <li><b>B (8–12 s):</b> grafik yatay: konum x = +20 m'de sabit, bisikletli <b>duruyor</b>.<div class="why">Yatay doğru = konum değişmiyor = durgun. "Sabit hız" değil.</div></li>
    <li><b>C (12–16 s):</b> grafik alçalıyor: konum azalıyor, bisikletli <b>−x yönünde</b> (batıya) geri dönüyor; 4 s'de 20 m. Hareketin sonunda yine dükkânın önünde.</li>
  </ol>
  <div class="box def"><div class="t">Grafiği okumanın dört sorusu</div>1) <b>Nerede başladı?</b> t = 0'daki x değeri. &nbsp; 2) <b>Hangi yönde?</b> Grafik yükseliyorsa +x, alçalıyorsa −x yönünde. &nbsp; 3) <b>Ne kadar hızlı?</b> Grafik ne kadar dikse o kadar hızlı (eğimin büyüklüğü). &nbsp; 4) <b>Durdu mu, döndü mü?</b> Yatay bölüm durma; yükselmeden alçalmaya geçiş geri dönme demektir.</div>
  <div class="box warn"><div class="t">Tuzaklar</div>1) <b>Grafik, yolun resmi değildir.</b> Yükselip alçalan bir grafik, cismin tepeye çıkıp indiğini göstermez; düz bir yolda önce ileri, sonra geri gittiğini gösterir. &nbsp; 2) <b>t eksenini kesmek durmak değildir:</b> cisim referans noktasından geçmektedir. &nbsp; 3) <b>Grafiğin yüksekliği hız değildir:</b> x büyükse cisim referanstan uzaktadır, hızlı olduğu anlamına gelmez; hızı eğim söyler.</div>
  <div class="sim">
    <h3>Hareket kaydedici</h3>
    <div class="hint">Yoldaki bisikletliyi parmağınla ya da faremle sürükle (veya "Konum" sürgüsünü kaydır), sonra "Kaydı başlat": 10 saniye boyunca yaptığın hareket konum-zaman grafiğine çizilir. Animasyonlar kapalıysa konumu değiştirip "+1 s kaydet" ile adım adım kaydedebilirsin. Görevler: (1) Bir süre dur, sonra hızlıca git: grafik nasıl değişiyor? (2) Gidip geri dön: alınan yol ile yer değiştirmeyi karşılaştır. (3) Kaydı bitirince referans noktasını ya da pozitif yönü değiştir: hangi sayılar değişiyor, hangileri aynı kalıyor?</div>
    <div class="ctrl">
      <label>Konum <input type="range" id="hkPos" min="0" max="100" step="1" value="10"> x = <output id="hkPoso">0</output> m</label>
    </div>
    <div class="ctrl">
      <label>Referans <select id="hkRef" style="font:inherit;padding:6px;border-radius:8px"><option value="0" selected>Ev</option><option value="1">Durak</option><option value="2">Fırın</option></select></label>
      <label>Pozitif yön <select id="hkDir" style="font:inherit;padding:6px;border-radius:8px"><option value="e" selected>doğu (sağ)</option><option value="w">batı (sol)</option></select></label>
    </div>
    <div class="ctrl"><button id="hkGo">● Kaydı başlat</button><button class="alt" id="hkStepB">+1 s kaydet</button><button class="alt" id="hkClr">Temizle</button></div>
    <div class="ctrl"><button class="alt" data-hkp="0">Hazır: sabit hızla gidiş</button><button class="alt" data-hkp="1">Hazır: unutulan defter</button><button class="alt" data-hkp="2">Hazır: durakta bekleme</button></div>
    <div class="svgwrap"><svg id="hkSvg" viewBox="0 0 720 420" role="img" aria-label="Yol ve konum-zaman grafiği" style="touch-action:pan-y"></svg></div>
    <div class="readout" id="hkOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Konum-zaman grafiğinin hareketin bir kaydı olduğunu: durduğun sürede grafik yatay, hızlı gittiğinde dik, geri döndüğünde alçalan bir çizgi olur. Gidip geri döndüğünde alınan yol yer değiştirmenin büyüklüğünden büyük çıkar, ortalama sürat de ortalama hızın büyüklüğünden büyük olur. Referans noktasını ya da pozitif yönü değiştirmek bütün konumları (ve grafiği) kaydırır ya da ters çevirir; ama alınan yol ve sürat hiç değişmez, yer değiştirme ve hız ise yalnız pozitif yön değişince işaret değiştirir.</div>

  <h3>3.4 Ortalama hız ve ortalama sürat</h3>
  <div class="formula"><div class="m">v⃗<sub>ort</sub> = Δx / Δt &nbsp;&nbsp;·&nbsp;&nbsp; ortalama sürat = alınan yol / Δt</div><div class="why">Ortalama hız vektöreldir: işareti yer değiştirmenin işaretidir. Ortalama sürat skalerdir, negatif olmaz. SI birimi m/s; 1 m/s = 3,6 km/sa (1 km = 1000 m, 1 sa = 3600 s).</div></div>
  <p><b>Grafikte ortalama hız:</b> konum-zaman grafiğinde iki noktayı birleştiren doğruya <b>kiriş</b> denir. Kirişin eğimi Δx/Δt'dir, yani o aralıktaki ortalama hızdır (Matematik H5: eğim = Δy/Δx). Grafiğin bir bölümü düz bir doğruysa o bölümde hız sabittir ve doğrunun eğimine eşittir.</p>
  <ol class="steps">
    <li>Yukarıdaki bisikletli, A bölümünde: v = (20 − (−20)) / (8 − 0) = 40 / 8 = <b>+5 m/s</b> (= 18 km/sa). B bölümünde: v = 0. C bölümünde: v = (0 − 20) / (16 − 12) = <b>−5 m/s</b>.<div class="why">C'de hız negatif: bisikletli −x yönünde gidiyor. Sürati yine 5 m/s'dir; sürat hızın büyüklüğüdür.</div></li>
    <li>Bütün hareket (0–16 s): Δx = 0 − (−20) = +20 m → v<sub>ort</sub> = 20 / 16 = <b>+1,25 m/s</b>.</li>
    <li>Alınan yol: 40 + 0 + 20 = 60 m → ortalama sürat = 60 / 16 = <b>3,75 m/s</b>.<div class="why">Bisikletli yön değiştirdiği için yol (60 m) &gt; |Δx| (20 m), bu yüzden ortalama sürat de ortalama hızın büyüklüğünden büyük.</div></li>
  </ol>

  <h3>3.5 Anlık hız ve sürat</h3>
  <p>Otomobilin hız göstergesi o andaki <b>sürati</b> gösterir: 54 km/sa = 15 m/s. Bu değer "son bir saatte" ya da "son bir dakikada" değil, <b>şu anda</b> ne kadar hızlı gidildiğidir. Ortalama hızı giderek kısalan zaman aralıklarında hesaplarsak (Δt çok küçükken) bulduğumuz değere <b>anlık hız</b> denir. Grafikte kiriş, iki nokta birbirine yaklaştıkça o noktadaki <b>teğete</b> döner: <b>anlık hız teğetin eğimidir</b>.</p>
  <ul>
    <li><b>Düz doğru grafik:</b> eğim her yerde aynı; hız sabit; ortalama hız ile anlık hız eşit.</li>
    <li><b>Giderek dikleşen eğri:</b> eğim büyüyor; cisim hızlanıyor.</li>
    <li><b>Giderek yatıklaşan eğri:</b> eğim küçülüyor; cisim yavaşlıyor. Eğri yatay bir teğetle tepe yapıp alçalmaya başlıyorsa cisim o anda bir an durup geri dönüyor.</li>
  </ul>
  <div class="box def"><div class="t">Hız mı, sürat mi?</div><b>Anlık sürat</b>, anlık hızın büyüklüğüdür: −15 m/s hızla giden aracın sürati 15 m/s'dir. Hız göstergesi yönü göstermez; bu yüzden sürat ölçer. Ama dikkat: <b>ortalama sürat, ortalama hızın büyüklüğü değildir</b> (cisim yön değiştirdiyse yol &gt; |Δx|). "Sürat = hızın büyüklüğü" yalnız anlık değerler için doğrudur.</div>
  <div class="sim">
    <h3>Kiriş ve teğet: ortalamadan anlık hıza</h3>
    <div class="hint">Trafik ışığında yeşil yanınca kalkan bir otomobilin konum-zaman grafiği: önce hızlanıyor, sonra sabit hızla gidiyor, sonra bir sonraki ışıkta yavaşlıyor. t₁ anını ve Δt aralığını seç; mavi kiriş [t₁, t₁ + Δt] aralığındaki ortalama hızı gösterir. "Δt → 0" ile aralığı daralt ve kirişin teğete (yeşil) dönüşünü izle. Görev: hangi bölümde kiriş, Δt ne olursa olsun teğetle çakışıyor? Hız göstergesinin okuduğu değer kirişin mi, teğetin mi eğimine karşılık geliyor?</div>
    <div class="ctrl">
      <label>t₁ <input type="range" id="ktT1" min="0" max="9.5" step="0.5" value="2"><output id="ktT1o">2</output> s</label>
      <label>Δt <input type="range" id="ktDt" min="0.1" max="5" step="0.1" value="4"><output id="ktDto">4</output> s</label>
    </div>
    <div class="ctrl"><button id="ktShrink">Δt → 0 (kirişi daralt)</button><button class="alt" id="ktReset">Δt = 4 s</button><label><input type="checkbox" id="ktTan" checked> Teğeti göster</label></div>
    <div class="svgwrap"><svg id="ktSvg" viewBox="0 0 720 370" role="img" aria-label="Konum-zaman eğrisi, kiriş, teğet ve hız göstergesi"></svg></div>
    <div class="readout" id="ktOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Ortalama hızın kirişin eğimi, anlık hızın teğetin eğimi olduğunu ve Δt küçüldükçe ortalama hızın anlık hıza yaklaştığını. Grafiğin düz olduğu (sabit hızlı) bölümde kiriş ile teğet çakışır: ortalama hız = anlık hız. Eğrinin dikleştiği bölümde araç hızlanır, yatıklaştığı bölümde yavaşlar. Hız göstergesi anlık süratin km/sa cinsinden değerini okur.</div>

  <h3>3.6 Grafikten hareket öyküsü: iki ve daha fazla cisim</h3>
  <p>Aynı referans ve aynı pozitif yönle çizilmiş grafikler aynı eksenlerde karşılaştırılabilir. Aşağıda düz bir yolda üç araç var: K ve L doğuya, M batıya gidiyor.</p>
  %%FIGB%%
  <ul>
    <li><b>Başlangıç:</b> t = 0'da K referanstan (x = 0), L 30 m'den, M 60 m'den başlıyor.</li>
    <li><b>Hız:</b> K'nin doğrusu L'ninkinden daha dik: K her saniye 3 m, L 1 m gidiyor (v<sub>K</sub> = +3 m/s, v<sub>L</sub> = +1 m/s). M'nin doğrusu alçalıyor: v<sub>M</sub> = −3 m/s.</li>
    <li><b>Kesişimler (yeşil noktalar):</b> iki doğrunun kesiştiği an, iki aracın <b>aynı anda aynı konumda</b> olduğu andır. K, M ile t = 10 s'de x = 30 m'de <b>karşılaşıyor</b>; L'ye t = 15 s'de x = 45 m'de <b>yetişiyor</b>. L ile M, t = 7,5 s'de x = 37,5 m'de karşılaşıyor.</li>
  </ul>
  <div class="box warn"><div class="t">Tuzak: "Kesiştikleri anda hızları eşittir"</div>Kesişim noktasında aynı olan konumdur, hız değil. Hızı eğim söyler; kesişen doğruların eğimleri farklıdır. Eşit hızlı iki aracın doğruları paraleldir (Matematik H6) ve farklı yerlerden başladılarsa hiç kesişmez: arkadaki öndekine asla yetişemez.</div>

  <h3>3.7 Ortalama sürat ≠ hızların ortalaması</h3>
  <p>Merak sorusuna dönelim. Bisikletli 3 km'lik yokuşu 10 km/sa ile çıkıyor, 30 km/sa ile iniyor.</p>
  <ol class="steps">
    <li>Çıkış süresi: 3 / 10 = 0,3 sa = 18 dk. İniş süresi: 3 / 30 = 0,1 sa = 6 dk. Toplam: 24 dk = 0,4 sa.</li>
    <li>Ortalama sürat = toplam yol / toplam süre = 6 km / 0,4 sa = <b>15 km/sa</b>.<div class="why">(10 + 30) / 2 = 20 km/sa yanlış: bisikletli yavaş bölümde 18 dk, hızlı bölümde yalnız 6 dk geçiriyor. Ortalama, daha uzun süre geçen yavaş bölüme "çekiliyor".</div></li>
    <li>Ortalama hız: bisikletli başladığı yere döndü, Δx = 0 → <b>v<sub>ort</sub> = 0</b>.</li>
  </ol>
  <div class="box def"><div class="t">Ne zaman aritmetik ortalama doğru olur?</div>Yalnız <b>eşit sürelerde</b>. Bisikletli 15 dk 10 km/sa, 15 dk 30 km/sa giderse 2,5 + 7,5 = 10 km yolu 0,5 sa'te alır: 10 / 0,5 = 20 km/sa = (10 + 30)/2. <b>Eşit yollarda</b> ise ortalama sürat aritmetik ortalamadan küçüktür. Fen lisesi: eşit iki yolda ortalama sürat = 2·v₁·v₂ / (v₁ + v₂); 2 · 10 · 30 / 40 = 15 km/sa. Formülü ezberlemek gerekmez: her zaman <b>toplam yol / toplam süre</b> hesaplanır.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · İzmit'ten Gebze'ye otobüs: gösterge ve ortalama</h3>
    <p><b>Durum:</b> Bir şehirler arası otobüs İzmit'ten Gebze'ye gidiyor. Yolun 45 km, yolculuğun 1 sa 15 dk sürdüğünü, iki şehir arasındaki kuş uçuşu uzaklığın da 40 km olduğunu varsayalım. Yol boyunca gösterge bazen 0 (durak, kırmızı ışık), bazen 70 km/sa gösteriyor.</p>
    <p><b>Kavramla bağ:</b> Gösterge anlık sürati okur. Yolculuğun özeti ortalama sürattir (yol/süre); ortalama hızın büyüklüğü ise yer değiştirmeden (kuş uçuşu, ilk konumdan son konuma) hesaplanır.</p>
    <p><b>Hesap:</b> Ortalama sürat = 45 km / 1,25 sa = 36 km/sa = 10 m/s. Ortalama hızın büyüklüğü = 40 km / 1,25 sa = 32 km/sa. Yol kıvrıldığı için yol (45 km) &gt; yer değiştirme (40 km).</p>
    <p><b>Sonuç:</b> Göstergede hiçbir zaman "36" görmemiş olabilirsin; ortalama, anlık değerlerden biri değil, bütün yolculuğun özetidir. Otobüs firmasının "yolculuk 1 sa 15 dk" bilgisi ortalama sürate dayanır.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Otoyolda ortalama hız denetimi</h3>
    <p><b>Durum:</b> Bazı yol kesimlerinde iki kamera arasındaki geçiş süresi ölçülerek ortalama hız denetimi yapılır. Kocaeli'den geçen bir otoyolda kameralar arası 12 km olsun, hız sınırını da 100 km/sa varsayalım. Bir otomobil kameraların önünden 90 km/sa ile geçiyor, ama iki kamera arasını 6 dakikada alıyor.</p>
    <p><b>Kavramla bağ:</b> Sistem, aracın anlık hızını değil, iki kamera arasındaki ortalama süratini ölçer: yol / süre.</p>
    <p><b>Hesap:</b> 6 dk = 0,1 sa → ortalama sürat = 12 / 0,1 = 120 km/sa (≈ 33,3 m/s). Sınıra uyan bir aracın bu 12 km'yi en az 12 / 100 sa = 0,12 sa = 7,2 dk = 7 dk 12 s'de alması gerekir.</p>
    <p><b>Sonuç:</b> Ortalama sürat 120 km/sa ise araç yolun en az bir yerinde 120 km/sa ya da daha hızlı gitmiş olmalıdır: bütün yolu 100 km/sa'ten yavaş gitseydi ortalaması da 100'ü geçemezdi. Kameraların önünde yavaşlamak ortalamayı kurtarmaz.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Sahil yolunda bisiklet ve telefon uygulaması</h3>
    <p><b>Durum:</b> Bir bisikletli telefonundaki uygulamayı açıp İzmit sahil yolunda 6 km gidiyor (20 dk), aynı yoldan karşı rüzgârla dönüyor (30 dk). Uygulama ekranında "mesafe 12 km, süre 50 dk, ortalama 14,4 km/sa" yazıyor.</p>
    <p><b>Kavramla bağ:</b> Uygulamanın "mesafe"si alınan yoldur; "ortalama"sı da ortalama sürattir (yol/süre). Bisikletli başladığı yere döndüğü için yer değiştirmesi ve ortalama hızı sıfırdır.</p>
    <p><b>Hesap:</b> Gidiş 6 km / (1/3 sa) = 18 km/sa, dönüş 6 km / 0,5 sa = 12 km/sa. Ortalama sürat = 12 km / (5/6 sa) = 14,4 km/sa = 4 m/s. Hızların ortalaması (18 + 12)/2 = 15 km/sa olurdu; uygulama bunu değil, 14,4'ü gösterir.</p>
    <p><b>Sonuç:</b> Karşı rüzgârlı dönüşte daha uzun süre geçtiği için ortalama yavaş bölüme yaklaşır. Uygulamalar ekranda "ortalama hız" yazsa bile çoğunlukla ortalama sürati gösterir; fizikte ikisini ayırırız.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Deprem dalgaları: iki doğrunun arasındaki süre</h3>
    <p><b>Durum:</b> Bir depremde odaktan aynı anda iki tür dalga çıkar: önce gelen P dalgası ve daha yavaş S dalgası. Yer kabuğunda P dalgası yaklaşık 6 km/s, S dalgası yaklaşık 3,5 km/s süratle yayılır. Kocaeli'deki bir istasyon S dalgasını P dalgasından 10 s sonra kaydediyor.</p>
    <p><b>Kavramla bağ:</b> İki dalganın konum-zaman grafikleri orijinden çıkan, eğimleri farklı iki doğrudur. İstasyonun uzaklığında iki doğru arasındaki yatay fark, varış süreleri arasındaki farktır; uzaklık arttıkça bu fark büyür.</p>
    <p><b>Hesap:</b> Uzaklık d olsun: d/3,5 − d/6 = 10 → d · (6 − 3,5)/21 = 10 → d = 84 km. Kontrol: P dalgası 84/6 = 14 s'de, S dalgası 84/3,5 = 24 s'de gelir; fark 10 s.</p>
    <p><b>Sonuç:</b> Sismologlar birkaç istasyonun ölçtüğü farklardan depremin yerini bulur. Deprem erken uyarı sistemleri de P dalgasının S dalgasından önce gelmesinden yararlanır: uzak bir yerde birkaç saniyelik uyarı süresi kalabilir.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Grafikten harekete: öykü kurucu</h3>
    <div class="hint">Hareket 10 s sürüyor ve 2,5 s'lik dört bölümden oluşuyor. Başlangıç konumunu ve her bölümün hızını seç: konum-zaman grafiği çizilir (turuncu bölüm +x yönünde, mavi bölüm −x yönünde hareket, gri bölüm durma). "Oynat" ile cismin yoldaki hareketini izle ya da "Zaman" sürgüsüyle grafiğin üstünde gez. "Rastgele grafik" öyküyü gizler: önce grafiği kendin anlat, sonra "Öyküyü göster". Görevlerden birini seç, ayarlarını yap ve "Kontrol et".</div>
    <div class="ctrl">
      <label>Başlangıç x₀ <input type="range" id="ghX0" min="-20" max="20" step="5" value="-10"><output id="ghX0o">−10</output> m</label>
      <label>Zaman <input type="range" id="ghT" min="0" max="10" step="0.1" value="0"><output id="ghTo">0</output> s</label>
    </div>
    <div class="ctrl">
      <label>v₁ <input type="range" id="ghV1" min="-4" max="4" step="1" value="2" style="width:110px"><output id="ghV1o">2</output></label>
      <label>v₂ <input type="range" id="ghV2" min="-4" max="4" step="1" value="0" style="width:110px"><output id="ghV2o">0</output></label>
      <label>v₃ <input type="range" id="ghV3" min="-4" max="4" step="1" value="-3" style="width:110px"><output id="ghV3o">−3</output></label>
      <label>v₄ <input type="range" id="ghV4" min="-4" max="4" step="1" value="1" style="width:110px"><output id="ghV4o">1</output></label>
      <span style="font-size:14px">(m/s)</span>
    </div>
    <div class="ctrl"><button id="ghPlay">▶ Oynat</button><button class="alt" id="ghRnd">Rastgele grafik</button><label><input type="checkbox" id="ghStory" checked> Öyküyü göster</label></div>
    <div class="ctrl"><button class="alt" data-gh="0">Görev 1</button><button class="alt" data-gh="1">Görev 2</button><button class="alt" data-gh="2">Görev 3</button><button id="ghCheck">Kontrol et</button></div>
    <div class="svgwrap"><svg id="ghSvg" viewBox="0 0 720 420" role="img" aria-label="Yol üzerindeki cisim ve konum-zaman grafiği"></svg></div>
    <div class="readout" id="ghOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Konum-zaman grafiği ile hareket arasındaki iki yönlü çeviriyi: eğimin işareti yönü, büyüklüğü sürati verir; yatay bölüm durma, işaret değişimi geri dönmedir; grafiğin t eksenini kestiği an cismin referans noktasından geçtiği andır. Görevler, aynı yer değiştirmenin çok farklı hareketlerle elde edilebildiğini ve ortalama hız ile ortalama süratin ancak cisim yön değiştirmediğinde aynı büyüklükte olduğunu gösterir.</div>
  <div class="sim">
    <h3>Yol mu, yer değiştirme mi? Mahalle haritası</h3>
    <div class="hint">Haritada her kare 100 m. Yön düğmeleriyle bir yürüyüş rotası çiz; turuncu çizgi izlediğin yol, mavi ok yer değiştirmen (başlangıçtan bitişe). Yürüyüş süresini sürgüyle seç. Görev: (1) Yol 800 m, yer değiştirme 0 olan bir rota bul. (2) "3-4-5" rotasında yol ile yer değiştirme neden farklı? (3) Yer değiştirmesi 500 m olan en kısa rota hangisi?</div>
    <div class="ctrl"><button data-yd="n">↑ Kuzey</button><button data-yd="s">↓ Güney</button><button data-yd="e">→ Doğu</button><button data-yd="w">← Batı</button><button class="alt" id="ydUndo">Geri al</button><button class="alt" id="ydClr">Temizle</button></div>
    <div class="ctrl"><button class="alt" data-ydp="0">Gidiş-dönüş</button><button class="alt" data-ydp="1">3-4-5 yürüyüşü</button><button class="alt" data-ydp="2">Kare tur</button>
      <label>Süre <input type="range" id="ydT" min="60" max="900" step="30" value="300"><output id="ydTo">300</output> s</label></div>
    <div class="svgwrap"><svg id="ydSvg" viewBox="0 0 720 400" role="img" aria-label="Mahalle haritasında rota, yol ve yer değiştirme"></svg></div>
    <div class="readout" id="ydOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Alınan yolun izlenen bütün parçaların toplamı (skaler), yer değiştirmenin ise yalnız başlangıçtan bitişe çizilen ok (vektörel) olduğunu. Düzlemde yer değiştirme, H4'teki gibi dik bileşenlerden bulunur (300 m doğu + 400 m kuzey → 500 m). Yol her zaman yer değiştirmenin büyüklüğüne eşit ya da ondan büyüktür; bu yüzden ortalama sürat de ortalama hızın büyüklüğüne eşit ya da ondan büyüktür. Kapalı bir turda yer değiştirme ve ortalama hız sıfırdır, ama sürat sıfır değildir.</div>
  <div class="sim">
    <h3>Ortalama sürat tuzağı: iki bölümlü yolculuk</h3>
    <div class="hint">Bir bisikletli yolculuğun iki bölümünü farklı süratlerle gidiyor. "Eşit yol" seçiliyken iki bölüm aynı uzunlukta, "eşit süre" seçiliyken aynı sürede. Alt yolda hayalî bir bisikletli, hızların aritmetik ortalamasıyla sabit gidiyor. "Yarış" ile ikisini aynı anda başlat. Görev: eşit yolda hangisi önce varıyor? Eşit sürede? Süratlerden birini çok küçültünce ortalama sürat neye yaklaşıyor?</div>
    <div class="ctrl">
      <label>Biçim <select id="osMode" style="font:inherit;padding:6px;border-radius:8px"><option value="yol" selected>eşit yol</option><option value="sure">eşit süre</option></select></label>
      <label id="osDL">Her bölüm <input type="range" id="osD" min="1" max="20" step="1" value="3"><output id="osDo">3</output> km</label>
      <label id="osTL" style="display:none">Her bölüm <input type="range" id="osT" min="5" max="60" step="5" value="15"><output id="osTo">15</output> dk</label>
    </div>
    <div class="ctrl">
      <label>1. bölüm <input type="range" id="osV1" min="5" max="40" step="1" value="10"><output id="osV1o">10</output> km/sa</label>
      <label>2. bölüm <input type="range" id="osV2" min="5" max="40" step="1" value="30"><output id="osV2o">30</output> km/sa</label>
    </div>
    <div class="ctrl"><button id="osGo">▶ Yarış</button><button class="alt" id="osReset">Baştan al</button></div>
    <div class="svgwrap"><svg id="osSvg" viewBox="0 0 720 340" role="img" aria-label="İki bölümlü yolculuk, yol ve süre çubukları, sürat ölçeği"></svg></div>
    <div class="readout" id="osOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Ortalama süratin her zaman toplam yol / toplam süre olduğunu. Eşit yollarda bisikletli yavaş bölümde daha uzun süre geçirir; bu yüzden ortalama sürat hızların aritmetik ortalamasından küçüktür ve hayalî bisikletli önce varır. Eşit sürelerde iki bisikletli aynı anda varır: yalnız bu durumda ortalama sürat aritmetik ortalamaya eşittir. Süre çubuğu, ortalamanın neden yavaş bölüme "çekildiğini" gösterir.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Öykü kurucuda v₁ = 4, v₂ = −4, v₃ = 4, v₄ = −4 yap. Alınan yol, yer değiştirme, ortalama hız ve ortalama sürat ne çıkıyor? Grafik kaç kez yön değiştiriyor? &nbsp; 2) Haritada "Kare tur"u seç: yol kaç metre, yer değiştirme kaç metre? Süreyi iki katına çıkarınca hangi sonuç değişmiyor? &nbsp; 3) Ortalama sürat simülasyonunda eşit yol seçiliyken 1. bölümü 5 km/sa yap. 2. bölümü 40 km/sa'e çıkarsan bile ortalama sürat neden 10 km/sa'e ulaşamıyor?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Doğu yönü + seçilen düz bir yolda bir kedi x = +30 m'den x = +80 m'ye koşuyor, sonra geri dönüp x = −20 m'de duruyor. Yer değiştirmesi ve aldığı yol nedir? Referans noktası 30 m doğuya kaydırılsaydı ne değişirdi?</h3>
    <ol class="steps"><li>Yer değiştirme: Δx = x<sub>son</sub> − x<sub>ilk</sub> = (−20) − (+30) = <b>−50 m</b>, yani batıya 50 m.<div class="why">Ara durak (+80 m) yer değiştirmeye girmez; yalnız ilk ve son konum.</div></li><li>Alınan yol: gidiş 80 − 30 = 50 m, dönüş 80 − (−20) = 100 m; toplam <b>150 m</b>.<div class="why">Yol parçaların uzunluklarının toplamıdır, hep pozitiftir. 150 m &gt; |−50 m|: kedi yön değiştirdi.</div></li><li>Yeni referansta konumlar 0, +50 m, −50 m olur; Δx = (−50) − 0 = −50 m, yol yine 150 m.<div class="why">Referansı kaydırmak bütün konumlardan aynı sayıyı çıkarmaktır; farklar değişmez.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Düz bir yolda bir yürüyüşçünün konum-zaman grafiği verilmiştir: 0–5 s arasında x = 0'dan x = 15 m'ye, 5–7 s arasında x = 15 m'de, 7–10 s arasında x = 15 m'den x = 3 m'ye. Her bölümdeki hızı, 0–10 s için ortalama hızı ve ortalama sürati bul.</h3>
    %%T2SVG%%
    <ol class="steps"><li>0–5 s: v = (15 − 0)/(5 − 0) = <b>+3 m/s</b>. 5–7 s: grafik yatay, <b>v = 0</b> (duruyor). 7–10 s: v = (3 − 15)/(10 − 7) = <b>−4 m/s</b> (geri dönüyor, sürati 4 m/s).<div class="why">Her düz bölümün hızı o bölümün eğimidir; alçalan bölümün eğimi negatiftir.</div></li><li>Δx = 3 − 0 = +3 m → v<sub>ort</sub> = 3/10 = <b>+0,3 m/s</b>.</li><li>Yol = 15 + 0 + 12 = 27 m → ortalama sürat = 27/10 = <b>2,7 m/s</b>.<div class="why">Durduğu 2 s de toplam süreye girer. Durma süresini çıkarıp 27/8 hesaplamak tipik bir hatadır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir bisikletli Kartepe'de 6 km'lik bir yokuşu 12 km/sa ile çıkıp aynı yoldan 36 km/sa ile iniyor. Bütün yolculuk için ortalama sürat ve ortalama hız nedir? Çıkışta ve inişte eşit süre (30'ar dk) geçirseydi ortalama sürat ne olurdu?</h3>
    <ol class="steps"><li>Çıkış: 6/12 = 0,5 sa = 30 dk. İniş: 6/36 sa = 10 dk. Toplam: 12 km, 40 dk = 2/3 sa.</li><li>Ortalama sürat = 12 ÷ (2/3) = <b>18 km/sa</b>.<div class="why">(12 + 36)/2 = 24 km/sa yanlış: yollar eşit, süreler değil. Bisikletli zamanının dörtte üçünü yavaş çıkışta geçiriyor.</div></li><li>Ortalama hız: başladığı yere döndü, Δx = 0 → <b>0</b>.</li><li>Eşit sürelerde: 30 dk'da 6 km, 30 dk'da 18 km → 24 km / 1 sa = <b>24 km/sa</b> = (12 + 36)/2.<div class="why">Aritmetik ortalama yalnız eşit sürelerde doğrudur.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Düz bir yolda A aracı x = 0'dan +20 m/s, B aracı x = 300 m'den −10 m/s sabit hızlarla aynı anda harekete başlıyor. Konum-zaman grafiğinden ve hesapla: araçlar ne zaman ve nerede karşılaşır? Aralarındaki uzaklık hangi anlarda 150 m olur?</h3>
    %%O2SVG%%
    <ol class="steps"><li>Her saniye A 20 m ileri, B 10 m geri gidiyor: aradaki 300 m'lik uzaklık her saniye 20 + 10 = 30 m kapanıyor. Karşılaşma 300/30 = <b>10 s</b> sonra; A'nın konumu 20 · 10 = <b>200 m</b> (B: 300 − 10 · 10 = 200 m).<div class="why">Grafikte karşılaşma, iki doğrunun kesişim noktası (10 s; 200 m): aynı anda aynı konum.</div></li><li>Aradaki uzaklık |x<sub>B</sub> − x<sub>A</sub>| = |300 − 30t|. 150 m olması için 300 − 30t = 150 → t = 5 s, ya da 300 − 30t = −150 → t = 15 s.<div class="why">t = 5 s'de A 100 m'de, B 250 m'de (henüz karşılaşmadılar); t = 15 s'de A 300 m'de, B 150 m'de (karşılaşıp geçtiler). Mutlak değerli denklemin iki çözümü (Matematik H7) iki farklı anı verir.</div></li><li>Grafikte: düşey doğrultuda iki doğru arasındaki fark, o andaki uzaklıktır; t = 5 s ve t = 15 s'de bu fark 150 m.</li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir bisikletli yolun ilk yarısını v, ikinci yarısını 3v süratiyle gidiyor ve bütün yoldaki ortalama sürati 30 km/sa oluyor. v kaçtır? Süratler yolun değil sürenin yarılarında olsaydı v ne olurdu? İlk yarıyı 30 km/sa ile giden biri, ortalamasını 60 km/sa yapabilir mi?</h3>
    <ol class="steps"><li>Her yarının uzunluğu d olsun. Süreler d/v ve d/(3v); toplam süre 4d/(3v). Ortalama sürat = 2d ÷ (4d/(3v)) = 6v/4 = 1,5v.<div class="why">d sadeleşir: sonuç yolun uzunluğuna bağlı değil.</div></li><li>1,5v = 30 → <b>v = 20 km/sa</b> (ikinci yarı 60 km/sa). Kontrol: 2 · 20 · 60 / (20 + 60) = 30 ✓.</li><li>Sürenin yarıları: ortalama = (v + 3v)/2 = 2v = 30 → <b>v = 15 km/sa</b>.<div class="why">Aynı iki sürat, eşit yollarda ve eşit sürelerde farklı ortalama verir.</div></li><li>İlk yarı d, 30 km/sa ile d/30 sürer. Bütün yolda (2d) ortalama 60 km/sa için toplam süre 2d/60 = d/30 olmalı; bu süre ilk yarıda tükendi. İkinci yarıyı sıfır sürede gitmek gerekir: <b>imkânsız</b>.<div class="why">Ortalama sürat, zamanın çoğunun geçtiği yavaş bölüme "bağlıdır"; sonradan ne kadar hızlanılırsa hızlanılsın 60'a ulaşılamaz.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Kalkan bir arabanın konum-zaman grafiği giderek dikleşen bir eğridir; grafikten okunan değerler: t = 0'da 0, t = 4 s'de 8 m, t = 6 s'de 18 m. t = 4 s'deki teğet (2 s; 0) ve (6 s; 16 m) noktalarından geçiyor. 0–4 s için ortalama hızı, t = 4 s'deki anlık hızı ve 4–6 s için ortalama hızı bul; arabanın hareketini yorumla.</h3>
    %%F2SVG%%
    <ol class="steps"><li>0–4 s ortalama hız = kirişin eğimi = (8 − 0)/(4 − 0) = <b>2 m/s</b>.</li><li>t = 4 s anlık hız = teğetin eğimi = (16 − 0)/(6 − 2) = <b>4 m/s</b>.<div class="why">Teğet, eğriye o noktada "dokunan" doğrudur; eğimini teğet üzerindeki herhangi iki noktadan hesaplarız, eğri üzerindeki noktalardan değil.</div></li><li>4–6 s ortalama hız = (18 − 8)/(6 − 4) = <b>5 m/s</b>.<div class="why">Ortalama hızlar 2 → 5 m/s artıyor, t = 4 s'deki anlık hız (4 m/s) ilk aralığın ortalamasından büyük: araba hızlanıyor. Bu, eğrinin dikleşmesinin anlamıdır. Hızın nasıl değiştiğinin nicel incelemesi (hız-zaman grafiği) H8'in konusu.</div></li></ol></div>
  <div class="nextbtn"><button class="btn" data-done="6" data-go="7">Kendini sına →</button></div>
</section>
<section class="tab" id="t7" role="tabpanel" aria-labelledby="tab7">
  <h2>Kendini sına</h2>
  <p>12 soru: 4 temel, 5 orta, 3 fen lisesi; ardından 2 açık uçlu soru. Aksi belirtilmedikçe hareket düz bir yol boyuncadır ve doğu (sağ) yönü + alınır. Cevaplarını işaretle ve sonunda kaydet; değerlendirme öğretmenine iletilir.</p>
  <div id="quiz"></div><div class="score" id="scoreBox"></div>
  <div class="nextbtn"><button class="btn" id="quizCheck">Cevapları kaydet</button><button class="btn alt" id="quizReset">Testi temizle</button><button class="btn" data-done="7" data-go="8">Özete geç →</button></div>
</section>
<section class="tab" id="t8" role="tabpanel" aria-labelledby="tab8">
  <h2>Özet ve tuzaklar</h2>
  <div class="summary">
    <div class="card"><b>Referans ve konum</b>Hareket görelidir: konumun bir referans noktasına göre zamanla değişmesi. Referans (x = 0) + pozitif yön + birim = sayı doğrusu. Konum x işaretli bir sayıdır ve referansa bağlıdır.</div>
    <div class="card"><b>Yer değiştirme ve yol</b>Δx = x<sub>son</sub> − x<sub>ilk</sub> (vektörel, işaretli, yalnız ilk ve son konum). Alınan yol: parçaların toplamı (skaler, ≥ 0). Yol ≥ |Δx|; eşitlik yalnız yön değiştirmeden gidişte.</div>
    <div class="card"><b>Konum-zaman grafiği</b>Eğim = hız: yükselen +x, alçalan −x, yatay durma, dik hızlı. Kiriş eğimi ortalama hız, teğet eğimi anlık hız. Dikleşen eğri hızlanma, yatıklaşan yavaşlama. Kesişim = aynı anda aynı konum. Grafik yolun resmi değildir.</div>
    <div class="card"><b>Hız ve sürat</b>v<sub>ort</sub> = Δx/Δt (vektörel); ortalama sürat = yol/Δt (skaler). Anlık sürat = anlık hızın büyüklüğü (göstergenin okuduğu). 1 m/s = 3,6 km/sa. Ortalama sürat ≠ hızların ortalaması (yalnız eşit sürelerde eşit).</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Konum-zaman grafiğini hareketin izlediği yolun resmi sanmak: "grafik yükselip alçaldığına göre cisim tepeye çıkıp inmiş".</li>
    <li>Grafiğin t eksenini kestiği anı "cisim durdu" diye okumak (cisim referanstan geçiyor); yatay bölümü "sabit hızla gidiyor" sanmak (cisim duruyor).</li>
    <li>Ortalama sürati hızların aritmetik ortalaması olarak hesaplamak; durma süresini toplam süreden çıkarmak.</li>
    <li>Yer değiştirme ile alınan yolu, ortalama hız ile ortalama sürati karıştırmak; Δx'i "ilk eksi son" yazıp işareti ters bulmak.</li>
    <li>Grafiğin yüksekliğini hız sanmak (hızı eğim verir) ve iki grafiğin kesiştiği anda hızların eşit olduğunu düşünmek (aynı olan konumdur).</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü</div>Bu hafta hareketi konum-zaman grafiğiyle anlattık ve eğri grafiklerde hızın değiştiğini gördük. Hafta 8: <b>Düzgün doğrusal ve ivmeli hareket</b>. Sabit hızlı hareketi denklemlerle yazacak, H6'da tanımladığımız ivmeyi hareketin içine koyacak ve yeni bir grafik çizeceğiz: <b>hız-zaman grafiği</b>. Bu grafiğin eğimi ivmeyi, altındaki alan yer değiştirmeyi verir. Hazırlık sorusu: Kırmızı ışıkta duran bir otomobil yeşil yanınca hızlanıyor; hız göstergesini her saniye not edip hız-zaman grafiği çizseydin, grafik nasıl görünürdü ve arabanın bu sürede aldığı yolu grafikten nasıl bulabilirdin?</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
for k,v in [('%%FIGA%%',FIGA),('%%FIGB%%',FIGB),('%%T2SVG%%',T2SVG),('%%O2SVG%%',O2SVG),('%%F2SVG%%',F2SVG)]:
    assert SEC.count(k)==1, k
    SEC=SEC.replace(k,v)

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Sürtünmesiz yatay bir rayda duran 4 kg\'lık bir arabaya 12 N\'luk yatay net kuvvet etki ediyor. Arabanın hızı her saniye nasıl değişir?',"o":['3 m/s artar','48 m/s artar','0,33 m/s artar','16 m/s artar'],"a":0,"e":"a = F/m = 12/4 = 3 m/s²: hız her saniye 3 m/s artar. 48 çarpmak, 0,33 oranı ters kurmak, 16 toplamaktır. İvme hızın değişim oranıdır; bu hafta tanımladığımız hız da konumun değişim oranı. Hızlanan bu arabanın konum-zaman grafiği düz bir doğru değil, giderek dikleşen bir eğri olur."},
 {"s":"<span class=\"tag\">2 hafta önce</span> Körfez'de bir tekne düz bir doğrultuda sabit hızla ilerliyor. Pervanenin tekneyi ileri iten kuvveti 2000 N'dur. Suyun ve havanın tekneye uyguladığı toplam direnç kuvveti kaç N'dur?","o":['2000 N','0 N','4000 N','2000 N\'dan biraz küçük; yoksa tekne ilerlemezdi'],"a":0,"e":"Sabit hız = denge: net kuvvet sıfır, direnç itmeye eşit, 2000 N. \"Hareket yönünde biraz fazla kuvvet olmalı\" düşüncesi H5-H6'nın tuzağıdır: fazla kuvvet tekneyi hızlandırırdı. Bu teknenin konum-zaman grafiği eğik, düz bir doğrudur: eşit sürelerde eşit yer değiştirme."},
 {"s":'<span class="tag">4 hafta önce</span> Bir yürüyüşçü düz bir yolda 7 km doğuya, sonra aynı yoldan 3 km batıya yürüyor. Doğu + alınırsa yer değiştirmesi ve aldığı yol nedir?',"o":['+4 km; 10 km','+10 km; 4 km','−4 km; 10 km','+4 km; 4 km'],"a":0,"e":"Aynı doğrultudaki vektörler işaretle toplanır (H3): +7 + (−3) = +4 km, yani doğuya 4 km. Alınan yol skalerdir: 7 + 3 = 10 km. Bu hafta bunu Δx = x_son − x_ilk ile yazıyoruz: yürüyüşçü 0'dan başlarsa +7 km'ye gidip +4 km'de durur."}]

QUIZ_L=[
 {"tag":'bağlam',"s":"İzmit'te raylı sistemle giden bir tramvayda bir yolcu koltuğunda oturuyor. Bu yolcu için hangisi doğrudur?","o":['Tramvaya göre durgun, yola göre hareketlidir','Her referans noktasına göre hareketlidir','Her referans noktasına göre durgundur','Yola göre durgun, tramvaya göre ise hareket hâlindedir'],"a":0,"e":"Hareket görelidir: yolcu ile tramvay arasındaki uzaklık değişmez (tramvaya göre durgun), yolcunun yoldaki duraklara göre konumu değişir (yola göre hareketli). \"Her referansa göre\" yargıları referans kavramını yok sayar; son seçenek referansları ters çevirir."},
 {"s":"Bir cisim x = +40 m'den x = +70 m'ye gidiyor, sonra geri dönüp x = −10 m'de duruyor. Yer değiştirmesi ve aldığı yol nedir?","o":['Δx = −50 m; yol = 110 m','Δx = +50 m; yol = 110 m','Δx = −50 m; yol = 50 m','Δx = −110 m; yol = 110 m'],"a":0,"e":"Δx = x_son − x_ilk = −10 − 40 = −50 m (batıya 50 m). Yol: 30 m gidiş + 80 m dönüş = 110 m. +50 \"ilk eksi son\" yazmak; yol = 50 yolu yer değiştirmeyle karıştırmak; −110 ise yolu işaretli yazmaktır."},
 {"s":"Bir cismin konum-zaman grafiği 3 s ile 7 s arasında, x = +5 m hizasında t eksenine paralel (yatay) bir doğru parçasıdır. Bu aralıkta cisim için hangisi doğrudur?","o":['x = +5 m konumunda durmaktadır','Sıfırdan farklı sabit bir hızla ilerlemektedir','Referans noktasından geçmektedir','Yatay ve düz bir yolda ilerlemektedir'],"a":0,"e":"Yatay doğru: konum değişmiyor, hız sıfır, cisim duruyor. Sabit ve sıfırdan farklı hız eğik bir doğru verir. Referanstan geçiş, grafiğin t eksenini kestiği andır (x = 0). \"Yatay yol\" grafiği yolun resmi sanmaktır."},
 {"s":"Hız ve sürat ile ilgili hangisi doğrudur?","o":['Hız vektörel, sürat skaler bir niceliktir','Sürat negatif değer alabilir, hız alamaz','Ortalama sürat her zaman ortalama hızın büyüklüğüne eşittir','Araçtaki hız göstergesi hızın hem büyüklüğünü hem yönünü gösterir'],"a":0,"e":"Hız yön içerir (işaretli), sürat yalnız büyüklüktür ve negatif olmaz; ikinci seçenek tam tersidir. Ortalama sürat yalnız yön değişmeyen harekette ortalama hızın büyüklüğüne eşittir. Gösterge yönü göstermez: sürati ölçer."},
 {"s":"Bir cismin konum-zaman grafiği, t = 0'da x = 20 m'den başlayıp t = 5 s'de x = −10 m'ye inen düz bir doğrudur. Cismin hızı kaç m/s'dir?"+Q5SVG,"o":['−6 m/s','+6 m/s','−2 m/s','≈ −0,17 m/s'],"a":0,"e":"v = Δx/Δt = (−10 − 20)/(5 − 0) = −30/5 = −6 m/s: cisim −x yönünde, 6 m/s süratle gidiyor. +6 işareti unutmak; −2 yalnız son konumu süreye bölmek (−10/5); −0,17 oranı ters kurmaktır (Δt/Δx)."},
 {"tag":'bağlam',"s":"İzmit'te bir spor sahasındaki 400 m'lik koşu pistinde bir öğrenci, başladığı noktadan 2 tam tur koşup aynı noktada 160 s'de duruyor. Bu koşu için ortalama sürat ve ortalama hızın büyüklüğü sırasıyla nedir?","o":['5 m/s ve 0','0 ve 5 m/s','2,5 m/s ve 2,5 m/s','5 m/s ve 5 m/s'],"a":0,"e":"Yol 2 · 400 = 800 m → ortalama sürat 800/160 = 5 m/s. Öğrenci başladığı yere döndü: Δx = 0 → ortalama hız 0. İkinci seçenek ikisini karıştırmak; 2,5 tek tur almak; 5 ve 5 ise yer değiştirmeyi yol saymaktır."},
 {"tag":'bağlam',"s":"Kocaeli'de sahil yolunda iki bisikletli 12 km'lik aynı yolu gidiyor. K yolun ilk yarısını 20 km/sa, ikinci yarısını 30 km/sa süratle; L ise toplam süresinin ilk yarısında 20 km/sa, ikinci yarısında 30 km/sa süratle gidiyor. Buna göre hangisi doğrudur?","o":['L önce varır; ortalama süratler K için 24, L için 25 km/sa','K önce varır; ortalama süratler K için 25, L için 24 km/sa','Aynı anda varırlar; ikisinin de ortalama sürati 25 km/sa','Aynı anda varırlar; ikisinin de ortalama sürati 24 km/sa'],"a":0,"e":"K: süreler 6/20 = 0,3 sa ve 6/30 = 0,2 sa, toplam 0,5 sa → 12/0,5 = 24 km/sa. L: iki bölümün süresi eşittir (t): yollar 20t ve 30t, 50t = 12 → t = 0,24 sa; toplam 0,48 sa → 12/0,48 = 25 km/sa. Süratlerin aritmetik ortalaması yalnız süreler eşitken doğrudur. K yavaş bölümde daha uzun kaldığı için ortalaması 25'in altında kalır; L 0,02 sa (1,2 dk) önce varır."},
 {"s":"Aynı referansa göre çizilmiş konum-zaman grafiğinde K aracının doğrusu (0 s; 0) ve (12 s; 48 m), L aracının doğrusu (0 s; 20 m) ve (12 s; 44 m) noktalarından geçiyor; iki doğru t = 10 s'de x = 40 m'de kesişiyor. Bu kesişim neyi gösterir?"+Q8SVG,"o":['t = 10 s\'de K ile L aynı anda aynı konumdadır','t = 10 s\'de K ile L\'nin hızları eşittir','t = 10 s\'de K ile L durmaktadır','t = 10 s\'de K ile L referans noktasındadır'],"a":0,"e":"Kesişim noktası iki aracın aynı anda aynı konumda (x = 40 m) olduğunu gösterir: K arkadan gelip L'ye yetişiyor. Hızlar eğimlerdir: v_K = 48/12 = 4 m/s, v_L = 24/12 = 2 m/s; eşit değil. Durma yatay doğru, referans x = 0 demektir."},
 {"s":"Bir cismin konum-zaman grafiği, +x yönünde yükselen ve giderek dikleşen (eğimi artan) bir eğridir. Bu cismin hareketi için hangisi doğrudur?"+Q9SVG,"o":['Cisim +x yönünde giderek hızlanmaktadır','Cisim +x yönünde giderek yavaşlamaktadır','Cisim bir yokuştan yukarı doğru tırmanmaktadır','Cismin hızı sabittir, çünkü konumu sürekli artmaktadır'],"a":0,"e":"Anlık hız teğetin eğimidir; eğim büyüdükçe sürat artar: cisim +x yönünde hızlanıyor. Yavaşlayan cismin grafiği yatıklaşırdı. \"Yokuş\" grafiği yolun resmi sanmaktır. Sabit hız düz doğru verir; konumun artması yalnız yönün + olduğunu söyler."},
 {"s":"Bir sürücü yolun ilk yarısını v, ikinci yarısını 2v süratiyle gidiyor ve bütün yolculuktaki ortalama sürati 40 km/sa oluyor. v kaç km/sa'tir?","o":['30 km/sa','≈ 26,7 km/sa','20 km/sa','40 km/sa'],"a":0,"e":"Yarılar d olsun: süreler d/v ve d/(2v), toplam 3d/(2v). Ortalama = 2d ÷ (3d/(2v)) = 4v/3 = 40 → v = 30 km/sa (ikinci yarı 60). Kontrol: 2 · 30 · 60/90 = 40 ✓. ≈ 26,7 aritmetik ortalamayı (v + 2v)/2 = 40 kabul etmek; 20 ortalamayı ikiye bölmek; 40 ise ortalama sürati ilk yarının sürati sanmaktır."},
 {"s":"Bir cismin konum-zaman grafiği üç düz bölümden oluşuyor: 0–2 s arasında x = 0'dan x = 8 m'ye, 2–4 s arasında x = 8 m'de, 4–8 s arasında x = 8 m'den x = −8 m'ye. 0–8 s için ortalama sürat ve ortalama hız sırasıyla nedir?"+Q11SVG,"o":['3 m/s ve −1 m/s','1 m/s ve −1 m/s','−1 m/s ve 3 m/s','4 m/s ve ≈ −1,33 m/s'],"a":0,"e":"Yol = 8 + 0 + 16 = 24 m → ortalama sürat 24/8 = 3 m/s. Δx = −8 − 0 = −8 m → ortalama hız −8/8 = −1 m/s. 1 m/s yolu |Δx| sanmak; üçüncü seçenek sırayı karıştırmak; 4 ve −1,33 durma süresini (2 s) toplam süreden çıkarmaktır: durduğu süre de hareket süresine dahildir."},
 {"tag":'bağlam',"s":'<b>Bilgi:</b> Bir depremde P ve S dalgaları odaktan aynı anda çıkar; yer kabuğunda P dalgası yaklaşık 6 km/s, S dalgası yaklaşık 3,5 km/s süratle yayılır.<br>Odaktan 42 km uzaktaki bir istasyon P dalgasını algılar algılamaz bir uyarı gönderiyor; uyarı odaktan 105 km uzaktaki bir şehre anında ulaşıyor. Şehirdekiler S dalgası gelmeden kaç saniye önce uyarılır?',"o":['23 s','30 s','12,5 s','5 s'],"a":0,"e":"P dalgası istasyona 42/6 = 7 s'de ulaşır; uyarı bu anda gider. S dalgası şehre 105/3,5 = 30 s'de ulaşır. Uyarı süresi 30 − 7 = 23 s. 30 s, P dalgasının istasyona varış süresini unutmaktır; 12,5 s şehrin kendi P-S farkıdır (30 − 105/6), oysa uyarı şehre P dalgasından önce istasyondan gelir; 5 s istasyondaki P-S farkıdır (42/3,5 − 42/6)."},
 {"open":True,"s":"Bir sürücü bir şehirden ötekine gidişte 60 km/sa, aynı yoldan dönüşte 40 km/sa süratle gidiyor ve \"Bütün yolculukta ortalama süratim 50 km/sa oldu.\" diyor. (a) Yol uzunluğunu kendin seçerek (örneğin 120 km) bu iddiayı hesapla değerlendir. (b) Hangi koşulda 50 km/sa doğru olurdu? (c) Bütün yolculuk için ortalama hız nedir? Nedenini açıkla.","ans":"(a) 120 km için gidiş 120/60 = 2 sa, dönüş 120/40 = 3 sa; toplam 240 km, 5 sa → ortalama sürat 240/5 = 48 km/sa. İddia yanlış: ortalama sürat toplam yol / toplam süredir, hızların aritmetik ortalaması değildir. Sürücü yavaş dönüşte daha uzun süre geçirdiği için ortalama 50'nin altında kalır; sonuç yol uzunluğuna bağlı değildir. (b) Sürücü iki süratle eşit süre gitseydi (örneğin 1'er saat) ortalama sürat (60 + 40)/2 = 50 km/sa olurdu. (c) Sürücü başladığı yere döndü; yer değiştirme sıfır olduğu için ortalama hız sıfırdır.","e":"Ölçüt: 48 km/sa sonucu ve toplam yol / toplam süre gerekçesi; eşit süre koşulu; ortalama hızın sıfır olması ve yer değiştirmeyle gerekçelendirilmesi. Farklı bir yol uzunluğu seçilip aynı sonuca ulaşılması da tam puan."},
 {"open":True,"s":"Bir öğrencinin evden markete yürüyüşünün konum-zaman grafiği (ev x = 0, market yönü +): 0–200 s arasında x = 0'dan x = 400 m'ye düz bir doğru, 200–300 s arasında x = 400 m'de yatay, 300–400 s arasında x = 400 m'den x = 100 m'ye düz bir doğru. (a) Grafiğin anlattığı öyküyü yaz. (b) Her bölümdeki hızı m/s olarak bul. (c) 0–400 s için alınan yolu, yer değiştirmeyi, ortalama sürati ve ortalama hızı hesapla."+O14SVG,"ans":"(a) Öğrenci evden çıkıp sabit hızla markete doğru 400 m yürüyor, 100 s orada (x = 400 m'de) bekliyor, sonra evine doğru daha hızlı geri dönüyor ve evine 100 m kala (x = 100 m'de) 400. saniyede duruyor (hareketin sonu). (b) 0–200 s: 400/200 = +2 m/s; 200–300 s: 0 (duruyor); 300–400 s: (100 − 400)/100 = −3 m/s (eve doğru, sürati 3 m/s). (c) Yol = 400 + 300 = 700 m; Δx = 100 − 0 = +100 m; ortalama sürat = 700/400 = 1,75 m/s; ortalama hız = 100/400 = +0,25 m/s (market yönünde).","e":"Ölçüt: öyküde başlangıç, yön, bekleme ve geri dönüşün doğru okunması; +2, 0, −3 m/s; 700 m, +100 m, 1,75 m/s, +0,25 m/s; bekleme süresinin toplam süreye katılması."}]

# ---------- test yapı kontrolleri ----------
strip=lambda h:re.sub(r'<[^>]+>','',re.sub(r'<svg[\s\S]*?</svg>','',h))
mc=[q for q in QUIZ_L if not q.get('open')]
assert len(mc)==12 and len(QUIZ_L)==14 and len(MINI_L)==3
assert sum(1 for q in QUIZ_L if q.get('tag')=='bağlam')>=3
assert all(q['a']==0 and len(q['o'])==4 and len(set(q['o']))==4 for q in mc+MINI_L)
longest=sum(1 for q in mc if len(strip(q['o'][0]))>=max(len(strip(o)) for o in q['o'][1:]))
assert longest<=4, longest
ALL=SEC+J(QUIZ_L)+J(MINI_L)
QTXT=J(QUIZ_L)
assert 'hız-zaman' not in QTXT and 'hız–zaman' not in QTXT and 'ivme' not in QTXT and 'altındaki alan' not in QTXT   # H8 teste girmez
assert 'm/s²' not in QTXT and 'g = 10' not in ALL
assert 'Ali' not in ALL and 'Han' not in ALL.replace('Hangi','').replace('hangi','')
for q in QUIZ_L:   # şekilli sorular şekilsiz de anlaşılır olmalı: sayılar metinde
    if '<svg' in q['s']: assert len(strip(q['s']))>80 and ('yatay' in q['s'] or re.search(r'\d',strip(q['s'])) or 'dikleşen' in q['s'])
print('doğru seçeneğin en uzun (ya da eşit) olduğu ÇS sayısı:',longest)

MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- yardımcılar --- */
function fmtN(v){if(Math.abs(v)<1e-9)v=0;if(Number.isInteger(v))return String(v).replace('-','−');const r=Math.round(v*100)/100;if(Number.isInteger(r))return String(r).replace('-','−');return r.toString().replace('.',',').replace('-','−');}
function f1(v){return fmtN(Math.round(v*10)/10);}
function f2(v){return fmtN(Math.round(v*100)/100);}
function sgn(v){return (v>0?'+':'')+fmtN(v);}
function arrow(svg,x1,y1,x2,y2,col,w,dash){const L=Math.hypot(x2-x1,y2-y1);if(L<1){svg.appendChild(el('circle',{cx:x1,cy:y1,r:5,fill:col}));return;}const ux=(x2-x1)/L,uy=(y2-y1)/L,hl=Math.min(14,L*0.5);const bx=x2-ux*hl,by=y2-uy*hl;svg.appendChild(el('line',{x1,y1,x2:bx,y2:by,stroke:col,'stroke-width':w||4,'stroke-linecap':'round','stroke-dasharray':dash||'none'}));svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(bx-uy*hl*0.5)+' '+(by+ux*hl*0.5)+' L'+(bx+uy*hl*0.5)+' '+(by-ux*hl*0.5)+' Z',fill:col}));}
function tx(svg,p,t,c,opt){const H=(opt&&opt.H)||400;const o=Object.assign({x:Math.max(6,Math.min(p[0],714)),y:Math.max(16,Math.min(p[1],H-6)),'font-size':(opt&&opt.fs)||'17','font-weight':'700',fill:c},opt&&opt.a?{'text-anchor':opt.a}:{});svg.appendChild(el('text',o,t));}
function grid(svg,o){const X=v=>o.L+(v-o.x0)/(o.x1-o.x0)*(o.R-o.L),Y=v=>o.B-(v-o.y0)/(o.y1-o.y0)*(o.B-o.T);const ink=css('--ink'),i2=css('--ink2'),ln=css('--line');
  const nx=Math.round((o.x1-o.x0)/o.sx),ny=Math.round((o.y1-o.y0)/o.sy);
  for(let i=0;i<=nx;i++){const v=o.x0+i*o.sx;svg.appendChild(el('line',{x1:X(v),y1:o.T,x2:X(v),y2:o.B,stroke:ln}));if(!o.lx||i%o.lx===0)svg.appendChild(el('text',{x:X(v),y:o.B+16,'text-anchor':'middle','font-size':'12',fill:i2},fmtN(v)));}
  for(let i=0;i<=ny;i++){const v=o.y0+i*o.sy;svg.appendChild(el('line',{x1:o.L,y1:Y(v),x2:o.R,y2:Y(v),stroke:ln}));if(!o.ly||i%o.ly===0)svg.appendChild(el('text',{x:o.L-6,y:Y(v)+4,'text-anchor':'end','font-size':'12',fill:i2},fmtN(v)));}
  const y0=(o.y0<=0&&o.y1>=0)?Y(0):o.B;svg.appendChild(el('line',{x1:o.L,y1:y0,x2:o.R,y2:y0,stroke:ink,'stroke-width':1.6}));svg.appendChild(el('line',{x1:o.L,y1:o.B,x2:o.L,y2:o.T,stroke:ink,'stroke-width':1.6}));
  if(o.xl)svg.appendChild(el('text',{x:o.R,y:o.B+32,'text-anchor':'end','font-size':'13',fill:i2},o.xl));if(o.yl)svg.appendChild(el('text',{x:o.L+6,y:o.T-8,'font-size':'13',fill:i2},o.yl));
  return {X,Y};}
function clip(svg,id,o){const d=el('defs',{}),c=el('clipPath',{id});c.appendChild(el('rect',{x:o.L,y:o.T,width:o.R-o.L,height:o.B-o.T}));d.appendChild(c);svg.appendChild(d);const g=el('g',{'clip-path':'url(#'+id+')'});svg.appendChild(g);return g;}

/* --- Hareket kaydedici --- */
const HKL=[{ad:'Ev',w:10},{ad:'Durak',w:50},{ad:'Fırın',w:90}];
const HKP=[[[0,10],[10,90]],[[0,10],[5,60],[6,60],[10,20]],[[0,10],[4,50],[7,50],[10,80]]];
let HK={smp:[[0,10]],run:false,raf:0,last:0,msg:''};
const hkP=w=>40+w*6.4;
function hkSg(){return $('#hkDir').value==='w'?-1:1;}
function hkR(){return HKL[+$('#hkRef').value].w;}
function hkX(w){const v=hkSg()*(w-hkR());return Math.abs(v)<1e-9?0:v;}
function hkT(){return HK.smp[HK.smp.length-1][0];}
function hkStop(){HK.run=false;cancelAnimationFrame(HK.raf);$('#hkGo').textContent='● Kaydı başlat';}
function hkClear(){hkStop();HK.msg='';HK.smp=[[0,+$('#hkPos').value]];hkDraw();}
function hkPos(w){$('#hkPos').value=w;if(HK.smp.length===1&&!HK.run)HK.smp=[[0,+$('#hkPos').value]];hkDraw();}
function hkStep(){hkStop();const t0=hkT();if(t0>=10-1e-9){HK.msg='Kayıt dolu (10 s). Yeni kayıt için "Temizle".';hkDraw();return;}
  const w0=HK.smp[HK.smp.length-1][1],w1=+$('#hkPos').value,t1=Math.min(10,t0+1);for(let i=1;i<=10;i++)HK.smp.push([t0+(t1-t0)*i/10,w0+(w1-w0)*i/10]);HK.msg='';hkDraw();}
function hkPreset(k){hkStop();const P=HKP[k];HK.smp=[];for(let i=0;i<=100;i++){const t=i/10;let j=0;while(j<P.length-2&&t>P[j+1][0]+1e-9)j++;const a=P[j],b=P[j+1];HK.smp.push([t,a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])]);}
  $('#hkPos').value=P[P.length-1][1];HK.msg='';hkDraw();}
function hkLoop(ts){if(!HK.run)return;const dt=Math.min(0.05,Math.max(0,(ts-HK.last)/1000));HK.last=ts;const t=Math.min(10,hkT()+dt);if(t>hkT()+1e-9)HK.smp.push([t,+$('#hkPos').value]);
  if(t>=10-1e-9){hkStop();hkDraw();return;}hkDraw();HK.raf=requestAnimationFrame(hkLoop);}
function hkDraw(){const svg=$('#hkSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),sk=css('--sky'),pp=css('--paper');
  const ref=hkR(),sg=hkSg(),wNow=+$('#hkPos').value;$('#hkPoso').value=fmtN(hkX(wNow));
  svg.appendChild(el('rect',{x:20,y:54,width:680,height:32,rx:6,fill:ln}));for(let x=34;x<700;x+=40)svg.appendChild(el('rect',{x,y:68,width:20,height:4,fill:pp}));
  HKL.forEach(L=>{const px=hkP(L.w);svg.appendChild(el('rect',{x:px-13,y:18,width:26,height:18,rx:3,fill:sk,stroke:nv}));svg.appendChild(el('path',{d:'M'+(px-16)+' 19 L'+px+' 7 L'+(px+16)+' 19 Z',fill:nv}));svg.appendChild(el('text',{x:px+20,y:32,'font-size':'13',fill:i2},L.ad));});
  for(let w=0;w<=100;w+=10){const px=hkP(w),r=w===ref;svg.appendChild(el('line',{x1:px,y1:86,x2:px,y2:94,stroke:ink}));svg.appendChild(el('text',{x:px,y:108,'text-anchor':'middle','font-size':'12',fill:r?bad:i2,'font-weight':r?'700':'400'},fmtN(hkX(w))));}
  const rp=hkP(ref);svg.appendChild(el('line',{x1:rp,y1:40,x2:rp,y2:94,stroke:bad,'stroke-width':2,'stroke-dasharray':'4 3'}));svg.appendChild(el('text',{x:rp,y:124,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:bad},'referans (x = 0)'));
  arrow(svg,sg>0?640:80,124,sg>0?700:20,124,ink,2);tx(svg,[sg>0?634:86,129],'+x',ink,{H:420,fs:'14',a:sg>0?'end':'start'});
  const w0=HK.smp[0][1],wl=HK.smp.length>1?HK.smp[HK.smp.length-1][1]:wNow;
  svg.appendChild(el('circle',{cx:hkP(w0),cy:70,r:7,fill:'none',stroke:ok,'stroke-width':2.5}));
  if(Math.abs(wl-w0)>0.5)arrow(svg,hkP(w0),46,hkP(wl),46,gd,3);
  svg.appendChild(el('circle',{cx:hkP(wNow),cy:70,r:11,fill:nv,stroke:pp,'stroke-width':2}));
  const ymin=Math.min(hkX(0),hkX(100)),o={x0:0,x1:10,sx:1,y0:ymin,y1:ymin+100,sy:20,L:70,R:700,T:160,B:380,xl:'zaman t (s) →',yl:'konum x (m) ↑'};const G=grid(svg,o);
  svg.appendChild(el('polyline',{points:HK.smp.map(p=>G.X(p[0]).toFixed(1)+','+G.Y(hkX(p[1])).toFixed(1)).join(' '),fill:'none',stroke:nv,'stroke-width':3,'stroke-linejoin':'round'}));
  const tl=hkT();svg.appendChild(el('circle',{cx:G.X(tl),cy:G.Y(hkX(wl)),r:6,fill:gd}));
  let yol=0;for(let i=1;i<HK.smp.length;i++)yol+=Math.abs(HK.smp[i][1]-HK.smp[i-1][1]);const D=hkX(wl)-hkX(w0);
  let h=(HK.msg?'<b>'+HK.msg+'</b><br>':'')+'t = '+f1(tl)+' s · x<sub>ilk</sub> = '+fmtN(hkX(w0))+' m · x<sub>son</sub> = '+f1(hkX(wl))+' m · <b>Δx = '+sgn(Math.round(D*10)/10)+' m</b> · <b>yol = '+f1(yol)+' m</b>';
  if(tl>0.05){h+='<br><span style="font-size:15px">Ortalama hız = Δx/Δt = '+f1(D)+' / '+f1(tl)+' = <b>'+f2(D/tl)+' m/s</b> · ortalama sürat = yol/Δt = '+f1(yol)+' / '+f1(tl)+' = <b>'+f2(yol/tl)+' m/s</b><br>';
    h+=(yol>Math.abs(D)+0.6?'Yön değiştirdin: yol &gt; |Δx|, bu yüzden ortalama sürat &gt; |ortalama hız|.':'Yön değiştirmedin: yol = |Δx| ve ortalama sürat = |ortalama hız|.')+' Referansı ya da pozitif yönü değiştir: konumlar değişir, yol ve sürat değişmez.</span>';}
  else h+='<br><span style="font-size:15px">Başlangıç konumunu seç, sonra kaydı başlat. Grafikte yatay eksen zaman, düşey eksen konum.</span>';
  $('#hkOut').innerHTML=h;}
$('#hkPos').addEventListener('input',()=>hkPos(+$('#hkPos').value));
['#hkRef','#hkDir'].forEach(s=>{$(s).addEventListener('change',hkDraw);$(s).addEventListener('input',hkDraw);});
$('#hkGo').onclick=()=>{if(HK.run){hkStop();hkDraw();return;}if(hkT()>=10-1e-9)hkClear();
  if(!motionOn()){HK.msg='Animasyonlar kapalı: konumu kaydırıp "+1 s kaydet" ile adım adım kaydet.';hkDraw();return;}
  HK.msg='';HK.run=true;$('#hkGo').textContent='⏸ Kaydı durdur';HK.last=performance.now();HK.raf=requestAnimationFrame(hkLoop);};
$('#hkStepB').onclick=hkStep;$('#hkClr').onclick=hkClear;
$$('[data-hkp]').forEach(b=>b.onclick=()=>hkPreset(+b.dataset.hkp));
(function(){const svg=$('#hkSvg');let drag=false;const mv=e=>{const r=svg.getBoundingClientRect();const x=(e.clientX-r.left)*720/r.width;hkPos(Math.max(0,Math.min(100,Math.round((x-40)/6.4))));};
  svg.addEventListener('pointerdown',e=>{const r=svg.getBoundingClientRect(),y=(e.clientY-r.top)*420/r.height;if(y<115){drag=true;try{svg.setPointerCapture(e.pointerId);}catch(_){}mv(e);}});
  svg.addEventListener('pointermove',e=>{if(drag)mv(e);});['pointerup','pointercancel'].forEach(k=>svg.addEventListener(k,()=>{drag=false;}));})();

/* --- Kiriş ve teğet --- */
function ktX(t){if(t<=4)return 1.5*t*t;if(t<=7)return 24+12*(t-4);const u=t-7;return 60+12*u-2*u*u;}
function ktV(t){if(t<=4)return 3*t;if(t<=7)return 12;return 12-4*(t-7);}
let KT={run:false,raf:0,last:0,dv:4};
function ktStop(){KT.run=false;cancelAnimationFrame(KT.raf);$('#ktShrink').textContent='Δt → 0 (kirişi daralt)';}
function ktDraw(){const t1=+$('#ktT1').value,dts=KT.run?KT.dv:+$('#ktDt').value;$('#ktT1o').value=fmtN(t1);$('#ktDto').value=fmtN(dts);const t2=Math.min(10,t1+dts),dt=t2-t1;
  const x1=ktX(t1),x2=ktX(t2),vo=(x2-x1)/dt,v=ktV(t1);
  const svg=$('#ktSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),pp=css('--paper'),sk=css('--sky'),bad=css('--bad');
  const o={x0:0,x1:10,sx:1,y0:0,y1:80,sy:10,L:60,R:700,T:30,B:320,xl:'zaman t (s) →',yl:'konum x (m) ↑'};const G=grid(svg,o);
  [[0,4,'hızlanıyor'],[4,7,'sabit hız'],[7,10,'yavaşlıyor']].forEach(([a,b,s],i)=>{svg.appendChild(el('rect',{x:G.X(a),y:o.T,width:G.X(b)-G.X(a),height:o.B-o.T,fill:i%2?sk:'none',opacity:.35}));svg.appendChild(el('text',{x:i?(G.X(a)+G.X(b))/2:G.X(3.3),y:o.B-8,'text-anchor':'middle','font-size':'12',fill:i2},s));});
  const g=clip(svg,'ktCp',o);
  const P=[];for(let i=0;i<=200;i++){const t=i/20;P.push(G.X(t).toFixed(1)+','+G.Y(ktX(t)).toFixed(1));}
  g.appendChild(el('polyline',{points:P.join(' '),fill:'none',stroke:nv,'stroke-width':3.5}));
  if($('#ktTan').checked){const a=Math.max(0,t1-2.5),b=Math.min(10,t1+2.5);g.appendChild(el('line',{x1:G.X(a),y1:G.Y(x1+v*(a-t1)),x2:G.X(b),y2:G.Y(x1+v*(b-t1)),stroke:ok,'stroke-width':2.5,'stroke-dasharray':'7 5'}));}
  const a=Math.max(0,t1-1.5),b=Math.min(10,t2+1.5);g.appendChild(el('line',{x1:G.X(a),y1:G.Y(x1+vo*(a-t1)),x2:G.X(b),y2:G.Y(x1+vo*(b-t1)),stroke:gd,'stroke-width':3}));
  [[t1,x1,'t₁'],[t2,x2,'t₂']].forEach(([t,x,s],i)=>{svg.appendChild(el('circle',{cx:G.X(t),cy:G.Y(x),r:6,fill:gd,stroke:pp,'stroke-width':2}));svg.appendChild(el('text',{x:G.X(t)+(i?8:-8),y:G.Y(x)-10,'text-anchor':i?'start':'end','font-size':'14','font-weight':'700',fill:ink},s));});
  /* hız göstergesi */
  const cx=170,cy=110,R=52,kmh=v*3.6;svg.appendChild(el('rect',{x:cx-R-14,y:cy-R-16,width:2*R+28,height:R+44,rx:10,fill:pp,stroke:i2}));
  svg.appendChild(el('path',{d:'M'+(cx-R)+' '+cy+' A'+R+' '+R+' 0 0 1 '+(cx+R)+' '+cy,fill:'none',stroke:i2,'stroke-width':3}));
  for(let k=0;k<=50;k+=10){const an=Math.PI*(1-k/50);svg.appendChild(el('line',{x1:cx+(R-8)*Math.cos(an),y1:cy-(R-8)*Math.sin(an),x2:cx+R*Math.cos(an),y2:cy-R*Math.sin(an),stroke:ink}));svg.appendChild(el('text',{x:cx+(R-18)*Math.cos(an),y:cy-(R-18)*Math.sin(an)+4,'text-anchor':'middle','font-size':'10',fill:i2},k));}
  const an=Math.PI*(1-Math.min(kmh,50)/50);svg.appendChild(el('line',{x1:cx,y1:cy,x2:cx+(R-12)*Math.cos(an),y2:cy-(R-12)*Math.sin(an),stroke:bad,'stroke-width':3,'stroke-linecap':'round'}));
  svg.appendChild(el('text',{x:cx,y:cy+20,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ink},f1(kmh)+' km/sa (t₁)'));
  let h='t₁ = '+fmtN(t1)+' s → x₁ = '+f2(x1)+' m · t₂ = '+f2(t2)+' s → x₂ = '+f2(x2)+' m<br>Ortalama hız [t₁, t₂] = Δx/Δt = ('+f2(x2)+' − '+f2(x1)+') / '+f2(dt)+' = <b style="color:var(--gold)">'+f2(vo)+' m/s</b> (kirişin eğimi)<br>Anlık hız (t₁) = <b style="color:var(--ok)">'+f2(v)+' m/s</b> = '+f1(kmh)+' km/sa (teğetin eğimi; göstergenin okuduğu)<br><span style="font-size:15px">';
  if(t1>=4&&t2<=7)h+='İki an da sabit hızlı bölümde: grafik düz bir doğru, kiriş ile teğet çakışıyor; ortalama hız = anlık hız, Δt ne olursa olsun.';
  else if(Math.abs(vo-v)<0.31)h+='Δt çok küçük: ortalama hız anlık hıza neredeyse eşit; kiriş teğetle örtüşüyor.';
  else h+='Kiriş ile teğet farklı: '+(vo>v?'aralıkta araç hızlanıyor, ortalama hız t₁ anındaki hızdan büyük.':'aralıkta araç yavaşlıyor, ortalama hız t₁ anındaki hızdan küçük.')+' Δt\'yi küçült ve farkın kapandığını izle.';
  $('#ktOut').innerHTML=h+'</span>';}
function ktLoop(ts){if(!KT.run)return;const d=Math.min(0.05,Math.max(0,(ts-KT.last)/1000));KT.last=ts;KT.dv=Math.max(0.1,KT.dv-d*2.5);$('#ktDt').value=KT.dv;ktDraw();if(KT.dv<=0.1+1e-9){ktStop();$('#ktDt').value=0.1;ktDraw();return;}KT.raf=requestAnimationFrame(ktLoop);}
$('#ktShrink').onclick=()=>{if(KT.run){ktStop();return;}if(!motionOn()){$('#ktDt').value=0.1;ktDraw();return;}KT.dv=+$('#ktDt').value;KT.run=true;$('#ktShrink').textContent='⏸ Durdur';KT.last=performance.now();KT.raf=requestAnimationFrame(ktLoop);};
$('#ktReset').onclick=()=>{ktStop();$('#ktDt').value=4;ktDraw();};
['#ktT1','#ktDt'].forEach(s=>$(s).addEventListener('input',()=>{ktStop();ktDraw();}));$('#ktTan').addEventListener('change',ktDraw);

/* --- Öykü kurucu --- */
const GHT=[{s:'Görev 1: −10 m\'den başla. 5 s boyunca +x yönünde 2 m/s ile git, 2,5 s dur, sonra son 2,5 s\'de başladığın yere dön.',ck:(x0,v)=>x0===-10&&v.join(',')==='2,2,0,-4'},
 {s:'Görev 2: Referans noktasından başla ve hiç durma; 10 s sonunda yer değiştirmen sıfır, aldığın yol 30 m olsun.',ck:(x0,v,D,Y)=>x0===0&&D===0&&Y===30&&v.every(a=>a!==0)},
 {s:'Görev 3: Ortalama hızı +1 m/s, ortalama sürati 2 m/s olan bir hareket kur (başlangıç konumu serbest).',ck:(x0,v,D,Y)=>D===10&&Y===20}];
let GH={task:-1,res:'',run:false,raf:0,last:0,t:0};
function ghVals(){return {x0:+$('#ghX0').value,v:[1,2,3,4].map(i=>+$('#ghV'+i).value)};}
function ghX(t,x0,v){let x=x0;for(let i=0;i<4;i++){const a=2.5*i,b=a+2.5;if(t<=a)break;x+=v[i]*(Math.min(t,b)-a);}return x;}
function ghStop(){GH.run=false;cancelAnimationFrame(GH.raf);$('#ghPlay').textContent='▶ Oynat';}
function ghDraw(){const {x0,v}=ghVals(),t=GH.run?GH.t:+$('#ghT').value;$('#ghX0o').value=fmtN(x0);$('#ghTo').value=fmtN(t);v.forEach((a,i)=>$('#ghV'+(i+1)+'o').value=fmtN(a));
  const svg=$('#ghSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper');
  const XP=x=>360+x*5.2;svg.appendChild(el('line',{x1:XP(-60),y1:62,x2:XP(60),y2:62,stroke:ink,'stroke-width':2}));
  for(let x=-60;x<=60;x+=10){svg.appendChild(el('line',{x1:XP(x),y1:56,x2:XP(x),y2:68,stroke:ink}));if(x%20===0)svg.appendChild(el('text',{x:XP(x),y:84,'text-anchor':'middle','font-size':'12',fill:x===0?bad:i2,'font-weight':x===0?'700':'400'},fmtN(x)));}
  svg.appendChild(el('text',{x:XP(0),y:98,'text-anchor':'middle','font-size':'11',fill:bad},'referans'));svg.appendChild(el('text',{x:XP(60),y:98,'text-anchor':'end','font-size':'12',fill:i2},'x (m)'));
  const xt=ghX(t,x0,v),si=Math.min(3,Math.floor(t/2.5+1e-9)),vt=v[si];
  svg.appendChild(el('circle',{cx:XP(x0),cy:62,r:6,fill:'none',stroke:ok,'stroke-width':2}));
  if(vt)arrow(svg,XP(xt),34,XP(xt)+vt*16,34,vt>0?nv:gd,4);else svg.appendChild(el('text',{x:XP(xt),y:38,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:i2},'duruyor'));
  svg.appendChild(el('circle',{cx:XP(xt),cy:62,r:10,fill:ok,stroke:pp,'stroke-width':2}));
  const o={x0:0,x1:10,sx:2.5,y0:-60,y1:60,sy:20,L:70,R:700,T:130,B:380,xl:'zaman t (s) →',yl:'konum x (m) ↑'};const G=grid(svg,o);
  for(let i=0;i<4;i++){const a=2.5*i,b=a+2.5;svg.appendChild(el('line',{x1:G.X(a),y1:G.Y(ghX(a,x0,v)),x2:G.X(b),y2:G.Y(ghX(b,x0,v)),stroke:v[i]>0?nv:v[i]<0?gd:i2,'stroke-width':4,'stroke-linecap':'round'}));}
  svg.appendChild(el('line',{x1:G.X(t),y1:o.T,x2:G.X(t),y2:o.B,stroke:ok,'stroke-width':1.5,'stroke-dasharray':'5 4'}));svg.appendChild(el('circle',{cx:G.X(t),cy:G.Y(xt),r:7,fill:ok,stroke:pp,'stroke-width':2}));
  const Y=2.5*v.reduce((s,a)=>s+Math.abs(a),0),D=2.5*v.reduce((s,a)=>s+a,0);
  let h='t = '+fmtN(t)+' s · konum x = <b>'+fmtN(xt)+' m</b> · anlık hız <b>'+sgn(vt)+' m/s</b> · sürat '+fmtN(Math.abs(vt))+' m/s · '+(vt>0?'+x yönünde gidiyor':vt<0?'−x yönünde gidiyor':'duruyor')+'<br><span style="font-size:15px">';
  if($('#ghStory').checked){const L=[];for(let i=0;i<4;i++){const a=2.5*i,b=a+2.5,xa=ghX(a,x0,v),xb=ghX(b,x0,v);let s=fmtN(a)+'–'+fmtN(b)+' s: ';
      s+=v[i]>0?'+x yönünde '+v[i]+' m/s ile gidiyor ('+fmtN(xa)+' m → '+fmtN(xb)+' m)':v[i]<0?'−x yönünde '+(-v[i])+' m/s ile gidiyor ('+fmtN(xa)+' m → '+fmtN(xb)+' m)':fmtN(xa)+' m\'de duruyor';
      if(xa*xb<0)s+='; referans noktasından geçiyor';const pv=v.slice(0,i).filter(a=>a!==0).pop();if(pv&&v[i]&&pv*v[i]<0)s+='; <b>yön değiştirdi</b>';L.push(s+'.');}
    h+='<b>Öykü:</b> '+fmtN(x0)+' m\'den başlıyor.<br>'+L.join('<br>')+'<br>';}
  else h+='Öykü gizli: grafiğe bakarak hareketi kendin anlat, sonra "Öyküyü göster".<br>';
  h+='Toplam: yol = '+fmtN(Y)+' m · Δx = '+sgn(D)+' m · ortalama hız = '+sgn(D/10)+' m/s · ortalama sürat = '+fmtN(Y/10)+' m/s';
  if(GH.task>=0)h+='<br><b>'+GHT[GH.task].s+'</b>'+(GH.res?'<br>'+GH.res:'');
  $('#ghOut').innerHTML=h+'</span>';}
function ghLoop(ts){if(!GH.run)return;const d=Math.min(0.05,Math.max(0,(ts-GH.last)/1000));GH.last=ts;GH.t=Math.min(10,GH.t+d*2);$('#ghT').value=GH.t;ghDraw();if(GH.t>=10-1e-9){ghStop();$('#ghT').value=10;ghDraw();return;}GH.raf=requestAnimationFrame(ghLoop);}
$('#ghPlay').onclick=()=>{if(GH.run){ghStop();return;}if(+$('#ghT').value>=10-1e-9)$('#ghT').value=0;if(!motionOn()){$('#ghT').value=10;ghDraw();return;}GH.t=+$('#ghT').value;GH.run=true;$('#ghPlay').textContent='⏸ Durdur';GH.last=performance.now();GH.raf=requestAnimationFrame(ghLoop);};
['#ghX0','#ghV1','#ghV2','#ghV3','#ghV4'].forEach(s=>$(s).addEventListener('input',()=>{GH.res='';ghDraw();}));$('#ghT').addEventListener('input',()=>{ghStop();ghDraw();});$('#ghStory').addEventListener('change',ghDraw);
$('#ghRnd').onclick=()=>{ghStop();const r=n=>Math.floor(Math.random()*n);$('#ghX0').value=[-20,-10,0,10,20][r(5)];for(let i=1;i<=4;i++)$('#ghV'+i).value=r(9)-4;$('#ghT').value=0;$('#ghStory').checked=false;GH.task=-1;GH.res='';ghDraw();};
$$('[data-gh]').forEach(b=>b.onclick=()=>{GH.task=+b.dataset.gh;GH.res='';ghDraw();});
$('#ghCheck').onclick=()=>{if(GH.task<0){GH.res='';$('#ghOut').innerHTML+='<br><b>Önce bir görev seç.</b>';return;}const {x0,v}=ghVals(),Y=2.5*v.reduce((s,a)=>s+Math.abs(a),0),D=2.5*v.reduce((s,a)=>s+a,0);
  GH.res=GHT[GH.task].ck(x0,v,D,Y)?'<b style="color:var(--ok)">✔ Görev tamam!</b> Grafiğin ve öykün uyuşuyor.':'<b style="color:var(--bad)">✘ Henüz değil.</b> Şu an: x₀ = '+fmtN(x0)+' m, Δx = '+sgn(D)+' m, yol = '+fmtN(Y)+' m'+(v.some(a=>a===0)?', duran bir bölüm var':'')+'. Görevdeki koşullarla karşılaştır.';ghDraw();};

/* --- Mahalle haritası: yol ve yer değiştirme --- */
let YD=[[0,0]];
const YDD={n:[0,1],s:[0,-1],e:[1,0],w:[-1,0]};
const YDP=[['e','e','e','e','w','w','w','w'],['e','e','e','n','n','n','n'],['n','n','e','e','s','s','w','w']];
function ydMove(k){const p=YD[YD.length-1],d=YDD[k],q=[p[0]+d[0],p[1]+d[1]];if(Math.abs(q[0])>4||Math.abs(q[1])>4||YD.length>40)return false;YD.push(q);return true;}
function ydRad(k){let a=1,b=k;for(let i=2;i*i<=b;i++)while(b%(i*i)===0){b/=i*i;a*=i;}return [a,b];}
function ydDraw(){const T=+$('#ydT').value;$('#ydTo').value=T;const svg=$('#ydSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper'),sk=css('--sky');
  const C=40,P=([x,y])=>[200+x*C,200-y*C];
  svg.appendChild(el('rect',{x:20,y:20,width:360,height:360,fill:pp,stroke:i2}));
  for(let i=-4;i<=4;i++){svg.appendChild(el('line',{x1:20,y1:200-i*C,x2:380,y2:200-i*C,stroke:ln,'stroke-width':i%2?1:2}));svg.appendChild(el('line',{x1:200+i*C,y1:20,x2:200+i*C,y2:380,stroke:ln,'stroke-width':i%2?1:2}));}
  arrow(svg,356,366,356,326,ink,2);svg.appendChild(el('text',{x:342,y:362,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ink},'K'));
  svg.appendChild(el('text',{x:24,y:396,'font-size':'12',fill:i2},'1 kare = 100 m'));
  if(YD.length>1)svg.appendChild(el('polyline',{points:YD.map(p=>P(p).join(',')).join(' '),fill:'none',stroke:nv,'stroke-width':4,'stroke-linejoin':'round','stroke-linecap':'round'}));
  YD.forEach((p,i)=>{if(i&&i<YD.length-1){const q=P(p);svg.appendChild(el('circle',{cx:q[0],cy:q[1],r:3,fill:nv}));}});
  const s=YD[0],e=YD[YD.length-1],dx=e[0]-s[0],dy=e[1]-s[1],k=dx*dx+dy*dy;
  if(k)arrow(svg,...P(s),...P(e),gd,4);
  const ps=P(s),pe=P(e);svg.appendChild(el('circle',{cx:ps[0],cy:ps[1],r:8,fill:ok}));svg.appendChild(el('text',{x:ps[0]-10,y:ps[1]-10,'text-anchor':'end','font-size':'13','font-weight':'700',fill:ok},'başlangıç'));
  if(YD.length>1){svg.appendChild(el('circle',{cx:pe[0],cy:pe[1],r:7,fill:bad}));svg.appendChild(el('text',{x:pe[0]+10,y:pe[1]+18,'font-size':'13','font-weight':'700',fill:bad},'son'));}
  const yol=100*(YD.length-1),[ra,rb]=ydRad(k),mag=100*Math.sqrt(k),magT=rb===1?fmtN(100*ra)+' m':(100*ra)+'√'+rb+' ≈ '+f1(mag)+' m';
  const sc=Math.max(yol,100),BW=290;
  svg.appendChild(el('text',{x:410,y:46,'font-size':'15','font-weight':'700',fill:ink},'Alınan yol: '+yol+' m'));svg.appendChild(el('rect',{x:410,y:56,width:Math.max(2,BW*yol/sc),height:18,rx:4,fill:nv}));
  svg.appendChild(el('text',{x:410,y:104,'font-size':'15','font-weight':'700',fill:ink},'|Yer değiştirme|: '+magT));svg.appendChild(el('rect',{x:410,y:114,width:Math.max(2,BW*mag/sc),height:18,rx:4,fill:gd}));
  const parts=[];if(dx)parts.push(Math.abs(dx)*100+' m '+(dx>0?'doğu':'batı'));if(dy)parts.push(Math.abs(dy)*100+' m '+(dy>0?'kuzey':'güney'));
  svg.appendChild(el('text',{x:410,y:162,'font-size':'13',fill:i2},k?'Bileşenler: '+parts.join(' + '):'Başlangıca döndün: yer değiştirme 0'));
  svg.appendChild(el('text',{x:410,y:204,'font-size':'14',fill:ink},'Süre: '+T+' s'));
  svg.appendChild(el('text',{x:410,y:232,'font-size':'14',fill:ink},'Ortalama sürat: '+f2(yol/T)+' m/s'));
  svg.appendChild(el('text',{x:410,y:258,'font-size':'14',fill:ink},'|Ortalama hız|: '+f2(mag/T)+' m/s'));
  svg.appendChild(el('text',{x:410,y:300,'font-size':'13',fill:i2},yol===0?'Rota çizmek için yön düğmelerine bas.':yol>mag+1e-6?'Yol > |yer değiştirme|: rota dönüyor.':'Yol = |yer değiştirme|: hep aynı yönde düz gittin.'));
  let h='Alınan yol = '+(YD.length-1)+' × 100 = <b>'+yol+' m</b> · yer değiştirme: '+(k?parts.join(' + ')+' → büyüklüğü <b>'+magT+'</b>':'<b>0</b> (başladığın yerdesin)');
  h+='<br><span style="font-size:15px">Ortalama sürat = yol/süre = '+yol+' / '+T+' = <b>'+f2(yol/T)+' m/s</b> · ortalama hızın büyüklüğü = |yer değiştirme|/süre = '+f1(mag)+' / '+T+' = <b>'+f2(mag/T)+' m/s</b>'+(k?', yönü mavi ok yönünde.':'.')+(k&&dx&&dy?' Büyüklük dik bileşenlerden: √('+(100*Math.abs(dx))+'² + '+(100*Math.abs(dy))+'²) (H4).':'')+'</span>';
  $('#ydOut').innerHTML=h;}
$$('[data-yd]').forEach(b=>b.onclick=()=>{if(!ydMove(b.dataset.yd)){ydDraw();$('#ydOut').innerHTML+='<br><b>Haritanın sınırındasın ya da rota çok uzun.</b>';return;}ydDraw();});
$('#ydUndo').onclick=()=>{if(YD.length>1)YD.pop();ydDraw();};$('#ydClr').onclick=()=>{YD=[[0,0]];ydDraw();};
$$('[data-ydp]').forEach(b=>b.onclick=()=>{YD=[[0,0]];YDP[+b.dataset.ydp].forEach(ydMove);ydDraw();});
$('#ydT').addEventListener('input',ydDraw);

/* --- Ortalama sürat tuzağı --- */
let OS={run:false,raf:0,last:0,tau:0};
function osCalc(){const mode=$('#osMode').value,v1=+$('#osV1').value,v2=+$('#osV2').value;let d1,d2,t1,t2;
  if(mode==='yol'){const d=+$('#osD').value;d1=d2=d;t1=d/v1;t2=d/v2;}else{const T=+$('#osT').value/60;t1=t2=T;d1=v1*T;d2=v2*T;}
  const D=d1+d2,T=t1+t2,va=(v1+v2)/2;return {mode,v1,v2,d1,d2,t1,t2,D,T,vo:D/T,va,Tg:D/va};}
function osStop(){OS.run=false;cancelAnimationFrame(OS.raf);$('#osGo').textContent='▶ Yarış';}
function osInit(){osStop();OS.tau=0;const m=$('#osMode').value;$('#osDL').style.display=m==='yol'?'':'none';$('#osTL').style.display=m==='yol'?'none':'';osDraw();}
function osDraw(){const c=osCalc();['osV1','osV2','osD','osT'].forEach(k=>$('#'+k+'o').value=$('#'+k).value);
  const Tm=Math.max(c.T,c.Tg),s=Math.min(Tm,OS.tau/4*Tm),pr=s<c.t1?c.v1*s:(s<c.T?c.d1+c.v2*(s-c.t1):c.D),pg=Math.min(c.D,c.va*s);
  const svg=$('#osSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper'),sk=css('--sky');
  const X=d=>60+d/c.D*620;
  [[40,'gerçek bisikletli',pr,nv],[90,'hayalî: '+f1(c.va)+' km/sa sabit',pg,bad]].forEach(([y,l,p,col],i)=>{svg.appendChild(el('rect',{x:60,y:y-5,width:620,height:10,rx:5,fill:ln}));
    svg.appendChild(el('text',{x:60,y:y-12,'font-size':'13',fill:i2},l));svg.appendChild(el('line',{x1:680,y1:y-14,x2:680,y2:y+14,stroke:ink,'stroke-width':3}));
    svg.appendChild(el('circle',{cx:X(p),cy:y,r:9,fill:col,stroke:pp,'stroke-width':2}));
    const done=i?pg>=c.D-1e-9:pr>=c.D-1e-9,tt=i?c.Tg:c.T;if(done)svg.appendChild(el('text',{x:666,y:y-12,'text-anchor':'end','font-size':'13','font-weight':'700',fill:col},'vardı: '+f1(tt*60)+' dk'));});
  svg.appendChild(el('line',{x1:X(c.d1),y1:26,x2:X(c.d1),y2:54,stroke:gd,'stroke-width':2,'stroke-dasharray':'4 3'}));
  svg.appendChild(el('text',{x:16,y:140,'font-size':'13','font-weight':'700',fill:ink},'Yol'));svg.appendChild(el('text',{x:16,y:180,'font-size':'13','font-weight':'700',fill:ink},'Süre'));
  const bar=(y,a,b,la,lb)=>{const w1=620*a/(a+b);svg.appendChild(el('rect',{x:60,y,width:w1,height:22,fill:nv,opacity:.85}));svg.appendChild(el('rect',{x:60+w1,y,width:620-w1,height:22,fill:gd,opacity:.85}));
    svg.appendChild(el('text',{x:60+w1/2,y:y+16,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:'#fff'},w1>60?la:''));svg.appendChild(el('text',{x:60+w1+(620-w1)/2,y:y+16,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:'#fff'},620-w1>60?lb:''));};
  bar(124,c.d1,c.d2,f1(c.d1)+' km',f1(c.d2)+' km');bar(164,c.t1,c.t2,f1(c.t1*60)+' dk',f1(c.t2*60)+' dk');
  const SX=v=>60+v/40*620;svg.appendChild(el('line',{x1:60,y1:270,x2:680,y2:270,stroke:ink,'stroke-width':1.5}));
  for(let v=0;v<=40;v+=5){svg.appendChild(el('line',{x1:SX(v),y1:265,x2:SX(v),y2:275,stroke:ink}));svg.appendChild(el('text',{x:SX(v),y:292,'text-anchor':'middle','font-size':'12',fill:i2},v));}
  svg.appendChild(el('text',{x:680,y:312,'text-anchor':'end','font-size':'12',fill:i2},'sürat (km/sa)'));
  [[c.v1,'v₁',nv,230],[c.v2,'v₂',nv,230],[c.va,'hızların ortalaması',bad,214],[c.vo,'ortalama sürat',gd,250]].forEach(([v,l,col,y])=>{svg.appendChild(el('line',{x1:SX(v),y1:y+4,x2:SX(v),y2:270,stroke:col,'stroke-width':3,'stroke-dasharray':col===bad?'5 3':'none'}));
    svg.appendChild(el('text',{x:Math.max(64,Math.min(676,SX(v))),y,'text-anchor':SX(v)<130?'start':SX(v)>610?'end':'middle','font-size':'12','font-weight':'700',fill:col},l+' '+f1(v)));});
  let h=(c.mode==='yol'?'Eşit yol: her bölüm '+fmtN(c.d1)+' km. 1. bölüm '+fmtN(c.d1)+' / '+c.v1+' = '+f1(c.t1*60)+' dk · 2. bölüm '+fmtN(c.d2)+' / '+c.v2+' = '+f1(c.t2*60)+' dk':'Eşit süre: her bölüm '+f1(c.t1*60)+' dk. 1. bölümde '+f2(c.d1)+' km · 2. bölümde '+f2(c.d2)+' km');
  h+='<br>Toplam: '+f2(c.D)+' km, '+f1(c.T*60)+' dk → <b>ortalama sürat = '+f2(c.D)+' / '+f2(c.T)+' sa = '+f2(c.vo)+' km/sa</b> · hızların ortalaması ('+c.v1+' + '+c.v2+')/2 = '+f1(c.va)+' km/sa<br><span style="font-size:15px">';
  if(Math.abs(c.vo-c.va)<1e-9)h+=c.v1===c.v2?'Süratler eşit: her ölçüt aynı sonucu verir.':'Eşit sürelerde ortalama sürat aritmetik ortalamaya eşit: iki bisikletli aynı anda varır.';
  else h+='Ortalama sürat aritmetik ortalamadan '+f2(c.va-c.vo)+' km/sa küçük: yavaş bölümde ('+f1(Math.min(c.v1,c.v2))+' km/sa) '+f1(Math.max(c.t1,c.t2)*60)+' dk, hızlı bölümde yalnız '+f1(Math.min(c.t1,c.t2)*60)+' dk geçiyor. Hayalî bisikletli '+f1((c.T-c.Tg)*60)+' dk önce varır.';
  $('#osOut').innerHTML=h+'</span>';}
function osLoop(ts){if(!OS.run)return;const d=Math.min(0.05,Math.max(0,(ts-OS.last)/1000));OS.last=ts;OS.tau=Math.min(4,OS.tau+d);osDraw();if(OS.tau>=4){osStop();return;}OS.raf=requestAnimationFrame(osLoop);}
$('#osGo').onclick=()=>{if(OS.run){osStop();return;}if(OS.tau>=4)OS.tau=0;if(!motionOn()){OS.tau=4;osDraw();return;}OS.run=true;$('#osGo').textContent='⏸ Durdur';OS.last=performance.now();OS.raf=requestAnimationFrame(osLoop);};
$('#osReset').onclick=osInit;
['#osV1','#osV2','#osD','#osT'].forEach(s=>$(s).addEventListener('input',()=>{osStop();OS.tau=0;osDraw();}));
$('#osMode').addEventListener('change',osInit);$('#osMode').addEventListener('input',osInit);
function stopAll(){if(typeof HK!=='undefined'&&HK.run){hkStop();hkDraw();}if(typeof KT!=='undefined'&&KT.run)ktStop();if(typeof GH!=='undefined'&&GH.run)ghStop();if(typeof OS!=='undefined'&&OS.run)osStop();}
"""
# JS içindeki sabitler Python doğrulamalarıyla aynı olmalı
assert "if(t<=4)return 1.5*t*t;if(t<=7)return 24+12*(t-4);const u=t-7;return 60+12*u-2*u*u;" in SIM
assert "x0===-10&&v.join(',')==='2,2,0,-4'" in SIM and "D===10&&Y===20" in SIM and "D===0&&Y===30" in SIM
assert "value=\"10\"" in SEC and "id=\"osD\" min=\"1\" max=\"20\" step=\"1\" value=\"3\"" in SEC   # merak sorusu varsayılanı: 3 km, 10 ve 30 km/sa
assert not re.search(r'^(?:const|let|function)\s+(fmt|plain|el|css|go|tick|save|state|body|bar|h|S|KEY|TABS)\b',SIM,re.M)
build({'TITLE':'Fizik 9 · Hafta 7 · Hareket: konum, yer değiştirme, hız, sürat','CRUMB':'Fizik · Ünite 2 Kuvvet ve Hareket · Hafta 7','SUBTITLE':'Referans noktası, konum-zaman grafiği, ortalama ve anlık hız, sürat ile hız farkı','PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Ünite 2 · Hafta 7','KEY':'ah9-fiz-h07','PACKAGE':'Fizik 9 · Ünite 2 · Hafta 7 · Hareket: konum, yer değiştirme, hız, sürat','PAKET':'fiz-h07','HAFTA':'7','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'hkDraw();ktDraw();ghDraw();ydDraw();osInit();'},'fiz-h07.html')
