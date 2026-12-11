#!/usr/bin/env python3
"""Verifies what is actually being served, not what was built.

    python3 tools/verify_live.py https://galinstan.ai/

Two things are checked, and each exists because of a specific way the build-time guards
can pass while the live page is wrong.

**The approved headline is in the body.** *"A status code cannot tell a stale hit from a
live one."* The practice once had a 200 serving its 404 page. So the body is fetched with
a cache-buster and the approved sentence is grepped out of it.

**Only permitted hosts are fetched.** Cloudflare injects its analytics beacon at the edge,
after the build. `public/index.html` is silent about it, so the build-time guard cannot see
it — and could not see a second injected file either. This can. See `docs/ANALYTICS.md`.

Standard library only, like the rest of this repository.
"""

from __future__ import annotations

import pathlib
import sys
import urllib.error
import urllib.request
import uuid

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

import build  # noqa: E402
import page_copy  # noqa: E402
from tools import guards  # noqa: E402

TIMEOUT = 20

# A browser's User-Agent, on purpose.
#
# Cloudflare injects its analytics beacon only for browser-like clients, so a verifier
# announcing itself as a tool is served a *different page* from the one visitors get — one
# with no beacon in it. Checking that response proves nothing about what a visitor
# receives, which is the whole job here. It is the same error as checking the built file
# instead of the response, one layer further down: right up until the edge does something,
# and then silently wrong.
#
# The cost is that this traffic is indistinguishable from a visitor in analytics. That is
# a handful of hits per release and the trade is worth it.
BROWSER_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
)


class Redirected(Exception):
    """A declared address answered with a redirect instead of a page."""

    def __init__(self, url: str, status: int, location: str) -> None:
        self.url, self.status, self.location = url, status, location
        super().__init__(f"{url} answered {status} to {location}")


class _RefuseRedirects(urllib.request.HTTPRedirectHandler):
    """Following a redirect is how a verifier confirms a URL that does not exist.

    `urlopen` follows a 308 in silence. So the first version of this file fetched
    `/privacy.html`, landed on `/privacy`, found the approved controller string and
    reported success — correct about the bytes and wrong about the address, which is
    exactly the check the sitemap needed it to make. Returning None here makes urllib
    raise on the 3xx instead of chasing it.
    """

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D102
        return None


_OPENER = urllib.request.build_opener(_RefuseRedirects)


def fetch(url: str, accept: str = "text/html,application/xhtml+xml") -> str:
    # A cache-buster, because the point of this check is to see the deploy that just
    # happened rather than whatever an edge is still holding.
    separator = "&" if "?" in url else "?"
    request = urllib.request.Request(
        f"{url}{separator}cb={uuid.uuid4().hex}",
        headers={
            "User-Agent": BROWSER_UA,
            "Accept": accept,
            "Cache-Control": "no-cache",
        },
    )
    try:
        with _OPENER.open(request, timeout=TIMEOUT) as response:  # noqa: S310
            return response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        if 300 <= exc.code < 400:
            raise Redirected(url, exc.code, exc.headers.get("Location", "")) from None
        raise


# What must appear in each page's body, keyed by path. The page escapes as it renders, so
# these are distinctive fragments rather than whole sentences with their punctuation.
#
# Per page rather than one fragment for the whole site, because the first version asserted
# the front page's headline on every URL — so /privacy.html failed a check it could never
# have passed. It was caught on a preview deploy, which is the argument for running one.
EXPECTED = {
    "/eu-banks": ("h-eu-3", "Our first EU build is interest rate risk in the banking book"),
    "/us-banks": ("h-us-4", "Take a bank holding $4.2 billion"),
    "/us-banks/intraday-liquidity": ("h-il-h1", "Know what your liquidity could earn, before the day ends."),
    "/us-banks/audit-evidence": ("h-ae-h1", "Hand the examiners a self-service pack that meets all of their needs."),
    "/us-banks/deployment": ("h-dep-h1", "The pilot runs where you choose."),
    "/us-banks/treasury-suite": ("h-ts-h1", "One treasury package. One set of positions."),
    "/us-banks/interest-rate-risk": ("h-irr-h1", "See NII and EVE together, under the same shocks"),
    "/us-banks/deposit-pricing": ("h-dp-h1", "Price deposits by their full cost"),
    "/us-banks/ai-measurement": ("h-aim-5", "Our Trustworthy AI Advisor leads validation"),
    "/us-banks/regulatory-reporting": ("h-rr-h1", "One set of positions. Every schedule. No manual rebuild."),
    "/regulators": ("h-fed-4", "We build on FedRAMP authorized cloud services only"),
    "/eu-banks/intraday-liquidity": ("h-eil-5", "Our first EU build is interest rate risk in the banking book"),
    "/eu-banks/audit-evidence": ("h-eae-7", "Data stays in the EU and EEA under GDPR"),
    "/eu-banks/deployment": ("h-edep-4", "What you buy. Galinstan is built to run on hardware you already know how to procure"),
    "/privacy": ("privacy-controller", "The data controller for this site is"),
    # The proof sheets (W13, 2026-12-11): each opens with the approved header.
    **{f"{build.PROOF_SHEETS}/{ai}": ("sb-proof-sheet", "Sealed before it was read.") for ai in build.proof_sheets()},
}

