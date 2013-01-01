all: clean
		python generate.py 2 writing_idiomatic_python_2.md
		python generate.py 3 writing_idiomatic_python_3.md

clean:
	rm -f writing_idiomatic_python.*

PHONY := .clean
