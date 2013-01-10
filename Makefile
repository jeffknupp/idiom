all: clean
		python generate.py 2 writing_idiomatic_python
		python generate.py 3 writing_idiomatic_python
		./md2pdf --template=pandoc_default.latex --toc -N writing_idiomatic_python_2.md -o writing_idiomatic_python_2.latex 
		./md2pdf --template=pandoc_default.latex --toc -N writing_idiomatic_python_3.md -o writing_idiomatic_python_3.latex 
		latex writing_idiomatic_python_2.latex
		latex writing_idiomatic_python_3.latex
		makeindex writing_idiomatic_python_2.idx
		makeindex writing_idiomatic_python_3.idx
		pdflatex writing_idiomatic_python_2.latex
		pdflatex writing_idiomatic_python_3.latex

clean:
	rm -f writing_idiomatic_python*

PHONY := .clean