# Declared addresses that are not pages. The product brief is checked by its bytes: the
# served file must be the one `assets/galinstan-brief.lock.json` records, which is the one the
# build-time guard tied to the approved strings.
BINARY = {"/galinstan-brief.pdf", "/galinstan-us-brief.pdf"}

# Rewrites the edge performs on the response, which no build-time guard can see because
# they happen after the build. Each entry is a marker that must NOT appear, and the reason.
#
# This list exists because Cloudflare's Email Address Obfuscation silently replaced the
# approved contact address with "[email protected]" on the first production release.
# The page still looked right in a browser, because a script decoded it — but an approved
# string was not what was served, and the pre-filled subject line that carries the site's
# only source attribution had become dependent on JavaScript running.
FORBIDDEN_MARKERS = [
    ("__cf_email__", "Cloudflare Email Address Obfuscation is rewriting the contact address"),
    ("/cdn-cgi/l/email-protection", "the same, in the href"),
    ("[email\u00a0protected]", "the same, in the visible text"),
]


def _path_of(url: str) -> str:
    from urllib.parse import urlparse

    return urlparse(url).path or "/"


def verify_brief(url: str) -> list[str]:
    import hashlib
    import json

    separator = "&" if "?" in url else "?"
    request = urllib.request.Request(
        f"{url}{separator}cb={uuid.uuid4().hex}",
        headers={"User-Agent": BROWSER_UA, "Accept": "application/pdf", "Cache-Control": "no-cache"},
    )
    try:
        with _OPENER.open(request, timeout=TIMEOUT) as response:  # noqa: S310
            body = response.read()
            kind = response.headers.get("Content-Type", "")
    except urllib.error.HTTPError as exc:
        if 300 <= exc.code < 400:
            return [f"{url}: answered {exc.code} to {exc.headers.get('Location', '')}"]
        raise
    failures = []
    if not kind.startswith("application/pdf"):
        failures.append(f"{url}: served as {kind!r}, not application/pdf")
    lock_file = build.US_BRIEF_LOCK if build.US_BRIEF_PATH in url else build.BRIEF_LOCK
    lock = json.loads(lock_file.read_text(encoding="utf-8"))
    if hashlib.sha256(body).hexdigest() != lock["pdf_sha256"]:
        failures.append(f"{url}: the served file is not the one the lock records")
    return failures


