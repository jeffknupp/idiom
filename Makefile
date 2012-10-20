all:
	PYTHONWARNINGS=all nosetests-3.4 -s -I 'generate.py' --with-doctest --with-coverage --cover-erase --all-modules --doctest-options=+ELLIPSIS && \
				   python3.4 generate.py writing_idiomatic_python.md && \
				pandoc --latex-engine=xelatex writing_idiomatic_python.md -o ~/writing_idiomatic_python.pdf
