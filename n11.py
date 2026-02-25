numbers = []

for i in range(5):
    num = int(input("Enter an integer: "))
    numbers.append(num)

numbers.sort()
print("Lowest to Highest:", numbers)

numbers.reverse()
print("Highest to Lowest:", numbers)