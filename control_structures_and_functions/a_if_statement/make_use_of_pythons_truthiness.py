"""
Avoid comparing directly to ``True``, ``False``, or ``None``

For any object, be it a built-in or user defined, there is a "truthiness"
associated with the object. When checking if a condition is true, prefer relying
on the implicit "truthiness" of the object in the conditional statement. The
rules regarding "truthiness" are reasonably straightforward. All of the
following are considered ``False``:

* ``None``
* ``False``
* zero for numeric types
* empty sequences
* empty dictionaries
* a value of 0 or ``False`` returned when either ``__len__`` or ``__nonzero__`` is called

Everything else is considered ``True`` (and thus most things are implicitly
``True``). The last condition for determining ``False``, by checking the value
returned by ``__len__`` or ``__nonzero__``, allows you to define how "truthiness"
should work for any class you create.

``if`` statements in Python make use of "truthiness" implicitly, and you should
too. Instead of checking if a variable `foo` is `True` like this

~~~~{.python}
    if foo == True:
~~~~

you should simply check `if foo:`.

There are a number of reasons for this. The most obvious is so that if your
code changes and `foo` becomes an `int` instead of ``True`` or ``False``, your ``if``
statement still works against checks for zero. But at a deeper level, the reasoning 
is based on the difference between ``equality`` and ``identity``. 
Using ``==`` determines if two objects have the same value (as defined by 
their ``_eq`` attribute).  Using ``is`` determines if the two objects 
are *actually the same underlying object*.

*Note that while there are cases where ``is`` works as if it were comparing for equality, these are special cases and shouldn't be relied upon.*

As a consequence, avoid comparing directly to ``False`` and ``None``
and empty sequences like `[]`, `{}`, and `()`. If a list named `my_list` is
empty, calling `if my_list:` will evaluate to ``False``.

There *are* times, however, when comparing directly to `None` is not just
recommended, but required. A function checking if an argument whose default
value is `None` was actually set must compare directly to `None` like so:

~~~~{.python}
def insert_value(value, position=None):
    \"\"\"Inserts a value into my container, optionally at the
    specified position\"\"\"
    if position is not None:
        ...
~~~~

What's wrong with `if position:`? Well, if someone wanted to insert into position `0`,
the function would act as if position hadn't been set, since `0` evaluates to `False`.
Note the use of `is not`: comparisons against `None` (a singleton in Python) should always
use `is` or `is not`, not `==` (from PEP8).

Just let Python's "truthiness" do the work for you.
"""


def raise_shields():
    pass


def test_harmful():
    """
    >>> test_harmful()
    Safe! No giant robots attacking
    """
    def number_of_evil_robots_attacking():
        return 10

    def should_raise_shields():
        # "We only raise Shields when one or more giant robots attack,
        # so I can just return that value..."
        return number_of_evil_robots_attacking() >= 1

    if should_raise_shields() == True:
        raise_shields()
        print('Shields raised')
    else:
        print('Safe! No giant robots attacking')


def test_idiomatic():
    """
    >>> test_idiomatic()
    Shields raised
    """
    def number_of_evil_robots_attacking():
        return 10

    def should_raise_shields():
        # "We only raise Shields when one or more giant robots attack,
        # so I can just return that value..."
        return number_of_evil_robots_attacking() >= 1

    if should_raise_shields():
        raise_shields()
        print('Shields raised')
    else:
        print('Safe! No giant robots attacking')
