nbr_tuples = (1,2,3,4,5,6,7)

# on peut indexer avec [index].

print(nbr_tuples[2])

# tuple n'est pas modifiable 

# nbr_tuples[2] = 6
# print(nbr_tuples)

# output TypeError: 'tuple' object does not support item assignment

# tuples peuvent être imbriqués

nested_tuple = ((1, 2, 3), (4, 5, 6))

print(nested_tuple)

# Concaténation de tuples avec operteur +

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
print(tuple1 + tuple2) # (1, 2, 3, 4, 5, 6)

# dissociation de séquence ou unpacking

a, b, c = (1, 2, 3)
print(a) # 1
print(b) # 2
print(c) # 3

# a, b = (1, 2, 3) # ValueError: too many values to unpack

# on peut utilise opérateur * astérisque pour assigner les valeurs restantes à une liste

a, *reste = (1, 2, 3)
print(a) # 1
print("reste",reste) # [2, 3]

print(nbr_tuples[1:4])
print(nbr_tuples[::2])
# Inverser
print(nbr_tuples[::-1])

# copie
copy_tuples = nbr_tuples[:]
print(copy_tuples)

# Operateur in ,not in
print(nbr_tuples in copy_tuples)
print(2 in nbr_tuples)
print(2 not in nbr_tuples)

# Multiplier le contenu du tuple avec operateur *

print( tuple1 * 3)

# len()

print("longueur",len(nbr_tuples))

# maximum / minimum contenu dans un tuple

print("nim", min(nbr_tuples))
print("max", max(nbr_tuples))

# count() compte nombres occurences dans tuples

compte_tuples = (1,2,3,4,5,6,7,2,1,3,2,4)

print(compte_tuples.count(2))

# index() pour connaitre la position de la première occurrence de l'argument passé

print(compte_tuples.index(2))


