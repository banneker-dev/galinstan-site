"""The copy register for galinstan.ai.

Every string that reaches a visitor lives here with an explicit status, and nothing
else in this repository is allowed to contain page prose. The reason is in
`50_Claude_Outputs/METHOD_FROM_JJ.md` section 3: sessions do not improvise a string to
fill a gap, and an approval is only complete when it is written down.

Four statuses, and the build treats them differently:

  LABEL        A heading, navigation item, column name, button, unit or empty state: Cody's,
               final as written, and ships (Antwain, 2026-10-10, "approved 1 to 5"; D158 in
               the product repository). Changed when he asks, in the next release.
  APPROVED     A claim Antwain said yes to, in this exact text, on the date recorded. Ships.
  PENDING      A claim (a sentence asserting something about Galinstan, a bank, a regulation
               or a result) he has not yet said yes to. Renders in a preview build, and
               blocks a production release. No page ever states its own approval status.
  PLACEHOLDER  A fact nobody has supplied yet — an address, a registration number.
               Renders as a visible marker, and blocks a production release.

`publishable()` is the whole point: it is False until every string on the page is
APPROVED, and the production deploy refuses to run while it is False. A preview URL
still builds, so the page can be looked at and argued about before it can be published.

**Every string is approved as of 2026-09-28** — the stage 1 page, the demo route (ask 47)
and the stage 2 release set (ask 54), each on Antwain's approval as recorded in
`50_Claude_Outputs/SITE_COPY_STAGE1.md` and `SITE_COPY_STAGE2.md`, and the product brief,
approved by him in conversation with Cody on 2026-09-25 and recorded below. That is not a reason to
relax the mechanism: the next string added starts unapproved.
"""

from dataclasses import dataclass

APPROVED = "approved"
LABEL = "label"
PENDING = "pending"
PLACEHOLDER = "placeholder"


@dataclass(frozen=True)
class Line:
    id: str
    status: str
    text: str
    note: str = ""
    approved_on: str = ""
    # For a mail-bearing string: the approved pre-filled subject. The build renders every
    # such string as a `mailto:` carrying it, and both the build-time guard and the live
    # verifier assert that it is served that way (CURRENT_STATE_REPO.md Round 9, ask 47).
    mail_subject: str = ""
    # For a mail-bearing string: the approved pre-filled body, if it has one (R5, 2026-12-11).
    mail_body: str = ""

    @property
    def blocks_publication(self) -> bool:
        return self.status not in (APPROVED, LABEL)


# The decision behind the 2026-10-02 revisions of the offline phrase, cited in each one's note.
NOTE = 'Decided, "Plain phrases for offline", Round 107; Cowork\'s ask 141'


# --------------------------------------------------------------------------------------
# The page, in document order. Source: 50_Claude_Outputs/SITE_COPY_STAGE1.md
# --------------------------------------------------------------------------------------

LINES = [
    Line(
        id="wordmark",
        status=APPROVED,
        text="Galinstan",
        approved_on="2026-09-20",
        note="The product name.",
    ),
    Line(
        id="wordmark-product",
        status=LABEL,
        text="Liquidity",
        note="The product line after the name in the masthead, as the demo's masthead reads (Antwain, 2026-10-22, \"bring those over\").",
    ),
    Line(
        id="headline",
        status=APPROVED,
        approved_on="2026-09-26",
        text=(
            "Air-gapped liquidity optimization and audit software for banks. The analysis runs inside your perimeter, not ours."
        ),
        note="Revision approved 2026-09-26 (Antwain): option C in SITE_COPY_STAGE1.md, 'Proposed 2026-09-26'; the site addresses US and EU banks both. Previously 'Air-gapped optimization and audit software for European banks.' (approved 2026-09-25, rejected row r01 closed).",
    ),
    Line(
        id="body-1",
        status=APPROVED,
        approved_on="2026-09-26",
        text=(
            "Galinstan is built for treasury and resilience teams at banks bound by a "
            "liquidity coverage requirement, including EU and EEA institutions in scope of "
            "DORA. It is built to do two things inside your own "
            "hardware boundary: find the most efficient way to hold a regulatory liquidity "
            "position, and produce audit evidence that can be relied on."
        ),
        note=(
            "Revision approved 2026-09-26 (Antwain) with the US and EU audience: banks bound by a "
            "liquidity coverage requirement, previously 'EU and EEA institutions in scope of DORA'. "
            "Revision approved 2026-09-22: 'Galinstan is built to...' throughout."
        ),
    ),
    Line(
        id="body-2",
        status=APPROVED,
        approved_on="2026-10-02",
        text=(
            "By design, no data leaves the institution, there is no cloud service to depend "
            "on, and the software works completely offline."
        ),
        note=(
            "Revised 2026-10-02: 'works completely offline' for 'makes no outbound connection of "
            "any kind', the phrase Antwain approved for treasury, ALM and CRO readers (CURRENT_STATE.md, "
            + NOTE + "). Revised 2026-09-21. The earlier draft claimed there is no entry to add to the "
            "critical ICT provider register. Supervisory guidance says a licence sold with "
            "ongoing support can itself be an ICT service, so a bank would likely still "
            "record Banneker. This states only what the design guarantees."
        ),
    ),
    # The role block, between body-2 and body-3. Source: SITE_COPY_STAGE1.md, "Proposed
    # 2026-09-28", all five approved by Antwain on 2026-09-28 (Cowork's ask 77). The page
    # name ending each line is a nav label, and the build renders it as a link to that page.
    Line(id="roles-h2", status=APPROVED, approved_on="2026-09-28", text="Built for the committee that buys it."),
    Line(id="roles-treasury", status=APPROVED, approved_on="2026-09-28", text="**Group treasury and ALM.** Which assets to hold against the requirement, which to release, and what the surplus is costing. Intraday liquidity"),
    Line(id="roles-dora", status=APPROVED, approved_on="2026-09-28", text="**DORA programme and third-party risk.** What the software connects to, what leaves the perimeter, and what happens at exit. Deployment"),
    Line(id="roles-security", status=APPROVED, approved_on="2026-09-28", text="**CISO and infrastructure.** Every version installs from a signed offline bundle with a software bill of materials, and never connects to the internet. Deployment", note="Revised 2026-10-02: 'never connects to the internet', the phrase approved for CISO and infrastructure readers (CURRENT_STATE.md, " + NOTE + ")."),
    Line(id="roles-audit", status=APPROVED, approved_on="2026-09-28", text="**Internal and external audit.** Control testing and gap analysis evidence, built to be produced inside the institution, with each finding citing where it came from. Audit evidence"),
    Line(
        id="body-3",
        status=APPROVED,
        approved_on="2026-09-21",
        text=(
            "We want to hear from group treasurers, heads of ALM and DORA programme leads "
            "about how this work gets done today, and what it costs. If that is your remit, "
            "write to us."
        ),
        note=(
            "Revised 2026-09-21. 'We are currently talking with...' was not yet true \u2014 "
            "discovery has not started."
        ),
    ),
    Line(
        id="entity",
        status=APPROVED,
        approved_on="2026-09-21",
        text="Galinstan is a product of Banneker.",
        note="Banneker is a sole proprietorship. No 'LLC', and no 'Strategy & Compliance'.",
    ),
    Line(
        id="cta-demo",
        status=APPROVED,
        approved_on="2026-09-22",
        text="Request a demo",
        note=(
            "The demo route (SITE_COPY_STAGE2.md section 1). A mail link, not a form: the "
            "site does not say a demo is ready, it lets an institution ask."
        ),
    ),
    Line(
        id="cta-demo-target",
        status=APPROVED,
        approved_on="2026-09-25",
        text="partners@galinstan.ai",
        mail_subject="Galinstan demo request",
        note='Subject approved 2026-09-25 (Antwain), rejected row r12 closed. Address changed 2026-12-10 (ask 204): partners@galinstan.ai replaces partners@banneker.net, as the 2026-09-22 decision set "until a galinstan.ai address exists".',
    ),
    Line(
        id="contact",
        status=APPROVED,
        approved_on="2026-09-25",
        mail_subject="Galinstan enquiry via galinstan.ai",
        text="partners@galinstan.ai",
        note="Address changed 2026-12-10 (ask 204), as the 2026-09-22 decision set. Rendered as a mail link with the subject pre-filled 'Galinstan enquiry via galinstan.ai', which is free source attribution: every enquiry from the site arrives labelled, with no form and no paid analytics. Subject approved 2026-09-25 (Antwain).",
    ),
    Line(
        id="legal-footer",
        status=APPROVED,
        approved_on="2026-09-21",
        text="\u00a9 2026 Banneker \u00b7 banneker.net",
        note=(
            "A US sole proprietorship has no registration number to show, so the footer "
            "stays minimal. Rendered as plain text rather than a link \u2014 see the note "
            "on rendering below."
        ),
    ),
    Line(
        id="privacy-controller",
        status=APPROVED,
        approved_on="2026-09-22",
        text=(
            "**Data controller.** The data controller for this site is Sherman A. Cross, trading as Banneker. Contact: partners@galinstan.ai."
        ),
        note=(
            "A reviewed legal string. The law asks for the controller's identity here. Revision approved 2026-09-22: partners@ replaces antwain@, an alias onto the same monitored mailbox. Address changed 2026-12-10 (ask 204): partners@galinstan.ai, the same mailbox, as the 2026-09-22 decision set \"until a galinstan.ai address exists\". Label folded into the string on 2026-09-25 so no page prose sits outside the register. The served bytes are unchanged: the renderer used to emit the same <strong> itself."
        ),
    ),
    Line(
        id="privacy-analytics",
        status=APPROVED,
        approved_on="2026-10-30",
        text=(
            "**Analytics and cookies.** This site uses Cloudflare Web Analytics, which sets no cookies, and Google Analytics, "
            "which counts visits and clicks on its pages. For visitors in the European Economic Area, the United Kingdom and "
            "Switzerland, Google Analytics sets no cookies. For visitors elsewhere, it sets first-party cookies that last up to "
            "13 months, so that a return visit is counted once. Google Analytics receives these counts through Cloudflare, "
            "without your IP address. We do not use it for advertising, and it receives no names or email addresses from this "
            "site. If you choose a region with the link in the header, the site keeps that choice in a cookie for one year, and "
            "the cookie holds nothing else. Cloudflare, which hosts the site, uses your country to show the right region and "
            "processes your IP address to deliver the page and protect it from abuse. Our lawful basis for analytics is our "
            "legitimate interest in knowing how the site is used."
        ),
        note="Cowork's ask 202, addendum. Antwain, 2026-10-30 10:50 ET: 'ok, update privacy page accordingly'.",
    ),
    Line(
        id="meta-title",
        status=APPROVED,
        approved_on="2026-09-26",
        text="Galinstan: Air-Gapped Liquidity Optimization And Audit Software For Banks",
        note="Revision approved 2026-09-26 (Antwain): 'For Banks', no longer 'For EU Banks', with the US and EU audience; in title case, his choice the same day, as every page title since 2026-09-25. Revision approved 2026-09-23: no dashes in client-facing copy.",
    ),
    Line(
        id="meta-description",
        status=APPROVED,
        approved_on="2026-10-02",
        text=(
            "Software built for intraday liquidity, ALM and DORA third-party risk work, "
            "to run on-premise inside the institution's own hardware boundary. It works "
            "completely offline."
        ),
        note="Revised 2026-10-02: 'works completely offline' for 'with no outbound connection', the home page's "
             "phrase (CURRENT_STATE.md, " + NOTE + "). Revision approved 2026-09-22: the 'built to' tense, as body-1.",
    ),
    # Moved into the register on 2026-09-25 (Antwain). Both were hardcoded in build.py, and
    # being outside the register is how they kept an em dash through every copy review.
    Line(
        id="privacy-meta-title", status=APPROVED, approved_on="2026-09-25", text="Privacy",
        note="Approved 2026-09-25 (Antwain): 'just say Privacy, you dont need to repeat the product'. The wordmark is already on the page.",
    ),
    Line(
        id="notfound-meta-title", status=APPROVED, approved_on="2026-09-25", text="Not Found",
        note="Title case approved 2026-09-25 (Antwain, 'table approved'). Approved 2026-09-25 (Antwain), same reason as privacy-meta-title. The page is noindex and absent from the sitemap; it exists so the host does not serve its own error page instead.",
    ),
    # Moved in on 2026-09-25 so that no prose a visitor can read sits outside this register.
    # The wording of all three is unchanged and has been live since site-2026.09.1; what is
    # new is that it is now recorded, approvable and checked.
    Line(
        id="privacy-contact-label", status=APPROVED, approved_on="2026-09-25", text="**Contact.**",
        note="The bold label on the privacy page's contact line. Was hardcoded in build.py; wording unchanged.",
    ),
    Line(
        id="notfound-h1", status=APPROVED, approved_on="2026-09-25", text="That page does not exist.",
        note="The /404 heading. Was hardcoded in build.py; wording unchanged since the first release.",
    ),
    Line(
        id="notfound-link", status=APPROVED, approved_on="2026-09-25", text="Return to the front page.",
        note="The /404 link home. Was hardcoded in build.py; wording unchanged since the first release.",
    ),
]


