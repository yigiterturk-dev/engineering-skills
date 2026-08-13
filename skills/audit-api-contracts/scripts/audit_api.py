#!/usr/bin/env python3
"""Inventory likely API routes and contract files without modifying the repository."""
import argparse, json, re
from pathlib import Path

SKIP={".git","node_modules","dist","build",".next","vendor"}; EXT={".ts",".tsx",".js",".jsx",".py",".go",".rs"}
METHOD=re.compile(r"\b(GET|POST|PUT|PATCH|DELETE|OPTIONS|HEAD)\b|\b(app|router)\.(get|post|put|patch|delete)\s*\(",re.I)

def scan(root):
    routes=[]
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in EXT or any(x in SKIP for x in p.parts): continue
        rel=p.relative_to(root).as_posix()
        for n,line in enumerate(p.read_text(errors="replace").splitlines(),1):
            if METHOD.search(line) and ("route" in rel.lower() or "api" in rel.lower() or "router" in line.lower()):
                routes.append({"path":rel,"line":n,"evidence":line.strip()[:180]})
    specs=sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and (p.name.lower() in {"openapi.json","openapi.yaml","openapi.yml","swagger.json","swagger.yaml"} or "openapi" in p.name.lower()))
    return {"repository":str(root),"routes":routes,"contract_files":specs,"note":"Inventory candidates only; trace middleware, schemas, and runtime registration."}

def md(r):
    out=["# API contract inventory","",f"Routes: {len(r['routes'])} · Contract files: {len(r['contract_files'])}",""]
    out += [f"- `{x['path']}:{x['line']}` — `{x['evidence'].replace('`','')}`" for x in r["routes"]] or ["No route candidates found."]
    out += ["","Contract sources:"]+[f"- `{x}`" for x in r["contract_files"]] if r["contract_files"] else ["","No OpenAPI/Swagger source found."]
    return "\n".join(out+["",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error(f"not a directory: {root}")
    report=scan(root); print(json.dumps(report,indent=2) if a.format=="json" else md(report))
