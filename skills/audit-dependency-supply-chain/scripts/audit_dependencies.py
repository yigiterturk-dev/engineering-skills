#!/usr/bin/env python3
"""Collect dependency reproducibility and execution-risk signals."""
import argparse, json, re
from pathlib import Path

MANIFESTS=("package.json","pyproject.toml","requirements.txt","Cargo.toml","go.mod","Gemfile","pom.xml","build.gradle")
LOCKS=("package-lock.json","pnpm-lock.yaml","yarn.lock","uv.lock","poetry.lock","Cargo.lock","go.sum","Gemfile.lock")

def scan(root):
    manifests=[x for x in MANIFESTS if (root/x).exists()]; locks=[x for x in LOCKS if (root/x).exists()]; findings=[]
    for name in manifests:
        text=(root/name).read_text(errors="replace")
        for rid,sev,pat,msg in [("git-dependency","medium",r"(?:git\+|github:|git@github)","Dependency resolves from a Git source."),("install-hook","medium",r'"(?:preinstall|install|postinstall)"\s*:',"Lifecycle hook executes during installation."),("unpinned-requirement","low",r"(?m)^[A-Za-z0-9_.-]+\s*(?:>=|~=|>|$)","Python requirement may resolve to newer versions.")]:
            if re.search(pat,text): findings.append({"rule":rid,"severity":sev,"path":name,"message":msg})
    if manifests and not locks: findings.append({"rule":"missing-lockfile","severity":"high","path":"—","message":"No recognized dependency lockfile found."})
    return {"repository":str(root),"manifests":manifests,"lockfiles":locks,"findings":findings,"note":"Use ecosystem-native audit and provenance tools for current vulnerability and artifact evidence."}

def md(r):
    out=["# Dependency supply-chain signals","",f"Manifests: {', '.join(r['manifests']) or 'none'}",f"Lockfiles: {', '.join(r['lockfiles']) or 'none'}",""]
    out += [f"- **{x['severity']}** `{x['rule']}` in `{x['path']}` — {x['message']}" for x in r["findings"]] or ["No static candidates matched."]
    return "\n".join(out+["",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error("repository must be a directory")
    r=scan(root); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
