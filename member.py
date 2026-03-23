from book import Book

class Member:

    def __init__(self, member_id, name, email, borrowed_books = None):
        self.__member_id = member_id
        self.__name = name
        self.__email = email
        self.__borrowed_books = list(borrowed_books) if borrowed_books else []

    @property
    def member_id(self):
        return self.__member_id

    @property
    def name(self):
        return self.__name

    @property
    def email(self):
        return self.__email

    @property
    def borrowed_books(self):
        return self.__borrowed_books

    def borrow_book(self, book: Book):
        success, msg = book.borrow()
        if success:
            self.__borrowed_books.append(book)
        return msg

    def return_book(self, book: Book):
        if book in self.__borrowed_books:
            self.__borrowed_books.remove(book)
            book.return_book()
            return 'Book returned successfully'
        return 'Book is not borrowed'

    def display_borrowed(self):
        if not self.__borrowed_books:
            print('This member did not borrow any book')
        else:
            for book in self.__borrowed_books:
                print(f'- {book}')


    def __str__(self):
        books = [book.title for book in self.__borrowed_books]
        return f'[member_id: {self.__member_id}] {self.__name}, [email: {self.__email}], [borrowed_books: {books}]'

