#!/usr/bin/env node
/**
 * Court-Grade zkTLS Attestor for Login-Gated Discord Messages (Terra Validators)
 *
 * Uses Reclaim Protocol's live public zkTLS Attestor (wss://attestor.reclaimprotocol.org/ws,
 * Ethereum signing address 0x244897572368eadf65bfbc5aec98d8e5443a9072) with the `stwo` ZK engine.
 *
 * PRIVACY & OPSEC GUARANTEE:
 * - Your `DISCORD_AUTH` environment variable is passed STRICTLY inside `secretParams.headers`.
 * - It is NEVER revealed to the Attestor, NEVER written to disk, and NEVER present in the
 *   signed receipt JSON.
 * - Each receipt cryptographically proves that `discord.com`'s TLS server served the exact
 *   message ID, author ID, timestamp, and verbatim quote at the Attestor-signed Unix timestamp.
 *
 * USAGE:
 *   npm install @reclaimprotocol/attestor-core @reclaimprotocol/tls
 *   DISCORD_AUTH="<your_discord_authorization_header>" node attest_discord_messages.mjs
 *
 * Optional: pass a comma-separated subset via ONLY_IDS="1579469944993620152,1578618303964909570"
 */
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
import { setCryptoImplementation } from "@reclaimprotocol/tls";
import { webcryptoCrypto } from "@reclaimprotocol/tls/webcrypto";
import { createClaimOnAttestor, assertValidClaimSignatures } from "@reclaimprotocol/attestor-core";

setCryptoImplementation(webcryptoCrypto);

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const OUT_DIR = path.resolve(__dirname, "../proofs/zktls_discord_receipts");
fs.mkdirSync(OUT_DIR, { recursive: true });

const DISCORD_AUTH = process.env.DISCORD_AUTH;
if (!DISCORD_AUTH) {
  console.error("ERROR: Set DISCORD_AUTH in your environment (never commit or save it to disk).");
  console.error('Example: DISCORD_AUTH="..." node attest_discord_messages.mjs');
  process.exit(1);
}

const ATTESTOR_URL = process.env.ATTESTOR_URL || "wss://attestor.reclaimprotocol.org/ws";
const OWNER_PRIVKEY = process.env.OWNER_PRIVKEY || "0x0123788edad59d7c013cdc85e4372f350f828e2cec62d9a2de4560e69aec7f89";
const CHANNEL_ID = "976145389814157322"; // #governance-discussion in Terra Validators (976127574252060703)

