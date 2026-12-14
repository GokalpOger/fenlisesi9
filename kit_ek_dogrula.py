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
    return err,warn
if __name__=='__main__':
    ps=sys.argv[1:] or sorted(os.path.basename(x)[:-5] for x in glob.glob(os.path.join(HERE,'kit_ek','*.json')))
    bad=0
    for p in ps:
        e,w=check(p);bad+=bool(e)
        print(('HATA ' if e else 'tamam ')+p);[print('   ✘',x) for x in e];[print('   ⚠',x) for x in w]
    sys.exit(1 if bad else 0)
