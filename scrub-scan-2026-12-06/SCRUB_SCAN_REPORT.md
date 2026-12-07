# Forensic Live vs. Historical Archive Scrub & Edit Scan (`2026-12-06 UTC`)

**Scan Window:** `2026-12-06T21:47:44Z` – `2026-12-06T22:01:17Z`  
**Live Chain Heights Verified:** Terra Mainnet (`phoenix-1`) block `24,080,995` (`2026-12-06T21:55:59Z`) · Neutron (`neutron-1`) block `62,527,782` (`2026-12-06T22:00:57Z`)  
**Baselines Diffed Against:**
- Cryptographically Timestamped Evidence Vault (`2026-12-02T21:38:22Z`, RFC 3161 + OpenTimestamps Bitcoin blocks)
- BoostDAO / FUEL Preservation Baseline (`2026-12-06 11:44–15:56Z`)
- Archived Public Telegram Supergroup Captures & Consolidated Master Dossier (`2026-12-06 19:53Z` snapshot)
- Public GitHub Reference Repos under `@coachbruce`: `terra-public-record` (`ARCHIVE_INDEX.md`, `FORUM_REVISIONS.md`, `BOOSTDAO_FUEL_PRESERVATION.md`), `terra-public-captures`, `terra-continuity-register` (`registry/contracts.json`, block `24,035,326`, `2026-12-03T20:35:33Z`)

> **OPSEC & Scope:** Strictly public records only (public chains, public Discourse/Cosmos forums, public GitHub repos, public websites/APIs, public social profiles, public Telegram supergroups/channels, and public third-party archives).

---

## Executive Summary — Confirmed Scrubs, Edits, Deletions & Live Drift (Sorted by Severity)

