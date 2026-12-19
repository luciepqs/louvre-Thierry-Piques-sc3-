def choisir_indices(type_affaire):
    if type_affaire=="faux_vol":
        indices_dispo=[101,107,109,110]
    else:
        indices_dispo=[101,102,103,104,105,106,107]
    if type_affaire=="mise_en_scene":
        indices_dispo.append(108)
    return indices_dispo

def _cibles(role,verite):
    implique=[]
    innocente=[]
    if role=="contournement_alarme" or role=="temoignage_contradictoire":
        if complice in ...:
            implique.append(complice)
        else:
            implique.append(coupable_principal)
    elif role=="empreinte_gants" or role=="chronologie_trou":
        implique.append(coupable_principal)
    elif role=="extrait_camera":
        if type_affaire=="mise_en_scene":

        implique.append(coupable_principal)
