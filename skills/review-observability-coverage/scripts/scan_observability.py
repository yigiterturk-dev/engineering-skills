#!/usr/bin/env python3
"""Inventory static observability signals and potentially sensitive logs."""
import argparse, json, re
from pathlib import Path

SKIP={".git","node_modules","dist","build",".next","vendor"}; EXT={".ts",".tsx",".js",".jsx",".py",".go",".rs",".yml",".yaml"}
PATTERNS={"logs":r"\b(console\.(log|error|warn)|logger\.|logging\.|log\.(Info|Error|Warn))","metrics":r"\b(metric|counter|histogram|gauge|prometheus)\b","traces":r"\b(trace|tracer|span|opentelemetry)\b","health":r"\b(healthz|readyz|liveness|readiness|/health)\b","errors":r"\b(Sentry|captureException|error[_ -]?report)\b"}

def scan(root):
    counts={k:0 for k in PATTERNS}; examples={k:[] for k in PATTERNS}; sensitive=[]; scanned=0
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in EXT or any(x in SKIP for x in p.parts): continue
        scanned+=1; rel=p.relative_to(root).as_posix()
        for n,line in enumerate(p.read_text(errors="replace").splitlines(),1):
            for key,pat in PATTERNS.items():
                if re.search(pat,line,re.I): counts[key]+=1; examples[key]=(examples[key]+[f"{rel}:{n}"])[:5]
            if re.search(PATTERNS["logs"],line,re.I) and re.search(r"password|token|authorization|cookie|secret",line,re.I): sensitive.append({"path":rel,"line":n,"snippet":line.strip()[:160]})
    return {"repository":str(root),"files_scanned":scanned,"signal_counts":counts,"examples":examples,"sensitive_log_candidates":sensitive,"note":"Static presence cannot prove useful dashboards, alert delivery, correlation, retention, or operator response."}

def md(r):
    out=["# Observability inventory","",f"Scanned {r['files_scanned']} files.","","| Signal | Matches | Examples |","| --- | ---: | --- |"]
    for k,v in r["signal_counts"].items(): out.append(f"| {k} | {v} | {', '.join(r['examples'][k]) or '—'} |")
    out += ["",f"Sensitive log candidates: {len(r['sensitive_log_candidates'])}","",f"> {r['note']}"]
    return "\n".join(out)

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error("repository must be a directory")
    r=scan(root); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