# --------------------------------------------------------------------------------------
# Stage 2, the release set. Source: 50_Claude_Outputs/SITE_COPY_STAGE2.md section 2,
# approved by Antwain 2026-09-22 (ask 54). Parsed from that table rather than retyped, and
# `**...**` marks a bold lead-in exactly as the approved text carries it.
# --------------------------------------------------------------------------------------

STAGE_2 = [
    Line(id="dep-meta-title", status=APPROVED, approved_on="2026-09-25", text="How Galinstan Is Deployed: No Egress, Your Hardware, Escrow And Exit", note="Title case approved 2026-09-25 (Antwain, 'table approved')."),
    Line(id="dep-meta-description", status=APPROVED, approved_on="2026-09-22", text="What an institution installs, what it must buy, what leaves the perimeter, how an offline instance is upgraded, and what happens at exit."),
    Line(id="dep-h1", status=APPROVED, approved_on="2026-09-22", text="The questions a diligence reviewer asks first, answered on the page rather than in the third meeting."),
    Line(id="dep-sub", status=APPROVED, approved_on="2026-09-22", text="Galinstan is built as software you install and run inside your own perimeter. There is no tenancy and no console on our side."),
    Line(id="dep-body-1", status=APPROVED, approved_on="2026-10-02", note="Revised 2026-10-02 in the words of Cowork's ask 141: 'never connects to the internet', the phrase approved for deployment readers (CURRENT_STATE.md, " + NOTE + ").", text="**What leaves.** Nothing, by design. The software never connects to the internet: not for licensing, not for telemetry, not for model weights, not for updates. It is built to run on a machine with no route to the internet, and it has nothing to reach if it is given one."),
    Line(
        id="dep-body-2", status=APPROVED, approved_on="2026-09-22", text="**What you buy.** Galinstan is built to run on hardware you already know how to procure.", note="Revision approved 2026-09-22 (Antwain): a sentence removed from the approved text."),
    Line(
        id="dep-body-3", status=APPROVED, approved_on="2026-09-22", text="**What we are to your register.** We license Galinstan annually with support, patches and calibration. None of your data reaches us, and no part of the analysis depends on us being reachable.", note="Revision approved 2026-09-22 (Antwain): a sentence removed from the approved text."),
    Line(id="dep-body-4", status=APPROVED, approved_on="2026-09-22", text="**Upgrades.** Every version is cut as a signed release: an offline bundle with a checksum for every file and a software bill of materials. It installs with no package index and no network, and the instance never reaches out for it."),
    Line(id="dep-body-5", status=APPROVED, approved_on="2026-09-23", text="**Escrow and exit.** Every release is built to be deposited: source, bundle and checksums as one versioned artefact. We agree escrow and exit terms in the contract rather than pointing at a policy page."),
    Line(
        id="dep-body-6", status=APPROVED, approved_on="2026-09-29", text="**Who does what.** We follow a shared responsibility model, as cloud providers do. We are responsible for the correctness of the evidence: the regulatory parameters read from the primary text, the calculations, the reconciliations to what you report, and the signed software that produces them, each with evidence your reviewer can re-perform. You are responsible for the perimeter it runs in, the data you give it, and the decisions and submissions you make on it. Calibration and updates are shared: we supply them, and you approve and install them. Together, the two complete the steps each regulation asks for.",
        note="Approved 2026-09-29 (Antwain, with /deployment as the page): SITE_COPY_STAGE2.md, 'Approved 2026-09-29'. Cowork's wording; Cowork's ask 96."),
    Line(id="dep-cta", status=APPROVED, approved_on="2026-09-22", text="Request a demo"),
    Line(id="il-meta-title", status=APPROVED, approved_on="2026-09-25", text="Galinstan: Intraday Liquidity Optimization That Runs On Your Own Hardware", note="Title case approved 2026-09-25 (Antwain, 'table approved')."),
    Line(id="il-meta-description", status=APPROVED, approved_on="2026-09-26", note="Revision approved 2026-09-26 (Antwain) with the US and EU audience: 'a bank', previously 'an EU bank'.", text="Software built to decide what a bank should hold against its intraday and LCR requirements, and to run the decision inside the institution's own hardware boundary."),
    Line(id="il-h1", status=APPROVED, approved_on="2026-09-22", text="Knowing where the money is, and knowing what to hold, are two different problems."),
    Line(id="il-sub", status=APPROVED, approved_on="2026-09-23", text="Intraday monitoring tells a treasurer what happened. Galinstan is built to answer what to do about it: which assets to hold, which to release, and what the surplus is costing."),
    Line(id="il-body-1", status=APPROVED, approved_on="2026-09-28", text="Intraday tools show the position. Galinstan is built to choose it, beside the systems a bank already runs.", note="Revision approved 2026-09-28 (Antwain: \"too wordy\"), SITE_COPY_STAGE2.md, \"Shortened 2026-09-28\". It replaces the whole string: the peer read found HQLA buffer optimisation claimed by a platform vendor, so the earlier \"What we have not found is software that chooses the position\" no longer held (PEER_SET.md section 6). Earlier text approved 2026-09-22."),
    Line(id="il-body-2", status=APPROVED, approved_on="2026-09-23", text="The choice is hard on purpose. Assets are held in lots, haircuts and caps interact, and encumbrance removes collateral from the buffer. The objective is to give up as little yield as possible while staying above the requirement all day. That is a combinatorial problem rather than a report, and Galinstan is built to solve it as one."),
    Line(id="il-body-3", status=APPROVED, approved_on="2026-09-22", text="The surplus is worth measuring before it is defended. The FY2025 Pillar 3 disclosures of three European banks show average liquidity coverage ratios between 156% and 256%. Some of that headroom is deliberate. The part that is not is high-quality liquid assets the requirement did not call for."),
    Line(id="il-body-4", status=APPROVED, approved_on="2026-09-22", text="Galinstan is built to connect to nothing. It reads the position you give it, computes inside your hardware boundary, and writes its answer back to you. There is no service on our end of a line, because there is no line."),
    Line(id="il-cta", status=APPROVED, approved_on="2026-09-22", text="Request a demo"),
    Line(id="ae-meta-title", status=APPROVED, approved_on="2026-09-25", text="Galinstan: Audit Evidence Produced Inside Your Own Perimeter", note="Title case approved 2026-09-25 (Antwain, 'table approved')."),
    Line(id="ae-meta-description", status=APPROVED, approved_on="2026-09-22", text="Software built to produce control-testing and gap-analysis evidence inside the institution's own hardware boundary, with the inputs and method recorded alongside the result."),
    Line(id="ae-h1", status=APPROVED, approved_on="2026-09-23", text="Audit evidence that never leaves the institution that produced it."),
    Line(id="ae-sub", status=APPROVED, approved_on="2026-09-23", text="Galinstan is built to produce control testing and gap analysis evidence inside your own hardware boundary, with each finding citing where it came from."),
    Line(id="ae-body-2", status=APPROVED, approved_on="2026-09-22", text="A different standard is possible when the software runs inside the institution. The inputs never leave. The version that produced the result sits on the institution's own disk. Nothing is rewritten between the calculation and the report by a service neither party controls."),
    Line(
        id="ae-body-3", status=APPROVED, approved_on="2026-09-29", text="Module 2 is built around that: control testing and gap analysis against DORA and its technical standards, with the evidence for each finding citing where it came from, and with the model and method that produced it recorded beside it rather than described afterwards.",
        note="Revision approved 2026-09-29 (Antwain): option A of open decision 25 in CURRENT_STATE.md. The EBA outsourcing guidelines are being repealed, so Module 2 reads DORA and its technical standards and the phrase is cut. Previously '... against DORA and the EBA outsourcing guidelines, ...' (approved 2026-09-22)."),
    Line(id="ae-cta", status=APPROVED, approved_on="2026-09-22", text="Request a demo"),
    Line(id="nav-1", status=APPROVED, approved_on="2026-09-22", text="Intraday liquidity"),
    Line(id="nav-2", status=APPROVED, approved_on="2026-09-22", text="Audit evidence"),
    Line(id="nav-3", status=APPROVED, approved_on="2026-09-22", text="Deployment"),
    Line(
        id="foot-claim", status=APPROVED, approved_on="2026-11-28", text="Find the yield your liquidity is leaving behind.", note="Revision approved 2026-09-25 (Antwain): the disclaimer sentence is cut. A footer carries a tagline, the entity and the legal links, not a disclaimer."),
]

LINES += STAGE_2

# --------------------------------------------------------------------------------------
# The product brief, the public paper, served as /galinstan-brief.pdf. Drafted by Cody on Antwain's
# instruction of 2026-09-25 ("you prepare pdf"), from the three-layer proposal he approved
# the same day: what the product does and why, with its published sources; how it does it
# stays out. Rendered by `build.render_brief_source`, in this order. The id says what
# each string is: brief-h- a section heading, brief-h3- a subheading, brief-li- a list item,
# brief-ref- a source, brief-p- a paragraph.
# --------------------------------------------------------------------------------------

_BRIEF_NOTE = (
    "Drafted by Cody, 2026-09-25, on Antwain's instruction. Approved 2026-09-25 (Antwain), "
    "every string as drafted, including the demonstration figure in brief-p-stress."
)


def _brief(line_id: str, text: str, **kw) -> Line:
    kw.setdefault("note", _BRIEF_NOTE)
    kw.setdefault("approved_on", "2026-09-25")
    return Line(id=line_id, status=APPROVED, text=text, **kw)


US_BRIEF_NOTE = "The rewrite Antwain approved through Spot, 2026-10-30 (CODY_ASK_US_BRIEF_REWRITE_2026-10-30.md), published on CODY_ASK_US_BRIEF_PUBLISH_2026-10-30.md. His words, except that D2 turns its dashes into commas, colons and full stops."

