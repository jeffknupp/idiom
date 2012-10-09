####Avoid using an empty list or dictionary as the default value to a function
Though mentioned in the 'Tutorial' portion of Python's documentation, many
developers are nonetheless surprised by the behavior in the **Harmful** section
below. Because the default value of a parameter is only evaluated once,
the default value is shared between calls. Prefer ```None``` as the default 
value for an argument over a mutable object like ```list()``` or ```dict()```.

######Harmful

    #!py
    def f(a, L=[]):
        L.append(a)
        return L

    print f(1)
    >>> [1]
    print f(2)
    >>> [1, 2]
    print f(3)
    >>> [1, 2, 3]

######Idiomatic

    #!py
    def f(a, L=None):
        if L is None:
            L = []
        L.append(a)
        return L

    print f(1)
    >>> [1]
    print f(2)
    >>> [2]
    print f(3)
    >>> [3]
