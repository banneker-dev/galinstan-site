# Changelog

Keep a Changelog format. Site releases are date tagged: `site-YYYY.MM.N`.

## [site-2026.12.19] — Key insights restored (galinstan v1.183.0, D238)

- Spot's scoping feedback reverted at Antwain's word: FAYE's tab shows his 10 Dec lines (21 percent and $49.3 million closer, most when rates moved, closer at every bank tier); STELLA's lead drops its test period; the home proof line W3 drops its period; W2 and W8 drop their repeat-the-evidence clauses; W9 is removed.

## [site-2026.12.18] — the proof pages retired

- The proof sheets `/proof/faye` and `/proof/stella` and their Scoreboard links (W13) are removed: the website is for
  marketing (Antwain, 2026-12-11). Each old address answers 301 to its Scoreboard tab, and the sitemap no longer lists them.

## [site-2026.12.16] — FAYE's 2026 result; STELLA on the Scoreboard

### Changed
- `assets/ai-scoreboard.html` from galinstan `v1.181.0` (D232, Antwain 2026-12-11, approved in session as written):
  FAYE's tab leads with its 2026 result, 13.8 percent closer, and keeps 2023 to 2025, dated. STELLA has a tab for
  $50 to $100 billion banks, 26 percent closer to actual than carrying last quarter forward.
- `/scoreboard/stella` is served again, with its own link preview; its redirect to `/scoreboard` is gone.
- `tools/make_og.py`: a long AI name shrinks to fit the preview's width.

## [site-2026.12.15] — partners@galinstan.ai

Cowork's ask 204 (Round 290): galinstan.ai is now a mail domain of the Workspace, with SPF, DKIM and DMARC passing, so the
address Antwain set on 2026-09-22 "until a galinstan.ai address exists" moves to it.

### Changed
- `partners@galinstan.ai` replaces `partners@banneker.net` in the demo links, the footer contact, the privacy page's
  data controller line and both product brief PDFs. The same mailbox. Subjects and every other string are unchanged.

## [site-2026.12.14] — Nine website improvements

Antwain approved items 1 to 6 and 8 to 10 of `CODY_PROPOSAL_WEBSITE_TEN_IMPROVEMENTS_2026-12-10.md` on 2026-12-10, and
the new lines in session as written. Item 7 (an About page) was declined.

### Added
- The US and EU home pages: "Measured on data each AI never saw", FAYE, ELENA and CLARA results each linking to its
  Scoreboard tab. A test fails the build if the Scoreboard stops showing those figures (item 1).
- "Request a demo" on the Scoreboard pages, in the header and after each tab's method, and the site's G mark there (2).
- Each Scoreboard tab's link preview is its own chart and first finding, made by `tools/make_og.py` (8).
- On a phone the menu folds behind one Menu button and the hero is shorter, so the headline and first claim sit in the
  first screen (10).

### Changed
- "the bank own" reads "the bank's own" on every page, the Scoreboard's CLARA line included (3).
- The AI measurement page carries the Scoreboard's FAYE line in place of its exact dollar cost line (4).
- The Regulators page says where AI is used and how it is checked, and has its own footer line (5).
- The menu item is "AI Scoreboard" and the header reads "Galinstan" (6).
- Every page title names the site and the title labels are in sentence case (8).
- The Deposit pricing and AI measurement Questions ask what a buyer asks before a pilot; the four use pages no longer
  open by repeating the home headline (9).
- `assets/ai-scoreboard.html` regenerated from galinstan main plus banneker-dev/galinstan#252; both briefs reprinted.

## [site-2026.12.13] — Shorter Scoreboard chart titles

### Changed
- `assets/ai-scoreboard.html` from galinstan `v1.179.2` (D227): the FAYE, COLE, STELLA, FLORA and DANA chart titles
  drop "by held back quarter", "week" or "pack" (Antwain, 2026-12-10). The page also carries v1.179.1's FAYE tier line.

## [site-2026.12.12] — No "error" on the Scoreboard

### Changed
- `assets/ai-scoreboard.html` from galinstan `v1.179.0` (D227): FAYE's and FLORA's results are told as how much closer
  to actual each forecast landed; the chart axes and FAYE's method note say "distance from actual". FAYE's rising and
  falling rate lines are one. Lines approved by Antwain on 2026-12-10.
- `tests/test_guards.py`: no Scoreboard page carries "error" in its visible text.

## [site-2026.12.11] — Each Scoreboard tab: five highlights, one chart, a short method

`site-2026.12.10` was pushed in error on the commit before this merge and carries site-2026.12.9's content; this tag
releases the change.

### Changed
- `assets/ai-scoreboard.html` from galinstan `v1.176.0` (D223, D224): every tab is five highlights, one chart and a
  short method; the cards, the value box and "What to do next" are gone. CLARA, ELENA and GRACE charts show time by
  where it goes. The biggest error tables are dropped. Lines approved by Antwain on 2026-12-09.

## [site-2026.12.9] — GRACE's value against checking every answer by hand

### Changed
- `assets/ai-scoreboard.html` from galinstan `v1.175.0` (D222): GRACE's panel drops the citation present rule; its
  local and Claude Opus 5.5 cards carry unbacked answers caught, answers sent to the reviewer, hours for 240 answers
  and the saving at $55.40 an hour. Lines approved by Antwain on 2026-12-09.

## [site-2026.12.8] — CLARA's value against testing by hand

### Changed
- `assets/ai-scoreboard.html` from galinstan `v1.174.0` (D221): CLARA's panel drops the carry forward card; its local
  and Claude Opus 5.5 cards carry exceptions caught, occurrences sent back, days of fieldwork and the saving against
  testing by hand at an audit firm's $250 an hour. ELENA's lead drops "each". Lines approved by Antwain on 2026-12-09.

## [site-2026.12.7] — ELENA's value against answering by hand

### Changed
- `assets/ai-scoreboard.html` from galinstan `v1.173.0` (D220): ELENA's panel drops the keyword search card; its local
  and Claude Opus 5.5 cards carry right of 124, hours an exam file with a person's check, and the saving against
  answering by hand, with the assumptions under the cards. Lines approved by Antwain on 2026-12-09.

