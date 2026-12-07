#!/usr/bin/env python3
import glob
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(BASE_DIR, "scrub-scan-2026-12-06", "surface_04_socials")
os.makedirs(OUT_DIR, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            return resp.status, resp.geturl(), raw, None
    except urllib.error.HTTPError as e:
        raw = e.read()
        return e.code, e.geturl(), raw, f"HTTP {e.code}"
    except Exception as e:
        return None, url, b"", str(e)

def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()

def parse_medium_rss(xml_bytes):
    root = ET.fromstring(xml_bytes)
    items = []
    for it in root.findall(".//item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip().split("?")[0]
        guid = (it.findtext("guid") or "").strip()
        pub = (it.findtext("pubDate") or "").strip()
        updated = ""
        content = ""
        for ch in it:
            if ch.tag.endswith("updated"):
                updated = (ch.text or "").strip()
            if ch.tag.endswith("encoded"):
                content = ch.text or ""
        items.append({
            "title": title,
            "link": link,
            "guid": guid,
            "pubDate": pub,
            "updated": updated,
            "content_sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
            "content_len": len(content),
        })
    return items

scan_utc = datetime.now(timezone.utc).isoformat()
report = {
    "scan_utc": scan_utc,
    "medium_feeds": [],
    "telegram_web_previews": [],
    "twitter_profiles": [],
    "twitter_key_tweets": [],
    "cross_chain_forums": [],
    "commonwealth_sample": [],
}

# 1. Medium RSS feeds
med_dir = os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/medium")
for name, url, bfile in [
    ("boost.dao", "https://medium.com/feed/@boost.dao", os.path.join(med_dir, "boost_dao_rss.xml")),
    ("eris_protocol", "https://medium.com/feed/@eris_protocol", os.path.join(med_dir, "eris_protocol_rss_live_2026_12_06.xml")),
]:
    with open(bfile, "rb") as f:
        b_raw = f.read()
    b_items = parse_medium_rss(b_raw)
    st, final, l_raw, err = fetch(url)
    with open(os.path.join(OUT_DIR, f"medium_{name}_rss.xml"), "wb") as f:
        f.write(l_raw)
    entry = {"account": name, "url": url, "status": st, "error": err, "live_sha256": sha256_bytes(l_raw)}
    if st == 200 and l_raw.strip().startswith(b"<"):
        l_items = parse_medium_rss(l_raw)
        b_by_guid = {x["guid"]: x for x in b_items}
        l_by_guid = {x["guid"]: x for x in l_items}
        deleted = [b_by_guid[g] for g in b_by_guid if g not in l_by_guid]
        added = [l_by_guid[g] for g in l_by_guid if g not in b_by_guid]
        edited = []
        for g in b_by_guid:
            if g in l_by_guid:
                bi, li = b_by_guid[g], l_by_guid[g]
                if bi["title"] != li["title"] or bi["content_sha256"] != li["content_sha256"] or bi["updated"] != li["updated"]:
                    edited.append({"guid": g, "before": bi, "after": li})
        entry["baseline_count"] = len(b_items)
        entry["live_count"] = len(l_items)
        entry["deleted"] = deleted
        entry["added"] = added
        entry["edited"] = edited
        entry["classification"] = "DELETED / PRIVATIZED / 404" if deleted else ("EDITED" if (edited or added) else "UNCHANGED")
    else:
        entry["classification"] = "UNCHECKABLE / BLOCKED"
    report["medium_feeds"].append(entry)
    time.sleep(0.3)

# 2. Public Telegram t.me web previews
soc_dir = os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/social")
tg_checks = [
    ("t.me/s/boost_dao", "https://t.me/s/boost_dao", os.path.join(soc_dir, "t_me_s_boost_dao.html")),
    ("t.me/boost_dao", "https://t.me/boost_dao", os.path.join(soc_dir, "t_me_boost_dao.html")),
    ("t.me/boost_intern", "https://t.me/boost_intern", os.path.join(soc_dir, "t_me_boost_intern.html")),
    ("t.me/eris_protocol", "https://t.me/eris_protocol", None),
    ("t.me/Lion_DAO", "https://t.me/Lion_DAO", None),
    ("t.me/PhoenixDirective", "https://t.me/PhoenixDirective", None),
    ("t.me/TerraNetworkLobby", "https://t.me/TerraNetworkLobby", None),
]
def extract_tg_meta(html):
    title = re.findall(r'<meta property="og:title" content="([^"]*)"', html)
    desc = re.findall(r'<meta property="og:description" content="([^"]*)"', html)
    posts = re.findall(r'data-post="([^"]+)"', html)
    return {"og_title": title[0] if title else None, "og_description": desc[0] if desc else None, "post_ids": posts}

for label, url, bfile in tg_checks:
    st, final, raw, err = fetch(url)
    with open(os.path.join(OUT_DIR, f"tg_{label.replace('/', '_')}.html"), "wb") as f:
        f.write(raw)
    l_meta = extract_tg_meta(raw.decode("utf-8", errors="replace")) if raw else {}
    rec = {"label": label, "url": url, "status": st, "live_meta": l_meta, "sha256": sha256_bytes(raw), "error": err}
    if bfile and os.path.exists(bfile):
        b_html = open(bfile, "r", errors="replace").read()
        b_meta = extract_tg_meta(b_html)
        rec["baseline_meta"] = b_meta
        removed_posts = [p for p in b_meta["post_ids"] if p not in set(l_meta.get("post_ids", []))]
        added_posts = [p for p in l_meta.get("post_ids", []) if p not in set(b_meta["post_ids"])]
        rec["removed_posts"] = removed_posts
        rec["added_posts"] = added_posts
        if st != 200:
            rec["classification"] = "DELETED / PRIVATIZED / 404" if st in (404, 410) else "UNCHECKABLE / BLOCKED"
        elif removed_posts:
            rec["classification"] = "DELETED / PRIVATIZED / 404"
        elif b_meta["og_title"] != l_meta.get("og_title") or b_meta["og_description"] != l_meta.get("og_description") or added_posts:
            rec["classification"] = "EDITED"
        else:
            rec["classification"] = "UNCHANGED"
    else:
        rec["classification"] = "LIVE_200" if st == 200 else f"HTTP_{st}"
    report["telegram_web_previews"].append(rec)
    time.sleep(0.25)

# 3. X/Twitter profiles via api.fxtwitter.com
tw_dir = os.path.join(soc_dir, "twitter")
tw_profiles = [
    ("0xPhilipp", os.path.join(tw_dir, "fxtwitter_user_0xPhilipp.json")),
    ("eris_protocol", os.path.join(tw_dir, "fxtwitter_user_eris_protocol.json")),
    ("phoenix_dir", os.path.join(tw_dir, "fxtwitter_user_phoenix_dir.json")),
    ("Boost_DAO", None),
    ("creda_finance", None),
    ("votion_money", None),
    ("superbolt_wtf", None),
]
for handle, bfile in tw_profiles:
    st, final, raw, err = fetch(f"https://api.fxtwitter.com/{handle}")
    with open(os.path.join(OUT_DIR, f"fxtwitter_user_{handle}.json"), "wb") as f:
        f.write(raw)
    rec = {"handle": handle, "status": st, "error": err, "sha256": sha256_bytes(raw)}
    if st == 200:
        ld = json.loads(raw.decode("utf-8"))
        lu = ld.get("user", {})
        rec["live_user"] = {
            "name": lu.get("name"),
            "screen_name": lu.get("screen_name"),
            "description": lu.get("description"),
            "tweets": lu.get("tweets"),
            "followers": lu.get("followers"),
            "website": lu.get("website"),
        }
        if bfile and os.path.exists(bfile):
            bd = json.load(open(bfile))
            bu = bd.get("user", {})
            diffs = {}
            for k in ["name", "description", "tweets", "website"]:
                if bu.get(k) != lu.get(k):
                    diffs[k] = {"before": bu.get(k), "after": lu.get(k)}
            rec["diffs"] = diffs
            rec["classification"] = "EDITED" if diffs else "UNCHANGED"
        else:
            rec["classification"] = "LIVE_200"
    elif st == 404:
        rec["classification"] = "DELETED / PRIVATIZED / 404"
    else:
        rec["classification"] = "UNCHECKABLE / BLOCKED"
    report["twitter_profiles"].append(rec)
    time.sleep(0.3)

# 4. Spot-check archived X/Twitter key tweets (from eris_and_phoenix_external_framing_tweets.json & x_boost_dao_tweets.json)
key_tweet_ids = []
framing_path = os.path.join(tw_dir, "eris_and_phoenix_external_framing_tweets.json")
if os.path.exists(framing_path):
    fd = json.load(open(framing_path))
    if isinstance(fd, list):
        for t in fd[:20]:
            tid = t.get("id") or t.get("tweet_id")
            usr = t.get("author") or t.get("username") or t.get("screen_name") or "i"
            if tid:
                key_tweet_ids.append((str(usr).lstrip("@"), str(tid), (t.get("text") or "")[:120]))
    elif isinstance(fd, dict):
        for k, v in fd.items():
            if isinstance(v, list):
                for t in v[:10]:
                    if isinstance(t, dict) and (t.get("id") or t.get("tweet_id")):
                        tid = str(t.get("id") or t.get("tweet_id"))
                        usr = str(t.get("screen_name") or t.get("author") or k).lstrip("@")
                        key_tweet_ids.append((usr, tid, (t.get("text") or "")[:120]))

boost_tw_path = os.path.join(soc_dir, "x_boost_dao_tweets.json")
if os.path.exists(boost_tw_path):
    bt = json.load(open(boost_tw_path))
    tlist = bt if isinstance(bt, list) else (bt.get("tweets") or bt.get("data") or [])
    for t in tlist[:15]:
        if isinstance(t, dict):
            tid = str(t.get("id") or t.get("tweet_id") or "")
            if tid:
                key_tweet_ids.append(("Boost_DAO", tid, (t.get("text") or "")[:120]))

seen_tw = set()
for usr, tid, preview in key_tweet_ids:
    if tid in seen_tw:
        continue
    seen_tw.add(tid)
    st, final, raw, err = fetch(f"https://api.fxtwitter.com/{usr}/status/{tid}")
    rec = {"user": usr, "tweet_id": tid, "baseline_preview": preview, "status": st, "error": err}
    if st == 200:
        td = json.loads(raw.decode("utf-8"))
        rec["classification"] = "UNCHANGED"
        rec["live_text"] = (td.get("tweet", {}).get("text") or "")[:120]
    elif st == 404:
        rec["classification"] = "DELETED / PRIVATIZED / 404"
    else:
        rec["classification"] = "UNCHECKABLE / BLOCKED"
    report["twitter_key_tweets"].append(rec)
    time.sleep(0.25)

# 5. Cross-chain Cosmos forums (forum.osmosis.zone & forum.cosmos.network)
cf_dir = os.path.join(BASE_DIR, "08-forensic-evidence-vault-2026-12-02/08-philipp-complete-forum-and-proposals-since-2022/04-cross-chain-cosmos-forums")
for label, url in [
    ("osmosis_0xPhilipp", "https://forum.osmosis.zone/user_actions.json?offset=0&username=0xPhilipp&filter=4,5"),
    ("cosmos_0xphilipp_eris", "https://forum.cosmos.network/user_actions.json?offset=0&username=0xphilipp_eris&filter=4,5"),
]:
    st, final, raw, err = fetch(url)
    with open(os.path.join(OUT_DIR, f"crosschain_{label}.json"), "wb") as f:
        f.write(raw)
    cnt = None
    if st == 200:
        try:
            cnt = len(json.loads(raw.decode("utf-8")).get("user_actions", []))
        except Exception:
            pass
    report["cross_chain_forums"].append({"label": label, "url": url, "status": st, "action_count": cnt, "sha256": sha256_bytes(raw), "error": err})
    time.sleep(0.3)

# 6. Check Commonwealth / Common.xyz key archived threads (7788, 8789, 11300, 20123, 23826, 24385, 25019, 25020)
cw_ids = [7788, 8789, 11300, 20123, 23826, 24385, 24504, 25019, 25020, 26632]
for cid in cw_ids:
    url = f"https://common.xyz/api/threads/{cid}"
    st, final, raw, err = fetch(url)
    if st != 200:
        url2 = f"https://common.xyz/terra/discussion/{cid}"
        st2, final2, raw2, err2 = fetch(url2)
        report["commonwealth_sample"].append({"thread_id": cid, "api_status": st, "web_url": url2, "web_status": st2, "web_final": final2, "bytes": len(raw2)})
    else:
        report["commonwealth_sample"].append({"thread_id": cid, "api_status": st, "bytes": len(raw), "sha256": sha256_bytes(raw)})
    time.sleep(0.2)

with open(os.path.join(OUT_DIR, "socials_scan_summary.json"), "w") as f:
    json.dump(report, f, indent=2)

print(f"=== SURFACE 4 MEDIUM/SOCIALS/FORUMS SCAN COMPLETE ({scan_utc}) ===")
for m in report["medium_feeds"]:
    print(f"  [MEDIUM {m['classification']}] {m['account']} status={m['status']} count={m.get('baseline_count')}->{m.get('live_count')} del={len(m.get('deleted', []))} edit={len(m.get('edited', []))} add={len(m.get('added', []))}")
for t in report["telegram_web_previews"]:
    print(f"  [TG {t['classification']}] {t['label']} status={t['status']} removed={t.get('removed_posts')} added={t.get('added_posts')}")
for tw in report["twitter_profiles"]:
    print(f"  [X USER {tw['classification']}] @{tw['handle']} status={tw['status']} diffs={tw.get('diffs')} tweets={tw.get('live_user', {}).get('tweets')}")
del_tw = [x for x in report["twitter_key_tweets"] if x["classification"] != "UNCHANGED"]
print(f"Key tweets checked: {len(report['twitter_key_tweets'])}, non-UNCHANGED: {len(del_tw)}")
for x in del_tw:
    print(f"  [X TWEET {x['classification']}] @{x['user']}/{x['tweet_id']} status={x['status']} preview={x['baseline_preview']}")
for cf in report["cross_chain_forums"]:
    print(f"  [COSMOS FORUM] {cf['label']} status={cf['status']} count={cf['action_count']}")
for cw in report["commonwealth_sample"]:
    print(f"  [COMMONWEALTH] #{cw['thread_id']} api={cw.get('api_status')} web={cw.get('web_status')} final={cw.get('web_final')}")