US_BRIEF = [
    Line(id="usbrief-meta-title", status=APPROVED, approved_on="2026-10-30", text="How Galinstan Works For US Banks", note=US_BRIEF_NOTE),
    Line(id="usbrief-title", status=APPROVED, approved_on="2026-10-30", text="How Galinstan Works For US Banks", note=US_BRIEF_NOTE),
    Line(id="usbrief-sub", status=APPROVED, approved_on="2026-10-30", text="Hold the most efficient position that stays above the requirement, all day.", note=US_BRIEF_NOTE),
    Line(id="usbrief-edition", status=APPROVED, approved_on="2026-10-30", text="Galinstan Liquidity \u00b7 Product brief \u00b7 October 2026", note=US_BRIEF_NOTE),
    Line(id="usbrief-h-position", status=APPROVED, approved_on="2026-10-30", text="The position, chosen. Not reported after the fact.", note=US_BRIEF_NOTE),
    Line(id="usbrief-p-position", status=APPROVED, approved_on="2026-10-30", text="Most tools show you a ratio. Galinstan chooses the position.", note=US_BRIEF_NOTE),
    Line(id="usbrief-li-position-1", status=APPROVED, approved_on="2026-10-30", text="**The most efficient compliant LCR and NSFR position.** One calculation, from the text of 12 CFR part 249, that finds the most efficient change to reach the level the bank sets, with lots, haircuts, caps, and encumbrance solved together, not approximated one asset at a time.", note=US_BRIEF_NOTE),
    Line(id="usbrief-li-position-2", status=APPROVED, approved_on="2026-10-30", text='**The intraday low, with its driver.** A day\'s payments and statements, read to the low point, what drove it, and the limit and cushion to set against the day\'s peaks. Not a balance view. The answer to "what do we hold, and why."', note=US_BRIEF_NOTE),
    Line(id="usbrief-li-position-3", status=APPROVED, approved_on="2026-10-30", text="**The change, explained in the bank's own labels.** Month to month, what moved and why. Tokenized deposit flows classified by the bank's own mapping. Two books brought together before a close, with every difference in treatment listed.", note=US_BRIEF_NOTE),
    Line(id="usbrief-li-position-4", status=APPROVED, approved_on="2026-10-30", text="**Reconciliation to what the bank reports.** The same book that produces the position reconciles to the bank's reported totals: FR 2052a for a bank that files it, the bank's own exports mapped to one book for a bank that does not.", note=US_BRIEF_NOTE),
    Line(id="usbrief-h-evidence", status=APPROVED, approved_on="2026-10-30", text="Evidence a validator can re-perform", note=US_BRIEF_NOTE),
    Line(id="usbrief-p-evidence-1", status=APPROVED, approved_on="2026-10-30", text="A second calculator, built apart from the optimizer, recomputes every proposal. Same inputs, same parameters, same result, or it does not pass.", note=US_BRIEF_NOTE),
    Line(id="usbrief-p-evidence-2", status=APPROVED, approved_on="2026-10-30", text="Every run writes its inputs and its result together. One command re-performs it on the validator's own machine. Each release is a signed tag with a changelog. No AI in the liquidity calculation. Every treatment comes from a published rule, or from the bank's own mapping where no rule sets it, versioned and dated. A flow the mapping does not cover is listed, and no ratio is given on an incomplete book.", note=US_BRIEF_NOTE),
    Line(id="usbrief-h-below", status=APPROVED, approved_on="2026-10-30", text="For banks below the LCR rule's scope", note=US_BRIEF_NOTE),
    Line(id="usbrief-p-below", status=APPROVED, approved_on="2026-10-30", text="Most US banks, by count, fall below the full LCR rule's scope for large and internationally active firms. The same arithmetic, labelled as an internal measure, not a regulatory figure, gives those banks a starting position, a limit, and a cushion, where today they have no regulatory figure to start from.", note=US_BRIEF_NOTE),
    Line(id="usbrief-h-deployment", status=APPROVED, approved_on="2026-10-30", text="Deployment, in one line", note=US_BRIEF_NOTE),
    Line(id="usbrief-p-deployment", status=APPROVED, approved_on="2026-12-17", text="Where you choose: your own cloud account, your own servers, offline on bank hardware, or a hosted tenant. The choice is made in the pilot, with the reason recorded. A pilot starts from the files its teams already produce: no new feed and no live integration.", note="Antwain, 2026-12-17, CODY_ASK_CURRENT_2026-12-11.md section 8: 'Fix this everywhere. It\'s wrong.' The value leads with the yield outcome; deployment is a buyer choice. Cody\'s rewrite, from approved words where they exist. First two sentences are a-buy-2, approved 2026-12-10. Previously: \"In the bank's own environment: the bank's cloud account or its own servers, air-gapped if its policy requires it. A pilot starts from the files its teams already produce. No new feed, no live integration, nothing leaves the bank.\""),
    Line(id="usbrief-link", status=APPROVED, approved_on="2026-10-30", text="How Galinstan works: US product brief (PDF)", note=US_BRIEF_NOTE),
]

BRIEF = [
    _brief("brief-meta-title", "How Galinstan Works", note=_BRIEF_NOTE + " Title case approved 2026-09-25 (Antwain, 'and brief title')."),
    _brief("brief-title", "How Galinstan Works", note=_BRIEF_NOTE + " Title case approved 2026-09-25 (Antwain, 'and brief title')."),
    _brief("brief-sub", "Find the yield your liquidity is leaving behind, in 90 days, on your own data, for EU and EEA banks under the CRR and DORA.", approved_on="2026-12-17", note="Antwain, 2026-12-17, CODY_ASK_CURRENT_2026-12-11.md section 8: 'Fix this everywhere. It\'s wrong.' The value leads with the yield outcome; deployment is a buyer choice. Cody\'s rewrite, from approved words where they exist. The text is h-eu-desc, approved 2026-11-28. Previously: \"Liquidity optimization and DORA audit evidence, produced inside the bank's own perimeter and open to re-performance by its reviewers.\""),
    _brief("brief-edition", "Product brief \u00b7 release v1.120.0 \u00b7 October 2026", approved_on="2026-10-03", note="Revised 2026-10-03: 'release v1.120.0 \u00b7 October 2026' for 'release v1.6.0 \u00b7 September 2026', approved by Antwain ('A approved'; CURRENT_STATE.md, Decided, 'The product brief's edition line (Round 148)'; Cowork's ask 160). The brief's two figures were re-checked on v1.120.0. " + _BRIEF_NOTE),

    _brief("brief-h-summary", "Summary"),
    _brief("brief-p-summary-1", "Galinstan is software for banks that finds the yield their liquidity is leaving behind, and writes evidence a reviewer can check for themselves. It reads the regulatory returns and records a bank already keeps, and does three things with them.", approved_on="2026-09-26", note="Antwain, 2026-12-17, CODY_ASK_CURRENT_2026-12-11.md section 8: 'Fix this everywhere. It\'s wrong.' The value leads with the yield outcome; deployment is a buyer choice. Cody\'s rewrite, from approved words where they exist. Previously \"runs entirely on the bank's own machines, with no network connection,\" for \"finds the yield their liquidity is leaving behind,\". Revision approved 2026-09-26 (Antwain): 'software for banks', previously 'software for European banks', with the US and EU audience. " + _BRIEF_NOTE),
    _brief("brief-li-summary-1", "**Liquidity.** It finds the holding of high-quality liquid assets that gives up the least yield while keeping the liquidity coverage ratio above the floor the bank sets, under a thousand stress scenarios as well as on the day. An independent calculator confirms every result."),
    _brief("brief-li-summary-2", "**DORA policy evidence.** It assesses the bank's policy on ICT third-party services against the EU technical standard for that policy and proposes a grade for each article, with every finding quoting the policy's own words."),
    _brief("brief-li-summary-3", "**The Register of Information.** It checks the bank's DORA register against the European Banking Authority's own published checks before the register is submitted, and shows, contract by contract, which of DORA's required contract terms the register records."),
    _brief("brief-p-summary-2", "Every method choice rests on a published source: the regulation itself, supervisory assessment practice, and auditing and model risk standards. Every proposal is left to a person to decide."),

    _brief("brief-h-problem", "Why this work is hard today"),
    _brief("brief-p-problem-1", "Liquidity buffers are expensive to hold and dangerous to trim. Assets are held in lots, haircuts and caps interact, and an allocation that looks efficient on the reporting date can fall below the floor as soon as markets move. Choosing the position is a combinatorial problem, and a choice made without stress in view is not one a treasurer can defend."),
    _brief("brief-p-problem-2", "DORA's registers and policies are new, detailed and checked mechanically. In the European Supervisory Authorities' 2024 dry run, only 6.5% of 947 registers passed every data quality check, and 86% of the errors were missing mandatory information."),
    _brief("brief-p-problem-3", "Both jobs turn on the bank's own data: its positions, its contracts and its providers. Galinstan works from that data where the bank chooses to run it.", approved_on="2026-12-17", note="Antwain, 2026-12-17, CODY_ASK_CURRENT_2026-12-11.md section 8: 'Fix this everywhere. It\'s wrong.' The value leads with the yield outcome; deployment is a buyer choice. Cody\'s rewrite, from approved words where they exist. Previously: \"Both jobs turn on data a bank cannot easily send to an outside service: its positions, its contracts and its providers. Galinstan is built so that none of it has to leave.\""),

    _brief("brief-h-principles", "How it works, in principle"),
    _brief("brief-h3-reads", "It reads what the bank already files"),
    _brief("brief-p-reads", "Galinstan does not ask for a new data feed. It reads the returns and records a bank already produces, in the formats the regulators define:"),
    _brief("brief-li-reads-1", "the LCR return, templates C 72.00 to C 76.00, and the NSFR return, templates C 80.00, C 81.00 and C 84.00, in the EBA's xBRL-CSV format;"),
    _brief("brief-li-reads-2", "holdings of securities, in the attributes the ECB defines for its statistics on holdings by banking groups, which the largest euro area groups already report;"),
    _brief("brief-li-reads-3", "the DORA Register of Information, and the policy on ICT third-party services as Word, PDF or plain text."),
    _brief("brief-h3-reconciles", "It reconciles before it recommends"),
    _brief("brief-p-reconciles", "Before Galinstan proposes any change to the liquidity position, it shows that it gets the ratios the bank reported. Each return is checked against the instructions in the implementing technical standard on supervisory reporting, then reproduced by an independent calculator written from the regulation's text, and the holdings must reconcile to the return. If any step fails, no figure is stated, and the output says which step."),
    _brief("brief-h3-apart", "Two calculations that must agree are built apart"),
    _brief("brief-p-apart", "Every allocation the optimizer proposes is recomputed by a separate calculator that shares no code with it. If the two shared a helper, they would share its mistakes, and the check would prove nothing."),
    _brief("brief-h3-stress", "Stress is part of the answer"),
    _brief("brief-p-stress", "The optimizer holds the ratio above the bank's floor across a thousand stress scenarios, not only on the reporting date. The difference matters. On a demonstration book calibrated to published disclosures, the cheapest allocation found on a calm day fell below the floor in 993 of 1,000 scenarios. The allocation Galinstan proposed fell below it in 18.", approved_on="2026-10-03", note="Revised 2026-10-03 in the house voice (RULES.md D17): approved by Antwain in HOUSE_VOICE_REVIEW_2026-10-03.md row 2.4 (CURRENT_STATE.md, Decided, 'Scenario rows in the house voice, second batch (Round 144)'; Cowork's ask 159). " + _BRIEF_NOTE),
    _brief("brief-h3-cites", "Every finding cites its source"),
    _brief("brief-p-cites-1", "For the DORA policy, the criteria are the numbered paragraphs of Commission Delegated Regulation (EU) 2024/1773, in the regulation's own words. A language model running on the machine reads the whole policy and, for each criterion, says how far the policy addresses it, citing a section and quoting it. A claim counts only if its quotation is the policy's own words, in the section it cites."),
    _brief("brief-p-cites-2", "Each article receives a proposed grade on the four-grade scale the Basel Committee uses to assess how its standards are implemented. The grade is a proposal. The Basel Committee and the IMF both describe grading as a judgement, and the reviewer makes it."),
    _brief("brief-h3-errors", "Errors are measured, and lean the safe way"),
    _brief("brief-p-errors-1", "The method is measured against test policies whose answer keys were fixed before any model read them, and each error rate is reported with an exact statistical upper bound."),
    _brief("brief-p-errors-2", "Auditing treats two errors differently. ISA 530 names crediting a control with more than it provides as the error the auditor is primarily concerned with, while crediting it with less only creates work. Galinstan follows that. A favourable finding is held back until a reviewer confirms it, as the PRA's model risk principles ask a known limitation to be met with a documented adjustment, and the report shows each grade both with and without it."),
    _brief("brief-h3-reperform", "A reviewer can re-perform everything"),
    _brief("brief-p-reperform-1", "Every run writes one directory of evidence: every result hashed, a hash-chained record of every step including each output of the model, and a workpaper for each article. The time of the run is kept in a separate manifest, so the same inputs give the same evidence."),
    _brief("brief-p-reperform-2", "A reviewer does not have to take that evidence on trust. One command re-performs a run on the reviewer's own machine and reports, check by check, whether it came out the same. Under the same conditions the evidence is byte-identical on Apple Silicon and on Linux. Each release is a signed tag with a changelog, which answers what changed between the version a bank validated and the version it runs."),

    _brief("brief-h3-perimeter", "It runs where the bank chooses", approved_on="2026-12-17", note="Antwain, 2026-12-17, CODY_ASK_CURRENT_2026-12-11.md section 8: 'Fix this everywhere. It\'s wrong.' The value leads with the yield outcome; deployment is a buyer choice. Cody\'s rewrite, from approved words where they exist. Moved from the first principle to the last. Previously \"It runs inside the perimeter\"."),
    _brief("brief-p-perimeter", "Galinstan installs in the bank's own cloud account, on its own servers, or as a hosted tenant, and runs offline on bank hardware if that is the bank's choice. Every version is cut as a signed release: a bundle with a checksum for every file and a software bill of materials.", approved_on="2026-12-17", note="Antwain, 2026-12-17, CODY_ASK_CURRENT_2026-12-11.md section 8: 'Fix this everywhere. It\'s wrong.' The value leads with the yield outcome; deployment is a buyer choice. Cody\'s rewrite, from approved words where they exist. From h-edep-1 and h-edep-6, approved 2026-11-28. Previously: \"Galinstan arrives as an offline bundle cut from a signed release, with every dependency, a checksum for every file and a software bill of materials. It installs with no package index and no network, and it never connects to the internet. The released bundle has been installed and run on a machine with its network disconnected, with the network sampled throughout the run and never answering.\""),

    _brief("brief-h-limits", "What Galinstan does not do"),
    _brief("brief-li-limits-1", "**It does not decide.** Grades and allocations are proposals. The reviewer and the treasurer decide."),
    _brief("brief-li-limits-2", "**It does not guess.** A check that needs something the machine cannot reach, such as the global LEI database, is listed with its reason rather than assumed to pass. Where a figure cannot be reproduced, it is not stated."),
    _brief(
        "brief-p-responsibility",
        "Galinstan follows a shared responsibility model, as cloud providers do. We are responsible for the correctness of the evidence: the regulatory parameters read from the primary text, the calculations and reconciliations, and the signed software that produces them, each of which the institution's reviewer can re-perform. The institution is responsible for the perimeter Galinstan runs in, the data it is given, and the decisions and submissions made on it. Calibration and updates are shared: we supply them, and the institution approves and installs them. Together, the two complete the steps each regulation asks for.",
        approved_on="2026-09-29",
        note="Approved 2026-09-29 (Antwain): SITE_COPY_STAGE2.md, 'Approved 2026-09-29'. Cowork's wording; Cowork's ask 96. Placed by Cody after the limits list, which it completes: the list says what Galinstan leaves to the institution, the paragraph says who is responsible for what.",
    ),

    _brief("brief-h-sources", "Sources"),
    _brief("brief-ref-1", "Regulation (EU) 2022/2554, the Digital Operational Resilience Act (DORA)."),
    _brief("brief-ref-2", "Commission Delegated Regulation (EU) 2024/1773, on the policy on the use of ICT services provided by ICT third-party service providers."),
    _brief("brief-ref-3", "Commission Delegated Regulation (EU) 2015/61, on the liquidity coverage requirement."),
    _brief("brief-ref-4", "Commission Implementing Regulation (EU) 2024/3117, the implementing technical standards on supervisory reporting."),
    _brief("brief-ref-5", "EBA, reporting framework 4.2, and its overview of the Register of Information technical checks and validation rules (April 2025)."),
    _brief("brief-ref-6", "ECB, guidance notes to reporting agents on the SHS Regulation for reporting banking groups (May 2020)."),
    _brief("brief-ref-7", "ESAs, DORA dry run exercise summary report (December 2024)."),
    _brief("brief-ref-8", "Basel Committee on Banking Supervision, Regulatory Consistency Assessment Programme: Assessment of Basel III regulations, Brazil (2013)."),
    _brief("brief-ref-9", "IMF, Country Report No. 14/264, Switzerland: Detailed Assessment of Compliance with the Basel Core Principles (2014)."),
    _brief("brief-ref-10", "IAASB, ISA 530, Audit Sampling."),
    _brief("brief-ref-11", "Prudential Regulation Authority, SS1/23, Model risk management principles for banks (2023)."),

    _brief("brief-contact-label", "To discuss Galinstan, write to"),
    _brief(
        "brief-contact",
        "partners@galinstan.ai",
        mail_subject="Galinstan enquiry via the product brief",
    ),
    _brief("brief-link", "How Galinstan works: product brief (PDF)"),
]

