"""
Learn to use ``keyword arguments`` properly
When writing a function, it is often the case that, most of the time, your
function only needs a few parameters but, in some special cases, needs
one or more additional parameters. The ``print`` function is a 
perfect example. In most cases, you simply pass what you want printed
as the sole argument.  Sometimes, though, you'd like to change
the character used as the separator between values, which you can
do by setting the `sep` keyword argument to something other than ` `.

This is easily accomplished through the use of ``keyword arguments``.
``keywords arguments`` are distinguished from "normal" arguments by the
presence of an `=` and a default value. In the case of `print`, the
definition of the function would have a signature similar to the
following: `def print(*values, sep=' ')`. `*values` are the values
you'd like to print. `sep` is a keyword argument with a default value of ` `.

The most useful property of keyword arguments is the fact that they are
*optional* in every function call. Thus, it's possible to use keyword
arguments to add additional information in special cases and the default
value in the normal case. If they were required for all calls, you would always
need to supply a value (which would almost always be an empty space " " for `sep`), a pointless
burden.

"""

def test_harmful():
    """
    >>> test_harmful()
    a b c
    Jeff hates Java
    Jeff, hates, Java
    """
    def print_list(list_value, sep):
        print('{}'.format(sep).join(list_value))

    the_list = ['a', 'b', 'c']
    the_other_list = ['Jeff', 'hates', 'Java']
    print_list(the_list, ' ')
    print_list(the_other_list, ' ')
    print_list(the_other_list, ', ')

def test_idiomatic():
    """
    >>> test_idiomatic()
    a b c
    Jeff hates Java
    Jeff, hates, Java
    """
    def print_list(list_value, sep=' '):
        print('{}'.format(sep).join(list_value))

    the_list = ['a', 'b', 'c']
    the_other_list = ['Jeff', 'hates', 'Java']
    print_list(the_list)
    print_list(the_other_list)
    print_list(the_other_list, ', ')
