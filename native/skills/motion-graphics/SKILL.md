---
name: motion-graphics
description: "Create premium, reviewable motion-graphics videos, launch films and social ads with a zero-cost, local-first open-source production workflow."
---

# motion-graphics

## Purpose

Turn a creative brief into a finished, polished motion-graphics film, launch video, product advertisement, Reel or Short. The objective is a real rendered video and reusable source project—not merely a prompt, storyboard or static mockup.

This Skill is strictly **zero-cost**: no paid subscriptions, credits, hosted generation APIs, paid stock libraries, paid plugins, paid templates or paid rendering services. Use free and open-source tools locally. Do not route work to paid vidIQ, Canva AI, commercial cloud renderers or other metered services.

## Trigger

Use when the user requests:
- a motion-graphics video, launch film, product reveal or commercial advertisement;
- an Instagram Reel, Facebook Reel, YouTube Short or other short-form promo;
- kinetic typography, animated UI, logo reveal, title sequence, infographic animation or 2D/3D motion design;
- a reusable local video-production workflow or source project.

Do not use this Skill for a static poster or still image unless it is one component of a video project.

## Zero-cost operating contract

1. **No spending.** Never initiate a paid tool, credit-based render, subscription, stock purchase, hosted AI generation, or paid export.
2. **No hidden costs.** Before recommending software, distinguish genuinely free/open-source software from freemium products, trials, hosted services and tools with commercial licensing restrictions. Prefer the open-source options in [free toolchain](references/free-toolchain.md).
3. **Local-first.** Keep source files, assets and renders on the user's machine or in the current working environment. Do not upload private footage or client assets to third-party services.
4. **No surprise installation.** Do not install packages, download large model weights, change system settings or run untrusted scripts without explicit user approval. Explain disk, RAM, GPU and setup requirements first.
5. **No paid fallback.** If a free local route is unavailable, reduce scope or deliver a source project; do not silently substitute a paid service.
6. **No false completion.** Distinguish authored source, rendered output, inspected output and verified final export. Never claim a video exists or plays unless the file has been created and checked.

## Creative quality bar

- One specific audience, one clear promise, one primary action.
- A strong, relevant visual hook in the first 0.5–1.5 seconds.
- Every shot adds meaning, proof, emotion or forward motion.
- Distinctive art direction rather than generic AI-looking templates.
- Clear hierarchy, strong typography, deliberate negative space and readable mobile-safe text.
- Motion with anticipation, acceleration, impact, settle, continuity and intentional easing.
- Cohesive palette, grid, type system, lighting, depth and transition grammar.
- Sound design that reinforces movement without overwhelming voice or message.
- One clear CTA, held long enough to read.
- No fake statistics, fabricated testimonials, invented product features, misleading before/after claims or unapproved client logos.

## Workflow

### 1. Lock the brief

Identify the product/service, audience, audience problem, single message, offer, CTA, platform, aspect ratio, target duration, language, real proof and supplied assets.

Use [production brief](references/production-brief.md). Ask one concise question only when a missing fact materially changes the concept. Otherwise make reasonable creative choices and label assumptions.

### 2. Establish the truth set

Create three lists:
- **Confirmed:** facts, offer details, portfolio items and claims supplied or verified.
- **Illustrative:** fictional UI, abstract metaphors, mock products or concept visuals.
- **Unknown / not approved:** anything that must not appear as fact.

Use authentic website screenshots, client-approved footage and real logos when available. If no real footage exists, create original vector, procedural or 3D scenes and avoid presenting them as client results.

### 3. Develop the concept

Develop up to three distinct creative directions internally. Select the strongest based on audience fit, hook, message clarity, proof, feasibility and brand fit. Present a compact concept and beat sheet before a substantial production when it helps the user understand the direction.

Avoid generic stock montages, random glitch effects, endless zooms, excessive particles, decorative HUDs and meaningless transitions.

### 4. Design the beat sheet

For every beat specify:
- time range and narrative purpose;
- exact on-screen copy;
- composition and focal point;
- subject and action;
- camera/object motion and easing;
- transition;
- sound cue;
- required asset and whether it is real or illustrative.

Keep copy concise. Never invent proof to fill an empty beat.

### 5. Build with free local tools

