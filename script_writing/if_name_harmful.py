#!/usr/bin/python
import sys
import os

INPUT_FILE = sys.argv[1]

def print_file_contents(filename):
    with open(filename, 'r') as input:
        print (input.read())

if os.path.exists(INPUT_FILE):
    print_file_contents(INPUT_FILE)
