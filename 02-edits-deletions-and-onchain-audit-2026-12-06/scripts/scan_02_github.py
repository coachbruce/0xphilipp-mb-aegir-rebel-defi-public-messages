#!/usr/bin/env python3
import glob
import hashlib
import json
import os
import subprocess
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(BASE_DIR, "scrub-scan-2026-12-06", "surface_02_github")
os.makedirs(OUT_DIR, exist_ok=True)

HEADERS = {"User-Agent": "forensic-scrub-scan/1.0", "Accept": "application/vnd.github+json"}

def gh_api(path):
    url = f"https://api.github.com/{path.lstrip('/')}"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read()
            return resp.status, raw, json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as e:
        raw = e.read()
        return e.code, raw, None
    except Exception as e:
        return -1, str(e).encode("utf-8"), None

def git_ls_remote(owner, repo):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    url = f"https://github.com/{owner}/{repo}.git"
    p = subprocess.run(["git", "ls-remote", url], capture_output=True, text=True, env=env, timeout=25)
    if p.returncode != 0:
        return False, p.stderr.strip(), {}
    refs = {}
    for line in p.stdout.splitlines():
        parts = line.strip().split("\t")
        if len(parts) == 2:
            sha, ref = parts
            refs[ref] = sha
    return True, "", refs

def bundle_heads(bundle_path):
    p = subprocess.run(["git", "bundle", "list-heads", bundle_path], capture_output=True, text=True, timeout=25)
    refs = {}
    for line in p.stdout.splitlines():
        parts = line.strip().split(" ", 1)
        if len(parts) == 2:
            sha, ref = parts
            refs[ref] = sha
    return refs

