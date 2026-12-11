"""Tests for the site build and its guards. Standard library only — `python3 -m unittest`.

Zero dependencies is deliberate. The practice runs 268 headless tests with none
(`50_Claude_Outputs/METHOD_FROM_JJ.md` section 5), and a test suite that needs an install
is a test suite that does not run on the machine where the mistake is being made.

Every guard is tested in both directions: a page that should pass, and a page that should
fail. *"Counting the absence of something is not a test until you have confirmed the thing
ran."*
"""

import dataclasses
import html
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

import build  # noqa: E402
import page_copy  # noqa: E402
from tools import guards  # noqa: E402
from tools import verify_live  # noqa: E402


class BuildTests(unittest.TestCase):
    def test_every_allowlisted_file_renders(self):
        for name, render in build.ALLOWLIST.items():
            with self.subTest(name=name):
                self.assertTrue(render().strip(), f"{name} rendered empty")

    def test_public_matches_a_fresh_build(self):
        """CI fails if a generated file differs from what is committed."""
        for name, render in build.ALLOWLIST.items():
            with self.subTest(name=name):
                built = render()
                path = ROOT / "public" / name
                committed = path.read_bytes() if isinstance(built, bytes) else path.read_text(encoding="utf-8")
                self.assertEqual(
                    committed,
                    built,
                    f"public/{name} is stale. Run python3 build.py and commit the result.",
                )

    def test_the_sitemap_dates_a_page_by_its_copy_and_not_by_the_clock(self):
        """`lastmod` was `date.today()`, so the committed build went stale at midnight
        UTC and CI failed a pull request that had changed nothing on the page."""
        approved = {item.approved_on for item in page_copy.LINES if item.approved_on}
        stamped = re.findall(r"<lastmod>([^<]+)</lastmod>", build.render_sitemap())
        self.assertTrue(stamped, "the sitemap carried no lastmod at all")
        for stamp in stamped:
            self.assertIn(stamp, approved, "a lastmod no string in the register accounts for")

    def test_the_sitemap_follows_the_register_when_a_string_is_re_approved(self):
        """The other direction: the date has to move when the copy's approval moves,
        or the test above would pass just as well on a constant."""
        before = re.findall(r"<lastmod>([^<]+)</lastmod>", build.render_sitemap())
        headline = page_copy.BY_ID["h-eu-h1"]
        page_copy.BY_ID["h-eu-h1"] = dataclasses.replace(headline, approved_on="2027-01-01")
        try:
            sitemap = build.render_sitemap()
            after = re.findall(r"<lastmod>([^<]+)</lastmod>", sitemap)
        finally:
            page_copy.BY_ID["h-eu-h1"] = headline
        self.assertNotEqual(before, after)
        # The EU track's headline is its 28 Nov 2026 one (Spot's Hormozi copy).
        track = re.search(rf"<loc>{build.SITE_URL}{build.EU_TRACK}</loc><lastmod>([^<]+)</lastmod>", sitemap)
        self.assertEqual(track.group(1), "2027-01-01", "the EU track ignored its own copy")

    def test_public_holds_nothing_the_allowlist_does_not_name(self):
        """Deploy an allowlist, not the checkout."""
        public = ROOT / "public"
        actual = {p.relative_to(public).as_posix() for p in public.rglob("*") if p.is_file()}
        self.assertEqual(actual, set(build.ALLOWLIST))

    def test_the_approved_headline_ships_verbatim(self):
        headline = page_copy.line("h-eu-h1")
        self.assertEqual(headline.status, page_copy.APPROVED)
        self.assertIn(
            headline.text.replace("&", "&amp;"),
            (ROOT / "public" / "eu-banks.html").read_text(encoding="utf-8"),
        )

    def test_a_placeholder_would_render_as_a_marker_and_never_as_a_blank(self):
        """No placeholders remain, so this checks the mechanism rather than the page."""
        probe = page_copy.Line(id="probe", status=page_copy.PLACEHOLDER, text="", note="a fact nobody supplied")
        page_copy.BY_ID["probe"] = probe
        try:
            self.assertTrue(page_copy.text("probe").startswith("[[TODO:"))
        finally:
            del page_copy.BY_ID["probe"]

    def test_the_page_carries_no_placeholder_markers(self):
        self.assertNotIn("[[TODO:", (ROOT / "public" / "us-banks.html").read_text("utf-8"))

    def test_the_contact_address_is_a_mail_link_with_the_approved_subject(self):
        """The pre-filled subject is the whole of the site's source attribution."""
        body = (ROOT / "public" / "us-banks.html").read_text("utf-8")
        self.assertIn("mailto:partners@galinstan.ai?subject=", body)
        self.assertNotIn("partners@banneker.net", body, "the retired address is still served")
        self.assertIn("via%20galinstan.ai", body)
        self.assertNotIn("antwain@banneker.net", body, "the retired address is still served")

    def test_the_footer_domain_is_not_invented_into_a_link(self):
        body = (ROOT / "public" / "us-banks.html").read_text("utf-8")
        self.assertIn("banneker.net", body)
        self.assertNotIn('href="https://banneker.net', body)


class GuardsPassOnTheRealBuild(unittest.TestCase):
    def test_no_external_references(self):
        self.assertEqual(guards.no_external_references(), [])

    def test_no_dashes_as_punctuation(self):
        self.assertEqual(guards.no_dashes_as_punctuation(), [])

    def test_page_prose_comes_from_the_register(self):
        self.assertEqual(guards.page_prose_comes_from_the_register(), [])

    def test_required_metadata(self):
        self.assertEqual(guards.required_metadata(), [])


