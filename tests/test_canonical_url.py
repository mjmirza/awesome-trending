"""Tests for the URL key that merges the same item across sources."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update  # noqa: E402


def _results(*lists) -> dict:
    out = {}
    for key, name, items in lists:
        r = update.SourceResult(key, name, "https://example.com")
        r.ok = True
        r.items = items
        out[key] = r
    return out


class CanonicalUrlTest(unittest.TestCase):
    def test_leading_tracking_param_keeps_the_real_query(self) -> None:
        self.assertEqual(
            update.canonical_url("https://example.com/story?utm_source=twitter&id=1"),
            "https://example.com/story?id=1")
        self.assertEqual(
            update.canonical_url("https://example.com/story?utm_source=twitter&utm_medium=social&id=9"),
            "https://example.com/story?id=9")
        self.assertEqual(
            update.canonical_url("https://Example.com/Story/?UTM_Source=Twitter&id=2"),
            "https://example.com/story?id=2")

    def test_only_tracking_params_are_removed(self) -> None:
        self.assertEqual(
            update.canonical_url("https://example.com/story?utm_source=feed"),
            "https://example.com/story")
        self.assertEqual(
            update.canonical_url("https://example.com/story?ref=rss&utm_medium=feed"),
            "https://example.com/story")
        self.assertEqual(
            update.canonical_url("https://www.example.com/a/b/?utm_campaign=spring"),
            "https://example.com/a/b")

    def test_tracking_params_after_a_real_query_still_drop(self) -> None:
        self.assertEqual(
            update.canonical_url("https://example.com/story?id=1&utm_source=x&ref=rss"),
            "https://example.com/story?id=1")
        self.assertEqual(
            update.canonical_url("https://example.com/story?id=1&utm_medium=feed&ok=2"),
            "https://example.com/story?id=1&ok=2")

    def test_other_parameters_stay(self) -> None:
        self.assertEqual(
            update.canonical_url("https://example.com/story?fbclid=abc&id=1"),
            "https://example.com/story?fbclid=abc&id=1")
        self.assertNotEqual(
            update.canonical_url("https://example.com/story?id=1"),
            update.canonical_url("https://example.com/story?id=2"))

    def test_scheme_host_and_mobile_prefix(self) -> None:
        self.assertEqual(
            update.canonical_url("HTTP://WWW.Example.com/Path/"),
            "https://example.com/path")
        self.assertEqual(
            update.canonical_url("https://m.example.com/Path/#section"),
            "https://example.com/path")

    def test_github_arxiv_and_smithery_keys(self) -> None:
        self.assertEqual(
            update.canonical_url("http://www.GitHub.com/Owner/Repo"),
            "https://github.com/owner/repo")
        self.assertEqual(
            update.canonical_url("https://GitHub.com/Owner/Repo/issues/1"),
            "https://github.com/owner/repo")
        self.assertEqual(
            update.canonical_url("https://arxiv.org/pdf/2611.34232.pdf"),
            "arxiv:2611.34232")
        self.assertEqual(
            update.canonical_url("https://arxiv.org/abs/2611.34232v2"),
            update.canonical_url("https://huggingface.co/papers/2611.34232"))
        self.assertEqual(
            update.canonical_url("https://smithery.ai/server/Brave/"),
            "smithery:brave")
        self.assertEqual(
            update.canonical_url("https://registry.smithery.ai/servers/brave"),
            "smithery:brave")

    def test_empty_url(self) -> None:
        self.assertEqual(update.canonical_url(""), "")
        self.assertEqual(update.canonical_url("   "), "")


class DedupeMergeTest(unittest.TestCase):
    def test_same_article_with_a_leading_utm_is_one_item(self) -> None:
        results = _results(
            ("techmeme", "Techmeme", [
                update.item("news", "Chip supply tightens",
                            "https://example.com/story?utm_source=twitter&id=1", outlet="The Verge"),
                update.item("news", "Chip supply is tightening",
                            "https://example.com/story?id=1&utm_medium=rss", outlet="Wire"),
            ]),
        )
        ents = update.build_entities(results)
        self.assertEqual(len(ents), 1)
        self.assertEqual(len(ents[0].hits), 2)

    def test_different_query_ids_stay_separate(self) -> None:
        results = _results(
            ("techmeme", "Techmeme", [
                update.item("news", "First", "https://example.com/story?utm_source=twitter&id=1"),
                update.item("news", "Second", "https://example.com/story?id=2"),
            ]),
        )
        ents = update.build_entities(results)
        self.assertEqual(len(ents), 2)

    def test_paper_code_repo_joins_the_repo(self) -> None:
        results = _results(
            ("gh_daily", "GitHub trending · today", [
                update.item("repo", "Owner/Repo", "https://github.com/owner/repo", stars=10, gained=4),
            ]),
            ("hf_papers", "Hugging Face · daily papers", [
                update.item("paper", "A paper", "https://arxiv.org/abs/2611.34232",
                            github="https://github.com/Owner/Repo"),
            ]),
        )
        ents = update.build_entities(results)
        self.assertEqual(len(ents), 1)
        self.assertEqual(ents[0].families, ["GitHub", "Hugging Face"])

    def test_headlines_merge_on_normalised_title(self) -> None:
        results = _results(
            ("verge", "The Verge", [
                update.item("news", "Same Headline!", "https://www.theverge.com/one"),
            ]),
            ("techcrunch", "TechCrunch", [
                update.item("news", "same headline", "https://techcrunch.com/two"),
            ]),
        )
        ents = update.build_entities(results)
        self.assertEqual(len(ents), 1)
        self.assertEqual(len(ents[0].families), 2)


if __name__ == "__main__":
    unittest.main()
