# GARBO, Part 1 of 3: "The farmer who fooled Hitler".  Scenes, joined by quick dips to black:
# M British embassy, Madrid 1941 | C cafe terrace, Madrid night | L hotel room, Lisbon | B Abwehr office, Berlin | K MI5 office, London (knock at the door)
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import load; from tlhelp import seg, dark
T, SPOKEN, DOC = load(1)
END = round(SPOKEN + 3.1, 2)
SCENES = [('M', 0.0, 13.9), ('C', 13.9, 32.65), ('L', 32.65, 50.25), ('B', 50.25, 56.25), ('K', 56.25, END)]
SEG = seg(SCENES)
HL = r'HITLER|BRITISH|NAZIS|SPY|LONDON|LISBON|INVISIBLE|MAKE IT UP|BERLIN|MI5|ONE MORE'
FILM = None
DARK = dark(SCENES, END)
WHITE = []
TITLE = (SPOKEN + 0.2, END)
TITLE_LINES = [('GARBO', 150, 0.40, (255, 214, 90)), ('PART 1 OF 3', 64, 0.48, (255, 255, 255)), ('THE SPY WHO MADE IT ALL UP', 46, 0.54, (230, 230, 230))]
