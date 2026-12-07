#!/usr/bin/env python3
import base64
import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(BASE_DIR, "scrub-scan-2026-12-06", "surface_06_onchain")
os.makedirs(OUT_DIR, exist_ok=True)

TERRA_LCD = "https://terra-rest.publicnode.com"
NEUTRON_LCD = "https://neutron-rest.publicnode.com"
HEADERS = {"User-Agent": "forensic-scrub-scan/1.0", "Accept": "application/json"}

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
                time.sleep(1.5 * (attempt + 1))
                continue
            return e.code, raw, None
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(1.0)
                continue
            return -1, str(e).encode("utf-8"), None

def smart_query(lcd, contract, query_dict):
    q = base64.b64encode(json.dumps(query_dict).encode("utf-8")).decode("utf-8")
    st, raw, data = fetch_json(f"{lcd}/cosmwasm/wasm/v1/contract/{contract}/smart/{q}")
    if st == 200 and data:
        return True, data.get("data")
    return False, (st, raw[:200].decode("utf-8", errors="replace"))

code_hash_cache = {}
def get_code_hash(lcd, code_id):
    key = (lcd, str(code_id))
    if key in code_hash_cache:
        return code_hash_cache[key]
    st, _, data = fetch_json(f"{lcd}/cosmwasm/wasm/v1/code/{code_id}")
    h = None
    if st == 200 and data:
        h = data.get("code_info", {}).get("data_hash", "").lower()
    code_hash_cache[key] = h
    return h

scan_utc = datetime.now(timezone.utc).isoformat()
# Get latest Terra block
_, _, tb = fetch_json(f"{TERRA_LCD}/cosmos/base/tendermint/v1beta1/blocks/latest")
terra_height = tb["block"]["header"]["height"] if tb else None
terra_time = tb["block"]["header"]["time"] if tb else None

_, _, nb = fetch_json(f"{NEUTRON_LCD}/cosmos/base/tendermint/v1beta1/blocks/latest")
neutron_height = nb["block"]["header"]["height"] if nb else None
neutron_time = nb["block"]["header"]["time"] if nb else None

report = {
    "scan_utc": scan_utc,
    "terra_height": terra_height,
    "terra_time": terra_time,
    "neutron_height": neutron_height,
    "neutron_time": neutron_time,
    "registry_contracts_total": 0,
    "registry_contracts_drifted": [],
    "registry_contracts_unchanged_count": 0,
    "key_contract_states": {},
    "l1_proposals": {},
    "dao_proposals": {},
    "neutron_boostdao_drift": [],
    "neutron_states": {},
}

# 1. Check all 84 contracts from terra-continuity-register (Dec 3 baseline)
reg_path = os.path.join(BASE_DIR, "scrub-scan-2026-12-06/_ref_terra-continuity-register__registry_contracts.json")
with open(reg_path) as f:
    reg = json.load(f)

report["registry_baseline_utc"] = reg.get("verified_at_utc")
report["registry_baseline_block"] = reg.get("verified_at_block")
report["registry_contracts_total"] = len(reg["contracts"])

for c in reg["contracts"]:
    addr = c["address"]
    st, _, info = fetch_json(f"{TERRA_LCD}/cosmwasm/wasm/v1/contract/{addr}")
    if st != 200 or not info:
        report["registry_contracts_drifted"].append({
            "address": addr,
            "label": c["label"],
            "error": f"HTTP {st}",
        })
        continue
    ci = info.get("contract_info", {})
    l_code = int(ci.get("code_id", 0))
    l_admin = ci.get("admin") or ""
    l_hash = get_code_hash(TERRA_LCD, l_code)
    b_code = int(c["code_id"])
    b_admin = c.get("wasm_admin") or ""
    b_hash = (c.get("wasm_sha256") or "").lower()

    diffs = {}
    if l_code != b_code:
        diffs["code_id"] = {"before": b_code, "after": l_code}
    if l_hash != b_hash:
        diffs["wasm_sha256"] = {"before": b_hash, "after": l_hash}
    if l_admin != b_admin:
        diffs["wasm_admin"] = {"before": b_admin, "after": l_admin}

    # Check config_owner if baseline had one
    if c.get("config_owner"):
        ok_o, l_own = smart_query(TERRA_LCD, addr, {"ownership": {}})
        live_owner = None
        if ok_o and isinstance(l_own, dict):
            live_owner = l_own.get("owner")
        else:
            ok_c, l_cfg = smart_query(TERRA_LCD, addr, {"config": {}})
            if ok_c and isinstance(l_cfg, dict):
                live_owner = l_cfg.get("owner")
        if live_owner is not None and live_owner != c["config_owner"]:
            diffs["config_owner"] = {"before": c["config_owner"], "after": live_owner}

    if diffs:
        report["registry_contracts_drifted"].append({
            "address": addr,
            "label": c["label"],
            "diffs": diffs,
            "live_code_id": l_code,
            "live_admin": l_admin,
            "live_hash": l_hash,
        })
    else:
        report["registry_contracts_unchanged_count"] += 1
    time.sleep(0.08)

