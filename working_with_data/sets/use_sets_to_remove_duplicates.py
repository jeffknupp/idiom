"""
Use sets to eliminate duplicate entries from ``Iterable`` containers
It's quite common to have a ``list`` or ``dict`` with duplicate values.
In a ``list`` of all surnames of employees at a large company, we're 
bound to encounter common surnames more than once in the list. If we 
need a list of all the *unique* surnames, we can use a ``set`` to do
the work for us. Three aspects of `sets` make them the perfect
answer to our problem:

1. A ``set`` contains only unique elements
1. Adding an already existing element to a ``set`` is essentially "ignored"
1. A ``set`` can be built from any ``Iterable``

Continuing the example, we may have an existing `display` function
that accepts a ``sequence`` and displays its elements in one of many formats.
After creating a ``set`` from our original ``list``, will we need to change
our `display` function? 

Nope. Assuming our `display` function is implemented reasonably, our 
``set`` can be used as a drop-in replacement for a ``list``.
This works thanks to the fact that a ``set``, like a ``list``, is an 
``Iterable`` and can thus be used in a ``for`` loop, ``list comprehension``, 
etc.
"""


employee_surnames = ['Knupp', 'Williams', 'Knupp', 'Simpson']

def test_harmful():
    unique_surnames = []
    for surname in employee_surnames:
        if surname not in unique_surnames:
            unique_surnames.append(surname)

    def display(elements, output_format='html'):
        if output_format == 'std_out':
            for element in elements:
                print(element)
        elif output_format == 'html':
            as_html = '<ul>'
            for element in elements:
                as_html += '<li>{}</li>'.format(element)
            return as_html + '</ul>'
        else:
            raise RuntimeError('Unknown format {}'.format(output_format))

    assert 'Knupp' in display(unique_surnames) 
    assert 'Simpson' in display(unique_surnames) 
    assert display(unique_surnames).count('Knupp') == 1

def test_idiomatic():

    unique_surnames = set(employee_surnames)

    def display(elements, output_format='html'):
            if output_format == 'std_out':
                for element in elements:
                    print(element)
            elif output_format == 'html':
                as_html = '<ul>'
                for element in elements:
                    as_html += '<li>{}</li>'.format(element)
                return as_html + '</ul>'
            else:
                raise RuntimeError('Unknown format {}'.format(output_format))


    assert 'Knupp' in display(unique_surnames) 
    assert 'Simpson' in display(unique_surnames) 
    assert display(unique_surnames).count('Knupp') == 1

