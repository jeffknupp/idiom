title: "Avoid repeating variable name in compound if statement"
author: Jeff Knupp
---

####Avoid repeating variable name in compound if Statement
When one wants to check against a number of values, repeatedly listing the
variable whose value is being checked is unnecessarily verbose. Using a temporary
collection makes the intention clear.

######Harmful

    #!py
    if name == 'Tom' or name == 'Dick' or name == 'Harry':
        is_generic_name = True

######Idiomatic

    #!py
    if name in ('Tom', 'Dick', 'Harry'):
        is_generic_name = True
