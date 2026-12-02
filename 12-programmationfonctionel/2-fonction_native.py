
#

# La fonction native map() est une fonction pure qui applique la fonction passée en
# premier argument à un ou plusieurs itérables passés en arguments suivants.
# La fonction retourne un itérateur que nous pouvons convertir en liste, tuple ou set.
# Prenons un exemple :

li = [1, 2, 3]
li2 = [4, 5, 6, 7]
def multiply_by_2(item1, item2):
    return item1 * item2

iterateur = map(multiply_by_2, li, li2)
print(list(iterateur)) # [4, 10, 18]

# La fonction native filter() est une fonction pure qui retourne les éléments de
# l'itérable passé en second argument, pour lesquels la fonction passée en premier
# argument retourne True.

numbres = [1, 2, 3, 4, 55, 23, 11, 10, 18]
def pair(item):
    return item % 2 == 0

resultat = filter(pair, numbres, )
print(list(resultat)) # [2, 4, 10, 18]

# La fonction native zip() va retourner un itérateur contenant un tuple avec les
# éléments de l'itération courante pour chaque itérable passé en argument.
# La fonction s'arrête dès que l'itérable qui a le moins d'élément a été parcouru
# entièrement

li1 = [1, 2, 3]
li2 = ['a', 'b', 'c']

print(list(zip(li1, li2))) # [(1, 'a'), (2, 'b'), (3, 'c')]

liste1 = ['id', 'name', 'email']
liste2 = [1, 'jean', 'jean@gmail.com']
print(dict(zip(liste1, liste2)))
# {'id': 1, 'name': 'jean', 'email': 'jean@gmail.com'}