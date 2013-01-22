all: clean
		python generate.py 2 writing_idiomatic_python
		python generate.py 3 writing_idiomatic_python
		./md2pdf --template=pandoc_default.latex --latex-engine=xelatex --toc -N -S writing_idiomatic_python_2.md -o writing_idiomatic_python_2.latex 
		./md2pdf --template=pandoc_default.latex --latex-engine=xelatex --toc -N -S writing_idiomatic_python_3.md -o writing_idiomatic_python_3.latex 
		xelatex writing_idiomatic_python_2.latex 1>/dev/null
		xelatex writing_idiomatic_python_3.latex 1>/dev/null
		makeindex writing_idiomatic_python_2.idx 1>/dev/null
		makeindex writing_idiomatic_python_3.idx 1>/dev/null
		xelatex writing_idiomatic_python_2.latex 1>/dev/null
		xelatex writing_idiomatic_python_3.latex 1>/dev/null

clean:
	rm -f writing_idiomatic_python*

PHONY := .clean
