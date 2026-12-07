#!/usr/bin/env python3
import glob
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(BASE_DIR, "scrub-scan-2026-12-06", "surface_01_forum")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(os.path.join(OUT_DIR, "live_topics"), exist_ok=True)
os.makedirs(os.path.join(OUT_DIR, "revisions"), exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; forensic-scrub-scan/1.0)", "Accept": "application/json"}

def fetch_json(url, retries=3):
    for attempt in range(retries):
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                raw = resp.read()
                return resp.status, raw, json.loads(raw.decode("utf-8"))
        except urllib.error.HTTPError as e:
            raw = e.read()
            if e.code == 429 and attempt < retries - 1:
                time.sleep(2.5 * (attempt + 1))
                continue
            return e.code, raw, None
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(1.5)
                continue
            return -1, str(e).encode("utf-8"), None

def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()

# 1. Load all local baselines
# Priority: keep BOTH Dec 2 baseline AND Dec 6 baseline so we see changes across either window
dec2_dir = os.path.join(BASE_DIR, "08-forensic-evidence-vault-2026-12-02/08-philipp-complete-forum-and-proposals-since-2022/02-discourse-forum-phoenix-money-2025-2026")
dec2_api_dir = os.path.join(BASE_DIR, "08-forensic-evidence-vault-2026-12-02/03-discourse-forum-api")
dec6_dir = os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/proposals_and_txs/forum_and_docs")
dec6_forum_dir = os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/forum")

baselines = {}  # tid -> {"dec2": obj, "dec6": obj}

for p in sorted(glob.glob(os.path.join(dec2_dir, "topic_*.json"))):
    m = re.search(r"topic_(\d+)\.json$", p)
    if m:
        tid = int(m.group(1))
        with open(p) as f:
            baselines.setdefault(tid, {})["dec2"] = json.load(f)

for p in sorted(glob.glob(os.path.join(dec2_api_dir, "t_*.json"))):
    m = re.search(r"t_(\d+)\.json", p)
    if m:
        tid = int(m.group(1))
        if "dec2" not in baselines.get(tid, {}):
            with open(p) as f:
                baselines.setdefault(tid, {})["dec2"] = json.load(f)

for p in sorted(glob.glob(os.path.join(dec6_dir, "forum_topic_*.json"))):
    m = re.search(r"forum_topic_(\d+)\.json$", p)
    if m:
        tid = int(m.group(1))
        with open(p) as f:
            baselines.setdefault(tid, {})["dec6"] = json.load(f)

for p in sorted(glob.glob(os.path.join(dec6_forum_dir, "forum_phoenix_money_t_*.json"))):
    m = re.search(r"t_(\d+)(?:_live)?\.json$", p)
    if m:
        tid = int(m.group(1))
        if "dec6" not in baselines.get(tid, {}):
            with open(p) as f:
                baselines.setdefault(tid, {})["dec6"] = json.load(f)

# 2. Fetch live forum index endpoints
scan_utc = datetime.now(timezone.utc).isoformat()
live_meta = {}
for ep in ["latest.json", "categories.json", "posts.json", "site.json"]:
    st, raw, data = fetch_json(f"https://forum.phoenix.money/{ep}")
    fp = os.path.join(OUT_DIR, f"live_{ep}")
    with open(fp, "wb") as f:
        f.write(raw)
    live_meta[ep] = {"status": st, "sha256": sha256_bytes(raw), "bytes": len(raw)}
    time.sleep(0.25)

with open(os.path.join(OUT_DIR, "live_latest.json")) as f:
    latest_data = json.load(f)

live_topic_ids = set(t["id"] for t in latest_data.get("topic_list", {}).get("topics", []))
all_tids = set(baselines.keys()) | live_topic_ids
max_tid = max(all_tids) if all_tids else 115
# Also check any IDs between 100 and max_tid + 5 to catch unlisted/recent/deleted topics
for tid in range(100, max_tid + 6):
    all_tids.add(tid)

def get_all_posts_live(tid, topic_obj):
    posts_by_id = {}
    for p in topic_obj.get("post_stream", {}).get("posts", []):
        posts_by_id[p["id"]] = p
    stream = topic_obj.get("post_stream", {}).get("stream", [])
    missing = [pid for pid in stream if pid not in posts_by_id]
    # Fetch missing posts in chunks of 20
    for i in range(0, len(missing), 20):
        chunk = missing[i:i+20]
        qs = "&".join(f"post_ids[]={pid}" for pid in chunk)
        st, raw, data = fetch_json(f"https://forum.phoenix.money/t/{tid}/posts.json?{qs}")
        if st == 200 and data:
            for p in data.get("post_stream", {}).get("posts", []):
                posts_by_id[p["id"]] = p
        time.sleep(0.2)
    return posts_by_id, stream

def index_baseline_posts(b_obj):
    posts_by_id = {}
    for p in b_obj.get("post_stream", {}).get("posts", []):
        posts_by_id[p["id"]] = p
    stream = b_obj.get("post_stream", {}).get("stream", [])
    return posts_by_id, stream

