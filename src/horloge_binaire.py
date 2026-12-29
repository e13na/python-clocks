#PARTIE 4: HORLOGE BINAIRE
#Chaque chiffre de HH:MM:SS est une colonne de 4 cercles (8, 4, 2, 1 de haut en bas).
#Un cercle blanc vaut 1, un cercle bleu vaut 0.

import tkinter as tk
import time

BLEU = "#0000FF"
RAYON = 20


def chiffre_en_bits(chiffre):
    """
    fonction qui convertit un chiffre (0 a 9) en 4 bits, du poids fort au poids faible
    @chiffre : int
    @renvoie : list de 4 int
    """
    assert 0 <= chiffre <= 9
    return [(chiffre >> k) & 1 for k in (3, 2, 1, 0)]


#jeu d'autotest
assert chiffre_en_bits(1) == [0, 0, 0, 1]
assert chiffre_en_bits(6) == [0, 1, 1, 0]
assert chiffre_en_bits(9) == [1, 0, 0, 1]


def mise_a_jour():
    """fonction qui redessine l'horloge binaire chaque seconde"""
    canvas.delete("all")
    texte = time.strftime("%H:%M:%S")
    canvas.create_text(200, 40, text=texte, fill="white", font=("Arial", 36))
    canvas.create_text(200, 90, text="HH: MM: SS", fill="white", font=("Arial", 36))

    chiffres = [int(c) for c in texte if c != ":"]
    for colonne, chiffre in enumerate(chiffres):
        x = 75 + colonne * 2 * RAYON + (colonne // 2) * 15
        for ligne, bit in enumerate(chiffre_en_bits(chiffre)):
            y = 145 + ligne * 2 * RAYON
            couleur = "white" if bit else BLEU
            canvas.create_oval(x - RAYON, y - RAYON, x + RAYON, y + RAYON,
                               fill=couleur, outline="black")
    fenetre.after(1000, mise_a_jour)


#programme principal
if __name__ == "__main__":
    fenetre = tk.Tk()
    fenetre.title("Horloge binaire")
    canvas = tk.Canvas(fenetre, bg=BLEU, highlightthickness=0, width=400, height=330)
    canvas.pack()
    mise_a_jour()
    fenetre.mainloop()
