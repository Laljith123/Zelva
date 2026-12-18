# One episode, Paris 1925: a con man sells the Eiffel Tower for scrap.
# Scenes: T the Champ de Mars under the tower (the hook, the idea) | H a grand hotel salon (the secret meeting)
# | B the same salon, a quiet corner (the bribe) | R a night train platform (the getaway) | P the tower again (the dealer, too ashamed)
# | Z the tower, a month later (he comes back)
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import load; from tlhelp import seg
T, SPOKEN, DOC = load(1)
END = round(SPOKEN + 2.6, 2)
SCENES = [('T', 0.0, 13.9), ('H', 13.9, 29.3), ('B', 29.3, 41.0), ('R', 41.0, 44.6), ('P', 44.6, 47.6), ('Z', 47.6, END)]
SEG = seg(SCENES)
HL = r'1925|EIFFEL TOWER|ISN\'T HIS|CON MAN|RUSTING|FAKES|SCRAP|NOT A WORD|SECRECY|BRIBE|SO LITTLE|REAL|CASH|TRAIN|EMBARRASSED|AGAIN'
FILM = None
# short dips to black at the cuts (a time jump reads as a cut, never as the room changing)
DARK = [(13.65, 13.9, 0.25, 0.0), (13.9, 14.15, 0.0, 0.25), (29.05, 29.3, 0.25, 0.0), (29.3, 29.6, 0.0, 0.3),
        (40.75, 41.0, 0.25, 0.0), (41.0, 41.25, 0.0, 0.25), (44.35, 44.6, 0.25, 0.0), (44.6, 44.85, 0.0, 0.25),
        (47.35, 47.6, 0.25, 0.0), (47.6, 47.9, 0.0, 0.3), (END - 0.45, END + 1, 0.45, 0.0)]
WHITE = []
TITLE = (SPOKEN + 0.25, END)
TITLE_LINES = [('HE SOLD THE EIFFEL TOWER', 58, 0.40, (255, 214, 90)), ('...AND CAME BACK FOR MORE', 52, 0.455, (255, 255, 255)), ('A TRUE STORY, 1925', 46, 0.53, (230, 230, 230))]
