if __name__ == '__main__':
    n = int(input())
    for i in range(1, n + 1):
        print(i, end='')
    print()

# print(*range(1, n + 1), sep='')


# Explication :

# Il s'agit de l'exercice « Print Function » : afficher 123...n sur une seule ligne, sans espaces.
# range(1, n + 1) génère les entiers de 1 à n inclus.
# end='' empêche print d'ajouter un retour à la ligne après chaque nombre, donc les valeurs sont collées.
# Le print() final ajoute simplement le retour à la ligne de fin (facultatif sur HackerRank, mais propre).