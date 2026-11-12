"""Read-only: geometry of EMI-relevant nets (pads, track length per layer, bounding box)."""
import math, re, sys
from collections import defaultdict
t = open(sys.argv[1], encoding="utf-8").read()
want = sys.argv[2:]
nets = dict((m.group(1), m.group(2)) for m in re.finditer(r'\(net (\d+) "([^"]*)"\)', t))
OX, OY = 130, 40
pads = defaultdict(list)
for m in re.finditer(r'\n\t\(footprint "([^"]+)"(.*?)(?=\n\t\(footprint "|\n\t\(gr_|\n\t\(zone|\n\t\(segment|\n\t\(via|\Z)', t, re.S):
    b = m.group(2); at = re.search(r'\(at (-?[\d.]+) (-?[\d.]+)(?: (-?[\d.]+))?\)', b)
    ref = re.search(r'\(property "Reference" "([^"]+)"', b).group(1)
    fx, fy, rot = float(at.group(1)), float(at.group(2)), float(at.group(3) or 0); a = math.radians(rot)
    for p in re.finditer(r'\(pad "([^"]*)" (\w+) (\w+)\s*\(at (-?[\d.]+) (-?[\d.]+)[^)]*\)(.*?)\n\t\t\)', b, re.S):
        n = re.search(r'\(net \d+ "([^"]*)"\)', p.group(6))
        if not n: continue
        px, py = float(p.group(4)), float(p.group(5))
        X = fx + px*math.cos(a) + py*math.sin(a) - OX; Y = fy - px*math.sin(a) + py*math.cos(a) - OY
        pads[n.group(1)].append((f"{ref}.{p.group(1)}", round(X, 2), round(Y, 2)))
segs = defaultdict(list)
for m in re.finditer(r'\(segment\s*\(start (-?[\d.]+) (-?[\d.]+)\)\s*\(end (-?[\d.]+) (-?[\d.]+)\)\s*\(width ([\d.]+)\)\s*\(layer "([^"]+)"\)\s*\(net (\d+)\)', t):
    x1, y1, x2, y2, w, l, n = m.groups()
    segs[nets.get(n, n)].append((float(x1)-OX, float(y1)-OY, float(x2)-OX, float(y2)-OY, float(w), l))
vias = defaultdict(int)
for m in re.finditer(r'\(via\s*\(at (-?[\d.]+) (-?[\d.]+)\).*?\(net (\d+)\)', t, re.S):
    vias[nets.get(m.group(3))] += 1
for n in want:
    L = defaultdict(float); W = set()
    for s in segs[n]:
        L[s[5]] += math.hypot(s[2]-s[0], s[3]-s[1]); W.add(s[4])
    print(f"{n}: pads {pads[n]}")
    print(f"   track mm per layer {dict((k, round(v,1)) for k,v in L.items())} widths {sorted(W)} vias {vias[n]}")
