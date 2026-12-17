#!/usr/bin/env python3
"""Assembles the galinstan.ai public directory.

Run:  python3 build.py            (writes public/, reports what blocks publication)
      python3 build.py --check    (fails if public/ differs from what this would write)

Two rules this file exists to enforce.

**It deploys an allowlist, not the checkout.** `public/` is assembled here, file by file,
and the deploy publishes `public/` and nothing else. The practice published its whole
repository once, build script and internal docs included
(`50_Claude_Outputs/METHOD_FROM_JJ.md` section 5).

**Nothing on the page is fetched at page load.** No font CDN, no analytics script tag, no
stylesheet link, no image host. The CSS is inlined; the markup carries no external
reference at all. On this site that is a performance choice. In the product it is the only
claim that cannot be recovered once broken, so the habit is the same in both repositories
and `tools/guards.py` fails the build over it.
"""

import argparse
import base64
import filecmp
import html
import json
import pathlib
import re
import shutil
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

import page_copy  # noqa: E402

PUBLIC = ROOT / "public"
SITE_URL = "https://galinstan.ai"

# Cloudflare Web Analytics, chosen 2026-09-21: free, cookieless, no consent banner, six
# months of history, no custom events.
#
# **It is not a script tag in this file, and that is the point to understand.** Cloudflare
# injects its beacon at the edge, into the response, after this build has produced the
# HTML. So `public/index.html` contains no reference to it, and the build-time guard that
# forbids external references cannot see it — a guard that passes here says nothing about
# what a visitor is actually served.
#
# The resolution is in tools/guards.py: one named beacon is permitted on marketing paths,
# and the deploy verifies the *live* response rather than the artifact. See
# docs/ANALYTICS.md for why the rule is scoped to the path rather than waived.
ANALYTICS = "cloudflare-web-analytics (edge-injected; verified against the live response)"

CSS = """\
@font-face {
  font-family: "Source Serif 4"; font-weight: 600; font-style: normal; font-display: swap;
  src: url("/source-serif-4-600.woff2") format("woff2");
}
@font-face {
  font-family: "IBM Plex Mono"; font-weight: 400; font-style: normal; font-display: swap;
  src: url("/ibm-plex-mono-400.woff2") format("woff2");
}
:root {
  color-scheme: light;
  --paper: #f6f4ee;
  --card: #fffdf8;
  --hair: #e2dbc9;
  --hair2: #ece7d8;
  --ink: #1e1a13;
  --muted: #7c7361;
  --teal: #0e7c6b;
  --teal2: #0a5a4e;
  --risk: #b3402e;
  --measure: 34rem;
  --wide: 64rem;
  --serif: "Source Serif 4", Georgia, "Times New Roman", serif;
  --mono: "IBM Plex Mono", ui-monospace, Menlo, monospace;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; background: var(--paper); }
body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font: 400 1rem/1.65 Inter, system-ui, -apple-system, "Segoe UI", sans-serif;
  font-feature-settings: "tnum" 1;
  -webkit-font-smoothing: antialiased;
}
main { max-width: var(--wide); margin: 0 auto; padding: 3rem 1.5rem 4rem; }
.prose, footer { max-width: var(--measure); }
.bar {
  border-top: 4px solid var(--ink);
  border-bottom: 1px solid var(--hair);
  view-transition-name: bar;
}
.bar-in {
  max-width: var(--wide); margin: 0 auto; padding: 1rem 1.5rem 0;
  display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 0 2rem;
}
.wordmark {
  display: flex; align-items: center; gap: 0.75rem;
  font-family: var(--serif);
  font-size: 1.3125rem;
  font-weight: 600;
  margin: 0;
  padding-bottom: 1rem;
}
.wordmark::before {
  content: "G" / "";
  flex: none; display: flex; align-items: center; justify-content: center;
  width: 2.125rem; height: 2.125rem; border: 1.5px solid var(--ink); border-radius: 50%;
  font-size: 1.125rem; color: var(--teal2);
}
.wordmark .wm { white-space: nowrap; }
.wordmark .wm span { color: var(--teal2); }
main > .wordmark { margin: 0 0 2.5rem; }
.wordmark a { text-decoration: none; }
nav {
  font-size: 0.84375rem; font-weight: 500;
  display: flex; flex-wrap: wrap; gap: 0 1.75rem;
  align-self: stretch; align-items: flex-end;
}
nav a {
  color: var(--muted); text-decoration: none;
  padding: 0.8125rem 0.125rem; margin-bottom: -1px; border-bottom: 2px solid transparent;
}
nav a:hover { color: var(--ink); }
nav a[aria-current="page"] { color: var(--ink); font-weight: 600; border-bottom-color: var(--teal2); }
.pill {
  font-size: 0.875rem; font-weight: 600;
  display: inline-block; margin-bottom: 1rem;
  padding: 0.5rem 1.125rem; border-radius: 8px;
  border: 1.5px solid var(--teal2); color: var(--teal2); text-decoration: none;
  transition: background-color 0.2s ease;
}
.pill:hover { background: var(--card); }
.mid { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0 1.75rem; align-self: stretch; }
.change { align-self: center; padding-bottom: 1rem; font-size: 0.8125rem; color: var(--muted); text-decoration: none; white-space: nowrap; }
.change:hover { color: var(--ink); }
@media (max-width: 44rem) {
  .bar-in { grid-template-columns: 1fr auto; column-gap: 0.75rem; }
  .bar .mid { grid-column: 1 / -1; grid-row: 2; gap: 0 1.125rem; }
  .bar nav { gap: 0 1.125rem; font-size: 0.8125rem; }
  .bar .wordmark { font-size: 1rem; gap: 0.5rem; }
  .bar .wordmark::before { width: 1.75rem; height: 1.75rem; font-size: 0.9375rem; }
  .pill { padding: 0.4375rem 0.75rem; font-size: 0.8125rem; }
  /* Antwain, 2026-12-10, website improvement 10: on a phone the menu folds behind one button, so the headline and the
     first claim sit in the first screen. No script: a checkbox and its label open it. */
  .bar-in { grid-template-columns: 1fr auto auto; }
  .bar .menu-l { display: block; grid-column: 2; grid-row: 1; align-self: center; padding: 0.4375rem 0.5rem;
                 font-size: 0.8125rem; color: var(--ink); cursor: pointer; }
  .bar .pill { grid-column: 3; grid-row: 1; }
  .bar .mid { display: none; }
  .bar .menu-t:checked ~ .mid { display: flex; }
  .bar .menu-t:focus-visible + .menu-l { outline: 2px solid var(--teal2); outline-offset: 2px; }
}
.menu-l { display: none; }
.menu-t { position: absolute; opacity: 0; width: 1px; height: 1px; }
h1 {
  font-family: var(--serif);
  font-size: clamp(1.875rem, 1.1rem + 3.2vw, 3.25rem);
  font-weight: 600;
  letter-spacing: -0.01em;
  line-height: 1.12;
  max-width: 22ch;
  margin: 1rem 0 2.5rem;
  text-wrap: balance;
}
p { margin: 0 0 1.25rem; color: var(--ink); }
h2 {
  font-family: var(--serif); font-size: 1.375rem; font-weight: 600;
  color: var(--ink); margin: 2.5rem 0 1rem;
}
.roles { list-style: none; margin: 0 0 2.5rem; padding: 0; }
.roles li { margin: 0; padding: 0.875rem 0; border-top: 1px solid var(--hair); color: var(--ink); }
.roles li:last-child { border-bottom: 1px solid var(--hair); }
.roles a { font-family: var(--mono); font-size: 0.78125rem; color: var(--teal2); white-space: nowrap; }
footer {
  margin-top: 3.5rem;
  padding-top: 1.25rem;
  border-top: 1px solid var(--hair);
  font-size: 0.8125rem;
  line-height: 1.6;
  color: var(--muted);
}
footer p { margin: 0 0 0.375rem; color: inherit; }
.sub { color: var(--ink); font-size: 1.125rem; }
.cta { margin-top: 2rem; }
.cta a { font-weight: 600; color: var(--teal2); text-decoration: none; border-bottom: 1px solid var(--teal2); }
strong { color: var(--ink); font-weight: 600; }
a { color: inherit; text-underline-offset: 2px; }
a:focus-visible { outline: 2px solid var(--teal2); outline-offset: 3px; }
.ticks {
  height: 11px; margin: 3rem 0;
  --x: linear-gradient(var(--muted), var(--muted));
  background:
    var(--x) 5px 0 / 1px 11px no-repeat, var(--x) 0 5px / 11px 1px no-repeat,
    var(--x) 50% 0 / 1px 11px no-repeat, var(--x) 50% 5px / 11px 1px no-repeat,
    var(--x) calc(100% - 5px) 0 / 1px 11px no-repeat, var(--x) 100% 5px / 11px 1px no-repeat,
    linear-gradient(var(--hair), var(--hair)) 0 5px / 100% 1px no-repeat;
}
.art {
  margin: 0 0 3rem; border-radius: 8px; overflow: hidden;
  background: var(--card); border: 1px solid var(--hair);
  aspect-ratio: 16 / 7;
}
.art img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: 100% 50%; }
@media (max-width: 44rem) { .art { aspect-ratio: 2 / 1; } .card { min-height: 5.5rem; } }
.cards {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr)); gap: 1rem;
  margin: 0 0 1rem;
}
.proof-h { font-size: 1rem; margin: 2rem 0 0.75rem; color: var(--muted); font-weight: 600; }
.card.proof { display: block; min-height: 0; font-family: inherit; font-size: 1rem; font-weight: 400; line-height: 1.45; }
.card.proof strong { display: block; font-family: var(--serif); font-size: 1.25rem; margin-bottom: 0.25rem; }
.card {
  position: relative; display: flex; align-items: flex-end;
  min-height: 9rem; padding: 1.25rem; border-radius: 8px;
  background: var(--card); border: 1px solid var(--hair); color: var(--ink); text-decoration: none;
  font-family: var(--serif); font-size: 1.25rem; font-weight: 600;
  transition: border-color 0.2s ease, transform 0.2s ease;
}
.card::after {
  content: ""; position: absolute; top: 1.25rem; right: 1.25rem;
  width: 0.625rem; height: 0.625rem; color: var(--teal2);
  border-top: 1.5px solid currentColor; border-right: 1.5px solid currentColor;
  background: linear-gradient(to bottom right, transparent calc(50% - 0.75px), currentColor 0 calc(50% + 0.75px), transparent 0);
  transition: transform 0.2s ease;
}
.card:hover { border-color: var(--teal2); }
.card:hover::after { transform: translate(2px, -2px); }
.brief {
  display: flex; align-items: center; justify-content: space-between; gap: 1rem;
  margin: 1rem 0 0; padding: 1.75rem 1.5rem; border-radius: 8px;
  background: var(--card); border: 1px solid var(--hair); color: var(--ink); text-decoration: none;
  font-family: var(--serif); font-size: clamp(1.125rem, 0.9rem + 1vw, 1.5rem); font-weight: 600;
  transition: border-color 0.2s ease;
}
.brief:hover { border-color: var(--teal2); }
.brief::after {
  content: ""; flex: none; width: 3rem; height: 3rem; border-radius: 50%;
  background:
    linear-gradient(var(--card), var(--card)) 50% 55% / 1.5px 1rem no-repeat,
    linear-gradient(45deg, transparent 45%, var(--card) 45% 55%, transparent 55%) 38% 62% / 0.6rem 0.6rem no-repeat,
    linear-gradient(-45deg, transparent 45%, var(--card) 45% 55%, transparent 55%) 62% 62% / 0.6rem 0.6rem no-repeat,
    var(--teal2);
  transition: transform 0.2s ease;
}
.brief:hover::after { transform: translateY(2px); }
.proof {
  max-width: var(--measure); margin: 0 0 2.5rem; padding: 1.25rem 1.5rem; border-radius: 8px;
  background: var(--card); border: 1px solid var(--hair); border-left: 3px solid var(--teal2);
}
.proof p { margin: 0 0 0.75rem; }
.proof p:last-child { margin: 0; }
.offer { max-width: var(--measure); margin: 0 0 2rem; }
.offer .lede { font-size: 1.1875rem; }
.insights { margin: 0 0 1.25rem; padding-left: 1.25rem; }
.insights li { margin: 0 0 0.5rem; }
.figure { font-size: 1.125rem; }
.proof h2 { margin-top: 0; }
.proof-links { display: flex; flex-wrap: wrap; gap: 0.25rem 1.5rem; }
.proof-links a { font-weight: 600; color: var(--teal2); text-decoration: none; border-bottom: 1px solid var(--teal2); }
.sheet table { border-collapse: collapse; margin: 0 0 1.5rem; font-size: 0.875rem; }
.sheet th, .sheet td { text-align: left; padding: 0.35rem 0.9rem 0.35rem 0; border-bottom: 1px solid var(--hair); vertical-align: top; }
.sheet pre { overflow-x: auto; background: var(--card); border: 1px solid var(--hair); padding: 0.75rem 1rem; border-radius: 6px; }
.sheet code { font-family: var(--mono); font-size: 0.8125rem; overflow-wrap: anywhere; }
h3 { font-family: var(--serif); font-size: 1.0625rem; font-weight: 600; margin: 1.5rem 0 0.5rem; }
.todo {
  font-family: var(--mono);
  font-size: 0.8125rem;
  color: var(--risk);
  background: var(--card);
  border: 1px dashed var(--risk);
  border-radius: 2px;
  padding: 0.0625rem 0.375rem;
}
@view-transition { navigation: auto; }
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal {
      animation: rise linear both;
      animation-timeline: view();
      animation-range: entry 0% entry 35%;
    }
    @keyframes rise { from { opacity: 0; transform: translateY(1.25rem); } }
  }
}
@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; transition: none !important; }
  @view-transition { navigation: none; }
}
"""


