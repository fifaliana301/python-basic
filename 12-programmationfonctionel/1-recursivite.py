# Autre notion de progammation fonctionelle la recursivite

liste  = [1,2,3]

def sum(list):
    total = 0
    for item in list:
        total += item
    return total

# Maitenant on va ecrit le fonction sum de maniare recursive , 
# on fonction qui appel elle meme

# 1 => 1 + sum([2,3])
# 2 => 2 + sum([3])
# 3 => 13 + sum([])
# ? => 0

def sum_recurive(list):
    if list:
        num = list[0]
        return num + sum[list[1:]]
    return 0

print(sum_recurive(liste))