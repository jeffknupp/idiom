"""
Use the function-based version of `print`
In Python 3.0, `print` was changed from a special language construct to a normal
built-in function. The reasons for the change are listed in [PEP 3105](http://www.python.org/dev/peps/pep-3105/),
summarized in the list below:

* There is nothing about `print` that requires special language syntax
* Replacing `print` with an alternative implementation is often desirable, but
  difficult if `print` is language syntax
* Converting `print` calls to use a separator other than spaces is difficult at
  best.

Python 2.6 included a mechanism for using the new `print()` function by
including it in Python's standard mechanism for backporting changes from 
Python 3 to Python 2: the `__future__` module. For both the reasons listed above
and, more importantly, to make transitioning your code from Python 2 to 3 as
easy as possible, using the function-based `print` is recommended.
"""

def test_harmful():
    ##!print 1, 'foo', __name__
    pass ##X

def test_idiomatic():
    ##!from __future__ import print_function
    print(1, 'foo', __name__)