class GuardsFailWhenTheyShould(unittest.TestCase):
    """The other direction. A guard that has never failed has never been shown to run."""

    def test_a_struck_statement_on_a_page_fails_and_a_quoted_one_does_not(self):
        """RULES.md D12: the nine strikes load from the shared list, and Cowork's quotation rule holds."""
        self.assertEqual([sid for sid, _ in guards.struck_patterns()], ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9"])
        caught = guards.no_struck_statements(pages=[("p.html", "<p>It certifies nothing.</p>")], record=ROOT / "absent")
        self.assertTrue(any(f.startswith("S1 p.html") for f in caught))
        quoted = guards.no_struck_statements(pages=[("p.html", '<p>He struck "certifies nothing".</p>')], record=ROOT / "absent")
        self.assertEqual(quoted, [])

    def test_a_method_term_on_a_page_fails_and_a_quoted_one_does_not(self):
        """RULES.md D14: the ten method terms load from the shared list, and Cowork's quotation rule holds."""
        self.assertEqual([m for m, _ in guards.struck_patterns(guards.METHOD_COPY, prefix="M")],
                         [f"M{n}" for n in range(1, 11)])
        caught = guards.no_method_terms(pages=[("p.html", "<p>Our formulation is exact.</p>")], record=ROOT / "absent")
        self.assertTrue(any(f.startswith("M2 p.html") for f in caught))
        quoted = guards.no_method_terms(pages=[("p.html", '<p>Never say "formulation".</p>')], record=ROOT / "absent")
        self.assertEqual(quoted, [])

    def test_the_method_list_must_match_the_drive_where_it_is_mounted(self):
        import tempfile

        with tempfile.TemporaryDirectory() as d:
            other = pathlib.Path(d) / "METHOD_TERMS.md"
            other.write_text(guards.METHOD_COPY.read_text() + "| M11 | x | `x` |\n")
            self.assertIn("differs from the list of record", guards.no_method_terms(pages=[], record=other)[0])

    def test_the_copy_of_the_list_must_match_the_drive_where_it_is_mounted(self):
        import tempfile

        with tempfile.TemporaryDirectory() as d:
            other = pathlib.Path(d) / "STRUCK_STATEMENTS.md"
            other.write_text(guards.STRUCK_COPY.read_text() + "| S7 | x | `x` | y | z |\n")
            self.assertIn("differs from the list of record", guards.no_struck_statements(pages=[], record=other)[0])

    def test_external_script_is_caught(self):
        page = [("index.html", '<script src="https://cdn.example.com/a.js"></script>')]
        self.assertTrue(guards.no_external_references(page))

    def test_external_stylesheet_is_caught(self):
        page = [("index.html", '<link rel="stylesheet" href="/local.css">')]
        self.assertTrue(guards.no_external_references(page))

    def test_font_cdn_is_caught(self):
        page = [("index.html", "<style>@import url(https://fonts.googleapis.com/x);</style>")]
        self.assertTrue(guards.no_external_references(page))

    def test_absolute_url_to_a_third_party_is_caught(self):
        page = [("index.html", '<a href="https://example.com/x">x</a>')]
        self.assertTrue(guards.no_external_references(page))

    def test_our_own_absolute_url_is_not_caught(self):
        page = [("index.html", '<link rel="canonical" href="https://galinstan.ai/">')]
        self.assertEqual(guards.no_external_references(page), [])

    def test_each_dash_as_punctuation_is_caught(self):
        """RULES.md D2. Every sample is a string this site actually served."""
        samples = {
            "em dash in the old headline": "European banks \u2014 the analysis runs inside your perimeter",
            "em dash in the old privacy title": "Privacy \u2014 Galinstan",
            "en dash": "Tier A \u2013 Tier B",
            "spaced hyphen": "inside your perimeter - not ours",
            "hyphen opening a clause": "no outbound connection -not for licensing",
            "hyphen closing a clause": "no outbound connection- not for licensing",
        }
        for label, text in samples.items():
            with self.subTest(dash=label):
                self.assertTrue(
                    guards._LOOSE_HYPHEN.search(text)
                    or any(ch in text for ch, _ in guards._DASH_AS_PUNCTUATION),
                    f"{label!r} passed the dash guard",
                )

    def test_hyphenated_compounds_are_spelling_and_pass(self):
        """The other half of D2: hyphenated compounds are fine."""
        for text in (
            "Air-gapped, on-premise, high-quality liquid assets.",
            "Air-gapped optimization and audit software for European banks.",
            "air-gapped",
        ):
            with self.subTest(text=text):
                self.assertFalse(guards._LOOSE_HYPHEN.search(text))
                self.assertFalse(any(ch in text for ch, _ in guards._DASH_AS_PUNCTUATION))

    def test_a_dash_in_a_page_outside_the_copy_register_is_caught(self):
        """The half that matters. The /privacy and /404 titles were never register strings,
        which is how they kept their dashes through every copy review.
        """
        page = [("privacy.html", "<title>Privacy \u2014 Galinstan</title>")]
        self.assertTrue(guards.no_dashes_as_punctuation(page))

    def test_css_arithmetic_is_not_a_dash(self):
        """Why the served-page pass is limited to real dashes: the build inlines CSS."""
        page = [("index.html", "<style>main { width: calc(100% - 2rem); margin: -1.5rem 0; }</style>")]
        self.assertEqual(guards.no_dashes_as_punctuation(page), [])

    def test_prose_invented_in_the_renderer_is_caught(self):
        """The whole point. Six strings sat in build.py until this guard existed, and two of
        them carried an em dash through every copy review by not being register strings.
        """
        page = [("404.html", "<h1>That page does not exist.</h1>")]
        self.assertEqual(guards.page_prose_comes_from_the_register(page), [])
        invented = [("404.html", "<h1>Sorry, we could not find that.</h1>")]
        self.assertTrue(guards.page_prose_comes_from_the_register(invented))

    def test_a_fragment_of_an_approved_string_passes(self):
        """A `**lead-in**` renders as two text nodes around a <strong>, so a node is
        legitimately a fragment rather than a whole string.
        """
        page = [("deployment.html", "<p><strong>What leaves.</strong> Nothing, by design.</p>")]
        self.assertEqual(guards.page_prose_comes_from_the_register(page), [])

    def test_css_and_script_are_not_prose(self):
        page = [("index.html", "<style>body { font-family: Georgia; }</style>"
                               "<script>const x = 'not copy';</script>")]
        self.assertEqual(guards.page_prose_comes_from_the_register(page), [])

    def test_a_search_description_is_prose(self):
        """It is what a search result shows, so it is read by a visitor like any other string."""
        page = [("index.html", '<meta name="description" content="Invented by a renderer.">')]
        self.assertTrue(guards.page_prose_comes_from_the_register(page))

    def test_missing_metadata_is_caught(self):
        page = [("index.html", "<html><title>x</title></html>")]
        self.assertTrue(guards.required_metadata(page))


class DeclaredAddresses(unittest.TestCase):
    """One address per page, in the sitemap, the canonical and every internal link.

    The host serves `privacy.html` at `/privacy` and redirects the `.html` form to it, so
    the first release declared a URL that could not be indexed and indexed a URL it had
    never declared. None of that was visible from the build.
    """

    def test_the_real_build_agrees_with_itself(self):
        self.assertEqual(guards.declared_addresses_agree(), [])

    def test_a_canonical_pointing_somewhere_else_is_caught(self):
        page = build.render_privacy().replace(
            f'rel="canonical" href="{build.SITE_URL}/privacy"',
            f'rel="canonical" href="{build.SITE_URL}/privacy.html"',
        )
        failures = guards.declared_addresses_agree(pages=[("privacy.html", page)])
        self.assertTrue(any("canonical" in f for f in failures), failures)

    def test_a_link_to_the_redirecting_form_is_caught(self):
        page = build.render_page(build.US_TRACK).replace('href="/privacy"', 'href="/privacy.html"')
        failures = guards.declared_addresses_agree(pages=[("index.html", page)])
        self.assertTrue(any("redirects" in f for f in failures), failures)

    def test_an_undeclared_url_in_the_sitemap_is_caught(self):
        sitemap = build.render_sitemap().replace(f"{build.SITE_URL}/privacy", f"{build.SITE_URL}/privacy.html")
        failures = guards.declared_addresses_agree(sitemap=sitemap)
        self.assertTrue(any("is not declared" in f for f in failures), failures)


class CrawlerPolicy(unittest.TestCase):
    """Decision 13, approved 2026-09-21: present, not trained on."""

    def test_the_built_robots_carries_the_signal_inside_the_group(self):
        self.assertEqual(guards.crawler_policy(), [])
        self.assertIn(build.CONTENT_SIGNAL, build.render_robots())

    def test_a_missing_signal_is_caught(self):
        served = build.render_robots().replace(build.CONTENT_SIGNAL + "\n", "")
        self.assertTrue(guards.crawler_policy(served=served))

    def test_a_signal_outside_the_group_is_caught(self):
        """A content signal applies to the group it sits in, so placement is the policy."""
        served = build.render_robots().replace(build.CONTENT_SIGNAL + "\n", "")
        served = f"{build.CONTENT_SIGNAL}\n\n{served}"
        failures = guards.crawler_policy(served=served)
        self.assertTrue(any("outside" in f for f in failures), failures)


class TheVerifierRefusesRedirects(unittest.TestCase):
    """Following a redirect is how a verifier confirms a URL that does not exist."""

    def test_a_redirect_on_a_declared_address_fails(self):
        original = verify_live.fetch

        def redirected(url, accept=None):
            raise verify_live.Redirected(url, 308, "https://galinstan.ai/privacy")

        verify_live.fetch = redirected
        try:
            failures = verify_live.verify("https://galinstan.ai/privacy.html")
        finally:
            verify_live.fetch = original
        self.assertEqual(len(failures), 1)
        self.assertIn("308", failures[0])

    def test_the_handler_does_not_follow(self):
        handler = verify_live._RefuseRedirects()
        self.assertIsNone(
            handler.redirect_request(None, None, 308, "", {}, "https://galinstan.ai/privacy")
        )


class PublicationGate(unittest.TestCase):
    """Updated 2026-09-21, deliberately: all twelve strings were approved.

    The previous version asserted the gate *fails*, and said in its own message that
    approval was the only thing that should change it. That is what happened. The
    mechanism is still tested in both directions — an unapproved string must still
    block, which is what matters when the next page is added.
    """

    # Updated 2026-10-30, deliberately: the universal home page and the US track (Spot's ask of
    # that day) add claims that wait for Antwain's yes on the preview. Until then the gate must
    # name each of them and nothing else, which is the mechanism working, not the site broken.
    def test_the_gate_names_exactly_the_strings_not_yet_approved(self):
        expected = [f"copy {line.id!r} is {line.status}, not approved" for line in page_copy.blockers()]
        self.assertEqual(guards.publication_gate(), expected)

    def test_every_string_carries_the_date_it_was_approved(self):
        for line in page_copy.LINES:
            if line.status == page_copy.LABEL:  # a label is final as written and carries no approval date
                continue
            if line.status in (page_copy.PENDING, page_copy.PLACEHOLDER):
                self.assertEqual(line.approved_on, "", line.id)  # nothing unapproved claims a date
                continue
            self.assertEqual(line.status, page_copy.APPROVED, line.id)
            self.assertRegex(line.approved_on, r"^\d{4}-\d{2}-\d{2}$", line.id)

    def test_a_label_ships_without_an_approval(self):
        self.assertFalse(page_copy.Line(id="probe", status=page_copy.LABEL, text="Deployment").blocks_publication)

    def test_an_unapproved_string_still_blocks_a_release(self):
        original = page_copy.BY_ID["body-1"]
        replacement = page_copy.Line(id="body-1", status=page_copy.PENDING, text=original.text)
        position = page_copy.LINES.index(original)
        page_copy.LINES[position] = replacement
        page_copy.BY_ID["body-1"] = replacement
        try:
            self.assertTrue(any("body-1" in f for f in guards.publication_gate()))
        finally:
            page_copy.LINES[position] = original
            page_copy.BY_ID["body-1"] = original

    def test_analytics_is_configured(self):
        self.assertIsNotNone(build.ANALYTICS)


class LiveResponseVerification(unittest.TestCase):
    """Guards over what a visitor is served. The beacon is injected after the build."""

    URL = "https://galinstan.ai/"

    def test_the_permitted_beacon_passes_on_a_marketing_path(self):
        body = '<script src="https://static.cloudflareinsights.com/beacon.min.js"></script>'
        self.assertEqual(guards.live_response_has_only_permitted_fetches(self.URL, body), [])

    def test_any_other_third_party_host_fails(self):
        body = '<script src="https://cdn.example.com/a.js"></script>'
        failures = guards.live_response_has_only_permitted_fetches(self.URL, body)
        self.assertTrue(any("cdn.example.com" in f for f in failures))

    def test_a_font_service_fails_even_though_it_is_ordinary(self):
        body = '<link href="https://fonts.googleapis.com/css2?family=X">'
        self.assertTrue(guards.live_response_has_only_permitted_fetches(self.URL, body))

    def test_the_beacon_is_not_permitted_on_an_air_gapped_path(self):
        body = '<script src="https://static.cloudflareinsights.com/beacon.min.js"></script>'
        failures = guards.live_response_has_only_permitted_fetches("https://galinstan.ai/demo", body)
        self.assertTrue(any("air-gapped path" in f for f in failures))

    def test_our_own_host_passes(self):
        body = '<link rel="canonical" href="https://galinstan.ai/">'
        self.assertEqual(guards.live_response_has_only_permitted_fetches(self.URL, body), [])



class RegionFunnels(unittest.TestCase):
    """Cowork's ask 202: two funnels, the region served first. `tools/verify_live.py` checks the edge's decision."""

    def _page(self, path):
        return (ROOT / "public" / f"{path[1:]}.html").read_text(encoding="utf-8")

    def _links(self, path):
        return set(re.findall(r'href="(/[^"]*)"', self._page(path)))

    def test_there_is_no_page_at_the_root(self):
        self.assertFalse((ROOT / "public" / "index.html").exists())
        self.assertNotIn("/", build.SITEMAP)

    def test_a_funnel_links_to_itself_and_to_the_other_landing_twice(self):
        """The switcher and, since 28 Nov 2026, the audience entries (US banks, EU banks, Regulators) on every page."""
        for path in build.PAGE_LABELS:
            region = build.region_of(path)
            if region is None:
                continue
            other = "eu" if region == "us" else "us"
            across = {link for link in self._links(path) if build.region_of(link) == other}
            self.assertEqual(across, {f"/{other}-banks"}, path)
            self.assertEqual(self._page(path).count(f'href="/{other}-banks"'), 2, path)

    def test_the_root_sends_a_stored_choice_first_and_otherwise_by_country(self):
        source = (ROOT / "functions" / "index.js").read_text(encoding="utf-8")
        self.assertLess(source.index("stored-choice"), source.index("edge-country"))
        self.assertIn("status: 302", source)
        self.assertIn("no-store", source)
        countries = set(re.findall(r'"([A-Z]{2})"', source))
        eu = {"AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE", "IT", "LV", "LT", "LU",
              "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"}
        self.assertEqual(countries, eu | {"IS", "LI", "NO", "GB", "CH"})

    def test_the_moved_addresses_redirect_permanently(self):
        served = (ROOT / "public" / "_redirects").read_text(encoding="utf-8").splitlines()
        for old, new in build.MOVED.items():
            self.assertIn(f"{old} {new} 301", served)
            self.assertIn(f"{old}.html {new} 301", served)
            self.assertNotIn(old, build.SITEMAP)

    def test_federal_is_regulators_on_every_page(self):
        """CODY_ASK_REGULATORS_TAB_AND_PAGE_2026-12-04.md, approved by Antwain 2026-12-04: no page carries the navigation
        label Federal or an internal link to /federal; /federal redirects permanently to /regulators."""
        for path in build.PAGE_LABELS:
            page = self._page(path) if hasattr(self, "_page") else build.render_page(path)
            self.assertNotRegex(page, r'<a [^>]*>\s*Federal\s*</a>', path)
            self.assertNotRegex(page, r'href="/federal(?:\.html)?["#?]', path)
        self.assertIn("/federal /regulators 301", build.render_redirects())
        self.assertIn("/regulators", build.SITEMAP)
        self.assertNotIn("/federal", build.SITEMAP)
        page = build.render_page("/regulators")
        self.assertIn("<title>For regulators | Galinstan", page)
        self.assertIn("<h1>One calculation. Both sides of the examination.</h1>", page)  # N19, 2026-12-11
        paras = [page.index(page_copy.text(f"h-fed-{n}")[:40]) for n in (1, 2, 3, 4)]
        self.assertEqual(paras, sorted(paras))
        self.assertTrue(page_copy.text("h-fed-3").startswith("The same calculation serves both sides of the examination."))

    def test_the_4_dec_search_titles_and_regulators_description(self):
        """CODY_ASK_SEO_TITLES_2026-12-04.md, lines 1 to 3, approved by Antwain 2026-12-04, verbatim."""
        sb = (ROOT / "public" / "scoreboard.html").read_text(encoding="utf-8")
        faye = (ROOT / "public" / "scoreboard" / "faye.html").read_text(encoding="utf-8")
        self.assertIn("<title>AI Scoreboard: dollars saved, tested on unseen data | Galinstan</title>", sb)
        self.assertIn("<title>FAYE predicts deposit rates and cost | Galinstan AI Scoreboard</title>", faye)
        self.assertIn('name="description" content="Evidence a supervisor can repeat. One calculation for the bank and the '
                      'supervisor, so the examination starts from one set of numbers."', build.render_page("/regulators"))

    def test_cole_is_retired_and_stella_is_served_again(self):
        redirects = build.render_redirects()
        self.assertIn("/scoreboard/cole /scoreboard 301", redirects)
        self.assertNotIn("cole", build.scoreboard_ais())
        self.assertNotIn("scoreboard/cole.html", build.ALLOWLIST)
        self.assertNotIn("/scoreboard/cole", build.SITEMAP)
        # D232 (Antwain, 2026-12-11): STELLA is public again, for $50 to $100 billion banks.
        self.assertFalse(any(ln.startswith("/scoreboard/stella ") for ln in redirects.splitlines()))
        self.assertIn("stella", build.scoreboard_ais())
        self.assertIn("scoreboard/stella.html", build.ALLOWLIST)

    def test_no_redirect_shadows_a_served_page(self):
        served = {"/" + name.removesuffix(".html") for name in build.ALLOWLIST if name.endswith(".html")}
        self.assertFalse(served & set(build.MOVED))

    def test_hreflang_is_between_the_two_landings(self):
        for path in (build.US_TRACK, build.EU_TRACK):
            page = self._page(path)
            self.assertIn(f'hreflang="en-US" href="{build.SITE_URL}/us-banks"', page)
            self.assertIn(f'hreflang="en" href="{build.SITE_URL}/eu-banks"', page)
            self.assertIn(f'hreflang="x-default" href="{build.SITE_URL}/"', page)

    def test_the_us_funnel_says_nothing_air_gapped_only(self):
        for path in (*build.US_PAGES, build.US_TRACK):
            page = self._page(path)
            for line_id in ("il-body-4", "dep-body-1", "dep-body-4"):
                self.assertNotIn(build._markup(page_copy.text(line_id)), page, path)
        self.assertNotIn(page_copy.text("il-meta-title"), self._page("/us-banks/intraday-liquidity"))

    def test_the_us_landing_is_the_28_nov_copy(self):
        """Spot's Hormozi copy, approved 2026-11-28: the pilot sentence as the headline, the illustration with no label (Antwain, 2026-11-28),
        the Treasury Suite linked from its own sentence, Regulators linked from the footer, and the US paper, not the EU's."""
        page = self._page("/us-banks")
        self.assertIn(f"<h1>{page_copy.text('h-us-h1')}</h1>", page)
        self.assertNotIn("Illustration, not a client result.", page)  # removed: Antwain, 2026-11-28
        self.assertRegex(page, r'See <a href="/us-banks/treasury-suite"[^>]*>the Treasury Suite</a>\.')  # labels: ask 187
        self.assertRegex(page, r'<p class="foot-link"><a href="/regulators"[^>]*>Galinstan for Regulators</a></p>')
        self.assertNotIn(build.BRIEF_PATH, page)  # the EU brief is DORA-framed
        self.assertIn(f'href="{build.US_BRIEF_PATH}"', page)

    def test_every_page_lists_the_four_header_entries_in_order(self):
        # AI Scoreboard (was Meet our AI) is the fourth (CODY_ASK_SCOREBOARD_PUBLIC_LAYOUT_SEO_2026-11-30.md, Task 3).
        for path in build.PAGE_LABELS:
            nav = re.search(r'<nav class="aud">(.*?)</nav>', self._page(path), re.S).group(1)
            self.assertEqual(re.findall(r'href="([^"]+)"', nav), ["/us-banks", "/eu-banks", "/regulators", "/scoreboard"], path)
            self.assertIn('class="change"', self._page(path)) if build.region_of(path) else None

    def test_the_us_brief_is_its_own_paper_with_no_dora_in_it(self):
        self.assertEqual(guards.us_brief_matches_its_source(), [])
        source = build.render_brief_source("usbrief")
        self.assertIn(page_copy.text("usbrief-title"), source)
        self.assertNotIn("DORA", source)
        self.assertNotIn("EBA", source)
        for path in build.PAGE_LABELS:
            if build.region_of(path) == "eu":
                self.assertNotIn(build.US_BRIEF_PATH, self._page(path))

    def test_an_idea_appears_once_in_each_funnel(self):
        once = {"us": ("home-body-1", "home-body-2", "us-il-figure", "il-body-1"), "eu": ("il-body-1", "il-body-3")}
        for region, lines in once.items():
            pages = [self._page(p) for p in build.PAGE_LABELS if build.region_of(p) == region]
            for line_id in lines:
                held = sum(build._markup(page_copy.text(line_id)) in page for page in pages)
                self.assertLessEqual(held, 1, line_id)

    def test_the_cookie_is_set_only_by_the_click(self):
        script = build.REGION_SCRIPT
        self.assertEqual(script.count("document.cookie"), 1)
        self.assertLess(script.index('addEventListener("click"'), script.index("document.cookie"))
        self.assertIn("region=", script)
        self.assertNotIn("localStorage", script)


if __name__ == "__main__":
    unittest.main()


class LiveVerifierExpectations(unittest.TestCase):
    """The live verifier's per-page expectations, checked against the register.

    The first version asserted the front page's headline on every URL, so /privacy.html
    failed a check it could never have passed — and because the deploy workflow passes
    both URLs, a release would have failed on it. Caught on a preview deploy rather than
    on the tag, which is the argument for running one.
    """

    def setUp(self):
        from tools import verify_live

        self.verify_live = verify_live

    def test_every_expectation_quotes_a_string_the_page_serves(self):
        """Approved, or pending on a preview (2026-10-30, the US track): a pending string
        renders in a preview build and blocks production, so it is what that preview serves
        and what production would serve once Antwain says yes. Never a placeholder."""
        for path, (line_id, fragment) in self.verify_live.EXPECTED.items():
            with self.subTest(path=path):
                line = page_copy.line(line_id)
                self.assertIn(line.status, (page_copy.APPROVED, page_copy.PENDING))
                self.assertIn(fragment, line.text)

    def test_every_declared_address_has_an_expectation(self):
        """A page nobody said what to expect from is unchecked, not passing.

        Keyed by the address the site declares rather than by the filename the build
        writes. They are not the same thing: the host serves `privacy.html` at `/privacy`,
        and the verifier now refuses redirects, so a filename here would name a URL that
        cannot be verified.
        """
        covered = set(self.verify_live.EXPECTED) | self.verify_live.BINARY | set(build.DEMO_LABELS)
        self.assertTrue(
            set(build.SITEMAP) <= covered,
            f"no expectation for {set(build.SITEMAP) - covered}",
        )

    def test_an_unlisted_path_is_reported_rather_than_passing(self):
        self.assertIsNone(self.verify_live.EXPECTED.get("/something-nobody-listed"))


class MailTargets(unittest.TestCase):
    """Round 9, ask 47: every mail link is an approved target with its approved subject."""

    def test_the_real_build_serves_every_approved_mail_link(self):
        self.assertEqual(guards.mail_targets_carry_their_subjects(), [])

    def test_a_link_that_lost_its_subject_is_caught(self):
        pages = [("index.html", '<a href="mailto:partners@galinstan.ai">partners@galinstan.ai</a>')]
        failures = guards.mail_targets_carry_their_subjects(pages)
        self.assertTrue(any("is not an approved target" in f for f in failures))
        self.assertTrue(any("no page serves" in f for f in failures))

    def test_an_unapproved_address_is_caught(self):
        href = build.mail_href("contact").replace("partners@", "antwain@")
        pages = [("index.html", f'<a href="{href}">x</a>')]
        self.assertTrue(any("antwain@" in f for f in guards.mail_targets_carry_their_subjects(pages)))

    def test_the_live_verifier_names_a_missing_demo_link(self):
        """Over a served body: the contact link present and the demo link rewritten away."""
        body = (ROOT / "public" / "eu-banks" / "deployment.html").read_text("utf-8")
        rewritten = body.replace(build.mail_href("cta-demo-target"), "/cdn-cgi/l/email-protection")
        original = verify_live.fetch
        verify_live.fetch = lambda url, accept=None: rewritten
        try:
            failures = verify_live.verify("https://galinstan.ai/eu-banks/deployment")
        finally:
            verify_live.fetch = original
        self.assertTrue(any("cta-demo-target mail link is not served" in f for f in failures))
        self.assertTrue(any("/cdn-cgi/l/email-protection" in f for f in failures))


class ProductBrief(unittest.TestCase):
    """The committed PDF is tied to the register's strings, and carries nothing else."""

    def setUp(self):
        import json

        self.pdf = build.BRIEF_PDF.read_bytes()
        self.lock = json.loads(build.BRIEF_LOCK.read_text(encoding="utf-8"))
        self.source = build.render_brief_source()

    def test_the_committed_pdf_matches_its_source(self):
        self.assertEqual(guards.brief_matches_its_source(), [])

    def test_a_string_changed_without_reprinting_is_caught(self):
        failures = guards.brief_matches_its_source(
            self.pdf, self.lock, self.source.replace(page_copy.text("brief-title"), "How it works")
        )
        self.assertTrue(any("source has changed" in f for f in failures), failures)

    def test_a_swapped_pdf_is_caught(self):
        failures = guards.brief_matches_its_source(self.pdf + b"\n", self.lock, self.source)
        self.assertTrue(any("not the one the lock records" in f for f in failures), failures)

    def test_an_author_field_is_caught(self):
        failures = guards.brief_matches_its_source(self.pdf + b"/Author (Someone)", self.lock, self.source)
        self.assertTrue(any("author field" in f for f in failures), failures)

    def test_a_link_to_a_third_party_is_caught(self):
        failures = guards.brief_matches_its_source(
            self.pdf + b"/URI (https://example.com/x)", self.lock, self.source
        )
        self.assertTrue(any("example.com" in f for f in failures), failures)

    def test_the_approved_contact_is_the_only_link(self):
        self.assertEqual(guards._pdf_uris(self.pdf), {build.mail_href("brief-contact")})

    def test_every_word_of_the_source_is_from_the_register(self):
        self.assertEqual(
            guards.page_prose_comes_from_the_register([("brief source", self.source)]), []
        )

    def test_the_paper_is_linked_from_the_pages_approved_for_it(self):
        for path in build.BRIEF_LINKED_FROM:
            name = "index.html" if path == "/" else f"{path[1:]}.html"
            with self.subTest(page=name):
                self.assertIn(f'href="{build.BRIEF_PATH}"', (build.PUBLIC / name).read_text(encoding="utf-8"))
        self.assertNotIn(build.BRIEF_PATH, (build.PUBLIC / "eu-banks" / "intraday-liquidity.html").read_text(encoding="utf-8"))


class StructuredData(unittest.TestCase):
    """JSON-LD names schema.org and the publisher by URL without fetching either."""

    LD = '<script type="application/ld+json">{"@context":"https://schema.org","publisher":{"url":"https://banneker.net"}}</script>'

    def test_the_vocabulary_and_publisher_pass_inside_json_ld(self):
        self.assertEqual(guards.no_external_references([("p.html", f"<head>{self.LD}</head>")]), [])
        self.assertEqual(guards.live_response_has_only_permitted_fetches("https://galinstan.ai/", self.LD), [])

    def test_another_host_inside_json_ld_is_caught(self):
        page = self.LD.replace("https://banneker.net", "https://example.com")
        self.assertTrue(guards.no_external_references([("p.html", page)]))
        self.assertTrue(guards.live_response_has_only_permitted_fetches("https://galinstan.ai/", page))

    def test_the_same_hosts_outside_json_ld_are_still_caught(self):
        self.assertTrue(guards.no_external_references([("p.html", '<a href="https://banneker.net">x</a>')]))

    def test_the_home_page_carries_it_from_register_strings(self):
        import json

        page = (ROOT / "public" / "eu-banks.html").read_text(encoding="utf-8")
        block = re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S).group(1)
        graph = {node["@type"]: node for node in json.loads(block)["@graph"]}
        app, org = graph["SoftwareApplication"], graph["Organization"]
        self.assertEqual(app["name"], page_copy.text("wordmark"))
        self.assertEqual(app["description"], page_copy.text("h-eu-desc"))
        self.assertEqual(org["name"], page_copy.text("ld-publisher"))
        self.assertEqual(app["publisher"], {"@id": org["@id"]})
        self.assertEqual(app["url"], f"{build.SITE_URL}/")


