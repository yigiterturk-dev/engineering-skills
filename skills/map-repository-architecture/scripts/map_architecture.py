#!/usr/bin/env python3
"""Collect structural evidence for a repository architecture map."""
import argparse, json
from pathlib import Path

SKIP={".git","node_modules","dist","build",".next","vendor","coverage"}; SOURCE={".ts",".tsx",".js",".jsx",".py",".go",".rs",".java",".rb"}
ENTRY_NAMES={"main.py","app.py","server.py","index.ts","index.js","main.go","main.rs","manage.py"}

def scan(root):
    dirs=[]; source=[]; entries=[]; manifests=[]; deploy=[]
    for p in root.rglob("*"):
        if any(x in SKIP for x in p.parts): continue
        rel=p.relative_to(root).as_posix()
        if p.is_dir() and len(p.relative_to(root).parts)<=2: dirs.append(rel)
        if not p.is_file(): continue
        if p.suffix in SOURCE: source.append(rel)
        if p.name in ENTRY_NAMES or "route." in p.name or "handler." in p.name: entries.append(rel)
        if p.name in {"package.json","pyproject.toml","Cargo.toml","go.mod","pom.xml","Gemfile"}: manifests.append(rel)
        if p.name in {"Dockerfile","docker-compose.yml","compose.yml","vercel.json","railway.json","fly.toml"} or rel.startswith(".github/workflows/"): deploy.append(rel)
    by_top={}
    for item in source: by_top[item.split("/",1)[0]]=by_top.get(item.split("/",1)[0],0)+1
    return {"repository":str(root),"top_level_modules":dict(sorted(by_top.items(),key=lambda x:-x[1])),"entrypoint_candidates":sorted(entries)[:100],"manifests":sorted(manifests),"deployment_evidence":sorted(deploy),"directories":sorted(dirs),"note":"Structure is evidence, not proof of runtime boundaries; trace representative execution paths."}

def md(r):
    out=["# Repository architecture evidence","","## Source distribution","","| Top-level area | Files |","| --- | ---: |"]+[f"| {k} | {v} |" for k,v in r["top_level_modules"].items()]
    for title,key in [("Entrypoint candidates","entrypoint_candidates"),("Manifests","manifests"),("Deployment evidence","deployment_evidence")]: out += ["",f"## {title}",""]+([f"- `{x}`" for x in r[key]] or ["None found."])
    return "\n".join(out+["",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error("repository must be a directory")
    r=scan(root); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
