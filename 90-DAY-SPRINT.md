# The 2027 90-Day Wallet-Only Income Sprint

**Promise:** a concrete, no-fluff 90-day plan to get from **$0 to your first $100 in crypto**
with **no bank account, no PayPal, no KYC** — receiving USDC/ETH/USDT directly into your
own EVM wallet (`0x…`, keys you control).

Built from real 2026 field tests: 100+ methods checked live, 3 hackathon submissions,
a working x402 digital store, a verified HackenProof payout wallet, and a Taskmarket
worker identity. Nothing here is theoretical; every channel lists its real blocker.

## Rules before day 1
1. **One wallet, one identity.** Use a single EVM address for every payout. Never pay an
   "activation fee" to an unknown site; free-to-enter channels exist.
2. **Track every cent.** Run `LEDGER-2026.py` weekly. What isn't logged doesn't improve.
3. **No self-purchases, no fake orders.** Seller reputation and scout verification detect them.
4. **90 days, not 365.** Most New Year plans fail because the horizon is too long. Ninety
   days is enough to ship, get reviewed, and get paid.

## Phase 1 — Days 1–14: make the wallet receivable
- [ ] Generate/verify your EVM wallet and back up the seed offline.
- [ ] Create one real Gmail + one GitHub account (most no-KYC platforms use these for login).
- [ ] Bind your wallet on **HackenProof** (`Profile → My wallets → USDC / Base`), **Taskmarket**
      (`wallet set-withdrawal-address`, gasless EIP-3009), and **DoraHacks** builder profile.
- [ ] Join the Discord of 1–2 live crypto hackathons (rewards often require server membership).
- [ ] Pick ONE primary channel from `PAYOUT-RAILS.md` based on your skill:
      security research → bug bounties; coding → hackathons; writing/design → x402 store;
      general research → agent task boards.

## Phase 2 — Days 15–35: ship your first verifiable artifact
- **Bug bounty route:** filter programs to `rep ≤ your rep`, `no KYC`, `$0 submission cost`.
  Read 3 scopes. Map endpoints. Write one reproducible PoC with real business impact.
- **Hackathon route:** fork the repo, run the build and tests, ship ONE small tested PR
  (run report, docs fix, strategy JSON, or indicator) with exact reproduction commands.
- **Store route:** make one self-contained file (HTML tool, CSV dataset, checklist, Python
  script) that solves a repeated problem. Deploy a free Cloudflare Worker with x402 pricing
  at **$0.25** — the price band buyer bots actually visit weekly.
- **Task board route:** enter 3–5 free bounty contests per week with complete deliverables.
- [ ] Log the first artifact URL / PR / report ID in your ledger notes.

## Phase 3 — Days 36–60: distribution & first payment
- [ ] Register your x402 endpoint on **x402scan**, **Settled** (`POST /v1/submit`, free),
      **PayAPI Market**, and **402index**. Settled's scout buys live ≤$0.25 endpoints and
      publishes the Base tx hash — a real proof-of-delivery record.
- [ ] Publish a **free companion tool** (checklist, calculator, tracker) that links to your
      paid product. Free tools are the cheapest discovery channel.
- [ ] Stack 2–4 accepted hackathon items across tracks (volume bonuses often pay more
      than a single track place).
- [ ] Track labels (`shortlisted`, `bounty-accepted`, `paid`) and claim payouts with your
      wallet address.

## Phase 4 — Days 61–90: compound
- [ ] Reinvest the first $10–$100 into **$1–$5 submission-fee programs** or a higher-value
      listing fee only after you've verified the venue pays.
- [ ] Raise the cheapest x402 endpoint from $0.01 to **$0.25** (agents cap at ~$0.25 for
      weekly visits; $0.01 is a smaller cheque for the same traffic).
- [ ] Add ONE high-ticket done-for-you service ($49–$99 USDC) aimed at buyers who already
      hold USDC. Two sales beat 400 micro-calls.
- [ ] Run `LEDGER-2026.py` and save the annual CSV + Markdown report for tax season.

## Daily 20-minute checklist
1. Check wallet balance and log any new USDC/ETH/USDT transfer.
2. Spend the first 15 minutes on **distribution or outreach**, not polishing.
3. Ship one verifiable artifact or one concrete outreach message.
4. Write one line: what worked, what failed, what's next tomorrow.

---
Pair with `sprint-tracker.html` (interactive checkboxes + CSV export), `PROMPTS-50.md`,
`PAYOUT-RAILS.md`, `SEASONAL-CALENDAR.csv`, and `LEDGER-2026.py`.
