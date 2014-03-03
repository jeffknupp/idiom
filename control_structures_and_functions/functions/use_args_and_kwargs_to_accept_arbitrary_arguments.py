"""
Use ``*args`` and ``**kwargs`` to accept arbitrary arguments
Oftentimes, functions need to accept an arbitrary list of
``positional parameters`` and/or ``keyword parameters``, use a subset of
them, and forward the rest to another function. Using ``*args`` and ``**kwargs``
as parameters allows a function to accept an arbitrary list of positional and
keyword arguments, respectively.

The idiom is also useful when maintaining backwards compatibility in an API.
If our function accepts arbitrary arguments, we are free to add new arguments
in a new version while not breaking existing code using fewer arguments. As
long as everything is properly documented, the "actual" parameters of a
function are not of much consequence.

Of course, that's not to say that we should simply stop using named parameters
in functions. Indeed, this should be our default. There are, however, a number of
situations where the use of `*args` and `**kwargs` is useful or necessary.
"""


new_function = list

def test_harmful():
    """
    >>> test_harmful()
    --------------------------------
    5
    --------------------------------
    """
    def wrap_add_for_console_output(x, y):
        print('--------------------------------')
        print(str(x + y))
        print('--------------------------------')

    wrap_add_for_console_output(2,3)

def test_idiomatic():
    """
    >>> test_idiomatic()
    --------------------------------
    5
    --------------------------------
    """
    def for_console_output(func):
        def wrapper(*args, **kwargs):
            print('--------------------------------')
            print(str(func(*args, **kwargs)))
            print('--------------------------------')
        return wrapper

    @for_console_output
    def add(x, y):
        return x + y

    add(3, 2) 
