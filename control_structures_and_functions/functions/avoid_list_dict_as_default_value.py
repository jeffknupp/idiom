"""
Avoid using a mutable object as the `default value` for a function argument
When the Python interpreter encounters a function definition, default arguments are evaluated
to determine their value. This evaluation, however, occurs only once. *Calling*
the function does not trigger another evaluation of the arguments.
Since the computed value is used in all subsequent calls to the function,
using a mutable object as a default value often yields unintended results. 

A *mutable* object is one whose value can be changed directly. `list`, `dict`, `set`, and most
class instances are mutable. We can *mutate* a `list` by calling `append`
on it. The object has been changed to contain the `append`ed element.

*Immutable* objects, by contrast, can not be altered after they are created. 
`string`, `int`, and `tuple` objects are all examples of immutable objects. We
can't directly change the value of a `string`, for example. All `string`
operations that would alter a `string` instead return *new* `string` objects.

So why does this matter for default arguments? Recall that the value 
initially computed for a default argument is reused each time the function is
called. For immutable objects like `strings`, this is fine, since there is no way
for us to change that value directly. For mutable objects, however,
changing the value of a default argument will be reflected in subsequent calls 
to the function. In the example below (taken from the official Python tutorial),
an empty `list` is used as a default argument value. If the function adds an
element to that `list`, *the `list` argument will still contain that element the
next time the function is called*. The `list` argument is not "reset" to an empty
list; rather, the same `list` object is used for every call to that function.
"""

def test_idiomatic():
    # If you don't want the default to be shared between subsequent
    # calls, you can write the function like this instead:

    def f(a, L=None):
        if L is None:
            L = []
        L.append(a)
        return L

    print(f(1))
    print(f(2))
    print(f(3))

    # This will print
    # [1]
    # [2]
    # [3]

    assert f(1) == [1]
    assert f(2) == [2]
    assert f(3) == [3]

def test_harmful():

    def f(a, L=[]):
        L.append(a)
        return L

    print(f(1))
    print(f(2))
    print(f(3))

    # This will print
    #
    # [1]
    # [1, 2]
    # [1, 2, 3]

    assert f(1), [1, 2, 3 == 1]
    assert f(2), [1, 2, 3, 1 == 2]
    assert f(3), [1, 2, 3, 1, 2 == 3]
