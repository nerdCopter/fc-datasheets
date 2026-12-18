import re,sys,os,json,shutil,base64,urllib.request,unicodedata
from pypdf import PdfReader
import pypdfium2 as pdfium
pdf,md,outroot,vendor=sys.argv[1:5]
name=os.path.splitext(os.path.basename(pdf))[0]
N=lambda s:unicodedata.normalize("NFKC",s).lower()
T=lambda s:set(re.findall(r"[a-z0-9]+",N(s)))
M=lambda s:set(re.findall(r"0x[0-9a-f]+|\d+(?:\.\d+)?",N(s)))
text=open(md).read()
text=re.sub(r"\]\([^)]*?/("+re.escape(name)+r"_artifacts/[^)]+)\)",r"](\1)",text)
text=re.sub(r"<!\[CDATA\[|\]\]>","",text)
tt,ts=T(text),re.sub(r"[^a-z0-9]","",N(text)); mm0=M(text)
rd=PdfReader(pdf); sup=[]; ocr=[]
for i,p in enumerate(rd.pages,1):
    t=p.extract_text() or ""
    if len(T(t))<15 and len(ocr)<20 and len(p.images)>0:
        img=pdfium.PdfDocument(pdf)[i-1].render(scale=2).to_pil()
        import io;b=io.BytesIO();img.save(b,"PNG")
        body=json.dumps({"model":os.environ.get("OCR_MODEL","glm-ocr:latest"),"prompt":"Text Recognition:","images":[base64.b64encode(b.getvalue()).decode()],"stream":False,"options":{"temperature":0}}).encode()
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(os.environ.get("OCR_URL","http://127.0.0.1:11434/api/generate"),body,{"Content-Type":"application/json"}),timeout=600))["response"].strip()
            if r: ocr.append((i,r))
        except Exception as e: ocr.append((i,"OCR failed: "+str(e)[:60]))
        continue
    ls=[l.rstrip() for l in t.split("\n") if l.strip() and (any(w not in tt and w not in ts for w in T(l)) or any(w not in mm0 for w in M(l)))]
    if ls: sup.append((i,ls))
add=["","---","","## Source notes",f"- Source: `{vendor}/{name}.pdf`","- Main text: Docling standard pipeline (layout, tables); figures in `"+name+"_artifacts/`.",
     "- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.",""]
for i,r in ocr: add+=[f"### OCR page {i}","","~~~~text",r,"~~~~",""]
for i,ls in sup: add+=[f"### Supplement page {i}","","~~~~text"]+ls+["~~~~",""]
od=f"{outroot}/{vendor}"; os.makedirs(od,exist_ok=True)
open(f"{od}/{name}.md","w").write(text+"\n".join(add))
src=os.path.join(os.path.dirname(md),"out","std",name+"_artifacts")
for cand in (os.path.join(os.path.dirname(md),name+"_artifacts"),src,os.path.join(os.path.dirname(md),"out",os.path.basename(os.path.dirname(md)),name+"_artifacts")):
    if os.path.isdir(cand):
        shutil.copytree(cand,f"{od}/{name}_artifacts",dirs_exist_ok=True);break
# gate
fin=open(f"{od}/{name}.md").read(); fs=re.sub(r"[^a-z0-9]","",N(fin)); ft=T(fin); fm=M(fin)
ref="\n".join((p.extract_text() or "") for p in rd.pages)
mt=[w for w in T(ref) if w not in ft and w not in fs]; mn=[w for w in M(ref) if w not in fm]
res={"file":name,"pages":len(rd.pages),"tok_ref":len(T(ref)),"tok_miss":len(mt),"num_ref":len(M(ref)),"num_miss":len(mn),"ocr_pages":[i for i,_ in ocr],"sup_pages":len(sup),"num_sample":sorted(mn)[:8],"tok_sample":sorted(mt)[:8]}
print(json.dumps(res),flush=True)
