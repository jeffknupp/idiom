all:
	PYTHONWARNINGS=all nosetests-3.4 -s -I 'generate.py' --with-doctest --with-coverage --cover-erase --all-modules --doctest-options=+ELLIPSIS && \
				   python3 generate.py writing_idiomatic_python.md && \
				pandoc --latex-engine=xelatex --template=/home/a823222/tools/install_rhel6/share/pandoc-1.9.4.2/templates/default.latex --no-highlight writing_idiomatic_python.md -o ~/writing_idiomatic_python.pdf
