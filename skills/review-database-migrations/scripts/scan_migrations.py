#!/usr/bin/env python3
"""Find migration statements that deserve engine- and scale-aware review."""
import argparse, json, re
from pathlib import Path

RULES=[("destructive","high",r"\b(DROP\s+(TABLE|COLUMN)|TRUNCATE|DELETE\s+FROM)\b","Potentially destructive operation."),("blocking-change","high",r"ALTER\s+TABLE|CREATE\s+(UNIQUE\s+)?INDEX(?!\s+CONCURRENTLY)","May lock or rewrite data depending on engine and scale."),("required-column","medium",r"ADD\s+(COLUMN\s+)?[\w\"`]+\s+[^;\n]+NOT\s+NULL","Required column addition needs mixed-version and existing-row review."),("opaque-backfill","medium",r"\bUPDATE\s+\S+\s+SET\b","Backfill needs batching, resumability, and replication review.")]

def scan(root):
    findings=[]; files=[]
    for p in root.rglob("*"):
        rel=p.relative_to(root).as_posix() if p.is_file() else ""
        if not p.is_file() or not (p.suffix.lower()==".sql" or "migration" in rel.lower()): continue
        files.append(rel)
        for n,line in enumerate(p.read_text(errors="replace").splitlines(),1):
            for rid,sev,pat,msg in RULES:
                if re.search(pat,line,re.I): findings.append({"rule":rid,"severity":sev,"path":rel,"line":n,"message":msg,"snippet":line.strip()[:180]})
    return {"repository":str(root),"migration_files":sorted(files),"findings":findings,"note":"Candidates depend on database engine, version, table size, traffic, and rollout order."}

def md(r):
    out=["# Migration review candidates","",f"Files: {len(r['migration_files'])} · Candidates: {len(r['findings'])}"]
    for x in r["findings"]: out += ["",f"## {x['severity'].upper()} · `{x['rule']}`",f"- `{x['path']}:{x['line']}` — {x['message']}",f"- `{x['snippet'].replace('`','')}`"]
    return "\n".join(out+["",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error("repository must be a directory")
    r=scan(root); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