## [site-2026.12.6] — the Claude Opus 5.5 card on the AI Scoreboard

### Changed
- `assets/ai-scoreboard.html` from galinstan `v1.172.0` (D219): ELENA, GRACE and CLARA each show the same AI on Claude
  Opus 5.5 beside the local one, with the cost of each run and the note, five lines approved by Antwain on 2026-12-08.

## [site-2026.12.5] — search titles and the Regulators description

### Changed
- Spot's `CODY_ASK_SEO_TITLES_2026-12-04.md`, lines 1 to 3, approved by Antwain 2026-12-04, verbatim: the Scoreboard's
  title, FAYE's focus page title, and the Regulators page description. No other title or description changes.

## [site-2026.12.4] — Federal becomes Regulators

### Changed
- **The Federal tab and page are Regulators** (Spot's `CODY_ASK_REGULATORS_TAB_AND_PAGE_2026-12-04.md`, lines 1 to 5
  approved by Antwain 2026-12-04, published verbatim): the header entry reads Regulators on every page; the page moves to
  `/regulators`, with a 301 from `/federal`; its title is "Galinstan for Regulators"; its headline is "Evidence a
  supervisor can repeat."; and one new paragraph follows "We build for the work regulators actually buy". The other three
  paragraphs are unchanged. The analytics label `federal` is now `regulators`.
- A test fails the build if any page carries the label Federal or a link to `/federal`.

## [site-2026.12.3] — COLE's and STELLA's stale pages retired

### Removed
- **`/scoreboard/cole` and `/scoreboard/stella`** left the build in D211, but their galinstan 1.163.0 copies were still
  served. Each now redirects permanently to `/scoreboard` (Spot's `CODY_ASK_RETIRE_STALE_SCOREBOARD_PAGES_2026-12-04.md`,
  approved by Antwain 2026-12-04). Neither is in the sitemap or linked from any page. No copy changes.

## [site-2026.11.18] — ask 188's saving lines; website lines 1 to 3

