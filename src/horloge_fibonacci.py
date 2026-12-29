#PARTIE 5: HORLOGE DE FIBONACCI
#Cinq carres de cote 1, 1, 2, 3 et 5 (la suite de Fibonacci).
#  rouge = compte pour les heures, vert = compte pour les minutes,
#  bleu = compte pour les deux, blanc = ne compte pas.
#Heures = somme des carres rouges et bleus (de 1 a 12).
#Minutes = somme des carres verts et bleus, multipliee par 5.

import tkinter as tk
import time
from itertools import combinations

TAILLES = [1, 1, 2, 3, 5]
#position (colonne, ligne) de chaque carre dans une grille de 8 x 5 unites
POSITIONS = [(2, 0), (2, 1), (0, 0), (0, 2), (3, 0)]
UNITE = 100


def decomposer(valeur):
    """
    fonction qui trouve quels carres additionner pour obtenir la valeur
    @valeur : int entre 0 et 12
    @renvoie : set des indices des carres choisis
    """
    assert 0 <= valeur <= 12
    for nombre in range(len(TAILLES) + 1):
        for choix in combinations(range(len(TAILLES)), nombre):
            if sum(TAILLES[i] for i in choix) == valeur:
                return set(choix)


#jeu d'autotest
for v in range(13):
    assert sum(TAILLES[i] for i in decomposer(v)) == v


def couleurs(heures, minutes):
    """
    fonction qui renvoie la couleur de chaque carre pour une heure donnee
    @heures : int (0 a 23)
    @minutes : int (0 a 59)
    @renvoie : list de 5 couleurs
    """
    h = heures % 12 or 12
    carres_h = decomposer(h)
    carres_m = decomposer(minutes // 5)
    resultat = []
    for i in range(len(TAILLES)):
        if i in carres_h and i in carres_m:
            resultat.append("#2060FF")
        elif i in carres_h:
            resultat.append("#FF2020")
        elif i in carres_m:
            resultat.append("#20C040")
        else:
            resultat.append("white")
    return resultat


#jeu d'autotest
assert couleurs(13, 0).count("#FF2020") == 1     #13h00 -> 1h : un seul carre rouge


def mise_a_jour():
    """fonction qui redessine l'horloge chaque seconde"""
    canvas.delete("all")
    maintenant = time.localtime()
    for (col, lig), taille, couleur in zip(POSITIONS, TAILLES,
                                           couleurs(maintenant.tm_hour, maintenant.tm_min)):
        x, y = col * UNITE, lig * UNITE
        canvas.create_rectangle(x, y, x + taille * UNITE, y + taille * UNITE,
                                fill=couleur, outline="black", width=2)
    fenetre.title("Horloge de Fibonacci - " + time.strftime("%H:%M"))
    fenetre.after(1000, mise_a_jour)


#programme principal
if __name__ == "__main__":
    fenetre = tk.Tk()
    canvas = tk.Canvas(fenetre, bg="white", highlightthickness=0,
                       width=8 * UNITE, height=5 * UNITE)
    canvas.pack()
    mise_a_jour()
    fenetre.mainloop()
