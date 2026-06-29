#Library Management System (Best Project)

from abc import ABC, abstractmethod

class LibraryItem(ABC): # Parent

    def __init__(self, title, available):
        self.title = title
        self.available = available

    @abstractmethod
    def borrow(self): # Abstract method
        pass

    @abstractmethod
    def return_item(self): # Abstract method
        pass

class Book(LibraryItem):
    
    def __init__(self, title, available, author, pages):
        super().__init__(title, available)
        self.author = author
        self.pages = pages

    def borrow(self): # Abstract method
        self.available = False

    def return_item(self): # Abstract method
        self.available = True

class Magazine(LibraryItem):
    
    def __init__(self, title, available, issue_number):
        super().__init__(title, available)
        self.issue_number = issue_number

    def borrow(self): # Abstract method
        self.available = False

    def return_item(self): # Abstract method
        self.available = True

class DVD(LibraryItem):
    
    def __init__(self, title, available, duration):
        super().__init__(title, available)
        self.duration = duration

    def borrow(self): # Abstract method
        self.available = False

    def return_item(self): # Abstract method
        self.available = True


class Library:

    def __init__(self):
        self.books = []
        self.magazine = []
        self.dvd = []

# basic functions
def choice_type():
    print(f"""
1.Book
2.Magazine
3.DVD
""")
    option = input('Enter item type\n=')
    return option

library = Library()

while True:

    print(f"""
1.Add Item
2.Show Items
3.Borrow
4.Return
5.Search by Title
6.Exit
""")
    
    choice = int(input('Enter choice\n='))

    if choice == 1: # Add Items
        option = choice_type()
        if option == '1':
            title = input('Enter Title\n=')
            available = True
            author = input('Enter Author name\n=') 
            pages = input('Enter pages\n=')
            book = Book(title, available, author, pages)            
            library.books.append(book)
        if option == '2':
            title = input('Enter Title\n=')
            available = True
            issue_number = input('Enter issue_number\n=')
            magazine = Magazine(title, available, issue_number)            
            library.magazine.append(magazine)
        if option == '3':
            title = input('Enter Title\n=')
            available = True
            duration = input('Enter duration\n=')
            dvd = DVD(title, available, duration)            
            library.dvd.append(dvd)

    elif choice == 2: # Show Details
        option = choice_type()
        if option == '1':
            print(f'*** Books ***\n\n')
            for item in library.books:
                print(f'Title: {item.title}, Author: {item.author}, Pages: {item.pages}, Available: {item.available}')
        if option == '2':
            print(f'*** Magazines ***\n\n')
            for item in library.magazine:
                print(f'Title: {item.title}, Author: {item.issue_number}')
        if option == '3':
            print(f'*** DVD ***\n\n')
            for item in library.dvd:
                print(f'Title: {item.title}, Author: {item.duration}')

    elif choice == 3: # Borrow Items
        option = choice_type()
        if option == '1':            
            title = input('Enter book title\n=')
            for item in library.books:
                if item.title == title and item.available:
                    item.borrow()
                    print('Borrowed successful')
                    break
            else:
                print('Book is not available to borrow')
        if option == '2':            
            title = input('Enter magazine title\n=')
            for item in library.magazine:
                if item.title == title and item.available:
                    item.borrow()
                    print('Borrowed successful')
                    break
            else:
                print('magazine is not available to borrow')
        if option == '3':            
            title = input('Enter DVD title\n=')
            for item in library.dvd:
                if item.title == title and item.available:
                    item.borrow()
                    print('Borrowed successful')
                    break
            else:
                print('DVD is not available to borrow')

    elif choice == 4: # Return Items
        option = choice_type()

        if option == '1':
            title = input('Enter book title\n=')
            for item in library.books:
                if item.title == title and not item.available:
                    item.return_item()
                    print('Book returned successfully')
                    break

            else:
                print('Book is not borrrowed at all')
        elif option == '2':
            title = input('Enter magazine title\n=')
            for item in library.magazine:
                if item.title == title and not item.available:
                    item.return_item()
                    print('Magazine returned successfully')
                    break

            else:
                print('Magazine is not borrrowed at all')
        elif option == '3':
            title = input('Enter DVD title\n=')
            for item in library.dvd:
                if item.title == title and not item.available:
                    item.return_item()
                    print('DVD returned successfully')
                    break

            else:
                print('DVD is not borrrowed at all')

    elif choice == 5: # Search by Title
        option = choice_type()

        if option == '1':
            title = input('Enter book title\n=')
            for item in library.books:
                if item.title.lower() == title.lower():
                    print('Book Found')
                    break
            else:
                print('Book not Found')
        elif option == '2':
            title = input('Enter Magazine title\n=')
            for item in library.magazine:
                if item.title.lower() == title.lower():
                    print('Magazine Found')
                    break
            else:
                print('Magazine not Found')
        elif option == '3':
            title = input('Enter DVD title\n=')
            for item in library.dvd:
                if item.title.lower() == title.lower():
                    print('DVD Found')
                    break
            else:
                print('DVD not Found')

    elif choice == 6:
        break

    else:
        print('Invalid Choice')
                
