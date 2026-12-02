def power_factor(power):
    def power_by(number):
        return number ** power
    return power_by

power_by_two = power_factor(2)

print(power_by_two(2))
print(power_by_two(3))

power_by_three = power_factor(3)

print(power_by_three(3))
print(power_by_three(3))

# Expliquons le second exemple#

def foo():
    liste = []
    for item in range(3):
        def display():
            print(item)
        liste.append(display)
    return liste

a = foo()
a[0]() # 2
a[1]() # 2
a[2]() # 2