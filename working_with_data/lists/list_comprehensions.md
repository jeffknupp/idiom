title: "Use list comprehensions to create lists that are subsets of existing data"
author: Jeff Knupp
---

####Use list comprehensions to create lists that are subsets of existing data
List comprehensions, when used judiciously, increase clarity in code that
builds a list from existing data. Especially when data is both checked for some
condition *and* transformed in some way, list comprehensions make it clear
what's happening. There are also (usually) performance benefits to using list
comprehensions (or alternately, set comprehensions) due to optimizations in the
cPython interpreter.

######Harmful

    #!py
    some_other_list = range(1, 100)
    my_weird_list_of_numbers = list()
    for element in some_other_list:
        if is_prime(element):
            my_list_of_primes.append(element+5)


######Idiomatic

    #!py
    some_other_list = range(1, 100)
    my_weird_list_of_numbers = [element + 5 for element in some_other_list if is_prime(element)]
