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
emulate the exact functionality, we can take advantage of the fact that
functions are first-class object and can be stored as values in a `dict`.
Returning to the calculator example, storing the string operator (e.g. "+") as
the key and it's associated function as the value, we arrive at a clear, readable
way to achieve the same functionality as `switch...case`.

This idiom is useful for more than just picking a function to dispatch using a
string key. It can be generalized to *anything* that can be used as a `dict`
key, which in Python is just about everything. Using this method, one could 
create a Factory class that chooses which type to instantiate via a parameter.
Or it could be used to store states and their transitions when building a state
machine. Once you fully appreciate the power of "everything is an object",
you'll find elegant solutions to once-difficult problems.
"""

def test_harmful():
    def apply_operation(left_operand, right_operand, operator):
        if operator == '+':
            return left_operand + right_operand
        elif operator == '-':
            return left_operand - right_operand
        elif operator == '*':
            return left_operand * right_operand
        elif operator == '/':
            return left_operand / right_operand

    assert apply_operation(1, 2, '+') == 3
    assert apply_operation(1, 2, '-') == -1
    assert apply_operation(2, 2, '*') == 4
    assert apply_operation(9, 3, '/') == 3
    
def test_idiomatic():
    def apply_operation(left_operand, right_operand, operator):
        import operator as op
        operator_mapper = {'+': op.add, '-': op.sub, 
                '*': op.mul, '/': op.truediv}
        return operator_mapper[operator](left_operand, right_operand)

    assert apply_operation(1, 2, '+') == 3
    assert apply_operation(1, 2, '-') == -1
    assert apply_operation(2, 2, '*') == 4
    assert apply_operation(9, 3, '/') == 3
