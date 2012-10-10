####Chain functions to make a simple series of transformations more clear
When applying a sequence of transformations on a piece, *chaining* the calls
in a single expression is often more clear than creating a temporary variable
for each step of the transformation. Too much chaining, however, can make your 
code **more** difficult to follow. 'No more than three chained functions' is a
good rule of thumb.

######Harmful

    #!py
    book_info = 'THE THREE MUSKETEERS - ALEXANDRE DUMAS'
    formatted_book_info = str.lower(book_info)
    new_formatted_book_info = ''
    for word in formatted_book_info.split():
        if word == '-':
            new_formatted_book_info += 'by '
        else:
            new_formatted_book_info += str.capitalize(word) + ' '
    print (new_formatted_book_info)

######Idiomiatic

    #!py
    book_info = 'THE THREE MUSKETEERS - ALEXANDRE DUMAS'
    formatted_book_info = ' '.join([str.capitalize(word) for word in str.split(book_info)])
    formatted_book_info = formatted_book_info.replace('-', 'by')
    print (formatted_book_info)
