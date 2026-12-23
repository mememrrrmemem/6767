import numpy as np

def MakeMatr(n, a=-10, b=10):
    Matr = a + (b - a) * np.random.random(size=(n, n))
    return Matr

def SaveMatr(filename, Matr, header_text):
    np.savetxt(filename, Matr, fmt='%8.4f', header=header_text, encoding="utf-8")

n = 4
tstMatr = MakeMatr(n)
SaveMatr("lab5_in.txt", tstMatr, "Исходная матрица:")

MyMatr = np.loadtxt("lab5_in.txt", dtype=np.float64, ndmin=2, encoding="utf-8")

nRow, nCol = MyMatr.shape
max_val = MyMatr[0, 0]
max_col = 0
min_val = MyMatr[0, 0]
min_col = 0

for i in range(nRow):
    for j in range(nCol):
        if MyMatr[i, j] > max_val:
            max_val = MyMatr[i, j]
            max_col = j
        if MyMatr[i, j] < min_val:
            min_val = MyMatr[i, j]
            min_col = j

for i in range(nRow):
    temp = MyMatr[i, max_col]
    MyMatr[i, max_col] = MyMatr[i, min_col]
    MyMatr[i, min_col] = temp

diag_sum = 0.0
for i in range(nRow):
    diag_sum += MyMatr[i, i]

SaveMatr("lab5_out.txt", MyMatr, "Матрица после обмена столбцов:")

fh_o = open("lab5_out.txt", "a", encoding="utf-8")
fh_o.write("Сумма элементов главной диагонали = {0:.4f}\n".format(diag_sum))
fh_o.close()

print("Готово!")
