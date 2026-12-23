from math import *
import turtle as tr
import random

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

aX = [-2, 6]
aY = [-5, 6]

Dx = 800
Dy = Dx / ((aX[1] - aX[0]) / (aY[1] - aY[0]))

tr.setup(Dx, Dy)
tr.setworldcoordinates(aX[0], aY[0], aX[1], aY[1])
tr.title("Метод Монте-Карло (Задание 2)")
tr.speed(0)
tr.tracer(0)

tr.penup()
tr.goto(2, 5)
tr.write("Метод Монте-Карло", align="center", font=("Arial", 14, "bold"))
tr.penup()

DrawAxis(aX, 'X')
DrawAxis(aY, 'Y')

tr.color("black")
tr.pensize(2)

x_line = -2
tr.up()
tr.goto(x_line, -x_line)
tr.down()
while x_line <= 0:
    tr.goto(x_line, -x_line)
    x_line += 0.1
while x_line <= 5:
    tr.goto(x_line, x_line)
    x_line += 0.1

x_par = -1
tr.up()
tr.goto(x_par, (x_par - 2)**2 - 3)
tr.down()
while x_par <= 5:
    tr.goto(x_par, (x_par - 2)**2 - 3)
    x_par += 0.1

N = 10000
hits = 0

for i in range(N):
    x = random.uniform(aX[0], aX[1])
    y = random.uniform(aY[0], aY[1])
    
    if (y <= x) and (y >= -x) and (y >= (x - 2)**2 - 3):
        tr.color("green")
        hits += 1
    else:
        tr.color("red")
        
    tr.up()
    tr.goto(x, y)
    tr.dot(2)

tr.update()

S_box = (aX[1] - aX[0]) * (aY[1] - aY[0])
S_mc = (hits / N) * S_box

S_true = 0.0
dx = 0.001
x = 0.0
while x < 4.791:
    y_upper = x
    y_lower = max(-x, (x - 2)**2 - 3)
    if y_upper > y_lower:
        S_true = S_true + (y_upper - y_lower) * dx
    x = x + dx

percent = (S_mc / S_true) * 100

print("Оценка площади (S_mc): {0:.4f}".format(S_mc))
print("Реальная площадь (S_true): {0:.4f}".format(S_true))
print("Точность: {0:.2f}%".format(percent))

tr.hideturtle()
tr.done()