def _markup(raw: str) -> str:
    """Escapes a copy string, then re-marks the placeholder tokens so they are visible.

    A `**lead-in**` in an approved string renders bold. That is the only markup the
    register carries, and it is carried because the approved text carries it.
    """
    escaped = html.escape(raw, quote=False)
    if escaped.startswith("[[TODO:"):
        return f'<span class="todo">{escaped}</span>'
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)


def _contact_link() -> str:
    """The contact address as a mail link, with the approved subject pre-filled.

    A `mailto:` opens the visitor's own mail client. It fetches nothing and reaches no
    third party, so it does not touch the no-external-references rule. The pre-filled
    subject is the whole of the site's source attribution at stage 1: every enquiry
    arrives labelled, with no form, no CRM and nothing to pay for.

    The footer's "banneker.net" stays plain text rather than becoming a link. The approved
    string does not mark it as one, and a session inventing a link out of an approved
    string is the thing the register exists to stop.
    """
    return _mail_link("contact")


def mail_href(line_id: str) -> str:
    """The `mailto:` for a mail-bearing string, with its approved subject. One place, so
    the build, the build-time guard and the live verifier cannot disagree about it."""
    item = page_copy.line(line_id)
    subject = urllib.parse.quote(item.mail_subject)
    body = f"&body={urllib.parse.quote(item.mail_body)}" if item.mail_body else ""
    return f"mailto:{item.text}?subject={subject}{body}"


def _mail_link(target_id: str, label_id: str | None = None, attrs: str = "") -> str:
    label = page_copy.text(label_id or target_id)
    return f'<a href="{html.escape(mail_href(target_id))}"{attrs}>{_markup(label)}</a>'


# The stage 2 pages, in nav order. The address is the file's name without `.html`, which
# is how the host serves it; `SITEMAP` below is what declares it.
PAGES = {
    "/eu-banks/intraday-liquidity": ("il", "nav-1"),
    "/eu-banks/audit-evidence": ("ae", "nav-2"),
    "/eu-banks/deployment": ("dep", "nav-3"),
}  # the EU funnel's nav, in order; each page is rendered from `EU_FEATURES` since 2026-11-28


# Two funnels (Cowork's ask 202, 2026-10-30), each with its own landing, feature pages and deployment page, and each
# linking only to itself. Each US page names the lines it renders, in order; a line the EU page carries in the same
# words is the EU page's approved line, not a copy of it. Each idea appears on one page per funnel.
US_TRACK = "/us-banks"
EU_TRACK = "/eu-banks"
FEDERAL = "/regulators"  # was /federal until 2026-12-04 (CODY_ASK_REGULATORS_TAB_AND_PAGE)
TS, IRR, DP, AIM, RR = ("/us-banks/treasury-suite", "/us-banks/interest-rate-risk", "/us-banks/deposit-pricing",
                        "/us-banks/ai-measurement", "/us-banks/regulatory-reporting")
IL, AE, DEP = "/us-banks/intraday-liquidity", "/us-banks/audit-evidence", "/us-banks/deployment"
# The AI Scoreboard (D196 in the product; Spot's ask of 29 Nov 2026, CODY_ASK_SCOREBOARD_PER_AI_RADIO_FOCUS): the product's
# own page, written by `tools/scoreboard_suite.py` in the product repository and carried here as `assets/ai-scoreboard.html`.
# Public since 30 Nov 2026 (CODY_ASK_SCOREBOARD_PUBLIC_LAYOUT_SEO): served at /scoreboard and at one address per AI that
# has results, each the same page focused on that AI, and reached from every page's header as AI Scoreboard. It keeps the
# product's rule: nothing fetched, no exception, no script (`render_headers`, `guards.scoreboard_pages_fetch_nothing`).
SCOREBOARD = "/scoreboard"
SCOREBOARD_ASSET = ROOT / "assets" / "ai-scoreboard.html"


def _paras(key: str) -> tuple[str, ...]:
    """A page's paragraphs in the register's order: `h-<key>-1`, `h-<key>-2`, and on."""
    return tuple(sorted((i.id for i in page_copy.LINES if re.fullmatch(rf"h-{key}-\d+", i.id)),
                        key=lambda i: int(i.rsplit("-", 1)[1])))


# The 28 Nov 2026 pages (Spot's Hormozi copy, approved by Antwain; CODY_ASK_WEBSITE_HORMOZI_2026-11-28.md): each
# names its headline, its paragraphs in order, the links its copy asks for (each a label and an address), and, where
# the copy gives none, the headline as its description, as the US landing's description was until now.
# Website improvement 9 (Antwain, 2026-12-10): the questions a buyer asks before a pilot, answered with what the
# paragraphs above do not already say. They were the paragraphs again, word for word.
BUYER_QUESTIONS = (("q-buy-1", "a-buy-1"), ("q-buy-2", "a-buy-2"), ("q-buy-3", "a-buy-3"))


