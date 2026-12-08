D = [2000, 500, 200, 100, 50, 20, 10, 5]

amount = int(input("Enter amount: "))

for i in D:
    if amount >= i:
        count = amount // i
        amount = amount % i
        print(i, ":", count)