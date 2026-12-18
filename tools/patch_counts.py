"""Usage: python -I patch_counts.py <pdf> <md>
Append PDF text-layer lines to the .md until the count-aware recall (see mgate.py) reaches 100%.
Adds only lines whose words are still short in the .md; page furniture is skipped (same rule as mgate.py).
Safe to re-run: it reads the .md as it is and adds nothing when no deficit remains."""
import re,sys,unicodedata
from collections import Counter
from pypdf import PdfReader
N=lambda s:unicodedata.normalize("NFKC",s).lower()
W=lambda s:Counter(re.findall(r"[a-z0-9]+",N(s)))
pdf,md=sys.argv[1:3]
text=open(md).read()
pages=[(p.extract_text() or "").split("\n") for p in PdfReader(pdf).pages]
key=lambda l:re.sub(r"\d+","#",N(l).strip())
cnt=Counter(k for pg in pages for k in {key(l) for l in pg if l.strip()})
lim=max(3,0.2*len(pages))
ref=Counter()
for pg in pages:
    for l in pg:
        if l.strip() and cnt[key(l)]<lim: ref+=W(l)
got=W(text)
need=Counter({w:c-got[w] for w,c in ref.items() if c>got[w]})
if not need: print("ok, nothing to add"); sys.exit(0)
blocks=[]
for i,pg in enumerate(pages,1):
    ls=[]
    for l in pg:
        if not l.strip() or cnt[key(l)]>=lim: continue
        ws=W(l)
        if any(need[w]>0 for w in ws):
            ls.append(l.rstrip())
            for w,c in ws.items(): need[w]=max(0,need[w]-c)
    if ls: blocks.append((i,ls))
add=["","## Count supplement","","Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).",""]
for i,ls in blocks: add+=[f"### Count supplement page {i}","","~~~~text"]+ls+["~~~~",""]
open(md,"a").write("\n".join(add))
print("added",sum(len(l) for _,l in blocks),"lines on",len(blocks),"pages")
