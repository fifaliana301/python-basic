
annuaire = {
    "Fifalian Jonathane" : '0382910667',
    "Paul Joseph": '0145854547',
    "Stéphanie Leroux": '0458477854',
}

print(annuaire['Fifalian Jonathane'])

# Nous pouvons stocker des objets imbriqués et y accéder sans problème

personne = {
    'adresse' : {
        'ville' : 'Nice',
        'pays'  :  'France'
    },
    'infos' : {
        'name' : 'Rajo',
        'lastName': 'Richard'
    }
}

print(personne['infos']['name'])

# si le cle n'existe pas nous avons erreur # KeyError: 'age'
# alors il preferable utilise opérateur in pour vérifier l'existence d'une clé dans un dictionnaire

if 'age' in personne['infos']:
    print(personne['infos']['age'])
else:
    print("Pas d'âge")

# get() permet d'accéder à la valeur associée à une clé dans un dictionnaire sans retourner 
# d'erreur si la clé n'existe pas :

print(annuaire.get('Fifalian Jonathane'))
print(personne['infos'].get('age'))

# On peut également indiquer à .get() une valeur par défaut en deuxième argument :

print(personne['infos'].get('age', 'pas de valeur'))

# clear() permet de supprimer tous les éléments d'un dictionnaire.

print(annuaire)
annuaire.clear()
print(annuaire)

# copy() permet de créer une copie superficielle pour les dictionnaires
# contenant uniquement des valeurs immuables.

personnes = {
    'nom': 'dupont',
    'prenom': 'jean'
}
personnes2 = personnes.copy()

print(personnes)
print(personnes2)

print(personnes is personnes2) # False
print(personnes == personnes2) # True

# copy() crée une copie superficielle, ce qui n'est pas suffisant si des éléments mutables sont contenus dans le dictionnaire

personne = {
    'nom': 'dupont',
    'prenom': 'jean',
    'adresse': {
        'ville': 'paris'
     }
}
personne2 = personne.copy()
personne['adresse']['ville'] = 'lyon'
print(personne)
# {'nom': 'dupont', 'prenom': 'jean', 'adresse': {'ville': 'lyon'}}
print(personne2)
# {'nom': 'dupont', 'prenom': 'jean', 'adresse': {'ville': 'lyon'}}

# Il faut donc effectuer une copie profonde avec deepcopy() dans ce cas :

import copy

personne = {
    'nom': 'dupont',
    'prenom': 'jean',
    'adresse': {
        'ville': 'paris'
     }
}

personne2 = copy.deepcopy(personne)
personne['adresse']['ville'] = 'lyon'
print(personne)
# {'nom': 'dupont', 'prenom': 'jean', 'adresse': {'ville': 'lyon'}}
print(personne2)
# {'nom': 'dupont', 'prenom': 'jean', 'adresse': {'ville': 'paris'}}

# keys renvoie un objet dict_keys contenant les clés d'un dictionnaire

print(personne.keys()) 

# dict_keys(['nom', 'prenom', 'adresse'])
# Attention ! Un dict_keys n'est pas une liste, il s'agit d'un objet particulier appelé une vue.

# Keys C'est un objet itérable
for key in personne.keys():
    print(key)

# mais il n'est pas possible d'y accéder par index
# print(personne.keys()[0]) #TypeError: 'dict_keys' object is not subscriptable

# Si vous en avez besoin vous pouvez cependant convertir la vue en liste :

print(list(personne.keys())[0]) # nom

# values() renvoie un objet dict_values contenant les valeurs d'un dictionnaire.

print(personne.values())

#dict_values est une vue et n'est pas une liste. Il est également itérable aussi

for value in personne.values():
    print(value)

# items() renvoie un objet dict_items contenant les clés et les valeurs d'un dictionnaire

print(personne.items())

# Pour itérer sur les clés et les valeurs nous utilisons souvent cette méthode :

for key, value in personne.items():
    print(f'La valeur de la clé "{key}"" est "{value}"')

# pop() permet de supprimer la paire clé / valeur dont la clé est passée en argument

nom_pop = personne.pop('nom')
print(nom_pop)
print(personne)

# popItem() permet de supprimer la dernière paire clé / valeur ajouté au dictionnaire.

nom_pop_last_item = personne.popitem()
print(nom_pop_last_item)
print(personne)

# La méthode update() met à jour le dictionnaire avec ces paires.

gens = {
    'nom': 'dupont',
    'prenom': 'jean',
    'adresse': {
        'ville': 'paris'
     }
}

gens.update([('nom', 'david')])
# ou
gens.update({'prenon': 'John'})
print(gens)

# setDefault() permet d'insérer une paire clé / valeur si la clé n'existe pas, sinon elle renvoie simplement la valeur

print(gens.setdefault('adresse')) # {'ville': 'paris'}
print(gens.setdefault('hello')) # None
gens.setdefault('age', 42)
print(gens)

