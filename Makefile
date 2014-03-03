all: deploy

preface: clean
		./md2pdf preface.md -o preface.latex
		./md2pdf contributors.md -o contributors.latex
markdown: preface
		python3 generate.py 2 writing_idiomatic_python
		python3 generate.py 3 writing_idiomatic_python
office: 
		./md2pdf -B preface.latex -A contributors.latex --latex-engine=xelatex --template=pandoc_default.latex --toc -N writing_idiomatic_python_2.md -o writing_idiomatic_python_2.docx 
		./md2pdf -B preface.latex -A contributors.latex --latex-engine=xelatex --template=pandoc_default.latex --toc -N writing_idiomatic_python_3.md -o writing_idiomatic_python_3.docx 
pdf: markdown
		./md2pdf -B preface.latex -A contributors.latex --latex-engine=xelatex --template=pandoc_default.latex --toc -N writing_idiomatic_python_2.md -o writing_idiomatic_python_2.latex 
		./md2pdf -B preface.latex -A contributors.latex --latex-engine=xelatex --template=pandoc_default.latex --toc -N writing_idiomatic_python_3.md -o writing_idiomatic_python_3.latex 
		xelatex writing_idiomatic_python_2.latex #1>/dev/null
		xelatex writing_idiomatic_python_3.latex 1>/dev/null
		makeindex writing_idiomatic_python_2.idx 2>/dev/null
		makeindex writing_idiomatic_python_3.idx 2>/dev/null
		xelatex writing_idiomatic_python_2.latex 1>/dev/null
		xelatex writing_idiomatic_python_3.latex 1>/dev/null

epub: markdown
		pandoc --toc -N -S --epub-metadata=metadata.xml --epub-cover-image=python2.jpg preface.md writing_idiomatic_python_2.md contributors.md -o ~/deploy_files/writing_idiomatic_python_2.epub 
		pandoc --toc -N -S --epub-metadata=metadata.xml --epub-cover-image=python3.jpg preface.md writing_idiomatic_python_3.md contributors.md -o ~/deploy_files/writing_idiomatic_python_3.epub 
mobi: epub
		ebook-convert ~/deploy_files/writing_idiomatic_python_2.epub ~/deploy_files/writing_idiomatic_python_2.mobi
		ebook-convert ~/deploy_files/writing_idiomatic_python_3.epub ~/deploy_files/writing_idiomatic_python_3.mobi
deploy: mobi pdf deploy-office
		cp writing_idiomatic_python_2.pdf ~/deploy_files/WritingIdiomaticPython2.pdf
		cp writing_idiomatic_python_3.pdf ~/deploy_files/WritingIdiomaticPython3.pdf
		cp ./python2.jpg ~/deploy_files/WritingIdiomaticPython2_frontcover.jpg
		cp writing_idiomatic_python_3.pdf ~/deploy_files/WritingIdiomaticPython3.pdf
		cp ./python3.jpg ~/deploy_files/WritingIdiomaticPython3_frontcover.jpg
		mv writing_idiomatic_python_2.pdf ~/deploy_files/
		mv writing_idiomatic_python_3.pdf ~/deploy_files/
		cp ~/deploy_files/writing_idiomatic_python_2.epub ~/deploy_files/WritingIdiomaticPython2.epub
		cp ~/deploy_files/writing_idiomatic_python_3.epub ~/deploy_files/WritingIdiomaticPython3.epub
deploy-office: office
		cp writing_idiomatic_python_2.docx ~/deploy_files
		cp writing_idiomatic_python_3.docx ~/deploy_files

clean:
	rm -f writing_idiomatic_python*
	rm -f preface.latex contributors.latex

PHONY := .clean