### Changed
- **The AI Scoreboard** carries galinstan 1.163.0 (D210). FAYE, COLE and STELLA each state one saving, as Antwain
  approved it (Spot's `ASK_188_TAKEAWAYS_2026-11-30.md`). None of the eight ask 188 lines is published, and no bank count
  or region is named.
- **Deposit pricing** gains line 1: "The AI proposes the deposit rate. The calculation follows the rule. You approve the
  change."
- **AI measurement** gains lines 2 and 3 (Spot's Sync update 17), as written. Line 4, DANA's JPMorgan Chase example, has
  been live since site-2026.11.15.

## [site-2026.11.17] — DANA's JPMorgan Chase example only

### Changed
- **The AI Scoreboard** carries galinstan 1.161.0 (D208): DANA's Community and Regional examples are removed; JPMorgan
  Chase is the only example.

## [site-2026.11.16] — DANA's examples under the aligned tiers

### Changed
- **The AI Scoreboard** carries galinstan 1.160.0 (D207): beside JPMorgan Chase, DANA shows "Community, assume 50 packs a
  year. DANA saves $3,832 a year." and "Regional, assume 100 packs a year. DANA saves $7,664 a year."

## [site-2026.11.15] — DANA's value at JPMorgan Chase

### Changed
- **The AI Scoreboard** carries galinstan 1.159.0 (D206): DANA's example is Antwain's approved scenario, "At JPMorgan
  Chase, a Tier 1 GSIB, assume 1,000 packs a year, DANA saves $76,640 a year.", in place of 100 packs.

## [site-2026.11.14] — error charts and what the bank would have done, on the AI Scoreboard

### Changed
- **The AI Scoreboard** carries galinstan 1.158.0 (D205), per Spot's P-27 to P-31 at Antwain's direction, 30 Nov 2026:
  FAYE, COLE, STELLA and FLORA chart their error around a zero line, every panel ends on what the bank would have done
  with the AI's help, and DANA shows its time saved and the parametric basis for its value. FAYE's market rate is now
  the H.15 series. Proof cards and the home strip unchanged, no figure.
- **Treasury Suite**: "One ALCO bundle" is "one treasury package", headline and body (Spot's P-34). No other page had it.

### Removed
- **Federal**: the FedRAMP and TXRAMP status paragraph and "We work as a subcontractor to a prime." (Spot's P-32 and
  P-33, at Antwain's direction: these belong in proposals, not public copy). No replacement line. A test now fails if
  any page carries them again.

## [site-2026.11.13] — the Scoreboard's buyer view, FAYE against holding last month's rate

### Changed
- **The AI Scoreboard** carries galinstan 1.157.0 (D204), on Antwain's "release and publish", 30 Nov 2026: each panel
  opens with its headline result, the framing line, one chart and the largest miss. FAYE is refitted each quarter and
  set against holding last month's rate, on a history whose market rate follows the actual federal funds path (interim,
  until the H.15 series is filed). The proof cards and the home strip still carry no figure.

## [site-2026.11.12] — the AI Scoreboard public at /scoreboard

### Added
- **The AI Scoreboard as a public page** (Spot's `CODY_ASK_SCOREBOARD_PUBLIC_LAYOUT_SEO_2026-11-30.md`, approved by
  Antwain; built on his "build and publish", 30 Nov 2026): /scoreboard, FAYE on load, and one address per AI with
  results, /scoreboard/faye to /scoreboard/clara, each opening on its AI, with its own title, description, canonical,
  social tags and BreadcrumbList. Each focus links its use page and the Treasury Suite hub. SASHA has no results, so no
  address (Antwain, 29 Nov 2026). Still the product's page: nothing fetched, no script, `no-transform` at the edge.
- **Meet our AI** as the fourth header entry on every page, after US banks, EU banks and Federal.
- **An AI card on each Phase 1 use page**, below the headline: intraday liquidity and deposit pricing to FAYE, interest
  rate risk to COLE, regulatory reporting to DANA, AI measurement to GRACE with "See the measurement in practice" and
  the Scoreboard. Purpose line and link only: no figure, per Spot's correction of 30 Nov 2026.
- **"See how our AI performs"** at the foot of the intraday liquidity, audit evidence and deployment pages, US and EU.
- **Questions** on AI measurement and deposit pricing, each answered by the page's own approved paragraph; FAQPage
  structured data on AI measurement.

### Changed
- **Titles verbatim from the ask**: the US landing, Treasury Suite, deposit pricing, interest rate risk, regulatory
  reporting and AI measurement take their headlines as titles.
- The Federal page links "enterprise AI model management" to the Scoreboard. /demo/ai-scoreboard answers 301 to
  /scoreboard.

### Held
- The home proof strip and any FAYE figure (Spot's correction: the formula baseline is closer on the Scoreboard's own
  run). The FAYE focus title and the Scoreboard title from the ask, which name a static model and a cloud model the page
  does not show; labels stand in until Spot revises them.

## [site-2026.11.7] — Open Graph and structured data on every page

### Added
- **Open Graph and summary card tags on every page the sitemap declares** (item 6a of Antwain's approved order,
  28 Nov 2026): the page's own approved title and meta description, the wordmark, its canonical address and the hero
  image the site already serves. No new string.
- **The Organization and SoftwareApplication structured data on every page**, not only the two landings: one graph,
  Banneker as its own node and Galinstan pointing at it, each page's approved description. The sitemap already declared
  /federal and the EU feature pages; submitting it in Search Console is an account step, not a build.

## [site-2026.11.6] — plain language

### Changed
- **Eight replacements, verbatim** (Antwain, 2026-11-28, `CODY_SYNC_UPDATE_13`): "deterministic" becomes "rules-based"
  or "follows the rule" on /federal (headline and first paragraph), the US landing, the Treasury Suite page and both
  audit evidence pages; the Federal headline reads "Evidence a supervisor can repeat"; "We keep the firewall" becomes
  "We keep the two separate"; "versioned" and "backtested" on the interest rate risk and Treasury Suite pages become
  "each version recorded" and "tested against the bank own history". A test now fails if any page uses
  "deterministic", "backtested", "stochastic", "falsification" or "quantization".

## [site-2026.11.5] — the remaining disclaimers removed

### Changed
- **Removed, with nothing in their place** (Antwain, 2026-11-28; `CODY_SYNC_UPDATE_10`, `11` and `12`): "labelled not
  yet calibrated" from the AI measurement page; ", in development" from the deposit pricing, interest rate risk,
  regulatory reporting and EU intraday liquidity pages; "We hold no FedRAMP authorization today, and no agency has
  granted an ATO." and "We do not claim a prime award, and we do not name a prime partner on this page." from /federal.
  A test now fails if any removed disclaimer returns on any page.

## [site-2026.11.4] — the illustration label removed

### Changed
- **"Illustration, not a client result." is removed from the US landing's $4.2 billion paragraph** (Antwain,
  2026-11-28: "remove the disclaimer you added"). The paragraph is otherwise as approved. The live check now reads
  the paragraph's first words.

## [site-2026.11.3] — labels for the audience links and every link between pages

### Added
- **Measurement labels for ask 187** (Cowork's Round 274; Antwain, 2026-11-28, "proceed with Google Analytics
  updates"): the three audience entries carry `audience-us`, `audience-eu`, `audience-federal` with `audience_click`;
  every card, inline link and footer link to another page carries `to-<destination's label>` with `page_link_click`,
  `destination_page`, `source_page` and `placement`. Inert attributes: nothing sends, stores or fetches. Table in
  `docs/ANALYTICS_LABELS.md`. No copy changed.

## [site-2026.11.2] — the EU feature pages, footer A, and the examiners' headline

### Changed
- **The three EU feature pages carry Spot's approved copy, verbatim** (`CODY_ASK_WEBSITE_EU_FEATURE_PAGES_2026-11-28.md`;
  Antwain, 2026-11-28), on the same renderer as the other eleven pages, with plain titles and the links the copy asks for.
- **Footer A on every page with the footer:** "Find the yield your liquidity is leaving behind." (Antwain, 2026-11-28,
  `CODY_SYNC_UPDATE_6_2026-11-28.md`).
- **The audit evidence headline, US and EU:** "Hand the examiners a self-service pack that meets all of their needs."
  (Antwain, 2026-11-28, `CODY_SYNC_UPDATE_7_2026-11-28.md`).

## [site-2026.11.1] — the 28 November copy: eleven pages, and Galinstan Federal

### Changed
- **Eleven pages carry Spot's Hormozi copy, verbatim** (`CODY_ASK_WEBSITE_HORMOZI_2026-11-28.md`; Antwain, 2026-11-28,
  "Approve Hormozi website copy, send to Cody"): the US and EU landings, the three US feature pages, and six new pages.
  The approved pilot sentence is the landings' headline and appears on the seven pages the ask names. The $4.2 billion
  paragraph is labelled "Illustration, not a client result." The EU feature pages keep their copy.
- **The AI measurement page names a title, not a person** (Antwain, 2026-11-28: "I want a sentence with a job title, not
  a name"): "Our Trustworthy AI Advisor leads validation, independent of the team that builds the product."
- **Every page lists the three audiences, US banks, EU banks, Federal, in that order**; the region switcher stays.
- **Titles** for the eleven pages are plain labels; the EU landing's no longer leads with "Air-Gapped".

### Added
- `/federal`, `/us-banks/treasury-suite`, `/us-banks/interest-rate-risk`, `/us-banks/deposit-pricing`,
  `/us-banks/ai-measurement`, `/us-banks/regulatory-reporting`, each with its measurement label and its live check.

## [site-2026.10.10] — the privacy page's analytics and cookies paragraph

### Changed
- **`/privacy`:** the "Analytics." paragraph replaced by "Analytics and cookies.", in the wording Antwain approved
  (Cowork's ask 202, addendum, 10:50 ET). It should have shipped with `site-2026.10.9`; the addendum landed after that
  build began. Nothing else on the page changes.

## [site-2026.10.9] — two funnels, the region served first

### Changed
- **Two self-contained funnels** (Cowork's ask 202; Antwain, 2026-10-30). `/us-banks` is now the US landing page, and each
  funnel has its own landing, feature pages and deployment page, linking only to itself.
- **The root serves no page.** `functions/index.js` answers 302 to a funnel: the visitor's stored choice, then the country
  at the edge (EEA, UK and Switzerland to the EU funnel, every other country to the US funnel). An explicit address is
  never redirected away.
- **EU addresses moved under `/eu-banks`**, with a 301 from each old address and its `.html` form.
- **Repeated paragraphs reduced to one page per funnel;** the US intraday page's "connect to nothing" paragraph deleted.
- **Labels revised:** `docs/ANALYTICS_LABELS.md`.

### Added
- **`/us-banks/deployment`**, the US deployment page, in Antwain's authorised wording.
- **One link at the right of the header to the other funnel.** A click sets `region`, a first-party cookie holding `us` or
  `eu` for one year; nothing else sets it.
- **`hreflang` between the two landings**, and the live check now tests the root's routing and the 301s.

### Removed
- The universal home page, both doors, the root banner and its time zone logic, the two-tab switcher, and the
  `localStorage` choice.

## [site-2026.10.8] — asset labels for measurement

### Added
- **A label on every measurable asset** (Spot's ask of 2026-10-30, Cody defines the labels, Cowork applies the tags):
  each page's `<body>`, the home page's doors, the switcher, the banner's click and dismiss, and both demo-request
  links, each with its event name and parameters. The banner's view is a `galinstan:asset` event on `document`. The
  labels send, store and fetch nothing; no tag, measurement ID or cookie is added. `docs/ANALYTICS_LABELS.md` is the
  table.

## [site-2026.10.7] — a universal home page, with a US track and an EU track

Draft v2 as Antwain approved it on 2026-10-30, with "most efficient" for "cheapest" in the headline, and the US
intraday figures he asked for until the real figures replace them.

### Added
- **A universal home page at `/`** from Spot's US copy draft v2 (2026-10-30): the speed and value argument, then a
  door to each track. The draft's em dashes are parentheses and colons (RULES.md D2); otherwise its words.
- **The US track:** `/us-banks`, `/us-banks/intraday-liquidity` and `/us-banks/audit-evidence`. Sentences the EU pages
  already carry in the same words keep their approved lines.
- **A "US banks | EU banks" switcher in every page's header**, linking to the same page in the other track where one
  exists. A click stores the choice in this browser only (`galinstan-region`), and only the root consults it.
- **A banner on the root only**, when nothing is stored or dismissed and the browser's own time zone is in the
  Americas: "Looking for the US bank version?", a link and a dismiss. No address, location or third party is read.

### Changed
- **The home page as it stood moves to `/eu-banks`, unchanged**, with the product brief's link. The EU feature pages
  keep their addresses; Deployment stays shared. The structured data stays on `/`.
- A placeholder's marker uses a colon, not a dash, and the prose guard accepts a placeholder's own marker.

## [site-2026.10.6] — the demo's masthead, the evidence voice, and the brief in audit paper

### Changed
- Antwain's answers of 2026-10-22 to the theme fix's open questions: light only; update the brief; give the mono
  voice its place; bring the demo's masthead over; keep the glass image.
- **Masthead as the demo's:** a ringed G (drawn by the stylesheet, hidden from screen readers) and "Galinstan
  Liquidity", the product line in teal. `wordmark-product` ("Liquidity") is a new label in the register; the
  `wordmark` string and the structured data are unchanged. The 404 page and the brief's cover carry it too.
- **The evidence voice:** the cross-reference after each role on the home page is set in IBM Plex Mono in teal, as
  the demo sets its evidence links. `ibm-plex-mono-400.woff2` is the demo's own file, served from this site.
- **The brief in audit paper:** Source Serif 4 for text and headings, IBM Plex Mono for the edition line and page
  numbers, the demo's ink, muted and hairline colours, the masthead on the cover. The fonts are inlined, so
  printing still fetches nothing. Still four pages; no string changed. Reprinted with Chrome 155.

## [site-2026.10.5] — the demo's audit-paper theme

### Changed
- **Every page now wears the demo's audit-paper theme** (Antwain, 2026-10-22, on Spot's ask
  `CODY_ASK_GALINSTAN_AI_THEME_FIX_2026-10-22.md`): the demo's tokens (paper `#f6f4ee`, card `#fffdf8`, hairline
  `#e2dbc9`, ink `#1e1a13`, muted `#7c7361`, teal `#0e7c6b`/`#0a5a4e`), radii at 8px, a masthead with a 4px ink
  rule and text tabs in place of the blurred sticky bar, and the demo's three voices: Source Serif 4 for the
  wordmark and headings, the system sans for body text, IBM Plex Mono kept for the placeholder marker. Request a
  demo is a bordered teal button, not a black pill. No dark variant: the demo has none.
- `source-serif-4-600.woff2` is the demo's own file, served from this site; its licence is in `assets/fonts`.
- Only `<style>` changed in every page; no string, link, address or page structure changed. The brief PDF is
  unchanged.

## [site-2026.10.4] — a new hero image

### Changed
- **The hero image** is Antwain's new one (supplied 2026-10-22): stacked glass panes lit along their edges over a
  faint grid. `hero-2000.webp` is his file byte for byte (67 KB); `hero-800.jpg` is made from it for phones (37 KB).
  `hero-1408.jpg` is gone from the allowlist. The frame now holds the image's right side, where the panes are, so the
  phone's 4:3 crop keeps them; `sizes` says the phone draws it at 1.75 times the frame's width, so a 2x phone gets the
  2000. No string is new or changed.

## [site-2026.10.3] — the intraday line on the home page

### Changed
- **The intraday line on the home page** (Cowork's ask 175.4; Antwain, 2026-10-08: "1 and 2 approved", on the
  recommendation to promote the approved string as it stands, `CURRENT_STATE_REPO.md` Round 114). `il-body-1`,
  approved 2026-09-28, now also follows `body-2` on the home page: "Intraday tools show the position. Galinstan is
  built to choose it, beside the systems a bank already runs." No string is new or changed; `/intraday-liquidity`
  is unchanged.
- The site's copy of the struck statements list brought to nine (S8 and S9, `galinstan-site#31`), matching the Drive.
  No page carries either.

## [site-2026.10.2] — the brief's edition line, and its stress paragraph in the house voice

### Changed
- **The brief's edition line** (Cowork's ask 160; approved by Antwain 2026-10-03, "A approved", `CURRENT_STATE.md`
  Decided, "The product brief's edition line (Round 148)"): `brief-edition` reads "Product brief · release v1.120.0 ·
  October 2026", for "release v1.6.0 · September 2026". The brief's two figures re-checked on `v1.120.0`, seed 7:
  993 of 1,000 scenarios below the floor without stress, 18 with. Neither moved.
- **`brief-p-stress` in the house voice** (`RULES.md` D17; Cowork's ask 159; approved by Antwain 2026-10-03,
  `HOUSE_VOICE_REVIEW_2026-10-03.md` row 2.4, `CURRENT_STATE.md` Decided, "Scenario rows in the house voice, second
  batch (Round 144)"): "...not only on the reporting date. The difference matters. On a demonstration book calibrated to
  published disclosures, the cheapest allocation found on a calm day fell below the floor in 993 of 1,000 scenarios.
  The allocation Galinstan proposed fell below it in 18."
- The PDF is reprinted and its lock updated; still four pages.
- The site's copy of the struck statements list brought to seven (S7, "byte for byte"), matching the Drive. No page
  carries it.

## [site-2026.10.1] — "works completely offline", by reader

### Changed
- **The offline phrase, by reader** (Cowork's ask 141; approved by Antwain 2026-10-02, "these alternatives are approved,
  let's choose based on our target audience", `CURRENT_STATE.md` Decided, "Plain phrases for offline"). "Makes no
  outbound connection" is gone from every page and the brief:
  - `body-2` (home): "...and the software works completely offline."
  - `meta-description` (home): "...inside the institution's own hardware boundary. It works completely offline."
  - `roles-security` (home, CISO and infrastructure): "...and never connects to the internet."
  - `dep-body-1` (`/deployment`): "The software never connects to the internet: not for licensing, not for telemetry,
    not for model weights, not for updates."
  - `brief-p-perimeter` (the product brief, how it installs): "...and it never connects to the internet." The PDF is
    reprinted and its lock updated; still four pages.

### Added
- **Guard: no method terms** (`RULES.md` D14, approved by Antwain 2026-10-02; Cowork's ask 142). It reads the list
  both lanes share, `00_Start_Here/METHOD_TERMS.md`, through a copy at `docs/METHOD_TERMS.md` that must match it wherever
  the Drive is mounted, and fails on any method term in the copy register or on any page. Read as the struck statements
  are, with Cowork's quotation rule. Its own commit (`RULES.md` r32). The site carries none of the ten today, so nothing
  served changes.
- **Guard: no struck statements** (`RULES.md` D12, approved by Antwain 2026-09-30). It reads the one list both lanes
  share, `00_Start_Here/STRUCK_STATEMENTS.md` in the Galinstan Drive, through a copy at `docs/STRUCK_STATEMENTS.md` that
  must match it wherever the Drive is mounted. It fails on any of Antwain's struck statements in the copy register, on
  any page, or in the brief's source. A match directly beside a quotation mark is a record of the strike, as in
  Cowork's own check. Its own commit (`RULES.md` r32). Nothing served changes, and the site carries none of the six
  today, so this is no release on its own.

## [site-2026.09.22] — who does what

### Added
- **`dep-body-6`** on `/deployment`, after `dep-body-5`: "**Who does what.** We follow a shared responsibility
  model, as cloud providers do. ...", approved by Antwain 2026-09-29 with `/deployment` as its page
  (`SITE_COPY_STAGE2.md`, "Approved 2026-09-29"; Cowork's ask 96).
- **`brief-p-responsibility`** in the product brief, approved by Antwain 2026-09-29. It follows the list under
  "What Galinstan does not do": the list says what is left to the institution, the paragraph says who is
  responsible for what. No new heading, so no new string. The PDF is reprinted and its lock updated; it is
  still four pages, and the brief's edition line is unchanged.

## [site-2026.09.21] — the audit evidence page names what Module 2 reads

### Changed
- **`ae-body-3`** reads "... control testing and gap analysis against DORA and its technical standards, ...",
  approved by Antwain 2026-09-29 (option A of Cowork's open decision 25; their ask 92). The EBA outsourcing
  guidelines are being repealed by guidelines for non-ICT services, and nothing in the product reads them, so
  the page no longer names them. No other served string named them.

## [site-2026.09.20] — the committee that buys it

### Added
- **The role block on the home page**, between `body-2` and `body-3`: `roles-h2` and four lines, one for
  each seat on the buying committee, approved by Antwain 2026-09-28 (`SITE_COPY_STAGE1.md`, "Proposed
  2026-09-28"; Cowork's ask 77). The page name ending each line is a nav label and renders as a link to
  that page; a line that names no page fails the build. `meta-description` is unchanged: its revision is
  not approved.

### Changed
- **`il-body-1`** reads "Intraday tools show the position. Galinstan is built to choose it, beside the
  systems a bank already runs.", approved by Antwain 2026-09-28 (`SITE_COPY_STAGE2.md`, "Shortened
  2026-09-28"; Cowork's ask 87). It replaces the whole string.

## [site-2026.09.19] — the product brief addresses banks

### Changed
- **`brief-p-summary-1`** opens "Galinstan is software for banks", previously "software for
  European banks", approved by Antwain 2026-09-26 with the US and EU audience. The PDF is
  reprinted and its lock updated.
- `_brief` takes an approval date, so a revised brief string records its own.

## [site-2026.09.18] — the site addresses US and EU banks

### Changed
- **Four strings revised for a US and EU audience**, approved by Antwain 2026-09-26 (option C in
  `SITE_COPY_STAGE1.md`, "Proposed 2026-09-26"): `headline` ("Air-gapped liquidity optimization and
  audit software for banks. The analysis runs inside your perimeter, not ours."), `body-1` (banks bound
  by a liquidity coverage requirement, including EU and EEA institutions in scope of DORA),
  `il-meta-description` ("a bank") and `meta-title`, "Galinstan: Air-Gapped Liquidity Optimization And
  Audit Software For Banks", in title case as every page title, his choice the same day.
- Figures that describe European banks, such as the Pillar 3 range in `il-body-3`, are unchanged.

## [site-2026.09.17] — titles in title case

### Changed
- **Every page title capitalizes each word**, approved by Antwain 2026-09-25 ("website titles
  should have each word capitalized, not random lowercase words"; the table of new wording
  approved as shown). `meta-title`, `il-meta-title`, `ae-meta-title`, `dep-meta-title`,
  `notfound-meta-title`; `privacy-meta-title` was already one capitalized word.
- **The product brief's title** follows: `brief-meta-title` and `brief-title` read "How
  Galinstan Works" (Antwain, same day). The PDF is reprinted and its lock updated.
- Page headings are sentences and are unchanged.

### Fixed
- The test that proves a brief string changed without reprinting is caught replaced a
  hardcoded copy of the old title, so after this change it replaced nothing and caught
  nothing. It now takes the title from the register.

## [site-2026.09.16] — layout, after a review of lusion.co

No string changes. Every word a visitor reads is the same approved string in the same
register; what changes is how the pages are laid out. Nothing is fetched from anywhere but
galinstan.ai: the additions are CSS and one photograph served from the site itself.

### Added
- **A header that stays at the top while scrolling**, with the wordmark, the nav and a
  `Request a demo` button (`cta-demo`, to the approved `cta-demo-target` with its subject).
- **The three stage 2 pages as cards on the home page.** Titles only, which are the nav
  labels; a line under each would be new copy.
- **The product brief as a panel** on `/`, `/audit-evidence` and `/deployment`, in place of
  a text link. Same string, same address.
- **A hero photograph on the home page**, liquid metal on a machined cube. Served from this
  site as two allowlisted files (`hero-800.jpg`, `hero-1408.jpg`, 44 KB and 120 KB), so it
  adds no third party. `alt=""`: a description read aloud would be copy, and none is approved.
- **Section marks**: a hairline with crosses, drawn by the stylesheet.
- **Motion, all of it CSS and all of it off under `prefers-reduced-motion`**: the browser's
  own cross-fade between pages (`@view-transition`), with the header held still across it,
  and cards and panels rising in as they scroll into view where `animation-timeline` is
  supported.

### Changed
- The `h1` is set in the system sans at a size that scales with the viewport, up to 3.5rem.
  Body text stays serif at the 34rem measure; the page container widens to 64rem around it.

## [site-2026.09.15] — AI may learn about Galinstan, and knows it is software

### Changed
- **`robots.txt` allows training: `ai-train=yes`.** `RULES.md` r11 revised by Antwain on
  2026-09-25: search, live AI answers and training are all allowed, because the site
  carries no IP. Cloudflare's AI bot policy for Training is set to Allow to match.

### Added
- **Structured data on the home page**, approved by Antwain 2026-09-25: a JSON-LD
  SoftwareApplication naming Galinstan, its address, its approved description and its
  publisher, Banneker. "Galinstan" is also a gallium alloy; this tells search and AI answers
  which one the site is. New approved string `ld-publisher`.
- **Guard change, in its own commit:** URLs inside JSON-LD are names, not fetches, so
  schema.org and banneker.net pass there and only there. Four tests. Suite is 65.

## [site-2026.09.14] — the product brief, at /galinstan-brief.pdf

### Added
- **The product brief**, a four-page PDF at `/galinstan-brief.pdf`, approved by Antwain
  2026-09-25 in full. It says what Galinstan does and why, with its published sources, and
  deliberately stops short of the method: "whitepaper" is reserved for the document shared
  under NDA, and the brief does not offer it. Every word is a `brief-` string in
  `src/page_copy.py`.
- Linked from `/`, `/audit-evidence` and `/deployment` as "How Galinstan works: product
  brief (PDF)", and declared in `sitemap.xml`.
- Its contact link carries its own subject, "Galinstan enquiry via the product brief",
  because Cloudflare Web Analytics cannot count a PDF download.
- `tools/make_brief.py` prints the brief's source with a local Chrome and records both
  hashes in `assets/galinstan-brief.lock.json`. The build keeps no dependencies; the PDF is
  committed.
- **Guard: the brief matches its source.** Fails if the strings, the template or the PDF
  change without the others, if the PDF carries an author field (`RULES.md` D5), or if it
  links anywhere but the approved contact. Eight tests. Suite is 61.
- **The live verifier checks the served PDF's bytes** against the lock, and that it is
  served as `application/pdf`.

## [site-2026.09.13] — every string a visitor reads comes from the register

No served byte changes. The pages are identical; what changes is where their strings
live, and therefore whether one can reach a visitor without being approved.

### Added
- **Guard: page prose comes from the register**, approved by Antwain 2026-09-25. Every text
  node in every built page, plus the description a search result shows, must be contained in
  an approved string in `src/page_copy.py`.
- Containment rather than equality, because a `**lead-in**` renders as two text nodes around
  a `<strong>`, so a node is legitimately a fragment of the string that produced it.
- `style` and `script` contents are not prose. Attributes other than the description are
  addresses and markup.
- Five tests, and the runner was broken on a real built page to confirm a non-zero exit.
  Suite is 53.

### Changed
- **Six strings of page prose moved into the register**, all wording unchanged and live since
  `site-2026.09.1`. The `/privacy` labels "Data controller." and "Analytics." fold into their
  approved strings, the convention every stage 2 body line already follows. The privacy `h1`
  reads `privacy-meta-title`. New strings: `privacy-contact-label`, `notfound-h1`,
  `notfound-link`.
- The guard found six. Reading the renderers by eye had found two, which is the argument for
  having it rather than a habit.

### Why this is a release and not housekeeping
- `publishable()` only looks at register strings, so prose outside the register could be
  reworded and go live with no approval gate at all. That was the actual hole. The dash was
  the symptom that revealed it.

## [site-2026.09.12] — D2 asserted over the response

### Added
- **The live verifier checks `RULES.md` D2 on every page it fetches**, approved by Antwain
  2026-09-25. The build guard from `site-2026.09.10` checks the register and the assembled
  pages; this checks what a visitor is actually served.
- The reason is specific rather than theoretical. Cloudflare's Email Address Obfuscation
  rewrote the approved contact address on the first production release, which is why
  `FORBIDDEN_MARKERS` exists. A guard that cannot see the edge cannot speak for the edge.
- Confirmed in both directions against the real production response: clean as served, and
  failing when a dash is put back into the fetched body.

## [site-2026.09.11] — the last two strings into the copy register

Both titles render exactly as they did in `site-2026.09.9`; what changes is where they
come from. One served byte does move: `/privacy` takes `lastmod` `2026-09-25` instead of
`2026-09-22`, because the page now renders a register string approved today. That is
correct rather than incidental, since its title did change today.

### Changed
- **`/privacy` and `/404` titles move into `src/page_copy.py`** as `privacy-meta-title`
  and `notfound-meta-title`, approved by Antwain 2026-09-25. They were hardcoded in
  `build.py`, and being outside the register is how they kept an em dash through every
  copy review. Nothing a visitor sees is now outside the register except the `/404`
  body, which is noted below.
- **Three approvals recorded** (Antwain, 2026-09-25): the `headline`, which closes
  rejected row `r01`, and both mail subjects, which closes `r12`. All three went live in
  `site-2026.09.8` carrying wording he had not yet signed off.

### Known gap
- The `/404` heading and its link text are still hardcoded prose. The dash guard's
  served-page pass covers them for D2, but they are not register strings.

## [site-2026.09.10] — a guard for D2

### Added
- **Guard: no dashes as punctuation**, approved by Antwain 2026-09-25. Enforces `RULES.md` D2,
  which has been a binding row since 2026-09-24 and was broken on the live site for two days
  because nothing checked it.
- Two passes. The copy register, every string's text and mail subject, for em dash, en dash and
  a hyphen with a space on either side. Then the served pages, for em and en dashes only,
  because a spaced hyphen is legitimate in the CSS this build inlines.
- The second pass is the one that matters: the `/privacy` and `/404` titles were not register
  strings, which is how they kept their dashes through every copy review.
- Hyphenated compounds are untouched. air-gapped, on-premise and high-quality are spelling,
  which is the other half of D2.
- Five tests, both directions, and the runner was broken on a real built page to confirm it
  exits non-zero rather than warning. Suite is 48.

## [site-2026.09.9] — two page titles

### Changed
- **`/privacy` is titled "Privacy"** and **`/404` is titled "Not found"** (Antwain, 2026-09-25).
  Neither repeats the product name: the wordmark is already on the page, and a tab that says
  the product twice says it once too often. Both were "Galinstan: …" for one release.
- Still hardcoded in `build.py` rather than held in `src/page_copy.py`. Moving them into the
  register is open, because anything a visitor sees belongs there.

## [site-2026.09.8] — dashes out, reperformance off the pages, claims guard deleted

### Changed
- **No dashes in client-facing copy** (Antwain, 2026-09-23, restated 2026-09-25). Ten strings
  revised so the dash used as punctuation is gone: `headline`, `meta-title`, `dep-body-1`,
  `dep-body-5`, `il-meta-title`, `il-sub`, `il-body-2`, `ae-meta-title`, `ae-h1`, `ae-sub`.
  Both mail subjects lose theirs, so an enquiry now arrives as "Galinstan enquiry via
  galinstan.ai" and a demo request as "Galinstan demo request".
- **Two page titles** that were never in the register, `/privacy` and `/404`, now follow the
  same colon pattern as the approved titles. Cody's wording, not an approved string.
- The live verifier's expected fragments for `/audit-evidence` and `/deployment` follow the
  revised text.
- Hyphenated compounds are untouched: air-gapped, high-quality and on-premise are spelling.

### Removed
- **`il-body-5`, `il-body-6` and `ae-body-1`** (Antwain, 2026-09-23): reperformance is
  demonstrated, not marketed. It is the moment in a demo where a reviewer repeats a run, and
  a page that claims it spends that moment. `ae-body-2` and `ae-body-3` stand.

### Removed
- **Guard: no forbidden claims**, and everything behind it. The word list ("compliant" in
  any form, "certified", "guarantee", "audit-ready", the licensor names, "demo", "quantum"
  and the two price patterns), the legal-name exemption, the demo-route exemption and the
  placeholder stripper that served only this guard. Four tests go with it, so the suite is
  43 rather than 47.
- Deleted on Antwain's instruction of 2026-09-25, restated 2026-09-25 (ask 66). Its own
  commit, which is what `RULES.md` r32 asks of a guard change: on purpose, not to make a
  build pass. Nothing served changes, so this carries no site release on its own.
- **The publication gate stays.** Every string a visitor sees still has to be APPROVED in
  `src/page_copy.py`, and a production deploy still refuses to run while one is not.

## [site-2026.09.7] — the disclaimer off the footer

Antwain's copy decisions of 2026-09-25, the first two parts of ask 66 in
`00_Start_Here/CURRENT_STATE.md`. The third part of that ask is not in this release.

### Changed
- **`foot-claim`** loses its first sentence, "We do not certify that any institution meets a
  regulatory obligation." The string is now "Galinstan is built to run inside your perimeter
  and produce evidence." A footer carries a tagline, the entity and the legal links.

### Removed
- **`ae-body-4`.** `/audit-evidence` ends at `ae-body-3` and its "Request a demo" link.

## [site-2026.09.6] — two sentences out of `/deployment`

### Changed
- **`dep-body-2`** drops the sentence on sizing against named machines, measuring on the
  machine and publishing the specification. None of it exists before Gate B.
- **`dep-body-3`** drops the sentences on how supervisory guidance treats a licence with
  support and on the register entry. "None of your data reaches us" now begins its
  sentence, and that capital is the only change beyond the cut.
- Both are Antwain's revisions of 2026-09-22.

## [site-2026.09.5] — stage 2, the demo route, and partners@

Three pages, a nav and a footer line (ask 54), and the demo route and address change
(ask 47), on Antwain's approvals of 2026-09-22. Stage 2 was to be coined at G3; his
approval supersedes that.

### Added
- **`/intraday-liquidity`, `/audit-evidence`, `/deployment`**, in that nav order, each with
  its "Request a demo" link and the `foot-claim` line. The 34 strings are parsed from
  `SITE_COPY_STAGE2.md` §2 rather than retyped.
- **"Request a demo"** on the front page, a mail link to `partners@banneker.net` with the
  subject "Galinstan — demo request". No form; the privacy notice does not change.
- **Guard: mail targets carry their subjects** (Round 9, ask 47). Every approved mail
  target must be served with its subject, and every served `mailto:` must be approved.
  The live verifier makes the same assertion over the response.
- The live verifier takes an origin and checks **every declared address**; the deploy
  passes the origin, so a page added to the sitemap is verified without editing the
  workflow.

### Changed
- **`partners@banneker.net` replaces `antwain@banneker.net`** in `contact` and
  `privacy-controller` — an alias onto the same monitored mailbox, which delivered a test
  message on 2026-09-22 (A10). The contact subject, the site's source attribution, is
  unchanged.
- `body-1` and `meta-description` take the "Galinstan is built to…" tense.
- **The claims guard lets the approved demo route through, and nothing else** — in its own
  commit. "Request a demo" invites a request; any other use of the word still fails.
- Pages, canonicals and required metadata are derived from the allowlist and the sitemap.

## [site-2026.09.4] — one address per page, and a crawler policy

Everything a crawler is told, in one release, so the property presents one new state
rather than three.

### Fixed
- **The sitemap declares `/privacy`, not `/privacy.html`.** Cloudflare Pages serves the
  file at `/privacy` and permanently redirects the `.html` form to it, so the one URL the
  site explicitly declared was the one URL that could not be indexed, and the page that
  was indexed had never been declared.
- **The privacy page's canonical is self-referencing.** It named `/privacy.html` while
  being served at `/privacy`; a canonical that redirects elsewhere is one a crawler
  discards in favour of its own choice.
- **The footer links to `/privacy`**, so no visitor takes a redirect hop.
- **`tools/verify_live.py` no longer follows redirects.** `urlopen` followed the 308 in
  silence, landed on the served page, found the approved string and reported success —
  correct about the bytes and wrong about the address, which is the one thing the sitemap
  needed it to check. A 3xx on a declared address is now a failed release.

### Added
- **The crawler policy is a committed file.** `robots.txt` carries
  `Content-Signal: search=yes, ai-input=yes, ai-train=no` inside the `User-agent: *`
  group, expressing decision 13 — present, not trained on. Content signals are advisory,
  so Cloudflare's AI Crawl Control blocks the training category as well; the managed
  `robots.txt` stays off so the policy has one home.
- **Two guards.** *declared addresses agree* fails when a canonical, a sitemap entry or an
  internal link names an address the build does not declare. *crawler policy* fails when
  the signal is missing from `robots.txt`, or sits outside the group it applies to.
- **The live verifier checks the policy in the response**, not just in the repository: the
  signal must be present, and the served file must match the committed one. A file that is
  right in the repository says nothing about what a crawler was handed — the edge prepends
  to this file if either of two Cloudflare features is on.
- Nine tests, each new guard exercised in both directions.

## [site-2026.09.3] — the stage 1 holding page

The first release of `galinstan.ai`. Five files, no dependencies, every string approved.

Two tags were cut before this one and both failed the same step, for different reasons.
Both failed closed; nothing was published either time, and both tags stay in place, because
a release that did not happen is part of the record.

- **`site-2026.09.1`** — the check grepped `git verify-tag --raw` for `GOODSIG`, a GPG
  status token an SSH signature never emits. It could not have passed on any tag this
  project will ever cut.
- **`site-2026.09.2`** — the check was correct and the tag was not there to read.
  `actions/checkout` passes `--no-tags` even at `fetch-depth: 0`, so the annotated tag
  object never reached the runner and a fetch problem was reported as a signing one.

The step now distinguishes three states — object missing, lightweight tag, annotated tag —
so a checkout problem can never again be read as an unsigned tag, and it fetches the tag
explicitly rather than trusting an action default that has already changed once. The whole
block was run against a clone made with `--no-tags`, which is the condition the runner is
actually in.

## [Unreleased]

### Added
- The stage 1 holding page, built from the copy register in `src/page_copy.py`.
- `build.py`: assembles `public/` from an allowlist; `--check` fails on a stale tree.
- Guards that fail the build: no external references, no forbidden claims, required
  metadata, and a production-only publication gate.
- 19 standard-library tests, each guard exercised in both directions.
- CI on every branch; preview deploys on `main`, `feat/**`, `fix/**`, `chore/**`;
  production deploy on a `site-*` tag, gated on the production guards.
- `robots.txt` and `sitemap.xml`, owned from the first release rather than the 54th.

### Changed — 2026-09-21
- **All twelve strings approved** and promoted in the register, with the dates recorded.
  `body-2` no longer claims there is no register entry to add: a licence sold with ongoing
  support can itself be an ICT service under DORA. `body-3` no longer claims discovery is
  under way. The entity is Banneker, a sole proprietorship.
- The contact address renders as a mail link with the approved subject pre-filled, which is
  the whole of the site's source attribution at stage 1.
- **Analytics: Cloudflare Web Analytics.** Its beacon is injected at the edge, so the
  build-time guard cannot see it. The rule was scoped rather than waived, and
  `tools/verify_live.py` now checks the live response instead. See `docs/ANALYTICS.md`.
- **A release tag deploys to `production`, not `main`.** Previously a tag and a push to
  `main` landed on the same Cloudflare branch, so with `main` as the production branch an
  ordinary push would have reached the live domain without passing the production guards.
- **Release tags must carry a valid SSH signature** from a key in `.github/allowed_signers`.
  The file is a placeholder and fails the release deliberately until the key exists.
- The `Banneker Strategy & Compliance LLC` exemption is removed from the claims guard. That
  entity does not exist, and "compliance" is now banned outright.

### Blocked
- **`site-2026.09.1` cannot be cut yet**, and no longer for any reason inside this
  repository: the GitHub organisation, the Cloudflare project, the signing key and the DNS
  move are all outstanding. See `RELEASE.md`.
