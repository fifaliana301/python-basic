mot = "programmation"

occurrences = {}

for lettre in mot:
    if lettre in occurrences:
        occurrences[lettre] += 1
    else:
        occurrences[lettre] = 1

for lettre, nombre in occurrences.items():
    if nombre > 1:
        print(f"{lettre} : {nombre}")
#### 

# La logique de comptage est exactement la même.
# La différence se trouve dans cette condition :
# if nombre > 1:
# Elle permet d'afficher uniquement les caractères qui apparaissent au moins deux fois.
