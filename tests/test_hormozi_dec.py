"""The Hormozi web copy of 2026-12-11 (CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md): W1 to W14 and R1 to R7, page by page."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "src"), str(ROOT / "tools")]

import build  # noqa: E402
import guards  # noqa: E402
import page_copy  # noqa: E402

t = page_copy.text


class HormoziDecember(unittest.TestCase):
    def test_the_home_page_carries_w1_to_w6_and_the_reading_offer(self):
        page = build.render_page(build.US_TRACK)
        self.assertIn(f"<h1>{t('h-us-h1')}</h1>", page)
        for k in ("hz-w2", "n3", "n4", "n5", "hz-w4", "hz-w6", "rd-h", "rd-2", "rd-3"):
            self.assertIn(t(k), page, k)
        self.assertIn(build._markup(t("hz-w3")), page)
        self.assertIn(f'<a href="#reading">{t("hz-w6")}</a>', page)
        self.assertIn(f"<strong>{t('hz-w3')}</strong>", page)  # the figure, bold
        self.assertIn('id="reading"', page)
        # W2 to W6 sit above the hero; the reading offer under the proof strip.
        self.assertLess(page.index(t("hz-w4")), page.index("hero-2000.webp"))
        self.assertLess(page.index('class="proof-h"'), page.index('id="reading"'))

    def test_the_reading_link_carries_its_subject_and_body(self):
        href = build.mail_href("rd-target")
        self.assertEqual(href, "mailto:partners@galinstan.ai?subject=Galinstan%20Call%20Report%20reading&body=Bank%20name%3A")
        for path in (build.US_TRACK, build.DP):
            self.assertGreaterEqual(build.render_page(path).count("Galinstan%20Call%20Report%20reading"), 1, path)
        self.assertNotIn("Call%20Report%20reading", build.render_page(build.EU_TRACK))

    def test_v2_closes_each_page_at_the_reading(self):
        for path, close in build.CLOSE.items():
            page = build.render_page(path)
            tail = page[page.rindex('<p class="cta">'):]
            self.assertIn("Galinstan%20Call%20Report%20reading", tail, path)
            self.assertIn(t(close), tail, path)
        board = build.render_scoreboard("faye")
        self.assertIn(t("sb-intro"), board)
        self.assertNotIn(build.SB_INTRO_PRODUCT, board)
        self.assertEqual(board.count(t("n15")), len(build.scoreboard_ais()))

    def test_the_treasury_suite_carries_the_pilot_block(self):
        page = build.render_page(build.TS)
        for k in ("pl-h", "pl-1", "pl-3", "pl-4"):
            self.assertIn(t(k), page, k)
        self.assertNotIn("$", page.split("<main>")[1].split("<footer>")[0])  # no price on the site

    def test_w10_closes_with_the_founding_slots(self):
        self.assertEqual(guards.founding_line_is_current("2027-03-31"), [])
        self.assertTrue(guards.founding_line_is_current("2027-04-01"))
        build.FOUNDING_SLOTS_OPEN = False
        try:
            self.assertNotIn(t("pl-3"), build.render_page(build.TS))
            self.assertEqual(guards.founding_line_is_current("2027-04-01"), [])
        finally:
            build.FOUNDING_SLOTS_OPEN = True

    def test_no_proof_pages_the_website_is_for_marketing(self):
        # Antwain, 2026-12-11: the proof sheets are retired; their old addresses land on the Scoreboard tabs.
        for ai in ("faye", "stella"):
            self.assertNotIn("/proof/", build.render_scoreboard(ai))
            self.assertEqual(build.MOVED[f"/proof/{ai}"], f"{build.SCOREBOARD}/{ai}")
        self.assertFalse((build.ASSETS / "proof").exists())


if __name__ == "__main__":
    unittest.main()


class SpotScopingReverted(unittest.TestCase):
    """D238: the site shows insight, not statements. No test period on W3; no repeat-the-evidence clauses."""

    def test_no_scoping_on_the_home_and_pilot_lines(self):
        t = build.page_copy.text
        self.assertFalse(t("hz-w3").startswith("From 2023"))
        self.assertNotIn("examiner", t("hz-w2"))
        self.assertNotIn("repeat", t("pl-1"))
        self.assertNotIn("pl-2", {l.id for l in build.page_copy.LINES})



class SiteDiscipline(unittest.TestCase):
    def test_a_page_that_does_not_end_at_the_pipeline_fails(self):
        bad = '<main><p class="cta"><a href="/privacy">Privacy</a></p><footer></footer></main>'
        good = '<main><p class="cta"><a href="mailto:partners@galinstan.ai?subject=x">Request</a></p><footer>'
        self.assertTrue(guards.pages_end_at_a_pipeline_step([("x.html", bad)]))
        self.assertEqual(guards.pages_end_at_a_pipeline_step([("x.html", good)]), [])
