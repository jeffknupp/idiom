title: "Avoid using a temporary variable when swapping two variables"
author: Jeff Knupp
---

####Avoid using a temporary variable when swapping two variables
There is no reason to swap using a temporary variable in Python. We can use
tuples to make our intention more clear.

######Harmful

    #!py
    temp = foo
    foo = bar
    bar = temp

######Idiomatic
    
    #!py
    (foo, bar) = (bar, foo)
