# kit_ek/<paket>.json dosyalarını denetler (İyileştirme 2 içerikleri).
# Kullanım: python3 kit_ek_dogrula.py [paket ...]   (ör. mat-h01)  · argümansız: hepsi
import json,os,re,sys,glob,html
HERE=os.path.dirname(os.path.abspath(__file__))
DUZ={'temel','orta','fen lisesi','açık uçlu'}
def plain(h):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',h))).strip()
def sec(s,i):
    m=re.search(r'<section class="tab" id="t%d".*?</section>'%i,s,re.S);return m.group(0) if m else ''
def quiz_turleri(path):
    # Testteki soruları node ile değerlendirir: çoktan seçmeli 'mc', açık uçlu 'open'.
    import subprocess
    js="const h=require('fs').readFileSync(process.argv[1],'utf8');const i=h.indexOf('const QUIZ=');const j=h.indexOf('const K5EK',i);"\
       "const Q=eval('('+h.slice(i+11,j).trim().replace(/;$/,'')+')');console.log(JSON.stringify(Q.map(q=>q.o?'mc':'open')))"
    return json.loads(subprocess.run(['node','-e',js,path],capture_output=True,text=True,check=True).stdout)
def check(p):
    err=[];warn=[]
    f=os.path.join(HERE,'kit_ek',p+'.json');s=open(os.path.join(HERE,p+'.html'),encoding='utf-8').read()
    try:d=json.load(open(f,encoding='utf-8'))
    except Exception as e:return ['JSON okunamadı: %s'%e],[]
    if d.get('paket')!=p:err.append('paket alanı %r'%d.get('paket'))
    t3=sec(s,3);h3=[plain(x) for x in re.findall(r'<h3[^>]*>(.*?)</h3>',t3,re.S)]
    nums=[m.group(1) for x in h3 for m in [re.match(r'(3\.\d+)\s',x)] if m]
    K=d.get('kontrol',[])
    if not 3<=len(K)<=8:err.append('kontrol sayısı %d (3-8 olmalı)'%len(K))
    seen=set()
    for i,q in enumerate(K):
        w='kontrol[%d]'%i
        if q.get('bolum') not in nums:err.append(w+': bolum %r Konu sekmesinde yok (%s)'%(q.get('bolum'),' '.join(nums)))
        if q.get('bolum') in seen:err.append(w+': aynı bölüme ikinci soru')
        seen.add(q.get('bolum'))
        o=q.get('o',[])
        if len(o)!=4 or len(set(o))!=4:err.append(w+': 4 farklı seçenek gerekli')
        if q.get('a')!=0:err.append(w+': a 0 olmalı (doğru seçenek ilk sırada; şablon karıştırır)')
        for k in ('s','e','ipucu'):
            if not q.get(k):err.append(w+': %s boş'%k)
        if o and len(plain(o[0]))>max(len(plain(x)) for x in o[1:])+12:warn.append(w+': doğru seçenek belirgin biçimde en uzun')
        if q.get('ipucu') and o and plain(o[0]).lower() in plain(q['ipucu']).lower():err.append(w+': ipucu doğru cevabı içeriyor')
    uz=sum(1 for q in K if len(q.get('o',[]))==4 and len(plain(q['o'][0]))>max(len(plain(x)) for x in q['o'][1:]))
    if K and uz/len(K)>0.30:warn.append('doğru seçenek %d/%d soruda en uzun (≤ %%30 olmalı)'%(uz,len(K)))
    sims=[plain(x) for x in re.findall(r'<div class="sim">\s*<h3[^>]*>(.*?)</h3>',s,re.S)]
    T=d.get('tahmin',[])
    if not 1<=len(T)<=3:err.append('tahmin sayısı %d (1-3 olmalı)'%len(T))
    for i,q in enumerate(T):
        w='tahmin[%d]'%i
        if q.get('sim') not in sims:err.append(w+': sim %r bulunamadı. Simülasyonlar: %s'%(q.get('sim'),sims))
        o=q.get('o',[])
        if not 2<=len(o)<=4 or len(set(o))!=len(o):err.append(w+': 2-4 farklı seçenek')
        if not isinstance(q.get('a'),int) or not 0<=q['a']<len(o):err.append(w+': a geçersiz')
        for k in ('s','e'):
            if not q.get(k):err.append(w+': %s boş'%k)
    g=re.findall(r'<div class="t">Gözlem soruları</div>(.*?)</div>',s,re.S)
    n=len(re.findall(r'(?:^\s*|&nbsp;\s*|\xa0\s*)(\d)\)\s',g[0])) if g else 0
    G=d.get('gozlem',[])
    if len(G)!=n:err.append('gozlem: %d cevap var, kutuda %d soru var'%(len(G),n))
    if any(not x or len(x)<15 for x in G):err.append('gozlem: boş ya da çok kısa cevap')
    t4=sec(s,4);nc=t4.count('<div class="card">')
    for i,q in enumerate(d.get('hesap',[])):
        w='hesap[%d]'%i
        if not isinstance(q.get('kart'),int) or not 1<=q['kart']<=nc:err.append(w+': kart 1-%d olmalı'%nc)
        if not isinstance(q.get('cevap'),(int,float)):err.append(w+': cevap sayı olmalı')
        if not isinstance(q.get('tol'),(int,float)) or q['tol']<0:err.append(w+': tol sayı olmalı')
        if not q.get('s'):err.append(w+': s boş')
    if len(d.get('hesap',[]))>3:err.append('hesap en çok 3')
    D=d.get('duzey',[]);T=quiz_turleri(os.path.join(HERE,p+'.html'))
    if len(D)!=len(T) or any(x not in DUZ for x in D):err.append('duzey: testteki soru sayısı kadar (%d) değer, her biri %s'%(len(T),sorted(DUZ)))
    else:
        for i,(x,t) in enumerate(zip(D,T)):
            if (t=='open')!=(x=='açık uçlu'):err.append('duzey[%d]: soru %s, düzey %r'%(i,'açık uçlu' if t=='open' else 'çoktan seçmeli',x))
    # gorsel: adım adım animasyonlu şemalar (isteğe bağlı)
    TIP={'daire':('cx','cy','r'),'elips':('cx','cy','rx','ry'),'kutu':('x','y','w','h'),'cizgi':('x1','y1','x2','y2'),'ok':('x1','y1','x2','y2'),'yol':('d',),'yazi':('x','y','s')}
    RENK={'navy','koyu','gold','ok','bad','ink','ink2','sky','paper','bg','line','def','warn','def2','warn2','gold2','yok'}
    SAY={'x','y','x1','y1','x2','y2','cx','cy','r','rx','ry','w','h','o','kal','dx','dy','rot','ol','fs'}
    DIGER={'id','t','s','d','renk','dolgu','kesik','kalin','hiza','bilgi','git'}
    t3blocks=re.findall(r'<h3[^>]*>(3\.\d+)\s.*?</h3>(.*?)(?=<h3[^>]*>3\.\d+\s|</section>)',t3,re.S)
    secblk={n:b for n,b in t3blocks}
    def bloklar(b):  # bölümdeki üst düzey p/ol/ul/div bloklarının düz metin başları
        return [plain(m) for m in re.findall(r'<(?:p|ol|ul|div)\b[^>]*>(.*?)</(?:p|ol|ul|div)>',b,re.S)]
    SAHNE=[('gorsel[%d]'%gi,g,False) for gi,g in enumerate(d.get('gorsel',[]))]
    if 'harita' in d:SAHNE.append(('harita',d['harita'],True))
    for w,g,har in SAHNE:
        if har:
            if 'bolum' in g or 'yer' in g or 'katla' in g:err.append(w+': haritada bolum/yer/katla olmaz (Konu başına yerleşir)')
            gits={o.get('git') for o in g.get('nesne',[]) if o.get('git')}
            for b in gits:
                if b not in nums:err.append(w+': git %r Konu sekmesinde yok'%b)
            if len(gits)<max(2,len(nums)-1):warn.append(w+': %d/%d bölüme bağlantı var (her 3.x bölümü bir düğümle bağlanmalı)'%(len(gits),len(nums)))
        elif g.get('bolum') not in nums:err.append(w+': bolum %r Konu sekmesinde yok'%g.get('bolum'));continue
        if not g.get('baslik'):err.append(w+': baslik boş')
        vb=g.get('vb',[])
        if len(vb)!=2 or not all(isinstance(v,(int,float)) for v in vb) or not (300<=vb[0]<=600 and 150<=vb[1]<=500):err.append(w+': vb [genişlik 300-600, yükseklik 150-500] olmalı')
        N=g.get('nesne',[]);ids=[o.get('id') for o in N]
        if not N:err.append(w+': nesne yok')
        if len(set(ids))!=len(ids) or None in ids:err.append(w+': nesne id eksik ya da tekrar ediyor')
        for o in N:
            ow=w+' nesne %s'%o.get('id')
            if o.get('t') not in TIP:err.append(ow+': t %r geçersiz (%s)'%(o.get('t'),'/'.join(TIP)));continue
            for k in TIP[o['t']]:
                if k not in o:err.append(ow+': %s eksik'%k)
            if o.get('git') and not har:err.append(ow+': git yalnız haritada kullanılır')
            for k,v in o.items():
                if k in SAY and not isinstance(v,(int,float)):err.append(ow+': %s sayı olmalı'%k)
                elif k not in SAY and k not in DIGER:err.append(ow+': bilinmeyen alan %s'%k)
                elif k in('renk','dolgu') and v not in RENK:err.append(ow+': renk %r yalnız %s'%(v,sorted(RENK)))
            if o['t']=='yazi':
                if len(plain(str(o.get('s',''))))>34:err.append(ow+': şekil yazısı 34 karakteri aşıyor (açıklamayı adım yazısına koy)')
                if o.get('fs',14)<12:err.append(ow+': fs en az 12')
        A=g.get('adim',[])
        if not 2<=len(A)<=8:err.append(w+': adım sayısı %d (2-8 olmalı)'%len(A))
        for ai,a in enumerate(A):
            aw=w+' adim[%d]'%ai
            if not a.get('yazi'):err.append(aw+': yazi boş')
            elif len(plain(a['yazi']).split())>45:err.append(aw+': yazi %d kelime (en çok 45)'%len(plain(a['yazi']).split()))
            for id_,ch in (a.get('d') or {}).items():
                if id_ not in ids:err.append(aw+': d içinde bilinmeyen nesne %s'%id_);continue
                for k,v in ch.items():
                    if k in SAY and not isinstance(v,(int,float)):err.append(aw+' %s: %s sayı olmalı'%(id_,k))
                    elif k not in SAY and k not in DIGER-{'id','t'}:err.append(aw+' %s: bilinmeyen alan %s'%(id_,k))
                    elif k in('renk','dolgu') and v not in RENK:err.append(aw+' %s: renk %r geçersiz'%(id_,v))
            if ai==0 and a.get('d'):warn.append(aw+': ilk adımda d gereksiz (başlangıç durumu nesne listesindedir)')
        if har:continue
        B=bloklar(secblk.get(g['bolum'],''))
        if g.get('yer') not in(None,'bas') and not any(b.startswith(plain(g['yer'])) for b in B):err.append(w+': yer %r bölümde bir paragraf başlangıcı değil'%g['yer'])
        for k in g.get('katla',[]):
            if not any(b.startswith(plain(k)) for b in B):err.append(w+': katla %r bölümde bir blok başlangıcı değil'%k)
    # tekrar: ana sayfadaki hızlı tekrar kartları
    TK=d.get('tekrar')
    if TK is not None:
        if not 6<=len(TK)<=12:err.append('tekrar: 6-12 kart olmalı (%d)'%len(TK))
        ons=set()
        for ti,k in enumerate(TK):
            w='tekrar[%d]'%ti
            if set(k)-{'on','arka','bolum'}:err.append(w+': bilinmeyen alan %s'%sorted(set(k)-{'on','arka','bolum'}))
            if k.get('bolum') not in nums:err.append(w+': bolum %r Konu sekmesinde yok'%k.get('bolum'))
            on,ar=plain(k.get('on','')),plain(k.get('arka',''))
            if not on or not ar:err.append(w+': on ve arka dolu olmalı')
            if len(on.split())>25:err.append(w+': ön yüz %d kelime (en çok 25)'%len(on.split()))
            if len(ar.split())>35:err.append(w+': arka yüz %d kelime (en çok 35)'%len(ar.split()))
            if on in ons:err.append(w+': aynı ön yüz iki kez')
            ons.add(on)
            if ' — ' in on+ar:err.append(w+': uzun tire kullanma')
        miss=[n for n in nums if n not in {k.get('bolum') for k in TK}]
        if miss:warn.append('tekrar: kartı olmayan bölüm %s'%' '.join(miss))
    return err,warn
if __name__=='__main__':
    ps=sys.argv[1:] or sorted(os.path.basename(x)[:-5] for x in glob.glob(os.path.join(HERE,'kit_ek','*.json')))
    bad=0
    for p in ps:
        e,w=check(p);bad+=bool(e)
        print(('HATA ' if e else 'tamam ')+p);[print('   ✘',x) for x in e];[print('   ⚠',x) for x in w]
    sys.exit(1 if bad else 0)
