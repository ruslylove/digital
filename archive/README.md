# Archive

Figure files that no slide, textbook chapter or `digital_n_micro` page referred to when the
figures were reorganised. They are outside `public/`, so they are not deployed.
`rename_map.tsv` lists the old and new path of every file that was renamed.

## Where figures live now

- `tex/<lecture>/<name>.tex` : TikZ sources (`tex/build_svg.sh <name>` builds the SVG)
- `public/figures/<lecture>/<name>.svg` : generated and drawn figures
- `public/photos/<lecture>/<name>.jpg|png` : photos and screenshots
- `textbook/figbook/<name>.tex` : book-only layouts that replace the source of the same name
