"""ETH Tomorrow forecast entry.

Writes a single short ETH forecast for the next day to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, stdlib only, no network. The forecast text is fixed:
it is anchored on the ETH/USDT price observed at build time
(~$1,290 on Binance, 5 Dec 2026 ~16:19 UTC, Finnhub snapshot),
after ETH broke its $1,414 open to a $1,243 low on a record
$3.76B liquidation day (4 Dec) and $155M of US spot ETH ETF
outflows on 3 Dec. Revision: the mechanism sentence now states
the supply/demand imbalance explicitly (no fresh leveraged longs
absorbing supply; liquidated longs selling bounces into thin bids),
and the invalidation now says what a $1,430 close would prove
(buyers absorbed the forced supply). Call, anchor and invalidation
level are unchanged.
"""

import os

FORECAST = (
    "CALL: ETH falls tomorrow to $1,150 from ~$1,290. "
    "This is a forced-selling cascade, not a bottom: a record $3.76B of "
    "crypto positions liquidated on Dec 4, US spot ETH ETFs lost $155M on "
    "Dec 3, and ETH broke its $1,414 open to print a $1,243 low. "
    "With perp funding near zero, no fresh leveraged longs are absorbing "
    "supply, so each bounce is sold by liquidated longs cutting losses "
    "into thin bids while BTC's quantum-panic drag pulls high-beta ETH "
    "lower. "
    "INVALIDATION: a daily close above $1,430, reclaiming today's high — "
    "proof buyers absorbed the forced supply."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
