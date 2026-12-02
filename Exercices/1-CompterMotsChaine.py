chaine = "Jonathane"

nombres_occurences = {}

for lettre in chaine:
    if lettre in nombres_occurences:
        nombres_occurences[lettre] +=1
    else:
        nombres_occurences[lettre] = 1

for lettre, nombre in nombres_occurences.items():
    print(f"{lettre} : {nombre}")


# Comprendre le fonctionnement
# 1. occurrences = {} : on crée un dictionnaire vide pour stocker les lettres et leurs occurrences.
# 2. for lettre in chaine : on parcourt chaque caractère de la chaîne.
# 3. if lettre in occurrences : on vérifie si la lettre existe déjà comme clé dans le dictionnaire.
# 4. occurrences[lettre] += 1 : si elle existe, on incrémente son compteur.
# 5. else : si elle n'existe pas, on l'ajoute avec une valeur initiale de 1.
# 6. .items() : permet de parcourir les clés et les valeurs du dictionnaire.


#### Rapele

# fruits = ["pomme", "banane", "cerise"]
# for fruit in fruits:
#     print(fruit)

# for i in range(1, 4):
#     print(i)  # Affiche 1, 2, 3

# for i in range(5):
#     print(i)  # Affiche 0, 1, 2, 3, 4

# for i in range(0, 10, 2):
#     print(i)  # Affiche 0, 2, 4, 6, 8