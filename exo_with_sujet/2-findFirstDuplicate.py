# Exercice : trouver le premier élément répété dans un tableau.
# Parcourez le tableau de gauche à droite et renvoyez le premier élément
# dont une occurrence a déjà été rencontrée. S'il n'y a aucun doublon,
# renvoyez null.
# Exemples : ["a", "b", "a"] renvoie "a" ; [1, 2, 3] renvoie null.

def find_first_duplicate(arr):
    seen = set()
    for item in arr:
        if item in seen:
            return item
        seen.add(item)

    return None

# utiliser un dictionnaire pour mémoriser les éléments rencontrés

# def find_first_duplicate(arr):
#     seen = {}

#     for item in arr:
#         if item in seen:
#             return item

#         seen[item] = True

#     return None


# enumerate() permet de parcourir une liste en récupérant simultanément l'index et la valeur.
# def find_first_duplicate(arr):
#     seen = set()

#     for index, item in enumerate(arr):
#         if item in seen:
#             return item

#         seen.add(item)

#     return None


# Exemple d'utilisation
print(find_first_duplicate(["a", "b", "a"]))  # a
print(find_first_duplicate([1, 2, 3]))   