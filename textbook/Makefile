# Build the textbook:   make           (figures + book)
#                       make book      (book only, figures already built)
#                       make figures   (re-compile TikZ figures from ../tex)
#                       make clean
BOOK = main
OUT  = Digital_Circuits_and_Microprocessor_Fundamentals.pdf

all: figures book

figures:
	./build_figures.sh

book:
	mkdir -p build/frontmatter build/chapters build/backmatter
	latexmk -xelatex $(BOOK).tex
	# compress (300 dpi images) so the published PDF stays below 10 MB
	gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dPDFSETTINGS=/printer -dCompatibilityLevel=1.7 \
	   -dDetectDuplicateImages=true -sOutputFile=$(OUT) build/$(BOOK).pdf

clean:
	latexmk -C $(BOOK).tex
	rm -rf build

.PHONY: all figures book clean
