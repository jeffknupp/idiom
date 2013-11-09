"""
Avoid placing multiple statements on a single line
Though the language definition allows one to use `;`
to delineate statements, doing so without reason makes one's
code harder to read. When multiple statements occur on the same
line as an ``if``, ``else``, or ``elif``, the situation is even
further confused.
"""



my_list = ['hello', 'there', 'jeff']

def test_idiomatic():
    for element in my_list: 
        print(element)
        print('--------')

def test_harmful():
    for element in my_list: print (element); print ('--------')
