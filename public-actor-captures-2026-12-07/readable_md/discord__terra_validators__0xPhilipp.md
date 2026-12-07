# 0xPhilipp — Discord — Terra Validators (976127574252060703)

- **Captured UTC:** `2026-12-07T16:01:15.445Z`
- **Account:** `0xphilipp` (ID: `690642399222825031`)
- **Messages:** `215` (reported: `215 Results`)
- **Date Range (UTC):** `2022-05-27T06:39:54.544Z` → `2026-12-07T12:14:25.108Z`

---

### `2022-05-27T06:39:54.544Z` | `#👋🏼│newcomers` | msg `979635041128816680`

*(media/attachment only)*

### `2022-05-29T09:16:12.232Z` | `#👋🏼│newcomers` | msg `980399149734301816`

*(media/attachment only)*

### `2022-05-29T14:45:49.956Z` | `#🚀│mainnet-bot` | msg `980482103521198170`

$status

### `2022-05-29T15:48:32.336Z` | `#🚀│mainnet-bot` | msg `980497884086681620`

$status <@690642399222825031>

### `2022-05-29T15:48:42.815Z` | `#🚀│mainnet-bot` | msg `980497928038789180`

$help

### `2022-05-29T15:49:48.329Z` | `#🚀│mainnet-bot` | msg `980498202824417381`

$help

### `2022-05-29T15:50:22.557Z` | `#🚀│mainnet-bot` | msg `980498346387050596`

$terravaloper13fkxypqa0e3lvzu2fay7mslc2xsghv26a3a7jl <@690642399222825031>

### `2022-05-29T15:53:08.208Z` | `#🚀│mainnet-bot` | msg `980499041177702450`

$status <@690642399222825031>

### `2022-05-29T18:49:53.957Z` | `#🚀│mainnet-bot` | msg `980543524913156187`

$status <@690642399222825031>

### `2022-05-29T20:02:37.402Z` | `#🚀│mainnet-bot` | msg `980561826527985674`

$status <@690642399222825031>

### `2022-05-29T20:02:44.067Z` | `#🚀│mainnet-bot` | msg `980561854483025980`

$status

### `2022-05-30T09:07:17.457Z` | `#validator-architecture` | msg `980759294591000586`

Wouldn't it be possible to disallow new delegations to a validator that has more than 25% voting power? Sure they can reach more than 25% by others undelegating, but would reduce the risk of a chain halt like on testnet.

### `2022-05-30T09:17:42.859Z` | `#validator-architecture` | msg `980761917717106728` *(edited `2022-05-30T09:18:19.671Z`)*

but 4 validators with each 25% will be a lot harder (100% voting power). Or is it really enough to just have validators with a total of more than 33% voting power to go offline?

### `2022-06-07T19:37:55.355Z` | `#💬│general-chat` | msg `983817101162737705`

Hi all, 

I'm Philipp from Eris Protocol, and we are just in progress for starting our first onboarding round of new validators to our liquid staking protocol. Here is the application form - we did not want to rush it out and you have 10 days to fill it out:
https://forms.gle/C1SodiUfUS6Bh9K27

If you have any questions, please let me know.

Best Philipp

