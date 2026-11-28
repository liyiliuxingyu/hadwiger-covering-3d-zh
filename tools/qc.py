import sys, re, os
from collections import Counter

def read(p):
    return open(p, encoding='utf8').read()

def strip_comments(s):
    out=[]; i=0; n=len(s)
    while i<n:
        c=s[i]
        if c=='%' and (i==0 or s[i-1]!='\\'):
            j=s.find(chr(10), i)
            i = n if j<0 else j
            continue
        out.append(c); i+=1
    return ''.join(out)

def extract_math(s):
    res=[]; i=0; n=len(s)
    while i<n:
        c=s[i]
        if c=='\\':
            if s.startswith('\\[', i):
                j=s.find('\\]', i+2)
                if j<0: res.append(('disp-unterminated', s[i+2:])); break
                res.append(('disp', s[i+2:j])); i=j+2; continue
            m=re.match(r'\\(begin)\{(equation|align\*?|gather\*?|multline\*?)\}', s[i:])
            if m:
                env=m.group(2); end='\\end{'+env+'}'
                j=s.find(end, i+len(m.group(0)))
                if j<0: res.append(('env-unterminated '+env, s[i:])); break
                res.append(('env:'+env, s[i+len(m.group(0)):j])); i=j+len(end); continue
            i+=2; continue
        if c=='$':
            if s.startswith('$$', i):
                j=s.find('$$', i+2)
                if j<0: res.append(('disp-unterminated', s[i+2:])); break
                res.append(('disp', s[i+2:j])); i=j+2; continue
            j=i+1
            while j<n and not (s[j]=='$' and s[j-1]!='\\'):
                j+=1
            res.append(('inline', s[i+1:j])); i=j+1; continue
        i+=1
    return res

def norm(x):
    return re.sub(r'\s+', '', x)

def envcount(s):
    cnt={}
    for e in re.findall(r'\\begin\{([A-Za-z*]+)\}', s):
        cnt[e]=cnt.get(e,0)+1
    return cnt

def cites(s):
    out=[]
    for m in re.findall(r'\\cite\{([^}]*)\}', s):
        out += [x.strip() for x in m.split(',') if x.strip()]
    return out

def labels(s):
    out=[]
    for m in re.findall(r'\\(thmlab|lemlab|proplab|deflab|seclab|figlab|eqlab|clmlab|corlab|remlab|obslab)\{([^}]*)\}', s):
        out.append(m[0]+':'+m[1])
    out += ['label:'+m for m in re.findall(r'\\label\{([^}]*)\}', s)]
    return out

def secs(s):
    d={}
    for k in ['section','subsection','paragraph']:
        d[k]=len(re.findall(r'\\'+k+r'\{', s))
    return d

def eng_density(s):
    t = strip_comments(s)
    t = re.sub(r'\$[^$]*\$', ' ', t)
    t = re.sub(r'\\[A-Za-z]+\*?(\[[^\]]*\])?', ' ', t)
    t = re.sub(r'\{[^{}]*\}', ' ', t)
    t = re.sub(r'\{[^{}]*\}', ' ', t)
    letters = len(re.findall(r'[A-Za-z]', t))
    return round(letters/max(len(t),1)*100, 1)

def check(srcp, trp):
    src=strip_comments(read(srcp)); tr=strip_comments(read(trp))
    ok=True; msgs=[]
    ms=extract_math(src); mt=extract_math(tr)
    sm=[norm(x[1]) for x in ms]; tm=[norm(x[1]) for x in mt]
    cs_, ct_ = Counter(sm), Counter(tm)
    if cs_ != ct_:
        ok=False
        msgs.append('  math multiset differs src=%d tr=%d'%(len(sm),len(tm)))
        miss=cs_-ct_; extra=ct_-cs_
        for k,v in list(miss.items())[:10]: msgs.append('    missing x%d: %s'%(v,k[:200]))
        for k,v in list(extra.items())[:10]: msgs.append('    extra   x%d: %s'%(v,k[:200]))
    cs, ct = cites(src), cites(tr)
    if cs!=ct:
        ok=False; msgs.append('  cite keys src=%d tr=%d'%(len(cs),len(ct)))
        d=Counter(cs)-Counter(ct); d2=Counter(ct)-Counter(cs)
        if d: msgs.append('    missing: '+str(list(d)[:12]))
        if d2: msgs.append('    extra: '+str(list(d2)[:12]))
    ls, lt = labels(src), labels(tr)
    if sorted(ls)!=sorted(lt):
        ok=False; msgs.append('  labels differ src=%d tr=%d'%(len(ls),len(lt)))
        d=Counter(ls)-Counter(lt); d2=Counter(lt)-Counter(ls)
        if d: msgs.append('    missing: '+str(list(d)[:12]))
        if d2: msgs.append('    extra: '+str(list(d2)[:12]))
    es, et = envcount(src), envcount(tr)
    if es!=et:
        ok=False; msgs.append('  env counts src=%s tr=%s'%(es,et))
    ss, st = secs(src), secs(tr)
    if ss!=st:
        ok=False; msgs.append('  section counts src=%s tr=%s'%(ss,st))
    ed = eng_density(tr)
    if ed > 8:
        msgs.append('  WARN english density=%.1f%%'%ed)
    return ok, msgs, len(ms), len(mt)

pairs=[('source/srcparts/src_01_intro.tex','parts/01_intro.tex','01'),
       ('source/srcparts/src_02_prelim.tex','parts/02_prelim.tex','02'),
       ('source/srcparts/src_03_curves.tex','parts/03_curves.tex','03'),
       ('source/srcparts/src_04_shadow.tex','parts/04_shadow.tex','04'),
       ('source/srcparts/src_05_meanwidth.tex','parts/05_meanwidth.tex','05'),
       ('source/srcparts/src_06_length.tex','parts/06_length.tex','06'),
       ('source/srcparts/src_07_appendix.tex','parts/07_appendix.tex','07'),
       ('source/srcparts/00_front.txt','parts/00_front.tex','00')]
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sel = sys.argv[1:] if len(sys.argv)>1 else None
for a,b,tag in pairs:
    if sel and tag not in sel: continue
    fa=os.path.join(W,a); fb=os.path.join(W,b)
    if not os.path.exists(fb): print('[%s] missing output'%tag); continue
    ok,msgs,nm,nmt = check(fa,fb)
    print('[%s] %s  math:%d/%d'%(tag, 'OK' if ok else 'DIFF', nm, nmt))
    for m in msgs: print(m)
