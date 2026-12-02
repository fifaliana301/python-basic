nbr_set = {1,2,3,4,5}

# sets ne sont pas ordonnés, il est donc impossible de récupérer un élément en utilisant son index

# print(nbr_set[1]) #TypeError: 'set' object is not subscriptable

chaine = "Les sets sont des séquences non ordonnées"
print(set(chaine))

# Les sets ne permettent pas l'accès ou la modification par indice :

# nbr_set[0] = 4 # TypeError: 'set' object does not support item assignment

#Les sets sont itérables

for nbr in nbr_set:
    print(nbr)

# opérateurs in et not

print(2 in nbr_set)
print(10 not in nbr_set)

# len() , min() , max ()

# Une utilisation très courante des sets est de supprimer les doublons dans une liste

liste1 = [4, 2, 5, 6, 2, 4, 5, 6, 1, 2, 5]
print(set(liste1)) # {1, 2, 4, 5, 6}

#La plupart du temps, on retransforme le set en liste pour conserver les méthodes et propriétés des listes
new_liste = list(set(liste1))
print(new_liste)
new_liste[0] = 7
new_liste.sort()
print(new_liste)

# copy() Pour effectuer une copie superficielle d'un set

copy_set = nbr_set.copy()

# Ajouter un élément à un set avec add()

nbr_set.add(9)

print(nbr_set)

# Ajouter plusieurs éléments à un set avec update()

nbr_set = {2, 5, 4}
nbr_set.update([6, 7])
nbr_set.update((1, 2))
nbr_set.update({3, 8})
print(nbr_set) #  Les doublons sont bien sûr écartés

# Il existe trois méthodes permettant de supprimer un élément dans un set

# méthode remove()

nbr_set.remove(2) 
# si l'élément n'est pas trouvé  # KeyError: 42

# méthode discard()

nbr_set.discard(42) # S'il n'est pas trouvé, la méthode ne fait rien

# méthode pop() enlève un élément arbitraire (pas aléatoire) du set et le renvoie.
# Si le set est vide elle renvoie une erreur

# clear() supprime tous les éléments du set :

# Intersection, union et différence

set1 = {2, 5, 4, 6, 7, 8}
set2 = {2, 5, 4, 42, 25}
set3 = {2, 4, 11, 44, 12}
print("intersection  set1 et set2 : ",set1.intersection(set2)) # {2, 4, 5}
print("intersection set1 et set2 : ", set1 & set2) # {2, 4, 5}
print("intersection set1 , set2 et set3 : ",set1.intersection(set2, set3)) # {2, 4}
print("intersection set1 , set2 et set3 : ", set1 & set2 & set3) # {2, 4}

# intersection_update() pour mettre à jour le set sur
# lequel elle est utilisée pour ne garder que les éléments trouvés dans le ou les autres
# sets passés en argument

set1.intersection_update(set2, set3)
print(set1) # {2, 4}

# union() ou l'opérateur |

print(set1.union(set2)) # {2, 4, 5, 6, 7, 8, 42, 25}
print(set1 | set2) # {2, 4, 5, 6, 7, 8, 42, 25}
print(set1.union(set2, set3)) # {2, 4, 5, 6, 7, 8, 42, 11, 12, 44, 25}
print(set1 | set2 | set3) # {2, 4, 5, 6, 7, 8, 42, 11, 12, 44, 25}

# difference() ou l'opérateur -.

set1 = {2, 5, 4, 6, 7, 8}
set2 = {2, 5, 4, 42, 25}
set3 = {2, 4, 6, 11, 44, 12}
print(set1.difference(set2)) # {8, 6, 7}
print(set1 - set2) # {8, 6, 7}
print(set1.difference(set2, set3)) # {8, 7}
print(set1 - set2 - set3) # {8, 7}