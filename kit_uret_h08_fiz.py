import json, math, re
from kit_build import build, PALETTES
J=lambda x:json.dumps(x,ensure_ascii=False)
close=lambda a,b,t=1e-6:abs(a-b)<t
# g = 10 m/s² (H6 ile aynı) yalnız ivme tablosunda, 3.5'teki yukarı atılan top notunda ve çözümlü F2'de kullanılır; hava direnci ihmal.
# Sürtünme kuvveti ve katsayısı H9'un konusu: fren ivmesi yalnız "varsayılan ivme değeri" olarak verilir, testte sürtünme yok (aşağıda assert).

# ---------- sayısal doğrulamalar (metindeki her sayı burada yeniden hesaplanır) ----------
dm=lambda v,tr,a:v*tr+v*v/(2*a)                     # durma mesafesi = tepki yolu (dikdörtgen) + fren yolu (üçgen)
# Neden: H7 hazırlık sorusu — gösterge her saniye 0, 3, 6, 9, 12 m/s
assert [round(3*k*3.6) for k in range(5)]==[0,11,22,32,43] and 0.5*4*12==24
# Merak + Günlük 2: tepki 1 s, fren ivmesi 5 m/s²
assert dm(10,1,5)==20 and dm(20,1,5)==60 and dm(20,1,5)/dm(10,1,5)==3 and dm(20,2,5)==80
assert 0.5*10*(10/5)==10 and 0.5*20*(20/5)==40 and 10/5==2 and 20/5==4 and 10*3.6==36 and 20*3.6==72
# 3.1 tramvay: x = 120 − 6t
xt=lambda t:120-6*t
assert xt(10)==60 and xt(20)==0 and xt(30)==-60 and xt(30)-xt(0)==-6*30==-180
# 3.2 ivme tablosu ve v = v0 + a·t
assert round(100/3.6,1)==27.8 and round(100/3.6/10,1)==2.8 and 10/10==1 and (0-20)/4==-5 and 0.5/2==0.25
assert 4+1.5*6==13 and 15-3*5==0 and 15-3*3==6
# 3.3-3.4 H7'deki otomobil: 0–4 s 0→12, 4–7 s 12, 7–10 s 12→0
kx=lambda t:1.5*t*t if t<=4 else (24+12*(t-4) if t<=7 else 60+12*(t-7)-2*(t-7)**2)
kv=lambda t:3*t if t<=4 else (12 if t<=7 else 12-4*(t-7))
assert 12/4==3 and (0-12)/3==-4 and 0.5*4*12==24 and 3*12==36 and 0.5*3*12==18 and 24+36+18==78 and 78/10==7.8
assert kx(4)==24 and kx(7)==60 and kx(10)==78 and kv(10)==0 and kv(5)==12
assert 4*6+0.5*1.5*36==51 and (4+13)/2*6==51 and (4+13)/2==8.5       # fen lisesi kutusu
# 3.5 geri vites: 0–2 s 0→−3, 2–5 s −3, 5–7 s −3→0
assert (-3-0)/2==-1.5 and (0-(-3))/2==1.5 and 0.5*2*3+3*3+0.5*2*3==15
# 3.5 yukarı atılan top (g = 10): v0 = 20 → tepe t = 2 s, 20 m ; t = 4 s'de geri döner
assert 20/10==2 and 0.5*2*20==20 and 20-10*4==-20 and 20*4-5*16==0
# Günlük 1: otomobil 0→15 m/s 5 s ; otobüs 1 m/s² ; 60 kg yolcu
assert 15/5==3 and 0.5*5*15==37.5 and 1*5==5 and 0.5*5*5==12.5 and 60*3==180 and 60*1==60
# Günlük 3: Kartepe inişi 4→14 m/s, 10 s ; sol uç şeritleri
assert (14-4)/10==1 and sum(4+k for k in range(10))==85 and (4+14)/2*10==90 and sum(0.5*(4+0.5*k) for k in range(20))==87.5
# Günlük 4: deprem — 0–0,5 s +2 ; 0,5–1,5 s −2 ; 1,5–2 s +2 m/s²
assert 2*0.5==1 and 1-2*1==-1 and -1+2*0.5==0 and 0.5*1*1==0.5 and 2/10==0.2
# Çözümlü T1: koşucu x0 = 40, v = −5
assert 40-5*12==-20 and 40/5==8 and -5*12==-60 and -20-40==-60
# Çözümlü T2: 10 → 28 m/s, 6 s
assert (28-10)/6==3 and 10+3*4==22 and (10+28)/2*6==114 and 10*6+0.5*3*36==114 and 114/6==19
# Çözümlü O1: 0–4 s 8→0, 4–6 s 0→−4, 6–10 s −4
assert (0-8)/4==-2 and (-4-0)/2==-2 and 0.5*4*8==16 and 0.5*2*4==4 and 4*4==16 and 16-4-16==-4 and 16+4+16==36 and -4/10==-0.4 and 36/10==3.6
# Çözümlü O2: x-t 0→12 (3 s), 12 (2 s), 12→−4 (4 s)
assert 12/3==4 and (-4-12)/4==-4 and 4*3+0*2-4*4==-4 and 12+16==28
# Çözümlü F1: otomobil 10 m/s, motosiklet a = 2
assert 2*5==10 and 10*5-0.5*5*10==25 and 10*10==0.5*10*20==100 and 2*10==20
assert max(10*t-t*t for t in [i/10 for i in range(101)])==25
# Çözümlü F2: yukarı atılan top v0 = 15, a = −10
assert 15/10==1.5 and 0.5*1.5*15==11.25 and 15-10*2==-5 and 0.5*0.5*5==1.25 and 11.25-1.25==10 and 15*2-5*4==10 and 11.25+1.25==12.5 and 15*3-5*9==0
# Test
assert 300-10*50==-200 and -10*50==-500                          # Q2
assert 6*5==30 and 6/5==1.2                                       # Q3
assert (10-2)/4==2 and 10/4==2.5 and 12/4==3                      # Q4
assert (10+20)/2*4==60 and 20*4==80 and 10*4==40 and (10+20)*4==120   # Q6
assert 8*4==32 and 0.5*4*8==16 and 8*8==0.5*2*64==64              # Q8: L, K'ye t = 8 s'de yetişir
assert (0-6)/3==-2 and 0.5*3*6==9 and 6*3==18                     # Q9
assert 0.5*3*6*2==18 and (-6-6)/6==-2                             # Q10
assert 12*8==0.5*3*64 and 12/3==4                                 # Q11
assert 15*1.5==22.5 and dm(15,1.5,5)==45 and 22.5+15*3==67.5 and 15*1+22.5==37.5   # Q12
assert 0.5*4*8+8*2+0.5*2*8-0.5*2*8==32 and 16+16+8+8==48 and 8/4==2 and (-8-8)/4==-4 and 16+16+8==40   # Açık 14
# MINI
assert (9-(-6))/3==5 and 9/3==3 and (9-6)/3==1 and 5*3==15          # H7
assert 6000/1200==5 and 1200/6000==0.2                               # H6
assert -5-15==-20 and -20/4==-5                                      # H4
# Simülasyon varsayılanları ve gözlem soruları
assert 0.5*4*12+4*12+0.5*4*12==96                                     # alan hesaplayıcı: 0, 12, 12, 0
assert 10*4-0.5*2.5*16==20 and 10/2.5==4                             # ivme kaydırıcı: ileri fren
assert -8*8+0.5*2*64==0 and 8/2==4                                   # gözlem 3: v0 = −8, a = +2
assert 10*8-0.5*2.5*64==0 and 8*8-0.5*2*64==0                       # görev 3 örnek çözümleri (v0 = −4a)
assert 0.5*2.5*4*2-0.5*2.5*4*2==0 and 0.5*2.5*4*4==20                # gözlem 2: 4, 0, −4, 0, 4
assert dm(20,2,5)>70 and math.sqrt(20**2-2*5*(70-40))==10           # durma laboratuvarı: telefon, engel 70 m
assert 15-3*3==6 and (6-15)/(-3)==3                                  # Mat H8 köprüsü

# ---------- statik grafikler (SVG) ----------
def fm(v):
    v=round(v,6)
    s=('%d'%round(v)) if abs(v-round(v))<1e-9 else ('%g'%v)
    return s.replace('.',',').replace('-','−')
def gsvg(xr,yr,sx,sy,xl,yl,segs=(),curves=(),pts=(),texts=(),polys=(),label='Hız-zaman grafiği',W=320,H=220,lx=1,ly=1):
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
    for pl in polys:
        P,col,op=pl
        o.append('<polygon points="%s" style="fill:%s;opacity:%s;stroke:none"/>'%(' '.join(f(X(x))+','+f(Y(y)) for x,y in P),col,op))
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
NV,GD,OK,BD,IK='var(--navy2)','var(--gold)','var(--ok)','var(--bad)','var(--ink)'
PAIR=lambda a,b:'<div style="display:flex;flex-wrap:wrap;gap:0 14px">'+a+b+'</div>'
# 3.1 tramvay
FIGT=PAIR(gsvg((0,30),(-60,120),5,30,'t (s)','x (m)',segs=[(0,120,30,-60)],pts=[(20,0,OK)],texts=[(21,10,'yaya geçidi',OK,'start'),(11,100,'eğim −6 m/s',NV,'start')],label='Tramvayın konum-zaman grafiği',W=300),
          gsvg((0,30),(-8,2),5,2,'t (s)','v (m/s)',segs=[(0,-6,30,-6)],polys=[([(0,0),(30,0),(30,-6),(0,-6)],GD,.25)],texts=[(15,-3.4,'alan = −6 · 30 = −180 m')],label='Tramvayın hız-zaman grafiği ve altındaki alan',W=300))
# 3.3-3.4 H7 otomobili
FIGV=gsvg((0,10),(0,14),1,2,'t (s)','v (m/s)',segs=[(0,0,4,12),(4,12,7,12),(7,12,10,0)],
          polys=[([(0,0),(4,12),(4,0)],NV,.26),([(4,0),(4,12),(7,12),(7,0)],NV,.14),([(7,0),(7,12),(10,0)],NV,.26)],
          texts=[(2.9,3.2,'24 m'),(5.5,6,'36 m'),(8,3.2,'18 m'),(1.2,9.4,'eğim 3',NV),(5.5,13.1,'eğim 0',NV),(9.3,8.6,'eğim −4',NV)],
          label='Kırmızı ışıktan kalkan otomobilin hız-zaman grafiği ve alanlar',W=340)
# 3.5 geri vites
FIGR=gsvg((0,7),(-4,1),1,1,'t (s)','v (m/s)',segs=[(0,0,2,-3),(2,-3,5,-3),(5,-3,7,0)],polys=[([(0,0),(2,-3),(5,-3),(7,0)],GD,.2)],
          texts=[(1,0.45,'a = −1,5'),(3.5,0.45,'a = 0'),(6,0.45,'a = +1,5'),(1.1,-3.65,'hızlanır',NV),(3.5,-3.65,'sabit hız',NV),(6,-3.65,'yavaşlar',NV),(3.5,-1.6,'alan = −15 m')],
          label='Park yerinden geri çıkan otomobilin hız-zaman grafiği',W=340)
# 3.6 x-t ↔ v-t (aynı otomobil)
FIGXV=PAIR(gsvg((0,10),(0,80),1,20,'t (s)','x (m)',curves=[([(i/20,kx(i/20)) for i in range(201)],NV)],pts=[(4,24),(7,60),(10,78)],
               texts=[(2.6,30,'dikleşen'),(4.6,56,'doğru','var(--ink)','start'),(8.2,82,'yatıklaşan','var(--ink)','end')],ly=1,label='Otomobilin konum-zaman grafiği',W=320),
           gsvg((0,10),(0,14),1,2,'t (s)','v (m/s)',segs=[(0,0,4,12),(4,12,7,12),(7,12,10,0)],pts=[(4,12),(7,12),(10,0)],
               texts=[(1.5,9.5,'artıyor'),(5.5,13.1,'sabit'),(9.4,8.6,'azalıyor')],label='Aynı otomobilin hız-zaman grafiği',W=320))
O1SVG=gsvg((0,10),(-6,10),1,2,'t (s)','v (m/s)',segs=[(0,8,4,0),(4,0,6,-4),(6,-4,10,-4)],
           polys=[([(0,0),(0,8),(4,0)],NV,.25),([(4,0),(6,-4),(10,-4),(10,0)],GD,.28)],texts=[(1.3,2.6,'+16 m'),(5.3,-1.5,'−4'),(8,-2.4,'−16 m')],ly=2,label='Üç bölümlü hız-zaman grafiği')
O2X=gsvg((0,9),(-4,12),1,4,'t (s)','x (m)',segs=[(0,0,3,12),(3,12,5,12),(5,12,9,-4)],label='Verilen konum-zaman grafiği')
O2V=gsvg((0,9),(-6,6),1,2,'t (s)','v (m/s)',segs=[(0,4,3,4),(3,0,5,0),(5,-4,9,-4)],polys=[([(0,0),(0,4),(3,4),(3,0)],NV,.25),([(5,0),(5,-4),(9,-4),(9,0)],GD,.28)],
         texts=[(1.5,1.6,'+12 m'),(7,-2.4,'−16 m')],ly=2,label='Çözüm: hız-zaman grafiği')
F1SVG=gsvg((0,12),(0,24),1,4,'t (s)','v (m/s)',segs=[(0,10,12,10,NV),(0,0,12,24,GD)],pts=[(5,10,OK)],
           texts=[(11.8,11.4,'otomobil',NV,'end'),(10.3,23,'motosiklet',GD,'end'),(5.3,7.2,'eşit hız','var(--ok)','start')],lx=2,label='Otomobil ve motosikletin hız-zaman grafikleri')
F2SVG=gsvg((0,3),(-15,15),0.5,5,'t (s)','v (m/s)',segs=[(0,15,3,-15)],polys=[([(0,0),(0,15),(1.5,0)],NV,.25),([(1.5,0),(3,-15),(3,0)],GD,.28)],pts=[(1.5,0,OK)],
           texts=[(0.5,4,'+11,25 m'),(2.5,-4.4,'−11,25 m'),(1.6,2,'tepe',OK,'start')],lx=2,label='Yukarı atılan topun hız-zaman grafiği')
Q3SVG=gsvg((0,5),(0,8),1,2,'t (s)','v (m/s)',segs=[(0,6,5,6)],label='Hız-zaman grafiği: 6 m/s hizasında yatay doğru')
Q4SVG=gsvg((0,4),(0,12),1,2,'t (s)','v (m/s)',segs=[(0,2,4,10)],label='Hız-zaman grafiği: 2 m/s\'den 10 m/s\'ye yükselen doğru')
Q8SVG=gsvg((0,8),(0,16),1,4,'t (s)','v (m/s)',segs=[(0,8,8,8,NV),(0,0,8,16,GD)],pts=[(4,8,OK)],texts=[(7.8,9.4,'K',NV),(7.3,15.2,'L',GD)],label='K ve L araçlarının hız-zaman grafikleri')
Q10SVG=gsvg((0,6),(-8,8),1,2,'t (s)','v (m/s)',segs=[(0,6,6,-6)],ly=2,label='6 m/s\'den −6 m/s\'ye inen hız-zaman doğrusu')
O14SVG=gsvg((0,10),(-8,8),1,4,'t (s)','v (m/s)',segs=[(0,0,4,8),(4,8,6,8),(6,8,10,-8)],label='Açık uçlu soru: üç bölümlü hız-zaman grafiği',W=330)

