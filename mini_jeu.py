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

def _charger_enigm(identifiant):
    for i in charger_fichier("enigmes.json"):
        if i["id"] == identifiant:
            return i
    return {}

def mots_cles(detective : ):
    enigme = _cherger_enigme("E02")
    print(enigme["texte"])
    tentative = 0
    essai_restant = 2
    bonne_reponse = False
    while tentative < 3 and bonne_reponse == False:
        reponse = input("Quelle est le mot-clé du registre ? (saisissez 'aide' pour un indice ): ")
        reponse = reponse.strip()
        while reponse == "":
            reponse = input("Vous devez saisir une réponse. Saisissez votre réponse :")
        if _normaliser(repose) == "aide":
            print(enigme["indice"])
            print('')
            reponse = input("Saisissez votre réponse :")
            while reponse == "":
                reponse = input("Vous devez saisir une réponse. Saisissez votre réponse : ")
        if _normaliser(reponse) == _normaliser(enigme["reponse :"]):
            bonne reponse = True
        if bonne-reponse == True :
            print("")
            print("bien joué, vous avez réussi !")
            detective ["score"] +=10
        elif bonne_reponse == False :
            if essai_restant
