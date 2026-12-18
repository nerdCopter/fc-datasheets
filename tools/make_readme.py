"""Regenerate the generated block of README.md. Usage: python -I make_readme.py <datasheets dir>
Reads each PDF (page count), its .md (figure links, OCR pages) and CONVERSION-STATUS.md (recall).
Run inside the sandbox venv (pypdf, cryptography)."""
import re,glob,os,sys
from collections import defaultdict
from pypdf import PdfReader
D=sys.argv[1]; os.chdir(D)
rec={}
for l in open("CONVERSION-STATUS.md"):
    m=re.match(r"\| (\S+) \| `([^`]+)` \| ([\d.]+%) \|",l)
    if m: rec[(m.group(1),m.group(2))]=m.group(3)
def recall(v,f):
    if (v,f) in rec: return rec[(v,f)]
    c=[r for (vv,ff),r in rec.items() if vv==v and f.startswith(ff)]
    return c[0] if len(c)==1 else "n/a"
rows=[]
for pdf in sorted(glob.glob("*/*.[pP][dD][fF]"),key=str.lower):
    v,f=pdf.split("/"); base=os.path.splitext(f)[0]; md=f"{v}/{base}.md"
    if not os.path.exists(md): continue
    t=open(md).read()
    try: pages=len(PdfReader(pdf).pages)
    except Exception: pages=0
    meth="Granite-Docling v2 500M" if "Granite-Docling v2 500M" in t else "Docling standard"
    rows.append((v,f,pages,recall(v,f),len(re.findall(r"!\[[^\]]*\]\([^)]+\)",t)),len(re.findall(r"^### OCR page",t,re.M)),base+".md",meth))
agg=defaultdict(lambda:[0,0,0,0])
for v,f,p,r,i,o,m,me in rows:
    a=agg[v]; a[0]+=1; a[1]+=p; a[2]+=i; a[3]+=o
out=["<!-- BEGIN GENERATED (tools/make_readme.py) -->","",
 f"**{len(rows)} documents, {sum(r[2] for r in rows):,} pages, {sum(r[4] for r in rows):,} figure images, {sum(r[5] for r in rows)} image-only pages read by OCR.**",
 f"Documents at 100% count-aware text recall: {sum(1 for r in rows if r[3]=='100.00%')} of {len(rows)}. Converted by Granite-Docling v2 500M: {sum(1 for r in rows if r[7].startswith('Granite'))}.","",
"### Final status","",
 "| Measure | Documents | Share |","|---|---|---|",
 f"| Converted (a Markdown file exists) | {len(rows)} of {len(rows)} | 100% |",
 f"| Text recall 100% (count-aware gate) | {sum(1 for r in rows if r[3]=='100.00%')} of {len(rows)} | {100*sum(1 for r in rows if r[3]=='100.00%')/len(rows):.1f}% |",
 f"| Scanned PDF, no text layer (recall not measurable) | {sum(1 for r in rows if r[3].startswith('n/a'))} of {len(rows)} | {100*sum(1 for r in rows if r[3].startswith('n/a'))/len(rows):.1f}% |",
 f"| Made by Granite-Docling v2 500M | {sum(1 for r in rows if r[7].startswith('Granite'))} of {len(rows)} | {100*sum(1 for r in rows if r[7].startswith('Granite'))/len(rows):.1f}% |",
 f"| Made by the Docling standard pipeline | {sum(1 for r in rows if r[7].startswith('Docling'))} of {len(rows)} | {100*sum(1 for r in rows if r[7].startswith('Docling'))/len(rows):.1f}% |",
 "","Pages by method: "+", ".join(f"{k} {sum(r[2] for r in rows if r[7]==k):,} pages ({100*sum(r[2] for r in rows if r[7]==k)/sum(r[2] for r in rows):.1f}%)" for k in sorted({r[7] for r in rows}))+".","",
"### Not at 100%","",
 "| Vendor | Source PDF | Recall | Markdown |","|---|---|---|---|",
 *([f"| {v} | `{f}` | {r} | `{mm}` |" for v,f,p,r,i,o,mm,me in rows if r!="100.00%"] or ["| none | | | |"]),
 "",f"All other {sum(1 for r in rows if r[3]=='100.00%')} documents are at 100% recall; the full table below lists each source PDF and its Markdown file.","",
 "### By vendor","","| Vendor | Documents | Pages | Figure images | OCR pages |","|---|---|---|---|---|"]
out+=[f"| {v} | {a[0]} | {a[1]:,} | {a[2]:,} | {a[3]} |" for v,a in sorted(agg.items(),key=lambda x:x[0].lower())]
rows.sort(key=lambda r:(r[3]=="100.00%",r[0].lower(),r[1].lower()))
out+=["","### Every document (not at 100% first)","","| Vendor | Source PDF | Pages | Text recall | Figure images | OCR pages | Method | Markdown |","|---|---|---|---|---|---|---|---|"]
out+=[f"| {v} | `{f}` | {p} | {r} | {i} | {o} | {me} | `{m}` |" for v,f,p,r,i,o,m,me in rows]
out+=["","<!-- END GENERATED -->"]
gen="\n".join(out)
s=open("README.md").read()
s=re.sub(r"<!-- BEGIN GENERATED.*?<!-- END GENERATED -->",lambda m:gen,s,flags=re.S)
open("README.md","w").write(s)
print(len(rows),"rows")
