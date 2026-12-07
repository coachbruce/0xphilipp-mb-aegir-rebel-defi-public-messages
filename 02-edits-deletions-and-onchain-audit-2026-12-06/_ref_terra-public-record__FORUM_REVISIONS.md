# Public Forum Revision & Post-Sequence Inventory (`forum.phoenix.money`)

Discourse exposes post edit histories publicly via `/posts/<post_id>/revisions/<version>.json` when public edit history is enabled (`can_view_edit_history: true`). Every record below is derived mechanically across **all `56` publicly accessible topics (`topic_001`–`topic_104`)** captured in [`terra-public-captures/captures/forum-phoenix-money/`](https://github.com/coachbruce/terra-public-captures/tree/main/captures/forum-phoenix-money), with zero author or topic filtering.

## 1. Complete Forum-Wide Post-Number Discrepancies (`10` of `56` Topics: `6` Mid-Stream Gaps + `4` Tail Count Offsets)

Across all `56` captured public topics, `10` topics have `highest_post_number > posts_count` or integer `post_number` values not present in the captured public `post_stream` (which in Discourse occurs when posts are author-deleted, moderator-removed, unlisted/split, or staff-only actions).

| Topic ID | Topic Title | Posts in Stream | `highest_post_number` | Post Numbers Not Present in Public Stream |
| ---: | :--- | ---: | ---: | :--- |
| [16](https://forum.phoenix.money/t/16) | Conditional, Gradual Reduction of Mint Inflation (Subject to Chain Health) | 22 | 23 | `#18` |
| [30](https://forum.phoenix.money/t/30) | LIQUIDITY ALLIANCE RECALIBRATION: Removal of WBTC.axl-WBTC.osmo single asset pool | 16 | 18 | `#13`, `#15` |
| [34](https://forum.phoenix.money/t/34) | Help m'y airdrop | 2 | 2 | None |
| [35](https://forum.phoenix.money/t/35) | Luna terra airdrop | 2 | 2 | None |
| [45](https://forum.phoenix.money/t/45) | The Phoenix Directive | 2 | 2 | None |
| [47](https://forum.phoenix.money/t/47) | Phoenix Foundation: Appointment of an Emergency Supervisor | 92 | 100 | `#64`, `#68`, `#69`, `#70`, `#77`, `#93`, `#94`, `#99` |
| [62](https://forum.phoenix.money/t/62) | Temporary Suspension of Phoenix Directive Alliance Rewards | 8 | 10 | `#4`, `#6` |
| [64](https://forum.phoenix.money/t/64) | Phoenix Foundation Changes: five changes to how funding is approved and overseen | 5 | 6 | `#4` |
| [80](https://forum.phoenix.money/t/80) | Validator Self-Bonding and Economic Alignment Upgrade | 2 | 2 | None |
| [87](https://forum.phoenix.money/t/87) | Preserve TLA liquidity incentives while removing validator stake and ending PD Treasury Alliance funding | 19 | 20 | `#7` |

## 2. Complete Forum-Wide Edited Opening Posts (`Post #1` `version >= 2`: `20` of `56` Topics)

Across all `56` public topics, `20` topics report `version >= 2` on `Post #1`. Raw `/posts/<post_id>/revisions/<version>.json` responses for all `18` non-stub threads (`36` opening-post revision files, out of `123` total post revision files forum-wide) are archived in `terra-public-captures/captures/forum-phoenix-money/revisions/`. *(The remaining `2` topics with `version == 2` are Discourse auto-generated category description stubs: Topic `#8` `About the Proposals category` and Topic `#39` `About the Validator Profiles category`.)*

| Topic | Post `#` | Author (`username`) | Rev | Revision Timestamp (UTC) | Public Discourse JSON Endpoint | Captured Response `SHA-256` |
| ---: | ---: | :--- | :--- | :--- | :--- | :--- |
| `5` | `#1` | `system` | `v2` | `2025-09-28T02:23:23.502Z` | [https://forum.phoenix.money/posts/6/revisions/2.json](https://forum.phoenix.money/posts/6/revisions/2.json) | `3d66703dcde897409d7304ad34b9d8d44bc095e4de00f7b59854571cca0449bd` |
| `5` | `#1` | `system` | `v3` | `2025-09-30T10:54:57.028Z` | [https://forum.phoenix.money/posts/6/revisions/3.json](https://forum.phoenix.money/posts/6/revisions/3.json) | `a773f43ff6245aaed55e1d51713f5c004890ee55c25573fd0d380fe529fbc70f` |
| `10` | `#1` | `0xphilipp` | `v2` | `2025-11-25T08:33:35.702Z` | [https://forum.phoenix.money/posts/11/revisions/2.json](https://forum.phoenix.money/posts/11/revisions/2.json) | `1c595347855bc3a4bd90e1d248fbd21031db718ec3c79afeb38a636ce80daea8` |
| `10` | `#1` | `0xphilipp` | `v3` | `2025-11-27T10:48:27.199Z` | [https://forum.phoenix.money/posts/11/revisions/3.json](https://forum.phoenix.money/posts/11/revisions/3.json) | `4b2d0217bdb2dd86a9fa9fc8583c945e04f7d01d73091aa05681ac7c1a4f594c` |
| `10` | `#1` | `0xphilipp` | `v4` | `2025-12-11T18:19:58.093Z` | [https://forum.phoenix.money/posts/11/revisions/4.json](https://forum.phoenix.money/posts/11/revisions/4.json) | `aeed8fb6b5fcec090dfa050fc5f4dcabbaf928531420646b229628060fe6a763` |
| `15` | `#1` | `rose` | `v2` | `2025-11-27T10:57:00.261Z` | [https://forum.phoenix.money/posts/33/revisions/2.json](https://forum.phoenix.money/posts/33/revisions/2.json) | `7e9388d8ea9530458e4fcbd359e0a50e094fb3f3fb412d831506cb59666688ac` |
| `16` | `#1` | `charleskim` | `v2` | `2026-01-19T08:15:32.141Z` | [https://forum.phoenix.money/posts/34/revisions/2.json](https://forum.phoenix.money/posts/34/revisions/2.json) | `aca3de638bff5cefc74626dd3044ebaa0a73a3dad7af80e8b31087855463e26b` |
| `16` | `#1` | `charleskim` | `v3` | `2026-01-19T08:16:14.803Z` | [https://forum.phoenix.money/posts/34/revisions/3.json](https://forum.phoenix.money/posts/34/revisions/3.json) | `310e7af974e733b946f93331a381deec67c5616020f44c35acea0629680cb011` |
| `16` | `#1` | `charleskim` | `v4` | `2026-01-20T04:24:34.338Z` | [https://forum.phoenix.money/posts/34/revisions/4.json](https://forum.phoenix.money/posts/34/revisions/4.json) | `cd49075d0e91674269db51615713fd7227f38f59e81b34cafffe1474f96c9cbf` |
| `16` | `#1` | `charleskim` | `v5` | `2026-01-20T04:24:34.695Z` | [https://forum.phoenix.money/posts/34/revisions/5.json](https://forum.phoenix.money/posts/34/revisions/5.json) | `64cf0dddaaa53f380387879148ff90fd56dea3b88a2235ba547052729a0cafdf` |
| `21` | `#1` | `charleskim` | `v2` | `2026-01-24T08:09:41.893Z` | [https://forum.phoenix.money/posts/60/revisions/2.json](https://forum.phoenix.money/posts/60/revisions/2.json) | `9bfb8ed8560fb4ce4ee0f1fa8c27f9c3a2fbb96f0d54e1b63beffcc7852f7107` |
| `22` | `#1` | `elster` | `v2` | `2026-01-24T04:32:06.777Z` | [https://forum.phoenix.money/posts/61/revisions/2.json](https://forum.phoenix.money/posts/61/revisions/2.json) | `6bfb427f276683a747adea442d26bd163f23dd5371b2bb2401e281ce9abb6d16` |
| `29` | `#1` | `rose` | `v2` | `2026-03-05T07:24:24.576Z` | [https://forum.phoenix.money/posts/87/revisions/2.json](https://forum.phoenix.money/posts/87/revisions/2.json) | `c6c54c9b4e9521c434843ece376ec2e7fbc92aaf0e5a30f89f82d4266184eb97` |
| `29` | `#1` | `rose` | `v3` | `2026-03-05T07:47:34.693Z` | [https://forum.phoenix.money/posts/87/revisions/3.json](https://forum.phoenix.money/posts/87/revisions/3.json) | `6aaa0129579e9942248a85c538b072591a98340fb60f325face8c2c925e0c681` |
| `29` | `#1` | `rose` | `v4` | `2026-03-13T11:17:56.577Z` | [https://forum.phoenix.money/posts/87/revisions/4.json](https://forum.phoenix.money/posts/87/revisions/4.json) | `2dba48ed5dd601e945f5e1454cb2a5530f885f3c63f7293c0fa081b74846428f` |
| `30` | `#1` | `phoenixpinion` | `v2` | `2026-03-05T23:55:27.998Z` | [https://forum.phoenix.money/posts/88/revisions/2.json](https://forum.phoenix.money/posts/88/revisions/2.json) | `d2a2107dc9c3b619b227d7a33f79a5e1be729728a903d83db1103a45eff7633e` |
| `32` | `#1` | `rose` | `v2` | `2026-04-20T04:45:23.687Z` | [https://forum.phoenix.money/posts/108/revisions/2.json](https://forum.phoenix.money/posts/108/revisions/2.json) | `f4db6e44961c6d9dccd4413c0774ee6933d8711bab54a4979a10c3b0272c382d` |
| `32` | `#1` | `rose` | `v3` | `2026-04-20T11:57:54.835Z` | [https://forum.phoenix.money/posts/108/revisions/3.json](https://forum.phoenix.money/posts/108/revisions/3.json) | `628c8a85a35d01cf657ed407fefd06ff195387f9c7a7c559c278a9b7b86e227c` |
| `32` | `#1` | `rose` | `v4` | `2026-08-29T00:53:46.994Z` | [https://forum.phoenix.money/posts/108/revisions/4.json](https://forum.phoenix.money/posts/108/revisions/4.json) | `05d02b0f1b77f70dce0f0b6d4603c04417772f4c4dcac9edc25e58490045f5ee` |
| `38` | `#1` | `rose` | `v2` | `2026-07-16T10:01:37.774Z` | [https://forum.phoenix.money/posts/122/revisions/2.json](https://forum.phoenix.money/posts/122/revisions/2.json) | `d5d8e34d62df1516bbf1b10bf42611c60e6a8d02b6659a01570f8a1f54fdb4db` |
| `38` | `#1` | `rose` | `v3` | `2026-07-16T10:02:46.107Z` | [https://forum.phoenix.money/posts/122/revisions/3.json](https://forum.phoenix.money/posts/122/revisions/3.json) | `cb82de3507c98c28456933f6cef0994858a99d5f84ec71e9665c674e5e765198` |
| `38` | `#1` | `rose` | `v4` | `2026-07-16T10:03:31.759Z` | [https://forum.phoenix.money/posts/122/revisions/4.json](https://forum.phoenix.money/posts/122/revisions/4.json) | `f63f0fca9cb3f65d815a75f75bb1820164921fe22f17f0d0cf04d9ab5f8ab314` |
| `38` | `#1` | `rose` | `v5` | `2026-07-17T07:36:19.562Z` | [https://forum.phoenix.money/posts/122/revisions/5.json](https://forum.phoenix.money/posts/122/revisions/5.json) | `6890bc2a91a9b6d7ccb340423c3b67f1c77d9ac3d32d666295a9a3e41fbc1986` |
| `42` | `#1` | `0xphilipp` | `v2` | `2026-09-11T08:57:14.751Z` | [https://forum.phoenix.money/posts/127/revisions/2.json](https://forum.phoenix.money/posts/127/revisions/2.json) | `8f42dee80e75315a96660cf22d74640cb69aaa04d4fee545a7fae733f11198f9` |
| `42` | `#1` | `0xphilipp` | `v3` | `2026-09-11T10:18:16.613Z` | [https://forum.phoenix.money/posts/127/revisions/3.json](https://forum.phoenix.money/posts/127/revisions/3.json) | `564fc0ee65a0a6fad3dab80f48b2c50ac67471910cd5d6e760d7027dae6ba917` |
| `42` | `#1` | `0xphilipp` | `v4` | `2026-09-11T10:26:24.089Z` | [https://forum.phoenix.money/posts/127/revisions/4.json](https://forum.phoenix.money/posts/127/revisions/4.json) | `7d4278aa37b1aa71dd2dbf4dc21dedbd581631d469051b022d16233091d541ac` |
| `45` | `#1` | `0xphilipp` | `v2` | `2026-10-06T01:04:59.723Z` | [https://forum.phoenix.money/posts/136/revisions/2.json](https://forum.phoenix.money/posts/136/revisions/2.json) | `8b12d443babf4fabbf94bbed3f47980fca74d3c966238acca1486dd9c666ebee` |
| `47` | `#1` | `0xphilipp` | `v2` | `2026-10-16T12:20:08.973Z` | [https://forum.phoenix.money/posts/139/revisions/2.json](https://forum.phoenix.money/posts/139/revisions/2.json) | `51fb5f28e5bb52d0c61f2aa7527e2d1ac615395be960cd4c72f1ec265dd0ebbc` |
| `47` | `#1` | `0xphilipp` | `v3` | `2026-10-16T14:13:21.171Z` | [https://forum.phoenix.money/posts/139/revisions/3.json](https://forum.phoenix.money/posts/139/revisions/3.json) | `459c5d07db0b56576a059917ccd3cb6d315e0cfc3f25fd27d4bd6ce68273e8b8` |
| `47` | `#1` | `0xphilipp` | `v4` | `2026-10-19T09:11:56.264Z` | [https://forum.phoenix.money/posts/139/revisions/4.json](https://forum.phoenix.money/posts/139/revisions/4.json) | `6cf3317558c030d6445b5b0a2c6ad333d34b8546ef2193a3d1778e51ffec9bdb` |
| `47` | `#1` | `0xphilipp` | `v5` | `2026-10-23T02:20:07.043Z` | [https://forum.phoenix.money/posts/139/revisions/5.json](https://forum.phoenix.money/posts/139/revisions/5.json) | `15557db9d781ff088ced771447867b29c3b6a96930af9e5ddd05813e6befeff9` |
| `70` | `#1` | `vini` | `v2` | `2026-11-04T00:22:08.478Z` | [https://forum.phoenix.money/posts/289/revisions/2.json](https://forum.phoenix.money/posts/289/revisions/2.json) | `76536a85f29955acb0542db56b83d43ef67ba9d9ff16ead9896b6df3e8f0738f` |
| `72` | `#1` | `terra1hr7svdp2rga9vf3ry95sx7g5wyspgwmg94qac8` | `v2` | `2026-11-14T02:06:14.979Z` | [https://forum.phoenix.money/posts/305/revisions/2.json](https://forum.phoenix.money/posts/305/revisions/2.json) | `21adfc5b122bc4769f2a0dfc2519ad0ededc535a978dfe73ca983e732fa39b9c` |
| `77` | `#1` | `vegas` | `v2` | `2026-11-17T09:19:48.611Z` | [https://forum.phoenix.money/posts/333/revisions/2.json](https://forum.phoenix.money/posts/333/revisions/2.json) | `e2768f869e08867dd082af603890910da701c3bd456d3856894aabb1e4513379` |
| `83` | `#1` | `leninluna` | `v2` | `2026-11-27T10:20:40.867Z` | [https://forum.phoenix.money/posts/385/revisions/2.json](https://forum.phoenix.money/posts/385/revisions/2.json) | `057c927b83a85228e9b90bc655caeb9836eb98160d713dd42fb8ca421452a91a` |
| `85` | `#1` | `igorsoares62` | `v2` | `2026-11-27T11:15:28.886Z` | [https://forum.phoenix.money/posts/387/revisions/2.json](https://forum.phoenix.money/posts/387/revisions/2.json) | `4add3d3dedecde5a3d4ecc8364ed9b97715249ab62a012e973932f3209f073db` |
