#!/usr/bin/env python3
"""Find textual callers, tests, and configuration touching a refactor target."""
import argparse, json
from pathlib import Path

SKIP={".git","node_modules","dist","build",".next","vendor","coverage"}; TEXT={".ts",".tsx",".js",".jsx",".py",".go",".rs",".java",".rb",".json",".yml",".yaml",".toml",".md"}

def scan(root,target):
    needle=Path(target).stem if "/" in target or "." in target else target; matches=[]
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in TEXT or any(x in SKIP for x in p.parts): continue
        rel=p.relative_to(root).as_posix()
        for n,line in enumerate(p.read_text(errors="replace").splitlines(),1):
            if needle.lower() in line.lower() or target in rel:
                kind="test" if any(x in rel.lower() for x in ("test","spec","fixture")) else "reference"
                matches.append({"path":rel,"line":n,"kind":kind,"snippet":line.strip()[:180]})
    return {"repository":str(root),"target":target,"search_term":needle,"matches":matches[:500],"truncated":len(matches)>500,"note":"Textual matches miss dynamic dispatch and generated/runtime coupling; confirm callers and persisted contracts manually."}

def md(r):
    out=["# Refactor change surface","",f"Target: `{r['target']}` · Matches: {len(r['matches'])}",""]
    out += [f"- **{x['kind']}** `{x['path']}:{x['line']}` — `{x['snippet'].replace('`','')}`" for x in r["matches"]] or ["No textual matches found."]
    return "\n".join(out+["",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("target"); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error("repository must be a directory")
    r=scan(root,a.target); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