| Severity | Surface | Target | Classification | Exact Proof (Timestamp UTC / SHA / Tx / Rev / Diff) | External Archive Preserved? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CRITICAL** | **6. On-Chain (`phoenix-1`)** | `ERIS Community Admin Multi-Sig` (`sv67pq6` / `cw4` `g8vh2p`) — Proposal **`A7`** | **EDITED (LIVE EXECUTION DURING SCAN)** | **`2026-12-06T21:53:30Z`**, block `24,080,969`, tx [`A142845F96190D678FAEAAF0B07D12051E96B203C00D0BC72C650395F2C897FC`](https://finder.terra.money/mainnet/tx/A142845F96190D678FAEAAF0B07D12051E96B203C00D0BC72C650395F2C897FC) (`execute proposal_id: 7` by `terra1sg09...7630ys`). Removes `Usaf` (`7630ys`, weight `10`) from `g8vh2p`; total weight drops `100 → 90`, shifting `0xPhilipp` (`3f6aywp`, weight `60`) from **`60.00%` to `66.67%` (`60/90`)**. | On-chain immutable; post-execution JSON saved in `surface_06_onchain/tx_sv67pq6_A7_execute.json`. |
| **CRITICAL** | **6. On-Chain (`phoenix-1`)** | **16 / 84 Continuity Register Contracts** (`ye0me5`, `l7wy9g`, `svrpcqa`, `11` TLA contracts, `qdgmaxl`, `qvu8uzx`) | **EDITED (ADMIN + CODE DRIFT SINCE DEC 3)** | Diff vs. `terra-continuity-register` (`2026-12-03T20:35:33Z`, block `24,035,326`): all `16` contract `wasm_admin` values moved from `fq5tew`/`2klgzl` → `sv67pq6`; `11` TLA contracts migrated to codes `4091–4095`; `svrpcqa` internal `config_owner` moved `2klgzl` → `sv67pq6`. `PDT_CONFIG_OWNER` (`2klgzl`), `BURN_RECIPIENT` (`w4dr9v9`), and `FEE_COLLECTOR` (`u7rjxa`) remain live in `svrpcqa`. **Zero additional contract drift since Dec 4.** | Pre-drift registry pinned in `coachbruce/terra-continuity-register` (`registry/contracts.json`). |
| **HIGH** | **2. GitHub** | `erisprotocol/contracts-terra-classic`, `erisprotocol/contracts-ve3`, `erisprotocol/contracts-tokenfactory` | **DELETED / PRIVATIZED / 404** | All `3` return live `HTTP 404` and `git ls-remote` auth/not-found failure as of `2026-12-06T21:52:53Z`. (Historical removals prior to Dec 2; still gone.) | **YES** — Wayback: `contracts-terra-classic` (`20240202193852`), `contracts-ve3` (`20241115084252`), `contracts-tokenfactory` (`20260107140645`). |
| **HIGH** | **2. GitHub** | `github.com/0xphilipp` user profile | **EDITED (PROFILE WIPE)** | Profile `updated_at: 2026-12-01T02:02:12Z`: `bio: null`, `blog: ""` wiped. All `17` public repos (including `0xphilipp/kryptix.app` with `HRB 277150` / `Philipp Mager`) remain public and **UNCHANGED** since Dec 2. | **YES** — Wayback `20261204140833` + `kryptix.app` `App.tsx` (`20261202213509`) + Software Heritage. |
| **HIGH** | **1. Discourse (`forum.phoenix.money`)** | Topic `#47` Post `#1` (`post_id=139`, *"Appointment of an Emergency Supervisor"*) | **EDITED (HISTORICAL REVS `v2–v5` CONFIRMED LIVE)** | **`rev 3` (`2026-10-16T14:13:21.171Z`, editor `0xphilipp`)**: replaced `"persistent 2–2 deadlock on Proposal A272"` → `"serious Stewardship dysfunction underlying Proposal A272"` and `"surrounding A272"` → `"and issues leading to A272"`. **`rev 4` (`2026-10-19T09:11:56.264Z`)**: inserted `"the conduct of any Director where relevant"`. **`rev 5` (`2026-10-23T02:20:07.043Z`)**: appended `"statement of independence"`. **Zero post-Dec-2 forum edits or deletions across all 70 topics.** | **YES** — Wayback (`20261202213404`), `coachbruce/terra-public-captures`, and `surface_01_forum/revisions/post_139_rev_{2..5}.json`. |
| **MEDIUM** | **3. Websites / SPA** | `https://www.erisprotocol.com/` (Angular SPA) | **EDITED (JS BUNDLE REBUILD SINCE DEC 2)** | `index.html` script swapped `runtime.0b938a56572f409d.js` → `runtime.0fbfbc60f2526b5f.js` (`SHA-256`: `db0ec20e2e995b83585cae9ca46db8f7cdfac366dd7ee582f732b3547301cb3a`). Diff of all `32` lazy chunks confirms **exactly 1 chunk changed**: Chunk `868` (`AmpGovernanceModule`) `c5225490f75c810e` → `de6917d6e77218ad` (`868.de6917d6e77218ad.js`, `40,566` bytes, `SHA-256`: `745d66e5cffed4f9247fbe60aa774a92e7c4d9c579077bb76963bf67facb4a18` — amp-governance shutdown UI). Old `runtime.0b938a56572f409d.js` now falls back to `index.html`. | **YES** — Pre-rebuild `runtime.0b938a56572f409d.js` in Vault `08`; post-rebuild `868.de6917d6e77218ad.js` in Wayback (`20261204141030`). |
| **MEDIUM** | **2. GitHub** | `erisprotocol/contracts-terra` (`main`) | **EDITED (FORWARD COMMIT, NO FORCE-PUSH)** | `e74ae5fdbb6caf6461eed3ff62bdc3260b5f30bb` → `ad7c0cfd9067d99300da67679ba02306f1a3af40` (`2026-12-03T04:08:28Z`, `0xPhilipp`, `"voting_escrow: keep push update compatible with deployed gauges"`, fast-forward `ahead_by: 1`, `behind_by: 0`). | **YES** — Wayback (`20261204141108` & `20261204141151`) + Software Heritage. |
| **MEDIUM** | **1. Discourse (`forum.phoenix.money`)** | Topic `#46` Post `#1` (`post_id=138`) | **EDITED (HISTORICAL USERNAME RENAME CONFIRMED LIVE)** | Wayback RSS (`2026-10-19T18:57:12Z`) lists Post `#1` creator as `terra1529udnr992z5qc856t5ng0hx6ay4jxjry47mxx`; live API (`2026-12-06`) resolves same post (`id=138`) to `leninluna`. Unchanged since Dec 2. | **YES** — Wayback RSS (`20261019185712`) + `10/forum/`. |
| **LOW / INFO** | **2. GitHub** | `phoenix-directive/alliance` (`release/v0.5.x`, tag `v0.5.2`) & `phoenix-directive/core` (`deps/cometbft-v0.38.26`, `upgrade/v2.22.1`) | **EDITED (FORWARD COMMITS, NO FORCE-PUSH)** | `phoenix-directive/alliance`: `6806a1bc` → `4a887a1e77d81f130ec6fd423632c25916312091` (`2026-12-06T16:31:09Z`, `Core Dev`, PRs `#5` `"Guard Alliance reward splits with zero effective weight"` & `#6`, new tag `v0.5.2`). `phoenix-directive/core`: `e243930b` → `37ba503b` (`2026-12-06T16:54:15Z`, `Core Dev`) + branch `upgrade/v2.22.1` (`b8c6eefa`). | Fast-forward additions; Dec 2 bundles preserved in Vault `08`. |
| **LOW / INFO** | **6. On-Chain (`phoenix-1`)** | Lion DAO (`9eu6cm`) Polls `#42` & `#43` | **LIVE ACTIVE GOVERNANCE (VETO TIMELOCK)** | Poll `#43` (*"Change Prop 4862 to No with Veto"*, `7.61B YES / 4.07B NO`, timelock expires `2026-12-08T04:30:00Z` — after `#4862` closes `2026-12-07T15:52:21Z`); Poll `#42` (*"Prop 4863"*, `4.07B YES / 0 NO`, timelock expires `2026-12-07T22:12:44Z`). | On-chain immutable; captured in `surface_06_onchain/onchain_scan_summary.json`. |
| **LOW / INFO** | **5. Public Telegram** | `Terra Network - $LUNA` `#245714` (`David`) & `#245725` (`0xPhilipp`) | **EDITED (NOV 25 POST-EXPORT EDITS; ZERO RECENT SCRUBS)** | `#245714` edited `2026-11-25T13:17:23Z` (13h after post); `#245725` edited `2026-11-25T01:54:17Z` (text unchanged). **All `49/49` checked public group statements across `Terra Network - $LUNA`, `@eris_protocol`, and `@Lion_DAO` + `10/10` `@boost_dao` channel posts remain PRESENT (`0` deleted, `0` edited after Nov 25).** | Archived public supergroup exports + `21` Bitcoin-timestamped PNGs in `coachbruce/terra-public-captures`. |

**Bottom-Line Takeaway:** Outside the already-known Dec 1 GitHub profile wipe, Dec 3/4 ERIS frontend rebuild (`868.de6917d6e77218ad.js`) + `contracts-terra` commit `ad7c0cfd`, and Dec 4 admin migrations to `sv67pq6`, **NO active content scrub or stealth deletion occurred across `forum.phoenix.money`, GitHub repos/PRs, BoostDAO/Votion/Creda/Phoenix websites & JS bundles, `api.boostdao.io` (all 17 GraphQL tables exact match), Medium, X/Twitter, or the 59 spot-checked public Telegram statements.** The single material new live change during this scan window was the on-chain execution of **`sv67pq6` Proposal `A7`** at **`2026-12-06T21:53:30Z`** (`tx A142845F...`), cementing `0xPhilipp` (`3f6aywp`) at **`66.67%` (`60/90`)** voting power on `sv67pq6`.

---

## Surface-by-Surface Forensic Ledger

### Surface 1 — Discourse Forum (`https://forum.phoenix.money`)
- **Evidence Folder:** `scrub-scan-2026-12-06/surface_01_forum/` (`forum_scan_summary.json`, `live_latest.json`, `live_categories.json`, `live_posts.json`, `live_site.json`, `57` hydrated `live_topics/topic_*.json`, `16` revision JSONs)
- **Live Index SHA-256s (`2026-12-06T21:47:44Z`):**
  - `latest.json`: `HTTP 200`, `47,738` bytes (`e619...` — exact hashes in `SCRUB_SCAN_SHA256SUMS.txt`)
  - `categories.json`, `posts.json`, `site.json`: all `HTTP 200`
- **Aggregate Diff vs. Dec 2 (`08/08/02-discourse-forum-phoenix-money-2025-2026/`, `55` topics) & Dec 6 (`10/proposals_and_txs/forum_and_docs/`, incl. `#104`, `#111`):**
  - **Topics checked:** `70` (all `55` Dec 2 topics + `#104`, `#111` + probe range `100..116`)
  - **Topics deleted / privatized / 404 since baseline:** `0` (`UNCHANGED`)
  - **Topics unlisted / locked / archived / retitled since baseline:** `0` (`UNCHANGED`)
  - **Posts deleted or hidden since baseline:** `0` (`UNCHANGED`)
  - **Posts edited since baseline:** `0` (`UNCHANGED`)
  - **New replies since Dec 2:** Topic `#62` (`8 → 13` posts), Topic `#87` (`19 → 22` posts); new topics since Dec 2: `#104` (`2026-12-03T03:06:01Z`, *"Proposal to transfer TLA and Treasury upgrade authority to PD Stewardship"*), `#111` (`2026-12-05T18:39:18Z`, *"Establishing Independent Alliance Liquidity Infrastructure"*).
- **Verified Historical Post-Number Gaps (Unchanged Since Dec 2 `FORUM_REVISIONS.md`):**
  - Topic `#16`: missing `#18` (`22` posts, highest `#23`) — `UNCHANGED`
  - Topic `#30`: missing `#13, #15` (`16` posts, highest `#18`) — `UNCHANGED`
  - Topic `#47`: missing `#64, #68, #69, #70, #77, #93, #94, #99` (`92` posts, highest `#100`) — `UNCHANGED`
  - Topic `#62`: missing `#4, #6` (`13` posts, highest `#15`) — `UNCHANGED`
  - Topic `#64`: missing `#4` (`5` posts, highest `#6`) — `UNCHANGED`
  - Topic `#87`: missing `#7` (`22` posts, highest `#23`) — `UNCHANGED`
- **Verified Key Historical Edits (`version > 1` forum-wide: `69` posts total; zero `0xPhilipp` edits since `2026-11-20`):**
  - **Topic `#47` Post `#1` (`post_id=139`, author/editor `0xphilipp`, `v5`):** `EDITED` (historical, pre-Dec-2; unchanged live):
    - `rev 2` (`2026-10-16T12:20:08.973Z`, `SHA-256: 708f77febd38...`): `"raised so far are"` → `"raised"`
    - `rev 3` (`2026-10-16T14:13:21.171Z`, `SHA-256: 81a806c753b3...`): `"The concerns behind that proposal"` → `"The serious concerns behind that proposal"`; `"composition and cannot resolve it internally"` → `"composition as a result of these serious concerns and cannot resolve it internally"`; `"circumstances surrounding A272"` → `"circumstances and issues leading to A272"`; **`"Recognize the persistent 2–2 Stewardship deadlock on Proposal A272"` → `"Recognize the serious Stewardship dysfunction underlying Proposal A272, and the resulting inability to resolve these issues internally"`**
    - `rev 4` (`2026-10-19T09:11:56.264Z`, `SHA-256: 5c3f5cb00b7d...`): `"review the relevant records and determine"` → `"review the relevant records, the conduct of any Director where relevant and determine"`
    - `rev 5` (`2026-10-23T02:20:07.043Z`, `SHA-256: e910aedae60a...`): appended `"The written acceptance will need to include a statement of independence."`
  - **Topic `#46` Post `#1` (`post_id=138`):** `EDITED` (historical username rename confirmed live): Wayback RSS (`2026-10-19T18:57:12Z`) lists `terra1529udnr992z5qc856t5ng0hx6ay4jxjry47mxx`; live JSON lists `leninluna`.
  - **All Forum Edits Since `2026-11-20` (`9` non-`0xPhilipp` posts):** `#71` Post `#7` (`usaf`, `2026-11-27T03:14:19Z`), `#83` Post `#1` (`leninluna`, `2026-11-27T10:20:40Z`), `#85` Post `#1` (`igorsoares62`, `2026-11-27T11:15:28Z`), `#86` Post `#9` (`maxp`, `v2–v5` `2026-11-28T12:50Z–17:53Z`), `#87` Post `#3` (`raider`, `2026-11-29T07:18:19Z`), `#87` Post `#6` (`terra1kepapc...`, `2026-11-29T10:43:20Z`), `#87` Post `#16` (`kimberlywalker`, `2026-11-30T16:36:55Z`), `#102` Post `#2` (`igorsoares62`, `2026-12-02T17:20:34Z`), `#102` Post `#3` (`maxp`, `2026-12-05T20:04:15Z`). All raw revision JSONs archived in `surface_01_forum/revisions/`.

---

### Surface 2 — GitHub Organizations, Repositories, Mirrors & Upstream PRs
- **Evidence Folder:** `scrub-scan-2026-12-06/surface_02_github/` (`github_scan_summary.json`, `api_user_*.json`, `api_repos_*.json`, `live_pr_*.json`)
- **Organizations & Accounts (`2026-12-06T21:52:53Z`):**

| Account / Org | Live HTTP | Public Repos | `updated_at` (UTC) | Classification |
| :--- | :---: | :---: | :--- | :--- |
| `erisprotocol` | `200` | `39` | `2023-05-04T10:35:13Z` | `UNCHANGED` (except 3 historical pre-Dec-2 vanished repos below & `contracts-terra` commit) |
| `phoenix-directive` | `200` | `11` | `2025-08-04T21:45:28Z` | `UNCHANGED` (normal forward commits on `alliance` & `core`) |
| `boostdao` | `200` | `2` | `2025-09-22T08:51:24Z` | `UNCHANGED` (`astroport-token-lists` & `chain-registry` intact) |
| `boost-dao` | `404` | — | — | `DELETED / PRIVATIZED / 404` (never existed; real account is `boostdao`) |
| `0xPhilipp` (`0xphilipp`) | `200` | `17` | `2026-12-01T02:02:12Z` | `EDITED` (`bio: null`, `blog: ""` wiped `2026-12-01T02:02:12Z`; all `17` repos incl. `kryptix.app` remain public) |
| `credafinance` | `200` | `1` | `2025-11-02T20:40:53Z` | `UNCHANGED` (`creda-docs` identical) |
| `kryptix-app` | `200` | `1` | `2021-03-07T07:41:56Z` | `UNCHANGED` (`docs` identical) |

- **All `34` Dec 2 Mirrored Bundles (`08/04-github-repo-mirrors/*.bundle`) vs. Live `git ls-remote`:**
  - **Deleted / Privatized since Dec 2:** **`0 / 34`** (`0` force-pushes, `0` deleted branches/tags, `0` rewritten histories).
  - **Forward-Committed Repos (`3 / 34`, all `compare_status: ahead`, `behind_by: 0`):**
    1. `erisprotocol/contracts-terra` (`refs/heads/main`, `HEAD`): `EDITED` — `e74ae5fdbb6caf6461eed3ff62bdc3260b5f30bb` → `ad7c0cfd9067d99300da67679ba02306f1a3af40` (`2026-12-03T04:08:28Z`, `0xPhilipp`, `"voting_escrow: keep push update compatible with deployed gauges"`).
    2. `phoenix-directive/alliance` (`refs/heads/release/v0.5.x` + new tag `v0.5.2`): `EDITED` — `6806a1bcedcb4a358c96aab4d2ece55f8d7fa2d2` → `4a887a1e77d81f130ec6fd423632c25916312091` (`2026-12-06T16:31:09Z`, `Core Dev`, 7 commits: PR `#5` `"Guard Alliance reward splits with zero effective weight"` & PR `#6` `"Separate Alliance redelegations by source validator"`).
    3. `phoenix-directive/core` (`refs/heads/deps/cometbft-v0.38.26` + new branch `upgrade/v2.22.1`): `EDITED` — `e243930bfcdcc63e75a39c8e2c088bc198d8138f` → `37ba503ba9ade4390a595cf8222a07068167dc21` (`2026-12-06T16:54:15Z`, `Core Dev`) + `upgrade/v2.22.1` (`b8c6eefa75540a88c1d717e98e839318e258fc3e`).
  - **Exact `UNCHANGED` Bundles (`31 / 34`):** `0xphilipp/PublicReports-Backup`, `0xphilipp/advisories`, `0xphilipp/core`, `0xphilipp/docs`, `0xphilipp/kryptix.app`, `credafinance/creda-docs`, `erisprotocol/DefiLlama-Adapters`, `erisprotocol/assets`, `erisprotocol/bridge-sdk`, `erisprotocol/bridge-web-app`, `erisprotocol/contracts-cw20`, `erisprotocol/contracts-juno`, `erisprotocol/contracts-kujira`, `erisprotocol/contracts-osmosis`, `erisprotocol/docs`, `erisprotocol/lpstaking-contracts`, `erisprotocol/multisig-ui`, `erisprotocol/station-assets`, `erisprotocol/station-extension`, `erisprotocol/validator-profiles`, `erisprotocol/votion-docs`, `kryptix-app/docs`, `phoenix-directive/alliance-nft-collection`, `phoenix-directive/cosmos-sdk`, `phoenix-directive/cw3-fixed-multisig-dapp`, `phoenix-directive/daodao-secondary-gui`, `phoenix-directive/docs`, `phoenix-directive/enterprise-contracts`, `phoenix-directive/faucet`, `phoenix-directive/legacy-docs`, `phoenix-directive/pd-frontend-placeholder`.
- **Historically Vanished ERIS Repos (`3 / 3`):**
  - `erisprotocol/contracts-terra-classic` (`HTTP 404`) — `DELETED / PRIVATIZED / 404`
  - `erisprotocol/contracts-ve3` (`HTTP 404`) — `DELETED / PRIVATIZED / 404`
  - `erisprotocol/contracts-tokenfactory` (`HTTP 404`) — `DELETED / PRIVATIZED / 404`
- **BoostDAO Repos & Upstream PRs (`10/github/` Baseline):**
  - `boostdao/astroport-token-lists` (branches `add-fuel-terra`, `update-fuel`, `pushed_at: 2025-09-27T09:09:38Z`) — `UNCHANGED`
  - `boostdao/chain-registry` (branch `add-fuel`, `pushed_at: 2024-12-16T13:33:38Z`) — `UNCHANGED`
  - `astroport-fi/astroport-token-lists#509`, `#530`, `#570` + commit `a923d66a55f2341b25f1cc5f14b3413cfef4b8e7` — `UNCHANGED`
  - `cosmos/chain-registry#5711` — `UNCHANGED`

---

### Surface 3 — Websites, SPAs, APIs & JS Bundles
- **Evidence Folder:** `scrub-scan-2026-12-06/surface_03_web/` (`web_scan_summary.json`, `all_5_graphql_backends.json`, `graphql_table_counts_diff.json`, `captures/`, `diffs/`)
- **Manifest Web URLs (`08/web_capture_manifest.json`, `50` unique web URLs):**
  - **`47 / 50` `UNCHANGED`** (byte-for-byte SHA-256 identical across `docs.erisprotocol.com/*` incl. `/legal/toc/`, `/products/amplifier/`, `/fees/`, `creda.finance/*`, `docs.creda.finance/*`, `votion.money/*`, `phoenix.money/`, `dao.phoenix.money/`, `kryptix.app/`, plus `app.erisprotocol.com`, `tla.phoenix.money`, `votion.fi` unchanged offline/NXDOMAIN as at Dec 2).
  - **`www.erisprotocol.com/` & `runtime.0b938a56572f409d.js`: `EDITED`** (between Dec 2 and Dec 4):
    - `index.html`: `<script src="runtime.0b938a56572f409d.js">` → `<script src="runtime.0fbfbc60f2526b5f.js">` (`polyfills.48084b2650bf8e6a.js` and `main.c30b8423a3bd5f09.js` byte-identical).
    - `runtime.0fbfbc60f2526b5f.js` (`SHA-256: db0ec20e2e995b83585cae9ca46db8f7cdfac366dd7ee582f732b3547301cb3a`) diffs `32` lazy chunks vs. Dec 2: **only Chunk `868` (`AmpGovernanceModule`) changed** (`c5225490f75c810e` → `de6917d6e77218ad`, `868.de6917d6e77218ad.js`, `40,566` bytes, `SHA-256: 745d66e5cffed4f9247fbe60aa774a92e7c4d9c579077bb76963bf67facb4a18` — amp-governance shutdown banner).
  - **`superbolt.wtf/`: `UNCHANGED`** (1-line dynamic `<meta name="csrf-token">` rotation only).
- **SPAs, JS Bundles & Additional Domains (`2026-12-06T21:51:44Z`):**

| Target URL | Live HTTP | Live JS Bundle / SHA-256 Proof | Classification |
| :--- | :---: | :--- | :--- |
| `https://www.boostdao.io/` (+ `/ignite/permissionless-terra`, `/legal`, `/terms`, `/privacy`) | `200` | `/assets/index-CoqQNJiF.js` (`803,556` B) & `vendor-Cxj-z9Ur.js` (`6,352,736` B) — byte-identical to Dec 6 baseline | `UNCHANGED` |
| `https://votion.money/` (+ `/legal`) | `200` | `/assets/index-BshN2yU6.js` (`626,574` B, `SHA-256: 35a750b6...`) — byte-identical | `UNCHANGED` |
| `https://creda.finance/` (+ `/legal`, `/analytics`, `docs.creda.finance/*`) | `200` | `/assets/index-D7VjX9DS.js` (`6,057,746` B, `SHA-256: cbdd7700...`) — byte-identical | `UNCHANGED` |
| `https://dao.phoenix.money/` | `200` | `/assets/index-9KuqgnJP.js` (`18,705,234` B, `SHA-256: 9fbe4ce9...`) — byte-identical | `UNCHANGED` |
| `https://phoenix.money/` (+ `/delegation-program`) | `200` | `/assets/index-BVgWtOQj.js` — byte-identical | `UNCHANGED` |
| `https://migrate-usdc.phoenix.money/` | `200` | `/assets/index-gin_eEZ-.js` (live `200`) | `UNCHANGED` (Live) |
| `https://insight.phoenix.money/` | `200` | Live `200` | `UNCHANGED` (Live) |
| `https://kryptix.app/` | `200` | `/assets/index-gD3PXbMt.js` — byte-identical | `UNCHANGED` |
| `https://docs.phoenix.money/` | `404` | `HTTP 404` | `DELETED / PRIVATIZED / 404` (not hosted on subdomain; docs live in GitHub) |
| `https://estima.finance/`, `estima.money`, `app.estima.finance`, `estima.app` | NXDOMAIN / `403` parked | No live Estima web frontend (`estima.app` redirects to Fortune Domains `403`) | `UNCHECKABLE / BLOCKED` (No live frontend deployed) |
| `phoenix-lcd.boostdao.io`, `phoenix-rpc.boostdao.io`, `phoenix-lcd.erisprotocol.com`, `phoenix-rpc.erisprotocol.com` | `200` | All `4` shared LCD/RPC endpoints live `200` | `UNCHANGED` |
| `https://api.boostdao.io/graphql` | `200` | `119` Query fields; **all `17` aggregate table row counts exact match** (`addresses=762`, `collections=10`, `collection_aliases=2`, `epoches=49`, `launches=550`, `lps=63`, `metas=2`, `nfts=353`, `prices=257`, `scores=6056`, `teams=8`, `teamscores=183`, `tokens=351`, `traits=1676`, `txtraces=1782`, `view_launch_prepared=550`, `whitelists=65`) | `UNCHANGED` |
| `https://backend.erisprotocol.com/graphql` & `https://backend.phoenix.money/graphql` | `200` | Both return `{"data":{"__typename":"Query"}}` | `UNCHANGED` |
| `https://api.creda.finance/graphql` | `404` | Identical NestJS `NotFoundException: Cannot POST /graphql` stacktrace fingerprint | `UNCHANGED` |
| `https://api.votion.money/graphql` | NXDOMAIN | Unchanged NXDOMAIN vs. Dec 6 baseline | `UNCHANGED` |

---

### Surface 4 — Medium, Commonwealth, Cross-Chain Forums & Public Socials
- **Evidence Folder:** `scrub-scan-2026-12-06/surface_04_socials/` (`socials_scan_summary.json`, `key_tweets_check.json`, `boost_dao_tweets_sample_check.json`, `medium_*.xml`, `tg_*.html`, `crosschain_*.json`)
- **Medium RSS Feeds:**
  - `https://medium.com/feed/@boost.dao`: `HTTP 200`, `4/4` articles (`Introduction to Ignite`, `Ignite Premier Token Launchpad`, `Achievements & Roadmap`, `Boost DAO Litepaper`), identical GUIDs/titles/content SHA-256s — **`UNCHANGED`**.
  - `https://medium.com/feed/@eris_protocol`: `HTTP 200`, `9/9` articles (including Dec 3/4 `amp-governance` and `TLA Ownership Transfer` posts), identical GUIDs/titles/content SHA-256s — **`UNCHANGED`**.
- **X / Twitter Profiles & Tweets:**
  - `@0xphilipp`: Verified live directly on `x.com/0xphilipp` — `821` posts, `365` followers, empty bio, latest post `2025-12-26` (identical to Dec 6 baseline; note `api.fxtwitter.com/0xPhilipp` returned a transient `404`, disproved directly on live `x.com`) — **`UNCHANGED`**.
  - `@eris_protocol`: Verified live directly on `x.com/eris_protocol` — `2,026` posts, `6,435` followers, bio unchanged, pinned Dec 22, 2025 Creda tweet & Dec 4 TLA tweets intact — **`UNCHANGED`**.
  - `@phoenix_dir` (`380` tweets), `@Boost_DAO` (`210` tweets), `@creda_finance` (`154`), `@votion_money` (`21`), `@superbolt_wtf` (`368`) — **`UNCHANGED`**.
  - Key archived tweets (`10/10` in `eris_and_phoenix_external_framing_tweets.json` + `15/15` sampled across `107` archived `@Boost_DAO` tweets) — all `HTTP 200` — **`UNCHANGED`**.
- **Public Telegram Web Previews (`t.me`):**
  - `t.me/s/boost_dao` (`10/10` posts `#1–#10`), `t.me/boost_dao`, `t.me/boost_intern`, `t.me/eris_protocol`, `t.me/Lion_DAO`, `t.me/TerraNetworkLobby` — all `HTTP 200`, zero removed posts — **`UNCHANGED`**.
- **Cross-Chain Cosmos Forums:**
  - `forum.osmosis.zone` (`0xPhilipp`, `10` actions) — **`UNCHANGED`**.
  - `forum.cosmos.network` (`0xphilipp_eris`, `15` actions) — **`UNCHANGED`**.
- **Commonwealth (`common.xyz/terra/discussion/*` — `#7788, #8789, #11300, #20123, #23826, #24385, #24504, #25019, #25020, #26632`):**
  - **`UNCHECKABLE / BLOCKED`** — `HTTP 403` Cloudflare challenge via HTTP client and `10s` navigation timeout in browser. All `42` historical Agora/Commonwealth threads remain preserved in the Dec 2 vault (`coachbruce/terra-public-captures`) and on Wayback Machine.

---

### Surface 5 — Public Telegram Groups (Archived Public Statements)
- **Evidence Folder:** `scrub-scan-2026-12-06/surface_05_telegram/` (`public_tme_embed_check.json`, `live_telegram_mtproto_check.json`)
- **Live Verification Method:** Direct `t.me/{group}/{id}?embed=1` checks and live public supergroup message-ID verification (`channels.getMessages`). Strictly public supergroups/channels only.
- **Results (`59 / 59` checked public statements present; `0` deleted):**
  - **`Terra Network - $LUNA` (`-1767997115`, `25 / 25` checked):**
    - All `10 / 10` archived BoostDAO misrepresentation statements (`#216838`, `#220407`, `#226639`, `#226682`, `#229516`, `#230418`, `#230419`, `#237765`, `#237766`, `#241498`): **`UNCHANGED`** (`0` deleted, `0` edited after original posting date).
    - `15 / 15` sampled late-Nov 2026 statements (`0xPhilipp`, `Rebel Defi`, `MB Aejir`, `David`, `Usaf`): `0` deleted. `13 / 15` **`UNCHANGED`**; `2` had same-day post-export `edit_date` on `2026-11-25` (`#245725` `0xPhilipp` at `2026-11-25T01:54:17Z`, text identical; `#245714` `David` at `2026-11-25T13:17:23Z`). Zero edits after `2026-11-25`.
  - **`Eris Protocol Chat` (`@eris_protocol`, `-1410061465`, `20 / 20` checked):**
    - All `20 / 20` archived BoostDAO misrepresentation statements (`#24171–24173`, `#24470`, `#24473`, `#25839–25840`, `#29971`, `#30398–30401`, `#31131`, `#33629`, `#33631`, `#35297–35298`, `#35512–35513`, `#35698`): **`UNCHANGED`** (`0` deleted; all `edit_date` timestamps match original posting day in `2025-01` through `2026-10`, zero post-capture edits).
  - **`Lion DAO` (`@Lion_DAO`, `-1973697638`, `4 / 4` checked):**
    - `#90537`, `#90538`, `#92537` (validator managed by `0xPhilipp`), `#95627`: **`UNCHANGED`** (`0` deleted, all `edit_date` values from `2025-02`/`2025-05`).
  - **`Boost DAO` public channel (`@boost_dao`, `-2480976350`, `10 / 10` posts):** **`UNCHANGED`** (`#1–#10`, zero edits/deletions).
  - **`Phoenix Directive` historical public group:** **`UNCHECKABLE / BLOCKED`** — no public Telegram username resolves (`PhoenixDirective`, `phoenix_directive`, `phoenix_money` all unresolved via public username lookup).

---

### Surface 6 — On-Chain State & Contract Drift (`phoenix-1` & `neutron-1`)
- **Evidence Folder:** `scrub-scan-2026-12-06/surface_06_onchain/` (`onchain_scan_summary.json`, `svrpcqa_live_roles.json`, `tx_sv67pq6_A7_execute.json`, `neutron_live_scan.json`)
- **Terra Continuity Register (`84` contracts pinned `2026-12-03T20:35:33Z`, block `24,035,326`) vs. Live Block `24,080,995` (`2026-12-06T21:55:59Z`):**
  - **`68 / 84` Contracts:** **`UNCHANGED`** (exact match on `code_id`, `wasm_sha256`, `wasm_admin`, and `config_owner`, including `ampLUNA` Hub `yd3enk`, `ampLUNA` CW20 `s5lvsct`, Creda `qcjv4zz`/`xyej6c`, Estima `sktdnp`/`sdaygq`, Votion `k6jrq`, AmpZ `6rp48`).
  - **`16 / 84` Contracts Drifted Since Dec 3 (`EDITED` — all from the 4 Dec 2026 `sv67pq6` transfer batch; ZERO new contract code/admin changes since Dec 4):**
    - `phoenix_treasury` (`ye0me5`): `wasm_admin` `fq5tew` → `sv67pq6`
    - `phoenix_axelar_recovery` (`l7wy9g`): `wasm_admin` `2klgzl` → `sv67pq6`
    - `ve3-global-config` (`svrpcqa`): `wasm_admin` `fq5tew` → `sv67pq6`; `config_owner` `2klgzl` → `sv67pq6`
    - `ve3-zapper` (`qdgmaxl`) & `ve3-asset-compounding` (`qvu8uzx`): `wasm_admin` `fq5tew` → `sv67pq6`
    - `ve3-asset-gauge` (`msd3lj`): `code_id` `3436 → 4091` (`75d3d588...`), `wasm_admin` → `sv67pq6`
    - `4 × ve3-asset-staking` (`lf4arv`, `gw3lpa`, `6e23k`, `swspq`): `code_id` `4038 → 4092` (`1b5ca400...`), `wasm_admin` → `sv67pq6`
    - `ve3-bribe-manager` (`9037wh`): `code_id` `3494 → 4093` (`a3842f92...`), `wasm_admin` → `sv67pq6`
    - `4 × ve3-connector-alliance` (`l8h53`, `vmf8u`, `cnhyh`, `4q6n8`): `code_id` `3120 → 4094` (`8a1d998d...`), `wasm_admin` → `sv67pq6`
    - `ve3-voting-escrow` (`3l62zg`): `code_id` `3694 → 4095`, `wasm_admin` → `sv67pq6`
- **Live `svrpcqa` Global-Config Roles (`all_addresses`):** `ownership.owner = sv67pq6`; `PDT_CONFIG_OWNER = 2klgzl`; `BURN_RECIPIENT = w4dr9v9`; `FEE_COLLECTOR = u7rjxa`; `ASSET_WHITELIST_CONTROLLER` / `BRIBE_WHITELIST_CONTROLLER` / `DELEGATION_CONTROLLER` / `PDT_CONTROLLER` / `TAKE_RECIPIENT` / `VE_GUARDIAN = 4lppjg` — **`UNCHANGED` since Dec 4.**
- **Live DAO & Governance State (`2026-12-06T21:55:59Z`):**
  - **`sv67pq6` (`ERIS Community Admin Multi-Sig`) — `EDITED` LIVE:** Proposal **`A7`** executed at **`2026-12-06T21:53:30Z`** (block `24,080,969`, tx `A142845F96190D678FAEAAF0B07D12051E96B203C00D0BC72C650395F2C897FC`, sender `7630ys`). Live `cw4` `g8vh2p` members: `3f6aywp` (`60`), `jcvnw8u` (`10`), `edyc66c7` (`10`), `ccnsn0` (`10`) — total `90` (`3f6aywp = 66.67%`).
  - **L1 Gov `#4862`:** `PROPOSAL_STATUS_VOTING_PERIOD` — `YES: 111,584,210.70 LUNA`, `NO: 37,401,444.62 LUNA`, `ABSTAIN: 46,037,005.18 LUNA`, `NWV: 9,551,766.81 LUNA` (`100` votes, `4` NWV voters) — **`UNCHANGED` vs. `19:53Z`**.
  - **L1 Gov `#4863`:** `PROPOSAL_STATUS_VOTING_PERIOD` — `YES: 102,167,139.74 LUNA`, `NO: 1,128.54 LUNA`, `ABSTAIN: 28,017,684.29 LUNA`, `NWV: 21,741,053.93 LUNA` (`71` votes, `10` NWV voters; no `#4864+` filed) — **`UNCHANGED` vs. `19:53Z`**.
  - **PD Stewardship (`4lppjg`):** Latest `#314` (`open`, `0/0/0`, `msgs=0`), `#313` (`open`, `50/0/0`, `msgs=0`), `#312` (`open`, `25/0/0`), `#311` (`open`, `50/0/0`) — **`UNCHANGED` vs. `19:53Z`**.
  - **Lion DAO (`9eu6cm`):** Active `veto_timelock` on `#43` (*"Change Prop 4862 to No with Veto"*, `7.61B YES / 4.07B NO`, expires `2026-12-08T04:30:00Z`) & `#42` (*"Prop 4863"*, `4.07B YES / 0 NO`, expires `2026-12-07T22:12:44Z`).
  - **Think Tank (`jq00gr`):** Latest `#5` (`rejected`) — **`UNCHANGED`**.
  - **Terra Ignite (`s2c6gmg`):** `fee_otc=0.01`, `fee_lbp=0.05`, `fee_stream=0.05`, `fee_recipient=y62slq`, `owner=y62slq`, `zapper=qdgmaxl` — **`UNCHANGED` vs. Dec 6 13:00 baseline**.
- **Neutron (`neutron-1`, block `62,527,782`, `2026-12-06T22:00:57Z`):**
  - All `6 / 6` Neutron BoostDAO/Ignite contracts (`boost_dao_core`, `boost_dao_staking`, `boost_treasury`, `ignite_neutron_1`, `ignite_neutron_2`, `boost_contract_3`) — **`UNCHANGED`** (`0` code/admin/label drift).
  - Boost DAO proposals (`21` total, latest `#21` `executed`), Superbolt DAO proposals (`43` total, latest `#43` `executed`), `FUEL` supply (`99,859,353.300701 FUEL`) — all **`UNCHANGED`**.

---

### Surface 7 — External Archive Cross-Check & Post-Scrub Capture Integrity
- **Evidence Folder:** `scrub-scan-2026-12-06/surface_07_archives/archive_crosscheck.json` & `scrub-scan-2026-12-06/SCRUB_SCAN_SHA256SUMS.txt`
- **External Preservation Verification (Pre-Scrub States Safely Archived):**
  - `ARCHIVE_INDEX.md` + `TERRA_MASTER_DOSSIER.md` §10.1 confirm external preservation across Wayback Machine (`106+` indexed snapshots in `ARCHIVE_INDEX.md` + `151` total verified Wayback URLs across vaults), Software Heritage (`28` repo origins), Ghostarchive (`2` captures incl. `https://ghostarchive.org/archive/5JsWF` for `www.boostdao.io`), RFC 3161 TSA tokens (`DigiCert`, `Apple`, `Sectigo`, `DFN-PKI`, `FreeTSA`), and Bitcoin-block-confirmed `.ots` proofs (`blocks 978682, 978684, 978704`).
  - **Every confirmed scrub/edit/deletion has a verified pre-scrub external copy:**
    - `github.com/0xphilipp` profile wipe + `kryptix.app` `App.tsx` (`HRB 277150`): Wayback `20261202213509`, `20261204140347`, `20261204140833` + Software Heritage.
    - Vanished ERIS repos (`contracts-terra-classic`, `contracts-ve3`, `contracts-tokenfactory`): Wayback `20240202193852`, `20241115084252`, `20260107140645`.
    - `erisprotocol/contracts-terra` (`e74ae5fd` & `ad7c0cfd`): Wayback `20261204141151`, `20261204141108` + Software Heritage.
    - `www.erisprotocol.com` pre-rebuild (`runtime.0b938a56572f409d.js`) & post-rebuild (`868.de6917d6e77218ad.js`): Local Vault `08` + Wayback `20261204141030`.
    - `forum.phoenix.money` Topic `#47` (`rev 2–5`) & Topic `#46` (`terra1529...` → `leninluna`): Wayback `20261019185712`, `20261202213404`, `coachbruce/terra-public-captures`.
    - `phoenix-1` pre-Dec-4 contract admins & code hashes: `coachbruce/terra-continuity-register` (`registry/contracts.json`, block `24,035,326`).
    - Commonwealth / Agora threads (currently `403` blocked): `08/08/01-agora-and-commonwealth-2022-2025/` (`42` files) + Wayback (`12+` archived discussions).
- **Post-Scrub Checksum Manifest:** Full SHA-256 manifest of every file captured during this scan is saved at `scrub-scan-2026-12-06/SCRUB_SCAN_SHA256SUMS.txt`.
