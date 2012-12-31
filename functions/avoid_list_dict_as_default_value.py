"""
Avoid using immutable values that keep state as default parameters to functions
Though this is explicity mentioned in the Python tutorial, it nevertheless suprises even experienced developers. In short: prefer ```names=None``` to ```names=[]``` for default parameters to functions. Below is the Python Tutorial's treatment of the issue.
"""

from nose.tools.trivial import assert_equals

def test_idiomatic():
    # If you don't want the default to be shared between subsequent calls, you can write the function like this instead:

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

    assert_equals(f(1), [1])
    assert_equals(f(2), [2])
    assert_equals(f(3), [3])

def test_harmful():
    # The default value [of a function] is evaluated only once. This makes a difference when the default is a mutable object such as a list, dictionary, or instances of most classes. For example, the following function accumulates the arguments passed to it on subsequent calls.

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

    assert_equals(f(1), [1, 2, 3, 1])
    assert_equals(f(2), [1, 2, 3, 1, 2])
    assert_equals(f(3), [1, 2, 3, 1, 2, 3])
