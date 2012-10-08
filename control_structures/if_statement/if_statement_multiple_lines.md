title: "Avoid placing conditional branch on the same line as the colon"
author: Jeff Knupp
---

####Avoid placing conditional branch on the same line as the colon
Using indentation to indicate scope (like you already do everywhere
else in Python) makes it easy to determine what will be executed as part of a
conditional statement.

######Harmful

    #!py
    if name: print (name)
    print address

######Idiomatic
    
    #!py
    if name:
        print (name)
    print address
