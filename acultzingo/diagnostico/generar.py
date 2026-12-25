"""Genera las carencias por comunidad (Censo 2020 y rezago social) para el mapa 3D y una tabla CSV."""
import csv, json, pathlib
R = pathlib.Path(__file__).parent
filas = list(csv.DictReader(open(R.parent/"mapa3d/fuentes-datos/censo2020_iter_acultzingo.csv", encoding="utf-8-sig")))
rez = json.load(open(R/"rezago_localidad.json", encoding="utf-8"))
def v(f, k): return None if f[k] in ("", "*", "N/D") else int(float(f[k]))
# clave: (campo con la carencia, campo con el total)
C = {"agua": ("VPH_AGUAFV", "VIVPARH_CV"), "dren": ("VPH_NODREN", "VIVPARH_CV"), "luz": ("VPH_S_ELEC", "VIVPARH_CV"), "piso": ("VPH_PISOTI", "VIVPARH_CV"),
     "leer": ("P15YM_AN", "P_15YMAS"), "salud": ("PSINDER", "POBTOT")}
def fila(f):
    d = {}
    for k, (a, b) in C.items():
        if v(f, a) is not None and v(f, b): d[k] = [v(f, a), v(f, b)]
    if v(f, "P15A17A") is not None and v(f, "P_15A17"): d["esc"] = [v(f, "P_15A17") - v(f, "P15A17A"), v(f, "P_15A17")]
    return d
D = {f["LOC"]: fila(f) for f in filas if f["LOC"] != "0000" and int(f["LOC"]) < 9000}
for k, x in rez.items(): D[k]["g"] = x["g"]
T = fila(filas[0])
(R.parent/"mapa3d/diagnostico.js").write_text("window.DIAG=" + json.dumps({"t": T, "c": D}, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
with open(R/"carencias_por_comunidad.csv", "w", newline="", encoding="utf-8-sig") as s:
    w = csv.writer(s); w.writerow(["clave", "comunidad", "habitantes", "grado_rezago_social"] + [x for k in [*C, "esc"] for x in (k + "_carencia", k + "_total")])
    for f in filas:
        if f["LOC"] in D: d = D[f["LOC"]]; w.writerow([f["LOC"], f["NOM_LOC"], f["POBTOT"], d.get("g", "sin dato")] + [x for k in [*C, "esc"] for x in d.get(k, ["", ""])])
print(T, len(D))
for k in T: print(k, sum(d[k][0] for d in D.values() if k in d), "sumados;", sorted(((d[k][0], i) for i, d in D.items() if k in d), reverse=True)[:3])