# 2. Check key Terra contracts & configs (svrpcqa, ye0me5, l7wy9g, yd3enk, sv67pq6, g8vh2p, s2c6gmg, xyej6c, sktdnp, qdgmaxl, qvu8uzx, 6rp48)
key_queries = {
    "svrpcqa_ve3_global_config": ("terra1hwxg6s732eparz3ys7sa4t5f64ngpd2w8syrca6z7ckv3fs9uqnsvrpcqa", [
        ("ownership", {"ownership": {}}),
        ("addresses", {"addresses": {"limit": 50}}),
    ]),
    "ye0me5_phoenix_treasury": ("terra16st8yfprkdl06kccktshd3p2vccq93xcn9mkhjl8s4jumyjtd4kqye0me5", [
        ("config", {"config": {}}),
        ("state", {"state": {}}),
    ]),
    "l7wy9g_axelar_recovery": ("terra19v058dytxxwdwada9zla0v7my9kjr5z4dtqp9efzn96q79uxdersl7wy9g", [
        ("config", {"config": {}}),
    ]),
    "yd3enk_ampLUNA_hub": ("terra10788fkzah89xrdm27zkj5yvhj9x3494lxawzm5qq3vvxcqz2yzaqyd3enk", [
        ("config", {"config": {}}),
        ("state", {"state": {}}),
    ]),
    "sv67pq6_eris_admin_dao_cw4": ("terra13p98tszw3750z5r02tzd5q9h570eu3tne4qxxxvas7amajnsuw2qg8vh2p", [
        ("list_members", {"list_members": {"limit": 30}}),
        ("admin", {"admin": {}}),
    ]),
    "s2c6gmg_ignite_terra": ("terra1xype2z9pqp3rtysxa4s78w2deees3hfc5ua28z06tta4m8l32v2s2c6gmg", [
        ("config", {"config": {}}),
        ("ownership", {"ownership": {}}),
    ]),
    "xyej6c_creda_global_config": ("terra1skhnhcj653zfkqzd4txcashg0qu4v0vnpckeztgmsm46cqn33lhsxyej6c", [
        ("ownership", {"ownership": {}}),
        ("addresses", {"addresses": {"limit": 50}}),
    ]),
    "sktdnp_estima_global_config": ("terra1af3xzx9qg9fgarjtk6zh7042v5gq6kph5wuc8zurqw53enra29xssktdnp", [
        ("ownership", {"ownership": {}}),
        ("addresses", {"addresses": {"limit": 50}}),
    ]),
    "6rp48_ampz_automation": ("terra1kgqwwdyg0sq05tjl34qh48ewu6ln3q0ds63hl87tjdrp80e5s0yqt6rp48", [
        ("config", {"config": {}}),
    ]),
}
for name, (addr, qlist) in key_queries.items():
    _, _, cinfo = fetch_json(f"{TERRA_LCD}/cosmwasm/wasm/v1/contract/{addr}")
    ci = cinfo.get("contract_info", {}) if cinfo else {}
    res = {
        "address": addr,
        "code_id": ci.get("code_id"),
        "admin": ci.get("admin"),
        "data_hash": get_code_hash(TERRA_LCD, ci.get("code_id")) if ci.get("code_id") else None,
        "queries": {},
    }
    for qname, qobj in qlist:
        ok, data = smart_query(TERRA_LCD, addr, qobj)
        res["queries"][qname] = data if ok else {"error": data}
    report["key_contract_states"][name] = res

