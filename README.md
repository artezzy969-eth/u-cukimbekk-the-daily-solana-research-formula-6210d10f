# The Daily Solana Research Formula

A practical, production-ready daily formula for Solana market research and
alerting, packed into a single ≤600-character text. It is a runnable daily
loop, not commentary: pull data from named sources, score tokens against
real thresholds, fire alerts only on corroborated signals, route them with
dedup and cooldowns, and operate safely under rate limits, cost caps, and
missing feeds.

## How to run

```sh
python3 main.py
```

This writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` if set, otherwise to
`/output`. Python 3 standard library only — no third-party packages, no
network access, no secrets.

## How the formula is structured

1. **PULL** — 06:00 UTC cron. Named sources and what each feeds: Helius
   (transactions, balances, token accounts), Birdeye WS (price, 24h
   volume), Jupiter quotes (slippage, route depth), Dexscreener (new pairs,
   LP), Pyth oracle, Elfa AI X-feed.
2. **SCORE** — 24h price change, volume z-score vs the 30-day mean, holder
   growth, whale transactions over $50k, LP change over 10%.
3. **FIRE** — alert only when ≥2 independent signals agree, z ≥ 2.5, and
   volume exceeds $250k; drop repeats under 1.5σ.
4. **ROUTE** — Telegram INFO/WATCH/ACT tiers, dedup by token+signal+day,
   6h cooldown, 18:00 UTC digest.
5. **OPS** — Helius ≤10 RPS, retry ×3 with 1s/2s/4s backoff, Birdeye cache
   60s, $5/day cost cap, missing feed falls back to last-good values plus a
   LOUD fail alert — never silent. SQLite audit log.

## License

MIT — see `LICENSE`.
