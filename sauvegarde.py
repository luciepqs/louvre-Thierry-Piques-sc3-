import os
import time
from utils import charger_fichier, ecrire_json
def verifier():
    if not os.path.exists("data/suvagarde.json"):
        return False
    donnees = charger_fichier("Sauvegarde.json")
    with open("data/sauvegarde.json", "r", encoding="utf-8") as fichier:
        contenu = fichier.read()
    if contenu.strip() == "":
        return False
    if "detective" not in donnees or "contexte" not in donnees or "verite" not in donnees:
        return False
    if donnees["detective"] is None or donnees["contexte"] is None or donnees["verite"] is None:
        return False
    return True

def charger():
    donnees = charger_fichier("Sauvegarde.json")
    detective = donnees["detective"]
    contexte = donnees["contexte"]
    verite = donnees["verite"]
    return detective, contexte, verite

def sauvegarder(detective, contexte, verite):
    donnees = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite,
        "sauvegarde_le": time.strftime("%d/%m/%Y %H:%M:%S")
    }
    ecrire_json(donnees, "sauvegarde")

def effacer():
    donnees ={
        "detective": None,
        "contexte": None,
        "verite": None,
        "sauvegarder_le": None
    }
