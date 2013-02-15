"""
Prefer ``absolute imports`` to ``relative imports``
When importing a module, you have two choices of the import "style" to
use: ``absolute imports`` or ``relative imports``.  ``absolute imports``
specify a module's location (like `<package>.<module>.<submodule>`) from
a location which is reachable from `sys.path`.

Relative imports specify a module relative to the current module's location
on the file system.  If you are the module `package.sub_package.module` and
need to ``import`` `package.other_module`, you can do so using the
dotted `relative import` syntax: `from ..other_module import foo`. A
single `.` represents the current package a module is contained in (like in
a file system). Each additional `.` is taken to mean "the parent package
of", one level per dot.  Note that ``relative imports`` must use
the `from ... import ...` style. `import foo` is always treated as an absolute
import.

Alternatively, using an `absolute import` you would write \n
`import package.other_module` (possibly with an ``as`` clause to
alias the module to a shorter name.

Why, then, should you prefer absolute imports to relative? Relative imports
clutter a module's namespace. By writing `from foo import bar`, you've
bound the name ``bar`` in your module's namespace. To those reading your code,
it will not be clear where `bar` came from, especially if used in a
complicated function or large module.  `foo.bar`, however, makes it perfectly
clear where `bar` is defined. The Python programming FAQ goes so far as to
say, "Never use relative package imports."
"""


def test_idiomatic():
    # My location is package.sub_package.another_sub_package.module
    # and I want to import package.other_module.
    # Either of the following are acceptable:

    ##!import package.other_module
    ##!import package.other_module as other

    assert True

def test_harmful():
    # My location is package.sub_package.module
    # and I want to import package.other_module.
    # The following should be avoided:

    ##!from ...package import other_module

    assert True
