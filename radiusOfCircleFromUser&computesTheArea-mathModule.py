import math as M
radius = float(input("Enter radius: "))
area = M.pi*radius*radius
circumference=2*M.pi*radius
print('Area of circle = ',format(area, '2f'))
print('Circumference of circle =',format(circumference,'.2f'))
