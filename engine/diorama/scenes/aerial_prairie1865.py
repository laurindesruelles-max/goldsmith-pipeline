"""Video 006 (Cargill): Earth-Zoom-Abstieg über eine Prärie-Siedlung 1865 (Conover, Iowa – generisch rekonstruiert).
Flaches Grasland, gerade Eisenbahnlinie, ein paar Holzhäuser an einer Erdstraße, am Gleis ein hölzernes Getreidelager
mit warm leuchtendem Fenster. Pferdewagen/Figur auf dem Weg. Abendlicht. Neu gebaut, realistisch, kein Tilt-Shift.
usage: python3 aerial_prairie1865.py <outdir> [still_frame]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "72"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")), world=(0.5, 0.42, 0.36), world_strength=0.55)
rnd = random.Random(8)
# Prärie: goldgrünes Gras, Felder als leicht andersfarbige Streifen
D.box((3000, 3000, 0.2), (0, 0, -0.1), D.nmat((0.32, 0.27, 0.12), 0.25, 2.0, 0.95))
for i in range(-8, 9):
    if rnd.random() < 0.6:
        D.box((rnd.uniform(60, 140), rnd.uniform(60, 140), 0.21), (i*130+rnd.uniform(-20, 20), rnd.uniform(-500, 500), -0.09),
              D.nmat(rnd.choice([(0.42, 0.34, 0.14), (0.26, 0.24, 0.1), (0.36, 0.3, 0.16)]), 0.2, 3.0, 0.95))
# Eisenbahn (Ost-West entlang x): Schotterdamm, Schwellen, Schienen
D.box((3000, 4.0, 0.5), (0, 0, 0.15), D.nmat((0.33, 0.3, 0.27), 0.2, 8.0, 0.95))
rail = D.mat((0.25, 0.22, 0.2), 0.35, 0.8); tie = D.mat((0.2, 0.13, 0.08), 0.9)
for x in range(-400, 401, 1):
    D.box((0.25, 2.6, 0.15), (x*1.0, 0, 0.45), tie) if abs(x) < 120 else None
D.box((3000, 0.08, 0.12), (0, -0.72, 0.58), rail); D.box((3000, 0.08, 0.12), (0, 0.72, 0.58), rail)
# Erdstraße quer + Holzhäuser
D.box((6, 600, 0.22), (-30, -300, -0.08), D.mat((0.36, 0.27, 0.18), 0.95))
wood = [(0.45, 0.33, 0.22), (0.38, 0.28, 0.2), (0.52, 0.42, 0.3), (0.3, 0.22, 0.16)]
for k in range(9):
    side = -1 if k % 2 else 1
    D.house((-30+side*10, -18-k*16, 0), 7, 6, 4.5, rot=math.pi/2, wall=rnd.choice(wood), roof=(0.25, 0.2, 0.17), lit=0.25, seed=k)
# Zielgebäude: hölzernes Getreidelager direkt am Gleis (Fenster zur Kamera, -y)
hx, hy = 18, -9
D.house((hx, hy, 0), 14, 8, 7, rot=0, wall=(0.48, 0.36, 0.24), roof=(0.22, 0.18, 0.15), lit=0.0, seed=99)
win = D.box((1.6, 0.08, 1.4), (hx-2.0, hy-4.03, 3.2), D.mat((1.0, 0.66, 0.32), 0.4, emit=9.0))
D.box((1.75, 0.1, 0.07), (hx-2.0, hy-4.05, 3.2), D.mat((0.15, 0.1, 0.07), 0.6)); D.box((0.07, 0.1, 1.5), (hx-2.0, hy-4.05, 3.2), D.mat((0.15, 0.1, 0.07), 0.6))
D.box((3.0, 0.1, 3.2), (hx+3.0, hy-4.04, 1.6), D.mat((0.25, 0.17, 0.1), 0.8))        # Scheunentor
D.point((hx-2.0, hy-3.0, 3.2), energy=220, color=(1, 0.68, 0.38), radius=0.5)
D.box((16, 3, 1.0), (hx, hy+5.2, 0.5), D.mat((0.35, 0.25, 0.16), 0.9))              # Ladeplattform zum Gleis
for i in range(10):                                                                   # Getreidesäcke
    D.cyl(0.35, 0.9, (hx-6+i*1.1, hy+5.2, 1.45), D.mat((0.62, 0.52, 0.36), 0.95), rot=(math.pi/2, 0, 0), seg=10)
# Pferdewagen (Kasten + Räder) fährt zum Lager, Figur geht nebenher
cart = D.empty((-30, -120, 0), name="cart")
for o in [D.box((2.2, 3.6, 0.9), (0, 0, 1.2), D.mat((0.3, 0.2, 0.12), 0.85)),
          D.box((1.0, 2.2, 1.6), (0, -3.4, 1.2), D.mat((0.18, 0.12, 0.08), 0.8))]:
    D.parent(o, cart)
for wy in (-1.2, 1.2):
    for wx in (-1.15, 1.15): D.parent(D.cyl(0.6, 0.12, (wx, wy, 0.6), D.mat((0.2, 0.14, 0.09), 0.8), rot=(0, math.pi/2, 0), seg=16), cart)
D.drive(cart, 1, F1, (-30, -60, 0.1), (-30, -22, 0.1), snd=False)
J = D.figure((-27.5, -58, 0.2), rot=math.radians(90), shirt=(0.3, 0.24, 0.18), coat=True, hat=True, seed=5)
D.walk(J, 1, F1, (-27.5, -58, 0.2), (-27.5, -21, 0.2))
# Telegrafenmasten am Gleis
for x in range(-200, 201, 40): D.cyl(0.15, 7, (x, 3.2, 3.5), D.mat((0.2, 0.14, 0.09), 0.9), seg=8)
for i in range(30): D.tree((rnd.uniform(-600, 600), rnd.uniform(60, 600), 0), rnd.uniform(6, 11), seed=i, color=(0.12, 0.16, 0.06))
s = D.sun(rot=(math.radians(74), 0, math.radians(-40)), energy=3.4, color=(1.0, 0.64, 0.38), angle=3)
D.camera(lens=35)
wx, wy, wz = hx-2.0, hy-4.03, 3.2
D.camera_path([
    (1,             (hx+5, hy-40, 700), (hx, hy, 0), 35),
    (int(F1*0.45),  (hx+25, hy-120, 140), (hx, hy, 2), 35),
    (int(F1*0.8),   (wx+5, wy-30, 12), (wx, wy, 3.4), 40),
    (F1,            (wx, wy-2.0, 3.2), (wx, wy+5, 3.2), 40),
])
D.render(OUT, 1, F1, still=STILL)
