"""
Use Inline Documentation Sparingly
Novice programmers, if they document at all, tend to *over* document their code.
Writing an appropriate `docstring` is one thing, but writing inline comments
about almost every line of code is quite another. Too much documentation is
*more* of a burden on readers and maintainers than none at all. Your goal should
be to write self-documenting code. Idiomatic Python is so clear that it reads as
if it *were* documentation. If you frequently find the need to document a single
line or small set of lines, it's an indication your code isn't as clear as it
should be. Worse, if you come back and make changes in a month, you need to
remember to change the documentation *and* the code. The only thing worse than
too much documentation is **wrong** documentation.
"""

def test_harmful():
    def calculate_mean(numbers):
        """Return the mean of a list of numbers"""

        # If the list is empty, we have no mean!
        if not numbers:
            return 0

        # A variable to keep track of the running sum
        total = 0

        # Iterate over each number in the list
        for number in numbers:
            total += number

        # Divide the sum of all the numbers by how 
        # many numbers were in the list
        # to arrive at the sum. Return this value.
        return total / len(numbers)

    assert calculate_mean([1, 2, 3, 4, 5]) == 3

def test_idiomatic():
    def calculate_mean(numbers):
        """Return the mean of a list of numbers"""
        return sum(numbers) / len(numbers)

    assert calculate_mean([1, 2, 3, 4, 5]) == 3
