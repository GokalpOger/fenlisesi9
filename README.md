# Fen Lisesi 9 — Öğrenme Platformu

Yayın: https://fenlisesi9.netlify.app · Veli/öğretmen paneli: /veli.html

- `index.html`, `veli.html`, `*-hNN.html`: yayınlanan site (Netlify `netlify.toml` yalnız HTML, robots.txt, tekrar_kartlari.js ve ed_motor.js yayınlar; yeni bir .js eklenirse oraya da yaz)
- `kit_*`: paket üretim kiti (şablon, build yardımcısı, yol haritası, kalite listesi, örnek scriptler)
- `element-dedektifi.html` + `ed_motor.js`: kimya oyunu (Z = 1-36 ipucu motoru, 6 seviye, lider tablosu: arka uçta `oyunbasla` / `oyunskor` / `oyuntablo`)
- `tekrar_kartlari.js`: ana sayfa hızlı tekrar kartları (`kit_tekrar_uret.py` üretir)
- `COWORK_GOREV.md`: haftalık üretim görevinin talimatı
- `apps-script-Code.gs`: arka uç (Google Apps Script) — değişince Apps Script'e yapıştır → Deploy → Manage deployments → New version
