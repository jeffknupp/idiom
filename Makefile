all: clean
	PYTHONWARNINGS=all nosetests-3.4 -s -I 'generate.py' -I 'fix_*' -I '__main__.py' -I 'find_pattern.py' --with-doctest --with-coverage --cover-erase --all-modules --doctest-options=+ELLIPSIS && \
				   python3.4 generate.py writing_idiomatic_python.md

clean:
	rm -f writing_idiomatic_python.*

PHONY := .clean
