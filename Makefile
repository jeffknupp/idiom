all: deploy

preface: clean
		./md2pdf preface.md -o preface.latex
		./md2pdf contributors.md -o contributors.latex
markdown: preface
		python3 generate.py 2 writing_idiomatic_python
		python3 generate.py 3 writing_idiomatic_python
html: markdown
		pandoc preface.md -o preface.html
		pandoc contributors.md -o contributors.html
		pandoc -B preface.html -A contributors.html --no-highlight writing_idiomatic_python_2.md -t html5 -o writing_idiomatic_python_2.html 
		pandoc -B preface.html -A contributors.html --no-highlight writing_idiomatic_python_3.md -t html5 -o writing_idiomatic_python_3.html 
pdf: markdown
		./md2pdf -B preface.latex -A contributors.latex --pdf-engine=xelatex --template=pandoc_default.latex --toc -N writing_idiomatic_python_2.md -o writing_idiomatic_python_2.latex 
		./md2pdf -B preface.latex -A contributors.latex --pdf-engine=xelatex --template=pandoc_default.latex --toc -N writing_idiomatic_python_3.md -o writing_idiomatic_python_3.latex 
		xelatex writing_idiomatic_python_2.latex #1>/dev/null
		xelatex writing_idiomatic_python_3.latex #1>/dev/null
		makeindex writing_idiomatic_python_2.idx #2>/dev/null
		makeindex writing_idiomatic_python_3.idx #2>/dev/null
		xelatex writing_idiomatic_python_2.latex #1>/dev/null
		xelatex writing_idiomatic_python_3.latex #1>/dev/null

epub: markdown
		pandoc --toc -N --epub-metadata=metadata.xml --epub-cover-image=python2.jpg preface.md writing_idiomatic_python_2.md contributors.md -t epub+smart -o ./output/writing_idiomatic_python_2.epub
		pandoc --toc -N --epub-metadata=metadata.xml --epub-cover-image=python3.png preface.md writing_idiomatic_python_3.md contributors.md -t epub+smart -o ./output/writing_idiomatic_python_3.epub
mobi: epub
		ebook-convert ./output/writing_idiomatic_python_2.epub ./output/writing_idiomatic_python_2.mobi
		ebook-convert ./output/writing_idiomatic_python_3.epub ./output/writing_idiomatic_python_3.mobi
deploy: mobi pdf html
		cp writing_idiomatic_python_2.pdf ./output/WritingIdiomaticPython2.pdf
		cp writing_idiomatic_python_3.pdf ./output/WritingIdiomaticPython3.pdf
		cp ./python2.jpg ./output/WritingIdiomaticPython2_frontcover.jpg
		cp writing_idiomatic_python_3.pdf ./output/WritingIdiomaticPython3.pdf
		cp ./python3.png ./output/WritingIdiomaticPython3_frontcover.png
		mv writing_idiomatic_python_2.pdf ./output/
		mv writing_idiomatic_python_3.pdf ./output/
		cp ./output/writing_idiomatic_python_2.epub ./output/WritingIdiomaticPython2.epub
		cp ./output/writing_idiomatic_python_3.epub ./output/WritingIdiomaticPython3.epub
		cp writing_idiomatic_python_2.html ./output
		cp writing_idiomatic_python_3.html ./output

clean:
	rm -f writing_idiomatic_python*
	rm -f preface.latex contributors.latex
	rm -rf *.html
	find . -name "__pycache__" | xargs rm -rf
	find . -name "*.pyc" -exec rm {} \;

PHONY := .clean
