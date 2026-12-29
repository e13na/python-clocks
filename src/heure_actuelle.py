#PARTIE 2: HORLOGE NUMERIQUE 7 SEGMENTS (HH:MM:SS)
#Affiche l'heure actuelle, mise a jour chaque seconde.

import tkinter as tk
import time
from sept_segments import dessiner_nombre, largeur_nombre, hauteur_chiffre, FOND

TAILLE = 15
MARGE = 30


def heure_texte():
    """
    fonction qui renvoie l'heure actuelle sous forme "HH:MM:SS"
    @renvoie : str
    """
    return time.strftime("%H:%M:%S")


#jeu d'autotest
assert len(heure_texte()) == 8
assert heure_texte()[2] == ":" and heure_texte()[5] == ":"


def mise_a_jour():
    """fonction qui redessine l'heure puis se rappelle dans 1 seconde"""
    canvas.delete("all")
    dessiner_nombre(canvas, MARGE, MARGE, heure_texte(), TAILLE)
    fenetre.after(1000, mise_a_jour)


#programme principal
if __name__ == "__main__":
    fenetre = tk.Tk()
    fenetre.title("Heure actuelle")
    canvas = tk.Canvas(fenetre, bg=FOND, highlightthickness=0,
                       width=largeur_nombre("00:00:00", TAILLE) + 2 * MARGE,
                       height=hauteur_chiffre(TAILLE) + 2 * MARGE)
    canvas.pack()
    mise_a_jour()
    fenetre.mainloop()
