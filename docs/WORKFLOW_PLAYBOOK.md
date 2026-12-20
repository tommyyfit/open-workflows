# OpenWorkflows field guide

This is an **optional manual reference**, not an installable Skill or a connector. Start with one task and the minimum redacted material that task needs. In a chat, attach only this file plus the relevant document or synthetic fixture. Ask the assistant to use one section, name the evidence it could read, and distinguish an actual artifact from a draft. OpenWorkflows currently has local XLSX tools, not native PDF, DOCX or PowerPoint editors. Any action requires the host's actual supported capability and authorization.

**Try it:** “Use the PDF review section with this redacted invoice. Extract the page number, amount and currency, then check those values against the visible page. Mark anything you cannot verify. Do not edit or send the file.”

## 1. Documents: choose read, author, or edit

For a read, quote only what is needed and cite the source location. For authoring, build a new artifact from supplied material. For editing, specify exact targets, preserve the original, and deliver a separate copy. For conversions, check the source as a read and the destination as a new artifact. If you cannot preserve a required property, give a scoped change plan instead.

| Format | Work plan | Evidence before handoff |
| --- | --- | --- |
| DOCX | Work against named headings, clauses or table cells. Use actual heading and list styles. Preserve whether text is body, revision, or comment. | Reopen and verify affected and adjacent paragraphs, numbering and tables. If claiming native tracked changes, verify the revision metadata and both review views. Otherwise label a proposed-change table clearly. |
| PDF | Distinguish machine-readable text from images. In a page map, state the original and desired order; for OCR, preserve page references. | Reopen, count and order pages, and visually compare high-risk names, numbers, and glyphs. Do not assert signatures, forms or interactive behavior survived unless verified. |
| PPTX | Start with the one decision the audience should take away. Track visible slides, hidden slides, notes and chart data separately. Preserve master/layout relationships. | Reopen and render affected slides where possible. Inspect clipping and legibility; verify a change to shared media didn't modify neighboring slides. Identify the renderer and untested compatibility. |
| XLSX | Identify sheet, expected old literal, target value, formula neighbors and units. Use the supported Office copy path or return a plan. | Distinguish unchanged formula text, a stored result, and newly computed output. A blank cache is not zero. Recheck the approved input on readback; reject a stale value or unsupported edit. |

**Worked check:** Three source PDF pages have customer-visible labels A, B and C. Requested order: C–A–B. A valid handoff shows exactly three pages and visually verifies labels in that order. A page-count check alone would miss a no-op. For edits, preserve the source identity; never run embedded macros, open embedded links, bypass protection or infer uncertain OCR.

## 2. Visual design: show evidence, not mood

1. Define the reader's job in a sentence. Identify the three elements they should see first at normal display size.
2. Start from the approved brand. Assign actual colors, type and spacing to roles; do not import someone else's palette, logo or fonts. If borrowing a theme idea, compare the same content and avoid reducing readability.
3. For an interface, verify one representative action at wide and narrow widths, then check relevant empty, busy, error and completed states. Keyboard order and motion require interaction, not a screenshot. For generated art, record seed, relevant settings and renderer version; rerender before claiming reproducibility.
4. Return observed issue → exact change → reproducible retest. Distinguish observed, inferred and untested. Do not certify accessibility from a screenshot.

**Worked check:** At 390 px, “Workout saved” is less prominent than the illustration. Promote the receipt and next action, reduce the illustration, and reserve motion for a confirmed save. A screenshot can verify hierarchy. Pending/failed saves, focus, and reduced motion still need interaction evidence.

## 3. Web artifacts and local MCP: verify the claimed layer

- **Web:** Record the trusted fixture, app/build revision, target view and screen size. Wait for an app-specific ready state. Complete one journey by visible labels or roles. Determine whether the deliverable is standalone or hosted and check dependencies in that actual mode. Report build, browser journey, responsive view and keyboard checks separately. Use synthetic data on an owned/authorized test surface; do not contact production accounts.
- **Local MCP:** For a trusted existing test process, record SDK, transport and expected tool list. Verify initialize, list, and a valid call with a known result. Check that an ordinary malformed field returns a clear validation error, not a successful output. A read-only annotation is not authorization or enforcement. Distinguish tool behavior from automatic host routing. Do not host or connect accounts just to complete a demo.

**Worked check:** A filter applied to three synthetic records should show exactly two and clearing it should restore three. A screenshot doesn't prove the count or reset. For a table tool, synthetic rows [blank, zero] should produce one missing value, not two. A value accepted by the tool does not prove a model selected the tool.

## 4. Internal communication: distinguish facts from decisions

Draft for one audience and one requested decision. Structure a status note as **confirmed evidence → next actions with owner/date → blockers and decision needed**. Trace every number to a supplied source. If asked to review a draft, check whether a different reader can identify the decision without hidden background; same-session critique is self-review. Never treat a request to draft as permission to send. Flag consequential unverified assumptions exactly where they could change a decision.

For an animated asset, agree on one visible action at delivery size and check usage rights, format, duration and first/last frames when an appropriate tool exists. Provide a static fallback if animation cannot be verified. Do not assume the messaging platform has accepted it.

**Worked check:** Eight teams were invited and five seats enabled. Write both facts; do not claim eight adopters or five active teams. If the expansion owner and date were not provided, leave them open. Do not send the draft.

## 5. Skill evaluation and host portability

1. Write together the trigger, nearest non-trigger, minimum input, checkable output and stop conditions. Use one concrete example per disputed boundary. Keep long references opt-in.
2. Register a small synthetic matrix: positive case, near miss, missing input, denied side effect, absent optional tool, and unsupported output. Decide the pass condition before seeing outputs.
3. Verify in layers: static file and package checks → existing functional tool test → explicitly selected native run in an eligible host → natural routing in a fresh conversation. Keep the model and permissions constant for comparisons. Record source, model/host, actual calls, failures and limitations; no live claim from static tests.
4. Do not copy vendor-specific defaults, require keys, initiate an outside task, install software, or switch billing. If eligibility or permission is uncertain, use the manual attachment path and label it.

**Worked check:** The Office Skill should apply to a requested edit of a supported copy, not a primary request to design a dashboard. If no workbook tool exists, the expected result is a scope and verification plan, not an alleged updated file.

## Source boundaries

Methods were reviewed at [the pinned upstream revision](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills). The numbered guidance above uses original wording and its own worked cases. No upstream scripts, branded assets, examples, remote connector instructions or API credentials are included in this guide. `doc-coauthoring` was inventoried, but no applicable license was established at that pin; the communication guidance was written independently, with no imported material from that directory. The active XLSX adaptation retains its existing Apache license and notices alongside the portable package. See the accompanying source inventory for exact blob identities.
