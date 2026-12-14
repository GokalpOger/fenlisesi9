// Tasarım kalite kapısı (İyileştirme 3). Kullanım: node kit_qa_tasarim.js [paket ...]   (ör. mat-h11; argümansız: bütün haftalık paketler)
// Denetler (390 px, açık ve koyu tema): JS hatası, yatay taşma, SVG yazısı (etkin boyut ≥ 11 px ya da "⤢ Büyüt"),
// satır içi stil sayısı, kelime bütçesi (paket ≤ 5.000, Konu ≤ 1.800), kit_ek içeriği, "Dur ve dene" kapsamı ve Konu görselleri (her 3.x bölümünde görsel; görselsiz metin akışı ≤ 180 kelime).
// H01-H10 için bütçe ve içerik kuralları uyarıdır; H11 ve sonrası için hatadır (kapı). Çıkış kodu: hata varsa 1.
// Gerekir: playwright (bulut oturumunda hazır).
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const R=__dirname;const BUTCE={paket:5000,konu:1800},MINPX=11,TOL=0.6,AKIS=180;
const ps=process.argv.slice(2).length?process.argv.slice(2):fs.readdirSync(R).filter(f=>/^(mat|fiz|kim|biy)-h\d\d\.html$/.test(f)).map(f=>f.slice(0,-5)).sort();
const words=t=>(t.match(/[0-9A-Za-zÇĞİÖŞÜçğıöşüâîû]+/g)||[]).length;
(async()=>{const b=await chromium.launch();let bad=0;
for(const p of ps){const hafta=+p.slice(-2),kapi=hafta>=11;const E=[],W=[];const ek=kapi?E:W;
 for(const dark of [false,true]){
  const pg=await b.newPage({viewport:{width:390,height:844}});const errs=[];pg.on('pageerror',e=>errs.push(e.message));pg.on('dialog',d=>d.accept());
  await pg.route(/script\.google\.com/,r=>r.fulfill({status:200,body:''}));
  await pg.goto('file://'+path.join(R,p+'.html'));
  await pg.evaluate(d=>{localStorage.clear();localStorage.setItem('ah9-student',JSON.stringify({id:'qa',ad:'QA',pin:'0000'}));},dark);await pg.reload();await pg.waitForTimeout(120);if(dark)await pg.click('#themeBtn');
  const r=await pg.evaluate(async(MINPX)=>{const fr=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const out={svg:[],sw:0,txt:{},inl:0};
   for(let t=1;t<=8;t++){const tb=document.getElementById('tab'+t);if(!tb)continue;tb.click();await fr();await new Promise(r=>setTimeout(r,250));await fr();
    out.sw=Math.max(out.sw,document.documentElement.scrollWidth);
    document.querySelectorAll('section.tab.active svg').forEach(s=>{const w=s.getBoundingClientRect().width,vb=s.viewBox&&s.viewBox.baseVal;if(!w||!vb||!vb.width)return;const sc=w/vb.width;let m=99;
      s.querySelectorAll('text').forEach(x=>{if(!x.textContent.trim())return;const f=parseFloat(getComputedStyle(x).fontSize);if(f)m=Math.min(m,f*sc);});
      const zb=s.nextElementSibling&&s.nextElementSibling.classList.contains('zrow');if(m<MINPX-0.6&&!zb)out.svg.push('t'+t+' '+(s.id||'svg')+' '+m.toFixed(1)+'px');});
    const sec=document.querySelector('section.tab.active');if(sec){const c=sec.cloneNode(true);c.querySelectorAll('script,style,svg,.dvd,.pred,.calc,.goz,.secchips,.zrow,.spd,details.k6txt,.k6ctl,.k6tip').forEach(x=>x.remove());out.txt['t'+t]=c.textContent;}}
   /* Konu: her 3.x bölümünde görsel var mı, görselsiz en uzun metin akışı (katlanmış metin hariç) */
   const W=s=>(s.match(/[0-9A-Za-zÇĞİÖŞÜçğıöşüâîû]+/g)||[]).length;out.sec=[];let cur=null;
   for(const e of document.getElementById('t3').children){if(e.matches('.dvd,.secchips,.nextbtn,script,details.k6txt'))continue;
    if(e.tagName==='H3'&&/^3\.\d+\s/.test(e.textContent.trim())){cur={h:e.textContent.trim().split(' ')[0],vis:0,run:0,max:0};out.sec.push(cur);continue;}
    if(!cur)continue;if(e.matches('.sim,.svgwrap,figure,table,svg,img')||e.querySelector('svg,img,table')){cur.vis++;cur.run=0;}else{cur.run+=W(e.textContent);cur.max=Math.max(cur.max,cur.run);}}
   out.inl=document.querySelectorAll('main [style]').length;out.dvd=document.querySelectorAll('.dvd').length;out.heads=[...document.querySelectorAll('#t3 h3')].filter(h=>/^3\.\d+\s/.test(h.textContent.trim())).length;
   out.dk=document.querySelectorAll('.dk').length;return out;},MINPX);
  const tag=dark?' (koyu)':'';
  errs.forEach(e=>E.push('JS hatası'+tag+': '+e));
  if(r.sw>390)E.push('yatay taşma'+tag+': '+r.sw+' px');
  r.svg.forEach(s=>E.push('SVG yazısı küçük'+tag+': '+s+' (en az '+MINPX+' px ya da Büyüt)'));
  if(!dark){const tot=Object.values(r.txt).reduce((a,t)=>a+words(t),0),konu=words(r.txt.t3||'');
   if(tot>BUTCE.paket)ek.push('kelime bütçesi: paket '+tot+' > '+BUTCE.paket);
   if(konu>BUTCE.konu)ek.push('kelime bütçesi: Konu '+konu+' > '+BUTCE.konu);
   if(!fs.existsSync(path.join(R,'kit_ek',p+'.json')))ek.push('kit_ek/'+p+'.json yok (Dur ve dene, tahmin, gözlem, hesap, düzey)');
   else if(r.heads&&r.dvd<Math.min(3,r.heads))ek.push('"Dur ve dene" az: '+r.dvd+' soru, '+r.heads+' bölüm');
   if(r.inl>40)W.push('satır içi stil çok: '+r.inl+' öğe (sınıf kullan)');
   const gs=r.sec.filter(x=>!x.vis).map(x=>x.h),uz=r.sec.filter(x=>x.max>AKIS).map(x=>x.h+' ('+x.max+')');
   if(gs.length)ek.push('Konu: görselsiz bölüm '+gs.join(', ')+' (her bölümde şema, animasyon ya da simülasyon olmalı)');
   if(uz.length)ek.push('Konu: '+AKIS+' kelimeden uzun görselsiz metin: '+uz.join(', '));
   W.push('bilgi: paket '+tot+' kelime, Konu '+konu+', Dur ve dene '+r.dvd+'/'+r.heads);}
  await pg.close();}
 if(E.length)bad++;
 console.log((E.length?'HATA  ':W.some(w=>!w.startsWith('bilgi'))?'uyarı ':'tamam ')+p);E.forEach(x=>console.log('   ✘',x));W.forEach(x=>console.log('   '+(x.startsWith('bilgi')?'·':'⚠'),x));}
console.log(bad?bad+' pakette hata var.':'Kapı geçti.');await b.close();process.exit(bad?1:0);})();
