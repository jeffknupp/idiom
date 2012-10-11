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
