"""Video 008 (First Brands): Ölfilter-Linie wird stillgelegt (Rekonstruktion 2026, generisch): orange Filter laufen
aus, das Band leert sich, die Hallenlichter gehen nacheinander aus. Abgeleitet von waffle_line.py.
Alt: Eine Waffel-Produktionslinie (Rekonstruktion, generisch) – goldene Waffeln laufen auf
einem Edelstahl-Förderband, am Ende teilt sich das Band in mehrere Rutschen, jede endet in Kartons mit
unterschiedlich farbigen, leeren Etiketten („ein Werk, viele Marken“). Arbeiter mit Haarnetz von hinten.
Kaltes Fabriklicht, Dampf. Realistisch, kein Tilt-Shift. usage: python3 waffle_line.py <outdir> [still_frame]"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dio as D
import assets as A

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
F1 = int(os.environ.get("F1", "168"))
D.reset(samples=int(os.environ.get("SAMPLES", "8")))
D.world_camera_only(cam_color=(0.06, 0.07, 0.08), cam_strength=1.0, light_color=(0.03, 0.035, 0.04), light_strength=1.0)
rnd = random.Random(11)
# Halle: Betonboden, Rückwand
D.box((30, 24, 0.1), (0, 0, -0.05), A.texture("brushed_concrete", 0.4, tint=(0.55, 0.57, 0.6)))
D.box((30, 0.2, 7), (0, 8, 3.5), D.nmat((0.5, 0.52, 0.55), 0.08, 2.0, 0.9))
steel = D.mat((0.62, 0.64, 0.66), 0.28, 1.0); belt = D.mat((0.08, 0.08, 0.085), 0.6)
# Hauptband entlang x (von links nach rechts), Höhe 0.9
L = 10.0
D.box((L, 0.7, 0.05), (-3, 0, 0.9), belt); D.box((L, 0.06, 0.18), (-3, -0.38, 0.92), steel); D.box((L, 0.06, 0.18), (-3, 0.38, 0.92), steel)
for x in range(-8, 3, 2):
    for y in (-0.35, 0.35): D.box((0.08, 0.08, 0.88), (x, y, 0.44), steel)
# Ofen/Gerät am Anfang (links) mit Dampf-Licht
D.box((2.4, 1.6, 1.9), (-8.6, 0, 1.0), steel, bevel=0.05)
D.box((0.05, 0.9, 0.25), (-7.38, 0, 1.05), D.mat((1.0, 0.55, 0.2), 0.4, emit=6.0))
D.point((-7.0, 0, 1.5), energy=120, color=(1, 0.6, 0.3), radius=0.4)
# Verteiler: 6 Rutschen fächern am Ende (x=2) nach vorn/hinten auf, jede mit Kartonstapel in eigener Etikettfarbe
cols = [(0.85, 0.42, 0.08)]*3
ends = []
for i, c in enumerate(cols):
    ang = math.radians(-20 + i*20)
    ex, ey = 2.0 + 3.2*math.cos(ang), 3.2*math.sin(ang)
    mx, my = (2.0+ex)/2, ey/2
    D.box((3.3, 0.45, 0.04), (mx, my, 0.82), steel, rot=(0, math.radians(6), ang))
    ends.append((ex, ey))
    lab = D.mat(c, 0.45)
    for k in range(3):   # Kartons mit Etikett-Farbe
        bx, by = ex + 0.7*math.cos(ang), ey + 0.7*math.sin(ang)
        D.box((0.55, 0.4, 0.3), (bx, by, 0.15+k*0.31), D.mat((0.72, 0.6, 0.42), 0.85), rot=(0, 0, ang))
        D.box((0.3, 0.005, 0.18), (bx - 0.2*math.sin(ang)*0 , by - 0.205, 0.15+k*0.31), lab, rot=(0, 0, 0))
# Waffeln: flache goldene Scheiben, laufen über das Band und dann in die Rutschen
wmat = D.mat((0.9, 0.38, 0.05), 0.45)
N = 26
for j in range(N):
    w = D.cyl(0.11, 0.2, (-7.4, 0, 1.03), wmat, seg=20)
    lane = j % len(ends); ex, ey = ends[lane]
    t0 = 1 + j*int(F1/N*0.6) - int(F1*0.6)     # einige starten "vor" Frame 1, damit das Band sofort voll ist
    t1 = t0 + int(F1*0.55); t2 = t1 + 18
    D.key(w, t0, loc=(-7.4, 0, 1.03)); D.key(w, t1, loc=(2.0, 0, 1.03)); D.key(w, t2, loc=(ex, ey, 0.6))
    D.linear(w)
# Arbeiter mit Haarnetz (weiß), von hinten / seitlich
for i, (x, y, r) in enumerate([(-4.5, -1.1, 0), (-1.5, -1.2, 10), (0.8, 1.3, 180)]):
    P = D.figure((x, y, 0), rot=math.radians(r), shirt=(0.12, 0.17, 0.28), pants=(0.1, 0.1, 0.12), hair=(0.08, 0.06, 0.05), apron=(0.85, 0.75, 0.1), seed=50+i)
    D.pose(P, 1, arm_r=(0, -30, 0), fore_r=(0, -40, 0)); D.pose(P, int(F1*0.5), arm_r=(0, -40, 0), fore_r=(0, -55, 0)); D.pose(P, F1, arm_r=(0, -30, 0), fore_r=(0, -40, 0))
# Licht: kalte Hallenleuchten
for li, x in enumerate((2, -2, -6)):
    m = D.mat((0.95, 0.97, 1.0), 0.3, emit=8.0)
    D.box((1.6, 0.25, 0.06), (x, 0, 4.2), m)
    L_ = D.area((x, 0, 4.1), (x, 0, 0), energy=500, color=(0.85, 0.92, 1.0), size=1.6)
    off = int(F1*(0.55 + 0.13*li))
    ld = L_.data if hasattr(L_, "data") else L_
    ld.energy = 500; ld.keyframe_insert("energy", frame=off-1); ld.energy = 0; ld.keyframe_insert("energy", frame=off)
    if li < 2: D.sound("lever", off, (x, 0, 4), gain=0.3, ref=6) if os.path.exists(os.path.join(os.path.dirname(D.__file__), "..", "..", "assets", "sfx", "lever.wav")) else None
D.area((-1, -3, 4.0), (-1, 0, 0), energy=60, color=(0.6, 0.7, 0.9), size=6)
D.sound("machine_engine", 1, (-8.6, 0, 1), f1=int(F1*0.5), gain=0.3, loop=True, ref=6)
D.camera(lens=28)
D.camera_path([(1, (-6.5, -6.0, 2.6), (-1.0, 0.2, 0.9)), (F1, (0.5, -6.2, 2.4), (2.4, 0.4, 0.7))])
D.render(OUT, 1, F1, still=STILL)
