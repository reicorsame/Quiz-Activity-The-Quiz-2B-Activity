import math

#INPUT SECTION 
print("Enter coordinates for P1 (x1, y1):")
x1 = float(input("x1: "))
y1 = float(input("y1: "))

print("Enter coordinates for P2 (x2, y2):")
x2 = float(input("x2: "))
y2 = float(input("y2: "))

print("Enter coordinates for P3 (x3, y3):")
x3 = float(input("x3: "))
y3 = float(input("y3: "))

print("Enter coordinates for P4 (x4, y4):")
x4 = float(input("x4: "))
y4 = float(input("y4: "))

#FIND SLOPE AND EQUATION OF LINE 1
if x2 - x1 != 0:
    m1 = (y2 - y1) / (x2 - x1)
    b1 = y1 - m1 * x1
    print("\nLine 1 equation: y =", m1, "x +", b1)
else:
    m1 = None
    print("\nLine 1 equation: x =", x1)

#FIND SLOPE AND EQUATION OF LINE 1
if x4 - x3 != 0:
    m2 = (y4 - y3) / (x4 - x3)
    b2 = y3 - m2 * x3
    print("Line 2 equation: y =", m2, "x +", b2)
else:
    m2 = None
    print("Line 2 equation: x =", x3)
    
    
# COINCIDENT
if m1 == m2:
    
    if m1 is None and x1 == x3:
        print("Coinciding Lines")
        
    elif m1 is not None and b1 == b2:
        print("Coinciding Lines")
        
    else:
        print("Parallel Lines")
        
# DISTANCE BETWEEN PARALLEL LINES
        if m1 is not None:
            distance = abs(b2 - b1) / math.sqrt(1 + m1**2)
            print("Distance between lines:", distance)
        else:
            distance = abs(x3 - x1)
            print("Distance between lines:", distance)

# INTERSECTING
else:
    
    print("Intersecting Lines")
    
# FIND INTERSECTION POINT
    if m1 is not None and m2 is not None:
        x = (b2 - b1) / (m1 - m2)
        y = m1 * x + b1
        
    elif m1 is None:
        x = x1
        y = m2 * x + b2
        
    elif m2 is None:
        x = x3
        y = m1 * x + b1
        
    print("Point of intersection:", (x, y))
    
    
# FIND ACUTE ANGLE
    if m1 is not None and m2 is not None:
        angle = abs((m2 - m1) / (1 + m1*m2))
        angle = math.degrees(math.atan(angle))
        print("Acute angle:", angle, "degrees")
        
    else:
        print("Acute angle: 90 degrees")