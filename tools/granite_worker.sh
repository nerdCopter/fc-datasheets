#!/bin/bash
# Convert every datasheets/<vendor>/*.pdf with Granite-Docling v2 (resumable; several copies may run at once).
# Env: DS (datasheets dir, default: parent of this script), SANDBOX (default /tmp/docling-sandbox),
#      ONLY_MISSING (set: skip a PDF that already has a .md, so accurate existing results are kept),
#      GRANITE_REPO (default ibm-granite/granite-docling-v2-500m), THREADS (default: all cores; with several copies use cores divided by copies).
# A file is installed only when it passes the count-aware gate; otherwise the existing .md stays.
DS=${DS:-$(cd "$(dirname "$0")/.." && pwd)}; SB=${SANDBOX:-/tmp/docling-sandbox}; TH=${THREADS:-$(nproc)}; NUMA=""; command -v numactl >/dev/null && NUMA="numactl --interleave=all"
REPO=${GRANITE_REPO:-ibm-granite/granite-docling-v2-500m}; TAG="Granite-Docling v2 500M"
cd "$SB" && mkdir -p claim-g pdf granite || exit 1
for f in $(find "$DS" -mindepth 2 -maxdepth 2 -iname '*.pdf' -printf '%s %p\n' | sort -n | cut -d' ' -f2); do
  n=$(basename "$f" | sed 's/\.[pP][dD][fF]$//'); v=$(basename "$(dirname "$f")")
  grep -qs "$TAG" "$DS/$v/$n.md" && continue
  [ -n "$ONLY_MISSING" ] && [ -e "$DS/$v/$n.md" ] && continue
  mkdir "claim-g/$v-$n" 2>/dev/null || continue
  W="$SB/granite/$v"; mkdir -p "$W"; cp -n "$f" "pdf/$n.pdf"
  OMP_NUM_THREADS=$TH $NUMA venv/bin/python -I "$DS/tools/run_granite.py" "$REPO" "pdf/$n.pdf" "$W" >> granite.log 2>&1 || { echo "FAIL convert $v/$n" >> granite_status.log; continue; }
  venv/bin/python -I "$DS/tools/finalize.py" "pdf/$n.pdf" "$W/$n.md" "$SB/gfinal" "$v" >> granite_final.log 2>&1
  M="$SB/gfinal/$v/$n.md"; [ -e "$M" ] || { echo "FAIL finalize $v/$n" >> granite_status.log; continue; }
  sed -i "s/Main text: Docling standard pipeline (layout, tables)/Main text: $TAG (DocLang, docling-core)/" "$M"
  venv/bin/python -I "$DS/tools/patch_counts.py" "pdf/$n.pdf" "$M" >> granite_final.log 2>&1
  G="$SB/gate/$v"; mkdir -p "$G"; cp -f "pdf/$n.pdf" "$G/"; cp -f "$M" "$G/"
  r=$(DS="$SB/gate" venv/bin/python -W ignore -I "$DS/tools/mgate.py" "$G/$n.pdf" 2>/dev/null | awk '{print $1}')
  if [ "$r" = "100.00%" ]; then cp -f "$M" "$DS/$v/$n.md" && cp -rn "$SB/gfinal/$v/${n}_artifacts" "$DS/$v/" 2>/dev/null; echo "OK $v/$n" >> granite_status.log
  else echo "GATE $r $v/$n" >> granite_status.log; fi
done
echo WORKERDONE >> granite_status.log