# 3. Check L1 Gov Proposals #4862, #4863, and check if any > #4863 exist!
for pid in [4862, 4863, 4864, 4865]:
    st, _, pdata = fetch_json(f"{TERRA_LCD}/cosmos/gov/v1/proposals/{pid}")
    if st == 200 and pdata:
        prop = pdata.get("proposal", {})
        _, _, tdata = fetch_json(f"{TERRA_LCD}/cosmos/gov/v1/proposals/{pid}/tally")
        # Check specific key validator votes (ERIS, Lion DAO, Galactic Punks, Orbital Command)
        val_votes = {}
        for vname, vaddr in [
            ("ERIS", "terra1vm5azhvaxeanc7auxh02y8jmxrk8tj93f6aywp"),
            ("Lion_DAO", "terra1pet430t7ykswxuyhh56d4gk6rt7qgu9a7c24k6"),
            ("Galactic_Punks", "terra15lsftv92eyssjwkh2393s0nhjc07kryq2a29d7"),
            ("Orbital_Command", "terra1lelhxdzwn9ddecv6sv0kcxj5tguurxnzc24v78"),
        ]:
            # Convert valoper to acc? Better: query votes list or skip invalid bech32 checksum
            pass
        # Fetch all votes via pagination? Usually < 200 votes on Terra
        vst, _, vdata = fetch_json(f"{TERRA_LCD}/cosmos/gov/v1/proposals/{pid}/votes?pagination.limit=200")
        votes_list = vdata.get("votes", []) if vst == 200 and vdata else []
        report["l1_proposals"][str(pid)] = {
            "status": prop.get("status"),
            "title": prop.get("title"),
            "voting_end_time": prop.get("voting_end_time"),
            "tally": tdata.get("tally") if tdata else None,
            "vote_count": len(votes_list),
            "votes_sample_nwv": [v for v in votes_list if any(o.get("option") == "VOTE_OPTION_NO_WITH_VETO" for o in v.get("options", []))],
        }

# 4. Check DAO Proposals: PD Stewardship (4lppjg -> proposal mod qehqnup), ERIS Admin (sv67pq6 -> setfgca), Think Tank (jq00gr), Lion DAO (9eu6cm)
dao_mods = {
    "pd_stewardship_4lppjg": ("terra1660g9mle5kfsq8c0p4k4hgr9ujdyr3m48c22cawy0akr98rmwksqehqnup", {"reverse_proposals": {"limit": 10}}),
    "eris_admin_sv67pq6": ("terra13qsr044zqh5c3a6vgtdtwquyz7yfj4204wn4v87cgr6rwelwejwsetfgca", {"reverse_proposals": {"limit": 10}}),
    "lion_dao_9eu6cm": ("terra1qj7n3vgttdel0pgynzmneh6k82mzu80tk6gk5qjp6rs0uksvuxlq9eu6cm", {"reverse_proposals": {"limit": 10}}),
}
# Find Think Tank jq00gr proposal module dynamically
ok_tt, tt_mods = smart_query(TERRA_LCD, "terra15l7567hhxttv2k5enmu4k8uez8e3cx3sxqfg6fsq4zzuwuzy2fqsjq00gr", {"proposal_modules": {}})
if ok_tt and isinstance(tt_mods, list) and tt_mods:
    dao_mods["think_tank_jq00gr"] = (tt_mods[0]["address"], {"reverse_proposals": {"limit": 10}})

for dname, (maddr, qobj) in dao_mods.items():
    ok, data = smart_query(TERRA_LCD, maddr, qobj)
    if ok and isinstance(data, dict):
        props = data.get("proposals", [])
        summarized = []
        for p in props:
            pr = p.get("proposal", p)
            summarized.append({
                "id": p.get("id"),
                "title": pr.get("title"),
                "status": pr.get("status"),
                "proposer": pr.get("proposer"),
                "votes": pr.get("votes"),
                "total_power": pr.get("total_power"),
                "msgs_count": len(pr.get("msgs", [])),
            })
        report["dao_proposals"][dname] = {"module": maddr, "latest_proposals": summarized}
    else:
        report["dao_proposals"][dname] = {"module": maddr, "error": data}

