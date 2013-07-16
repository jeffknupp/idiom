"""
Use `collections.namedtuple` to make `tuple`-heavy code more clear
The `tuple` is a fantastically useful data structure in Python. Many libraries
use ``tuples`` to represent data which is logically arranged in a spreadsheet-like 
structure. Most database libraries, for example, use ``tuples`` to represent a
single row in a database table. Queries that return multiple rows are
represented as lists of ``tuples``.

When working with ``tuples`` in this way, each index in the ``tuple`` has a
specific meaning. In our database example (where a `tuple` represents a
single result row) each index corresponds to a specific column. Writing
code that forces you to remember which index corresponds to which column (i.e. 
``result[3]`` is the ``salary`` column) is confusing and error prone.

Luckily, the `collections` module has an elegant solution: ``collections.namedtuple``.
A `namedtuple` is a normal `tuple` with a few extra capabilities. Most importantly,
``namedtuples`` give you the ability to access fields by names rather than by index.

`collections.namedtuple` is a powerful tool for increasing the readability and
maintainability of code. The example above was but one of the *many* cases where
`collections.namedtuple` is useful.
"""

class DB():
    def cursor(self):
        return self

    def execute(self, query):
        return self
    
    def fetchall(self):
        return [('Jeff', 'Knupp', 'Engineering', 'Nobody', '1,000,000,000', 'Jan 1, 2013')]

db_connection = DB()

def test_harmful():
    """
    >>> test_harmful()
    Knupp, Jeff was hired on Jan 1, 2013 (for $1,000,000,000 per annum) into the Engineering department and reports to Nobody
    """

    # Assume the 'employees' table has the following columns:
    # first_name, last_name, department, manager, salary, hire_date
    def print_employee_information(db_connection):
        db_cursor = db_connection.cursor()
        results = db_cursor.execute('select * from employees').fetchall()
        for row in results:
            # It's basically impossible to follow what's getting printed
            print(row[1] + ', ' + row[0] + ' was hired '
            'on ' + row[5] + ' (for $' + row[4] + ' per annum)'
            ' into the ' + row[2] + ' department and reports to ' + row[3])

    print_employee_information(DB()) ##X

def test_idiomatic():
    """
    >>> test_idiomatic()
    Knupp, Jeff was hired on Jan 1, 2013 (for $1,000,000,000 per annum) into the Engineering department and reports to Nobody
    """
    # Assume the 'employees' table has the following columns:
    # first_name, last_name, department, manager, salary, hire_date
    from collections import namedtuple

    EmployeeRow = namedtuple('EmployeeRow', ['first_name',
    'last_name', 'department', 'manager', 'salary', 'hire_date'])

    EMPLOYEE_INFO_STRING = '{last}, {first} was hired on {date} \
(for ${salary} per annum) into the {department} department and reports to \
{manager}'

    def print_employee_information(db_connection):
        db_cursor = db_connection.cursor()
        results = db_cursor.execute('select * from employees').fetchall()
        for row in results:
            employee = EmployeeRow._make(row)
            
            # It's now almost impossible to print a field in the wrong place
            print(EMPLOYEE_INFO_STRING.format(
                last=employee.last_name, 
                first=employee.first_name,
                date=employee.hire_date, 
                salary=employee.salary, 
                department=employee.department,
                manager=employee.manager))

    print_employee_information(DB()) ##X
