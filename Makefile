bachelor:
	xelatex sample-bachelor.tex
	-bibtex  sample-bachelor.aux
	xelatex sample-bachelor.tex
	xelatex sample-bachelor.tex
clean:
	python3 -c "from pathlib import Path; [p.unlink() for p in Path('.').rglob('*.aux') if p.is_file()]"
	rm -rf *.lof *.log *.lot *.out *.toc *.bbl *.blg *.thm *.synctex.gz
depclean: clean
	rm -rf *.pdf
