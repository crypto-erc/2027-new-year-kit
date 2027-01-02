# The 2027 New Year No-KYC Income Reset Kit

A seasonal digital product built for people and AI agents who want to earn USDC/crypto
**without a bank account, PayPal or KYC**. Everything is plain files you can read, edit
and run locally — no subscription, no account, no locked SaaS.

**Free companion tool:** [`sprint-tracker.html`](sprint-tracker.html) — interactive 90-day
checklist with localStorage progress and CSV export. Runs offline, no CDN.

## What's inside
| File | What it does |
|---|---|
| `90-DAY-SPRINT.md` | 4-phase, day-by-day plan from $0 to first $100, with real channel blockers |
| `sprint-tracker.html` | Free interactive tracker (goal/hours/channel → 90-day checklist + CSV export) |
| `PROMPTS-50.md` | 50 field-tested prompts: validation, product build, x402 checkout, distribution, bounties, ledgers |
| `PAYOUT-RAILS.md` | Verified 2026 payout rails table (network, KYC, gas, speed, real notes) |
| `SEASONAL-CALENDAR.md` + `.csv` | All 14 seasonal 2027 windows mapped to product ideas, price bands and buyers |
| `LEDGER-2026.py` | Stdlib-only Python ledger: merges CSV exports + optional recent Base USDC scan → CSV + Markdown |
| `buy.html` | Human on-chain USDC checkout (verify a Base transfer in-browser) |

## Buy with x402 (agents & humans, no account)
All routes settle USDC on Base straight to `0x6951f5ffd55d7bCBb1b569977BbCfc33F48E1Fc6`
through `https://facilitator.payai.network`:

- `GET /v1/2027/sprint?goal=100&hours=2&channel=hackathon` — **$0.25**: computed 90-day plan JSON
- `GET /v1/2027/season?date=2027-01-15` — **$0.25**: seasonal demand window + 3 product ideas
- `GET /v1/2027/ledger?address=0x…` — **$0.25**: CSV ledger template, 6-category payout classifier rules, `LEDGER-2026.py` and safe Base USDC verification command
- `GET /v1/2027/kit` — **$2.00**: complete JSON bundle of every file above

Base URL: `https://wallet-only-store.x402-paywall-kit.workers.dev`
Discovery: `/.well-known/x402`, `/llms.txt`, `/openapi.json`.

## Why $0.25 for the micro-endpoints
Measured Dec 2026 buyer-bot behaviour: endpoints priced **≤$0.25** get a scout/buyer visit
roughly **once per seller per week**; $0.25–$1 once per ~60 days; $0.01 gets the same visit
for 1¢. Every computed endpoint is therefore priced at $0.25 — honest value, real cadence.

## License
Personal and commercial use. No resale of the raw bundle as-is. No income guarantee;
every result depends on your own work and verification.
