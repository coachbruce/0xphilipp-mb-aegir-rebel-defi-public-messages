#!/usr/bin/env python3
"""
Master All-Platform Third-Party Archiver (2026-12-07 UTC).
Independently pins the most damning public evidence across ALL crawlable platforms
to BOTH Internet Archive Wayback Machine (web.archive.org) AND Ghostarchive (ghostarchive.org):
  - Public Telegram (@Lion_DAO & @eris_protocol ?embed=1): 72 smoking guns
  - On-Chain Terra (phoenix-1) & Neutron (neutron-1) public LCD JSON proofs: 25 endpoints
  - Discourse (forum.phoenix.money) topics & Topic #47 revisions v2-v5: 13 endpoints
  - Medium (@eris_protocol & feed): 8 URLs
  - X / Twitter (via api.fxtwitter.com JSON): 13 tweets
  - GitHub & Web apps: 8 URLs
  - Ghostarchive secondary archive: Top 30 highest-impact cross-platform URLs
"""
import base64
import json
import os
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROOFS_DIR = os.path.join(BASE_DIR, "proofs")
os.makedirs(PROOFS_DIR, exist_ok=True)

OUT_WB_JSON = os.path.join(PROOFS_DIR, "wayback_all_platforms_2026_12_07.json")
OUT_GA_JSON = os.path.join(PROOFS_DIR, "ghostarchive_all_platforms_2026_12_07.json")
OUT_INDEX_MD = os.path.join(PROOFS_DIR, "THIRD_PARTY_ARCHIVE_INDEX_2026_12_07.md")

# Load pre-pinned Wayback URLs so we never duplicate already-confirmed snapshots
SEED_WB = {}
for seed_fn in ["wayback_seed_merged.json", "wayback_pins_2026_12_07.json", "wayback_all_platforms_2026_12_07.json"]:
    sp = os.path.join(PROOFS_DIR, seed_fn)
    if os.path.exists(sp):
        try:
            d = json.load(open(sp))
            if isinstance(d, dict) and "items" in d:
                for it in d["items"]:
                    if it.get("status") == 200 and it.get("wayback_url"):
                        SEED_WB[it["source_url"]] = it["wayback_url"]
            elif isinstance(d, dict):
                for k, v in d.items():
                    if isinstance(v, str) and v.startswith("https://web.archive.org/"):
                        SEED_WB[k] = v
        except Exception:
            pass

def b64q(obj):
    return base64.b64encode(json.dumps(obj, separators=(",", ":")).encode()).decode()

TERRA_LCD = "https://terra-rest.publicnode.com"
NEUTRON_LCD = "https://neutron-api.polkachu.com"
QEH = "terra1660g9mle5kfsq8c0p4k4hgr9ujdyr3m48c22cawy0akr98rmwksqehqnup"
G8V = "terra13p98tszw3750z5r02tzd5q9h570eu3tne4qxxxvas7amajnsuw2qg8vh2p"
SV_PROP = "terra13qsr044zqh5c3a6vgtdtwquyz7yfj4204wn4v87cgr6rwelwejwsetfgca"
SVRPC = "terra1hwxg6s732eparz3ys7sa4t5f64ngpd2w8syrca6z7ckv3fs9uqnsvrpcqa"
JQ_PROP = "terra1ykz3hhlpxu7820vkn5ucfzlf4tx2wuqehg026n4x2ha08k4f0fwqw0jl8e"
S2C = "terra1xype2z9pqp3rtysxa4s78w2deees3hfc5ua28z06tta4m8l32v2s2c6gmg"
N_IGN1 = "neutron1926ks2plcsnz45p6nk9gr02p5xc6a5a23jvpwq8ljzdhpk0k9fmsljfqr5"
N_TREAS = "neutron1th9pqj2an2uyu80qwk0w9uvm0funyw679fj48u3vaqkv89vg3ttsn6eugz"

def smart_url(lcd, contract, query_obj):
    return f"{lcd}/cosmwasm/wasm/v1/contract/{contract}/smart/{b64q(query_obj)}"

# Tuple format: (platform, ref_id, actor_or_scope, date, summary, source_url, ghost_priority)
TARGETS = []

def add_tg(grp, mid, actor, dt, summary, ghost=False):
    TARGETS.append((
        f"Telegram @{grp}", f"#{mid}", actor, dt, summary,
        f"https://t.me/{grp}/{mid}?embed=1", ghost
    ))

