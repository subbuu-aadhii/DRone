"""Read-only: copper area per layer (zone fills + tracks + SMD pads) in a .kicad_pcb."""
import math, re, sys
from collections import defaultdict
t = open(sys.argv[1], encoding="utf-8").read()
area = defaultdict(float)
for fp in re.finditer(r'\(filled_polygon\s*\(layer "([^"]+)"\)\s*\(pts(.*?)\)\s*\)', t, re.S):
    pts = [(float(a), float(b)) for a, b in re.findall(r'\(xy (-?[\d.]+) (-?[\d.]+)\)', fp.group(2))]
    s = sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
    area[fp.group(1)] += abs(s)/2
zone = dict(area)
for m in re.finditer(r'\(segment\s*\(start (-?[\d.]+) (-?[\d.]+)\)\s*\(end (-?[\d.]+) (-?[\d.]+)\)\s*\(width ([\d.]+)\)\s*\(layer "([^"]+)"\)', t):
    x1,y1,x2,y2,w,l = m.groups(); area[l] += math.hypot(float(x2)-float(x1), float(y2)-float(y1))*float(w)
board = 100*100 - 4*12.5*10.5
for l in ["F.Cu","In1.Cu","In2.Cu","B.Cu"]:
    print(f"{l}: zone {zone.get(l,0):7.0f} mm2, total {area[l]:7.0f} mm2, coverage {100*min(area[l],board)/board:5.1f}%")
print("board area", board)