def _spec(key: str, title: str, links: tuple = (), nav: str | None = None, **extra) -> dict:
    desc = f"h-{key}-desc" if f"h-{key}-desc" in page_copy.BY_ID else f"h-{key}-h1"
    return {"key": key, "title": title, "h1": f"h-{key}-h1", "description": desc, "body": _paras(key), "links": links,
            "nav": nav, **extra}


# 30 Nov 2026 (CODY_ASK_SCOREBOARD_PUBLIC_LAYOUT_SEO): the titles Task 7 gives verbatim are each page's own headline, so
# those pages take the headline as their title. `card` names the AI whose Scoreboard focus the page links to (Task 5),
# `questions` the page's three questions, each answered by one of its own approved paragraphs (Task 7), and
# `footer_link` the proof link beside the page's links (Task 6).
_PROOF = ("sb-see-our-ai", SCOREBOARD)
US_PAGES = {
    IL: _spec("il", "t-il", (("aud-us", US_TRACK), ("link-ts", TS), ("link-irr", IRR)), nav="nav-1", card="faye",
              footer_link=_PROOF),
    AE: _spec("ae", "t-ae", (("link-rr", RR), ("link-fed", FEDERAL)), nav="nav-2", footer_link=_PROOF),
    DEP: _spec("dep", "t-dep", nav="nav-3", footer_link=_PROOF),
    TS: _spec("ts", "h-ts-h1", (("link-meet-ai", SCOREBOARD), ("nav-1", IL), ("link-irr", IRR), ("link-dp", DP), ("link-rr", RR))),
    IRR: _spec("irr", "h-irr-h1", (("link-ts", TS), ("link-dp", DP)), card="cole"),
    DP: _spec("dp", "h-dp-h1", (("link-ts", TS), ("link-irr", IRR), ("link-rr", RR)), card="faye",
              questions=BUYER_QUESTIONS),
    AIM: _spec("aim", "h-aim-h1", (("link-meet-ai", SCOREBOARD), ("link-fed", FEDERAL), ("link-ts", TS)), card="grace",
               questions=BUYER_QUESTIONS),
    RR: _spec("rr", "h-rr-h1", (("link-ts", TS), ("nav-2", AE)), card="dana"),
}
LANDINGS = {
    US_TRACK: _spec("us", "h-us-h1", inline=("h-us-6", "the Treasury Suite", TS), footer_link=("link-fed", FEDERAL)),
    EU_TRACK: _spec("eu", "t-eu"),
    FEDERAL: _spec("fed", "t-fed", (("aud-us", US_TRACK), ("link-ts", TS), ("link-aim", AIM), ("link-meet-ai", SCOREBOARD)),
                   inline=("h-fed-2", "enterprise AI model management", SCOREBOARD)),
}
US_NAV = {path: spec["nav"] for path, spec in US_PAGES.items() if spec["nav"]}
EIL, EAE, EDEP = "/eu-banks/intraday-liquidity", "/eu-banks/audit-evidence", "/eu-banks/deployment"
# The EU feature pages' 28 Nov copy (CODY_ASK_WEBSITE_EU_FEATURE_PAGES_2026-11-28.md), with the links it asks for.
EU_FEATURES = {
    EIL: _spec("eil", "t-eil", (("aud-eu", EU_TRACK), ("nav-2", EAE)), nav="nav-1", footer_link=_PROOF),
    EAE: _spec("eae", "t-eae", (("nav-1", EIL), ("aud-eu", EU_TRACK)), nav="nav-2", footer_link=_PROOF),
    EDEP: _spec("edep", "t-edep", (("aud-eu", EU_TRACK), ("nav-1", EIL)), nav="nav-3", footer_link=_PROOF),
}
EU_NAV = {path: nav_id for path, (_, nav_id) in PAGES.items()}

# The addresses the EU pages had until 2026-10-30. Pages serves a permanent redirect from each (`render_redirects`).
MOVED = {
    "/intraday-liquidity": "/eu-banks/intraday-liquidity",
    "/audit-evidence": "/eu-banks/audit-evidence",
    "/deployment": "/eu-banks/deployment",
    "/demo/ai-scoreboard": SCOREBOARD,  # public from 30 Nov 2026
    "/federal": FEDERAL,  # Regulators from 4 Dec 2026, Antwain (CODY_ASK_REGULATORS_TAB_AND_PAGE_2026-12-04.md)
    # COLE failed the gate on the next run (D211) and stays internal; its 1.163.0 page was still served, retired here,
    # Antwain 2026-12-04 (CODY_ASK_RETIRE_STALE_SCOREBOARD_PAGES). STELLA's redirect is gone: its page is served again
    # from galinstan v1.181.0 (D232, Antwain 2026-12-11), for $50 to $100 billion banks.
    "/scoreboard/cole": SCOREBOARD,
    # The proof sheets (W13) were live from site-2026.12.17 and are retired by Antwain, 2026-12-11: the website is for
    # marketing, and proof pages are not what bank buyers read. Each address lands on its Scoreboard tab.
    "/proof/faye": f"{SCOREBOARD}/faye",
    "/proof/stella": f"{SCOREBOARD}/stella",
}


def region_of(path: str | None) -> str | None:
    for region, track in (("us", US_TRACK), ("eu", EU_TRACK)):
        if path and (path == track or path.startswith(track + "/")):
            return region
    return None


# Asset labels for measurement (Spot's ask of 2026-10-30, `CODY_ASK_GOOGLE_ANALYTICS_LABELS`, revised by Cowork's ask
# 202): Cody names each measurable thing, Cowork's tag reads the names. They are inert attributes: nothing here sends or
# fetches anything, and a page without the tag behaves exactly as before. Each label belongs to a canonical address,
# never to a visitor. `docs/ANALYTICS_LABELS.md` is the table Cowork maps its tags to.
PAGE_LABELS = {
    "/us-banks": ("us-track", "us"),
    "/us-banks/intraday-liquidity": ("us-intraday-liquidity", "us"),
    "/us-banks/audit-evidence": ("us-audit-evidence", "us"),
    "/us-banks/deployment": ("us-deployment", "us"),
    "/eu-banks": ("eu-track", "eu"),
    "/eu-banks/intraday-liquidity": ("eu-intraday-liquidity", "eu"),
    "/eu-banks/audit-evidence": ("eu-audit-evidence", "eu"),
    "/eu-banks/deployment": ("eu-deployment", "eu"),
    "/privacy": ("privacy", "shared"),
    FEDERAL: ("regulators", "shared"),  # in neither funnel, like /privacy
    "/us-banks/treasury-suite": ("us-treasury-suite", "us"),
    "/us-banks/interest-rate-risk": ("us-interest-rate-risk", "us"),
    "/us-banks/deposit-pricing": ("us-deposit-pricing", "us"),
    "/us-banks/ai-measurement": ("us-ai-measurement", "us"),
    "/us-banks/regulatory-reporting": ("us-regulatory-reporting", "us"),
}


def _body(path: str) -> str:
    asset, region = PAGE_LABELS[path]
    served = f' data-region-served="{region}"' if region in ("us", "eu") else ""
    return f'<body data-asset="{asset}" data-asset-region="{region}" data-page="{path}"{served}>'


def asset_attrs(asset: str, event: str, **params: str) -> str:
    """The attributes one measurable element carries: its label, the event the tag sends for it, and the event's
    parameters, each a fixed value from the page's address. `destination_track` becomes `data-destination-track`."""
    out = f' data-asset="{asset}" data-event="{event}"'
    for name, value in params.items():
        out += f' data-{name.replace("_", "-")}="{html.escape(value, quote=True)}"'
    return out


def _demo_attrs(path: str, where: str) -> str:
    return asset_attrs(f"demo-request-{where}", "demo_request_click", landing_page=path)


# Ask 187 (Cowork's Round 274): the audience links in the header, and every link a page's copy or cards carry to another
# page, so a click into Federal or from a landing into a use page is an event and not only the next page view. One label
# per destination, named from the destination's own page label; `placement` says which kind of link it was.
AUDIENCES = (("aud-us", US_TRACK, "us"), ("aud-eu", EU_TRACK, "eu"), ("aud-fed", FEDERAL, "regulators"),
             ("link-meet-ai", SCOREBOARD, "meet-ai"))  # Task 3 of the 30 Nov ask: the fourth entry, in this order


def _audience_attrs(key: str, path: str, current: str) -> str:
    return asset_attrs(f"audience-{key}", "audience_click", destination_page=path, source_page=current)


# The demo pages a marketing page links to. They are the product's pages, not this site's: they carry the product's
# rule and no label of their own, so the link names them here.
# The AIs the Scoreboard shows, read from the page itself: an AI without results is not on it (Antwain, 29 Nov 2026), so
# it has no address either. Each focus links back to its use page where one is published, and to the Treasury Suite hub.
def scoreboard_ais() -> tuple[str, ...]:
    return tuple(re.findall(r'<input class="pick-in" type="radio" name="ai" id="ai-(\w+)"',
                            SCOREBOARD_ASSET.read_text(encoding="utf-8")))


SB_USE = {"faye": ("link-dp", DP), "cole": ("link-irr", IRR), "dana": ("link-rr", RR), "grace": ("link-aim", AIM)}
SB_TITLE = {"cole": "t-sb-cole", "dana": "t-sb-dana", "grace": "t-sb-grace"}
DEMO_LABELS = {SCOREBOARD: "scoreboard", **{f"{SCOREBOARD}/{ai}": f"scoreboard-{ai}" for ai in scoreboard_ais()}}