# ==============================================================================
# 1. PUBLIC TELEGRAM — @Lion_DAO (33 smoking guns)
# ==============================================================================
add_tg("Lion_DAO", 100954, "0xPhilipp", "2026-12-07", "Claims sv67pq6 (60/10/10/10) is '3-of-5 -> 3-of-4 multisig'", ghost=True)
add_tg("Lion_DAO", 100953, "0xPhilipp", "2026-12-07", "Calls #4863 'illegal action' over 'contested ownership'", ghost=True)
add_tg("Lion_DAO", 100951, "0xPhilipp", "2026-12-07", "Claims agreement to move TLA to Community Multi-Sig")
add_tg("Lion_DAO", 100949, "0xPhilipp", "2026-12-07", "Claims agreement for TLA multisig with ERIS veto")
add_tg("Lion_DAO", 100936, "Rebel_Defi", "2026-12-06", "Pressures signing A309 as 'retainer for Standing Supervisor'", ghost=True)
add_tg("Lion_DAO", 100912, "MB_Aejir", "2026-12-06", "Lectures Smart Stake (@bigb4ever) on impartiality/facts")
add_tg("Lion_DAO", 100903, "MB_Aejir", "2026-12-06", "Lectures validator on 'setting aside personal relationships'", ghost=True)
add_tg("Lion_DAO", 100665, "Rebel_Defi", "2026-12-04", "Frames A309 as paying law firm TTA retainer", ghost=True)
add_tg("Lion_DAO", 100660, "MB_Aejir", "2026-12-04", "Pressures signing TTA retainer (A309 pays Philipp EOA w4dr9v9)")
add_tg("Lion_DAO", 100658, "MB_Aejir", "2026-12-04", "Claims A309 is 'standard retainer payment for PF own law firm'", ghost=True)
add_tg("Lion_DAO", 100652, "MB_Aejir", "2026-12-04", "Claims TTA requested initial payment awaiting A309 signature", ghost=True)
add_tg("Lion_DAO", 99853, "0xPhilipp", "2026-11-20", "Defends supervisor selection as 'save terra money'")
add_tg("Lion_DAO", 99849, "0xPhilipp", "2026-11-20", "Accuses co-director of bad faith after supervisor call")
add_tg("Lion_DAO", 99845, "0xPhilipp", "2026-11-20", "Claims 'I dont have any control or decisions over delegation program'")
add_tg("Lion_DAO", 99749, "Rebel_Defi", "2026-11-20", "Misrepresents Think Tank 4-of-6 veto as affirmative 3-YES approval", ghost=True)
add_tg("Lion_DAO", 99215, "Rebel_Defi", "2026-11-19", "Claims Philipp only has '25% of the vote' on 3-of-4 msig")
add_tg("Lion_DAO", 96052, "Rebel_Defi", "2025-12-18", "Notes Lion DAO receives largest delegation of any validator from PF")
add_tg("Lion_DAO", 95673, "0xPhilipp", "2025-11-18", "Admits PF held ~20% TLA locks and deployed them into Votion", ghost=True)
add_tg("Lion_DAO", 95627, "Rebel_Defi", "2025-11-18", "Boost DAO 3rd-person theater: 'Boost DAO bribing... their TG'", ghost=True)
add_tg("Lion_DAO", 95440, "Rebel_Defi", "2025-11-18", "States 'Lion DAO receiving largest validator delegation is choice by PF'")
add_tg("Lion_DAO", 95389, "Rebel_Defi", "2025-11-18", "Notes Lion DAO validator receives largest PF delegation")
add_tg("Lion_DAO", 92537, "Lion_DAO", "2025-05-07", "Lion DAO monthly share of Terra validator managed by 0xPhilipp")
add_tg("Lion_DAO", 91409, "Rebel_Defi", "2025-02-26", "Promotes Ignite OTC desk for trading wrapped NFTs")
add_tg("Lion_DAO", 90538, "Rebel_Defi", "2025-02-08", "Boost DAO 3rd-person promotion: 'completes the loop'")
add_tg("Lion_DAO", 90537, "Rebel_Defi", "2025-02-08", "Boost DAO 3rd-person promotion: 'voting for Boost DAO'")
add_tg("Lion_DAO", 90271, "Rebel_Defi", "2025-02-07", "Boost DAO 3rd-person promotion: 'brought LUNA lock trading'")
add_tg("Lion_DAO", 81938, "Rebel_Defi", "2024-10-10", "Links github.com/erisprotocol/contracts-ve3 (now deleted/404)", ghost=True)
add_tg("Lion_DAO", 81933, "Rebel_Defi", "2024-10-10", "Links SCV audit of contracts-ve3 & $50K LA allocation")
add_tg("Lion_DAO", 80732, "0xPhilipp", "2024-09-27", "Claims 'never taken a single personal bribe and declined Advisor allocations'")
add_tg("Lion_DAO", 79225, "0xPhilipp", "2024-09-03", "States 50/50 Lion DAO validator revenue share", ghost=True)
add_tg("Lion_DAO", 73557, "0xPhilipp", "2024-06-01", "Pledges Lion DAO validator will auto-abstain on gov proposals", ghost=True)
add_tg("Lion_DAO", 72086, "Rebel_Defi", "2024-05-14", "Lectures another builder on COI when seeking funding from own proposal")
add_tg("Lion_DAO", 42820, "0xPhilipp", "2023-08-24", "Promises 'terra CP is receiving 10% of all $ERIS'")

