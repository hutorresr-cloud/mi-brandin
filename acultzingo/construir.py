"""Genera las fichas por tema, el registro de fuentes y la herramienta a partir de datos/acultzingo.json."""
import json, pathlib
R = pathlib.Path(__file__).parent
D = json.loads((R/"datos/acultzingo.json").read_text(encoding="utf-8"))
E = {"coincide": "Varias fuentes coinciden", "una": "Una sola fuente; por confirmar", "difiere": "Las fuentes difieren", "oficial": "Dato oficial cotejado con el documento original", "antiguo": "Dato histórico; falta actualizar"}
F, usadas = D["fuentes"], set()
mm = ["```mermaid", "mindmap", "  root((Acultzingo))"]
for i, t in enumerate(D["temas"], 1):
    o = [f"# {t['n']}", "", t["r"], ""]
    mm.append(f"    {t['n']}")
    for c in t["c"]:
        mm.append(f"      {c['n']}")
        o += [f"## {c['n']}", "", c["t"], ""]
        o += [f"- **{a}**: {b}" for a, b in c.get("k", [])]
        o += [f"- {a}: **{v}**" for a, _, v in c.get("b", [])]
        o += [f"- {a}: {b}" for a, b in c.get("l", [])]
        o += [f"\n![{b}](../herramienta/img/{a}.png)" for a, b in c.get("m", [])]
        if c.get("nota"): o += ["", c["nota"]]
        o += ["", f"*{E[c['e']]}.* Fuentes: " + "; ".join(f"[{F[f][0]}]({F[f][1]})" for f in c["f"]), ""]
        usadas |= set(c["f"])
    (R/f"temas/{i:02d}-{t['id']}.md").write_text("\n".join(o), encoding="utf-8")
assert usadas == set(F), set(F) ^ usadas
(R/"mapa-conceptual.md").write_text("# Mapa conceptual de Acultzingo\n\n" + "\n".join(mm + ["```", ""]), encoding="utf-8")
(R/"fuentes/registro-fuentes.md").write_text("# Registro de fuentes\n\n" + "\n".join(f"- [{n}]({u})" for n, u in F.values()) + "\n", encoding="utf-8")
js = json.dumps(D, ensure_ascii=False).replace("</", "<\\/")
(R/"herramienta/index.html").write_text((R/"herramienta/plantilla.html").read_text(encoding="utf-8").replace("/*DATOS*/", js), encoding="utf-8")
print(len(D["temas"]), "temas,", sum(len(t["c"]) for t in D["temas"]), "conceptos,", len(F), "fuentes")
