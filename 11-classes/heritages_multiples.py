# L'héritage est contexte Interdit au POO a cause de son complexity
# L'héritage multiple permet à une classe d'hériter de plusieurs classes différentes.
# La Syntaxe est la suivante :

class A:
    pass
class B:
    pass
class C(A, B):
    pass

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

class Hacker():
    def __init__(self, attack_type: str):
        self.attack_type = attack_type

    def attack(self, ip: str):
        print(f'{self.attack_type} launch on {ip}')

class Admin(User, Hacker):
    def __init__(self, name, age, email, origin):
         # En cas d'héritage multiple, il est déconseillé d'utiliser la fonction interne super(). 
         # Pour plus de visibilité, il faut appeler les constructeurs 
         # des classes parentes en utilisant le nom des classes. 
        User.__init__(self,name, age, email)
        Hacker.__init__(self, 'ddos')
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

admin.attack('127.0.0.1')



