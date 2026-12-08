n = int(input("Enter number of coins: "))
numbers = list(map(int, input().split()))

result = 0

for i in numbers:
    result = result ^ i

print(result)