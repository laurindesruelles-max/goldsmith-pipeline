"""Video 009 (Families): Tacoma 1911 – Küche eines Wohnhauses (Rekonstruktion, generisch). Holzofen mit Kupfertopf,
Dampf, Bleche mit Buttercreme-Konfekt auf dem Tisch, ein Mann (von hinten) rührt im Topf und stellt ein Blech ab.
Fensterlicht mit Staub im Strahl. Realistisch, kein Tilt-Shift. usage: python3 candy_kitchen1911.py <outdir> [still_frame]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D
import assets as A

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "150"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")))
D.world_camera_only(cam_color=(0.09, 0.07, 0.05), cam_strength=1.0, light_color=(0.03, 0.03, 0.03), light_strength=1.0)
rnd = random.Random(1911)
W_, Dd, H_ = 6.0, 5.0, 3.0
win = dict(wall="left", u=0.2, z=1.0, w=1.4, h=1.3)
D.room(W_, Dd, H_, window=win, wall=(0.62, 0.55, 0.42), floor=(0.3, 0.2, 0.12),
       floor_mat=A.texture("wood_floor_deck", 1.2, tint=(0.7, 0.6, 0.5)))
D.box((0.1, 8, 6), (-W_/2-3, 0.2, 2.5), D.mat((0.85, 0.88, 0.9), 0.9, emit=2.2))       # Himmel draußen
D.area((-W_/2-0.6, 0.2, 1.7), (0, 0.2, 0.8), energy=260, color=(1.0, 0.92, 0.8), size=1.4)
# Holzofen (schwarz, Gusseisen) an der Rückwand + Ofenrohr
iron = D.mat((0.05, 0.05, 0.05), 0.5, 0.7)
D.box((1.3, 0.75, 0.85), (1.2, 2.05, 0.43), iron, bevel=0.03)
D.box((1.32, 0.77, 0.04), (1.2, 2.05, 0.87), D.mat((0.12, 0.12, 0.12), 0.35, 0.8))
D.cyl(0.09, 2.2, (1.6, 2.3, 1.95), iron, seg=16)
fire = D.box((0.4, 0.02, 0.18), (1.0, 1.67, 0.3), D.mat((1.0, 0.45, 0.1), 0.4, emit=12))
fl = D.point((1.0, 1.5, 0.35), energy=40, color=(1, 0.5, 0.15), radius=0.2); D.flicker(fl, 1, F1, 40, 0.4, seed=3)
copper = D.mat((0.72, 0.36, 0.18), 0.3, 1.0)
D.cyl(0.24, 0.26, (1.05, 2.0, 1.02), copper, seg=28)
D.cyl(0.22, 0.02, (1.05, 2.0, 1.14), D.mat((0.95, 0.88, 0.75), 0.3), seg=28)              # Masse im Topf
D.dust((0.85, 1.85, 1.2), (1.3, 2.2, 2.2), n=60, drift=(0, 0, 0.01))                       # Dampf
# Tisch mit Blechen voller Konfekt
D.box((1.8, 0.9, 0.05), (-0.6, 0.2, 0.8), D.mat((0.45, 0.3, 0.17), 0.5))
for x in (-1.4, 0.2):
    for y in (-0.2, 0.6): D.box((0.06, 0.06, 0.78), (x, y, 0.39), D.mat((0.4, 0.27, 0.15), 0.5))
tray = D.mat((0.6, 0.6, 0.62), 0.35, 0.9)
for k, (tx, ty) in enumerate(((-1.05, 0.2), (-0.35, 0.2))):
    D.box((0.6, 0.42, 0.015), (tx, ty, 0.835), tray)
    for i in range(5):
        for j in range(4):
            D.sphere(0.03, (tx-0.22+i*0.11, ty-0.15+j*0.1, 0.86), D.mat(rnd.choice([(0.95, 0.9, 0.78), (0.45, 0.25, 0.12), (0.9, 0.75, 0.75)]), 0.4), seg=10, ring=6, scale=(1, 1, 0.7))
# Regal mit Gläsern
D.box((1.2, 0.3, 0.03), (-1.8, 2.35, 1.6), D.mat((0.4, 0.27, 0.15), 0.5))
for i in range(6): D.cyl(0.06, 0.2, (-2.3+i*0.2, 2.35, 1.72), D.mat((0.8, 0.85, 0.8), 0.1, alpha=0.6), seg=12)
# Mann (von hinten) rührt im Topf
M = D.figure((1.05, 1.35, 0), rot=math.radians(90), shirt=(0.85, 0.83, 0.78), pants=(0.25, 0.22, 0.2), apron=(0.9, 0.88, 0.82), seed=11)
for f in range(1, int(F1*0.6), 16):
    D.pose(M, f, arm_r=(0, -55, 15), fore_r=(0, -40, 0)); D.pose(M, f+8, arm_r=(0, -55, -15), fore_r=(0, -40, 0))
spoon = D.cyl(0.012, 0.5, (1.05, 1.95, 1.3), D.mat((0.5, 0.35, 0.2), 0.5), rot=(0.3, 0, 0), seg=8)
for f in range(1, int(F1*0.6), 16):
    D.key(spoon, f, rot=(0.3, 0.15, 0)); D.key(spoon, f+8, rot=(0.3, -0.15, 0))
D.walk(M, int(F1*0.62), F1, (1.05, 1.35, 0), (0.0, 0.85, 0), snd="footsteps_wood" if False else None)
D.sound("amb_fire", 1, (1.0, 1.6, 0.4), f1=F1, loop=True, gain=0.3, ref=5)
D.beam([(-W_/2, -0.5, 1.0), (-W_/2, 0.9, 1.0), (-W_/2, 0.9, 2.3), (-W_/2, -0.5, 2.3)], (1, 0.1, -0.45), length=4.0, strength=0.35, color=(1, 0.92, 0.78))
D.dust((-2.9, -0.5, 0.6), (-0.5, 1.0, 2.3), n=160, in_beam=0, drift=(0.001, 0, -0.002))
D.camera(lens=32)
D.camera_path([(1, (2.4, -2.9, 1.7), (0.2, 1.2, 1.0)), (F1, (1.8, -2.5, 1.55), (0.4, 1.3, 1.0))])
D.render(OUT, 1, F1, still=STILL)
