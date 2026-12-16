import time
def titre():
    print("Le mystère du Louvre est un jeu d'enquête en Python ou le joueur incarne un detective chargé de résoudre un vol au musée du Louvre. Il doit trouver des indices, interroger des suspects et résoudre des énigmes pour découvrir le coupable ")

def main():
    nom_saisi=input("Entre le nom du détective:")
    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }
    print(titre())
    time.sleep(2)
    print(nom_saisi,"Préparez-vous pour l'enquête")

