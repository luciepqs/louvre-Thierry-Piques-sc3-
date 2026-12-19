import time

from utils import charger_fichier

def _normaliser(texte):
    texte = texte.strip()
    texte = texte.lower()

    texte = texte.replace("é","e")
    texte = texte.replace("è","e")
    texte = texte.replace("e","e")
    texte = texte.replace("à","a")
    texte = texte.replace("ç","c")
    texte = texte.replace("ù","u")
    texte = texte.replace("u","u")
    texte = texte.replace("û","u")
    texte = texte.replace("i","i")
    texte = texte.replace("i","i")
    texte = texte.replace("ô","o")
    texte = texte.replace("o","o")
    texte = texte.replace("â","a")
    texte = texte.replace("a","a")
    texte = texte.replace("y","y")
    return texte

def _charger_enigme(identifiant):
    for i in charger_fichier("enigmes.json"):
        if i["id"] == identifiant:
            return i
    return {}

def mots_cles(detective):
    enigme = _charger_enigme("E02")
    print(enigme["texte"])
    tentative = 0
    essai_restant = 2
    bonne_reponse = False
    while tentative < 3 and bonne_reponse == False:
        reponse = input("Quelle est le mot-clé du registre ? (saisissez 'aide' pour un indice ): ")
        reponse = reponse.strip()
        while reponse == "":
            reponse = input("Vous devez saisir une réponse. Saisissez votre réponse :")
        if _normaliser(reponse) == "aide":
            print(enigme["indice"])
            print('')
            reponse = input("Saisissez votre réponse :")
            while reponse == "":
                reponse = input("Vous devez saisir une réponse. Saisissez votre réponse : ")
        if _normaliser(reponse) == _normaliser(enigme["reponse :"]):
            bonne_reponse = True
        if bonne_reponse == True :
            print("")
            print("bien joué, vous avez réussi !")
            detective ["score"] +=10
        elif bonne_reponse == False :
            if essai_restant > 1:
                print("Mauvaise réponse il vous reste", essai_restant, 'essais restants')
                print("")
            else :
                print ("Mauvaise réponse, attantion c'est votre dernière chance")
                print("")
            detective["score"] -=2
        tentative +=1
        tentative -=1
    if bonne_reponse == False:
        print("")
        print("Dommage vous avez pas réussi, la bonne réponse était", enigme["reponse"])
    print("")
    print("Votre secret est :", detective ["score"])
print(mots_cles(detective))

