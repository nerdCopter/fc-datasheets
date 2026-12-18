# Converting vendor PDFs to checked Markdown

Rules, tools and steps for turning a PDF (datasheet, specification sheet, reference or user manual, errata sheet, application note, protocol description) into a Markdown file that passes a recall gate. For people and for AI agents. [`README.md`](README.md) states the purpose and lists the results. `<repo>` below is the root of this repository.

## Scope: products covered

Parts that flight-controller firmware targets: MCUs, IMUs, magnetometers, barometers, GPS receivers, radio transceivers, flash chips, OSD and LED chips, rangefinders. One folder per vendor. [`README.md`](README.md) (Contents) lists every document; [`DATASHEET-LIST.md`](DATASHEET-LIST.md) gives the source of each and what could not be retrieved.

## Rules

1. R1 **Docling is mandatory.** Every conversion method in R2 is a Docling method. A document whose main text came from another tool is not accepted.
2. R2 **Method cascade: run the cheapest method first and the slowest last.** A later method picks up only what an earlier one failed to convert. Failed means incomplete: a missing `.md`, a file that misses any gate, and any page or section that is missing, empty or short of its text-layer words. A result that already passes every gate is kept; never re-convert it with a slower method.

   | Order | Method | Cost per page, on a many-core CPU | Use |
   |---|---|---|---|
   | 1 | Docling standard pipeline (`tools/run_std.py`): layout model `docling-project/docling-layout-heron` plus TableFormer, on the PDF text layer | seconds | default for every PDF that has a text layer |
   | 2 | Granite-Docling v2 500M (`tools/run_granite.py`, `ibm-granite/granite-docling-v2-500m`): page image to DocLang, then `docling-core` to Markdown | about one minute | a file or pages that method 1 cannot pass; scanned PDFs |
   | 3 | Granite-Docling v2 2B (`ibm-granite/granite-docling-v2-2b`, same script) | about four times method 2 | pages that method 2 cannot pass |
   | always | OCR for pages with no text layer (R4); `tools/patch_counts.py` for count shortfalls | small | last step of every method |

   A scanned PDF has no text layer, so start at method 2.
3. R3 **Page-level pickup.** The Granite methods keep one DocLang file per page, so a failed page can be redone alone with the next method. The standard pipeline has no page markers, so its pickup is file-level. The v2 models need the `<doclang>` prompt and the DocLang reader; the older DocTags prompt gives near-empty output.
4. R4 **OCR.** Docling has its own OCR (`do_ocr=True`; with `force_full_page_ocr` it reads an image-only page). The standard-pipeline run uses `do_ocr=False`, because most sources have a text layer. `tools/finalize.py` reads the pages that have no text layer with a vision model served by an Ollama-compatible endpoint (default model `glm-ocr`, prompt `Text Recognition:`, temperature 0). That backend is optional: the Granite route reads such pages with the model itself.
5. R5 **Done** means every method needed has run and every PDF has a `.md` that passes all gates (step 8). A file with no `.md`, or one that fails a gate, is unfinished; report it as unfinished. Never call a conversion "exact".
6. R6 The PDF is the only lossless source. Never edit or delete it. Add files; do not erase them.
7. R7 Prefer scripts to manual work. Every step below is a script or one command.

## Requirements

| Component | Version | Needed | Use |
|---|---|---|---|
| Python and `uv` | 3.12 (3.13 has no wheel for a Docling dependency) | required | sandbox environment |
| `docling`, `docling-core`, `docling-ibm-models`, `docling-parse` | tested with 2.157.0, 2.110.0, 4.0.5, 7.29.0 | required | all conversion methods |
| `transformers`, `torch`, `torchvision` (CPU build) | `transformers` 5.23 or newer | required | model runtime for the Granite methods |
| `pypdf` (with `cryptography`) | current | required | text-layer reference for the gates, supplements, page counts, encrypted PDFs |
| `pypdfium2` | current | required | renders a page to an image |
| Ollama-compatible server with a `glm-ocr` model | any | optional | OCR in `tools/finalize.py` |
| `numactl` | any | optional | `--interleave=all` on multi-socket hosts; the workers skip it when absent |
| `curl`; Node 22 and Chrome with Xvfb, or Playwright with Chromium | current | optional | downloading PDFs |

