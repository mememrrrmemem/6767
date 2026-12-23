from math import *

m = float(input())
n = float(input())

z1 = ((m - 1) * sqrt(m) - (n - 1) * sqrt(n)) / sqrt(m**3 * n + n * m + m**2 - m)
z2 = (sqrt(m) - sqrt(n)) / m

print(round(z1, 4))
print(round(z2, 4))
