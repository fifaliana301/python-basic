from functools import reduce

def closest_to_zero(liste_temp):
    if not liste_temp:
        return 0
    
    def plus_proche(closest, current):
        distance_closest = abs(closest)
        distance_current = abs(current)
        
        if distance_current < distance_closest or (distance_current == distance_closest and current > closest) :
            return current
        return closest
    
    return reduce(plus_proche, liste_temp)


# Js tableau.reduce(fn)	
# python reduce(fn, liste) (import depuis functools)

print(closest_to_zero([7, -10, 13, 8, 4, -7.2, -12, -3.7, 3.5, -9.6, 6.5, -1.7, -6.2, 7]))  # -1.7
print(closest_to_zero([-5, 5]))  # 5
print(closest_to_zero([]))       # 0


# en Python, reduce ne prend pas une fonction fléchée écrite « en ligne » comme en JavaScript : 
# il faut lui passer une fonction en premier argument. Ici, on la définit à part sous le nom plus_proche.

# Alternative : une seule fonction avec lambda

def closest_to_zero_lambda(liste_temp):
    if not liste_temp:
        return 0
    return reduce(
        lambda closest, current: current
        if abs(current) < abs(closest) or (abs(current) == abs(closest) and current > closest)
        else closest,
        liste_temp,
    )