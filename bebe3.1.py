from math import *

xb = float(input('Xbeg='))
xe = float(input('Xend='))
dx = float(input('Dx='))

print("Xbeg={0: 7.2f} Xend={1: 7.2f}".format(xb, xe))
print("   Dx={0: 7.2f}".format(dx))

print("+----------+----------+")
print("I    X     I    Y     I")
print("+----------+----------+")
xt = xb
while xt <= xe:
    if xt <= 0:
        y = -0.5 * xt
    elif 0 < xt < 4:
        y = sqrt(4 - (xt - 2)**2)
    else: # xt >= 4
        y = -0.5 * xt + 2
        
    print("I{0: 7.2f} I{1: 7.2f} I".format(xt, y))
    
    xt += dx

print("+----------+----------+")