def _to_attrs(path: str, current: str, placement: str) -> str:
    label = PAGE_LABELS[path][0] if path in PAGE_LABELS else DEMO_LABELS[path]
    return asset_attrs(f"to-{label}", "page_link_click", destination_page=path, source_page=current,
                       placement=placement)


def _region_change(current: str | None) -> str:
    """The one cross-region element on a page: a small link to the other funnel's landing page. A plain link, so it
    works with scripts off; with them on, the click also stores the choice for the root (`REGION_SCRIPT`)."""
    here = region_of(current)
    if here is None:
        return ""
    there, track = ("eu", EU_TRACK) if here == "us" else ("us", US_TRACK)
    labels = asset_attrs(f"region-change-to-{there}", "region_switch", destination_track=there, source_page=current)
    return f'          <a class="change" href="{track}"{labels}>{_markup(page_copy.text(f"region-change-to-{there}"))}</a>'


# The visitor's own choice, and where the visit began. A click on the change link sets `region`, a first-party cookie
# holding `us` or `eu` and nothing else, which the edge reads at the root (`functions/index.js`). No click, no cookie.
# The first page of a visit records how it was reached, for the tag to read, and takes `region_source` out of the address.
REGION_SCRIPT = """    <script>
(function () {
  document.querySelectorAll('a[data-event="region_switch"]').forEach(function (a) {
    a.addEventListener("click", function () {
      document.cookie = "region=" + a.getAttribute("data-destination-track") + "; Path=/; Max-Age=31536000; SameSite=Lax; Secure";
    });
  });
  try {
    var query = new URLSearchParams(location.search), asked = query.get("region_source");
    if (asked) {
      query.delete("region_source");
      var rest = query.toString();
      history.replaceState(null, "", location.pathname + (rest ? "?" + rest : "") + location.hash);
    }
    if (!sessionStorage.getItem("galinstan-visit")) {
      sessionStorage.setItem("galinstan-visit", "1");
      document.body.setAttribute("data-region-source", asked === "stored-choice" || asked === "edge-country" ? asked : "explicit-url");
    }
  } catch (e) {}
})();
    </script>
"""


def _nav(current: str | None, pages: dict[str, str]) -> str:
    if not pages:
        return ""  # a page in neither funnel links to neither
    links = []
    for path, nav_id in pages.items():
        mark = ' aria-current="page"' if path == current else ""
        links.append(f'<a href="{path}"{mark}>{_markup(page_copy.text(nav_id))}</a>')
    return "        <nav>\n          " + "\n          ".join(links) + "\n        </nav>\n"


def _audiences(current: str | None) -> str:
    """US banks, EU banks, Regulators, AI Scoreboard, in that order, on every page (CODY_ASK_WEBSITE_HORMOZI; the fourth from
    CODY_ASK_SCOREBOARD_PUBLIC_LAYOUT_SEO, 30 Nov 2026)."""
    here = {"us": US_TRACK, "eu": EU_TRACK}.get(region_of(current), current)
    if current and current.startswith(SCOREBOARD):
        here = SCOREBOARD
    links = []
    for nav_id, path, key in AUDIENCES:
        mark = ' aria-current="true"' if path == here else ""
        links.append(f'<a href="{path}"{mark}{_audience_attrs(key, path, current or "/")}>{_markup(page_copy.text(nav_id))}</a>')
    return '        <nav class="aud">\n          ' + "\n          ".join(links) + "\n        </nav>\n"


def _wordmark() -> str:
    """The demo's masthead: the product name, then its product line in the accent. The ringed
    G before it is drawn by the stylesheet and hidden from screen readers (Antwain, 2026-10-22)."""
    # Antwain, 2026-12-10, website improvement 6: "Galinstan" alone. "Liquidity" undersold a suite whose Scoreboard
    # shows six AIs, most of them beyond liquidity. `wordmark-product` stays in the register for the briefs.
    t = page_copy.text
    return f'<span class="wm">{_markup(t("wordmark"))}</span>'


def _bar(current: str | None) -> str:
    """The header that stays at the top while the page scrolls: wordmark, the funnel's nav, the link to the other
    funnel, and the demo request. The wordmark goes to this funnel's landing page: the root would ask the edge, which
    could send someone who chose this funnel's address to the other one."""
    region = region_of(current)
    home = {"us": US_TRACK, "eu": EU_TRACK}.get(region, "/")
    pages = {"us": US_NAV, "eu": EU_NAV}.get(region, {})
    demo = html.escape(mail_href("cta-demo-target"))
    return f"""    <header class="bar">
      <div class="bar-in">
        <p class="wordmark"><a href="{home}">{_wordmark()}</a></p>
        <input type="checkbox" id="menu" class="menu-t"><label for="menu" class="menu-l">{_markup(page_copy.text("menu"))}</label>
        <div class="mid">
{_audiences(current)}{_nav(current, pages)}{_region_change(current)}
        </div>
        <a class="pill" href="{demo}"{_demo_attrs(current or "/", "header")}>{_markup(page_copy.text("cta-demo"))}</a>
      </div>
    </header>"""


# Section divider: a hairline with a cross at each end and the middle, like the marks on a
# drawing. Drawn by the stylesheet, so it carries no text and fetches nothing.
# Website improvement 1 (Antwain, 2026-12-10): the proof under each landing's opening, three Scoreboard results, each
# linking to its tab. tests/test_guards.py fails the build if the Scoreboard stops showing these figures.
PROOF = ("faye", "elena", "clara")


def _proof(current: str) -> str:
    t = page_copy.text
    cards = "\n".join(f'        <a class="card proof" href="{SCOREBOARD}/{ai}"{_to_attrs(f"{SCOREBOARD}/{ai}", current, "scoreboard-proof")}>'
                      f'{_markup(t(f"proof-{ai}"))}</a>' for ai in PROOF)
    return f'      <h2 class="proof-h">{_markup(t("proof-h"))}</h2>\n      <nav class="cards">\n{cards}\n      </nav>\n'


TICKS = '      <div class="ticks" aria-hidden="true"></div>\n'


def _cards(pages: dict[str, str], current: str) -> str:
    """A funnel's pages as cards on its landing page. Titles only: they are the nav
    labels, and a line of description under each would be new copy."""
    t = page_copy.text
    cards = "\n".join(
        f'        <a class="card reveal" href="{path}"{_to_attrs(path, current, "landing-card")}>{_markup(t(nav_id))}</a>'
        for path, nav_id in pages.items()
    )
    return f'      <div class="cards">\n{cards}\n      </div>\n'


# The hero image, served from this site rather than an image host: it is two files in
# the allowlist, like the brief, so it adds no third party. Two widths so a phone does not
# download the desktop one: the 2000 is Antwain's WebP as he supplied it, the 800 a JPEG
# made from it. Below 44rem the frame is 2:1 (improvement 10, 2026-12-10; it was 4:3) and the image is cropped to its height, so it
# is drawn at about 1.2 times the frame's width, which is what `sizes` says. `alt=""` marks it decorative: a description a screen reader
# reads aloud is copy, and none has been approved, so it says nothing rather than
# something unapproved. Width and height are set so the page does not jump as it loads.
HERO = ("hero-800.jpg", "hero-2000.webp")

# The headline and evidence voices, Source Serif 4 at 600 and IBM Plex Mono at 400, are the
# demo's own files (`src/galinstan/demo/fonts` in the product repository), served from this
# site so no font service is fetched. Their SIL Open Font Licenses sit beside them in
# `assets/fonts`, with Source Serif 4 at 400, which only the brief uses.
FONTS = ("source-serif-4-600.woff2", "ibm-plex-mono-400.woff2")
FONTS_DIR = pathlib.Path(__file__).resolve().parent / "assets" / "fonts"
HERO_IMG = """\
      <figure class="art">
        <img src="/hero-2000.webp" srcset="/hero-800.jpg 800w, /hero-2000.webp 2000w" sizes="(max-width: 44rem) 120vw, (max-width: 67rem) 100vw, 64rem" width="2000" height="857" alt="" fetchpriority="high">
      </figure>
"""


def _footer(claim: str = "foot-claim") -> str:
    t = page_copy.text
    return f"""      <footer>
        <p>{_markup(t(claim))}</p>
        <p>{_markup(t("entity"))}</p>
        <p>{_contact_link()}</p>
        <p><a href="/privacy">Privacy</a></p>
        <p>{_markup(t("legal-footer"))}</p>
      </footer>"""


def render_structured_data(description: str = "meta-description", extra: tuple = ()) -> str:
    """JSON-LD saying what Galinstan is and who publishes it, for search and AI answers.

    "Galinstan" is also a gallium alloy, and a model asked about the name answers about the
    metal. This tells a crawler that galinstan.ai is software, published by Banneker.
    Approved by Antwain on 2026-09-25. Every value a reader could see is a register string;
    the rest is schema.org vocabulary and our own and the publisher's addresses, which
    `tools/guards.py` permits inside this block and nowhere else.
    """
    t = page_copy.text
    # 6a (approved order, 28 Nov 2026): on every page, the Organization as a node of its own and the
    # SoftwareApplication pointing at it, so a crawler reading any page learns both, not only on the landings.
    publisher = {"@type": "Organization", "@id": "https://banneker.net/#organization", "name": t("ld-publisher"),
                 "url": "https://banneker.net"}
    data = {
        "@context": "https://schema.org",
        "@graph": [
            publisher,
            {"@type": "SoftwareApplication", "@id": f"{SITE_URL}/#software", "name": t("wordmark"),
             "url": f"{SITE_URL}/", "description": t(description), "applicationCategory": "BusinessApplication",
             "publisher": {"@id": publisher["@id"]}},
            *extra,
        ],
    }
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'\n    <script type="application/ld+json">{body}</script>'


