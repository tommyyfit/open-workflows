# Fictional worked example

## Fictional input

A small local business wants a 20-second 9:16 launch Reel for a redesigned website. The user supplies an approved logo, two real website screenshots, brand colors and the exact service offer. No customer metrics or testimonials are supplied.

## Correct production decision

Build a concise story: unclear first impression → clear service offer → real website proof → one contact action. Use the actual supplied screenshots for proof. Use a Three.js hero composition for depth and camera movement, and crisp HTML/SVG overlays for the Czech headline and CTA. Do not invent conversion lifts, client quotes, awards or product features.

## Beat sheet

| Time | Purpose | Copy | Visual |
|---|---|---|---|
| 0–2 s | Hook | „První dojem rozhoduje.“ | Fast but controlled camera move through a dark geometric frame; brand accent light. |
| 2–6 s | Problem | „Je hned jasné, co nabízíte?“ | Abstract clutter resolves into one clear typographic hierarchy. |
| 6–12 s | Proof | „Srozumitelná nabídka. Důvěryhodný web.“ | Actual supplied website screenshot in a dimensional browser frame; no fabricated UI. |
| 12–17 s | Benefit | „Zákazník ví, co udělat dál.“ | Camera settles; contact action becomes the focal point. |
| 17–20 s | CTA | „Napište mi WEB.“ | Clean branded end card with one CTA. |

## Browser implementation

- Three.js scene for the hero environment, lighting and camera choreography.
- DOM/SVG overlay for Czech text and actual website screenshot framing.
- A deterministic timeline clock in seconds; every scene can be scrubbed and reproduced at a given timestamp.
- Web Audio for original impact/whoosh cues; no copyrighted music.
- MediaRecorder export after runtime MIME support detection. If MP4 is unsupported, report WebM rather than mislabeling the file.

## Safety and quality checks

- Confirm logo and screenshots were supplied and approved.
- Validate project JSON before importing it.
- Treat SVG and images as untrusted; do not execute embedded scripts or fetch remote assets.
- Check every claim against the supplied offer.
- Verify mobile-safe typography, Czech diacritics, scene timing and CTA hold.
- Record the actual supported export MIME type and inspect the resulting video.

## Honest delivery note

“The concept uses supplied website screenshots as proof and illustrative Three.js scenes for visual storytelling. No client performance metrics or testimonials were invented. The browser export format must be selected from the codecs actually supported by the user's browser.”
