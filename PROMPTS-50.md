# 50 Field-Tested Prompts — Wallet-Only Digital Income (2027)

Tested while building a real x402 store, 3 hackathon PRs, a bug-bounty recon workflow
and a 100-method verification dataset. Replace brackets `[…]` with your own details.
These are **workflows**, not magic one-liners: always run/verify the output yourself.

## A. Demand & idea validation (1–10)
1. "List 10 recurring problems faced by [buyer persona] who already hold USDC on Base. For each, name the exact file/tool that would save them time."
2. "Given this month's seasonal event [event], list 5 digital products buyers search for 2–4 weeks before it, with price bands and why now."
3. "Check [niche subreddit / Discord / directory] for the 3 most repeated complaints this month; quote them and propose one $5–$25 product that answers each."
4. "Compare 5 existing [template/prompt pack] listings: price, format, promise, and 1 gap in each that a focused $9 product could beat."
5. "For this idea: [one sentence], write a one-sentence promise that names the result and the buyer, not the format."
6. "Turn this broad topic [topic] into a narrow niche product by adding a profession, a deadline, and a measurable result."
7. "Score this product idea 1–10 on: can be finished in 48h, no API keys, no KYC, instant delivery, repeat buyer. Explain the lowest score."
8. "List 10 'free companion tool' ideas that would naturally lead a user to want [paid product]."
9. "What would make a buyer refuse to pay for [product]? List the top 5 objections and the exact file/section that removes each."
10. "Given my skills [list] and 2 hours/day, rank 5 wallet-only income channels by expected $/hour in the first 90 days, stating each channel's real blocker."

## B. Build the product (11–20)
11. "Write a single-file HTML tool that [function], stores state in localStorage, exports CSV, needs no CDN, and works offline."
12. "Turn these verified notes [paste] into a clean CSV with columns: source, payout, KYC, status, blocker, last_checked."
13. "Write a Python stdlib-only script that reads [CSV/JSON] and outputs a sorted Markdown summary table; include --out and error handling."
14. "Draft a 1-page README for [product]: who it's for, exact result, file list, how to verify it works, and what it does NOT do."
15. "Create a 7-day onboarding checklist for [product] where the user completes one useful action per day."
16. "Given this 90-day goal [$X], generate 4 phases of 22–23 days each with 3 concrete daily actions and one milestone per phase."
17. "Write 20 concrete prompt templates for [profession] that include context, input variables, output format, and a self-check step."
18. "Convert this long guide [paste] into a one-page quick-reference table with no marketing language."
19. "Write a reproducible test plan for [script/tool]: 5 normal cases, 3 edge cases, expected output for each."
20. "Rewrite this product description to remove all hype and state exactly what bytes the buyer receives and how to verify them."

## C. Wallet-only x402 checkout (21–30)
21. "Explain x402 in 5 plain sentences to a non-technical buyer: no API key, no signup, 402 = Payment Required, USDC on Base, direct to wallet."
22. "Write a Cloudflare Worker route config for [file] priced at $0.25 USDC on Base with PayAI facilitator and payTo=[address]; include /.well-known/x402 and /llms.txt."
23. "Generate a spec-clean x402 v2 402 body (only x402Version, error, resource, accepts, extensions at top level) for GET [path] at $0.25."
24. "Add a static HTML 402 purchase page for browsers (Accept: text/html) that still includes the PAYMENT-REQUIRED header."
25. "Given this x402 challenge JSON [paste], list every field a directory crawler checks and flag any missing or malformed field."
26. "Write the exact curl commands to verify a store's /health, /.well-known/x402, 402 JSON challenge, 402 HTML page and manifest."
27. "Design 3 computed (input-dependent) x402 endpoints for [product] that an agent would call repeatedly, each under $0.25."
28. "Write an honest 'what you get / what you don't get' refund and support policy page for a wallet-only store."
29. "Given these 5 directory submission forms [list], extract the exact required fields and write the listing description for each."
30. "Draft a 1-paragraph support email to a directory asking why a paid test call didn't settle, including route, payTo, amount and facilitator."

## D. Distribution without an audience (31–40)
31. "Write a 120-word Show HN post for [free tool]: what it does, one concrete number, no hype, direct link."
32. "Draft a Dev.to field report outline: what I built, what failed, exact numbers, what changed, links."
33. "Write a 3-sentence Discord #showcase message for [free tool] that gives value first and mentions the paid version once."
34. "List 10 directories/marketplaces that accept x402 or USDC-payable digital products with no KYC, and the exact submission URL for each."
35. "Turn one product into a 5-post educational thread where every post is useful alone and the product is mentioned only in the last."
36. "Write a 200-word honest 'I made $0.04 in 30 days selling x402 APIs — here's the data' post with real numbers."
37. "Given this target buyer [persona], list 5 communities where they already spend USDC, with the posting rules to respect."
38. "Write a $49 done-for-you service offer: exact deliverables, 48h turnaround, what the buyer must provide, and how payment settles."
39. "Draft 5 short search-friendly titles for [product] using the exact words a buyer would type."
40. "Given this landing page [paste], list the 3 reasons a buyer bounces and the exact line to add above the fold."

## E. Bug bounty, hackathons & ledgers (41–50)
41. "From this program scope [paste], extract: in-scope hosts, reward tiers, reputation minimum, KYC and submission-fee requirements, and top 3 out-of-scope traps."
42. "Given an API endpoint [URL/docs], list 8 authorization/business-logic test cases that do not cause damage or spam."
43. "Turn this observed behavior [paste] into a bug-bounty report draft: summary, impact, step-by-step PoC, remediation, and severity justification."
44. "Draft a respectful request to a program owner asking whether [behavior] is intended, without making threats or claims."
45. "Given this repo README [paste], write the exact local commands to build, run the example backtest and run the test suite."
46. "Write a PR description for [change]: what changed, why, exact commands run, results, and limitations."
47. "Write a DoraHacks build description that states the track, GitHub PR link, Discord/GitHub handles, and reproduction steps."
48. "Given these CSV exports [columns], write a mapping to a unified ledger with columns: date, amount_usd, category, source, tx_or_ref."
49. "Write a monthly 5-line money review template: earned, channel, best performer, wasted effort, next month's single change."
50. "Audit my 90-day plan [paste] for the 3 most likely failure points and give one concrete mitigation for each."
