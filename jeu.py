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

def _chapitre1(detective, contexte, verite) :
    print("")
    print("======")
    print("CHAPITRE 1 - DECOUVERTE DU VOL")
    print("======")
    time.sleep(1)
    print("Paris, 8h05. Une nuit froide de mars vient de s'achever.")
    time.sleep(1.5)
    print("Le téléphone sonne : le directeur du musée de Louvre est au bout du fil.")
    time.sleep(1.5)
    print("Détective", detective["nom"], "il faut venir immédiatement !!")
    time.sleep(1.5)
    print("Cette nuit, la Galerie d'Apollon a été dérobée. Quatre pièces majeures ont disparu")
    time.sleep(1.5)
    objets = charger_fichier("objets_voles.json")
    for i in objets:
        print("--------")
        print("Nom:", i["nom"])
        print("Vitrine :", i["vitrine"])
        print("Emplacement :", i["emplacement"])
        print("Valeur :", i["valeur_estimee"])
        print("--------")
        time.sleep(2)
        noter_au_journal("Début de l'enquête : quatre bijoux ont disparu de la Galerie d'Apollon")
        detective["chapitre"] = 2

def _chapitre2 (detective, contexte, verite):
    pass
from indices import *
from enquete import*
def _chapitre3 (detective, contexte, verite):
    print("============")
    print("CHAPITRE 3 - INTERROGATOIRES")
    print("============")
    time.sleep(3)
    print("")
    print("Sept visiteurs étaient présents au musée :")
    print("")
    time.sleep(1.5)
    for personnage in VISITEURS:
        time.sleep(1)
        print (personnage[0], "-", personnage[1], "(", personnage[2], ")")
    time.sleep(2)
    print("")
    print ("Cinq membres étaient de service :")
    print("")
    for personnage in EMPLOYES :
        time.sleep(1)
        print(personnage[0], "-", personnage[1], "(",personnage[2],")")
    time.sleep(1)
    suite = False
    while suite == False:
        print("")
        demande_joueur = input("Saisissez un code d'individus (écrivez 'aide' pour obtenir de l'aide ou'suite' pour continuer):")
        demande_joueur = demande_joueur.strip().lower()
        time.sleep(0.5)
        print("")
        if demande_joueur == "aide" :
            for personnage in VISITEURS:
                print(personnage[0], "-", personnage[1])
            for personnage in EMPLOYES :
                print(personnage[0], "-", personnage[1])
        elif demande_joueur == "suite":
            suite = True
        elif demande_joueur:
            code_valide = False
            for personnage in VISITEURS:
                if demande_joueur == personnage[0].lower():
                    code_valide = True
            for personnage in EMPLOYES :
                if demande_joueur == personnage[0].lower():
                    code_valide = True
            if code_valide == True :
                interroger(detective, demande_joueur.upper(), verite, contexte)
            else :
                print("Code invalide, veuillez réessayer")
        else :
            print("Veuillez saisir un code, 'aide' ou 'suite'.")
    _relever_indice(detective, "I03", verite)
    reussite_mots_cles = mots_cles(detective)
    if reussite_mots_cles == True :
        _relever_indice(detective,"I04", verite)
    else :
        print("Le registre reste inexploitable : vous n'avez pas réussi a identifier le mot-clé")
    _relever_indice(detective, "I05", verite)
    noter_au_journal("Chapitre 3 : Interrogatoiures effectués et ercherche des mots-clés terminée.")
    detective["chapitre"] = 4

from sauvegarde import *
def debuter_enquete(detective):
    if verifier()
        choix=input("Une partie est déja en cours, voulez vous la reprendre (oui/non):")
        if choix=="oui":
            detective_sauve,contexte,verite=charger()
            detective.clear()
            detective.upadate(detective_sauve)
            print("Bienvenue de nouveau", detective["nom"])
            _afficher_etat(detective,verite)
        else:
            verite=_generer_partie()
            contexte={"interroges":[]}
            detective["chapitre"]=1
            detective["score"] =0
            detective["suspects_identifies"] = []
            detective["indices_trouves"]=[]
    else:
        verite=_generer_partie()
        contexte={"interroges":[]}
        detective["chapitre"]=1
        detective["score"] =0
        detective["suspects_identifies"]=[]
        detective["indices_trouves"]=[]
    while detective ["chapitre"]<=6:
        if detective ["chapitre"]==1:
            _chapitre1(detective, contexte,verite)
        elif detective["chapitre"] == 2:
            _chapitre2(detective, contexte, verite)
        elif detective["chapitre"] == 3:
            _chapitre3(detective, contexte, verite)
        elif detective["chapitre"] == 4:
            _chapitre4(detective, contexte, verite)
        elif detective["chapitre"] == 5:
            _chapitre5(detective, contexte, verite)
        elif detective["chapitre"] == 6:
            _chapitre6(detective, contexte, verite)
        sauvergarde(detective,contexte,verite)
    effacer()
    print("Partie terminée")




