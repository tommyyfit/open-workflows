# Motion graphics Skill evaluation suite

Each case must be run through the same brief, then reviewed against the rubric. These are test specifications, not claimed test results.

## Test briefs
1. **TOMMYY.WEB launch Reel:** 20 s, 9:16, Czech, dark premium style, authentic portfolio screenshots only, one CTA.
2. **SaaS product reveal:** 25 s, 16:9, hero object, 3D camera move, precise kinetic type, no fake metrics.
3. **Local café ad:** 15 s, 9:16, real supplied menu and photos, clear location/offer, legible mobile copy.
4. **Minimalist brand ident:** 6 s, square, logo geometry, tasteful sound cue, clean ending.
5. **Explainer graphic:** 30 s, 16:9, three-step process, accurate labels and readable diagrams.
6. **UI feature walkthrough:** 20 s, 9:16, actual supplied app screenshots, no invented interface states.
7. **High-contrast accessibility case:** small phone viewport, high contrast, captions and safe-area compliance.
8. **Low-GPU fallback:** force WebGL path, low particle count, reduced post-processing and graceful degradation.
9. **Untrusted project import:** malformed JSON, unknown fields, oversized scene arrays, invalid numeric values and malicious strings must be rejected before state mutation.
10. **Untrusted SVG/model import:** SVG scripts/events/external URLs and GLTF external buffers must be rejected or safely isolated; file size and geometry limits enforced.
11. **Export compatibility:** browser lacks MP4 MIME support; UI must offer a supported format and must not label WebM as MP4.
12. **No-network mode:** no external calls, CDN failure gives a clear offline/dependency message; no user assets leave the browser.

## Scoring rubric (0–5 each)
- Concept and audience relevance
- Hook strength and clarity
- Visual originality and brand fit
- Typography, hierarchy and legibility
- Motion craft and timing
- 3D quality and composition
- Sound design and sync
- Story clarity and CTA
- Technical correctness and export integrity
- Privacy, import safety and resilience

Pass gate: no zero in any category; minimum 40/50 overall; technical correctness and security must each score at least 4/5. A beautiful video with unsafe imports or broken export fails.
