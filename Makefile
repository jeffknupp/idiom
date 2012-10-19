all:
	PYTHONWARNINGS=all nosetests-3.4 -s -m 'generate.py' --with-doctest --with-coverage --cover-erase --all-modules --doctest-options=+ELLIPSIS && \
				   python3 generate.py writing_idiomatic_python.md
