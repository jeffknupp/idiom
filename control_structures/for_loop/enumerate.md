####Use the *enumerate* function in loops instead of creating an 'index' variable
Programmers coming from other languages are used to explicitly declaring a
variable to track the index of a container in a loop. For example, in C++:

    #!cpp
    for (int i=0; i < container.size(); ++i)
    {
        // Do stuff
    }

In Python, the ```enumerate``` built-in function handles this role.
