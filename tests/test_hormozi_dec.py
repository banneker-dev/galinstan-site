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
        for k in ("hz-w2", "hz-w4", "hz-w5", "rd-h", "rd-2", "rd-3"):
            self.assertIn(t(k), page, k)
        self.assertIn(build._markup(t("hz-w3")), page)
        self.assertIn('<a href="#reading">Request your reading</a>', page)
        self.assertIn('id="reading"', page)
        # W2 to W6 sit above the hero; the reading offer under the proof strip.
        self.assertLess(page.index(t("hz-w4")), page.index("hero-2000.webp"))
        self.assertLess(page.index('class="proof-h"'), page.index('id="reading"'))

    def test_the_reading_link_carries_its_subject_and_body(self):
        href = build.mail_href("rd-target")
        self.assertEqual(href, "mailto:partners@galinstan.ai?subject=Galinstan%20Call%20Report%20reading&body=Bank%20name%3A")
        for path in (build.US_TRACK, build.DP):
            self.assertEqual(build.render_page(path).count("Galinstan%20Call%20Report%20reading"), 1, path)
        self.assertNotIn("Call%20Report%20reading", build.render_page(build.EU_TRACK))

    def test_the_treasury_suite_carries_the_pilot_block(self):
        page = build.render_page(build.TS)
        for k in ("pl-h", "pl-1", "pl-2", "pl-3", "pl-4"):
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

    def test_each_sealed_tab_links_its_proof_sheet_under_w13(self):
        self.assertEqual(build.proof_sheets(), ("faye", "stella"))
        for ai in build.proof_sheets():
            sheet = build.render_proof_sheet(ai)
            self.assertIn(f"<p>{t('sb-proof-sheet')}</p>", sheet)
            self.assertIn("2026Q1, 2026Q2, 2026Q3", sheet)  # held back quarters
            self.assertIn("Sealed at", sheet)  # its date
            self.assertNotIn("re-perform", sheet.lower())
            board = build.render_scoreboard(ai)
            self.assertIn(f'<a href="/proof/{ai}">{t("sb-proof-sheet")}</a>', board)
        self.assertNotIn('href="/proof/elena"', build.render_scoreboard("elena"))


if __name__ == "__main__":
    unittest.main()