class SocialAndStructuredDataOnEveryPage(unittest.TestCase):
    """6a (approved order, 28 Nov 2026): Open Graph tags and the Organization and SoftwareApplication structured data
    on every page the sitemap declares, from strings already in the register and no new one."""

    @staticmethod
    def _built() -> dict[str, str]:
        out = {}
        for path in build.SITEMAP:
            if path in build.BRIEF_PATHS:
                continue
            out[path] = (ROOT / "public" / f"{path[1:]}.html").read_text(encoding="utf-8")
        return out

    def test_every_page_carries_open_graph_from_its_own_title_and_description(self):
        import html as _html

        for path, page in self._built().items():
            meta = dict(re.findall(r'<meta (?:property|name)="((?:og|twitter):[^"]+)" content="([^"]*)">', page))
            title = _html.unescape(re.search(r"<title>(.*?)</title>", page).group(1))
            self.assertEqual(_html.unescape(meta["og:title"]), title, path)
            self.assertEqual(meta["og:url"], f"{build.SITE_URL}{path}", path)
            # A Scoreboard tab's preview is its own chart (improvement 8, 2026-12-10); every other page shares the hero.
            tab = re.fullmatch(r"/scoreboard/(\w+)", path)
            image = f"/og/{tab.group(1)}.png" if tab else build.OG_IMAGE[0]
            self.assertEqual(meta["og:image"], f"{build.SITE_URL}{image}", path)
            self.assertEqual(meta["twitter:card"], "summary_large_image", path)
            desc = re.search(r'<meta name="description" content="([^"]*)">', page)
            if desc:
                self.assertEqual(meta["og:description"], desc.group(1), path)

    def test_every_page_carries_the_organization_and_the_software(self):
        import json

        for path, page in self._built().items():
            block = re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
            self.assertIsNotNone(block, path)
            types = sorted(node["@type"] for node in json.loads(block.group(1))["@graph"])
            # Task 7 of the 30 Nov ask: BreadcrumbList on the hub and its spokes, FAQPage on AI measurement.
            self.assertLessEqual({"Organization", "SoftwareApplication"}, set(types), path)
            self.assertLessEqual(set(types), {"Organization", "SoftwareApplication", "BreadcrumbList", "FAQPage"}, path)
            self.assertEqual(len(types), len(set(types)), path)

    def test_the_card_image_is_a_file_the_site_publishes(self):
        self.assertIn(build.OG_IMAGE[0][1:], build.ALLOWLIST)


