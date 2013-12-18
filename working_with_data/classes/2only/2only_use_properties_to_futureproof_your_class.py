"""
Use ``properties`` to "future-proof" your class implementation

Oftentimes, it is convenient to provide direct access to a class's data
attributes. A `Point` class, for example, may have `x` and `y` attributes rather
than using "getter" and "setter" functions.
However, there's a reason "getters" and "setters" exist (in addition to further
frustrating Java programmers): you never know when what once was pure data will
require calculation instead. 
Suppose we have a `Product` class that is initizialized with a product's name and
its price, both of which we simply set as attributes of the class. If we are
later asked to apply tax to a product's price automatically, does that mean we
go through the code and change all occurrences of `product.price` to
`product.price * TAX_RATE`? Not if we thought ahead and made `price` a
property!
"""

TAX_RATE = .5

def test_harmful():

    class Product(object):
        def __init__(self, name, price):
            self.name = name
            # We could try to apply the tax rate here, but the object's price
            # may be modified later, which erases the tax
            self.price = price 
        

def test_idiomatic():

    class Product(object):
        def __init__(self, name, price):
            self.name = name
            self._price = price

        @property
        def price(self):
            # now if we need to change how price is calculated, we can do it
            # here (or in the "setter" and __init__)
            return self._price * TAX_RATE

        @price.setter
        def price(self, value):
            # The "setter" function must have the same name as the property
            self._price = value

    assert Product('', 10).price == 5
