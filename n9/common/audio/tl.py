"""Line times for one part, read from lines.json (copied next to this file): T = {line id: start s}, the part's spoken end."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
def load(part):
    doc = json.load(open(os.path.join(HERE, 'lines.json')))
    ls = [l for l in doc['lines'] if l['part'] == part]
    T = {l['id']: l['start'] for l in ls}
    spoken = max(l['start'] + l['len'] for l in ls)
    return T, spoken, doc
