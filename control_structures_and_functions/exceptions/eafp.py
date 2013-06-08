"""
Use Exceptions to Write Code in an "EAFP" Style

Code that doesn't use exceptions is always checking if it's OK to do something.
In the harmful code below, the function ``print_first_row`` seems meek and
overly-cautious. One can imagine it saying, "I want to print the first result of
a database query. Do I have a valid database connection? Did my query complete
successfully? Are there any results?"

Code written in this manner must ask a number of different questions 
before it is convinced it's OK to do something. More importantly, once all
questions have been answered to its satisfaction, *the code assumes whatever it
is about to do will succeed*.

The ``if`` statements littered throughout the function give both the programmer and readers
of the code a false sense of security. The programmer has checked everything she
can think of that would prevent her code from working, so clearly nothing can go
wrong, right? Someone reading the code would similarly assume that, with all 
those ``if`` statements, the function must handle all possible error conditions.
Calling it shouldn't require any error handling.

Code written in this style is said to be written in a "Look Before You Leap (LBYL)" 
style. Every (thought of) pre-condition is explicitly checked. There's an obvious 
problem with this approach: if the code doesn't ask all of the right questions, 
bad things happen. It's rarely possible to anticipate everything 
that could go wrong. What's more, as the Python documentation astutely points out, 
code written in this style can fail badly in a multi-threaded environment. A
condition that was true in an ``if`` statement may be false by the next line.

Alternatively, code written according to the principle, "[It's] Easier to Ask for
Forgiveness than Permission (EAFP)," assumes things will go well and catches
exceptions if they don't. It puts the code's true purpose front-and-center,
increasing clarity. Rather than seeing a string of ``if`` statements and needing to
remember what each checked before you even know what the code *wants* to do,
EAFP-style code presents the end goal first. The error handling code that follows
is easier to read; you already know the operation that could have failed.
"""

test_dict = {'a': 'a value'}

def test_harmful():
    def get_log_level(config_dict):
        if not 'MINIMUM_LOG_LEVEL' in config_dict:
            return 0
        elif not 'MAXIMUM_LOG_LEVEL' in config_dict
            return 0
        max_level = config_dict['MAXIMUM_LOG_LEVEL'] 
        min_level = config_dict['MINIMUM_LOG_LEVEL']
        average_log_level = (max_level - min_level) / 2
        # TODO: add some thread unsafe code that's fixed by Exception checking.
        # Logging is stupid example
            

def test_idiomatic():
    def print_dict_element(value, dictionary):
        try:
            print(dictionary[value])
        except KeyError, TypeError:
            pass
