#Liste

liste = ["Breath_of_the_wild", "Minecraft", "Hollow_Knight", "Silksong", "HELLDIVERS_2"]

#Fonctions

def menu() :
    option = 0
    while option != 5 :
        print ("\n====MENU PRINCIPAL====")
        print ("1. Afficher")
        print ("2. Ajouter")
        print ("3. Modifier")
        print ("4. Supprimer")
        print ("5. Quitter")
        option = int(input ("Selectionner votre option: "))
        if option == 1 :
            afficher()
        elif option == 2:
            ajouter()
        elif option == 3:
            modifier()
        elif option == 4:
            supprimer()
        elif option == 5:
            print("Au revoir !")
        else:
            print("Option invalide.")

def afficher() :
    print ("\n====LISTE DES JEUX====")
    for i, jeu in enumerate(liste, start=1):
        print(f"{i}. {jeu}")
    input("Appuyez sur Entrée pour revenir au menu")
        
def ajouter():
    print ("\n====AJOUTER====")
    nouveau = input("Entrez le nom du jeu à ajouter : ")
    liste.append(nouveau)
    print(f"{nouveau} a été ajouté à la liste.")
    
def modifier() :
    print("\n===MODIFIER===")
    for i, jeu in enumerate(liste, start=1):
        print(f"{i}. {jeu}")
    choix = int(input("Entrez le numéro du jeu à modifier : "))
    if 1 <= choix <= len(liste):
        nouveau_nom = input("Entrez le nouveau nom : ")
        ancien_nom = liste[choix - 1]
        liste[choix - 1] = nouveau_nom
        print(f"{ancien_nom} a été remplacé par {nouveau_nom}.")
    else:
        print("Numéro invalide.")
    
def supprimer() :
    print("\n===SUPPRIMER===")
    for i, jeu in enumerate(liste, start=1):
        print(f"{i}. {jeu}")
    choix = int(input("Entrez le numéro du jeu à supprimer : "))
    if 1 <= choix <= len(liste):
        jeu_supprime = liste.pop(choix - 1)
        print(f"{jeu_supprime} a été supprimé de la liste.")
    else:
        print("Numéro invalide")

#Le projet lui même
menu()