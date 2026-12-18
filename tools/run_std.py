import sys,time
from pathlib import Path
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling_core.types.doc import ImageRefMode
pdf,out=Path(sys.argv[1]),Path(sys.argv[2])
o=PdfPipelineOptions(do_ocr=False,do_table_structure=True,generate_picture_images=True,images_scale=2.0)
c=DocumentConverter(format_options={InputFormat.PDF:PdfFormatOption(pipeline_options=o)})
t=time.time(); r=c.convert(pdf); out.mkdir(parents=True,exist_ok=True)
r.document.save_as_markdown(out/(pdf.stem+".md"),image_mode=ImageRefMode.REFERENCED)
(out/(pdf.stem+".json")).write_text(r.document.model_dump_json())
d=r.document;print("done",pdf.name,round(time.time()-t),"s pages",len(d.pages),"texts",len(d.texts),"tables",len(d.tables),"pics",len(d.pictures),flush=True)
