#BONUS 2: HORLOGE MODULAIRE MODULO 12
#L'heure est affichee sur 7 segments au format 12 heures (13h -> 01h).

import tkinter as tk
import time
from sept_segments import dessiner_nombre, largeur_nombre, hauteur_chiffre, FOND

TAILLE = 15
MARGE = 30


def heure_modulo_12(heures):
    """
    fonction qui convertit une heure sur 24h en heure sur 12h
    @heures : int (0 a 23)
    @renvoie : int (1 a 12)
    """
    return heures % 12 or 12


#jeu d'autotest
assert heure_modulo_12(13) == 1
assert heure_modulo_12(0) == 12
assert heure_modulo_12(12) == 12


def mise_a_jour():
    """fonction qui redessine l'heure modulo 12 chaque seconde"""
    m = time.localtime()
    texte = f"{heure_modulo_12(m.tm_hour):02d}:{m.tm_min:02d}:{m.tm_sec:02d}"
    canvas.delete("all")
    dessiner_nombre(canvas, MARGE, MARGE + 40, texte, TAILLE)
    canvas.create_text(MARGE, MARGE, anchor="w", fill="#FF3B30", font=("Arial", 28),
                       text="PM" if m.tm_hour >= 12 else "AM")
    fenetre.after(1000, mise_a_jour)


#programme principal
if __name__ == "__main__":
    fenetre = tk.Tk()
    fenetre.title("Horloge modulo 12")
    canvas = tk.Canvas(fenetre, bg=FOND, highlightthickness=0,
                       width=largeur_nombre("00:00:00", TAILLE) + 2 * MARGE,
                       height=hauteur_chiffre(TAILLE) + 2 * MARGE + 40)
    canvas.pack()
    mise_a_jour()
    fenetre.mainloop()
