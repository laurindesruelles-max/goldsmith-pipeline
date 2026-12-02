"""Video 007 (Store Brands): Besprechungsraum 1995 (Rekonstruktion, generisch) – Konferenztisch mit Produkt-Attrappen
(Kartons/Dosen/Flaschen mit leeren Etiketten), Fenster mit Nadelbäumen im Regenlicht, ein Mann (von hinten) stellt
eine neue Attrappe auf den Tisch und schiebt sie in die Reihe. Realistisch, kein Tilt-Shift.
usage: python3 brand_room1995.py <outdir> [still_frame]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D
import assets as A

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "72"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")))
D.world_camera_only(cam_color=(0.08, 0.08, 0.09), cam_strength=1.0, light_color=(0.03, 0.035, 0.04), light_strength=1.0)
rnd = random.Random(7)
W_, Dd, H_ = 7.0, 5.5, 3.0
win = dict(wall="back", u=0.6, z=0.9, w=3.0, h=1.6)
D.room(W_, Dd, H_, window=win, wall_mat=A.texture("plastered_wall", 0.5, tint=(0.6, 0.58, 0.54)),
       floor=(0.2, 0.2, 0.22))
# Blick nach draußen: grauer Himmel + dunkle Nadelbäume als Silhouetten
D.box((12, 0.1, 6), (0.6, Dd/2+6, 2.5), D.mat((0.55, 0.6, 0.66), 0.9, emit=1.6))
for i in range(9): D.tree((-3+i*0.9+rnd.uniform(-0.2, 0.2), Dd/2+4, -1.5), rnd.uniform(4, 6), seed=i, color=(0.03, 0.05, 0.03))
D.area((0.6, Dd/2+1.2, 1.8), (0, 0, 0.8), energy=220, color=(0.7, 0.78, 0.9), size=2.5)   # kühles Tageslicht
# langer Konferenztisch
top = D.mat((0.22, 0.14, 0.09), 0.35)
D.box((3.6, 1.3, 0.06), (0, 0.3, 0.76), top, bevel=0.01)
for x in (-1.6, 1.6):
    for y in (-0.25, 0.85): D.box((0.07, 0.07, 0.74), (x, y, 0.37), D.mat((0.1, 0.1, 0.1), 0.5, 0.6))
# Produkt-Attrappen mit leeren Etiketten
cols = [(0.75, 0.15, 0.12), (0.12, 0.3, 0.6), (0.85, 0.78, 0.6), (0.2, 0.45, 0.25), (0.9, 0.9, 0.88), (0.55, 0.12, 0.1)]
lab = D.mat((0.93, 0.92, 0.88), 0.6)
xs = [-1.4, -1.0, -0.6, -0.2, 0.2, 0.6, 1.0]
for i, x in enumerate(xs):
    c = D.mat(cols[i % len(cols)], 0.45)
    if i % 3 == 0:
        D.box((0.22, 0.08, 0.32), (x, 0.55, 0.95), c, bevel=0.005); D.box((0.16, 0.002, 0.12), (x, 0.509, 0.95), lab)
    elif i % 3 == 1:
        D.cyl(0.06, 0.16, (x, 0.55, 0.87), c, seg=20); D.cyl(0.0605, 0.08, (x, 0.55, 0.87), lab, seg=20)
    else:
        D.cyl(0.05, 0.26, (x, 0.55, 0.92), c, seg=16); D.cyl(0.02, 0.05, (x, 0.55, 1.07), D.mat((0.1, 0.1, 0.1), 0.4), seg=12)
# Notizblock + Stift
D.box((0.3, 0.22, 0.01), (-0.6, 0.05, 0.795), D.mat((0.95, 0.93, 0.8), 0.8), rot=(0, 0, 0.2))
D.cyl(0.006, 0.16, (-0.45, 0.02, 0.8), D.mat((0.05, 0.05, 0.06), 0.3), rot=(0, math.pi/2, 0.4), seg=8)
chm = D.mat((0.08, 0.08, 0.09), 0.5)
for x in (-1.2, 0.0, 1.2):   # schlichte Bürostühle der 90er
    D.box((0.5, 0.48, 0.08), (x, -0.55, 0.47), chm, bevel=0.02); D.box((0.48, 0.07, 0.55), (x, -0.8, 0.8), chm, bevel=0.02)
    D.cyl(0.03, 0.42, (x, -0.55, 0.22), D.mat((0.5, 0.5, 0.52), 0.3, 1.0), seg=8); D.cyl(0.25, 0.03, (x, -0.55, 0.02), chm, seg=5)
lamp = D.point((0.0, 0.3, 2.6), energy=180, color=(1, 0.8, 0.6), radius=0.3)
# Mann (von hinten) stellt die neue Attrappe (letzte Position) ab
M = D.figure((2.4, -1.2, 0), rot=math.radians(150), shirt=(0.75, 0.75, 0.78), pants=(0.15, 0.15, 0.18), seed=3)
D.walk(M, 1, int(F1*0.55), (2.4, -1.2, 0), (1.55, -0.15, 0), snd="footsteps_street")
D.pose(M, int(F1*0.55), arm_r=(0, -20, 0)); D.pose(M, int(F1*0.8), arm_r=(0, -65, 0), fore_r=(0, -25, 0))
newbox = D.box((0.22, 0.08, 0.32), (1.4, 0.55, 0.95), D.mat((0.85, 0.65, 0.2), 0.45), bevel=0.005)
lb = D.box((0.16, 0.002, 0.12), (0, -0.041, 0), lab); D.parent(lb, newbox); lb.location = (0, -0.041, 0)
D.key(newbox, 1, loc=(1.4, 0.55, 1.6)); D.key(newbox, int(F1*0.6), loc=(1.4, 0.4, 1.25)); D.key(newbox, int(F1*0.85), loc=(1.4, 0.55, 0.95))
D.sound("paper", int(F1*0.85), (1.4, 0.55, 0.95), gain=0.4, ref=4)
D.camera(lens=30)
D.camera_path([(1, (3.0, -3.6, 1.8), (0.0, 0.5, 0.9)), (F1, (2.4, -3.0, 1.6), (0.2, 0.5, 0.9))])
D.render(OUT, 1, F1, still=STILL)
