"""
Arrange your ``import`` statements in a standard order
As projects grow (especially those using web frameworks), so do the number of
import statements.  Stick *all* of your ``import`` statements at the top of
each file, choose a standard order for your import statements, and stick
with it. While the actual ordering is not as important, the following is the
order recommended by Python's Programming FAQ:

1. standard library modules
1. third-party library modules installed in site-packages
1. modules local to the current project

Many choose to arrange the imports in (roughly) alphabetical order. Others
think that's ridiculous. In reality, it doesn't matter. What matters it
that you *do* choose a standard order (and follow it of course).
"""


def test_idiomatic():
    # Easy to see exactly what my dependencies are and where to 
    # make changes if a module or package name changes
    ##!import concurrent.futures
    ##!import os.path
    ##!import sys
    ##!from flask import (Flask, request, session, g, 
    ##!    redirect, url_for, abort,
    ##!    render_template, flash, _app_ctx_stack)
    ##!import requests
    ##!import this_project.utilities.sentient_network as skynet
    ##!import this_project.widgets

    assert True

def test_harmful():
    ##!import os.path

    # Some function and class definitions, 
    # one of which uses os.path
    # ....

    ##!import concurrent.futures
    ##!from flask import render_template

    # Stuff using futures and Flask's render_template
    # ....

    ##!from flask import (Flask, request, session, g, 
    ##!    redirect, url_for, abort,
    ##!    render_template, flash, _app_ctx_stack)
    ##!import requests

    # Code using flask and requests
    # ....

    ##!if __name__ == '__main__':
    ##!    # Imports when imported as a module are not so
    ##!    # costly that they need to be relegated to inside
    ##!    # an 'if __name__ == '__main__'' block...
    ##!    import this_project.utilities.sentient_network as skynet
    ##!    import this_project.widgets
    ##!    import sys

    assert True

# Congrats! If you made it to this point, imagine how much more 
# difficult replacing Flask with
# Bottle would be than if all imports were at the top of the file..
