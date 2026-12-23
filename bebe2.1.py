from math import *

print('Введите значение x:')
x = float(input('X='))

if x < -4 or x > 6:
    print
else:
   
    if x >= -4 and x < 0:
        y = -0.5 * x
    elif x >= 0 and x < 2:
        y = 2 - sqrt(4 - x**2)
    elif x >= 2 and x <= 4:
        y = sqrt(4 - (x - 2)**2)
    elif x > 4 and x <= 6:
        y = -0.5 * x + 2
    
    print("X={0:.2f}     Y={1:.2f}".format(x, y))
