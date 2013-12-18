"""
Make use of ``__init.py__`` files to simplify package interfaces
Much of the time, the most interaction we have with an ``__init.py__`` file is
calling `touch __init__.py` to make a directory a package. That file, however,
can contain useful code that controls how a package is initialized and what
names are visible. If you have a package with dozens of modules, only one or two
of which are meant to be used by client code, then ``__init__.py`` is your
friend. You can import modules from all over your package and make them
available via the __init__ module. This lets client code
refer to classes that may be nested 4 levels deep as if they were declared in
the main module.

This is very commonly done in libraries and frameworks, like Flask, which aim to
create simple interfaces for client code.
"""

def test_harmful():

    # If the gizmo directory has an emtpy __init__.py,
    # imports like the ones below are necessary, even
    # if Gizmo and GizmoHelper are all that clients should ever need to use
    ##!from gizmo.client.interface import Gizmo
    ##!from gizmo.client.contrib.utils import GizmoHelper
    pass ##X

def test_idiomatic():

    # __init__.py:
    ##!
    ##!from gizmo.client.interface import Gizmo
    ##!from gizmo.client.contrib.utils import GizmoHelper
    ##!
    #client code:
    ##!from gizmo import Gizmo, GizmoHelper
    pass ##X
