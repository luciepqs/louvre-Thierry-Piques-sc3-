from personnages import *
import random
from utils.py import *
def trouver_personne(code):
    for personnage in VISITEURS:
        if personnage[0] == code:
            return "visiteur", personnage[1], personnage[2]
    for personnage in EMPLOYES:
        if personnage[0] == code:
            return "employe", personnage[1], personnage[2]
    return None, None, None

def interroger(detective, code:{},verite:{}, contexte:{} ):
    categorie, nom, role = trouver_personne(code)
    if categorie is None:
        print("Personnage introuvable")
        return
    temoignages = charger_fichier("témoignages.json")
    fiche = None
    for personnage in temoignages:
        if personnage["code"] == code:
            fiche = personnage
            break
    if fiche is None:
        print("Témoignage introuvable")
        return
    implique = (
        code == verite["coupable_princiapl"]
        or code == verite["complice"]
    )
    if implique:
        branche = "coupable"
        attitude = "nerveux"
    else:
        branche = "innocent"
        attitude = "calme"
    temoignage = random.choice(fiche[branche])
    tirage = random.randint(a:1, b:10)
    if tirage <= 3:
        if attitude == "nerveux":
            attitude = "calme"
        else:
            attitude = "nerveux"
    print("Interrogatoire de", nom)
    print("Role :", role)
    print("Micro-attitude :", attitude)
    if code not in contexte["personnes_interrogees"]:
        contexte["personnes_interrogees"].append(code)
        detective["score"] += 5
    if categorie == "visiteur":
        if code not in detective["suspects_identifies"]:
            detective["suspects_identifies"].append(code)