class RemovedDisclaimers(unittest.TestCase):
    """Antwain, 2026-11-28 (`CODY_SYNC_UPDATE_10` to `12`, and his word on the illustration label): each removed with
    nothing in its place. None may come back on any page."""

    # Plain language, Antwain 2026-11-28 (`CODY_SYNC_UPDATE_13`): the words a reader does not use, off every page.
    PLAIN = ("deterministic", "backtested", "stochastic", "falsification", "quantization", "We keep the firewall")

    def test_no_page_uses_the_replaced_words(self):
        for page in (ROOT / "public").rglob("*.html"):
            text = page.read_text(encoding="utf-8").lower()
            for word in self.PLAIN:
                self.assertNotIn(word.lower(), text, f"{page.name}: {word}")

    REMOVED = ("Illustration, not a client result", "not yet calibrated", ", in development",
               "We hold no FedRAMP authorization", "no agency has granted an ATO", "We do not claim a prime award",
               "we do not name a prime partner")

    def test_no_page_carries_a_removed_disclaimer(self):
        for page in (ROOT / "public").rglob("*.html"):
            text = page.read_text(encoding="utf-8")
            for phrase in self.REMOVED:
                self.assertNotIn(phrase, text, f"{page.name}: {phrase}")


class AssetLabels(unittest.TestCase):
    """Spot's ask of 2026-10-30: one stable label per measurable asset, tied to a canonical address, read by a tag
    Cowork applies. Labels observe; they send, store and fetch nothing."""

    def _page(self, path):
        return (ROOT / "public" / f"{path[1:]}.html").read_text(encoding="utf-8")

    def test_every_declared_page_carries_its_own_label(self):
        pages = [p for p in build.SITEMAP if p not in build.BRIEF_PATHS and p not in build.DEMO_LABELS]
        self.assertEqual(set(pages), set(build.PAGE_LABELS))
        labels = [asset for asset, _ in build.PAGE_LABELS.values()]
        self.assertEqual(len(labels), len(set(labels)))
        for path in pages:
            asset, region = build.PAGE_LABELS[path]
            served = f' data-region-served="{region}"' if region != "shared" else ""
            self.assertIn(f'<body data-asset="{asset}" data-asset-region="{region}" data-page="{path}"{served}>', self._page(path))

    def test_each_landing_labels_its_change_link_and_demo_links(self):
        for path, there in (("/us-banks", "eu"), ("/eu-banks", "us")):
            page = self._page(path)
            # Web copy V2 (2026-12-11): the US landing's body ends at the reading, the EU landing's at the demo request.
            body = "reading-request" if path == "/us-banks" else "demo-request-body"
            for asset in (f"region-change-to-{there}", "demo-request-header"):
                self.assertEqual(page.count(f'data-asset="{asset}"'), 1, asset)
            self.assertGreaterEqual(page.count(f'data-asset="{body}"'), 1, body)

    def test_the_retired_labels_are_gone(self):
        for path in build.PAGE_LABELS:
            page = self._page(path)
            for asset in ("home-door", "root-banner", "switcher-to", "galinstan:asset", 'data-asset="home"'):
                self.assertNotIn(asset, page, path)

    def test_each_page_of_a_visit_can_say_how_it_was_reached(self):
        for path in build.PAGE_LABELS:
            self.assertIn("data-region-source", self._page(path))

    def test_every_audience_and_page_link_is_labelled(self):
        """Ask 187: no link from one page of the site to another goes unlabelled, except the funnel's own nav, the
        wordmark, the brief and the footer's privacy link, which the page view already tells apart."""
        for path in build.PAGE_LABELS:
            page = self._page(path)
            for key, target in (("us", "/us-banks"), ("eu", "/eu-banks"), ("regulators", "/regulators")):
                self.assertEqual(page.count(f'data-asset="audience-{key}" data-event="audience_click" '
                                            f'data-destination-page="{target}" data-source-page="{path}"'), 1, (path, key))
            for card in re.findall(r'<a class="card[^"]*" href="([^"]+)"([^>]*)>', page):
                label = build.PAGE_LABELS[card[0]][0] if card[0] in build.PAGE_LABELS else build.DEMO_LABELS[card[0]]
                self.assertIn(f'data-asset="to-{label}" data-event="page_link_click"', card[1], (path, card[0]))
            for m in re.finditer(r'<p class="foot-link"><a href="([^"]+)"([^>]*)>', page):
                self.assertIn('data-placement="footer"', m.group(2), path)
        us = self._page("/us-banks")
        self.assertIn('data-asset="to-us-treasury-suite" data-event="page_link_click" data-destination-page="/us-banks/treasury-suite" '
                      'data-source-page="/us-banks" data-placement="inline"', us)
        self.assertIn('data-asset="to-regulators" data-event="page_link_click" data-destination-page="/regulators" '
                      'data-source-page="/us-banks" data-placement="footer"', us)

    def test_placement_is_a_fixed_word(self):
        values = set()
        for path in build.PAGE_LABELS:
            values |= set(re.findall(r'data-placement="([^"]*)"', self._page(path)))
        self.assertEqual(values, {"landing-card", "inline", "page-link", "footer", "proof-card", "scoreboard-proof"})

    def test_the_landing_proof_matches_the_scoreboard(self):
        # Website improvement 1 (2026-12-10): each figure on a landing's proof strip is one the Scoreboard shows. If a
        # new run moves a figure, this fails until the line is approved again with the new figure.
        board = html.unescape(re.sub(r"<[^>]+>", " ", (build.ASSETS / "ai-scoreboard.html").read_text(encoding="utf-8")))
        board = re.sub(r"\s+", " ", board)
        for ai, figures in {"faye": ("21 percent",), "elena": ("14 hours", "120 hours"),
                            "clara": ("25 days", "74 days")}.items():
            for figure in figures:
                self.assertIn(figure, board, ai)
            self.assertIn(f'href="/scoreboard/{ai}"', build.render_page(build.US_TRACK))
            self.assertIn(f'href="/scoreboard/{ai}"', build.render_page(build.EU_TRACK))

    def test_parameters_name_addresses_and_tracks_only(self):
        values = set()
        for path in build.PAGE_LABELS:
            values |= set(re.findall(r'data-(?:destination-track|destination-page|source-page|landing-page)="([^"]*)"', self._page(path)))
        allowed = set(build.PAGE_LABELS) | set(build.DEMO_LABELS) | {"us", "eu"}
        self.assertTrue(values)
        self.assertLessEqual(values, allowed)

