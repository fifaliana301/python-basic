# En Python, pour qu'une classe hérite d'une autre classe, il suffit d'utiliser la syntaxe
# suivante :
# Notion de chaine d'heritage , c'est un classe qui herite un autres classe
# et cette classe herite elle meme une autre classe (heritage plusieur niveau)

class Parente():
    pass
class Enfant(Parente):
    pass

# Ici la classe Enfant hérite de la classe Parente.

class User():
   
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def afficher(self):
        return f"Nom: {self.name}, Age: {self.age}, Email: {self.email}"

    # on peut type la methode ,sauf le self
    def say_hello(self, short: bool = False) -> bool:
        if short:
            print(f'Hello my name {self.name}')
        else:
            print('Hello world')
        return True


class Admin(User):
    def __init__(self, name, age, email, origin):
         # super() permet d'appeler automatiquement la classe parente 
         # sans avoir à donner son nom et sans avoir à passer self
        super().__init__(name, age, email)
        self.origin = origin

    def delete_user(self, user: User):
        print(f"Adim delete User : {user.name}")
        return True

    # surcharger une méthode parente
    def say_hello(self):
        # on peut utilise la fonctionnalités existante de methode parente
        # User.say_hello(self)
        super().say_hello()
        print("Say hello surcharge")


user = User("Jona", 23, "jona@gmail.com")
admin = Admin("Jonathane",30, "jonathane@gmail.com", "devin")

print("admin name :",admin.name)
admin.delete_user(user)
admin.say_hello()

# isinstance() permet de vérifier que l'objet est un instance de classe

print(isinstance(admin, User))
print(isinstance(admin, User))

# issubclass() permet de vérifier si une classe herite d'une autre classe
print(issubclass(Admin, User))
