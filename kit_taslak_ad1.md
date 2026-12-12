# Ara Değerlendirme 1 (H1–4) — düz metin taslaklar (4 ders)

Not: tymm.meb.gov.tr üretim ortamından erişilemedi; kapsam yol haritası §6'ya ve H3 taslak notlarına dayanır. Doğru cevaplar ve çeldiriciler her dersin kit_uret_ad1_*.py betiğinde assert ile yeniden hesaplanır.

---

# Matematik · Ara Değerlendirme 1 (AD-1, H1–H4) — düz metin taslak

Kapsam: Ünite 1 Sayılar bütünü — H1 üslü ve köklü gösterimler · H2 gerçek sayı aralıkları · H3 sayı kümeleri ve işlem özellikleri · H4 özdeşlikler.
Biçim (yol haritası §6): 20 soru = 18 ÇS + 2 açık uçlu · 60 dk · ÇS kademesi 4 temel · 8 orta · 6 fen lisesi; açık uçlular fen lisesi.
Müfredat notu: tymm.meb.gov.tr bu ortamdan erişilemedi; kazanım eşlemesi kit_taslak_h03.md başındaki notlara (MAT.9.1.x) ve paketlerin hedef kutularına dayanıyor.
Farklılık kontrolü: mat-h01…h04 paketlerinin QUIZ, MINI ve çözümlü örnekleri tek tek okundu; aşağıdaki soruların hiçbiri bunların kopyası ya da sayı değiştirilmiş biçimi değil. Çeldiriciler her paketin "Sık yapılan 5 hata" listesinden (ve konu anlatımındaki tuzak kutularından) türetildi.

## Soru listesi

