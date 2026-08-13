#!/usr/bin/env python3
"""Find GitHub Actions trust-boundary review candidates."""
import argparse, json, re
from pathlib import Path

RULES=[("write-all","high",r"permissions:\s*write-all","Workflow token requests repository-wide write permission."),("pr-target","high",r"pull_request_target","Privileged trigger requires untrusted-code review."),("shell-expression","high",r"run:.*\$\{\{\s*github\.event","Attacker-controlled event data may be expanded into shell."),("mutable-action","medium",r"uses:\s*[^\s@]+@(?![0-9a-f]{40}\b)[^\s#]+","Action reference is not pinned to a full commit SHA."),("persist-credentials","medium",r"persist-credentials:\s*true","Checkout credentials remain available to later steps.")]

def scan(root):
    findings=[]; base=root/".github"/"workflows"; files=list(base.glob("*.y*ml")) if base.exists() else []
    for p in files:
        for n,line in enumerate(p.read_text(errors="replace").splitlines(),1):
            for rid,sev,pat,msg in RULES:
                if re.search(pat,line,re.I): findings.append({"rule":rid,"severity":sev,"path":p.relative_to(root).as_posix(),"line":n,"message":msg,"snippet":line.strip()[:180]})
    return {"repository":str(root),"workflow_files":len(files),"findings":findings,"note":"Confirm triggers, permissions, checked-out refs, secrets, and reachable side effects in full job context."}

def md(r):
    out=["# GitHub Actions candidates","",f"Workflows: {r['workflow_files']} · Candidates: {len(r['findings'])}"]
    out += [f"- **{x['severity']}** `{x['rule']}` at `{x['path']}:{x['line']}` — {x['message']}" for x in r["findings"]] or ["No candidates matched."]
    return "\n".join(out+["",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error("repository must be a directory")
    r=scan(root); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
