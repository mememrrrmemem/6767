import numpy as np

def MakeMat(n, a, b):
    """Инициализация квадратной матрицы NxN случайными числами в диапазоне [a, b]"""
    Mat = (b - a) * np.random.random((n, n)) + a
    return Mat

def PrintMat(Mat):
    """Вывод матрицы на экран"""
    nRow, nCol = Mat.shape
    for i in range(nRow):
        for j in range(nCol):
            print("{0: 7.3f}".format(Mat[i, j]), end=" ")
        print()
    print()

def FindMaxMinCols(Mat):
    """Поиск максимального и минимального элементов и их столбцов (ручной алгоритм)"""
    nRow, nCol = Mat.shape
    max_val = Mat[0, 0]
    max_col = 0
    min_val = Mat[0, 0]
    min_col = 0
    
    for i in range(nRow):
        for j in range(nCol):
            if Mat[i, j] > max_val:
                max_val = Mat[i, j]
                max_col = j
            if Mat[i, j] < min_val:
                min_val = Mat[i, j]
                min_col = j
                
    return max_val, max_col, min_val, min_col

def SwapCols(Mat, col1, col2):
    """Обмен местами двух столбцов"""
    nRow, nCol = Mat.shape
    for i in range(nRow):
        temp = Mat[i, col1]
        Mat[i, col1] = Mat[i, col2]
        Mat[i, col2] = temp
    return Mat

def SumMainDiag(Mat):
    """Вычисление суммы элементов главной диагонали (ручной алгоритм)"""
    nRow, nCol = Mat.shape
    diag_sum = 0.0
    for i in range(nRow):
        diag_sum += Mat[i, i]
    return diag_sum

n = int(input("Введите размер матрицы (NxN): "))

MyMat = MakeMat(n, -10, 10)
print("\nИсходная матрица:")
PrintMat(MyMat)

max_v, max_c, min_v, min_c = FindMaxMinCols(MyMat)
print(f"Максимальный элемент: {max_v:.3f} (в столбце {max_c})")
print(f"Минимальный элемент: {min_v:.3f} (в столбце {min_c})")

MyMat = SwapCols(MyMat, max_c, min_c)
print("\nМатрица после обмена столбцов:")
PrintMat(MyMat)

diag_s = SumMainDiag(MyMat)
print(f"Сумма элементов главной диагонали: {diag_s:.3f}")