results = {
    "scan_utc": scan_utc,
    "index_endpoints": live_meta,
    "topics_checked": len(all_tids),
    "topics_deleted_or_404": [],
    "topics_status_changed": [],
    "topics_new_since_dec2": [],
    "posts_deleted_or_hidden": [],
    "posts_edited_since_baseline": [],
    "all_recent_edits_since_2026_11_20": [],
    "all_posts_version_gt_1": [],
    "topic_summaries": [],
}

for tid in sorted(all_tids):
    st, raw, live_obj = fetch_json(f"https://forum.phoenix.money/t/{tid}.json?track_visit=false")
    time.sleep(0.2)
    b_entry = baselines.get(tid, {})
    has_baseline = bool(b_entry)
    ref_label = "dec2" if "dec2" in b_entry else ("dec6" if "dec6" in b_entry else None)
    b_obj = b_entry.get(ref_label) if ref_label else None

    if st != 200 or not live_obj:
        if has_baseline:
            results["topics_deleted_or_404"].append({
                "topic_id": tid,
                "baseline_source": ref_label,
                "baseline_title": b_obj.get("title"),
                "baseline_posts_count": b_obj.get("posts_count"),
                "live_status": st,
                "live_body_preview": raw[:300].decode("utf-8", errors="replace"),
            })
            results["topic_summaries"].append({
                "topic_id": tid,
                "status": "DELETED / PRIVATIZED / 404",
                "http_status": st,
                "title": b_obj.get("title"),
            })
        continue

    # Save live topic JSON
    live_posts_by_id, live_stream = get_all_posts_live(tid, live_obj)
    # Store full hydrated topic snapshot
    hydrated = dict(live_obj)
    hydrated["_all_posts_hydrated"] = [live_posts_by_id[pid] for pid in live_stream if pid in live_posts_by_id]
    live_path = os.path.join(OUT_DIR, "live_topics", f"topic_{tid:03d}.json")
    live_bytes = json.dumps(hydrated, indent=2).encode("utf-8")
    with open(live_path, "wb") as f:
        f.write(live_bytes)

    if not has_baseline:
        results["topics_new_since_dec2"].append({
            "topic_id": tid,
            "title": live_obj.get("title"),
            "created_at": live_obj.get("created_at"),
            "posts_count": live_obj.get("posts_count"),
            "visible": live_obj.get("visible"),
            "closed": live_obj.get("closed"),
            "archived": live_obj.get("archived"),
            "creator": live_obj.get("details", {}).get("created_by", {}).get("username"),
        })

    topic_diffs = []
    # Compare against EVERY baseline we have (both dec2 and dec6)
    for bname, bo in b_entry.items():
        for field in ["title", "visible", "closed", "archived", "deleted_at", "category_id"]:
            if bo.get(field) != live_obj.get(field):
                topic_diffs.append({
                    "baseline": bname,
                    "field": field,
                    "before": bo.get(field),
                    "after": live_obj.get(field),
                })
        b_posts, b_stream = index_baseline_posts(bo)
        # Check stream removals
        live_stream_set = set(live_stream)
        for pid in b_stream:
            if pid not in live_stream_set:
                bp = b_posts.get(pid, {})
                results["posts_deleted_or_hidden"].append({
                    "topic_id": tid,
                    "topic_title": live_obj.get("title"),
                    "baseline": bname,
                    "post_id": pid,
                    "post_number": bp.get("post_number"),
                    "username": bp.get("username"),
                    "created_at": bp.get("created_at"),
                    "baseline_cooked_preview": (bp.get("cooked") or "")[:400],
                    "reason": "removed_from_post_stream",
                })
        # Compare individual posts present in baseline
        for pid, bp in b_posts.items():
            lp = live_posts_by_id.get(pid)
            if not lp:
                continue
            b_ver = bp.get("version")
            l_ver = lp.get("version")
            b_cooked = bp.get("cooked")
            l_cooked = lp.get("cooked")
            b_del = bp.get("deleted_at")
            l_del = lp.get("deleted_at")
            b_hid = bp.get("hidden")
            l_hid = lp.get("hidden")
            if (b_del != l_del) or (b_hid != l_hid):
                results["posts_deleted_or_hidden"].append({
                    "topic_id": tid,
                    "topic_title": live_obj.get("title"),
                    "baseline": bname,
                    "post_id": pid,
                    "post_number": lp.get("post_number"),
                    "username": lp.get("username"),
                    "deleted_at_before": b_del,
                    "deleted_at_after": l_del,
                    "hidden_before": b_hid,
                    "hidden_after": l_hid,
                    "reason": "deleted_or_hidden_flag_changed",
                })
            if b_ver != l_ver or b_cooked != l_cooked:
                results["posts_edited_since_baseline"].append({
                    "topic_id": tid,
                    "topic_title": live_obj.get("title"),
                    "baseline": bname,
                    "post_id": pid,
                    "post_number": lp.get("post_number"),
                    "username": lp.get("username"),
                    "version_before": b_ver,
                    "version_after": l_ver,
                    "updated_at_before": bp.get("updated_at"),
                    "updated_at_after": lp.get("updated_at"),
                    "cooked_before": b_cooked,
                    "cooked_after": l_cooked,
                })

    if topic_diffs:
        results["topics_status_changed"].append({
            "topic_id": tid,
            "title": live_obj.get("title"),
            "diffs": topic_diffs,
        })

    # Inspect all live posts for version > 1 and recent edits
    for pid in live_stream:
        lp = live_posts_by_id.get(pid)
        if not lp:
            continue
        ver = lp.get("version", 1)
        upd = lp.get("updated_at") or ""
        if ver and ver > 1:
            rec = {
                "topic_id": tid,
                "topic_title": live_obj.get("title"),
                "post_id": pid,
                "post_number": lp.get("post_number"),
                "username": lp.get("username"),
                "version": ver,
                "created_at": lp.get("created_at"),
                "updated_at": upd,
                "edit_reason": lp.get("edit_reason"),
                "can_view_edit_history": lp.get("can_view_edit_history"),
            }
            results["all_posts_version_gt_1"].append(rec)
            # Fetch revisions for recent edits (since 2026-11-20) OR topic 47 post 1 OR any post edited since baseline
            is_edited_since_baseline = any(e["post_id"] == pid for e in results["posts_edited_since_baseline"])
            is_recent = upd >= "2026-11-20"
            is_t47_p1 = (tid == 47 and lp.get("post_number") == 1)
            is_t46 = (tid == 46)
            if is_edited_since_baseline or is_recent or is_t47_p1 or is_t46:
                rev_list = []
                for rv in range(2, ver + 1):
                    rst, rraw, rdata = fetch_json(f"https://forum.phoenix.money/posts/{pid}/revisions/{rv}.json")
                    time.sleep(0.2)
                    rfp = os.path.join(OUT_DIR, "revisions", f"post_{pid}_rev_{rv}.json")
                    with open(rfp, "wb") as rf:
                        rf.write(rraw)
                    if rst == 200 and rdata:
                        rev_list.append({
                            "version": rv,
                            "created_at": rdata.get("created_at"),
                            "username": rdata.get("username"),
                            "edit_reason": rdata.get("edit_reason"),
                            "body_changes_keys": list((rdata.get("body_changes") or {}).keys()),
                            "title_changes": rdata.get("title_changes"),
                            "sha256": sha256_bytes(rraw),
                        })
                    else:
                        rev_list.append({"version": rv, "http_status": rst})
                rec_with_revs = dict(rec)
                rec_with_revs["revisions"] = rev_list
                if is_recent or is_edited_since_baseline or is_t47_p1 or is_t46:
                    results["all_recent_edits_since_2026_11_20"].append(rec_with_revs)

    # Check post number gaps
    pnums = sorted(lp.get("post_number") for lp in live_posts_by_id.values() if lp.get("post_number"))
    highest = live_obj.get("highest_post_number", 0)
    missing_nums = [n for n in range(1, highest + 1) if n not in set(pnums)]
    results["topic_summaries"].append({
        "topic_id": tid,
        "title": live_obj.get("title"),
        "http_status": 200,
        "has_baseline": has_baseline,
        "posts_count": live_obj.get("posts_count"),
        "highest_post_number": highest,
        "missing_post_numbers": missing_nums,
        "visible": live_obj.get("visible"),
        "closed": live_obj.get("closed"),
        "archived": live_obj.get("archived"),
        "sha256": sha256_bytes(live_bytes),
    })