LINES += BRIEF
LINES += US_BRIEF

# Structured data on the home page (build.render_structured_data). The product's name is
# `wordmark` and its description `meta-description`, both already approved; this is the one
# new string. Approved 2026-09-25 (Antwain), with the structured data itself.
LINES += [
    Line(
        id="ld-publisher",
        status=APPROVED,
        approved_on="2026-09-25",
        text="Banneker",
        note="The publisher's name in the home page's structured data. Approved 2026-09-25 (Antwain).",
    ),
]

# --------------------------------------------------------------------------------------
# The universal home page and the US track. Source: `00_Start_Here/US_copy_draft_v2_2026-10-30.md`
# (Spot, for Antwain), built on Spot's ask `CODY_ASK_GALINSTAN_US_REGION_HANDLING_2026-10-30.md`.
# The home page's earlier content moves, unchanged, to the EU track at /eu-banks. A sentence the
# EU pages already carry in the same words keeps its approved line; every new claim is pending
# until Antwain says yes on the preview, and the US disclosure figure is a placeholder.
# --------------------------------------------------------------------------------------

_V2 = ("US copy draft v2, 2026-10-30 (Spot, for Antwain), approved by Antwain 2026-10-30 (Spot's ask: 'The current copy "
       "draft is v2, approved 30 Oct 2026'). Antwain, 2026-10-30: 'I dont see sentences to approve ... should automatically proceed'.")

REGION = [
    Line(id="region-change-to-eu", status=LABEL, text="EU banks →", note="Cowork's ask 202: the one cross-region link."),
    Line(id="region-change-to-us", status=LABEL, text="US banks →", note="Cowork's ask 202: the one cross-region link."),
    Line(id="us-il-meta-title", status=APPROVED, approved_on="2026-10-30", text="Galinstan: Intraday Liquidity Optimization That Runs In Your Environment", note="Cowork's ask 202, Round 262. Antwain, 2026-10-30 10:46 ET: 'approved, write asks to Cody to apply new funnels'; 'proceed with live updates'."),
    Line(id="us-dep-meta-title", status=APPROVED, approved_on="2026-10-30", text="How Galinstan Is Deployed For US Banks: Your Environment, Escrow And Exit", note="Cowork's ask 202, Round 262. Antwain, 2026-10-30 10:46 ET: 'approved, write asks to Cody to apply new funnels'; 'proceed with live updates'."),
    Line(id="us-dep-h1", status=APPROVED, approved_on="2026-10-30", text="Deployed where you choose.", note="Cowork's ask 202, Round 262. Antwain, 2026-10-30 10:46 ET: 'approved, write asks to Cody to apply new funnels'; 'proceed with live updates'."),
    Line(id="us-dep-where", status=APPROVED, approved_on="2026-10-30", text="**Where it runs.** Galinstan installs in your own cloud account or on your own servers, and runs air-gapped if your policy requires it. Your data stays in your environment.", note="Cowork's ask 202, Round 262. Antwain, 2026-10-30 10:46 ET: 'approved, write asks to Cody to apply new funnels'; 'proceed with live updates'."),
    Line(id="us-dep-reads", status=APPROVED, approved_on="2026-10-30", text="**What it reads.** The files your teams already produce. A pilot starts from those extracts.", note="Cowork's ask 202, Round 262. Antwain, 2026-10-30 10:46 ET: 'approved, write asks to Cody to apply new funnels'; 'proceed with live updates'."),
    Line(id="us-dep-upgrades", status=APPROVED, approved_on="2026-10-30", text="**Upgrades.** Every version is cut as a signed release: an offline bundle with a checksum for every file and a software bill of materials.", note="dep-body-4's first sentence, as ask 202 asks. " + "Cowork's ask 202, Round 262. Antwain, 2026-10-30 10:46 ET: 'approved, write asks to Cody to apply new funnels'; 'proceed with live updates'."),
    Line(id="home-h1", status=APPROVED, approved_on="2026-10-30", text="Hold the most efficient position that stays above the requirement, all day.", note=_V2 + " Approved 2026-10-30 (Antwain, 'A approved'): 'most efficient' for the draft's 'cheapest', as body-1 says it."),
    Line(id="home-meta-description", status=APPROVED, approved_on="2026-10-30", text="Hold the most efficient position that stays above the requirement, all day.", note=_V2 + " The draft gives no description; this is its headline." + " Approved 2026-10-30 (Antwain, 'A approved'): 'most efficient' for the draft's 'cheapest', as body-1 says it."),
    Line(id="home-body-1", status=APPROVED, approved_on="2026-10-30", text="Intraday tools show the position. Galinstan is built to choose it, beside the systems a bank already runs: which assets to hold, which to release, and what the surplus is costing. That is a combinatorial problem rather than a report (assets held in lots, haircuts and caps interacting, encumbrance removing collateral from the buffer), and Galinstan is built to solve it as one.", note=_V2 + " The draft's two em dashes are parentheses here: no dashes as punctuation (RULES.md D2)."),
    Line(id="home-body-2", status=APPROVED, approved_on="2026-10-30", text="The surplus is worth measuring before it is defended. Headroom above the requirement is not all deliberate: part of it is high-quality liquid assets the requirement did not call for.", note=_V2 + " Also the US intraday page's fourth paragraph."),
    Line(id="us-lead-1", status=APPROVED, approved_on="2026-10-30", text="Galinstan is built for treasury and resilience teams at US banks subject to a liquidity coverage requirement, including institutions in scope of the Federal Reserve's LCR rule, Regulation WW. It is built to do two things inside your own hardware boundary: find the most efficient way to hold a regulatory liquidity position, and produce audit evidence that can be relied on.", note="Spot's ask CODY_ASK_US_TRACK_PAGE_PARITY_2026-10-30. Antwain, 2026-10-30, on the preview: 'preview is go ... make it live today'."),
    Line(id="us-lead-2", status=APPROVED, approved_on="2026-10-30", text="By design, no data leaves the institution, there is no cloud service to depend on, and the software works completely offline.", note="Spot's ask CODY_ASK_US_TRACK_PAGE_PARITY_2026-10-30. Antwain, 2026-10-30, on the preview: 'preview is go ... make it live today'."),
    Line(id="us-roles-treasury", status=APPROVED, approved_on="2026-10-30", text="**Treasury and ALM.** Which assets to hold against the requirement, which to release, and what the surplus is costing. Intraday liquidity", note="Spot's ask CODY_ASK_US_TRACK_PAGE_PARITY_2026-10-30. Antwain, 2026-10-30, on the preview: 'preview is go ... make it live today'."),
    Line(id="us-roles-liquidity", status=APPROVED, approved_on="2026-10-30", text="**Liquidity risk management.** How the position holds up intraday and under stress, and how it reconciles to what the bank reports. Intraday liquidity", note="Spot's ask CODY_ASK_US_TRACK_PAGE_PARITY_2026-10-30. Antwain, 2026-10-30, on the preview: 'preview is go ... make it live today'."),
    Line(id="us-roles-model", status=APPROVED, approved_on="2026-10-30", text="**Model risk management.** A deterministic calculation a validator can re-perform, with the method, parameters, and source rule text recorded beside the result rather than described afterwards. Audit evidence", note="Spot's ask CODY_ASK_US_TRACK_PAGE_PARITY_2026-10-30. Antwain, 2026-10-30, on the preview: 'preview is go ... make it live today'."),
    Line(id="us-roles-third-party", status=APPROVED, approved_on="2026-10-30", text="**Third-party risk management.** What the software connects to, what leaves the perimeter, and what happens at exit, in the terms of the interagency guidance on third-party relationships. Deployment", note="Spot's ask CODY_ASK_US_TRACK_PAGE_PARITY_2026-10-30. Antwain, 2026-10-30, on the preview: 'preview is go ... make it live today'."),
    Line(id="us-roles-security", status=APPROVED, approved_on="2026-10-30", text="**CISO and infrastructure.** Every version installs from a signed offline bundle with a software bill of materials, and never connects to the internet. Deployment", note="Spot's ask CODY_ASK_US_TRACK_PAGE_PARITY_2026-10-30. Antwain, 2026-10-30, on the preview: 'preview is go ... make it live today'."),
    Line(id="us-roles-audit", status=APPROVED, approved_on="2026-10-30", text="**Internal and external audit.** Control testing and gap analysis evidence, built to be produced inside the institution, with each finding citing where it came from. Audit evidence", note="Spot's ask CODY_ASK_US_TRACK_PAGE_PARITY_2026-10-30. Antwain, 2026-10-30, on the preview: 'preview is go ... make it live today'."),
    Line(id="us-roles-close", status=APPROVED, approved_on="2026-10-30", text="We want to hear from treasurers, heads of ALM, and liquidity risk and model risk officers about how this work gets done today, and what it costs. If that is your remit, write to us.", note="Spot's ask CODY_ASK_US_TRACK_PAGE_PARITY_2026-10-30. Antwain, 2026-10-30, on the preview: 'preview is go ... make it live today'."),
    Line(id="us-meta-title", status=APPROVED, approved_on="2026-10-30", text="Galinstan For US Banks", note="Cody's, for the US track's title: the draft gives none. In title case."),
    Line(id="us-il-figure", status=APPROVED, approved_on="2026-10-30", text="Take a bank holding $4.2 billion of high-quality liquid assets against $3.0 billion of net cash outflows: a ratio of 140% against a 100% minimum. Some of that $1.2 billion of headroom is deliberate. If a third of it is not, $400 million sits in assets the requirement did not call for, and at a 1.5% yield gap that costs $6 million a year.", note="Antwain, 2026-10-30: 'ship the paragraph with dummy numbers that emphasize the contrast our product proposes to solve. this is marketing material'. Invented and round; no bank named. 'illustrative' struck, Antwain 2026-10-30: 'no labels as example. you are injecting disclaimers that I did not approve'. 4.2 / 3.0 = 140%; a third of 1.2bn is 400m; 1.5% of 400m is 6m."),
    Line(id="us-il-body-5", status=APPROVED, approved_on="2026-10-30", text="The calculation is built to reconcile to what the bank reports: the same asset, haircut, cap, and encumbrance inputs that feed the LCR position, so a reviewer can trace the answer back to the reported totals, including the liquidity data behind FR 2052a and Call Report reporting where applicable.", note=_V2),
    Line(id="us-ae-body-3", status=APPROVED, approved_on="2026-10-30", text="Galinstan's evidence is built around that: control testing and gap analysis against the US liquidity rules and the bank's own control framework, with the evidence for each finding citing where it came from, and with the model and method that produced it recorded beside it rather than described afterwards.", note=_V2),
    Line(id="us-ae-body-4", status=APPROVED, approved_on="2026-10-30", text="Because the calculation is deterministic, a model validator can re-perform it: same inputs, same parameters, same result. That is the evidence a validation file needs: conceptual soundness, outcomes analysis, and ongoing monitoring, documented in the bank's own model risk framework.", note=_V2 + " The draft's em dash is a colon here (RULES.md D2)."),
]


