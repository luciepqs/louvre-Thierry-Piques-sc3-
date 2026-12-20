def choisir_indices(type_affaire):
    if type_affaire=="faux_vol":
        indices_dispo=[101,107,109,110]
    else:
        indices_dispo=[101,102,103,104,105,106,107]
    if type_affaire=="mise_en_scene":
        indices_dispo.append(108)
    return indices_dispo

from personnages import *
def _cibles(role,verite):
    implique=[]
    innocente=[]
    if role=="contournement_alarme" or role=="temoignage_contradictoire":
        if verite["complice"] is not None:
            implique.append(verite["complice"])
        else:
            implique.append(verite["coupable_principal"])
    elif role=="empreinte_gants" or role=="chronologie_trou":
        implique.append(verite["coupable_principal"])
    elif role=="extrait_camera":
        if verite["type_affaire"]=="mise_en_scene":
            implique.append(verite["visiteur_piege"])
        else:
            implique.append(verite["coupable_principal"])
    elif role=="mise_en_scene":
        implique.append(verite["visiteur_piege"])
    elif role=="alibi_solide":
        for i in range (len(VISITEURS)):
            if (VISITEURS[i][0]!="coupable_principal" and VISITEURS[i][0]!="visiteur_piege"):
                innocente.append(VISITEURS[i][0])
        innocente.append()
    elif role=="faux_vol":
        for i in range (len(VISITEURS)):
            innocente.append(VISITEURS[i][0])
    return implique,innocente

def cartes_trouvees(detective,verite):
    with open("data/indices.json","r",encoding="utf-8") as f:
        cartes_indices=json.load(f)
    cartes=[]
    for indice in cartes_indices:
        if indice["id"] in detective["indices_trouves"]:
            implique,innocente=_cibles(indice["role"],verite)
            carte={}
            for cle in indice:
                carte[cle]=indice[cle]
            carte["implique"]=implique
            carte["innocente"]=innocente
            cartes.append(carte)
    return cartes

def analyser(detective,verite):
    pass

def afficher_cartes(detective,verite):
    cartes=cartes_trouvees(detective,verite)
    if len(cartes)==0:
        print("Aucune carte d'indice n'a été découverte")
    else:
        print("Voici toutes les cartes d'indices déjà découvertes:")
        for i in cartes:
            print("Identifiant:", i["id"])
            print("Titre:",i["titre"])
            print("Indice :",i["texte"])
            if "implique" in i:
                print("Personne impliquée(s):",i["implique"])
            if "innocente" in i:
                print("Personne innocentée(s):",i["innocente"])

def afficher_scores(scores):
    codes=list(scores.keys())
    L=[]
    for i in range(len(codes)):
        code=codes[i]
        L.append([scores[code],code])
    for i in range (len(L)):
        for j in range(i+1,len(L)):
            if L[j][0]>L[i][0]:
                a=L[i]
                L[i]=L[j]
                L[j]=a
    noms={}
    for i in VISITEURS:
        noms[i[0]]=i[1]
    for i in EMPLOYES:
        noms[i[0]]=i[1]
    print("Voici le classement des personnages classés du plus suspect au moins suspect")
    for i in range(len(L)):
        score=L[i][0]
        code=L[i][1]
        nom=noms.get(code,code)
        print(nom,"(",code,'):',score,'/100')





