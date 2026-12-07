# Discord Cryptographic TLS Proofs (zkTLS) — Terra Validators `#governance-discussion`

**Verified Receipts:** `22 / 22` (`100%` offline cryptographic signature PASS)  
**Origin TLS Server Proven:** `discord.com:443` (`GET /api/v9/channels/976145389814157322/messages?around=<id>&limit=1`)  
**Independent Attestor:** Reclaim Protocol (`wss://attestor.reclaimprotocol.org/ws`, signing address `0x244897572368eadf65bfbc5aec98d8e5443a9072`, `stwo` ZK over TLS 1.3)  
**Credential Privacy:** Authentication header was redacted in zero-knowledge (`secretParams.headers`) prior to attestation — zero credentials appear in any receipt.

Each `.zktls.json` receipt independently proves that `discord.com` served the exact Discord message ID, author ID, and verbatim quote substring at the signed UTC timestamp — even if the message is later deleted or edited.

| Person | Date | Discord Message ID | Proven Verbatim Quote Substring | Attested UTC | Receipt File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **0xPhilipp** | `2026-10-26` | `1564291866965311700` | "I have voted on a single grant for Eris myself" | `2026-12-07T18:12:29.000Z` | [`discord_0xPhilipp_1564291866965311700.zktls.json`](discord_0xPhilipp_1564291866965311700.zktls.json) |
| **0xPhilipp** | `2026-10-28` | `1565011133713088529` | "strongly disagree with a structure where a small subset of directors can block" | `2026-12-07T18:11:56.000Z` | [`discord_0xPhilipp_1565011133713088529.zktls.json`](discord_0xPhilipp_1565011133713088529.zktls.json) |
| **0xPhilipp** | `2026-10-28` | `1565026343131807776` | "Mb doesn't agree with everything I propose." | `2026-12-07T18:12:12.000Z` | [`discord_0xPhilipp_1565026343131807776.zktls.json`](discord_0xPhilipp_1565026343131807776.zktls.json) |
| **0xPhilipp** | `2026-11-20` | `1573359934459084841` | "I have not been involved in the active management of PF" | `2026-12-07T18:11:38.000Z` | [`discord_0xPhilipp_1573359934459084841.zktls.json`](discord_0xPhilipp_1573359934459084841.zktls.json) |
| **0xPhilipp** | `2026-11-25` | `1574993748595834941` | "TLA is an Eris owned, managed and maintained protocol." | `2026-12-07T18:11:25.000Z` | [`discord_0xPhilipp_1574993748595834941.zktls.json`](discord_0xPhilipp_1574993748595834941.zktls.json) |
| **0xPhilipp** | `2026-11-25` | `1574998511383093259` | "all Eris grants followed our defined coi procedures via think tank" | `2026-12-07T18:11:09.000Z` | [`discord_0xPhilipp_1574998511383093259.zktls.json`](discord_0xPhilipp_1574998511383093259.zktls.json) |
| **0xPhilipp** | `2026-11-25` | `1574998748197691575` | "Eris has maintained and covered operation costs over the last 2 years" | `2026-12-07T18:10:55.000Z` | [`discord_0xPhilipp_1574998748197691575.zktls.json`](discord_0xPhilipp_1574998748197691575.zktls.json) |
| **0xPhilipp** | `2026-11-25` | `1574999011381870724` | "None there is no Luna being staked by TLA." | `2026-12-07T18:10:41.000Z` | [`discord_0xPhilipp_1574999011381870724.zktls.json`](discord_0xPhilipp_1574999011381870724.zktls.json) |
| **0xPhilipp** | `2026-11-25` | `1575066390597992530` | "Eris has full authorization to manage it as we see fit" | `2026-12-07T18:10:27.000Z` | [`discord_0xPhilipp_1575066390597992530.zktls.json`](discord_0xPhilipp_1575066390597992530.zktls.json) |
| **0xPhilipp** | `2026-11-25` | `1575252708686827574` | "I did not direct any treasury funds" | `2026-12-07T18:10:13.000Z` | [`discord_0xPhilipp_1575252708686827574.zktls.json`](discord_0xPhilipp_1575252708686827574.zktls.json) |
| **0xPhilipp** | `2026-11-26` | `1575582540432146705` | "reached an agreement with SmartStake" | `2026-12-07T18:09:58.000Z` | [`discord_0xPhilipp_1575582540432146705.zktls.json`](discord_0xPhilipp_1575582540432146705.zktls.json) |
| **0xPhilipp** | `2026-12-05` | `1578618303964909570` | "approve the legal retainer currently up for voting" | `2026-12-07T18:09:27.000Z` | [`discord_0xPhilipp_1578618303964909570.zktls.json`](discord_0xPhilipp_1578618303964909570.zktls.json) |
| **0xPhilipp** | `2026-12-05` | `1578621021014200432` | "TLA is an Eris Protocol product, no authorisation required" | `2026-12-07T18:09:44.000Z` | [`discord_0xPhilipp_1578621021014200432.zktls.json`](discord_0xPhilipp_1578621021014200432.zktls.json) |
| **0xPhilipp** | `2026-12-07` | `1579469944993620152` | "It was disclosed to PF." | `2026-12-07T18:08:40.000Z` | [`discord_0xPhilipp_1579469944993620152.zktls.json`](discord_0xPhilipp_1579469944993620152.zktls.json) |
| **0xPhilipp** | `2026-12-07` | `1579471140743680022` | "slander page is just made up" | `2026-12-07T18:09:15.000Z` | [`discord_0xPhilipp_1579471140743680022.zktls.json`](discord_0xPhilipp_1579471140743680022.zktls.json) |
| **MB_Aejir** | `2026-11-03` | `1567164849182482673` | "permissioned contract uploads" | `2026-12-07T18:14:31.000Z` | [`discord_MB_Aejir_1567164849182482673.zktls.json`](discord_MB_Aejir_1567164849182482673.zktls.json) |
| **Rebel_Defi** | `2026-10-26` | `1564287284935655435` | "You never asked. LOL!" | `2026-12-07T18:14:18.000Z` | [`discord_Rebel_Defi_1564287284935655435.zktls.json`](discord_Rebel_Defi_1564287284935655435.zktls.json) |
| **Rebel_Defi** | `2026-10-29` | `1565204377755586681` | "How many grant requests did Philipp recuse himself from?" | `2026-12-07T18:13:48.000Z` | [`discord_Rebel_Defi_1565204377755586681.zktls.json`](discord_Rebel_Defi_1565204377755586681.zktls.json) |
| **Rebel_Defi** | `2026-11-05` | `1567852586944692245` | "I manage it, but do not make a penny." | `2026-12-07T18:13:31.000Z` | [`discord_Rebel_Defi_1567852586944692245.zktls.json`](discord_Rebel_Defi_1567852586944692245.zktls.json) |
| **Rebel_Defi** | `2026-11-17` | `1572229799261245504` | "proud that Eris manages the dev ops for our validators" | `2026-12-07T18:13:12.000Z` | [`discord_Rebel_Defi_1572229799261245504.zktls.json`](discord_Rebel_Defi_1572229799261245504.zktls.json) |
| **Rebel_Defi** | `2026-11-20` | `1573129385777823877` | "I take no payment for running the validator." | `2026-12-07T18:12:58.000Z` | [`discord_Rebel_Defi_1573129385777823877.zktls.json`](discord_Rebel_Defi_1573129385777823877.zktls.json) |
| **Rebel_Defi** | `2026-11-27` | `1575898709320011990` | "Neither Eris nor PF can over ride this." | `2026-12-07T18:12:43.000Z` | [`discord_Rebel_Defi_1575898709320011990.zktls.json`](discord_Rebel_Defi_1575898709320011990.zktls.json) |

## Offline Verification
```bash
cd ../../zktls_discord_kit
npm install @reclaimprotocol/attestor-core @reclaimprotocol/tls
node verify_zktls_receipts.mjs ../proofs/zktls_discord_receipts
```
