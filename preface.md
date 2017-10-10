% Writing Idiomatic Python
% Jeff Knupp
% Copyright 2013-2017

# Dedication

*For my girls: Elissa, Alexandra, and Olivia. Thanks for putting up with your husband/daddy living at Starbucks every weekend.*

-- Love, Dad
  
December, 2013

# Preface

There's a famous old quote about writing maintainable software:

    Always code as if the guy who ends up maintaining your code 
    will be a violent psychopath who knows where you live.
    --John Woods comp.lang.c++

While I'm not usually one for aphorisms, this one strikes a chord with me. Maybe it's because I've spent my professional career writing software at huge companies, but I have yet to inherit code that didn't eventually cause me to curse the original author at some point. Everyone (besides you, of course, dear reader) struggles to write code that's easy to maintain. When Python became popular, many thought that, because of its terseness, it would naturally lead to more maintainable software.

Alas, maintainability is not an emergent property of using an expressive language. Badly written Python code is just as unmaintainable as badly written C++, Perl, Java and all the rest of the languages known for their, *ahem*, readability. Terse code is not a free lunch.

So what do we do? Resign ourselves to maintaining code we can't understand? Rant on Twitter and The Daily WTF about the awful code we have to work on? What must we do to stop the pain?

**Write. Idiomatic. Code.**

It's that simple. Idioms in a programming language are a sort of lingua franca to let future readers know exactly what we're trying to accomplish. We may document our code extensively, write exhaustive unit tests, and hold code reviews three times a day, but the fact remains: when someone else needs to make changes, the code is king. If that someone is you, all the documentation in the world won't help you understand unreadable code. After all, how can you even be sure the code is doing what the documentation says?

We're usually reading someone else's code because there's a problem. But idiomatic code helps here, too. Even if it's wrong, when code is written idiomatically, it's far easier to spot bugs. Idiomatic code reduces the cognitive load on the reader. After learning a language's idioms, you'll spend less time wondering "Wait, why are they using a named tuple there" and more time understanding what the code actually does.

After you learn and internalize a language's idioms, reading the code of a like-minded developer feels like speed reading. You're no longer stopping at every line, trying to figure out what it does while struggling to keep in mind what came before. Instead, you'll find yourself almost skimming the code, thinking things like 'OK, open a file, transform the contents to a sorted list, generate the giant report in a thread-safe way.' When you have that level of insight into code someone else wrote, there's no bug you can't fix and no enhancement you can't make.

All of this sounds great, right? There's only one catch: you have to know and use a language's idioms to benefit. Enter Writing Idiomatic Python. What started as a hasty blog post of idioms (fueled largely by my frustration while fixing the code of experienced developers new to Python) is now a full-fledged eBook.

I hope you find the book useful. It is meant to be a living
document, updated in near-real time with corrections, clarifications, and
additions. If you find an error in the text or have difficulty deciphering a
passage, please feel free to email me at [jeff@jeffknupp.com](mailto:jeff@jeffknupp.com).
With their permission, I'll be adding the names of all who contribute bug fixes 
and clarifications to the appendix.

Cheers,

Jeff Knupp

*January, 2013*

# Change List

## Version 1.1, February 2, 2013

