"""
Document *What* Something Does, Not *How*
When writing a `docstring`, be sure to document *what* the code does rather
than *how* it does it. Readers of the documentation don't need to know how a 
function works to use it. Indeed, describing how a function works would be a
leaky abstraction and would invite the possibility for the code a documentation
to diverge. In the harmful example below, if we decide to change the way we
determine if a number is prime, we need to change the documentation. The
idiomatic example requires no such changes (and the example code would
definitely need to change if used for large numbers!).
"""

def test_harmful():
    def is_prime(number):
        """Mod all numbers from 2 -> number and return True if the value is
        never 0"""

        for candidate in range(number):
            if number % candidate == 0:
                return False

        return True

def test_idiomatic():
    def is_prime(number):
        """Return True if number is prime"""

        for candidate in range(number):
            if number % candidate == 0:
                return False

        return True
