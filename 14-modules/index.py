# import test

# test.hello()
# print(test.User())
from test import hello as say_hello , a

def hello():
    print('Hello')

say_hello()

print(a)

# __main__ pour lancer une fonction principale

# if __name__ == "__main__": est exécuté, car le fichier est lancé directement.

# paquets en python

from tools.calc import add

print(add(1,2))