# 6a: Open Graph and the summary card, so a shared link shows the page's own title and description. Every value is
# the page's approved title and meta description, the wordmark, its canonical address and the hero image already
# served: no new string. Nothing here is fetched by the page; a crawler that unfurls a link reads them.
OG_IMAGE = ("/hero-800.jpg", 800, 343)


def branded(title: str) -> str:
    """Every page title names the site (website improvement 8, Antwain, 2026-12-10): a headline used as a title gets
    "| Galinstan" after it, so a browser tab or a search result says whose page it is."""
    return title if "Galinstan" in title else f"{title} | Galinstan"


def render_social(title: str, canonical: str, description: str | None, image: tuple = OG_IMAGE) -> str:
    image, width, height = image
    tags = [("property", "og:type", "website"), ("property", "og:site_name", page_copy.text("wordmark")),
            ("property", "og:title", title), ("property", "og:url", f"{SITE_URL}{canonical}"),
            ("property", "og:image", f"{SITE_URL}{image}"),
            ("property", "og:image:width", str(width)), ("property", "og:image:height", str(height)),
            ("name", "twitter:card", "summary_large_image"), ("name", "twitter:title", title)]
    if description:
        tags[3:3] = [("property", "og:description", description)]
        tags.append(("name", "twitter:description", description))
    return "".join(f'\n    <meta {kind}="{key}" content="{html.escape(value, quote=True)}">' for kind, key, value in tags)


def _head(title: str, canonical: str, description: str | None = None, robots: str = "index, follow", extra: str = "") -> str:
    desc = f'\n    <meta name="description" content="{html.escape(description, quote=True)}">' if description else ""
    canon = f'\n    <link rel="canonical" href="{SITE_URL}{canonical}">' if canonical else ""
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{html.escape(title)}</title>{desc}{canon}
    <meta name="robots" content="{robots}">{extra}
    <style>
{CSS}    </style>
  </head>"""


def _linked(line_id: str, inline: tuple | None, current: str) -> str:
    """A paragraph, with the one phrase its copy names as a link made one (the landing's "See the Treasury Suite")."""
    rendered = _markup(page_copy.text(line_id))
    if inline and inline[0] == line_id:
        _, phrase, path = inline
        at = rendered.rindex(phrase)
        rendered = f'{rendered[:at]}<a href="{path}"{_to_attrs(path, current, "inline")}>{phrase}</a>{rendered[at + len(phrase):]}'
    return f"      <p>{rendered}</p>"


def _links(links: tuple, current: str) -> str:
    """The links a page's copy asks for, each named by its label: a row, as the cards are, with no sentence."""
    if not links:
        return ""
    items = "\n".join(f'        <a class="card" href="{path}"{_to_attrs(path, current, "page-link")}>{_markup(page_copy.text(nav_id))}</a>'
                      for nav_id, path in links)
    return f'      <div class="cards">\n{items}\n      </div>\n'


def _breadcrumb(*crumbs: tuple[str, str]) -> dict:
    """Task 7's BreadcrumbList: the hub and spoke path, each step a page's label and its declared address."""
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n, "name": page_copy.text(label), "item": f"{SITE_URL}{path}"}
        for n, (label, path) in enumerate(crumbs, 1)]}


def _ld_extra(path: str) -> tuple:
    spec = spec_of(path)
    out = []
    if path in US_PAGES and path != TS:
        out.append(_breadcrumb(("aud-us", US_TRACK), ("link-ts", TS), (spec["title"], path)))
    elif path == TS:
        out.append(_breadcrumb(("aud-us", US_TRACK), ("link-ts", TS)))
    if spec.get("questions") and path == AIM:
        t = page_copy.text
        out.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": t(q), "acceptedAnswer": {"@type": "Answer", "text": t(a)}}
            for q, a in spec["questions"]]})
    return tuple(out)


def _card(ai: str | None, path: str) -> str:
    """Task 5's card, below the headline and above the copy: the AI, its purpose line and its Scoreboard focus. No
    figure: the correction of 30 Nov 2026 holds FAYE's, and no card states a result until its gate passes. On the AI
    measurement page it opens with Task 6's line and links the Scoreboard as well."""
    if not ai or ai not in scoreboard_ais():  # an AI off the Scoreboard has no focus to link (D211 in the product)
        return ""
    t = page_copy.text
    focus = f"{SCOREBOARD}/{ai}"
    links = [("link-sb-" + ai, focus)] + ([("link-sb", SCOREBOARD)] if path == AIM else [])
    lead = f"        <p><strong>{_markup(t('sb-see-measurement'))}</strong></p>\n" if path == AIM else ""
    anchors = " ".join(f'<a href="{href}"{_to_attrs(href, path, "proof-card")}>{_markup(t(label))}</a>' for label, href in links)
    return (f'      <aside class="proof">\n{lead}        <p>{_markup(t("sb-purpose-" + ai))}</p>\n'
            f'        <p class="proof-links">{anchors}</p>\n      </aside>\n')


def _questions(spec: dict) -> str:
    if not spec.get("questions"):
        return ""
    t = page_copy.text
    items = "\n".join(f"      <h3>{_markup(t(q))}</h3>\n      <p>{_markup(t(a))}</p>" for q, a in spec["questions"])
    return f"      <h2>{_markup(t('q-h2'))}</h2>\n{items}\n"


# The Hormozi web copy of 2026-12-11 (CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md). The home hero's offer (W2 to W6), the
# reading offer under the proof strip (R1 to R7), and the Treasury Suite's pilot block (W7 to W11).
READING = "reading"  # the offer block's id, which W6 opens


def _offer() -> str:
    t = page_copy.text
    # Web copy V2 (N2 to N8): the subline, three insights, the figure in bold, the effort line, and the reading.
    insights = "".join(f"          <li>{_markup(t(k))}</li>\n" for k in ("n3", "n4", "n5"))
    return (f'      <section class="offer">\n        <p class="lede">{_markup(t("hz-w2"))}</p>\n'
            f'        <ul class="insights">\n{insights}        </ul>\n'
            f'        <p class="figure"><strong>{_markup(t("hz-w3"))}</strong></p>\n        <p>{_markup(t("hz-w4"))}</p>\n'
            f'        <p class="cta"><a href="#{READING}">{_markup(t("hz-w6"))}</a></p>\n      </section>\n')


def _lift() -> str:
    """Where Galinstan adds lift, L2 to L7 (Antwain, 2026-12-17, ask section 7): two headed paragraphs under the offer,
    ending at the reading."""
    t = page_copy.text
    return (f'      <section class="lift">\n        <h2>{_markup(t("lift-h1"))}</h2>\n'
            f'        <p>{_markup(t("lift-1"))}</p>\n        <p>{_markup(t("lift-2"))}</p>\n'
            f'        <h2>{_markup(t("lift-h2"))}</h2>\n        <p>{_markup(t("lift-3"))}</p>\n'
            f'        <p class="cta"><a href="#{READING}">{_markup(t("lift-cta"))}</a></p>\n      </section>\n')


def _reading(path: str) -> str:
    t = page_copy.text
    paras = "".join(f"        <p>{_markup(t(k))}</p>\n" for k in ("rd-1", "rd-2", "rd-3"))
    attrs = asset_attrs("reading-request", "reading_request_click", source_page=path)
    return (f'      <section class="proof reading" id="{READING}">\n        <h2>{_markup(t("rd-h"))}</h2>\n{paras}'
            f'        <p class="proof-links">{_mail_link("rd-target", "rd-cta", attrs)}</p>\n      </section>\n')


# W10 publishes only while founding slots remain open: set this False when the fifth founding pilot starts. The guard
# `founding_line_is_current` fails every build from 1 April 2027 while it is still True.
FOUNDING_SLOTS_OPEN = True
FOUNDING_CLOSES = "2027-03-31"


def _pilot() -> str:
    t = page_copy.text
    keys = ("pl-1", *(("pl-3",) if FOUNDING_SLOTS_OPEN else ()), "pl-4")  # N10, N11, N12
    paras = "".join(f"        <p>{_markup(t(k))}</p>\n" for k in keys)
    return f'      <section class="proof pilot">\n        <h2>{_markup(t("pl-h"))}</h2>\n{paras}      </section>\n'


def _hormozi_top(path: str) -> str:
    """What the 2026-12-11 copy places between a page's headline and its prose."""
    if path == TS:
        return _pilot()
    if path == DP:
        return f'      <p class="lede">{_markup(page_copy.text("n17"))}</p>\n' + _reading(path)
    return ""


# Web copy V2: every US page with a close of its own ends at the reading (N8's offer, N13, N18, N21). The rest keep
# the demo request.
CLOSE = {US_TRACK: "rd-cta", TS: "n13", DP: "n18", FEDERAL: "n21"}


def _close(path: str) -> str:
    if path in CLOSE:
        return _mail_link("rd-target", CLOSE[path], asset_attrs("reading-request", "reading_request_click", source_page=path))
    return _mail_link("cta-demo-target", "cta-demo", _demo_attrs(path, "body"))


