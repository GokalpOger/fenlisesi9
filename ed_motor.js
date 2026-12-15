/* Element Dedektifi · ipucu motoru (Z = 1–36). Tarayıcıda window.ED, Node'da module.exports. */
(function (root) {
"use strict";
/* [Z, sembol, ad, ilgi eki (… -in), en yaygın izotopun kütle numarası] */
const VERI = [
 [1,'H','Hidrojen','Hidrojenin',1],[2,'He','Helyum','Helyumun',4],[3,'Li','Lityum','Lityumun',7],[4,'Be','Berilyum','Berilyumun',9],
 [5,'B','Bor','Borun',11],[6,'C','Karbon','Karbonun',12],[7,'N','Azot','Azotun',14],[8,'O','Oksijen','Oksijenin',16],
 [9,'F','Flor','Florun',19],[10,'Ne','Neon','Neonun',20],[11,'Na','Sodyum','Sodyumun',23],[12,'Mg','Magnezyum','Magnezyumun',24],
 [13,'Al','Alüminyum','Alüminyumun',27],[14,'Si','Silisyum','Silisyumun',28],[15,'P','Fosfor','Fosforun',31],[16,'S','Kükürt','Kükürdün',32],
 [17,'Cl','Klor','Klorun',35],[18,'Ar','Argon','Argonun',40],[19,'K','Potasyum','Potasyumun',39],[20,'Ca','Kalsiyum','Kalsiyumun',40],
 [21,'Sc','Skandiyum','Skandiyumun',45],[22,'Ti','Titanyum','Titanyumun',48],[23,'V','Vanadyum','Vanadyumun',51],[24,'Cr','Krom','Kromun',52],
 [25,'Mn','Mangan','Manganın',55],[26,'Fe','Demir','Demirin',56],[27,'Co','Kobalt','Kobaltın',59],[28,'Ni','Nikel','Nikelin',58],
 [29,'Cu','Bakır','Bakırın',63],[30,'Zn','Çinko','Çinkonun',64],[31,'Ga','Galyum','Galyumun',69],[32,'Ge','Germanyum','Germanyumun',74],
 [33,'As','Arsenik','Arseniğin',75],[34,'Se','Selenyum','Selenyumun',80],[35,'Br','Brom','Bromun',79],[36,'Kr','Kripton','Kriptonun',84]];
const SUP = { 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' }, SUB = { 0: '₀', 1: '₁', 2: '₂', 3: '₃', 4: '₄', 5: '₅', 6: '₆', 7: '₇', 8: '₈', 9: '₉' };
const sup = n => String(n).split('').map(c => SUP[c]).join(''), sub = n => String(n).split('').map(c => SUB[c]).join('');
const SIRA = ['1s', '2s', '2p', '3s', '3p', '4s', '3d', '4p'], KAP = { s: 2, p: 6, d: 10 };
const SOY = { 2: 'He', 10: 'Ne', 18: 'Ar', 36: 'Kr' }, SOYAD = { He: 'helyum', Ne: 'neon', Ar: 'argon', Kr: 'kripton' };
const YARIMETAL = [5, 14, 32, 33], AMETAL = [1, 6, 7, 8, 9, 15, 16, 17, 34, 35];
const BOSLUK = [21, 31, 32]; /* Mendeleyev'in yerini boş bırakıp öngördüğü: Sc, Ga, Ge */
const IYON = { 3: 1, 11: 1, 19: 1, 12: 2, 20: 2, 13: 3, 7: -3, 15: -3, 8: -2, 16: -2, 34: -2, 9: -1, 17: -1, 35: -1 };
function sutun(Z) {
  if (Z === 1) return 1; if (Z === 2) return 18;
  const p = Z <= 10 ? 2 : Z <= 18 ? 3 : 4, ilk = p === 2 ? 3 : p === 3 ? 11 : 19, i = Z - ilk;
  if (p === 4) return i + 1; return i < 2 ? i + 1 : i + 11;
}
function grupAd(c) { return c <= 2 ? c + 'A' : c >= 13 ? (c - 10) + 'A' : c <= 7 ? c + 'B' : c <= 10 ? '8B' : (c - 10) + 'B'; }
function dizilim(Z) {
  const o = []; let k = Z;
  for (const a of SIRA) { if (!k) break; const n = Math.min(k, KAP[a[1]]); o.push([a, n]); k -= n; }
  if (Z === 24) { o.find(x => x[0] === '4s')[1] = 1; o.find(x => x[0] === '3d')[1] = 5; }
  if (Z === 29) { o.find(x => x[0] === '4s')[1] = 1; o.find(x => x[0] === '3d')[1] = 10; }
  return o;
}
function yaz(o, Z) {
  const t = o.map(([a, n]) => a + sup(n));
  if (Z >= 19) return '[Ar] ' + t.slice(5).join(' ');
  return t.join(' ');
}
function tekil(a, n) { const t = a[1]; return t === 's' ? (n === 1 ? 1 : 0) : t === 'p' ? (n <= 3 ? n : 6 - n) : (n <= 5 ? n : 10 - n); }
const E = VERI.map(([Z, s, ad, gen, A]) => {
  const c = sutun(Z), p = Z <= 2 ? 1 : Z <= 10 ? 2 : Z <= 18 ? 3 : 4, o = dizilim(Z), son = o[o.length - 1];
  const kat = {}; o.forEach(([a, n]) => kat[a[0]] = (kat[a[0]] || 0) + n);
  const tip = c <= 2 || Z === 2 ? 's' : c >= 13 ? 'p' : 'd';
  const anaGrup = tip !== 'd', gA = anaGrup ? (c <= 2 ? c : c - 10) : null;
  const sinif = SOY[Z] ? 'soy gaz' : YARIMETAL.includes(Z) ? 'yarımetal' : AMETAL.includes(Z) ? 'ametal' : 'metal';
  const q = IYON[Z], ie = q == null ? null : Z - q;
  return { Z, s, ad, gen, A, N: A - Z, p, c, grup: grupAd(c), blok: tip, anaGrup, gA, sinif, o,
    dz: yaz(o, Z), kat: Object.keys(kat).sort().map(k => kat[k]).join('-'),
    sonAlt: son[0], sonK: son[1], tekil: o.reduce((a, [x, n]) => a + tekil(x, n), 0),
    sT: o.filter(x => x[0][1] === 's').reduce((a, x) => a + x[1], 0), pT: o.filter(x => x[0][1] === 'p').reduce((a, x) => a + x[1], 0), dT: o.filter(x => x[0][1] === 'd').reduce((a, x) => a + x[1], 0),
    deg: Z === 2 ? 2 : anaGrup ? gA : null, q, iyonE: ie, izo: ie == null ? null : SOY[ie] };
});
const BY = {}; E.forEach(e => BY[e.Z] = e);
const at = (p, c) => E.find(e => e.p === p && e.c === c);
const yuk = q => (q > 0 ? '+' : '−') + Math.abs(q), iyonYaz = e => e.s + (Math.abs(e.q) > 1 ? sup(Math.abs(e.q)) : '') + (e.q > 0 ? '⁺' : '⁻');
const pick = a => a[Math.floor(Math.random() * a.length)];
/* Özellikler: v(e) değer (yoksa null), t(v) ipucu metni, f(e) yanlış tahminde o elementle ilgili kısa gerçek */
const OZ = {
  /* 1 · Atomun içi (3. hafta) */
  parite: { v: e => e.Z % 2 ? 'tek' : 'çift', t: v => pick(['Atom numarası ' + v + ' sayı.', 'Nötr atomundaki elektron sayısı ' + v + '.']), f: e => e.ad + ' için Z = ' + e.Z + ' (nötr atomda ' + e.Z + ' elektron).' },
  /* 2 · Elektron dizilimi (4. hafta) */
  katman: { v: e => e.p, t: v => 'Elektronları ' + v + ' enerji düzeyine (katmana) dağılmış.', f: e => e.ad + ' elektronlarını ' + e.p + ' katmana yerleştirir.' },
  sonAlt: { v: e => e.sonAlt, t: v => 'Elektron dizilimi ' + v + ' orbitaliyle biter.', f: e => e.ad + ': ' + e.dz + '.' },
  sonK: { v: e => e.sonAlt + sup(e.sonK), t: v => 'Elektron dizilimi ' + v + ' ile biter.', f: e => e.ad + ': ' + e.dz + '.' },
  tekil: { v: e => e.blok === 'd' ? null : e.tekil, t: v => v ? 'Temel hâlde ' + v + ' yarı dolu orbitali var.' : 'Temel hâlde hiç yarı dolu orbitali yok.', f: e => e.ad + ' (' + e.dz + ') ' + (e.tekil ? e.tekil + ' yarı dolu orbital taşır.' : 'hiç yarı dolu orbital taşımaz.') },
  sonTip: { v: e => e.sonAlt[1], t: v => 'Elektron dizilimi bir ' + v + ' orbitaliyle biter.', f: e => e.ad + ': ' + e.dz + '.' },
  ikinci: { v: e => e.Z <= 2 ? null : Math.min(e.Z - 2, 8), t: v => v === 8 ? 'İkinci katmanı tam dolu (8 elektron).' : 'İkinci katmanında ' + v + ' elektron var.', f: e => e.Z <= 2 ? e.ad + ' elektronlarını yalnız 1. katmana yerleştirir.' : e.ad + ' ikinci katmanında ' + Math.min(e.Z - 2, 8) + ' elektron taşır.' },
  deg: { v: e => e.deg, t: v => pick(['Değerlik elektron sayısı ' + v + '.', 'En dış katmanında ' + v + ' elektron var.']), f: e => e.deg == null ? e.ad + ' bir geçiş metali; değerlik elektronu bu derste sayılmıyor.' : e.ad + ' ' + e.deg + ' değerlik elektronu taşır.' },
  /* 3 · Tablodaki yer (5–6. hafta) */
  periyot: { v: e => e.p, t: v => v + '. periyotta.', f: e => e.ad + ' ' + e.p + '. periyotta.' },
  blok: { v: e => e.blok, t: v => v + ' bloğunda.', f: e => e.ad + ' ' + e.blok + ' bloğunda.' },
  sinif: { v: e => e.sinif, t: v => 'Bir ' + v + '.', f: e => e.ad + ' bir ' + e.sinif + '.' },
  grupTur: { v: e => e.anaGrup ? 'A' : 'B', t: v => v === 'A' ? 'Bir A grubu (ana grup) elementi.' : 'Bir B grubu (geçiş) elementi.', f: e => e.ad + ' ' + e.grup + ' grubunda.' },
  aile: { v: e => e.c === 1 && e.Z > 1 ? 'alkali metal' : e.c === 2 ? 'toprak alkali metal' : e.c === 17 ? 'halojen' : e.blok === 'd' ? 'geçiş metali' : null, t: v => 'Bir ' + v + '.', f: e => { const a = OZ.aile.v(e); return e.ad + (a ? ' bir ' + a + '.' : ' bu ailelerden birinde değil (' + e.grup + ').'); } },
  grup: { v: e => e.grup, t: v => v + ' grubunda.', f: e => e.ad + ' ' + e.grup + ' grubunda.' },
  bosluk: { v: e => BOSLUK.includes(e.Z) ? 'evet' : null, t: () => 'Mendeleyev, bu element bulunmadan önce tablosunda yerini boş bırakmış ve özelliklerini öngörmüştü.', f: e => 'Mendeleyev\'in öngördüğü üç element Sc, Ga ve Ge; ' + e.ad + ' bunlardan değil.' },
  /* 4 · Periyodik özellikler (7–8. hafta) */
  rMax: { v: e => e.c === 1 && e.p >= 2 ? 'evet' : null, t: () => pick(['2.–4. periyotlardan birinde, periyodunun atom yarıçapı en büyük elementi.', '2.–4. periyotlardan birinde, periyodunun metalik özelliği en güçlü elementi.']), f: e => e.ad + ' periyodunun en büyük atomu değil; o yer 1A grubunun.' },
  ieMin: { v: e => e.c === 1 ? 'evet' : null, t: () => 'Periyodunda birinci iyonlaşma enerjisi en küçük olan element.', f: e => e.ad + ' periyodunun en küçük İE\'li elementi değil; o yer 1A grubunun.' },
  ieMax: { v: e => e.c === 18 ? 'evet' : null, t: () => 'Periyodunda birinci iyonlaşma enerjisi en büyük olan element.', f: e => e.ad + ' periyodunun en büyük İE\'li elementi değil; o yer soy gazın.' },
  enMax: { v: e => e.c === 17 ? 'evet' : null, t: () => pick(['Soy gazlar hariç, periyodunun en elektronegatif elementi (2.–4. periyot).', 'Soy gazlar hariç, periyodunun atom yarıçapı en küçük elementi (2.–4. periyot).']), f: e => e.ad + ' bu özellikte periyodunun en ucunda değil; o yer 7A grubunun.' },
  istisna: { v: e => (e.c === 2 || e.c === 15) && e.p >= 2 ? 'evet' : null, t: () => 'Eğilimin istisnası: birinci iyonlaşma enerjisi, aynı periyotta bir sonraki A grubundaki elementinkinden büyük.', f: e => e.ad + ' bu istisnaya girmez; istisna 2A (s² dolu) ve 5A (p³ yarı dolu) gruplarında görülür.' },
  sicrama: { v: e => e.anaGrup && e.Z > 2 && e.c !== 18 ? e.gA : null, t: v => 'Ardışık iyonlaşma enerjilerinde ilk büyük sıçrama İE' + sub(v) + ' ile İE' + sub(v + 1) + ' arasında.', f: e => e.anaGrup && e.Z > 2 && e.c !== 18 ? e.ad + ' ' + e.gA + ' değerlik elektronu taşır; sıçrama İE' + sub(e.gA) + ' → İE' + sub(e.gA + 1) + ' arasında olur.' : e.ad + ' için bu sıçrama ipucu uymaz.' },
  tepe: { v: e => e.anaGrup && !E.some(x => x.c === e.c && x.p < e.p) ? 'evet' : null, t: () => 'Grubunda (A grubu) birinci iyonlaşma enerjisi en büyük olan element.', f: e => e.ad + ' grubunun en üstünde değil; grupta yukarı çıktıkça İE artar.' },
  dip: { v: e => e.anaGrup && e.p === 4 ? 'evet' : null, t: () => 'İlk 36 element içinde, grubunda (A grubu) atom yarıçapı en büyük olan element.', f: e => e.ad + ' grubunun en altında değil; grupta aşağı indikçe yarıçap artar.' },
  fmax: { v: e => e.Z === 9 ? 'evet' : null, t: () => 'Bütün tablonun en elektronegatif elementi.', f: e => e.ad + ' en elektronegatif element değil; o flor.' },
  eiMax: { v: e => e.Z === 17 ? 'evet' : null, t: () => 'Elektron ilgisi bütün elementler içinde en büyük olan element (dikkat: flor değil).', f: e => e.ad + ' en büyük elektron ilgisine sahip değil; o klor.' },
  /* 5 · İyonlar (9. hafta) */
  yuk: { v: e => e.q == null ? null : yuk(e.q), t: v => 'Kararlı iyonunun yükü ' + v + '.', f: e => e.q == null ? e.ad + ' bu derste kararlı bir tek atomlu iyonla anılmıyor.' : e.ad + ' ' + iyonYaz(e) + ' iyonu oluşturur.' },
  tur: { v: e => e.q == null ? null : e.q > 0 ? 'katyon' : 'anyon', t: v => v === 'katyon' ? pick(['Elektron vererek iyonlaşır.', 'Kararlı iyonunun yarıçapı atomununkinden küçük.']) : pick(['Elektron alarak iyonlaşır.', 'Kararlı iyonunun yarıçapı atomununkinden büyük.']), f: e => e.q == null ? e.ad + ' bu derste iyonuyla anılmıyor.' : e.ad + ' ' + (e.q > 0 ? 'elektron verip katyon' : 'elektron alıp anyon') + ' olur (' + iyonYaz(e) + ').' },
  izo: { v: e => e.izo, t: v => pick(['Kararlı iyonu ' + SOYAD[v] + ' ile izoelektronik.', 'Kararlı iyonu, ' + SOYAD[v] + ' atomuyla aynı sayıda elektron taşır.']), f: e => e.izo ? e.ad + ' iyonu (' + iyonYaz(e) + ') ' + e.iyonE + ' elektronlu; ' + SOYAD[e.izo] + ' ile izoelektronik.' : e.ad + ' bu derste iyonuyla anılmıyor.' }
};
/* Değişken ipuçları: hedefe göre her vakada başka eşik ve pencere üretir (aynı ipucu tekrar tekrar gelmesin).
   Hepsi yalnız atom numarasından çıkarılır; ezber veri (izotop kütleleri gibi) istemez. */
const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const DIN = {
  esik: e => {
    const ust = Math.random() < 0.5, T = ust ? rnd(Math.max(1, e.Z - 8), e.Z - 1) : rnd(e.Z + 1, Math.min(36, e.Z + 8));
    if (T < 1 || T > 36 || T === e.Z) return null;
    const ad = pick([['Nötr atomunda ', ' elektron var.', 'elektron'], ['Çekirdeğinde ', ' proton var.', 'proton'], ['Atom numarası ', '.', 'Z']]);
    const t = ad[2] === 'Z' ? 'Atom numarası ' + T + (ust ? '\'ten büyük.' : '\'ten küçük.') : ad[0] + T + (ust ? '\'ten fazla' : '\'ten az') + ad[1];
    return { k: 'esik', t: t.replace(/(\d+)'ten/, (m, n) => n + ek(n)), set: E.filter(x => ust ? x.Z > T : x.Z < T).map(x => x.Z), f: x => x.ad + ' için Z = ' + x.Z + ': ' + x.Z + ' proton, nötr atomda ' + x.Z + ' elektron.' };
  },
  pencere: e => {
    const w = rnd(4, 7), a = Math.max(1, Math.min(36 - w, e.Z - rnd(0, w))), b = a + w;
    return { k: 'pencere', t: pick(['Proton sayısı ' + a + ' ile ' + b + ' arasında.', 'Nötr atomundaki elektron sayısı ' + a + ' ile ' + b + ' arasında.']), set: E.filter(x => x.Z >= a && x.Z <= b).map(x => x.Z), f: x => x.ad + ' için Z = ' + x.Z + '.' };
  }
};
/* Türkçe ayrılma eki: 8'den, 10'dan, 12'den … */
function ek(n) { const son = String(n).slice(-1), on = String(n).slice(-2); const sert = { 0: on === '00' ? 'den' : (String(n).length > 1 && on[1] === '0' ? ({ 1: 'dan', 2: 'den', 3: 'dan', 4: 'tan', 5: 'ten', 6: 'tan', 7: 'ten', 8: 'den', 9: 'dan' })[on[0]] : 'dan') };
  return '\'' + (sert[son] || ({ 1: 'den', 2: 'den', 3: 'ten', 4: 'ten', 5: 'ten', 6: 'dan', 7: 'den', 8: 'den', 9: 'dan' })[son]); }
/* Kesin (tek elemente indiren) son ipuçları. Gereken sayılar ipucunun içinde verilir. */
function kesin(sev, e) {
  if (sev === 1) {
    const ikiKat = e.Z % 2 === 0 && e.Z >= 4 ? BY[e.Z / 2] : null;
    const s = [
      () => ({ k: 'k1', t: 'Kütle numarası ' + e.A + ' olan izotopunun çekirdeğinde ' + e.N + ' nötron var.', f: x => x.ad + ' için Z = ' + x.Z + '; ' + e.A + ' − ' + e.N + ' = ' + (e.A - e.N) + ' proton gerekirdi.' }),
      () => ({ k: 'k1', t: 'Kütle numarası ' + e.A + ' olan izotopunda nötron sayısı proton sayısından ' + (e.N - e.Z) + ' fazla.', f: x => x.ad + ' için Z = ' + x.Z + '; p + (p + ' + (e.N - e.Z) + ') = ' + e.A + ' ise p = ' + e.Z + '.' }),
      () => ({ k: 'k1', t: 'Kütle numarası ' + e.A + ' olan izotopunun nötr atomunda proton, nötron ve elektronların toplamı ' + (2 * e.Z + e.N) + '.', f: x => x.ad + ' için Z = ' + x.Z + '; toplam − kütle numarası = elektron sayısı = ' + e.Z + '.' }),
      () => ({ k: 'k1', t: 'Nötron sayısı ' + e.N + ', kütle numarası ' + e.A + ' olan bir izotopu var.', f: x => x.ad + ' için Z = ' + x.Z + '; ' + e.A + ' − ' + e.N + ' = ' + e.Z + '.' })
    ];
    if (e.N === e.Z || e.N - e.Z < 0) s.splice(1, 1);
    if (e.Z > 3) { const q = rnd(1, 2); s.push(() => ({ k: 'k1', t: 'Nötr atomundan ' + q + ' elektron koparılınca oluşan iyonda ' + (e.Z - q) + ' elektron kalır.', f: x => x.ad + ' nötr atomunda ' + x.Z + ' elektron var; ' + q + ' elektron verince ' + (x.Z - q) + ' kalır.' })); }
    if (ikiKat) s.push(() => ({ k: 'k1', t: 'Proton sayısı, ' + ikiKat.ad.toLocaleLowerCase('tr-TR') + ' atomununkinin iki katı.', f: x => x.ad + ' için Z = ' + x.Z + '; ' + ikiKat.ad.toLocaleLowerCase('tr-TR') + ' Z = ' + ikiKat.Z + ', iki katı ' + e.Z + '.' }));
    return pick(s)();
  }
  if (sev === 3 || sev === 4) {
    const yon = [['altında', -1, 0], ['üstünde', 1, 0], ['sağında', 0, -1], ['solunda', 0, 1]].map(([s, dp, dc]) => [s, at(e.p + dp, e.c + dc)]).filter(x => x[1]);
    const [s, k] = pick(yon);
    return { k: 'k3', t: 'Tabloda ' + k.gen + ' hemen ' + s + '.', f: x => x.ad + ' o konumda değil (' + x.p + '. periyot, ' + x.grup + ').' };
  }
  if (sev === 5 && e.q != null) return { k: 'k5', t: yuk(e.q) + ' yüklü kararlı iyonunda ' + e.iyonE + ' elektron var.', f: x => x.q == null ? x.ad + ' bu derste iyonuyla anılmıyor.' : x.ad + ' iyonu ' + iyonYaz(x) + ': ' + x.iyonE + ' elektron.' };
  if (sev === 2 && e.Z <= 20 && Math.random() < 0.5) return { k: 'k2', t: 'Elektronlarının katmanlara dağılımı: ' + e.kat + '.', f: x => x.ad + ': ' + x.kat + '.' };
  return { k: 'k2', t: 'Elektron dizilimi: ' + e.dz + '.', f: x => x.ad + ': ' + x.dz + '.' };
}
const SEVIYE = [
  null,
  { ad: 'Atomun içi', hafta: '3. hafta', ozet: 'proton, nötron, elektron, kütle numarası (Z ≤ 20)', havuz: E.filter(e => e.Z <= 20), oz: ['parite'], din: ['esik', 'pencere'] },
  { ad: 'Elektron dizilimi', hafta: '4. hafta', ozet: 'katmanlar, son orbital, yarı dolu orbital (Z ≤ 20)', havuz: E.filter(e => e.Z <= 20), oz: ['katman', 'sonAlt', 'sonTip', 'sonK', 'tekil', 'ikinci', 'deg'], din: [] },
  { ad: 'Tablodaki yer', hafta: '5–6. hafta', ozet: 'periyot, grup, blok, sınıf, aileler', havuz: E, oz: ['periyot', 'blok', 'sinif', 'grupTur', 'aile', 'grup', 'bosluk'], din: ['pencere'] },
  { ad: 'Periyodik özellikler', hafta: '7–8. hafta', ozet: 'yarıçap, iyonlaşma enerjisi, elektronegatiflik', havuz: E.filter(e => e.anaGrup), oz: ['periyot', 'sinif', 'rMax', 'ieMin', 'ieMax', 'enMax', 'istisna', 'sicrama', 'tepe', 'dip', 'fmax', 'eiMax', 'deg'], din: [] },
  { ad: 'İyonlar', hafta: '9. hafta', ozet: 'iyon yükü, izoelektronik tanecikler', havuz: E.filter(e => e.q != null), oz: ['yuk', 'tur', 'izo', 'deg', 'periyot', 'sinif'], din: [] },
  { ad: 'Usta dedektif', hafta: '3–9. hafta', ozet: 'hepsi karışık', havuz: E, oz: null, din: ['esik', 'pencere'] }
];
SEVIYE[6].oz = Array.from(new Set([].concat(SEVIYE[1].oz, SEVIYE[2].oz, SEVIYE[3].oz, SEVIYE[4].oz, SEVIYE[5].oz)));
const HEDEF = [10, 4, 2, 1, 1], GEC = ['sonK', 'grup', 'fmax', 'eiMax']; /* ilk iki ipucu olamaz */
/* Bir oyun boyunca ipucu türlerini sayar: aynı türler üst üste gelmesin diye */
function hafiza() { return { say: {}, ilk: [] }; }
/* Bir vaka: hedef element ve 5 ipucu. Her ipucu {k, t, set:[Z…], f}. h: hafiza() (isteğe bağlı) */
function vaka(sev, e, h) {
  h = h || hafiza();
  const L = SEVIYE[sev];
  const st = L.oz.map(k => { const v = OZ[k].v(e); if (v == null) return null; return { k, t: OZ[k].t(v), set: E.filter(x => OZ[k].v(x) === v).map(x => x.Z), f: OZ[k].f }; }).filter(Boolean);
  const dn = []; (L.din || []).forEach(d => { for (let r = 0; r < 3; r++) { const c = DIN[d](e); if (c) dn.push(c); } });
  const aday = st.concat(dn), ceza = a => 0.55 * (h.say[a.k] || 0);
  let I = E.map(x => x.Z); const seq = [];
  for (let i = 0; i < 5 && I.length > 1; i++) {
    const kalan = aday.filter(a => !seq.some(q => q.k === a.k)).map(a => ({ a, n: I.filter(z => a.set.includes(z)).length })).filter(x => x.n < I.length && x.n > 0);
    let uy = i < 2 ? kalan.filter(x => !GEC.includes(x.a.k)) : kalan;
    if (i === 0) { let g = uy.filter(x => x.n >= 3); if (g.length) uy = g; g = uy.filter(x => !h.ilk.slice(-2).includes(x.a.k)); if (g.length) uy = g; }
    if (i < 3) { const g = uy.filter(x => x.n > 1); if (g.length) uy = g; }
    if (!uy.length) break;
    const hd = HEDEF[i]; uy.sort((x, y) => (Math.abs(Math.log(x.n / hd)) + ceza(x.a)) - (Math.abs(Math.log(y.n / hd)) + ceza(y.a)));
    const s = pick(uy.slice(0, Math.min(3, uy.length))); seq.push(s.a); I = I.filter(z => s.a.set.includes(z));
  }
  const out = seq.map(a => ({ k: a.k, t: a.t, set: a.set, f: a.f }));
  if (I.length > 1) { if (out.length >= 5) out.pop(); const kk = kesin(sev, e); out.push(Object.assign(kk, { set: [e.Z] })); I = [e.Z]; }
  /* Element tekleşince vaka biter: boşa ipucu (aynı bilgiyi tekrar eden) eklenmez. Vaka 2-5 ipucu sürer. */
  if (out.length === 1) { const kk = kesin(sev, e); out.push(Object.assign(kk, { set: [e.Z] })); }
  out.forEach(o => h.say[o.k] = (h.say[o.k] || 0) + 1); if (out.length) h.ilk.push(out[0].k);
  return out;
}
/* Yanlış tahmin: açılmış ipuçlarından ilk uymayanı söyle */
function neden(ipuclari, acik, Zg) {
  const g = BY[Zg];
  for (let i = 0; i < acik; i++) { const c = ipuclari[i]; if (!c.set.includes(Zg)) return { i, m: c.f(g) }; }
  return { i: -1, m: g.ad + ' açılan ipuçlarının hepsine uyuyor, ama aranan o değil. Yeni bir ipucu aç.' };
}
function dosya(e) {
  const r = [['Atom numarası', e.Z], ['Bir izotopu', sup(e.A) + e.s + ' · ' + e.Z + ' p, ' + e.N + ' n, ' + e.Z + ' e⁻'], ['Elektron dizilimi', e.dz]];
  if (e.Z <= 20 || e.Z >= 31) r.push(['Katmanlar', e.kat]);
  r.push(['Tablodaki yer', e.p + '. periyot, ' + e.grup + ' grubu, ' + e.blok + ' bloğu'], ['Sınıf', e.sinif + (OZ.aile.v(e) && OZ.aile.v(e) !== e.sinif ? ' · ' + OZ.aile.v(e) : '')]);
  if (e.q != null) r.push(['Kararlı iyonu', iyonYaz(e) + ' · ' + e.iyonE + ' e⁻, ' + SOYAD[e.izo] + ' ile izoelektronik']);
  if (e.Z === 24 || e.Z === 29) r.push(['Dikkat', 'Cr ve Cu istisnası: 4s¹ ile yarı dolu ya da tam dolu 3d daha kararlı.']);
  return r;
}
const PUAN = { taban: n => 120 - 20 * n, yanlis: 10, maxYanlis: 3, seri: s => Math.min(20, 5 * Math.max(0, s - 1)), tur: 10, max: 1150, kilit: 400 };
const api = { E, BY, SEVIYE, OZ, vaka, hafiza, neden, dosya, PUAN, sup, iyonYaz };
if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.ED = api;
})(typeof window !== 'undefined' ? window : this);
