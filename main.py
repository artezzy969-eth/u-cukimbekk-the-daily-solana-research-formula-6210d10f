"""The Daily Solana Research Formula.

Writes the formula as plain text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, else /output). Standard library only.
"""

import os

FORMULA = (
    "DAILY SOL LOOP — 06:00 UTC cron. 1 PULL: Helius (txs, balances, token "
    "accounts), Birdeye WS (price, 24h vol), Jupiter quotes (slippage, "
    "depth), Dexscreener (new pairs, LP), Pyth oracle, Elfa AI X-feed. 2 "
    "SCORE: 24h Δprice, vol z vs 30d mean, holders +5%/day, whale txs >$50k, "
    "LP Δ>10%. 3 FIRE: ≥2 independent signals, z≥2.5, vol >$250k; drop "
    "<1.5σ repeats. 4 ROUTE: Telegram INFO/WATCH/ACT; dedup token+signal+day, "
    "6h cooldown, 18:00 UTC digest. 5 OPS: Helius ≤10 RPS, retry ×3 (1s/2s/4s), "
    "Birdeye cache 60s, cap $5/day, missing feed → last-good + LOUD fail "
    "alert, never silent. SQLite audit log."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"formula length {len(text)} out of range 1-600")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