class DemoPages(unittest.TestCase):
    def test_the_ai_scoreboard_is_served_and_linked_as_meet_our_ai(self):
        self.assertIn("scoreboard.html", build.ALLOWLIST)
        self.assertNotIn("demo/ai-scoreboard.html", build.ALLOWLIST)
        self.assertIn("/demo/ai-scoreboard /scoreboard 301", build.render_redirects())
        for path in ("/us-banks/treasury-suite", "/us-banks/ai-measurement", "/regulators"):
            self.assertIn('href="/scoreboard"', build.render_page(path))
        self.assertIn("AI Scoreboard", build.render_page("/us-banks/treasury-suite"))

    def test_one_address_per_ai_with_results_each_open_on_its_ai(self):
        ais = build.scoreboard_ais()
        self.assertEqual(ais[0], "faye")
        self.assertNotIn("sasha", ais)  # no results, so not on the page and no address (Antwain, 29 Nov 2026)
        for ai in ais:
            self.assertIn(f"scoreboard/{ai}.html", build.ALLOWLIST)
            self.assertIn(f"/scoreboard/{ai}", build.SITEMAP)
            page = build.render_scoreboard(ai)
            self.assertEqual(page.count(" checked>"), 1)
            self.assertIn(f'id="ai-{ai}" value="{ai}" checked>', page)
            self.assertIn(f'<link rel="canonical" href="https://galinstan.ai/scoreboard/{ai}">', page)
            self.assertIn(html.escape(page_copy.text(f"sb-purpose-{ai}")), page)
        self.assertEqual(guards.scoreboard_pages(), [])
        self.assertEqual(guards.demo_pages_fetch_nothing(), [])

    def test_each_scoreboard_focus_links_its_use_page_and_the_hub(self):
        page = build.render_scoreboard()
        for ai in build.scoreboard_ais():
            panel = page.split(f'id="p-{ai}"', 1)[1].split("</section>", 1)[0]
            self.assertIn(f'href="{build.TS}"', panel, ai)
            if ai in build.SB_USE:
                self.assertIn(f'href="{build.SB_USE[ai][1]}"', panel, ai)

    def test_use_pages_carry_their_ai_card_and_no_figure(self):
        # D211 in the product: COLE is off the Scoreboard, so the interest rate risk page carries no card.
        self.assertNotIn('<aside class="proof">', build.render_page(build.IRR))
        for path, ai in ((build.IL, "faye"), (build.DP, "faye"), (build.RR, "dana"), (build.AIM, "grace")):
            page = build.render_page(path)
            card = page.split('<aside class="proof">', 1)[1].split("</aside>", 1)[0]
            self.assertIn(f'href="/scoreboard/{ai}"', card)
            self.assertIn(page_copy.text(f"sb-purpose-{ai}"), card)
            self.assertNotRegex(card, r"\d+(?:\.\d+)?\s*(?:bp|basis points)")
            self.assertLess(page.index("</h1>"), page.index('<aside class="proof">'), path)
            self.assertLess(page.index('<aside class="proof">'), page.index('<div class="prose">'), path)
        # The correction of 30 Nov 2026: the D180 figure is on no page.
        for path in build.SITEMAP:
            if path not in build.BRIEF_PATHS:
                self.assertNotIn("2 to 31", build.SITEMAP[path](), path)

    def test_a_demo_page_that_fetches_or_runs_anything_fails(self):
        for bad in ('<img src="x.png">', "<script>1</script>", "background:url(x)", "https://x.test"):
            self.assertTrue(guards.demo_pages_fetch_nothing([("demo/x.html", bad)]), bad)
        self.assertEqual(guards.demo_pages_fetch_nothing([("demo/x.html", "<main><svg></svg></main>")]), [])


