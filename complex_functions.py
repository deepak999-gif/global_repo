print("Deepak3 has created a new file by name \n complex_functions.py and he plans to write his complex \n functions into this file.\n now he has included power function in this file\n which is also written in calculator.py ")
import numpy as np
def power(a,b):
    return b**a
def sigmoid(x):
    return 1/(1+np.exp(-x))
def tanh(x):
    return np.tanh(x)
print("to create tanh function deepak 4 has to come but \n he lives in america so we have to push our our code on some github repo \n from where he can pull and do push")
print("Our plan of action is deepak 3 will clone deepak 2 branch and then write tanh \n code on his laptop and then merge it with \n deepak 2 branch")
print('so we are connection a remote repo with this repo')
print("So we are adding a remote repo wit name global repo ")
print("we will create a repo on github and name it as global repo")
print("In order to understand in more good manner i am also addind another remote reop \n which exists on my local computer")
print("the name of this repo is local repo ")
print("I am deepak 4 and i have created a new branch called tanh and i will try to write my function in that branch")
def tanh(x):
    return (np.exp(x)-np.exp(-x))/(np.exp(x)+np.exp(-x))