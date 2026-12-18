"""Granite-Docling v2 conversion (transformers, CPU). Usage: python -I run_granite.py <repo_id> <pdf> <outdir> [first last]
Per page: render (pypdfium2, 144 DPI), prompt "<doclang>", keep the raw DocLang in <outdir>/doclang/<stem>.pN.doclang
(existing files are reused, so a run can resume), crop each picture to <outdir>/<stem>_artifacts/pN_picK.png.
Then docling-core's DocLang deserializer builds the page Markdown; pages are joined into <outdir>/<stem>.md."""
import sys,time,re,torch
from pathlib import Path
import pypdfium2 as pdfium
from transformers import AutoModelForImageTextToText, AutoProcessor
from docling_core.transforms.deserializer.doclang import DocLangDocDeserializer
repo,pdf,out=sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3])
doc=pdfium.PdfDocument(str(pdf)); n=len(doc)
a=int(sys.argv[4]) if len(sys.argv)>4 else 1; b=int(sys.argv[5]) if len(sys.argv)>5 else n
(out/"doclang").mkdir(parents=True,exist_ok=True); art=out/f"{pdf.stem}_artifacts"; art.mkdir(exist_ok=True)
proc=model=None
def load():
    global proc,model
    proc=AutoProcessor.from_pretrained(repo)
    model=AutoModelForImageTextToText.from_pretrained(repo,dtype=torch.bfloat16,device_map="cpu").eval()
def gen(img):
    msgs=[{"role":"user","content":[{"type":"image","image":img},{"type":"text","text":"<doclang>"}]}]
    def prep(fine=False):
        return proc.apply_chat_template(msgs,add_generation_prompt=True,tokenize=True,return_dict=True,return_tensors="pt",processor_kwargs={"fine_route":fine}).to(model.device,dtype=torch.bfloat16)
    x=prep()
    with torch.no_grad():
        try: fine=model.model.predict_fine_route(x["pixel_values"],x["pixel_attention_mask"])[0]
        except ValueError: fine=False  # the 2B model has no density router
        if fine: x=prep(True)
        kw={"fine_route":True} if fine else {}  # the model needs the same route flag as the processor
        y=model.generate(**x,max_new_tokens=16384,do_sample=False,**kw)
    return proc.decode(y[0,x["input_ids"].shape[1]:],skip_special_tokens=False).removesuffix(proc.tokenizer.eos_token)
mds=[]; t0=time.time()
for i in range(a,b+1):
    f=out/"doclang"/f"{pdf.stem}.p{i}.doclang"; img=doc[i-1].render(scale=2).to_pil().convert("RGB")
    if not f.exists():
        if model is None: load()
        t=time.time(); f.write_text(gen(img)); print("page",i,round(time.time()-t),"s",flush=True)
    dl=f.read_text()
    try:
        d=DocLangDocDeserializer().deserialize_str(dl); md=d.export_to_markdown()
        W,H=img.size; links=[]
        for k,pic in enumerate(d.pictures,1):
            bb=pic.prov[0].bbox; sx,sy=W/512,H/512
            box=(max(0,int(bb.l*sx)),max(0,int(bb.t*sy)),min(W,int(bb.r*sx)),min(H,int(bb.b*sy)))
            if box[2]>box[0] and box[3]>box[1]:
                name=f"p{i}_pic{k}.png"; img.crop(box).save(art/name); links.append(f"![figure]({art.name}/{name})")
            else: links.append("<!-- image: empty box -->")
        it=iter(links); md=re.sub(r"<!-- image -->",lambda m:next(it,"<!-- image -->"),md)
    except Exception as e: md=f"<!-- page {i}: DocLang parse failed: {e} -->"
    mds.append(md)
(out/f"{pdf.stem}.md").write_text("\n\n".join(mds))
print("done",round(time.time()-t0),"s",flush=True)
