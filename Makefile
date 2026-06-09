TEXFILES := $(shell find templates -name '*.tex')
PDFS     := $(TEXFILES:.tex=.pdf)

.PHONY: all clean

all: $(PDFS)

# -cd: change to the .tex file's directory before compiling so that relative
# paths (e.g. references.bib) resolve correctly and output lands alongside source.
%.pdf: %.tex
	latexmk -pdf -interaction=nonstopmode -cd $<

clean:
	find templates \( \
		-name '*.aux' -o -name '*.log'          -o -name '*.out'          \
		-o -name '*.toc' -o -name '*.fls'       -o -name '*.fdb_latexmk'  \
		-o -name '*.synctex.gz'                 -o -name '*.bbl'          \
		-o -name '*.bcf' -o -name '*.blg'       -o -name '*.run.xml'      \
		-o -name '*.nav' -o -name '*.snm'       -o -name '*.vrb'          \
		-o -name '*.pdf' \
	\) -delete
