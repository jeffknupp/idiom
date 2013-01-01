all: clean
	PYTHONWARNINGS=all coverage -x `which py.test-2.7` -v && \
				   python generate.py writing_idiomatic_python.md

clean:
	rm -f writing_idiomatic_python.*

PHONY := .clean
