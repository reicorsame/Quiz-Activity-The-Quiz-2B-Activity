import math

x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))
x3 = float(input("Enter x3: "))
y3 = float(input("Enter y3: "))

a = x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2)

if a == 0:
    print("\nPoints are collinear")
    
    print("Point 1:", x1, y1)
    print("Point 2:", x2, y2)
    print("Point 3:", x3, y3)
    
    if x2 != x1:
        m = (y2 - y1) / (x2 - x1)
        b = y1 - m*x1
        print("Line equation: y =", m, "x +", b)
    else:
        print("Line equation: x =", x1)

    print("Midpoint P1-P2:", (x1+x2)/2, (y1+y2)/2)
    print("Midpoint P2-P3:", (x2+x3)/2, (y2+y3)/2)
    print("Midpoint P1-P3:", (x1+x3)/2, (y1+y3)/2)

    if x2 != x1:
        pm = -1/m
        print("Perpendicular through P1: y =", pm, "x +", y1-pm*x1)
        print("Perpendicular through P2: y =", pm, "x +", y2-pm*x2)
        print("Perpendicular through P3: y =", pm, "x +", y3-pm*x3)
    else:
        print("Perpendicular through P1: y =", y1)
        print("Perpendicular through P2: y =", y2)
        print("Perpendicular through P3: y =", y3)

else:
    print("\nPoints are NOT collinear")
    
    print("Point 1:", x1, y1)
    print("Point 2:", x2, y2)
    print("Point 3:", x3, y3)
    
    print("Distance P1-P2:", math.sqrt((x2-x1)**2 + (y2-y1)**2))
    print("Distance P2-P3:", math.sqrt((x3-x2)**2 + (y3-y2)**2))
    print("Distance P1-P3:", math.sqrt((x3-x1)**2 + (y3-y1)**2))
    
    print("Triangle area:", abs(a)/2)
    
    print("Parallelogram point 1:", x1+x3-x2, y1+y3-y2)
    print("Parallelogram point 2:", x1+x2-x3, y1+y2-y3)
    print("Parallelogram point 3:", x2+x3-x1, y2+y3-x1)
