"""Video 009 (Families): Discount-Laden 1962 innen (Rekonstruktion, generisch) – lange Holzregale mit Waren in
schlichten Kartons/Dosen ohne Marken, Kasse auf der Theke, Neonröhren an der Decke, ein Ladenbesitzer (von hinten)
stellt Ware ins Regal, eine Kundin geht mit Korb vorbei. Realistisch, kein Tilt-Shift.
usage: python3 store1962.py <outdir> [still_frame]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D
import assets as A

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "96"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")))
D.world_camera_only(cam_color=(0.1, 0.09, 0.08), cam_strength=1.0, light_color=(0.05, 0.05, 0.05), light_strength=1.0)
rnd = random.Random(1962)
W_, Dd, H_ = 10.0, 9.0, 3.4
D.room(W_, Dd, H_, wall=(0.72, 0.7, 0.62), floor=(0.5, 0.45, 0.38),
       floor_mat=D.nmat((0.62, 0.6, 0.55), 0.15, 2.0, 0.5, stripes=False))
wood = D.mat((0.35, 0.22, 0.12), 0.5)
cols = [(0.75, 0.2, 0.15), (0.15, 0.35, 0.6), (0.9, 0.82, 0.55), (0.25, 0.5, 0.3), (0.85, 0.85, 0.82), (0.6, 0.15, 0.12), (0.9, 0.6, 0.2)]
lab = D.mat((0.93, 0.92, 0.88), 0.6)
for row, y in enumerate((-1.0, 1.4, 3.4)):                 # Regalreihen
    D.box((6.5, 0.6, 0.05), (0.2, y, 0.3), wood)
    for lv in range(4):
        z = 0.35 + lv*0.42
        D.box((6.5, 0.6, 0.03), (0.2, y, z), wood)
        for i in range(24):
            x = -2.9 + i*0.27; c = D.mat(rnd.choice(cols), 0.45)
            if (i+lv+row) % 2: D.box((0.2, 0.18, 0.26), (x, y, z+0.15), c, bevel=0.004)
            else: D.cyl(0.07, 0.2, (x, y, z+0.12), c, seg=14); D.cyl(0.071, 0.09, (x, y, z+0.12), lab, seg=14)
    for x in (-3.0, 3.4): D.box((0.05, 0.6, 1.9), (x, y, 0.95), wood)
# Theke mit Kasse vorne rechts
D.box((2.2, 0.7, 1.0), (3.6, -3.2, 0.5), D.mat((0.5, 0.33, 0.18), 0.4), bevel=0.02)
D.box((0.45, 0.4, 0.3), (3.4, -3.2, 1.15), D.mat((0.55, 0.55, 0.56), 0.3, 0.9), bevel=0.02)
D.box((0.4, 0.15, 0.12), (3.4, -3.42, 1.05), D.mat((0.1, 0.1, 0.1), 0.4))
# Neonröhren
for y in (-2.5, 0.2, 2.4):
    for x in (-2.5, 0.5, 3.5):
        D.box((1.6, 0.08, 0.05), (x, y, H_-0.1), D.mat((0.95, 1.0, 0.95), 0.3, emit=8.0))
        D.area((x, y, H_-0.2), (x, y, 0), energy=60, color=(0.95, 1.0, 0.92), size=1.6)
D.point((0, -4.0, 2.5), energy=120, color=(1, 0.85, 0.65), radius=0.8)
# Ladenbesitzer (von hinten) stellt Ware ins Regal
M = D.figure((-0.6, -1.75, 0), rot=math.radians(90), shirt=(0.9, 0.9, 0.86), pants=(0.2, 0.2, 0.24), apron=(0.85, 0.82, 0.7), seed=4)
D.pose(M, 1, arm_r=(0, -10, 0)); D.pose(M, int(F1*0.4), arm_r=(0, -80, 0), fore_r=(0, -30, 0)); D.pose(M, int(F1*0.75), arm_r=(0, -20, 0), fore_r=(0, 0, 0))
box_ = D.box((0.2, 0.18, 0.26), (-0.5, -1.45, 0.95), D.mat((0.9, 0.6, 0.2), 0.45), bevel=0.004)
D.key(box_, 1, loc=(-0.5, -1.55, 0.95)); D.key(box_, int(F1*0.4), loc=(-0.5, -1.1, 1.3)); D.key(box_, int(F1*0.55), loc=(-0.5, -1.0, 1.42))
D.sound("paper", int(F1*0.55), (-0.5, -1.0, 1.4), gain=0.3, ref=4)
# Kundin mit Korb geht durch den Gang
K = D.figure((-4.2, 0.3, 0), rot=0, shirt=(0.55, 0.15, 0.2), pants=(0.3, 0.25, 0.3), seed=9)
D.walk(K, 1, F1, (-4.2, 0.3, 0), (2.0, 0.3, 0), snd="footsteps_heels")
D.sound("service_bell", int(F1*0.2), (3.4, -3.2, 1.1), gain=0.25, ref=6)
D.camera(lens=32)
D.camera_path([(1, (4.6, -5.6, 1.7), (-0.5, 0.6, 1.0)), (F1, (3.8, -5.0, 1.6), (-0.8, 0.8, 1.0))])
D.render(OUT, 1, F1, still=STILL)