SEC=r'''
<section class="tab" id="t1" role="tabpanel" aria-labelledby="tab1">
  <h1>Hız göstergesini her saniye not etsen…</h1>
  <p class="lead">Geçen haftanın hazırlık sorusu: Kırmızı ışıkta duran bir otomobil yeşil yanınca hızlanıyor. Hız göstergesini her saniye not ettiğini düşün: 0, 3, 6, 9, 12 m/s (yaklaşık 0, 11, 22, 32, 43 km/sa). Bu noktaları yatay eksende zaman, düşey eksende hız olacak biçimde işaretlersen hepsi <b>bir doğrunun üstüne</b> düşer: hız her saniye aynı miktarda (3 m/s) artıyor. Bu doğrunun eğimi H6'da tanımladığımız <b>ivmedir</b>; doğrunun altında kalan üçgenin alanı (½ · 4 s · 12 m/s = 24 m) ise otomobilin bu 4 saniyede <b>aldığı yoldur</b>. Bu haftanın konusu bu grafik: <b>hız-zaman grafiği</b>.</p>
  <div class="card">
    <p>H6'da ivmeyi yalnızca tanım olarak verdik: a = Δv/Δt. H7'de hareketi konum-zaman grafiğiyle anlattık ve eğri grafiklerde hızın değiştiğini yalnızca nitel olarak gördük. Bu hafta iki ipliği birleştiriyoruz: önce <b>sabit hızlı hareketi</b> (düzgün doğrusal hareket) bir denklemle yazacağız, sonra hızın düzgün değiştiği <b>ivmeli harekete</b> geçeceğiz. Hız-zaman grafiğinin <b>eğimi ivmeyi</b>, <b>altındaki alan yer değiştirmeyi</b> verecek. Son olarak çok karıştırılan bir soruyu tartışacağız: "Yavaşlama, negatif ivme demek midir?"</p>
  </div>
  <div class="box life"><div class="t">Merak sorusu</div>Okul önünden 36 km/sa (10 m/s) ile geçen bir otomobil ile 72 km/sa (20 m/s) ile geçen bir otomobilin sürücüleri aynı anda yola fırlayan bir top görüp frene basıyor. Hızı iki katı olan otomobilin durma mesafesi de iki katı mıdır? Cevap "hayır, çok daha fazla": nedenini hız-zaman grafiğinden okuyacağız (Günlük yaşam 2 ve Etkileşim sekmesi).</div>
  <div class="box def"><div class="t">Bu haftanın hedefleri (MEB Ünite 2 · Kuvvet ve Hareket)</div>Sabit hızlı hareketi x = x₀ + v·t ile tanımlamak ve konum-zaman ile hız-zaman grafiklerinde göstermek · ivmeyi hızın birim zamandaki değişimi olarak hesaplamak ve birimini (m/s²) yorumlamak · ivmesi sabit harekette hızı v = v₀ + a·t ile bulmak · hız-zaman grafiğinde eğimin ivmeyi, grafik ile zaman ekseni arasındaki alanın yer değiştirmeyi verdiğini açıklamak ve kullanmak; t ekseninin altındaki alanın anlamını yorumlamak · hızlanma ve yavaşlamayı hız ile ivmenin yönlerini karşılaştırarak belirlemek ("yavaşlama = negatif ivme" yanılgısını tartışmak) · konum-zaman ve hız-zaman grafikleri arasında iki yönlü dönüşüm yapmak.</div>
  <div class="box warn"><div class="t">Bu haftanın sınırları</div>Hareket tek bir doğru boyuncadır (doğrusal). İvme ya sabittir ya da bölüm bölüm sabittir (grafikler düz parçalardan oluşur). Yer değiştirmeyi formül ezberleyerek değil, hız-zaman grafiğinin alanından buluyoruz; Δx = v₀·t + ½·a·t² yalnızca bir fen lisesi kutusunda, alanın cebirsel yazılışı olarak geçiyor. Frenleme ivmesini bu hafta "verilen bir değer" olarak kullanıyoruz; bu ivmeyi sağlayan sürtünme kuvveti ve sürtünme katsayısı Hafta 9'un konusu. Serbest düşme ve yukarı atış örneklerinde hava direnci yok sayılır ve H6'daki gibi <b>g = 10 m/s²</b> alınır.</div>
  <div class="nextbtn"><button class="btn" data-done="1" data-go="2">Anladım, hatırlatmaya geç →</button></div>
</section>
<section class="tab" id="t2" role="tabpanel" aria-labelledby="tab2">
  <h2>Hatırlatma ve aralıklı tekrar</h2>
  <div class="grid2">
    <div class="card"><b>Geçen haftadan: konum-zaman grafiği</b><p>Konum-zaman grafiğinin eğimi hızdır: yükselen doğru +x yönünde, alçalan doğru −x yönünde sabit hız, yatay doğru durma. Kirişin eğimi ortalama hız, teğetin eğimi anlık hız. Dikleşen eğri hızlanma, yatıklaşan eğri yavaşlama demektir. Bu hafta hızın <em>nasıl</em> değiştiğini sayılarla ölçüyoruz ve hızı doğrudan grafiğe koyuyoruz.</p></div>
    <div class="card"><b>2 hafta önce: ivme ve F = m·a</b><p>İvme hızın değişim hızıdır: a⃗ = Δv⃗/Δt, birimi m/s². Net kuvvet ivmeyi belirler (F⃗<sub>net</sub> = m·a⃗) ve ivme net kuvvetle aynı yöndedir. İvme hızla aynı yöndeyse cisim hızlanır, zıt yöndeyse yavaşlar. Bu hafta bu cümleyi <b>işaretlerle</b> yazacak ve ivmeyi hız-zaman grafiğinin eğimi olarak göreceğiz.</p></div>
    <div class="card"><b>4 hafta önce: vektör çıkarma</b><p>Hız değişimi bir vektör farkıdır: Δv⃗ = v⃗<sub>son</sub> − v⃗<sub>ilk</sub> (H4). Tek doğrultuda bunu işaretlerle yaparız: 15 m/s doğuya giden bir tekne 5 m/s batıya gidiyorsa Δv = (−5) − (+15) = −20 m/s. İvmenin işareti de bu farkın işaretidir.</p></div>
    <div class="card"><b>Dersler arası köprü: Matematik H5-H6-H8</b><p>Sabit ivmede hız v = v₀ + a·t, doğrusal bir fonksiyondur (Mat H5: f(x) = ax + b): b = v₀ başlangıç hızı, eğim a = ivme. "Fren yapan araç ne zaman durur?" sorusu doğrusal bir denklemdir: 15 − 3t = 0 → t = 5 s. "Hızı ne zaman 6 m/s'nin altına iner?" ise bir eşitsizliktir: 15 − 3t &lt; 6 → −3t &lt; −9 → t &gt; 3 s (Mat H8: negatif sayıya bölünce eşitsizlik yön değiştirir). Alan hesaplarında ortaokuldan bildiğin dikdörtgen, üçgen ve yamuk alanlarını kullanacağız.</p></div>
  </div>
  <h3>Aralıklı tekrar (3 soru, anında geri bildirim)</h3>
  <div id="miniQuiz"></div>
  <div class="nextbtn"><button class="btn" data-done="2" data-go="3">Konu anlatımına geç →</button></div>
</section>
<section class="tab" id="t3" role="tabpanel" aria-labelledby="tab3">
  <h2>Konu anlatımı</h2>
  <h3>3.1 Düzgün doğrusal hareket (sabit hızlı hareket)</h3>
  <p>Bir cisim düz bir doğru boyunca, hızının büyüklüğünü ve yönünü hiç değiştirmeden gidiyorsa hareketine <b>düzgün doğrusal hareket</b> denir. Hız sabit olduğu için eşit sürelerde eşit yer değiştirmeler yapar: Δx = v·Δt. Başlangıçta (t = 0) x₀ konumunda olan cismin t anındaki konumu:</p>
  <div class="formula"><div class="m">x = x₀ + v·t &nbsp;&nbsp;·&nbsp;&nbsp; Δx = v·Δt &nbsp;&nbsp;·&nbsp;&nbsp; a = 0</div><div class="why">Bu, Matematik H5'teki doğrusal fonksiyondur: başlangıç değeri x₀, eğim v. Hız sabitse ivme sıfırdır; H5-H6'ya göre net kuvvet de sıfırdır.</div></div>
  <ol class="steps">
    <li>İzmit'te bir tramvay, referans aldığımız yaya geçidinin 120 m doğusundan (x₀ = +120 m) batıya doğru sabit 6 m/s süratle gidiyor. Doğu + olduğundan v = −6 m/s ve x = 120 − 6t.<div class="why">Hızın işareti yönü taşır; denklemde eksi işaretini unutmak, tramvayı ters yöne göndermek demektir.</div></li>
    <li>t = 10 s: x = 120 − 60 = 60 m · t = 20 s: x = 0, tramvay yaya geçidinin önünden <b>geçiyor</b> · t = 30 s: x = −60 m, geçidin 60 m batısında.</li>
    <li>0–30 s arasındaki yer değiştirme: Δx = (−60) − (+120) = −180 m = v·Δt = (−6) · 30.<div class="why">İki yol aynı sonucu verir: konumların farkı ya da hız çarpı süre.</div></li>
  </ol>
  %%FIGT%%
  <p>Sağdaki grafik aynı hareketin <b>hız-zaman grafiğidir</b>: yatay eksende zaman, düşey eksende hız. Hız sabit olduğu için grafik t eksenine paralel bir doğrudur ve t ekseninin <b>altındadır</b> (hız negatif, hareket −x yönünde). Doğru ile t ekseni arasında kalan dikdörtgenin alanı "yükseklik × genişlik" = v · Δt = (−6) · 30 = −180 m, yani tam olarak yer değiştirmedir. Bu rastlantı değil: 3.4'te her hız-zaman grafiği için geçerli olduğunu göreceğiz.</p>
  <div class="box warn"><div class="t">Tuzak: "Grafik yatay, demek ki cisim duruyor"</div>Bu yargı yalnız <b>konum-zaman</b> grafiği için doğrudur. Hız-zaman grafiğinde yatay doğru <b>sabit hız</b> demektir; cismin durduğunu gösteren hız-zaman grafiği t ekseninin kendisidir (v = 0). Bir grafiği okumadan önce her zaman eksenlerin adını oku.</div>

  <h3>3.2 İvme kavramı ve birimi</h3>
  <p>Hızı değişen harekette "hız ne kadar çabuk değişiyor?" sorusunun cevabı <b>ivmedir</b> (H6):</p>
  <div class="formula"><div class="m">a = Δv / Δt = (v<sub>son</sub> − v<sub>ilk</sub>) / (t<sub>son</sub> − t<sub>ilk</sub>)</div><div class="why">Birim: (m/s)/s = m/s². "3 m/s²" şöyle okunur: hız <b>her saniye 3 m/s</b> değişir. "Her saniye 3 m gider" değil! İvme vektöreldir; tek doğrultuda işaretiyle yazılır.</div></div>
  <div style="overflow-x:auto"><table>
    <tr><th>Durum (yaklaşık, varsayılan değerler)</th><th>Hız değişimi</th><th>İvme</th></tr>
    <tr><td>Otomobil 0'dan 100 km/sa'e (≈ 27,8 m/s) 10 s'de çıkıyor</td><td>+27,8 m/s, 10 s</td><td>≈ 2,8 m/s²</td></tr>
    <tr><td>Şehir otobüsü duraktan kalkıyor: 0 → 10 m/s, 10 s</td><td>+10 m/s, 10 s</td><td>1 m/s²</td></tr>
    <tr><td>Körfez'de bir liman vinci konteyneri kaldırmaya başlıyor: 0 → 0,5 m/s, 2 s</td><td>+0,5 m/s, 2 s</td><td>0,25 m/s²</td></tr>
    <tr><td>Serbest düşen cisim (hava direnci yok, H6)</td><td>her saniye 10 m/s</td><td>g = 10 m/s²</td></tr>
    <tr><td>Kuru asfaltta sert fren: 20 m/s → 0, 4 s</td><td>−20 m/s, 4 s</td><td>−5 m/s²</td></tr>
    <tr><td>Sabit hızla giden tren</td><td>0</td><td>0</td></tr>
  </table></div>
  <p><b>Sabit ivmeli (düzgün değişen) hareket.</b> İvme sabitse hız her saniye aynı miktarda değişir; t = 0'da hızı v₀ olan cismin t anındaki hızı:</p>
  <div class="formula"><div class="m">v = v₀ + a·t</div><div class="why">Tanımdan: a = (v − v₀)/t → v − v₀ = a·t. Bu bir doğrusal fonksiyondur: hız-zaman grafiği eğimi a olan bir doğrudur.</div></div>
  <ol class="steps">
    <li>Bir bisikletli 4 m/s hızla giderken pedala yüklenip 1,5 m/s² ivmeyle hızlanıyor. 6 s sonra hızı: v = 4 + 1,5 · 6 = <b>13 m/s</b>.</li>
    <li>15 m/s ile giden bir araç 3 m/s² ile yavaşlıyor (a = −3 m/s²): v = 15 − 3t. Durduğu an: 15 − 3t = 0 → <b>t = 5 s</b>.<div class="why">Hız ile ivme zıt yönlü: hız her saniye 3 m/s azalıyor. Araç durunca fren de biter; denklem yalnız fren sürerken geçerlidir.</div></li>
  </ol>
  <div class="box warn"><div class="t">Tuzaklar</div>1) <b>İvmeyi v/t ile hesaplamak:</b> 10 m/s'den 28 m/s'ye 6 s'de çıkan aracın ivmesi 28/6 değil, (28 − 10)/6 = 3 m/s²'dir; ilk hız unutulmaz. &nbsp; 2) <b>Büyük hız = büyük ivme değildir:</b> 30 m/s ile sabit giden trenin ivmesi sıfırdır; duraktan yeni kalkan otobüsün hızı küçük ama ivmesi sıfır değildir.</div>

  <h3>3.3 Hız-zaman grafiği: eğim = ivme</h3>
  <p>Aşağıdaki grafik, geçen haftanın kiriş-teğet simülasyonundaki otomobilin hız-zaman grafiği: kırmızı ışıktan kalkıyor, sabit hızla gidiyor, sonraki ışıkta duruyor.</p>
  %%FIGV%%
  <ol class="steps">
    <li><b>0–4 s:</b> hız 0'dan 12 m/s'ye düzgün artıyor. Eğim = Δv/Δt = 12/4 = <b>3 m/s²</b> = ivme. Hız ve ivme aynı işaretli: <b>hızlanıyor</b>.</li>
    <li><b>4–7 s:</b> grafik yatay: hız 12 m/s'de sabit, eğim = <b>0</b>, ivme sıfır.<div class="why">Hız-zaman grafiğinde yatay = sabit hız (durma değil!).</div></li>
    <li><b>7–10 s:</b> hız 12 m/s'den 0'a iniyor. Eğim = (0 − 12)/(10 − 7) = <b>−4 m/s²</b>. Hız pozitif, ivme negatif: <b>yavaşlıyor</b> ve t = 10 s'de duruyor.</li>
  </ol>
  <div class="box def"><div class="t">Hız-zaman grafiğini okumanın dört sorusu</div>1) <b>Hangi yönde gidiyor?</b> Grafik t ekseninin üstündeyse +x, altındaysa −x yönünde. &nbsp; 2) <b>İvmesi ne?</b> Eğim: yükselen doğru a &gt; 0, alçalan doğru a &lt; 0, yatay doğru a = 0. &nbsp; 3) <b>Hızlanıyor mu, yavaşlıyor mu?</b> Grafik t ekseninden uzaklaşıyorsa (sürat artıyor) hızlanıyor, t eksenine yaklaşıyorsa yavaşlıyor. &nbsp; 4) <b>Ne kadar yol aldı?</b> Grafik ile t ekseni arasındaki alan (3.4).</div>
  <div class="box warn"><div class="t">Tuzak: "İki hız-zaman doğrusu kesişiyorsa araçlar karşılaşır"</div>Konum-zaman grafiğinde kesişim "aynı anda aynı konum" demekti (H7). Hız-zaman grafiğinde kesişim yalnız <b>aynı anda aynı hız</b> demektir; araçların nerede olduğunu söylemez. Karşılaşmayı alanlar söyler (Çözümlü F1).</div>

  <h3>3.4 Alan = yer değiştirme</h3>
  <p>Hız sabitken Δx = v · Δt, hız-zaman grafiğinde bir dikdörtgenin alanıydı. Hız değişirken de aynı fikir çalışır: zamanı çok kısa aralıklara (şeritlere) böl. Her ince şeritte hız neredeyse sabittir, o şeritteki yer değiştirme ≈ v · Δt, yani ince bir dikdörtgenin alanıdır. Bütün şeritleri toplayınca grafiğin altındaki alanı buluruz:</p>
  <div class="formula"><div class="m">Δx = hız-zaman grafiği ile t ekseni arasındaki alan</div><div class="why">t ekseninin üstündeki alan + (ileri), altındaki alan − (geri) sayılır: toplam, yer değiştirmedir. Alınan yol ise alanların büyüklüklerinin toplamıdır.</div></div>
  <ol class="steps">
    <li>Yukarıdaki otomobil: 0–4 s üçgen ½ · 4 · 12 = <b>24 m</b>; 4–7 s dikdörtgen 3 · 12 = <b>36 m</b>; 7–10 s üçgen ½ · 3 · 12 = <b>18 m</b>.<div class="why">Toplam 78 m: H7'deki konum-zaman eğrisinde bu otomobilin t = 10 s'deki konumu da 78 m'ydi. İki grafik aynı hareketi anlatıyor.</div></li>
    <li>Ortalama hız = 78 m / 10 s = <b>7,8 m/s</b>. Otomobil yön değiştirmediği için yol da 78 m.</li>
    <li><b>Sabit ivmede kısa yol:</b> hız v₀'dan v'ye düzgün değişiyorsa alan bir yamuktur: Δx = (v₀ + v)/2 · Δt. Yani yalnız sabit ivmede ortalama hız = (v₀ + v)/2.<div class="why">Hız düzgün değişmiyorsa (örneğin önce hızlanıp sonra sabit gidiyorsa) bütün hareket için (v<sub>ilk</sub> + v<sub>son</sub>)/2 yanlış sonuç verir: otomobil için (0 + 0)/2 = 0 olurdu!</div></li>
  </ol>
  <div class="box def"><div class="t">Fen lisesi: alanın cebirsel yazılışı</div>v₀ ile başlayıp sabit a ivmesiyle t süre giden cismin grafiğinin altı, yüksekliği v₀ olan bir dikdörtgen (v₀·t) ile üstünde bir üçgenden (½ · t · a·t) oluşur: <b>Δx = v₀·t + ½·a·t²</b>. Örnek: v₀ = 4 m/s, a = 1,5 m/s², t = 6 s → 24 + 27 = 51 m; yamuktan: (4 + 13)/2 · 6 = 51 m. Formülü ezberlemen gerekmez; grafiği çizip alanı hesaplamak her zaman çalışır.</div>
  <div class="sim">
    <h3>Hız-zaman grafiği: alan hesaplayıcı</h3>
    <div class="hint">Dört sürgüyle t = 0, 4, 8 ve 12 s'deki hızları seç; aradaki parçalar düz doğrularla birleşir (her parçada ivme sabit). "Başlangıç" ve "Bitiş" sürgüleri alanı hesaplanacak aralığı seçer. Turuncu alan t ekseninin üstünde (+x yönünde hareket), mavi alan altında (−x yönünde hareket). "Şeritler" düğmesi alanı ince dikdörtgenlere böler: her şeridin yüksekliği, şeridin başındaki hızdır (bisiklet uygulamasının her saniye hız kaydetmesi gibi). Düğmeye bastıkça şeritler incelir. Görev: (1) Şerit toplamı gerçek alana nasıl yaklaşıyor? (2) "Yön değiştirme" ayarında yer değiştirme ile yol neden farklı? (3) Δx = 0 olan ama yolu sıfır olmayan bir grafik kur.</div>
    <div class="ctrl">
      <label>v(0) <input type="range" id="alV0" min="-12" max="12" step="1" value="0" style="width:110px"><output id="alV0o">0</output></label>
      <label>v(4 s) <input type="range" id="alV1" min="-12" max="12" step="1" value="12" style="width:110px"><output id="alV1o">12</output></label>
      <label>v(8 s) <input type="range" id="alV2" min="-12" max="12" step="1" value="12" style="width:110px"><output id="alV2o">12</output></label>
      <label>v(12 s) <input type="range" id="alV3" min="-12" max="12" step="1" value="0" style="width:110px"><output id="alV3o">0</output></label>
      <span style="font-size:14px">(m/s)</span>
    </div>
    <div class="ctrl">
      <label>Başlangıç <input type="range" id="alTa" min="0" max="12" step="0.5" value="0"><output id="alTao">0</output> s</label>
      <label>Bitiş <input type="range" id="alTb" min="0" max="12" step="0.5" value="12"><output id="alTbo">12</output> s</label>
    </div>
    <div class="ctrl"><button id="alStrip">Şeritler: kapalı</button><button class="alt" data-alp="0">Kalkış-gidiş-duruş</button><button class="alt" data-alp="1">Sabit hız</button><button class="alt" data-alp="2">Yön değiştirme</button><button class="alt" data-alp="3">Fren</button></div>
    <div class="svgwrap"><svg id="alSvg" viewBox="0 0 720 390" role="img" aria-label="Hız-zaman grafiği, altındaki alan ve şeritler"></svg></div>
    <div class="readout" id="alOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Hız-zaman grafiğinin altındaki alanın yer değiştirme olduğunu: her ince şerit "hız × kısa süre" kadar yer değiştirmedir ve şeritler inceldikçe toplamları gerçek alana yaklaşır. t ekseninin altındaki (mavi) alan −x yönündeki harekettir; yer değiştirmeye eksi, yola artı olarak katılır. Bu yüzden yön değiştiren bir harekette yol, yer değiştirmenin büyüklüğünden büyüktür. Her parçanın eğimi o parçadaki ivmedir.</div>

  <h3>3.5 Yavaşlama = negatif ivme mi? İşaret tartışması</h3>
  <p>Günlük dilde "negatif ivme" çoğu zaman "yavaşlama" anlamında kullanılır. Fizikte bu eşitlik <b>her zaman doğru değildir</b>, çünkü ivmenin işareti yalnızca ivmenin <b>yönünü</b> söyler ve bu yön, bizim hangi yönü + seçtiğimize bağlıdır. Hızlanma ya da yavaşlama ise hız ile ivmenin <b>birbirine göre</b> yönüne bağlıdır:</p>
  <div style="overflow-x:auto"><table>
    <tr><th>Hız v</th><th>İvme a</th><th>Yönleri</th><th>Hareket</th></tr>
    <tr><td>+ (ileri)</td><td>+</td><td>aynı</td><td><b>Hızlanıyor</b> (+x yönünde)</td></tr>
    <tr><td>+ (ileri)</td><td>−</td><td>zıt</td><td><b>Yavaşlıyor</b> (+x yönünde)</td></tr>
    <tr><td>− (geri)</td><td>−</td><td>aynı</td><td><b>Hızlanıyor</b> (−x yönünde) · ivme negatif ama hızlanma!</td></tr>
    <tr><td>− (geri)</td><td>+</td><td>zıt</td><td><b>Yavaşlıyor</b> (−x yönünde) · ivme pozitif ama yavaşlama!</td></tr>
  </table></div>
  <div class="formula"><div class="m">v ve a aynı işaretli → hızlanma · zıt işaretli → yavaşlama</div><div class="why">Hız-zaman grafiğinde: grafik t ekseninden uzaklaşıyorsa hızlanma, eksene yaklaşıyorsa yavaşlama. Pozitif yönü ters çevirirsen bütün hız ve ivmelerin işareti değişir, ama hızlanma/yavaşlama değişmez.</div></div>
  <p><b>Örnek: park yerinden geri çıkan otomobil.</b> İleri yön + olsun. Otomobil geri viteste 2 s'de 3 m/s'ye çıkıyor, 3 s bu hızla geri gidiyor, sonra 2 s'de duruyor.</p>
  %%FIGR%%
  <ol class="steps">
    <li>0–2 s: v 0'dan −3 m/s'ye; a = (−3 − 0)/2 = <b>−1,5 m/s²</b>. İvme negatif ama otomobil <b>hızlanıyor</b> (sürati 0'dan 3 m/s'ye çıkıyor).</li>
    <li>2–5 s: v = −3 m/s sabit, <b>a = 0</b>.</li>
    <li>5–7 s: v −3'ten 0'a; a = (0 − (−3))/2 = <b>+1,5 m/s²</b>. İvme pozitif ama otomobil <b>yavaşlıyor</b>.<div class="why">Grafik bu bölümde t eksenine yaklaşıyor: sürat azalıyor. Yer değiştirme: alan = −(3 + 9 + 3) = −15 m, yani 15 m geri.</div></li>
  </ol>
  <div class="box warn"><div class="t">İki yanılgı daha</div>1) <b>"Hız sıfırsa ivme de sıfırdır."</b> Yukarı atılan bir top (g = 10 m/s², hava direnci yok) 20 m/s ile atılırsa 2 s sonra tepede bir an durur (v = 0), ama ivmesi o anda da 10 m/s² aşağı doğrudur; ivme sıfır olsaydı top tepede asılı kalırdı. Bu yüzden top yükselirken yavaşlar, inerken hızlanır, ivmesi hep aynıdır. &nbsp; 2) <b>"İvme sıfırsa cisim durur."</b> İvme sıfırsa hız <em>değişmez</em>; cisim sabit hızla gidebilir.</div>
  <div class="sim">
    <h3>İvme kaydırıcı ile araba</h3>
    <div class="hint">İlk hızı (v₀) ve ivmeyi (a) seç; + yön sağ. "Oynat" ile 8 saniyelik hareketi izle ya da "Zaman" sürgüsüyle gez. Turuncu ok hız, mavi ok ivme; yeşil noktalar aracın 1 s arayla konumları (aralıklar büyüyorsa hızlanma, küçülüyorsa yavaşlama). Altta hız-zaman ve konum-zaman grafikleri aynı anda çizilir. "Durunca dur" seçiliyse fren yapan araç durduğunda fren de biter; kapalıysa ivme 8 s boyunca sabit kalır (yukarı atılan top gibi). Görevlerden birini seç, ayarlarını yap ve "Kontrol et".</div>
    <div class="ctrl">
      <label>v₀ <input type="range" id="ivV0" min="-10" max="10" step="1" value="10"><output id="ivV0o">10</output> m/s</label>
      <label>a <input type="range" id="ivA" min="-4" max="4" step="0.5" value="-2.5"><output id="ivAo">−2,5</output> m/s²</label>
      <label>Zaman <input type="range" id="ivT" min="0" max="8" step="0.1" value="0"><output id="ivTo">0</output> s</label>
    </div>
    <div class="ctrl"><button id="ivPlay">▶ Oynat</button><label><input type="checkbox" id="ivStop" checked> Durunca dur (fren)</label></div>
    <div class="ctrl"><button class="alt" data-ivp="0">İleri hızlanma</button><button class="alt" data-ivp="1">İleri fren</button><button class="alt" data-ivp="2">Geri vites</button><button class="alt" data-ivp="3">Geri giderken fren</button><button class="alt" data-ivp="4">Top gibi: git ve dön</button></div>
    <div class="ctrl"><button class="alt" data-ivg="0">Görev 1</button><button class="alt" data-ivg="1">Görev 2</button><button class="alt" data-ivg="2">Görev 3</button><button id="ivCheck">Kontrol et</button></div>
    <div class="svgwrap"><svg id="ivSvg" viewBox="0 0 720 430" role="img" aria-label="Yoldaki araba, hız ve ivme okları, hız-zaman ve konum-zaman grafikleri"></svg></div>
    <div class="readout" id="ivOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Hızlanma ve yavaşlamanın ivmenin işaretine değil, hız ile ivmenin aynı ya da zıt yönlü olmasına bağlı olduğunu: oklar aynı yönü gösterdiğinde araba hızlanır, zıt yönü gösterdiğinde yavaşlar. Negatif ivmeyle hızlanan ve pozitif ivmeyle yavaşlayan hareketler kurabilirsin. Hız-zaman grafiğinin eğimi her an ivmeye eşittir; araba bir an durduğunda (v = 0) ivme sıfır olmayabilir ve hareket yön değiştirir. Konum-zaman grafiğinde hızlanma dikleşen, yavaşlama yatıklaşan eğri olarak görünür.</div>

  <h3>3.6 Grafik dönüşümü: x-t ↔ v-t</h3>
  <p>Aynı hareket iki grafikle anlatılabilir ve biri bilinirse öteki çizilebilir. Aşağıda 3.3'teki otomobilin iki grafiği aynı zaman ekseninde.</p>
  %%FIGXV%%
  <div style="overflow-x:auto"><table>
    <tr><th>Hareket</th><th>Konum-zaman (x-t)</th><th>Hız-zaman (v-t)</th></tr>
    <tr><td>Duruyor</td><td>yatay doğru</td><td>t ekseninin kendisi (v = 0)</td></tr>
    <tr><td>Sabit hız, +x yönünde</td><td>yükselen doğru</td><td>t ekseninin üstünde yatay doğru</td></tr>
    <tr><td>Sabit hız, −x yönünde</td><td>alçalan doğru</td><td>t ekseninin altında yatay doğru</td></tr>
    <tr><td>+x yönünde hızlanıyor</td><td>yükselen, dikleşen eğri</td><td>eksenin üstünde yükselen doğru</td></tr>
    <tr><td>+x yönünde yavaşlıyor</td><td>yükselen, yatıklaşan eğri</td><td>eksenin üstünde, eksene inen doğru</td></tr>
    <tr><td>Bir an durup yön değiştiriyor</td><td>tepe ya da çukur (teğet yatay)</td><td>t eksenini kesiyor</td></tr>
  </table></div>
  <ol class="steps">
    <li><b>x-t → v-t:</b> x-t grafiğinin her bölümündeki eğimi (hızı) oku ve o değeri v-t grafiğine yaz. Düz bölümler v-t'de yatay doğru olur.<div class="why">Eğim = hız (H7). x-t'deki düz doğru sabit hız demektir, v-t'de yükselen doğru değil!</div></li>
    <li><b>v-t → x-t:</b> x₀'dan başla, her bölümün alanını konuma ekle. v &gt; 0 iken x artar, v &lt; 0 iken azalır, v-t t eksenini kestiğinde x-t tepe ya da çukur yapar.<div class="why">v-t grafiği başlangıç konumunu söylemez: aynı v-t grafiğine yukarı-aşağı kaydırılmış sonsuz x-t grafiği karşılık gelir. x₀ ayrıca verilmelidir.</div></li>
  </ol>
  <div class="box warn"><div class="t">Tuzak: şekli kopyalamak</div>"x-t eğik bir doğruysa v-t de eğik bir doğrudur" ya da "x-t tepe yapıyorsa v-t de tepe yapar" düşünceleri en sık yapılan dönüşüm hatasıdır. İki grafik aynı şekilde olmak zorunda değildir: x-t'nin <b>eğimi</b> v-t'nin <b>değeridir</b>. x-t'nin tepe yaptığı anda v-t sıfırdan geçer.</div>
  <div class="nextbtn"><button class="btn" data-done="3" data-go="4">Günlük yaşam örneklerine geç →</button></div>
</section>
<section class="tab" id="t4" role="tabpanel" aria-labelledby="tab4">
  <h2>Günlük yaşamdan örnekler</h2>
  <div class="card"><h3 style="margin-top:0">1 · İzmit'te yeşil ışık: otomobil ve otobüs</h3>
    <p><b>Durum:</b> Bir kavşakta ışık yeşile dönüyor. Bir otomobil 5 s'de 0'dan 15 m/s'ye (54 km/sa) düzgün hızlanıyor; yanındaki şehir otobüsü ise 1 m/s² ile hızlanıyor (değerler varsayımdır).</p>
    <p><b>Kavramla bağ:</b> Hız-zaman grafiklerinin ikisi de orijinden çıkan doğrulardır; eğimleri ivme, altlarındaki üçgenler alınan yoldur.</p>
    <p><b>Hesap:</b> Otomobil: a = 15/5 = 3 m/s², 5 s'de yol = ½ · 5 · 15 = 37,5 m. Otobüs: 5 s sonra hızı 1 · 5 = 5 m/s, yolu ½ · 5 · 5 = 12,5 m. Otobüste ayakta duran 60 kg'lık bir yolcunun otobüsle birlikte hızlanması için 60 · 1 = 60 N yeter; otomobilin ivmesinde 60 · 3 = 180 N gerekirdi (H6: F = m·a).</p>
    <p><b>Sonuç:</b> Otobüsler bilerek yavaş hızlanır: ayakta duran yolcuların tutunarak sağlayabileceği kuvvet sınırlıdır. Aynı sürede otobüs, otomobilin aldığı yolun üçte birini alır; ivme üç kat küçük olduğu için alan da üç kat küçüktür.</p></div>
  <div class="card"><h3 style="margin-top:0">2 · Durma mesafesi ve telefon</h3>
    <p><b>Durum:</b> Merak sorusu: okul önünde 10 m/s ve 20 m/s ile giden iki otomobil. Sürücünün tehlikeyi görüp frene basması (tepki süresi) yaklaşık 1 s sürüyor; frene basınca araç 5 m/s² ile yavaşlıyor (kuru yol için varsayım).</p>
    <p><b>Kavramla bağ:</b> Durma mesafesi iki parçadır: tepki süresinde araç hâlâ sabit hızla gider (hız-zaman grafiğinde <b>dikdörtgen</b>), sonra düzgün yavaşlar (<b>üçgen</b>). Toplam alan, durma mesafesidir.</p>
    <p><b>Hesap:</b> 10 m/s: tepki yolu 10 · 1 = 10 m; fren süresi 10/5 = 2 s, fren yolu ½ · 2 · 10 = 10 m; toplam <b>20 m</b>. 20 m/s: tepki yolu 20 m; fren süresi 4 s, fren yolu ½ · 4 · 20 = 40 m; toplam <b>60 m</b>, yani üç katı. Sürücü telefona baktığı için tepki süresi 2 s olursa: 40 + 40 = <b>80 m</b>.</p>
    <p><b>Sonuç:</b> Hız iki katına çıkınca tepki yolu iki katına, fren yolu ise <b>dört katına</b> çıkar: üçgenin hem tabanı (fren süresi) hem yüksekliği (hız) iki katı olur. Okul ve yaya geçidi önlerinde düşük hız sınırlarının ve "direksiyondayken telefona bakma" uyarısının fiziksel nedeni budur.</p></div>
  <div class="card"><h3 style="margin-top:0">3 · Kartepe inişi: bisiklet uygulaması mesafeyi nasıl ölçer?</h3>
    <p><b>Durum:</b> Bir bisikletli Kartepe'den inerken pedal çevirmeden 4 m/s'den 14 m/s'ye 10 s'de düzgün hızlanıyor. Telefonundaki uygulama hızı her saniye kaydediyor: 4, 5, 6, …, 13, 14 m/s.</p>
    <p><b>Kavramla bağ:</b> Uygulama mesafeyi, her kayıttaki hızı kayıtlar arasındaki süreyle çarpıp toplayarak bulur: bu, hız-zaman grafiğinin altını şeritlere bölmektir (3.4 ve alan hesaplayıcı).</p>
    <p><b>Hesap:</b> İvme (14 − 4)/10 = 1 m/s². Saniyelik şeritler (her saniyenin başındaki hız): 4 + 5 + … + 13 = 85 m. Gerçek alan (yamuk): (4 + 14)/2 · 10 = 90 m. Yarım saniyede bir kayıt yapılsaydı şerit toplamı 87,5 m olurdu.</p>
    <p><b>Sonuç:</b> Kayıtlar sıklaştıkça şerit toplamı gerçek alana (90 m) yaklaşır. Hızı sürekli değişen harekette "hız × süre" tek başına kullanılamaz; ama kısa aralıklarda kullanılıp toplanabilir. Alan fikri, hesap makinesindeki "toplama"nın fizikteki karşılığıdır.</p></div>
  <div class="card"><h3 style="margin-top:0">4 · Deprem: ivme kaydından yer değiştirmeye</h3>
    <p><b>Durum:</b> Deprem istasyonlarındaki ivmeölçerler (telefonlarda da küçük ivmeölçerler vardır) zeminin ivmesini kaydeder. Kocaeli'deki bir istasyonun kaydını çok basitleştirelim: zemin 0,5 s boyunca +2 m/s², sonraki 1 s boyunca −2 m/s², son 0,5 s boyunca yine +2 m/s² ivmeyle sallanıyor.</p>
    <p><b>Kavramla bağ:</b> İvmeden hız-zaman grafiği (her bölümde hız, ivme × süre kadar değişir), hız-zaman grafiğinin alanından da yer değiştirme bulunur.</p>
    <p><b>Hesap:</b> Hız: 0 → 1 m/s (0,5 s'de), 1 → −1 m/s (1 s'de), −1 → 0 (0,5 s'de). Hız-zaman grafiği t = 1 s'de t eksenini kesiyor: 0–1 s üçgen ½ · 1 · 1 = +0,5 m, 1–2 s üçgen −0,5 m. Zemin 50 cm bir yöne gidip 1. saniyede durup geri dönüyor ve 2. saniyede başladığı yere geliyor. 2 m/s², g'nin yaklaşık 0,2 katıdır.</p>
    <p><b>Sonuç:</b> Mühendisler binaların ve deprem izolatörlerinin tasarımında bu tür kayıtlardan hesaplanan hız ve yer değiştirmeleri kullanır. Gerçek kayıtlar çok daha karmaşıktır, ama yöntem aynıdır: eğim ve alan.</p></div>
  <div class="nextbtn"><button class="btn" data-done="4" data-go="5">Etkileşimli materyale geç →</button></div>
</section>
<section class="tab" id="t5" role="tabpanel" aria-labelledby="tab5">
  <h2>Etkileşimli materyal</h2>
  <div class="sim">
    <h3>Grafik dönüştürücü: x-t ↔ v-t</h3>
    <div class="hint">Hareket 10 s sürüyor. "Düzenle" modunda t = 0; 2,5; 5; 7,5; 10 s'deki hızları ve başlangıç konumunu seç: üstte konum-zaman, altta hız-zaman grafiği aynı anda çizilir; turuncu bölümlerde cisim +x yönünde, mavi bölümlerde −x yönünde gidiyor. "Zaman" sürgüsüyle iki grafikte aynı anı izle. Sonra kendini dene: "x-t → v-t sorusu" bir konum-zaman grafiği verir ve üç hız-zaman grafiğinden doğrusunu seçmeni ister; "v-t → x-t sorusu" tersini yapar. Seçeneklerden biri şekli kopyalar, biri yönleri ters çevirir.</div>
    <div class="ctrl" id="gdEd1">
      <label>v(0) <input type="range" id="gdU0" min="-4" max="4" step="1" value="2" style="width:90px"><output id="gdU0o">2</output></label>
      <label>v(2,5) <input type="range" id="gdU1" min="-4" max="4" step="1" value="4" style="width:90px"><output id="gdU1o">4</output></label>
      <label>v(5) <input type="range" id="gdU2" min="-4" max="4" step="1" value="4" style="width:90px"><output id="gdU2o">4</output></label>
      <label>v(7,5) <input type="range" id="gdU3" min="-4" max="4" step="1" value="0" style="width:90px"><output id="gdU3o">0</output></label>
      <label>v(10) <input type="range" id="gdU4" min="-4" max="4" step="1" value="-2" style="width:90px"><output id="gdU4o">−2</output></label>
      <span style="font-size:14px">(m/s)</span>
    </div>
    <div class="ctrl" id="gdEd2">
      <label>x₀ <input type="range" id="gdX0" min="-10" max="10" step="5" value="0"><output id="gdX0o">0</output> m</label>
      <label>Zaman <input type="range" id="gdT" min="0" max="10" step="0.1" value="0"><output id="gdTo">0</output> s</label>
    </div>
    <div class="ctrl"><button class="alt" id="gdEdit">Düzenle</button><button id="gdQ1">x-t → v-t sorusu</button><button id="gdQ2">v-t → x-t sorusu</button></div>
    <div class="ctrl" id="gdAns" style="display:none"><button class="alt" data-gdc="0">A</button><button class="alt" data-gdc="1">B</button><button class="alt" data-gdc="2">C</button></div>
    <div class="svgwrap"><svg id="gdSvg" viewBox="0 0 720 440" role="img" aria-label="Aynı zaman ekseninde konum-zaman ve hız-zaman grafikleri"></svg></div>
    <div class="readout" id="gdOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Konum-zaman ve hız-zaman grafiklerinin aynı hareketin iki ayrı anlatımı olduğunu: x-t'nin her andaki eğimi v-t'nin o andaki değeridir; v-t'nin altındaki alan x-t'deki konum değişimidir. v-t sabitse x-t düz doğru, v-t eğikse x-t eğridir; v-t t eksenini kestiğinde x-t tepe ya da çukur yapar. Başlangıç konumunu değiştirmek x-t'yi yukarı-aşağı kaydırır ama v-t'yi hiç değiştirmez. Sorulardaki yanlış seçenekler en sık iki hatayı canlandırır: şekli kopyalamak ve işareti ters çevirmek.</div>
  <div class="sim">
    <h3>Durma mesafesi laboratuvarı</h3>
    <div class="hint">Aracın hızını, sürücünün tepki süresini ve fren ivmesinin büyüklüğünü (yol durumuna göre varsayılan değer) seç; engel (yaya geçidi) uzaklığını ayarla. "Fren testi" ile hareketi izle: sürücü engeli t = 0'da görüyor. Hız-zaman grafiğinde turuncu dikdörtgen tepki süresinde alınan yol, mavi üçgen fren yolu; toplam alan durma mesafesi. "Telefona bakıyor" tepki süresine 1 s ekler. Görev: hızı iki katına çıkar; durma mesafesi kaç katına çıkıyor? Hangi parça daha çok büyüyor?</div>
    <div class="ctrl">
      <label>Hız <input type="range" id="dmV" min="5" max="35" step="1" value="20"><output id="dmVo">20</output> m/s</label>
      <label>Tepki süresi <input type="range" id="dmTr" min="0.5" max="2.5" step="0.1" value="1"><output id="dmTro">1</output> s</label>
    </div>
    <div class="ctrl">
      <label>Fren ivmesi <input type="range" id="dmA" min="2" max="8" step="0.5" value="5"><output id="dmAo">5</output> m/s²</label>
      <label>Engel uzaklığı <input type="range" id="dmD" min="20" max="150" step="5" value="70"><output id="dmDo">70</output> m</label>
    </div>
    <div class="ctrl"><button id="dmGo">▶ Fren testi</button><button class="alt" id="dmX2">Hızı 2 katına çıkar</button><button class="alt" id="dmH">Hızı yarıya indir</button><label><input type="checkbox" id="dmPh"> Telefona bakıyor (+1 s)</label></div>
    <div class="svgwrap"><svg id="dmSvg" viewBox="0 0 720 420" role="img" aria-label="Yolda fren yapan araç ve hız-zaman grafiğinde tepki ve fren alanları"></svg></div>
    <div class="readout" id="dmOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Durma mesafesinin hız-zaman grafiğinin altındaki alan olduğunu: tepki süresinde araç hâlâ sabit hızla gider (dikdörtgen), sonra düzgün yavaşlar (üçgen). Hız iki katına çıkınca dikdörtgen iki, üçgen dört kat büyür; bu yüzden durma mesafesi hızdan çok daha hızlı artar. Tepki süresinin uzaması (örneğin telefona bakmak) dikdörtgeni uzatır ve fren daha geç başlar.</div>
  <div class="sim">
    <h3>İşaret avcısı: hızlanıyor mu, yavaşlıyor mu?</h3>
    <div class="hint">Her turda bir cismin bir andaki hızı ve ivmesi üç biçimden biriyle verilir: sayılarla, oklarla ya da hız-zaman grafiğiyle (+ yön sağ). O anda cismin ne yaptığını seç ve geri bildirimi oku. "Yeni durum" ile sıradaki tura geç; 10 turluk skorunu izle. İpucu: ivmenin işaretine değil, hız ile ivmenin aynı mı zıt mı olduğuna bak.</div>
    <div class="ctrl"><button id="iaNew">Yeni durum</button><button class="alt" id="iaReset">Skoru sıfırla</button></div>
    <div class="ctrl"><button class="alt" data-ia="h">Hızlanıyor</button><button class="alt" data-ia="y">Yavaşlıyor</button><button class="alt" data-ia="s">Sabit hızla gidiyor</button><button class="alt" data-ia="d">O an hızı sıfır</button></div>
    <div class="svgwrap"><svg id="iaSvg" viewBox="0 0 720 260" role="img" aria-label="Hız ve ivme bilgisi: sayı, ok ya da grafik"></svg></div>
    <div class="readout" id="iaOut" style="display:block"></div>
  </div>
  <div class="box def"><div class="t">Bu simülasyon neyi gösteriyor?</div>Hızlanma ve yavaşlamayı belirleyen kuralın her gösterimde aynı olduğunu: sayılarda işaretleri, oklarda yönleri, grafikte grafiğin t ekseninden uzaklaşıp yaklaşmasını karşılaştırırız. Hız ile ivme aynı yönlüyse hızlanma, zıt yönlüyse yavaşlama; ivme sıfırsa sabit hız. Hızın sıfır olduğu anda ivme sıfır olmak zorunda değildir.</div>
  <div class="box def"><div class="t">Gözlem soruları</div>1) Durma mesafesi laboratuvarında varsayılan ayarlarla (20 m/s, 1 s, 5 m/s², engel 70 m) araç engelden önce duruyor mu? "Telefona bakıyor"u işaretle: araç engele kaç m/s hızla ulaşıyor? Bu kaç km/sa'tir? &nbsp; 2) Grafik dönüştürücüde hızları 4, 0, −4, 0, 4 m/s yap. Cisim kaç kez yön değiştiriyor? 10 s sonundaki yer değiştirme ve alınan yol nedir? &nbsp; 3) Konu sekmesindeki ivme kaydırıcıda v₀ = −8 m/s, a = +2 m/s² seç ve "Durunca dur"u kapat. Araç ne zaman yön değiştiriyor ve 8 s sonunda nerede? Yavaşlarken ivmenin işareti neydi?</div>
  <div class="nextbtn"><button class="btn" data-done="5" data-go="6">Çözümlü örneklere geç →</button></div>
</section>
<section class="tab" id="t6" role="tabpanel" aria-labelledby="tab6">
  <h2>Çözümlü örnekler</h2>
  <div class="card"><h3 style="margin-top:0">Temel · Düz bir yolda bir koşucu x₀ = +40 m'den −x yönünde sabit 5 m/s süratle koşuyor. 12 s sonra konumu nedir? Referans noktasından (x = 0) ne zaman geçer? 0–12 s için hız-zaman grafiğinin alanı neyi verir?</h3>
    <ol class="steps"><li>v = −5 m/s, x = x₀ + v·t = 40 − 5 · 12 = <b>−20 m</b>.<div class="why">−x yönünde gidildiği için hız negatif yazılır; işaret unutulursa 100 m bulunur.</div></li><li>x = 0 için 40 − 5t = 0 → <b>t = 8 s</b>.<div class="why">Konum-zaman grafiğinin t eksenini kestiği an: koşucu referanstan geçiyor, durmuyor (H7).</div></li><li>Hız-zaman grafiği −5 m/s hizasında yatay; alan = (−5) · 12 = <b>−60 m</b> = Δx = (−20) − 40.<div class="why">Alan t ekseninin altında: yer değiştirme negatif (batıya 60 m).</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Temel · Bir otomobil 10 m/s'den 28 m/s'ye 6 s'de düzgün hızlanıyor. İvmesi, t = 4 s'deki hızı ve bu 6 s'de aldığı yol nedir?</h3>
    <ol class="steps"><li>a = Δv/Δt = (28 − 10)/6 = <b>3 m/s²</b>.<div class="why">28/6 ≈ 4,7 yazmak ilk hızı unutmaktır.</div></li><li>v = v₀ + a·t = 10 + 3 · 4 = <b>22 m/s</b>.</li><li>Hız-zaman grafiğinin altı bir yamuk: Δx = (10 + 28)/2 · 6 = <b>114 m</b>.<div class="why">Sabit ivmede ortalama hız (10 + 28)/2 = 19 m/s. 28 · 6 = 168 m ya da 10 · 6 = 60 m, hızı sabit sanmaktır. Kontrol (fen lisesi): 10 · 6 + ½ · 3 · 6² = 60 + 54 = 114 m.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir cismin hız-zaman grafiği: 0–4 s arasında 8 m/s'den 0'a, 4–6 s arasında 0'dan −4 m/s'ye düzgün değişiyor, 6–10 s arasında −4 m/s'de sabit. Her bölümde ivmeyi bulup hareketi yorumla; 0–10 s için yer değiştirmeyi, yolu ve ortalama hızı hesapla.</h3>
    %%O1SVG%%
    <ol class="steps"><li>0–4 s: a = (0 − 8)/4 = <b>−2 m/s²</b>; v &gt; 0, a &lt; 0: +x yönünde <b>yavaşlıyor</b>, t = 4 s'de bir an duruyor.</li><li>4–6 s: a = (−4 − 0)/2 = <b>−2 m/s²</b>; v &lt; 0, a &lt; 0: −x yönünde <b>hızlanıyor</b>.<div class="why">İki bölümde ivme aynı (−2 m/s²), ama ilkinde yavaşlama, ikincisinde hızlanma var: "negatif ivme = yavaşlama" yanılgısının tam karşı örneği. t = 4 s'de hız sıfır ama ivme −2 m/s²: cisim yön değiştiriyor.</div></li><li>6–10 s: <b>a = 0</b>, −x yönünde sabit 4 m/s.</li><li>Alanlar: +16, −4, −16 m → Δx = <b>−4 m</b>; yol = 16 + 4 + 16 = <b>36 m</b>; ortalama hız = −4/10 = <b>−0,4 m/s</b> (ortalama sürat 3,6 m/s).<div class="why">t ekseninin altındaki alanlar yer değiştirmede eksi, yolda artı sayılır.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Orta · Bir cismin konum-zaman grafiği: 0–3 s arasında x = 0'dan x = 12 m'ye, 3–5 s arasında x = 12 m'de, 5–9 s arasında x = 12 m'den x = −4 m'ye düz doğrular. Hız-zaman grafiğini çiz ve alanlarla kontrol et.</h3>
    %%O2X%%
    <ol class="steps"><li>Her düz bölümün eğimi o bölümdeki hızdır: 0–3 s: 12/3 = <b>+4 m/s</b>; 3–5 s: <b>0</b>; 5–9 s: (−4 − 12)/4 = <b>−4 m/s</b>.<div class="why">x-t düz doğrularsa v-t yatay doğrulardır. "x-t yükseliyor, öyleyse v-t de yükselir" diye şekli kopyalamak tipik hatadır.</div></li><li>Hız-zaman grafiği: üç yatay parça (aşağıda). Hız t = 3 s ve t = 5 s'de aniden değişiyor; bu bir modeldir (gerçekte hız çok kısa sürede değişir).</li>
    <li>Kontrol: alanlar 4 · 3 = +12 m, 0, (−4) · 4 = −16 m → Δx = −4 m = (−4) − 0 ✓. Yol = 12 + 16 = 28 m.<div class="why">v-t'nin alanından bulunan yer değiştirme, x-t'nin son ve ilk konum farkına eşit olmalıdır; bu, dönüşümün doğruluğunu sınamanın en hızlı yoludur.</div></li></ol>
    %%O2V%%</div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir motosiklet kırmızı ışıkta duruyor. Işık yeşile döndüğü anda yanından 10 m/s sabit hızla bir otomobil geçiyor ve motosiklet aynı anda 2 m/s² ivmeyle kalkıyor. Hız-zaman grafiklerinin kesiştiği an ne anlama gelir? Motosiklet otomobile ne zaman ve nerede yetişir?</h3>
    %%F1SVG%%
    <ol class="steps"><li>Motosikletin hızı v = 2t. Grafikler t = 5 s'de kesişiyor: 2 · 5 = 10 m/s. Bu anda hızlar <b>eşit</b>; motosiklet otomobile yetişmedi.<div class="why">Bu anda otomobil 10 · 5 = 50 m, motosiklet ½ · 5 · 10 = 25 m gitti; aradaki uzaklık 25 m ve bu en büyük uzaklık: o ana kadar otomobil daha hızlıydı (aradaki uzaklık artıyordu), bundan sonra motosiklet daha hızlı (uzaklık azalıyor).</div></li><li>Yetişme: aynı yerden aynı anda başladılar, aynı konumda olmaları için <b>alanlar eşit</b> olmalı: 10 · t = ½ · t · 2t = t² → <b>t = 10 s</b>.</li><li>Konum: 10 · 10 = <b>100 m</b> (motosiklet: ½ · 10 · 20 = 100 m ✓). Bu anda motosikletin hızı 20 m/s, otomobilinkinin iki katı.<div class="why">v-t kesişimi (t = 5 s) eşit hız; karşılaşma eşit alanlar (t = 10 s). İki anı karıştırmamak bu sorunun anahtarı.</div></li></ol></div>
  <div class="card"><h3 style="margin-top:0">Fen lisesi · Bir top yukarı doğru 15 m/s hızla atılıyor (yukarı +, g = 10 m/s², hava direnci yok). Hız-zaman grafiğini çiz. Top ne zaman tepede olur, ne kadar yükselir? İlk 2 s'deki yer değiştirmesi ve aldığı yol nedir? Tepede ivmesi kaçtır?</h3>
    %%F2SVG%%
    <ol class="steps"><li>İvme hep a = −10 m/s² (aşağı). v = 15 − 10t: bir doğru. Tepe: v = 0 → <b>t = 1,5 s</b>; yükseklik = üçgenin alanı ½ · 1,5 · 15 = <b>11,25 m</b>.</li><li>t = 2 s: v = 15 − 20 = −5 m/s (aşağı, sürati 5 m/s). 1,5–2 s alanı ½ · 0,5 · (−5) = −1,25 m. Δx = 11,25 − 1,25 = <b>10 m</b> (yukarı); yol = 11,25 + 1,25 = <b>12,5 m</b>.<div class="why">Kontrol: 15 · 2 − ½ · 10 · 2² = 30 − 20 = 10 m ✓.</div></li><li>Tepede v = 0 ama ivme yine <b>−10 m/s²</b>.<div class="why">0–1,5 s: v &gt; 0, a &lt; 0 → yavaşlıyor; 1,5–3 s: v &lt; 0, a &lt; 0 → hızlanıyor. İvme hiç değişmediği hâlde hareket önce yavaşlama, sonra hızlanmadır. t = 3 s'de alanlar eşitlenir (+11,25 − 11,25 = 0): top elin hizasına 15 m/s hızla geri döner.</div></li></ol></div>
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
    <div class="card"><b>Düzgün doğrusal hareket</b>Hız sabit, ivme sıfır: x = x₀ + v·t, Δx = v·Δt. x-t grafiği eğik doğru (eğim = v), v-t grafiği t eksenine paralel doğru (üstte +x, altta −x yönü). v-t'de yatay doğru durma değil, sabit hızdır.</div>
    <div class="card"><b>İvme</b>a = Δv/Δt = (v<sub>son</sub> − v<sub>ilk</sub>)/Δt, birim m/s²: hız her saniye a kadar değişir. Sabit ivmede v = v₀ + a·t (doğrusal fonksiyon). İvme vektöreldir; işareti seçilen + yöne göre yönünü verir.</div>
    <div class="card"><b>Hız-zaman grafiği</b>Eğim = ivme. Grafik ile t ekseni arasındaki alan = yer değiştirme (üstteki alan +, alttaki −); yol = alanların büyüklükleri toplamı. Sabit ivmede alan bir yamuk: Δx = (v₀ + v)/2 · Δt. v-t kesişimi = eşit hız, karşılaşma değil.</div>
    <div class="card"><b>İşaret ve dönüşüm</b>v ve a aynı işaretli → hızlanma, zıt işaretli → yavaşlama; "negatif ivme" her zaman yavaşlama değildir. v = 0 iken a ≠ 0 olabilir (yön değiştirme). x-t → v-t: eğimleri oku; v-t → x-t: x₀'dan başlayıp alanları ekle.</div>
  </div>
  <h3>Sık yapılan 5 hata</h3>
  <ol>
    <li>Hız-zaman grafiğini konum-zaman grafiği gibi okumak: v-t'deki yatay doğruyu "duruyor" sanmak (sabit hızla gidiyor) ya da grafiğin yüksekliğini konum sanmak.</li>
    <li>"Negatif ivme = yavaşlama" demek: −x yönünde giden cisim negatif ivmeyle hızlanır, pozitif ivmeyle yavaşlar. Hızın sıfır olduğu anda ivmeyi de sıfır sanmak.</li>
    <li>Hız değişirken yer değiştirmeyi "son hız × süre" ile hesaplamak, üçgen alanında ½'yi unutmak; t ekseninin altındaki alanı yer değiştirmede pozitif saymak ya da yol hesabında çıkarmak.</li>
    <li>İvmeyi Δv yerine v/t ile hesaplamak (ilk hızı unutmak); "3 m/s²"yi "her saniye 3 m gider" diye okumak.</li>
    <li>Grafik dönüştürürken şekli kopyalamak (x-t eğik doğru → v-t de eğik doğru sanmak) ve iki v-t doğrusunun kesiştiği anı araçların karşılaştığı an sanmak.</li>
  </ol>
  <div class="box life"><div class="t">Gelecek haftaya köprü: önce AD-2, sonra Hafta 9</div><b>Ara Değerlendirme 2 (H5–8):</b> Bu hafta, ikinci ara değerlendirmeden önceki son paketti. AD-2; kuvvet ve doğadaki temel kuvvetler, net kuvvet ve denge (H5), Newton'un hareket yasaları ve ivme (H6), konum, yer değiştirme, hız ve sürat ile konum-zaman grafiği (H7), düzgün doğrusal ve ivmeli hareket ile hız-zaman grafiği (H8) konularını birlikte soracak; sorular çok adımlı ve grafik yorumlamalı olacak. Hazırlanmak için dört haftanın "Sık yapılan 5 hata" listelerini yeniden oku. <b>Hafta 9: Sürtünme kuvveti.</b> Bu hafta fren yapan aracın ivmesini 5 m/s² "varsaydık". Hazırlık sorusu: Bu ivmeyi hangi kuvvet sağlıyor? 1000 kg'lık bir otomobil için bu kuvvet kaç N olmalı (H6: F = m·a)? Islak ya da buzlu yolda durma mesafesi neden uzar?</div>
  <div class="nextbtn"><button class="btn" data-done="8" data-go="1">Haftayı tamamladım ✓</button></div>
</section>'''
for k,v in [('%%FIGT%%',FIGT),('%%FIGV%%',FIGV),('%%FIGR%%',FIGR),('%%FIGXV%%',FIGXV),('%%O1SVG%%',O1SVG),('%%O2X%%',O2X),('%%O2V%%',O2V),('%%F1SVG%%',F1SVG),('%%F2SVG%%',F2SVG)]:
    assert SEC.count(k)==1, k
    SEC=SEC.replace(k,v)
