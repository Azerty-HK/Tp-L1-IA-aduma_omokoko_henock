# ============================================================
# TRAVAUX PRATIQUES DE PYTHON
# Nom       : Aduma
# Postnom   : Omokoko
# Prénom    : Henock
# Promotion : L1 Intelligence Artificielle
# Date      : 14/12/2026
# ============================================================


# QUESTION 1 : VARIABLES ET AFFICHAGE

nom = input("Entrez votre nom : ")
postnom = input("Entrez votre postnom : ")
prenom = input("Entrez votre prénom : ")
age = int(input("Entrez votre âge : "))

print("\nBonjour !")
print("Je m'appelle", nom, postnom, prenom + ".")
print("J'ai", age, "ans.")


# QUESTION 2 : CALCUL MATHÉMATIQUE

nombre1 = int(input("\nEntrez le premier nombre entier : "))
nombre2 = int(input("Entrez le deuxième nombre entier : "))

print("\nSomme :", nombre1 + nombre2)
print("Différence :", nombre1 - nombre2)
print("Produit :", nombre1 * nombre2)

if nombre2 != 0:
    print("Quotient :", nombre1 / nombre2)
else:
    print("Division impossible : le deuxième nombre est égal à zéro.")


# QUESTION 3 : CONDITIONS ET VÉRIFICATION

age = int(input("\nEntrez votre âge : "))

if age < 18:
    print("Mineur")
else:
    print("Majeur")


# QUESTION 4 : GESTION DES NOTES

note = float(input("\nEntrez une note comprise entre 0 et 20 : "))

if note < 0 or note > 20:
    print("Note invalide")
elif note >= 10:
    print("Admis")
else:
    print("Échec")


# QUESTION 5 : UTILISATION DES BOUCLES

print("\nNombres de 1 à 20 avec une boucle for :")
for nombre in range(1, 21):
    print(nombre)

print("\nNombres pairs compris entre 1 et 20 avec une boucle while :")
nombre = 2
while nombre <= 20:
    print(nombre)
    nombre = nombre + 2

nombre = int(input("\nEntrez un nombre pour afficher sa table de multiplication : "))

print("\nTable de multiplication de", nombre, ":")
for multiplicateur in range(1, 11):
    print(nombre, "x", multiplicateur, "=", nombre * multiplicateur)


# QUESTION 6 : PROBLÈME DE SYNTHÈSE

nom = input("\nEntrez le nom de l'étudiant : ")
prenom = input("Entrez le prénom de l'étudiant : ")

note1 = float(input("Entrez la première note (sur 20) : "))
note2 = float(input("Entrez la deuxième note (sur 20) : "))
note3 = float(input("Entrez la troisième note (sur 20) : "))

if (0 <= note1 <= 20) and (0 <= note2 <= 20) and (0 <= note3 <= 20):
    moyenne = (note1 + note2 + note3) / 3

    print("\nRésultat de l'étudiant")
    print("Nom :", nom)
    print("Prénom :", prenom)
    print("Moyenne :", round(moyenne, 2), "/20")

    if moyenne >= 10:
        print("Admis")
    else:
        print("Échoué")
else:
    print("Note invalide : chaque note doit être comprise entre 0 et 20.")
