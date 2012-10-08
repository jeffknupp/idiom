title: "Use the *enumerate* function in loops instead of creating an 'index' variable"
author: Jeff Knupp
---

####Use the *enumerate* function in loops instead of creating an 'index' variable
Programmers coming from other languages are used to explicitly declaring a
variable to track the index of a container in a loop. For example, in C++:

    #!cpp
    for (int i=0; i < container.size(); ++i)
    {
        // Do stuff
    }

In Python, the ```enumerate``` built-in function handles this role.

######Harmful

    #!py
    index = 0
    for element in my_container:
        print (index, element)
        index+=1

######Idiomatic

    #!py
    for index, element in enumerate(my_container):
        print (index, element)
