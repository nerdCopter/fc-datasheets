"""Count-aware recall gate. Usage: DS=<datasheets dir> python -I mgate.py [pdf ...]
Compares each PDF text layer with its .md by occurrence counts of words and numbers.
Page furniture (a line, digits masked, on >=20% of pages) is excluded from the reference:
converters drop it on purpose."""
import re,sys,glob,os,unicodedata
from collections import Counter
from pypdf import PdfReader
N=lambda s:unicodedata.normalize("NFKC",s).lower()
W=lambda s:Counter(re.findall(r"[a-z0-9]+",N(s)))
D=os.environ["DS"]
pdfs=sys.argv[1:] or sorted(glob.glob(D+"/*/*.[pP][dD][fF]"))
rows=[]
for pdf in pdfs:
    md=re.sub(r"\.[pP][dD][fF]$",".md",pdf)
    if not os.path.exists(md): continue
    pages=[(p.extract_text() or "").split("\n") for p in PdfReader(pdf).pages]
    key=lambda l:re.sub(r"\d+","#",N(l).strip())
    cnt=Counter(k for pg in pages for k in {key(l) for l in pg if l.strip()})
    lim=max(3,0.2*len(pages))
    ref=Counter()
    for pg in pages:
        for l in pg:
            if l.strip() and cnt[key(l)]<lim: ref+=W(l)
    got=W(open(md).read())
    tot=sum(ref.values()) or 1; ok=sum(min(c,got[w]) for w,c in ref.items())
    rows.append((ok/tot,os.path.relpath(pdf,D),tot-ok,tot))
rows.sort()
for r,f,m,t in rows: print(f"{100*r:6.2f}% miss {m:6d}/{t:7d} {f[:70]}")
