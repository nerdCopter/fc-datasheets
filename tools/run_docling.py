import sys,time,os
from pathlib import Path
from docling.datamodel import vlm_model_specs as v
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import VlmPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.pipeline.vlm_pipeline import VlmPipeline
from docling_core.types.doc import ImageRefMode
repo,pdf,out=sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3])
spec=v.GRANITEDOCLING_TRANSFORMERS.model_copy(update={"repo_id":repo})
opt=VlmPipelineOptions(vlm_options=spec,generate_page_images=True)
conv=DocumentConverter(format_options={InputFormat.PDF:PdfFormatOption(pipeline_cls=VlmPipeline,pipeline_options=opt)})
t=time.time()
r=conv.convert(pdf)
out.mkdir(parents=True,exist_ok=True)
md=out/(pdf.stem+".md")
r.document.save_as_markdown(md,image_mode=ImageRefMode.REFERENCED)
(out/(pdf.stem+".json")).write_text(r.document.model_dump_json())
print("done",pdf.name,round(time.time()-t),"s",md.stat().st_size,flush=True)
