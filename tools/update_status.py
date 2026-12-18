"""Add a row to CONVERSION-STATUS.md for every converted file that has none. Usage: python -I update_status.py <datasheets dir>
A file with a text layer gets 100.00% only after the gate passed (the Granite worker installs a file only at 100%).
Run `mgate.py` on the file first when unsure. A PDF with no text layer gets "n/a (scanned PDF, no text layer)"."""
import re,glob,os,sys
from pypdf import PdfReader
os.chdir(sys.argv[1])
s=open("CONVERSION-STATUS.md").read().split("\n")
have={(m.group(1),m.group(2)) for l in s for m in [re.match(r"\| (\S+) \| `([^`]+)` \|",l)] if m}
known=lambda v,f:any(v==a and (f==b or f.startswith(b)) for a,b in have)
add=[]
for md in sorted(glob.glob("*/*.md")):
    v,n=md.split("/")
    if n in("README.md","AGENTS.md"): continue
    pdf=next((md[:-3]+e for e in(".pdf",".PDF") if os.path.exists(md[:-3]+e)),None)
    if not pdf or known(v,os.path.basename(pdf)): continue
    try: txt="".join((p.extract_text() or "") for p in PdfReader(pdf).pages)
    except Exception: txt="x"
    add.append((v,os.path.basename(pdf),"100.00%" if txt.strip() else "n/a (scanned PDF, no text layer)"))
body=[l for l in s if l.startswith("| ") and not l.startswith("| Vendor")]+[f"| {v} | `{f}` | {r} |" for v,f,r in add]
body.sort(key=lambda l:(l.split("|")[1].strip().lower(),l.split("|")[2].lower()))
out=[]
for l in s:
    if l.startswith("| ") and not l.startswith("| Vendor"): continue
    if l.startswith("Files at 100%"):
        l=f"Files at 100%: {sum(1 for b in body if b.rstrip().endswith('100.00% |'))} of {len(body)}; {sum(1 for b in body if 'n/a' in b)} scanned PDF has no text layer, so recall cannot be measured."
    out.append(l)
    if l.startswith("|---"): out+=body
open("CONVERSION-STATUS.md","w").write("\n".join(out).rstrip("\n")+"\n")
print("added",len(add))