assert 1000*5==5000

MINI_L=[
 {"s":'<span class="tag">Geçen hafta</span> Bir cismin konum-zaman grafiği t = 0\'da x = −6 m\'den başlayıp t = 3 s\'de x = +9 m\'ye çıkan düz bir doğrudur. Cismin hızı kaç m/s\'dir?',"o":['+5 m/s','+3 m/s','−5 m/s','+1 m/s'],"a":0,"e":"v = Δx/Δt = (9 − (−6))/3 = 15/3 = +5 m/s. +3 yalnız son konumu süreye bölmek (9/3); +1 ilk konumun işaretini unutmak ((9 − 6)/3); −5 işareti ters çevirmektir. Bu hafta aynı hareketi hız-zaman grafiğinde çiziyoruz: +5 m/s hizasında yatay bir doğru; altındaki alan 5 · 3 = 15 m, yani yer değiştirme."},
 {"s":'<span class="tag">2 hafta önce</span> 1200 kg\'lık bir otomobil fren yaparken üzerine etki eden net kuvvet 6000 N\'dur ve hareket yönüne zıttır. Otomobilin ivmesi için hangisi doğrudur?',"o":['5 m/s², hareket yönüne zıt','5 m/s², hareket yönünde','0,2 m/s², hareket yönüne zıt','6000 m/s², hareket yönüne zıt'],"a":0,"e":"a = F_net/m = 6000/1200 = 5 m/s²; ivme net kuvvetle aynı yöndedir, yani hareket yönüne zıt (H6). 0,2 oranı ters kurmak; \"hareket yönünde\" ivmeyi hızla aynı yönde sanmaktır. Hız ile ivme zıt yönlü olduğu için otomobil yavaşlar: hızı her saniye 5 m/s azalır. Hız-zaman grafiği eğimi −5 m/s² olan, t eksenine inen bir doğrudur."},
 {"s":"<span class=\"tag\">4 hafta önce</span> Körfez'de bir tekne önce 15 m/s hızla doğuya, bir süre sonra 5 m/s hızla batıya gidiyor. Doğu + alınırsa teknenin hız değişimi Δv nedir?","o":['−20 m/s (20 m/s batıya)','−10 m/s (10 m/s batıya)','+20 m/s (20 m/s doğuya)','+10 m/s (10 m/s doğuya)'],"a":0,"e":"Δv⃗ = v⃗_son − v⃗_ilk (H4): (−5) − (+15) = −20 m/s, yani 20 m/s batıya. −10 süratlerin farkını almak (5 − 15); +20 ve +10 ise çıkarmayı ters yapmaktır. Bu değişim 4 s sürdüyse ortalama ivme −20/4 = −5 m/s²: tekne önce yavaşlayıp durmuş, sonra batıya doğru hızlanmıştır; ivme bütün bu sürede batıya doğrudur."}]

