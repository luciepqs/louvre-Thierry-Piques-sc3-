def entrer():
    input("Appuyez sur la touche Entrée afin de poursuivre le déroulement de l'enquête")
print(entrer())

from personnages import VISITEURS, EMPLOYES
import random as r
from utils import charger_fichier
def _generer_partie():
    affaires=["voleur_unique","voleur_complice","mise_en_scene","faux_vol"]
    type_affaire=r.choice(affaires)
    if type_affaire!="faux_vol":
        coupable_principal=r.choice(VISITEURS)[0]
    else:
        coupable_principal=None
    complice=None
    innocente=None
    if type_affaire=="voleur_complice":
        complice=r.choice(EMPLOYES)[0]
    elif type_affaire=="mise_en_scene":
        vis=list(VISITEURS)[0]
        vis.remove(coupable_principal)
        innocente=r.choice(vis)
    objets=charger_fichier("objets_voles.json")
    vol_au_depart=0
    for i in objets:
        vol_au_depart+=i["valeur_estimee"]
    print(vol_au_depart)
    scores_de_base={}
    for i in VISITEURS:
        scores_de_base[i[0]]=r.randint(5,30)
    for i in EMPLOYES:
        scores_de_base[i[0]]=r.randint(5,30)
    verite={
        "coupable_principal": coupable_principal,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": vol_au_depart,
        "scores_de_base": scores_de_base,
    }

    return verite
