"""
Make use of the appropriate `assert` methods in unit tests
The ``unittest.TestCase`` class in Python's standard library includes 
a number of helpful ``assert`` methods to be used when writing tests.
Always using ``assertTrue`` however (and ignoring all other ``assert`` methods)
should be considered an anti-pattern. Using the proper assert method makes what
is being checked for explicitly clear.

"""

import unittest

def get_divisors(num):
    return None

def increment(num):
    return num + 1

def my_addition(x, y):
    return x+y

def test_harmful():

    class Test(unittest.TestCase):
        def test_adding_positive_ints(self):
            """Does adding together two positive integers work?"""
            self.assertTrue(my_addition(2, 2) == 4)

        def test_increment(self):
            """Does increment return a value greater than what was passed as an
            argument?"""
            self.assertTrue(increment(1) > 1)

        def test_divisors_of_prime_number(self):
            self.assertTrue(get_divisors(11) is None)

        def runTest(self): ##X
            super(Test, self).run() ##X

    Test().run() ##X
def test_idiomatic():
    
    class Test(unittest.TestCase):
        def test_adding_positive_ints(self):
            """Does adding together two positive integers work?"""
            self.assertEqual(my_addition(2, 2), 4)

        def test_increment(self):
            """Does increment return a value greater than what was passed as an
            argument?"""
            self.assertGreaterThan(increment(1), 1)

        def test_divisors_of_prime_number(self):
            self.assertIsNone(get_divisors(11))

        def runTest(self): ##X
            super(Test, self).run() ##X
    Test().run()  ##X
