"""Video 006 (Cargill): Innenraum eines hölzernen Getreidelagers an der Bahn, 1865 (Rekonstruktion, generisch).
Bretterwände, Säcke gestapelt, Waage, Pult mit Kassenbuch und Öllampe, ein Mann im Mantel (von hinten/klein)
schreibt Zahlen ins Buch, Abendlicht fällt durch das Fenster (Lichtstrahl + Staub). usage: python3 grain_warehouse1865.py <outdir> [still]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D
import assets as A

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "72"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")))
D.world_camera_only(cam_color=(0.12, 0.08, 0.05), cam_strength=1.0, light_color=(0.03, 0.025, 0.02), light_strength=1.0)
W_, Dd, H_ = 8.0, 6.0, 3.6
win = dict(wall="left", u=0.6, z=1.2, w=1.4, h=1.3)
wood = A.texture("wood_floor_deck", 1.2, tint=(0.55, 0.42, 0.3))
D.room(W_, Dd, H_, window=win, wall_mat=wood, floor_mat=A.texture("wood_floor_deck", 1.5, tint=(0.4, 0.3, 0.22)))
# warmes Abendlicht durchs Fenster
D.area((-W_/2-1.5, 0.6, 2.2), (0, 0.2, 0.3), energy=900, color=(1, 0.66, 0.36), size=1.4)
D.beam([(-W_/2, -0.1, 1.2), (-W_/2, 1.3, 1.2), (-W_/2, 1.3, 2.5), (-W_/2, -0.1, 2.5)], (1, -0.15, -0.45), length=4.0, strength=0.45, color=(1, 0.75, 0.45))
D.dust((-3.8, -1.2, 0.2), (0.5, 1.6, 2.6), n=200, in_beam=0)
# Getreidesäcke an der Rückwand gestapelt
sack = D.nmat((0.42, 0.34, 0.22), 0.2, 9.0, 0.97, bump=0.4)
for row in range(3):
    for i in range(9 - row*2):
        D.sphere(0.32, (-1.6 + i*0.62 + row*0.31, Dd/2-0.55, 0.28 + row*0.5), sack, scale=(1.0, 0.75, 0.6))
A.model("wooden_barrels_01", (3.0, 2.0, 0), rot_z=20, fit_height=1.0)
A.model("wooden_crate_01", (3.2, 0.6, 0), rot_z=10)
# Pult mit Kassenbuch und Öllampe
A.model("WoodenTable_01", (-1.0, -0.6, 0), rot_z=0, fit_height=0.95)
book = D.box((0.5, 0.36, 0.04), (-1.0, -0.6, 0.97), D.mat((0.85, 0.8, 0.68), 0.8))
D.box((0.52, 0.38, 0.02), (-1.0, -0.6, 0.95), D.mat((0.3, 0.12, 0.08), 0.7))
lamp = D.point((-0.55, -0.45, 1.25), energy=35, color=(1, 0.62, 0.3), radius=0.04)
D.flicker(lamp, 1, F1, 35, amp=0.25, seed=3)
A.model("Lantern_01", (-0.55, -0.45, 0.95), fit_height=0.32)
# Schreiber am Pult (von hinten/seitlich, mit Hut)
J = D.figure((-1.0, -1.15, 0), rot=math.pi/2, shirt=(0.2, 0.16, 0.13), coat=True, hat=True, seed=7)
D.pose(J, 1, torso=(0, 18, 0), head=(0, 12, 0), arm_r=(0, -50, -10), fore_r=(0, -50, 0), arm_l=(0, -40, 10), fore_l=(0, -60, 0))
for f in range(1, F1, 12):
    D.pose(J, f, fore_r=(0, -50, 4)); D.pose(J, f+6, fore_r=(0, -46, -4))
D.sound("marker_write", 6, (-1.0, -0.6, 1.0), gain=0.3, ref=3)
# zweiter Mann trägt einen Sack herein
K = D.figure((2.5, -2.4, 0), rot=math.pi, shirt=(0.35, 0.3, 0.22), seed=9)
D.pose(K, 1, arm_l=(0, -70, 0), arm_r=(0, -70, 0), fore_l=(0, -60, 0), fore_r=(0, -60, 0))
D.walk(K, 1, F1, (2.6, -2.4, 0), (0.6, -0.4, 0), snd="footsteps_street")
s2 = D.sphere(0.3, (0, 0, 0), sack, scale=(1, 0.75, 0.6)); D.parent(s2, K["torso"]); s2.location = (0.3, 0, 0.55)
D.camera(lens=35)
D.camera_path([(1, (4.8, -5.2, 2.6), (-0.8, 0.4, 1.0)), (F1, (4.0, -4.3, 2.3), (-0.9, 0.3, 1.0))])
D.render(OUT, 1, F1, still=STILL)