def verify(url: str) -> list[str]:
    if _path_of(url) in BINARY:
        return verify_brief(url)
    if _path_of(url) in build.DEMO_LABELS:
        return verify_scoreboard(url)
    try:
        body = fetch(url)
    except Redirected as exc:
        return [
            f"{url}: answered {exc.status} to {exc.location}. A declared address is served, "
            "not redirected — see CURRENT_STATE_REPO.md section 5c."
        ]
    failures = guards.live_response_has_only_permitted_fetches(url, body)

    path = _path_of(url)
    expected = EXPECTED.get(path)
    if expected is not None and path not in build.SITEMAP:
        failures.append(f"{url}: {path!r} is not a declared address")
    if expected is None:
        # Silence here would mean a page could be verified by accident. A path nobody has
        # said what to expect from is not a passing page, it is an unchecked one.
        failures.append(f"{url}: no expected content is recorded for {path!r}")
        return failures

    for marker, why in FORBIDDEN_MARKERS:
        if marker in body:
            failures.append(f"{url}: {why} (found {marker!r})")

    # RULES.md D2 over the response, not just over the build. The build-time guard
    # (site-2026.09.10) checks the register and the assembled pages; this checks what the
    # visitor is actually served, because the edge is what rewrote approved copy last time
    # and a guard that cannot see the edge cannot speak for it.
    failures += [f"{url}: {f}" for f in guards.no_dashes_as_punctuation([(path, body)])
                 if "in the served page" in f]

    # Every mail link served must be an approved target with its approved subject — the
    # build-time guard's assertion, made again over the response, because the edge is what
    # rewrote the address last time (Round 9, ask 47). Iterating the register rather than
    # naming one string, so a second target cannot go unchecked.
    failures += [f"{url}: {f}" for f in guards.mail_targets_carry_their_subjects([(path, body)])
                 if not f.startswith("no page serves")]
    expected_links = {"contact"} | ({"cta-demo-target"} if path != "/privacy" else set())
    for line_id in sorted(expected_links):
        if build.mail_href(line_id) not in body.replace("&amp;", "&"):
            failures.append(f"{url}: the approved {line_id} mail link is not served as built")

    line_id, fragment = expected
    if fragment not in body:
        failures.append(f"{url}: the approved {line_id} text is not in the body")
    # The fragment is a quotation from an approved string. If the string is reworded and
    # this is not, the check would quietly start testing nothing.
    assert fragment in page_copy.line(line_id).text, (
        f"the fragment this check greps for is no longer in the approved {line_id!r} string"
    )
    return failures


def verify_crawler_policy(origin: str) -> list[str]:
    """The approved crawler policy, checked in the response rather than in the repository.

    Two failures, because they mean different things. A missing content signal is a
    policy that never shipped. A served file that differs from the committed one is the
    edge writing its own — Cloudflare's Bot Preference Sync and managed robots.txt both
    prepend to this file, and both are off for exactly that reason.
    """
    url = f"{origin}/robots.txt"
    try:
        served = fetch(url, accept="text/plain")
    except Redirected as exc:
        return [f"{url}: answered {exc.status} to {exc.location}"]
    failures = []
    if build.CONTENT_SIGNAL not in served:
        failures.append(f"{url}: the crawler policy line is missing ({build.CONTENT_SIGNAL})")
    committed = (ROOT / "public" / "robots.txt").read_text(encoding="utf-8")
    if served.strip() != committed.strip():
        failures.append(
            f"{url}: what is served differs from the committed public/robots.txt. "
            "An edge feature writing this file is one cause; a release that did not "
            "deploy is another. Diff the two before concluding which."
        )
    return failures


def _redirect_of(url: str, cookie: str | None = None) -> tuple[int, str, str]:
    """The status, Location and Cache-Control an address answers with, or a failure if it serves a page."""
    headers = {"User-Agent": BROWSER_UA, "Accept": "text/html"}
    if cookie:
        headers["Cookie"] = cookie
    try:
        with _OPENER.open(urllib.request.Request(url, headers=headers), timeout=TIMEOUT) as response:  # noqa: S310
            return response.status, "", ""
    except urllib.error.HTTPError as exc:
        return exc.code, exc.headers.get("Location", ""), exc.headers.get("Cache-Control", "")


def verify_routing(origin: str) -> list[str]:
    """Cowork's ask 202, over the live response: no build can see the edge's decision. The root sends a stored choice to
    its funnel and anyone else by country, never cacheably; each moved address answers a permanent redirect. Which funnel
    the country picks depends on where this runs, so the check holds it to one of the two."""
    from urllib.parse import parse_qs, urlparse

    failures = []
    for cookie, tracks, source in ((None, (build.US_TRACK, build.EU_TRACK), "edge-country"),
                                   ("region=us", (build.US_TRACK,), "stored-choice"),
                                   ("region=eu", (build.EU_TRACK,), "stored-choice")):
        status, location, cache = _redirect_of(f"{origin}/", cookie)
        target = urlparse(location)
        if status != 302 or target.path not in tracks:
            failures.append(f"{origin}/ with cookie {cookie}: answered {status} to {location!r}, wanted 302 to {tracks}")
        elif parse_qs(target.query).get("region_source") != [source]:
            failures.append(f"{origin}/ with cookie {cookie}: {location!r} does not say {source}")
        if "no-store" not in cache:
            failures.append(f"{origin}/ with cookie {cookie}: Cache-Control is {cache!r}, so the decision could be cached")
    for old, new in build.MOVED.items():
        status, location, _ = _redirect_of(f"{origin}{old}")
        if status != 301 or urlparse(location).path != new:
            failures.append(f"{origin}{old}: answered {status} to {location!r}, wanted 301 to {new}")
    return failures