# ==============================================================================
# 2. PUBLIC TELEGRAM — @eris_protocol (39 smoking guns)
# ==============================================================================
add_tg("eris_protocol", 36574, "0xPhilipp", "2026-12-04", "Posts ERIS TLA Ownership Transfer Medium announcement")
add_tg("eris_protocol", 36569, "0xPhilipp", "2026-12-03", "Posts ERIS Changes to Amp Governance shutdown Medium")
add_tg("eris_protocol", 36504, "0xPhilipp", "2026-11-29", "Explains ampLUNA multisig history / single-key excuse")
add_tg("eris_protocol", 36497, "0xPhilipp", "2026-11-29", "States 'need to prepare contracts for orderly shutdown possibility'")
add_tg("eris_protocol", 36487, "0xPhilipp", "2026-11-29", "Accuses others of 'using grant funding to self vote and extract value'")
add_tg("eris_protocol", 36432, "0xPhilipp", "2026-11-29", "Threatens 'If PF gets defunded... Eris will evaluate orderly shutdown'")
add_tg("eris_protocol", 36430, "0xPhilipp", "2026-11-29", "Threatens Estima won't launch if TLA incentives stopped")
add_tg("eris_protocol", 36400, "Rebel_Defi", "2026-11-29", "Defends closed-source contracts citing 'AI exploits'", ghost=True)
add_tg("eris_protocol", 36399, "0xPhilipp", "2026-11-29", "Claims validators sign separate disclaimers")
add_tg("eris_protocol", 36129, "0xPhilipp", "2026-10-29", "Claims 'ERIS remains committed... user interests and security first'")
add_tg("eris_protocol", 36126, "0xPhilipp", "2026-10-29", "Claims 'We dont control it, only vote with Luna we locked'")
add_tg("eris_protocol", 36086, "Rebel_Defi", "2026-10-23", "Claims PF has 'recusal procedures' for grant recipients", ghost=True)
add_tg("eris_protocol", 36027, "0xPhilipp", "2026-10-18", "Understates ERIS grants as '700k' (vs $1.27M+ actual)", ghost=True)
add_tg("eris_protocol", 35926, "0xPhilipp", "2026-10-17", "Claims 'The proposal is about transparency... accept higher salary'")
add_tg("eris_protocol", 35838, "Rebel_Defi", "2026-10-17", "Lectures on recusal for financial interest ($16k vs Philipp's 9 self-votes)")
add_tg("eris_protocol", 35698, "0xPhilipp", "2026-10-15", "Boost DAO 3rd-person theater: 'asked every team for roadmap'", ghost=True)
add_tg("eris_protocol", 35522, "0xPhilipp", "2026-10-04", "Claims 'not my decision, convince other PF members' on Votion")
add_tg("eris_protocol", 35513, "Rebel_Defi", "2026-10-04", "Boost DAO 3rd-person theater: 'good if they could do token migration'")
add_tg("eris_protocol", 35512, "Rebel_Defi", "2026-10-04", "Boost DAO Ignite promotion on Terra")
add_tg("eris_protocol", 35298, "Rebel_Defi", "2026-09-22", "Joke about 'boostdao and rebel in the same room'")
add_tg("eris_protocol", 35297, "Rebel_Defi", "2026-09-22", "Boost DAO 3rd-person theater: 'Maybe Boost DAO can cut Neutron'")
add_tg("eris_protocol", 34885, "0xPhilipp", "2026-09-01", "Estima $125k grant scope description")
add_tg("eris_protocol", 34877, "0xPhilipp", "2026-09-01", "Admits submitting Estima application for ERIS team")
add_tg("eris_protocol", 33629, "Rebel_Defi", "2026-06-01", "Boost DAO 3rd-person theater: 'They seem to be charging fees'", ghost=True)
add_tg("eris_protocol", 31132, "Rebel_Defi", "2026-01-12", "Notes Lion DAO validator gets highest PF delegation")
add_tg("eris_protocol", 30401, "0xPhilipp", "2025-11-22", "Boost DAO 3rd-person theater: 'part of their terra deployment grant'", ghost=True)
add_tg("eris_protocol", 30398, "Rebel_Defi", "2025-11-22", "Boost DAO 3rd-person theater: 'Isn't it Boost DAO providing FUEL?'")
add_tg("eris_protocol", 28361, "Rebel_Defi", "2025-07-18", "Suggests PF using Ignite OTC desk")
add_tg("eris_protocol", 26639, "Rebel_Defi", "2025-03-12", "Boost DAO 3rd-person theater: 'Boost DAO... attract quality projects'")
add_tg("eris_protocol", 26060, "0xPhilipp", "2025-02-16", "Lists Boost DAO separately from ERIS/Votion/money market")
add_tg("eris_protocol", 25840, "0xPhilipp", "2025-02-15", "Links Boost DAO Ignite")
add_tg("eris_protocol", 24473, "0xPhilipp", "2025-01-31", "Boost DAO 3rd-person theater: 'If you checked out boost, let me know'")
add_tg("eris_protocol", 24172, "0xPhilipp", "2025-01-24", "Boost DAO 3rd-person theater: 'i havent had time to look fully'", ghost=True)
add_tg("eris_protocol", 13112, "0xPhilipp", "2023-12-31", "Links github.com/erisprotocol/contracts-tokenfactory (now deleted/404)")
add_tg("eris_protocol", 9840,  "0xPhilipp", "2023-08-24", "States 'LUNA grant is already included via 10% CP allocation'")
add_tg("eris_protocol", 8240,  "0xPhilipp", "2023-06-20", "Direct admission: 'I am running the Lion DAO validator for them'", ghost=True)
add_tg("eris_protocol", 4151,  "0xPhilipp", "2023-02-02", "Claims 'we are not following [running a validator] path anymore'")
add_tg("eris_protocol", 2930,  "0xPhilipp", "2022-10-15", "States 'We share 50% of our revenue directly with ampLuna holders'")
add_tg("eris_protocol", 1785,  "0xPhilipp", "2022-09-16", "Claims 'We do not run a validator right now'")

