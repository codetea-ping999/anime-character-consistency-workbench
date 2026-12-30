"""Offline anime-character source catalog and non-executing QA planner."""
from __future__ import annotations
import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys

ROOT=Path(__file__).resolve().parent
IDS={"storydiffusion","liveportrait","anisora","apisr"}
ROLES={"identity","portrait","animation","upscale"}
PROFILES={
    "storyboard":["storydiffusion"],
    "portrait-motion":["storydiffusion","liveportrait"],
    "anime-video":["storydiffusion","anisora"],
    "research-restoration":["apisr"],
}
PURPOSES={"research","personal","commercial"}
SHA=re.compile(r"[0-9a-f]{40}")
REPO=re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")

class InvalidCatalog(ValueError):pass

def need(ok,msg):
    if not ok:raise InvalidCatalog(msg)

def safe_path(p):
    return isinstance(p,str) and bool(p) and not PurePosixPath(p).is_absolute() and all(x not in ("",".","..") and re.fullmatch(r"[A-Za-z0-9_.-]+",x) for x in p.split("/"))

def validate(data):
    need(isinstance(data,dict) and data.get("schema")==1,"invalid schema")
    need(isinstance(data.get("reviewed_at_utc"),str) and data["reviewed_at_utc"].endswith("+00:00"),"missing UTC timestamp")
    items=data.get("items")
    need(isinstance(items,list) and len(items)==4,"expected four records")
    ids=set();repos=set()
    for r in items:
        need(isinstance(r,dict),"invalid record")
        for k in ("id","role","repo","url","license","license_path","branch","commit","readme","purpose_en","purpose_ja","runtime_en","runtime_ja","license_review_en","license_review_ja","verification","commercial_status"):
            need(isinstance(r.get(k),str) and r[k].strip() and not any(ord(c)<32 for c in r[k]),"invalid "+k)
        need(r["id"] in IDS and r["id"] not in ids and r["role"] in ROLES,"invalid identity/role")
        need(REPO.fullmatch(r["repo"]) and r["repo"].lower() not in repos and all(x not in (".","..") for x in r["repo"].split("/")),"invalid repository")
        need(r["url"]=="https://github.com/"+r["repo"],"invalid URL")
        need(SHA.fullmatch(r["commit"]) and safe_path(r["readme"]) and safe_path(r["license_path"]),"invalid pinned reference")
        need(r["verification"]=="metadata-readme-license-only","verification claim invalid")
        need(type(r.get("archived")) is bool,"invalid archive status")
        expected="blocked-unless-separately-licensed" if r["id"]=="apisr" else "requires-component-review"
        need(r["commercial_status"]==expected,"rights state must not be weakened")
        if r["id"]=="apisr":
            need(r["license"]=="NOASSERTION" and "MITNC-1.0" in r["license_review_en"] and "academic-only" in r["license_review_en"],"APISR terms not preserved")
        if r["id"]=="liveportrait":
            need("InsightFace" in r["license_review_en"] and "non-commercial" in r["license_review_en"],"InsightFace terms not preserved")
        rel=r.get("latest_stable_release")
        if rel is not None:
            need(isinstance(rel,dict) and isinstance(rel.get("tag_name"),str) and re.fullmatch(r"[A-Za-z0-9_.-]+",rel["tag_name"]),"invalid release tag")
            need(rel.get("prerelease") is False and isinstance(rel.get("commit"),str) and SHA.fullmatch(rel["commit"]),"invalid release commitment")
            need(rel.get("html_url")==r["url"]+"/releases/tag/"+rel["tag_name"],"invalid release URL")
        ids.add(r["id"]);repos.add(r["repo"].lower())
    need(ids==IDS,"unexpected catalog contents")
    return data

def load():return validate(json.loads((ROOT/"sources.lock.json").read_text(encoding="utf-8")))

def plan(data,profile,purpose="personal",additions=()):
    need(profile in PROFILES,"unknown profile")
    need(purpose in PURPOSES,"unknown purpose")
    names=list(dict.fromkeys(PROFILES[profile]+list(additions)))
    idx={r["id"]:r for r in data["items"]}
    need(all(n in idx for n in names),"unknown component")
    selected=[];notes=["Reference and planning only; no model weights, runtime, licenses or commercial clearance are validated.", "Use synthetic or authorized source/driving material; no uploads or unauthorized voice/likeness. See docs/QA.md."]
    for i in names:
        r=idx[i]
        stage="requires-component-rights-and-runtime-review"
        if i=="apisr":
            stage="link-reference-only" if purpose!="research" else "academic-research-reference-only"
            notes.append("APISR: published weights and samples academic-only, custom code license; no permission inferred from selecting research.")
        if i=="liveportrait" and purpose=="commercial":
            stage="blocked-pending-licensed-detector-replacement"
            notes.append("LivePortrait: the documented InsightFace detector weights are non-commercial research only.")
        if i=="storydiffusion":
            notes.append("StoryDiffusion video checkpoint is marked TODO; use still-image consistency as the initial evaluation.")
        selected.append(dict(id=i,role=r["role"],repo=r["repo"],readme=r["url"]+"/blob/"+r["commit"]+"/"+r["readme"],license_ref=r["url"]+"/blob/"+r["commit"]+"/"+r["license_path"],state=stage,runtime="not-tested",review=r["license_review_en"]))
    if "apisr" in names:notes.append("Restoration does not establish identity correction or temporal coherence.")
    return dict(profile=profile,purpose=purpose,mode="review-only-no-execution",components=selected,notes=notes)

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="command",required=True);s.add_parser("validate");s.add_parser("list")
    a=s.add_parser("plan");a.add_argument("--profile",choices=sorted(PROFILES),required=True);a.add_argument("--purpose",choices=sorted(PURPOSES),default="personal");a.add_argument("--add",action="append",default=[])
    args=p.parse_args(argv)
    try:
        data=load()
        if args.command=="validate":print("PASS: four reviewed source records, metadata and rights notes only.");return 0
        result=data["items"] if args.command=="list" else plan(data,args.profile,args.purpose,args.add)
        print(json.dumps(result,ensure_ascii=False,indent=2));return 0
    except (ValueError,TypeError,KeyError,OSError) as e:
        print("Catalog error:",e,file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
