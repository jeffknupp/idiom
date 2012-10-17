"""
####Use functions in the os.path module when working with directory paths
When writing simple command-line scripts, new Python programmers often perform
herculean feats of string manipulation to deal with file paths. Python has an
entire module dedicated to functions on pathnames: ```os.path```. Using
```os.path``` reduces the risk of common errors, makes your code portable, and
makes your code much easier to understand.

"""

def test_idiomatic():
##Idiomatic
from datetime import date
import os

filename_to_archive = 'test.txt'
new_filename = os.
new_filename += '.bak'
target_directory = 'archives'
today = date.today()
os.rename(filename_to_archive, target_directory + '/' + str(today) + '/' + new_filename)

   


def test_harmful():
##Harmful

#!py
from datetime import date
import os

filename_to_archive = 'test.txt'
new_filename = filename_to_archive.replace('txt', '.bak')
target_directory = 'archives'
today = date.today()
os.rename(filename_to_archive, target_directory + '/' + str(today) + '/' + new_filename)