# ==============================================================================
# 3. ON-CHAIN TERRA (phoenix-1) & NEUTRON (neutron-1) PUBLIC LCD JSON PROOFS (25)
# ==============================================================================
for pid, desc in [
    (100, "0xPhilipp decisive 3rd YES vote on Boost DAO grant A100"),
    (105, "0xPhilipp decisive 3rd YES vote on Boost DAO grant A105"),
    (107, "0xPhilipp decisive 3rd YES vote on Votion grant setup A107"),
    (116, "0xPhilipp decisive 3rd YES vote on Votion milestone A116"),
    (175, "0xPhilipp decisive 3rd YES vote on Votion milestone A175"),
    (209, "0xPhilipp decisive 3rd YES vote on Creda $200k milestones A209"),
    (215, "0xPhilipp decisive 3rd YES vote on Creda $10k unfinished Analytics A215"),
    (271, "0xPhilipp decisive 3rd YES vote on Estima $45k kickoff A271"),
    (301, "0xPhilipp decisive 3rd YES vote on Estima $80k migration A301"),
]:
    TARGETS.append(("On-Chain phoenix-1", f"4lppjg A{pid} votes", "0xPhilipp (m9wy0a)", "2026-12-07", desc,
                    smart_url(TERRA_LCD, QEH, {"list_votes": {"proposal_id": pid}}), False))

TARGETS.extend([
    ("On-Chain phoenix-1", "4lppjg A309 payload", "Stewardship DAO", "2026-12-07",
     "A309 sends 10,000 USDC.inj directly to 0xPhilipp Ops EOA w4dr9v9 (not TTA)",
     smart_url(TERRA_LCD, QEH, {"proposal": {"proposal_id": 309}}), False),
    ("On-Chain phoenix-1", "4lppjg A309 votes", "Stewardship DAO", "2026-12-07",
     "A309 votes (0xPhilipp + MB Aejir YES)",
     smart_url(TERRA_LCD, QEH, {"list_votes": {"proposal_id": 309}}), False),
    ("On-Chain phoenix-1", "4lppjg A313 payload", "Stewardship DAO", "2026-12-07",
     "Stewardship open proposal A313 live state",
     smart_url(TERRA_LCD, QEH, {"proposal": {"proposal_id": 313}}), False),
    ("On-Chain phoenix-1", "4lppjg A314 payload", "Stewardship DAO", "2026-12-07",
     "Stewardship open proposal A314 live state",
     smart_url(TERRA_LCD, QEH, {"proposal": {"proposal_id": 314}}), False),
    ("On-Chain phoenix-1", "sv67pq6 g8vh2p members", "ERIS Multisig", "2026-12-07",
     "Post-A7 weights: 3f6aywp=60, jcvnw8u=10, edyc66c7=10, ccnsn0=10 (66.67% solo veto)",
     smart_url(TERRA_LCD, G8V, {"list_members": {}}), False),
    ("On-Chain phoenix-1", "sv67pq6 A7 proposal", "ERIS Multisig", "2026-12-07",
     "sv67pq6 Proposal A7 removing Usaf (7630ys)",
     smart_url(TERRA_LCD, SV_PROP, {"proposal": {"proposal_id": 7}}), False),
    ("On-Chain phoenix-1", "sv67pq6 A7 tx", "ERIS Multisig", "2026-12-06",
     "Execution tx A142845F... removing 7630ys at block 24080969",
     f"{TERRA_LCD}/cosmos/tx/v1beta1/txs/A142845F96190D678FAEAAF0B07D12051E96B203C00D0BC72C650395F2C897FC", False),
    ("On-Chain phoenix-1", "svrpcqa ownership", "TLA Global Config", "2026-12-07",
     "svrpcqa ownership -> sv67pq6",
     smart_url(TERRA_LCD, SVRPC, {"ownership": {}}), False),
    ("On-Chain phoenix-1", "svrpcqa all_addresses", "TLA Global Config", "2026-12-07",
     "svrpcqa roles: PDT_CONFIG_OWNER=2klgzl, BURN_RECIPIENT=w4dr9v9, FEE_COLLECTOR=u7rjxa",
     smart_url(TERRA_LCD, SVRPC, {"all_addresses": {}}), False),
    ("On-Chain phoenix-1", "L1 Gov #4862 FINAL", "Terra Governance", "2026-12-07",
     "Prop #4862 PASSED (123.3M YES vs 23.6M NO, ended 15:52:21 UTC)",
     f"{TERRA_LCD}/cosmos/gov/v1/proposals/4862", False),
    ("On-Chain phoenix-1", "L1 Gov #4863 LIVE", "Terra Governance", "2026-12-07",
     "Prop #4863 live voting state (96.4M YES)",
     f"{TERRA_LCD}/cosmos/gov/v1/proposals/4863/tally", False),
    ("On-Chain phoenix-1", "Think Tank jq00gr", "Think Tank Veto", "2026-12-07",
     "Think Tank A1-A5 veto proposals (inverted silence=approval)",
     smart_url(TERRA_LCD, JQ_PROP, {"list_proposals": {}}), False),
    ("On-Chain phoenix-1", "Terra Ignite s2c6gmg", "Boost DAO Terra", "2026-12-07",
     "Terra Ignite config (fee_recipient=y62slq, zapper=qdgmaxl)",
     smart_url(TERRA_LCD, S2C, {"config": {}}), False),
    ("On-Chain phoenix-1", "Terra Ignite owner", "Boost DAO Terra", "2026-12-07",
     "Terra Ignite ownership (y62slq)",
     smart_url(TERRA_LCD, S2C, {"ownership": {}}), False),
    ("On-Chain neutron-1", "Neutron Ignite config", "Boost DAO Neutron", "2026-12-07",
     "Neutron Ignite config (fee_recipient=boost_dao_core)",
     smart_url(NEUTRON_LCD, N_IGN1, {"config": {}}), False),
    ("On-Chain neutron-1", "Boost Treasury config", "Boost DAO Neutron", "2026-12-07",
     "Boost DAO Neutron treasury config",
     smart_url(NEUTRON_LCD, N_TREAS, {"config": {}}), False),
])