Hardware: CPU only; a GPU is not needed. Install no system packages: `tools/setup_sandbox.sh` builds everything in one directory.

## Tools

| Tool | Purpose | Arguments and environment |
|---|---|---|
| `tools/setup_sandbox.sh` | build the Python sandbox, print `sandbox ok` | `SANDBOX` (default `/tmp/docling-sandbox`) |
| `tools/get_pdf.mjs` | download PDFs through headless Chromium (Playwright) | `<out-dir> <referer-page-url> "<pdf-url>\|<file-name>"` |
| `tools/fetch_vendor_pdf.mjs` | download PDFs through a real Chrome, visible or on a virtual display | `links`, `anchors` and `get` commands; header comment has usage; `CHROME`, `XVFB_DISPLAY`, `TMPDIR` |
| `tools/run_std.py` | method 1: Docling standard pipeline | `<pdf> <outdir>` |
| `tools/run_granite.py` | methods 2 and 3: Granite-Docling | `<repo_id> <pdf> <outdir> [first last]` |
| `tools/finalize.py` | supplements, OCR pages, image links, set-level gate line | `<pdf> <md> <outroot> <vendor>`; `OCR_URL` (default `http://127.0.0.1:11434/api/generate`), `OCR_MODEL` (default `glm-ocr:latest`) |
| `tools/patch_counts.py` | close count shortfalls | `<pdf> <md>` |
| `tools/mgate.py` | count-aware recall gate | `DS=<repo> python -I tools/mgate.py <pdf>...` |
| `tools/convert_worker.sh` | batch, method 1: every PDF with no `.md` | `DS`, `SANDBOX`, `THREADS` |
| `tools/granite_worker.sh` | batch, method 2: installs a `.md` only at 100% | `DS`, `SANDBOX`, `THREADS`, `ONLY_MISSING`, `GRANITE_REPO` |
| `tools/update_status.py` | add rows to `CONVERSION-STATUS.md` | `<repo>` |
| `tools/make_readme.py` | regenerate the generated block of `README.md` | `<repo>` |
| `tools/run_docling.py` | alternative Docling VLM pipeline; not part of the cascade | see the script |

`DS` defaults to the repository root. `THREADS` defaults to all cores; with several worker copies set it to cores divided by copies.

## Steps

### 1. Build the sandbox (once)

```
SANDBOX=/tmp/docling-sandbox tools/setup_sandbox.sh
```

Keep the sandbox outside the repository and outside any synced folder. The script creates a virtual environment with `uv` and installs the Python requirements.

### 2. Get the PDF

1. Prefer the vendor host. A distributor or mirror is allowed when the vendor blocks the host; mark mirrors in `DATASHEET-LIST.md`.
2. Try `curl -L` with a browser user agent first. If the vendor refuses it, use `tools/get_pdf.mjs` or `tools/fetch_vendor_pdf.mjs`.
3. Make one attempt per source. If a host fails, record the URL as not retrieved; do not guess URLs.

### 3. Check the download

A saved page that is really HTML is a failed download. Check that the file starts with `%PDF`, ends with `%%EOF`, opens with `pypdf`, and that the first-page text names the expected part. Use a file name without spaces.

### 4. Place it

`<repo>/<vendor>/<clean-name>.pdf`, one folder per vendor. Drop an exact duplicate (same SHA-256). For two revisions of one document, keep the one with the later content date and later changes in its revision history; the file date does not count.

### 5. Convert

Method 1, then method 2 or 3 only for what fails (R2).

`tools/run_granite.py <repo_id> <pdf> <outdir> [first last]` does, for each page:
1. Render the page with `pypdfium2` at 144 DPI (scale 2).
2. Run the model with the prompt `<doclang>` (`transformers`, bfloat16 on CPU, `max_new_tokens=16384`, greedy). For the 500M model, ask its density router whether the page is dense and, if so, prepare the input with `fine_route=True`. Decode with `skip_special_tokens=False`, because DocLang tags are special tokens.
3. Keep the raw DocLang per page in `<outdir>/doclang/`. A rerun reuses it, so a long run resumes.
4. Deserialize with `DocLangDocDeserializer` (`docling_core.transforms.deserializer.doclang`) and export Markdown.
5. Crop every picture from the page image (DocLang boxes use a 512 by 512 grid) to `<name>_artifacts/pN_picK.png` and link it in the Markdown.

