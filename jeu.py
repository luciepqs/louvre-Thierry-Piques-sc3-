def entrer():
    input("Appuyez sur la touche Entrée afin de poursuivre le déroulement de l'enquête")


from personnages import *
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
        vis=[p for p in VISITEURS if p[0]!=coupable_principal]
        innocente=r.choice(vis)
    objets=charger_fichier("objets_voles.json")
    vol_au_depart=0
    for i in objets:
        vol_au_depart+=i["valeur_estimee"]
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
def _afficher_etat(detective,verite):
    print("--- État de l'enquête — Chapitre 3 --- ")
    print('Score du détective : ',detective.get('score',0))
    noms={}
    for i in VISITEURS:
        noms[i[0]]=i[1]
    for i in EMPLOYES:
        noms[i[0]]=i[1]
    suspects=detective.get("suspects_identifies",[])
    affichage=[noms.get(code,code) for code in suspects]
    print('Suspects identifiés (',len(suspects),"/7) : ".join(affichage))
    indices=detective.get("indices",[])
    print("Indices trouvés (",len(indices),"/7) :".join(indices))

from indices import *
def _relever_indice(detective,code,verite):
    indices_autorises=choisir_indices(verite["type_affaire"])
    if code in indices_autorises and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)