def spec_of(path: str) -> dict:
    return LANDINGS.get(path) or US_PAGES.get(path) or EU_FEATURES[path]


def render_page(path: str) -> str:
    """One of the eleven 28 Nov pages: its headline, its paragraphs as approved, the demo request, and its links."""
    spec = spec_of(path)
    t = page_copy.text
    body = "\n".join(_linked(k, spec.get("inline"), path) for k in spec["body"])
    landing = path in (US_TRACK, EU_TRACK)
    extra = ((HREFLANG if landing else "") + render_social(branded(t(spec["title"])), path, t(spec["description"]))
             + render_structured_data(spec["description"], _ld_extra(path)))
    cards = (TICKS + _cards(US_NAV if path == US_TRACK else EU_NAV, path)) if landing else ""
    foot = ""
    if spec.get("footer_link"):
        nav_id, target = spec["footer_link"]
        foot = f'      <p class="foot-link"><a href="{target}"{_to_attrs(target, path, "footer")}>{_markup(t(nav_id))}</a></p>\n'
    return f"""{_head(branded(t(spec["title"])), path, t(spec["description"]), extra=extra)}
  {_body(path)}
{_bar(path)}
    <main>
      <h1>{_markup(t(spec["h1"]))}</h1>
{_offer() + _lift() if path == US_TRACK else ""}{HERO_IMG + _proof(path) if landing else ""}{_reading(path) if path == US_TRACK else ""}{_card(spec.get("card"), path)}{_hormozi_top(path)}      <div class="prose">
{body}
{_questions(spec)}      <p class="cta">{_close(path)}</p>
      </div>
{_links(spec["links"], path)}{cards}{_brief_link(path)}{foot}{_footer("foot-fed" if path == FEDERAL else "foot-claim")}
    </main>
{REGION_SCRIPT}  </body>
</html>
"""


# Between the two landings only (ask 202). A crawler reaches the EU funnel through this and the sitemap, never through
# the root's redirect: Googlebot crawls from the US.
HREFLANG = f"""
    <link rel="alternate" hreflang="en-US" href="{SITE_URL}{US_TRACK}">
    <link rel="alternate" hreflang="en" href="{SITE_URL}{EU_TRACK}">
    <link rel="alternate" hreflang="x-default" href="{SITE_URL}/">"""


def render_privacy() -> str:
    t = page_copy.text
    extra = render_social(t("privacy-meta-title"), "/privacy", None) + render_structured_data()
    return f"""{_head(t("privacy-meta-title"), "/privacy", extra=extra)}
  {_body("/privacy")}
{_bar("/privacy")}
    <main>
      <h1>{_markup(t("privacy-meta-title"))}</h1>
      <div class="prose">
      <p>{_markup(t("privacy-controller"))}</p>
      <p>{_markup(t("privacy-analytics"))}</p>
      <p>{_markup(t("privacy-contact-label"))} {_contact_link()}</p>
      </div>
      <footer>
        <p>{_markup(t("entity"))}</p>
        <p>{_markup(t("legal-footer"))}</p>
      </footer>
    </main>
{REGION_SCRIPT}  </body>
</html>
"""


def render_404() -> str:
    t = page_copy.text
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{html.escape(t("notfound-meta-title"))}</title>
    <meta name="robots" content="noindex">
    <style>
{CSS}    </style>
  </head>
  <body>
    <main>
      <p class="wordmark">{_wordmark()}</p>
      <h1>{_markup(t("notfound-h1"))}</h1>
      <p><a href="/">{_markup(t("notfound-link"))}</a></p>
    </main>
  </body>