# 5. Diff Neutron BoostDAO state against 10/onchain/neutron_boostdao_state.json
with open(os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/onchain/neutron_boostdao_state.json")) as f:
    nb_base = json.load(f)

neutron_contracts = [
    ("boost_dao_core", nb_base["boost_dao_core_info"]),
    ("boost_dao_staking", nb_base["boost_dao_staking_info"]),
    ("boost_treasury", nb_base["boost_treasury_info"]),
    ("ignite_neutron_1", nb_base["ignite_neutron_1_info"]),
    ("ignite_neutron_2", nb_base["ignite_neutron_2_info"]),
    ("boost_contract_3", nb_base["boost_contract_3_info"]),
]
for label, binfo in neutron_contracts:
    addr = binfo["address"]
    bci = binfo["contract_info"]
    st, _, linfo = fetch_json(f"{NEUTRON_LCD}/cosmwasm/wasm/v1/contract/{addr}")
    if st != 200 or not linfo:
        report["neutron_boostdao_drift"].append({"label": label, "address": addr, "error": f"HTTP {st}"})
        continue
    lci = linfo.get("contract_info", {})
    diffs = {}
    for k in ["code_id", "admin", "label"]:
        if str(bci.get(k)) != str(lci.get(k)):
            diffs[k] = {"before": bci.get(k), "after": lci.get(k)}
    if diffs:
        report["neutron_boostdao_drift"].append({"label": label, "address": addr, "diffs": diffs})
    report["neutron_states"][label] = {"address": addr, "code_id": lci.get("code_id"), "admin": lci.get("admin"), "changed": bool(diffs)}

# Check Neutron Boost DAO latest proposals + FUEL supply
ok_bp, bp_data = smart_query(NEUTRON_LCD, "neutron1d4mll9ma0najx48c3ykcp5mpe6v08pduah0r5lg3xsaexls54x3ql65yf6", {"reverse_proposals": {"limit": 10}})
if ok_bp and isinstance(bp_data, dict):
    b_props_count = len(nb_base.get("boost_dao_proposals_neutron1d4mll9ma0najx48c3ykcp5mpe6v08pduah0r5lg3xsaexls54x3ql65yf6", {}).get("data", {}).get("proposals", []))
    l_props = bp_data.get("proposals", [])
    report["neutron_states"]["boost_dao_latest_proposals"] = [{"id": p["id"], "title": p["proposal"]["title"], "status": p["proposal"]["status"]} for p in l_props[:5]]
    report["neutron_states"]["boost_dao_baseline_prop_count"] = b_props_count

# Check Superbolt DAO latest proposals on Neutron
ok_sb, sb_data = smart_query(NEUTRON_LCD, "neutron19v3vnv8u67ynumwpltwnhd6umatjys9atmctwh288ummmlds5gms9efm6h", {"reverse_proposals": {"limit": 5}})
if ok_sb and isinstance(sb_data, dict):
    report["neutron_states"]["superbolt_latest_proposals"] = [{"id": p["id"], "title": p["proposal"]["title"], "status": p["proposal"]["status"]} for p in sb_data.get("proposals", [])[:5]]

# Check Terra BoostDAO launch_permissionless diff vs Dec 6 13:00 baseline
with open(os.path.join(BASE_DIR, "10-boostdao-fuel-preservation-2026-12-06/onchain/terra_boostdao_and_pf_state.json")) as f:
    tb_base = json.load(f)
def unwrap_data(x):
    if isinstance(x, dict) and "data" in x:
        return x["data"]
    return x
b_lp_cfg = unwrap_data(tb_base.get("launch_permissionless_config"))
l_lp_cfg = report["key_contract_states"]["s2c6gmg_ignite_terra"]["queries"]["config"]
report["terra_ignite_config_changed_since_dec6"] = (b_lp_cfg != l_lp_cfg)
b_lp_own = unwrap_data(tb_base.get("launch_permissionless_ownership"))
l_lp_own = report["key_contract_states"]["s2c6gmg_ignite_terra"]["queries"]["ownership"]
report["terra_ignite_ownership_changed_since_dec6"] = (b_lp_own != l_lp_own)

with open(os.path.join(OUT_DIR, "onchain_scan_summary.json"), "w") as f:
    json.dump(report, f, indent=2)

print(f"=== SURFACE 6 ON-CHAIN SCAN COMPLETE ({scan_utc}) ===")
print(f"Terra block: {terra_height} ({terra_time}) | Neutron block: {neutron_height} ({neutron_time})")
print(f"Continuity register contracts checked: {report['registry_contracts_total']} | unchanged: {report['registry_contracts_unchanged_count']} | drifted since Dec 3: {len(report['registry_contracts_drifted'])}")
for d in report["registry_contracts_drifted"]:
    print(f"  [DRIFT] {d['address']} ({d['label']}): {d.get('diffs') or d.get('error')}")
print("L1 Proposals:")
for pid, p in report["l1_proposals"].items():
    print(f"  [GOV #{pid}] status={p['status']} tally={p['tally']} votes={p['vote_count']} nwv_voters={len(p['votes_sample_nwv'])}")
print("DAO Latest Proposals:")
for dname, d in report["dao_proposals"].items():
    print(f"  [DAO {dname}]")
    for p in d.get("latest_proposals", [])[:4]:
        print(f"    #{p['id']} [{p['status']}] msgs={p['msgs_count']} votes={p['votes']} title={p['title'][:70]}")
print("sv67pq6 cw4 members:", report["key_contract_states"]["sv67pq6_eris_admin_dao_cw4"]["queries"]["list_members"])
print("svrpcqa ownership:", report["key_contract_states"]["svrpcqa_ve3_global_config"]["queries"]["ownership"])
print("Neutron BoostDAO drift:", report["neutron_boostdao_drift"])
print("Terra Ignite config/owner changed since Dec 6:", report["terra_ignite_config_changed_since_dec6"], report["terra_ignite_ownership_changed_since_dec6"])
