"""Video 009 (Families): Earth-Zoom-Abstieg über eine Kleinstadt in den Ozarks, Sommer 1962 (Rogers, Arkansas –
generisch rekonstruiert). Grüne Hügel, Hauptstraße mit niedrigen Backsteinbauten, Oldtimer fahren, flacher Laden
mit großem leeren Schild und Parkplatz (Ziel), warmes Abendlicht. Realistisch, kein Tilt-Shift.
usage: python3 aerial_rogers1962.py <outdir> [still_frame]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "72"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")), world=(0.55, 0.62, 0.72), world_strength=0.9)
rnd = random.Random(62)
D.box((2400, 3000, 0.2), (0, 0, -0.1), D.nmat((0.2, 0.24, 0.1), 0.3, 2.0, 0.95))          # Wiesen/Felder
for i in range(14):                                                                          # Felder in Streifen
    D.box((rnd.uniform(80, 160), rnd.uniform(80, 200), 0.05), (rnd.uniform(-700, 700), rnd.uniform(-900, 900), 0.02),
          D.nmat(rnd.choice([(0.35, 0.32, 0.15), (0.16, 0.22, 0.08), (0.28, 0.3, 0.12)]), 0.2, 3.0, 0.95))
D.road([(0, -1200), (0, 1200)], width=10)          # Hauptstraße N-S
D.road([(-600, 30), (600, 30)], width=8)           # Querstraße
cols = [(0.55, 0.3, 0.22), (0.62, 0.5, 0.38), (0.7, 0.66, 0.58), (0.5, 0.36, 0.28), (0.8, 0.78, 0.7)]
# Innenstadt: Backsteinzeile an der Hauptstraße
for k in range(16):
    y = 60 + k*14
    for side in (-1, 1):
        D.box((11, 12, rnd.uniform(6, 9)), (side*13, y, 3.5), D.nmat(rnd.choice(cols), 0.15, 3.0, 0.9))
# Wohnhäuser
for k in range(170):
    x = rnd.uniform(-260, 300); y = rnd.uniform(-320, 360)
    if abs(x) < 30 or abs(y-30) < 15 or (abs(x-40) < 50 and abs(y+40) < 50): continue
    D.house((x, y, 0), 9, 8, 5, rot=rnd.choice([0, math.pi/2]), wall=rnd.choice(cols), roof=(0.25, 0.22, 0.2), lit=0.15, seed=k)
# Zielgebäude: flacher Discount-Laden (1962) mit großem leeren Schild, Fenster zur Kamera (-y)
hx, hy = 45, -30
D.box((40, 24, 6), (hx, hy, 3), D.nmat((0.78, 0.74, 0.66), 0.08, 3.0, 0.9))
D.box((41, 25, 0.5), (hx, hy, 6.2), D.mat((0.3, 0.28, 0.26), 0.8))
D.box((22, 0.4, 3.2), (hx, hy-12.3, 7.6), D.mat((0.92, 0.9, 0.84), 0.6))                   # leeres Schild
glass = D.mat((0.08, 0.1, 0.12), 0.12, 0.4)
for i in range(7): D.box((3.6, 0.1, 2.2), (hx-15+i*5, hy-12.03, 2.0), glass)
win = D.box((3.6, 0.08, 2.2), (hx, hy-12.06, 2.0), D.mat((1.0, 0.78, 0.5), 0.4, emit=6.0))
D.point((hx, hy-11.0, 2.0), energy=220, color=(1, 0.78, 0.5), radius=0.6)
D.box((50, 28, 0.24), (hx, hy-27, 0.0), D.mat((0.2, 0.2, 0.2), 0.85))                     # Parkplatz
oldc = [(0.55, 0.12, 0.1), (0.35, 0.55, 0.6), (0.85, 0.8, 0.62), (0.2, 0.3, 0.45), (0.6, 0.6, 0.58), (0.3, 0.45, 0.3)]
for i in range(9):
    D.car((hx-20+i*5, hy-32, 0.12), rot=math.pi/2, color=rnd.choice(oldc), name=f"pc{i}")
for i in range(380):                                                                         # Laubbäume
    x = rnd.uniform(-300, 340); y = rnd.uniform(-380, 420)
    if abs(x-hx) < 35 and abs(y-hy+8) < 35: continue
    if abs(x) < 25: continue
    D.tree((x, y, 0), rnd.uniform(8, 14), seed=i, color=(0.12, 0.2, 0.07))
a = D.car((-3, -400, 0.12), rot=math.pi/2, color=(0.55, 0.12, 0.1), name="c1"); D.drive(a, 1, F1, (-3, -400, 0.12), (-3, -40, 0.12), ease_in=False, ease_out=False, snd=False)
b = D.car((3, 300, 0.12), rot=-math.pi/2, color=(0.35, 0.55, 0.6), name="c2"); D.drive(b, 1, F1, (3, 300, 0.12), (3, -10, 0.12), ease_in=False, ease_out=False, snd=False)
D.sun(rot=(math.radians(68), 0, math.radians(-40)), energy=3.0, color=(1.0, 0.86, 0.66), angle=4)
D.camera(lens=35)
wx, wy, wz = hx, hy-12.06, 2.0
D.camera_path([
    (1,             (hx-90, hy-80, 720), (hx-30, hy, 0), 35),
    (int(F1*0.45),  (hx-20, hy-160, 160), (hx, hy, 3), 35),
    (int(F1*0.8),   (wx+4, wy-30, 10), (wx, wy, 2.4), 40),
    (F1,            (wx, wy-2.0, 2.0), (wx, wy+5, 2.0), 40),
])
D.render(OUT, 1, F1, still=STILL)
