import json
def chemin(nom):
    return "data/"+nom


def charger_fichier(nom):
    with open(chemin(nom),"r",encoding="utf-8") as f:
        return json.load(f)

def ecrire_json(donnees: object, nom: object) -> None:
    with open(chemin(nom),"w", encoding="utf-8") as f:
        json.dump(donnees,f)

def noter_au_journal(message):
    with open(chemin("journal_enquete.txt"), "a", encoding="utf-8") as f:
        f.write(message)

def remplacer_rapport(contenu):
    with open(chemin(contenu), "w", encoding="utf-8") as f:
        f.write(contenu)

def trier(scores):
    L= []
    L=list(scores.items())
    for i in range(len(L)):
        for j in range (i+1,len(L)):
            if L[i][1]>L[j][1]:
                L[i],L[j]=L[j],L[i]
    return L





