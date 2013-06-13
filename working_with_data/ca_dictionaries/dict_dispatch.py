"""
Use a `dict` as a substitute for a `switch...case` statement
Unlike many other languages, Python doesn't have a `switch...case` construct.
Typically, `switch` inspects the value of an expression and jumps to the `case`
statement with the given value. It's a shortcut for calling a single piece of
code out of a number of possibilities based on a runtime value. For example,
if we're writing a command-line based calculator, a switch statement may be
used on the operator typed by the user. "+" would call the `addition()`
function, "*" the `multiplication()` function, and so on.

The naive alternative in Python is to write a series of `if...else` statements.
This gets old quickly. Thankfully, functions are first-class objects in Python,
so we can treat them the same as any other variable. *This is a very powerful
concept*, and many other powerful concepts use first-class functions as a
building block.

So how does this help us with `switch...case` statements? Rather than trying to
emulate the exact functionality 
