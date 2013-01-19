"""
Do not use `from foo` ``import *`` to import the contents of a module.
Considering the previous idiom, this one should be obvious. Using and
asterik in an import (as in `from foo import *`) is an easy way to
clutter your namespace. This may even cause issues if there are clashes
between names you define and those defined in the package.

But what if you have to import a number of names from the `foo` package?
Simple. Make use of the fact that parenthesis can be used to group import
statements. You won't have to write 10 lines of import statements from the
same module, and your namespace remains (relatively) clean.

Better yet, simply use ``absolute imports``. If the package/module name is
too long, use an ``as`` clause to shorten it.
"""


def test_idiomatic():
    pass
    ##!from foo import (bar, baz, qux,
    ##!        quux, quuux)

    # or even better...
    ##!import foo

    assert True


def test_harmful():
    ##! from foo import *

    assert True
