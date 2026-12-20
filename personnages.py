import json
from utils import chemin
def _lire_personnages(nom_fichier):
    personnages=[]
    with open(chemin(nom_fichier),"r",encoding="utf-8")as f:
        donnees=json.load(f)
    for personnage in donnees:
        code=personnage["code"]
        nom=personnage["nom"]
        role=personnage["role"]
        personnages.append((code,nom,role))
    return tuple(personnages)
VISITEURS=_lire_personnages("visiteurs.json")
EMPLOYES=_lire_personnages("employes.json")
CODES={}
for tuple in VISITEURS:
    CODES[tuple[0]]=tuple[1]
for tuple in EMPLOYES:
    CODES[tuple[0]]=tuple[1]
    


