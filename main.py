from book import Book
from member import Member
from library import Library

def main():

    # library = Library()
    #
    # book1 = Book(1, "Python Crash Course", "Eric Matthes", "123456", 3)
    # book2 = Book(2, "Clean Code", "Robert Martin", "789012", 2)
    #
    # member1 = Member(101, "John", "john@email.com")
    #
    # book1.display_info()
    # book2.display_info()
    # member1.display_borrowed()
    #
    # library.add_book(book1)
    # library.add_book(book2)
    # library.add_member(member1)
    #
    # library.issue_book(101, 1)  # John borrows Python Crash Course
    # library.display_all_books()

    from book import Book
    from member import Member
    from library import Library

    def main():
        # Create library
        library = Library()

        # Create books
        book1 = Book(1, "Python Crash Course", "Eric Matthes", "123456", 3)
        book2 = Book(2, "Clean Code", "Robert Martin", "789012", 2)
        book3 = Book(3, "Atomic Habits", "James Clear", "345678", 1)

        # Create members
        member1 = Member(101, "John", "john@email.com")
        member2 = Member(102, "Alice", "alice@email.com")

        # Add books
        print(library.add_book(book1))
        print(library.add_book(book2))
        print(library.add_book(book3))

        # Add members
        print(library.add_member(member1))
        print(library.add_member(member2))

        print("\n--- Display All Books ---")
        library.display_all_books()

        print("\n--- Display All Members ---")
        library.display_all_members()

        # Issue book
        print("\n--- Issue Book ---")
        print(library.issue_book(101, 1))  # John borrows book1
        print(library.issue_book(102, 2))  # Alice borrows book2

        print("\n--- Books After Issue ---")
        library.display_all_books()

        print("\n--- Member Borrowed Books ---")
        member1.display_borrowed()
        member2.display_borrowed()

        # Return book
        print("\n--- Return Book ---")
        print(library.return_book(101, 1))

        print("\n--- Books After Return ---")
        library.display_all_books()

        print("\n--- Member Borrowed Books After Return ---")
        member1.display_borrowed()

        # Search book
        print("\n--- Search Book (keyword: 'python') ---")
        results = library.search_book("python")
        for book in results:
            print(book)

    if __name__ == "__main__":
        main()

if __name__ == '__main__':
    main()

