import pathlib,sys,tempfile,copy
from custody import build,verify
b=str(pathlib.Path(sys.argv[1]).resolve())
with tempfile.TemporaryDirectory() as t:
    p=pathlib.Path(t);a=p/"evidence.txt";a.write_text("Synthetic exhibit")
    events=[dict(artifact="evidence.txt",actor="A",action="collect",timestamp="2026-01-01"),dict(artifact="evidence.txt",actor="B",action="transfer",timestamp="2026-01-02")]
    m=build(p,events);head=m["events"][-1]["event_sha256"]
    assert verify(b,p,m,head)["status"]=="hashes_match"
    modified=copy.deepcopy(m);modified["events"][0]["actor"]="C"
    assert verify(b,p,modified,head)["status"]=="invalid"
    assert verify(b,p,m,"a"*64)["status"]=="invalid"
    a.write_text("tampered")
    assert verify(b,p,m,head)["status"]=="invalid"
print("Custody file and event digest checks, external head and tampering passed")
