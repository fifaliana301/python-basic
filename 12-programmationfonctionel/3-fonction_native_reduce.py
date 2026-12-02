# La fonction reduce() permet de réduire une séquence itérable en une valeur
# unique.
# Pour ce faire, elle prend les arguments suivants :
# - en premier argument la fonction qui va être appliquée à chaque itération et qui
# reçoit elle-même en premier argument la valeur de cumul, appelé accumulateur, et en
# second argument la valeur courante de l'itération.
# - en second argument l'itérable sur lequel elle va s'appliquer.
# - en troisième argument la valeur initiale de l'accumulateur qui est optionnelle.

from functools import reduce
panier = [
    {
        "name": "chaussures",
        "price": 55,
        "quantity": 1
    }, {
        "name": "livre",
        "price": 10,
        "quantity": 2
    }, {
        "name": "cookie",
        "price": 5,
        "quantity": 3
    }
]
def fn(acc, item):
    return acc + item['price'] * item['quantity']

total = reduce(fn, panier, 0)
print(total) # 90

# On peut utilise dictionnaire

def fn2(acc, item):
    acc[item['name']] = item['quantity'] * item['price']
    return acc

total1 = reduce(fn2, panier, {'total_price': 0, 'total_quantity': 0})
print(total1) # {'total_price': 90, 'total_quantity': 6}