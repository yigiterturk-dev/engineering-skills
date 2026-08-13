#!/usr/bin/env python3
"""Inventory AI SDK, tool, memory, and side-effect boundary candidates."""
import argparse, json, re
from pathlib import Path

SKIP={".git","node_modules","dist","build",".next","vendor"}; EXT={".ts",".tsx",".js",".jsx",".py"}
RULES=[("ai-sdk",r"\b(OpenAI|Anthropic|GoogleGenerativeAI|generateText|chat\.completions|responses\.create)\b","AI model invocation."),("tool-definition",r"\b(tool|function)[-_ ]?(call|definition|schema)|tools\s*[:=]","Tool-capability definition."),("external-side-effect",r"\b(fetch|axios\.|requests\.|sendEmail|delete|writeFile|exec\(|subprocess\.)","Potential external side effect or egress."),("durable-memory",r"\b(memory|conversation|thread|vector(Store|store)|embedding)\b","Memory or retrieval boundary."),("dangerous-eval",r"\b(eval|exec)\s*\(","Dynamic execution requires strict provenance review.")]

def scan(root):
    findings=[]; files=0
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in EXT or any(x in SKIP for x in p.parts): continue
        files+=1; rel=p.relative_to(root).as_posix()
        for n,line in enumerate(p.read_text(errors="replace").splitlines(),1):
            for rid,pat,msg in RULES:
                if re.search(pat,line,re.I): findings.append({"rule":rid,"path":rel,"line":n,"message":msg,"snippet":line.strip()[:180]})
    return {"repository":str(root),"files_scanned":files,"findings":findings,"note":"Inventory only. Confirm whether untrusted content can influence arguments and what authority or destinations are reachable."}

def md(r):
    out=["# AI boundary inventory","",f"Scanned {r['files_scanned']} files · Candidates: {len(r['findings'])}",""]
    out += [f"- `{x['rule']}` at `{x['path']}:{x['line']}` — {x['message']}" for x in r["findings"]] or ["No candidates matched."]
    return "\n".join(out+["",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("repository",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); root=a.repository.resolve()
    if not root.is_dir(): ap.error("repository must be a directory")
    r=scan(root); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
