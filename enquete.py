import json


def trouve_personne(code):
    fichier=open("data/visiteurs.json","r",encoding="utf-8")
    visiteurs=json.load(fichier)
    fichier.close()
    fichier=open("data/employes.json","r",encoding="utf-8")
    employes=json.load(fichier)
    fichier.close()
    for personne in visiteurs:
        if personne["code"]==code:
            return "visiteur", personne["nom"], personne["role"]
    for personne in employes:
        if personne["code"]==code:
            return "employe", personne["nom"], personne ["role"]
    return "visiteur", "employe", "personne"


def trouver_personne(code):


def interroger(detective, code, verite, contexte):
    role: object
    categorie, nom, role=trouver_personne(code)
    if categorie is None:
        print("Personnage introuvable")
        return
    fichier=open("data/temoignages.json", "r", encoding="utf-8")
    temoignages = json.load(fichier)
    fichier.close()
    temoignage_personne=None
    for temoignage in temoignages:
        if temoignages["code"]==code:
            temoignage_personne=temoignage
            break
        if temoignage_personne is None:
            print("Aucun témoignage disponible.")
            return
        applique = False
        if code == verite["coupable_principal"]:
            applique = True
        if code == verite["complice"]:
            applique = True
        if applique :
            version = temoignage_personne["coupable"]
        else :
            version = temoignage_personne["innocent"]
        phrase = random.choice(version)
        if applique :
            attitude = "nerveux"
        else :
            attitude = "calme"
        tirage = random.randint(1,10)
        if tirage <= 3 :
            if attitude == "nerveux":
                attitude = "calme"
            else :
                attitude = "nerveux"
        print("\n")
        print("Personnage :", nom)
        print("Role : ", role)
        print("Témoignage :", phrase)
        print("Attitude :", attitude )
        if "personnage_interrogees" not in contexte :
            contexte["personnes_interrogees"] = []
        if code not in context["personnes_interrogees"]:
            contexte["personne_interrogees"].append(code)
            detective["score"]+=5
        if categorie == "visiteur":
            if code not in detective["suspects_identifies"]:
                detective["suspect_identifies"].append(code)

