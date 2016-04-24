"""
Use ``__main__.py`` to run packages as scripts
Most know that an `__init__.py` file is required to turn a directory into a package. How, though, are we able to invoke
some Python packages as if they were modules using the `-m` flag (for example `$ python -m pydoc`). And if one has a
directory full of Python files (or a `.zip` file of Python files) that aren't a package, how can you invoke that code directly? 

The answer is the
little known `__main__.py` file. This file is only invoked when the `-m` flag is passed to the interpreter (in which
case `<package>.__main__` is executed as the main module) or when a directory or zipfile is passed as an argument to the
interpreter. It's certainly not something you'll use very often, but it's nonetheless useful to know.
"""
