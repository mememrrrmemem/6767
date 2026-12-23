from math import *
from random import *


f_create = open("lab4_in.txt", "wt")
f_create.write("8\n")
f_create.close()


fi = open("lab4_in.txt", "rt")
n = int(fi.readline())
fi.close()

if n > 30: n = 30
elif n < 5: n = 5

fo = open("lab4_out.txt", "wt")

fo.write("Начальное состояние\n")
mas = []
for i in range(n):
    mas.append(uniform(-5, 5))
    fo.write("{0: 7.3f} ".format(mas[i]))
fo.write("\n")

prod = 1.0
has_pos = False
for i in range(n):
    if mas[i] > 0:
        prod = prod * mas[i]
        has_pos = True
if not has_pos: prod = 0.0

min_idx = 0
for i in range(1, n):
    if mas[i] < mas[min_idx]:
        min_idx = i

sum_before = 0.0
for i in range(min_idx):
    sum_before = sum_before + mas[i]

even_mas = []
odd_mas = []
for i in range(n):
    if i % 2 == 0:
        even_mas.append(mas[i])
    else:
        odd_mas.append(mas[i])

for i in range(len(even_mas) - 1):
    for j in range(len(even_mas) - 1 - i):
        if even_mas[j] > even_mas[j+1]:
            temp = even_mas[j]
            even_mas[j] = even_mas[j+1]
            even_mas[j+1] = temp

for i in range(len(odd_mas) - 1):
    for j in range(len(odd_mas) - 1 - i):
        if odd_mas[j] > odd_mas[j+1]:
            temp = odd_mas[j]
            odd_mas[j] = odd_mas[j+1]
            odd_mas[j+1] = temp

e = 0
o = 0
for i in range(n):
    if i % 2 == 0:
        mas[i] = even_mas[e]
        e = e + 1
    else:
        mas[i] = odd_mas[o]
        o = o + 1

fo.write("Конечное состояние\n")
for i in range(n):
    fo.write("{0: 7.3f} ".format(mas[i]))
fo.write("\n")

fo.write("Произведение положительных = {0: 7.3f}\n".format(prod))
fo.write("Сумма до минимального = {0: 7.3f}\n".format(sum_before))
fo.close()

print("Готово!")
