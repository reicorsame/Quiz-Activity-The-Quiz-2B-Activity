import math

# Check prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n))+1):
        if n % i == 0:
            return False
    return True

# GCD
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Input
N = int(input("Enter N (number of Fibonacci terms): "))

# Fibonacci series
fib = [0, 1]
for i in range(2, N):
    fib.append(fib[i-1] + fib[i-2])

print("\nFibonacci series up to Nth term:")
print(fib[:N])

# Property a
if N < 10:
    print("\nProperty a: Not enough terms to check (need at least 10)")
else:
    prop_a = all(sum(fib[i:i+10]) % 11 == 0 for i in range(len(fib)-9))
    print("\nProperty a: Sum of any 10 consecutive Fibonacci numbers divisible by 11 ->", prop_a)

# Property b
if N < 2:
    print("Property b: Not enough terms to check (need at least 2)")
else:
    prop_b = all(gcd(fib[i-1], fib[i]) == 1 for i in range(1, N))
    print("Property b: Every two consecutive Fibonacci numbers are co-prime ->", prop_b)

# Property c
if N < 3:
    print("Property c: Not enough terms to check (need at least 3)")
else:
# Check n from 1 to N-2 to avoid index out of range
    prop_c = all(sum(fib[:n]) == fib[n+1]-1 for n in range(1, N-1))
    print("Property c: Sum of first n Fibonacci numbers = Fib(n+2) - 1 ->", prop_c)

# Property d
if N < 2:
    print("Property d: Not enough terms to check (need at least 2)")
else:
    prop_d = True
    for pos in range(1, N+1):
        if not is_prime(pos) and fib[pos-1] > 1:
            if is_prime(fib[pos-1]):
                prop_d = False
                break
    print("Property d: Fibonacci numbers in composite positions are composite ->", prop_d)