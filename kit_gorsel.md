# Konu görselleri: adım adım animasyonlu şemalar (k6, s4.14'ten itibaren)

Amaç: Konu sekmesi yazı ağırlıklı olmasın; her bölümde öğrencinin zihninde fikri şekillendiren bir görsel bulunsun.
Sahneler kodsuz, veri olarak `kit_ek/<paket>.json` dosyasının `gorsel` anahtarında tanımlanır; şablondaki k6 motoru çizer ve oynatır.

## Nasıl çalışır
Şablondaki k6 motoru, `gorsel` dizisindeki her sahneyi Konu sekmesinde (#t3) ilgili "3.x" bölümüne yerleştirir:
başlık "🎬 …", bir SVG, altta adım açıklaması (büyük, okunur), ▶ Oynat / ◀ ▶ / adım noktaları. Ekrana girince bir kez kendiliğinden oynar
(hareket azaltma açıksa oynamaz). Her adımda yalnız değişen alanlar verilir; sayısal alanlar yumuşak geçişle değişir.

Örnek (çalışan, inceleyerek başla): `kit_ek/kim-h10.json` içindeki `gorsel[0]` (bölüm 3.1, değerlik elektronunun çekimi).

## Şema
```
"gorsel": [ {
  "bolum": "3.3",                       // Konu'daki bölüm numarası
  "yer": "bas" | "<paragraf başı>",     // "bas": bölüm başlığından hemen sonra; ya da bölümdeki bir üst düzey p/ol/ul/div bloğunun düz metin başı → o bloğun ardına
  "baslik": "Soru biçiminde kısa başlık?",
  "vb": [420, 260],                     // viewBox genişlik 360-440 (kural 300-600), yükseklik 150-500
  "nesne": [ {id, t, ...}, ... ],       // başlangıç durumu
  "adim": [ {"yazi": "...", "ms": 1200, "d": {id: {alan: değer}}}, ... ],  // 2-8 adım; adim[0]'da d olmaz
  "katla": ["<blok başı>", ...]         // isteğe bağlı: animasyonun TAMAMEN kapsadığı bloklar "📄 Metin olarak oku" altına katlanır
} ]
```
Nesne türleri (t) ve zorunlu alanlar: `daire` cx,cy,r · `elips` cx,cy,rx,ry · `kutu` x,y,w,h (rx köşe) · `cizgi` x1,y1,x2,y2 · `ok` x1,y1,x2,y2 (uçta ok başı) · `yol` d (SVG path) · `yazi` x,y,s (s kısa metin; HTML yok, ≤ 34 karakter; `fs` ≥ 12, varsayılan 14; `hiza`: "sol"/"sag", varsayılan orta; `kalin`: true).
Ortak: `renk` (çizgi; yazıda metin rengi), `dolgu`, `kal` (çizgi kalınlığı), `kesik` (true: kesikli), `o` (opaklık 0-1; gizli başlatıp sonra göstermek için o:0), `dx`,`dy` (öteleme), `rot` (derece), `ol` (ölçek), `bilgi` (dokunulabilir sıcak nokta: dokununca açıklama adım yazısının yerinde "🔎 …" olarak çıkar; 1-2 cümle).
`yol` nesnesinde `rot`/`ol` (x, y) noktası çevresinde döner/ölçeklenir: yolu döndürecek ya da büyütecekseniz şeklin merkezini `x`,`y` olarak verin.
Sayısal (tweenlenir): x y x1 y1 x2 y2 cx cy r rx ry w h o kal dx dy rot ol fs. Adımda `s` (yazı metni), `renk`, `dolgu`, `d` (yol) de değiştirilebilir.
Renkler yalnız tema belirteçleri (açık/koyu temada otomatik uyum): navy (ders rengi koyu), koyu, gold, gold2 (açık sarı zemin), ok (yeşil, doğru), bad (kırmızı), ink (ana metin), ink2 (ikincil metin), sky (açık mavi zemin), paper (kart zemini), bg, line (gri çizgi), def/def2 (tanım mavisi / zemini), warn/warn2 (uyarı turuncusu / zemini), yok (dolgu yok).
Sabit renk kodu (#...) KULLANMA.
Dikkat: belirteçlerin görünen rengi derse göre değişir (ör. fizikte gold mavi, navy turuncu; kimyada navy yeşil). Adım yazısında renk adı geçecekse ekran görüntüsünde gördüğün rengi yaz ya da renk adı yerine "kalın çizgi", "kesikli ok" gibi biçim söyle.

## Hedef (paket başına)
1. Konu'daki her 3.x bölümünde en az bir görsel olsun (simülasyon, SVG, tablo ya da animasyon). Önce mevcut durumu ölç:
   `node kit_qa_tasarim.js <paket>` → "görselsiz bölüm" ve "180 kelimeden uzun görselsiz metin" uyarılarına bak. Hedef: ikisi de kalmasın
   (görselsiz akış ≤ 150-180 kelime). Görselsiz uzun akışları animasyon ekleyerek böl ya da animasyonun kapsadığı paragrafları katla.
2. Paket başına 2-7 sahne (boşluk az olan pakette 2-3, çok olanda 5-7). Önce görselsiz bölümler, sonra en uzun metin akışları, sonra kavramsal olarak en zor fikir.
3. Seçim ölçütü: hareketin anlam taşıdığı yerler (bir süreç, bir değişkenin değişince ne olduğu, karşılaştırma, adım adım çözüm/inşa, dönüşüm).
   Metni kutulara bölüp oynatmak (slayt) DEĞİL; şekil düşünceyi göstermeli. Ezber listesi yerine "neden"i gösteren sahne.
4. Adım yazıları (≤ 45 kelime, ideal 20-35) anahtar fikri taşır: her adım tek bir fikir. Önemli kısmı <b>…</b> ile vurgula. Son adım kısa bir özet/kural olabilir.
5. `katla`: yalnız animasyonun içeriğini BÜTÜNÜYLE kapsadığı paragraflar (bilgi kaybı olmasın; tanım kutuları, örnek çözümler, uyarılar katlanmaz). Emin değilsen katlama.
6. Mevcut simülasyonları, şemaları, Dur ve dene kutularını, metni DEĞİŞTİRME. Yalnız ekle.

## Tasarım kuralları
- Telefon 390 px genişlikte görülür; SVG yaklaşık 340 px'e sığdırılır. vb genişliği 360-440 tut ki yazılar küçülmesin; fs 13-16 yazı, 18-22 başlık etiketi.
- Yazı etrafında bol boşluk (%30): kullanıcı büyük yazı tipi kullanabilir. Etiketler şekillerle ve birbiriyle çakışmasın; Türkçe karakter genişliği ~0.6×fs.
- Az nesne, net hiyerarşi: vurgu rengi (bad/gold/ok) yalnız değişen ya da önemli öğede. Arka planlar paper/bg/sky/gold2/def2.
- Matematik: koordinat düzlemi, sayı doğrusu, kümeler (Venn), adım adım cebir (yazılar `s` ile değişir), geometrik inşa.
  Fizik: kuvvet okları, hareket, enerji çubukları. Kimya: tanecik/atom modelleri, tepkime öncesi/sonrası. Biyoloji: hücre/organel süreçleri, akış şemaları.
- İçerik doğruluğu esas: 9. sınıf MEB müfredatı (Maarif Modeli) düzeyi; paketin mevcut metniyle tutarlı (sayılar, gösterimler, terimler aynı).
- Dil: TDK yazımı, Türkçe karakterler, uzun tire (—) yok (virgül, iki nokta, yay ayraç kullan), kişi adı yok, okul adı yok, sen dili.
- JSON dosyasını `json.dumps(d, ensure_ascii=False, indent=1)+'\n'` biçiminde yaz (diğer anahtarları bozmadan; Python ile yükle-değiştir-yaz).

## Doğrulama
```
python3 kit_ek_dogrula.py <paket>      # şema, renk, yazı uzunluğu, yer/katla eşleşmesi → "tamam"
python3 kit_uret_hNN_<ders>.py         # paketi yeniden üret
node kit_qa_tasarim.js <paket>         # "görselsiz bölüm" ve "180 kelimeden uzun görselsiz metin" uyarısı kalmasın
```
Her sahnenin her adımını 390 px genişlikte, açık ve koyu temada gözle kontrol et (çakışan ya da taşan yazı yok).
Sahne kimlikleri sayfada `k6a0`, `k6a1`, … (gorsel dizisindeki sıra).

# Haftanın kavram haritası (`harita`, s4.16'dan itibaren)
Konu sekmesinin başında (ilk 3.x başlığından önce) adım adım kurulan bir kavram haritası; Özet sekmesinin başında tamamlanmış hâli çıkar.
Kutulara dokununca öğrenci ilgili 3.x bölümüne gider (`git`). Örnek: `kit_ek/kim-h05.json` → `harita`.
```
"harita": {"baslik": "Haftanın haritası: <kısa ana fikir>", "vb": [380, H], "nesne": [...], "adim": [...]}
```
Şema `gorsel` sahnesiyle aynıdır; `bolum`/`yer`/`katla` yoktur, nesnelerde ek olarak `git` ("3.2") vardır (kutu ve üstündeki yazılara aynı `git`).
- Düzen dikey ve dar: vb genişliği 380 (360-400), yükseklik 300-480; yan yana en çok 3 kutu.
- Kutu başlığı fs 15 kalın (≤ 16 karakter), alt satır fs 13 ink2 (≤ 20 karakter).
- 5-9 kutu (10+ bölümlü pakette bölüm sayısı kadar). Her 3.x bölümü en az bir kutuyla `git` alır. "Fen lisesi derinliği" bölümü kesik kenarlı kutu.
- Oklar ilişkiyi gösterir (neden-sonuç, parça-bütün, girdi-çıktı, genel-özel); kutuların içinden geçmez, kesişmez. Harita bölüm listesinin kopyası değildir.
- 4-7 adım; her adım 1-3 kutu açar (o:0 → o:1). Adım yazısı ≤ 40 kelime, ilişkiyi cümleyle söyler, sonunda "(3.2)". Son adım "Bir kutuya dokun, o bölüme git." ile biter.
- Vektör oku için U+20D7 birleşik karakterini kullanma (bazı yazı tiplerinde kutu çıkar); vektörü <b>a</b> ile yaz.

# Hızlı tekrar kartları (`tekrar`, s4.16'dan itibaren)
Ana sayfadaki "⚡ Hızlı tekrar" kutusunda aralıklı tekrarla (Leitner: 1 · 3 · 7 · 14 · 30 gün; cihazda `ah9-tekrar-<id>`) sorulan ön/arka kartlar.
```
"tekrar": [ {"bolum": "3.1", "on": "Soru ya da istem", "arka": "Kısa, kesin cevap"}, ... ]
```
- 8-12 kart; her 3.x bölümünden en az biri. Paketteki "Sık yapılan hatalar"dan 2-3 kart.
- Ön yüz ≤ 25 kelime, tek şey sorar; arka yüz ≤ 35 kelime (ideal 8-20), önce doğrudan cevap. Çoktan seçmeli değil; Dur ve dene / test kopyası değil.
- HTML yalnız <b>, <sub>, <sup>, <i>. `python3 kit_tekrar_uret.py` (ya da `kit_uret_hepsi.py`) kartları `tekrar_kartlari.js` dosyasına toplar.

## Doğrulama (harita + tekrar)
```
python3 kit_ek_dogrula.py <paket>                 # "tamam"; "bağlantı" uyarısı kalmasın
node <k7test> <paket>                              # harita yeri, bölüme gitme, Özet kopyası, çözümlü örnek adımları
```
Son adımı 390 px'te açık ve koyu temada gözle kontrol et (taşan yazı, çakışma, kutudan geçen ok, "⤢ Büyüt" düğmesi yok).
