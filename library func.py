def library:
    while True:
        print('menu')
        print(1.add books)
        print(2.show books)
        print(3.issue books)
        print(4.return books)
        print(5.exit)books=[]
issued_books=[]

#add function
def add_books():
    name = input("enter the book name:")
    books.append(name)
    print(name,"is added successfully")

#show books
def show_books(): 
    if len(books)==0:
        print("no book available")
        print(books)
    else:
        print("available books")
        for b in books
        print(b)
    
        

#issue books
def issue_books():
    if len(books)==0:
        print("no books available")
        return
    else:
        show_books()
        name = input("enter the books name to be issued:")
        if name in books:
            issued_books.append(name)
            books.remove(name)
            print(name,"is successfully issued")
        else:
            print("book is not available")

#return books
def return_books():
    name = input("enter the books name to return:")
    if name in issued_books:
        books.append(name)
        issued_books.remove(name)
        print(name,"is successfully returned")
    else:
        print("no book issued")
def library():
    while True:
        print("menu")
        print("1.add books")
        print("2.show books")
        print("3.issue books")
        print("4.return books")
        print("5.exit")
        choice = int(input("enter your choice:"))
        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_books()
        elif choice == 4:
            return_books()
        elif choice == 5:
            print("thank you!")
            break