"""Scène du Hub Center, rendue avec Blender en mode arrière-plan.

Usage : blender -b -P scene.py -- <dossier_sortie>
Produit :
  fond.png                 : le studio sans les personnages
  <id>_<etat>_<nn>.png     : images des personnages, détourées, cadrées autour de chacun
  positions.json           : position à l'écran de chaque personnage, en pourcentage de l'image
"""
import bpy, math, sys, os, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else os.path.dirname(__file__)
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
FRAMES = 12

# ---------- Remise à zéro ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.film_transparent = False
try:
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
ee = sc.eevee
for attr, val in [("taa_render_samples", 32), ("use_gtao", True), ("use_raytracing", True), ("use_shadows", True)]:
    if hasattr(ee, attr):
        try:
            setattr(ee, attr, val)
        except Exception:
            pass


def mat(name, color, rough=0.5, metal=0.0, emit=None, strength=0.0, alpha=1.0, transmission=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit is not None:
        key = "Emission Color" if "Emission Color" in b.inputs else "Emission"
        b.inputs[key].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = strength
    if transmission:
        key = "Transmission Weight" if "Transmission Weight" in b.inputs else "Transmission"
        b.inputs[key].default_value = transmission
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        if hasattr(m, "surface_render_method"):
            m.surface_render_method = "BLENDED"
        else:
            m.blend_method = "BLEND"
    return m


def hexc(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def cube(name, loc, size, m, bevel=0.0, parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new("b", "BEVEL")
        mod.width = bevel
        mod.segments = 4
    o.data.materials.append(m)
    for p in o.data.polygons:
        p.use_smooth = True
    if parent:
        attache(o, parent)
    return o


def sphere(name, loc, r, m, parent=None, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=r, segments=32, ring_count=16)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    if parent:
        attache(o, parent)
    return o


def capsule(name, loc, r, h, m, parent=None):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, radius=r, depth=h, vertices=32)
    o = bpy.context.object
    o.name = name
    bpy.ops.object.shade_smooth()
    mod = o.modifiers.new("b", "BEVEL")
    mod.width = r * 0.9
    mod.segments = 6
    mod.limit_method = "ANGLE"
    o.data.materials.append(m)
    if parent:
        attache(o, parent)
    return o


def attache(o, parent):
    bpy.context.view_layer.update()
    o.parent = parent
    o.matrix_parent_inverse = parent.matrix_world.inverted()


# ---------- Matériaux ----------
VERT = hexc("#18774A")
M = {
    "sol": mat("sol", hexc("#16261e"), 0.35),
    "mur": mat("mur", hexc("#0f1c16"), 0.8),
    "bois": mat("bois", hexc("#8a6646"), 0.45),
    "pied": mat("pied", hexc("#1e2420"), 0.3, 0.8),
    "ecran_cadre": mat("ecran_cadre", hexc("#121413"), 0.25, 0.6),
    "ecran": mat("ecran", hexc("#06100b"), 0.2, emit=hexc("#3ee39a"), strength=2.2),
    "verre": mat("verre", (0.8, 1, 0.9), 0.05, transmission=0.9, alpha=0.35, emit=hexc("#3ee39a"), strength=0.4),
    "vert": mat("vert", VERT, 0.5, emit=VERT, strength=0.0),
    "tapis": mat("tapis", hexc("#1f3a2c"), 0.9),
    "plante": mat("plante", hexc("#2f7d43"), 0.6),
    "pot": mat("pot", hexc("#e8e2d6"), 0.5),
    "neon": mat("neon", hexc("#3ee39a"), 0.3, emit=hexc("#3ee39a"), strength=8),
    "blanc": mat("blanc", (0.95, 0.95, 0.95), 0.4, emit=(1, 1, 1), strength=3),
    "peau": mat("peau", hexc("#f1c7a5"), 0.55),
    "pantalon": mat("pantalon", hexc("#1d2733"), 0.6),
    "chaussure": mat("chaussure", hexc("#f2f2f2"), 0.5),
    "chaise": mat("chaise", hexc("#2a2f2c"), 0.4),
    "yeux": mat("yeux", hexc("#101010"), 0.2),
}

# ---------- Studio ----------
cube("sol", (0, 0, -0.05), (16, 16, 0.1), M["sol"])
cube("mur_fond", (0, 8, 2.5), (16, 0.2, 5), M["mur"])
cube("mur_gauche", (-8, 0, 2.5), (0.2, 16, 5), M["mur"])
cube("plinthe1", (0, 7.88, 0.08), (16, 0.04, 0.06), M["neon"])
cube("plinthe2", (-7.88, 0, 0.08), (0.04, 16, 0.06), M["neon"])

# Logo AMOS au mur
cube("logo_bloc", (-4.6, 7.85, 2.7), (2.2, 0.1, 1.0), M["vert"], bevel=0.03)
bpy.ops.object.text_add(location=(-4.6, 7.78, 2.7), rotation=(math.radians(90), 0, 0))
t = bpy.context.object
t.data.body = "AMOS"
t.data.align_x = "CENTER"
t.data.align_y = "CENTER"
t.data.size = 0.75
t.data.extrude = 0.02
t.data.materials.append(M["blanc"])
bpy.ops.object.text_add(location=(-3.2, 7.78, 2.7), rotation=(math.radians(90), 0, 0))
t2 = bpy.context.object
t2.data.body = "Nancy · Hub Center"
t2.data.align_y = "CENTER"
t2.data.size = 0.5
t2.data.extrude = 0.01
t2.data.materials.append(M["blanc"])

# Écran de synthèse en verre au centre
cube("synthese_verre", (0, 1.6, 1.6), (2.6, 0.08, 1.6), M["verre"], bevel=0.04)
cube("synthese_pied", (0, 1.6, 0.4), (0.15, 0.15, 0.8), M["pied"])
cube("synthese_base", (0, 1.6, 0.03), (1.0, 0.6, 0.06), M["pied"], bevel=0.02)
cube("synthese_ligne", (0, 1.55, 0.86), (2.4, 0.02, 0.03), M["neon"])

# Plantes
for i, (x, y) in enumerate([(-7, 7), (6.8, 7), (-7, -2.5)]):
    capsule(f"pot{i}", (x, y, 0.35), 0.35, 0.7, M["pot"])
    for k in range(5):
        a = k * 1.256
        sphere(f"feuille{i}_{k}", (x + 0.25 * math.cos(a), y + 0.25 * math.sin(a), 1.0 + 0.15 * (k % 2)), 0.32, M["plante"], scale=(1, 1, 1.4))

# ---------- Postes et personnages ----------
POSTES = [
    {"id": "moi", "maillot": "#202060", "cheveux": "#2a1d14", "pos": (0, -2.6), "rot": 0},
    {"id": "a0", "maillot": "#18774A", "cheveux": "#6b3e1f", "pos": (-4.2, 0.8), "rot": 0},
    {"id": "a1", "maillot": "#00695B", "cheveux": "#141414", "pos": (4.2, 0.8), "rot": 0},
    {"id": "a2", "maillot": "#2c8f60", "cheveux": "#a0632d", "pos": (0, 5.2), "rot": 0},
]

persos = {}
for p in POSTES:
    x, y = p["pos"]
    cube(f"tapis_{p['id']}", (x, y + 0.7, 0.005), (3.2, 2.8, 0.01), M["tapis"], bevel=0.005)
    cube(f"plateau_{p['id']}", (x, y + 0.5, 0.78), (2.0, 1.0, 0.06), M["bois"], bevel=0.02)
    for dx in (-0.9, 0.9):
        cube(f"pied_{p['id']}{dx}", (x + dx, y + 0.5, 0.38), (0.06, 0.9, 0.76), M["pied"])
    cube(f"pc_base_{p['id']}", (x, y + 0.5, 0.825), (0.75, 0.48, 0.03), M["ecran_cadre"], bevel=0.01)
    lid = cube(f"pc_capot_{p['id']}", (x, y + 0.27, 1.06), (0.75, 0.03, 0.46), M["ecran_cadre"], bevel=0.01)
    lid.rotation_euler = (math.radians(-14), 0, 0)
    ecr = cube(f"pc_ecran_{p['id']}", (x, y + 0.295, 1.06), (0.68, 0.01, 0.4), M["ecran"])
    ecr.rotation_euler = (math.radians(-14), 0, 0)
    cube(f"tasse_{p['id']}", (x + 0.7, y + 0.45, 0.88), (0.12, 0.12, 0.16), M["blanc"], bevel=0.03)
    cube(f"chaise_{p['id']}", (x, y + 1.35, 0.45), (0.6, 0.6, 0.08), M["chaise"], bevel=0.03)
    cube(f"dossier_{p['id']}", (x, y + 1.68, 0.85), (0.6, 0.08, 0.7), M["chaise"], bevel=0.03)
    cube(f"chaise_pied_{p['id']}", (x, y + 1.35, 0.22), (0.08, 0.08, 0.44), M["pied"])
    R = (x, y + 1.25)
    bpy.ops.object.empty_add(location=(R[0], R[1], 0))
    root = bpy.context.object
    root.name = f"perso_{p['id']}"
    mj = mat(f"maillot_{p['id']}", hexc(p["maillot"]), 0.55)
    mc = mat(f"cheveux_{p['id']}", hexc(p["cheveux"]), 0.7)
    X, Y = R
    corps = capsule(f"corps_{p['id']}", (X, Y, 0.95), 0.26, 0.75, mj, root)
    tete = sphere(f"tete_{p['id']}", (X, Y, 1.55), 0.24, M["peau"], root)
    sphere(f"cheveux_{p['id']}", (X, Y - 0.03, 1.62), 0.25, mc, tete, scale=(1, 1, 0.75))
    for dx in (-0.08, 0.08):
        sphere(f"oeil_{p['id']}{dx}", (X + dx, Y + 0.215, 1.58), 0.035, M["yeux"], tete)
    for dx in (-0.12, 0.12):
        c = capsule(f"cuisse_{p['id']}{dx}", (X + dx, Y + 0.2, 0.55), 0.09, 0.45, M["pantalon"], root)
        c.rotation_euler = (math.radians(90), 0, 0)
        capsule(f"mollet_{p['id']}{dx}", (X + dx, Y + 0.42, 0.3), 0.08, 0.45, M["pantalon"], root)
        sphere(f"chaussure_{p['id']}{dx}", (X + dx, Y + 0.48, 0.06), 0.09, M["chaussure"], root, scale=(1, 1.6, 0.7))
    bras = []
    for side, dx in (("g", -0.32), ("d", 0.32)):
        bpy.ops.object.empty_add(location=(X + dx, Y, 1.2))
        epaule = bpy.context.object
        epaule.name = f"epaule_{p['id']}_{side}"
        attache(epaule, root)
        capsule(f"bras_{p['id']}_{side}", (X + dx, Y, 0.95), 0.075, 0.5, mj, epaule)
        sphere(f"main_{p['id']}_{side}", (X + dx, Y, 0.68), 0.08, M["peau"], epaule)
        bras.append(epaule)
    root.rotation_euler = (0, 0, math.pi)
    persos[p["id"]] = {"root": root, "tete": tete, "corps": corps, "bras": bras, "pos": R}

# ---------- Lumières ----------
bpy.ops.object.light_add(type="AREA", location=(2, 0, 10))
k = bpy.context.object
k.data.energy = 1500
k.data.size = 14
k.data.color = (1.0, 0.95, 0.88)
k.rotation_euler = (math.radians(35), 0, math.radians(25))
bpy.ops.object.light_add(type="AREA", location=(-6, 2, 6))
f = bpy.context.object
f.data.energy = 700
f.data.size = 6
f.data.color = (0.6, 1.0, 0.8)
f.rotation_euler = (math.radians(50), math.radians(-40), 0)
world = bpy.data.worlds.new("w")
sc.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.012, 0.02, 0.016, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.6

# ---------- Caméra isométrique ----------
bpy.ops.object.camera_add(location=(13.5, -13.5, 12.5))
cam = bpy.context.object
cam.data.type = "ORTHO"
cam.data.ortho_scale = 17.5
direction = Vector((-0.6, 2.4, 1.0)) - cam.location
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
sc.camera = cam

# ---------- Positions à l'écran ----------
bpy.context.view_layer.update()
pos = {}
for pid, d in persos.items():
    x, y = d["pos"]
    v = world_to_camera_view(sc, cam, Vector((x, y, 2.1)))
    v0 = world_to_camera_view(sc, cam, Vector((x, y, 0.0)))
    pos[pid] = {"tete_x": v.x * 100, "tete_y": (1 - v.y) * 100, "pied_x": v0.x * 100, "pied_y": (1 - v0.y) * 100}
v = world_to_camera_view(sc, cam, Vector((0, 1.6, 1.6)))
pos["synthese"] = {"x": v.x * 100, "y": (1 - v.y) * 100}
json.dump(pos, open(os.path.join(OUT, "positions.json"), "w"), indent=1)

# ---------- Rendu du fond (personnages cachés) ----------
def montre_persos(visible, seul=None):
    for pid, d in persos.items():
        on = visible and (seul is None or pid == seul)
        for o in [d["root"]] + list(d["root"].children_recursive):
            o.hide_render = not on

montre_persos(False)
sc.render.filepath = os.path.join(OUT, "fond.png")
bpy.ops.render.render(write_still=True)
print("FOND OK", flush=True)
if "fond" in sys.argv[sys.argv.index("--"):]:
    sys.exit(0)

# ---------- Rendu des personnages, état par état ----------
# On cache le décor et on garde des objets « cache » invisibles mais qui projettent l'ombre ?
# Plus simple : rendu transparent du personnage seul, cadré sur sa zone.
decor = [o for o in sc.objects if o.type == "MESH" and not any(o in [d["root"]] + list(d["root"].children_recursive) for d in persos.values())]
for o in decor:
    # le décor devient un « masque » : il cache le personnage là où il passe devant, sans apparaître lui-même
    o.is_holdout = True
for o in sc.objects:
    if o.type == "FONT":
        o.hide_render = True
sc.render.film_transparent = True
sc.render.use_border = True
sc.render.use_crop_to_border = True


def pose(d, etat, t):
    """t de 0 à 1 sur une boucle."""
    root, tete, bras = d["root"], d["tete"], d["bras"]
    root.location.z = 0
    root.rotation_euler = (0, 0, math.pi)
    tete.rotation_euler = (0, 0, 0)
    for b in bras:
        b.rotation_euler = (0, 0, 0)
    s = math.sin(2 * math.pi * t)
    if etat == "travail":
        bras[0].rotation_euler = (math.radians(62 + 10 * s), 0, 0)
        bras[1].rotation_euler = (math.radians(62 - 10 * s), 0, 0)
        tete.rotation_euler = (math.radians(6), 0, math.radians(4 * math.sin(4 * math.pi * t)))
        root.location.z = 0.015 * abs(s)
    elif etat == "fete":
        saut = abs(math.sin(2 * math.pi * t))
        root.location.z = 0.45 * saut
        bras[0].rotation_euler = (0, math.radians(150 + 15 * s), 0)
        bras[1].rotation_euler = (0, math.radians(-150 - 15 * s), 0)
        root.rotation_euler = (0, 0, math.pi + math.radians(10 * s))
    elif etat == "attente":
        tete.rotation_euler = (math.radians(-12 + 3 * s), math.radians(14), 0)
        bras[0].rotation_euler = (math.radians(40), 0, 0)
        bras[1].rotation_euler = (math.radians(40), 0, 0)
        root.location.z = 0.01 * s


cadres = {}
for pid, d in persos.items():
    montre_persos(True, seul=pid)
    x, y = d["pos"]
    # cadre autour du personnage (en tenant compte du saut)
    pts = [world_to_camera_view(sc, cam, Vector((x + dx, y + dy, z))) for dx in (-0.9, 0.9) for dy in (-0.9, 0.9) for z in (0, 2.6)]
    xmin, xmax = min(p.x for p in pts), max(p.x for p in pts)
    ymin, ymax = min(p.y for p in pts), max(p.y for p in pts)
    sc.render.border_min_x, sc.render.border_max_x = max(0, xmin), min(1, xmax)
    sc.render.border_min_y, sc.render.border_max_y = max(0, ymin), min(1, ymax)
    cadres[pid] = {"x": max(0, xmin) * 100, "y": (1 - min(1, ymax)) * 100,
                   "w": (min(1, xmax) - max(0, xmin)) * 100, "h": (min(1, ymax) - max(0, ymin)) * 100}
    for etat in ("travail", "fete", "attente"):
        for i in range(FRAMES):
            pose(d, etat, i / FRAMES)
            sc.render.filepath = os.path.join(OUT, f"{pid}_{etat}_{i:02d}.png")
            bpy.ops.render.render(write_still=True)
        pose(d, "attente", 0)
        print("PERSO", pid, etat, flush=True)
json.dump(cadres, open(os.path.join(OUT, "cadres.json"), "w"), indent=1)
print("TERMINE", flush=True)
