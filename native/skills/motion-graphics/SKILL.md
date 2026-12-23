---
name: motion-graphics
description: "Create premium motion-graphics videos, launch films and social ads directly in the browser with Three.js, WebGL/WebGPU and native web technologies, without paid services or installed desktop apps."
---

# motion-graphics

## Purpose
Create polished launch films, product reveals, commercial ads, Reels and Shorts through a browser-first production studio. The deliverable is an actual rendered video plus editable HTML/CSS/JavaScript source—not just a storyboard or prompt.

## Non-negotiable constraints
- **Zero cost:** no subscriptions, credits, paid APIs, paid stock, paid templates, paid plugins or cloud rendering.
- **No desktop installation:** do not require Blender, Audacity, Kdenlive, FFmpeg, Node.js, Python, npm or any other installed application for the standard workflow.
- **Browser-first:** use HTML, CSS, JavaScript, Three.js, WebGL/WebGPU, SVG, Canvas, Web Audio API and browser-native recording/export capabilities.
- **No silent external uploads:** keep user media local in the browser; never upload private footage or client assets to third-party services.
- **No hidden setup:** CDN delivery of open-source browser libraries is allowed only when network access exists; disclose that internet access is required. Prefer pinned versions and integrity checks where feasible. Offer a self-contained alternative when practical.
- **No surprise installation:** never ask the user to install tools as a prerequisite. Do not silently switch to a paid service if a browser capability is missing.
- **Honest delivery:** distinguish authored source, live preview, recorded video, exported file, inspected file and validated final output.

## Trigger
Use for motion graphics, product/brand launch films, product reveals, commercials, Instagram/Facebook Reels, Shorts, kinetic typography, animated UI, 2D/3D motion design, logo reveals and browser-based creative tools.

## Creative quality bar
- One audience, one promise, one primary action.
- Strong visual hook in the first 0.5–1.5 seconds.
- Every shot adds meaning, proof, emotion or forward motion.
- Original art direction; avoid generic AI-looking templates.
- Strong typography, hierarchy, negative space and mobile-safe copy.
- Intentional timing, anticipation, acceleration, impact, settle and transitions.
- Cohesive palette, type system, lighting, depth, camera and sound.
- One clear CTA, held long enough to read.
- Never invent metrics, testimonials, product features, customer outcomes or approvals.

## Browser production workflow

### 1. Lock the brief
Identify brand/product, audience, audience problem, single message, offer, CTA, platform, aspect ratio, duration, language, proof and available assets. Use [production brief](references/production-brief.md). Consult [browser toolchain](references/browser-toolchain.md), [studio architecture](references/browser-studio-architecture.md), [research and security audit](references/research-and-security-audit.md), and [evaluation suite](references/evaluation-suite.md). Ask one focused question only if a missing fact materially changes the concept.

### 2. Establish the truth set
Separate confirmed facts, illustrative elements and unknown/unapproved claims. Use real supplied logos, product screenshots and approved footage. Label concept UI or mock product imagery as illustrative; never imply it is a real customer result.

### 3. Design the film
Develop up to three distinct directions internally and select the strongest. Write a timed beat sheet with exact copy, composition, focal point, action, camera movement, easing, transition, sound cue and asset provenance for every beat. Start with the story and art direction, not effects.

### 4. Build the browser studio
Use:
- **Three.js** for 3D scenes, camera choreography, lighting, materials, particles, procedural geometry, glTF assets and real-time animation.
- **WebGLRenderer** as the reliable default; consider **WebGPURenderer** when supported and when its newer node/TSL pipeline is useful. Feature-detect and retain a WebGL fallback.
- **HTML/CSS/SVG** for crisp typography, UI, vector graphics, overlays, captions and controls.
- **Canvas 2D** for procedural textures, 2D compositing and frame overlays.
- **Web Audio API / Three.js Audio** for timing, original sound effects, mix and playback.
- **MediaRecorder** with canvas `captureStream()` and audio tracks for browser-native video recording. Detect supported MIME types; do not assume a codec is available.
- **WebCodecs** only as an optional advanced path when the browser exposes it; provide a fallback and never assume universal support.

The studio should have a clear preview, timeline/scene controls, play/pause, restart, quality/resolution controls, export/record action and a visible render/export status. Keep scene source editable and assets local. Do not add a dependency just for a minor visual effect.

### 5. Use Three.js deliberately
- Prefer a small number of high-quality hero objects and carefully composed environments over excessive geometry.
- Use physically based materials, environment lighting, shadow control, reflection and transmission selectively.
- Use instancing for repeated particles/objects and limit draw calls.
- Add post-processing only when it strengthens the concept; watch GPU fill-rate and mobile performance.
- Use smooth camera splines and deliberate focal-length/composition changes.
- Respect GPU memory and provide quality tiers.
- Load GLTF/GLB only from user-provided or licence-verified sources. Do not invent a product model or use unapproved trademarks.

### 6. Motion and sound
Use deliberate easing, anticipation, match cuts, graphic continuity, parallax, depth, controlled motion blur and restrained post effects. Avoid random glitch, constant zoom, generic HUD overlays and repetitive presets.
Use user-supplied audio, original synthesized/recorded sound, or public-domain/CC0 audio with verified licensing. Do not assume online audio is free for commercial use. Do not reproduce copyrighted songs or imitate a named living artist.

### 7. Record and export
- Target 1080×1920, 9:16, 30 fps for vertical social output unless the brief says otherwise.
- Record from the rendered canvas using `captureStream()`; include audio only after explicit user gesture and verify audio tracks.
- Detect browser support with `MediaRecorder.isTypeSupported()`; select a supported format and state the actual container/codec.
- If the browser only records in real time, explain that limitation. Do not claim deterministic frame-perfect export.
- Keep a high-quality browser preview separate from the recorded deliverable.
- Provide an editable project HTML/JS bundle and a recorded MP4/WebM when supported. Never promise MP4 if the browser only provides WebM.
- Keep essential text inside platform safe areas.

### 8. Quality assurance
Inspect the actual export. Verify file existence, playback, duration, dimensions, aspect ratio, frame rate where measurable, scene order, no blank/black frames, no clipping, spelling, logo proportions, motion continuity, audio sync and CTA readability. If a browser cannot expose a reliable check, mark it unverified.

## TOMMYY.WEB brand preset
Use unless newer brand assets are supplied:
- Audience: small-business owners and local service providers.
- Message: make the business offer clear, credible and easy for customers to act on.
- Palette: navy `#0f1826`, deep blue `#132033`, sky blue `#38bdf8`, emerald `#10b981`, white `#ffffff`, muted text `#b5c0cf`.
- Typography: Sora headlines; Inter supporting text and UI. If unavailable, use a comparable browser-safe sans-serif and disclose it.
- Tone: confident, modern, precise, useful and premium.
- Prefer real portfolio screenshots and approved client assets. Never invent outcomes or present fictional website screens as completed client work.

## Deliverables
1. Browser studio / editable HTML, CSS and JavaScript source.
2. Actual recorded video in a browser-supported format.
3. Cover frame / thumbnail.
4. Caption and CTA.
5. Short README describing how to open the studio in a browser, network requirements and export format.

If the current environment cannot execute or record the browser project, deliver the source and state exactly what remains unrendered. Do not claim that a preview or export was tested if it was not.

## Boundaries
No paid or credit-metered services. No required desktop applications or command-line installation. No private media uploads. No unlicensed music, fabricated proof or unapproved logos. No external publishing or account changes without explicit approval.
