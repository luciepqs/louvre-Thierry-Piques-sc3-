def choisir_indices(type_affaire):
    if type_affaire=="faux_vol":
        indices_dispo=[101,107,109,110]
    else:
        indices_dispo=[101,102,103,104,105,106,107]
    if type_affaire=="mise_en_scene":
        indices_dispo.append(108)
    return indices_dispo

from personnages import VISITEURS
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
    pass
def analyser(detective,verite):
    pass
def afficher_cartes(detective,verite):
    pass
def afficher_scores(scores):
    pass


