title: "Use the 'default' parameter of dict.get() to provide default values"
author: Jeff Knupp
---

####Use the 'default' parameter of dict.get() to provide default values
Often overlooked in the ```get()``` definition is the ```default``` parameter. Without
using ```default``` (or the ```collections.defaultdict``` class), your code will be
littered with confusing if statements. Remember, strive for clarity.

######Harmful

    #!py
    
    log_severity = None
    if 'severity' in configuration:
        log_severity = configuration['severity']
    else:
        log_severity - log.Info
    

######Idiomatic
    
    #!py
    log_severity = configuration.get('severity', log.Info)
