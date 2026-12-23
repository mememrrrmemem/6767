from math import *
import turtle as tr

def Fun1(x):
    if x <= 0:
        y = -0.5 * x
    elif 0 < x < 4:
        y = sqrt(4 - (x - 2)**2)
    else:
        y = -0.5 * x + 2
    return y

def DrawAxis(txy, ax='X'):
    a = txy[0]
    b = txy[1]
    tr.up()
    if ax == 'X':
        tr.goto(a, 0)
        tr.down()
        tr.goto(b, 0)
    else:
        tr.goto(0, a)
        tr.down()
        tr.goto(0, b)

def DrawMark(txy, ax='X'):
    a = int(txy[0])
    b = int(txy[1]) + 1
    tr.up()
    for t in range(a, b):
        if ax == 'X':
            tr.goto(t, 0)
            tr.down()
            tr.goto(t, 0.1)
            tr.up()
            tr.goto(t, -0.4)
            tr.write(str(t), align="center")
        else:
            tr.goto(0, t)
            tr.down()
            tr.goto(0.1, t)
            tr.up()
            tr.goto(-0.5, t)
            tr.write(str(t), align="center")

aX = [-6, 8]
aY = [-2, 4]

Dx = 800
Dy = Dx / ((aX[1] - aX[0]) / (aY[1] - aY[0]))

tr.setup(Dx, Dy)
tr.setworldcoordinates(aX[0], aY[0], aX[1], aY[1])
tr.title("График функции (Задание 1)")
tr.speed(0)

tr.penup()
tr.goto(0, 3.5)
tr.write("График функции", align="center", font=("Arial", 14, "bold"))
tr.penup()

DrawAxis(aX, 'X')
DrawAxis(aY, 'Y')
DrawMark(aX, 'X')
DrawMark(aY, 'Y')

Nmax = 1000
dx = (aX[1] - aX[0]) / Nmax
x = aX[0]
y = Fun1(x)

tr.up()
tr.goto(x, y)
tr.down()
tr.color("blue")
tr.pensize(2)

for i in range(Nmax):
    x = x + dx
    y = Fun1(x)
    tr.goto(x, y)

tr.hideturtle()
tr.done()
