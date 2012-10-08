####Use the 'if __name__=='__main__'' pattern to mark main entry point for a script
Unlike the ```main()``` function available in some languages, Python has no built-in notion of a main entry point into a script. 
Rather, the interpreter immediately begins executing statements upon loading a
Python source file. Rather than make a reader guess where your script actually
'starts', use the following idiom to create a 'main' function.

######Harmful

    #!py
    #!/usr/bin/python 
    import sys
    import os

    INPUT_FILE = sys.argv[1]

    def print_file_contents(filename):
        with open(filename, 'r') as input:
            print (input.read())

    if os.path.exists(INPUT_FILE):
        print_file_contents(INPUT_FILE)

######Idiomatic

    #!py
    #!/usr/bin/python 
    import sys
    import os

    def print_file_contents(filename):
        with open(filename, 'r') as input:
            print (input.read())

    if __name__ == '__main__':
        input_file = sys.argv[1]
        if os.path.exists(input_file):
            print_file_contents(input_file)
        sys.exit(0)
