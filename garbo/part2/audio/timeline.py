# GARBO, Part 2 of 3: "The army of ghosts".  K MI5 office | H safe house, the 27 agents | B Berlin | R radio room, D-Day night | A Calais beach | R the message
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import load; from tlhelp import seg, dark
T, SPOKEN, DOC = load(2)
END = round(SPOKEN + 3.1, 2)
SCENES = [('K', 0.0, 13.2), ('H', 13.2, 31.3), ('B', 31.3, 38.5), ('R', 38.5, 61.6), ('A', 61.6, 68.6), ('R', 68.6, END)]
SEG = seg(SCENES)
HL = r'GARBO|GHOSTS|NOT ONE|REAL|PENSION|WHERE|KENT|D-DAY|TRICK|CALAIS|HITLER|JUAN'
FILM = None
DARK = dark(SCENES, END)
WHITE = []
TITLE = (SPOKEN + 0.2, END)
TITLE_LINES = [('GARBO', 150, 0.40, (255, 214, 90)), ('PART 2 OF 3', 64, 0.48, (255, 255, 255)), ('THE ARMY THAT NEVER WAS', 46, 0.54, (230, 230, 230))]
