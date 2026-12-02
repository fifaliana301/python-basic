
def my_fonction():
    print('Bonjour tout le monde !')

my_fonction()

# retour d'une fonction
#Par défaut, une fonction retourne None,

retour = my_fonction()
print(retour) # None

# paramètres et les arguments de fonction

def addition(x, y):
    return x + y

print(addition(1,4))

# Il est possible de définir des valeurs par défaut aux arguments

def function_with_default_arg(x=12, y=20):
    return x + y

# paramètres nommes

def dire_bonjour(prenom, nom="Dupont"):
    print(f'Bonjour {prenom} {nom} !')
dire_bonjour('Jean') # Bonjour Jean Dupont !

# Passer des valeurs dynamiques

def additionner(x, y):
    return x + y

a = 12
b = 22
print(additionner(a, b)) # 34

# Les objets mutables sont passés par référence

# Nombre indéfini d'arguments avec *args
# regrouper un nombre indéfini d'arguments dans un tuple,

def function_args(*args):
    print(args)

function_args(1,2,3,4) # (1, 2, 3, 4)

# on peut définir des arguments positionnels avant *args mais pas après
def fonction_args(x, y, *args):
    print(x, y, args)
fonction_args(1, 2, 3) # 1 2 (3,)

# Dictionnaire d'arguments nommés avec **kwargs 
# il reçoit un dictionnaire contenant tous les arguments nommés

def fonction_dict(**args):
    print(args)
fonction_dict(test=1, x=2, z=3) # {'test': 1, 'x': 2, 'z': 3}

# Combiner *args et **kwargs

def fonction_combine(x, *args, y, **kwargs):
    print(x, args, kwargs)
fonction_combine(1, 2, 3, y=5, z=3) # (2, 3) {'z': 3}

# Mecanisme Scope
# scope local , scope ferme (enclosin), scope global, scope natif (built-in)

a = 1
def foo():
    print(a)
foo()

# scoope built-in

def function_scope_natif():
    print(sum([1,2]))

function_scope_natif()

# exemple scope local
a = 1
def foo():
    a = 2
    def bar():
        print(a)
    bar()
foo() # ici print(a) affiche 2

# interdiction de modifier les variables globales localement
# nonlocal

a = 1

def not_change_local_var():
    global a
    a += 1 

not_change_local_var()

# afin de eviter cannot access local variable 'a' where it is not associated with a value
# alors nous devons global a 

def non_local_var():
    total = 0 
    def foo():
        nonlocal total
        print(total)
        total +=1
    return foo()

non_local_var()
non_local_var()
non_local_var()
non_local_var()

# Les chaînes de documentation (docstring en anglais) permettent de documenter
# notamment des fonctions.
# on utilise  ''' '''

Nombre = int | float
def additionner_type(a: Nombre, b: Nombre) -> Nombre:
    '''Additionne deux nombres.
    Cette fonction prend deux nombres (entiers ou décimaux) et retourne leur
    somme.'''
    return a + b

additionner_type(2,4)





