"""
Get to know ``PyPI`` (the Python Package Index)
If Python's standard library doesn't have a package relevant to your
particular problem, the chances are good that [PyPI](http://pypi.python.org)
does. As of this writing, there are over **27,000** packages maintained in
the index.  If you're looking to accomplish a particular task and can't find
a relevant package in PyPI, chances are it doesn't exist.

The index is fully searchable and contains both Python 2 and Python 3 based
packages. Of course, not all packages are created equal (or equally
maintained), so be sure to check when the package was last updated. A package
with documentation hosted externally on a site like
[ReadTheDocs](http://www.readthedocs.org) is a good sign, as is one for which
the source is available on a site like [GitHub](http://www.github.com) or
[Bitbucket](http://www.bitbucket.org).

Now that you found a promising looking package, how do you install it? By far
the most popular tool to manage third party packages is
[pip](http://www.pip-installer.org). A simple `pip install <package name>`
will download the latest version of the package and install it in your
`site-packages` directory. If you need the bleeding edge version of a package,
`pip` is also capable of installing directly from a DVCS like `git` or
`mercurial`.

If you create a package that seems generally useful, strongly consider giving
back to the Python community by publishing it to PyPI. Doing so is a
straightforward process, and future developers will (hopefully) thank you.
"""
