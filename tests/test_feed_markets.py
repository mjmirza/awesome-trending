"""Tests for the markets list in feeds/daily.json."""

from __future__ import annotations

import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update  # noqa: E402


FETCHED = datetime(2026, 11, 30, 8, 14, tzinfo=update.BERLIN)


def _result(key: str, items: list[dict], ok: bool = True, fetched_at: datetime | None = FETCHED) -> update.SourceResult:
    r = update.SourceResult(key, key, "https://example.com")
    r.ok = ok
    r.items = items
    r.fetched_at = fetched_at
    return r


def _quote(title: str, value: float, prev: float, change: float, kind: str = "pct", asof: str = "2026-11-25") -> dict:
    return update.item("quote", title, f"https://example.com/{title}", value=value, prev=prev, asof=asof,
                       change=change, change_kind=kind)


def _coin(name: str, symbol: str, price, change_24h) -> dict:
    return update.item("coin", f"{name} ({symbol})", f"https://www.coingecko.com/en/coins/{name.lower()}",
                       price=price, change_24h=change_24h)


class FeedMarketsTest(unittest.TestCase):
    def test_quotes_keep_their_shape_and_coins_follow_the_strip(self) -> None:
        results = {
            "fred": _result("fred", [
                _quote("S&P 500", 7182.78, 7201.09, -0.254128),
                _quote("US 10-year Treasury yield", 4.85, 4.91, -6.0, kind="bp", asof="2026-11-25"),
            ]),
            "ecb_fx": _result("ecb_fx", [
                _quote("EUR/USD (ECB reference rate)", 1.0957, 1.0975, -0.16401),
            ]),
            "coingecko_markets": _result("coingecko_markets", [
                _coin("Bitcoin", "BTC", 59988.0, 0.91234),
                _coin("Ethereum", "ETH", 1670.81, 1.4),
                _coin("Solana", "SOL", 140.2, -2.5),
            ]),
        }
        rows = update.feed_markets(results)
        self.assertEqual([r["name"] for r in rows], [
            "S&P 500", "US 10-year Treasury yield", "EUR/USD (ECB reference rate)",
            "Bitcoin (BTC)", "Ethereum (ETH)",
        ])
        spx, yld, eur, btc, eth = rows
        self.assertEqual(spx["value"], 7182.78)
        self.assertEqual(spx["previous"], 7201.09)
        self.assertEqual(spx["change"], -0.2541)
        self.assertEqual(spx["change_unit"], "%")
        self.assertEqual(spx["as_of"], "2026-11-25")
        self.assertEqual(yld["change"], -6.0)
        self.assertEqual(yld["change_unit"], "bp")
        self.assertEqual(eur["change"], -0.164)
        self.assertIsNone(btc["previous"])
        self.assertEqual(btc["value"], 59988.0)
        self.assertEqual(btc["change"], 0.9123)
        self.assertEqual(btc["change_unit"], "%")
        self.assertEqual(btc["as_of"], "2026-11-30T07:14:00Z")
        self.assertEqual(btc["source"], "https://www.coingecko.com/en/coins/bitcoin")
        self.assertEqual(eth["value"], 1670.81)
        self.assertEqual(eth["as_of"], btc["as_of"])

    def test_missing_coin_change_stays_null_and_a_real_zero_is_kept(self) -> None:
        results = {
            "coingecko_markets": _result("coingecko_markets", [
                _coin("Bitcoin", "BTC", 100.0, None),
                _coin("Ethereum", "ETH", 50.0, 0.0),
            ]),
        }
        btc, eth = update.feed_markets(results)
        self.assertIsNone(btc["change"])
        self.assertEqual(eth["change"], 0.0)
        self.assertIsNone(btc["previous"])

    def test_skipped_coingecko_adds_no_coin_rows(self) -> None:
        results = {
            "fred": _result("fred", [_quote("S&P 500", 1.0, 1.0, 0.0)]),
            "coingecko_markets": _result("coingecko_markets", [_coin("Bitcoin", "BTC", 1.0, 1.0)], ok=False),
        }
        rows = update.feed_markets(results)
        self.assertEqual([r["name"] for r in rows], ["S&P 500"])

    def test_page_and_feed_use_the_same_coin_rule(self) -> None:
        coins = [
            _coin("Bitcoin", "BTC", 1.0, 1.0),
            _coin("Bitcoin Cash", "BCH", 2.0, 1.0),
            _coin("Ethereum", "ETH", 3.0, 1.0),
            _coin("Ethereum Classic", "ETC", 4.0, 1.0),
            _coin("Solana", "SOL", 5.0, 1.0),
        ]
        results = {"coingecko_markets": _result("coingecko_markets", coins)}
        page = "\n".join(update.render_markets(results))
        names = [r["name"] for r in update.feed_markets(results)]
        for coin in coins:
            title = coin["title"]
            self.assertEqual(title in page, title in names)

    def test_daily_json_markets_come_from_feed_markets(self) -> None:
        results = {
            "coingecko_markets": _result("coingecko_markets", [_coin("Bitcoin", "BTC", 59988.0, 0.9)]),
        }
        feed = update.build_feed_json(results, [], {}, FETCHED, None)
        self.assertEqual(feed["markets"], update.feed_markets(results))
        self.assertEqual(feed["markets"][0]["name"], "Bitcoin (BTC)")
        self.assertIsNone(feed["markets"][0]["previous"])


if __name__ == "__main__":
    unittest.main()
