from math import *

f_create = open("lab1_in.txt", "wt")
f_create.write("4\n")
f_create.write("9\n")
f_create.close()

fi = open("lab1_in.txt", "rt")
m = float(fi.readline())
n = float(fi.readline())
fi.close()

z1 = ((m - 1) * sqrt(m) - (n - 1) * sqrt(n)) / sqrt(m**3 * n + n * m + m**2 - m)
z2 = (sqrt(m) - sqrt(n)) / m

fo = open("lab1_out.txt", "wt")
fo.write("z1 = {0}\n".format(round(z1, 4)))
fo.write("z2 = {0}\n".format(round(z2, 4)))
fo.close()

print("Готово!")
