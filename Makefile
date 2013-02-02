all: clean
		./md2pdf preface.md -o preface.latex
		./md2pdf contributors.md -o contributors.latex
		python generate.py 2 writing_idiomatic_python
		python generate.py 3 writing_idiomatic_python
		./md2pdf -B preface.latex -A contributors.latex --template=pandoc_default.latex --latex-engine=xelatex --toc -N writing_idiomatic_python_2.md -o writing_idiomatic_python_2.latex 
		./md2pdf -B preface.latex -A contributors.latex --template=pandoc_default.latex --latex-engine=xelatex --toc -N writing_idiomatic_python_3.md -o writing_idiomatic_python_3.latex 
		pandoc -B preface.md -A contributors.md --toc -N -S --epub-metadata=metadata.xml --epub-cover-image=python2.jpg writing_idiomatic_python_2.md -o ~/deploy_files/writing_idiomatic_python_2.epub 
		pandoc -B preface.md -A contributors.md --toc -N -S --epub-metadata=metadata.xml --epub-cover-image=python3.jpg writing_idiomatic_python_3.md -o ~/deploy_files/writing_idiomatic_python_3.epub 
		~/tools/kindlegen/kindlegen -gif ~/deploy_files/writing_idiomatic_python_2.epub -o writing_idiomatic_python_2.mobi
		~/tools/kindlegen/kindlegen -gif ~/deploy_files/writing_idiomatic_python_3.epub -o writing_idiomatic_python_3.mobi
		xelatex writing_idiomatic_python_2.latex #1>/dev/null
		xelatex writing_idiomatic_python_3.latex 1>/dev/null
		makeindex writing_idiomatic_python_2.idx 1>/dev/null
		makeindex writing_idiomatic_python_3.idx 1>/dev/null
		xelatex writing_idiomatic_python_2.latex 1>/dev/null
		xelatex writing_idiomatic_python_3.latex 1>/dev/null
		cp writing_idiomatic_python_2.pdf ~/deploy_files/WritingIdiomaticPython2.pdf
		cp writing_idiomatic_python_3.pdf ~/deploy_files/WritingIdiomaticPython3.pdf
		cp ./python2.jpg ~/deploy_files/WritingIdiomaticPython2_frontcover.jpg
		cp writing_idiomatic_python_3.pdf ~/deploy_files/WritingIdiomaticPython3.pdf
		cp ./python3.jpg ~/deploy_files/WritingIdiomaticPython3_frontcover.jpg
		mv writing_idiomatic_python_2.pdf ~/deploy_files/
		mv writing_idiomatic_python_3.pdf ~/deploy_files/
		cp ~/deploy_files/writing_idiomatic_python_2.epub ~/deploy_files/WritingIdiomaticPython2.epub
		cp ~/deploy_files/writing_idiomatic_python_3.epub ~/deploy_files/WritingIdiomaticPython3.epub

clean:
	rm -f writing_idiomatic_python*
	rm preface.latex contributors.latex

PHONY := .clean
