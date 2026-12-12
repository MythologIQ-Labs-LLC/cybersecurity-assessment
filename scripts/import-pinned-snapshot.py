#!/usr/bin/env python3
"""First import of the explicitly selected public release, fail closed on mismatches."""
import hashlib, json, pathlib, stat, subprocess, tempfile, zipfile
root=pathlib.Path(__file__).resolve().parents[1]
source="38a37861b6c07434d69431b831023cd03216eadb"
base="https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/"
expected={"critical-business-infrastructure-discovery":"45ac72261601eb90be9cb499498928128e06f54b","operational-resilience-and-recovery-feasibility":"700ad72e9b2374304c565b4683cfd5def9bdeb2a","cybersecurity-visibility-baseline-assurance":"4cceedd47a5ab2e235eda8ca0f3e2c8b7affd381","data-protection-architecture-assessment":"0b096848bf1dc00d433f97ca855205483456c049","exposure-and-remediation-evidence-assurance":"8c66d63e342b913ec05c7a60dc2b8a3bfa050d6b","third-party-cybersecurity-dependency-assurance":"a221032613a231b4e3177f01f70d399f8e194e75","cyber-incident-readiness-assessment":"0fdf905001f3c98e3ef936bc99d8e4c709ec9424","agentic-ai-workflow-security-assessment":"b606f4c7995e65d5b322304445a33613de9f8bf0"}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def get(name,dst):
    subprocess.run(["curl","--fail","--location","--silent","--show-error","--connect-timeout","10","--max-time","45",base+name,"-o",str(dst)],check=True)
with tempfile.TemporaryDirectory() as td:
    tmp=pathlib.Path(td)
    manifest=tmp/"manifest.json";get("authored-download-manifest.json",manifest)
    assert sha(manifest)=="009d8d5d06b9435642ac77edb40d7a8d9b096658643f989312d7af1d35611984"
    m=json.loads(manifest.read_text());assert m["source_commit"]==source
    result=[]
    for slug,tree in expected.items():
        matches=[x for x in m["skills"] if x["id"]==slug];assert len(matches)==1
        row=matches[0];assert row["package_tree_sha"]==tree and row["license"]=="MIT"
        assert sum(h["status"]=="PACKAGE_READY" for h in row["hosts"].values())==10
        assert {k for k,h in row["hosts"].items() if h["status"]=="HOLD"}=={"chatgpt","openclaude-other"}
        assert all(h["behavior"]=="NOT_TESTED" for h in row["hosts"].values())
        assert row["canonical"]["asset"]==slug+".zip"
        zpath=tmp/(slug+".zip");get(slug+".zip",zpath);assert sha(zpath)==row["canonical"]["sha256"]
        dest=root/"skills"/slug;assert not dest.exists()
        dest.mkdir(parents=True)
        with zipfile.ZipFile(zpath) as z:
            assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
            for info in z.infolist():
                parts=pathlib.PurePosixPath(info.filename).parts
                assert parts[0]==slug and len(parts)>1 and all(x not in ("..",".","") and "\\" not in x for x in parts)
                mode=info.external_attr>>16
                assert stat.S_ISREG(mode) and mode in (0o100644,0o100755)
                p=dest.joinpath(*parts[1:]);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(info));p.chmod(mode&0o777)
        assert (dest/"SKILL.md").is_file() and (dest/"LICENSE").is_file()
        result.append(row)
        print("Verified and extracted",slug,row["canonical"]["sha256"])
(root/"distribution.json").write_text(json.dumps({"schema_version":1,"upstream_repository":"Knapp-Kevin/skillz","source_commit":source,"manifest_sha256":sha(manifest) if manifest.exists() else "009d8d5d06b9435642ac77edb40d7a8d9b096658643f989312d7af1d35611984","skills":result},indent=2)+"\n")
hosts=list(result[0]["hosts"])
assert all(list(r["hosts"])==hosts for r in result)
lines=["# Host compatibility","","Static packaging results for the eight pinned v1.0.0 packages. No native behavior or effectiveness is established. Use host-specific installation instructions and require separate authorization; this repository does not install anything.","","| Host profile | All eight packages | Behavior |","| --- | --- | --- |"]
for host in hosts:
    statuses={r["hosts"][host]["status"] for r in result};assert len(statuses)==1
    lines.append("| `"+host+"` | "+statuses.pop()+" | NOT_TESTED |")
lines+=["","## Download variants","","Use the canonical ZIP where the manifest names it. Gemini and Microsoft adapter ZIPs are listed per skill and host in [distribution.json](../distribution.json); resolve their asset names relative to the [pinned release](https://github.com/Knapp-Kevin/skillz/releases/tag/authored-38a37861b6c07434d69431b831023cd03216eadb). Holds have no downloadable adapter. Do not infer support for an unassessed host.","","All eight source packages are standalone; no common runtime or mandatory execution sequence is asserted."]
(root/"docs/compatibility.md").write_text("\n".join(lines)+"\n")