* **New idiom:** "Use ``sys.exit`` in your script to return proper error codes" idiom
* Greatly expanded discussion in "Avoid comparing directly to True, False, or None" and
    added mention of comparison to None when checking if optional arguments were
    set (to match the idiom "Avoid using '', \[], and {} as default parameters to functions".
* Expanded "Use the ``* operator`` to represent the "rest" of a list" idiom expanded with
    additional cases
* Fixed page numbering issue causing numbers in table of contents and index not
  to match the text
* Fixed various typos and grammatical errors
* Changed font size and various layout issues (some of which caused text to run
  off the page
* Changed preface text

## Version 1.2, February 17, 2013

* Improved formatting for epub and Kindle versions
* Fixed various typos and grammatical errors

## Version 1.3, June 16, 2013

* **3 New Sections: Exceptions, Testing, Documentation**
    * These will be expanded in future versions
* **New Idiom:** "Use a `dict` as a substitute for a `switch...case` statement"
* **Python 2.7+ New Idiom:** "Use the function-based version of `print`"
    * Previously, the use of `print()` as a function in the Python 2.7+ edition
      code samples was a source of confusion as the `import` statement enabling
      it was omitted for brevity
* "Conventions" section outlining a number of conventions used in the book.
  Specifically, those listed were identified by readers as a source of
  confusion.
* **11 new idioms and 3 new sections in total**

## Version 1.4, November 22, 2013

* **New Idiom:** "Make use of __init__.py files to simplify package interfaces"
* **New Idiom:** "Use namedtuples to make tuple-heave code more clear"
* **New Idiom:** "Use properties to future-proof your classes"
* **Rewritten Idiom**: "Avoid '', [], and {} as default parameters to functions"
    was rewritten for both correctness and clarity
* Improved formatting for all versions
* Fixed various typos and grammatical errors

## Version 1.5, December 13, 2013

* **20 New Idioms!**
    * New idioms have been added across the board in a number of different
    sections. Many of these are quite basic and thus important idioms to understand.
    * **New Idiom:** "Chain comparisons to make if statements more concise"
    * **New Idiom:** "Use ``if`` and ``else`` as a short ternary operator replacement"
    * **New Idiom:** "Learn to treat functions as values"
    * **New Idiom:** "Use ``return`` to evaluate expressions as well as return values"
    * **New Idiom:** "Learn to use 'keyword arguments' properly
    * **New Idiom:** "Make use of appropriate 'assert' methods in unit tests"
    * **New Idiom:** "Use a ``try`` block to determine if a package is available"
    * **New Idiom:** "Use tuples to organize a long list of modules to import"
    * **New Idiom:** "Make your Python scripts directly executable"
    * **New Idiom:** "Use ``sys.argv`` to reference command line parameters"
    * **New Idiom:** "Use ``ord`` to get the ASCII code of a character and ``chr`` to get the character from an ASCII code"
    * **New Idiom:** "Make use of negative indices"
    * **New Idiom:** "Prefer ``list comprehensions`` to the built-in ``map()`` and ``filter()`` functions"
    * **New Idiom:** "Use the built-in function ``sum`` to calculate the sum of a list of values"
    * **New Idiom:** "Use ``all`` to determine if all elements of an ``iterable`` are True"
    * **New Idiom:** "Use `__repr__` for a machine-readable representation of a class"
    * **New Idiom:** "Use multiple assignment to condense variables all set to the same value"
    * **New Idiom:** "Use the ``isinstance`` function to determine the type of an object"
* Fixed various typos and grammatical errors
* Added dedication page

## Version 1.6, June 20, 2016

* **New Idiom:** "Always use ``self`` or a ``@classmethod`` when referring to a class's attributes"
* **New Idiom:** "Use ``__main__.py`` to run packages as scripts"
* Fixed various typos and grammatical errors
* Updated dedication page

## Version 1.7, October 7, 2017

* **New Idiom:** "Use ``if`` statements to return early on error conditions"
* **New Idiom:** "Don't use classes solely as a form of encapsulation"
* **New Idiom:** "Use ``set``s to determine if two lists share any common values"
* **New Idiom:** "Prefer raising a user-defined ``Exception`` to core Python ``Exceptions``"
* Extensive document formatting changes to increase readability in PDF version.
* Fully-validated .mobi and .epub versions, which some users reported issues with when reading via Google Books.



# Conventions

This book adopts a number of conventions for convenience and readability
purposes. A few in particular bear mentioning explicitly to clear up any
confusion:

* Each idiom that includes a sample shows both the idiomatic way of implementing
the code as well as the "harmful" way. In many cases, the code listed as
"harmful" is not harmful in the sense that writing code in that manner will
cause problems. Rather, it is simply an example of how one might write the same
code non-idiomatically. You may use the "harmful" examples as templates to
search for in your own code. When you find code like that, replace it with the
idiomatic version.
* `print()` is used as a function in both editions of the book. In the 2.7+
edition, there is an idiom devoted to using print in this way through the
statement `from __future__ import print_function`. In all other code samples,
this import statement is omitted for brevity.
* In some code samples, PEP-8 and/or PEP-257 are violated to accommodate
formatting limitations or for brevity. In particular, most functions in
code samples do not contain docstrings. Here again, the book has an explicit
idiom regarding the consistent use of docstrings; they are omitted for brevity.
This may change in future versions
* All code samples, if they were part of a stand-alone script, would include
an `if __name__ == '__main__'` statement and a `main()` function, as described
by the idioms *"Use the `if __name__ == '__main__'` pattern to allow a file to be both imported and run directly"*
and *"Use ``sys.exit`` in your script to return proper error codes"*. These
statements are omitted in code samples for brevity.
\newpage
