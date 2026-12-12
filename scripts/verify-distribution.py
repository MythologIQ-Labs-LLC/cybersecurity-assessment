#!/usr/bin/env python3
"""Verify exact mirrored package trees and working-tree bytes; no network or execution of skill content."""
import json, pathlib, subprocess, hashlib, sys
root=pathlib.Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(["git","-C",str(root),*args])
def require(condition, message):
    if not condition:
        raise SystemExit(message)
d=json.loads((root/"distribution.json").read_text())
rows=d["skills"]
require(len(rows)==8 and len({r["id"] for r in rows})==8,"invalid cohort")
require({p.name for p in (root/"skills").iterdir() if p.is_dir()}=={r["id"] for r in rows},"package inventory mismatch")
for r in rows:
    slug=r["id"]
    p="skills/"+slug
    require(git("rev-parse","HEAD:"+p).decode().strip()==r["package_tree_sha"],"tree mismatch: "+slug)
    require(git("rev-parse","HEAD:"+p+"/SKILL.md").decode().strip()==r["skill_blob_sha"],"entry mismatch: "+slug)
    records=git("ls-tree","-rz","HEAD",p).split(b"\0")
    expected=set()
    for record in records:
        if not record: continue
        header,name=record.split(b"\t",1)
        mode,kind,blob=header.decode().split()
        rel=name.decode()
        f=root/rel
        require(kind=="blob" and mode in ("100644","100755") and f.is_file() and not f.is_symlink(),"invalid member: "+rel)
        data=f.read_bytes()
        require(hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==blob,"working bytes mismatch: "+rel)
        expected.add(rel)
    actual={f.relative_to(root).as_posix() for f in (root/p).rglob("*") if f.is_file() or f.is_symlink()}
    require(actual==expected,"unexpected or missing member: "+slug)
    require("MIT License" in (root/p/"LICENSE").read_text(),"license missing: "+slug)
    print("EXACT",slug,len(expected),r["package_tree_sha"])
for a in json.loads((root/"assets/artwork.json").read_text())["assets"]:
    p=root/a["path"]
    require(hashlib.sha256(p.read_bytes()).hexdigest()==a["sha256"],"artwork mismatch: "+str(p))
require((root/"assets/social-preview.jpg").stat().st_size<1000000,"social image too large")
print("PASS: 8 exact packages; artwork hashes match; social preview below 1000000 bytes")
