"""Tests for the filter that keeps shopping promos and token price calls out of the news rows."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update  # noqa: E402


class PromoTitleTest(unittest.TestCase):
    def test_promos_and_price_calls_are_dropped(self) -> None:
        for title in ("Higgsfield Black Friday Sale (DEC. 2026) – 75% Annual OFF LIVE",
                      "Cyber Monday 2026: AI deals on Grok, ElevenLabs, Runway, Canva and more",
                      "These are the Switch 2 deals we\u2019d pick up before Cyber Monday",
                      "The best Cyber Monday deals you can already shop",
                      "NordVPN Black Friday Deal: Get 78% off VPN plans in 2026",
                      "Moonshot AI (MOONSHOT) Price Prediction: Oversold bounce meets heavy-volume distribution",
                      "Moonshot AI Trades Above Pivot as Momentum Signals Stay Mixed",
                      "125+ Online Learning Deals for December 2026",
                      "Thanksgiving 2026 Green Deals Hub: EVs, e-bikes, power stations, tools, appliances, more"):
            self.assertTrue(update.is_promo_title(title), title)

    def test_news_about_sales_and_deals_is_kept(self) -> None:
        for title in ("Amazon closes in on $7.5bn deal to buy AI start-up Decart",
                      "Walmart teams up with Meta to bring Black Friday deals to AI agent Muse",
                      "Unreal deals: the scam websites targeting Black Friday bargain hunters",
                      "Cyber Monday raked in sales as shoppers sought out electronics",
                      "Black Friday Deals and Holiday Sales Are Big Money for Influencers",
                      "Moonshot AI opens Kimi for Science with up to $20,000 in research credits",
                      "Rep. Greg Meeks says Nvidia CEO Jensen Huang admitted under oath before Congress",
                      "Alphabet Energy Deals Delayed Amid Weak Muni Market",
                      "NYC Startup Funding: Series A Deals Fall to 44 From 82 as 16 Mega-Rounds Take 61% of Q3"):
            self.assertFalse(update.is_promo_title(title), title)


if __name__ == "__main__":
    unittest.main()
