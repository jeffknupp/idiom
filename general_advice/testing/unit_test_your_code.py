"""Use unit tests to aid in refactoring
Idiomatic Python code is terse and easy to read. Python developers
are accustomed to getting results quickly without the need to give much thought
to the organization of code. This is great for rapid prototyping
and short scripts, but any non-trivial piece of software will likely be
*refactored* many times throughout its lifetime. 

To *refactor* code is to restructure it without changing its observable 
behavior. Imagine we have a function that calculates various statistics about 
students' test scores and outputs the results in nicely-formatted HTML. 
This single function might be *refactored* into two smaller functions: one 
to perform the calculations and the other to print the results as HTML. 
After the refactoring, the resulting HTML output will be the same as 
before, but the structure of the code itself was changed to increase readability. Refactoring is a 
deep topic and a full discussion is outside the scope of 
this book, but it's likely something you'll find yourself doing often.

As you're making changes, though, how do you know if you've inadvertently broken 
something? And how do you know which portion of code is responsible for the
bug? Automated unit testing is your canary in the mine shaft of refactoring.
It's an early warning system that lets you know something has gone wrong. 
Catching bugs quickly is important; the sooner you catch a bug, the easier it is 
to fix.

Unit tests are the specific type of tests helpful for this purpose.
A unit test is different from other types of tests in that it tests small
portions of code in isolation. Unit tests may be written against functions,
classes, or entire modules, but they test the behavior of the code in question
*and no more*. Thus, if the code makes database queries or network connections,
these are simulated in a controlled way by *mocking* those resources. The goal is to be
absolutely sure that, if a test fails, it's because of the code being tested and
not due to some unrelated code or resource.

It should be clear, then, how unit tests are helpful while refactoring. Since
only the internal structure of the code is changing, tests that examine the
code's output should still pass. If such a test fails, it means that the
refactoring introduced unintended behavior. Sometimes you'll need to make
changes to your tests themselves, of course, depending on the scope of the code
changes you're making. In general, though, passing unit tests is a good litmus
test for determining if your refactoring broke anything.

Lastly, your unit tests should be *automated* so that running them and
interpreting the results requires no thought on your part. Just kick off the
tests and make sure all the tests still pass. If you need to manually run
specific tests based on what part of the system you're changing, you run the
risk of running the wrong tests or missing a bug introduced in a portion of the
code you didn't intend to affect (and thus didn't test). Like most developer
productivity tools, the purpose is to reduce the cognitive burden on the
developer and increase reliability and repeatability.
"""

pass ##!
