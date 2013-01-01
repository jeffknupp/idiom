all: clean
		python generate.py 2 writing_idiomatic_python
		python generate.py 3 writing_idiomatic_python
		# ../pandoc-templates/md2pdf writing_idiomatic_python_2.md --toc --chapters -o ~/writing_idiomatic_python_2.pdf

clean:
	rm -f writing_idiomatic_python.*

PHONY := .clean