# ==============================================================================
# 4. DISCOURSE (forum.phoenix.money) — Missing / Updated Threads & Post #139 Revs (13)
# ==============================================================================
TARGETS.extend([
    ("Discourse Forum", "Topic #104 HTML", "forum.phoenix.money", "2026-12-03",
     "Proposal to transfer TLA and Treasury upgrade authority to PD Stewardship",
     "https://forum.phoenix.money/t/104", True),
    ("Discourse Forum", "Topic #104 JSON", "forum.phoenix.money", "2026-12-03",
     "Topic #104 full Discourse JSON",
     "https://forum.phoenix.money/t/104.json", False),
    ("Discourse Forum", "Topic #111 HTML", "forum.phoenix.money", "2026-12-05",
     "Establishing Independent Alliance Liquidity Infrastructure",
     "https://forum.phoenix.money/t/111", True),
    ("Discourse Forum", "Topic #111 JSON", "forum.phoenix.money", "2026-12-05",
     "Topic #111 full Discourse JSON",
     "https://forum.phoenix.money/t/111.json", False),
    ("Discourse Forum", "Topic #58 JSON", "0xPhilipp", "2026-10-24",
     "Topic #58 (#4854 CosmWasm whitelist listing Boost Intern separately from ERIS/Philipp)",
     "https://forum.phoenix.money/t/58.json", False),
    ("Discourse Forum", "Topic #62 JSON", "forum.phoenix.money", "2026-12-07",
     "Topic #62 updated post-Dec-2 replies JSON",
     "https://forum.phoenix.money/t/62.json", False),
    ("Discourse Forum", "Topic #87 JSON", "forum.phoenix.money", "2026-12-07",
     "Topic #87 updated post-Dec-2 replies JSON",
     "https://forum.phoenix.money/t/87.json", False),
    ("Discourse Forum", "Topic #46 JSON", "leninluna", "2026-12-07",
     "Topic #46 JSON proving terra1529... -> leninluna rename",
     "https://forum.phoenix.money/t/46.json", False),
    ("Discourse Forum", "Topic #47 JSON", "0xPhilipp", "2026-12-07",
     "Topic #47 Emergency Supervisor full JSON (fresh Dec 7)",
     "https://forum.phoenix.money/t/47.json", False),
    ("Discourse Forum", "Post #139 rev 2", "0xPhilipp", "2026-10-16",
     "Topic #47 Post #1 edit revision 2 JSON",
     "https://forum.phoenix.money/posts/139/revisions/2.json", False),
    ("Discourse Forum", "Post #139 rev 3", "0xPhilipp", "2026-10-16",
     "Topic #47 Post #1 rev 3: rewrites '2-2 deadlock' -> 'serious Stewardship dysfunction'",
     "https://forum.phoenix.money/posts/139/revisions/3.json", True),
    ("Discourse Forum", "Post #139 rev 4", "0xPhilipp", "2026-10-19",
     "Topic #47 Post #1 rev 4: inserts 'conduct of any Director where relevant'",
     "https://forum.phoenix.money/posts/139/revisions/4.json", False),
    ("Discourse Forum", "Post #139 rev 5", "0xPhilipp", "2026-10-23",
     "Topic #47 Post #1 rev 5: appends 'statement of independence'",
     "https://forum.phoenix.money/posts/139/revisions/5.json", False),
])

