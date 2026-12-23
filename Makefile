CXXFLAGS = -O3 -std=c++17 -Wall -Wextra -pedantic
CFLAGS = -O3 -std=c11 -Wall -Wextra -pedantic
ifeq ($(shell uname -s),Darwin)
CXXFLAGS += -isystem $(shell xcrun --show-sdk-path)/usr/include/c++/v1
endif
PYTHON ?= python3
.PHONY: all paper quick check experiment
all: quick paper
paper: output/pdf/ulam.pdf
output/pdf/ulam.pdf: ulam.tex bounds.tex
	mkdir -p tmp/pdfs output/pdf
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs ulam.tex
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs ulam.tex
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs ulam.tex
	cp tmp/pdfs/ulam.pdf $@
tmp:
	mkdir -p tmp
tmp/scan: scan.cpp | tmp
	$(CXX) $(CXXFLAGS) $< -o $@
tmp/verify: verify.c | tmp
	$(CC) $(CFLAGS) $< -o $@
quick: tmp/scan tmp/verify
	tmp/scan 1000000 65537 > tmp/scan-small.txt
	tmp/verify 1000000 > tmp/verify-small.txt
	head -n 7 checkpoints.txt > tmp/reference-small.txt
	diff -u tmp/reference-small.txt tmp/scan-small.txt
	diff -u tmp/reference-small.txt tmp/verify-small.txt
check: tmp/scan tmp/verify
	tmp/scan 1000000000 > tmp/scan.txt
	diff -u checkpoints.txt tmp/scan.txt
	tmp/verify 1000000000 > tmp/verify.txt
	diff -u checkpoints.txt tmp/verify.txt
experiment: | tmp
	$(PYTHON) experiment.py > tmp/experiment.txt
	diff -u experiment.txt tmp/experiment.txt

.PHONY: continuation check-local
continuation: output/pdf/continuation.pdf
output/pdf/continuation.pdf: continuation.tex clusters.tex certificates.tex recurrence.tex anchors.tex wheel.tex comparison.tex scarcity.tex
	mkdir -p tmp/pdfs output/pdf
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs continuation.tex
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs continuation.tex
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs continuation.tex
	cp tmp/pdfs/continuation.pdf $@
tmp/certificates: certificates.cpp | tmp
	$(CXX) $(CXXFLAGS) $< -o $@
tmp/measure: measure.cpp | tmp
	$(CXX) $(CXXFLAGS) $< -o $@
tmp/covercheck: covercheck.c | tmp
	$(CC) $(CFLAGS) $< -o $@
check-local: tmp/certificates tmp/measure tmp/covercheck
	tmp/certificates > tmp/certificates.txt
	diff -u certificates.txt tmp/certificates.txt
	tmp/covercheck > tmp/covercheck.txt
	diff -u covercheck.txt tmp/covercheck.txt
	tmp/measure > tmp/measure.txt
	diff -u measure.txt tmp/measure.txt
	$(PYTHON) smallcheck.py > tmp/smallcheck.txt
	diff -u smallcheck.txt tmp/smallcheck.txt

.PHONY: third check-third
third: output/pdf/third.pdf
output/pdf/third.pdf: third.tex tuples.tex polynomial.tex obstruction.tex dynamic.tex rigidity.tex dense.tex
	mkdir -p tmp/pdfs output/pdf
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs third.tex
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs third.tex
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs third.tex
	cp tmp/pdfs/third.pdf $@
check-third: | tmp
	$(PYTHON) lifetimes.py > tmp/lifetimes.txt
	diff -u lifetimes.txt tmp/lifetimes.txt
