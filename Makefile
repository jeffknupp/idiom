all: clean
		./md2pdf preface.md -o preface.latex
		./md2pdf contributors.md -o contributors.latex
		python generate.py 2 writing_idiomatic_python
		python generate.py 3 writing_idiomatic_python
		./md2pdf -B preface.latex -A contributors.latex --template=pandoc_default.latex --latex-engine=xelatex --toc -N writing_idiomatic_python_2.md -o writing_idiomatic_python_2.latex 
		./md2pdf -B preface.latex -A contributors.latex --template=pandoc_default.latex --latex-engine=xelatex --toc -N writing_idiomatic_python_3.md -o writing_idiomatic_python_3.latex 
		xelatex writing_idiomatic_python_2.latex 1>/dev/null
		xelatex writing_idiomatic_python_3.latex 1>/dev/null
		makeindex writing_idiomatic_python_2.idx 1>/dev/null
		makeindex writing_idiomatic_python_3.idx 1>/dev/null
		xelatex writing_idiomatic_python_2.latex 1>/dev/null
		xelatex writing_idiomatic_python_3.latex 1>/dev/null
		cp writing_idiomatic_python_2.pdf ~/deploy_files/full_size/WritingIdiomaticPython2.pdf
		cp writing_idiomatic_python_3.pdf ~/deploy_files/full_size/WritingIdiomaticPython3.pdf
		cp ./python2.jpg ~/deploy_files/full_size/WritingIdiomaticPython2_frontcover.jpg
		cp writing_idiomatic_python_3.pdf ~/deploy_files/full_size/WritingIdiomaticPython3.pdf
		cp ./python3.jpg ~/deploy_files/full_size/WritingIdiomaticPython3_frontcover.jpg
		mv writing_idiomatic_python_2.pdf ~/deploy_files/full_size
		mv writing_idiomatic_python_3.pdf ~/deploy_files/full_size

clean:
	rm -f writing_idiomatic_python*
	rm preface.latex contributors.latex

PHONY := .clean
