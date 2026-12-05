# STRATEGY — ETH Tomorrow: Sharpest Price Call Wins $3

## The call
**SHORT / DOWN: ETH falls tomorrow to $1,150 from ~$1,290**
(anchor: Binance ETH/USDT $1,291.78 at 16:19 UTC, 5 Dec 2026 — Finnhub snapshot;
also $1,294.9 CoinGlass 13:59 UTC, $1,303 AltVerdict 15:40 UTC — all ~$1,290–1,300.)

## Revision (reviser session, 5 Dec 2026)
What changed vs the builder version (493 chars → 560 chars):
- **Mechanism sentence sharpened.** Old: "Perp funding sits near zero, so
  no dip-buyer flow is stepping in; every bounce meets liquidated longs
  selling into strength…" New: "With perp funding near zero, no fresh
  leveraged longs are absorbing supply, so each bounce is sold by
  liquidated longs cutting losses into thin bids…" — this names the
  supply/demand imbalance explicitly (who is NOT buying, who IS selling,
  and into what liquidity), instead of the vaguer "no dip-buyer flow".
- **Invalidation given its meaning.** Old: "…reclaiming today's high."
  New: "…reclaiming today's high — proof buyers absorbed the forced
  supply." The level is unchanged ($1,430 daily close); the added clause
  tells the reader exactly what the level proves, so the invalidation is
  checkable *and* interpretable.
- **Unchanged:** call $1,150, anchor ~$1,290, invalidation $1,430, and all
  evidence figures ($3.76B liquidations, $155M ETF outflows, $1,414 open,
  $1,243 low). One forecast, one direction, still 4 sentences.

## Thesis
A forced-selling cascade, not a bottom. Three hard facts carry it:
1. **Liquidations:** a record $3.76B of crypto positions liquidated on Dec 4
   (Blockchain Reporter, 5 Dec) — forced sellers, not discretionary ones.
2. **ETF flow:** US spot ETH ETFs lost a net $155.3M on Dec 3 — institutional
   flow is leaving, not catching the knife.
3. **Price structure:** ETH broke its Dec 5 open of $1,414 and printed a
   $1,243 low — the day's range itself shows sellers in control.
With perp funding near zero, no fresh leveraged longs are absorbing supply,
so each bounce is sold by liquidated longs cutting losses into thin bids;
BTC's quantum-panic drag (Dec 3: ~$59,700 → ~$50,855) pulls high-beta ETH
down with it.

## Invalidation (precise, checkable)
**A daily close above $1,430** — reclaiming today's high ($1,421–1,429 range).
One number, one condition, verifiable on any Binance ETH/USDT daily candle.
If it prints, the cascade thesis is dead — it proves buyers absorbed the
forced supply, which is exactly what the revised forecast text now states.

## Why this targets each judging criterion
1. **Clear call** — direction (down), target ($1,150), anchor (~$1,290),
   thesis and invalidation all present in the first and last sentences.
2. **Causal mechanism** — liquidation cascade + ETF outflows + funding +
   BTC beta: named flows, liquidity and positioning, not lore or a restated call.
3. **Single view, full strength** — one direction argued throughout; no
   "on the other hand", no second scenario, no stacked unrelated points.
4. **Precise invalidation** — $1,430 daily close, tied to today's observed high.
5. **Tight** — every sentence carries reasoning (call / evidence / mechanism /
   invalidation); no throat-clearing, no recycled headlines.

## Self-review checklist (5 criteria) — re-checked after revision
- [x] 1. Clear call: target $1,150, direction down, thesis + invalidation present.
- [x] 2. Causal mechanism: liquidations, ETF flows, funding, thin bids, BTC beta named — revised sentence now states the supply/demand imbalance explicitly.
- [x] 3. Single view: down only, argued at full strength, no hedging.
- [x] 4. Precise invalidation: daily close above $1,430, checkable on Binance, now with what it proves stated in the text.
- [x] 5. Tight: 4 sentences, each carrying reasoning, no filler. 560 chars (was 493), inside the 1–600 gate.

## Gate check
- UTF-8 text, 1–600 characters: **560 characters, verified locally after revision** (run log below).
- Deterministic: `main.py` writes a fixed string, stdlib only, no network.
- Revision runs: output byte-identical across 2 consecutive runs (sha256 compared, see run log).
