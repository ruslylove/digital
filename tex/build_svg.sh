#!/usr/bin/env bash
# Build slide figures: tex/<lecture>/<name>.tex -> public/figures/<lecture>/<name>.svg
# Usage: tex/build_svg.sh l07_4bit_up_down_counter [more names or globs...]
#        tex/build_svg.sh --all
# LaTeX by-products stay in tex/.build/ (ignored by git).
set -u
cd "$(dirname "$0")"
export LIBGS="${LIBGS:-/opt/homebrew/lib/libgs.dylib}"
[ $# -gt 0 ] || { sed -n '2,5p' "$(basename "$0")"; exit 1; }
[ "$1" = "--all" ] && set -- '*'
status=0
for pat in "$@"; do
  found=0
  for f in */$pat.tex; do
    [ -f "$f" ] || continue
    found=1
    dir=${f%/*}; name=$(basename "$f" .tex)
    out=".build/$name"; mkdir -p "$out" "../public/figures/$dir"
    if TEXINPUTS="$dir:" latex -interaction=nonstopmode -halt-on-error -output-directory="$out" "$f" >"$out/build.log" 2>&1 \
       && dvisvgm --no-fonts --bbox=papersize "$out/$name.dvi" -o "../public/figures/$dir/$name.svg" >>"$out/build.log" 2>&1; then
      echo "ok      $dir/$name.svg"
    else
      echo "FAILED  $f (see tex/$out/build.log)"; status=1
    fi
  done
  [ $found = 1 ] || { echo "no source matches: $pat"; status=1; }
done
exit $status
