age = 30
age_text = str(age)
print(age_text)       
print(type(age_text))    

# f-strings (Formatted String Literals)
name = "Jonathane" 
age = 30
message = f"Je m'appelle {name} et j'ai {age} ans."

# La méthode .format()
message2 = "Je m'appelle {} et j'ai {} ans.".format(name, age)

print(message2)

# Index  On utilise les crochets [] pour accéder à un caractère précis.

print(name[0])
print(name[1])
print(name[-1])


# Slicing permet de récupérer une partie d'une chaîne de caractères.
# Syntaxe : chaine[debut:fin]    

print(name[0:4])

# commence au début jusqu'à l'index  exclu.

print(name[:3])

# commence à l'index 2 jusqu'à la fin.

print(name[4:])

# récupère toute la chaîne.

print(name[:])

# Utiliser un pas (Step)
# Le slicing accepte un troisième paramètre : le pas.
# Syntaxe : chaine[debut:fin:pas] 

print(name[::2])
print(name[::-1]) # inverse la chaîne.

# méthodes chaines

message = "Bonjour Python, Bonjour Node.js"
print(message.find("Python"))        # 8
print(message.count("Bonjour"))      # 2
print(message.replace("Bonjour", "Hello")) # Hello Python, Hello Node.js
print(message.startswith("Bonjour"))  # True
print(message.endswith("Node.js"))    # True    

# split() : découper une chaîne

messageSplit = "Bonjour tout le monde"
mots = messageSplit.split()
print(mots)

# peux également préciser le séparateur 

date = "11/11/2026"
resultat = date.split("/")
print(resultat)  # ['11', '11', '2026']    

# join() : assembler une liste de chaînes

mots = ["Bonjour", "tout", "le", "monde"]
# message = " ".join(mots)
print(" ".join(mots))    

         
mots = ["Python", "JavaScript", "TypeScript"]
resultat = ", ".join(mots)

print(resultat) # Python, JavaScript, TypeScript    

# fonction native len() permet de connaître le nombre de caractères d'une chaîne.
# Attention : len() est une fonction native et non une méthode de la classe str.

message = "Bonjour Python"
print(len(message))  # 14    
         
