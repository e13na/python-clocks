#BONUS 1: HORLOGE DE TURING
#Les heures, minutes et secondes sont ecrites en binaire sur 6 bits.

import tkinter as tk
import time


def binaire_6_bits(nombre):
    """
    fonction qui convertit un nombre (0 a 63) en texte binaire sur 6 bits
    @nombre : int
    @renvoie : str
    """
    assert 0 <= nombre <= 63
    resultat = ""
    while nombre > 0:
        resultat = str(nombre % 2) + resultat
        nombre //= 2
    while len(resultat) < 6:
        resultat = "0" + resultat
    return resultat


#jeu d'autotest
assert binaire_6_bits(11) == "001011"
assert binaire_6_bits(13) == "001101"
assert binaire_6_bits(12) == "001100"


def mise_a_jour():
    """fonction qui redessine les trois lignes chaque seconde"""
    canvas.delete("all")
    maintenant = time.localtime()
    lignes = [("HH", maintenant.tm_hour), ("MM", maintenant.tm_min), ("SS", maintenant.tm_sec)]
    for n, (nom, valeur) in enumerate(lignes):
        y = 60 + n * 100
        canvas.create_text(60, y, text=nom, font=("Arial", 32))
        for k, bit in enumerate(binaire_6_bits(valeur)):
            x = 170 + k * 75
            canvas.create_rectangle(x - 25, y - 25, x + 25, y + 25, width=2)
            canvas.create_text(x, y, text=bit, font=("Arial", 28))
    fenetre.after(1000, mise_a_jour)


#programme principal
if __name__ == "__main__":
    fenetre = tk.Tk()
    fenetre.title("Horloge de Turing")
    canvas = tk.Canvas(fenetre, bg="white", highlightthickness=0, width=600, height=300)
    canvas.pack()
    mise_a_jour()
    fenetre.mainloop()
