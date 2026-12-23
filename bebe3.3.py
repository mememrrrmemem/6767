from math import *

print('Введите Xbeg, Xend, Dx и Eps')
xb = float(input('Xbeg='))
xe = float(input('Xend='))
dx = float(input('Dx='))
eps = float(input('Eps='))

print("+----------+----------+----------+")
print("I     X    I     Y    I    N     I")
print("+----------+----------+----------+")

xt = xb
while xt <= xe:
    if abs(xt) >= 1:
        print("I{0: 7.2f} I Ошибка!  I (|x|>=1) I".format(xt))
        xt = xt + dx
        continue

    an = xt
    n = 0
    y = an
    
    while True:
        k = ((2*n + 1)**2 * xt**2) / ((2*n + 2) * (2*n + 3))
        an = an * k
        y = y + an
        n = n + 1
        if abs(an) < eps:
            break
            
    result_y = pi/2 - y
    
    print("I{0: 7.2f} I{1: 7.3f} I{2: 6} I".format(xt, result_y, n))
    xt = xt + dx

print("+----------+----------+----------+")