# ==============================================================================
# 5. MEDIUM (@eris_protocol) — Missing Articles & RSS Feed (8)
# ==============================================================================
TARGETS.extend([
    ("Medium @eris_protocol", "TLA Ownership Transfer", "0xPhilipp / ERIS", "2026-12-04",
     "ERIS Protocol — TLA Ownership Transfer (announcing sv67pq6 & fee)",
     "https://medium.com/@eris_protocol/eris-protocol-tla-ownership-transfer-470479a94ec7", True),
    ("Medium @eris_protocol", "Changes to Amp Gov", "0xPhilipp / ERIS", "2026-12-03",
     "ERIS Protocol — Changes to Amp Governance (shutdown announcement)",
     "https://medium.com/@eris_protocol/eris-protocol-changes-to-amp-governance-d98b792b84cc", True),
    ("Medium @eris_protocol", "2027 Roadmap", "0xPhilipp / ERIS", "2026-11-05",
     "ERIS Protocol — 2027 Roadmap",
     "https://medium.com/@eris_protocol/eris-protocol-2027-roadmap-f0291d958e9b", False),
    ("Medium @eris_protocol", "Legacy Assets", "0xPhilipp / ERIS", "2026-11-05",
     "ERIS Protocol — Legacy Assets & Product Focus",
     "https://medium.com/@eris_protocol/eris-protocol-legacy-assets-product-focus-b903a00ee200", False),
    ("Medium @eris_protocol", "Year in Review 2025-26", "0xPhilipp / ERIS", "2026-10-24",
     "ERIS Protocol — A Year in Review (2025-2026)",
     "https://medium.com/@eris_protocol/eris-protocol-a-year-in-review-2025-2026-2973e303bed0", True),
    ("Medium @eris_protocol", "Terra Liquidity Alliance", "0xPhilipp / ERIS", "2024-05-28",
     "Original Terra Liquidity Alliance announcement & commitments",
     "https://medium.com/@eris_protocol/terra-liquidity-alliance-8502ae9a12dd", True),
    ("Medium @eris_protocol", "ERIS 1.0 Claimdrop", "0xPhilipp / ERIS", "2023-08-23",
     "ERIS 1.0 Claimdrop (10% Terra Community Pool allocation promise)",
     "https://medium.com/@eris_protocol/eris-1-0-claimdrop-dbb34f723549", False),
    ("Medium @eris_protocol", "RSS Feed (Dec 7)", "0xPhilipp / ERIS", "2026-12-07",
     "Full @eris_protocol Medium RSS XML snapshot",
     "https://medium.com/feed/@eris_protocol", False),
])

# ==============================================================================
# 6. X / TWITTER (via api.fxtwitter.com JSON — Wayback-crawlable!) (13)
# ==============================================================================
TWEETS = [
    ("eris_protocol", "1885630313612837210", "2025-02-01", "ERIS 3rd-person tweet: 'thrilled to see @Boost_DAO launching on Terra'", True),
    ("Boost_DAO", "1884587322441711675", "2025-01-29", "Boost DAO Ignite launch thanking @phoenix_dir (concealing PF insider control)", True),
    ("Boost_DAO", "1974065647656317135", "2025-10-03", "Boost DAO joining Terra Liquidity Alliance (LUNA-FUEL LP bribes)"),
    ("Boost_DAO", "1974065652143943741", "2025-10-03", "Boost DAO soliciting treasury swaps with @TheLionDAO / @The_AllianceDAO"),
    ("phoenix_dir", "2088611737029476546", "2026-08-18", "PF official account promoting Ignite by Boost DAO"),
    ("phoenix_dir", "2099876174587724072", "2026-09-18", "PF official account promoting @Boost_DAO LUNA-FUEL LP 130% APR"),
    ("phoenix_dir", "2102745095539957810", "2026-09-26", "PF official account promoting $LUNA-$FUEL LP from @Boost_DAO as top TLA APR"),
    ("0xphilipp", "1998742989867299246", "2025-12-10", "0xPhilipp tagging @phoenix_dir @Boost_DAO"),
    ("creda_finance", "1998379603992178975", "2025-12-09", "Creda Finance launch tweet promoted by Philipp & Rebel"),
    ("phoenix_dir", "2108180935024009256", "2026-10-13", "PF official Oct 13 governance/ecosystem tweet"),
    ("phoenix_dir", "2103816944579465423", "2026-10-06", "PF official Oct 6 tweet"),
    ("galactic_punks", "2113077842204643702", "2026-10-22", "Galactic Punks validator tweet (Oct 22)"),
    ("galactic_punks", "2109895150566617544", "2026-10-13", "Galactic Punks validator tweet (Oct 13)"),
]
for handle, tid, dt, desc, *g in TWEETS:
    TARGETS.append((
        "X / Twitter (fxtwitter)", f"@{handle}/{tid}", f"@{handle}", dt, desc,
        f"https://api.fxtwitter.com/{handle}/status/{tid}", bool(g and g[0])
    ))

