# One episode. Scenes: A the sky (a girl falling, strapped in her seat) | C the plane's cabin in a storm | A again (the fall into the trees)
# | J the jungle: one set, from the wreck along the creek to a hut by the river
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import load; from tlhelp import seg
T, SPOKEN, DOC = load(1)
END = round(SPOKEN + 2.6, 2)
SCENES = [('A', 0.0, 6.75), ('C', 6.75, 14.3), ('A', 14.3, 18.65), ('J', 18.65, END)]
SEG = seg(SCENES)
HL = r'1971|TWO MILES|STRAPPED|SEVENTEEN|LIGHTNING|THREE KILOMETRES|ALONE|NINETY-ONE|ONLY ONE|WATER|FOLLOW|MAGGOTS|HUT|SAVED|SCIENTIST'
FILM = None
# quick dips to black at the cuts into and out of the cabin and into the jungle; the lightning strike cuts on a white flash
DARK = [(6.45, 6.75, 0.3, 0.0), (6.75, 7.05, 0.0, 0.3), (18.35, 18.65, 0.3, 0.0), (18.65, 19.2, 0.0, 0.55), (END - 0.45, END + 1, 0.45, 0.0)]
WHITE = [(14.0, 14.3, 0.08, 0.0), (14.3, 14.55, 0.0, 0.25)]
TITLE = (SPOKEN + 0.25, END)
TITLE_LINES = [('SHE FELL 3 KM', 92, 0.40, (255, 214, 90)), ('AND WALKED OUT', 92, 0.46, (255, 255, 255)), ('A TRUE STORY, 1971', 46, 0.53, (230, 230, 230))]
