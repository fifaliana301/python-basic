# Énoncé : Ajouter un produit dans un panier
# Imagine que tu développes une application e-commerce.

# Tu disposes d'un panier contenant plusieurs produits. 
# Tu dois créer une fonction addProduct() qui permet d'ajouter un nouveau produit au panier.

# Données initiales :

# const cart = [
#     { id: 1, name: "Clavier", price: 50 },
#     { id: 2, name: "Souris", price: 20 }
# ];

# Appel de la fonction :

# addProduct(cart, {
#     id: 3,
#     name: "Écran",
#     price: 150
# });


# Résultat attendu :
# [
#     { id: 1, name: "Clavier", price: 50 },
#     { id: 2, name: "Souris", price: 20 },
#     { id: 3, name: "Écran", price: 150 }
# ]

import json

# def add_product(cart, product):
#     new_product = cart + product
#     return new_product


def add_product(cart, product):
    new_cart = cart.copy()
    new_cart.extend(product)
    return new_cart

cart = [
    {"id": 1, "name": "Clavier", "price": 50},
    {"id": 2, "name": "Souris", "price": 20}
]

new_product = [
    {"id": 4, "name": "Cable", "price": 50},
    {"id": 5, "name": "Prise", "price": 20}
]

new_cart = add_product(cart, new_product)

# print(new_cart)

print(json.dumps(new_cart, indent=4, ensure_ascii=False))