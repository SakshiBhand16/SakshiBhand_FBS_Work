from vehicle import *

while True:

    print("\n1. Two Wheeler")
    print("2. Three Wheeler")
    print("3. Four Wheeler")
    print("4. Heavy Vehicle")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 5:
        print("Thank You!")
        break

    persons = int(input("Enter number of persons: "))

    if ch == 1:
        v = TwoWheeler()

    elif ch == 2:
        v = ThreeWheeler()

    elif ch == 3:
        v = FourWheeler()

    elif ch == 4:
        v = HeavyVehicle()

    else:
        print("Invalid Choice")
        continue

    print("Total Toll:", v.calculate_toll(persons))