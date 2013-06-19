"""
Don't be Afraid to Use Exceptions
In many languages, exceptions are reserved for truly exceptional cases. For
example, a function that takes a file name as an argument and performs some
calculations on the file's contents probably shouldn't throw an exception if 
the file is not found. That's not too "exceptional"; it's probably a 
reasonably common occurrence. If, however, the file system itself were 
unavailable, raising an exception makes sense.

Because (in other languages) deciding when to raise an exception is partly a
matter of taste (and thus experience), novices tend to overuse them. This
overuse of exceptions leads to a number of problems: the control flow of a
program is more difficult to follow, they create a burden on calling code when
allowed to propagate up a call chain, and in many languages they impose a stiff
performance penalty. These facts have led to a general vilification of exceptions. 
Many organizations have explicit coding standards that forbid their use 
(see, for example, [Google's official C++ Style Guide](http://google-styleguide.googlecode.com/svn/trunk/cppguide.xml#Exceptions) ).

Python takes a different view. Exceptions can be found in almost every popular
third-party package, and the Python standard library makes liberal use of them.
In fact, exceptions are built into fundamental parts of the language itself.
For example, did you know that any time you use a ``for`` loop in Python, you're using
exceptions?

That may sound odd, but it's true: exceptions are used for control flow
throughout the Python language. Have you ever wondered how ``for`` loops
know when to stop? For things like ``lists`` that have an easily determined 
length the question seems trivial. But what about ``generators``, 
which could produce values *ad infinitum*?

Any time you use for to ``iterate`` over an ``iterable`` (basically, all ``sequence`` types and anything that defines ``__iter__()`` or ``__getitem__()``), it needs to know when to stop iterating. Take a look at the code below:

    #!py
    words = ['exceptions', 'are', 'useful']
    for word in words:
        print(word)

How does for know when it's reached the last element in words and should 
stop trying to get more items? The answer may surprise you: the list 
raises a ``StopIteration`` exception.

In fact, all ``iterables`` follow this pattern. When a ``for`` statement is first evaluated, it calls ``iter()`` on the object being iterated over. This creates an ``iterator`` for the object, capable of returning the contents of the object in sequence. For the call to ``iter()`` to succeed, the object must either support the iteration protocol (by defining ``__iter__()``) or the sequence protocol (by defining ``__getitem__()``).

As it happens, both the ``__iter__()`` and ``__getitem__()`` functions are required to raise an exception when the items to iterate over are exhausted. ``__iter__()`` raises the ``StopIteration`` exception, as discussed earlier, and ``__getitem__()`` raises the ``IndexError`` exception. This is how for knows when to stop.

So whenever you're wondering if it's OK to use exceptions in Python, just
remember this: for all but the most trivial programs, you're probably using them
already.
"""
