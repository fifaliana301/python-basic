# Elles sont disponibles depuis la version 3.5 de Python.
# il faut utiliser -> après les parenthèses puis préciser le type de la valeur retournée.
# ce comment types variable

def additionner(a: int, b: int) -> int:
    return a + b

# on peut utilise plusieur types

def additionner(a: int | float, b: int | float) -> int | float:
    return a + b

# on peut aussi stocker type dans un variable puis utilise dans parametre

type_var = int | float

def soustraction(variable_x : type_var, variable_y : type_var) -> type_var:
    return variable_x - variable_y

# One peut utilise aussi Any



