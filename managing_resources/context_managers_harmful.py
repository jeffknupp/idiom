##Harmful

    #!py
    file_handle = open(path_to_file, 'r')
    for line in file_handle.readlines():
        if some_function_that_throws_exceptions(line):
            # do something
    file_handle.close()

