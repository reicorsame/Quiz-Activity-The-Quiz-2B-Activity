# Input N
N = int(input("Enter N (number of terms): "))

sequence = []
total = 0

for i in range(N):
    term = (2*i + 1) * (-1)**i 
    sequence.append(term)
    total += term

# Display results
print("\nThe sequence is:")
print(sequence)

print("\nSum of the sequence:", total)