</html>
"""


# The product brief, the public paper, served at /galinstan-brief.pdf.
#
# **The PDF is committed, not built here**, because this build has no dependencies and a
# typeset PDF needs a browser engine. So the build renders the paper's *source*, an HTML
# page made only of strings from the copy register, and `tools/make_brief.py` prints
# that source to `assets/galinstan-brief.pdf` with a local Chrome and records both hashes in
# `assets/galinstan-brief.lock.json`. The guard `brief_matches_its_source` fails the build
# if the register, this template or the PDF changes without the other two: a paper that
# ships is always the one its approved strings describe.
#
# No URL in it but the contact mail link, no author field, no NDA offer (Antwain,
# 2026-09-25: the technical detail is not offered without a direct conversation first).
ASSETS = ROOT / "assets"
BRIEF_PDF = ASSETS / "galinstan-brief.pdf"
BRIEF_LOCK = ASSETS / "galinstan-brief.lock.json"
BRIEF_PATH = "/galinstan-brief.pdf"
BRIEF_LINKED_FROM = (EU_TRACK, "/eu-banks/audit-evidence", "/eu-banks/deployment")
# The US funnel's own paper, the same way: strings under `usbrief-`, its own PDF and lock. The EU brief is DORA-framed and is
# never linked from a US page.
US_BRIEF_PDF = ASSETS / "galinstan-us-brief.pdf"
US_BRIEF_LOCK = ASSETS / "galinstan-us-brief.lock.json"
US_BRIEF_PATH = "/galinstan-us-brief.pdf"
US_BRIEF_LINKED_FROM = (US_TRACK, "/us-banks/audit-evidence", "/us-banks/deployment")
BRIEF_PATHS = (BRIEF_PATH, US_BRIEF_PATH)

BRIEF_CSS = """\
@page {
  size: A4;
  margin: 24mm 22mm 24mm 22mm;
  @bottom-left { content: "Galinstan"; font: 600 8pt "Source Serif 4", serif; color: #7c7361; }
  @bottom-right { content: counter(page); font: 400 8pt "IBM Plex Mono", monospace; color: #7c7361; }
}
@page :first { @bottom-left { content: none; } @bottom-right { content: none; } }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; color: #1e1a13; font: 400 10pt/1.5 "Source Serif 4", Georgia, serif; }
.wordmark { display: flex; align-items: center; gap: 3mm; font-size: 13pt; font-weight: 600; margin: 0 0 30mm; }
.wordmark::before {
  content: "G"; display: flex; align-items: center; justify-content: center;
  width: 8.5mm; height: 8.5mm; border: 0.75pt solid #1e1a13; border-radius: 50%; font-size: 11pt; color: #0a5a4e;
}
.wm span { color: #0a5a4e; }
h1 { font-size: 28pt; font-weight: 600; line-height: 1.15; margin: 0 0 6mm; }
.sub { font-size: 13.5pt; line-height: 1.45; color: #7c7361; max-width: 130mm; margin: 0 0 12mm; }
.edition { font: 400 8.5pt/1.5 "IBM Plex Mono", monospace; color: #7c7361; border-top: 0.5pt solid #e2dbc9; padding-top: 3mm; margin: 0 0 14mm; }
h2 { font-size: 15pt; font-weight: 600; margin: 8mm 0 2.5mm; break-after: avoid; }
h3 { font-size: 11pt; font-weight: 600; margin: 6mm 0 1.5mm; break-after: avoid; }
p { margin: 0 0 3mm; orphans: 3; widows: 3; }
ul { margin: 0 0 3.5mm; padding-left: 5mm; }
li { margin: 0 0 1.8mm; }
ol.sources { font-size: 9pt; line-height: 1.45; padding-left: 6mm; color: #7c7361; }
strong { font-weight: 600; }
a { color: #0a5a4e; }
.close { margin-top: 10mm; padding-top: 3mm; border-top: 0.5pt solid #e2dbc9; font-size: 9.5pt; }
.close p { margin: 0 0 1.5mm; }
.cover { break-after: page; }
"""

_BRIEF_BODY = r"-(h|h3|p|li|ref)-.+"


def _brief_faces() -> str:
    """The demo's fonts inlined as data, so Chrome prints the brief with nothing to fetch."""
    faces = ""
    for family, weight, name in (("Source Serif 4", 400, "source-serif-4-400"),
                                 ("Source Serif 4", 600, "source-serif-4-600"),
                                 ("IBM Plex Mono", 400, "ibm-plex-mono-400")):
        data = base64.b64encode((FONTS_DIR / f"{name}.woff2").read_bytes()).decode("ascii")
        faces += (f'@font-face {{ font-family: "{family}"; font-weight: {weight}; font-style: normal; '
                  f'src: url(data:font/woff2;base64,{data}) format("woff2"); }}\n')
    return faces


def render_brief_source(prefix: str = "brief") -> str:
    """The paper as HTML, every visible word from the register, in the register's order.

    The cover carries the summary, so it reads as a one-page brief on its own; the rest
    follows on the pages after it.
    """
    t = page_copy.text
    items = [(m.group(1), i.id) for i in page_copy.LINES if (m := re.fullmatch(prefix + _BRIEF_BODY, i.id))]
    out: list[str] = []
    open_list = ""
    for kind, line_id in items:
        wanted = {"li": "ul", "ref": "ol"}.get(kind, "")
        if open_list and open_list != wanted:
            out.append(f"      </{open_list}>")
            open_list = ""
        if kind == "h":
            if line_id == f"{prefix}-h-problem":  # the cover ends with the summary
                out.append("    </section>\n    <section>")
            out.append(f"      <h2>{_markup(t(line_id))}</h2>")
        elif kind == "h3":
            out.append(f"      <h3>{_markup(t(line_id))}</h3>")
        elif kind == "p":
            out.append(f"      <p>{_markup(t(line_id))}</p>")
        else:
            if not open_list:
                cls = ' class="sources"' if wanted == "ol" else ""
                out.append(f"      <{wanted}{cls}>")
                open_list = wanted
            out.append(f"        <li>{_markup(t(line_id))}</li>")
    if open_list:
        out.append(f"      </{open_list}>")
    body = "\n".join(out)
    # The US close is the approved rewrite's two sentences and no more; the EU close stays as printed.
    close_stop = "." if prefix == "usbrief" else ""
    close_footer = "" if prefix == "usbrief" else f'        <p>{_markup(t("legal-footer"))}</p>\n'
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <title>{html.escape(t(f"{prefix}-meta-title"))}</title>
    <style>
{_brief_faces()}{BRIEF_CSS}    </style>
  </head>
  <body>
    <section class="cover">
      <p class="wordmark">{_wordmark()}</p>
      <h1>{_markup(t(f"{prefix}-title"))}</h1>
      <p class="sub">{_markup(t(f"{prefix}-sub"))}</p>
      <p class="edition">{_markup(t(f"{prefix}-edition"))}</p>
{body}
      <div class="close">
        <p>{_markup(t("brief-contact-label"))} {_mail_link("brief-contact")}{close_stop}</p>
        <p>{_markup(t("entity"))}</p>
{close_footer}      </div>
    </section>
  </body>
</html>
"""


def _brief_link(path: str) -> str:
    if path in US_BRIEF_LINKED_FROM:
        return f'      <a class="brief reveal" href="{US_BRIEF_PATH}">{_markup(page_copy.text("usbrief-link"))}</a>\n'
    if path not in BRIEF_LINKED_FROM:
        return ""
    return f'      <a class="brief reveal" href="{BRIEF_PATH}">{_markup(page_copy.text("brief-link"))}</a>\n'


def render_brief_pdf() -> bytes:
    return BRIEF_PDF.read_bytes()


def render_us_brief_pdf() -> bytes:
    return US_BRIEF_PDF.read_bytes()


# The crawler policy, RULES.md r11, revised by Antwain on 2026-09-25: "AI crawlers: search,
# live AI answers and training are all allowed. The site carries no IP; the method is not
# published." It was option A in `50_Claude_Outputs/MARKETING_STRATEGY.md` §7a (present,
# not trained on) from 2026-09-21 until then.
#
# The signal is scoped to the group it sits in, so it goes inside `User-agent: *` rather
# than above it. Content signals are advisory, and the edge has to agree: Cloudflare's AI
# bot policy for the Training category is set to Allow with this release. The policy of
# record is still this committed file. Cloudflare's own managed robots.txt stays off
# precisely so there are not two places to read it from (SETUP_GITHUB_CLOUDFLARE.md Part 3).
CONTENT_SIGNAL = "Content-Signal: search=yes, ai-input=yes, ai-train=yes"


def render_robots() -> str:
    # Owned from the first release rather than left to the host's default. The practice
    # shipped its own robots.txt at release 54 and regretted the gap.
    return (
        f"User-agent: *\n{CONTENT_SIGNAL}\nAllow: /\n"
        f"\nSitemap: {SITE_URL}/sitemap.xml\n"
    )


def render_redirects() -> str:
    """Cloudflare Pages' `_redirects`: each address that moved, and its `.html` form, permanently to its new one."""
    lines = [f"{old}{suffix} {new} 301" for old, new in MOVED.items() for suffix in ("", ".html")]
    return "\n".join(lines) + "\n"


def _content_date(render) -> str | None:
    """The newest approval date among the strings a page actually renders.

    Collected by rendering the page with the copy accessor recording what it is asked
    for, rather than by keeping a second list of line ids beside the renderers. Two
    lists drift, and this one would drift silently: a sitemap is read by crawlers and
    by nobody else.

    None when the page renders no dated string, and then the entry carries no `lastmod`
    at all. The field is optional, and a crawler that is told nothing is better served
    than one that is told a date we made up.
    """
    seen: list[str] = []
    accessor = page_copy.text

    def recording(line_id: str) -> str:
        seen.append(line_id)
        return accessor(line_id)

    page_copy.text = recording
    try:
        render()
    finally:
        page_copy.text = accessor

    dates = [d for d in (page_copy.line(i).approved_on for i in seen) if d]
    return max(dates) if dates else None


_SB_CSS = (".site{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 20px;margin:0 0 22px;padding-bottom:12px;"
           "border-bottom:1px solid var(--rule);font-size:.92em}.site a{color:var(--muted);text-decoration:none}"
           ".site a:hover,.site a[aria-current]{color:var(--fg)}.site a[aria-current]{font-weight:600}"
           ".site .home{color:var(--fg);font-weight:600;margin-right:12px}"
           ".uses{display:flex;flex-wrap:wrap;gap:4px 18px;margin:0 0 16px}.uses a{color:var(--accent)}"
           # Antwain, 2026-12-10, website improvement 2: the demo request on the Scoreboard, in the header and after each
           # tab's method, as every other page carries it.
           ".site .home{display:inline-flex;align-items:center;gap:8px}.site .home::before{content:\"G\" / \"\";"
           "display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;"
           "border:1.5px solid var(--fg);border-radius:50%;font-family:Georgia,serif;font-size:14px;color:var(--accent)}"
           ".site .demo{margin-left:auto}.pill{display:inline-block;padding:6px 14px;border:1px solid var(--accent);"
           "border-radius:999px;color:var(--accent);text-decoration:none;font-weight:600}"
           ".pill:hover{background:var(--accent);color:#fff}.cta{margin:18px 0 4px}"
           # Antwain, 2026-12-11: the charts' text was too small, and the method is fine print, not body text.
           ".chart text[font-size=\"11\"]:not([transform]){font-size:14px}.chart text[font-size=\"12\"]:not([transform]){font-size:15px}"
           "h3:has(+ .method){font-size:13px;margin:22px 0 2px;color:var(--muted)}"
           ".method{font-size:12px;line-height:1.45}")


SB_INTRO_PRODUCT = ("Each AI below learned from one stretch of data and was then tested on a stretch it had never seen. We set it "
                    "against the simpler method a bank would otherwise use, and we show the result whichever way it falls.")


# Antwain, 2026-12-11: "On the website remove the name of the models we are using", then "for the website just show
# the cloud results. we no longer need to distinguish so drop the word cloud." The product's page shows each language
# model AI on the local model and on Claude Opus 5.5; the site shows the Claude Opus 5.5 result only, naming no model.
# A customer who prefers a local model is told on the call that one is available. Each line must match the product's
# page exactly, so a refreshed page that words them differently fails the build instead of leaking a name. The guard
# `no_model_names` fails the build if a name or a local result reaches any page.
MODEL_NAMES = ("granite-3.3-8b-instruct", "Claude Opus 5.5", "local model", "cloud model")
CLOUD_ONLY = (
    (", granite-3.3-8b-instruct and Claude Opus 5.5, the same instructions and held back set.", "."),
    (", granite-3.3-8b-instruct and Claude Opus 5.5", ""),
    ("answered right on Claude Opus 5.5, 115 of 124", "answered right, 115 of 124"),
    ("Every unbacked answer caught on Claude Opus 5.5, 128 of 128; 125 on the local model.",
     "Every unbacked answer caught, 128 of 128."),
    ("89 percent less fieldwork on Claude Opus 5.5: 8 days against 74 by hand, for two cycles; 66 percent on the local "
     "model, 25 days.", "89 percent less fieldwork: 8 days against 74 by hand, for two cycles."),
    ("at an audit firm&#x27;s rate; $98,054 on the local model.", "at an audit firm&#x27;s rate."),
    ("against a known answer key, on Claude Opus 5.5.", "against a known answer key."),
    ("sent back for retest, on Claude Opus 5.5.", "sent back for retest."),
)
_ELEMENT = re.compile(r'<rect[^>]*/>|<rect[^>]*>.*?</rect>|<text[^>]*>.*?</text>|<line[^>]*/>', re.S)
CLOUD_ROW = "On Claude Opus 5.5"


def _cloud_chart(svg: str) -> str:
    """A three row chart (by hand, the local model, Claude Opus 5.5) as two rows: by hand, and the AI on Claude Opus
    5.5 under the AI's own name. The local row is dropped and the cloud row moves up into its place."""
    if f">{CLOUD_ROW}<" not in svg:
        return svg
    label = re.search(r'<text x="160" y="118" font-size="12"[^>]*>([^<]+)</text>', svg).group(1)
    step = 66

    def move(m):
        el = m.group(0)
        y = re.search(r' y1?="([\d.]+)"', el)
        if el.startswith("<line"):
            return el.replace('y2="236"', f'y2="{236 - step}"')
        v = float(y.group(1))
        if 100 <= v < 170:
            return ""  # the local model's row
        if v >= 170:
            el = re.sub(r' y="([\d.]+)"', lambda k: f' y="{float(k.group(1)) - step:g}"', el, count=1)
        return el.replace(f">{CLOUD_ROW}<", f">{label}<")

    svg = _ELEMENT.sub(move, svg)
    return svg.replace('viewBox="0 0 680 248"', f'viewBox="0 0 680 {248 - step}"', 1)


def unnamed(page: str) -> str:
    """The product's Scoreboard page with the Claude Opus 5.5 results only and no language model named."""
    for old, new in CLOUD_ONLY:
        if old not in page:
            raise ValueError(f"the Scoreboard page no longer carries {old[:60]!r}: update CLOUD_ONLY")
        page = page.replace(old, new)
    page = re.sub(r"<li>On the local model, with nothing leaving the bank:.*?</li>", "", page, flags=re.S)
    return re.sub(r'<svg class="chart".*?</svg>', lambda m: _cloud_chart(m.group(0)), page, flags=re.S)


def render_scoreboard(ai: str | None = None) -> str:
    """The product's Scoreboard page as a public page (Tasks 1 to 3 and 7 of the 30 Nov ask). The product writes the
    page; this adds only what a public address needs, each from the register: its title, description, canonical and
    social tags, the BreadcrumbList, the site's four header entries, and, under each AI's purpose line, its use page and
    the Treasury Suite hub. `ai` moves the radio group's `checked` to that AI, so a shared address opens on it."""
    t = page_copy.text
    page = unnamed(SCOREBOARD_ASSET.read_text(encoding="utf-8"))
    path = SCOREBOARD if ai is None else f"{SCOREBOARD}/{ai}"
    if ai is not None:
        page = page.replace(" checked>", ">", 1)
        page = page.replace(f'id="ai-{ai}" value="{ai}">', f'id="ai-{ai}" value="{ai}" checked>', 1)
    title = branded(t("t-sb") if ai is None else t(SB_TITLE.get(ai, f"t-sb-{ai}")))
    # Each tab's link preview is its own chart and first finding (improvement 8), made by tools/make_og.py.
    image = OG_IMAGE if ai is None or not (ASSETS / "og" / f"{ai}.png").exists() else (f"/og/{ai}.png", 1200, 630)
    desc = t("sb-intro") if ai is None else t(f"sb-purpose-{ai}")
    crumbs = [("link-sb", SCOREBOARD)] + ([(f"link-sb-{ai}", path)] if ai else [])
    head = (f'<title>{html.escape(title)}</title>\n<meta name="description" content="{html.escape(desc, quote=True)}">'
            f'\n<link rel="canonical" href="{SITE_URL}{path}">\n<meta name="robots" content="index, follow">'
            + render_social(title, path, desc, image) + render_structured_data("sb-intro", (_breadcrumb(*crumbs),)))
    # N14 replaces the product page's intro until the product's own register carries it (its next release).
    assert page.count(SB_INTRO_PRODUCT) == 1
    page = page.replace(SB_INTRO_PRODUCT, t("sb-intro"), 1)
    page = page.replace("<title>AI Scoreboard</title>", head, 1).replace("</style>", _SB_CSS + "</style>", 1)
    links = "".join(f'<a href="{p}"{" aria-current=\"page\"" if p == SCOREBOARD else ""}>{_markup(t(label))}</a>'
                    for label, p, _ in AUDIENCES)
    demo = html.escape(mail_href("cta-demo-target"))
    pill = f'<a class="pill demo" href="{demo}"{_demo_attrs(path, "header")}>{_markup(t("cta-demo"))}</a>'
    nav = f'<nav class="site"><a class="home" href="{US_TRACK}">{_markup(t("wordmark"))}</a>{links}{pill}</nav>'
    page = page.replace("<main>", "<main>" + nav, 1)
    for a in scoreboard_ais():
        uses = ([SB_USE[a]] if a in SB_USE else []) + [("link-ts", TS)]
        row = '<p class="uses">' + "".join(f'<a href="{p}">{_markup(t(label))}</a>' for label, p in uses) + "</p>"
        marker = f'<section class="panel" id="p-{a}">'
        start = page.index(marker)
        end = page.index("</p>", page.index('<p class="purpose">', start)) + len("</p>")
        page = page[:end] + row + page[end:]
        start = page.index(marker)
        close = page.index("</section>", start)
        # N15: each tab ends at the reading.
        reading = html.escape(mail_href("rd-target"))
        cta = (f'<p class="cta"><a class="pill" href="{reading}"'
               f'{asset_attrs("reading-request", "reading_request_click", source_page=path)}>{_markup(t("n15"))}</a></p>')
        page = page[:close] + cta + page[close:]
    return page


# What each declared URL is built from. The sitemap dates an address by the copy served
# at it, so the two have to be named together.
# The addresses this site declares. Not the filenames it builds: Cloudflare Pages serves
# `privacy.html` at `/privacy` and permanently redirects the `.html` form to it, so the
# one URL the sitemap used to declare was the one URL that could not be indexed, and the
# page that was indexed had never been declared. Canonicals and internal links are checked
# against this map by `tools/guards.py`, so the three cannot drift apart again.
SITEMAP = {
    **{path: (lambda p=path: render_page(p)) for path in (US_TRACK, *US_PAGES, EU_TRACK)},
    **{path: (lambda p=path: render_page(p)) for path in EU_FEATURES},
    FEDERAL: lambda: render_page(FEDERAL),
    "/privacy": lambda: render_privacy(),
    SCOREBOARD: lambda: render_scoreboard(),
    **{f"{SCOREBOARD}/{ai}": (lambda a=ai: render_scoreboard(a)) for ai in scoreboard_ais()},
    BRIEF_PATH: lambda: render_brief_source(),
    US_BRIEF_PATH: lambda: render_brief_source("usbrief"),
}


def render_sitemap() -> str:
    # `lastmod` used to be `date.today()`, which made every release claim every page had
    # changed — and made the committed build go stale at midnight UTC without a single
    # edit, so CI failed a pull request that had touched nothing on the page. It is the
    # only field in this file still weighed by a crawler, and the way to lose that weight
    # is to make it always true. The copy register already records the date each string
    # was approved, which is a real content date sitting one function away.
    urls = ""
    for path in SITEMAP:
        lastmod = _content_date(SITEMAP[path])
        stamp = f"<lastmod>{lastmod}</lastmod>" if lastmod else ""
        urls += f"  <url><loc>{SITE_URL}{path}</loc>{stamp}</url>\n"
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}</urlset>\n"
    )


# Cloudflare injects its analytics beacon into HTML at the edge unless the response says `no-transform`. Demo paths
# carry the product's rule, nothing fetched and no exception, so every response under `/demo` says it.
# `tools/verify_live.py` checks the served page, since this file is a request to the edge and not a proof.
def render_headers() -> str:
    return (f"{SCOREBOARD}\n  Cache-Control: no-transform\n{SCOREBOARD}/*\n  Cache-Control: no-transform\n"
            "/demo/*\n  Cache-Control: no-transform\n")


# The allowlist. A file reaches galinstan.ai if and only if it is named here.
ALLOWLIST = {
    "_redirects": render_redirects,
    "_headers": render_headers,
    **{f"{path[1:]}.html": (lambda p=path: render_page(p)) for path in (US_TRACK, *US_PAGES, EU_TRACK, FEDERAL)},
    **{f"{path[1:]}.html": (lambda p=path: render_page(p)) for path in EU_FEATURES},
    "privacy.html": render_privacy,
    "404.html": render_404,
    "robots.txt": render_robots,
    "sitemap.xml": render_sitemap,
    "galinstan-brief.pdf": render_brief_pdf,
    "galinstan-us-brief.pdf": render_us_brief_pdf,
    **{name: (lambda n=name: (ASSETS / n).read_bytes()) for name in HERO},
    **{f"og/{p.name}": (lambda q=p: q.read_bytes()) for p in sorted((ASSETS / "og").glob("*.png"))},
    **{name: (lambda n=name: (FONTS_DIR / n).read_bytes()) for name in FONTS},
    f"{SCOREBOARD[1:]}.html": render_scoreboard,
    **{f"{SCOREBOARD[1:]}/{ai}.html": (lambda a=ai: render_scoreboard(a)) for ai in scoreboard_ais()},
}


def build(target: pathlib.Path) -> None:
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    for name, render in ALLOWLIST.items():
        (target / name).parent.mkdir(parents=True, exist_ok=True)
        content = render()
        if isinstance(content, bytes):
            (target / name).write_bytes(content)
        else:
            (target / name).write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the committed public/ differs from a fresh build",
    )
    args = parser.parse_args()

    if args.check:
        scratch = ROOT / ".build-check"
        build(scratch)
        match, mismatch, errors = filecmp.cmpfiles(
            scratch, PUBLIC, list(ALLOWLIST), shallow=False
        )
        stray = sorted(p.relative_to(PUBLIC).as_posix() for p in PUBLIC.rglob("*") if p.is_file()) if PUBLIC.exists() else []
        unexpected = [n for n in stray if n not in ALLOWLIST]
        shutil.rmtree(scratch)
        problems = sorted(mismatch + errors)
        if problems or unexpected:
            if problems:
                print(f"public/ is stale or missing: {', '.join(problems)}", file=sys.stderr)
            if unexpected:
                print(
                    f"public/ holds files the allowlist does not name: {', '.join(unexpected)}",
                    file=sys.stderr,
                )
            print("Run python3 build.py, commit the result, and push.", file=sys.stderr)
            return 1
        print(f"public/ is current ({len(match)} files).")
        return 0

    build(PUBLIC)
    print(f"Built {len(ALLOWLIST)} files into {PUBLIC}")

    blockers = page_copy.blockers()
    if blockers:
        print(f"\nNot publishable. {len(blockers)} strings are not approved:")
        for item in blockers:
            print(f"  {item.status:<11} {item.id}")
        print("\nA preview deploy is fine. A production release is not, and is blocked.")
    else:
        print("\nEvery string is approved. Publishable.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
