#!/bin/bash
# Convert every datasheets/<vendor>/*.pdf that has no .md yet. Several copies may run at once.
# Env: DS (datasheets dir, default: parent of this script), SANDBOX (work dir, default /tmp/docling-sandbox,
#      holds venv/ with docling, pypdf, pypdfium2, cryptography), THREADS (default: all cores; with several copies use cores divided by copies).
DS=${DS:-$(cd "$(dirname "$0")/.." && pwd)}; SB=${SANDBOX:-/tmp/docling-sandbox}; TH=${THREADS:-$(nproc)}; NUMA=""; command -v numactl >/dev/null && NUMA="numactl --interleave=all"
cd "$SB" && mkdir -p claim pdf out final || exit 1
for f in $(find "$DS" -mindepth 2 -maxdepth 2 -iname '*.pdf' -printf '%s %p\n' | sort -n | cut -d' ' -f2); do
  n=$(basename "$f" | sed 's/\.[pP][dD][fF]$//'); v=$(basename "$(dirname "$f")")
  [ -e "$DS/$v/$n.md" ] && continue
  mkdir "claim/$v-$n" 2>/dev/null || continue
  cp -n "$f" "pdf/$n.pdf"
  OMP_NUM_THREADS=$TH $NUMA venv/bin/python -I "$DS/tools/run_std.py" "pdf/$n.pdf" "out/$v" >> batch.log 2>&1 \
   && venv/bin/python -I "$DS/tools/finalize.py" "pdf/$n.pdf" "out/$v/$n.md" "$SB/final" "$v" >> final.log 2>&1 \
   && venv/bin/python -I "$DS/tools/patch_counts.py" "pdf/$n.pdf" "final/$v/$n.md" >> final.log 2>&1 \
   && [ ! -e "$DS/$v/$n.md" ] && cp -rn "final/$v/$n.md" "final/$v/${n}_artifacts" "$DS/$v/"
done
