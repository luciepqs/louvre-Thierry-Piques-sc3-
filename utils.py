import json
def chemin(nom):
    print("data/",nom)
print (chemin("visiteurs"))

def charger_fichier(nom):
    f=open(nom,"r")
    L=[]
    L.append(f.readline())
    f.close()
    return L

def ecrire_json(donnees,nom):
    f=open(nom,"a")
    f.write(json.dumps(donnees))
    f.close()

def noter_au_journal(message):
    f=open(data/journal_enquete.txt,"a")
    f.write(message)
    f.close()

def remplacer_rapport(contenu):
    with open("data/rapport_final.txt","w",encoding="utf-8") as f:
        f.write(contenu)
        f.close()

def trier(scores):
    L= []
    L=list(scores.items())
    for i in range(len(L)):
        for j in range (i+1,len(L)):
            if L[i][1]>L[j][1]:
                L[i],L[j]=L[j],L[i]
    return L





