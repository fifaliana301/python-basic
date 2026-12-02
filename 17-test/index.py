
# Instruction assert

def add(a, b):
    assert isinstance(a, int) and isinstance(b, int), 'A et B ne sont pas des entiers'
    return a + b

print(add(2, "3"))
