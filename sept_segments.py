#MODULE COMMUN: dessin d'un afficheur a 7 segments avec tkinter

#segments allumes pour chaque chiffre
#  a = haut, b = haut droite, c = bas droite, d = bas,
#  e = bas gauche, f = haut gauche, g = milieu
SEGMENTS = {
    0: "abcdef", 1: "bc", 2: "abged", 3: "abgcd", 4: "fgbc",
    5: "afgcd", 6: "afgedc", 7: "abc", 8: "abcdefg", 9: "abcdfg",
}

#couleur de chaque segment quand il est allume
COULEURS = {
    "a": "#FFFFFF", "b": "#FFFF99", "c": "#F9D84A", "d": "#AAFFFF",
    "e": "#E8388A", "f": "#A8EA9C", "g": "#E6E6FA",
}
ETEINT = "#111111"
FOND = "#000000"


#jeu d'autotest
assert SEGMENTS[8] == "abcdefg"
assert all(len(set(s)) == len(s) for s in SEGMENTS.values())


def dessiner_chiffre(canvas, x, y, chiffre, taille=20):
    """
    fonction qui dessine un chiffre sur 7 segments
    @canvas : tkinter.Canvas
    @x, y : int (coin haut gauche)
    @chiffre : int entre 0 et 9
    @taille : int (epaisseur d'un segment)
    """
    assert 0 <= chiffre <= 9, "Attention! le chiffre doit etre entre 0 et 9"

    t = taille
    l = 4 * t                      #longueur d'un segment
    rectangles = {
        "a": (x + t, y, x + t + l, y + t),
        "b": (x + t + l, y + t, x + 2 * t + l, y + t + l),
        "c": (x + t + l, y + 2 * t + l, x + 2 * t + l, y + 2 * t + 2 * l),
        "d": (x + t, y + 2 * t + 2 * l, x + t + l, y + 3 * t + 2 * l),
        "e": (x, y + 2 * t + l, x + t, y + 2 * t + 2 * l),
        "f": (x, y + t, x + t, y + t + l),
        "g": (x + t, y + t + l, x + t + l, y + 2 * t + l),
    }
    allumes = SEGMENTS[chiffre]
    for nom, (x1, y1, x2, y2) in rectangles.items():
        couleur = COULEURS[nom] if nom in allumes else ETEINT
        canvas.create_rectangle(x1, y1, x2, y2, fill=couleur, outline="")


def largeur_chiffre(taille=20):
    """renvoie la largeur d'un chiffre dessine avec cette taille"""
    return 6 * taille


def hauteur_chiffre(taille=20):
    """renvoie la hauteur d'un chiffre dessine avec cette taille"""
    return 11 * taille


def dessiner_deux_points(canvas, x, y, taille=20):
    """
    fonction qui dessine les deux points ':' entre les chiffres
    @x : int (centre horizontal)
    @y : int (haut du chiffre)
    """
    r = taille * 0.6
    h = hauteur_chiffre(taille)
    for cy in (y + h * 0.33, y + h * 0.67):
        canvas.create_oval(x - r, cy - r, x + r, cy + r, fill="white", outline="")


def dessiner_nombre(canvas, x, y, texte, taille=20):
    """
    fonction qui dessine une suite de chiffres et de ':' (par exemple "13:05:42")
    @texte : str
    @renvoie : int (position x apres le dernier caractere)
    """
    espace = taille
    for caractere in texte:
        if caractere == ":":
            dessiner_deux_points(canvas, x + espace, y, taille)
            x += 2 * espace
        else:
            dessiner_chiffre(canvas, x, y, int(caractere), taille)
            x += largeur_chiffre(taille) + espace
    return x


def largeur_nombre(texte, taille=20):
    """renvoie la largeur totale d'un texte dessine avec dessiner_nombre"""
    espace = taille
    total = 0
    for caractere in texte:
        total += 2 * espace if caractere == ":" else largeur_chiffre(taille) + espace
    return total
