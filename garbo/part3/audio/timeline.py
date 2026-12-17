# GARBO, Part 3 of 3: "The man who died twice".  K medals | S escaped Nazis | Q the bookshop (thirty-five years pass) | N New Orleans 1984 | Z Normandy 1984
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import load; from tlhelp import seg, dark
T, SPOKEN, DOC = load(3)
END = round(SPOKEN + 3.1, 2)
SCENES = [('K', 0.0, 12.8), ('S', 12.8, 18.0), ('Q', 18.0, 32.2), ('N', 32.2, 47.1), ('Z', 47.1, END)]
SEG = seg(SCENES)
HL = r'IRON CROSS|BOTH SIDES|DIES|DEAD|MALARIA|DOESN.T|VENEZUELA|NIGEL WEST|PERFORMANCE|NORMANDY|MADE THEM UP|THOUSANDS'
FILM = None
DARK = dark(SCENES, END, extra=[(27.75, 28.05, 0.3, 0.0), (28.05, 28.4, 0.0, 0.35)])   # thirty-five years pass
WHITE = []
TITLE = (SPOKEN + 0.2, END)
TITLE_LINES = [('GARBO', 150, 0.40, (255, 214, 90)), ('PART 3 OF 3', 64, 0.48, (255, 255, 255)), ('THE MAN WHO DIED TWICE', 46, 0.54, (230, 230, 230))]
