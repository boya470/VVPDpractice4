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
        