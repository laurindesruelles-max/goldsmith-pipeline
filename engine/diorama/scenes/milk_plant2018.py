"""Video 007 (Store Brands): Milch-Abfüllanlage 2018 (Rekonstruktion, generisch, Fort Wayne) – weiße Gallonen-
Kanister mit leerem Etikett laufen in zwei Reihen über ein Edelstahlband, große Edelstahl-Tanks dahinter,
Arbeiter in weißer Kleidung von hinten. Kaltes, sauberes Licht. Realistisch, kein Tilt-Shift.
usage: python3 milk_plant2018.py <outdir> [still_frame]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D
import assets as A

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "144"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")))
D.world_camera_only(cam_color=(0.07, 0.08, 0.09), cam_strength=1.0, light_color=(0.03, 0.035, 0.04), light_strength=1.0)
rnd = random.Random(23)
D.box((40, 30, 0.1), (0, 0, -0.05), D.nmat((0.62, 0.64, 0.66), 0.05, 2.0, 0.35))      # glatter, heller Hallenboden
D.box((40, 0.2, 9), (0, 10, 4.5), D.nmat((0.7, 0.72, 0.74), 0.05, 2.0, 0.9))
steel = D.mat((0.7, 0.72, 0.74), 0.22, 1.0)
# große Tanks hinten
for i in range(5):
    D.cyl(1.4, 6.5, (-8+i*3.6, 7, 3.25), steel, seg=32)
    D.cyl(1.41, 0.08, (-8+i*3.6, 7, 6.5), D.mat((0.5, 0.52, 0.55), 0.3, 1.0), seg=32)
    D.cyl(0.08, 3.0, (-8+i*3.6+1.2, 5.6, 1.5), steel, seg=10)                         # Rohrleitung
D.box((20, 0.16, 0.16), (-1, 5.5, 3.0), steel)
# zwei Förderbänder (x-Richtung)
belt = D.mat((0.1, 0.1, 0.11), 0.55)
for y in (-0.5, 0.5):
    D.box((18, 0.45, 0.05), (0, y, 0.95), belt); D.box((18, 0.04, 0.12), (0, y-0.25, 0.97), steel); D.box((18, 0.04, 0.12), (0, y+0.25, 0.97), steel)
for x in range(-8, 9, 2):
    D.box((0.08, 1.4, 0.9), (x, 0, 0.45), steel)
# Abfüllkopf in der Mitte
D.box((1.6, 1.6, 1.4), (-2, 0, 2.3), steel, bevel=0.04)
for k in range(4): D.cyl(0.04, 0.5, (-2.5+k*0.33, 0, 1.4), steel, seg=8)
# Kanister: weißer Körper + Deckel + leeres Etikett, laufen linear durchs Bild
white = D.mat((0.95, 0.95, 0.93), 0.35); cap = D.mat((0.2, 0.35, 0.7), 0.4); lab = D.mat((0.85, 0.85, 0.82), 0.6)
N = 30
for j in range(N):
    y = -0.5 if j % 2 == 0 else 0.5
    root = D.empty((-9, y, 0.98), name=f"jug{j}")
    for o in [D.box((0.26, 0.26, 0.36), (0, 0, 0.18), white, bevel=0.04), D.cyl(0.05, 0.06, (0.06, 0, 0.39), cap, seg=12),
              D.box((0.04, 0.12, 0.08), (-0.08, 0, 0.35), white), D.box((0.002, 0.2, 0.14), (0, -0.131, 0.16), lab, rot=(0, 0, math.pi/2))]:
        lp = o.location.copy(); D.parent(o, root); o.location = lp
    t0 = 1 + j*int(F1/N*1.6) - int(F1*0.8)
    D.key(root, t0, loc=(-9, y, 0.98)); D.key(root, t0 + int(F1*1.0), loc=(9, y, 0.98)); D.linear(root)
# Arbeiter (weiß, Haarnetz, von hinten)
for i, (x, y, r) in enumerate([(-4.2, -1.4, 20), (2.5, 1.5, 200)]):
    P = D.figure((x, y, 0), rot=math.radians(r), shirt=(0.93, 0.93, 0.95), pants=(0.86, 0.86, 0.9), hair=(0.95, 0.95, 0.97), seed=70+i)
    D.pose(P, 1, arm_r=(0, -25, 0)); D.pose(P, int(F1*0.5), arm_r=(0, -45, 0), fore_r=(0, -30, 0)); D.pose(P, F1, arm_r=(0, -25, 0))
for x in (-6, -1, 4):
    D.box((2.0, 0.3, 0.06), (x, 0, 5.0), D.mat((0.95, 0.97, 1.0), 0.3, emit=9.0))
    D.area((x, 0, 4.9), (x, 0, 0), energy=380, color=(0.9, 0.95, 1.0), size=2.0)
D.camera(lens=30)
D.camera_path([(1, (5.5, -5.5, 2.2), (-1.0, 0.5, 1.1)), (F1, (3.8, -4.6, 1.8), (-2.5, 0.5, 1.2))])
D.render(OUT, 1, F1, still=STILL)
