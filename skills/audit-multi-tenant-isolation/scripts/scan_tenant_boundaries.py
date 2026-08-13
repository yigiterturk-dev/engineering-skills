#!/usr/bin/env python3
"""Find data-access locations that need tenant-context verification."""
import argparse, json, re
from pathlib import Path

SKIP={".git","node_modules","dist","build",".next","vendor"}; EXT={".ts",".tsx",".js",".jsx",".py",".go",".rs"}
DATA=re.compile(r"\b(findMany|findUnique|findFirst|select\(|insert\(|update\(|delete\(|query\(|execute\(|collection\(|bucket\.)",re.I); TENANT=re.compile(r"tenant|organization|workspace|accountId|orgId",re.I)

def scan(root):
    candidates=[]; files=0
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in EXT or any(x in SKIP for x in p.parts): continue
        files+=1; rel=p.relative_to(root).as_posix(); lines=p.read_text(errors="replace").splitlines()
        for n,line in enumerate(lines,1):
            if DATA.search(line):
                context="\n".join(lines[max(0,n-4):min(len(lines),n+3)])
                candidates.append({"path":rel,"line":n,"tenant_marker_nearby":bool(TENANT.search(context)),"snippet":line.strip()[:180]})
    return {"repository":str(root),"files_scanned":files,"data_access_candidates":candidates,"without_nearby_tenant_marker":sum(not x["tenant_marker_nearby"] for x in candidates),"note":"A missing nearby marker is not a vulnerability; tenant enforcement may be in middleware, repositories, RLS, or database views."}

def md(r):
    out=["# Tenant boundary candidates","",f"Data accesses: {len(r['data_access_candidates'])} · Without nearby marker: {r['without_nearby_tenant_marker']}",""]
    out += [f"- `{'CHECK' if not x['tenant_marker_nearby'] else 'marker'} ` `{x['path']}:{x['line']}` — `{x['snippet'].replace('`','')}`" for x in r["data_access_candidates"]] or ["No data-access candidates found."]
    return "\n".join(out+["",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error("repository must be a directory")
    r=scan(root); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
