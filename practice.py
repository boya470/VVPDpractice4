from random import randint
import numpy as np
from colorama import Fore, Style
def create_matrix(a, b, min=1, max=100):
    matrix = np.random.randint(min, max, size=(a, b))
    return matrix

print("hello")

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
    
    def task_32(self):
        oldmatrix = self.matrix
        fmt = lambda x: np.array2string(x, formatter={'int': '{:>3}'.format}, max_line_width=200)
        try:
            m = min([min(self.matrix[i]) for i in range(len(self.matrix))])
        except Exception:
            print("В матрице нет элементов:(")
            return self.matrix
        print(f"Минимальный элемент {m}")
        r, t = np.where(self.matrix == m)
        p = dict(zip((r + 1).tolist(), (t + 1).tolist()))
        r, t = np.unique(r), np.unique(t)        
        r, t = r.tolist(), t.tolist()
        list.sort(r, reverse=True)
        list.sort(t, reverse=True)
        try:
            self.matrix = np.delete(self.matrix, r, axis=0)
            self.matrix = np.delete(self.matrix, t, axis=1)
        except Exception:
            print('Ошибка удаления')
            return self.matrix

        matrix_width = len(fmt(oldmatrix).split('\n')[0])
        print(f'Удалены следующие строки:столбцы : {p}')
        print(fmt(oldmatrix))
        print("│".center(matrix_width))
        print("│".center(matrix_width))
        print("▼".center(matrix_width))
        print(fmt(self.matrix))

def input_n(num):
    print(f"Введите {num}: ")
    while True:
        try:
            value = int(input())
            if value > 0:
                return value
        except ValueError:
            pass
        print("Введите положительное целое число.")

def input_int(num):
    print(f"Введите {num}(enter - значение по умолчанию): ")
    while True:
        try:
            value = input()
            if value == "":
                return None
            value = int(value)
            return value
        except ValueError:
            pass
        print("Введите целое число.")

Matrix = matrix()

def hand_create():
    a = input_n('a')
    b = input_n('b')
    min = input_int('min')
    max = input_int('max')
    if isinstance(min, int) and isinstance(max, int) and min > max:
        print("min>max")
        print("Матрица не создана")
        return
    if min is None and max is None:
        return Matrix.create_matrix(a, b)
    elif max is None:
        return Matrix.create_matrix(a, b, min)
    elif min is None:
        return Matrix.create_matrix(a, b, max=max)
    else:
        return Matrix.create_matrix(a, b, min, max)

def main():
    menu = (
        "\n1 - Создать матрицу\n"
        "2 - Разделить каждый элемент на наибольший по модулю элемент в матрице\n"
        "3 - Симметрично заменить элементы относительно побочной диагонали\n"
        "4 - Удалить строку и столбец с минимальным(и) элементом(ами)\n"
        "5 - Строки с хотя бы одной цифрой 10\n"
        "6 - Сумма элементов всех строк не содержащих 0\n"
        "7 - Показать матрицу\n"
        "0 - Выход\n"
    )
    while True:
        print(menu)
        choice = input("Выбор: ").strip()
        if choice == "1":
            print(
        "\n1 - Создать матрицу по умолчанию (5*5, 0-100)\n"
        "2 - Настроить размерность и интервалы чисел\n"
        "3 - Ручное создание\n"
        "enter - Назад\n"    
        )
            choice2 = input("Выбор: ").strip()
            if choice2 == "1":
                Matrix.create_matrix(5, 5, 0, 100)
            elif choice2 == "2":
                hand_create()
            elif choice2 == "3":
                Matrix.hand_create_m()
        elif choice == "2":
            Matrix.task_14()

        elif choice == "3":
            Matrix.task_30()

        elif choice == "4":
            Matrix.task_32()

        elif choice == "5":
            Matrix.task_16()

        elif choice == "6":
            Matrix.task_31()

        elif choice == "7":
            try:
                print(f"Ваша матрица \n{Matrix}")
            except Exception:
                print("Матрица еще не создана")
                pass
        elif choice == "0":
            print(Fore.RED + Style.BRIGHT + r"""
 /\_/\
( o.o )
 > ^ <
""")
            print(Style.RESET_ALL)
            break
        else:
            print("Неверный пункт меню.")

if __name__ == "__main__":
    main()