QUIZ_L=[
 {"s":"Bir cismin ivmesinin büyüklüğü 4 m/s² ise bu ne anlama gelir?","o":['Hızı her saniye 4 m/s değişir','Her saniye 4 m yol alır','Hızı her an 4 m/s\'dir','Hızı her 4 saniyede 1 m/s değişir'],"a":0,"e":"m/s² = (m/s)/s: hız her saniye 4 m/s değişir. \"Her saniye 4 m\" ivmeyi hız gibi okumaktır; \"her an 4 m/s\" ivmeyi hızla karıştırmaktır; \"her 4 saniyede 1 m/s\" ise oranı ters kurmaktır (bu 0,25 m/s² olurdu)."},
 {"tag":'bağlam',"s":"Körfez'de düz bir hat boyunca giden bir araba vapuru, referans alınan iskelenin 300 m doğusundan (x₀ = +300 m) batıya doğru sabit 10 m/s süratle ilerliyor. 50 s sonra vapurun konumu nedir?","o":['−200 m','800 m','−500 m','500 m'],"a":0,"e":"v = −10 m/s (batı). x = x₀ + v·t = 300 − 10 · 50 = −200 m: vapur iskelenin 200 m batısında. 800 m hızın işaretini unutmak; −500 m yalnız yer değiştirmeyi (v·t) yazıp başlangıç konumunu unutmak; 500 m ise hem işareti hem başlangıç konumunu karıştırmaktır."},
 {"s":"Bir cismin hız-zaman grafiği 0–5 s arasında v = 6 m/s hizasında t eksenine paralel (yatay) bir doğrudur. Cisim bu sürede kaç m yer değiştirir?"+Q3SVG,"o":['30 m','0; grafik yatay olduğu için cisim durmaktadır','1,2 m','11 m'],"a":0,"e":"Hız-zaman grafiğinde yatay doğru sabit hızdır; yer değiştirme alan = 6 · 5 = 30 m. \"Yatay = duruyor\" konum-zaman grafiğinin kuralını hız-zaman grafiğine taşımaktır. 1,2 m hızı süreye bölmek, 11 m ise toplamaktır."},
 {"s":"Bir cismin hız-zaman grafiği t = 0'da 2 m/s'den başlayıp t = 4 s'de 10 m/s'ye çıkan düz bir doğrudur. Cismin ivmesi kaç m/s²'dir?"+Q4SVG,"o":['2 m/s²','2,5 m/s²','8 m/s²','3 m/s²'],"a":0,"e":"Eğim = Δv/Δt = (10 − 2)/(4 − 0) = 8/4 = 2 m/s². 2,5 son hızı süreye bölmek (ilk hızı unutmak); 8 yalnız hız değişimi; 3 ise hızları toplayıp bölmektir ((10 + 2)/4)."},
 {"s":"Düz bir yolda doğu + alınıyor. Bir aracın bir andaki hızı v = −8 m/s, ivmesi a = +2 m/s²'dir. Bu anda araç için hangisi doğrudur?","o":['Batıya gidiyor ve yavaşlıyor','Doğuya gidiyor ve yavaşlıyor','Batıya gidiyor ve hızlanıyor','Doğuya gidiyor ve hızlanıyor'],"a":0,"e":"Hızın işareti hareket yönünü verir: v < 0 → batıya gidiyor. Hız ile ivme zıt işaretli (zıt yönlü): sürat azalıyor, araç yavaşlıyor. \"İvme pozitif, öyleyse hızlanıyor\" ya da \"ivme pozitif, öyleyse doğuya gidiyor\" düşünceleri ivmenin işaretini hareketin yönü ya da hızlanma sanmaktır."},
 {"tag":'bağlam',"s":"Kocaeli'de bir otomobil, otoyola katılırken hızını 4 s'de 10 m/s'den 20 m/s'ye düzgün olarak artırıyor. Otomobil bu 4 s'de kaç m yol alır?","o":['60 m','80 m','40 m','120 m'],"a":0,"e":"Hız-zaman grafiğinin altı bir yamuk: (10 + 20)/2 · 4 = 60 m. 80 m son hızı sabit sanmak (20 · 4), 40 m ilk hızı sabit sanmak (10 · 4), 120 m ise yamuk alanında 2'ye bölmeyi unutmaktır."},
 {"s":"Bir cismin konum-zaman grafiği, x ekseninde yükselen (konumu düzgün artan) eğik düz bir doğrudur. Bu cismin hız-zaman grafiği nasıldır?","o":['t eksenine paralel, t ekseninin üstünde bir doğru','Orijinden geçen, yükselen eğik bir doğru','v = 0 doğrusu, yani t ekseninin kendisi','t eksenine paralel olup t ekseninin altında kalan bir doğru'],"a":0,"e":"x-t düz doğru → eğim sabit → hız sabit ve pozitif (konum artıyor): v-t, t ekseninin üstünde yatay bir doğrudur. \"Yükselen doğru\" şekli kopyalamaktır; v = 0 durma demek olurdu; eksenin altı −x yönünde hareket olurdu."},
 {"s":"Aynı yerden aynı anda harekete başlayan K ve L araçlarından K sabit 8 m/s hızla gidiyor, L ise durgun hâlden 2 m/s² ivmeyle hızlanıyor. Hız-zaman grafikleri t = 4 s'de kesişiyor. Bu kesişim için hangisi doğrudur?"+Q8SVG,"o":['t = 4 s\'de hızları eşittir; L henüz K\'ye yetişmemiştir','t = 4 s\'de L, K\'ye yetişir; iki araç aynı konumdadır','t = 4 s\'de iki araç da bir an için durmaktadır','t = 4 s\'de ivmeleri eşit olduğu için grafikleri kesişmektedir'],"a":0,"e":"Hız-zaman grafiğinde kesişim yalnız eşit hız demektir. t = 4 s'de K 8 · 4 = 32 m, L ½ · 4 · 8 = 16 m gitmiştir; L geride. L, alanlar eşitlendiğinde (t = 8 s, 64 m) yetişir. \"Aynı konum\" konum-zaman grafiğinin kesişim kuralını taşımaktır; ivmeler eğimlerdir ve farklıdır (0 ve 2 m/s²)."},
 {"tag":'bağlam',"s":"İzmit sahil yolunda 6 m/s hızla giden bir bisikletli fren yapıyor ve 3 s'de düzgün yavaşlayarak duruyor. Hareket yönü + alınırsa bisikletlinin ivmesi ve fren mesafesi nedir?","o":['−2 m/s²; 9 m','+2 m/s²; 9 m','−2 m/s²; 18 m','−0,5 m/s²; 9 m'],"a":0,"e":"a = (0 − 6)/3 = −2 m/s² (hareket yönüne zıt). Fren mesafesi üçgenin alanı: ½ · 3 · 6 = 9 m. +2 işareti unutmak; 18 m hızı sabit sanmak (6 · 3); −0,5 ise oranı ters kurmaktır (3/6)."},
 {"s":"Bir cismin hız-zaman grafiği, t = 0'da +6 m/s'den başlayıp t = 6 s'de −6 m/s'ye inen düz bir doğrudur. 0–6 s arasında cismin yer değiştirmesi ve aldığı yol nedir?"+Q10SVG,"o":['Δx = 0; yol = 18 m','Δx = 18 m; yol = 18 m','Δx = 0; yol = 0','Δx = 36 m; yol = 36 m'],"a":0,"e":"Grafik t = 3 s'de t eksenini kesiyor: cisim 3 s +x yönünde yavaşlayıp bir an duruyor, sonra −x yönünde hızlanıyor (ivme hep −2 m/s²). Alanlar +½ · 3 · 6 = +9 m ve −9 m: Δx = 0, yol = 9 + 9 = 18 m. \"Δx = 18\" alttaki alanı pozitif saymak; \"yol = 0\" yolu yer değiştirmeyle karıştırmak; 36 m ise üçgen alanında ½'yi unutmaktır."},
 {"s":"Durmakta olan bir motosikletin yanından sabit 12 m/s hızla bir otomobil geçtiği anda motosiklet 3 m/s² ivmeyle aynı yönde harekete başlıyor. Motosiklet otomobile kaç saniye sonra yetişir?","o":['8 s','4 s','16 s','Hiç yetişemez; başta otomobilden yavaştır'],"a":0,"e":"Yetişme anında iki aracın alanları (yer değiştirmeleri) eşit olmalı: 12 · t = ½ · t · 3t → 12 = 1,5t → t = 8 s (ikisi de 96 m). 4 s hızların eşitlendiği an (v-t kesişimi): o anda aradaki uzaklık en büyüktür. 16 s ½'yi iki kez kullanmak; \"hiç yetişemez\" ise motosikletin hızının sürekli arttığını gözden kaçırmaktır."},
 {"tag":'bağlam',"s":"<b>Bilgi:</b> Durma mesafesi, sürücünün tepki süresinde aracın sabit hızla aldığı yol ile fren yaparken aldığı yolun toplamıdır. Bu soruda frenleyen aracın ivmesinin büyüklüğü 5 m/s² kabul edilsin.<br>Kocaeli'de 15 m/s hızla giden bir aracın sürücüsü, telefona baktığı için tehlikeyi gördükten 1,5 s sonra frene basabiliyor. Aracın durma mesafesi kaç m'dir?","o":['45 m','22,5 m','67,5 m','37,5 m'],"a":0,"e":"Tepki yolu (dikdörtgen): 15 · 1,5 = 22,5 m. Fren süresi 15/5 = 3 s, fren yolu (üçgen): ½ · 3 · 15 = 22,5 m. Toplam 45 m. 22,5 m parçalardan yalnız birini almak; 67,5 m fren sırasında hızı sabit sanmak (22,5 + 15 · 3); 37,5 m tepki süresini 1 s almaktır."},
 {"open":True,"s":"Bir öğrenci \"İvmesi negatif olan bir cisim her zaman yavaşlar.\" diyor. (a) Bu iddiayı bir karşı örnekle (hız ve ivme değerleri vererek) çürüt. (b) Pozitif ivmeyle yavaşlayan bir örnek ver. (c) Bir cismin hızlandığına ya da yavaşladığına nasıl karar verilir? Hız-zaman grafiğinde bunu nasıl görürsün?","ans":"(a) Örneğin + yön doğu iken batıya giden bir araç v = −5 m/s, a = −2 m/s² ise hız ile ivme aynı yönlüdür (ikisi de batıya): 1 s sonra v = −7 m/s, sürat 5'ten 7 m/s'ye çıkar; araç negatif ivmeyle hızlanır. Yukarı + alınınca düşen bir top da (v < 0, a = −10 m/s²) negatif ivmeyle hızlanır. (b) v = −8 m/s, a = +2 m/s²: araç batıya giderken yavaşlar (4 s sonra durur). (c) Karar ivmenin işaretine göre değil, hız ile ivmenin birbirine göre yönüne göre verilir: aynı işaretli (aynı yönlü) ise hızlanma, zıt işaretli ise yavaşlama. Hız-zaman grafiği t ekseninden uzaklaşıyorsa (|v| artıyorsa) hızlanma, t eksenine yaklaşıyorsa yavaşlama vardır. İvmenin işareti seçilen pozitif yöne bağlıdır; yönü ters seçersek işaret değişir ama hızlanma/yavaşlama değişmez.","e":"Ölçüt: negatif ivmeyle hızlanan doğru bir örnek (v ve a ikisi de negatif); pozitif ivmeyle yavaşlayan doğru bir örnek (v negatif, a pozitif); 'aynı yön → hızlanma, zıt yön → yavaşlama' kuralı ve grafikte eksene yaklaşma/uzaklaşma yorumu."},
 {"open":True,"s":"Bir cismin hız-zaman grafiği (t = 0'da x₀ = 0): 0–4 s arasında 0'dan 8 m/s'ye, 4–6 s arasında 8 m/s'de sabit, 6–10 s arasında 8 m/s'den −8 m/s'ye düzgün değişiyor. (a) Her bölümde ivmeyi bul ve hareketi yorumla (yön, hızlanma/yavaşlama). (b) Cisim ne zaman bir an durur? En uzak konumu nedir? (c) 0–10 s için yer değiştirmeyi ve alınan yolu hesapla. (d) Konum-zaman grafiğinin biçimini bölüm bölüm anlat."+O14SVG,"ans":"(a) 0–4 s: a = 8/4 = +2 m/s², +x yönünde hızlanıyor; 4–6 s: a = 0, +x yönünde sabit 8 m/s; 6–10 s: a = (−8 − 8)/4 = −4 m/s²; 6–8 s arası +x yönünde yavaşlıyor, 8–10 s arası −x yönünde hızlanıyor. (b) v = 0: t = 8 s'de bir an durup yön değiştiriyor. O ana kadar alan 16 + 16 + 8 = 40 m: en uzak konum x = 40 m. (c) Alanlar +16, +16, +8, −8 m: Δx = +32 m; yol = 16 + 16 + 8 + 8 = 48 m. (d) 0–4 s: 0'dan 16 m'ye yükselen ve dikleşen eğri; 4–6 s: 16 m'den 32 m'ye eğimi 8 olan düz doğru; 6–8 s: 32 m'den 40 m'ye yükselen ama yatıklaşan eğri, t = 8 s'de tepe (teğet yatay); 8–10 s: 40 m'den 32 m'ye alçalan ve dikleşen eğri.","e":"Ölçüt: ivmeler +2, 0, −4 m/s² ve 6–8 s yavaşlama / 8–10 s −x yönünde hızlanma ayrımı; t = 8 s ve 40 m; Δx = 32 m, yol = 48 m; x-t'de dikleşen eğri, doğru, tepe, alçalan eğri."}]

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
assert 'ürtünme' not in QTXT and 'katsayı' not in QTXT and 'katsayı' not in J(MINI_L)   # H9 teste girmez
assert ALL.count('katsayı')<=2                                                         # yalnız sınırlar kutusu ve köprü
assert 'g = 10 m/s²' in SEC and 'g = 9' not in ALL
assert 'Ali' not in ALL and 'Han' not in ALL.replace('Hangi','').replace('hangi','')
for q in QUIZ_L:   # şekilli sorular şekilsiz de anlaşılır olmalı: sayılar metinde
    if '<svg' in q['s']: assert len(strip(q['s']))>80 and re.search(r'\d',strip(q['s']))
