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
    