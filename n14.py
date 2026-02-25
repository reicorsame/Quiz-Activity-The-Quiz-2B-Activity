import math

# Input A, B, C
A = float(input("Enter A: "))
B = float(input("Enter B: "))
C = float(input("Enter C: "))

# Vertex
h = -B / (2*A)
k = A*h**2 + B*h + C
print("\nVertex: ({}, {})".format(h, k))

# Focus
# For parabola y = Ax^2 + Bx + C, focus formula: (h, k + 1/(4A))
f_y = k + 1/(4*A)
print("Focus: ({}, {})".format(h, f_y))

# Latus rectum
latus = 1/abs(A)
print("Latus Rectum length:", latus)

# X intercepts 
discriminant = B**2 - 4*A*C
if discriminant < 0:
    print("No real X-intercepts")
elif discriminant == 0:
    x_intercept = -B/(2*A)
    print("One X-intercept:", x_intercept)
else:
    x1 = (-B + math.sqrt(discriminant))/(2*A)
    x2 = (-B - math.sqrt(discriminant))/(2*A)
    print("X-intercepts:", x1, "and", x2)

# Y intercept 
y_intercept = C
print("Y-intercept:", y_intercept)

# Slope at a given point 
x_point = float(input("Enter x to find slope at that point: "))
slope = 2*A*x_point + B
print("Slope at x = {}: {}".format(x_point, slope))