#!/usr/bin/env python3
import difflib
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(BASE_DIR, "scrub-scan-2026-12-06", "surface_03_web")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(os.path.join(OUT_DIR, "captures"), exist_ok=True)
os.makedirs(os.path.join(OUT_DIR, "diffs"), exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

def fetch(url, timeout=20, method="GET", data=None, extra_headers=None):
    hdrs = dict(HEADERS)
    if extra_headers:
        hdrs.update(extra_headers)
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read()
            return resp.status, resp.geturl(), dict(resp.headers), body, None
    except urllib.error.HTTPError as e:
        body = e.read()
        return e.code, e.geturl(), dict(e.headers), body, f"HTTP {e.code}"
    except Exception as e:
        return None, url, {}, b"", str(e)

def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()

def safe_name(url):
    return re.sub(r"[^a-zA-Z0-9._-]+", "_", url.replace("https://", "").replace("http://", ""))[:120]

scan_utc = datetime.now(timezone.utc).isoformat()
report = {
    "scan_utc": scan_utc,
    "manifest_urls": [],
    "extra_urls": [],
    "js_bundle_checks": [],
    "graphql_check": {},
}

# 1. Diff all web items from 08/web_capture_manifest.json
vault_dir = os.path.join(BASE_DIR, "08-forensic-evidence-vault-2026-12-02")
with open(os.path.join(vault_dir, "web_capture_manifest.json")) as f:
    wcm = json.load(f)

seen_urls = set()
for it in wcm["items"]:
    if it.get("category") != "web":
        continue
    url = it["requested_url"]
    if url in seen_urls:
        continue
    seen_urls.add(url)
    b_status = it.get("status")
    b_sha = it.get("sha256")
    b_final = it.get("final_url")
    b_file = os.path.join(vault_dir, it["saved_file"]) if it.get("saved_file") else None

    l_status, l_final, l_hdrs, l_body, l_err = fetch(url)
    l_sha = sha256_bytes(l_body) if l_body is not None else None
    out_file = os.path.join(OUT_DIR, "captures", safe_name(url))
    if l_body:
        with open(out_file, "wb") as f:
            f.write(l_body)

    rec = {
        "url": url,
        "baseline_status": b_status,
        "baseline_final_url": b_final,
        "baseline_sha256": b_sha,
        "baseline_size": it.get("size_bytes"),
        "live_status": l_status,
        "live_final_url": l_final,
        "live_sha256": l_sha,
        "live_size": len(l_body),
        "live_last_modified": l_hdrs.get("Last-Modified") or l_hdrs.get("last-modified"),
        "live_etag": l_hdrs.get("ETag") or l_hdrs.get("etag"),
        "error": l_err,
    }

    if b_status is None and l_status is None:
        rec["classification"] = "UNCHANGED"
        rec["note"] = "Offline/unreachable at both Dec 2 baseline and live"
    elif b_status == 200 and (l_status is None or l_status >= 400):
        rec["classification"] = "DELETED / PRIVATIZED / 404" if l_status in (404, 410, 403) else "UNCHECKABLE / BLOCKED"
    elif b_status == l_status and b_sha == l_sha and b_final == l_final:
        rec["classification"] = "UNCHANGED"
    elif b_status == 404 and l_status == 404:
        rec["classification"] = "UNCHANGED"
        rec["note"] = "404 at both baseline and live"
    else:
        rec["classification"] = "EDITED"
        # Save unified diff if text-like and not huge
        if b_file and os.path.exists(b_file) and len(l_body) < 500000:
            try:
                b_txt = open(b_file, "r", errors="replace").read().splitlines()
                l_txt = l_body.decode("utf-8", errors="replace").splitlines()
                diff_lines = list(difflib.unified_diff(b_txt, l_txt, fromfile="baseline_2026-12-02", tofile="live_2026-12-06", lineterm=""))
                rec["diff_line_count"] = len(diff_lines)
                if diff_lines:
                    diff_path = os.path.join(OUT_DIR, "diffs", safe_name(url) + ".diff")
                    with open(diff_path, "w") as df:
                        df.write("\n".join(diff_lines[:2000]))
                    rec["diff_file"] = os.path.relpath(diff_path, BASE_DIR)
                    rec["diff_preview"] = "\n".join(diff_lines[:40])
            except Exception as e:
                rec["diff_error"] = str(e)
    report["manifest_urls"].append(rec)
    time.sleep(0.15)

# 2. Check additional target URLs (BoostDAO, Ignite, Estima, migrate-usdc, insight, votion, phoenix docs/subdomains)
boost_dir = os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/www.boostdao.io")
extra_targets = [
    ("https://www.boostdao.io/", os.path.join(boost_dir, "index.html")),
    ("https://boostdao.io/", None),
    ("https://www.boostdao.io/ignite/permissionless-terra", os.path.join(boost_dir, "ignite_permissionless-terra")),
    ("https://www.boostdao.io/legal", os.path.join(boost_dir, "legal")),
    ("https://www.boostdao.io/terms", os.path.join(boost_dir, "terms")),
    ("https://www.boostdao.io/privacy", os.path.join(boost_dir, "privacy")),
    ("https://www.boostdao.io/assets/index-CoqQNJiF.js", os.path.join(boost_dir, "assets_index-CoqQNJiF.js")),
    ("https://www.boostdao.io/assets/vendor-Cxj-z9Ur.js", os.path.join(boost_dir, "assets_vendor-Cxj-z9Ur.js")),
    ("https://votion.money/", os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/votion.money/index.html")),
    ("https://votion.money/legal", None),
    ("https://votion.money/assets/index-BshN2yU6.js", os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/cross_site_bundles/index-BshN2yU6.js")),
    ("https://dao.phoenix.money/assets/index-9KuqgnJP.js", os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/cross_site_bundles/index-9KuqgnJP.js")),
    ("https://creda.finance/assets/index-D7VjX9DS.js", os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/cross_site_bundles/index-D7VjX9DS.js")),
    ("https://www.erisprotocol.com/868.de6917d6e77218ad.js", None),
    ("https://migrate-usdc.phoenix.money/", None),
    ("https://insight.phoenix.money/", None),
    ("https://phoenix.money/delegation-program", None),
    ("https://docs.phoenix.money/", None),
    ("https://docs.creda.finance/", None),
    ("https://docs.creda.finance/concepts/take-rate", None),
    ("https://docs.creda.finance/developers/graphql-api", None),
    ("https://estima.finance/", None),
    ("https://estima.app/", None),
    ("https://estima.money/", None),
    ("https://app.estima.finance/", None),
    ("https://nft.boostdao.io/", None),
    ("https://phoenix-lcd.boostdao.io/cosmos/base/tendermint/v1beta1/node_info", None),
    ("https://phoenix-rpc.boostdao.io/status", None),
    ("https://phoenix-lcd.erisprotocol.com/cosmos/base/tendermint/v1beta1/node_info", None),
    ("https://phoenix-rpc.erisprotocol.com/status", None),
    ("https://api.creda.finance/graphql", None),
]

for url, bfile in extra_targets:
    b_sha = None
    b_size = None
    if bfile and os.path.exists(bfile):
        with open(bfile, "rb") as f:
            bb = f.read()
        b_sha = sha256_bytes(bb)
        b_size = len(bb)
    l_status, l_final, l_hdrs, l_body, l_err = fetch(url)
    l_sha = sha256_bytes(l_body) if l_body else None
    if l_body and len(l_body) < 2500000:
        with open(os.path.join(OUT_DIR, "captures", "extra_" + safe_name(url)), "wb") as f:
            f.write(l_body)
    rec = {
        "url": url,
        "baseline_file": os.path.relpath(bfile, BASE_DIR) if bfile else None,
        "baseline_sha256": b_sha,
        "baseline_size": b_size,
        "live_status": l_status,
        "live_final_url": l_final,
        "live_sha256": l_sha,
        "live_size": len(l_body),
        "live_last_modified": l_hdrs.get("Last-Modified") or l_hdrs.get("last-modified"),
        "live_etag": l_hdrs.get("ETag") or l_hdrs.get("etag"),
        "error": l_err,
    }
    if b_sha:
        if l_status == 200 and l_sha == b_sha:
            rec["classification"] = "UNCHANGED"
        elif l_status in (404, 410, 403):
            rec["classification"] = "DELETED / PRIVATIZED / 404"
        elif l_status == 200 and l_sha != b_sha:
            rec["classification"] = "EDITED"
        else:
            rec["classification"] = "UNCHECKABLE / BLOCKED"
    else:
        rec["classification"] = "LIVE_200" if l_status == 200 else (f"HTTP_{l_status}" if l_status else "UNREACHABLE")
    report["extra_urls"].append(rec)
    time.sleep(0.15)

# 3. Extract current live JS bundle scripts referenced in SPA index.html pages
spa_sites = [
    ("www.erisprotocol.com", "https://www.erisprotocol.com/"),
    ("phoenix.money", "https://phoenix.money/"),
    ("dao.phoenix.money", "https://dao.phoenix.money/"),
    ("migrate-usdc.phoenix.money", "https://migrate-usdc.phoenix.money/"),
    ("creda.finance", "https://creda.finance/"),
    ("votion.money", "https://votion.money/"),
    ("www.boostdao.io", "https://www.boostdao.io/"),
    ("kryptix.app", "https://kryptix.app/"),
    ("superbolt.wtf", "https://superbolt.wtf/"),
]
for name, url in spa_sites:
    st, final, hdrs, body, err = fetch(url)
    scripts = []
    if st == 200 and body:
        html = body.decode("utf-8", errors="replace")
        scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', html)
    report["js_bundle_checks"].append({
        "site": name,
        "url": url,
        "status": st,
        "final_url": final,
        "html_sha256": sha256_bytes(body) if body else None,
        "scripts": scripts,
        "error": err,
    })

# 4. Probe api.boostdao.io/graphql (introspection + table count check)
gql_payload = json.dumps({"query": "{ __schema { queryType { fields { name } } } }"}).encode("utf-8")
gst, gfinal, ghdrs, gbody, gerr = fetch(
    "https://api.boostdao.io/graphql",
    method="POST",
    data=gql_payload,
    extra_headers={"Content-Type": "application/json"},
)
with open(os.path.join(OUT_DIR, "live_api_boostdao_graphql_probe.json"), "wb") as f:
    f.write(gbody)
gql_info = {
    "url": "https://api.boostdao.io/graphql",
    "status": gst,
    "error": gerr,
    "sha256": sha256_bytes(gbody) if gbody else None,
    "bytes": len(gbody),
}
if gst == 200:
    try:
        gd = json.loads(gbody.decode("utf-8"))
        fields = [x["name"] for x in gd.get("data", {}).get("__schema", {}).get("queryType", {}).get("fields", [])]
        gql_info["query_fields"] = fields
        gql_info["query_field_count"] = len(fields)
    except Exception as e:
        gql_info["parse_error"] = str(e)
report["graphql_check"] = gql_info

with open(os.path.join(OUT_DIR, "web_scan_summary.json"), "w") as f:
    json.dump(report, f, indent=2)

print(f"=== SURFACE 3 WEB/SPA/API SCAN COMPLETE ({scan_utc}) ===")
changed_m = [x for x in report["manifest_urls"] if x["classification"] != "UNCHANGED"]
print(f"Manifest URLs checked: {len(report['manifest_urls'])}, non-UNCHANGED: {len(changed_m)}")
for x in changed_m:
    print(f"  [MANIFEST {x['classification']}] {x['url']} status={x['baseline_status']}->{x['live_status']} size={x['baseline_size']}->{x['live_size']} diff_lines={x.get('diff_line_count')}")
print("Extra URLs:")
for x in report["extra_urls"]:
    if x["classification"] != "UNCHANGED":
        print(f"  [EXTRA {x['classification']}] {x['url']} status={x['live_status']} final={x['live_final_url']} err={x['error']}")
print("SPA live scripts:")
for s in report["js_bundle_checks"]:
    print(f"  [SPA] {s['site']} status={s['status']} scripts={s['scripts']}")
print("GraphQL api.boostdao.io:", gql_info.get("status"), "fields:", gql_info.get("query_field_count"))