# ==============================================================================
# 7. GITHUB & WEB GAPS (Dec 7 state) (8)
# ==============================================================================
TARGETS.extend([
    ("GitHub", "0xphilipp profile", "0xPhilipp", "2026-12-07", "GitHub profile state (post-Dec-1 bio wipe, 17 public repos)", "https://github.com/0xphilipp", False),
    ("GitHub", "0xphilipp/kryptix.app", "0xPhilipp", "2026-12-07", "kryptix.app repo containing HRB 277150 / Philipp Mager imprint", "https://github.com/0xphilipp/kryptix.app", True),
    ("GitHub", "alliance v0.5.2", "phoenix-directive", "2026-12-06", "phoenix-directive/alliance release v0.5.2", "https://github.com/phoenix-directive/alliance/releases/tag/v0.5.2", False),
    ("GitHub", "alliance 4a887a1e", "phoenix-directive", "2026-12-06", "phoenix-directive/alliance commit 4a887a1e", "https://github.com/phoenix-directive/alliance/commit/4a887a1e77d81f130ec6fd423632c25916312091", False),
    ("Telegram Channel", "@boost_dao web", "Boost DAO", "2026-12-07", "Public Boost DAO Telegram channel web preview (posts #1-#10)", "https://t.me/s/boost_dao", True),
    ("Web SPA", "erisprotocol.com", "ERIS Protocol", "2026-12-07", "ERIS Protocol frontend (post-Dec-3 amp-gov shutdown build)", "https://www.erisprotocol.com/", False),
    ("Web SPA", "boostdao.io", "Boost DAO", "2026-12-07", "Boost DAO frontend (Dec 7 state)", "https://www.boostdao.io/", False),
    ("Web SPA", "creda.finance/analytics", "Creda Finance", "2026-12-07", "Creda unfinished /analytics page ($10k milestone A215)", "https://creda.finance/analytics", False),
])

print(f"Total Wayback targets: {len(TARGETS)} (pre-seeded: {len(SEED_WB)})", flush=True)
GHOST_TARGETS = [t for t in TARGETS if t[6]]
print(f"Total Ghostarchive targets: {len(GHOST_TARGETS)}", flush=True)

wb_results = {}
ga_results = {}
lock = threading.Lock()
wb_rate_lock = threading.Lock()
last_wb_ts = [0.0]

