class Book:

    def __init__(self, book_id, title, author, isbn, copies_available):
        self.__book_id = book_id
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__copies_available = copies_available

    @property
    def book_id(self):
        return self.__book_id

    @property
    def title(self):
        return self.__title

    @property
    def author(self):
        return self.__author

    @property
    def isbn(self):
        return self.__isbn

    @property
    def copies_available(self):
        return self.__copies_available

    def __str__(self):
        return f'[book_id: {self.__book_id}] {self.__title} by {self.__author} [isbn: {self.__isbn}] {self.__copies_available} available.'

    def borrow(self):
        if self.__copies_available:
            self.__copies_available -= 1
            return True, 'Book borrowed successfully.'
        return False, 'Copies not available.'

    def return_book(self):
        self.__copies_available += 1
        return 'Book borrowed successfully.'

    def display_info(self):
        print(self)

    def increase_copies(self):
        self.__copies_available += 1