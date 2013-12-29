"""
Use ``sys.argv`` to reference command line parameters
While there are libraries, both in the Python standard library and third-party,
that handle programs with complicated command line options, they're overkill 
for simple scripts. Instead, simply inspect ``sys.argv``. Note that the name of
the script being run will always be considered the first argument, a fact
that often catches novices unawares.

"""

def test_harmful():
    import argparse

    if __name__ == '__main__':
        parser = argparse.ArgumentParser(usage="my_cat.py <filename>")
        parser.add_argument('filename', help='The name of the file to use')
        parsed = parser.parse_args(sys.argv)
        print(open(parsed['filename']).read())

def test_idiomatic():

    if __name__ == '__main__':
        try:
            print(open(sys.argv[1]).read())
        except IndexError:
            print('You forgot the file name!')