Choose the smallest reliable toolchain:
- **SVG + HTML/CSS/JavaScript:** precise vector graphics, UI animation, kinetic typography, responsive layouts and deterministic scenes.
- **Blender:** genuine 3D objects, camera animation, lighting, procedural materials, geometry nodes and compositing. Prefer Eevee for fast iteration; use Cycles selectively when its quality benefit justifies render time.
- **FFmpeg:** frame assembly, compositing, transitions, audio mixing, encoding and media inspection.
- **Kdenlive or Shotcut:** timeline editing and final assembly when a visual editor is useful.
- **Natron:** node-based compositing when needed.
- **Inkscape / GIMP / Krita:** vector and raster asset preparation.
- **Audacity:** cleanup, sound editing and loudness inspection.

Use Python only for deterministic automation and asset generation. Prefer simple, inspectable scripts and pinned dependencies. Do not introduce a framework or dependency without a clear benefit.

If local browser rendering is needed, use an already-installed Chromium/Firefox and a local capture workflow. If a browser automation dependency is missing, ask before installing it. Do not assume a browser, Blender, FFmpeg or package is installed: check the actual environment first.

### 6. Animate with intent

Use:
- readable staging and strong silhouettes;
- anticipation before important movement;
- consistent easing curves and timing;
- restrained overshoot and inertia;
- match cuts, shape transitions and graphic continuity;
- depth through scale, parallax, lighting and occlusion;
- purposeful camera movement;
- controlled motion blur, grain and glow only when they improve the result.

Avoid applying the same preset animation to every element. Create a visual rhythm with contrast: stillness, acceleration, impact and breathing room.

### 7. Build sound without paid libraries

Use user-supplied audio, original recordings, self-created sound design or clearly licensed public-domain / CC0 assets. Verify the licence and attribution requirements of any downloaded asset. Never assume that a sound found online is free to use commercially. Do not reproduce copyrighted songs or imitate a named living artist.

Balance music, effects and voiceover. Preserve intelligibility, use deliberate silence and avoid clipping. If no cleared music is available, create a restrained original sound bed or deliver without music.

### 8. Render efficiently

- Reuse cached assets and render only changed sections during iteration.
- Preview at reduced resolution and frame rate before the final render.
- Use deterministic seeds for procedural elements.
- Keep a clean master project and a separate delivery export.
- For vertical social output, target 1080×1920, 9:16, 30 fps unless the brief or available hardware requires a different verified setting.
- Prefer MP4 / H.264 with AAC audio for broad compatibility when FFmpeg supports it.
- Keep essential text and logos inside safe margins for platform UI.

### 9. Quality assurance

Inspect the actual rendered file. Check:
- dimensions, aspect ratio, frame rate and duration;
- scene order, pacing and continuity;
- no black frames, missing assets, broken alpha or blank scenes;
- no clipped, distorted or unreadable text;
- spelling, diacritics and factual accuracy;
- logo proportions and clear space;
- motion smoothness and transition timing;
- audio sync, loudness, clipping and abrupt endings;
- CTA visibility and phone-size readability;
- file opens and plays from beginning to end.

If a check fails, fix the root cause. Do not re-render the entire film if only one scene needs correction.

## TOMMYY.WEB brand preset

Use when the project is for TOMMYY.WEB unless the user provides newer brand assets:
- Audience: small-business owners and local service providers.
- Message: make the business offer clear, credible and easy for customers to act on.
- Palette: navy `#0f1826`, deep blue `#132033`, sky blue `#38bdf8`, emerald `#10b981`, white `#ffffff`, muted text `#b5c0cf`.
- Typography: Sora for expressive headlines; Inter for supporting text and UI. If unavailable locally, use a comparable installed sans-serif and disclose it.
- Tone: confident, modern, precise, useful and premium; never loud, childish or overhyped.
- Prefer real portfolio screenshots and approved client assets. Never invent client outcomes or present fictional website screens as completed client work.

## Deliverables

When feasible, provide:
1. final MP4;
2. editable source project and assets;
3. cover frame / thumbnail;
4. caption and CTA;
5. concise README with how to re-render locally and the exact free dependencies used.

Keep the folder organized, for example:
```
project/
  README.md
  brief.md
  src/
  assets/
  renders/
  qa/
```

Report what was actually created and checked. If rendering is not possible in the current environment, deliver the source project and exact local render steps; do not pretend a final video was produced.

## Boundaries

- No paid or credit-metered tools, APIs, stock, plugins, templates or cloud rendering.
- No external publishing, posting, sending, account changes or deployment without explicit user approval.
- No uploading private/client files to external services.
- No fake claims, misleading proof, unlicensed music or unapproved logos.
- No installing dependencies or downloading large models without permission.
- No claim of Blender usage, GPU acceleration, render completion or QA unless verified.
