# Paket kalite kontrol listesi (her paket yayınlanmadan önce)

## İçerik
- [ ] Ünite/konu adı ve sırası `kit_yol_haritasi.md` ile birebir; MEB Maarif Modeli 9. sınıf programına uygun; uydurma kazanım kodu yok
- [ ] 8 sekme eksiksiz: Neden → Hatırlatma → Konu → Günlük yaşam → Etkileşim → Çözümlü → Kendini sına → Özet
- [ ] Hatırlatma: 3 aralıklı tekrar sorusu (geçen hafta / 2 hafta önce / köprü), `<span class="tag">…</span>` etiketiyle, anında geri bildirimli
- [ ] Konu anlatımında en az 1 simülasyon; Etkileşim sekmesinde en az 2; her simülasyonun `hint` metni ve "Bu simülasyon neyi gösteriyor?" kutusu var
- [ ] En az 3 (tercihen 4) günlük yaşam örneği: Durum → Kavramla bağ → Hesap/Analiz → Sonuç; Kocaeli/İzmit, bisiklet, mutfak, telefon, deprem bağlamları; kişi adı YOK ("bir öğrenci", "bir bisikletli")
- [ ] Çözümlü örnekler: 2 temel + 2 orta + 2 fen lisesi; her adımda "neden" (`<div class="why">`)
- [ ] Test: 12 çoktan seçmeli (4 temel · 5 orta · 3 fen lisesi) + 2 açık uçlu; en az 3 `tag:'bağlam'`; konu anlatımında geçmeyen olgu gerekiyorsa soru içinde `<b>Bilgi:</b>` bloğu; çeldiriciler tipik hatalardan; `a:0` doğru cevap (şablon karıştırır)
- [ ] Özet: 4 kart + "Sık yapılan 5 hata" + "Gelecek haftaya köprü"
- [ ] Sayısal hesaplar iki kez doğrulandı; birimler SI; TDK yazımı; "Ali Han" veya okul adı geçmiyor
- [ ] (Yol haritası v2, H9'dan itibaren) Öğrenme çıktısı kodları CRUMB'da (`<Ders> · Tema <n> <ad> · Hafta <n> · KOD, KOD`) ve Neden sekmesindeki "Program çıktıları" kartında görünüyor; çıktının kapsam/sınır notlarına uyuldu; üst sınıf konusu yok
- [ ] Program dışı derinlik yalnız `<div class="box warn"><div class="t">Fen lisesi derinliği (program dışı)</div>…</div>` kutusunda; o kutudan test, mini veya hatırlatma sorusu gelmiyor (betikte assert)
- [ ] O haftaya düşen fen lisesi zorunlu (*) zenginleştirme uygulaması "Fen lisesi uygulaması (*)" kutusunda var
- [ ] Gelecek haftaya köprü `kit_mufredat_9.json` planındaki bir sonraki haftayla aynı; AD takvimi doğru (AD-2 H12 sonrası, H5–H12)

## Teknik
- [ ] `python3 kit_ornek_*.py` benzeri script ile `kit_template.html` üzerinden üretildi; yer tutucu kalmadı
- [ ] JS söz dizimi: `node -e "const h=require('fs').readFileSync('X.html','utf8');const i=h.lastIndexOf('<script>');new Function(h.slice(i+8).split('</script>')[0])"` hatasız
- [ ] Dosya adı `ders-hNN.html` (mat/fiz/kim/biy), PAKET ve KEY aynı kodla; HAFTA doğru
- [ ] **Giriş yapılmış durumda test edildi**: tarayıcıda localStorage'a `ah9-student` yazılıp sayfa açıldığında 8 sekmenin de içeriği görünüyor (noLogin uyarı kutusu kapanış etiketi sectionların DIŞINDA olmalı)
- [ ] Tarayıcıda (390 px) 8 sekme açıldı, simülasyonlar hata vermedi, "Cevapları kaydet" kilitlendi
- [ ] `index.html` içindeki CATALOG'da haftanın 4 satırında `dosya:` dolduruldu; bir sonraki hafta "Yakında" satırlarıyla eklendi
- [ ] Depoya commit edildi; Netlify deploy "ready"; https://fenlisesi9.netlify.app/ açılıyor, yeni hafta kartı görünüyor
- [ ] Notion "Ders Paketleri" satırları: Durum=Done, Dosya, Etkileşimler, Test soru sayısı, Notlar

## Öğrenme akışı (İyileştirme 2, s4.13'ten itibaren)
- [ ] `kit_ek/<paket>.json` yazıldı ve `python3 kit_ek_dogrula.py <paket>` → "tamam". İçinde:
  - `kontrol`: Konu'nun her ana 3.x bölümü için 1 "Dur ve dene" sorusu (3–6 soru); `a:0`; 4 seçenek; `ipucu` doğru cevabı söylemiyor; MINI, test ya da çözümlü örneklerin kopyası değil
  - `tahmin`: 1–2 "Önce tahmin et" sorusu; `sim` bir `.sim` başlığıyla birebir aynı; doğru cevap simülasyon kodunda sınandı
  - `gozlem`: Etkileşim'deki "Gözlem soruları" kutusundaki her soru için örnek cevap (sayı eşit). Kutuda sorular `1) … &nbsp; 2) … &nbsp; 3) …` biçiminde: numara yalnız başta ya da `&nbsp;` sonrasında
  - `hesap`: Günlük yaşam kartlarından 0–2 "Önce sen hesapla"; `cevap` kartın kendi sonucuyla aynı, `tol` makul
  - `duzey`: testteki her soru için `temel` / `orta` / `fen lisesi` / `açık uçlu` (açık uçlu sorular yalnız `açık uçlu`)
- [ ] Doğru seçenek en uzun seçenek olan soru oranı ≤ %30 (Dur ve dene ve test); doğrulayıcı uyarısı kalmadı
- [ ] Kelime bütçesi: paket ≤ 5.000 kelime, Konu sekmesi ≤ 1.800 kelime (SVG ve etkileşimli bileşenler hariç). H01–H10'da uyarı, H11'den itibaren kapı
- [ ] Süre rozeti (`~N dk`) ve paket planı (≈ k × 20 dk oturum) mantıklı; CATALOG'daki `dk` değeriyle çelişmiyor

## Görsel ve simülasyon bileşen kiti (İyileştirme 3, s4.13'ten itibaren)
- [ ] `node kit_qa_tasarim.js <paket>` → "Kapı geçti" (açık ve koyu tema, 390 px): JS hatası yok, yatay taşma yok, SVG yazısı etkin ≥ 11 px ya da "⤢ Büyüt" düğmesi çıkıyor
- [ ] SVG'de yazı `font-size` ≥ 11 (viewBox birimi); yeni şekillerde viewBox genişliği 390 px'te okunacak biçimde seçildi (ör. 360–480)
- [ ] Renkler yalnız CSS değişkenlerinden: `--def`/`--def2` (tanım), `--warn`/`--warn2` (uyarı), `--ok`, `--bad`, `--gold`, `--navy2`. Kodda sabit renk (`#1f8a4c` gibi) yok; beyaz yazı zeminlerinde AA kontrast ≥ 4,5
- [ ] Satır içi `style="…"` yerine sınıf; `kit_qa_tasarim.js` uyarısı (> 40 öğe) yok
- [ ] Animasyonlar zaman damgalı (`requestAnimationFrame(ts)` ve sınırlı dt): hız şeridi (0,5× · 1× · 2×) yalnız bunlarda çalışır; `setInterval` ile animasyon yok
- [ ] Her simülasyonda "↺ Sıfırla" var: ya paketin kendi düğmesi ya da şablonun genel düğmesi. Genel düğme yalnız durumu tamamen kaydırıcı/seçimlerde tutan simülasyonlara eklenir; seçmeli düğme grupları ortak bir `data-*` özelliği taşır ve seçili olan `.alt` değildir. Kendi sıfırlaması olmayan, durumu düğmelerde tutan simülasyona paket kendi "↺ Sıfırla" düğmesini koyar
- [ ] Sürükleme için `k5drag(svg,el,cb)`, seçmeli düğme grubu için `k5seg(box,etiketler,seçili,cb)` kullanıldı (klavye ve `aria-pressed` hazır)
- [ ] İki deneme kuralı: anında geri bildirimli sorularda (mini, Dur ve dene) ilk yanlışta ipucu + ikinci hak; bunun için `ipucu` alanı dolu
- [ ] Dar ekranda ≥ 3 sütunlu tablolar karta dönüşüyor (başlık satırı `th`, `rowspan`/`colspan` yok); dönüşmesi istenmeyen tablo `.sim` içinde
- [ ] Bütün paketler tek komutla yeniden üretilebiliyor: `python3 kit_uret_hepsi.py` (H01/H02 için `kit_h0102/*.json` + `kit_uret_h0102.py`)

## Konu görselleri ve animasyon (s4.14'ten itibaren; kurallar `kit_gorsel.md`)
- [ ] Konu'daki her 3.x bölümünde en az bir görsel (simülasyon, SVG, tablo ya da `gorsel` animasyonu) var
- [ ] Görselsiz kesintisiz metin akışı ≤ 180 kelime (hedef 150); `kit_qa_tasarim.js` Konu uyarısı yok
- [ ] Paket başına 2–7 `gorsel` sahnesi (görselsiz bölüm ve uzun akış sayısına göre); her biri bir süreci, değişimi ya da karşılaştırmayı gösteriyor (metni kutulara bölen slayt değil)
- [ ] Adım yazıları ≤ 45 kelime, her adım tek fikir; şekil üstü yazılar ≤ 34 karakter, `fs` ≥ 12; renkler yalnız tema belirteçleri
- [ ] `katla` yalnız animasyonun bütünüyle kapsadığı paragraflarda ("📄 Metin olarak oku" altında); tanım kutuları ve çözümlü örnekler katlanmaz
- [ ] Her sahnenin her adımı açık ve koyu temada 390 px'te kontrol edildi

## Kavram haritası, hızlı tekrar, çözümlü örnek adımları (s4.16'dan itibaren; kurallar `kit_gorsel.md`)
- [ ] `kit_ek/<paket>.json` içinde `harita`: 5-9 kutu, her 3.x bölümü `git` ile bağlı, 4-7 adım, son adım "Bir kutuya dokun, o bölüme git." ile bitiyor; ilişki gösteriyor (bölüm listesi kopyası değil)
- [ ] `tekrar`: 8-12 kart, her 3.x bölümünden en az biri, 2-3'ü "Sık yapılan hatalar"dan; ön ≤ 25, arka ≤ 35 kelime; sayılar doğrulandı
- [ ] Çözümlü örnekler adım adım açılıyor (k7) ve `k7test` → "tamam"
- [ ] Haritanın son adımı açık ve koyu temada 390 px'te kontrol edildi; `python3 kit_tekrar_uret.py` çalıştırıldı (`tekrar_kartlari.js` güncel)

## Öğrenci geri bildirimi dersleri (s4.17'den itibaren)
- [ ] **Tekrar yok:** Test sorusu aynı paketin tekrar kartı, "Dur ve dene", "Önce tahmin et", "Önce sen hesapla" ya da çözümlü örneğiyle aynı sayıları ve aynı soru kalıbını taşımıyor; aynı beceri gerekiyorsa ters yönden (veriden bilinmeyene, sonuçtan veriye) ya da yeni bir bağlamda soruluyor. Önceki haftaların test sorularıyla da karşılaştırıldı.
- [ ] **Ek bilgi yok:** Soru yalnız konu anlatımındaki ana içerikle çözülebiliyor; "Fen lisesi derinliği" kutusu, simülasyon notu ya da başka haftanın bilgisi gerekiyorsa gereken bilgi soru kökünde `<b>Bilgi:</b>` ile veriliyor.
- [ ] **Uğraştırmayan etkileşim:** Etkinlik doğru çözümü 60'tan az dokunuşla tamamlatıyor; tekrarlı işler için toplu doldurma/kısayol var (ör. alt kabuk etiketine dokununca hepsini doldur, sütun boyama, sayısal tuş takımı).

---

# Ara değerlendirme (AD) kalite listesi

## İçerik
- [ ] `kit_yol_haritasi.md` §6'ya uygun: Matematik 20 soru / 60 dk, diğerleri 15 soru / 40 dk; 2'si açık uçlu (fen lisesi kademesi, `ans` alanında öğretmen ölçütü)
- [ ] Zorluk toplamda temel %20 · orta %40 · fen lisesi %40; sorular kolaydan zora, açık uçlular sonda
- [ ] Kapsamdaki haftalardan yaklaşık eşit ÇS; her soruda `h` (hafta), `lvl`, `tip` alanları dolu
- [ ] Her tipten en az 3 ÇS: transfer · çok adım · yorumlama (tablo/grafik/düzenek) · hata bulma
- [ ] En az 3 `tag:'bağlam'`; gerekirse `<b>Bilgi:</b>`; kişi/okul adı yok
- [ ] Sorular haftalık paketlerin test, hatırlatma ve çözümlü örneklerinden farklı; çeldiriciler "Sık yapılan 5 hata" listelerinden; ikinci doğru seçenek yok (Python ile doğrulandı)

## Teknik
- [ ] `kit_ad_template.html` + `build_ad()` ile üretildi; KEY `ah9-<ders>-ad1`, PAKET `<ders>-ad1`, KAPSAM anahtarları haftalık paket KEY'leriyle aynı
- [ ] JS söz dizimi hatasız; 390 px'te giriş → başlat → tüm doğrular işaretlenip kaydedildiğinde harita "kaçırmadın" diyor ve outbox `quiz.score` = ÇS sayısı
- [ ] Yeniden yüklemede süre ve cevaplar korunuyor; süre bitince otomatik kayıt; kayıttan sonra puan ve doğru cevap gösterilmiyor
- [ ] `index.html` CATALOG'da ilgili haftanın `ad` alanı dolu
