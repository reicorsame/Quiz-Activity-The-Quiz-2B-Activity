# Input values for 3x3 matrix

print("Enter values for 3x3 matrix:")

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

d = float(input("d: "))
e = float(input("e: "))
f = float(input("f: "))

g = float(input("g: "))
h = float(input("h: "))
i = float(input("i: "))

# Compute determinant
det = a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)

print("Determinant =", det)