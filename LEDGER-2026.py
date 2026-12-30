#!/usr/bin/env python3
"""Year-end crypto income ledger — wallet-only, no API key, no KYC.

Categorises CSV exports from bounty boards, hackathons, x402 stores and wallets
into one clean annual ledger (CSV + Markdown summary). Optionally checks recent
Base USDC transfers via public RPC (no archive key needed; last ~8,000 blocks).

Usage:
  python LEDGER-2026.py export1.csv export2.csv --out my-2026-ledger
  python LEDGER-2026.py --recent 0xYourBaseAddress --out recent-usdc
"""
import argparse, csv, datetime as dt, json, re, sys, urllib.request

USDC = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
TOPIC = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
RPC = "https://base-rpc.publicnode.com"

CATEGORIES = [
    ("HackenProof", r"hackenproof|bug.?bounty|security"),
    ("Hackathon", r"dorahacks|bytex|hackathon|prize|bounty.?accepted"),
    ("x402 sale", r"x402|worker|store|payment.?link|settled"),
    ("Task board", r"taskmarket|basedagents|swarmmemo|agentmesh|deskcrew"),
    ("Faucet / quest", r"faucet|zealy|quest|airdrop|lootbox"),
    ("Exchange / on-ramp", r"binance|coinbase|kraken|withdraw|deposit"),
]


def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(RPC, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode()).get("result")


def categorise(text):
    for name, pat in CATEGORIES:
        if re.search(pat, text, re.I):
            return name
    return "Other / unclassified"


def find_col(headers, *hints):
    for h in headers:
        low = (h or "").lower()
        if any(x in low for x in hints):
            return h
    return None


def load_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        headers = r.fieldnames or []
        c_date = find_col(headers, "date", "time", "timestamp", "created")
        c_amt = find_col(headers, "amount", "usd", "payout", "reward", "bounty", "total")
        c_desc = find_col(headers, "description", "title", "note", "source", "method", "from", "memo", "type")
        c_tx = find_col(headers, "tx", "hash")
        if not c_amt:
            print(f"SKIP {path}: no amount-like column found ({headers})", file=sys.stderr)
            return []
        out = []
        for row in r:
            raw = (row.get(c_amt) or "").strip()
            m = re.search(r"-?\d+(?:[.,]\d+)?", raw.replace(",", "") if "," in raw and "." not in raw else raw)
            if not m:
                continue
            amt = float(m.group())
            if amt == 0:
                continue
            desc = " ".join(str(row.get(c) or "") for c in headers if c != c_amt)
            out.append({
                "date": (row.get(c_date) or "")[:19] if c_date else "",
                "amount_usd": f"{amt:.6f}",
                "category": categorise(desc),
                "source_file": path.split("/")[-1].split("\\")[-1],
                "tx_or_ref": (row.get(c_tx) or "")[:66] if c_tx else "",
                "detail": desc[:160].replace('"', "'"),
            })
        return out


def recent_base(addr):
    pad = "0x" + "0" * 24 + addr.lower()[2:]
    latest = int(rpc("eth_blockNumber", []), 16)
    logs = rpc("eth_getLogs", [{
        "address": USDC, "fromBlock": hex(max(0, latest - 8000)), "toBlock": hex(latest),
        "topics": [TOPIC, None, pad],
    }]) or []
    rows = []
    for l in logs:
        ts = int(rpc("eth_getBlockByNumber", [l["blockNumber"], False])["timestamp"], 16)
        rows.append({
            "date": dt.datetime.fromtimestamp(ts, dt.timezone.utc).isoformat()[:19],
            "amount_usd": f"{int(l['data'], 16) / 1e6:.6f}",
            "category": categorise("x402 store payment"),
            "source_file": "Base RPC (recent)",
            "tx_or_ref": l["transactionHash"],
            "detail": "USDC_IN from 0x" + l["topics"][1][-40:],
        })
    return rows


def main():
    ap = argparse.ArgumentParser(description="Wallet-only crypto income ledger")
    ap.add_argument("csv_files", nargs="*", help="CSV exports to merge")
    ap.add_argument("--recent", metavar="ADDRESS", help="also scan last ~8000 Base blocks for incoming USDC")
    ap.add_argument("--out", default="ledger")
    a = ap.parse_args()
    rows = []
    for p in a.csv_files:
        rows += load_csv(p)
    if a.recent:
        rows += recent_base(a.recent)
    rows.sort(key=lambda r: r["date"])
    fields = ["date", "amount_usd", "category", "source_file", "tx_or_ref", "detail"]
    with open(a.out + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader(); w.writerows(rows)
    by_cat = {}
    for r in rows:
        by_cat[r["category"]] = by_cat.get(r["category"], 0) + float(r["amount_usd"])
    total = sum(by_cat.values())
    md = ["# Crypto income ledger", "", f"Rows: **{len(rows)}** · Total: **{total:.2f} USD-equivalent**", "",
          "| Category | Total |", "|---|---:|"]
    for k, v in sorted(by_cat.items(), key=lambda x: -x[1]):
        md.append(f"| {k} | {v:.2f} |")
    md += ["", "Raw on-chain / platform data for personal reconciliation. Not tax advice.", ""]
    open(a.out + ".md", "w", encoding="utf-8").write("\n".join(md))
    print(f"Wrote {a.out}.csv ({len(rows)} rows) and {a.out}.md | total {total:.2f}")


if __name__ == "__main__":
    main()