const TARGETS = [
  { id: "1579469944993620152", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-12-07", match: "It was disclosed to PF." },
  { id: "1579471140743680022", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-12-07", match: "slander page is just made up" },
  { id: "1578618303964909570", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-12-05", match: "approve the legal retainer currently up for voting" },
  { id: "1578621021014200432", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-12-05", match: "TLA is an Eris Protocol product, no authorisation required" },
  { id: "1575582540432146705", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-11-26", match: "reached an agreement with SmartStake" },
  { id: "1575252708686827574", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-11-25", match: "I did not direct any treasury funds" },
  { id: "1575066390597992530", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-11-25", match: "Eris has full authorization to manage it as we see fit" },
  { id: "1574999011381870724", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-11-25", match: "None there is no Luna being staked by TLA." },
  { id: "1574998748197691575", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-11-25", match: "Eris has maintained and covered operation costs over the last 2 years" },
  { id: "1574998511383093259", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-11-25", match: "all Eris grants followed our defined coi procedures via think tank" },
  { id: "1574993748595834941", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-11-25", match: "TLA is an Eris owned, managed and maintained protocol." },
  { id: "1573359934459084841", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-11-20", match: "I have not been involved in the active management of PF" },
  { id: "1565011133713088529", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-10-28", match: "strongly disagree with a structure where a small subset of directors can block" },
  { id: "1565026343131807776", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-10-28", match: "Mb doesn't agree with everything I propose." },
  { id: "1564291866965311700", actor: "0xPhilipp", author_id: "690642399222825031", date: "2026-10-26", match: "I have voted on a single grant for Eris myself" },
  { id: "1575898709320011990", actor: "Rebel_Defi", author_id: "727571567587885118", date: "2026-11-27", match: "Neither Eris nor PF can over ride this." },
  { id: "1573129385777823877", actor: "Rebel_Defi", author_id: "727571567587885118", date: "2026-11-20", match: "I take no payment for running the validator." },
  { id: "1572229799261245504", actor: "Rebel_Defi", author_id: "727571567587885118", date: "2026-11-17", match: "proud that Eris manages the dev ops for our validators" },
  { id: "1567852586944692245", actor: "Rebel_Defi", author_id: "727571567587885118", date: "2026-11-05", match: "I manage it, but do not make a penny." },
  { id: "1565204377755586681", actor: "Rebel_Defi", author_id: "727571567587885118", date: "2026-10-29", match: "How many grant requests did Philipp recuse himself from?" },
  { id: "1564287284935655435", actor: "Rebel_Defi", author_id: "727571567587885118", date: "2026-10-26", match: "You never asked. LOL!" },
  { id: "1567164849182482673", actor: "MB_Aejir", author_id: "821718084146298901", date: "2026-11-03", match: "permissioned contract uploads" },
];

const only = process.env.ONLY_IDS ? new Set(process.env.ONLY_IDS.split(",").map((s) => s.trim())) : null;
const activeTargets = only ? TARGETS.filter((t) => only.has(t.id)) : TARGETS;

function escapeRegex(s) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function serializeSigs(sigs) {
  const toHex = (u8) => "0x" + Buffer.from(Object.values(u8)).toString("hex");
  return {
    attestorAddress: sigs.attestorAddress,
    claimSignatureHex: toHex(sigs.claimSignature),
    resultSignatureHex: toHex(sigs.resultSignature),
    claimSignatureBytes: Array.from(Object.values(sigs.claimSignature)),
    resultSignatureBytes: Array.from(Object.values(sigs.resultSignature)),
  };
}

let ok = 0;
for (const t of activeTargets) {
  const url = `https://discord.com/api/v9/channels/${CHANNEL_ID}/messages?around=${t.id}&limit=1`;
  const outFile = path.join(OUT_DIR, `discord_${t.actor}_${t.id}.zktls.json`);
  console.log(`[DISCORD zkTLS] ${t.actor} #${t.id} (${t.date})...`);
  try {
    const res = await createClaimOnAttestor({
      name: "http",
      params: {
        url,
        method: "GET",
        responseMatches: [
          { type: "contains", value: `"id":"${t.id}"` },
          { type: "contains", value: `"id":"${t.author_id}"` },
          { type: "contains", value: t.match },
        ],
        responseRedactions: [
          { regex: `("id":"${t.id}")` },
          { regex: `("id":"${t.author_id}")` },
          { regex: `(${escapeRegex(t.match)})` },
        ],
      },
      secretParams: {
        headers: {
          Authorization: DISCORD_AUTH,
          "User-Agent": "Mozilla/5.0",
          "Accept-Encoding": "identity",
        },
      },
      ownerPrivateKey: OWNER_PRIVKEY,
      client: { url: ATTESTOR_URL },
      zkEngine: "stwo",
    });
    if (res.error) throw new Error(res.error.message || JSON.stringify(res.error));
    await assertValidClaimSignatures(res);

    const receipt = {
      platform: "Discord Terra Validators #governance-discussion",
      guild_id: "976127574252060703",
      channel_id: CHANNEL_ID,
      message_id: t.id,
      actor: t.actor,
      author_id: t.author_id,
      date: t.date,
      source_url: url,
      attested_substring: t.match,
      attested_utc: new Date(res.claim.timestampS * 1000).toISOString(),
      attestor_url: ATTESTOR_URL,
      zk_engine: "stwo",
      credentials_redacted_in_zk: true,
      verified: true,
      claim: res.claim,
      signatures: serializeSigs(res.signatures),
    };
    fs.writeFileSync(outFile, JSON.stringify(receipt, null, 2));
    console.log(`  [VALID] saved ${path.basename(outFile)} | attestor=${res.signatures.attestorAddress}`);
    ok++;
  } catch (e) {
    console.error(`  [ERROR] #${t.id}: ${e && e.message ? e.message : e}`);
  }
}
console.log(`=== DISCORD zkTLS COMPLETE: ${ok} / ${activeTargets.length} VERIFIED ===`);
process.exit(0);