class RemovedFromPublicCopy(unittest.TestCase):
    """Spot's P-32 to P-34, at Antwain's direction, 30 Nov 2026: authorization status and timeline, and how we work with
    a prime, belong in proposals, not public copy; "One ALCO bundle" became "one treasury package". None may come back."""

    def test_no_page_carries_them(self):
        gone = ("FedRAMP Class C", "322 controls", "TXRAMP", "409 controls", "Authority to Operate",
                "subcontractor", "ALCO bundle", "no FedRAMP authorization", "prime award")
        for page in sorted((ROOT / "public").rglob("*.html")):
            text = page.read_text(encoding="utf-8")
            for phrase in gone:
                self.assertNotIn(phrase, text, f"{page.name}: {phrase}")


class Ask188LinesStayOff(unittest.TestCase):
    """Spot's Sync updates 17 and 18, at Antwain's direction, 30 Nov 2026: none of the eight ask 188 lines is published,
    and the public page names no bank count and no region for FAYE's actual data run. The three savings are live."""

    def test_rejected_lines_are_absent_and_savings_present(self):
        gone = ("Four Texas banks", "four Texas banks", "twelve deposit products", "22.24 basis points",
                "35.00 basis points", "FAYE's error by held back quarter", "In the first quarter of 2023",
                "occupancy fell 0.2 points", "COLE flagged the turn sooner")
        for page in sorted((ROOT / "public").rglob("*.html")):
            text = page.read_text(encoding="utf-8")
            for phrase in gone:
                self.assertNotIn(phrase, text, f"{page.name}: {phrase}")
        for page in [ROOT / "public" / "scoreboard.html", *sorted((ROOT / "public" / "scoreboard").glob("*.html"))]:
            for phrase in ("Call Report", "Texas"):
                self.assertNotIn(phrase, page.read_text(encoding="utf-8"), f"{page.name}: {phrase}")
        board = (ROOT / "public" / "scoreboard.html").read_text(encoding="utf-8")
        # D211 in the product: FAYE's saving from the next run on lake-v3; COLE and STELLA did not pass its gate and
        # are off the page.
        # D224, Antwain 2026-12-09: the saving is FAYE's first highlight.
        # D227, Antwain 2026-12-10: no "error" on the public page; performance is closeness to actual.
        # D238, Antwain 2026-12-11: Spot's scoping reverted; FAYE shows its 10 Dec lines again, undated.
        self.assertIn("Against holding last quarter&#x27;s rate, FAYE&#x27;s funding cost forecasts landed 21 percent closer "
                      "to what banks actually paid: $49.3 million a year per product.", board)
        self.assertIn("FAYE came in closer at every bank tier, from GSIBs to regional banks.", board)
        self.assertNotIn("On 2026 quarters", board)
        for page in [ROOT / "public" / "scoreboard.html", *sorted((ROOT / "public" / "scoreboard").glob("*.html"))]:
            text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", page.read_text(encoding="utf-8"), flags=re.S | re.I)
            text = re.sub(r"<[^>]+>", " ", text)
            self.assertIsNone(re.search(r"\berrors?\b", text, re.I), f"{page.name}: \"error\" in visible text (D227)")
        for gone in ('id="p-cole"', "COLE saved", "STELLA saved"):
            self.assertNotIn(gone, board)