def flush_outputs():
    with lock:
        wb_list = []
        for plat, ref, actor, dt, summary, url, _ in TARGETS:
            rec = wb_results.get(url)
            if rec:
                wb_list.append(rec)
        ga_list = []
        for plat, ref, actor, dt, summary, url, _ in GHOST_TARGETS:
            rec = ga_results.get(url)
            if rec:
                ga_list.append(rec)

        wb_ok = sum(1 for r in wb_list if r.get("status") == 200)
        ga_ok = sum(1 for r in ga_list if r.get("ghost_url"))
        now = datetime.now(timezone.utc).isoformat()

        with open(OUT_WB_JSON, "w") as f:
            json.dump({"updated_utc": now, "total_targets": len(TARGETS), "pinned_ok": wb_ok, "items": wb_list}, f, indent=2)
        with open(OUT_GA_JSON, "w") as f:
            json.dump({"updated_utc": now, "total_targets": len(GHOST_TARGETS), "pinned_ok": ga_ok, "items": ga_list}, f, indent=2)

        ga_map = {r["source_url"]: r.get("ghost_url") for r in ga_list if r.get("ghost_url")}
        lines = [
            "# All-Platform Third-Party Independent Archive Index (`2026-12-07 UTC`)",
            "",
            "Independent third-party witnesses (**Internet Archive Wayback Machine** + **Ghostarchive**) that fetched live public pages directly from Telegram, Terra/Neutron public RPCs, Discourse (`forum.phoenix.money`), Medium, X/fxtwitter, and GitHub ahead of any retroactive deletion or scrubbing.",
            "",
            f"- **Wayback Machine Confirmed (`HTTP 200`):** `{wb_ok} / {len(TARGETS)}`",
            f"- **Ghostarchive Confirmed:** `{ga_ok} / {len(GHOST_TARGETS)}`",
            f"- **Last Updated (UTC):** `{now}`",
            "",
            "| Platform | Ref | Date | Actor / Scope | Summary | Wayback Machine | Ghostarchive |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
        for plat, ref, actor, dt, summary, url, _ in TARGETS:
            r = wb_results.get(url, {})
            wb_cell = f"[Wayback]({r['wayback_url']})" if r.get("wayback_url") else f"`{r.get('error', 'pending')}`"
            g_url = ga_map.get(url)
            ga_cell = f"[Ghostarchive]({g_url})" if g_url else "—"
            lines.append(f"| `{plat}` | `{ref}` | `{dt}` | `{actor}` | {summary} | {wb_cell} | {ga_cell} |")
        with open(OUT_INDEX_MD, "w") as f:
            f.write("\n".join(lines) + "\n")

def pin_wayback(item):
    plat, ref, actor, dt, summary, url, _ = item
    rec = {"platform": plat, "ref": ref, "actor": actor, "date": dt, "summary": summary, "source_url": url}
    if url in SEED_WB:
        rec["status"] = 200
        rec["wayback_url"] = SEED_WB[url]
        with lock:
            wb_results[url] = rec
        print(f"  [WB SEED] {plat} {ref} -> {SEED_WB[url]}", flush=True)
        flush_outputs()
        return

    save_url = f"https://web.archive.org/save/{url}"
    for attempt in range(3):
        with wb_rate_lock:
            wait = 4.2 - (time.time() - last_wb_ts[0])
            if wait > 0:
                time.sleep(wait)
            last_wb_ts[0] = time.time()

        req = urllib.request.Request(save_url, headers={"User-Agent": "Mozilla/5.0 (compatible; public-record-archiver/1.0)"})
        try:
            with urllib.request.urlopen(req, timeout=55) as r:
                loc = r.headers.get("Content-Location") or r.geturl()
                final = f"https://web.archive.org{loc}" if loc.startswith("/") else loc
                rec["status"] = r.status
                rec["wayback_url"] = final
                rec.pop("error", None)
                print(f"  [WB OK  ] {plat} {ref} -> {final}", flush=True)
                break
        except urllib.error.HTTPError as e:
            rec["status"] = e.code
            rec["error"] = f"HTTP {e.code} {e.reason}"
            print(f"  [WB {e.code} ] {plat} {ref} (try {attempt+1}): {e.reason}", flush=True)
            if e.code in (429, 502, 503, 504) and attempt < 2:
                time.sleep(20 * (attempt + 1))
                continue
            break
        except Exception as e:
            rec["status"] = None
            rec["error"] = str(e)[:120]
            print(f"  [WB ERR ] {plat} {ref} (try {attempt+1}): {rec['error']}", flush=True)
            if attempt < 2:
                time.sleep(10 * (attempt + 1))
                continue
            break

    with lock:
        wb_results[url] = rec
    flush_outputs()

def run_ghostarchive():
    # Pre-seed the one we already tested (TLA Ownership Transfer -> 0AZhR)
    ga_seed = {
        "https://medium.com/@eris_protocol/eris-protocol-tla-ownership-transfer-470479a94ec7": "https://ghostarchive.org/archive/0AZhR"
    }
    for plat, ref, actor, dt, summary, url, _ in GHOST_TARGETS:
        rec = {"platform": plat, "ref": ref, "actor": actor, "date": dt, "summary": summary, "source_url": url}
        if url in ga_seed:
            rec["status"] = 200
            rec["ghost_url"] = ga_seed[url]
            with lock:
                ga_results[url] = rec
            print(f"  [GA SEED] {plat} {ref} -> {ga_seed[url]}", flush=True)
            flush_outputs()
            continue

        for attempt in range(2):
            data = urllib.parse.urlencode({"archive": url}).encode()
            req = urllib.request.Request(
                "https://ghostarchive.org/archive2",
                data=data,
                headers={
                    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
                    "Origin": "https://ghostarchive.org",
                    "Referer": "https://ghostarchive.org/",
                    "Content-Type": "application/x-www-form-urlencoded",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=45) as r:
                    final = r.geturl()
                    rec["status"] = r.status
                    if "ghostarchive.org/archive/" in final:
                        rec["ghost_url"] = final
                        rec.pop("error", None)
                        print(f"  [GA OK  ] {plat} {ref} -> {final}", flush=True)
                        break
                    else:
                        rec["error"] = f"Unexpected redirect: {final}"
                        print(f"  [GA WARN] {plat} {ref}: {final}", flush=True)
            except Exception as e:
                rec["status"] = None
                rec["error"] = str(e)[:120]
                print(f"  [GA ERR ] {plat} {ref} (try {attempt+1}): {rec['error']}", flush=True)
                if attempt == 0:
                    time.sleep(10)
        with lock:
            ga_results[url] = rec
        flush_outputs()
        time.sleep(5.0)

# Run Ghostarchive in its own thread while Wayback runs 2 polite parallel workers
ga_thread = threading.Thread(target=run_ghostarchive, daemon=False)
ga_thread.start()

with ThreadPoolExecutor(max_workers=2) as ex:
    futs = [ex.submit(pin_wayback, item) for item in TARGETS]
    for fut in as_completed(futs):
        try:
            fut.result()
        except Exception as e:
            print(f"  [WB EXC] {e}", flush=True)

ga_thread.join()
flush_outputs()
wb_ok = sum(1 for r in wb_results.values() if r.get("status") == 200)
ga_ok = sum(1 for r in ga_results.values() if r.get("ghost_url"))
print(f"=== ALL-PLATFORM ARCHIVING COMPLETE: Wayback {wb_ok}/{len(TARGETS)}, Ghostarchive {ga_ok}/{len(GHOST_TARGETS)} ===", flush=True)
