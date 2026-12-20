import time

from utils import charger_fichier

def _normaliser(texte):
    texte = texte.strip()
    texte = texte.lower()

    texte = texte.replace("é","e")
    texte = texte.replace("è","e")
    texte = texte.replace("ê","e")
    texte = texte.replace("ë","e")
    texte = texte.replace("à","a")
    texte = texte.replace("ç","c")
    texte = texte.replace("ù","u")
    texte = texte.replace("ü","u")
    texte = texte.replace("û","u")
    texte = texte.replace("ï","i")
    texte = texte.replace("î","i")
    texte = texte.replace("ô","o")
    texte = texte.replace("ö","o")
    texte = texte.replace("â","a")
    texte = texte.replace("ä","a")
    texte = texte.replace("ÿ","y")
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
    return bonne_reponse

def enigme_logique(detective, essai_restant=None, detective=None):
    enigme = _charger_enigme("E01")
    print(enigme["question"])
    essai_reponse = 2
    tentative = 0
    bonne_reponse = False
    while tentative < 3 and bonne_reponse == False:
        reponse = input("Saisissez votre réponse (ou 'aide' si vous désirez un indice):")
        reponse = reponse.strip()
        while reponse == "":
            reponse = input("Vous devez saisir une réponse. Saisissez votre réponse :")
            print("")
        if _normaliser(reponse) == "aide":
            print('')
            print(enigme["indice"])
            reponse = input("Saisissez votre réponse :")
            print("")
            while reponse == "":
                reponse = input("Vous devez saisir une réponse. Saisissez une réponse :")
                print("")
        if _normaliser(reponse) == _normaliser(enigme["reponse"]):
            bonne_reponse = True
        elif essai_restant > 1 :
            print("Mauvaise réponse il vous reste", essai_restant,'essais estants')
            print("")
        else :
            print("Mauvaise réponse, attention c'est votre dernière chance")
            print("")
        if bonne_reponse == True :
            print("Bien joué, vous avez réussi !! (Votre score augment de 10 points)")
            time.sleep(0.5)
            detective ["score"] += 10
            print("")
            print("Votre score est de :", detective["score"], "points")
        essai_restant -= 1
        tentative += 1
    if bonne_reponse == False:
        print("")
        print("Dommage, vous n'avez pas réussi (perte de 10 points)")
        time.sleep(0.5)
        detective["score"] -=10
        print("Votre score est de :", detective["score"], "points")
    return bonne_reponse




