"""Video 006 (Cargill): Kontor 1909 (Rekonstruktion, generisch) – Gläubiger warten mit Hüten, Schreibtisch voller
Wechsel/Kassenbücher, ein Mann (von hinten) tritt durch die Tür und legt eine Mappe auf den Tisch. Lampenlicht,
Regenfenster nicht nötig. Realistisch, kein Tilt-Shift. usage: python3 office1909.py <outdir> [still_frame]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D
import assets as A

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "120"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")))
D.world_camera_only(cam_color=(0.1, 0.075, 0.05), cam_strength=1.0, light_color=(0.025, 0.02, 0.018), light_strength=1.0)
rnd = random.Random(4)
W_, Dd, H_ = 7.0, 5.5, 3.5
win = dict(wall="back", u=-1.8, z=1.0, w=1.5, h=1.7)
D.room(W_, Dd, H_, window=win, wall_mat=A.texture("plastered_wall", 0.5, tint=(0.55, 0.47, 0.36)),
       floor_mat=A.texture("wood_floor_deck", 1.5, tint=(0.38, 0.27, 0.18)))
D.area((-1.8, Dd/2+1.5, 2.0), (0, 0, 0.8), energy=250, color=(0.6, 0.7, 0.9), size=1.5)     # kühles Tageslicht von hinten
# Schreibtisch mit Stapeln aus Papieren und Kassenbüchern
A.model("WoodenTable_01", (0.6, 0.6, 0), rot_z=0, fit_height=0.8)
paper = D.mat((0.86, 0.82, 0.7), 0.8); led = D.mat((0.25, 0.1, 0.06), 0.7)
for i in range(7):
    D.box((0.3, 0.22, 0.004+rnd.random()*0.004), (0.2+rnd.uniform(-0.3, 0.5), 0.5+rnd.uniform(-0.2, 0.25), 0.82+i*0.006), paper, rot=(0, 0, rnd.uniform(-0.4, 0.4)))
for i in range(4): D.box((0.34, 0.25, 0.05), (1.15, 0.75, 0.83+i*0.055), led, rot=(0, 0, rnd.uniform(-0.1, 0.1)))
lamp = D.desk_lamp((1.25, 0.35, 0.8), (0.4, 0.55, 0.8), energy=90)
D.point((0.0, -0.5, 3.1), energy=260, color=(1, 0.72, 0.45), radius=0.3)
D.area((2.5, -3.5, 2.8), (0, 0.5, 1.0), energy=180, color=(1, 0.8, 0.6), size=2.0)
A.model("vintage_grandfather_clock_01", (-3.0, 2.2, 0), rot_z=0, fit_height=2.1)
A.model("vintage_cabinet_01", (2.9, 2.3, 0), rot_z=180, fit_height=1.6)
# Gläubiger (Mäntel, Hüte) stehen links und warten
for i, (x, y) in enumerate([(-2.2, -0.2), (-1.6, -1.0), (-2.6, -1.4)]):
    G = D.figure((x, y, 0), rot=math.radians(-20+i*12), shirt=[(0.12, 0.12, 0.13), (0.22, 0.18, 0.15), (0.16, 0.15, 0.17)][i], coat=True, hat=True, seed=30+i)
    D.pose(G, 1, head=(0, 6, 0)); D.pose(G, 40+i*10, head=(0, 6, 20)); D.pose(G, 90, head=(0, 4, 0))
# Der Mann, der übernimmt: tritt von rechts vorn ein, geht zum Tisch, legt die Mappe ab
M = D.figure((3.2, -2.6, 0), rot=math.radians(140), shirt=(0.1, 0.1, 0.12), coat=True, hat=True, seed=12)
D.walk(M, 1, int(F1*0.6), (3.2, -2.6, 0), (1.0, -0.2, 0), snd="footsteps_street")
D.pose(M, int(F1*0.6)+4, arm_r=(0, -10, 0), fore_r=(0, 0, 0)); D.pose(M, int(F1*0.8), arm_r=(0, -70, 0), fore_r=(0, -30, 0))
folder = D.box((0.32, 0.24, 0.03), (0, 0, 0), D.mat((0.55, 0.42, 0.25), 0.8))
D.parent(folder, M["fore_r"]); folder.location = (0.05, 0, -0.34)
D.sound("paper", int(F1*0.8), (0.8, 0.4, 0.9), gain=0.5, ref=4)
D.camera(lens=32)
D.camera_path([(1, (4.6, -4.8, 2.4), (-0.4, 0.4, 1.1)), (F1, (3.8, -4.0, 2.1), (-0.2, 0.4, 1.1))])
D.render(OUT, 1, F1, still=STILL)
