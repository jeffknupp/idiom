"""
####Use functions in the os.path module when working with directory paths
When writing simple command-line scripts, new Python programmers often perform
herculean feats of string manipulation to deal with file paths. Python has an
entire module dedicated to functions on pathnames: ```os.path```. Using
```os.path``` reduces the risk of common errors, makes your code portable, and
makes your code much easier to understand.

"""

from nose.tools.trivial import assert_true
from nose.tools.nontrivial import with_setup
import os
import shutil

current_directory = os.getcwd()
archives_directory = os.path.join(current_directory, 'archives')
def setup():
    with open('test.txt', 'w') as file_handle:
        file_handle.write('foo')

    if os.path.exists(archives_directory):
        shutil.rmtree(archives_directory)

    print ('making archives')
    os.mkdir(archives_directory)

def teardown():
    if os.path.exists(archives_directory):
        shutil.rmtree(archives_directory)


@with_setup(setup, teardown)
def test_idiomatic():
    from datetime import date
    import os

    current_directory = os.getcwd()
    filename_to_archive = 'test.txt'
    new_filename = os.path.splitext(filename_to_archive)[0] + '.bak'
    target_directory = os.path.join(current_directory, 'archives')
    today = date.today()
    new_path = os.path.join(target_directory, str(today))
    if (os.path.isdir(target_directory)):
        if not os.path.exists(new_path):
            os.mkdir(new_path)
        os.rename(os.path.join(current_directory, filename_to_archive), os.path.join(new_path, new_filename))

    assert_true(os.path.exists(os.path.join(new_path, new_filename)))

@with_setup(setup, teardown)
def test_harmful():
    from datetime import date
    import os

    filename_to_archive = 'test.txt'
    new_filename = 'test.bak'
    target_directory = './archives'
    today = date.today()
    os.mkdir('./archives/' + str(today))
    os.rename(filename_to_archive, target_directory + '/' + str(today) + '/' + new_filename)

    assert_true(os.path.exists(target_directory + '/' + str(today) + '/' + new_filename))
