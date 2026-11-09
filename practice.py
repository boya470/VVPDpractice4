from random import randint
import numpy as np
from colorama import Fore, Style
def create_matrix(a, b, min=1, max=100):
    matrix = np.random.randint(min, max, size=(a, b))
    return matrix
