from random import randint
import numpy as np
from colorama import Fore, Style
def create_matrix(a, b, min=1, max=100):
    matrix = np.random.randint(min, max, size=(a, b))
    return matrix

class matrix:

    def __init__(self):
        self.matrix = None

    def __str__(self):
        if self.matrix is None:
            return print("Матрица не создана")
        else:
            return str(self.matrix)
        
    def create_matrix(self, a, b, min=1, max=100):
        self.matrix = np.random.randint(min, max, size=(a, b))
        print(f"Матрица: \n{self.matrix}")
        return self.matrix

    def hand_create_m(self):
        rows = input_n("rows")
        columns = input_n("columns")
        grid = []
        for i in range(rows):
            storage = []
            for x in range(columns):
                while True:
                    try:
                        x = int(input(f"Ввод числа {i+1} ряда и {x+1} столбца: "))
                        storage.append(x)
                        break
                    except Exception:
                        print("Введите целое положительное число")
                        continue
            grid.append(storage)

        self.matrix = np.array(grid)  
        print(f"Матрица: \n{self.matrix}")
        return self.matrix  
    
    def task_14(self):
        if self.matrix is None:
            return print("Матрица не создана")
        matrixabs = abs(self.matrix)
        try:   
            y = max([max(matrixabs[i]) for i in range(len(matrixabs))])
        except Exception:
            print("Пустая матрица?")
            return self.matrix
        
        self.matrix = np.round(self.matrix/y, decimals=2)
        print(f"Матрица разделена на больший по модулю ({y}), новая матрица: \n{self.matrix}")
        return self.matrix

    def task_16(self):
        if self.matrix is None:
            return print("Матрица не создана")
        rows = np.where(self.matrix == 10)[0]
        if len((np.unique(rows) + 1).tolist()) == 0:
            return print("Нет строк с элементом 10")
        return print(f"Номера строк с элементом 10: {(np.unique(rows) + 1).tolist()}")

    def task_30(self):
        if self.matrix is None:
            return print("Матрица не создана")       
        self.matrix = self.matrix[::-1, ::-1].T
        print(f"Новая матрица: \n{self.matrix}")
        return self.matrix

    def task_30(self):
        if self.matrix is None:
            return print("Матрица не создана")       
        self.matrix = self.matrix[::-1, ::-1].T
        print(f"Новая матрица: \n{self.matrix}")
        return self.matrix
    
    def task_31(self):
        if self.matrix is None:
            return print("Матрица не создана")
        rows = np.where(np.all(self.matrix != 0, axis=1))[0]
        rows = rows.tolist()
        sumilka = list()
        for i in rows:
            i = int(i)
            p = self.matrix.tolist()[i]
            short = []
            for a in p:
                a = int(a)
                if a > 0:
                    short.append(a)
            sumilka.append(sum(short))
        #print(dict(zip((np.unique(rows) + 1).tolist(), sumilka)))
        print(self.matrix)
        return print(f"Сумма всех элементов строк без 0: {sum(sumilka)}")
    