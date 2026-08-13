#!/usr/bin/env python3
"""Collect non-secret repository context for a bug reproduction."""
import argparse, json, platform, subprocess
from pathlib import Path

def command(args):
    try: return subprocess.run(args,capture_output=True,text=True,timeout=5,check=True).stdout.strip() or None
    except (OSError,subprocess.SubprocessError): return None

def scan(root):
    manifests=[x for x in ("package.json","pyproject.toml","requirements.txt","Cargo.toml","go.mod","Gemfile") if (root/x).exists()]
    locks=[x for x in ("package-lock.json","pnpm-lock.yaml","yarn.lock","uv.lock","poetry.lock","Cargo.lock","go.sum","Gemfile.lock") if (root/x).exists()]
    tests=[]
    for p in root.rglob("*"):
        if p.is_file() and any(x in p.name.lower() for x in ("test","spec")) and ".git" not in p.parts and "node_modules" not in p.parts: tests.append(p.relative_to(root).as_posix())
    return {"repository":str(root),"revision":command(["git","-C",str(root),"rev-parse","--short","HEAD"]),"platform":{"system":platform.system(),"release":platform.release(),"python":platform.python_version()},"manifests":manifests,"lockfiles":locks,"test_candidates":sorted(tests)[:100],"environment_template":next((x for x in (".env.example",".env.sample") if (root/x).exists()),None),"note":"No environment values, logs, credentials, or private files were collected."}

def md(r):
    return "\n".join(["# Reproduction context","",f"- Revision: `{r['revision'] or 'unknown'}`",f"- Platform: {r['platform']['system']} {r['platform']['release']}",f"- Python: {r['platform']['python']}",f"- Manifests: {', '.join(r['manifests']) or 'none'}",f"- Lockfiles: {', '.join(r['lockfiles']) or 'none'}",f"- Test candidates: {len(r['test_candidates'])}",f"- Environment template: `{r['environment_template'] or 'none'}`","",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error("repository must be a directory")
    r=scan(root); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
