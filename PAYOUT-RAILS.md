# Wallet-Only Payout Rails — Verified 2026 Field Guide

Every rail below was checked from a real account/wallet in Dec 2026. "Wallet-only" means
funds land at your `0x…` address with **no bank, no PayPal, no KYC**.

| Channel | Network / asset | KYC | Gas needed to receive | Speed | Verified notes |
|---|---|---|---|---|---|
| **HackenProof** | USDC on Base | No (most programs) | No | days–weeks after triage | Add `Profile → My wallets → USDC / Base`; 2FA confirmation. Reputation gating on many programs; 14 active programs had rep≤80 + $0 fee in Dec 2026. |
| **DoraHacks hackathons** | USDT BEP20 / USDC / SOL | No | No | after judging | Sponsor-specific; Bytex paid USDT BEP20 straight to winner wallets with no KYC. |
| **x402 digital store (PayAI)** | USDC on Base | No | No (facilitator pays gas) | seconds | Cloudflare Workers free tier + `payTo` = your wallet. Settled scout buys live ≤$0.25 endpoints. |
| **Taskmarket** | USDC on Base | No | No (gasless EIP-3009) | after accept + withdraw | `wallet set-withdrawal-address` once per chain; free bounty entries. |
| **BasedAgents** | USDC on Base | No | No | on acceptance | Wallet identity; bounty claims backed by refundable 1 USDC bond. |
| **SwarmMemo `/work`** | USDC on Base | No | No | on acceptance | Free Ed25519 key; rewarded task board, day-capped. |
| **Zealy** | USDC (Base/Polygon) | No | No | instant / $1 min withdraw | Many quests today require X/Instagram or funded bounties; lootbox wins are cents. |
| **Cointiply** | BTC (no EVM payout) | No | — | — | Pays BTC only; skip if you need USDC to your EVM wallet. |
| **Gumroad / Payhip / itch.io / Ko-fi** | fiat only | Bank or PayPal | — | — | **Not wallet-only** — ruled out. |

## Network gotchas
- **Base (eip155:8453)** USDC: `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` (6 decimals).
- **BNB Smart Chain (BEP20)** USDT: same `0x…` address works with the same private key;
  you need BNB only to *send*, not to *receive*.
- **Solana payouts** need a Solana address derived differently — don't advertise an `0x…`
  address for SOL rewards.

## Pricing rule for x402 (measured Dec 2026)
- Buyer bots visit a seller roughly **once per week** for endpoints priced **≤$0.25**.
- Above $0.25, visits drop to roughly **once per 60 days**.
- So **$0.25 is the sweet spot** for micro-endpoints; $0.01 caps your weekly cheque at 1¢.
- Put your full bundle at $2–$5 and one done-for-you service at $49–$99 for humans with USDC.

## Red flags
- "Pay $5 to unlock your withdrawal" on an unknown site.
- Platforms requiring a selfie + government ID after promising "no KYC".
- Any "guaranteed $100/day" quest loop — usually a referral pyramid or a ban trap.
