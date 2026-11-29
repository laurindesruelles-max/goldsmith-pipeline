"""Video 006 (Cargill): Getreidehafen bei Nacht, 1972 (Rekonstruktion, generisch – kein echtes Terminal, keine Logos).
Silos am Kai, ein Frachter liegt längsseits, ein Ladearm schüttet Getreide in den Laderaum (Partikel-Kaskade),
LKW fährt am Kai entlang, zwei Arbeiter klein im Bild. Natriumdampf-Licht. usage: python3 grainport1972.py <outdir> [still]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D
import assets as A

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "120"))
D.reset(samples=int(os.environ.get("SAMPLES", "10")), world=(0.02, 0.025, 0.045), world_strength=1.1)
rnd = random.Random(6)
# Wasser + Kai
D.box((300, 200, 0.1), (0, -110, -1.6), D.mat((0.02, 0.03, 0.045), 0.08, 0.2))
quay = A.texture("chipped_concrete", 0.3, tint=(0.35, 0.35, 0.37))
D.box((140, 30, 2.0), (0, 15, -0.5), quay)
# Silo-Reihe
silo = D.mat((0.5, 0.49, 0.46), 0.75)
for i in range(8): D.cyl(3.0, 26, (-24+i*6.2, 24, 13), silo, seg=28)
D.box((52, 7, 5), (-2.3, 24, 28.5), D.mat((0.42, 0.41, 0.39), 0.7))
# Frachter längsseits (Rumpf, Aufbau achtern, offene Luke)
hull = D.mat((0.18, 0.06, 0.05), 0.55, 0.3)
D.box((70, 12, 7), (0, -7, 1.0), hull)
D.box((70.2, 12.2, 0.4), (0, -7, 4.7), D.mat((0.08, 0.08, 0.09), 0.6))
D.box((10, 11, 8), (28, -7, 8.8), D.mat((0.85, 0.84, 0.8), 0.5))
for k in range(4): D.box((1.2, 0.1, 0.8), (24.5+k*2.3, -12.55, 10.5), D.mat((1, 0.85, 0.55), 0.4, emit=6))
D.box((12, 8, 0.2), (-6, -7, 4.95), D.mat((0.03, 0.03, 0.03), 0.9))              # Luke (dunkel)
D.box((11.5, 7.5, 0.25), (-6, -7, 4.6), D.mat((0.72, 0.58, 0.32), 0.9))           # Getreide im Laderaum
# Ladearm vom Silo zur Luke + Getreidestrahl (viele kleine Körner-Würfel, animiert fallend)
D.box((1.6, 30, 1.4), (-6, 8, 16), D.mat((0.35, 0.34, 0.32), 0.6, 0.4), rot=(math.radians(-14), 0, 0))
D.cyl(0.6, 9, (-6, -6.5, 10.5), D.mat((0.3, 0.3, 0.3), 0.6, 0.5), seg=12)
grain = D.mat((0.85, 0.68, 0.35), 0.8)
D.cyl(0.45, 4.2, (-6, -6.5, 7.3), D.mat((0.9, 0.7, 0.35), 0.9, emit=0.6), seg=12)
for i in range(220):
    g = D.box((0.22, 0.22, 0.22), (-6+rnd.uniform(-0.6, 0.6), -6.5+rnd.uniform(-0.6, 0.6), 6.0), grain)
    ph = rnd.random()
    for f0 in range(1 - int(ph*24), F1+24, 24):
        D.key(g, f0, loc=(g.location.x, g.location.y, 6.2)); D.key(g, f0+23, loc=(g.location.x, g.location.y, 4.8))
    D.linear(g)
D.point((-6, -9.5, 9.5), energy=2500, color=(1, 0.72, 0.4), radius=1.0)
# Natriumdampf-Masten am Kai
for x in (-30, -12, 6, 24):
    D.cyl(0.18, 12, (x, 4, 6), D.mat((0.3, 0.3, 0.3), 0.5, 0.7), seg=8)
    D.box((1.2, 0.6, 0.3), (x, 3.5, 12), D.mat((1, 0.6, 0.25), 0.3, emit=25))
    D.spot((x, 3.4, 11.8), (x, -2, 0), energy=3500, color=(1, 0.6, 0.25), size=110, blend=0.7, radius=0.3)
# 1970er LKW fährt am Kai entlang
c = D.car((-40, 9, 0.5), rot=0, color=(0.35, 0.3, 0.2), lights=True, length=6.5)
D.drive(c, 1, F1, (-40, 9, 0.5), (-12, 9, 0.5))
W1 = D.figure((-2, 2.5, 0.5), rot=math.radians(-100), shirt=(0.55, 0.45, 0.2), hat=True, seed=21)
D.walk(W1, 1, F1, (-1, 3.0, 0.5), (-5, 1.2, 0.5))
W2 = D.figure((4, 1.5, 0.5), rot=math.radians(-150), shirt=(0.22, 0.24, 0.28), seed=22)
D.pose(W2, 1, arm_r=(0, -60, 0)); D.pose(W2, F1, arm_r=(0, -80, 0))
D.sound("harbor_ships", 1, (-6, -6.5, 6), f1=F1, loop=True, gain=0.2, ref=20)
D.camera(lens=30)
for x in (-30, -15, 0, 15): D.box((0.4, 0.4, 0.4), (x, -12.6, 6.5), D.mat((1, 0.85, 0.55), 0.3, emit=20)); D.point((x, -13.5, 6.5), energy=900, color=(1, 0.8, 0.5), radius=0.4)
D.area((-6, -30, 20), (-6, -6, 4), energy=6000, color=(0.6, 0.7, 1.0), size=12)
D.camera_path([(1, (16, -32, 13), (-6, -6, 5.5)), (F1, (11, -28, 11.5), (-7, -6, 5.5))])
D.render(OUT, 1, F1, still=STILL)