print('doğru seçeneğin en uzun (ya da eşit) olduğu ÇS sayısı:',longest)

MINI="const MINI="+J(MINI_L)+";"
QUIZ="const QUIZ="+J(QUIZ_L)+";"
SIM=r"""
/* --- yardımcılar --- */
function fmtN(v){if(Math.abs(v)<1e-9)v=0;if(Number.isInteger(v))return String(v).replace('-','−');const r=Math.round(v*100)/100;if(Number.isInteger(r))return String(r).replace('-','−');return r.toString().replace('.',',').replace('-','−');}
function f1(v){return fmtN(Math.round(v*10)/10);}
function f2(v){return fmtN(Math.round(v*100)/100);}
function sgn(v){const r=Math.round(v*100)/100;return (r>0?'+':'')+fmtN(r);}
function arrow(svg,x1,y1,x2,y2,col,w,dash){const L=Math.hypot(x2-x1,y2-y1);if(L<1){svg.appendChild(el('circle',{cx:x1,cy:y1,r:5,fill:col}));return;}const ux=(x2-x1)/L,uy=(y2-y1)/L,hl=Math.min(14,L*0.5);const bx=x2-ux*hl,by=y2-uy*hl;svg.appendChild(el('line',{x1,y1,x2:bx,y2:by,stroke:col,'stroke-width':w||4,'stroke-linecap':'round','stroke-dasharray':dash||'none'}));svg.appendChild(el('path',{d:'M'+x2+' '+y2+' L'+(bx-uy*hl*0.5)+' '+(by+ux*hl*0.5)+' L'+(bx+uy*hl*0.5)+' '+(by-ux*hl*0.5)+' Z',fill:col}));}
function grid(svg,o){const X=v=>o.L+(v-o.x0)/(o.x1-o.x0)*(o.R-o.L),Y=v=>o.B-(v-o.y0)/(o.y1-o.y0)*(o.B-o.T);const ink=css('--ink'),i2=css('--ink2'),ln=css('--line');
  const nx=Math.round((o.x1-o.x0)/o.sx),ny=Math.round((o.y1-o.y0)/o.sy);
  for(let i=0;i<=nx;i++){const v=o.x0+i*o.sx;svg.appendChild(el('line',{x1:X(v),y1:o.T,x2:X(v),y2:o.B,stroke:ln}));if(!o.nl&&(!o.lx||i%o.lx===0))svg.appendChild(el('text',{x:X(v),y:o.B+16,'text-anchor':'middle','font-size':'12',fill:i2},fmtN(v)));}
  for(let i=0;i<=ny;i++){const v=o.y0+i*o.sy;svg.appendChild(el('line',{x1:o.L,y1:Y(v),x2:o.R,y2:Y(v),stroke:ln}));if(!o.nl&&(!o.ly||i%o.ly===0))svg.appendChild(el('text',{x:o.L-6,y:Y(v)+4,'text-anchor':'end','font-size':'12',fill:i2},fmtN(v)));}
  const y0=(o.y0<=0&&o.y1>=0)?Y(0):o.B;svg.appendChild(el('line',{x1:o.L,y1:y0,x2:o.R,y2:y0,stroke:ink,'stroke-width':1.6}));svg.appendChild(el('line',{x1:o.L,y1:o.B,x2:o.L,y2:o.T,stroke:ink,'stroke-width':1.6}));
  if(o.xl)svg.appendChild(el('text',{x:o.R,y:o.B+32,'text-anchor':'end','font-size':'13',fill:i2},o.xl));if(o.yl)svg.appendChild(el('text',{x:o.L+6,y:o.T-8,'font-size':'13',fill:i2},o.yl));
  return {X,Y};}
function niceR(mn,mx){mn=Math.min(mn,0);mx=Math.max(mx,0);if(mx-mn<1e-9)mx=mn+1;for(const s of [1,2,2.5,5,10,20,25,50,100,200,500]){const a=Math.floor(mn/s+1e-9)*s,b=Math.ceil(mx/s-1e-9)*s;if(Math.round((b-a)/s)<=4)return [a,b,s];}return [mn,mx,(mx-mn)/4];}
function poly(svg,pts,att){svg.appendChild(el('polyline',Object.assign({points:pts.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' '),fill:'none'},att)));}
function pgon(svg,pts,att){svg.appendChild(el('polygon',Object.assign({points:pts.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' ')},att)));}
/* doğrusal parçalı hız: [ta,tb] aralığını düğüm ve sıfır noktalarında parçalara böler */
function pcs(K,vf,ta,tb){const P=[],c=[ta];K.forEach(k=>{if(k>ta+1e-9&&k<tb-1e-9)c.push(k);});c.push(tb);
  for(let i=0;i<c.length-1;i++){const a=c[i],b=c[i+1];if(b-a<1e-9)continue;const A=vf(a),B=vf(b);
    if(A*B<0){const z=a+A/(A-B)*(b-a);P.push({a,b:z,A:A*(z-a)/2});P.push({a:z,b,A:B*(b-z)/2});}else P.push({a,b,A:(A+B)/2*(b-a)});}
  return P;}

/* --- Alan hesaplayıcı --- */
const ALK=[0,4,8,12];
const ALP=[[0,12,12,0],[5,5,5,5],[8,0,-8,-8],[10,5,0,0]];
const ALS=[0,2,1,0.5,0.25];
let AL={si:0};
function alU(){return [0,1,2,3].map(i=>+$('#alV'+i).value);}
function alV(t,u){const i=Math.max(0,Math.min(2,Math.floor(t/4)));return u[i]+(u[i+1]-u[i])*(t-ALK[i])/4;}
function alDraw(){const u=alU();u.forEach((v,i)=>$('#alV'+i+'o').value=fmtN(v));let ta=+$('#alTa').value,tb=+$('#alTb').value;$('#alTao').value=fmtN(ta);$('#alTbo').value=fmtN(tb);if(ta>tb)[ta,tb]=[tb,ta];
  const ds=ALS[AL.si];$('#alStrip').textContent=ds?'Şeritler: Δt = '+fmtN(ds)+' s (incelt)':'Şeritler: kapalı (aç)';
  const svg=$('#alSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),pp=css('--paper');
  const o={x0:0,x1:12,sx:1,y0:-12,y1:12,sy:4,L:60,R:700,T:24,B:340,lx:2,xl:'zaman t (s) →',yl:'hız v (m/s) ↑'};const G=grid(svg,o);
  if(tb>ta){const N=Math.max(2,Math.round((tb-ta)/0.02)),pos=[[G.X(ta),G.Y(0)]],neg=[[G.X(ta),G.Y(0)]];for(let k=0;k<=N;k++){const t=ta+(tb-ta)*k/N,v=alV(t,u);pos.push([G.X(t),G.Y(Math.max(v,0))]);neg.push([G.X(t),G.Y(Math.min(v,0))]);}
    pos.push([G.X(tb),G.Y(0)]);neg.push([G.X(tb),G.Y(0)]);pgon(svg,pos,{fill:nv,opacity:.32});pgon(svg,neg,{fill:gd,opacity:.38});}
  let ssum=0;if(ds&&tb>ta){const n=Math.ceil((tb-ta)/ds-1e-9);for(let k=0;k<n;k++){const t=ta+k*ds,w=Math.min(ds,tb-t),v=alV(t,u);ssum+=v*w;
      svg.appendChild(el('rect',{x:G.X(t),y:Math.min(G.Y(v),G.Y(0)),width:Math.max(0.5,G.X(t+w)-G.X(t)),height:Math.abs(G.Y(v)-G.Y(0)),fill:'none',stroke:ink,'stroke-width':1.2,'stroke-dasharray':'3 2'}));}}
  poly(svg,ALK.map((t,i)=>[G.X(t),G.Y(u[i])]),{stroke:ink,'stroke-width':3.5,'stroke-linejoin':'round'});
  ALK.forEach((t,i)=>svg.appendChild(el('circle',{cx:G.X(t),cy:G.Y(u[i]),r:5,fill:ink,stroke:pp,'stroke-width':2})));
  [ta,tb].forEach(t=>svg.appendChild(el('line',{x1:G.X(t),y1:o.T,x2:G.X(t),y2:o.B,stroke:ok,'stroke-width':2,'stroke-dasharray':'6 4'})));
  const P=pcs([4,8],t=>alV(t,u),ta,tb);
  P.forEach(p=>{if(Math.abs(p.A)>=0.5&&p.b-p.a>=0.8){const m=(p.a+p.b)/2;svg.appendChild(el('text',{x:G.X(m),y:G.Y(alV(m,u)/2)+5,'text-anchor':'middle','font-size':'14','font-weight':'700',fill:ink},(p.A>0?'+':'')+f1(p.A)+' m'));}});
  const D=P.reduce((s,p)=>s+p.A,0),Y=P.reduce((s,p)=>s+Math.abs(p.A),0);
  let h='İvmeler (eğimler): 0–4 s: <b>'+sgn((u[1]-u[0])/4)+'</b> · 4–8 s: <b>'+sgn((u[2]-u[1])/4)+'</b> · 8–12 s: <b>'+sgn((u[3]-u[2])/4)+'</b> m/s²<br>';
  h+='Aralık '+fmtN(ta)+'–'+fmtN(tb)+' s: alanlar '+(P.length?P.map(p=>sgn(Math.round(p.A*10)/10)).join(' ; '):'—')+' m<br><b>Δx = '+sgn(Math.round(D*100)/100)+' m</b> (alanların işaretli toplamı) · <b>yol = '+f2(Y)+' m</b>';
  if(tb>ta)h+=' · ortalama hız = '+f2(D/(tb-ta))+' m/s';
  h+='<br><span style="font-size:15px">';
  if(ds&&tb>ta)h+='Şerit toplamı (Δt = '+fmtN(ds)+' s, yükseklik = şeridin başındaki hız) = <b>'+f2(ssum)+' m</b>; gerçek alan '+f2(D)+' m; fark '+f2(ssum-D)+' m. '+(Math.abs(ssum-D)>1e-6?'Şeritleri incelttikçe fark küçülür.':(P.every(p=>Math.abs(alV(p.a,u)-alV(p.b,u))<1e-9)?'Hız bu aralıkta sabit: şeritler alanı tam dolduruyor.':'Bu aralıkta şeritlerin eksik kaldığı (hızlanma) ve taştığı (yavaşlama) kısımlar birbirini götürdü; yalnız 0–4 s aralığını seçip yeniden bak.'))+'<br>';
  if(P.some(p=>p.A<-1e-9)&&P.some(p=>p.A>1e-9))h+='Turuncu (+) ve mavi (−) alanlar var: cisim yön değiştiriyor, bu yüzden yol &gt; |Δx|.';
  else if(P.some(p=>p.A<-1e-9))h+='Alan t ekseninin altında: cisim −x yönünde gidiyor, Δx negatif; yol ise alanın büyüklüğü.';
  else h+='Alan t ekseninin üstünde: cisim +x yönünde gidiyor, yol = Δx.';
  $('#alOut').innerHTML=h+'</span>';}
['#alV0','#alV1','#alV2','#alV3','#alTa','#alTb'].forEach(s=>$(s).addEventListener('input',alDraw));
$('#alStrip').onclick=()=>{AL.si=(AL.si+1)%ALS.length;alDraw();};
$$('[data-alp]').forEach(b=>b.onclick=()=>{ALP[+b.dataset.alp].forEach((v,i)=>$('#alV'+i).value=v);$('#alTa').value=0;$('#alTb').value=12;alDraw();});

/* --- İvme kaydırıcı ile araba --- */
const IVP=[[2,1.5,0],[10,-2.5,1],[0,-1.5,0],[-8,2,1],[8,-2,0]];
const IVG=[{s:'Görev 1: İvmesi negatif olduğu hâlde 8 s boyunca hep hızlanan bir hareket kur.',ck:(v,a,st)=>a<0&&v<=0},
 {s:'Görev 2: İvmesi pozitif olduğu hâlde ilk 4 s boyunca yavaşlayan bir hareket kur ("Durunca dur" kapalı).',ck:(v,a,st)=>a>0&&v<0&&v+4*a<=0&&!st},
 {s:'Görev 3: Yön değiştiren ve 8. saniyenin sonunda başladığı yere dönen bir hareket kur ("Durunca dur" kapalı).',ck:(v,a,st)=>a!==0&&Math.abs(8*v+32*a)<1e-9&&!st}];
let IV={run:false,raf:0,last:0,t:0,task:-1,res:''};
function ivSt(t,v0,a,stop){if(stop&&v0*a<0){const tz=-v0/a;if(t>=tz)return {x:v0*tz+a*tz*tz/2,v:0,a:0,s:true};}return {x:v0*t+a*t*t/2,v:v0+a*t,a,s:false};}
function ivStop(){IV.run=false;cancelAnimationFrame(IV.raf);$('#ivPlay').textContent='▶ Oynat';}
function ivDraw(){const v0=+$('#ivV0').value,a=+$('#ivA').value,st=$('#ivStop').checked,t=IV.run?IV.t:+$('#ivT').value;$('#ivV0o').value=fmtN(v0);$('#ivAo').value=fmtN(a);$('#ivTo').value=f1(t);
  const S0=ivSt(t,v0,a,st);let xmn=0,xmx=0,vmn=0,vmx=0;const smp=[];for(let k=0;k<=160;k++){const s=ivSt(k/20,v0,a,st);smp.push([k/20,s]);xmn=Math.min(xmn,s.x);xmx=Math.max(xmx,s.x);vmn=Math.min(vmn,s.v);vmx=Math.max(vmx,s.v);}
  const svg=$('#ivSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper'),sk=css('--sky');
  const span=Math.max(20,xmx-xmn)*1.1,cx=(xmx+xmn)/2,X0=cx-span/2,RX=x=>50+(x-X0)/span*620;
  svg.appendChild(el('rect',{x:20,y:66,width:680,height:30,rx:6,fill:ln}));for(let x=34;x<700;x+=40)svg.appendChild(el('rect',{x,y:79,width:20,height:4,fill:pp}));
  svg.appendChild(el('line',{x1:RX(0),y1:60,x2:RX(0),y2:102,stroke:bad,'stroke-width':2,'stroke-dasharray':'4 3'}));svg.appendChild(el('text',{x:RX(0),y:136,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:bad},'x = 0'));
  arrow(svg,640,136,700,136,ink,2);svg.appendChild(el('text',{x:634,y:141,'text-anchor':'end','font-size':'13','font-weight':'700',fill:ink},'+x'));
  for(let k=0;k<=Math.floor(t+1e-9);k++){const s=ivSt(k,v0,a,st);svg.appendChild(el('circle',{cx:RX(s.x),cy:103,r:4,fill:ok}));}
  const px=RX(S0.x);svg.appendChild(el('rect',{x:px-23,y:62,width:46,height:16,rx:5,fill:nv}));svg.appendChild(el('rect',{x:px-12,y:54,width:24,height:10,rx:3,fill:nv,opacity:.75}));
  [px-13,px+13].forEach(wx=>svg.appendChild(el('circle',{cx:wx,cy:80,r:6,fill:ink})));
  if(Math.abs(S0.v)>1e-9){const L=Math.max(-160,Math.min(160,S0.v*8));arrow(svg,px,38,px+L,38,nv,4);svg.appendChild(el('text',{x:px+L+(L>0?6:-6),y:43,'text-anchor':L>0?'start':'end','font-size':'14','font-weight':'700',fill:nv},'v'));}
  else svg.appendChild(el('text',{x:px,y:42,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:nv},'v = 0'));
  if(Math.abs(S0.a)>1e-9){const L=Math.max(-120,Math.min(120,S0.a*25));arrow(svg,px,118,px+L,118,gd,4);svg.appendChild(el('text',{x:px+L+(L>0?6:-6),y:123,'text-anchor':L>0?'start':'end','font-size':'14','font-weight':'700',fill:gd},'a'));}
  else svg.appendChild(el('text',{x:px,y:124,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:gd},'a = 0'));
  const rv=niceR(vmn,vmx),ov={x0:0,x1:8,sx:1,lx:2,y0:rv[0],y1:rv[1],sy:rv[2],L:60,R:340,T:175,B:385,xl:'t (s)',yl:'v (m/s)'};const G1=grid(svg,ov);
  poly(svg,smp.map(([tt,s])=>[G1.X(tt),G1.Y(s.v)]),{stroke:nv,'stroke-width':3.5});
  const rx=niceR(xmn,xmx),ox={x0:0,x1:8,sx:1,lx:2,y0:rx[0],y1:rx[1],sy:rx[2],L:420,R:700,T:175,B:385,xl:'t (s)',yl:'x (m)'};const G2=grid(svg,ox);
  poly(svg,smp.map(([tt,s])=>[G2.X(tt),G2.Y(s.x)]),{stroke:gd,'stroke-width':3.5});
  [[G1,ov,S0.v],[G2,ox,S0.x]].forEach(([G,o,y])=>{svg.appendChild(el('line',{x1:G.X(t),y1:o.T,x2:G.X(t),y2:o.B,stroke:ok,'stroke-width':1.5,'stroke-dasharray':'5 4'}));svg.appendChild(el('circle',{cx:G.X(t),cy:G.Y(y),r:6,fill:ok,stroke:pp,'stroke-width':2}));});
  let d;const v=S0.v,aa=S0.a;
  if(Math.abs(v)<1e-9)d=S0.s?'duruyor: fren bitti (hız da ivme de sıfır)':(Math.abs(aa)>1e-9?'bir an duruyor: hızı 0 ama ivmesi '+sgn(aa)+' m/s²; '+(t>1e-9?'yön değiştiriyor':'harekete başlıyor'):'duruyor');
  else if(Math.abs(aa)<1e-9)d='sabit hızla gidiyor (ivme 0)';else if(v*aa>0)d='<b>hızlanıyor</b>: v ve a aynı işaretli (oklar aynı yönde)';else d='<b>yavaşlıyor</b>: v ve a zıt işaretli (oklar zıt yönde)';
  let h='t = '+f1(t)+' s · x = <b>'+f1(S0.x)+' m</b> · v = <b>'+sgn(v)+' m/s</b> (sürat '+f2(Math.abs(v))+' m/s) · a = <b>'+sgn(aa)+' m/s²</b><br><span style="font-size:15px">Araç '+(Math.abs(v)<1e-9?'':(v>0?'+x yönünde gidiyor ve ':'−x yönünde gidiyor ve '))+d+'.';
  if(aa<0&&v<-1e-9)h+=' <b>Dikkat:</b> ivme negatif ama araç hızlanıyor!';if(aa>0&&v<-1e-9)h+=' <b>Dikkat:</b> ivme pozitif ama araç yavaşlıyor!';
  if(v0*a<0){const tz=-v0/a;if(tz<=8)h+='<br>t = '+f2(tz)+' s\'de hız sıfır olur: '+(st?'fren biter ve araç durur.':'ivme sürdüğü için araç yön değiştirir.');}
  h+='<br>Hız-zaman grafiğinin eğimi her an a\'ya eşit; konum-zaman eğrisi hızlanırken dikleşir, yavaşlarken yatıklaşır.';
  if(IV.task>=0)h+='<br><b>'+IVG[IV.task].s+'</b>'+(IV.res?'<br>'+IV.res:'');
  $('#ivOut').innerHTML=h+'</span>';}
function ivLoop(ts){if(!IV.run)return;const d=Math.min(0.05,Math.max(0,(ts-IV.last)/1000));IV.last=ts;IV.t=Math.min(8,IV.t+d*1.5);$('#ivT').value=IV.t;ivDraw();if(IV.t>=8-1e-9){ivStop();$('#ivT').value=8;ivDraw();return;}IV.raf=requestAnimationFrame(ivLoop);}
$('#ivPlay').onclick=()=>{if(IV.run){ivStop();return;}if(+$('#ivT').value>=8-1e-9)$('#ivT').value=0;if(!motionOn()){$('#ivT').value=8;ivDraw();return;}IV.t=+$('#ivT').value;IV.run=true;$('#ivPlay').textContent='⏸ Durdur';IV.last=performance.now();IV.raf=requestAnimationFrame(ivLoop);};
['#ivV0','#ivA'].forEach(s=>$(s).addEventListener('input',()=>{IV.res='';ivDraw();}));$('#ivT').addEventListener('input',()=>{ivStop();ivDraw();});$('#ivStop').addEventListener('change',()=>{IV.res='';ivDraw();});
$$('[data-ivp]').forEach(b=>b.onclick=()=>{ivStop();const p=IVP[+b.dataset.ivp];$('#ivV0').value=p[0];$('#ivA').value=p[1];$('#ivStop').checked=!!p[2];$('#ivT').value=0;IV.res='';ivDraw();});
$$('[data-ivg]').forEach(b=>b.onclick=()=>{IV.task=+b.dataset.ivg;IV.res='';ivDraw();});
$('#ivCheck').onclick=()=>{if(IV.task<0){$('#ivOut').innerHTML+='<br><b>Önce bir görev seç.</b>';return;}const v0=+$('#ivV0').value,a=+$('#ivA').value,st=$('#ivStop').checked;
  IV.res=IVG[IV.task].ck(v0,a,st)?'<b style="color:var(--ok)">✔ Görev tamam!</b> Oynat ve okların yönünü izle.':'<b style="color:var(--bad)">✘ Henüz değil.</b> Şu an v₀ = '+sgn(v0)+' m/s, a = '+sgn(a)+' m/s²'+(st?', "Durunca dur" açık':'')+'. Hız ile ivmenin işaretlerini görevle karşılaştır.';ivDraw();};

/* --- Grafik dönüştürücü --- */
const GDK=[0,2.5,5,7.5,10];
let GD={mode:'edit',qu:null,qx0:0,ord:[0,1,2],pick:-1,score:0,n:0};
function gdV(t,u){const i=Math.max(0,Math.min(3,Math.floor(t/2.5)));return u[i]+(u[i+1]-u[i])*(t-GDK[i])/2.5;}
function gdX(t,u,x0){let x=x0;for(let i=0;i<4;i++){const a=GDK[i];if(t<=a)break;const b=Math.min(t,a+2.5);x+=(b-a)*(gdV(a,u)+gdV(b,u))/2;}return x;}
function gdCur(){return GD.mode==='edit'?{u:[0,1,2,3,4].map(i=>+$('#gdU'+i).value),x0:+$('#gdX0').value}:{u:GD.qu,x0:GD.qx0};}
function gdSeg(v0,v1){const a=(v1-v0)/2.5;let s='a = '+sgn(a)+' m/s²: ';
  if(v0===0&&v1===0)return s+'duruyor → x-t yatay';
  if(v0===v1)return s+'sabit '+sgn(v0)+' m/s ile '+(v0>0?'+x':'−x')+' yönünde → x-t '+(v0>0?'yükselen':'alçalan')+' doğru';
  if(v0*v1<0)return s+'v sıfırdan geçiyor → bir an durup yön değiştiriyor → x-t\'de '+(v0>0?'tepe':'çukur');
  const d=(v0+v1)>0?1:-1,sp=Math.abs(v1)>Math.abs(v0);
  return s+(d>0?'+x':'−x')+' yönünde '+(sp?'hızlanıyor':'yavaşlıyor')+' → x-t '+(d>0?'yükselen':'alçalan')+', '+(sp?'dikleşen':'yatıklaşan')+' eğri';}
function gdFns(u,x0){const xs=[],vs=[];for(let k=0;k<=100;k++){const t=k/10;xs.push(gdX(t,u,x0));vs.push(gdV(t,u));}
  const mx=Math.max(1e-9,...xs.map(Math.abs)),mv=Math.max(1e-9,...vs.map(Math.abs)),dx=Math.max(4,...xs.map(x=>Math.abs(x-x0)));
  return {v:[t=>gdV(t,u),t=>gdX(t,u,x0)*4/mx,t=>-gdV(t,u)],x:[t=>gdX(t,u,x0),t=>x0+gdV(t,u)*dx/mv,t=>2*x0-gdX(t,u,x0)]};}
function gdPanel(svg,o,f,col,lab){const G=grid(svg,o);const P=[];for(let k=0;k<=100;k++){const t=k/10;P.push([G.X(t),G.Y(f(t))]);}poly(svg,P,{stroke:col,'stroke-width':3.5,'stroke-linejoin':'round'});
  if(lab)svg.appendChild(el('text',{x:o.L+8,y:o.T+16,'font-size':'16','font-weight':'800',fill:css('--ink')},lab));return G;}
function gdRange(fs){let a=0,b=0;fs.forEach(f=>{for(let k=0;k<=100;k++){const y=f(k/10);a=Math.min(a,y);b=Math.max(b,y);}});return niceR(a,b);}
function gdDraw(){const {u,x0}=gdCur(),t=+$('#gdT').value;if(GD.mode==='edit'){u.forEach((v,i)=>$('#gdU'+i+'o').value=fmtN(v));$('#gdX0o').value=fmtN(x0);}$('#gdTo').value=fmtN(t);
  const svg=$('#gdSvg');svg.innerHTML='';const nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper'),ink=css('--ink');
  const F=gdFns(u,x0),top={x0:0,x1:10,sx:2.5,lx:2,L:70,R:700,T:24,B:178,xl:'',yl:'konum x (m)'},bot={x0:0,x1:10,sx:2.5,lx:2,L:70,R:700,T:240,B:394,xl:'zaman t (s) →',yl:'hız v (m/s)'};
  const showX=GD.mode!=='q2',showV=GD.mode!=='q1';
  const mini=(o,i)=>Object.assign({},o,{L:70+i*215,R:70+i*215+190,sx:5,nl:1,xl:'',yl:''});
  const mark=(o,i)=>{if(GD.pick<0)return;const okI=GD.ord.indexOf(0);if(i===okI||i===GD.pick)svg.appendChild(el('rect',{x:o.L-4,y:o.T-4,width:o.R-o.L+8,height:o.B-o.T+8,rx:6,fill:'none',stroke:i===okI?ok:bad,'stroke-width':3}));};
  if(showX){const r=gdRange([F.x[0]]);const o=Object.assign({},top,{y0:r[0],y1:r[1],sy:r[2]});const G=gdPanel(svg,o,F.x[0],ink);svg.appendChild(el('line',{x1:G.X(t),y1:o.T,x2:G.X(t),y2:o.B,stroke:ok,'stroke-width':1.5,'stroke-dasharray':'5 4'}));svg.appendChild(el('circle',{cx:G.X(t),cy:G.Y(F.x[0](t)),r:6,fill:ok,stroke:pp,'stroke-width':2}));}
  else{const r=gdRange(F.x);GD.ord.forEach((k,i)=>{const o=Object.assign(mini(top,i),{y0:r[0],y1:r[1],sy:r[2]});gdPanel(svg,o,F.x[k],ink,'ABC'[i]);mark(o,i);});svg.appendChild(el('text',{x:70,y:14,'font-size':'13',fill:css('--ink2')},'Seçenekler: konum-zaman (x₀ = '+fmtN(x0)+' m, aynı ölçek)'));}
  if(showV){const r=gdRange([F.v[0]]);const o=Object.assign({},bot,{y0:r[0],y1:r[1],sy:r[2]});const G=grid(svg,o);
    for(let i=0;i<4;i++){const P=pcs([],tt=>gdV(tt,u),GDK[i],GDK[i+1]);P.forEach(p=>{if(p.b-p.a<1e-9)return;const m=(p.a+p.b)/2,col=gdV(m,u)>1e-9?nv:gdV(m,u)<-1e-9?gd:css('--ink2');svg.appendChild(el('line',{x1:G.X(p.a),y1:G.Y(gdV(p.a,u)),x2:G.X(p.b),y2:G.Y(gdV(p.b,u)),stroke:col,'stroke-width':4,'stroke-linecap':'round'}));});}
    svg.appendChild(el('line',{x1:G.X(t),y1:o.T,x2:G.X(t),y2:o.B,stroke:ok,'stroke-width':1.5,'stroke-dasharray':'5 4'}));svg.appendChild(el('circle',{cx:G.X(t),cy:G.Y(gdV(t,u)),r:6,fill:ok,stroke:pp,'stroke-width':2}));}
  else{GD.ord.forEach((k,i)=>{const r=gdRange([F.v[k]]);const o=Object.assign(mini(bot,i),{y0:r[0],y1:r[1],sy:r[2]});gdPanel(svg,o,F.v[k],nv,'ABC'[i]);mark(o,i);});svg.appendChild(el('text',{x:70,y:230,'font-size':'13',fill:css('--ink2')},'Seçenekler: hız-zaman (yatay çizgi v = 0)'));}
  const P=pcs([2.5,5,7.5],tt=>gdV(tt,u),0,10),D=P.reduce((s,p)=>s+p.A,0),Y=P.reduce((s,p)=>s+Math.abs(p.A),0);
  const story='<br>'+[0,1,2,3].map(i=>fmtN(GDK[i])+'–'+fmtN(GDK[i+1])+' s: v '+fmtN(u[i])+' → '+fmtN(u[i+1])+' m/s, '+gdSeg(u[i],u[i+1])).join('<br>')+'<br>Toplam (0–10 s): Δx = alanların toplamı = <b>'+sgn(D)+' m</b> · yol = <b>'+f2(Y)+' m</b> · son konum x = '+f2(x0+D)+' m';
  let h;if(GD.mode==='edit'){h='t = '+fmtN(t)+' s · x = <b>'+f2(gdX(t,u,x0))+' m</b> · v = <b>'+sgn(gdV(t,u))+' m/s</b> (x-t\'nin bu andaki eğimi)<br><span style="font-size:15px">x₀ = '+fmtN(x0)+' m'+story+'</span>';}
  else{const q1=GD.mode==='q1';h='<b>Soru '+(GD.n+(GD.pick<0?1:0))+'</b> · skor '+GD.score+' / '+GD.n+'<br><span style="font-size:15px">'+(q1?'Üstteki konum-zaman grafiğine karşılık gelen hız-zaman grafiği hangisi? (A, B, C)':'Alttaki hız-zaman grafiğine ve x₀ = '+fmtN(x0)+' m başlangıç konumuna karşılık gelen konum-zaman grafiği hangisi? (A, B, C)');
    if(GD.pick>=0){const k=GD.ord[GD.pick];h+='<br>'+(k===0?'<b style="color:var(--ok)">✔ Doğru.</b> ':'<b style="color:var(--bad)">✘ Yanlış.</b> Doğrusu '+'ABC'[GD.ord.indexOf(0)]+'. '+(k===1?'Seçtiğin grafik öteki grafiğin <b>şeklini kopyalıyor</b>: ':'Seçtiğin grafikte <b>yönler ters</b>: '));
      h+=q1?'Hız, konum-zaman grafiğinin her andaki eğimidir; x-t yükselirken v &gt; 0, alçalırken v &lt; 0, tepe ya da çukurda v = 0.':'Konum, x₀\'dan başlayıp hız-zaman alanları eklenerek bulunur; v &gt; 0 iken x artar, v &lt; 0 iken azalır, v sıfırdan geçerken x-t tepe ya da çukur yapar.';
      h+=story+'<br>"Düzenle" ile bu hareketi inceleyebilir ya da yeni soru alabilirsin.';}
    h+='</span>';}
  $('#gdOut').innerHTML=h;}
function gdMode(m){GD.mode=m;const ed=m==='edit';$('#gdEd1').style.display=ed?'':'none';$('#gdAns').style.display=ed?'none':'';}
function gdNewQ(m){const r=n=>Math.floor(Math.random()*n);let u,x0,ok=false,k=0;
  while(!ok&&k<60){k++;u=[0,1,2,3,4].map(()=>r(9)-4);x0=[-10,-5,0,5,10][r(5)];if(new Set(u).size<2)continue;const F=gdFns(u,x0),fs=m==='q1'?F.v:F.x;let mind=1e9;
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let d=0;for(let s=0;s<=20;s++){const t=s/2;d=Math.max(d,Math.abs(fs[i](t)-fs[j](t)));}mind=Math.min(mind,d);}ok=mind>1.5;}
  GD.qu=u;GD.qx0=x0;GD.ord=[0,1,2].sort(()=>Math.random()-0.5);GD.pick=-1;gdMode(m);gdDraw();}
['#gdU0','#gdU1','#gdU2','#gdU3','#gdU4','#gdX0'].forEach(s=>$(s).addEventListener('input',()=>{if(GD.mode!=='edit'){GD.pick=-1;gdMode('edit');}gdDraw();}));
$('#gdT').addEventListener('input',gdDraw);
$('#gdEdit').onclick=()=>{if(GD.mode!=='edit'&&GD.qu){GD.qu.forEach((v,i)=>$('#gdU'+i).value=v);$('#gdX0').value=GD.qx0;}GD.pick=-1;gdMode('edit');gdDraw();};
$('#gdQ1').onclick=()=>gdNewQ('q1');$('#gdQ2').onclick=()=>gdNewQ('q2');
$$('[data-gdc]').forEach(b=>b.onclick=()=>{if(GD.mode==='edit'||GD.pick>=0)return;GD.pick=+b.dataset.gdc;GD.n++;if(GD.ord[GD.pick]===0)GD.score++;gdDraw();});

/* --- Durma mesafesi laboratuvarı --- */
let DM={run:false,raf:0,last:0,tau:0,msg:''};
function dmCalc(v,tr,a,D){const tf=v/a,dr=v*tr,df=v*tf/2,tot=dr+df;let hit=null;if(tot>D+1e-9)hit=D<=dr?v:Math.sqrt(Math.max(0,v*v-2*a*(D-dr)));return {v,tr,a,D,tf,dr,df,tot,T:tr+tf,hit};}
function dmC(){return dmCalc(+$('#dmV').value,+$('#dmTr').value+($('#dmPh').checked?1:0),+$('#dmA').value,+$('#dmD').value);}
function dmPos(c,t){if(t<=c.tr)return c.v*t;const s=Math.min(t-c.tr,c.tf);return c.dr+c.v*s-c.a*s*s/2;}
function dmVel(c,t){return t<=c.tr?c.v:Math.max(0,c.v-c.a*(t-c.tr));}
function dmStop(){DM.run=false;cancelAnimationFrame(DM.raf);$('#dmGo').textContent='▶ Fren testi';}
function dmDraw(){const c=dmC();['dmTr','dmA','dmD'].forEach(k=>$('#'+k+'o').value=fmtN(+$('#'+k).value));$('#dmVo').value=fmtN(c.v);
  const t=Math.min(DM.tau,c.T),xs=dmPos(c,t),vs=dmVel(c,t);
  const svg=$('#dmSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),bad=css('--bad'),pp=css('--paper');
  const Xm=Math.max(40,c.D,c.tot)*1.08,RX=d=>40+d/Xm*640;
  svg.appendChild(el('rect',{x:20,y:46,width:680,height:40,rx:6,fill:ln}));for(let x=34;x<700;x+=40)svg.appendChild(el('rect',{x,y:64,width:20,height:4,fill:pp}));
  for(let k=0;k<6;k++)svg.appendChild(el('rect',{x:RX(c.D)+k*7-2,y:48,width:4,height:36,fill:pp,stroke:i2,'stroke-width':.5}));
  svg.appendChild(el('text',{x:RX(c.D)+20,y:38,'text-anchor':'middle','font-size':'12','font-weight':'700',fill:bad},'engel: '+fmtN(c.D)+' m'));
  svg.appendChild(el('rect',{x:RX(0),y:92,width:Math.max(1,RX(c.dr)-RX(0)),height:10,fill:nv,opacity:.8}));svg.appendChild(el('rect',{x:RX(c.dr),y:92,width:Math.max(1,RX(c.tot)-RX(c.dr)),height:10,fill:gd,opacity:.8}));
  [[0,'görür'],[c.dr,'frene basar'],[c.tot,'durur']].forEach(([d,s],i)=>{svg.appendChild(el('line',{x1:RX(d),y1:88,x2:RX(d),y2:108,stroke:ink,'stroke-width':1.5}));svg.appendChild(el('text',{x:RX(d),y:122+(i===1?14:0),'text-anchor':i===0?'start':(RX(d)>630?'end':'middle'),'font-size':'12',fill:i2},s+' ('+f1(d)+' m)'));});
  const px=RX(xs);svg.appendChild(el('rect',{x:px-40,y:54,width:40,height:16,rx:5,fill:c.hit!==null&&xs>=c.D-1e-6?bad:nv}));[px-31,px-9].forEach(wx=>svg.appendChild(el('circle',{cx:wx,cy:72,r:5,fill:ink})));
  const tm=Math.max(4,Math.ceil(c.T)),rv=niceR(0,c.v),o={x0:0,x1:tm,sx:tm>12?2:1,lx:tm>12?1:(tm>8?2:1),y0:0,y1:rv[1],sy:rv[2],L:60,R:700,T:170,B:370,xl:'zaman t (s) →',yl:'hız v (m/s) ↑'};const G=grid(svg,o);
  pgon(svg,[[G.X(0),G.Y(0)],[G.X(0),G.Y(c.v)],[G.X(c.tr),G.Y(c.v)],[G.X(c.tr),G.Y(0)]],{fill:nv,opacity:.32});pgon(svg,[[G.X(c.tr),G.Y(0)],[G.X(c.tr),G.Y(c.v)],[G.X(c.T),G.Y(0)]],{fill:gd,opacity:.38});
  poly(svg,[[G.X(0),G.Y(c.v)],[G.X(c.tr),G.Y(c.v)],[G.X(c.T),G.Y(0)],[G.X(tm),G.Y(0)]],{stroke:ink,'stroke-width':3.5});
  svg.appendChild(el('text',{x:(G.X(0)+G.X(c.tr))/2,y:G.Y(c.v/2)+5,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ink},f1(c.dr)+' m'));
  svg.appendChild(el('text',{x:G.X(c.tr+c.tf/3),y:G.Y(c.v/3)+5,'text-anchor':'middle','font-size':'13','font-weight':'700',fill:ink},f1(c.df)+' m'));
  if(DM.tau>0){svg.appendChild(el('line',{x1:G.X(t),y1:o.T,x2:G.X(t),y2:o.B,stroke:ok,'stroke-width':1.5,'stroke-dasharray':'5 4'}));svg.appendChild(el('circle',{cx:G.X(t),cy:G.Y(vs),r:6,fill:ok,stroke:pp,'stroke-width':2}));}
  const half=dmCalc(c.v/2,c.tr,c.a,c.D),dbl=dmCalc(2*c.v,c.tr,c.a,c.D);
  let h='v = '+fmtN(c.v)+' m/s ('+f1(c.v*3.6)+' km/sa) · tepki süresi '+f1(c.tr)+' s'+($('#dmPh').checked?' (telefon dahil)':'')+' → <b>tepki yolu = v · t<sub>r</sub> = '+f1(c.dr)+' m</b> (turuncu dikdörtgen)<br>';
  h+='Fren: hız '+f2(c.tf)+' s\'de sıfıra iner (a = −'+fmtN(c.a)+' m/s²) → <b>fren yolu = ½ · '+f2(c.tf)+' · '+fmtN(c.v)+' = '+f1(c.df)+' m</b> (mavi üçgen)<br><b>Durma mesafesi = '+f1(c.tot)+' m</b><br><span style="font-size:15px">';
  h+=c.hit===null?'<b style="color:var(--ok)">Araç engelden '+f1(c.D-c.tot)+' m önce duruyor.</b>':'<b style="color:var(--bad)">Araç duramıyor: engele yaklaşık '+f1(c.hit)+' m/s ('+f1(c.hit*3.6)+' km/sa) hızla ulaşıyor.</b>';
  h+='<br>Aynı tepki süresi ve ivmeyle: hız yarı ('+f1(c.v/2)+' m/s) → '+f1(half.tot)+' m · hız iki katı ('+f1(2*c.v)+' m/s) → '+f1(dbl.tot)+' m (tepki yolu 2 kat, fren yolu 4 kat).';
  if(DM.msg)h+='<br><b>'+DM.msg+'</b>';
  $('#dmOut').innerHTML=h+'</span>';}
function dmLoop(ts){if(!DM.run)return;const c=dmC(),d=Math.min(0.05,Math.max(0,(ts-DM.last)/1000));DM.last=ts;DM.tau=Math.min(c.T,DM.tau+d*c.T/4);dmDraw();if(DM.tau>=c.T-1e-9){dmStop();return;}DM.raf=requestAnimationFrame(dmLoop);}
$('#dmGo').onclick=()=>{if(DM.run){dmStop();return;}DM.msg='';const c=dmC();if(!motionOn()){DM.tau=c.T;dmDraw();return;}DM.tau=0;DM.run=true;$('#dmGo').textContent='⏸ Durdur';DM.last=performance.now();DM.raf=requestAnimationFrame(dmLoop);};
['#dmV','#dmTr','#dmA','#dmD'].forEach(s=>$(s).addEventListener('input',()=>{dmStop();DM.tau=0;DM.msg='';dmDraw();}));$('#dmPh').addEventListener('change',()=>{dmStop();DM.tau=0;DM.msg='';dmDraw();});
$('#dmX2').onclick=()=>{dmStop();DM.tau=0;const v=+$('#dmV').value;if(2*v>35)DM.msg='Bu laboratuvarda en büyük hız 35 m/s; önce hızı yarıya indir.';else{$('#dmV').value=2*v;DM.msg='Hız iki katına çıktı: durma mesafesini öncekiyle karşılaştır.';}dmDraw();};
$('#dmH').onclick=()=>{dmStop();DM.tau=0;const v=+$('#dmV').value;$('#dmV').value=Math.max(5,Math.round(v/2));DM.msg=v/2<5?'En küçük hız 5 m/s.':'';dmDraw();};

/* --- İşaret avcısı --- */
const IAT={h:'Hızlanıyor',y:'Yavaşlıyor',s:'Sabit hızla gidiyor',d:'O an hızı sıfır'};
let IA={v:6,a:-2,rep:2,done:false,score:0,n:0,msg:''};
function iaKey(v,a){return v===0?'d':a===0?'s':v*a>0?'h':'y';}
function iaWhy(v,a){if(v===0)return 'Hız 0: cisim o an duruyor'+(a?'; ama ivmesi '+sgn(a)+' m/s², yani hemen '+(a>0?'+x':'−x')+' yönünde harekete geçecek (yön değiştiriyor ya da kalkıyor). Hız sıfırken ivme sıfır olmak zorunda değil.':'; ivme de 0.');
  if(a===0)return 'İvme 0: hız değişmiyor, cisim '+(v>0?'+x':'−x')+' yönünde sabit hızla gidiyor.';
  if(v*a>0)return 'v ve a aynı işaretli (aynı yönlü): sürat artıyor, cisim hızlanıyor'+(a<0?'. İvme negatif olduğu hâlde!':'.');
  return 'v ve a zıt işaretli (zıt yönlü): sürat azalıyor, cisim yavaşlıyor'+(a>0?'. İvme pozitif olduğu hâlde!':'.');}
function iaNew(){const r=n=>Math.floor(Math.random()*n),s=()=>r(2)?1:-1;let v,a;
  if(Math.random()<0.15){v=0;a=(r(3)+1)*s();}else{v=(r(8)+1)*s();a=Math.random()<0.18?0:(r(3)+1)*s();}
  IA.v=v;IA.a=a;IA.rep=(IA.rep+1)%3;IA.done=false;IA.msg='';iaDraw();}
function iaDraw(){const svg=$('#iaSvg');svg.innerHTML='';const ink=css('--ink'),i2=css('--ink2'),ln=css('--line'),nv=css('--navy2'),gd=css('--gold'),ok=css('--ok'),pp=css('--paper');const v=IA.v,a=IA.a;
  if(IA.rep===0){svg.appendChild(el('text',{x:360,y:95,'text-anchor':'middle','font-size':'40','font-weight':'800',fill:nv},'v = '+sgn(v)+' m/s'));svg.appendChild(el('text',{x:360,y:160,'text-anchor':'middle','font-size':'40','font-weight':'800',fill:gd},'a = '+sgn(a)+' m/s²'));
    svg.appendChild(el('text',{x:360,y:220,'text-anchor':'middle','font-size':'16',fill:i2},'(+ yön: sağ)'));}
  else if(IA.rep===1){svg.appendChild(el('rect',{x:20,y:130,width:680,height:34,rx:6,fill:ln}));const px=360;svg.appendChild(el('rect',{x:px-30,y:118,width:60,height:22,rx:6,fill:i2}));[px-17,px+17].forEach(wx=>svg.appendChild(el('circle',{cx:wx,cy:142,r:7,fill:ink})));
    if(v)arrow(svg,px,80,px+v*22,80,nv,6);else svg.appendChild(el('text',{x:px,y:86,'text-anchor':'middle','font-size':'18','font-weight':'700',fill:nv},'v = 0'));
    if(a)arrow(svg,px,200,px+a*45,200,gd,6);else svg.appendChild(el('text',{x:px,y:206,'text-anchor':'middle','font-size':'18','font-weight':'700',fill:gd},'a = 0'));
    svg.appendChild(el('text',{x:24,y:40,'font-size':'15',fill:i2},'turuncu ok: hız (v) · mavi ok: ivme (a) · ok uzunluğu büyüklükle orantılı'));arrow(svg,630,240,700,240,ink,2);svg.appendChild(el('text',{x:622,y:245,'text-anchor':'end','font-size':'14','font-weight':'700',fill:ink},'+x'));}
  else{const o={x0:0,x1:4,sx:1,y0:-16,y1:16,sy:8,L:200,R:560,T:20,B:220,xl:'t (s)',yl:'v (m/s)'};const G=grid(svg,o);poly(svg,[[G.X(0),G.Y(v-2*a)],[G.X(4),G.Y(v+2*a)]],{stroke:nv,'stroke-width':4});
    svg.appendChild(el('line',{x1:G.X(2),y1:o.T,x2:G.X(2),y2:o.B,stroke:ok,'stroke-width':1.5,'stroke-dasharray':'5 4'}));svg.appendChild(el('circle',{cx:G.X(2),cy:G.Y(v),r:7,fill:ok,stroke:pp,'stroke-width':2}));svg.appendChild(el('text',{x:G.X(2)+10,y:o.T+14,'font-size':'14','font-weight':'700',fill:ok},'t = 2 s anı'));}
  let h='Tur '+(IA.n+(IA.done?0:1))+' · skor <b>'+IA.score+' / '+IA.n+'</b> · gösterim: '+['sayılar','oklar','hız-zaman grafiği'][IA.rep]+'<br><span style="font-size:15px">'+(IA.done?IA.msg:'Bu anda cisim için hangisi doğru? Aşağıdaki dört düğmeden birini seç.')+'</span>';
  $('#iaOut').innerHTML=h;}
$$('[data-ia]').forEach(b=>b.onclick=()=>{if(IA.done){$('#iaOut').innerHTML+='<br><b>Yeni durum için "Yeni durum"a bas.</b>';return;}const k=iaKey(IA.v,IA.a),c=b.dataset.ia===k;IA.n++;if(c)IA.score++;IA.done=true;
  IA.msg=(c?'<b style="color:var(--ok)">✔ Doğru: '+IAT[k]+'.</b> ':'<b style="color:var(--bad)">✘ Doğrusu: '+IAT[k]+'.</b> ')+'v = '+sgn(IA.v)+' m/s, a = '+sgn(IA.a)+' m/s². '+iaWhy(IA.v,IA.a)+(IA.n%10===0?'<br><b>10 tur tamam: '+IA.score+' doğru.</b>':'');iaDraw();});
$('#iaNew').onclick=iaNew;$('#iaReset').onclick=()=>{IA.score=0;IA.n=0;iaNew();};
function stopAll(){if(typeof IV!=='undefined'&&IV.run)ivStop();if(typeof DM!=='undefined'&&DM.run){dmStop();DM.tau=dmC().T;dmDraw();}}
"""
# JS içindeki sabitler Python doğrulamalarıyla aynı olmalı
assert "const ALP=[[0,12,12,0],[5,5,5,5],[8,0,-8,-8],[10,5,0,0]];" in SIM and 'id="alV1" min="-12" max="12" step="1" value="12"' in SEC
assert "const IVP=[[2,1.5,0],[10,-2.5,1],[0,-1.5,0],[-8,2,1],[8,-2,0]];" in SIM and 'id="ivV0" min="-10" max="10" step="1" value="10"' in SEC and 'id="ivA" min="-4" max="4" step="0.5" value="-2.5"' in SEC
assert "Math.abs(8*v+32*a)<1e-9" in SIM and "v+4*a<=0" in SIM
assert 'id="dmV" min="5" max="35" step="1" value="20"' in SEC and 'id="dmTr" min="0.5" max="2.5" step="0.1" value="1"' in SEC and 'id="dmA" min="2" max="8" step="0.5" value="5"' in SEC and 'id="dmD" min="20" max="150" step="5" value="70"' in SEC
assert "const tf=v/a,dr=v*tr,df=v*tf/2,tot=dr+df" in SIM and "Math.sqrt(Math.max(0,v*v-2*a*(D-dr)))" in SIM
assert not re.search(r'^(?:const|let|function)\s+(fmt|plain|el|css|go|tick|save|state|body|bar|h|S|KEY|TABS|grade|report|flush|shuf|makeQ|NS|MINI|QUIZ)\b',SIM,re.M)
build({'TITLE':'Fizik 9 · Hafta 8 · Düzgün doğrusal ve ivmeli hareket','CRUMB':'Fizik · Ünite 2 Kuvvet ve Hareket · Hafta 8','SUBTITLE':'Sabit hızlı hareket, ivme, hız-zaman grafiği (eğim = ivme, alan = yer değiştirme), negatif ivme ve yavaşlama, x-t ↔ v-t','PALETTE':PALETTES['fiz'],'FOOT':'Fen Lisesi 9 · Fizik · Ünite 2 · Hafta 8','KEY':'ah9-fiz-h08','PACKAGE':'Fizik 9 · Ünite 2 · Hafta 8 · Düzgün doğrusal ve ivmeli hareket','PAKET':'fiz-h08','HAFTA':'8','SECTIONS':SEC,'MINI':MINI,'QUIZ':QUIZ,'SIMJS':SIM,'INIT':'alDraw();ivDraw();gdMode(\'edit\');gdDraw();dmDraw();iaDraw();'},'fiz-h08.html')
