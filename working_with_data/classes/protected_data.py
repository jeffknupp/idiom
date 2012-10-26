"""
Prepend private names with a single underscore

All data and functions in a class or imported module are inherently "public" in Python.  A client is free to add attributes to a class after it's been defined, change the definition of a module's function, basically do whatever they please. Nevertheless, it's generally useful to be able to signal to users of your code that certain portions are logically public (and won't be changed in a backwards incompatible way) while other attributes are purely internal implementation artifacts and shouldn't be used directly.

An idiom has emerged whereby any class attributes or module level names that client code shouldn't need to access (or rely on) are prepended by a single underscore.  This is a bit more than just convention; it actually has an affect in a specific (useful) circumstance. ```from foo import *``` is generally regarded as an anti-pattern (TODO: see the section on it). To give developers a bit of control over what is imported by ```from foo import *```, names with a single underscore are excluded.

In the end, though, nothing in Python is ever really inaccessible. However, using the single underscore makes your intentions clear, and clear code reduces bugs.

...

In the code above, we want to provide a simple class to calculate an employee's salary. For now, we'd like to expose a single function: ```calculate_salary```. A user of our package that ```import *```'s it, however, will be importing both ```CompensationCalculator``` and ```get_bonus_targets```.  Though not meant to be "secret", ```get_bonus_targets``` and ```calculate_bonus``` are clearly implementation details. The user of the package, however, may not realize this (especially in a non-trivial example) and write code that relies on them. To make it clear that these are subject to change and shouldn't be relied upon, the names should be prepended with an underscore.
"""

def test_harmful():

    # subject to change
    def get_bonus_targets():
        # ...
        # some work to calculate the following result
        # ...
        return {1: .10, 2: .15, 3: .25, 4: .3}

    class CompensationCalculator():

        def __init__(self, rate, job_level):
            self.rate = rate
            self.job_level = job_level

        def calculate_salary(self):
            return self.rate + self.calculate_bonus()

        # subject to change (we may decide to remove bonuses all together!)
        def calculate_bonus(self):
            return self.rate * get_bonus_targets()[self.job_level]

def test_idiomatic():

    # subject to change
    # note that if 'from foo import *' were used, _get_bonus_targets wouldn't
    # be imported
    def _get_bonus_targets():
        # ...
        # some work to calculate the following result
        # ...
        return {1: .10, 2: .15, 3: .25, 4: .3}

    class CompensationCalculator():

        def __init__(self, rate, job_level):
            self.rate = rate
            self.job_level = job_level

        def calculate_salary(self):
            return self.rate + self._calculate_bonus()

        def _calculate_bonus(self):
            return self.rate * _get_bonus_targets()[self.job_level]
