##Harmful

#!py
from datetime import date
import os

filename_to_archive = 'test.txt'
new_filename = filename_to_archive.replace('txt', '.bak')
target_directory = 'archives'
today = date.today()
os.rename(filename_to_archive, target_directory + '/' + str(today) + '/' + new_filename)

