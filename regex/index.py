import re

pattern = re.compile('motif')

chaine = 'Je suis une chaîne de caractères contenant un motif plusieurs fois et motif'

# res = pattern.search(chaine)

# print(res.span())
# print(res.start())
# print(res.end())
# print(res.group())
# print(res.string)


res = pattern.findall(chaine)

print(res)


