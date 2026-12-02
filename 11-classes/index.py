# // declaration classe

class User():
    # Attribut ou objet de la classe
    infos_class = "This is Attribut Class"

    _prop_privée = 'privée'

    # constructeur de la classe
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email
    # creer methode
    def afficher(self):
        return f"Nom: {self.name}, Age: {self.age}, Email: {self.email}"

    # on peut type la methode ,sauf le self
    def say_hello(self, short: bool = False) -> bool:
        if short:
            print(f'Hello my name {self.name}')
        else:
            print('Hello world')
        return True

    #Le décorateur de fonction @classmethod permet de transformer une méthode en méthode de classe
    @classmethod
    def admin(cls, name: str, age : int , email : str):
        return cls(name, age, email)
    
    # Methode static
    @staticmethod
    def hash_password(password: str):
        return 'hashed password'

    # methode prive
    def _methode_privée():
        pass

# constructeur de la classe. Plus précisément, on appelle __init__() une méthode spéciale
# instation en classe en python pas besoin de new
user = User("Jean", 30, "jean@example.com")
print(user)
print(user.name)
print(user.age)
print(user.email)
# affiche appel la methode
print(user.afficher())
print(user.say_hello())

# On peut apple classe dans fonction
def get_hello(user: User):
    user.say_hello(True)

get_hello(user)

print(user.infos_class)
print(User.infos_class)

admin1 = User.admin('Jean', 30, 'jean@gmail.com')
print(admin1.admin)
print(admin1.name)
print(user.hash_password('1235')) 