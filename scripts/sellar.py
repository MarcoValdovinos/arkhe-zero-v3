import pathlib, shutil
HEADER="# ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - [PROPUESTA] Gobernanza, no coautoria legal\n"
SKIP={".git",".venv","__pycache__","node_modules",".tmp"}
for f in pathlib.Path(".").rglob("*.py"):
    if any(p in SKIP for p in f.parts): continue
    t=f.read_text(errors="ignore")
    if "ARKHE-ZERO" in t: continue
    bak=f.with_suffix(f.suffix+".bak")
    shutil.copy2(f,bak)
    tmp=f.with_suffix(f.suffix+".tmp")
    tmp.write_text(HEADER+t)
    tmp.replace(f)
    bak.unlink()
    print(f"SELLADO {f}")
