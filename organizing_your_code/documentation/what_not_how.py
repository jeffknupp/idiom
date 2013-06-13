"""
Document *What* Something Does, Not How
When writing a `docstring`, be sure to document *what* the code does rather
than *how* it does it. Readers of the documentation don't need to know how a 
function works to use it. Indeed, describing how a function works in its
documentation creates a leaky abstraction. Further, it increases the probability 
that the code and documentation will diverge at some point. To see why, look at the 
harmful example below; changing the method for determining if a number is prime 
requires a corresponding change the function's `docstring`. If the `docstring`
is not updated, the documentation now says one thing but the code says another.
The idiomatic example requires no documentation changes when the underlying
implementation changes.
"""

def test_harmful():
    def is_prime(number):
        """Mod all numbers from 2 -> number and return True 
        if the value is never 0"""

        for candidate in range(2, number):
            if number % candidate == 0:
                print(candidate)
                print(number % candidate)
                return False

        return number > 0

    assert is_prime(13)
    assert not is_prime(8)
    assert not is_prime(-4)
    assert is_prime(2)
    assert is_prime(11)

def test_idiomatic():
    def is_prime(number):
        """Return True if number is prime"""

        for candidate in range(2, number):
            if number % candidate == 0:
                return False

        return number > 0

    assert is_prime(13)
    assert not is_prime(8)
    assert not is_prime(-4)
    assert is_prime(2)
    assert is_prime(11)
