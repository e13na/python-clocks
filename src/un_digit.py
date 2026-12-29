#PARTIE 1: UN CHIFFRE SUR 7 SEGMENTS
#Appuyez sur un chiffre (0 a 9) du clavier : l'afficheur le montre.

import tkinter as tk
from sept_segments import dessiner_chiffre, largeur_chiffre, hauteur_chiffre, FOND

TAILLE = 30
MARGE = 40


def afficher(chiffre):
    """
    fonction qui efface l'ecran et dessine le chiffre choisi
    @chiffre : int entre 0 et 9
    """
    canvas.delete("all")
    dessiner_chiffre(canvas, MARGE, MARGE, chiffre, TAILLE)


def touche(evenement):
    """fonction appelee a chaque touche du clavier"""
    if evenement.char.isdigit():
        afficher(int(evenement.char))


#programme principal
if __name__ == "__main__":
    fenetre = tk.Tk()
    fenetre.title("Un digit - tapez un chiffre")
    canvas = tk.Canvas(fenetre, bg=FOND, highlightthickness=0,
                       width=largeur_chiffre(TAILLE) + 2 * MARGE,
                       height=hauteur_chiffre(TAILLE) + 2 * MARGE)
    canvas.pack()
    fenetre.bind("<Key>", touche)
    afficher(8)
    fenetre.mainloop()
