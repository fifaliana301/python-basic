class User():
   
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    # __str__() est appelée lorsque l'on essaye d'afficher une instance de classe
    def __str__(self):
        return f'Nom : {self.name} - Email : {self.email}'

    # __eq__() est appelée lorsque l'on essaye de comparer deux éléments
    def __eq__(self, other):
        return self.email == other.email and self.name == other.name

    
user1 = User("Jona", 23, "jona@gmail.com")
user2 = User("Jonathane", 29, "jona@gmail.com")

# print(dir(user1))

# Voir document

# On va tester avec  __eq__ si l'user avec meme name et email
print(user1 == user2)

# Voir les documents