from demo1 import Book

books = {}

while True:
    print("\n1. add book")
    print("2. delete book")
    print("3. displayy book")
    print("4. seach book")
    print("5. exit")

    ch = int(input("enter choice"))

    if ch == 1:
        bid = int(input("rnter id"))
        name = input("enter name ")
        price = float(input("enter price "))
        author = input("enter author")

        b = Book(bid, name, price, author)
        books[bid] = b
        print("book added")

    elif ch == 2:
        bid = int(input("enter id "))

        if bid in books:
            del books[bid]
            print("book deleted")
        else:
            print("book not found")

    elif ch == 3:
        for b in books.values():
            print(b.bid, b.name, b.price, b.author)

    elif ch == 4:
        bid = int(input("enter id"))

        if bid in books:
            b = books[bid]
            print(b.bid, b.name, b.price, b.author)
        else:
            print("book no fund")

    elif ch == 5:
        break

    else:
        print("invalid choice")