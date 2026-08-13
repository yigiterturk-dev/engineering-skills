#!/usr/bin/env python3
"""Extract timestamped lines from sanitized incident notes into a draft timeline."""
import argparse, json, re
from pathlib import Path

TIME=re.compile(r"(?P<time>(?:\d{4}-\d{2}-\d{2}[ T])?\d{1,2}:\d{2}(?::\d{2})?(?:\s?(?:UTC|Z|[+-]\d{2}:?\d{2}))?)",re.I)

def scan(path):
    events=[]; unmatched=0
    for n,line in enumerate(path.read_text(errors="replace").splitlines(),1):
        if not line.strip(): continue
        m=TIME.search(line)
        if m: events.append({"time":m.group("time"),"line":n,"event":line[m.end():].lstrip(" -—:|")[:500]})
        else: unmatched+=1
    return {"source":str(path),"events":events,"unmatched_nonempty_lines":unmatched,"note":"Ordering follows source text. Reconcile dates, timezone, evidence state, and conflicting clocks manually."}

def md(r):
    out=["# Draft incident timeline","","| Time | Source line | Event |","| --- | ---: | --- |"]+[f"| {x['time']} | {x['line']} | {x['event'].replace('|','/')} |" for x in r["events"]]
    return "\n".join(out+["",f"Unmatched non-empty lines: {r['unmatched_nonempty_lines']}","",f"> {r['note']}"])

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("notes_file",type=Path); ap.add_argument("--format",choices=("markdown","json"),default="markdown"); a=ap.parse_args(); path=a.notes_file.resolve()
    if not path.is_file(): ap.error("notes_file must be a file")
    r=scan(path); print(json.dumps(r,indent=2) if a.format=="json" else md(r))
