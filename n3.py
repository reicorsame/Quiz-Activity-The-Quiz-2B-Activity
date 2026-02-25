guests = int(input("Enter number of guests: "))
chairs = int(input("Enter number of chairs: "))

arrangements = 1

for i in range(chairs):
    arrangements = arrangements * (guests - i)

print("Number of possible arrangements:", arrangements)
