from math import *

flag = 0
print('Введите координаты X и Y для точки:')
x = float(input('X='))
y = float(input('Y='))

if (x >= abs(y)) and (y >= (x - 2)**2 - 3):
    flag = 1
else:
    flag = 0

print("Точка X={0: 6.2f} Y={1: 6.2f}".format(x, y), end=" ")
if flag:
    print("попадает", end=" ")
else:
    print("не попадает", end=" ")
print("в область.")
