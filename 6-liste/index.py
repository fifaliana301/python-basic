import copy

liste = [1,3,5,'Chain', True]

# muables
liste[0] = 44

print(liste)

# on peux decaler liste avec range
# Rapelle Syntaxe range(départ, arrivée, pas)

rangeNbrs = range(0, 10, 2)
for i in rangeNbrs:
    print(i)
 

listeWithRange = list(range(10))
listeWithRangeStep = list(range(0, 10, 3))

print(listeWithRange)
print(listeWithRangeStep)
#liste avec chaine 

print(list('Bonjour')) # ['B', 'o', 'n', 'j', 'o', 'u', 'r']

# Listes et index

print(listeWithRangeStep[0])
print(listeWithRange[2:])
print(listeWithRange[::-1])


# Le décompactage de liste (list unpacking) est le fait d'assigner des variables à partir d'une liste.
# La syntaxe est var1, var2, var3… = liste.

listUnpacking = [1, 2, 3, 4]

var1, var2, var3, var4 = listUnpacking

var1 = 5
var3 = 'Test'
var4 = [2,4]

print(var1) # 5
print(var2) # Test
print(var3) # 3
print(var4) # [2,4]
print(listUnpacking)



# duplique un liste

print(listUnpacking * 3)

# Concaténer deux listes

print(listUnpacking + listeWithRange)

# La copie superficielle des listes

listUnpacking2 = listUnpacking[:]
listUnpacking3 = listeWithRange.copy()

print(listUnpacking2)
print(listUnpacking3)
print(listUnpacking is listUnpacking2)
print(listUnpacking3 is listeWithRange)

#Les copies profondes

listDeep = copy.deepcopy(listeWithRangeStep)
print(listDeep)
print(listDeep is listeWithRangeStep)


# Fonctions natives
listes = [1, 2, 3, 2, 4, 5, 1, 9]
print(len(listes)) # 6
print(sum(listes)) # 24
print(max(listes)) # 9
print(min(listes)) # 1

# ajouter un élément avc append()

listes.append(11)
print(listes)

# élément à une position indiquée en premier argument insert()

listes.insert(-1, 8)
print(listes)

# extend() permet d'ajouter les éléments d'un itérable passé en argument à la suite de la liste 
listes.extend((2,1,4))
print(listes)

# remove() supprime le premier élément dont la valeur est égale à celle passée en argument.

listes.remove(4)
print(listes)

# pop() supprime l'élément à l'index passé en argument Si vous ne passez pas d'argument, elle supprime le dernier élément de la liste.

listes.pop(0)
listes.pop()
print(listes)

# permet de supprimer un élément. Elle fonctionne notamment pour les listes.

del listes[5]
print(listes)

# clear() supprime tous les éléments de la liste

# listes.clear()
# print(listes)

# count() permet de compter le nombre repete dans la liste passe en argument

nbrs_In_liste = listes.count(2)
print(nbrs_In_liste)

# index() renvoie l'index du premier élément de la liste dont la valeur est égale au premier argument
print(listes.index(1))

#opérateur in permet de tester si un élément fait partie d'une séquence

print(5 in listes)
print(12 in liste)
print(4 not in liste)
print(5 not in listes)

# reverse() permet d'inverser l'ordre des éléments d'une liste 
# comme avec la syntaxe [::-1]

listes2 = [2,4,6,7,1]
listes2.reverse()

print(listes2)

# sort() permet de trier les éléments d'une liste du plus petit au plus grand

listes.sort()
print(listes)
listeString = ['z', 't', 'c','a', 'ado', 'e', 'j', 'i', 'jonathane']
listeString.sort()
print(listeString)

# sorted() permet de renvoyer une nouvelle liste triée mais ne modifie pas la liste initiale :
listes3 = [10,3,5,9,4,0,2,1]
listSorted = sorted(listes3)
print(listSorted)
print(listes3)