[embed: ERIS - Amplified LUNA - Terra 2 Validator application - Round 1](https://forms.gle/C1SodiUfUS6Bh9K27)

### `2022-06-21T20:55:34.881Z` | `#issues` | msg `988910074749681674`

There seems to be an issue with the pisco-lcd

[attachment: `unknown.png`](https://cdn.discordapp.com/attachments/976143085719400489/988910074133114900/unknown.png?ex=6b17c606&is=6b167486&hm=07056e8b8fa96d628f494d5f8de2e438553e31be15ffda802f35229959fbce92&)

### `2022-09-20T15:45:20.705Z` | `#💬│general-chat` | msg `1021809297006534702` *(reply to `1009501821699620907`)*

<@400514913505640451> <@263895744556040192> - is there some news about the gas price reduction? I would really prefer .007 luna. Currently a lot of small defi operations already cost 0,5 - 1 $ or more. And we need to bring more transactions to Terra without being too cheap for spam attacks.

### `2022-10-14T20:44:06.319Z` | `#🔵│node-operators` | msg `1030581791255449730` *(reply to `1030581700029325373`)* *(edited `2022-10-14T20:44:29.849Z`)*

man dont give me heart attacks 😂

### `2022-10-14T20:48:23.666Z` | `#🔵│node-operators` | msg `1030582870646984814` *(reply to `1030581700029325373`)*

ps who audited the code 😂

### `2022-10-18T12:57:53.317Z` | `#🌉│relayers` | msg `1031914015443660840`

Hey all relayers. 

We are currently working on bringing ampLuna to all cosmos chains. And it would be awesome if you could also setup your relaying operation for any CW20 ICS-20 Token Transfer.

In the first iteration we have onboarded transfers from Terra to: Kujira, Osmosis, Juno

These are the package filters, I will update it regularly, as we will add on more and more chains and also bring other amp[TOKEN]s back to Terra. While right now we are using our own deployment of the ICS-20 contract, we plan to transfer it to governance and open up any CW20 token to use it. That means all projects can use this ibc-ics20 soon without too much setup and bring their tokens to other chains. The package filters will be the same for all CW20 transferred out of Terra. 

While I also tried setting up CW20 transfers to Terra Classic, there is an issue with the IBC version on Terra Classic and with the next update in december it will probably be available.

I have some small relayers running, but this is far from volume ready and would be really awesome if you could also add it to your hermes config.

Transfers can be tested here: https://ics20-transfers.bridge-web-app.pages.dev/ , big thank you <@514341581554319361> for the integration!

id = 'phoenix-1'
# CW20 to Osmosis
['wasm.terra1e0mrzy8077druuu42vs0hu7ugguade0cj65dgtauyaw4gsl4kv0qtdf2au', 'channel-26'],
# CW20 to Kujira
['wasm.terra1e0mrzy8077druuu42vs0hu7ugguade0cj65dgtauyaw4gsl4kv0qtdf2au', 'channel-28'],
# CW20 to Juno
['wasm.terra1e0mrzy8077druuu42vs0hu7ugguade0cj65dgtauyaw4gsl4kv0qtdf2au', 'channel-32'],
# Juno-CW20 on Terra to Juno
['transfer', 'channel-33'], 

id = 'kaiyo-1'
# Terra-CW20 on Kujira to Terra
['transfer', 'channel-36'], 

id = 'juno-1'
# Terra-CW20 on Juno to Terra
['transfer', 'channel-153'], 
# CW20 to Terra
['wasm.juno1v4887y83d6g28puzvt8cl0f3cdhd3y6y9mpysnsp3k8krdm7l6jqgm0rkn','channel-154']

id = 'osmosis-1'
# Terra-CW20 on Osmosis to Terra
['transfer', 'channel-341'],

### `2022-10-18T13:29:08.482Z` | `#🌉│relayers` | msg `1031921880455721030` *(reply to `1031920342232469595`)*

Yeah I understand, that is why we will be using some of the Builder Mining Allocation if our application will be approved to run the infra, and try to get our whitelisted validators to support us. The only incentives I can provide you right now is, that you can fill out our application form and onboard you with the next wave.

But I also think, that this has a big advantage for the whole Terra Ecosystem, when CW20 can be imported / exported and I want to set it up, so that it is not project specific, but all chains at once, so nobody needs to redo all the work of setting it up and integrating it into their application.

I think not funding relayers by some incentives is the biggest drawdown of IBC right now, and I think connected chains should commit funds to secure a stable relaying operation.

### `2022-10-18T13:52:14.561Z` | `#🌉│relayers` | msg `1031927694092423309` *(reply to `1031922707345981500`)* *(edited `2022-10-18T13:52:26.614Z`)*

Yeah I am doing that, could you still please allow the packages for better testing? We do not expect high transfer counts and infra load right now.

### `2022-10-18T13:57:43.764Z` | `#🌉│relayers` | msg `1031929074869862551` *(reply to `1031914015443660840`)*

Hi all eris whitelisted validators,

it would be great if you could setup the package filters as described in the referenced post. We do not expect high volume or infra load as we need it for some more stable testing.

While we push for ICS20 adoption, this will help the Terra and Cosmos ecosystem, by allowing transfers of any CW20 token between chains in the future without needing projects on setting it up.

<@400514913505640451> , <@146800061689495552> , <@737632895715246161> , <@870815090650263653> , <@828271729834459217> , <@394997549452492802> , <@214122148539662337> , <@550381559145037864> , <@228191281761746944> , <@696186010328891392> , <@743120422555353128> , <@392674350039564297> , <@690929632634994798> 

Best Philipp

### `2022-11-07T20:05:33.188Z` | `#💬│general-chat` | msg `1039269398055235644`

Okay, so the endpoint https://phoenix-fcd.terra.dev/v1/txs/gas_prices has 0.015, but when using that price: insufficient fees; got: 13453uluna required: 134526uluna: insufficient fee

### `2022-11-07T22:19:11.867Z` | `#💬│general-chat` | msg `1039303030832648303` *(reply to `1039293625504374875`)*

same issue

### `2022-11-07T22:20:14.798Z` | `#💬│general-chat` | msg `1039303294784372877`

https://station.terra.money/rewards

[embed: Terra Station](https://station.terra.money/rewards)

### `2022-11-07T22:20:16.948Z` | `#💬│general-chat` | msg `1039303303802134590` *(edited `2022-11-07T22:20:57.532Z`)*

same issue in terra station

### `2022-11-07T22:20:20.694Z` | `#💬│general-chat` | msg `1039303319513997403`

hit withdraw rewards

### `2022-11-07T22:20:25.983Z` | `#💬│general-chat` | msg `1039303341697675284`

insufficient fees; got: 3399uluna required: 33990uluna: insufficient fee

### `2022-11-07T22:23:36.533Z` | `#💬│general-chat` | msg `1039304140922302494` *(edited `2022-11-07T22:24:00.099Z`)*

👍🏻  okay, but this should fix the issue, that all requests through terra station and wallet connect do not work with the lower fee.

### `2022-11-28T15:15:28.604Z` | `#🌉│relayers` | msg `1046806543116550155` *(reply to `1037204392677490698`)*

normal CW20 relays are much cheaper: https://finder.terra.money/mainnet/address/terra1e0mrzy8077druuu42vs0hu7ugguade0cj65dgtauyaw4gsl4kv0qtdf2au
These are mostly to kujira.

### `2022-11-28T15:24:17.901Z` | `#🌉│relayers` | msg `1046808763149066400` *(reply to `1046807903841046558`)*

all good

### `2022-11-28T15:31:23.932Z` | `#🔵│node-operators` | msg `1046810550052593736` *(edited `2022-11-28T15:31:37.732Z`)*

any way to get a terra testnet node up and running? Polkachu's testnet state sync is currently not working.

### `2022-12-06T18:06:26.721Z` | `#🗯│governance-discussion` | msg `1049748671702499389`

We are live now: https://twitter.com/i/spaces/1OwxWwDyknwxQ?s=20

### `2022-12-07T12:19:44.793Z` | `#🗯│governance-discussion` | msg `1050023809958297650` *(reply to `1050013992896172062`)* *(edited `2022-12-07T12:19:53.700Z`)*

Hey Mb, 

our marketing calculation is based on quotes we have received from candidates that were perfectly fitting (ex-stader, ex-prism). It includes creating a marketing strategy, setup a user activation strategy, daily user interaction, community growth and includes multiple people. And in our honest opinion we would have spent more than that, as right now Terra is quite empty, so user acquisition will be very difficult in the current market and with the Terra branding.

### `2023-01-23T14:33:39.432Z` | `#💬│general-chat` | msg `1067089739359985784`

Hi all,

can someone deposit 512 LUNA on Testnet into this proposal: https://station.terra.money/proposal/pisco-1/57
We want to check if the governance has access to CW20 tokens that has been sent to the community pool address.

Best Philipp

### `2023-01-23T14:41:26.360Z` | `#💬│general-chat` | msg `1067091697797955666` *(reply to `1067089739359985784`)*

Jared has just deposited the funds.

https://station.terra.money/proposal/pisco-1/57

<@313971503945482240> <@456226577798135808> <@406845516266209280>

Can you vote for the prop on testnet?
I am checking if CW20 transfers can be executed through governance.

[embed: Station](https://station.terra.money/proposal/pisco-1/57)

### `2023-01-23T14:42:45.957Z` | `#💬│general-chat` | msg `1067092031651983410`

😄

### `2023-01-23T14:44:31.550Z` | `#💬│general-chat` | msg `1067092474541117521`

Thank you, proposal is passing!

### `2023-01-24T18:34:34.411Z` | `#💬│general-chat` | msg `1067512755801829416`

Can someone send me 10 k+ testnet luna to terra1l86ytzn2mt0h3t2sw7wks4amxvzfhw7xuv7unr? I need to test things around with proposals and need to fund them regularly.

### `2023-01-24T20:39:58.738Z` | `#💬│general-chat` | msg `1067544315116666921` *(reply to `1067544248200736878`)*

thank you vini!

### `2023-01-24T21:15:17.635Z` | `#💬│general-chat` | msg `1067553202414829669` *(reply to `1067544402744061972`)*

https://tenor.com/view/worstdealever-gif-23135064

[embed: https://tenor.com/view/worstdealever-gif-23135064](https://tenor.com/view/worstdealever-gif-23135064)

### `2023-03-01T07:27:29.132Z` | `#💬│general-chat` | msg `1080390840775618631`

.:: ERIS | Vote and Earn!

Dear validators,

it is time to vote again! 

Not on a governance proposal, but on your own delegations from ERIS Protocol.

We have launched the first market based delegation framework and you can participate and receive more delegations.

It is simple and you will still be able to get the best-in-class LSD APY while locking funds:

1. Get ampLUNA
2. Lock ampLUNA
3. Cast Vote for yourself

https://www.erisprotocol.com/terra/amp-governance/delegations

Vote until Sunday the 5th to be included in the epoch of March.
You can even get a small bonus for voting!
https://coinhall.org/rewards/terra1pdzegx9kldlztr22yxh4mtn4quh78rm6vs2cky388fz8u39s5tesu9wthv

If you are not yet listed in our validators list, please contact me.

Best regards
ERIS Protocol Team

TG: https://t.me/philipp_erisprotocol
Twitter: https://twitter.com/eris_protocol
URL: www.erisprotocol.com

### `2023-04-10T20:20:00.097Z` | `#💬│general-chat` | msg `1095080765437517954` *(edited `2023-04-10T20:29:39.368Z`)*

What is up with all the validators? 106 not voting. Show some flag and vote yes or no.

Voting abstain shows either that the prop is not convincing, or you are playing the validator game of "best not make any decision".

The ask size was increased (in LUNA amount) from the last prop and the scope is kept the same. An interesting address (terra1...4xws) vetoed the last prop and I would guess that the vote would be the same today.

Here are the reasons why I vote NO, as I don't see a way to attract enough liquidity and users for real privacy based on the current market data. 24k RED-LUNA liquidity, ~6500 $ Protocol TVL, not a high usage. https://commonwealth.im/terra/discussion/10567-revised-redacted-grant-proposal?comment=58205

Vote YES or NO here: https://station.terra.money/proposal/phoenix-1/4714

[attachment: `image.png`](https://cdn.discordapp.com/attachments/976127575158042650/1095080765626273883/image.png?ex=6b17bdb0&is=6b166c30&hm=7b0856a384ccef946db45f481db5e96db585e38878675e0202bdb4136a8c32dd&)

### `2023-04-10T20:45:19.723Z` | `#🗯│governance-discussion` | msg `1095087139210920117`

What is up with all the validators? 106 not voting. Show some flag and vote yes or no.

Voting abstain shows either that the prop is not convincing, or you are playing the validator game of "best not make any decision".

The ask size was increased (in LUNA amount) from the last prop and the scope is kept the same. An interesting address (terra1...4xws) vetoed the last prop and I would guess that the vote would be the same today.

Here are the reasons why I vote NO, as I don't see a way to attract enough liquidity and users for real privacy based on the current market data. 24k RED-LUNA liquidity, ~6500 $ Protocol TVL, not a high usage. https://commonwealth.im/terra/discussion/10567-revised-redacted-grant-proposal?comment=58205

Vote YES or NO here: https://station.terra.money/proposal/phoenix-1/4714

[attachment: `image.png`](https://cdn.discordapp.com/attachments/976145389814157322/1095087139470970880/image.png?ex=6b17c39f&is=6b16721f&hm=bf52f5d9fa80d5c11131a3266841c2112d3624d5aaa4140b1c49ea4cf4ca9a1f&)

### `2023-04-11T13:26:56.005Z` | `#🗯│governance-discussion` | msg `1095339201286910104` *(reply to `1095338499378516050`)*

I have counted abstain votes as not voting, as it is an issue that we have more abstains than yes votes.

### `2023-04-20T05:10:03.436Z` | `#🔵│node-operators` | msg `1098475649099907214`

does it take differently long between nodes and validators?

### `2023-04-20T05:10:33.157Z` | `#🔵│node-operators` | msg `1098475773758804051` *(edited `2023-04-20T05:11:09.619Z`)*

for me it took only 1-2 min (for a normal node)

### `2023-04-20T05:17:35.214Z` | `#🔵│node-operators` | msg `1098477543994175599` *(reply to `1098477470375739482`)*

sorry I am still a noob, what tool is this?

### `2023-04-20T06:01:51.441Z` | `#🔵│node-operators` | msg `1098488685017698315`

its on

### `2023-04-20T06:09:50.777Z` | `#🔵│node-operators` | msg `1098490695498608660`

<@394997549452492802> y u always need to break lcd api?

### `2023-04-20T06:09:55.834Z` | `#🔵│node-operators` | msg `1098490716709191731`

😂  jk

### `2023-04-25T15:06:39.146Z` | `#🚀│mainnet-bot` | msg `1100437726517543073`

$status

### `2023-04-25T15:15:41.516Z` | `#🚀│mainnet-bot` | msg `1100440001382199346`

$help

### `2023-04-25T15:16:15.915Z` | `#🚀│mainnet-bot` | msg `1100440145662066688`

$terravaloper1pet430t7ykswxuyhh56d4gk6rt7qgu9as6a5r0 <@690642399222825031>

### `2023-04-25T17:02:04.122Z` | `#🚀│mainnet-bot` | msg `1100466771972079758`

$status

### `2023-06-09T01:32:45.770Z` | `#🔵│node-operators` | msg `1116540358445240320` *(reply to `1116505574021017601`)*

What does that mean? 
"This update is not consensus breaking. However, the bug and vulnerability during upgrade is consensus breaking." So the consensus can be broken until we have 33% VP with the new version?

### `2023-07-18T11:50:00.454Z` | `#🔵│node-operators` | msg `1130828819926880256` *(reply to `1128516641706217633`)* *(edited `2023-07-18T11:50:32.659Z`)*

I think "v2.4", please correct me if I am wrong. That is the name here: https://station.terra.money/proposal/phoenix-1/4737

### `2023-08-08T15:10:24.049Z` | `#🚀│mainnet-bot` | msg `1138489395717099520`

$status

### `2023-08-09T07:52:20.474Z` | `#🗯│governance-discussion` | msg `1138741542278922331`

I think we should move away from single project/team funding and better to fund TFL to run RFPs for project groups. 

E.g. look at how neutron is selecting audit vendors for their chain. It’s not based on clout but based on metrics and deliverables.

Terra is like the Wild West and while we don’t have any kind of set rules like a constitution, many don’t follow basic structure like vesting, milestones, deliverables, RoI or Public Good.

And we are setting precedent after precedent that it is okay for us.

### `2023-10-18T11:39:20.150Z` | `#💬│general-chat` | msg `1164165817932456007`

damn nice

### `2023-10-18T11:46:30.367Z` | `#💬│general-chat` | msg `1164167622393331802`

should normal nodes be upgraded to 2.5.2 or is 2.5.1 fine for them?

### `2023-10-18T11:47:02.767Z` | `#💬│general-chat` | msg `1164167758288801833` *(edited `2023-10-18T11:47:11.269Z`)*

does it include the fix for the iavl asynchronicity issue?

### `2023-10-18T14:33:04.727Z` | `#💬│general-chat` | msg `1164209541777457172` *(reply to `1164201962007449731`)*

do your fixes still work for 2.5.2 then I manually apply them

### `2023-12-28T23:01:08.162Z` | `#💬│general-chat` | msg `1190066937028415518` *(reply to `1189913582561927251`)*

lots of such messages on nodes: 
"total size of proposal block parts exceeds maximum block bytes (1006464 > 1000000)"

is there a recommendation for updating max block bytes?

### `2024-01-08T21:59:50.133Z` | `#🚀│mainnet-bot` | msg `1194037776778268732`

$help

### `2024-01-08T22:00:17.800Z` | `#🚀│mainnet-bot` | msg `1194037892822077520`

$terravaloper1vm5azhvaxeanc7auxh02y8jmxrk8tj93f43e7j <@690642399222825031>

### `2024-01-08T22:00:30.049Z` | `#🚀│mainnet-bot` | msg `1194037944198123612`

$status

### `2024-01-08T22:00:46.794Z` | `#🚀│mainnet-bot` | msg `1194038014431744163`

$status <@690642399222825031>

### `2024-01-08T22:01:35.464Z` | `#🚀│mainnet-bot` | msg `1194038218568519830`

$help

### `2024-01-08T22:01:48.731Z` | `#🚀│mainnet-bot` | msg `1194038274214334596`

$terravaloper13fkxypqa0e3lvzu2fay7mslc2xsghv26a3a7jl delete

### `2024-01-08T22:02:03.974Z` | `#🚀│mainnet-bot` | msg `1194038338148106300`

$status @xPhilipp | Eris Protocol

### `2024-01-08T22:02:12.954Z` | `#🚀│mainnet-bot` | msg `1194038375812968570`

$status <@690642399222825031>

### `2024-01-28T16:46:07.478Z` | `#🚀│mainnet-bot` | msg `1201206586153107598`

$status

### `2024-03-14T16:55:20.816Z` | `#🔵│node-operators` | msg `1217878748838236160` *(reply to `1217878330158874635`)*

dont have it

### `2024-05-04T16:51:22.548Z` | `#🗯│governance-discussion` | msg `1236359530615410688`

I believe the prop 4811 is wrong. The denom can't be a cw20, that will not work for a "native alliance".

<@191557244159131648> pls confirm.

https://station.terra.money/proposal/phoenix-1/4811

### `2024-05-28T14:28:27.578Z` | `#🗯│governance-discussion` | msg `1245020873358970940`

Hey Validators, 

we have just posted a proposal to build a ve(3,3) model to attract Liquidity back to Terra. Currently Commonwealth has some load issues, so if you can't display or read the proposal, we have put up a secondary source up on medium: https://medium.com/@eris_protocol/terra-liquidity-alliance-8502ae9a12dd. You can comment here if you have feedback, questions or suggestions.

Would be great to get some feedback before putting it on the chain.

Commonwealth: https://commonwealth.im/terra/discussion/20123-terra-liquidity-alliance

### `2024-12-22T13:05:02.860Z` | `#💬│general-chat` | msg `1320376558095171669` *(edited `2024-12-22T13:05:20.677Z`)*

Hi validators,

Phoenix Directive has posted the on-chain governance proposal to ask the Axelar Multi-Sig to reenable IBC transfers to Terra. This is the required next step to resolve the Axelar IBC exploit to restore the asset missmatch between Terra and Axelar. If you are also validating on Axelar, we would appreciate your support!

As we are not in the Axelar Validator channel, sharing this message to the Axelar validator chat would also help!

- https://axelarscan.io/proposal/276
- https://www.mintscan.io/axelar/proposals/276
- https://wallet.keplr.app/chains/axelar/proposals/276

<@690929632634994798> <@376743930839957505> <@406845516266209280> <@870815090650263653> <@345183403529994242> <@889984708811849760> <@919895932315787264> <@1073588951505449001> <@600228608866385923> <@433603716931911691> <@595522084130652171> <@610653005682835478> <@828115529394815037> <@392674350039564297>

### `2024-12-23T17:46:07.893Z` | `#🔵│node-operators` | msg `1320809683036143688` *(reply to `1320760647990120489`)*

Did the burn work correctly on testnet?

### `2025-01-02T11:26:30.768Z` | `#💬│general-chat` | msg `1324338027505385562` *(reply to `1324332139336175678`)*

Wow that looks really awesome 🔥

### `2025-01-03T17:22:58.926Z` | `#validator-architecture` | msg `1324790123807772683` *(reply to `1324781576755609700`)* *(edited `2025-01-03T17:23:06.314Z`)*

There is currently a build issue we investigate. 

The published binary has an issue and we are in progress of rebuilding & testing it. You need to manually build it on your machine, or make sure that your environment is alpine:3.18 or lower as a base image and using a custom install of go 1.22.3

I will update shortly when the new binary is available and tested.

### `2025-01-03T17:42:32.304Z` | `#validator-architecture` | msg `1324795045311676519` *(reply to `1324790123807772683`)* *(edited `2025-01-03T17:43:09.095Z`)*

New release has been published.

This is only relevant for nodes, that have the mentioned issue, or use cosmovisor to auto download the version: https://github.com/phoenix-directive/core/releases/tag/v2.13.2

### `2025-01-03T19:19:47.871Z` | `#💬│general-chat` | msg `1324819521453686866` *(reply to `1324815172803493948`)*

The published binary has an issue. You need to manually build it on your machine, or make sure that your environment is alpine:3.18 or lower as a base image and using a custom install of go 1.22.3. Here are also the new binaries published: https://github.com/phoenix-directive/core/releases/tag/v2.13.2

### `2025-02-04T14:09:49.321Z` | `#🚀│mainnet-bot` | msg `1336337925180358757`

$status <@690642399222825031>

### `2025-02-04T14:10:07.871Z` | `#🚀│mainnet-bot` | msg `1336338002984702063`

$status

### `2025-03-31T15:30:41.558Z` | `#🚀│mainnet-bot` | msg `1356289609545285672`

$status

### `2025-07-07T18:40:19.880Z` | `#🚀│mainnet-bot` | msg `1391851344515563744`

$consensus

### `2025-07-07T18:40:58.103Z` | `#🚀│mainnet-bot` | msg `1391851504834449522`

$status

### `2025-08-21T14:01:29.634Z` | `#💬│general-chat` | msg `1408088626729979995`

We have launched a Vote Aggregation Protocol on Terra!
Amplification would be appreciated!

https://x.com/votion_money/status/1957784032994857406

[embed: https://twitter.com/votion_money/status/1957784032994857406](https://twitter.com/votion_money/status/1957784032994857406)

### `2026-10-26T13:40:43.833Z` | `#🗯│governance-discussion` | msg `1564272571535597680` *(reply to `1564267806487347222`)* *(edited `2026-10-26T13:42:03.122Z`)*

Interesting interpretation that appointing an independent Emergency Supervisor to resolve an internal Foundation deadlock is somehow a “network takeover.”

This dispute has been ongoing for months. The permanent supervisor was never proposed as a solution and, importantly, does not have the authority to remove directors or resolve the underlying structural deadlock. And also can’t even be contacted without a 3/4 vote.

The proposal was shared internally, and every PF Director had the opportunity to provide feedback. Instead, the need for intervention was disputed, resulting in yet another deadlock. All four directors have acknowledged the need for an Emergency Supervisor.

I fully support an independent review of all directors, including myself. But if this level of scrutiny is applied to me, the same standards must apply to Vini and everyone else.

Finally, I strongly disagree with characterizing moderation against doxxing, harassment, and personal vendettas as suppression of discussion. Legitimate criticism and accountability are welcome. Personal attacks that have gone far beyond reasonable governance debate are not.

If Smart Stake supports a comprehensive independent review, I struggle to understand why it would veto the very mechanism provided by PF’s Bylaws to resolve such disputes.

### `2026-10-26T14:03:10.008Z` | `#🗯│governance-discussion` | msg `1564278217802780695`

<@400514913505640451>: Network takeover by a text proposal? Not sure where you got that idea, but it feels like your opinion has been heavily influenced by private messages you may have received. The question from <@727571567587885118> about transparency on this matter remains unanswered. You have been alleging vote solicitation, while it looks like your own vote may have been solicited.

If Rose and Vini believe the Emergency Supervisor would not follow due and fair process, the Supervisor’s report would be submitted to Terra Governance anyway, as that would ultimately be the only way to remove a director.

But the “network takeover” argument stands on extremely weak footing. If you believe PF holds too much power over Terra, then Terra Governance should limit that power or even discontinue PF funding.

### `2026-10-26T14:42:34.421Z` | `#🗯│governance-discussion` | msg `1564288134869557401` *(reply to `1564282484131364965`)*

This is still defamatory in nature, filled with AI-generated interpretations and insinuations presented as facts. I understand that AI can make these claims sound convincing, but that doesn’t change what this is: a smear campaign with very little substance.

Conflicts of interest: The defined process is that potential conflicts are disclosed to the community members of the veto multisig, also known as the “Think Tank.” They independently review grants and have the power to veto them. As established in the Foundation’s founding framework, there are two levels of oversight: the veto multisig and Terra Governance, both of which can veto grants. If you believe a grant is inappropriate, you’re welcome to initiate a veto. But none of this addresses the actual issues raised in A272.

The same grant process has been followed throughout, with the exception of the NFT Marketplace audit grant. Of the 278 proposals, I submitted 277. I’ll let you guess which one I didn’t.

TLA: TLA is an ERIS-developed and maintained product built on technology ERIS has been developing for four years. If you have concerns about ERIS maintaining it, the easiest solution is to submit a proposal to discontinue that arrangement or propose an alternative implementation yourself.

A272 and the Emergency Supervisor: The current proposal is to appoint an independent Emergency Supervisor to investigate the dispute and recommend appropriate remedies. He will consider all perspectives, including the allegations and responses published on the forum. If he concludes that expanding the Board to five Directors is the appropriate solution, he can recommend exactly that. Nothing is predetermined.

AI is a powerful tool, but unfortunately it also makes targeted smear campaigns incredibly easy to produce. Repackaging accusations into more carefully worded questions doesn’t automatically make the underlying insinuations credible.

### `2026-10-26T14:46:29.294Z` | `#🗯│governance-discussion` | msg `1564289119998181487` *(reply to `1564288754292883493`)*

What multi sig? I certainly don’t manage ‚gravedigger‘ or are involved in any way there

### `2026-10-26T14:48:11.577Z` | `#🗯│governance-discussion` | msg `1564289549004443669` *(reply to `1564289357442191394`)*

Just as made up as many of the other things from ai.

### `2026-10-26T14:48:43.869Z` | `#🗯│governance-discussion` | msg `1564289684446646325` *(reply to `1564288134869557401`)*

Let’s not derail this. I have answered your allegations.

### `2026-10-26T14:51:20.430Z` | `#🗯│governance-discussion` | msg `1564290341111074961` *(reply to `1564289641354498160`)*

No it isn’t, like I said it is a smear campaign. If you just post evidence this should be posted neutral. You have however added your personal biased interpretations.

### `2026-10-26T14:52:48.633Z` | `#🗯│governance-discussion` | msg `1564290711061405738` *(reply to `1564290533969633361`)*

So we now have ai making more stuff up from ai.

### `2026-10-26T14:57:24.222Z` | `#🗯│governance-discussion` | msg `1564291866965311700`

I have voted on a single grant for Eris myself, because I just have to put up so many props and also vote on them. 

That doesn’t mean the proper process wasn’t followed. It was referred to the think tank for review (which is the only documented CoI requirement)

There is no official requirement to recuse oneself for them based on our founding documents. The difference with Vinis audit grant is that both Daniel as well as vini guaranteed a recusal from Vini, which did not happen. PF is a foundation and each action is done as a whole. 

This process should be improved and I fully agreed tightened that a grant like the audit grant can’t just slip through without proper independent review.

### `2026-10-26T15:03:08.709Z` | `#🗯│governance-discussion` | msg `1564293311848521931`

Terra has a big issue, and that is that there is just not enough talented people who can do the job. If we had unlimited funding and unlimited quality resources, i would fully agree.

It’s just not the reality we live in.

PF spends around 400-500k per year on chain maintenance, marketing, 1 flagship project a year, a couple of smaller activities and community incentives.

That is way less per year compared to something like Cosmos Labs. PF is more transparent and more efficient.

### `2026-10-26T15:11:14.406Z` | `#🗯│governance-discussion` | msg `1564295349009383597` *(reply to `1564292289998622741`)*

Sure that is your personal opinion. This can also be one of the potential outcomes from the emergency supervisor.

### `2026-10-26T15:14:44.431Z` | `#🗯│governance-discussion` | msg `1564296229918081245` *(edited `2026-10-26T15:16:13.993Z`)*

What is the question? Please repeat the question, I must have missed it or not understood it.

### `2026-10-26T15:15:23.698Z` | `#🗯│governance-discussion` | msg `1564296394615820343`

The only thing misleading is your smear campaign from your ai slop site.

### `2026-10-26T15:19:10.993Z` | `#🗯│governance-discussion` | msg `1564297347960275055` *(reply to `1564297267706339390`)*

I answered them above already, why is this just copied again?

### `2026-10-26T15:19:25.501Z` | `#🗯│governance-discussion` | msg `1564297408811245722` *(reply to `1564288134869557401`)*

👆

### `2026-10-26T15:21:26.344Z` | `#🗯│governance-discussion` | msg `1564297915663392779`

I answered that ai generated text wall, if anything is open just let me know.

### `2026-10-26T15:22:42.223Z` | `#🗯│governance-discussion` | msg `1564298233923248229` *(edited `2026-10-26T15:23:06.924Z`)*

Or is this just a https://meatproxy.me/ kind of thing?

[embed: Don't be a Meat Proxy.](https://meatproxy.me/)

### `2026-10-26T22:09:02.601Z` | `#🗯│governance-discussion` | msg `1564400492640210985` *(reply to `1564381831195926560`)* *(edited `2026-10-26T22:11:58.346Z`)*

I have no control over how ampLUNA/vAMP votes.

As for TLA, I will not transfer contract ownership in the middle of an ongoing smear campaign and PF dispute. ERIS is actively developing and maintaining TLA, and I see no reason to hand over control of an ERIS product to a hostile party under these circumstances.

What is happening here has become one-sided harassment rather than a constructive governance discussion. I am not going to keep accommodating demands made under these circumstances.

If you disagree with the current arrangement, you are free to submit a governance proposal to stop incentives or propose a takeover.

You should direct your review toward A272 and the public Vini proposals and funding received by SCV. I am asking only for an emergency supervisor to examine the facts from within the organization, with an opportunity for every director to share their perspective.

### `2026-10-26T22:32:23.821Z` | `#🗯│governance-discussion` | msg `1564406369782730792` *(edited `2026-10-26T22:33:01.247Z`)*

Like I said, I have no control over it.

What I find interesting is that the entire focus seems to be on smearing me, rather than ensuring accountability and a proper, independent review of A272 and all the circumstances involved. Does nobody find the timing and direction of these attacks strange? Does nobody question whether this is being instigated?

https://dao.phoenix.money/dao/terra1k8ug6dkzntczfzn76wsh24tdjmx944yj6mk063wum7n20cwd7lxq4lppjg/proposals/A272

Especially <@400514913505640451>’s vote makes little sense to me. He is free to disagree with appointing an Emergency Supervisor, although he explicitly says he doesn’t. Instead, he characterizes a text proposal as a “network takeover”, which I find extremely difficult to understand. Whenever I respond to his allegations with explanations or evidence, those responses seem to be ignored. This is behavior I have never seen from him on any previous proposal.

As for the other No votes, several come from people who have had disagreements with me in the past or belong to an established voting bloc. For the record, I am not part of the delegation program, which Rose has been leading.

I get it. There is a long list of people who seem to think “Philipp bad”, regardless of what I actually do or contribute.

But this has gone far beyond ordinary governance disagreements. The personal attacks, harassment and doxxing have crossed a line.

All I am asking for is a fair, independent review of the facts, where every Director has an opportunity to present their side. Apparently, even that is too much to ask.

I have spent an enormous amount of time and effort fighting for Terra and keeping things moving when nobody else would. But if this is the response, and validators are unwilling to support even an independent review, I genuinely don’t see why I should continue.

At some point, I will simply stop contributing, like so many others already have. (Including within PF)

### `2026-10-26T23:01:15.612Z` | `#🗯│governance-discussion` | msg `1564413633440776384` *(reply to `1564408676213588031`)* *(edited `2026-10-26T23:01:39.975Z`)*

We have reached out with an rfp for money market and also for a dex, to tfm, to big labs, to mars, to a10 capital. I don’t remember if we reached out to more.

Either they weren’t interested, asked insane amounts, or offered developing it, but not operating it.

So any 6 figure grants we did RFPs with outreach.

### `2026-10-26T23:04:37.344Z` | `#🗯│governance-discussion` | msg `1564414479565983787`

—
I can just repreat again, I have no control over how ampluna votes and also no control over if it votes at all.

### `2026-10-26T23:22:37.651Z` | `#🗯│governance-discussion` | msg `1564419010701951048` *(reply to `1564414760668373155`)*

You have amplified and shared a website that doxxed me and is full of harassment and misrepresentations of facts. As I’ve said before, AI makes it incredibly easy to turn selective information, speculation and conspiracy theories into seemingly credible accusations.

And now you’re demanding that I abstain from voting on an independent review?

I urge you to vote YES instead. Let an independent supervisor establish the facts and hold everyone accountable, including me.

I have nothing to gain from this conflict. An independent review will uncover the truth, which is exactly what I want.

A handful of people with personal grievances are turning a request for accountability into a supposed “takeover.” But the consequences go far beyond me. This risks paralysing PF, driving ERIS away and ultimately causing enormous damage to Terra.

Who actually benefits from preventing an independent review? Certainly not me, PF, ERIS or the Terra ecosystem.

### `2026-10-26T23:53:12.965Z` | `#🗯│governance-discussion` | msg `1564426708566937713` *(reply to `1564423903516954705`)*

Yes, and the reasons why that vote failed is included in the review of the emergency supervisor too.

I do not control how ampLUNA votes, regardless of how often you suggest otherwise.

The Emergency Supervisor is the only way to allow an independent third party to examine confidential internal information and establish the facts.

I’m asking for an independent investigation, not a predetermined outcome.

### `2026-10-26T23:57:06.247Z` | `#🗯│governance-discussion` | msg `1564427687022563441` *(reply to `1564424181582536775`)*

The only one who I don’t understand or know his intentions is from <@400514913505640451> . <@727571567587885118> asked him if he was contacted by other PF directors, which hasn’t been answered.

I know that <@875319025058594896> got pressured, and I know other validators also getting attacked and pressured to vote a certain way by a coordinated effort.

### `2026-10-26T23:59:40.047Z` | `#🗯│governance-discussion` | msg `1564428332106260633`

—

If you want a proper review and an investigation establishing facts, with the potential to remove vini and me or one of them or none of them, then you should also vote YES.

### `2026-10-27T00:00:02.716Z` | `#🗯│governance-discussion` | msg `1564428427187196066`

You said your goal is to get both vini and me removed. So this is the way towards it.

### `2026-10-27T00:15:50.374Z` | `#🗯│governance-discussion` | msg `1564432401952804916` *(reply to `1564429725512900732`)*

If you want to continue making allegations against me, at least make a fair and consistent comparison. Especially given your own history.

Calling a single disputed commitment across 10–20 proposals I’ve submitted over the past four years an “established practice” is quite a stretch.

Why don’t we make a list of what every PF director has and hasn’t delivered? Better yet, extend it to every Terra governance grant and emergency allocation recipient. That list is long, includes your name, and raises far more serious questions than a project that was actually delivered.

Didn’t you receive a LUNA grant, immediately swap it for ATOM, trade with those funds, and then return only part of the LUNA after being found out, while keeping the profits? 🤔

If we’re going to discuss accountability, let’s apply the same standards to everyone.

### `2026-10-27T00:35:39.624Z` | `#🗯│governance-discussion` | msg `1564437390028705893`

No, PFC, you are the one making this about me.

Instead of supporting an independent review to establish the facts, you keep shifting the discussion to personal allegations against me.

This smear campaign against one of the last protocols still actively building on Terra is doing real damage to the ecosystem.

### `2026-10-27T02:18:42.359Z` | `#🗯│governance-discussion` | msg `1564463322298982501`

Then you need to apply the same standards to every PF director, which you clearly aren't doing.

You're selectively scrutinizing my actions while ignoring those of other directors. If your concern is genuinely about impartiality, conflicts of interest and accountability, those principles must apply equally to everyone. **These issues should be examined by an independent party, not through personal vendettas, doxxing or harassment.**

That's precisely why I'm asking for an independent review.

**Voting NO just means keeping the dysfunction, with no plan to move forward.**

### `2026-10-27T02:44:05.555Z` | `#🗯│governance-discussion` | msg `1564469711045922898` *(reply to `1564469541730525205`)*

Lol, proper governance, by someone who has been actively sharing hate, doxxing and harassments.

### `2026-10-27T02:45:34.366Z` | `#🗯│governance-discussion` | msg `1564470083546251307` *(reply to `1564469940537397350`)*

Are you voting even though you have a conflict of interest?

### `2026-10-27T02:46:49.399Z` | `#🗯│governance-discussion` | msg `1564470398257463338` *(edited `2026-10-27T02:48:26.476Z`)*

All that you are doing is stopping a proper review of real issues within the foundation, which was brought up in A272.

### `2026-10-27T03:24:44.331Z` | `#🗯│governance-discussion` | msg `1564479940013981728` *(reply to `1564479101224353814`)*

There is no seeking a removal in the proposal. It seeks the Appointment of Martin as an Emergency Supervisor.

[attachment: `image.png`](https://cdn.discordapp.com/attachments/976145389814157322/1564479939879768094/image.png?ex=6b18213c&is=6b16cfbc&hm=5a863bb044a1f53a9785bf9af2f0df01af94bdb7681ee84d2023a6aabc593d8e&)

### `2026-10-27T03:34:02.794Z` | `#🗯│governance-discussion` | msg `1564482282377449493`

Item 4 simply reiterates the powers already granted to the Emergency Supervisor under the bylaws, so that everyone voting understands the scope of those powers.

Regarding the possibility of a three-person directorship, I understand why some may see this as a potential risk.

I'm happy to put forward a Board vote right now stating that the Board will not support any Emergency Supervisor decision that would reduce the multisig to three members, and that the Supervisor should instead find a solution that respects the community's wishes to maintain more than three directors at all times.

### `2026-10-27T03:40:09.343Z` | `#🗯│governance-discussion` | msg `1564483819795390516`

read again

### `2026-10-27T03:40:13.838Z` | `#🗯│governance-discussion` | msg `1564483838648782919`

"directorship"

### `2026-10-27T04:06:38.443Z` | `#🗯│governance-discussion` | msg `1564490484964003950` *(reply to `1564484332045729936`)*

https://dao.phoenix.money/dao/terra1k8ug6dkzntczfzn76wsh24tdjmx944yj6mk063wum7n20cwd7lxq4lppjg/proposals/A291

I have voted yes on it.

### `2026-10-27T07:50:51.576Z` | `#🗯│governance-discussion` | msg `1564546911493554238` *(edited `2026-10-27T07:55:37.789Z`)*

It has been a busy year for ERIS Protocol and its team’s contributions to Terra.

https://medium.com/@eris_protocol/eris-protocol-a-year-in-review-2025-2026-2973e303bed0

### `2026-10-28T13:05:02.143Z` | `#🗯│governance-discussion` | msg `1564988364367855748` *(reply to `1564969124231118940`)* *(edited `2026-10-28T13:05:41.711Z`)*

Just to clarify, PF is a foundation, not a DAO. Adding board directors requires approval through the existing Stewardship multisig, not simply a Terra governance vote.

That is precisely why I put forward the current gov prop and the PF prop A291, committing to a minimum of five directors without allowing two individuals to retain veto power.

Yet even this commitment isn’t receiving support from those who would need to approve such a restructuring. So how exactly would your proposed expansion be implemented when 2 can block any restructuring that doesn’t fit them?

### `2026-10-28T14:35:30.778Z` | `#🗯│governance-discussion` | msg `1565011133713088529` *(reply to `1565001746072338524`)* *(edited `2026-10-28T14:46:54.168Z`)*

Your response makes the fundamental disagreement quite clear. You favour retaining veto powers, while I strongly disagree with a structure where a small subset of directors can block decisions (and accountability), especially when those are the same people currently serving as PF directors.

This is precisely why Proposal 4853 was put forward: the internal disagreements cannot be resolved within the existing structure. The proposal does not prescribe an outcome, but asks for an independent review and resolution. A 5-of-7 multisig would again allow a minority to block decisions (and accountability), despite the bylaws providing for majority decision-making.

I also don't see the practical justification for seven directors. PF has an annual budget of around $450k. Even at just $1,500/month for a basic signing role (which was already heavily contested), five directors would consume 20% of the budget, compared to 28% for seven. That's $126k annually before funding any actual operational work or chain developments. How is that a reasonable allocation of foundation funds?

And the fundamental question remains: how would you implement any restructuring when two existing directors can block it?

### `2026-10-28T15:02:59.465Z` | `#🗯│governance-discussion` | msg `1565018048807567402` *(reply to `1565016993826865163`)*

Please explain how I could control the outcome of a 3-of-5 multisig when I have exactly one vote? Any decision would still require two other directors to agree.

### `2026-10-28T15:35:56.986Z` | `#🗯│governance-discussion` | msg `1565026343131807776` *(reply to `1565018972317815055`)*

That's simply not true. Mb doesn't agree with everything I propose. We have extensive internal discussions before anything even reaches the chain or even the proposal state, and plenty of ideas never make it that far precisely because Mb isn't convinced or raises valid concerns.

His feedback is extremely valuable, and his business background makes him a very important member of PF. Just because we agree on proposals that eventually reach a vote doesn't mean we agreed on everything leading up to them.

That's what internal discussions are for.

### `2026-10-28T15:53:07.730Z` | `#🗯│governance-discussion` | msg `1565030666385756242` *(reply to `1565028051769622570`)* *(edited `2026-10-28T15:54:03.264Z`)*

You are completely ignoring what I just explained. It's called selection/survivorship bias.

### `2026-10-29T02:27:50.683Z` | `#🗯│governance-discussion` | msg `1565190397867593869` *(edited `2026-10-29T02:30:38.961Z`)*

Let’s look at why No votes actually happen.

Vini (2 No votes, 1 before the current dispute):

*** A55: Opposed adding LUNA-CAPA and ampCAPA to TLA.**
* A258: Opposed the Estima Prediction Market grant (during the current dysfunction).

Rose (8 No votes, 1 substantive disagreements before the current dispute):

* A28: Incorrect proposal setup, corrected and resubmitted as A29.
* A59, A60, A205: OTC prices had moved, making the proposals outdated.
*** A106: Genuine disagreement on removing WHALE from TLA.**
* A110: I proposed a CAPA buyback after TFL dumped 7M CAPA to support the project. The price had already recovered, so execution was no longer necessary.
* A258: Opposed the Estima Prediction Market grant (during the current dysfunction).
* A272: Opposed Vini’s removal (during the current dysfunction).

So across 345 proposals spanning multiple multisigs, we’re talking about very few substantive disagreements before the recent dysfunction.

If MB voting Yes on nearly everything makes him a “Yes man”, then by exactly the same logic, Vini and Rose are also “Yes men”.

The reality is that proposals are discussed internally, disagreements are addressed, and what reaches a vote generally already has sufficient support, unless there’s a specific reason to put a disagreement to a formal vote.

Using identical voting outcomes as evidence of a lack of independence is simply a misrepresentation of how the process works.

### `2026-10-29T02:31:40.930Z` | `#🗯│governance-discussion` | msg `1565191363593769022` *(edited `2026-10-29T02:32:29.735Z`)*

Wtf? That is just made up. Lets get an Emergency Supervisor to review that allegation

### `2026-10-29T02:32:51.218Z` | `#🗯│governance-discussion` | msg `1565191658402746389`

No this is a serious allegation, that needs to be backed by evidence and reviewed independently.

### `2026-10-29T02:36:24.082Z` | `#🗯│governance-discussion` | msg `1565192551219077201`

For the readers of this chat, I will be suggesting the removal of PFC from this discussion. He just sent me a death threat via DM, which he then later classified as "not being confused with personal harm".

### `2026-10-29T02:40:07.443Z` | `#🗯│governance-discussion` | msg `1565193488063266938` *(edited `2026-10-29T02:40:13.400Z`)*

*(media/attachment only)*

[attachment: `image.png`](https://cdn.discordapp.com/attachments/976145389814157322/1565193487161233618/image.png?ex=6b1816c7&is=6b16c547&hm=e0f409faaa18621aaa2a9024f4b41cc0761971f8f82593c6e8de1e7e7995d52a&)

### `2026-10-29T03:08:51.470Z` | `#🗯│governance-discussion` | msg `1565200719156351099` *(reply to `1565198867056689353`)*

If that’s the theory, why don’t we simply appoint an independent Emergency Supervisor who can review all internal discussions and establish what actually happened? 🤷‍♂️

Instead of speculating about people’s motives, we could have an independent party examine the facts.

Why is there so much resistance to that?

### `2026-10-29T09:50:01.058Z` | `#🗯│governance-discussion` | msg `1565301674325835876` *(reply to `1565299845621874699`)* *(edited `2026-10-29T09:51:36.018Z`)*

There was no threat of legal action. https://t.me/c/1767997115/241162

Regarding ampCAPA, maintaining and operating it is simply not profitable for the ERIS team. It requires ongoing infrastructure and operational resources, and given the hostility directed at us by parts of the Solid community back then, there is no longer a viable business case for continuing to provide those services for free and also assuming potential smart contract exploit risks.

This was a business consideration, not a threat over anyone's voting decisions. That conversation also took place over a month ago, so not even related to any vote.

We also planned to desupport other LSTs and reached out to the corresponding parties aswell.

[attachment: `image.png`](https://cdn.discordapp.com/attachments/976145389814157322/1565301673759481907/image.png?ex=6b17d2c8&is=6b168148&hm=876fe6388b52d07847b45590941b249748638dad30c813fc108366c5b9360bba&)

### `2026-10-29T10:16:56.004Z` | `#🗯│governance-discussion` | msg `1565308447900049501` *(reply to `1565303746668396679`)*

Just to clarify, I did mention the possibility of legal action, but that was specifically in relation to concerns about ongoing online harassment and the disclosure of my personal information, which I believed at the time only a handful had access to.

This had absolutely nothing to do with governance or how anyone chooses to vote. Everyone is free to disagree with me, question my decisions, or vote however they see fit.

I'd appreciate it if you didn't turn questioning your involvement into a narrative about voter intimidation. Raising concerns about harassment is not the same as pressuring someone over their voting decisions.

### `2026-10-29T12:55:20.498Z` | `#🗯│governance-discussion` | msg `1565348312637513810` *(reply to `1565344306762358947`)* *(edited `2026-10-29T12:57:12.489Z`)*

I have explained before, we don’t have any control over the final vote.

Eris team has already voted abstain. 

Just looking how our real users would like to vote, you know the real users of terra, of which some have 5 figures in Luna and use the chain daily. And provide most liquidity on terra (outside the cp).

### `2026-10-29T13:06:39.889Z` | `#🗯│governance-discussion` | msg `1565351162209636543` *(edited `2026-10-29T13:06:52.050Z`)*

Hostile takeover of what?

I can just repeat myself. Eris team and me don’t control the final vote of ampLuna.

### `2026-10-30T04:17:52.936Z` | `#🗯│governance-discussion` | msg `1565580477589626891` *(reply to `1565577569271550022`)*

In my view, repeated violations of community guidelines should be considered across communities.

He has been independently banned from multiple communities in the last few days for inappropriate behavior, despite prior and repeated warnings.

### `2026-11-05T04:49:50.611Z` | `#🗯│governance-discussion` | msg `1567762848095010912`

ERIS will vote NO WITH VETO (NWV), independently of our opinion on the merits of the proposed governance changes. Our vote is based on fundamental concerns regarding legal compliance, due process, and the misuse of governance mechanisms.

This proposal raises serious legal and governance concerns:

* Bylaw amendments: Terra Governance cannot unilaterally amend the Phoenix Foundation’s Bylaws. Amendments must follow the Foundation’s governing documents and applicable Cayman Islands law.
* Director appointments: A community vote does not itself constitute a legally valid appointment. Director appointments require the prescribed System Upgrade process and compliance with the Foundation’s legal framework.
* Treasury funds: Governance approval alone does not authorize Treasury expenditure. Funding candidate proposal deposits requires the applicable Treasury approvals, and we oppose using community funds for this purpose.
* Accountability: Adding a fifth Director risks shifting the existing deadlock in favor of one faction without resolving the underlying issues. An election cannot substitute for independent investigation and due process.
* Community process: The proposal was reportedly moved on-chain within just two days, without allowing sufficient time for meaningful community discussion, technical scrutiny, or legal review.

### `2026-11-05T04:49:58.634Z` | `#🗯│governance-discussion` | msg `1567762881745780807`

—

We are deeply concerned that an ad hoc, seemingly AI-generated governance proposal is being rushed forward without proper legal guidance. Terra should first obtain an independent legal assessment of what its governance can lawfully authorize within the Foundation’s existing framework, rather than voting on proposals whose legal enforceability remains unresolved.

We are also concerned about the proposer’s previous involvement in distributing material associated with a doxxing and harassment campaign. Given that history, we have serious doubts about the intentions behind this initiative.

We can see a legitimate role for Terra Governance in proposing or endorsing a shortlist of qualified candidates for consideration by the Foundation. However, community endorsement cannot replace the required eligibility checks, independent legal review, and formal appointment procedures. Community participation and legal compliance are not mutually exclusive.

There are serious allegations of misconduct and governance failures within PF that require independent legal assessment. The Foundation is already engaging its Supervisor for that purpose.

Accountability must come before political maneuvering. Rushed governance proposals and popularity contests are no substitute for due process, and on-chain voting power does not override the Foundation’s legal obligations.

### `2026-11-05T06:03:20.609Z` | `#🗯│governance-discussion` | msg `1567781344967393351`

Let’s not conflate Terra validators with the broader Terra community, including its users and LUNA holders. A majority of validator votes does not automatically represent the interests or wishes of the Terra community.

ERIS will always act in what we believe to be the best interests of Terra and its community, prioritizing the protection of user funds, responsible governance, and long-term ecosystem sustainability over political maneuvering or personal agendas.

### `2026-11-05T12:28:39.370Z` | `#🗯│governance-discussion` | msg `1567878312079138818` *(edited `2026-11-05T12:32:04.866Z`)*

You can make up whatever you want, but the prop is not compatible with the legal framework of PF.

Terra Governance holds veto rights to stop funding, so this is the control mechanism Terra governance has.

So this proposal will be a NWV. If the proposal is to defund PF with specific reasons, then this is a completely different question.

### `2026-11-05T14:08:13.085Z` | `#🗯│governance-discussion` | msg `1567903367655854171` *(reply to `1567903000591343750`)* *(edited `2026-11-05T14:08:57.431Z`)*

What are you talking about, I dont withhold anything. I am not responsible for paying people. Nobody put up the proposal for payment 🤷‍♂️. PF Board decides payments over a defined period.

### `2026-11-05T14:20:26.848Z` | `#🗯│governance-discussion` | msg `1567906445280805097`

Just appoint an independent emergency supervisor, following the due process. Not that hard.

### `2026-11-05T14:21:31.061Z` | `#🗯│governance-discussion` | msg `1567906714609651894`

I don't have anything to hide, otherwise I wouldn't ask for independent review. Lmao.

### `2026-11-05T14:22:06.947Z` | `#🗯│governance-discussion` | msg `1567906865126572075`

I am just bound by the confidentiality of the bylaws, to present the issues.

### `2026-11-05T14:26:05.509Z` | `#🗯│governance-discussion` | msg `1567907865727996106` *(reply to `1567762848095010912`)*

👆

### `2026-11-05T14:27:15.924Z` | `#🗯│governance-discussion` | msg `1567908161069916173`

Look again at what I wrote

### `2026-11-05T14:33:17.555Z` | `#🗯│governance-discussion` | msg `1567909677860126842`

Like I said many times, ERIS Team doesn't have any control over the final outcome or vote of ampLUNA, but an involved validator would understand the mechanism. http://docs.erisprotocol.com/products/amp-governance/

### `2026-11-05T14:36:36.100Z` | `#🗯│governance-discussion` | msg `1567910510618476726`

Just like validators vote with dead genesis stake or PF delegations

### `2026-11-05T14:37:14.820Z` | `#🗯│governance-discussion` | msg `1567910673021931633` *(edited `2026-11-05T15:16:28.780Z`)*

No like I said Eris team has no control over the final vote

### `2026-11-05T15:02:35.397Z` | `#🗯│governance-discussion` | msg `1567917050783867021`

Yup 11% control of the final vote 🤷‍♂️

### `2026-11-05T15:02:42.957Z` | `#🗯│governance-discussion` | msg `1567917082492797040`

Let’s not make stuff up

### `2026-11-06T02:05:20.880Z` | `#🗯│governance-discussion` | msg `1568083839308533903` *(edited `2026-11-06T02:14:04.015Z`)*

Still making up your unbased claims 🤔

### `2026-11-14T07:08:30.539Z` | `#🗯│governance-discussion` | msg `1571059235192700999`

PFC, at this point it feels like you're deliberately refusing to understand the distinction.

**The PF Board has agreed to proceed with the community-led selection of a fifth Director. A296, however, involves bylaw amendments that cannot simply be voted through.**

Board decisions are made in Director meetings, not through public DAO proposals. **The Board has already agreed to seek legal guidance from our standing Supervisor and advisers, and that process is underway.**

Your proposal was explicitly structured in a way that made approval within the one-week timeframe practically impossible, given the required legal review. In my view, this is a populist attempt to portray compliance with legal obligations as defiance of the community, while undermining the due process already agreed by the Board.

### `2026-11-14T08:26:10.796Z` | `#🗯│governance-discussion` | msg `1571078781727277057`

Raider, the PF Board makes decisions collectively, not based on whose personal interpretation you prefer.

A majority agreed to seek legal guidance from the standing Supervisor. That's the Board's decision, regardless of individual disagreements.

Portraying an agreed legal review process as "deliberate obfuscation" is disingenuous.

### `2026-11-17T09:21:34.326Z` | `#🗯│governance-discussion` | msg `1572179885219381290` *(reply to `1572177371757285488`)*

Please don’t misrepresent facts and fabricate stuff. Amp gov did not vote based on 2 wallets. 

You can read more about how it works here: https://docs.erisprotocol.com/products/amp-governance/

[embed: Amp Governance](https://docs.erisprotocol.com/products/amp-governance/)

### `2026-11-17T09:25:52.334Z` | `#🗯│governance-discussion` | msg `1572180967383105607`

Cool, ai making up stuff again 🥴

### `2026-11-17T09:28:14.759Z` | `#🗯│governance-discussion` | msg `1572181564756860929` *(edited `2026-11-17T09:28:53.775Z`)*

Seems you still don’t understand how Amp Gov is voting and want to misrepresent it. 🤷‍♂️

### `2026-11-19T02:38:54.943Z` | `#🗯│governance-discussion` | msg `1572803329153699891` *(reply to `1572786945459880008`)*

That is disingenuous. 

Our multi sig is mostly only used for things that require technical executions that has already majority board approval.

Decisions are made in calls or written beforehand and if there is something that doesn’t find internal majority it is either revised or discarded and will not hit the chain.

### `2026-11-19T10:19:17.443Z` | `#🗯│governance-discussion` | msg `1572919186315943967` *(reply to `1572917785703489667`)*

Stop fabricating stuff. Terra Governance decided to deploy liquidity from the CP for the ecosystem.

### `2026-11-19T13:04:24.625Z` | `#🗯│governance-discussion` | msg `1572960740048904284` *(reply to `1572958998523543633`)*

Continuing with your smear campaign, I see.

### `2026-11-20T15:30:39.989Z` | `#🗯│governance-discussion` | msg `1573359934459084841` *(reply to `1573325042299838666`)* *(edited `2026-11-20T15:43:04.013Z`)*

Just to clarify, I have not been involved in the active management of PF’s delegation program. Rose leads the program, with Vini also sharing responsibilities. MB and I only review potential conflicts of interest and provide feedback and recommendations. As with grants and other PF decisions, delegations require a majority board vote. I put up the technical proposal when a majority decision has been reached.

Regarding A296, we didn’t have any legal input on it. The board has now received a preliminary verbal indication from our legal supervisor and is awaiting the final assessment. We will follow their legal recommendation.

### `2026-11-22T23:32:32.475Z` | `#🗯│governance-discussion` | msg `1574205977945706656` *(edited `2026-11-22T23:33:34.655Z`)*

So the goal is to change the chain to a non-defi chain? Can you tell me what your vision for terra is then? <@210410375752056834> , or is there just no plan?

[attachment: `IMG_6793.png`](https://cdn.discordapp.com/attachments/976145389814157322/1574205977740189726/IMG_6793.png?ex=6b17ead0&is=6b169950&hm=f7d1cb2ba60749a84e99abcf427945f88a55aa961561a5b4c3be87e0d984c95b&)

### `2026-11-23T00:07:18.643Z` | `#🗯│governance-discussion` | msg `1574214727968628817`

These are further false and misleading allegations, consistent with the broader smear campaign against myself, ERIS, and the Phoenix Foundation (PF). Personal strategies and opinions do not override PF’s mandate, against which its actions must be assessed.

The funds deployed in Creda are PF-controlled and consistent with its mandate, which explicitly includes “Incentivizing liquidity, the deployment of liquidity, and suggesting liquidity needs.” Individual deployments do not require separate Terra governance approval.

<@&976153708175958056>, please distinguish verifiable facts from AI-generated allegations, fabricated claims, and selective interpretations.

Serious allegations of internal misconduct, including directors acting against PF’s interests, must be examined by independent legal counsel and the appointed Supervisor using complete internal documentation, not selective public accusations.

The apparent objective of PFC and certain classic validators is a hostile takeover or defunding of PF. If validators seek to end PF’s support for DeFi without a viable alternative, they should openly propose defunding it. I oppose that outcome, which would effectively eliminate the chain’s remaining practical use cases.

Based on preliminary verbal legal guidance, treating Terra governance proposals as binding instructions would effectively make participating voters de facto PF directors, exposing the Foundation and validators to significant legal and tax liabilities. Formal legal assessment is essential before any such action.

I urge validators to set aside personal disagreements and allow the independent legal and supervisory review to proceed.

### `2026-11-23T06:56:57.330Z` | `#🗯│governance-discussion` | msg `1574317818453958667` *(reply to `1574292633675759709`)* *(edited `2026-11-23T09:15:25.022Z`)*

1. This was the first proposal put up by a different director, not following our regular process (in over 250 props)
2. You have ignored a written and verbal recusal by yourself to vote it through.
3. Atrium Grant Application was internally denied already due to low usage and terra already having 3 nft marketplaces, before it was brought up again as audit only grant.  At the time it had 10 listings.
4. It did not follow the defined CoI process of sharing director grants with the Think Tank
5. There is no Grant Acceptence contract and also no invoice and it looks like the final report hasn’t been published.
6. The put up audit grant amount doesn’t even match the amount from the grant application that I saw.

Recusal is not mandatory due to the CoI process and 2 other directors needing to vote for it. The problem is explicitly saying that you recuse yourself, then still voting it through and not following the defined CoI process and pushing other directors to vote for it.

### `2026-11-23T08:14:21.199Z` | `#🗯│governance-discussion` | msg `1574337296252149821` *(reply to `1574336745200422972`)* *(edited `2026-11-23T08:14:31.337Z`)*

This does not answer any of the raised issues or wrongdoings during the application process.

### `2026-11-23T10:29:46.686Z` | `#🗯│governance-discussion` | msg `1574371377014640661` *(reply to `1574370680537882655`)*

He is literally continuing to fabricating lies and misinterpretations. Probably reached being slanderous.

### `2026-11-23T10:32:47.718Z` | `#🗯│governance-discussion` | msg `1574372136317882503` *(reply to `1574371788648091830`)*

Deflecting would be if I would point out how less you have contributed to terra 2 and still riding the genesis delegation, while not being involved with terra at all.

### `2026-11-23T10:33:35.308Z` | `#🗯│governance-discussion` | msg `1574372335924805745` *(reply to `1574372115593961513`)*

What price manipulation? We have used upside price developments to raise treasury levels for PF, these are board decisions.

### `2026-11-23T10:34:38.455Z` | `#🗯│governance-discussion` | msg `1574372600782651487` *(edited `2026-11-23T10:34:52.785Z`)*

It’s literally just made up, slanderous allegations against me and PF

### `2026-11-23T12:37:25.633Z` | `#🗯│governance-discussion` | msg `1574403500966805666`

You are continuing to misrepresent and misinterpret things. These otc are given to the whole community, it has been executed by community members, some by bots and other directors and sometimes also needs to be recreated because nobody takes them even with a discount. Raising funds with minimal discounts isn’t against the foundation or our fiduciary duty.

However publicly disrupting due process and supporting defunding PF or going against director board decisions is a bigger issue that will properly be investigated by our supervisor.

### `2026-11-25T03:42:51.634Z` | `#🗯│governance-discussion` | msg `1574993748595834941` *(edited `2026-11-25T03:46:56.654Z`)*

TLA is an Eris owned, managed and maintained protocol.

PF was given some delegated authority, but has not managed it in a responsible way over the last months with delegations to inactive validators and political based decision making. 

A305 after A294 shows one of these issues publicly with incoherent voting decisions.

### `2026-11-25T03:49:36.454Z` | `#🗯│governance-discussion` | msg `1574995446533853286`

.
PF has been informed with a written notice more than a week ago to correct the mismanagement issues however no action was taken, so the delegated authority has been revoked.

### `2026-11-25T03:54:17.499Z` | `#🗯│governance-discussion` | msg `1574996625321893969` *(reply to `1574995805117349910`)*

It was put up after the notice period had already passed.

### `2026-11-25T03:56:35.022Z` | `#🗯│governance-discussion` | msg `1574997202135163003` *(reply to `1574996919409840270`)*

‚Ransom demands‘ wtf is this slanderous message?

### `2026-11-25T03:57:37.178Z` | `#🗯│governance-discussion` | msg `1574997462836449443`

You have been lying and misrepresenting stuff publicly way too much. Just let the supervisor do its job.

### `2026-11-25T03:58:31.939Z` | `#🗯│governance-discussion` | msg `1574997692520595510`

If the chain wants to go full-on communism and steal IP and ownership, it would fit very well with the suggestions and strategies pursued by other directors, while also creating potential legal liabilities for the directors involved.

Not only that, but you have effectively claimed ownership of the delegation program and appear to have weaponized it to solicit governance votes. You repeatedly stated that the delegation program is yours and not Terra’s, only to portray yourself as the victim after your suggestions to assign massive delegation bonuses to friendly validators were rejected due to conflicts of interest. 75% of all Yes votes of my removal came from validators who received delegations through the program, and it remains unclear what kind of backchanneling took place, particularly with validators like BigB, who has repeatedly ignored questions about it.

It is very hypocritical of you to now actively try to circumvent due process and independent review when an alleged lack of due process was one of your made-up reasons for voting No on Vini’s removal.

### `2026-11-25T03:59:54.556Z` | `#🗯│governance-discussion` | msg `1574998039041544257` *(edited `2026-11-25T04:00:22.340Z`)*

Can you read pfc? TLA is an Eris owned and managed protocol. There has not been any ownership change.

If you don’t like it, you can shut it down, just like terra governance can stop funding PF if you don’t like it.

### `2026-11-25T04:01:47.171Z` | `#🗯│governance-discussion` | msg `1574998511383093259`

Which CoI are you talking about? It requires 3 directors to vote on everything and all Eris grants followed our defined coi procedures via think tank. 

Only audit grants didn’t follow the due process.

### `2026-11-25T04:02:43.632Z` | `#🗯│governance-discussion` | msg `1574998748197691575` *(reply to `1574998634829713509`)*

That’s the thing, Eris has maintained and covered operation costs over the last 2 years.

### `2026-11-25T04:03:19.322Z` | `#🗯│governance-discussion` | msg `1574998897892524053`

Terra funds incentives for TLA and therefor can stop these incentives.

### `2026-11-25T04:03:46.380Z` | `#🗯│governance-discussion` | msg `1574999011381870724`

None there is no Luna being staked by TLA.

### `2026-11-25T04:04:47.690Z` | `#🗯│governance-discussion` | msg `1574999268534788240`

??? TLA isn’t directing Luna.

### `2026-11-25T04:14:00.007Z` | `#🗯│governance-discussion` | msg `1575001585119928401`

So when you just don’t understand the mechanism you deflect to something else?

TLA needs to be managed properly as there are user funds in the protocol and leaving in unsafe assets can lead to users loosing funds. Literally fighting for terra to survive and not be exploited due to negligence, but spin it however you like it.

If you don’t hold assets on Terra or provide liquidity, many of these issues probably don’t matter to you, like loosing all astroport liquidity.

### `2026-11-25T04:19:47.955Z` | `#🗯│governance-discussion` | msg `1575003044519878679` *(edited `2026-11-25T04:24:46.075Z`)*

The direction you guys want is clear. Disable and shut down all defi on terra.That can be a valid Terra decision, but it is pretty incompatible with PFs mandate and also with Eris protocols products and should be done transparently and with intent instead of governance misuse and also with a proper timeline to allow an orderly shutdown.

Therefore if you want to follow that path, you would need to put up proposals to stop the alliances and use the control structure given to terra governance.

### `2026-11-25T06:08:19.819Z` | `#🗯│governance-discussion` | msg `1575030357256831048` *(reply to `1575027168793329736`)* *(edited `2026-11-25T06:08:53.617Z`)*

Can you refer the signed contract where ip was transferred?

Where is your basis that this was an unauthorized change? Clearly the chain has approved it. Please refer me to legal documents on that. Also which dao is involved? 

So when a delegation program is lead by two people of the dispute and 75% of yes votes comes from validators receiving delegations from this mechanism, you see no issues of CoI? Especially when receiving validators like Bigb dont want to make a statement if they were contacted by that side of the argument.

### `2026-11-25T06:10:03.706Z` | `#🗯│governance-discussion` | msg `1575030792990625845`

You are continuing to make unbased statements

### `2026-11-25T06:11:16.828Z` | `#🗯│governance-discussion` | msg `1575031099686522973`

You say it is unauthorized, which is not true, as you can see the chain authorized and approved the transaction. Otherwise refer me to the legal documents if you believe it is unauthorized.

### `2026-11-25T06:13:20.000Z` | `#🗯│governance-discussion` | msg `1575031616307200081`

Where has the handover happened? Where are the legal documents for ownership transfer?

### `2026-11-25T06:16:04.749Z` | `#🗯│governance-discussion` | msg `1575032307314589791` *(reply to `1575032006931386379`)*

Sure so you might not understand the implications of the removal proposal. Just let the legal supervisor review it.

### `2026-11-25T06:18:36.923Z` | `#🗯│governance-discussion` | msg `1575032945578614816` *(edited `2026-11-25T06:18:52.120Z`)*

You are right, because one was an authorized action and one tries to remove a director from a foundation entity not following due and legal process

### `2026-11-25T06:21:49.270Z` | `#🗯│governance-discussion` | msg `1575033752340660225`

There is no ‚dao‘. The roles were granted to PF and now they were revoked after mismanagement and notice for fixing the issues.

### `2026-11-25T06:23:13.007Z` | `#🗯│governance-discussion` | msg `1575034103558963293`

It is a multi sig to execute PF board decisions. What dao? These are legally liable directors.

### `2026-11-25T06:24:32.641Z` | `#🗯│governance-discussion` | msg `1575034437568176229`

There is no A or B makes a decision, it is just either PF or PF doesn’t make a decision.

### `2026-11-25T06:25:15.751Z` | `#🗯│governance-discussion` | msg `1575034618384621672`

TLA is an Eris owned product. I ask you again to refer to the legal documents stating otherwise where ip and ownership was acquired if you make these statements.

### `2026-11-25T08:31:30.837Z` | `#🗯│governance-discussion` | msg `1575066390597992530`

Lol, TLA is still an Eris product, and management is done by the Eris team. Currently some members have suggested a hostile takeover of it, and expropriate it. Eris has full authorization to manage it as we see fit.

If you don’t like it being managed by Eris, you should stop the alliance weight to it, which is the valid control mechanism, and as long as an orderly shutdown is planned to allow liquidity to leave and allow an orderly shutdown the creda money market due to no liquidity, Eris will be voting abstain on such a prop.

It is just about following due process and using the control mechanisms that terra governance has.

### `2026-11-25T20:40:09.993Z` | `#🗯│governance-discussion` | msg `1575249762029150218` *(reply to `1575244992161521826`)* *(edited `2026-11-25T20:41:00.014Z`)*

Pretty dangerous, when ai slop proposals are being uploaded as expedited proposals, when the creator does not even understand the mechanism behind it. 😬 

- "disable its scheduled increases" -> makes no sense there is no increase.
- "doesnt change anything of the existing delegations" -> also wrong understanding of the alliance module.

ERIS's vote on 4858 is Abstain, as this is a legitimate control mechanism of TLA to shut it down. I'm only considering voting NWV because you're putting user assets at risk.

- Misuse of expedited proposals.
- Disregard for established governance procedures.
- Putting user assets at risk due to no analysis of governance and chain impact.
- Unstaking approximately 25% of all LUNA delegations. Has your AI properly assessed the resulting chain takeover risk? Estimates of $2–3M have been mentioned, potentially even less with this change, with a single Korean entity reportedly holding over 40M LUNA. But apparently, according to you, no existing delegations are affected. 😅
- De facto defunding of PF without explicitly proposing it. Removing its funding would require the Board and Supervisor to assess the dissolution process.

I hope you and the Yes voters are prepared to take responsibility for covering any resulting bad debt if Creda is forced into a disorderly shutdown due to the immediate withdrawal of liquidity. Users should not be left paying for the consequences of your proposal.

Anyone who has been part of this ecosystem for longer than the recent smear campaigns knows the difference between actually building and operating protocols and simply winging governance with AI-generated slop.

You're pushing proposals without properly assessing or understanding their consequences, while actual users are left carrying the risk. This is how you drive away the last few hundred users Terra has left.

[attachment: `image.png`](https://cdn.discordapp.com/attachments/976145389814157322/1575249761425162310/image.png?ex=6b17c269&is=6b1670e9&hm=c227680924965467a5d1336c76b4ca4f394e7d77edc040f2841bb40427dfe212&)

### `2026-11-25T20:51:52.531Z` | `#🗯│governance-discussion` | msg `1575252708686827574`

PF deployed liquidity in accordance with its mandate. I did not direct any treasury funds. Your allegations of illegal self-dealing are baseless.

TLA is owned by ERIS. Repeating false claims doesn't change ownership, and presenting your narrative as on-chain evidence doesn't make it factual.

### `2026-11-25T20:52:17.232Z` | `#🗯│governance-discussion` | msg `1575252812290330807`

of course, my bad that he just wings ai slop expedited gov proposals.

### `2026-11-25T20:52:25.687Z` | `#🗯│governance-discussion` | msg `1575252847753306166`

Good luck

### `2026-11-26T18:42:30.547Z` | `#🗯│governance-discussion` | msg `1575582540432146705`

**TLA – Agreement and Next Steps**

ERIS has reached an agreement with SmartStake on restoring TLA delegation and management authority to the Phoenix Foundation (PF).

There were three primary reasons why ERIS withdrew this authority:

1. Keeping deprecated assets listed despite deposits no longer being possible.
2. Delegations not adhering to the delegation program guidelines, including delegations to inactive validators and allocations exceeding permitted limits.
3. Politically motivated decisions regarding the listing and delisting of assets.

As part of the agreement, SmartStake's TLA delegations will be removed, bringing the delegation program back in line with its guidelines.

The third point still requires a sustainable solution. Several community members have made constructive suggestions for improving the governance structure, which I will summarize and bring forward for discussion on the forum.

In the best interest of the chain, ERIS has agreed to restore management authority to PF and prepare the transition of admin rights to a community multisig selected by ERIS, with ERIS retaining veto rights.

Transaction: https://chainsco.pe/terra2/tx/3CD1342F3E31ECDE94BFF816CECB3A7439B84EF3FAA54139ED045A49E8C61745

In the long term, ERIS believes that delegation management authority should be independent of both validators and PF to minimize conflicts of interest. We will be working on a plan for this transition alongside the community.

We understand that not every validator may agree with this compromise. However, we believe it strikes a reasonable balance between addressing our concerns, restoring normal operations and resolving the dispute instead of escalating it further.

We still hope that our supervisor will be given the opportunity to independently review the internal structure and make recommendations for the future.

### `2026-11-26T18:42:33.241Z` | `#🗯│governance-discussion` | msg `1575582551731347519` *(edited `2026-11-26T18:42:39.975Z`)*

.
**Onboarding a fifth PF director**

The board has already expressed support for onboarding a fifth director. The community can and should initiate this process through the forum.

Ideally, interested candidates should create their own application threads, while a validator coordinates the process, structure and deadlines in a separate forum post. We are also happy to coordinate this if necessary.

It's time to return to constructive governance and focus on moving Terra forward.

### `2026-11-26T21:05:29.166Z` | `#🗯│governance-discussion` | msg `1575618521767874642` *(reply to `1575614214901469268`)*

Both SmartStake and GP are still above the 4% threshold, and both will fall below it with the upcoming redelegation of ampLUNA stake.

What I find remarkable is that instead of acknowledging that this stunt by PFC has already cost Terra around $200k in liquidity, we're immediately looking for the next point of contention.

### `2026-11-27T10:47:48.884Z` | `#🗯│governance-discussion` | msg `1575825467544440894`

Proposal sizes just follow similar suggestions from the last time it was raised. LUNA price has dropped considerable since then.

https://github.com/phoenix-directive/docs/blob/main/common_backup/2025-05-26_1269612_increase-minimum-deposit-amount-for-terra-governance-to-5000-luna.md

100$ is not an amount that can be taken seriously. If a good proposal is written in the forum, there will always be someone who will champion and fund it. My opinion is 1000$ minimum for a governance proposal should be required, with some leeway in both directions. So 1000-2000$. 

If anyone disagrees, just put up a second proposal with your values.

[attachment: `image.png`](https://cdn.discordapp.com/attachments/976145389814157322/1575825467347304499/image.png?ex=6b17e054&is=6b168ed4&hm=2265210c799fa30c67afeb43672264174e1aabaced41697765fb0672c050d4ef&)

### `2026-11-27T14:46:29.858Z` | `#🗯│governance-discussion` | msg `1575885534063235235` *(reply to `1575850253414830151`)*

Why do you still lie in here?

Virtual stake cannot vote and proposals are snapshot based.

### `2026-12-05T03:45:32.975Z` | `#🗯│governance-discussion` | msg `1578618303964909570`

For the benefit of <@&976153708175958056> @everyone, I would like to clarify several important points regarding Proposal 4863.

**Asset ownership**

- Assets deposited into TLA are user assets.
- Assets held in the PF Treasury are Phoenix Foundation assets.
- Chain-owned liquidity is deposited directly into Astroport, not TLA.

Describing the assets held within these contracts as chain-owned assets is therefore misleading.

**Contract administration and security**

The administrative authority over both TLA and the PF Treasury contracts has historically been held by ERIS Protocol, which has also been responsible for maintaining them.

The recent transfer to a multisig was intended to improve security by moving away from single-key control. This also follows the agreement reached with SmartStake.

Neither the ownership of nor the entitlement to any of the underlying assets has changed.

**Current security concerns**

PFC has used code upload permissions granted for bLUNA maintenance to upload and test additional contracts that appear capable of taking control of the PF Stewardship multisig via Terra governance vote.

These developments, alongside the ongoing disagreements within the Foundation's board, raise serious security concerns regarding the proposed transfer of administrative authority to the PF Stewardship multisig.

Any disputes concerning Foundation assets must be resolved through the Foundation’s established governance procedures or referred to its Supervisor, respecting due process rather than bypassing it through Terra governance.

To facilitate the necessary legal review, the Foundation’s board still needs to approve the legal retainer currently up for voting.

https://dao.phoenix.money/dao/terra1k8ug6dkzntczfzn76wsh24tdjmx944yj6mk063wum7n20cwd7lxq4lppjg/proposals/A309

### `2026-12-05T03:45:39.921Z` | `#🗯│governance-discussion` | msg `1578618333098414091` *(reply to `1578618303964909570`)*

*(media/attachment only)*

### `2026-12-05T03:56:20.770Z` | `#🗯│governance-discussion` | msg `1578621021014200432`

TLA is an Eris Protocol product, no authorisation required for managing it. The fee has been announced here with reasons given, but is not active.

https://medium.com/@eris_protocol/eris-protocol-tla-ownership-transfer-470479a94ec7

I have not been voted out of Phoenix Foundation “through the applicable lawful procedures” (quote from the removal proposal)

### `2026-12-07T12:09:40.019Z` | `#🗯│governance-discussion` | msg `1579469944993620152`

It was disclosed to PF.

Thanks for the ai hallucination and fabrications. If there is an issue, the supervisor can review it with the full context available.

### `2026-12-07T12:14:25.108Z` | `#🗯│governance-discussion` | msg `1579471140743680022`

No they certainly apply, and a lot of the stuff on your slander page is just made up. It’s not evidence based at all.
