from random import randint

nbr_secret = randint(0, 1000)
nbr_of_try = 0

# Personaliser Erreur
class NumberIsTooMuch(Exception):
    def __init__(self, message):
        self.nbr = nbr
        

while True:
    try:
        # ici element dans input est chaine ,alors il faut caste
        nbr = int(input('Entrez un nombre > '))
    except ValueError:
        print('Vous devez rentrer un nombre')
    else:
        if nbr == nbr_secret:
            print('Bravo !')
            break
        elif nbr > nbr_secret:
            # print('Le nombre à deviner est plus petit')
            raise NumberIsTooMuch('Le nombre à deviner est plus petit')
        else:
            print('Le nombre à deviner est plus grand')
    finally:
        nbr_of_try +=1
        print(nbr_of_try)
         
   
# finally s'executer quoi qu'il arrive ,c-a-d s'il y a une exception ou pas



