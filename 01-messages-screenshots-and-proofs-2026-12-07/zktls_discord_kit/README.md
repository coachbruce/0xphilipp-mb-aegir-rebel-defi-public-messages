# Court-Grade zkTLS Attestation Kit (`Discord` + Public Verifier)

## Why Reclaim zkTLS (`attestor.reclaimprotocol.org`) vs. TLSNotary (`notary.pse.dev`)

1. **PSE's official public TLSNotary server (`notary.pse.dev`) was shut down on March 18, 2026**, and `demo.tlsnotary.org` returns `HTTP 503 Service Unavailable`. Running a self-hosted local TLSNotary notary (`localhost:7047`) does **not** prove authenticity to a third party because the prover controls the notary signing key.
2. **Reclaim Protocol's independent production zkTLS Attestor (`wss://attestor.reclaimprotocol.org/ws`, signing address `0x244897572368eadf65bfbc5aec98d8e5443a9072`) is live right now (`2026-12-07`)**, uses the `stwo` zero-knowledge proof engine over TLS 1.3 (`AES-256-CTR`), and produces independently verifiable cryptographic signatures proving that a remote TLS server (e.g. `discord.com:443`, `t.me:443`, `forum.phoenix.money:443`) served exact bytes at a signed Unix timestamp while **keeping auth headers completely hidden via ZK (`secretParams.headers`)**.

---

## 1. Independently Verify All Public zkTLS Proofs Already Generated

All public platform zkTLS receipts (`t.me`, `forum.phoenix.money`, `terra-rest.publicnode.com`, `api.fxtwitter.com`) are saved in `../proofs/zktls_receipts/`.

```bash
npm install @reclaimprotocol/attestor-core @reclaimprotocol/tls
node verify_zktls_receipts.mjs ../proofs/zktls_receipts
```

---

## 2. Attest All 22 Login-Gated `Terra Validators` Discord Messages (Zero Credential Leakage)

Your `Authorization` header stays strictly inside `secretParams.headers` (redacted in ZK before the Attestor signs) — it is **never** sent in plaintext to the Attestor and **never** written to disk or included in any receipt JSON.

```bash
DISCORD_AUTH="<your_discord_authorization_header>" node attest_discord_messages.mjs
node verify_zktls_receipts.mjs ../proofs/zktls_discord_receipts
```

Optional single-message test first (`0xPhilipp`: *"It was disclosed to PF."*):

```bash
ONLY_IDS="1579469944993620152" DISCORD_AUTH="<your_discord_authorization_header>" node attest_discord_messages.mjs
```

### Browser Extension Alternative
If you prefer browser-native proving without passing any header to a CLI script, the official TLSNotary Chrome extension (`tlsn-extension`, Chrome Web Store ID `gcfkkledipjbgdbimfpijgbkhajiaaph`) can also be installed directly in Chrome once pointed at an independent third-party verifier server.
