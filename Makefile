all: clean
	PYTHONWARNINGS=all nosetests -s -I 'generate.py' -I 'fix_*' -I '__main__.py' -I 'setup.py' -I 'find_pattern.py' --with-doctest --with-coverage --cover-erase --all-modules --doctest-options=+ELLIPSIS && \
				   python generate.py writing_idiomatic_python.md

clean:
	rm -f writing_idiomatic_python.*

PHONY := .clean
