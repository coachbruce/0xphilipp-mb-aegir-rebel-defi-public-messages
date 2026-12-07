#!/usr/bin/env node
/**
 * Standalone Offline Cryptographic Verifier for Reclaim zkTLS Attestation Receipts.
 * For every `.zktls.json` receipt, independently verifies BOTH:
 *   1. Claim Identifier Binding: getIdentifierFromClaimInfo(claim) === claim.identifier
 *      (proves URL, HTTP method, responseMatches, responseRedactions, and context are intact)
 *   2. Attestor ECDSA Signature: secp256k1 ecrecover over (identifier, owner, timestampS, epoch)
 *      matches Reclaim Protocol's published Attestor address (0x244897572368eadf65bfbc5aec98d8e5443a9072)
 *
 * USAGE:
 *   npm install
 *   node verify_zktls_receipts.mjs ../proofs/zktls_receipts
 *   node verify_zktls_receipts.mjs ../proofs/zktls_discord_receipts
 */
import fs from "fs";
import path from "path";
import { assertValidClaimSignatures, getIdentifierFromClaimInfo } from "@reclaimprotocol/attestor-core";

const targetDir = process.argv[2];
if (!targetDir || !fs.existsSync(targetDir)) {
  console.error("Usage: node verify_zktls_receipts.mjs <directory-of-.zktls.json-files>");
  process.exit(1);
}

const files = fs.readdirSync(targetDir).filter((f) => f.endsWith(".zktls.json")).sort();
let passed = 0;
let failed = 0;

for (const fn of files) {
  const rec = JSON.parse(fs.readFileSync(path.join(targetDir, fn), "utf8"));
  try {
    // 1. Recompute claim identifier from (provider, parameters, context)
    const computedId = getIdentifierFromClaimInfo({
      provider: rec.claim.provider,
      parameters: rec.claim.parameters,
      context: rec.claim.context,
    });
    if (computedId.toLowerCase() !== rec.claim.identifier.toLowerCase()) {
      throw new Error(`Claim identifier mismatch: expected ${rec.claim.identifier}, got ${computedId}`);
    }

    // 2. Verify secp256k1 claimSignature against attestorAddress
    await assertValidClaimSignatures({
      claim: rec.claim,
      signatures: {
        attestorAddress: rec.signatures.attestorAddress,
        claimSignature: Uint8Array.from(rec.signatures.claimSignatureBytes),
      },
    });
    console.log(`[PASS] ${fn} | attestor=${rec.signatures.attestorAddress} | utc=${rec.attested_utc}`);
    passed++;
  } catch (e) {
    console.error(`[FAIL] ${fn}: ${e && e.message ? e.message : e}`);
    failed++;
  }
}
console.log(`\nOffline Cryptographic Verification Summary: ${passed} PASSED, ${failed} FAILED (out of ${files.length})`);
process.exit(failed > 0 ? 1 : 0);
