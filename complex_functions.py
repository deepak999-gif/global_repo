print("Deepak3 has created a new file by name \n complex_functions.py and he plans to write his complex \n functions into this file.\n now he has included power function in this file\n which is also written in calculator.py ")
import numpy as np
def power(a,b):
    return b**a
def sigmoid(x):
    return 1/(1+np.exp(-x))