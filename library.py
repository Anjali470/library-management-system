from book import Book
from member import Member

class Library:

    def __init__(self):
        self.__books = []
        self.__members = []

    def __find_book_by_id(self, book_id):
        for book in self.__books:
            if book.book_id == book_id:
                return book
        return None

    def __find_member_by_id(self, member_id):
        for member in self.__members:
            if member.member_id == member_id:
                return member
        return None

    def add_book(self, book: Book):
        existing = self.__find_book_by_id(book.book_id)
        if existing:
            existing.increase_copies()
            return "Book already exists. Increasing the copies"
        self.__books.append(book)
        return "Book added."

    def add_member(self, member: Member):
        existing = self.__find_member_by_id(member.member_id)
        if existing:
            return "Member already exists"
        self.__members.append(member)
        return "Member added."

    def search_book(self, query):
        results = []
        query_lower = query.lower()
        for book in self.__books:
            if query_lower in book.title.lower() or query_lower in book.author.lower():
                results.append(book)
        return results

    def issue_book(self, member_id, book_id):
        member = self.__find_member_by_id(member_id)
        if member is None:
            return "Member not found."
        book = self.__find_book_by_id(book_id)
        if book is None:
            return "Book not found."
        return member.borrow_book(book)

    def return_book(self, member_id, book_id):
        member = self.__find_member_by_id(member_id)
        if member is None:
            return "Member not found."
        book = self.__find_book_by_id(book_id)
        if book is None:
            return "Book not found."
        return member.return_book(book)

    def display_all_books(self):
        if not self.__books:
            print("No Books are available")
        else:
            print("==Books in Library==")
            for book in self.__books:
                print(book)

    def display_all_members(self):
        if not self.__members:
            print("No Members are available")
        else:
            print("==Library Members==")
            for member in self.__members:
                print(member)
