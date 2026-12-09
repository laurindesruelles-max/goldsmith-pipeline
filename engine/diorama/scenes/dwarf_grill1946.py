"""Video 009 (Families): Hapeville, Georgia 1946 – winziges Diner an der Landstraße nachts (Rekonstruktion, generisch).
Kleines Gebäude mit Leuchtschild „DWARF GRILL“ (Name, kein Logo), Theke mit wenigen Hockern durchs Fenster, ein Koch
(von hinten) am Grill, ein Oldtimer hält, ein Flugzeug mit Positionslichtern zieht über den Nachthimmel.
usage: python3 dwarf_grill1946.py <outdir> [still_frame]"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D
import assets as A

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "144"))
D.reset(samples=int(os.environ.get("SAMPLES", "10")), world=(0.02, 0.025, 0.06), world_strength=1.4)
asphalt = A.texture("asphalt_02", 0.4, tint=(0.33, 0.33, 0.35), rough_mul=0.7)
D.box((80, 14, 0.1), (0, -4, -0.05), asphalt)
D.box((80, 30, 0.08), (0, 18, -0.06), D.nmat((0.1, 0.12, 0.06), 0.2, 2.0, 0.95))          # Gras dahinter
D.box((80, 6, 0.06), (0, 5.5, -0.02), D.mat((0.35, 0.33, 0.3), 0.9))                      # Kiesplatz
for x in range(-36, 40, 6): D.box((2.5, 0.15, 0.01), (x, -4, 0.01), D.mat((0.75, 0.72, 0.6), 0.6))
# Winziges Diner: 6 x 4 m, weiß verputzt
wallm = D.nmat((0.85, 0.82, 0.74), 0.08, 3.0, 0.9)
D.box((6, 4, 3), (0, 10, 1.5), wallm)
D.box((6.4, 4.4, 0.25), (0, 10, 3.1), D.mat((0.5, 0.12, 0.1), 0.6))                       # Dachkante rot
glow = D.mat((1.0, 0.85, 0.6), 0.3, emit=3.0)
D.box((3.4, 0.1, 1.2), (-0.8, 7.96, 1.6), glow)                                             # Fenster hell
D.box((0.9, 0.1, 2.1), (2.1, 7.96, 1.05), D.mat((0.25, 0.15, 0.1), 0.5))                   # Tür
lbl = D.label_texture(["DWARF GRILL"], size=(1024, 200), bg=(12, 8, 8), fg=(255, 90, 70), fontsize=120)
D.textured_plane(lbl, 4.6, 0.9, (0, 7.85, 3.75), (0, 0, 0), emit=4.0)
D.box((4.8, 0.08, 1.0), (0, 7.9, 3.75), D.mat((0.08, 0.06, 0.05), 0.5))
# durchs Fenster: Theke, 4 Hocker, Koch am Grill (Silhouette)
D.box((3.2, 0.4, 0.9), (-0.8, 8.9, 0.45), D.mat((0.6, 0.55, 0.45), 0.4))
for i in range(4): D.cyl(0.18, 0.06, (-2.0+i*0.8, 8.5, 0.7), D.mat((0.7, 0.1, 0.08), 0.4), seg=14); D.cyl(0.03, 0.65, (-2.0+i*0.8, 8.5, 0.35), D.mat((0.6, 0.6, 0.6), 0.3, 1.0), seg=8)
C = D.figure((-0.6, 10.2, 0), rot=math.radians(-90), shirt=(0.92, 0.92, 0.88), pants=(0.2, 0.2, 0.22), apron=(0.95, 0.95, 0.92), hat=(0.95, 0.95, 0.95), seed=21)
for f in range(1, F1, 20): D.pose(C, f, arm_r=(0, -50, 10), fore_r=(0, -40, 0)); D.pose(C, f+10, arm_r=(0, -45, -10), fore_r=(0, -30, 0))
D.point((-0.8, 9.6, 2.2), energy=120, color=(1, 0.82, 0.55), radius=0.6)
D.point((-0.8, 7.0, 1.6), energy=90, color=(1, 0.8, 0.55), radius=1.2)
D.box((0.3, 0.25, 3.6), (-3.6, 7.6, 1.8), D.mat((0.2, 0.18, 0.16), 0.6))                  # Mast
sl = D.point((-3.6, 7.0, 3.7), energy=70, color=(1, 0.75, 0.45), radius=0.4); D.flicker(sl, 1, F1, 70, 0.3, seed=2)
for x in (-12, -8, 9, 14): D.tree((x, 12, 0), 6.5, seed=x+30, color=(0.04, 0.06, 0.03))
# Oldtimer fährt vor und hält
c = D.car((-34, -1.8, 0.0), rot=0, color=(0.12, 0.15, 0.12), lights=True)
D.drive(c, 1, int(F1*0.7), (-34, -1.8, 0.0), (-4.5, 4.4, 0.0))
# Flugzeug mit Positionslichtern zieht hoch oben vorbei (Flughafen in der Nähe)
pl = D.empty((-60, 40, 28), "plane")
for col, dx in (((1, 0.2, 0.2), -0.8), ((0.2, 1, 0.3), 0.8), ((1, 1, 1), 0)):
    s = D.sphere(0.12, (dx, 0, 0), D.mat(col, 0.3, emit=40), seg=8, ring=6); D.parent(s, pl); s.location = (dx, 0, 0)
D.key(pl, 1, loc=(-60, 40, 28)); D.key(pl, F1, loc=(40, 40, 33)); D.linear(pl)
D.sound("jet_engine", 1, (0, 40, 30), f1=F1, gain=0.25, ref=30)
D.sound("neon_buzz", 1, (0, 7.85, 3.75), f1=F1, loop=True, gain=0.2, ref=8)
D.camera(lens=38)
D.camera_path([(1, (-9, -14, 4.5), (0.0, 9.0, 2.2)), (F1, (-5.5, -11.5, 3.8), (0.2, 9.0, 2.2))])
D.render(OUT, 1, F1, still=STILL)
