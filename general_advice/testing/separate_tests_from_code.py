"""
Separate your test code from your application code
When writing test code, some developers are tempted to include it in the same
module as the code it's meant to test. This is typically done by including test
classes or functions in the same file as the code to be tested and relying on
test discovery tools to run them. A (thankfully) less common alternative is to
use the `if __name__ == '__main__'` idiom to run test code when the module is
invoked directly.

There's no good reason to shoehorn test code and application code into the same
file, but there are a number of reasons not to. The documentation on Python's 
`unittest` module lists succinctly enumerates these, so I'll simply list
their reasons here:

* The test module can be run standalone from the command line.
* The test code can more easily be separated from shipped code.
* There is less temptation to change test code to fit the code it tests without a good reason.
* Test code should be modified much less frequently than the code it tests.
* Tested code can be refactored more easily.
* Tests for modules written in C must be in separate modules anyway, so why not be consistent?
* If the testing strategy changes, there is no need to change the source code.

As a general rule, if the official Python documentation strongly suggests
something, it can safely be considered idiomatic Python.
"""