out_summary = os.path.join(OUT_DIR, "forum_scan_summary.json")
with open(out_summary, "w") as f:
    json.dump(results, f, indent=2)

print(f"=== SURFACE 1 FORUM SCAN COMPLETE ({scan_utc}) ===")
print(f"Topics checked: {results['topics_checked']}")
print(f"Topics deleted/404: {len(results['topics_deleted_or_404'])}")
print(f"Topics metadata changed: {len(results['topics_status_changed'])}")
print(f"Topics new since Dec 2: {len(results['topics_new_since_dec2'])}")
print(f"Posts deleted/hidden since baseline: {len(results['posts_deleted_or_hidden'])}")
print(f"Posts edited since baseline: {len(results['posts_edited_since_baseline'])}")
print(f"Total posts version > 1 forum-wide: {len(results['all_posts_version_gt_1'])}")
print(f"Revisions fetched (recent/changed/T47/T46): {len(results['all_recent_edits_since_2026_11_20'])}")
for x in results["topics_deleted_or_404"]:
    print("  [DELETED TOPIC]", x)
for x in results["topics_status_changed"]:
    print("  [CHANGED TOPIC META]", x["topic_id"], x["title"], x["diffs"])
for x in results["posts_deleted_or_hidden"]:
    print("  [DELETED/HIDDEN POST]", x["topic_id"], x["post_id"], x.get("post_number"), x.get("username"), x.get("reason"))
for x in results["posts_edited_since_baseline"]:
    print("  [EDITED POST SINCE BASELINE]", x["topic_id"], x["post_id"], x["post_number"], x["username"], f"v{x['version_before']}->v{x['version_after']}", x["updated_at_after"])
for x in results["topics_new_since_dec2"]:
    print("  [NEW TOPIC]", x["topic_id"], x["created_at"], x["creator"], x["title"])