# --------------------------------------------------------------------------------------
# The 28 Nov 2026 copy (Spot's Hormozi evaluation), verbatim, eleven pages. One id per paragraph.
# --------------------------------------------------------------------------------------

HORMOZI = [
    Line(id="h-us-h1", status=APPROVED, approved_on="2026-12-11", text='Your liquidity is earning less than it should.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N1."),
    Line(id="h-us-desc", status=APPROVED, approved_on="2026-11-28", text="Find the yield your liquidity is leaving behind, in 90 days, on your own data.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md). Its Description line."),
    Line(id="h-us-1", status=APPROVED, approved_on="2026-12-17", text="We find the yield your liquidity is leaving behind. Galinstan is built for the people who run treasury at Community and Regional banks. We do not only report the position. We choose it: what to hold, what to release, and what the extra is costing you.", note="L1. Antwain approved L1 to L7 on 2026-12-17 after a voice revision (CODY_ASK_CURRENT_2026-12-11.md section 7; WHERE_WE_ADD_LIFT_SITE_LINES_2026-12-17.md), verbatim. L1 replaces the Regulation WW sentence and carries the choose sentence it followed."),
    Line(id="lift-h1", status=APPROVED, approved_on="2026-12-17", text="Your assets have three prices", note="L2. Antwain approved L1 to L7 on 2026-12-17 after a voice revision (CODY_ASK_CURRENT_2026-12-11.md section 7; WHERE_WE_ADD_LIFT_SITE_LINES_2026-12-17.md), verbatim."),
    Line(id="lift-1", status=APPROVED, approved_on="2026-12-17", text="The balance sheet gives one price, what accounting says you own. The market gives a second, what a buyer would pay today. The third is the only one that matters when money starts to move: what you can actually use, after pledged securities, deposit runoff, and the rules are counted.", note="L3. Antwain approved L1 to L7 on 2026-12-17 after a voice revision (CODY_ASK_CURRENT_2026-12-11.md section 7; WHERE_WE_ADD_LIFT_SITE_LINES_2026-12-17.md), verbatim."),
    Line(id="lift-2", status=APPROVED, approved_on="2026-12-17", text="Most treasury decisions get made on the first price. That is where the yield goes. Banks keep more cash and low yielding securities than the third price requires, and they set deposit rates without knowing what their funding truly costs.", note="L4. Antwain approved L1 to L7 on 2026-12-17 after a voice revision (CODY_ASK_CURRENT_2026-12-11.md section 7; WHERE_WE_ADD_LIFT_SITE_LINES_2026-12-17.md), verbatim."),
    Line(id="lift-h2", status=APPROVED, approved_on="2026-12-17", text="Where the money comes back", note="L5. Antwain approved L1 to L7 on 2026-12-17 after a voice revision (CODY_ASK_CURRENT_2026-12-11.md section 7; WHERE_WE_ADD_LIFT_SITE_LINES_2026-12-17.md), verbatim."),
    Line(id="lift-3", status=APPROVED, approved_on="2026-12-17", text="Galinstan works out the third price from your own book, then finds the position that earns more inside it. Extra liquidity released. Securities swapped for better yield the rules still accept. Deposit pricing set against measured cost, not habit. Every number shows its workings, so your validator and your examiner can follow it.", note="L6. Antwain approved L1 to L7 on 2026-12-17 after a voice revision (CODY_ASK_CURRENT_2026-12-11.md section 7; WHERE_WE_ADD_LIFT_SITE_LINES_2026-12-17.md), verbatim."),
    Line(id="lift-cta", status=APPROVED, approved_on="2026-12-17", text="Find the yield your liquidity is leaving behind, in 90 days, on your own data. Request your reading.", note="L7. Antwain approved L1 to L7 on 2026-12-17 after a voice revision (CODY_ASK_CURRENT_2026-12-11.md section 7; WHERE_WE_ADD_LIFT_SITE_LINES_2026-12-17.md), verbatim."),
    Line(id="h-us-2", status=APPROVED, approved_on="2026-11-28", text="We prove it on your data, in 90 days. A pilot runs beside your current process, on your own positions, against success criteria we agree before it starts. The bar is set before day one, and the pilot converts only if the bar is met.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-us-3", status=APPROVED, approved_on="2026-11-28", text="We show the trade off in one calculation. Assets held in lots, haircuts and caps interacting, encumbrance removing collateral from the buffer. That is a combinatorial problem, not a report, and Galinstan is built to solve it as one, with the method, the parameters, and the source rule text recorded beside the result.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-us-4", status=APPROVED, approved_on="2026-11-28", text="Take a bank holding $4.2 billion of high quality liquid assets against $3.0 billion of net cash outflows: a ratio of 140 percent against a 100 percent minimum. Some of that $1.2 billion of headroom is deliberate. If a third of it is not, $400 million sits in assets the requirement did not call for, and at a 1.5 percent yield gap that costs $6 million a year. Your pilot measures your number, on your book. We promise no number in advance.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-us-5", status=APPROVED, approved_on="2026-11-28", text="We build for the committee that buys it. Treasury and ALM, which assets to hold, which to release, and what the surplus is costing. Liquidity risk management, how the position holds up intraday and under stress, and how it reconciles to what the bank reports. Model risk management, a rules-based calculation a validator can repeat, with the method, parameters, and source rule text recorded beside the result. Third party risk management, what the software connects to, what leaves the perimeter, and what happens at exit, in the terms of the interagency guidance on third party relationships. CISO and infrastructure, every version installs from a signed release with a software bill of materials. Internal and external audit, control testing and gap analysis evidence, with each finding citing where it came from.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-us-6", status=APPROVED, approved_on="2026-11-28", text="The Treasury Suite gathers the bundle: liquidity, interest rate risk, and deposit pricing, from the same positions, with the same evidence. See the Treasury Suite.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-us-7", status=APPROVED, approved_on="2026-12-10", text="Deployment is a pilot input, not a default. Offline on bank hardware, the bank's own cloud, or a hosted tenant, each a choice the buyer makes in the pilot, with the reason recorded. No data leaves the institution unless the buyer chooses a deployment that requires it, and no part of the analysis depends on us being reachable.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-us-8", status=APPROVED, approved_on="2026-11-28", text="We want to hear from treasurers, heads of ALM, and liquidity risk and model risk officers about how this work gets done today, and what it costs. If that is your remit, write to us.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-eu-h1", status=APPROVED, approved_on="2026-11-28", text="Find the yield your liquidity is leaving behind, in 90 days, on your own data.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-eu-desc", status=APPROVED, approved_on="2026-11-28", text="Find the yield your liquidity is leaving behind, in 90 days, on your own data, for EU and EEA banks under the CRR and DORA.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md). Its Description line."),
    Line(id="h-eu-1", status=APPROVED, approved_on="2026-11-28", text="We find the yield your liquidity is leaving behind. Galinstan is built for treasury and resilience teams at EU and EEA banks bound by a liquidity coverage requirement, under the CRR, with LCR and NSFR at 100 percent. We choose the position, not only report it: which assets to hold, which to release, and what the surplus is costing.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-eu-2", status=APPROVED, approved_on="2026-11-28", text="We prove it on your data, in 90 days. A pilot runs beside your current process, on your own positions, against success criteria we agree before it starts. The bar is set before day one, and the pilot converts only if the bar is met.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-eu-3", status=APPROVED, approved_on="2026-11-28", text="Our first EU build is interest rate risk in the banking book, IRRBB, with COREP and FINREP reporting as the evidence layer. NII and EVE under the six Basel shock scenarios, with the EBA supervisory outlier tests, EVE decline of more than 15 percent of Tier 1 capital, and NII decline of 5 percent of Tier 1 capital, from the same positions as liquidity.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-eu-4", status=APPROVED, approved_on="2026-11-28", text="We build for the committee that buys it. Group treasury and ALM, which assets to hold, which to release, and what the surplus is costing. DORA programme and third party risk, what the software connects to, what leaves the perimeter, and what happens at exit, under DORA, Regulation (EU) 2022/2554, and the EBA outsourcing guidelines. CISO and infrastructure, every version installs from a signed release with a software bill of materials. Internal and external audit, control testing and gap analysis evidence, with each finding citing where it came from.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-eu-5", status=APPROVED, approved_on="2026-12-10", text="Deployment is a pilot input, not a default. Offline on bank hardware, the bank's own cloud, or a hosted tenant, each a choice the buyer makes in the pilot, with the reason recorded. In the EU, DORA may make offline a real option for a bank, and that is the bank's choice to make in the pilot.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-eu-6", status=APPROVED, approved_on="2026-11-28", text="We want to hear from group treasurers, heads of ALM, and DORA programme leads about how this work gets done today, and what it costs. If that is your remit, write to us.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-il-h1", status=APPROVED, approved_on="2026-11-28", text="Know what your liquidity could earn, before the day ends.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-il-1", status=APPROVED, approved_on="2026-11-28", text="Intraday monitoring tells a treasurer what happened. Galinstan is built to answer what to do about it: which assets to hold, which to release, and what the surplus is costing.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-il-2", status=APPROVED, approved_on="2026-11-28", text="Find the yield your liquidity is leaving behind, in 90 days, on your own data. A pilot runs beside your current process, on your own positions, against success criteria we agree before it starts.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-il-3", status=APPROVED, approved_on="2026-11-28", text="The choice is hard on purpose. Assets are held in lots, haircuts and caps interact, and encumbrance removes collateral from the buffer. The objective is to give up as little yield as possible while staying above the requirement all day. That is a combinatorial problem, not a report, and Galinstan is built to solve it as one.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-il-4", status=APPROVED, approved_on="2026-11-28", text="The calculation is built to reconcile to what the bank reports: the same asset, haircut, cap, and encumbrance inputs that feed the LCR position, so a reviewer can trace the answer back to the reported totals, including the liquidity data behind FR 2052a and Call Report reporting where applicable.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-il-5", status=APPROVED, approved_on="2026-11-28", text="Pilot proof is measured, not promised: time from position to answer, yield found on the same book, and breaches flagged ahead of the limit.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ae-h1", status=APPROVED, approved_on="2026-11-28", text="Hand the examiners a self-service pack that meets all of their needs.", note="Revised by Antwain 2026-11-28 (CODY_SYNC_UPDATE_7_2026-11-28.md), replacing 'Hand the examiner a pack that repeats, figure by figure.'"),
    Line(id="h-ae-1", status=APPROVED, approved_on="2026-11-28", text="Galinstan is built to produce control testing and gap analysis evidence with each finding citing where it came from, and with the model and method that produced it recorded beside it, not described afterwards.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 4, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ae-2", status=APPROVED, approved_on="2026-12-10", text="Because the calculation follows the rule, a model validator can repeat it: same inputs, same parameters, same result. That is the evidence a validation file needs: conceptual soundness, outcomes analysis, and ongoing monitoring, documented in the bank's own model risk framework.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 4, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ae-3", status=APPROVED, approved_on="2026-11-28", text="We map policy to evidence, so an examiner can follow a figure from a policy statement to a calculation choice to a source file. A change in a position flows to every schedule without a manual rebuild.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 4, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ae-4", status=APPROVED, approved_on="2026-11-28", text="The evidence is produced in the deployment the buyer chooses, with the version that produced the result recorded beside it. Nothing is rewritten between the calculation and the report by a service neither party controls.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 4, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ae-5", status=APPROVED, approved_on="2026-11-28", text="Pilot proof is measured, not promised: reconciliation breaks eliminated, and time from quarter end to a review ready pack against the manual baseline.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 4, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dep-h1", status=APPROVED, approved_on="2026-11-28", text="Your data stays where you put it. The pilot runs where you choose.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 5, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dep-1", status=APPROVED, approved_on="2026-11-28", text="Where it runs. Galinstan installs in your own cloud account, on your own servers, or as a hosted tenant, and runs offline on bank hardware if that is the choice you make in the pilot. Deployment shape is a pilot input, not a default, and the reason for the choice is recorded. Your data stays in your environment.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 5, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dep-2", status=APPROVED, approved_on="2026-11-28", text="What it reads. The files your teams already produce. A pilot starts from those extracts, on your data, in 90 days, against success criteria we agree before it starts.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 5, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dep-3", status=APPROVED, approved_on="2026-11-28", text="What we are to your register. We license Galinstan annually with support, patches, and calibration. None of your data reaches us unless the deployment you choose requires it, and no part of the analysis depends on us being reachable.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 5, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dep-4", status=APPROVED, approved_on="2026-11-28", text="Upgrades. Every version is cut as a signed release: a bundle with a checksum for every file and a software bill of materials.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 5, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dep-5", status=APPROVED, approved_on="2026-11-28", text="Escrow and exit. Every release is built to be deposited: source, bundle, and checksums as one versioned artefact. We agree escrow and exit terms in the contract, not by pointing at a policy page.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 5, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dep-6", status=APPROVED, approved_on="2026-11-28", text="Who does what. We follow a shared responsibility model, as cloud providers do. We are responsible for the correctness of the evidence: the regulatory parameters read from the primary text, the calculations, the reconciliations to what you report, and the signed software that produces them, each with evidence your reviewer can repeat. You are responsible for the perimeter it runs in, the data you give it, and the decisions and submissions you make on it. Calibration and updates are shared: we supply them, and you approve and install them. Together, the two complete the steps each regulation asks for.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 5, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-fed-desc", status=APPROVED, approved_on="2026-12-04", text="Evidence a supervisor can repeat. One calculation for the bank and the supervisor, so the examination starts from one set of numbers.", note="Spot's CODY_ASK_SEO_TITLES_2026-12-04.md, line 3, verbatim. Antwain, 2026-12-04: lines 1 to 3 approved."),
    Line(id="h-fed-h1", status=APPROVED, approved_on="2026-12-11", text='One calculation. Both sides of the examination.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N19."),
    Line(id="h-fed-1", status=APPROVED, approved_on="2026-12-11", text="The bank produces the evidence. The supervisor repeats the run. Same numbers, no argument about whose spreadsheet is right.",
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N20, the lead line it replaces."),
    Line(id="h-fed-2", status=APPROVED, approved_on="2026-11-28", text="We build for the work regulators actually buy: supervision data, examination document intelligence, enterprise AI model management, and program management, with an audit trail at the end.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 6, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-fed-3", status=APPROVED, approved_on="2026-12-04", text="The same calculation serves both sides of the examination. A bank produces the evidence from its positions, and a supervisor repeats the run from that evidence, so both sides work from one set of numbers, not two.", note="Spot's CODY_ASK_REGULATORS_TAB_AND_PAGE_2026-12-04.md, line 5, verbatim. Antwain, 2026-12-04: lines 1 to 5 approved as proposed."),
    Line(id="h-fed-4", status=APPROVED, approved_on="2026-11-28", text="We build on FedRAMP authorized cloud services only, in the agency cloud, with data held in the United States and encrypted with FIPS validated modules.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 6, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ts-h1", status=APPROVED, approved_on="2026-11-30", text="One treasury package. One set of positions. The yield you are leaving behind, found.", note="'One ALCO bundle' became 'one treasury package', Spot's CODY_ASK_TREASURY_SUITE_ONE_TREASURY_PACKAGE_2026-11-30.md (P-34), at Antwain's direction, 30 Nov 2026. Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 7, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ts-1", status=APPROVED, approved_on="2026-12-10", text="The Treasury Suite is liquidity, interest rate risk, and deposit pricing, from the same positions, with the same evidence, as one treasury package.", note="'One ALCO bundle' became 'one treasury package', Spot's CODY_ASK_TREASURY_SUITE_ONE_TREASURY_PACKAGE_2026-11-30.md (P-34), at Antwain's direction, 30 Nov 2026. Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 7, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ts-2", status=APPROVED, approved_on="2026-11-28", text="We start from the positions a bank already reports. Liquidity, interest rate risk, and deposit pricing are three views of the same balance sheet, not three systems.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 7, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ts-3", status=APPROVED, approved_on="2026-11-28", text="We choose the position, not only report it. The calculation follows the rule, so a validator can repeat it, with the method, the parameters, and the source rule text recorded beside the result.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 7, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ts-4", status=APPROVED, approved_on="2026-12-10", text="We show the trade off ALCO actually manages: net interest income and economic value of equity together, under the same shocks, with the assumptions behind them named and tested against the bank's own history.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 7, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ts-5", status=APPROVED, approved_on="2026-11-28", text="We price funding by its full cost, including the liquidity consequence of each choice, so a rate decision and a funding decision are made together.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 7, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ts-6", status=APPROVED, approved_on="2026-11-28", text="We produce the examiner pack from the same calculation, so a change in a position flows to every schedule without a manual rebuild.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 7, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-ts-7", status=APPROVED, approved_on="2026-12-10", text="Pilot proof is measured, not promised: yield found on the same book, time to NII and EVE under shocks, funding cost on the same test period against the bank's own baseline.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 7, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-irr-h1", status=APPROVED, approved_on="2026-11-28", text="See NII and EVE together, under the same shocks, from the same positions.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 8, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-irr-1", status=APPROVED, approved_on="2026-12-10", text="Interest rate risk is the first Treasury Suite add on, and it starts from the same positions as liquidity.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 8, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-irr-2", status=APPROVED, approved_on="2026-11-28", text="We simulate net interest income under shocks from minus 400 to plus 400 basis points, and economic value of equity under the same shocks, from the same positions.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 8, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-irr-3", status=APPROVED, approved_on="2026-11-28", text="We optimize securities, funding mix, and hedges subject to both net interest income and economic value limits, so ALCO sees the trade off, not one limit at a time.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 8, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-irr-4", status=APPROVED, approved_on="2026-12-10", text="We name the assumptions: deposit beta, decay, and prepayment, each version recorded, with a rationale per row, and tested against the bank's own history.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 8, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-irr-5", status=APPROVED, approved_on="2026-11-28", text="We benchmark against the OCC Interest Rate Risk Statistics Report peer bands, so a board limit is set against peers, not in isolation.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 8, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-irr-6", status=APPROVED, approved_on="2026-11-28", text="Pilot proof is measured, not promised: time to net interest income and economic value under shocks, breaches against board limits, and staff time per ALCO cycle.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 8, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dp-h1", status=APPROVED, approved_on="2026-12-11", text='Stop pricing deposits off last quarter. Price them off your customers.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N16."),
    Line(id="h-dp-1", status=APPROVED, approved_on="2026-12-10", text="Deposit pricing is the direct profit and loss use in the Treasury Suite, and it starts from the same deposit data as liquidity.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 9, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dp-2", status=APPROVED, approved_on="2026-11-28", text="We optimize the rate by segment, beta, and retention risk, across core, money market, CD, brokered, and FHLB funding, so each choice carries its funding cost and its liquidity consequence together.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 9, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dp-3", status=APPROVED, approved_on="2026-11-28", text="We show uninsured concentration and large depositor exposure, so a funding decision does not hide a concentration risk.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 9, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dp-4", status=APPROVED, approved_on="2026-11-28", text="We use the same deposit data as the liquidity calculation, so the funding mix and the liquidity position cannot drift apart.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 9, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dp-5", status=APPROVED, approved_on="2026-11-28", text="We leave the rate decision with the bank. We show the cost of each choice. We do not set the rate.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 9, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dp-6", status=APPROVED, approved_on="2026-12-10", text="Pilot proof is measured, not promised: funding cost on the same test period against the bank's own baseline, retention and runoff observed.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 9, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-dp-7", status=APPROVED, approved_on="2026-11-30", text="The AI proposes the deposit rate. The calculation follows the rule. You approve the change.", note="Spot's CODY_SYNC_UPDATE_17_2026-11-30.md, section 3: website lines 1 to 4, approved by Antwain as one set, as written, line 1."),
    Line(id="h-aim-h1", status=APPROVED, approved_on="2026-11-28", text="Measure whether your AI works, with evidence a validator can repeat.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 10, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-aim-1", status=APPROVED, approved_on="2026-12-10", text="We measure the effectiveness of a bank's own AI, models, and agents: inventory, correctness, completeness, calibration, robustness, drift, and human oversight effectiveness, with an evidence pack.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 10, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-aim-2", status=APPROVED, approved_on="2026-11-28", text="We measure, we do not validate by assertion. Measurement is research, and it is not part of the Treasury Suite scope.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 10, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-aim-3", status=APPROVED, approved_on="2026-11-28", text="We start from zero inventory. The first step is an inventory with owner, version, purpose, and data sources, then grounding, then calibration, in that order.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 10, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-aim-4", status=APPROVED, approved_on="2026-11-28", text="We show the boundary plainly. In April 2026 the agencies replaced SR 11-7 with SR 26-2, and generative and agentic AI sit outside that framework. Governance for that AI is a separate track, not a claim that old model validation covers it.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 10, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-aim-5", status=APPROVED, approved_on="2026-11-28", text="We keep the two separate. The rules-based calculation uses no AI. Measurement is a separate product, priced separately, led by validation, not by a sales claim. Our Trustworthy AI Advisor leads validation, independent of the team that builds the product.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 10, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md). The file's last sentence, 'Kat leads validation.', is replaced by a job title in its place, Trustworthy AI Advisor (the title Spot's KAT_TRENDS_DISCUSSION_BRIEF_2026-11-28.md gives): Antwain, 2026-11-28, 'I want a sentence with a job title, not a name to go on the site. I do not want you holding back copy', after 'we dont need to name our team. propose edit that maintains accountability for a task being performed without naming specific team members', then 'I want your edit now so that the sentence can get published' (SPOT_ASK_FROM_CODY_AI_PAGE_VALIDATION_LINE_2026-11-28.md)."),
    Line(id="h-aim-6", status=APPROVED, approved_on="2026-11-28", text="Pilot proof is measured, not promised: measurement coverage, calibration, and effectiveness measured in the pilot, none promised in advance.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 10, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-aim-7", status=APPROVED, approved_on="2026-12-10", text="Against holding last quarter's rate, FAYE's funding cost forecasts landed 21 percent closer to what banks actually paid: $49.3 million a year per product.", note="Antwain, 2026-12-10, website improvement 4: the Scoreboard's FAYE line (D227, galinstan v1.179.0) in place of the exact dollar cost line of 2026-12-01, so the site carries one FAYE figure."),
    Line(id="h-aim-8", status=APPROVED, approved_on="2026-11-30", text="The test is agreed before it runs.", note="Spot's CODY_SYNC_UPDATE_17_2026-11-30.md, section 3: website lines 1 to 4, approved by Antwain as one set, as written, line 3."),
    Line(id="h-rr-h1", status=APPROVED, approved_on="2026-11-28", text="One set of positions. Every schedule. No manual rebuild.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 11, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-rr-1", status=APPROVED, approved_on="2026-12-10", text="Reporting automation is the evidence layer that ships with the Treasury Suite, and it starts from the same positions as liquidity.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 11, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-rr-2", status=APPROVED, approved_on="2026-11-28", text="We tie out the Call Report from the same positions that produce liquidity, FFIEC 041 and 051, RC, RC-E, RC-O, RC-B, RC-L, and RC-A, reconciled to the general ledger and the core.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 11, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-rr-3", status=APPROVED, approved_on="2026-11-28", text="We map policy to evidence, so an examiner can follow a figure from a policy statement to a calculation choice to a source file.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 11, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-rr-4", status=APPROVED, approved_on="2026-11-28", text="We produce one source and multiple filings, so a change in a position propagates to every schedule without a manual rebuild.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 11, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-rr-5", status=APPROVED, approved_on="2026-11-28", text="We ship this as the evidence layer of the Treasury Suite, not as a standalone reporting tool.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 11, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
    Line(id="h-rr-6", status=APPROVED, approved_on="2026-11-28", text="Pilot proof is measured, not promised: reconciliation breaks eliminated, and time from quarter end to a review ready pack against the manual baseline.", note="Spot's GALINSTAN_WEBSITE_HORMOZI_EVALUATION_2026-11-28.md, page 11, verbatim. Antwain, 2026-11-28: 'Approve Hormozi website copy, send to Cody' (CODY_SYNC_UPDATE_4_2026-11-28.md)."),
]

# Labels for the 28 Nov pages (Cody's, CLAUDE.md rule 1): the audience entries, link names and page titles.
_LAB = "Cody's label for the 28 Nov pages (CLAUDE.md rule 1); the navigation is CODY_ASK_WEBSITE_HORMOZI_2026-11-28.md's."
HORMOZI += [
    Line(id="aud-us", status=LABEL, text="US banks", note=_LAB),
    Line(id="aud-eu", status=LABEL, text="EU banks", note=_LAB),
    Line(id="aud-fed", status=LABEL, text="Regulators", note=_LAB),
    Line(id="link-ts", status=LABEL, text="Treasury Suite", note=_LAB),
    Line(id="link-irr", status=LABEL, text="Interest rate risk", note=_LAB),
    Line(id="link-dp", status=LABEL, text="Deposit pricing", note=_LAB),
    Line(id="link-aim", status=LABEL, text="AI measurement", note=_LAB),
    Line(id="menu", status=LABEL, text="Menu", note=_LAB + " The phone menu button, website improvement 10 (Antwain, 2026-12-10)."),
    Line(id="link-meet-ai", status=LABEL, text="AI Scoreboard", note=_LAB + " Was \"Meet our AI\" (Spot, 29 Nov 2026); Antwain, 2026-12-10, website improvement 6: the menu item takes the name of the page it opens."),
    Line(id="link-rr", status=LABEL, text="Regulatory reporting", note=_LAB),
    Line(id="link-fed", status=LABEL, text="Galinstan for Regulators", note=_LAB),
    Line(id="t-eu", status=LABEL, text="For EU and EEA banks | Galinstan", note=_LAB + " Replaces the Air-Gapped title, as the US title reads."),
    Line(id="t-il", status=LABEL, text="Intraday liquidity for US banks | Galinstan", note=_LAB),
    Line(id="t-ae", status=LABEL, text="Audit evidence for US banks | Galinstan", note=_LAB),
    Line(id="t-dep", status=LABEL, text="Deployment for US banks | Galinstan", note=_LAB),
    Line(id="t-fed", status=LABEL, text="For regulators | Galinstan", note=_LAB),
    Line(id="t-ts", status=LABEL, text="Treasury suite for US banks | Galinstan", note=_LAB),
    Line(id="t-irr", status=LABEL, text="Interest rate risk and ALM for US banks | Galinstan", note=_LAB),
    Line(id="t-dp", status=LABEL, text="Deposit pricing and funding mix for US banks | Galinstan", note=_LAB),
    Line(id="t-aim", status=LABEL, text="Trustworthy AI measurement for banks | Galinstan", note=_LAB),
    Line(id="t-rr", status=LABEL, text="Regulatory reporting automation for US banks | Galinstan", note=_LAB),
]


# --------------------------------------------------------------------------------------
# The 28 Nov 2026 copy (Spot's Hormozi evaluation), verbatim, eleven pages. One id per paragraph.
# --------------------------------------------------------------------------------------

HORMOZI_EU = [
    Line(id="h-eil-h1", status=APPROVED, approved_on="2026-11-28", text="Know what your liquidity could earn, before the day ends.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eil-1", status=APPROVED, approved_on="2026-11-28", text="Intraday monitoring tells a treasurer what happened. Galinstan is built to answer what to do about it: which assets to hold, which to release, and what the surplus is costing, under LCR and NSFR in the CRR, at 100 percent.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eil-2", status=APPROVED, approved_on="2026-11-28", text="Find the yield your liquidity is leaving behind, in 90 days, on your own data. A pilot runs beside your current process, on your own positions, against success criteria we agree before it starts.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eil-3", status=APPROVED, approved_on="2026-11-28", text="The choice is hard on purpose. Assets are held in lots, haircuts and caps interact, and encumbrance removes collateral from the buffer. The objective is to give up as little yield as possible while staying above the requirement all day. That is a combinatorial problem, not a report, and Galinstan is built to solve it as one.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eil-4", status=APPROVED, approved_on="2026-11-28", text="The calculation is built to reconcile to what the bank reports: the same asset, haircut, cap, and encumbrance inputs that feed the LCR position, so a reviewer can trace the answer back to the reported totals, including the liquidity data behind COREP and FINREP where applicable.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eil-5", status=APPROVED, approved_on="2026-11-28", text="Our first EU build is interest rate risk in the banking book, IRRBB, with COREP and FINREP reporting as the evidence layer. NII and EVE under the six Basel shock scenarios, from the same positions as liquidity.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eil-6", status=APPROVED, approved_on="2026-11-28", text="Pilot proof is measured, not promised: time from position to answer, yield found on the same book, and breaches flagged ahead of the limit.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eil-7", status=APPROVED, approved_on="2026-12-10", text="Deployment is a pilot input, not a default. Offline on bank hardware, the bank's own cloud, or a hosted tenant, each a choice the buyer makes in the pilot, with the reason recorded. In the EU, DORA may make offline a real option for a bank, and that is the bank's choice to make in the pilot.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 1, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eae-h1", status=APPROVED, approved_on="2026-11-28", text="Hand the examiners a self-service pack that meets all of their needs.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eae-1", status=APPROVED, approved_on="2026-11-28", text="Galinstan is built to produce control testing and gap analysis evidence with each finding citing where it came from, and with the model and method that produced it recorded beside it, not described afterwards.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eae-2", status=APPROVED, approved_on="2026-12-10", text="Because the calculation follows the rule, a model validator can repeat it: same inputs, same parameters, same result. That is the evidence a validation file needs: conceptual soundness, outcomes analysis, and ongoing monitoring, documented in the bank's own model risk framework.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eae-3", status=APPROVED, approved_on="2026-11-28", text="We map policy to evidence, so an examiner can follow a figure from a policy statement to a calculation choice to a source file. A change in a position flows to every schedule without a manual rebuild.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eae-4", status=APPROVED, approved_on="2026-11-28", text="Module 2 is built around that: control testing and gap analysis against DORA, Regulation (EU) 2022/2554, and its technical standards, with the evidence for each finding citing where it came from.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eae-5", status=APPROVED, approved_on="2026-11-28", text="We build for the committee that buys it. Group treasury and ALM, which assets to hold, which to release, and what the surplus is costing. DORA programme and third party risk, what the software connects to, what leaves the perimeter, and what happens at exit, under DORA and the EBA outsourcing guidelines. CISO and infrastructure, every version installs from a signed release with a software bill of materials. Internal and external audit, control testing and gap analysis evidence, with each finding citing where it came from.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eae-6", status=APPROVED, approved_on="2026-11-28", text="Find the yield your liquidity is leaving behind, in 90 days, on your own data. A pilot runs beside your current process, on your own positions, against success criteria we agree before it starts. Pilot proof is measured, not promised: reconciliation breaks eliminated, and time from quarter end to a review ready pack against the manual baseline.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-eae-7", status=APPROVED, approved_on="2026-11-28", text="The evidence is produced in the deployment the buyer chooses, with the version that produced the result recorded beside it. Nothing is rewritten between the calculation and the report by a service neither party controls. Data stays in the EU and EEA under GDPR, Regulation (EU) 2016/679, unless the deployment the buyer chooses states otherwise in the data processing agreement.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 2, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-edep-h1", status=APPROVED, approved_on="2026-11-28", text="Your data stays where you put it. The pilot runs where you choose.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-edep-1", status=APPROVED, approved_on="2026-11-28", text="Where it runs. Galinstan installs in your own cloud account, on your own servers, or as a hosted tenant, and runs offline on bank hardware if that is the choice you make in the pilot. Deployment shape is a pilot input, not a default, and the reason for the choice is recorded. Your data stays in your environment, in the EU and EEA under GDPR, unless the deployment you choose states otherwise in the data processing agreement.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-edep-2", status=APPROVED, approved_on="2026-11-28", text="What it reads. The files your teams already produce. A pilot starts from those extracts, on your data, in 90 days, against success criteria we agree before it starts.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-edep-3", status=APPROVED, approved_on="2026-12-10", text="What leaves. Nothing leaves unless the deployment you choose requires it. In the EU, DORA may make offline a real option for a bank, and that is the bank's choice to make in the pilot, with the reason recorded. The software never connects to the internet for licensing, telemetry, model weights, or updates unless the deployment you choose requires a connection for that purpose.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-edep-4", status=APPROVED, approved_on="2026-11-28", text="What you buy. Galinstan is built to run on hardware you already know how to procure, or in the cloud account you already run, as a pilot choice.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-edep-5", status=APPROVED, approved_on="2026-11-28", text="What we are to your register. We license Galinstan annually with support, patches, and calibration. None of your data reaches us unless the deployment you choose requires it, and no part of the analysis depends on us being reachable. We are a third party provider under DORA, with the register entry, the data processing agreement, and the exit terms agreed in the contract.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-edep-6", status=APPROVED, approved_on="2026-11-28", text="Upgrades. Every version is cut as a signed release: a bundle with a checksum for every file and a software bill of materials. It installs with no package index and no network where the deployment is offline.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-edep-7", status=APPROVED, approved_on="2026-11-28", text="Escrow and exit. Every release is built to be deposited: source, bundle, and checksums as one versioned artefact. We agree escrow and exit terms in the contract, not by pointing at a policy page.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
    Line(id="h-edep-8", status=APPROVED, approved_on="2026-11-28", text="Who does what. We follow a shared responsibility model, as cloud providers do. We are responsible for the correctness of the evidence: the regulatory parameters read from the primary text, the calculations, the reconciliations to what you report, and the signed software that produces them, each with evidence your reviewer can repeat. You are responsible for the perimeter it runs in, the data you give it, and the decisions and submissions you make on it. Calibration and updates are shared: we supply them, and you approve and install them. Together, the two complete the steps each regulation asks for.", note="Spot's GALINSTAN_WEBSITE_EU_FEATURE_PAGES_HORMOZI_2026-11-28.md, page 3, verbatim. Antwain, 2026-11-28: EU feature pages Hormozi copy approved (CODY_SYNC_UPDATE_9_2026-11-28.md, item 4)."),
]

_LAB_EU = "Cody's label for the EU feature pages (CLAUDE.md rule 1); the links are CODY_ASK_WEBSITE_EU_FEATURE_PAGES_2026-11-28.md's."
HORMOZI_EU += [
    Line(id="t-eil", status=LABEL, text="Intraday liquidity for EU banks | Galinstan", note=_LAB_EU),
    Line(id="t-eae", status=LABEL, text="Audit evidence for EU banks | Galinstan", note=_LAB_EU),
    Line(id="t-edep", status=LABEL, text="Deployment for EU banks | Galinstan", note=_LAB_EU),
]

# --------------------------------------------------------------------------------------
# The public AI Scoreboard (30 Nov 2026): Spot's CODY_ASK_SCOREBOARD_PUBLIC_LAYOUT_SEO_2026-11-30.md, approved by Antwain
# as proposed, with its correction of the same day (the FAYE figure and the publish gate), and Antwain's "build and
# publish" in session, 2026-11-30. The home proof strip and the FAYE figure are held under the correction's point 4.
# --------------------------------------------------------------------------------------

_SB = "Spot's CODY_ASK_SCOREBOARD_PUBLIC_LAYOUT_SEO_2026-11-30.md, verbatim. Antwain approved it as proposed, 2026-11-30."
_SBP = ("The product's sbx- line of the same id (galinstan, src/galinstan/demo/copy.py), approved 2026-11-29 through Spot, "
        "CODY_ASK_SCOREBOARD_PER_AI_RADIO_FOCUS_2026-11-29.md; repeated in the ask of 2026-11-30.")
_SBL = "Cody's label for the public AI Scoreboard (CLAUDE.md rule 1)."
SCOREBOARD = [
    Line(id="sb-purpose-faye", status=APPROVED, approved_on="2026-11-29", note=_SBP, text="FAYE projects deposit beta and retention by segment, and recommends funding allocation and deposit pricing so the bank pays less for the funding it keeps."),
    Line(id="sb-purpose-cole", status=APPROVED, approved_on="2026-11-29", note=_SBP, text="COLE projects prepayment speeds and non maturity deposit decay as curves, so ALCO can see NII and EVE under shocks."),
    Line(id="sb-purpose-stella", status=APPROVED, approved_on="2026-11-29", note=_SBP, text="STELLA projects CRE loss given an occupancy or rate shock, by property, so concentration breaches are flagged early."),
    Line(id="sb-purpose-flora", status=APPROVED, approved_on="2026-11-29", note=_SBP, text="FLORA forecasts intraday and 24/7 payment flow and peak need ahead, so the bank prefunds the right amount at the right time."),
    Line(id="sb-purpose-dana", status=APPROVED, approved_on="2026-11-29", note=_SBP, text="DANA drafts the examiner pack narrative from the computed figures, for human review, with no figure generated by DANA."),
    Line(id="sb-purpose-elena", status=APPROVED, approved_on="2026-11-29", note=_SBP, text="ELENA answers questions over exam documents, with the passages it cites, so each answer can be checked against the document itself."),
    Line(id="sb-purpose-grace", status=APPROVED, approved_on="2026-11-29", note=_SBP, text="GRACE checks that drafted text is backed by its citations, with a human sample review, and keeps the inventory of every AI projection model in the suite."),
    Line(id="sb-purpose-clara", status=APPROVED, approved_on="2026-12-10", note=_SBP, text="CLARA tests controls from the RCSA library, the bank's own list of risks and controls, defines test procedures, scopes evidence, tracks remediation, and reports control health on a routine cycle."),
    Line(id="sb-intro", status=APPROVED, approved_on="2026-12-11", text='What we measured, on data the models had never seen.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N14."),
    Line(id="sb-see-measurement", status=APPROVED, approved_on="2026-11-30", note=_SB + " Task 6.", text="See the measurement in practice"),
    Line(id="sb-see-our-ai", status=APPROVED, approved_on="2026-11-30", note=_SB + " Task 6.", text="See how our AI performs"),
    # Task 7's focus titles, verbatim. FAYE's ("measured against the static model") and the Scoreboard's ("and the cloud
    # model") are not used: the page measures FAYE against the formula baseline and shows no cloud model (D202), and the
    # correction of 2026-11-30 holds any FAYE wording that reads as a comparison. Labels stand in until Spot revises them.
    Line(id="t-sb-cole", status=APPROVED, approved_on="2026-11-30", note=_SB + " Task 7.", text="Prepayment and deposit decay, projected as curves, measured under rate shocks."),
    Line(id="t-sb-dana", status=APPROVED, approved_on="2026-11-30", note=_SB + " Task 7.", text="Examiner pack narrative, drafted from computed figures, checked by a human."),
    Line(id="t-sb-grace", status=APPROVED, approved_on="2026-11-30", note=_SB + " Task 7.", text="Drafted text checked against its citations, with a human sample review."),
    Line(id="t-sb", status=APPROVED, approved_on="2026-12-04", text="AI Scoreboard: dollars saved, tested on unseen data | Galinstan", note="Spot's CODY_ASK_SEO_TITLES_2026-12-04.md, line 1, verbatim. Antwain, 2026-12-04: lines 1 to 3 approved."),
    Line(id="t-sb-faye", status=APPROVED, approved_on="2026-12-04", text="FAYE predicts deposit rates and cost | Galinstan AI Scoreboard", note="Spot's CODY_ASK_SEO_TITLES_2026-12-04.md, line 2, verbatim. Antwain, 2026-12-04: lines 1 to 3 approved."),
    *(Line(id=f"t-sb-{ai}", status=LABEL, note=_SBL, text=f"{ai.upper()} on the AI Scoreboard | Galinstan")
      for ai in ("stella", "flora", "elena", "clara")),
    Line(id="link-sb", status=LABEL, note=_SBL, text="AI Scoreboard"),
    *(Line(id=f"link-sb-{ai}", status=LABEL, note=_SBL, text=f"{ai.upper()} on the AI Scoreboard")
      for ai in ("faye", "cole", "stella", "flora", "dana", "elena", "grace", "clara")),
    # Task 7's questions, for the two pages the ask names them for. Each answer is the page's own approved paragraph.
    Line(id="q-buy-1", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="What data does a pilot need?"),
    Line(id="a-buy-1", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="The files your teams already produce. A pilot starts from those extracts: no new feed and no live integration."),
    Line(id="q-buy-2", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="Where does it run?"),
    Line(id="a-buy-2", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="Where you choose: your own cloud account, your own servers, offline on bank hardware, or a hosted tenant. The choice is made in the pilot, with the reason recorded."),
    Line(id="q-buy-3", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="What happens if we stop?"),
    Line(id="a-buy-3", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="Every release is built to be deposited in escrow: source, bundle and checksums as one versioned artefact. Escrow and exit terms are agreed in the contract."),
    Line(id="proof-h", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="Measured on data each AI never saw"),
    Line(id="proof-faye", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="**FAYE** Funding cost forecasts 21 percent closer to what banks actually paid."),
    Line(id="proof-elena", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="**ELENA** An exam file answered in 14 hours, against 120 by hand."),
    Line(id="proof-clara", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="**CLARA** A control testing cycle in 25 days, against 74 by hand."),
    Line(id="foot-fed", status=APPROVED, approved_on="2026-12-10", note="Antwain, 2026-12-10, website improvements 1, 5 and 9, approved in session as written.", text="Evidence a supervisor can repeat."),
    Line(id="q-h2", status=LABEL, note=_SBL, text="Questions"),
]

LINES += REGION
LINES += SCOREBOARD
LINES += HORMOZI
LINES += HORMOZI_EU


# The Hormozi web copy of 2026-12-11 (W1 to W14, R1 to R7). W1 is `h-us-h1`; W12 and W14 are `sb-intro` and the
# Regulators line, kept as live.
HORMOZI_DEC = [
    Line(id="hz-w2", status=APPROVED, approved_on="2026-12-11", text='Galinstan shows you the number, on your own data, in 90 days.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N2."),
    Line(id="hz-w3", status=APPROVED, approved_on="2026-12-11", text='FAYE landed $49.3 million a year per product closer to what banks actually paid.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N6 (as amended by Antwain)."),
    Line(id="hz-w4", status=APPROVED, approved_on="2026-12-11", text='Two files from you. First results in week 1.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N7."),
    Line(id="hz-w5", status=APPROVED, approved_on="2026-12-11", text='First results in week 1. The full answer in 90 days.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md (from HORMOZI_ROADMAP_FEEDBACK_AND_WEB_COPY_2026-12-11.md, amended), verbatim. Line W5."),
    Line(id="hz-w6", status=APPROVED, approved_on="2026-12-11", text='Request your reading. Your bank, read from its own Call Report, back within two business days.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N8."),
    Line(id="rd-h", status=APPROVED, approved_on="2026-12-11", text='Your bank, read from its own Call Report',
         note="Approved by Antwain 2026-12-11, CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md (from HORMOZI_ROADMAP_FEEDBACK_AND_WEB_COPY_2026-12-11.md, amended), verbatim. Line R1."),
    Line(id="rd-1", status=APPROVED, approved_on="2026-12-11", text="Send us your bank's name. We send back one page: what your cash and securities earned each quarter, and how FAYE's deposit pricing would have done on your own deposit costs.",
         note="Approved by Antwain 2026-12-11, CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md (from HORMOZI_ROADMAP_FEEDBACK_AND_WEB_COPY_2026-12-11.md, amended), verbatim. Line R2."),
    Line(id="rd-2", status=APPROVED, approved_on="2026-12-11", text='Built from your public Call Report. Nothing to install, and nothing to send us but your name.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md (from HORMOZI_ROADMAP_FEEDBACK_AND_WEB_COPY_2026-12-11.md, amended), verbatim. Line R7."),
    Line(id="rd-3", status=APPROVED, approved_on="2026-12-11", text='We reply within two business days.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md (from HORMOZI_ROADMAP_FEEDBACK_AND_WEB_COPY_2026-12-11.md, amended), verbatim. Line R6."),
    Line(id="rd-cta", status=APPROVED, approved_on="2026-12-11", text='Request your reading',
         note="Approved by Antwain 2026-12-11, CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md (from HORMOZI_ROADMAP_FEEDBACK_AND_WEB_COPY_2026-12-11.md, amended), verbatim. Line R3."),
    Line(id="pl-h", status=APPROVED, approved_on="2026-12-11", text='The 90 Day Yield Finder for Community Banks',
         note="Approved by Antwain 2026-12-11, CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md (from HORMOZI_ROADMAP_FEEDBACK_AND_WEB_COPY_2026-12-11.md, amended), verbatim. Line W7."),
    Line(id="pl-1", status=APPROVED, approved_on="2026-12-11", text='Week 1, your liquidity read. Day 45, your deposit pricing. Day 90, the yield found, and the evidence to keep it.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N10."),
    Line(id="pl-3", status=APPROVED, approved_on="2026-12-11", text='Five founding pilots. Each one delivered by the founder, so five is the cap.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N11."),
    Line(id="pl-4", status=APPROVED, approved_on="2026-12-11", text='Runs on your hardware, your cloud, or a hosted tenant. Your data stays where you put it.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N12."),
    Line(id="rd-target", status=APPROVED, approved_on="2026-12-11", text="partners@galinstan.ai",
         mail_subject="Galinstan Call Report reading", mail_body="Bank name:",
         note="Approved by Antwain 2026-12-11, CODY_ASK_HORMOZI_WEB_COPY_2026-12-11.md (from HORMOZI_ROADMAP_FEEDBACK_AND_WEB_COPY_2026-12-11.md, amended), verbatim. Lines R4 (subject) and R5 (body); the address is cta-demo-target's."),
]
LINES += HORMOZI_DEC

# Web copy V2 (2026-12-11, N1 to N21). N1, N2, N6 to N8, N10 to N12, N14, N16 and N19 replace the text of existing ids.
V2 = [
    Line(id="n3", status=APPROVED, approved_on="2026-12-11", text='See what your buffer earns today, and what it could earn inside your own limits.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N3."),
    Line(id="n4", status=APPROVED, approved_on="2026-12-11", text="Price deposits against what your customers actually do, not last quarter's rate.",
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N4."),
    Line(id="n5", status=APPROVED, approved_on="2026-12-11", text='Walk into your exam with evidence your examiner can repeat.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N5."),
    Line(id="n13", status=APPROVED, approved_on="2026-12-11", text='Start with your own numbers. Request your reading.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N13."),
    Line(id="n15", status=APPROVED, approved_on="2026-12-11", text='Want this measurement run on your own data? Request your reading.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N15."),
    Line(id="n17", status=APPROVED, approved_on="2026-12-11", text='FAYE projects what each deposit segment does when rates move, so you pay for the funding you keep.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N17."),
    Line(id="n18", status=APPROVED, approved_on="2026-12-11", text='See it on your own deposit costs. Request your reading.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N18."),
    Line(id="n21", status=APPROVED, approved_on="2026-12-11", text='Banks: start with your own numbers. Request your reading.',
         note="Approved by Antwain 2026-12-11, CODY_ASK_WEB_COPY_V2_2026-12-11.md (from WEB_COPY_RECOMMENDATIONS_V2_2026-12-11.md), verbatim. Line N21."),
]
LINES += V2

# Part of the approved `contact` string, kept separate because it is an attribute rather
# than page text: the pre-filled subject that makes every enquiry self-attributing.
CONTACT_SUBJECT = "Galinstan enquiry via galinstan.ai"
assert CONTACT_SUBJECT == next(item for item in LINES if item.id == "contact").mail_subject

BY_ID = {line.id: line for line in LINES}


def line(line_id: str) -> Line:
    return BY_ID[line_id]


def text(line_id: str) -> str:
    """The text to render. A placeholder renders as a visible marker, never as a blank.

    METHOD_FROM_JJ.md section 3: 'No silent blanks. Enumerate every placeholder; a blank
    and a zero read differently.'
    """
    item = BY_ID[line_id]
    if item.status == PLACEHOLDER:
        return f"[[TODO: {item.id}: {item.note.splitlines()[0]}]]"
    return item.text


def blockers() -> list[Line]:
    return [item for item in LINES if item.blocks_publication]


def publishable() -> bool:
    return not blockers()


# Named `page_copy` and not `copy` on purpose: `src/` goes on sys.path in build.py and in
# the tests, and a module called `copy.py` there would shadow the standard library's copy
# module for every import in the process. That is the kind of failure that surfaces later,
# somewhere unrelated, as a missing attribute.
