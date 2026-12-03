"""Tests for the why-it-matters cell of an item that several sources list."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update  # noqa: E402


def _entity(*hits):
    e = update.Entity()
    for pos, (key, it) in enumerate(hits, 1):
        e.hits.append((key, it, None, pos))
    return e


HN = {"kind": "hn", "title": "Joint statement on transition to post-quantum cryptography",
      "url": "https://openai.com/index/joint-statement-post-quantum-cryptography/", "domain": "openai.com"}
BLOG = {"kind": "lab", "title": "Joint statement on transition to post-quantum cryptography",
        "url": "https://openai.com/index/joint-statement-post-quantum-cryptography/",
        "desc": "Amazon, Anthropic, Apple and others back faster adoption of post-quantum cryptography. More text here."}


class EntityWhyTest(unittest.TestCase):
    def test_hacker_news_row_borrows_the_blog_description(self) -> None:
        self.assertEqual(update.entity_why(_entity(("hn", HN), ("openai_news", BLOG))),
                         "Amazon, Anthropic, Apple and others back faster adoption of post-quantum cryptography.")

    def test_hacker_news_row_alone_still_names_the_site(self) -> None:
        self.assertEqual(update.entity_why(_entity(("hn", HN))), "Link to openai.com")

    def test_own_description_wins(self) -> None:
        self.assertEqual(update.entity_why(_entity(("openai_news", BLOG), ("hn", HN))),
                         "Amazon, Anthropic, Apple and others back faster adoption of post-quantum cryptography.")


if __name__ == "__main__":
    unittest.main()