`tools/run_std.py` runs the standard pipeline:

```python
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
o = PdfPipelineOptions(do_ocr=False, do_table_structure=True,
                       generate_picture_images=True, images_scale=2.0)
conv = DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=o)})
res = conv.convert(pdf)
res.document.save_as_markdown(out, image_mode=ImageRefMode.REFERENCED)
```

### 6. Finalize (`tools/finalize.py`)

For each file:
1. Rewrite image links to `<name>_artifacts/...` and strip `<![CDATA[` wrappers.
2. For each page, compare the `pypdf` text lines with the body. A line holding a word or number that the whole body lacks is appended as `### Supplement page N`.
3. For a page with fewer than 15 words and at least one image, render it and read it with the OCR model; append `### OCR page N`.
4. For a Granite-made file, the model already read that page: delete the `### OCR page N` block, run step 7, and keep the result only if the gates still pass. Keep the OCR block for a scanned PDF.
5. Print one JSON gate line: `tok_miss` and `num_miss` (set-level misses) must be 0.

### 7. Close count shortfalls (`tools/patch_counts.py <pdf> <md>`)

The set-level check cannot see a repeated word that Docling dropped (a repeated table cell or figure label). This step appends the text-layer lines whose words the Markdown still holds fewer times than the PDF, as `## Count supplement`. It skips page headers and footers (a line, digits masked, on at least 20% of pages). It is safe to re-run.

### 8. Gates

All three must hold:
1. `tok_miss` 0 and `num_miss` 0 (set level, step 6).
2. `DS=<repo> python -I tools/mgate.py <pdf>` shows 100.00% (count-aware recall).
3. Every `![..](..)` link in the `.md` points to an existing file in `<name>_artifacts/`.

A scanned PDF has no text layer, so recall cannot be measured: `mgate.py` reports 0.00% because the reference is empty. Install such a file by hand after checking that every page has text in the Markdown, and mark it "n/a (no text layer)" in `CONVERSION-STATUS.md`. The gates do not prove table layout, reading order, heading levels or figure content. Docling logs "N pdf cells matched neither a row nor a column band" for dropped table cells; their text is in the supplement blocks, outside the table.

### 9. Run a batch

`tools/convert_worker.sh` (method 1) converts every `<vendor>/*.pdf` that has no `.md`, runs steps 5 to 7 and copies the result in. `tools/granite_worker.sh` (method 2) converts every PDF whose `.md` does not yet say `Granite-Docling v2 500M`, and installs it only after the gate; set `ONLY_MISSING=1` to skip PDFs that already have a `.md`. A worker converts the smallest PDFs first and claims files by folder, so several copies do not collide.

### 10. Update the docs

1. `DATASHEET-LIST.md`: part, source host, mirror or vendor, revision, not-retrieved list.
2. `CONVERSION-STATUS.md`: one line per file with the gate result (`tools/update_status.py`).
3. `README.md`: run `python -I tools/make_readme.py <repo>` in the sandbox environment. It rewrites the generated block.

### 11. Check and publish

1. Search the new `.md` and docs for personal or machine-specific text, for example `rg -n '/home/|/media/|/Users/' <new files>`. None may remain.
2. Commit only `.md` files, docs and `tools/`. PDFs and figure PNGs are git-ignored. Commit and push only when the repository owner asks.
3. Vendor documents stay the property of their owners. Remove a file on request (`NOTICE.md`).

## Known limits

1. A converted file is word-and-number complete, not layout-verified. State this in any report.
2. Figures are raster crops. The PDF remains the lossless source.
3. OCR accuracy is not measured.
4. Some vendor hosts are unreachable from some networks. Save such a PDF by hand into its vendor folder, then run step 9.
