"""Video 008 (First Brands): Earth-Zoom-Abstieg über eine Großstadt am Eriesee 2025 (Cleveland, Ohio – generisch
rekonstruiert). Abgeleitet von aerial_kirkland1995.py, ergänzt um Hochhäuser in der Innenstadt. Dunkler See links, Ufer mit Nadelbäumen, Einfamilienhäuser, Straße mit fahrenden Autos, flaches
Bürogebäude mit Parkplatz und warm leuchtendem Fenster (Ziel). Bedeckter Abend im Pazifik-Nordwesten. Realistisch,
kein Tilt-Shift. usage: python3 aerial_kirkland1995.py <outdir> [still_frame]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "60"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")), world=(0.45, 0.42, 0.45), world_strength=0.8)
rnd = random.Random(25)
# Land (Gras/Wald dunkelgrün) und See (x < -60)
D.box((1600, 3000, 0.2), (740, 0, -0.1), D.nmat((0.12, 0.16, 0.08), 0.25, 2.0, 0.95))
D.box((1400, 3000, 0.2), (-760, 0, -0.35), D.mat((0.04, 0.07, 0.1), 0.08, 0.3))      # Wasser, leicht spiegelnd
D.box((8, 3000, 0.25), (-58, 0, -0.12), D.mat((0.3, 0.28, 0.24), 0.95))               # Uferstreifen
# Straße parallel zum Ufer + Querstraße
D.road([(-20, -900), (-20, 900)], width=8)
D.road([(-20, -40), (400, -40)], width=7)
# Häuser entlang der Straße
# Innenstadt: Hochhaus-Raster nördlich der Querstraße (Richtung See)
for k in range(70):
    x = rnd.uniform(-10, 260); y = rnd.uniform(60, 420)
    h = rnd.uniform(12, 80) if x < 160 else rnd.uniform(8, 25)
    D.box((rnd.uniform(14, 26), rnd.uniform(14, 26), h), (x, y, h/2), D.nmat(rnd.choice([(0.35,0.38,0.42),(0.5,0.48,0.45),(0.22,0.25,0.3)]), 0.25, 3.0, 0.8))
    D.box((rnd.uniform(10,14), 0.2, h*0.8), (x, y-12, h*0.45), D.mat((1.0,0.78,0.45), 0.4, emit=rnd.choice([0,0,1.5,3.0])))
cols = [(0.62, 0.6, 0.55), (0.45, 0.5, 0.52), (0.55, 0.5, 0.42), (0.7, 0.68, 0.62), (0.38, 0.4, 0.36)]
for k in range(26):
    y = -400 + k*30 + rnd.uniform(-5, 5)
    if -70 < y < 40: continue
    side = 1
    D.house((-20+side*(16+rnd.uniform(0, 6)), y, 0), 9, 8, 5, rot=rnd.choice([0, math.pi/2]), wall=rnd.choice(cols),
            roof=(0.2, 0.2, 0.22), lit=0.3, seed=k)
for k in range(30):
    x = rnd.uniform(60, 500); y = rnd.uniform(-500, 40)
    if abs(y+40) < 20 or (x < 120 and abs(y) < 70): continue
    D.house((x, y, 0), 9, 8, 5, rot=rnd.choice([0, math.pi/2]), wall=rnd.choice(cols), roof=(0.2, 0.2, 0.22), lit=0.2, seed=40+k)
# Zielgebäude: flaches Bürogebäude (1990er) mit Parkplatz, Fenster zur Kamera (-y)
hx, hy = 40, 14
D.box((46, 22, 7), (hx, hy, 3.5), D.nmat((0.55, 0.52, 0.48), 0.1, 3.0, 0.9))
D.box((47, 23, 0.6), (hx, hy, 7.2), D.mat((0.25, 0.25, 0.26), 0.8))
glass = D.mat((0.06, 0.08, 0.1), 0.12, 0.4)
for i in range(9): D.box((3.4, 0.1, 1.6), (hx-18+i*4.5, hy-11.03, 4.6), glass)
win = D.box((3.4, 0.08, 1.6), (hx-2.0, hy-11.06, 4.6), D.mat((1.0, 0.7, 0.38), 0.4, emit=9.0))
D.point((hx-2.0, hy-10.0, 4.6), energy=260, color=(1, 0.7, 0.4), radius=0.6)
D.box((50, 26, 0.24), (hx, hy-26, 0.0), D.mat((0.1, 0.1, 0.105), 0.85))              # Parkplatz
for i in range(12):
    D.car((hx-22+i*4, hy-30, 0.12), rot=math.pi/2, color=rnd.choice([(0.5, 0.05, 0.05), (0.15, 0.2, 0.32), (0.55, 0.55, 0.55), (0.1, 0.25, 0.15), (0.75, 0.72, 0.6)]), name=f"pc{i}")
# Nadelbäume (Douglasien) überall, dicht am Ufer
for i in range(90):
    x = rnd.uniform(-55, 520); y = rnd.uniform(-700, 700)
    if abs(x-hx) < 30 and abs(y-hy+10) < 30: continue
    if abs(x+20) < 7 or y > 50: continue
    D.tree((x, y, 0), rnd.uniform(10, 22), seed=i, color=(0.05, 0.1, 0.05))
# fahrende Autos (mit Licht, Abend)
a = D.car((-22, -300, 0.12), rot=math.pi/2, color=(0.15, 0.2, 0.32), lights=True, name="c1"); D.drive(a, 1, F1, (-22, -300, 0.12), (-22, -60, 0.12), ease_in=False, ease_out=False, snd=False)
b = D.car((-18, 200, 0.12), rot=-math.pi/2, color=(0.6, 0.6, 0.6), lights=True, name="c2"); D.drive(b, 1, F1, (-18, 200, 0.12), (-18, -20, 0.12), ease_in=False, ease_out=False, snd=False)
D.sun(rot=(math.radians(80), 0, math.radians(-60)), energy=2.2, color=(1.0, 0.72, 0.5), angle=4)
D.camera(lens=35)
wx, wy, wz = hx-2.0, hy-11.06, 4.6
D.camera_path([
    (1,             (hx-80, hy-60, 700), (hx-40, hy, 0), 35),
    (int(F1*0.45),  (hx-20, hy-150, 150), (hx, hy, 3), 35),
    (int(F1*0.8),   (wx+4, wy-30, 14), (wx, wy, 4.8), 40),
    (F1,            (wx, wy-2.0, 4.6), (wx, wy+5, 4.6), 40),
])
D.render(OUT, 1, F1, still=STILL)