def http_head(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, resp.geturl()
    except urllib.error.HTTPError as e:
        return e.code, url
    except Exception as e:
        return -1, str(e)

scan_utc = datetime.now(timezone.utc).isoformat()
report = {
    "scan_utc": scan_utc,
    "accounts_and_orgs": {},
    "mirrored_repos": [],
    "boostdao_repos": [],
    "upstream_prs": [],
    "new_live_repos_not_in_bundles": [],
}

# 1. Check organizations / user accounts via API (economical: 1 call per account + 1 call for repos list)
accounts = ["erisprotocol", "phoenix-directive", "boostdao", "boost-dao", "0xPhilipp", "credafinance", "kryptix-app"]
live_repos_by_owner = {}
for acc in accounts:
    st, raw, udata = gh_api(f"users/{acc}")
    with open(os.path.join(OUT_DIR, f"api_user_{acc}.json"), "wb") as f:
        f.write(raw)
    acc_info = {"status": st}
    if st == 200 and udata:
        acc_info.update({
            "login": udata.get("login"),
            "type": udata.get("type"),
            "name": udata.get("name"),
            "bio": udata.get("bio"),
            "blog": udata.get("blog"),
            "public_repos": udata.get("public_repos"),
            "updated_at": udata.get("updated_at"),
        })
        rst, rraw, rdata = gh_api(f"users/{acc}/repos?per_page=100&type=all")
        with open(os.path.join(OUT_DIR, f"api_repos_{acc}.json"), "wb") as f:
            f.write(rraw)
        if rst == 200 and isinstance(rdata, list):
            live_repos_by_owner[acc.lower()] = {r["name"].lower(): r for r in rdata}
            acc_info["live_repo_names"] = [r["name"] for r in rdata]
    report["accounts_and_orgs"][acc] = acc_info
    time.sleep(0.3)

# 2. Check every bundle in 08/04-github-repo-mirrors
bundle_dir = os.path.join(BASE_DIR, "08-forensic-evidence-vault-2026-12-02/04-github-repo-mirrors")
archived_fullnames = set()
for bp in sorted(glob.glob(os.path.join(bundle_dir, "*.bundle"))):
    fn = os.path.basename(bp)[:-len(".bundle")]
    owner, repo = fn.split("__", 1)
    archived_fullnames.add(f"{owner.lower()}/{repo.lower()}")
    b_refs = bundle_heads(bp)
    ok, err, l_refs = git_ls_remote(owner, repo)
    live_meta = live_repos_by_owner.get(owner.lower(), {}).get(repo.lower())

    entry = {
        "full_name": f"{owner}/{repo}",
        "bundle_file": os.path.basename(bp),
        "baseline_head": b_refs.get("HEAD"),
        "baseline_ref_count": len(b_refs),
        "live_accessible": ok,
    }
    if not ok:
        hst, hurl = http_head(f"https://github.com/{owner}/{repo}")
        entry["classification"] = "DELETED / PRIVATIZED / 404"
        entry["http_status"] = hst
        entry["git_error"] = err
    else:
        entry["live_head"] = l_refs.get("HEAD")
        entry["live_ref_count"] = len(l_refs)
        if live_meta:
            entry["archived"] = live_meta.get("archived")
            entry["default_branch"] = live_meta.get("default_branch")
            entry["pushed_at"] = live_meta.get("pushed_at")
            entry["updated_at"] = live_meta.get("updated_at")
            entry["description"] = live_meta.get("description")
            entry["visibility"] = live_meta.get("visibility")
        # Compare refs
        deleted_refs = []
        changed_refs = []
        added_refs = []
        # Filter out refs/pull/* from noisy comparison, focus on heads & tags & HEAD
        for ref, bsha in b_refs.items():
            if ref.startswith("refs/pull/"):
                continue
            if ref not in l_refs:
                deleted_refs.append({"ref": ref, "baseline_sha": bsha})
            elif l_refs[ref] != bsha:
                changed_refs.append({"ref": ref, "baseline_sha": bsha, "live_sha": l_refs[ref]})
        for ref, lsha in l_refs.items():
            if ref.startswith("refs/pull/"):
                continue
            if ref not in b_refs:
                added_refs.append({"ref": ref, "live_sha": lsha})
        entry["deleted_refs"] = deleted_refs
        entry["changed_refs"] = changed_refs
        entry["added_refs"] = added_refs
        # If changed_refs exist, check compare API for force-push vs fast-forward!
        if changed_refs:
            for cr in changed_refs:
                if cr["ref"].startswith("refs/heads/") or cr["ref"] == "HEAD":
                    cst, craw, cdata = gh_api(f"repos/{owner}/{repo}/compare/{cr['baseline_sha']}...{cr['live_sha']}")
                    if cst == 200 and cdata:
                        cr["compare_status"] = cdata.get("status")  # ahead, behind, diverged, identical
                        cr["ahead_by"] = cdata.get("ahead_by")
                        cr["behind_by"] = cdata.get("behind_by")
                        cr["commits"] = [{"sha": c["sha"], "date": c["commit"]["committer"]["date"], "author": c["commit"]["author"]["name"], "msg": c["commit"]["message"].splitlines()[0]} for c in cdata.get("commits", [])[:10]]
                    else:
                        cr["compare_http_status"] = cst
                        # Check if baseline commit still exists at all!
                        bst, _, _ = gh_api(f"repos/{owner}/{repo}/commits/{cr['baseline_sha']}")
                        cr["baseline_commit_still_reachable"] = (bst == 200)
                    time.sleep(0.25)
        if deleted_refs or changed_refs or added_refs:
            entry["classification"] = "EDITED"
        else:
            entry["classification"] = "UNCHANGED"
    report["mirrored_repos"].append(entry)

# 3. Check boostdao repos against 10/github/ baselines
b_gh_dir = os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/github")
with open(os.path.join(b_gh_dir, "repos_boostdao.json")) as f:
    b_repos = json.load(f)

branch_baselines = {
    ("boostdao", "astroport-token-lists", "refs/heads/add-fuel-terra"): "branch_boostdao_astroport-token-lists_add-fuel-terra.json",
    ("boostdao", "astroport-token-lists", "refs/heads/update-fuel"): "branch_boostdao_astroport-token-lists_update-fuel.json",
    ("boostdao", "chain-registry", "refs/heads/add-fuel"): "branch_boostdao_chain-registry_add-fuel.json",
}

for r in b_repos:
    owner, repo = r["full_name"].split("/")
    archived_fullnames.add(r["full_name"].lower())
    ok, err, l_refs = git_ls_remote(owner, repo)
    live_meta = live_repos_by_owner.get(owner.lower(), {}).get(repo.lower())
    entry = {
        "full_name": r["full_name"],
        "baseline_pushed_at": r.get("pushed_at"),
        "baseline_updated_at": r.get("updated_at"),
        "live_accessible": ok,
        "live_pushed_at": live_meta.get("pushed_at") if live_meta else None,
        "live_updated_at": live_meta.get("updated_at") if live_meta else None,
        "live_refs": l_refs,
        "branch_checks": [],
    }
    if not ok:
        entry["classification"] = "DELETED / PRIVATIZED / 404"
        entry["git_error"] = err
    else:
        changed = False
        for (bo, br, bref), bfile in branch_baselines.items():
            if bo == owner and br == repo:
                with open(os.path.join(b_gh_dir, bfile)) as f:
                    bdata = json.load(f)
                bsha = bdata.get("sha") or bdata.get("commit", {}).get("sha")
                lsha = l_refs.get(bref)
                if lsha != bsha:
                    changed = True
                entry["branch_checks"].append({"ref": bref, "baseline_sha": bsha, "live_sha": lsha, "match": lsha == bsha})
        if live_meta and live_meta.get("pushed_at") != r.get("pushed_at"):
            changed = True
        entry["classification"] = "EDITED" if changed else "UNCHANGED"
    report["boostdao_repos"].append(entry)

# 4. Find any live repos in tracked orgs NOT in bundles
for owner, rmap in live_repos_by_owner.items():
    for rname, rdata in rmap.items():
        if f"{owner}/{rname}" not in archived_fullnames:
            report["new_live_repos_not_in_bundles"].append({
                "full_name": rdata["full_name"],
                "created_at": rdata.get("created_at"),
                "pushed_at": rdata.get("pushed_at"),
                "archived": rdata.get("archived"),
                "description": rdata.get("description"),
            })

# 5. Check upstream PRs & commit
pr_checks = [
    ("astroport-fi/astroport-token-lists", 509, "pr_astroport_509.json"),
    ("astroport-fi/astroport-token-lists", 530, "pr_astroport_530.json"),
    ("astroport-fi/astroport-token-lists", 570, "pr_astroport_570.json"),
    ("cosmos/chain-registry", 5711, "pr_chainreg_5711.json"),
]
for repo_full, pr_num, bfile in pr_checks:
    with open(os.path.join(b_gh_dir, bfile)) as f:
        bpr = json.load(f)
    st, raw, lpr = gh_api(f"repos/{repo_full}/pulls/{pr_num}")
    with open(os.path.join(OUT_DIR, f"live_pr_{repo_full.replace('/', '_')}_{pr_num}.json"), "wb") as f:
        f.write(raw)
    if st != 200 or not lpr:
        report["upstream_prs"].append({"pr": f"{repo_full}#{pr_num}", "classification": "DELETED / PRIVATIZED / 404", "http_status": st})
    else:
        diffs = {}
        for k in ["title", "body", "state", "merged", "updated_at", "comments", "commits"]:
            if bpr.get(k) != lpr.get(k):
                diffs[k] = {"before": bpr.get(k), "after": lpr.get(k)}
        if bpr.get("head", {}).get("sha") != lpr.get("head", {}).get("sha"):
            diffs["head.sha"] = {"before": bpr.get("head", {}).get("sha"), "after": lpr.get("head", {}).get("sha")}
        report["upstream_prs"].append({
            "pr": f"{repo_full}#{pr_num}",
            "classification": "EDITED" if diffs else "UNCHANGED",
            "diffs": diffs,
            "sha256": hashlib.sha256(raw).hexdigest(),
        })
    time.sleep(0.25)

# Also check upstream commit a923d66a
st, raw, cdata = gh_api("repos/astroport-fi/astroport-token-lists/commits/a923d66a55f2341b25f1cc5f14b3413cfef4b8e7")
if st != 200:
    # check with short sha from baseline file
    with open(os.path.join(b_gh_dir, "upstream_astroport_commit_a923d66a.json")) as f:
        bc = json.load(f)
    st, raw, cdata = gh_api(f"repos/astroport-fi/astroport-token-lists/commits/{bc['sha']}")
report["upstream_commit_a923d66a"] = {"http_status": st, "sha": cdata.get("sha") if cdata else None}

# 6. Also check historically vanished ERIS repos
report["historically_vanished_repos"] = []
for full in ["erisprotocol/contracts-terra-classic", "erisprotocol/contracts-ve3", "erisprotocol/contracts-tokenfactory"]:
    o, r = full.split("/")
    ok, err, _ = git_ls_remote(o, r)
    hst, _ = http_head(f"https://github.com/{full}")
    report["historically_vanished_repos"].append({
        "full_name": full,
        "live_accessible": ok,
        "http_status": hst,
        "classification": "LIVE_200" if ok else "DELETED / PRIVATIZED / 404",
    })

with open(os.path.join(OUT_DIR, "github_scan_summary.json"), "w") as f:
    json.dump(report, f, indent=2)

print(f"=== SURFACE 2 GITHUB SCAN COMPLETE ({scan_utc}) ===")
for acc, info in report["accounts_and_orgs"].items():
    print(f"  [ACCOUNT] {acc}: status={info['status']} public_repos={info.get('public_repos')} updated={info.get('updated_at')}")
deleted = [r for r in report["mirrored_repos"] if r["classification"] != "UNCHANGED"]
print(f"Mirrored repos checked: {len(report['mirrored_repos'])}, non-UNCHANGED: {len(deleted)}")
for r in deleted:
    print(f"  [REPO {r['classification']}] {r['full_name']} http={r.get('http_status')} changed={len(r.get('changed_refs', []))} deleted={len(r.get('deleted_refs', []))} added={len(r.get('added_refs', []))}")
for r in report["boostdao_repos"]:
    print(f"  [BOOSTDAO {r['classification']}] {r['full_name']} pushed={r.get('live_pushed_at')}")
for pr in report["upstream_prs"]:
    print(f"  [PR {pr['classification']}] {pr['pr']} diffs={list(pr.get('diffs', {}).keys())}")
print(f"New live repos not in Dec 2 bundles: {len(report['new_live_repos_not_in_bundles'])}")
for nr in report["new_live_repos_not_in_bundles"]:
    print(f"  [EXTRA LIVE REPO] {nr['full_name']} created={nr['created_at']} pushed={nr['pushed_at']}")
