"""Hash and verify a local custody manifest with SHA-256 via hashlib.
Blood validates chain structure; hashes do not authenticate the actor or prove time.
"""
import argparse, datetime, hashlib, json, pathlib, subprocess, tempfile

def canonical(value):return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def digest(raw):return hashlib.sha256(raw).hexdigest()
def artifact(root,name):
    p=pathlib.Path(root)/name
    if pathlib.PurePath(name).name!=name or name in (".","..") or p.is_symlink() or not p.is_file():raise ValueError("artifact must be a regular file basename")
    if p.stat().st_size>128*1024*1024:raise ValueError("artifact too large")
    h=hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""):h.update(block)
    return h.hexdigest()
def event_hash(e):return digest(canonical({k:v for k,v in e.items() if k!="event_sha256"}))
def build(root,events):
    if not 1<=len(events)<=2048:raise ValueError("event limit")
    rows=[];head=""
    for i,item in enumerate(events,1):
        if set(item)!={"artifact","actor","action","timestamp"}:raise ValueError("invalid event keys")
        if not all(isinstance(v,str) and v.strip() for v in item.values()):raise ValueError("invalid event")
        if datetime.date.fromisoformat(item["timestamp"]).isoformat()!=item["timestamp"]:raise ValueError("invalid date")
        e=dict(item,sequence=i,artifact_sha256=artifact(root,item["artifact"]),previous_sha256=head)
        e["event_sha256"]=event_hash(e);head=e["event_sha256"];rows.append(e)
    return {"events":rows}
def verify(binary,root,manifest,expected_head=None):
    errors=[];events=manifest["events"]
    if not 1<=len(events)<=2048:raise ValueError("event limit")
    for e in events:
        if set(e)!={"artifact","actor","action","timestamp","sequence","artifact_sha256","previous_sha256","event_sha256"}:raise ValueError("invalid event keys")
        if event_hash(e)!=e["event_sha256"]:errors.append(f"event_hash:{e['sequence']}")
        try:
            if artifact(root,e["artifact"])!=e["artifact_sha256"]:errors.append(f"artifact_hash:{e['sequence']}")
        except (OSError,ValueError):errors.append(f"artifact_missing:{e['sequence']}")
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)/"input.json";p.write_bytes(canonical(manifest))
        report=json.loads(subprocess.check_output([binary,"pro",str(p)],timeout=30))
    if report["status"]!="structurally_linked_hashes_unverified":errors.extend(report["problems"])
    if expected_head is not None and report["head"]!=expected_head:errors.append("external_head_mismatch")
    return {"status":"hashes_match" if not errors else "invalid","external_head_checked":expected_head is not None,"errors":errors,"head":report["head"]}
def main():
    p=argparse.ArgumentParser();s=p.add_subparsers(dest="cmd",required=True)
    c=s.add_parser("build");c.add_argument("root");c.add_argument("events");c.add_argument("output")
    c=s.add_parser("verify");c.add_argument("binary");c.add_argument("root");c.add_argument("manifest");c.add_argument("--expected-head")
    a=p.parse_args()
    if a.cmd=="build":
        m=build(a.root,json.loads(pathlib.Path(a.events).read_text()))
        with open(a.output,"xb") as f:f.write(canonical(m))
        print(m["events"][-1]["event_sha256"])
    else:
        r=verify(a.binary,a.root,json.loads(pathlib.Path(a.manifest).read_text()),a.expected_head)
        print(json.dumps(r))
        if r["status"]!="hashes_match":raise SystemExit(1)
if __name__=="__main__":main()