def verify_scoreboard(url: str) -> list[str]:
    """A public Scoreboard address: served, not redirected, nothing fetched, the beacon included (rule 3), and open on
    its own AI."""
    path = _path_of(url)
    try:
        body = fetch(url)
    except Redirected as exc:
        return [f"{url}: answered {exc.status} to {exc.location}; a declared address is served, not redirected"]
    failures = guards.live_response_has_only_permitted_fetches(url, body)
    failures += [f"{url}: {f}" for f in guards.demo_pages_fetch_nothing([(path, body)])]
    if "<h1>AI Scoreboard</h1>" not in body:
        failures.append(f"{url}: the AI Scoreboard title is not in the body")
    ai = path.rsplit("/", 1)[1] if path != build.SCOREBOARD else "faye"
    if f'id="ai-{ai}" value="{ai}" checked>' not in body:
        failures.append(f"{url}: does not open on {ai.upper()}")
    return failures


def verify_demo(origin: str) -> list[str]:
    """Nothing is served under `/demo` since 30 Nov 2026: the Scoreboard's old address answers 301 (`verify_routing`),
    and every Scoreboard address is verified with the declared addresses (`verify_scoreboard`)."""
    return []


def main() -> int:
    # An origin alone verifies every declared address; the deploy passes the origin, so a
    # page added to the sitemap is verified without anyone editing the workflow.
    args = sys.argv[1:] or ["https://galinstan.ai"]
    urls = []
    for arg in args:
        if arg.rstrip("/").count("/") == 2:  # an origin
            urls += [arg.rstrip("/") + path for path in build.SITEMAP]
        else:
            urls.append(arg)
    failed = 0
    for url in urls:
        try:
            failures = verify(url)
        except Exception as exc:  # a fetch that does not complete is a failed release
            print(f"FAIL  {url}\n        {type(exc).__name__}: {exc}")
            failed += 1
            continue
        if failures:
            failed += 1
            print(f"FAIL  {url}")
            for f in failures:
                print(f"        {f}")
        else:
            label = EXPECTED.get(_path_of(url), ("file", ""))[0]
            print(f"ok    {url} — approved {label} present, no unexpected third-party host")

    if urls:
        from urllib.parse import urlparse

        parts = urlparse(urls[0])
        origin = f"{parts.scheme}://{parts.netloc}"
        try:
            demo = verify_demo(origin)
        except Exception as exc:  # a fetch that does not complete is a failed release
            demo = [f"{type(exc).__name__}: {exc}"]
        if demo:
            failed += 1
            print("FAIL  demo pages")
            for f in demo:
                print(f"        {f}")
        else:
            print("ok    demo pages: served, nothing fetched")
        try:
            policy = verify_crawler_policy(origin)
        except Exception as exc:  # a fetch that does not complete is a failed release
            print(f"FAIL  {origin}/robots.txt\n        {type(exc).__name__}: {exc}")
            failed += 1
        else:
            if policy:
                failed += 1
                print(f"FAIL  {origin}/robots.txt")
                for f in policy:
                    print(f"        {f}")
            else:
                print(f"ok    {origin}/robots.txt — crawler policy present, byte-identical to the commit")
        try:
            routing = verify_routing(origin)
        except Exception as exc:  # a fetch that does not complete is a failed release
            routing = [f"{type(exc).__name__}: {exc}"]
        if routing:
            failed += 1
            print(f"FAIL  {origin}/ routing")
            for f in routing:
                print(f"        {f}")
        else:
            print(f"ok    {origin}/ — routes by stored choice, then country; moved addresses answer 301")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
