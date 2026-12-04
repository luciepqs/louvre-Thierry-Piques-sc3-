def chemin(nom):
    print("data/",nom)

def charger_fichier(nom):
    f=open(nom,"r")
    L=[]
    L.append(f.readline())
    f.close()
    return L

def ecrire_json(donnees,nom):
    f=open(nom,"w")
    f.write(json.dumps(donnees))
    f.close()

def noter_au_journal(message):
    f=open(data/journal_enquete.txt,"w")
    f.write(message)
    f.close()

def remplacer_rapport(contenu):

