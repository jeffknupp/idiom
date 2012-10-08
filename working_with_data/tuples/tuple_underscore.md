####Use the underscore as a placeholder for data that will not be used in a tuple
When setting a tuple equal to some ordered data, oftentimes not all of the data
will actually be used. Instead of creating throwaway variables with confusing
names, use the ```_``` as a placeholder to tell the reader 'this data will be
discarded.'

######Harmful

    #!py
    (name, age, temp, temp2) = get_user_info(user)
    if age > 21:
        print ('{name} can drink!').format(name=name)
    # "Wait, where are temp and temp2 being used?"

######Idiomatic

    #!py
    (name, age, _, _) = get_user_info(user)
    if age > 21:
        print ('{name} can drink!').format(name=name)
    # "Clearly, only name and age are interesting"
