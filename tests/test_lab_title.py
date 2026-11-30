"""Tests for the Google News headline filter on the AI labs pages."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update  # noqa: E402


def _names_lab(lab: str, title: str) -> bool:
    return re.search(update.LAB_TITLE_RE[lab], title, re.I) is not None


class MoonshotTitleTest(unittest.TestCase):
    def test_model_headlines_are_kept(self) -> None:
        for title in ("Kimi engineer who went viral in maid outfit resigns",
                      "Chinese AI model delays: reported risks for GLM-5.5 and Kimi K4",
                      "Best Free AI for Coding in 2026: DeepSeek V4 Pro, Qwen 3.6 & Kimi K2.6 Tested",
                      "DeepSeek and Moonshot AI Share Open-Source Storage Stack"):
            self.assertTrue(_names_lab("moonshot", title), title)

    def test_formula_one_drivers_are_dropped(self) -> None:
        for title in ("Kimi Antonelli",
                      "George Russell left to rue more rotten luck as Kimi Antonelli wins in Qatar",
                      "F1 world champion Kimi Antonelli wins Qatar Grand Prix for 10th victory of season",
                      "Kimi Raikkonen returns to the paddock",
                      "Kimi Räikkönen returns to the paddock"):
            self.assertFalse(_names_lab("moonshot", title), title)

    def test_driver_headline_that_also_names_moonshot_is_kept(self) -> None:
        self.assertTrue(_names_lab("moonshot", "Moonshot AI sponsors Kimi Antonelli"))


if __name__ == "__main__":
    unittest.main()
