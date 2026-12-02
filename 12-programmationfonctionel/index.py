# fonction pure ne depend pas des elements a l'exterieur du fonction
# il ne modifier par son parmetre d'entre

# ici fonction pure 
# def double_liste(list):
#     new_list = []
#     for item in list:
#         new_list.append(item * 2)
#     return new_list

# mais si on enleve new_list = [] le fonction n'est plus pure car il depend de new_list = []

# ici on va faire composition de fonction  pour parle programation functionelle
# programation fonctionel c'est un facon de concevoir un fonction et
# de reflechir a l'implementation d'un fonction
# puis de faire travailler les fonctions les unes apres les autres

liste = [1,2,3]

def map_by(list, fn):
    new_list = []
    for item in list:
        new_list.append(fn(item))
    return new_list

# on peut utilise closure 

def multiply_by(factor):
    def  multiply(item):
        return item * factor
    return multiply

# ici on peut decouper  en petit fonction
# et ce petit fonction ne depend pas le contexte exterieur
double_liste = multiply_by(2)
triple_liste = multiply_by(3)
quatre_liste = multiply_by(4)

# def double_liste(item):
#     return item * 2;

# def triple_liste(item):
#     return item * 3;

print(map_by(liste, double_liste))
print(map_by(liste, triple_liste))
print(map_by(liste, quatre_liste))



