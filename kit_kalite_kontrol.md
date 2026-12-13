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