| No | Hf | Kademe | Tip | Bağlam | Ölçtüğü kavram | Çeldiricilerin kaynağı (hata) |
|---|---|---|---|---|---|---|
| 1 | H1 | temel | hata bulma | — | −5² + 2⁻¹·4 + 5⁰ çözümünde hatalı adım (−5² ile (−5)² farkı) | H1: "−2² = 4 sanmak"; "2⁻³ = −8 sanmak" (negatif üs → negatif sayı); 5⁰ = 0 sanmak; hatayı görmemek |
| 2 | H2 | temel | yorumlama (SVG: iki sayı doğrusu) | — | A = [−3, 1), B = (−1, 4] çiziminden A ∪ B | H2: birleşim/kesişim karıştırma → (−1, 1); uç ayracını yanlış kümeden alma → [−3, 4), (−3, 4] |
| 3 | H3 | temel | transfer | telefon | ℤ'nin hangi işleme kapalı olduğu (hesap uygulaması "HATA" verir mi?) | H3: tek örnekle kapalılık sanmak (6 ÷ 3); ortalama (3 + 4)/2; H1: 2⁻¹ = 1/2 (negatif üs) |
| 4 | H4 | temel | yorumlama (HTML tablo) | — | Tablodaki x = 1…5 değerlerinin (x − 3)² ile uyuşması | H4: farkın karesini iki kare farkı sanmak (x² − 9, 9 − x²; ikisi de yalnız x = 3'te uyar: "tek değer ispat değildir"); işaret hatası (x + 3)² |
| 5 | H1 | orta | transfer | Kocaeli / İzmit Körfezi | 12 mm yağışın 3,1 × 10⁸ m² yüzeye düşen hacmi, bilimsel gösterim | Bilimsel gösterimde normalleştirmeyi unutma (37,2 × 10⁵ → 3,72 × 10⁵); mm ↔ cm karışıklığı (10⁻²); negatif üssün işaretini atma (10³) |
| 6 | H1 | orta | çok adım (H1 + H2) | — | (√20, 3√10) aralığındaki tam sayılar: kök tahmini + aralıkta sayma | 3√10 ≈ 9 sanmak (√10 ≈ 3); açık uçları dahil saymak; "sonsuz" (gerçek sayı / tam sayı karışıklığı, H2) |
| 7 | H2 | orta | hata bulma | — | −2 < 3 − x ≤ 5 çözümünde aralık yazımı: doğru adımlar, son adımda ayraçların ters yazılması | H2: uç ayracını ters yazmak; iki ucu da kapalı almak; negatifle çarpımda yönü hiç düşünmeden eşitsizliği x için okumak |
| 8 | H2 | orta | transfer | sanayi (Kocaeli) | 1. kontrolden geçip 2. kontrolde reddedilen vida çapları: fark kümesi, iki parçalı birleşim | H2: uçları yanlış ayraçla yazmak (iki tür); fark yerine kesişim (geçenler) |
| 9 | H3 | orta | yorumlama (SVG: iç içe küme şeması) | — | −√9, √2,25, 0,(9) sayılarını ℕ / ℤ∖ℕ / ℚ∖ℤ / ℚ′ bölgelerine yerleştirme | H3: kök görünce irrasyonel demek; devirli ondalığı 1'e eşit olduğu hâlde "tam olmayan rasyonel" sanmak (0,999… = 1 tuzağı) |
| 10 | H3 | orta | hata bulma | — | 0,4(5) = 45/99 yazan çözüm: devirsiz basamağın atlanması; doğrusu 41/90 | H3: devirliyi sonlu gibi 100'e bölmek; payda 90'ı alıp payı düzeltmemek; hatayı görmemek |
| 11 | H4 | orta | çok adım (H1 + H4) | — | x = √5 + 2 için 1/x = √5 − 2 (eşlenik) ve x² − 1/x² = (x − 1/x)(x + 1/x) = 8√5 | H4: (a + b)² = a² + b² (sonuç 0); 2ab'yi tek sayma (4√5); farkı toplamla karıştırma (x² + 1/x² = 18) |
| 12 | H4 | orta | transfer | deprem (afet tatbikatı) | 25 × 25 çadır düzeninde dış halkadaki çadır sayısı: n² − (n − 2)² = 4n − 4 | H4: (n − 2)² = n² − 4 sanmak (sonuç 4); köşeleri iki kez saymak (4n = 100); köşeleri hiç saymamak (92) |
| 13 | H1 | fen | çok adım (H1 + H4) | — | (√3 − √2)²⁰ · (√3 + √2)²¹ = √3 + √2 (aⁿbⁿ = (ab)ⁿ ve eşlenik çarpımı 1) | H1: tabanları çarpıp üsleri toplamak (1²¹ = 1); kalan çarpanı yanlış tabanda bırakmak (√3 − √2); kök toplamaya dağılır / tabanları toplamak ((2√3)²¹) |
| 14 | H1 | fen | hata bulma | — | x < 2 için √(x² − 4x + 4) + x: √((x − 2)²) = |x − 2| = 2 − x, sonuç 2 | H1: √(x²) = x sanmak (hata yok sanmak); H1: kök toplamaya dağılır; H4: farkın karesinde işaret (x + 2)² |
| 15 | H2 | fen | çok adım (H1 + H2) | — | A = [8^(−1/3), (√3)⁴), B = (2⁻¹, 16^(3/4)] → A − B = {1/2} ∪ (8, 9) | H2: farkta tek elemanlı ucu unutmak; farkta ayracı yanlış almak ([8, 9)); H1: negatif üs → negatif sayı (8^(−1/3) = −2) |
| 16 | H3 | fen | çok adım (H3 + H4) | — | √2 + √3'ün irrasyonelliği için geçerli akıl yürütme (kare al → √6 rasyonel olurdu → çelişki) | H3: iki irrasyonelin toplamı hep irrasyonel sanmak; H1: √2 + √3 = √5 (kök toplamaya dağılır); sonlu ekran / örnekle ispat |
| 17 | H3 | fen | yorumlama (HTML tablo) | — | Kapalılık tablosunda (ℤ, tek tam sayılar, ℚ⁺, ℚ′ × dört işlem) yanlış hücreyi bulma: ℚ⁺ çıkarmaya kapalı değil | H3: tek örnekle karar (6 ÷ 3); irrasyonel × irrasyonel hep irrasyonel sanmak; tek × tek'in çift olabileceğini sanmak |
| 18 | H4 | fen | transfer | Kocaeli / park | Kare bahçeden kare havuz: x² − y² = 45 → (x − y)(x + y) = 45, tam sayı çözüm sayısı 3 | Bölen sayısını çözüm sayısı sanmak (6); yalnız tanıdık kareleri denemek (49 − 4 → 1); x − y = 1 durumunu dışlamak (2) |
| 19 | H4 | fen | açık uçlu · çok adım (H2 + H4) | — | "x² = y² ise x = y" iddiası: karşı örnek, (x − y)(x + y) = 0 gerekçesi, [−3, 2) aralığındaki x'ler için x² kümesi = [0, 9] | Ölçüt: a 1 p, b 2 p, c 2 p |
| 20 | H3 | fen | açık uçlu · çok adım (H2 + H3) | — | 0,(9) = 1'in iki yolla gerekçesi; [0, 1)'in en büyük elemanı yok; 0,(9)'un ait olduğu kümeler | Ölçüt: a 2 p, b 2 p, c 1 p |

## Dağılım özeti
- Hafta (ÇS): H1 5 · H2 4 · H3 5 · H4 4 (açık uçlular: H4, H3).
- Kademe (20 üzerinden): temel 4 (%20) · orta 8 (%40) · fen 8 (%40: 6 ÇS + 2 açık).
- Tip (ÇS): transfer 5 · çok adım 5 · yorumlama 4 · hata bulma 4.
- Bağlam: 5 ÇS (telefon, İzmit Körfezi, sanayi, deprem tatbikatı, park).
- Şekil/tablo: 2 SVG (S2, S9), 2 HTML tablo (S4, S17).

## Doğrulama
Tüm doğru cevaplar ve çeldiriciler kit_uret_ad1_mat.py içindeki `dogrula()` ile Python'da ikinci kez hesaplanıyor (Fraction / float / küme örneklemesi); hiçbir çeldiricinin doğru cevaba eşit olmadığı da sınanıyor.

---

# Fizik AD-1 (H1–H4) — düz metin taslak

Kapsam: H1 Fizik bilimi ve kariyer keşfi · H2 Ölçme, birimler, hata · H3 Skaler ve vektörel nicelikler · H4 Vektörlerde işlemler (trigonometri yok; 3-4-5, 45-45-90, 30-60-90 özel durumları).
H5 (kuvvet, net kuvvet, denge, Newton) kullanılmadı: hiçbir soru denge koşuluna ya da F = m·a'ya dayanmıyor.
Biçim: 15 soru = 13 ÇS (3 temel · 6 orta · 4 fen lisesi) + 2 açık uçlu (fen lisesi). Süre 40 dk.
Müfredat notu: kazanım ifadeleri kit_taslak_h03.md başındaki eşlemeye dayanır (FİZ.9.2.2, FİZ.9.2.3; H1–H2 Ünite 1). tymm.meb.gov.tr bu ortamdan erişilemedi; yeniden doğrulanmadı.

| No | Hafta | Kademe | Tip | Bağlam | Ölçtüğü kavram | Çeldiricilerin kaynağı (sık yapılan hata) |
|---|---|---|---|---|---|---|
| 1 | H1 | temel | transfer | ✓ mutfak (mikrodalga fırın, Bilgi) | Bir teknolojiyi birden çok alt dalla açıklamak (EM + termodinamik) | "Bir olayı tek alt dala kilitlemek" (yalnız termodinamik); "ışınım = radyoaktivite" (nükleer + optik); "titreşim = ses" (akustik + mekanik) |
| 2 | H3 | temel | hata bulma | — | Doğrultu ile yön farkı; eşit/zıt vektör tanımı | "Doğrultu ile yönü karıştırmak"; "başlangıç noktası farklıysa vektör farklıdır"; "−a⃗'nın büyüklüğü negatiftir" |
| 3 | H2 | temel | yorumlama (HTML tablo) | ✓ telefon teknik tablosu | SI temel büyüklüğü + SI temel birimi birlikte | "Gramı temel birim saymak"; °C'yi SI temel birimi sanmak; mAh'deki "A" yüzünden pil kapasitesini temel sanmak |
| 4 | H2 | orta | çok adım | ✓ İzmit'te yağış (Bilgi) | Alan + hacim çevirme, m³ → L | 12 mm = 0,12 m (ön ek hatası, 24 L); 1 m³ = 10 dm³ (üs katlanmadı, 0,024 L); 1 L = 1 cm³ (2400 L) |
| 5 | H3 | orta | yorumlama (konum–zaman tablosu) | ✓ sahil yolunda bisikletli kurye | Yol ≠ yer değiştirme; ortalama sürat ≠ ortalama hız; işaret = yön | Yolu yer değiştirme sanmak (0,5 m/s); eksi işaretini yanlış yorumlamak (doğuya); bölüm süratlerinin aritmetik ortalaması (≈ 4,2 m/s) |
| 6 | H4 | orta | hata bulma | — | Δv⃗ = son − ilk; dik hızlarda hız değişimi | "Büyüklükleri çıkarmak" (2 m/s); bileşen işaretini yanlış yorumlamak; "değişimin yönü sıraya bağlı değil" |
| 7 | H1 | orta | hata bulma | — | Model sınama: değişkenleri tek tek ayırmak (kontrol değişkeni) | Galileo sonucunu aşırı genellemek ("kütle hiç etkilemez"); "teori = tahmin / önce teori olmalı"; "deney hipotezi doğrulamalıdır" |
| 8 | H3 | orta | çok adım | — | Sayıyla çarpma + zıt vektör + aynı doğrultuda toplama | −½b⃗'yi yanlış yönde almak (5 doğu); işlem sırasını ters almak (11 batı); ½ katsayısını unutmak (14 doğu) |
| 9 | H2 | orta | transfer | ✓ bisiklet hız sensörü (Bilgi) | Sistematik hata → doğruluk; yönü ve oranı | Sistematik/rastgele karıştırma (ortalama alma çaresi); "hassas = doğru" karışıklığı; hatanın yönünü ters bulmak |
| 10 | H4 | fen | transfer | ✓ Körfez kıyısında drone, rüzgâr (Bilgi) | Bileşke hız istenen doğrultuda olsun diye yön seçmek (6-8-10) | Rüzgârı yok saymak (10 m/s kuzey); hipotenüsü yanlış kenar sanmak (≈ 11,7 m/s); bileşen işaretini ters almak (kuzeydoğu) |
| 11 | H4 | fen | yorumlama (SVG ızgara) | — | Izgaradan bileşen okuma, a⃗ + b⃗ − c⃗ (sonuç 4-3 → 5) | Çıkarma yerine toplama (a⃗+b⃗+c⃗ → 7); bileşen işaretlerini atmak (≈ 9,2); büyüklüklerle işlem yapmak (≈ 3,9) |
| 12 | H2 | fen | hata bulma | — | Anlamlı basamak (çarpma/bölmede en az), g/cm³ → kg/m³ | 1 cm³ = 10⁻² m³ (üs katlanmadı); 0,2490 kg = 24,90 g (ön ek); yoğunluk tanımını ters çevirmek |
| 13 | H1 (+H2) | fen | çok adım | — | Bir deneyin ölçüm sınırı: 10⁻⁵ s vs 0,2 s tepki süresi; model sınama | Ölçmeden yargılamak ("ışık sonsuz hızlıdır"); ölçüm ölçeğini ters yorumlamak (tepeler yakın olsun); sistematik hatayı ortalamayla gidermeye çalışmak |
| 14 | H3 (+H2) | fen | açık uçlu · çok adım | ✓ telefonda yürüyüş uygulaması | Uygulamadaki "ortalama hız" aslında ortalama sürat; km/sa → m/s, anlamlı basamak; skaler gerekçesi | — |
| 15 | H1 (+H2) | fen | açık uçlu · transfer | ✓ mutfak (kaynama süresi) | Deney tasarımı: hipotez, bağımsız/bağımlı/kontrol değişkenleri, alet-birim, hata azaltma, alt dal | — |

Dağılım (ÇS): hafta H1 3 · H2 4 · H3 3 · H4 3. Tip: transfer 3 · çok adım 3 · yorumlama 3 · hata bulma 4. Bağlam etiketi: 6 ÇS.

## Sayısal sonuçlar (Python ile ikinci kez hesaplandı)
- S4: 0,40 m × 0,50 m × 0,012 m = 2,4 × 10⁻³ m³ = 2,4 L. Çeldiriciler 24 L, 0,024 L, 2400 L.
- S5: yol 600 + 900 + 100 = 1600 m; Δx = −200 m; 400 s → 4 m/s ve 0,5 m/s batıya. Bölüm süratleri 6, 6, 0,67 → ortalaması ≈ 4,2.
- S6: Δv⃗ = (6, 0) − (0, 8) = (6, −8) → 10 m/s güneydoğu tarafı; öğrenci ilk − son aldı → (−6, 8) kuzeybatı.
- S8: 2a⃗ − ½b⃗ = +8 − (−3) = +11 → 11 birim doğu.
- S9: ölçülen/gerçek = 2,10/2,00 = 1,05 → %5 fazla.
- S10: havaya göre hız (−6, v), |·| = 10 → v = 8; yere göre (0, 8) → 8 m/s kuzey.
- S11: a⃗ = (3, 2), b⃗ = (−1, 3), c⃗ = (−2, 2); a⃗ + b⃗ − c⃗ = (4, 3) → 5. a⃗ + b⃗ + c⃗ = (0, 7) → 7; işaretsiz (6, 7) → √85 ≈ 9,2; |a|+|b|−|c| ≈ 3,9.
- S12: 249,0 g / 32 cm³ = 7,78 g/cm³ = 7,78 × 10³ kg/m³ → 2 anlamlı: 7,8 × 10³ kg/m³.
- S13: 2 × 1,5 km = 3,0 × 10³ m; t = 3,0 × 10³ / 3 × 10⁸ = 1 × 10⁻⁵ s; 0,2 s / 10⁻⁵ s = 2 × 10⁴.
- S14: 3,6 km / 0,75 sa = 4,8 km/sa = 1,33 m/s → 1,3 m/s; ortalama hız 0.

---

# Kimya 9 · Ara Değerlendirme 1 (H1–H4) — düz metin taslak

Not: tymm.meb.gov.tr bu ortamdan erişilemedi; kapsam yol haritası §3 (Kimya H1–H4) ve kit_taslak_h03.md başındaki müfredat notlarına dayanır (KİM.9.1.3 atom teorileri; KİM.9.1.7 ön izleme iyon oluşumu). Kazanım kodu yazılmadı. Periyodik tabloda grup/periyot bulma H5 konusu olduğundan hiçbir soru buna dayanmaz. Cr/Cu istisnası yalnız fen lisesi kademesinde (S12, A2).

**Biçim:** 15 soru = 13 ÇS + 2 açık uçlu · 40 dk · ÇS kademe: 3 temel · 6 orta · 4 fen lisesi; açık uçlular fen lisesi (toplam: temel 3 = %20 · orta 6 = %40 · fen 6 = %40).
**Hafta dengesi (ÇS):** H1 3 · H2 3 · H3 3 · H4 4. **Tip (ÇS):** transfer 3 · çok adım 3 · yorumlama 4 · hata bulma 3. **Bağlam:** 4 ÇS + 1 açık uçlu.
**Paketlerden ayrışma:** paket QUIZ/MINI/çözümlü/etkileşim oyunlarındaki tanecikler (Fe, Fe²⁺, Fe³⁺, Cu⁺, Cr sorusu, Sc, P, O, N-Hund, Mn²⁺, Zn²⁺, Na, Mg²⁺, S²⁻ sayımı, Cl ortalaması, X²⁺ 10 e/12 n, Ca²⁺ 18 e/20 n, hidrojen geçişleri) kullanılmadı ya da farklı bir soru biçimiyle (hata bulma zinciri, kutu diyagramı karşılaştırma) ve farklı türle sorgulandı.

## Soru listesi

| No | Hf | Kademe | Tip | Bağlam | Ölçtüğü kavram | Çeldiricilerin kaynağı (paketlerin "Sık yapılan 5 hata" listeleri) |
|---|---|---|---|---|---|---|
| 1 | H1 | temel | yorumlama (HTML tablo) | ✓ ev/mutfak-banyo ürünleri | GHS piktogramı ↔ etiket uyarısı eşleşmesi (fare zehri + ünlem → kuru kafa olmalı) | H1-4 ünlem/kuru kafa karışıklığı; H1-2 "doğal = güvenli"; aşındırıcının yalnız metal için sanılması; basınçlı gaz sembolünün bilinmemesi |
| 2 | H3 | temel | çok adım (izotop + iyon) | ✓ mutfak (iyotlu tuz) | ¹²⁷I⁻ ile ¹³¹I: p aynı, n ve e farklı | H3-3 yükü proton/nötrona uygulamak; izotop tanımını ezberleyip iyon yükünü yok saymak; H3-2 izotop/izoton çaprazlama |
| 3 | H2 | temel | hata bulma | — | Deney → sonuç eşleştirmesi: sapmadan geçiş = boşluk; çekirdek = geri sekme | H2-4 boşluğu geri sekmeye bağlamak (doğru cevabın konusu); zıt yük çekimi yanılgısı; e/m'yi metale özgü sanmak |
| 4 | H1 | orta | transfer | ✓ mutfak | Fiziksel/kimyasal değişim (sirke + kireç, karamel, tuzlu suyun kaynatılması, yoğurt, tereyağı erimesi) | H1-1 çözünme/buharlaştırmayı kimyasal sanmak; renk değişimini fiziksel sanmak; hâl değişimini kimyasal sanmak |
| 5 | H1 | orta | hata bulma | — | Seyreltme deney planındaki güvenlik hataları (su aside; buharı doğrudan koklamak) | H1-3 su aside eklemek; koklama kuralını bilmemek; atık kabını hata sanmak |
| 6 | H2 | orta | yorumlama (SVG katot tüpü) | — | Sapma yönünden levha yükü; e/m evrenselliği; manyetik alanda sapma | Aynı yük çeker yanılgısı; ışını metale özgü sanmak; manyetik alanı yalnız mıknatıslara özgü sanmak |
| 7 | H2 | orta | transfer | — | Rutherford akıl yürütmesi yeni bir benzetmeyle (karanlık depoya bilye atma) | H2-2 Thomson-tarzı yayılmış zayıf engel; çekirdeği büyük sanmak; geri sekmeyi hafif taneciklere (elektronlara) bağlamak |
| 8 | H3 | orta | çok adım | — | Y³⁻ ile ⁴⁰Ca²⁺ izoelektronik (18 e) → Z = 15, n = 16, A = 31 | H3-3 yükü ters yönde uygulamak (Z = 21 → A = 43); elektron sayısını proton sanmak (A = 37); A = e + n (34) |
| 9 | H4 | orta | hata bulma | — | ₁₆S çözüm zinciri: dizilim ve Hund doğru; değerlik 6 (4 değil); S²⁻ → 3p⁶ (anyonda elektron eklenir) | H4-5 değerliği son alt kabukla karıştırmak; anyonda elektron çıkarmak; Hund'u yanlış uygulamak |
| 10 | H3 | fen | yorumlama (SVG enerji diyagramı) | — | Varsayımsal atom: 8,0 eV soğurma yalnız n=1→3; geri dönüşte 8,0 · 5,0 · 3,0 eV | H3-4 soğurma/yayımlamayı karıştırmak; seviye enerjisi ile seviye farkını karıştırmak; yalnız tek basamakta dönüş sanmak; uyarılmamış seviyeyi de saymak |
| 11 | H4 | fen | yorumlama (SVG kutu diyagramı) | — | ₂₂Ti ✓, ₂₇Co²⁺ ✓, ₂₄Cr (4s²3d⁴ ✗ istisna), ₂₈Ni (Hund ✗) | Cr istisnasını unutmak; H4-3 Hund'da erken eşleştirme; H4-4 katyonda elektronu 3d'den çıkarmak |
| 12 | H4 | fen | çok adım | ✓ sanayi (boya, TiO₂) | Ti³⁺ [Ar]3d¹ renkli, Ti⁴⁺ [Ar] beyaz; kısmen dolu d → renk (Bilgi bloğu) | H4-4 "son giren ilk çıkar"; H3-3 yükü protona uygulamak + emisyon yanılgısı; yarı dolu/küresel simetri tanımını karıştırmak |
| 13 | H4 | fen | transfer | — | Varsayımsal kural (orbitalde en çok 3 e) → 1s³ 2s³ 2p⁹ = 15 | Eski kuralı kullanmak (10); 1. katmanı unutmak (12); orbital sayısını kapasite sanmak (9) |
| A1 | H3 | fen | yorumlama (SVG spektrum) | ✓ sanayi (baca gazı numunesi) | Çizgi spektrumundan karışımdaki elementleri bulma; Bohr ile gerekçe; Rutherford neden açıklayamaz | — (açık uçlu; ölçüt 4 puan) |
| A2 | H4 | fen | hata bulma | — | "4. katmanında tek elektron olan tek element K'dir" iddiası → K, Cr, Cu | — (açık uçlu; ölçüt 4 puan) |

## Doğrulama (Python, kit_uret_ad1_kim.py içinde assert)
- Elektron dizilimi fonksiyonu (Madelung sırası + Cr/Cu istisnası, katyonda en büyük n'den çıkarma) 1-36 için katman toplamlarını ve soy gaz noktalarını sınar; S2, S9, S11, S12, A2 bu fonksiyonla kontrol edilir.
- S2: ¹²⁷I⁻ (53/74/54), ¹³¹I (53/78/53); her çeldiricinin yanlış olduğu sınanır.
- S8: A = 31; çeldiriciler 43, 37, 34 farklı ve yanlış.
- S10: soğurma enerjisine eşit tek geçiş 1→3; yayımlanabilecek enerjiler {8,0; 5,0; 3,0}.
- S11: yalnız I ve II temel hâl.
- S13: 3 + 3 + 9 = 15.
- A2: Z ≤ 36 içinde 4. katmanda tek elektron → {19, 24, 29}; eşleşmemiş 1, 6, 1.

---

# Biyoloji · Ara Değerlendirme 1 (AD-1, H1–H4) — düz metin taslak

**Kapsam:** H1 Yaşam · bilimin doğası · H2 Canlıların sınıflandırılması · H3 Üç üst âlem ve bakteriler · H4 Arkeler ve protistler
**Biçim:** 15 soru = 13 çoktan seçmeli + 2 açık uçlu · 40 dakika · kademe: 3 temel · 6 orta · 4+2 fen lisesi (%20 · %40 · %40)
**Müfredat notu:** H1–H2 resmî programda Tema 1 "Yaşam", H3–H4 Tema 2 "Organizasyon" (BİY.9.2.5 üç üst âlem). tymm.meb.gov.tr bu ortamdan erişilemedi; eşleme H3 taslağındaki (11.09.2026) nota dayanıyor. Mantar ve bitki âlemi (H5) bilinçli olarak dışarıda bırakıldı; mayaya dayanan mutfak senaryosu yerine yoğurt bakterisi kullanıldı.
**Farklılık:** hiçbir soru H1–H4 "Kendini sına", "Hatırlatma" ya da çözümlü örneklerin kopyası değil. Pakette geçen Taq/Pfu, hipnozoit, öglena tüp deneyi, kontraktil koful (tuzlu ortam), 2ⁿ ile "kaç hücre olur?" kalıpları kullanılmadı ya da yalnız "hata bulma" içinde farklı bir senaryoyla geçti.

## Soru listesi

| No | Hf | Kademe | Tip | Bağlam | Ölçtüğü kavram | Çeldiricilerin kaynağı (paketlerin "Sık yapılan 5 hata" listeleri) |
|---|---|---|---|---|---|---|
| 1 | H2 | temel | hata bulma | — (çam ağaçları) | *Pinus nigra* / *Pinus sylvestris*: aynı cins ≠ aynı tür; kapsayıcılık yönü | H2: aynı cins adı = aynı tür; "aynı takım → aynı familya" (yön ters); tür adını tek kelime / cins-tür yerini karıştırmak; yazım kuralı |
| 2 | H3 | temel | yorumlama (tablo) | — | Çekirdek zarı / peptidoglikan / histon tablosundan üst âlem; arkenin ökaryota yakınlığı | H3: arkeyi bakteri saymak (tüm prokaryotlar bir arada); histon = ökaryot sanmak; peptidoglikan yokluğunu prokaryot ölçütü sanmak |
| 3 | H4 | temel | transfer | telefon (mercekli kamera) | Şekil değiştiren, fagositoz yapan ökaryot hücre → kök ayaklı | H4: "sporlular sporla hareket eder"; çekirdek zarını görmeden arke demek; sil/kamçı karışıklığı |
| 4 | H1 | orta | yorumlama (tablo) | mutfak (yoğurt) | Dört tüplük pH tablosu; tek değişkenli karşılaştırma, kontrol grubunun işlevi | H1: iki değişkenli/yanlış karşılaştırmadan sonuç çıkarmak; verinin desteklemediği genelleme ("ölür"); kontrol grubunu gereksiz saymak |
| 5 | H2 | orta | transfer | — (bahçe) | Köstebek ön bacağı – danaburnu ön bacağı (analog) – insan kolu (homolog) | H2: benzer görünen = akraba; işlev farklı → analog sanmak; işleve göre (yapay) sınıflandırma |
| 6 | H3 | orta | hata bulma | mutfak (bekletilen pilav) | *Bacillus cereus* endosporu + 2ⁿ büyüme; öğrencinin 4 adımlı çözümünde 200·2·5 hatası | H3: 2ⁿ yerine 2·n; n'yi süre sanmak; endospor = üreme; "kaynatma sporları da öldürür" |
| 7 | H4 | orta | çok adım (H3+H4) | sanayi (Kocaeli arıtma/biyogaz) | Metanojen = arke + penisilinin hedefi peptidoglikan → doğrudan etkisiz | H4: arkeyi bakteri saymak; "arkeler yalnız aşırı ortamda"; H3: "antibiyotik direnç yaratır" |
| 8 | H1 | orta | hata bulma | — (LED, tere) | Kontrollü deneyde karışan değişken (ışık + sıcaklık) | H1: hipotez = tahmin; kontrol grubunun işlevini yanlış anlamak; bağımlı/bağımsız değişkeni karıştırmak |
| 9 | H2 | orta | yorumlama (tablo) | — | Sınıflandırma tablosunda eksik satır: aynı cins → aynı familya/takım kesin; tersi değil | H2: aynı cins = aynı tür; aynı familya → aynı cins; farklı familya → farklı takım |
| 10 | H3 | fen | yorumlama (SVG grafik, log ölçek) | — | Antibiyotik sabitken popülasyonun düşüp yeniden artması = seçilim | H3: "antibiyotik direnç yaratır"; endospor = üreme; grafikteki sabit derişim bilgisini göz ardı etmek |
| 11 | H1 | fen | çok adım (H1+H4) | — | "80 °C üstündeki tüm prokaryotlar arkedir" hipotezini yanlışlayan gözlem | H1: destekleyici gözlem sayısı = kanıt; çok desteklenen hipotez yasa olur, yanlışlanamaz; H4: "arkeler yalnız aşırı ortamda" (karşıt önermeyi yanlışlama sanmak), "ısıya dayanıklıysa arkedir" |
| 12 | H4 | fen | çok adım | — | Yalnız gametositi öldüren ilaç neden bulaşmayı keser: döllenme sivrisinekte | H4: konakları karıştırmak; "sıtmayı sivrisinek yapar"; nöbet nedenini yanlış evreye bağlamak |
| 13 | H4 | fen | transfer | — (uyku hastalığı) | *Trypanosoma brucei* + çeçe sineği: kamçılı protist, vektör ≠ etken, penisilin etkisiz | H4: vektörle taşınan = sporlu; vektörü etken sanmak; H3: protisti bakteri sanıp antibiyotik |
| 14 | H2 | fen | açık uçlu · çok adım | sanayi (Körfez çamuru) | Yeni prokaryot: görünüş neden yetmez, hangi bulgular karar verdirir, tür kavramının sınırı | Ölçüt: 10 puan (a 3 · b 4 · c 3) |
| 15 | H1 | fen | açık uçlu · transfer | mutfak (kesme tahtası, sirke) | Kontrollü deney tasarımı + yanlışlanma + endospor | Ölçüt: 10 puan (a 2 · b 4 · c 2 · d 2) |

## Dağılım özeti
- Hafta (ÇS): H1 3 · H2 3 · H3 3 · H4 4 (açık uçlular H2 ve H1).
- Tip (ÇS): transfer 3 (S3, S5, S13) · çok adım 3 (S7, S11, S12) · yorumlama 4 (S2, S4, S9, S10) · hata bulma 3 (S1, S6, S8).
- Bağlam etiketi (ÇS): S3 telefon, S4 mutfak, S6 mutfak, S7 sanayi (Kocaeli) → 4.
- Bilgi blokları: S5 (danaburnu), S6 (*B. cereus*), S7 (penisilin hedefi), S10 (sabit derişim), S12 (gametosit), S13 (uyku hastalığı), S15 (koloni).

## Sayısal kontroller (scriptte assert ile)
- S6: 2,5 sa = 150 dk; n = 150/30 = 5; N = 200·2⁵ = 6 400; öğrencinin hatası 200·2·5 = 2 000; n = 150 çeldiricisi.
- S10: grafikte artış eğimi 0,6 log/sa → 1 saatte ≈ 4 kat (2 bölünme); 4. saatteki dip 10² ile tutarlı.
- S9: tablo mantığı (cins ⊂ familya ⊂ takım) Python ile her seçenek için sınandı; yalnız o[0] kesin doğru.

## Emin olunmayan noktalar
- Resmî program metni bu ortamdan doğrulanamadı.
- S13 Afrika uyku hastalığı paketlerde geçmiyor; gerekli bilgi soru içinde "Bilgi:" bloğuyla verildi.
