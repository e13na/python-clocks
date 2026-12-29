#PARTIE 3: COMPTE A REBOURS 7 SEGMENTS
#Entrez une duree en secondes : l'afficheur compte jusqu'a 00:00.

import tkinter as tk
from sept_segments import dessiner_nombre, largeur_nombre, hauteur_chiffre, FOND

TAILLE = 20
MARGE = 30


def format_mm_ss(secondes):
    """
    fonction qui convertit un nombre de secondes en texte "MM:SS"
    @secondes : int entre 0 et 5999
    @renvoie : str
    """
    assert 0 <= secondes <= 5999, "Attention! maximum 99 minutes et 59 secondes"
    return f"{secondes // 60:02d}:{secondes % 60:02d}"


#jeu d'autotest
assert format_mm_ss(3) == "00:03"
assert format_mm_ss(75) == "01:15"
assert format_mm_ss(0) == "00:00"


def tic(restant):
    """
    fonction qui affiche le temps restant puis se rappelle 1 seconde plus tard
    @restant : int (secondes)
    """
    canvas.delete("all")
    dessiner_nombre(canvas, MARGE, MARGE, format_mm_ss(restant), TAILLE)
    if restant > 0:
        fenetre.after(1000, tic, restant - 1)
    else:
        fenetre.title("Compte a rebours - termine !")


#programme principal
if __name__ == "__main__":
    duree = int(input("Duree du compte a rebours (en secondes) : "))
    fenetre = tk.Tk()
    fenetre.title("Compte a rebours")
    canvas = tk.Canvas(fenetre, bg=FOND, highlightthickness=0,
                       width=largeur_nombre("00:00", TAILLE) + 2 * MARGE,
                       height=hauteur_chiffre(TAILLE) + 2 * MARGE)
    canvas.pack()
    tic(duree)
    fenetre.mainloop()
