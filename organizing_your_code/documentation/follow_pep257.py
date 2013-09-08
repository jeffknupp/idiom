"""
Follow the ``docstring`` conventions described in PEP-257 
Given that Python has an official stance on code formatting, it should come as
no surprise that a similar set of recommendations exist for documentation. In
particular, [PEP-257](http://www.python.org/dev/peps/pep-0008/) sets forth 
rules for writing and formatting a `docstring`. A `docstring` is (according to 
PEP-257), "a string literal that occurs as 
the first statement in a module, function, class, or method definition."
Basically, it's a line or set of lines enclosed in triple-quotes
which immediately follow `def`, `class`, or reside at the top of a file.

Writing a "good" `docstring`, like writing good documentation in general, takes
practice. Following the rules in PEP-257 will help a good deal. Two in
particular will get you 90% of the way there: Everything public or exported
should have a `docstring`, and how to properly format them.

Writing documentation for all of a class's public methods and everything
exported by a module (including the module itself) may seem like overkill, but
there's a very good reason to do it: helping documentation tools. Third-party
software like Sphinx are able to automatically generate documentation (in
formats like HTML, LaTex, man pages, etc) from properly documented code. If you
decide to use such a tool, all of your classes' public methods and all exported
functions in a module will automatically have entries in the generated
documentation. If you've only written documentation for half of these, the
documentation is far less useful to an end user. Imagine trying to read the
official Python documentation for `itertools` if half of the functions 
listed only their signature and nothing more.

In addition, this is one of those rules that helps remove a cognitive burden on
the programmer. By following this rule, you never have to ask yourself "does
this function merit a docstring?" or try to determine the threshold for
documentation. Just follow the rule and don't worry about it. Of course, use
common sense if there's a good reason *not* to write documentation for
something. 

The formatting rules help both documentation tools and IDEs. Using a predictable
structure to your documentation allows it to be parsed in a useful way. For
example, the first line of a `docstring` should be a one-sentence summary. If
more lines are necessary, they are separated from the first line by a blank
line. This allows documentation tools and IDEs to present a summary of the code
in question and hide more detailed documentation if it's not needed. There's
really no good reason not to follow the formatting rules (that I can think of),
and you're only helping yourself by doing so.
"""

def test_harmful():
    def calculate_statistics(value_list):
        ##!
        # calculates various statistics for a list of numbers
        
        ##!<The body of the function>
        
        pass ##X

def test_idiomatic():
    def calculate_statistics(value_list):
        """Return a tuple containing the  mean, median, 
        and mode of a list of integers
        

        Arguments:
        value_list -- a list of integer values

        """
        ##!<The body of the function>
        
        pass ##X
