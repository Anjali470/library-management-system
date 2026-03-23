from book import Book
from member import Member

def main():

    book1 = Book(1, "Python Crash Course", "Eric Matthes", "123456", 3)
    book2 = Book(2, "Clean Code", "Robert Martin", "789012", 2)

    member1 = Member(101, "John", "john@email.com")

    book1.display_info()
    book2.display_info()
    member1.display_borrowed()

if __name__ == '__main__':
    main()

