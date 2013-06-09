"""
Avoid "Swallowing" Useful Exceptions With Bare Except Clauses
A common mistake made by novices when using ``exceptions`` is to feel compelled
to catch *any* `exception` code could raise. This is especially common when
writing code using third-party packages; programmers encapsulate all uses of the
package in `try` blocks followed by an `except` clause that doesn't specify an
exception (also known as a "bare" except clause). A generic error message like,
"something went wrong" may also be printed.

Exceptions have tracebacks and messages for a reason: to aid in debugging when
something goes wrong. If you "swallow" an exception with a bare `except` clause,
you suppress genuinely useful debugging information. If you need to know
whenever an exception occurs but don't intend to deal with it (say for logging
purposes), add a bare `raise` to the end of your `except` block. The bare
`yield` re-raises the exception that was caught. This way, your code runs and
the user still gets useful information when something goes wrong.

Of course, there are valid reasons one would need to ensure some block of 
code *never* generates an exception. Almost none of the idioms described in this
book are meant to be mechanically followed: use your head.
"""

import requests

def test_harmful():
    ##! import requests
    def get_json_response(url):
        try:
            r = requests.get(url)
            return r.json()
        except:
            print 'Oops, something went wrong!'
            return None

def test_idiomatic():
    ##! import requests
    def get_json_response(url):
        return requests.get(url).json()

    # If we need to make note of the exception, we 
    # would write the function this way...
    def alternate_get_json_response(url):
        try:
            r = requests.get(url)
            return r.json()
        except:
            # do some logging here, but don't handle the exception
            # ...
            raise
